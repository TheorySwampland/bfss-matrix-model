# Stationary competing-history geometry

Date: 2026-10-16. Batch: 045. Status: actual principal-flow separation of the early higher-pair detector from the unswitched triangle, long-pair and one-switch middle histories. The complete same-phase double-pair internal coefficient is a different issue, treated in [the full contact contraction](stationary-full-contact-higher-pair-coefficient.md). The unit [ENTRY](../ENTRY.md) was read in full. No unchanged certificate was rerun.

## Ray convention

Use the actual zero-angular-momentum Hamiltonian and the fixed odd transverse profile of [the separated higher-pair geometry](stationary-separated-higher-pair-geometry.md). At the symmetric contact write \(a=A>0\), \(x=z=0\), \(\dot a=\dot x=0\), and \(\dot z=w>0\). The physical ordinary sector is \(\Lambda=(6,6,6,0)\), \(C=-1\).

At \(x=0\), with \(r=(a^2+z^2)^{1/2}\), the potentials of the relevant occupations are

$$
V_T=2r+2a,\qquad V_D=4r,\qquad
V_M=2r+4a,\qquad V_{P_4}=8a .
\tag{1}
$$

The axial kinetic energy is \(p_a^2/4\), so \(\ddot a=-\partial_aV/2\). To leading order at large fixed \(w\), put \(\rho=wt/A\); then \(a=A+O(w^{-2})\), \(z=A\rho+O(w^{-2})\). Uniformly on a fixed interval of \(\rho\), the axial accelerations are

$$
\ddot a_T=-1-\frac1{\sqrt{1+\rho^2}},\quad
\ddot a_D=-\frac2{\sqrt{1+\rho^2}},\quad
\ddot a_M=-2-\frac1{\sqrt{1+\rho^2}},\quad
\ddot a_{P_4}=-4,
\tag{2}
$$

up to \(O(w^{-2})\). The symmetric equilateral event has \(\rho_*=\sqrt3+O(w^{-2})\). Write \(\ell=\operatorname{arsinh}\sqrt3\).

Choose an outgoing section just after both actual separated root-transfer events, with leading \(z/A=S\), where \(S>\sqrt3\) is fixed and sufficiently close to \(\sqrt3\). The desired path follows \(D\) to the event and \(P_4\) afterwards. The short \(M\) interval for a nonzero asymmetry is included by continuity; it disappears at the symmetric limiting ray.

## Direct triangle separation

Integrating (2), the desired \(D\)-then-\(P_4\) ray has outgoing axial velocity

$$
\dot a_{DP_4}
=\frac A w[-2\ell-4(S-\sqrt3)]+O(w^{-3}).
\tag{3}
$$

The unswitched triangle ray issued from the original source has

$$
\dot a_T=\frac A w[-S-\operatorname{arsinh}S]+O(w^{-3}).
$$

Their difference is therefore

$$
\boxed{
\dot a_T-\dot a_{DP_4}
=\frac A w\left[
2\ell-4\sqrt3+3S-\operatorname{arsinh}S
\right]+O(w^{-3}).
}
\tag{4}
$$

At \(S=\sqrt3\), the bracket is \(\ell-\sqrt3<0\). It remains bounded away from zero for the chosen early outgoing section. Matching the outgoing position instead of using the same leading \(A\) changes the incoming axial position by only \(O(w^{-2})\); its effect on (4) is \(O(w^{-3})\). Thus the covectors remain separated.

The direct principal resonance \(T=P_4\) requires \(r_{12}+r_{23}=3s\), with \(s=2a\). The two pair-transfer events have \(r_{12}=r_{23}=s\) in the symmetric limit, and hence \(r_{12}+r_{23}=2s\). The direct triangle-to-\(P_4\) resonance is later than the chosen early detector.

## Backward source mismatch

Propagate the same outgoing \(P_4\) covector backwards on the unswitched \(P_4\) branch. Integrating its acceleration in (2) and using (3) gives its axial velocity at the contact section:

$$
\boxed{
\dot a_{\mathrm{back},P_4}(0)
=\frac A w(4\sqrt3-2\ell)+O(w^{-3})>0.
}
\tag{5}
$$

Propagate instead backwards through one of the two middle occupations \(M=(0,2,2)\) or \((2,0,2)\), with only its final simple switch into \(P_4\). The analogous contact value is

$$
\boxed{
\dot a_{\mathrm{back},M}(0)
=\frac A w(2\sqrt3-\ell)+O(w^{-3})>0.
}
\tag{6}
$$

Both miss the original source covector \(\dot a(0)=0\). Equations (5)--(6) are statements about the complete characteristic covector, not an artificial occupation projection at the contact exit.

In the stationary construction the backward \(P_4\) field is continued to the actual incoming spatial section and does cross \(q=0\). Its own resonant contact cluster must therefore be retained. This does not remove the separation: all principal branches meeting at that contact share the same position and covector, including the nonzero axial component in (5). Across the shrinking contact window their bounded principal forces change that component by \(O(\rho)\), which is smaller than the fixed momentum gap once \(h\) is sufficiently small. The complete contact propagator, its correlated virtual dressing, and every outgoing branch of this local cluster consequently remain microlocally disjoint from the original \(p_a=0\) source. One must exclude this entire separated relation before estimating the norm of any remaining branch; no small contact-transition norm inside the reverse \(P_4\) cluster is assumed.

For sufficiently large fixed energy, choose the small, fixed, nonzero support of the odd \(C\)-profile as in the preceding geometry note. The actual force-induced event separation is nonzero there. Smooth dependence of Hamiltonian flow on the initial asymmetry preserves the strict momentum gaps in (4)--(6). The Weyl-reflected lobe exchanges the two short roots and satisfies the same conclusion.

## Analytic use

The phase-space separation permits the complete backward detector construction in [the stationary backward detector](stationary-full-backward-detector.md) to discard these competing canonical relations after microlocal localization, with arbitrary powers of \(h\) at fixed support and fixed energy. It does not discard the internal complement on the desired \(D\) relation: every such component has the same principal history and must be included in the finite Clifford contraction.

The accidental same-root four-quantum occupations have contact gaps \(\pm2\sqrt6\,C\). On the fixed lobes these gaps are bounded away from zero, as used in the backward-detector note. This gap is not uniform when the lobe separation tends to zero with \(h\); no such joint limit is claimed here.
