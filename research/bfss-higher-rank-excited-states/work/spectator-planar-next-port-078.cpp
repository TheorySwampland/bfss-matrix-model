#include <iostream>
#include <iomanip>
#include <stdexcept>
#include "capd/capdlib.h"
#include "capd/mpcapdlib.h"
using I=capd::MpInterval;
using V=capd::MpIVector;
using M=capd::MpIMatrix;
I exact(const char* x){return I(x,x);}
void positive(const I& x,const char* name){
  if(!(x.leftBound()>0)) throw std::runtime_error(std::string("not positive: ")+name);
}
void negative(const I& x,const char* name){
  if(!(x.rightBound()<0)) throw std::runtime_error(std::string("not negative: ")+name);
}
I shear_energy(const V& x){return sqr(x[2])/2+x[5]*sqr(sqr(x[0]))/4;}
I energy(const V& x){
  return (sqr(x[2])-sqr(x[3]))/2+x[5]*sqr(sqr(x[0]))/4
    -9*sqr(x[4])*sqr(x[0])*sqr(x[1])+3*sqr(x[4])*sqr(sqr(x[1]))/4;
}
void port(const char* label,const V& x,const I& time){
  std::cout<<label<<"_time="<<time<<"\n";
  for(int j=0;j<6;++j)std::cout<<label<<"["<<j<<"]="<<x[j]<<"\n";
  std::cout<<label<<"_eta="<<x[2]/sqr(x[0])<<"\n";
  std::cout<<label<<"_physical_pc="<<-x[3]/sqrt(x[4])<<"\n";
  std::cout<<label<<"_Hs="<<shear_energy(x)<<"\n";
  std::cout<<label<<"_H_box_diagnostic="<<energy(x)<<"\n";
}
V fixed_flight(capd::MpIMap& vf,capd::MpC0Rect2Set& set,const I& target,int side,const char* label){
  capd::MpIOdeSolver solver(vf,22,capd::dynsys::ILastTermsStepControl(1,1e-20));
  solver.setAbsoluteTolerance(1e-24);solver.setRelativeTolerance(1e-24);
  capd::MpITimeMap flow(solver);flow.stopAfterStep(true);
  V out(6),before=V(set);int steps=0;
  do{
    out=flow(target,set);++steps;if(steps>20000)throw std::runtime_error("step limit");
    V enc=set.getLastEnclosure();
    bool monotone=(enc[3].leftBound()>0 || enc[3].rightBound()<0);
    bool safe= side>0 ?
      (enc[1].leftBound()>0 || (monotone && before[1].leftBound()>0 && out[1].leftBound()>0)) :
      (enc[1].rightBound()<0 || (monotone && before[1].rightBound()<=0 && out[1].rightBound()<0));
    if(!safe)throw std::runtime_error(std::string("unexcluded earlier z crossing: ")+label);
    before=out;
  }while(!flow.completed());
  std::cout<<label<<"_validated_fixed_time="<<target<<"\n"<<label<<"_steps="<<steps<<"\n"<<label<<"_prebox="<<out<<"\n";
  return out;
}
V event_box(capd::MpIMap& vf,const V& pre,const I& duration,int direction,I& hitTime,const char* label){
  I symmetric(-1,1), forward(0,duration.rightBound());
  V field=vf(pre), tube=pre;
  for(int i=0;i<4;++i)tube[i]=pre[i]+2*symmetric*duration*field[i]+symmetric*exact("1e-25");
  bool included=false;int pass=0;
  for(;pass<20;++pass){
    field=vf(tube);V image=pre+forward*field;
    included=true;
    for(int i=0;i<4;++i)if(!(image[i].leftBound()>tube[i].leftBound() && image[i].rightBound()<tube[i].rightBound()))included=false;
    if(included)break;
    for(int i=0;i<4;++i)tube[i]=intervalHull(tube[i],pre[i]+2*symmetric*duration*field[i]+symmetric*exact("1e-25"));
  }
  if(!included)throw std::runtime_error("Picard flowbox inclusion failed");
  if(direction<0){positive(pre[1],"pre-first z");negative(field[1],"first whole-flowbox zdot");negative(pre[1]+duration*field[1],"post-first z");}
  else{negative(pre[1],"pre-second z");positive(field[1],"second whole-flowbox zdot");positive(pre[1]+duration*field[1],"post-second z");}
  hitTime=-pre[1]/field[1];
  if(!(hitTime.leftBound()>0 && hitTime.rightBound()<duration.rightBound()))throw std::runtime_error("event time outside flowbox");
  V hit=pre+hitTime*field;
  hit[1]=I(0);
  std::cout<<label<<"_flowbox_duration="<<duration<<"\n"<<label<<"_flowbox_iterations="<<pass+1<<"\n"
    <<label<<"_flowbox="<<tube<<"\n"<<label<<"_flowbox_field="<<field<<"\n"<<label<<"_local_hit_time="<<hitTime<<"\n";
  return hit;
}
int main(){
  try{
    capd::MpFloat::setDefaultPrecision(160);
    capd::MpFloat::setDefaultRndMode(capd::MpFloat::RoundNearest);
    std::cout<<std::setprecision(42);
    V center(3),rad(3);
    center[0]=exact("0.4569465810444636");
    center[1]=exact("0.7266024339384262");
    center[2]=exact("3.000020");
    rad[0]=I(-1,1)*exact("0.000000000001");
    rad[1]=I(-1,1)*exact("0.000000000001");
    rad[2]=I(-1,1)*exact("0.000001");
    V inputbox=center+rad;
    capd::MpIMap init("par:r;var:mu,kap,f;fun:r,1,mu*sqrt(3/2)*r*f,sqrt((3*mu^2/2)*(1+(f^2-12)*r^2)+(kap/2)*r^4),mu,kap;");
    init.setParameter("r",exact("0.01"));
    V x0=init(center);
    M J0=init.derivative(center),Jbox=init.derivative(inputbox);
    V remainder=(Jbox-J0)*rad,r0(6);
    M C(6,6);
    for(int j=0;j<3;++j){r0[j]=rad[j];for(int i=0;i<6;++i)C(i+1,j+1)=J0(i+1,j+1);}
    capd::MpC0Rect2Set set(x0,C,r0,remainder);
    set.onoffReorganization(true);
    capd::MpIMap vf("var:x,z,u,v,mu,kap;fun:u,v,-kap*x^3+18*mu^2*x*z^2,3*mu^2*z^3-18*mu^2*x^2*z,0,0;");
    std::cout<<"New 078 actual axial strong-unstable branch flight\n"
      <<"CAPD pinned commit=37057e5899bccaa6cd5701057b7e6ea5e232ef8b\n"
      <<"precision=160 bits; Taylor order=22; MpInterval state; C0 doubleton\n"
      <<"input_box(mu,kappa,f)="<<inputbox<<"\n"
      <<"r0=0.01; initial z=1; state=(x,z,xdot,zdot,mu,kappa)\n"
      <<"initial_parametric_range="<<init(inputbox)<<"\n";
    std::cerr<<"validating actual-Wuu initializer to first downward z=0 crossing\n";
    I pretime1=exact("1.68207"),local1;
    V pre1=fixed_flight(vf,set,pretime1,+1,"first");
    V first=event_box(vf,pre1,exact("0.00001"),-1,local1,"first");
    I time1=pretime1+local1;
    positive(first[0],"first x");negative(first[3],"first zdot");
    positive(first[2]/sqr(first[0]),"eta_u");
    port("first",first,time1);
    std::cout.flush();
    // Reset to the entire certified first-section box. The second flight validates
    // a superset; no pairing, zero-energy, or parameter correlation is assumed here.
    capd::MpC0Rect2Set secondSet(first);
    secondSet.onoffReorganization(true);
    std::cerr<<"validating first-section box to next upward z=0 crossing\n";
    I pretime2=exact("0.1148"),local2;
    V pre2=fixed_flight(vf,secondSet,pretime2,-1,"second");
    V second=event_box(vf,pre2,exact("0.0003"),+1,local2,"second");
    I time2=pretime2+local2;
    positive(second[0],"second x");positive(second[3],"second zdot");
    negative(second[2],"second xdot");
    port("second",second,time2);
    I ratio=second[0]/first[0];
    I eta1=first[2]/sqr(first[0]),eta2=second[2]/sqr(second[0]);
    I Hratio=shear_energy(second)/shear_energy(first);
    I action=(second[0]*second[2]-first[0]*first[2])/(3*first[0]*sqr(first[0]));
    std::cout<<"normalized_amplitude_A="<<ratio<<"\n"
      <<"normalized_eta1="<<eta1<<"\n"
      <<"normalized_eta2="<<eta2<<"\n"
      <<"normalized_direction_derivative="<<I(1)/(ratio*sqr(ratio))<<"\n"
      <<"Hs_ratio="<<Hratio<<"\n"
      <<"signed_pc_ratio="<<second[3]/first[3]<<"\n"
      <<"normalized_flight_time="<<time2*first[0]<<"\n"
      <<"normalized_action="<<action<<"\n"
      <<"CERTIFIED: eta_u>0; actual next finite z=0 crossing; second x>0, xdot<0, zdot>0\n";
    return 0;
  }catch(const std::exception& e){std::cerr<<"FAIL: "<<e.what()<<"\n";return 1;}
}
