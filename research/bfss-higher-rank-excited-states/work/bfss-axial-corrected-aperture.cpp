#include <algorithm>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include "capd/capdlib.h"
#include "capd/mpcapdlib.h"

using I = capd::MpInterval;
using V = capd::MpIVector;
I ex(const char* s) { return I(s, s); }
I hull(I x, I y) {
  return I(std::min(x.leftBound(), y.leftBound()),
           std::max(x.rightBound(), y.rightBound()));
}
V hull(V x, const V& y) {
  for (int j = 0; j < x.dimension(); ++j) x[j] = hull(x[j], y[j]);
  return x;
}
I radius2(const V& x) { return 4*sqr(x[0])+sqr(x[1])+2*sqr(x[2]); }
I radius(const V& x) { return sqrt(radius2(x)); }
I flux(const V& x) { return 4*x[0]*x[3]+x[1]*x[4]+2*x[2]*x[5]; }
I energy(const V& x) {
  return 2*sqr(x[3])+sqr(x[4])/2+sqr(x[5])
    +sqr(sqr(x[0])-sqr(x[1])/2)+2*sqr(x[2])*(sqr(x[0])+sqr(x[1]));
}
I section_energy(I r, I s, I b, I ps, I pb) {
  return 3*sqr(sqr(r))+r*s*s*s/(2*sqrt(I(3)))+sqr(sqr(s))/16
    +sqr(r)*sqr(b)-5*r*s*sqr(b)/sqrt(I(3))+7*sqr(s)*sqr(b)/12
    +sqr(sqr(b))/4+(sqr(ps)+sqr(pb))/2;
}

int main() {
  try {
    capd::MpFloat::setDefaultPrecision(192);
    capd::MpFloat::setDefaultRndMode(capd::MpFloat::RoundNearest);
    std::cout << std::setprecision(55);
    // These are outward decimal boxes for accepted batch086 enclosures.
    I mu("0.45694658103453", "0.45694658104547");
    I kappa("0.72660243393742", "0.72660243394258");
    I alpha("0.57906277827066090160356890946363535022983",
            "0.57906277827066090160356890946363535022985");
    I sigma("0.0882423678230107520017705443336624432",
            "0.0882423678230107520017705443336624434");
    I rho("0.1092332175462", "0.1092332176538");
    I A=I(1)/sqrt(sqrt(I(3))), delta=I(1)/16, eta=-I(93)/100;
    I beta=5/sqrt(I(3)), Ps=eta*sqr(delta);
    I Pc=-sqrt((sqr(eta)+kappa/2)/mu)*sqr(delta);
    I s0=delta+alpha*sqr(delta)/A+sigma*delta*delta*delta/sqr(A);
    I ps0=Ps/(1+2*alpha*delta/A+3*sigma*sqr(delta)/sqr(A));
    I pb0=Pc/(1+beta*delta/A+rho*sqr(delta)/sqr(A));
    I aperture=ex("1e-10"), d=I(-1,1)*aperture;
    I s=s0+d, b=d, ps=ps0+d, pb=pb0+d;
    I r("0.7598", "0.7599");
    for (int iteration=0; iteration<12; ++iteration) {
      I m(r.mid());
      I derivative=12*r*r*r+s*s*s/(2*sqrt(I(3)))
        +2*r*sqr(b)-5*s*sqr(b)/sqrt(I(3));
      if (!(derivative.leftBound()>0)) throw std::runtime_error("radial derivative");
      I next=m-(section_energy(m,s,b,ps,pb)-1)/derivative;
      auto lo=std::max(r.leftBound(),next.leftBound());
      auto hi=std::min(r.rightBound(),next.rightBound());
      if (!(lo<hi)) throw std::runtime_error("empty radial interval");
      r=I(lo,hi);
    }
    // A strict surrounding bracket proves existence for every section input;
    // interval Newton above then encloses each unique root.
    I rleft=ex("0.7598"), rright=ex("0.7599");
    if (!(section_energy(rleft,s,b,ps,pb).rightBound()<1
       && section_energy(rright,s,b,ps,pb).leftBound()>1))
      throw std::runtime_error("radial existence bracket");
    V initial(6);
    initial[0]=r+s/sqrt(I(12)); initial[1]=b; initial[2]=r-2*s/sqrt(I(12));
    initial[3]=ps/sqrt(I(12)); initial[4]=pb; initial[5]=-2*ps/sqrt(I(12));
    std::cout << "target=new cubic-corrected physical canonical section aperture\n"
      << "precision_bits=192 order=22 aperture=" << aperture << "\n"
      << "mu=" << mu << "\nkappa=" << kappa << "\nalpha=" << alpha
      << "\nsigma=" << sigma << "\nrho=" << rho << "\n"
      << "s0=" << s0 << "\nps0=" << ps0 << "\npb0=" << pb0
      << "\nradial_root=" << r << "\ninitial_box=" << initial
      << "\ninitial_product_box_energy=" << energy(initial) << "\n";
    capd::MpIMap vf("var:a,b,c,va,vb,vc;fun:va,vb,vc,"
      "-a*(a*a+c*c-b*b/2),b*(2*a*a-b*b-4*c*c),-2*c*(a*a+b*b);");
    capd::MpIOdeSolver solver(vf,22,capd::dynsys::ILastTermsStepControl(1,1e-25));
    solver.setAbsoluteTolerance(1e-29); solver.setRelativeTolerance(1e-29);
    solver.setMaxStep(ex("0.01"));
    capd::MpITimeMap flow(solver); flow.stopAfterStep(true);
    capd::MpC0Rect2Set set(initial); set.onoffReorganization(true);
    I time_limit(128), before_time(0), last_below_time(0), last_above_time(0);
    I max_radius=radius(initial), min_out_flux(0), max_in_flux(0);
    V last_below=initial, last_above=initial, outward_hull=initial, inward_hull=initial;
    bool outside=false, returned=false, crossing_active=false;
    int steps=0;
    do {
      before_time=set.getCurrentTime();
      V end=flow(time_limit,set), tube=set.getLastEnclosure();
      ++steps;
      I now=set.getCurrentTime(), r2=radius2(end), tube_r=radius(tube);
      max_radius=hull(max_radius,tube_r);
      if (!outside) {
        if (r2.rightBound()<9) {
          last_below_time=now; last_below=end; crossing_active=false;
        } else {
          if (!crossing_active) { outward_hull=tube; min_out_flux=flux(tube); }
          else { outward_hull=hull(outward_hull,tube); min_out_flux=hull(min_out_flux,flux(tube)); }
          crossing_active=true;
          if (r2.leftBound()>9) {
            if (!(min_out_flux.leftBound()>0)) throw std::runtime_error("nontransverse outward bracket");
            outside=true; crossing_active=false; last_above_time=now; last_above=end;
            std::cout << "outward_time=" << hull(last_below_time,now)
              << "\noutward_before_radius=" << radius(last_below)
              << "\noutward_after_radius=" << radius(end)
              << "\noutward_flux=" << min_out_flux
              << "\noutward_event_enclosure=" << outward_hull << "\n";
          }
        }
      } else {
        if (r2.leftBound()>9) {
          last_above_time=now; last_above=end; crossing_active=false;
        } else {
          if (!crossing_active) { inward_hull=tube; max_in_flux=flux(tube); }
          else { inward_hull=hull(inward_hull,tube); max_in_flux=hull(max_in_flux,flux(tube)); }
          crossing_active=true;
          if (r2.rightBound()<9) {
            if (!(max_in_flux.rightBound()<0)) throw std::runtime_error("nontransverse inward bracket");
            returned=true;
            std::cout << "inward_time=" << hull(last_above_time,now)
              << "\ninward_before_radius=" << radius(last_above)
              << "\ninward_after_radius=" << radius(end)
              << "\ninward_flux=" << max_in_flux
              << "\ninward_event_enclosure=" << inward_hull << "\n";
            break;
          }
        }
      }
      if (steps%1000==0) std::cerr << "step=" << steps << " time=" << now << " R=" << radius(end) << "\n";
      if (steps>50000) throw std::runtime_error("step limit");
      if (tube_r.rightBound()>20) throw std::runtime_error("radius/width limit");
    } while (!flow.completed());
    std::cout << "completed=" << returned << "\nsteps=" << steps
      << "\nfull_time_radius_enclosure=" << max_radius << "\n";
    return returned ? 0 : 2;
  } catch (const std::exception& error) {
    std::cerr << "FAIL: " << error.what() << "\n"; return 1;
  }
}
