// Short field-by-field checks of the kernels that enter the SU(4) runs.
// nvcc -O3 -arch=sm_86 -ccbin g++-11 controls.cu -o /tmp/check-su4
#include <complex>
#include <numeric>
#include <array>
#define main mcmain
#include "wilson.cu"
#undef main

namespace {
using Z=std::complex<double>;
using Mat=std::array<std::array<Z,4>,4>;
using Field=std::vector<c>;
constexpr int L=6,T=24,sites=L*L*L*T,threads=96;
constexpr int dims[]={L,L,L,T},st[]={1,L,L*L,L*L*L};
constexpr double pi=3.14159265358979323846;
constexpr float beta=10.788f;
const size_t bytes=64ull*sites*sizeof(c);
uint64_t state=17129;
c *links,*scratch;
uint4 *randoms;
float *buf;
int blocks(int n){return (n+threads-1)/threads;}
void require(bool ok,const char* msg){
    if(!ok){fprintf(stderr,"FAIL: %s\n",msg);std::exit(1);}
}
int nextsite(int s,int mu){
    return s+st[mu]*(1-((s/st[mu])%dims[mu]==dims[mu]-1?dims[mu]:0));
}
Mat identity(){
    Mat m{};
    for(int i=0;i<4;i++)m[i][i]=1.;
    return m;
}
Mat adjoint(const Mat& m){
    Mat h{};
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)h[i][j]=std::conj(m[j][i]);
    return h;
}
Mat times(const Mat& a,const Mat& b){
    Mat p{};
    for(int i=0;i<4;i++)for(int k=0;k<4;k++)for(int j=0;j<4;j++)p[i][j]+=a[i][k]*b[k][j];
    return p;
}
Z trace(const Mat& a){return a[0][0]+a[1][1]+a[2][2]+a[3][3];}
Z determinant(const Mat& a){
    std::array<int,4> p{0,1,2,3};
    Z sum=0.;
    do {
        Z z=1.;
        for(int i=0;i<4;i++){
            z*=a[i][p[i]];
            for(int j=0;j<i;j++)if(p[j]>p[i])z=-z;
        }
        sum+=z;
    } while(std::next_permutation(p.begin(),p.end()));
    return sum;
}
Mat readlink(const Field& f,int s,int mu){
    Mat m{};
    for(int i=0;i<16;i++){
        c z=f[s+sites*(16*mu+i)];
        m[i/4][i%4]=Z(z.x,z.y);
    }
    return m;
}
void writelink(Field& f,int s,int mu,const Mat& m){
    for(int i=0;i<16;i++){
        Z z=m[i/4][i%4];
        f[s+sites*(16*mu+i)]={float(z.real()),float(z.imag())};
    }
}
Field pull(){
    Field f(64*sites);
    CK(cudaMemcpy(f.data(),links,bytes,cudaMemcpyDeviceToHost));
    return f;
}
void push(const Field& f){CK(cudaMemcpy(links,f.data(),bytes,cudaMemcpyHostToDevice));}
std::vector<float> output(int size){
    std::vector<float> a(size);
    CK(cudaMemcpy(a.data(),buf,size*sizeof(float),cudaMemcpyDeviceToHost));
    return a;
}
double charge(){
    measureQ<<<blocks(sites),threads>>>(links,buf);
    auto q=output(sites);
    return std::accumulate(q.begin(),q.end(),0.);
}
double plaq(){
    measureP<<<blocks(sites),threads>>>(links,buf);
    auto p=output(sites);
    return std::accumulate(p.begin(),p.end(),0.)/sites;
}
std::vector<float> winds(){
    measureL<<<blocks(sites/L),threads>>>(links,buf);
    return output(3*sites/L);
}
void stepper(int d,int n,double dt){
    for(int j=0;j<n;j++){
        if(d==3)smooth<3><<<blocks(3*sites),threads>>>(links,scratch,dt);
        else smooth<4><<<blocks(4*sites),threads>>>(links,scratch,dt);
        std::swap(links,scratch);
    }
}
double cpu_plaq(const Field& f){
    double p=0.;
    for(int s=0;s<sites;s++)for(int a=0;a<4;a++)for(int b=a+1;b<4;b++){
        auto first=times(readlink(f,s,a),readlink(f,nextsite(s,a),b));
        auto second=times(readlink(f,s,b),readlink(f,nextsite(s,b),a));
        auto q=trace(times(first,adjoint(second)));
        p+=a==0 && b==1 && s%(L*L)==0 ? -q.imag():q.real();
    }
    return p/(24*sites);
}
void checkgroup(const Field& f){
    double u=0.,d=0.;
    for(int s=0;s<sites;s++) for(int m=0;m<4;m++){
        auto a=readlink(f,s,m);
        auto b=times(a,adjoint(a));
        for(int i=0;i<4;i++)for(int j=0;j<4;j++)u=std::max(u,std::abs(b[i][j]-double(i==j)));
        d=std::max(d,std::abs(determinant(a)-1.));
    }
    printf("max entry abs(U Udag - 1) %.3g   max abs(det U - 1) %.3g\n",u,d);
    require(u<5.e-6 && d<5.e-6,"SU(4) drift");
}
Field cold(){
    Field f(64*sites);
    for(int s=0;s<sites;s++)for(int d=0;d<4;d++){
        Mat u=identity();
        if(d==0 && s%L==0)
            for(int j=0;j<4;j++)u[j][j]=std::polar(1.,pi*(.25+.5*j));
        if(d==1 && (s/L)%L==0){
            u=Mat{};
            for(int j=0;j<4;j++)u[j][(j+1)%4]=std::polar(1.,pi*.25);
        }
        writelink(f,s,d,u);
    }
    return f;
}
std::vector<Mat> rotations(){
    // Full product of elementary rotations at each site in host double precision.
    std::vector<Mat> R(sites,identity());
    auto uni=[](){return (double(mix(state)>>12)+.5)*0x1p-52;};
    for(Mat& u:R)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++){
        double x=uni();
        Z a=std::polar(std::sqrt(x),2*pi*uni()), b=std::polar(std::sqrt(1-x),2*pi*uni());
        Mat m=identity();
        m[i][i]=a;m[i][j]=b;m[j][i]=-std::conj(b);m[j][j]=std::conj(a);
        u=times(m,u);
    }
    return R;
}
Field gauged(const Field& f,const std::vector<Mat>& R,int nd=4){
    Field g=f;
    for(int s=0;s<sites;s++)for(int mu=0;mu<nd;mu++){
        auto v=times(R[s],times(readlink(f,s,mu),adjoint(R[nextsite(s,mu)])));
        writelink(g,s,mu,v);
    }
    return g;
}
void flux(int sign, const std::vector<Mat>& R){
    // Put both seams at zero, using cyclic coordinates shifted by -1.
    // The xy seam needs the +i centre insertion. The zt seam is periodic.
    Field f(64*sites);
    double a[]={.25,.25,.25,-.75}, b[]={double(sign),0.,0.,-double(sign)};
    for(int s=0;s<sites;s++){
        int x=(s%L+L-1)%L,y=((s/L)%L+L-1)%L;
        int z=((s/(L*L))%L+L-1)%L,t=(s/(L*L*L)+T-1)%T;
        for(int d=0;d<4;d++){
            Mat u{};
            for(int j=0;j<4;j++){
                double c0=2*pi*a[j]/(L*L),c1=2*pi*b[j]/(L*T);
                double phi=d==0? -(x==L-1)*L*y*c0 : d==1? x*c0 : d==2? -(z==L-1)*L*t*c1 : z*c1;
                u[j][j]=std::polar(1.,phi);
            }
            writelink(f,s,d,u);
        }
    }
    // The second sine has zero trace, so the trace subtraction drops out.
    double exact=0.;
    for(int j=0;j<4;j++)exact+=std::sin(2*pi*a[j]/(L*L))*std::sin(2*pi*b[j]/(L*T));
    exact*=sites/(4*pi*pi);
    push(f);
    double q=charge(), pg=plaq(), ph=cpu_plaq(f);
    push(gauged(f,R));
    double copy=charge();
    stepper(4,6,.108);
    double flow=charge();
    printf("continuum Q=%+d  exact clover %.10f  measured %.10f  copy %.10f  smoothed copy %.10f  plaquette difference %.3g\n",
            sign,exact,q,copy,flow,std::abs(pg-ph));
    require(std::abs(pg-ph)<2.e-6 && std::abs(q-exact)<2.e-6 &&
            std::abs(copy-exact)<2.e-6 && std::abs(flow-exact)<3.e-6,"constant-field charge");
}
void centre(const Field& f){
    push(f);
    auto a=winds();
    Field g=f;
    for(int s=0;s<sites;s++)if((s/st[2])%L==0){
        Mat u=readlink(f,s,2);
        for(auto& row:u)for(Z& z:row)z*=Z(0,1);
        writelink(g,s,2,u);
    }
    push(g);
    auto b=winds();
    double e1=0,e2=0,e3=0;
    for(int p=0;p<sites/L;p++){
        Z line=Z(a[3*p],a[3*p+1]), copy=Z(b[3*p],b[3*p+1]);
        e1=std::max(e1,std::abs(copy-Z(0.,1.)*line));
        e2=std::max(e2,std::abs(double(a[3*p+2]+b[3*p+2])));
        int s=p%(L*L)+(p/(L*L))*st[3];
        Mat w=identity();
        for(int j=0;j<L;j++)w=times(w,readlink(f,s+j*st[2],2));
        Z second=0.;
        for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)
            second+=w[i][i]*w[j][j]-w[i][j]*w[j][i];
        e3=std::max(e3,std::abs(second-double(a[3*p+2])));
    }
    printf("centre i times first max residual %.3g  minus second %.3g  host exterior square %.3g\n",e1,e2,e3);
    require(e1<1.e-5 && e2<1.e-5 && e3<1.e-5,"centre transformations");
}
void stout(const Field& f,const std::vector<Mat>& R,int nd,int ns,double dt){
    push(f);
    stepper(nd,ns,dt);
    auto want=gauged(pull(),R,nd);
    auto lines=winds();
    double q=nd==4?charge():0.;
    push(gauged(f,R));
    stepper(nd,ns,dt);
    auto got=pull();
    auto other=winds();
    double err=0.,lerr=0.;
    for(int i=0;i<nd*16*sites;i++)
        err=std::max(err,std::abs(Z(got[i].x,got[i].y)-Z(want[i].x,want[i].y)));
    for(int i=0;i<3*sites/L;i++)lerr=std::max(lerr,std::abs(double(other[i]-lines[i])));
    double qerr=nd==4?std::abs(q-charge()):0;
    printf("stout dims %d stages %d dt %.6f  max link difference %.3g  max line difference %.3g  abs dQ %.3g\n",nd,ns,dt,err,lerr,qerr);
    require(err<5.e-5 && lerr<1.e-4 && qerr<1.e-4,"stout gauge covariance");
}
}

int main(){
    CK(cudaMemcpyToSymbol(stride,st,sizeof(st)));
    CK(cudaMemcpyToSymbol(len,dims,sizeof(dims)));
    CK(cudaMemcpyToSymbol(V,&sites,sizeof(sites)));
    CK(cudaMemcpyToSymbol(vol,&sites,sizeof(sites)));
    CK(cudaMalloc(&links,bytes));CK(cudaMalloc(&scratch,bytes));
    CK(cudaMalloc(&buf,sites*sizeof(float)));CK(cudaMalloc(&randoms,sites*sizeof(uint4)));
    std::vector<uint4> seeds(sites);
    for(auto& t:seeds){t.x=mix(state);t.y=mix(state);t.z=mix(state);t.w=mix(state);}
    CK(cudaMemcpy(randoms,seeds.data(),sites*sizeof(uint4),cudaMemcpyHostToDevice));
    auto R=rotations();
    printf("L=%d T=%d seed=17129 beta=%.6f\n",L,T,beta);
    push(cold());
    printf("twist eater P %.10f  Q %.10f\n",plaq(),charge());
    require(std::abs(1.-plaq())<2.e-6 && std::abs(charge())<2.e-6,"twisted start");
    for(int t=0;t<64;t++)for(int dir=0;dir<4;dir++)for(int p=0;p<2;p++)
        sweep<0><<<blocks(sites/2),threads>>>(links,randoms,dir,p,beta);
    auto f=pull();
    checkgroup(f);
    double p0=plaq(),ph=cpu_plaq(f);
    require(std::abs(p0-ph)<2.e-6,"host plaquette");
    for(int dir=0;dir<4;dir++)for(int p=0;p<2;p++)
        sweep<1><<<blocks(sites/2),threads>>>(links,randoms,dir,p,beta);
    double p1=plaq();
    printf("after 64 heat baths P %.10f  host %.10f  after overrelaxation %.10f  abs dP %.3g\n",p0,ph,p1,std::abs(p1-p0));
    require(std::abs(p1-p0)<2.e-6,"overrelaxation action");
    centre(f);
    stout(f,R,3,8,.108);
    stout(f,R,4,18,.108);
    flux(1,R);flux(-1,R);
    CK(cudaFree(links));CK(cudaFree(scratch));CK(cudaFree(buf));CK(cudaFree(randoms));
    puts("PASS");
}
