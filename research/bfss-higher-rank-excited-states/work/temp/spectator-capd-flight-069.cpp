#include <iostream>
#include <iomanip>
#include <string>
#include "capd/capdlib.h"
#include "capd/mpcapdlib.h"
using I=capd::MpInterval;
using V=capd::MpIVector;
using M=capd::MpIMatrix;
I exact(const char* s){return I(s,s);}
#include "spectator-capd-model-069.hpp"

struct Initial {
  I mu,kappa;
  capd::MpIMap potential,grad;
  Initial(I m,I k):mu(m),kappa(k),potential(potential_text),grad(gradAP_text){
    set_parameters(potential,mu,kappa);set_parameters(grad,mu,kappa);
  }
  V value(I theta) {
    V x(12);
    x[0]=cos(theta);x[1]=sin(theta);
    x[3]=exact("0.008490199947299744");
    x[4]=exact("0.00021590978325867893");
    x[5]=exact("0.00036592247805495776");
    x[6]=-sqrt(kappa)*x[1];x[7]=sqrt(kappa)*x[0];
    x[9]=exact("0.005283607182112562");
    x[10]=exact("-0.0008258162339923141");
    x[11]=exact("0.00037082509788586404");
    I eother=kappa/2+sqr(x[9])-(sqr(x[10])+sqr(x[11]))/(2*mu)+potential(x)[0];
    I d=I(8)*mu*sqr(x[3])/25+I(8)*sqr(x[4])/35+I(8)*sqr(x[5])/175;
    I w=(-d+sqrt(sqr(d)+I(16)*eother/75))*75/8;
    x[2]=sqrt(w);
    return x;
  }
  V derivative(I theta){
    V x=value(theta),dz(12);
    I z=x[2];x[2]=0;
    V g=grad(x);
    I de=-x[1]*g[0]+x[0]*g[1];
    I d=I(8)*mu*sqr(x[3])/25+I(8)*sqr(x[4])/35+I(8)*sqr(x[5])/175;
    dz[0]=-x[1];dz[1]=x[0];dz[2]=de/(2*z*(d+I(8)*sqr(z)/75));
    dz[6]=-sqrt(kappa)*x[0];dz[7]=-sqrt(kappa)*x[1];
    return dz;
  }
};

int main(int argc,char**argv){
  try {
    capd::MpFloat::setDefaultPrecision(192);
    capd::MpFloat::setDefaultRndMode(capd::MpFloat::RoundNearest);
    std::cout<<std::setprecision(50);
    I mu=exact("0.4569465810444636"),kappa=exact("0.7266024339384262");
    I center=exact(argc>1?argv[1]:"2.869537950285809");
    I radius=exact(argc>2?argv[2]:"0");
    I theta=center+I(-1,1)*radius;
    I finalTime=exact(argc>3?argv[3]:"54.1323");
    std::cout<<"CAPD MPFR validated finite flow; precision=192 bits\n";
    std::cout<<"mu="<<mu<<" kappa="<<kappa<<"\n";
    std::cout<<"theta="<<theta<<" target_time="<<finalTime<<"\n";
    Initial init(mu,kappa);
    V x0=init.value(center),dc=init.derivative(center),db=init.derivative(theta);
    M C(12,12);
    V r0(12),remainder(12);
    r0[0]=I(-1,1)*radius;
    for(int i=0;i<12;i++){C(i+1,1)=dc[i];remainder[i]=(db[i]-dc[i])*r0[0];}
    capd::MpC0Rect2Set set(x0,C,r0,remainder);
    capd::MpIMap vf(vf_text);set_parameters(vf,mu,kappa);
    capd::MpIOdeSolver solver(vf,30);
    solver.setAbsoluteTolerance(1e-35);solver.setRelativeTolerance(1e-35);
    capd::MpITimeMap flow(solver);
    flow.stopAfterStep(true);
    int steps=0;
    V output(12);
    do{
      output=flow(finalTime,set);
      ++steps;
      if(steps%100==0)std::cerr<<"step="<<steps<<" t="<<set.getCurrentTime()<<"\n";
      if(steps>100000)throw std::runtime_error("step limit");
    }while(!flow.completed());
    std::cout<<"completed=1 steps="<<steps<<"\n";
    for(int i=0;i<12;i++)std::cout<<"x["<<i<<"]="<<output[i]<<"\n";
    return 0;
  }catch(const std::exception&e){std::cerr<<"FAIL: "<<e.what()<<"\n";return 1;}
}
