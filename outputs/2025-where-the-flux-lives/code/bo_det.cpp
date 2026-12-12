// Regular-to-outgoing finite-difference determinant. Array V contains the six
// independent entries of the symmetric, mass-scaled potential at each point.
#include <complex>
#include <cmath>
using Z=std::complex<double>;
const Z I(0,1);

extern "C" void compute(int n,double h,const double *V,const double *m,
                        double t1,double t2,int opens,int wrong,int size,
                        const double *input,double *output){
    for(int j=0;j<size;++j){
        Z E(input[2*j],input[2*j+1]), d=1;
        Z a=0,b=0,c=0,x=0,y=0,z=0;
        for(int i=1;i<n;++i){
            const double *p=V+6*(i-1);
            // subtract inverse of the previous block pivot
            Z A=p[0]-m[0]*h*h*E-a, B=p[1]-m[1]*h*h*E-b, C=p[2]-m[2]*h*h*E-c;
            Z X=p[3]-x, Y=p[4]-y, Zed=p[5]-z;
            a=B*C-Zed*Zed; b=A*C-Y*Y; c=A*B-X*X;
            x=Y*Zed-C*X; y=X*Zed-B*Y; z=X*Y-A*Zed;
            Z l=A*a+X*x+Y*y;
            d*=l;
            a/=l; b/=l; c/=l; x/=l; y/=l; z/=l;
        }
        // String boundary value zero. Meson columns equal exterior amplitudes
        // times (k+i/r) exp(i*k*(r-R)). No ratio singularity at its zeros.
        Z k=opens>=1?sqrt(m[1]*(E-t1)):I*sqrt(m[1]*(t1-E));
        Z l=opens>=2?sqrt(m[2]*(E-t2)):I*sqrt(m[2]*(t2-E));
        Z f=k*(n*h)+I, g=l*(n*h)+I;
        Z u=(f-k*h)*exp(-I*k*h), v=(g-l*h)*exp(-I*l*h);
        if(!wrong){u*=double(n)/(n-1); v*=double(n)/(n-1);}
        d*=(u-b*f)*(v-c*g)-z*z*f*g;
        output[2*j]=d.real();output[2*j+1]=d.imag();
    }
}
