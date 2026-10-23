# Horizontal Duhamel remainder

A small soft horizontal contact controls the Hilbert–Schmidt norm of the remaining kinetic coefficient. To control the complete actual current, a further Gibbs estimate is needed for its combined kinetic and Yukawa Duhamel covariance. The full physical supercharge pairs with this remainder using its actual square \(H_0\), so an estimate with only logarithmic energy cost would preserve every positive mass power in the contact bound.

The [entry](../ENTRY.md) was reread in full. This note uses the [full-inertia cubic](full-inertia-fermionic-current.md), the [gauge-current bridge](gauge-current-supercharge-bridge.md), and the conditional geometric contact estimate in [regular branch horizontal contact](regular-branch-horizontal-contact.md). All KMS operations below involve physical operators; no scalar color coordinate or individual color momentum is treated as an observable on the singlet Hilbert space.

## Physical decomposition

Write \(\mathsf H_s=T+V+F+sW\), \(H=DB\), and assume that \(B\) is a smooth gauge-equivariant gradient with \(0\le H\le LI\). For \(a=R^2>0\), put

\[
A=A_X,\qquad
J=(A^*A+a)^{-1}A^*,\qquad
P_g=AJ,\qquad Q_h=I-P_g.
\tag{1}
\]

For a fixed spinor label \(\nu\), use

\[
c_{\nu,Ia}=\Gamma^I_{\nu\beta}\psi_\beta^a,
\qquad \zeta_\nu=B\cdot c_\nu,
\qquad \{c_{\nu,\mu},c_{\nu,\eta}\}=\delta_{\mu\eta}.
\tag{2}
\]

The same scalar contact argument does not estimate a momentum-weighted \(H^2\). Instead split the exact derivative as

\[
\nabla\zeta_\nu=Hc_\nu
=A(JHc_\nu)+Q_hHc_\nu.
\tag{3}
\]

Set \(\widetilde J=JH\) and let \(\widetilde K_\nu=K_\nu[\widetilde J]\) be the physical odd cubic associated with this equivariant real rectangular map. Since

\[
\|\widetilde J\|\le\frac{L}{2R},
\qquad
\|\widetilde K_\nu\|
\le\kappa\frac{L N^{3/2}}R,
\qquad \kappa=\frac9{4\sqrt2},
\tag{4}
\]

the exact Hermitian Gauss reduction gives

\[
\boxed{
[\mathsf H_s,\zeta_\nu]
=-\frac8N\widetilde K_\nu+\mathcal R_{h,\nu},
\qquad
\mathcal R_{h,\nu}
=-\frac i{2N}\sum_\mu
\{P_\mu,(Q_hHc_\nu)_\mu\}
+[F,\zeta_\nu].
}
\tag{5}
\]

Every derivative of \(J\), \(H\), and the moving gauge directions remains in the anticommutator. The two terms in \(\mathcal R_h\) are kept together. The scalar potentials commute with \(\zeta\).

The deterministic coefficient bound is

\[
\boxed{
\|Q_hH\|_{\mathrm{HS}}^2
=\operatorname{Tr}(HQ_h^2H)
\le\operatorname{Tr}(Q_hH^2)
\le L\operatorname{Tr}(Q_hH).
}
\tag{6}
\]

It uses \(0\le Q_h\le I\), \(H^2\le LH\), and trace positivity, without a commutation assumption. Equation (6) does not bound the thermal norm of the first-order operator in (5).

## Full-supercharge estimate

Use the ordinary positive Duhamel inner product

\[
(A,C)_{\mathrm D}
=\int_0^1\operatorname{Tr}
\bigl(\rho^{1-u}A^*\rho^uC\bigr)\,du,
\qquad \|A\|_{\mathrm D}^2=(A,A)_{\mathrm D}.
\tag{7}
\]

Define

\[
u_{\mathrm D,N}
=\frac1{16N^2}\sum_\nu\|Q_\nu\|_{\mathrm D}^2,
\qquad
\xi_{h,N}^2
=\frac1{16N}\sum_\nu\|\mathcal R_{h,\nu}\|_{\mathrm D}^2.
\tag{8}
\]

The full massless supercharges satisfy \(Q_\nu^2=H_0\) on physical singlets. The logarithmic mean is bounded by the arithmetic mean, so

\[
u_{\mathrm D,N}\le u_{0,N}:=\frac{\langle H_0\rangle}{N^2}.
\tag{9}
\]

Ordinary KMS, followed by Cauchy–Schwarz in the direct sum over spinors, gives the actual complete-current estimate

\[
\boxed{
|k_N(B)|
\le\beta\sqrt{u_{\mathrm D,N}}
\left(\frac{9\sqrt2\,L}{R}+\xi_{h,N}\right).
}
\tag{10}
\]

Indeed \(C_{B,\nu}=\sqrt N\zeta_\nu\), and the KMS pairing of \(i[Q_\nu,\zeta_\nu]\) is \(-i\beta([\mathsf H_s,\zeta_\nu],Q_\nu)_{\mathrm D}\). Equations (4)–(5) supply the first term in (10). This use of the full supercharge differs from a bound by the separate kinetic energy. For unbounded fields, the fixed-rank positive-mass cutoff argument applies before passing to the limit; alternatively the finite Duhamel norms in (8) are explicit domain hypotheses.

Let \(h_{N,R}(B)\) denote the complementary current after the original full-inertia gauge term is subtracted. The independent gauge-current estimate is mass integrable in its established scale window. Thus (10) also gives a sufficient estimate for the complete complementary current after adding that known gauge term. No separate contact, angular, or potential contribution has been removed.

## Physical quantum integration by parts

The relevant double commutator is a physical Majorana identity. For each \(\nu\), put

\[
L_{\nu,\mu}=-\frac i2[c_{\nu,\mu},\zeta_\nu].
\tag{11}
\]

Then \(\partial_\mu\zeta_\nu=(Hc_\nu)_\mu\), and the CAR give

\[
\sum_\mu(\partial_\mu\zeta_\nu)^2
=\frac12\operatorname{Tr}(H^2)I,
\qquad
[\zeta_\nu,\partial_\mu\zeta_\nu]
=-2i(HL_\nu)_\mu.
\tag{12}
\]

Expanding the commutator with \(T=P^2/(2N)\) therefore proves

\[
\boxed{
[\zeta_\nu,[\mathsf H_s,\zeta_\nu]]
=\frac{\operatorname{Tr}(H^2)}{2N}I
-\frac1N\sum_\mu\{P_\mu,(HL_\nu)_\mu\}
+[\zeta_\nu,[F,\zeta_\nu]].
}
\tag{13}
\]

In particular, the Clifford coefficient creates a first-order covariance term. Treating \(\zeta\) as a scalar position function would miss it.

Physical KMS supplies the exact positive identity

\[
\boxed{
\|[\mathsf H_s,\zeta_\nu]\|_{\mathrm D}^2
=\frac1\beta
\langle[\zeta_\nu,[\mathsf H_s,\zeta_\nu]]\rangle.
}
\tag{14}
\]

Only the complete expectation on the right has the sign asserted in (14). The three displayed terms in (13) do not separately have that sign.

There is an exact version for the horizontal remainder. Define

\[
\begin{aligned}
\widetilde g_N
&=\frac1{16N^2}\sum_\nu
\langle-8[\zeta_\nu,\widetilde K_\nu]\rangle,\\
\widetilde k_{2,N}
&=\frac1{16N^3}\sum_\nu
\|\widetilde K_\nu\|_{\mathrm D}^2
\le\frac{\kappa^2L^2}{R^2},\\
\mathcal A_N
&=\frac1{16N^2}\sum_{\nu,\mu}
\langle\{P_\mu,(HL_\nu)_\mu\}\rangle,\\
\mathcal F_N
&=\frac1{16N}\sum_\nu
\langle[\zeta_\nu,[F,\zeta_\nu]]\rangle.
\end{aligned}
\tag{15}
\]

The symbols \(\widetilde g_N\) and \(\widetilde k_{2,N}\) use \(\widetilde J=JH\), rather than the original \(J\). From (5), \(\mathcal R_h=[\mathsf H_s,\zeta]+8\widetilde K/N\). Its cross term is fixed by \(([\mathsf H_s,\zeta],\widetilde K)_{\mathrm D}=\beta^{-1}\langle[\zeta,\widetilde K]\rangle\). Consequently

\[
\boxed{
\xi_{h,N}^2
=\frac1\beta\left[
\frac{\langle\operatorname{Tr}(H^2)\rangle}{2N^2}
-\mathcal A_N+\mathcal F_N-2\widetilde g_N
\right]
+64\widetilde k_{2,N}.
}
\tag{16}
\]

This identity displays the exact Gibbs covariance that geometric contact control leaves open.

## Sufficient covariance condition

Set

\[
c_{h,N}=\frac{\langle\operatorname{Tr}(Q_hH)\rangle}{N^2},
\qquad
\mathcal C_{h,N}
=\frac{\langle\operatorname{Tr}(P_gH^2)\rangle}{2N^2}
-\mathcal A_N+\mathcal F_N-2\widetilde g_N.
\tag{17}
\]

Equation (16) becomes

\[
\boxed{
\xi_{h,N}^2
=\frac{\langle\operatorname{Tr}(Q_hH^2)\rangle}{2\beta N^2}
+\frac{\mathcal C_{h,N}}\beta
+64\widetilde k_{2,N}.
}
\tag{18}
\]

A concrete additional actual-Gibbs estimate sufficient for this route is the one-sided signed balance

\[
\boxed{
\mathcal C_{h,N}\le C_I\ell(s)^p c_{h,N}+\epsilon_N(s),
\qquad \ell(s)=\log(e/s),
}
\tag{19}
\]

where the allowed positive error is small in the required ordered limit. No absolute bound on each term in \(\mathcal C_h\) is requested. Equations (6), (18), and (19) imply

\[
\xi_{h,N}^2
\le\frac{L/2+C_I\ell(s)^p}{\beta}\,c_{h,N}
+\frac{\epsilon_N(s)}\beta
+\frac{162L^2}{R^2}.
\tag{20}
\]

This is a sufficient condition, not an established interacting Gibbs estimate. It explicitly retains the angular covariance, Yukawa covariance, and gauge completion from (15).

The signed projection defect can instead be retained exactly. Write \(d_{h,N}=N^{-2}\langle\operatorname{Tr}[Q_h(H-H^2)]\rangle\). Then (18) reads

\[
\xi_{h,N}^2
=\frac{c_{h,N}-d_{h,N}}{2\beta}
+\frac{\mathcal C_{h,N}}\beta
+64\widetilde k_{2,N}.
\tag{21}
\]

Thus a favorable negative \(H-H^2\) in a contact argument cannot be reused with the same sign in this kinetic square. A direct estimate of \(\mathcal C_h-d_h/2\), or the bounded-Hessian implication (20), must preserve the actual signed combination.

For example, suppose the candidate global contact estimate ultimately gives

\[
\limsup_{N\to\infty}c_{h,N}(s)
\le C_I s^\eta\ell(s)^q,
\qquad
\limsup_{N\to\infty}\epsilon_N(s)
\le C_I s^\eta\ell(s)^q,
\qquad \eta>0,
\tag{22}
\]

with fixed \(L\), \(R=s^{-\alpha}\), \(\alpha>0\), and the existing logarithmic bound on \(u_{0,N}\). Equations (10), (20) then give a mass-integrable rank-first envelope proportional to \((s^{\eta/2}+s^\alpha)\ell(s)^{q'}/s\). A rank-suppressed term may be retained before taking the first rank limit. By contrast, multiplying \(c_h\) by the existing bound \(t_N\lesssim s^{-1/2}\ell(s)^{1/2}\) would require \(\eta>1/2\). The currently available tiny distance exponent does not meet that stronger requirement.

## Free calibration

First take a free center model with no remaining gauge projection,

\[
\mathsf H_s=\frac{p^2}{2N}+\frac{N\omega^2|x|^2}{2},
\qquad Q=\frac{c\cdot p}{\sqrt N},
\qquad B=\Pi x,
\tag{23}
\]

where \(\Pi\) is a constant orthogonal projection of rank \(r\) in \(d\) coordinates, and the Clifford state is maximally mixed. The exact oscillator Duhamel covariance is

\[
(p_i,p_j)_{\mathrm D}=\frac N\beta\delta_{ij}.
\tag{24}
\]

Here \(P_g=0\), \(H=\Pi\), \(\mathcal R_h=-ic\cdot\Pi p/N\), and

\[
\xi_h^2=\frac{r}{2\beta N^2},\qquad
u_{\mathrm D}=\frac{d}{2\beta N^2},\qquad
k(B)=\frac{r}{2N^2}.
\tag{25}
\]

Thus the covariance scale needed in (20) is exact in this constant-frame calibration. Equal-time momentum covariance instead equals \(N\omega\coth(\beta\omega/2)/2\); it contains a heavy-frequency cost absent from (24). A nontrivial singlet projection can itself produce matrix-valued momentum current, so (23) is not asserted to describe the projected free matrix Gibbs state.

The advantage of keeping the kinetic and fermionic terms together is also visible in a genuinely supersymmetric oscillator. Let

\[
Q=\frac{\psi_1p}{\sqrt N}+\psi_2\sqrt N\,\omega x,
\qquad S=-i\psi_1\psi_2,
\qquad
\mathsf H=Q^2=\frac{p^2}{2N}+\frac{N\omega^2x^2}{2}+\omega S,
\tag{26}
\]

with \(\psi_i^2=1/2\). For \(\zeta=\psi_1x\),

\[
\begin{aligned}
[\mathsf H,\zeta]
&=-\frac iN\psi_1p+i\omega\psi_2x,\\
[\zeta,[\mathsf H,\zeta]]
&=\frac1{2N}-2\omega Sx^2.
\end{aligned}
\tag{27}
\]

The Gibbs state has \(\langle S\rangle=-\tfrac12\tanh(\beta\omega/2)\) and \(\langle x^2\rangle=(2N\omega)^{-1}\coth(\beta\omega/2)\). Hence

\[
\boxed{
\|[\mathsf H,\zeta]\|_{\mathrm D}^2=\frac1{N\beta},
\qquad
\|[\mathsf H,\zeta]\|_+^2
=\frac\omega N\coth(\beta\omega).
}
\tag{28}
\]

The Duhamel norm again has no heavy-frequency growth. The complete ordinary current is zero because the Gibbs density commutes with \(Q\); its contact and fermion multiplication terms cancel. This validates the quantum norm and the need for a coupled covariance estimate, but supplies no interacting or variable-frame bound for (19).

The separate [quantum covariance calibration](quantum-covariance-calibration.md) treats variable symmetric frames and their Gaussian connection budget. The [kernel covariance identity](quantum-horizontal-covariance.md) gives a different sufficient condition directly on the signed complementary current, without first estimating its positive Duhamel remainder square. Both distinguish the actual additional covariance input from the geometric contact theorem.
