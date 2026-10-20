#include <iostream>
#include <iomanip>
#include <string>
#include "capd/capdlib.h"
#include "capd/mpcapdlib.h"
using I=capd::MpInterval;
using V=capd::MpIVector;
using M=capd::MpIMatrix;
I exact(const char* s){return I(s,s);}
#include "spectator-capd-parameter-model-069.hpp"

void tail_box(V state,I u){
  // Both endpoint families are in the negative planar chart.
  for(int i:{4,5,10,11})state[i]=-state[i];
  I mu=state[12],rstar=sqrt(I(2)/(3*mu));
  V q(6),v(6);
  for(int i=0;i<6;i++){q[i]=u*state[i];v[i]=sqr(u)*state[i+6]-q[i];}
  I R=q[4]-rstar,Ur=(v[4]+4*R)/5,rho=(R-v[4])/5;
  I Ua=(v[0]+5*q[0])/7,sigma=(2*q[0]-v[0])/7;
  I p1=2*q[1]+v[1],p2=-q[1]-v[1];
  I wh=(v[5]+I(3)*q[5]/2)/sqrt(I(3)/20);
  I wz=(v[2]+I(3)*q[2]/2)/sqrt(I(29)/140);
  I wb=(v[3]+I(3)*q[3]/2)/sqrt(I(11)/20);
  I d=sqrt(sqr(rho)+sqr(sigma)+sqr(p1)+sqr(p2)+sqr(q[5])+sqr(wh)+sqr(q[2])+sqr(wz)+sqr(q[3])+sqr(wb));
  std::cout<<"tail_u="<<u<<"\nUr="<<Ur<<"\nUa="<<Ua<<"\nadapted_stable_norm="<<d<<"\n";
}

int main(int argc,char**argv){
  try{
    capd::MpFloat::setDefaultPrecision(160);
    capd::MpFloat::setDefaultRndMode(capd::MpFloat::RoundNearest);
    std::cout<<std::setprecision(42);
    const char* defaults[]={"2.869537950285809","0","0.4569465810444636","0","0.7266024339384262","0","0","0","54.1323"};
    I arg[9];
    for(int i=0;i<9;i++)arg[i]=exact(argc>i+1?argv[i+1]:defaults[i]);
    V center(3),rad(3);center[0]=arg[0];center[1]=arg[2];center[2]=arg[4];
    rad[0]=I(-1,1)*arg[1];rad[1]=I(-1,1)*arg[3];rad[2]=I(-1,1)*arg[5];
    M L(3,3);L(1,1)=1;L(2,2)=1;L(3,3)=1;L(1,2)=arg[6];L(1,3)=arg[7];
    V inputbox=center+L*rad;
    std::cerr<<"construct initial map\n";
    capd::MpIMap init(initial_map_text);set_constants(init);
    std::cerr<<"evaluate initial map\n";
    V x0=init(center);
    std::cerr<<"differentiate initial map\n";
    M J0=init.derivative(center)*L,Jbox=init.derivative(inputbox)*L;
    V remainder=(Jbox-J0)*rad,r0(15);
    M C(15,15);
    for(int j=0;j<3;j++){r0[j]=rad[j];for(int i=0;i<15;i++)C(i+1,j+1)=J0(i+1,j+1);}
    capd::MpC0Rect2Set set(x0,C,r0,remainder);
    set.onoffReorganization(false);
    std::cerr<<"construct vector field\n";
    capd::MpIMap vf(extended_vf_text);set_constants(vf);
    capd::MpIOdeSolver solver(vf,22,capd::dynsys::ILastTermsStepControl(1,1e-20));
    solver.setAbsoluteTolerance(1e-24);solver.setRelativeTolerance(1e-24);
    capd::MpITimeMap flow(solver);flow.stopAfterStep(true);
    std::cout<<"CAPD MPFR parameter flight; precision=160 bits; order=22\n";
    std::cout<<"input_box="<<inputbox<<"\nphase_slopes={"<<arg[6]<<","<<arg[7]<<"}\n";
    std::cout<<"target_time="<<arg[8]<<"\n";
    V output(15);int steps=0;
    do{
      output=flow(arg[8],set);++steps;
      if(steps%100==0)std::cerr<<"step="<<steps<<" t="<<set.getCurrentTime()<<"\n";
      if(steps>100000)throw std::runtime_error("step limit");
    }while(!flow.completed());
    std::cout<<"completed=1 steps="<<steps<<"\n";
    for(int i=0;i<15;i++)std::cout<<"x["<<i<<"]="<<output[i]<<"\n";
    std::cout<<"whole_parameter_box_tail\n";
    tail_box(output,exact("0.00380280115"));
    for(int sign:{-1,1}){
      V endpoint=set.get_r0();endpoint[0]=sign*arg[1];
      V endpoint_state=set.get_x()+set.get_C()*endpoint+set.get_B()*set.get_r();
      std::cout<<"endpoint_sign="<<sign<<"\n";
      for(int i=0;i<15;i++)std::cout<<"endpoint_x["<<i<<"]="<<endpoint_state[i]<<"\n";
      tail_box(endpoint_state,exact("0.00380280115"));
    }
    return 0;
  }catch(const std::exception&e){std::cerr<<"FAIL: "<<e.what()<<"\n";return 1;}
}
