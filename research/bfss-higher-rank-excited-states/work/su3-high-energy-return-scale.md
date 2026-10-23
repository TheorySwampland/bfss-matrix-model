# SU(3) high energy return scale

Date: 2026-10-23. Batch: 082. The actual regular charge coefficients give a high-energy physical packet whose charge error is \(O(R^{-1})\), uniformly when its support radius satisfies \(R\ge M\) and its central energy is \(3M/4\). The sharper estimate uses the slow derivative coefficient of order \(R^{-3/2}\); the coarser charge graph estimate would lose an extra factor \(\sqrt M\).

Applied to the accepted complete point-state capture, this packet forces any passing full local resolvent norm test to use physical imaginary part \(O(M^{-31/2})\), or any passing full-band residence test to use physical time \(\Omega(M^{31/2})\). In the exact core scaling \(h=M^{-3/4}\), the corresponding relative height is \(O(h^{22})\) and core time is \(\Omega(h^{-21})\). These are actual operator lower bounds from physical test vectors. No radiation completeness or hypothetical eigenstate is assumed.

The same estimate gives a scale-dependent necessary condition at any radius \(R\ge M\). At the smaller exterior scale \(R\asymp M\), a hypothetical capture margin \(\kappa\) would instead require relative height \(O(\kappa h^2)\) and core time \(\Omega(h^{-1}/\kappa)\). Thus the large radius of the current point capture, rather than energy normalization alone, creates most of the additional loss.

The research [entry](../ENTRY.md) was read in full. Inputs are the accepted [numerical physical capture](su3-numerical-physical-capture.md), [charge-orbit finite propagation](charge-orbit-finite-propagation-capture.md), the coefficient formula in [numerical regular charge graph](su3-numerical-regular-charge-graph.md), and the exact positive operator tests in [finite-height return observation](su3-finite-height-return-observation.md). None of their unchanged cover, capture or coefficient calculations is rerun. The concluding dyadic criterion concerns all sufficiently high energies; its strict upper bound remains unproved.

## Complete capture at a growing energy

Let \(H=H_3^{\rm phys}\), \(M\ge1\), and \(I_M=[M/2,M]\). Put \(p_M=1+M\). The accepted current constants are

\[
K_M=2^{6000}p_M^4,
\qquad R_*(M)=2^{6010}p_M^4,
\qquad
\kappa_{\rm orb}(M)
=\frac{11}{2\bigl(11+4K_MR_*(M)^2\bigr)}.
\tag{1}
\]

The complete charge-orbit conversion preserves this mass constant and adds only \(8\pi/\sqrt M\) to the observation radius \(16R_*\) on \(I_M\). Consequently the following simpler exact choices are admissible:

\[
\boxed{
R_M=2^{6015}p_M^4,
\qquad
\kappa_M=2^{-18022}p_M^{-12},
\qquad
H\psi=\lambda\psi,\quad\lambda\in I_M
\Longrightarrow
\|\mathbf1_{B_{R_M}}\psi\|^2\ge\kappa_M\|\psi\|^2.
}
\tag{2}
\]

Indeed \(16R_*+8\pi/\sqrt M<R_M\), and, with \(D=4K_MR_*^2=2^{18022}p_M^{12}\),

\[
\frac{11}{2(11+D)}\ge\frac1D
\]

because \(9D\ge22\). Passing from the inhomogeneous radius to the displayed Euclidean ball can only enlarge the observation. At \(M=1\), (2) recovers \(R_1=2^{6019}\) and \(\kappa_1=2^{-18034}\).

The observation is the full physical position projection. Its capture statement includes every ordinary type, both fermion parities, the complete charge orbit and every child channel. Formula (2) is an energy-dependent consequence of the accepted current, not a new optimized radius bound.

## A sharper high energy charge packet

Fix for the moment any

\[
R\ge\max\{2^{68},M\},
\qquad E_0=3M/4,
\qquad q_0=\sqrt{E_0}.
\tag{3}
\]

There is a unit actual gauge-singlet vector \(u_{M,R}\in D(Q)\), for one original self-adjoint physical charge \(Q\) with \(Q^2=H\), such that

\[
\boxed{
\mathbf1_{B_R}u_{M,R}=u_{M,R},
\qquad
\|(Q-q_0)u_{M,R}\|\le\varepsilon_R,
\qquad \varepsilon_R=2^{28}/R.
}
\tag{4}
\]

To obtain the uniform energy dependence, retain the actual coefficient formula of the accepted regular lift rather than just its final graph norm. In a regular Cartan cube of side \(\ell=R/64\), centered at \(|A_*|=R/2\), one has

\[
R/4<r=|A|<3R/4,
\qquad m\ge r/4\ge R/16.
\tag{5}
\]

The exact gauge-equivariant lift \(J\) has fast support \(|Y|\le3/4\). The cube and its nonidentity Weyl images are disjoint, and the reconstructed support is strictly inside \(B_R\). The associated-bundle normalization makes \(J\) an isometry on this coefficient space.

The charge error has the actual form

\[
QJ-JS_f=\sum_{j=1}^{18}a_jp_{A_j}+a_0,
\tag{6}
\]

where the previously established coefficient bounds give, at the regularity ratio \(1/4\),

\[
\left(\sum_j\|a_j\|_{\rm fast}^2\right)^{1/2}
\le2^8m^{-3/2}\le2^{14}R^{-3/2},
\qquad
\|a_0\|_{\rm fast}\le2^{20}(1/4)^{-2}r^{-1}
\le2^{26}R^{-1}.
\tag{7}
\]

These rows already include the true-normal kinetic coefficient, density, Gauss term, normal connection, complete fermion multiplier and the specified fast cutoff. Their use does not discard a second charge current or replace the actual charge by a free operator.

Let \(b\) be the normalized real product of the first Dirichlet sine modes on the cube. Choose \(|p|=\sqrt{2E_0}\) and a unit slow Clifford vector \(v_p\) with \(S_f(p)v_p=q_0v_p\), and set

\[
f(A)=b(A)e^{ip\cdot A}v_p,
\qquad u_{M,R}=Jf.
\tag{8}
\]

Zero extension puts \(f\) in the complete first-order form domain. The exact free charge identities give

\[
\|(S_f-q_0)f\|=3\pi/\ell<2^{10}/R,
\qquad
\|\nabla_Af\|^2=2E_0+18\pi^2/\ell^2<4M.
\tag{9}
\]

Combining (6)--(9),

\[
\begin{aligned}
\|(Q-q_0)u_{M,R}\|
&\le2^{10}R^{-1}
+2^{15}\sqrt M R^{-3/2}+2^{26}R^{-1}\\
&<2^{28}R^{-1},
\end{aligned}
\tag{10}
\]

where \(R\ge M\) is used only in the last line. The annular onset in the accepted coefficient theorem is satisfied by \(R\ge2^{68}\).

This is the new high-energy coefficient consequence. Using only \(\|QJ-JS_f\|\lesssim R^{-1}\|f\|_{\mathcal V_f}\) would instead give \(O(\sqrt M/R)\). The additional inverse square root in the actual derivative coefficient removes that artificial energy factor on this family. No strong \(L^2\) bound on \((H-E_0)u_{M,R}\) is inferred from (10).

## Full resolvent and residence cost

Suppose an observation \(\chi_R=\mathbf1_{B_R}\) has any established point-state capture margin \(0<\kappa<3/8\) on \(I_M\). Its exact full-resolvent test is

\[
\mathcal B_{M,R,\zeta}(\lambda)
=\chi_R\frac{\zeta^2}{(H-\lambda)^2+\zeta^2}\chi_R,
\qquad
\sup_{\lambda\in I_M}\|\mathcal B_{M,R,\zeta}(\lambda)\|<\kappa.
\tag{11}
\]

The physical imaginary part is denoted \(\zeta\) to distinguish it from the relative height after energy dilation. As before, (11), if proved, excludes all point spectrum in \(I_M\).

The packet in (4) forces

\[
\boxed{
\zeta<\frac{160}{3\pi}\,\kappa\sqrt M\,\varepsilon_R
<2^{33}\frac{\kappa\sqrt M}{R}
}
\tag{12}
\]

for every passing test. For completeness, charge Chebyshev gives at least \(3/4\) spectral mass in \(|Q-q_0|\le2\varepsilon_R\), hence at least the same Hamiltonian mass in

\[
|H-E_0|\le\delta_{M,R},
\qquad \delta_{M,R}=5\sqrt M\,\varepsilon_R.
\tag{13}
\]

The interval \([E_0-2\delta_{M,R},E_0+2\delta_{M,R}]\) lies inside \(I_M\). At \(\zeta\ge\delta_{M,R}\), the expectation of (11) in the exactly supported vector is at least \(3/8\). At \(0<\zeta\le\delta_{M,R}\), averaging that expectation over the displayed interval gives

\[
\sup_{\lambda\in I_M}\|\mathcal B_{M,R,\zeta}(\lambda)\|
\ge\frac{3\pi}{32}\frac{\zeta}{\delta_{M,R}}.
\tag{14}
\]

The integral bound is the exact identity \(\int_{-\delta}^{\delta}\zeta^2/(s^2+\zeta^2)\,ds=2\zeta\arctan(\delta/\zeta)\ge\pi\zeta/2\). Equations (12)--(14) use the original spectral measure of \(Q\); no continuum completeness premise is needed.

For the time test let \(G_M=\mathbf1_{I_M}(H)\) and

\[
\mathcal M_{M,R,T}
=\frac1{2T}\int_{-T}^T
G_M e^{itH}\chi_R e^{-itH}G_M\,dt.
\tag{15}
\]

The same actual packet proves

\[
\boxed{
\|\mathcal M_{M,R,T}\|
\ge\frac34\min\left\{1,\frac1{32\sqrt M\,\varepsilon_R T}\right\}.
}
\tag{16}
\]

Here is the energy dependence explicitly. Set \(D=Q-q_0\). Functional calculus and (4) give

\[
\|(e^{-itH}-e^{-itE_0})u_{M,R}\|
\le\bigl(2\sqrt M|t|+\sqrt{2|t|}\bigr)\varepsilon_R.
\tag{17}
\]

Outside \(q^2\in I_M\), one has \(|q-q_0|>\sqrt M/8\). Thus the normalized vector \(v=G_Mu_{M,R}/\|G_Mu_{M,R}\|\) differs from \(u_{M,R}\) by at most \(16\varepsilon_R/\sqrt M\). For \(|t|\le(32\sqrt M\varepsilon_R)^{-1}\), (17) and \(\varepsilon_R/\sqrt M\le2^{-10}\) imply \(\|\chi_Re^{-itH}v\|\ge7/8\). Inserting this physical band vector in (15) proves (16). No second charge application is used in this argument.

A passing residence test \(\|\mathcal M_{M,R,T}\|<\kappa\) must consequently satisfy

\[
\boxed{
T>\frac3{128\kappa\sqrt M\varepsilon_R}
=\frac3{2^{35}}\frac{R}{\kappa\sqrt M}.
}
\tag{18}
\]

The factor \(R/\sqrt M\) is the macroscopic travel time at this kinetic energy. The additional inverse capture margin comes from asking a time average to fall below the guaranteed point mass. These are lower bounds on the tests themselves; they do not depend on how a resolvent or propagator might be computed.

## The current capture scale

Apply (12) and (18) with (2). Every passing family for the existing complete observation obeys

\[
\boxed{
\zeta_M<2^{-24004}\sqrt M\,(1+M)^{-16},
\qquad
T_M>2^{24003}\frac{(1+M)^{16}}{\sqrt M}.
}
\tag{19}
\]

The constants are conservative: \(160/(3\pi)<32\) and \(3>2\) suffice. At \(M=1\), these improve the previously recorded packet obstruction by forty-one binary powers, because (7) retains the sharper actual coefficient structure. The old bounds remain valid. More substantially, (19) exhibits the uniform high-energy powers

\[
\zeta_M=O(M^{-31/2}),
\qquad T_M=\Omega(M^{31/2})
\tag{20}
\]

as necessary conditions for the respective strict tests. No matching upper estimate is asserted.

The exact unitary dilation is

\[
X=M^{1/4}x,
\qquad h=M^{-3/4},
\qquad M^{-1}H\simeq P_h,
\qquad P_h=-\tfrac{h^2}{2}\Delta_x+V_4(x)+hV_F(x).
\tag{21}
\]

The original observation becomes a ball of radius

\[
\mathcal R_h=M^{-1/4}R_M\asymp M^{15/4}=h^{-5},
\qquad\kappa_M\asymp M^{-12}=h^{16}.
\tag{22}
\]

The relative height is \(\eta_M=\zeta_M/M\). Physical Schrödinger time \(t\) corresponds to the core semiclassical time \(\tau=M^{1/4}t\), since \(e^{-itH}\simeq e^{-i\tau P_h/h}\). Thus (19) becomes

\[
\boxed{
\eta_M=O(h^{22}),
\qquad \tau_M=\Omega(h^{-21}).
}
\tag{23}
\]

The scaled charge error of the actual packet is \(\varepsilon_R/\sqrt M=O(h^6)\), consistent with the spatial width \(h^{-5}\) and the kinetic factor \(h\). The Lorentz-kernel threshold multiplies this relative spectral width by the capture \(h^{16}\). This gives the exponent 22 directly, without treating \(hV_F\) as uniformly small at the remote observation radius. The complete actual charge coefficients, rather than an extrapolated compact-core symbol, supplied the packet comparison.

## A smaller radius would change the target

The general statements (12) and (18) separate radius from capture. If a new actual point-state theorem supplied capture \(\kappa(M)\) in radius \(R(M)\asymp M\), they would require only

\[
\zeta_M=O(\kappa(M)M^{-1/2}),
\qquad T_M=\Omega(M^{1/2}/\kappa(M)),
\]

or, in core units,

\[
\boxed{
\eta_M=O(\kappa(M)h^2),
\qquad \tau_M=\Omega(h^{-1}/\kappa(M)).
}
\tag{24}
\]

This scale agrees with two separate accepted facts in [high-energy radiation scale](high-energy-radiation-scale.md): the scalar-fast-vacuum exterior cannot begin at \(o(M)\), and a growing family of admitted child/relative angular channels has turning radius of order \(M\). Equation (24) does not prove capture at that radius, nor does either accepted exterior fact prove it. They identify a concrete geometric improvement that would substantially change the full resolvent target.

The actual packet used here occupies an all-singleton regular patch. It provides a lower bound for the complete observation but does not cover binary collisions, growing child angular actions or compact noncommuting trapping. A sufficient upper bound must include all of those alternatives. The separate [core quasimode resolvent obstruction](high-energy-core-resolvent-floor.md) records the independent compact-core restriction; its physical time scale must not be confused with the remote-packet scale in (18).

## A criterion with the required high energy quantifier

Fix \(M_0\ge1\) and put \(M_j=2^jM_0\), \(j\ge0\). The bands \([M_j/2,M_j]\) cover \([M_0/2,\infty)\). Let \(\chi_j=\mathbf1_{B_{R_{M_j}}}\). A family of actual upper estimates

\[
\boxed{
\forall j\ge0\quad\exists\zeta_j>0:
\quad
\sup_{\lambda\in[M_j/2,M_j]}
\left\|\chi_j
\frac{\zeta_j^2}{(H-\lambda)^2+\zeta_j^2}
\chi_j\right\|<\kappa_{M_j}
}
\tag{25}
\]

would prove \(\sigma_p(H_3)\cap[M_0/2,\infty)=\varnothing\). That would be a negative resolution of the original all-rank assertion, because its rank-three positive point spectrum would be bounded above. One certified finite band, or any finite list of bands, does not supply (25).

A convenient stronger analytic target is a margin \(0<\delta<1\), independent of \(j\), with the left norm bounded by \((1-\delta)\kappa_{M_j}\). Neither the normalization by \(\kappa_{M_j}\) nor the choice of very small \(\zeta_j\) proves such a margin. The actual continuum lower bound (19) constrains the admissible heights before any upper bound can succeed.

Equivalently one could prove full-band local-return bounds. With \(G_j=\mathbf1_{[M_j/2,M_j]}(H)\), set

\[
b_j(t)=\|\chi_j e^{-itH}G_j\chi_j\|.
\tag{26}
\]

The exact \(TT^*\) estimate gives

\[
\|\mathcal M_{M_j,R_{M_j},T_j}\|
\le\frac1{2T_j}\int_{-2T_j}^{2T_j}b_j(t)\,dt.
\tag{27}
\]

Strict upper bounds below \(\kappa_{M_j}\) for every \(j\) would again exclude the entire high-energy tail. The original full \(G_j\) must appear: a reduced resolvent or return estimate after removing unknown point spectrum cannot establish the assertion. Complete fixed-rank child and fermion sectors must remain in the kernel estimate, even though only one regular packet was needed for the lower bound.

The derivative estimate in the finite-height note also explains the cost of one straightforward implementation. In relative energy \(e=\lambda/M_j\), its Lipschitz constant is at most \(3\sqrt3/(8\eta_j)\). A grid justified only by that bound and a fixed fraction of the capture margin needs spacing \(O(\kappa_{M_j}\eta_j)\). At the necessary scale in (23) this is \(O(h_j^{38})\). This is a requirement of that particular norm-interpolation certificate, not a lower bound on every analytic or numerical approach.

## Outcome

The new actual estimate is the energy-uniform regular charge packet (4), obtained from the complete coefficient formula (6)--(7). It produces a high-energy resolution and residence obstruction that remains valid without a Hamiltonian residual, a scattering theorem, or a child spectral truncation. The derived dyadic criterion (25) has the quantifier needed to bound the entire positive point spectrum at rank three.

No strict upper norm estimate in (25) or (27) has been established. The next useful advance must control the original full localized resolvent across the growing channel tower and core trapping, or improve the complete point-state capture radius with a usable margin. Energy normalization and removal of local mode enumeration alone supply neither result. The all-rank unbounded positive-point-spectrum assertion remains unresolved; the new deductions await independent review.
