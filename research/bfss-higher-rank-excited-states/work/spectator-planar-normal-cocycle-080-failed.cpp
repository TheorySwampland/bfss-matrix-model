#include <iostream>
#include <iomanip>
#include <sstream>
#include <stdexcept>
#include <array>
#include <vector>
#include <string>
#include <cmath>
#include <chrono>
#include <sys/resource.h>
#include "capd/capdlib.h"
#include "capd/mpcapdlib.h"

using I=capd::MpInterval;
using V=capd::MpIVector;
using M=capd::MpIMatrix;
constexpr int DIM=54;
constexpr int NS=8;
constexpr int COUPLED=38;
const char* label[NS]={"b0","b1","b2","s2","c1","c0","aE","a0"};
long totalSteps=0;
auto started=std::chrono::steady_clock::now();

I exact(const char* x){return I(x,x);}
I rational(int a,int b){return I(a)/I(b);}
I decimal(double x){
  std::ostringstream s;s<<std::fixed<<std::setprecision(17)<<x;
  return exact(s.str().c_str());
}
double midpoint(const I& x){return capd::TypeTraits<I>::_double(x.mid());}
double width(const I& x){return midpoint(diam(x));}
void positive(const I& x,const char* message){if(!(x.leftBound()>0))throw std::runtime_error(message);}
void negative(const I& x,const char* message){if(!(x.rightBound()<0))throw std::runtime_error(message);}
void budget(){
  auto seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count();
  if(totalSteps>10000 || seconds>2700)throw std::runtime_error("declared 10000-step/2700-second budget exceeded");
}

// This double-precision guide only chooses a point and rational event windows.
// Every accepted root enclosure and Jacobi entry comes from interval propagation.
using D=std::array<double,4>;
D guide_rhs(const D& q){
  constexpr double mu=.4569465810444636,kap=.7266024339384262;
  return {q[2],q[3],-kap*q[0]*q[0]*q[0]+18*mu*mu*q[0]*q[1]*q[1],
    3*mu*mu*q[1]*q[1]*q[1]-18*mu*mu*q[0]*q[0]*q[1]};
}
D rk4(D q,double h){
  D a=guide_rhs(q),r;
  for(int i=0;i<4;i++)r[i]=q[i]+h*a[i]/2;
  D b=guide_rhs(r);
  for(int i=0;i<4;i++)r[i]=q[i]+h*b[i]/2;
  D c=guide_rhs(r);
  for(int i=0;i<4;i++)r[i]=q[i]+h*c[i];
  D d=guide_rhs(r);
  for(int i=0;i<4;i++)q[i]+=h*(a[i]+2*b[i]+2*c[i]+d[i])/6;
  return q;
}
struct Guide{double first,second,g;};
Guide guide(double eta){
  constexpr double kap=.7266024339384262,h=.0001;
  D q{1,0,eta,std::sqrt(eta*eta+kap/2)};
  double time=0,first=0;int crossings=0;
  for(int n=0;n<100000;n++){
    D next=rk4(q,h);
    bool cross=(crossings==0 && n>0 && q[1]>0 && next[1]<=0)
      ||(crossings==1 && q[1]<0 && next[1]>=0);
    if(cross){
      double lo=0,hi=h;
      for(int j=0;j<38;j++){
        double mid=(lo+hi)/2;double z=rk4(q,mid)[1];
        if((crossings==0 && z>0)||(crossings==1 && z<0))lo=mid;else hi=mid;
      }
      double local=(lo+hi)/2;D hit=rk4(q,local);crossings++;
      if(crossings==1)first=time+local;
      else return {first,time+local,-hit[2]/(hit[0]*hit[0])};
    }
    q=next;time+=h;
  }
  throw std::runtime_error("floating target guide exceeded 100000 steps");
}

std::string name(int n){return "j"+std::to_string(n);}
std::string field_string(){
  std::vector<std::string> f={"u","v","-kap*x^3+18*mu^2*x*z^2", "3*mu^2*z^3-18*mu^2*x^2*z","0","0"};
  const std::string l[NS]={
    "(-kap*x^2+6*mu^2*z^2/5)",
    "(-(1/6+3*kap/8)*x^2+3*mu^2*z^2/5)",
    "(-2*x^2/3-6*mu^2*z^2/5)",
    "(-kap*x^2)",
    "(-(18*mu^2*x^2+3*mu^2*z^2)/5)",
    "(-(36*mu^2*x^2+12*mu^2*z^2)/5)",
    "(-6*mu^2*z^2/35)",
    "(-24*mu^2*z^2/35)"};
  for(int j=0;j<NS;j++){
    int k=6+4*j;
    f.push_back(name(k+2));f.push_back(name(k+3));
    f.push_back(l[j]+"*"+name(k));f.push_back(l[j]+"*"+name(k+1));
  }
  for(int row=0;row<4;row++)for(int col=0;col<4;col++){
    if(row<2)f.push_back(name(COUPLED+4*(row+2)+col));
    if(row==2)f.push_back("(-kap*x^2+9*mu^2*z^2)*"+name(COUPLED+col)+"+9*mu^2*x*z*"+name(COUPLED+4+col));
    if(row==3)f.push_back("-18*mu^2*x*z*"+name(COUPLED+col)+"+3*mu^2*z^2*"+name(COUPLED+4+col));
  }
  if(f.size()!=DIM)throw std::runtime_error("wrong augmented dimension");
  std::string s="var:x,z,u,v,mu,kap";
  for(int i=6;i<DIM;i++)s+=","+name(i);
  s+=";fun:";
  for(int i=0;i<DIM;i++){if(i)s+=",";s+=f[i];}
  return s+";";
}

capd::MpC0Rect2Set initial_set(const I& eta){
  V box(3);box[0]=eta;
  box[1]=I("0.4569465810434636","0.4569465810454636");
  box[2]=I("0.7266024339374262","0.7266024339394262");
  V center(3),radius(3);
  for(int i=0;i<3;i++){center[i]=box[i].mid();radius[i]=box[i]-center[i];}
  std::string init="var:eta,mu,kap;fun:1,0,eta,sqrt(eta^2+kap/2),mu,kap";
  for(int j=0;j<NS;j++)init+=",1,0,0,1";
  for(int r=0;r<4;r++)for(int c=0;c<4;c++)init+=(r==c?",1":",0");
  init+=";";
  capd::MpIMap initial(init);
  V x0=initial(center);M J0=initial.derivative(center),Jbox=initial.derivative(box);
  V rem=(Jbox-J0)*radius,r0(DIM);M C(DIM,DIM);
  for(int j=0;j<3;j++){
    r0[j]=radius[j];for(int i=0;i<DIM;i++)C(i+1,j+1)=J0(i+1,j+1);
  }
  capd::MpC0Rect2Set set(x0,C,r0,rem);set.onoffReorganization(true);return set;
}

V advance(capd::MpITimeMap& flow,capd::MpC0Rect2Set& set,const I& target,int side){
  V before=V(set),out(DIM);int steps=0;
  do{
    out=flow(target,set);steps++;totalSteps++;budget();
    if(steps>4000)throw std::runtime_error("one-stage step cap exceeded");
    if(side){
      V enc=set.getLastEnclosure();
      bool whole=(side>0?enc[1].leftBound()>0:enc[1].rightBound()<0);
      bool monotone=enc[3].leftBound()>0||enc[3].rightBound()<0;
      bool endpoints=(side>0?before[1].leftBound()>=0&&out[1].leftBound()>0:
        before[1].rightBound()<=0&&out[1].rightBound()<0);
      if(!(whole||(monotone&&endpoints)))throw std::runtime_error("unexcluded earlier cubic crossing");
    }
    before=out;
    if(totalSteps%25==0){
      std::cerr<<"validated_steps="<<totalSteps<<" time="<<set.getCurrentTime()<<"\n";
      std::cout.flush();
    }
  }while(!flow.completed());
  return out;
}

struct Event{V hit;I local;};
Event event(capd::MpIMap& vf,const V& pre,const I& duration,int incomingSide){
  I sym(-1,1),forward(0,duration.rightBound());V field=vf(pre),tube=pre;
  for(int i=0;i<DIM;i++)if(i!=4&&i!=5)
    tube[i]=pre[i]+2*sym*duration*field[i]+sym*exact("1e-30");
  bool included=false;
  for(int pass=0;pass<32;pass++){
    field=vf(tube);V image=pre+forward*field;included=true;
    for(int i=0;i<DIM;i++)if(i!=4&&i!=5)
      if(!(image[i].leftBound()>tube[i].leftBound()&&image[i].rightBound()<tube[i].rightBound()))included=false;
    if(included)break;
    for(int i=0;i<DIM;i++)if(i!=4&&i!=5)
      tube[i]=intervalHull(tube[i],pre[i]+2*sym*duration*field[i]+sym*exact("1e-30"));
  }
  if(!included)throw std::runtime_error("augmented Picard inclusion failed");
  if(incomingSide>0){
    positive(pre[1],"first pre-event z not positive");
    negative(field[1],"first event velocity not negative");
    negative(pre[1]+duration*field[1],"first event not completed");
  }else{
    negative(pre[1],"second pre-event z not negative");
    positive(field[1],"second event velocity not positive");
    positive(pre[1]+duration*field[1],"second event not completed");
  }
  I local=-pre[1]/field[1];
  if(!(local.leftBound()>0&&local.rightBound()<duration.rightBound()))throw std::runtime_error("event time outside augmented flowbox");
  V hit=pre+local*field;hit[1]=I(0);return {hit,local};
}

struct Flight{V state;I A,g,time;};
Flight flight(capd::MpIMap& vf,const I& eta,const char* phase){
  Guide gd=guide(midpoint(eta));
  double margin=std::max(1e-7,64*width(eta));
  if(margin>1e-3)throw std::runtime_error("declared narrow fixed-shape target exceeded");
  I pre1=decimal(gd.first-margin),post1=decimal(gd.first+margin),pre2=decimal(gd.second-margin);
  auto set=initial_set(eta);
  capd::MpIOdeSolver solver(vf,22,capd::dynsys::ILastTermsStepControl(1,1e-20));
  solver.setAbsoluteTolerance(1e-24);solver.setRelativeTolerance(1e-24);
  capd::MpITimeMap flow(solver);flow.stopAfterStep(true);
  std::cout<<"PHASE="<<phase<<" eta="<<eta<<" pre1="<<pre1<<" post1="<<post1<<" pre2="<<pre2<<" margin="<<decimal(margin)<<"\n";
  V p1=advance(flow,set,pre1,+1);
  Event first=event(vf,p1,post1-pre1,+1);
  negative(first.hit[0],"first event shear not negative");
  negative(first.hit[2],"first event shear velocity not negative");
  V after1=advance(flow,set,post1,0);
  negative(after1[1],"post-first-event cubic not negative");
  V p2=advance(flow,set,pre2,-1);
  Event second=event(vf,p2,decimal(2*margin),-1);
  negative(second.hit[0],"second event shear not negative");
  positive(second.hit[2],"second event shear velocity not positive");
  positive(second.hit[3],"second event cubic velocity not positive");
  I A=-second.hit[0],g=-second.hit[2]/sqr(second.hit[0]),time=pre2+second.local;
  std::cout<<"BASE phase="<<phase<<" A="<<A<<" g="<<g<<" time="<<time<<"\n";
  return {second.hit,A,g,time};
}

void print_matrix(const V& y,int offset,int size,const char* title){
  std::cout<<title<<"\n";
  for(int row=0;row<size;row++){
    for(int col=0;col<size;col++){if(col)std::cout<<" ";std::cout<<y[offset+size*row+col];}
    std::cout<<"\n";
  }
}

bool classify(const I& trace,const I& determinant,const char* title){
  I threshold=I(1)+determinant;
  I maximum=sqrt(sqr(trace));
  I stableMargin=threshold-maximum;
  I unstableMargin=maximum-threshold;
  std::cout<<"SCHUR block="<<title<<" trace="<<trace<<" determinant="<<determinant<<" stable_margin="<<stableMargin;
  if(stableMargin.leftBound()>0)std::cout<<" classification=STRICT_NORMALIZED_CONTRACTION\n";
  else if(unstableMargin.leftBound()>0)std::cout<<" classification=GENUINE_NORMALIZED_EXPANSION expansion_margin="<<unstableMargin<<"\n";
  else {std::cout<<" classification=UNRESOLVED\n";return false;}
  return true;
}

int main(){
  try{
    capd::MpFloat::setDefaultPrecision(160);
    capd::MpFloat::setDefaultRndMode(capd::MpFloat::RoundNearest);
    std::cout<<std::setprecision(32);
    std::cout<<"NEW080: one bounded full normal target, eight scalar blocks and one coupled block; no079 certificate execution.\n"
      <<"Full mu=[0.4569465810434636,0.4569465810454636], kappa=[0.7266024339374262,0.7266024339394262].\n"
      <<"CAPD37057e5899bccaa6cd5701057b7e6ea5e232ef8b; MPFR160; Taylor22; tolerances1e-24; augmented_dimension54.\n"
      <<"Budget: one process; two augmented target passes; <=10000 validated steps; <=2700 seconds checked between steps.\n"
      <<"Pass1 gives a fixed-shape enclosure from its residual and frozen079 gprime<1/27. Pass2 encloses all Jacobi matrices over it.\n"
      <<"The scalar shear block and shear rows of coupled block receive full scalar P_s twist. Clifford not altered.\n";
    double center=-.94;
    for(int i=0;i<10;i++)center=guide(center).g;
    I point=decimal(center),window("-0.96","-0.925");
    if(!(point.leftBound()>window.leftBound()&&point.rightBound()<window.rightBound()))throw std::runtime_error("guide point outside accepted interval");
    capd::MpIMap vf(field_string());
    Flight probe=flight(vf,point,"CENTER_AUGMENTED_RESIDUAL");
    I residual=probe.g-point;
    I fixed=point+residual/(I(1)-I(0,1)/I(27));
    fixed=fixed+I(-1,1)*exact("1e-24");
    if(!(fixed.leftBound()>window.leftBound()&&fixed.rightBound()<window.rightBound())||width(fixed)>1e-6)
      throw std::runtime_error("fixed-shape enclosure not inside declared narrow target");
    std::cout<<"FIXED_SHAPE point="<<point<<" residual="<<residual<<" eta_star="<<fixed<<"\n";
    Flight final=flight(vf,fixed,"FIXED_SHAPE_JACOBI_BOX");
    I a=final.A,d=I(1)/(a*sqr(a));
    std::cout<<"FINAL eta_star="<<fixed<<" A_star="<<a<<" four_port_scale="<<sqr(a)<<" time_two_port="<<final.time<<" determinant_two_port="<<d<<"\n";
    int unresolved=0;
    for(int j=0;j<NS;j++){
      int off=6+4*j;print_matrix(final.state,off,2,label[j]);
      I trace=final.state[off]/a+final.state[off+3]/sqr(a);
      if(j==3)trace=-trace;
      if(!classify(trace,d,label[j]))unresolved++;
    }
    print_matrix(final.state,COUPLED,4,"coupled_raw_velocity_matrix");
    I coupledTrace=(-final.state[COUPLED]+final.state[COUPLED+5])/a
      +(-final.state[COUPLED+10]+final.state[COUPLED+15])/sqr(a);
    I reducedTrace=coupledTrace-I(1)-d;
    std::cout<<"COUPLED full_twisted_trace="<<coupledTrace<<" forced_factors=(lambda-1)(lambda-A^-3) at true fixed shape only\n";
    if(!classify(reducedTrace,d,"coupled_physical_quotient"))unresolved++;
    struct rusage usage{};getrusage(RUSAGE_SELF,&usage);
    double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count();
    std::cout<<"SUMMARY validated_steps="<<totalSteps<<" elapsed_seconds="<<elapsed<<" maxrss_bytes_macos="<<usage.ru_maxrss<<" unresolved_blocks="<<unresolved<<"\n";
    if(unresolved)throw std::runtime_error("some block decisions unresolved; all final matrices retained");
    std::cout<<"CERTIFIED: all nine physical block decisions are strict, uniformly over the full parameter and true fixed-shape enclosure.\n";
    return 0;
  }catch(const std::exception& e){std::cerr<<"FAIL: "<<e.what()<<"\n";return 1;}
}
