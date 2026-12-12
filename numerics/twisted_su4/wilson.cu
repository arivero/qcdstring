// Four-dimensional pure SU(4), periodic links, a centre sheet at x=y=0.
// Build e.g. nvcc -O3 -arch=sm_86 -ccbin g++-11 wilson.cu -o /tmp/wilson
#include <cuda_runtime.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdint>
#include <cassert>
#include <ctime>
#define D __device__ __forceinline__
#define CK(f) do {cudaError_t er=(f); if(er!=cudaSuccess){fprintf(stderr,"%s line %d\n",cudaGetErrorString(er),__LINE__);exit(2);} } while(0)
struct c { float x,y; D c operator+(c b) const {return {x+b.x,y+b.y};}
    D c operator-(c b) const {return {x-b.x,y-b.y};}
    D c operator*(c b) const {return {x*b.x-y*b.y,x*b.y+y*b.x};}
    D c operator*(float b) const {return {x*b,y*b};}
    D c bar() const{return {x,-y};}
    D float norm()const{return x*x+y*y;}
};
struct M {c v[4][4];};
struct RNG {
    uint4 s;
    D float u(){
        unsigned r=s.y*5, t=s.y<<9;
        r=((r<<7)|(r>>25))*9;
        s.z^=s.x;s.w^=s.y;s.y^=s.z;s.x^=s.w;s.z^=t;s.w=(s.w<<11)|(s.w>>21);
        return (float(r>>9)+.5f)*0x1p-23f;
    }
};
__constant__ int stride[4],len[4],V,vol;
D int step(int x,int a,int sign=1){
    int h=stride[a], l=len[a];
    int i=(x/h)%l;
    return x+sign*h-((i==(sign>0?l-1:0))? sign*h*l:0);
}
D c phase(int x,int a,int b){
    return (a+b==1 && x%stride[2]==0)? c{0.f,a==0?1.f:-1.f}:c{1.f,0.f};
}
D M get(const c* links,int x,int a){
    M u;
    #pragma unroll
    for(int i=0;i<16;++i)u.v[i/4][i%4]=links[x+V*(a*16+i)];
    return u;
}
D void put(c* links,M u,int x,int a){
    #pragma unroll
    for(int i=0;i<16;++i)links[x+V*(a*16+i)]=u.v[i/4][i%4];
}
D M dagger(M a){
    M b;
    #pragma unroll
    for(int i=0;i<16;i++)b.v[i/4][i%4]=a.v[i%4][i/4].bar();
    return b;
}
D M mul(M a,M b){
    M u;
    #pragma unroll
    for(int i=0;i<16;i++){
        c z={0,0};
        #pragma unroll
        for(int k=0;k<4;k++)z=z+a.v[i/4][k]*b.v[k][i%4];
        u.v[i/4][i%4]=z;
    }
    return u;
}
D c tr(M u){return u.v[0][0]+u.v[1][1]+u.v[2][2]+u.v[3][3];}
D void add(M& a,M b,c f){
    #pragma unroll
    for(int i=0;i<16;i++)a.v[i/4][i%4]=a.v[i/4][i%4]+f*b.v[i/4][i%4];
}
D M staple(const c* l,int x,int a,int dims){
    M s={};
    for(int b=0;b<dims;b++)if(a!=b){
        int y=step(x,b,-1);
        // z_ab tr[U_a (U_b U_a U_b^dag)^dag] and the reversed orientation
        add(s,mul(mul(get(l,x,b),get(l,step(x,b),a)),dagger(get(l,step(x,a),b))),phase(x,a,b).bar());
        add(s,mul(mul(dagger(get(l,y,b)),get(l,y,a)),get(l,step(y,a),b)),phase(y,a,b));
    }
    return s;
}
D void fix(M &u){
    #pragma unroll
    for(int i=0;i<4;i++){
        #pragma unroll
        for(int j=0;j<i;j++){
            c z={0,0};
            #pragma unroll
            for(int k=0;k<4;k++)z=z+u.v[i][k]*u.v[j][k].bar();
            #pragma unroll
            for(int k=0;k<4;k++)u.v[i][k]=u.v[i][k]-z*u.v[j][k];
        }
        float z=0;
        #pragma unroll
        for(int k=0;k<4;k++)z+=u.v[i][k].norm();
        #pragma unroll
        for(int k=0;k<4;k++)u.v[i][k]=u.v[i][k]*rsqrtf(z);
    }
    c det={0,0};
    #pragma unroll
    for(int i=0;i<4;i++){
        #pragma unroll
        for(int j=i+1;j<4;j++){
            int a=i==0?(j==1?2:1):0, b=6-i-j-a;
            c m1=u.v[0][i]*u.v[1][j]-u.v[0][j]*u.v[1][i];
            c m2=u.v[2][a]*u.v[3][b]-u.v[2][b]*u.v[3][a];
            det=det+m1*m2*(((i+j)&1)?1.f:-1.f);
        }
    }
    det=det.bar()*rsqrtf(det.norm());
    #pragma unroll
    for(int k=0;k<4;k++)u.v[3][k]=u.v[3][k]*det;
}
D void rotate(M &u,int i,int j,c a,c b){
    #pragma unroll
    for(int k=0;k<4;k++){
        c p=u.v[i][k],q=u.v[j][k];
        u.v[i][k]=a*p+b*q;u.v[j][k]=a.bar()*q-b.bar()*p;
    }
}
// mode 0 single-attempt subgroup heat bath, 1 microcanonical
template<int mode> __global__ void sweep(c* l,uint4* rnd,int a,int parity,float beta){
    int b=threadIdx.x+blockDim.x*blockIdx.x;
    if(b>=V/2)return;
    int x=b*2;
    x+=(parity+x/stride[1]+x/stride[2]+x/stride[3])&1;
    M u=get(l,x,a);
    M h=staple(l,x,a,4);
    h=mul(u,dagger(h));
    RNG g;
    if(mode==0)g.s=rnd[x];
    // All six embedded SU(2) subgroups. Local norm invariant on each orbit.
    #pragma unroll
    for(int i=0;i<3;i++){
        #pragma unroll
        for(int j=i+1;j<4;j++){
            c d=(h.v[i][i]+h.v[j][j].bar()).bar();
            c e=h.v[j][i].bar()-h.v[i][j];
            float norm=d.norm()+e.norm();
            float inv=rsqrtf(fmaxf(norm,1.e-30f));
            d=d*inv;e=e*inv;
            if(norm<1.e-30f){d={1,0}; e={0,0};}
            c p=d,q=e;
            if(mode==1){
                p=d*d-e*e.bar();q=e*(2*d.x);
            }
            if(mode==0){
                float alpha=beta*.25f*sqrtf(norm);
                float y=__cosf(6.283185307f*g.u());
                float del=-(__logf(g.u())+y*y*__logf(g.u()))/fmaxf(alpha,1.e-20f);
                float accept=g.u();
                float z=2*g.u()-1,s,t;__sincosf(6.283185307f*g.u(),&s,&t);
                float r=sqrtf(fmaxf(del*(2-del),0.f)),v=r*sqrtf(1-z*z);
                c l1={1-del,r*z},l2={s*v,t*v};
                p=l1*d-l2*e.bar();q=l1*e+l2*d.bar();
                if(2*accept*accept>2-del){p={1,0};q={0,0};}
            }
            rotate(u,i,j,p,q);rotate(h,i,j,p,q);
        }
    }
    if(mode==0)rnd[x]=g.s;
    fix(u); put(l,u,x,a);
}
// Synchronous gauge-covariant stout step on copies of the Markov field.
// Exponential by halving, Taylor series and squaring. Reproject for roundoff.
template<int dims> __global__ void smooth(const c* l,c* out,float dt){
    int i=threadIdx.x+blockIdx.x*blockDim.x;
    if(i>=V*dims)return;
    int x=i%V,a=i/V;
    M u=get(l,x,a);
    M h=mul(staple(l,x,a,dims),dagger(u));
    M z={};add(z,h,{dt*.25f,0});add(z,dagger(h),{-dt*.25f,0});
    c q=tr(z)*.25f;
    M I={};
    for(int k=0;k<4;k++){z.v[k][k]=z.v[k][k]-q;I.v[k][k]={1,0};}
    M p=I;
    #pragma unroll 1
    for(int k=7;k>0;k--){
        M w=mul(z,p);p=I;add(p,w,{1.f/k,0});
    }
    u=mul(mul(p,p),u);
    fix(u);
    put(out,u,x,a);
}

D M path(const c* l,int& x,int a,int sign) {
    if(sign>0){ M u=get(l,x,a); x=step(x,a);return u; }
    x=step(x,a,-1);return dagger(get(l,x,a));
}
__device__ __noinline__ M leaf(const c* l,int x,int a,int b,int i,int j){
    int base=x;
    if(i<0)base=step(base,a,-1);
    if(j<0)base=step(base,b,-1);
    M z=path(l,x,a,i);z=mul(z,path(l,x,b,j));
    z=mul(z,path(l,x,a,-i));z=mul(z,path(l,x,b,-j));
    M u={}; add(u,i*j>0?z:dagger(z),phase(base,a,b));return u;
}
__device__ __noinline__ M clover(const c* l,int x,int a,int b){
    M u={};
    for(int i=-1;i<=1;i+=2)for(int j=-1;j<=1;j+=2)add(u,leaf(l,x,a,b,i,j),{1.f,0});
    M v={};add(v,u,{0,-.125f});add(v,dagger(u),{0,.125f});
    c t=tr(v)*.25f;
    for(int i=0;i<4;i++)v.v[i][i]=v.v[i][i]-t;
    return v;
}
__global__ void measureQ(const c* l,float *q){
    int x=threadIdx.x+blockIdx.x*blockDim.x;
    if(x>=V)return;
    float z=0;
    for(int a=0;a<3;a++){
        M m=clover(l,x,a,3); M w=clover(l,x,(a+1)%3,(a+2)%3);
        z+=tr(mul(m,w)).x;
    }
    q[x]=z/(4*3.141592654f*3.141592654f);
}
__global__ void measureP(const c* l,float* data){
    int x=threadIdx.x+blockIdx.x*blockDim.x;
    if(x>=V)return;
    float plaq=0;
    for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)plaq+=tr(leaf(l,x,i,j,1,1)).x;
    data[x]=plaq/24;
}
__global__ void measureL(const c* l,float* data){
    int i=threadIdx.x+blockIdx.x*blockDim.x;
    if(i>=V/len[2])return;
    int x=i%stride[2]+(i/stride[2])*stride[3];
    M v=get(l,x,2);
    for(int z=1;z<len[2];z++)v=mul(v,get(l,x+stride[2]*z,2));
    c a=tr(v); c d=a*a-tr(mul(v,v));
    data[3*i]=a.x; data[3*i+1]=a.y; data[3*i+2]=.5f*d.x;
}

static uint64_t mix(uint64_t &s){
    uint64_t z=(s+=0x9E3779B97f4A7C15ULL);
    z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;
    z=(z^(z>>27))*0x94D049BB133111EBULL;
    return z^(z>>31);
}
__global__ void normalize(c* l){int x=threadIdx.x+blockIdx.x*blockDim.x;if(x>=V)return;for(int a=0;a<4;a++){M u=get(l,x,a);fix(u);put(l,u,x,a);}}
int main(int argc,char **argv){
    if(argc!=9){fprintf(stderr,"L T beta chains seed burn count stride\n");return 1;}
    int L=atoi(argv[1]), T=atoi(argv[2]), n=atoi(argv[4]), burn=atoi(argv[6]), count=atoi(argv[7]), gap=atoi(argv[8]);
    double beta=atof(argv[3]);
    uint64_t state=std::strtoull(argv[5],nullptr,10);
    int h[4]={1,L,L*L,L*L*L},a[4]={L,L,L,T},vt=T*h[3],v=n*vt;
    assert(L%2==0&&T%2==0&&L>=4&&n>0);
    CK(cudaMemcpyToSymbol(stride,h,sizeof(h))); CK(cudaMemcpyToSymbol(len,a,sizeof(a)));
    CK(cudaMemcpyToSymbol(V,&v,sizeof(v)));CK(cudaMemcpyToSymbol(vol,&vt,sizeof(vt)));
    c *l,*w,*w2; uint4 *rng; float *device;
    size_t bytes=64ull*v*sizeof(c);
    CK(cudaMalloc(&l,bytes));CK(cudaMalloc(&w,bytes));CK(cudaMalloc(&w2,bytes));CK(cudaMalloc(&rng,v*sizeof(uint4)));
    CK(cudaMalloc(&device,v*sizeof(float)));
    std::vector<uint4> seeds(v);
    for(auto &t:seeds){t.x=mix(state);t.y=mix(state);t.z=mix(state);t.w=mix(state);}
    CK(cudaMemcpy(rng,seeds.data(),v*sizeof(uint4),cudaMemcpyHostToDevice));
    std::vector<c> links(v*64);
    for(int x=0;x<v;x++){
        // Odd streams start hot with determinant-one Haar matrices,
        // even streams with a cold clock/shift twist-eater configuration.
        auto uniform=[&](){return (double(mix(state)>>12)+.5)*0x1p-52;};
        for(int d=0;d<4;d++){
            if((x/vt)%2){
                for(int j=0;j<16;j++){
                    double rad=sqrt(-2*log(uniform())),p=6.283185307179586*uniform();
                    links[x+v*(d*16+j)]={(float)(rad*cos(p)),(float)(rad*sin(p))};
                }
            }else for(int j=0;j<4;j++){
                bool u=d==0&&x%L==0, f=d==1&&x/L%L==0;
                double p=(u? .25+.5*j:f?.25:0.)*3.141592653589793;
                int col=f?(j+1)%4:j;
                links[x+v*(16*d+j*4+col)]={(float)cos(p),(float)sin(p)};
            }
        }
    }
    CK(cudaMemcpy(l,links.data(),bytes,cudaMemcpyHostToDevice));
    constexpr int b=96;
    normalize<<<(v+b-1)/b,b>>>(l);
    auto hb=[&](){
        for(int i=0;i<4;i++)for(int j=0;j<2;j++)
            sweep<0><<<(v/2+b-1)/b,b>>>(l,rng,i,j,beta);
        for(int i=0;i<4;i++)for(int j=0;j<2;j++)
            sweep<1><<<(v/2+b-1)/b,b>>>(l,rng,i,j,beta);
    };
    std::vector<float> work(v);
    auto plaq=[&](){
        measureP<<<(v+b-1)/b,b>>>(l,device);
        CK(cudaMemcpy(work.data(),device,v*sizeof(float),cudaMemcpyDeviceToHost));
        std::vector<double> p(n,0.);
        for(int x=0;x<v;x++)p[x/vt]+=work[x]/double(vt);
        return p;
    };
    auto start=time(0);
    for(int i=0;i<burn;i++)hb();
    fprintf(stderr,"burn %d s, plaq %.7f\n",int(time(0)-start),plaq()[0]);
    const int ns=int(ceil(.012*L*L/.14));
    const int nc=int(ceil(.018*L*L/.115));
    fprintf(stderr,"smear %d %d flow %d %d %d\n",ns,2*ns,nc,2*nc,3*nc);
    for(int lno=0;lno<count;lno++){
        for(int j=0;j<gap;j++)hb();
        std::vector<double> p=plaq();
        std::vector<double> lines(6*n*T,0.),top(n*3,0.);
        CK(cudaMemcpy(w,l,bytes,cudaMemcpyDeviceToDevice));
        for(int stage=0;stage<2;stage++){
            for(int k=0;k<ns;k++){
                smooth<3><<<(3*v+b-1)/b,b>>>(w,w2,.012*L*L/ns);
                std::swap(w,w2);
            }
            measureL<<<(v/L+b-1)/b,b>>>(w,device);
            CK(cudaMemcpy(work.data(),device,3*(v/L)*sizeof(float),cudaMemcpyDeviceToHost));
            for(int i=0;i<v/L;i++)for(int d=0;d<3;d++)
                lines[(stage*n*T+i/h[2])*3+d]+=work[3*i+d]/double(h[2]);
        }
        CK(cudaMemcpy(w,l,bytes,cudaMemcpyDeviceToDevice));
        for(int stage=0;stage<3;stage++){
            for(int k=0;k<nc;k++){
                smooth<4><<<(4*v+b-1)/b,b>>>(w,w2,.018*L*L/nc);
                std::swap(w,w2);
            }
            measureQ<<<(v+b-1)/b,b>>>(w,device);
            CK(cudaMemcpy(work.data(),device,v*sizeof(float),cudaMemcpyDeviceToHost));
            for(int x=0;x<v;x++) top[stage*n+x/vt]+=work[x];
        }
        for(int i=0;i<n;i++){
            printf("%d %d %.9f",lno,i,p[i]);
            for(int k=0;k<3;k++)printf(" %.8g",top[k*n+i]);
            for(int k=0;k<2;k++)for(int m=0;m<T*3;m++)
                printf(" %.8g",lines[(k*n+i)*T*3+m]);
            putchar(10);
        }
        if(lno%100==0){fflush(stdout);fprintf(stderr,"%d %d s p0 %.6f\n",lno,int(time(0)-start),p[0]);}
    }
    return 0;
}
