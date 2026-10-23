# Frozen-orbit supercharge current

On a smooth region where the quantized probe is projection onto one fixed commuting orbit, an oblique gauge inverse absorbs the entire scalar contact. The complete Hamiltonian commutator of the probe Majorana then splits into a bounded cubic and an explicit relative orbital charge proportional to the displacement from the orbit, together with the Yukawa commutator. Pairing this identity with the full supercharge gives a localized actual-Gibbs estimate involving \(\sqrt{\langle H_0\rangle/N^2}\), rather than the separate kinetic-energy scale in its cubic term.

The relative charge, interblock Yukawa term, and localization terms are retained. This does not prove a uniform bound for the complete current or for the transition region.

The [entry](../ENTRY.md) was reread in full. The local geometric premise is the frozen-orbit conclusion in [quantized commuting probe](quantized-commuting-probe.md); the cubic algebra is [full-inertia fermionic current](full-inertia-fermionic-current.md). The AI forum is closed and no partner unit is used.

## Oblique inverse

Let \(\mathcal U\) be a smooth gauge-invariant tubular region on which

\[
B(X)=\pi_{\mathcal O_C}(X),\qquad n(X)=X-B(X),
\]

for one commuting orbit \(\mathcal O_C\). Its distinct joint centers have minimum gap \(g>0\). At each point write \(\mathfrak m=\ker(A_B)^\perp\), where \((A_Yh)_I=-i[Y_I,h]\), and let \(S_n\) be the shape operator on the orbit tangent space. Suppose \(\|S_n\|\le\varepsilon<1\) on the support under consideration.

Projection geometry and equivariance give

\[
DB=(I-S_n)^{-1}P_{T_B\mathcal O_C},
\qquad DB\,A_X=A_B.
\tag{1}
\]

The compressed operator

\[
M=A_B^*A_X\big|_{\mathfrak m}
=A_B^*(I-S_n)A_B\big|_{\mathfrak m}
\]

is self-adjoint and positive. Extend its inverse by zero on \(\ker A_B\), and define

\[
J_C=M^{-1}A_B^*,\qquad P=A_XJ_C.
\tag{2}
\]

Then

\[
\boxed{
DB=A_BJ_C,\quad J_CA_X=P_{\mathfrak m},\quad P^2=P,
\quad DBP=DB,\quad P-DB=A_nJ_C.
}
\tag{3}
\]

Thus \(P\) is an oblique projection onto the retained gauge directions along the normal space to the output orbit. It need not be self-adjoint. The polar decomposition of \(A_B\), whose nonzero singular values are the joint center gaps, gives

\[
\boxed{\|J_C\|\le\frac1{g(1-\varepsilon)}.}
\tag{4}
\]

If \(a=\max_I\|n_I\|_{\rm op}\), then \(\|A_n\|\le6a\), so

\[
\|A_nJ_C\|\le\frac{6a}{g(1-\varepsilon)}.
\tag{5}
\]

There is a sharper shape estimate at a block-diagonal displacement in the quantized lattice. On a cross block \((p,q)\), put \(r=c_p-c_q\). Direct expansion gives

\[
M_{pq}=|r|^2I+\sum_Ir_I
\bigl(L_{n_{I,p}}-R_{n_{I,q}}\bigr),
\]

where \(L_A,R_A\) denote left and right multiplication. Consequently

\[
\varepsilon\le
\max_{p\ne q}\frac{2a\|r\|_1}{|r|^2}
\le\frac{2a}{L},
\tag{6}
\]

because each nonzero \(r_I\) is an integer multiple of \(L\). The freezing condition \(4(1+\lambda)a<L\) therefore gives \(\varepsilon<1/2\), and in particular \(\|J_C\|\le2/g\) at such a point. A nearby open neighborhood retains a strict shape margin by continuity. Equation (6) uses the block-diagonal premise; it is not a bound for arbitrary transverse displacement.

## Entire contact

Use the Majoranas and spin fields

\[
\sigma_{\alpha,Ia}=\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad
\zeta_\alpha=B\cdot\sigma_\alpha,
\qquad
L_{\alpha,\mu}=-\frac i2[\sigma_{\alpha,\mu},\zeta_\alpha].
\]

Define

\[
\tau_{\alpha,a}=(J_C\sigma_\alpha)_a,
\qquad
K_{\alpha,C}=\frac i{16}\sum_a
\{\tau_{\alpha,a},G_a^{\rm F}\}.
\tag{7}
\]

The exact gauge-current identity in the full-inertia note holds for an arbitrary smooth equivariant real map \(J\); self-adjointness of \(A_XJ\) was not used in its Hermitian reduction. Here its assigned contact is the full scalar contact, since

\[
\operatorname{Tr}(PDB)
=\operatorname{Tr}(J_CA_B)
=\operatorname{Tr}(DB).
\tag{8}
\]

Therefore the complete kinetic current on \(\mathcal U\) is

\[
\boxed{
J_{K,B}=-\frac12\sum_\alpha[\zeta_\alpha,K_{\alpha,C}]
-\frac1{16}\sum_{\alpha,\mu}
\{((I-P)L_\alpha)_\mu,P_\mu\}.
}
\tag{9}
\]

There is no residual scalar divergence term in (9). The remaining first-order spin current is not asserted to vanish.

The rectangular cubic estimate gives

\[
\boxed{
\|K_{\alpha,C}\|
\le\frac9{2\sqrt2}\sqrt{N(N^2-1)}\,\|J_C\|
\le\frac9{2\sqrt2}
\frac{N^{3/2}}{g(1-\varepsilon)}.
}
\tag{10}
\]

## Complete Hamiltonian commutator

The gradient of the Majorana has a useful exact factorization. Symmetry of \(DB\) and (3) imply

\[
\nabla\zeta_\alpha
=DB\,\sigma_\alpha
=A_B\tau_\alpha
=A_X\tau_\alpha-A_n\tau_\alpha.
\tag{11}
\]

The first-order commutator with \(T=P^2/(2N)\) is

\[
[T,\zeta_\alpha]
=-\frac i{2N}\sum_\mu
\{P_\mu,(\nabla\zeta_\alpha)_\mu\}.
\]

Apply total Gauss law to the \(A_X\tau_\alpha\) term, using exactly the divergence-free columns and contracted gauge covariance from the full-inertia note. Both scalar multiplication potentials commute with \(\zeta_\alpha\). This proves, on the physical core in \(\mathcal U\),

\[
\boxed{
[H_s,\zeta_\alpha]
=-\frac8N K_{\alpha,C}+\mathcal R_{\alpha,n},
\qquad
\mathcal R_{\alpha,n}
=\frac i{2N}\sum_\mu
\{P_\mu,(A_n\tau_\alpha)_\mu\}
+[F,\zeta_\alpha].
}
\tag{12}
\]

All derivatives of \(J_C\), the moving orbit, and \(n\) remain inside the displayed anticommutator. Since \(n=X-B\) is also a gradient, each column of \(A_n\) is divergence free. Thus the formally Hermitian relative charge

\[
G_{n,a}=-(A_n^*P)_a
\]

gives the equivalent exact form

\[
\boxed{
\mathcal R_{\alpha,n}
=-\frac i{2N}\sum_a\{\tau_{\alpha,a},G_{n,a}\}
+[F,\zeta_\alpha].
}
\tag{13}
\]

This relative charge is not set to zero by Gauss law. Equation (5) controls its principal coefficient, not the whole first-order operator on arbitrary states.

The Yukawa coefficient in (13) is linear in \([X_J,B_I]=[n_J,B_I]\), because the output tuple \(B\) commutes. It vanishes pointwise when \(n\) is block diagonal in the joint eigenspaces of \(B\), including noncommuting fluctuations inside each block. It need not vanish on an open neighborhood containing interblock normal displacements. Neither this pointwise cancellation nor the coefficient estimate (5) is used as a substitute for a thermal remainder bound.

## Localized actual KMS identity

Let \(f\) be a smooth real gauge-invariant cutoff with \(0\le f\le1\), compactly supported in \(\mathcal U\). Products involving \(f\) are extended by zero. Define the real symmetrically localized current

\[
k_f(B)=\frac{\sqrt N}{16N^2}
\sum_\alpha
\left\langle\frac12\{f,i[Q_\alpha,\zeta_\alpha]\}\right\rangle_{\beta,s}.
\tag{14}
\]

Here \(Q_\alpha\) is the full massless supercharge, with \(Q_\alpha^2=H_0\) on the physical space. Define the ordinary Duhamel pairing

\[
\mathscr D_\beta(A,C)
=\frac1\beta\int_0^\beta
\operatorname{Tr}\bigl(\rho_{\beta,s}e^{tH_s}Ae^{-tH_s}C\bigr)\,dt.
\]

The cutoff identity

\[
\frac12\{f,i[Q_\alpha,\zeta_\alpha]\}
=i[Q_\alpha,f\zeta_\alpha]
-\frac{B\cdot\nabla f}{2\sqrt N}
\tag{15}
\]

follows from \([Q_\alpha,f]=-i\sigma_\alpha\cdot\nabla f/\sqrt N\) and the CAR. Put

\[
\mathcal R_{f,\alpha}
=f\mathcal R_{\alpha,n}+[T,f]\zeta_\alpha.
\tag{16}
\]

Equations (12), (15), and ordinary KMS yield the exact actual-state identity

\[
\boxed{
k_f(B)
=\frac{i\beta\sqrt N}{16N^2}
\sum_\alpha
\mathscr D_\beta\!\left(-\frac8NfK_{\alpha,C}
+\mathcal R_{f,\alpha},Q_\alpha\right)
-\frac{\langle B\cdot\nabla f\rangle}{2N^2}.
}
\tag{17}
\]

For compact cutoffs, the required moments are finite at fixed rank and positive mass by the existing weighted Gibbs estimate. In particular, no local Gibbs density is substituted for the actual state.

Set

\[
u_{0,N}=\frac{\langle H_0\rangle}{N^2},\qquad
j_* =\sup_{\operatorname{supp}f}\|J_C\|,
\qquad
\|A\|_+^2=\tfrac12\langle A^*A+AA^*\rangle.
\]

Since \(\|Q_\alpha\|_+=N\sqrt{u_{0,N}}\), Duhamel Cauchy–Schwarz and (10) give

\[
\boxed{
|k_f(B)|
\le18\sqrt2\,\beta j_*\sqrt{u_{0,N}}
+\frac{\beta\sqrt{u_{0,N}}}{16\sqrt N}
\sum_\alpha\|\mathcal R_{f,\alpha}\|_+
+\frac{|\langle B\cdot\nabla f\rangle|}{2N^2}.
}
\tag{18}
\]

The first term uses the full supercharge square, not a bound by \(T+V+|F|\). With a fixed shape margin and \(g=s^{-\alpha}\), its contribution after division by \(s\) is integrable for every \(\alpha>0\), using the established logarithmic energy bound. The other two terms in (18) remain required: they contain the relative displacement charge, interblock Yukawa coupling, and all cutoff effects. Covering the actual Gibbs measure by frozen regions and controlling their transition terms has not been established here.
