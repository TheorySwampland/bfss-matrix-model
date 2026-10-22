#include <iostream>
#include <iomanip>
#include <sstream>
#include <stdexcept>
#include <array>
#include <cmath>
#include <vector>
#include "capd/capdlib.h"
#include "capd/mpcapdlib.h"
using I=capd::MpInterval;using V=capd::MpIVector;using M=capd::MpIMatrix;
I exact(const char* s){return I(s,s);}
I rational(int a,int b){return I(a)/I(b);}
I decimal(double x){std::ostringstream s;s<<std::fixed<<std::setprecision(17)<<x;return exact(s.str().c_str());}
void pos(const I& x,const char* msg){if(!(x.leftBound()>0))throw std::runtime_error(msg);}
void neg(const I& x,const char* msg){if(!(x.rightBound()<0))throw std::runtime_error(msg);}
double midpoint(const I& x){return capd::TypeTraits<I>::_double(x.mid());}
long totalSteps=0;int attempts=0,leaves=0;

// Floating arithmetic is used only to choose rational fixed-time targets.
// Every result below is independently enclosed by MPFR interval propagation.
using D=std::array<double,4>;
D rhs(const D& q){
  constexpr double mu=.4569465810444636,k=.7266024339384262;
  return {q[2],q[3],-k*q[0]*q[0]*q[0]+18*mu*mu*q[0]*q[1]*q[1],3*mu*mu*q[1]*q[1]*q[1]-18*mu*mu*q[0]*q[0]*q[1]};
}
D rk4(D q,double h){
  D a=rhs(q),r;for(int i=0;i<4;i++)r[i]=q[i]+h*a[i]/2;
  D b=rhs(r);for(int i=0;i<4;i++)r[i]=q[i]+h*b[i]/2;
  D c=rhs(r);for(int i=0;i<4;i++)r[i]=q[i]+h*c[i];
  D d=rhs(r);for(int i=0;i<4;i++)q[i]+=h*(a[i]+2*b[i]+2*c[i]+d[i])/6;
  return q;
}
double guide(double eta){
  constexpr double k=.7266024339384262,h=.0001;
  D q{1,0,eta,std::sqrt(eta*eta+k/2)};double t=0;
  for(int n=0;n<100000;n++){
    D next=rk4(q,h);
    if(n>0 && next[1]<=0){
      double lo=0,hi=h;for(int j=0;j<30;j++){double m=(lo+hi)/2;if(rk4(q,m)[1]>0)lo=m;else hi=m;}
      return t+(lo+hi)/2;
    }
    q=next;t+=h;
  }
  throw std::runtime_error("nonrigorous target guide failed");
}

capd::MpC0Rect2Set initial_set(const I& eta){
  V box(3);box[0]=eta;box[1]=I("0.4569465810434636","0.4569465810454636");box[2]=I("0.7266024339374262","0.7266024339394262");
  V center(3),radius(3);for(int i=0;i<3;i++){center[i]=box[i].mid();radius[i]=box[i]-center[i];}
  capd::MpIMap init("var:eta,mu,kap;fun:1,0,eta,sqrt(eta^2+kap/2),mu,kap;");
  V x0=init(center);M J0=init.derivative(center),Jbox=init.derivative(box);
  V rem=(Jbox-J0)*radius,r0(6);M C(6,6);
  for(int j=0;j<3;j++){r0[j]=radius[j];for(int i=0;i<6;i++)C(i+1,j+1)=J0(i+1,j+1);}
  capd::MpC0Rect2Set set(x0,C,r0,rem);set.onoffReorganization(true);return set;
}

V fixed_flight(capd::MpIMap& vf,capd::MpC0Rect2Set& set,const I& target,int& steps){
  capd::MpIOdeSolver solver(vf,22,capd::dynsys::ILastTermsStepControl(1,1e-20));
  solver.setAbsoluteTolerance(1e-24);solver.setRelativeTolerance(1e-24);
  capd::MpITimeMap flow(solver);flow.stopAfterStep(true);
  V out(6),before=V(set);steps=0;
  do{
    out=flow(target,set);steps++;totalSteps++;
    if(steps>3000 || totalSteps>250000)throw std::runtime_error("validated step budget reached");
    V enc=set.getLastEnclosure();
    bool monotone=enc[3].leftBound()>0 || enc[3].rightBound()<0;
    bool safe=enc[1].leftBound()>0 || (monotone && before[1].leftBound()>=0 && out[1].leftBound()>0);
    if(!safe)throw std::runtime_error("earlier section crossing not excluded");
    before=out;
  }while(!flow.completed());
  return out;
}
V event_box(capd::MpIMap& vf,const V& pre,const I& duration,I& hitTime){
  I sym(-1,1),forward(0,duration.rightBound());V field=vf(pre),tube=pre;
  for(int i=0;i<4;i++)tube[i]=pre[i]+2*sym*duration*field[i]+sym*exact("1e-24");
  bool included=false;
  for(int pass=0;pass<24;pass++){
    field=vf(tube);V image=pre+forward*field;included=true;
    for(int i=0;i<4;i++)if(!(image[i].leftBound()>tube[i].leftBound() && image[i].rightBound()<tube[i].rightBound()))included=false;
    if(included)break;
    for(int i=0;i<4;i++)tube[i]=intervalHull(tube[i],pre[i]+2*sym*duration*field[i]+sym*exact("1e-24"));
  }
  if(!included)throw std::runtime_error("Picard inclusion failed");
  pos(pre[1],"pre-event z not positive");neg(field[1],"flowbox zdot not negative");
  neg(pre[1]+duration*field[1],"event not completed");
  hitTime=-pre[1]/field[1];
  if(!(hitTime.leftBound()>0 && hitTime.rightBound()<duration.rightBound()))throw std::runtime_error("event time outside flowbox");
  V hit=pre+hitTime*field;hit[1]=I(0);return hit;
}
struct Leg{V state;I time;int steps;};
Leg leg(capd::MpIMap& vf,const I& eta,double margin){
  auto set=initial_set(eta);I pretime=decimal(guide(midpoint(eta))-margin),duration=decimal(2*margin),local;
  pos(pretime,"negative guide time");int steps;
  V pre=fixed_flight(vf,set,pretime,steps),hit=event_box(vf,pre,duration,local);
  return {hit,pretime+local,steps};
}

struct Bounds{I input,g,A,S,etaPlus,A1,A2,T1,T2;};
Bounds certify(capd::MpIMap& vf,int index,int count){
  I left=rational(-24,25)+rational(7*index,200*count);
  I right=rational(-24,25)+rational(7*(index+1),200*count);
  I input(left.leftBound(),right.rightBound());double width=.035/count;
  Leg one=leg(vf,input,2.2*width+1e-7);
  neg(one.state[0],"first return x not negative");neg(one.state[2],"first return u not negative");neg(one.state[3],"first return v not negative");
  I A1=-one.state[0],etaPlus=-one.state[2]/sqr(one.state[0]);pos(etaPlus,"intermediate eta not positive");
  double spread=midpoint(diam(etaPlus));
  Leg two=leg(vf,etaPlus,3*spread+10*width+1e-5);
  pos(two.state[0],"second normalized return x not positive");neg(two.state[2],"second normalized return u not negative");neg(two.state[3],"second normalized return v not negative");
  I A2=two.state[0],A=A1*A2,g=two.state[2]/sqr(two.state[0]),S=one.time+two.time/A1;
  I window("-0.96","-0.925");
  if(!(g.leftBound()>window.leftBound() && g.rightBound()<window.rightBound()))throw std::runtime_error("image not inside fixed direction window");
  if(!(A.leftBound()>3 && A.rightBound()<4))throw std::runtime_error("amplitude target not proved");
  if(!(S.leftBound()>2 && S.rightBound()<3))throw std::runtime_error("cycle time target not proved");
  std::cout<<"cell="<<index<<"/"<<count<<" steps="<<one.steps<<"+"<<two.steps
    <<" input="<<input<<" etaPlus="<<etaPlus<<" g="<<g<<" A="<<A<<" S="<<S<<"\n";
  return {input,g,A,S,etaPlus,A1,A2,one.time,two.time};
}
int main(){
  try{
    capd::MpFloat::setDefaultPrecision(160);capd::MpFloat::setDefaultRndMode(capd::MpFloat::RoundNearest);
    std::cout<<std::setprecision(32);
    std::cout<<"NEW079 single bounded interval-cover run; no 078 flight is run.\n"
      <<"window=[-0.96,-0.925]; frozen eta2=[-0.929875,-0.929824] is inside.\n"
      <<"CAPD commit=37057e5899bccaa6cd5701057b7e6ea5e232ef8b; MpInterval160; order22; tolerance1e-24.\n"
      <<"Initial section x=1,z=0,u=eta,v=+sqrt(eta^2+kappa/2), exact H=J=0.\n"
      <<"Leg1: x<0,u<0,v<0. Normalize by simultaneous x,z reflection and scale |x|.\n"
      <<"Leg2 normalized: x>0,u<0,v<0. Actual two-port output has x<0,u>0,v>0.\n";
    capd::MpIMap vf("var:x,z,u,v,mu,kap;fun:u,v,-kap*x^3+18*mu^2*x*z^2,3*mu^2*z^3-18*mu^2*x^2*z,0,0;");
    struct Cell{int i,n;};std::vector<Cell> queue;for(int i=127;i>=0;i--)queue.push_back({i,128});
    bool first=true;Bounds united;
    while(!queue.empty()){
      Cell c=queue.back();queue.pop_back();attempts++;
      if(attempts>2048 || totalSteps>250000)throw std::runtime_error("global interval-cover budget reached");
      try{
        Bounds b=certify(vf,c.i,c.n);leaves++;
        if(first){united=b;first=false;}else{
          united.input=intervalHull(united.input,b.input);united.g=intervalHull(united.g,b.g);united.A=intervalHull(united.A,b.A);united.S=intervalHull(united.S,b.S);
          united.etaPlus=intervalHull(united.etaPlus,b.etaPlus);united.A1=intervalHull(united.A1,b.A1);united.A2=intervalHull(united.A2,b.A2);
          united.T1=intervalHull(united.T1,b.T1);united.T2=intervalHull(united.T2,b.T2);
        }
        if(leaves%16==0){std::cerr<<"certified leaves="<<leaves<<" attempts="<<attempts<<" validated steps="<<totalSteps<<" pending="<<queue.size()<<"\n";std::cout.flush();}
      }catch(const std::exception& e){
        std::cerr<<"refine cell="<<c.i<<"/"<<c.n<<" reason="<<e.what()<<"\n";
        if(c.n>=4096 || totalSteps>250000)throw;
        queue.push_back({2*c.i+1,2*c.n});queue.push_back({2*c.i,2*c.n});
      }
    }
    std::cout<<"SUMMARY leaves="<<leaves<<" attempts="<<attempts<<" validated_steps="<<totalSteps<<"\n"
      <<"input_cover="<<united.input<<"\nintermediate_eta="<<united.etaPlus<<"\nimage_g="<<united.g<<"\n"
      <<"amplitude_A="<<united.A<<"\ncycle_time_S="<<united.S<<"\n"
      <<"direction_derivative="<<I(1)/(united.A*sqr(united.A))<<"\n"
      <<"first_amplitude="<<united.A1<<"\nsecond_amplitude="<<united.A2<<"\n"
      <<"first_flight_time="<<united.T1<<"\nsecond_normalized_flight_time="<<united.T2<<"\n"
      <<"CERTIFIED: entire fixed I maps strictly into I; 3<A<4; 2<S<3; all events transverse with no skipped cubic zero.\n";
    return 0;
  }catch(const std::exception& e){std::cerr<<"FAIL: "<<e.what()<<"\n";return 1;}
}
