# SU(3) penalty relative low current

Date: 2026-10-22. Batch: 076. Status: an actual covariant opening-column calculation gives a homogeneous inverse-half-energy factor for the original filtered penalty current. The unchanged reference \(h=H_3+C_3C_3^*\) consequently has the original fixed homogeneous conjugate as a relative low-energy positive current. All original physical cuts, filter terms, source multiplicities and the finite probe remain present. No higher relative current regularity or quantitative positive-boundary modulus is inferred. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed operator and target

Write
\[
H=H_3=Q^2,\qquad
h=H+V,\qquad V=C_3C_3^*,\qquad
N=\mathbf1_{\{0\}}(h),\qquad Q_h=1-N.
\]
Let \(F\) be the original fixed real compact smooth parent filter, with \(F=1\) near zero. Keep the original raw recursive generator, using the child ground-corrected \(A_2^0\), and put

$$
A_F=\overline{F(H)\mathcal A_{\mathrm{raw}}F(H)},\qquad
A=F(H)(\mathcal A_{\mathrm{raw}}+D_0)F(H).
\tag{1}
$$

Here \(D_0\) is exactly the original parent ground correction. Thus \(A=A_{\mathrm{hom}}\); no child point correction or new conjugate is introduced. Its self-adjoint realization, physical core and original \(H\)-current are those of [homogeneous positive current](su3-homogeneous-positive-current.md) and [low-current domain](su3-low-current-domain.md).

The new assertion is that for one sufficiently small fixed \(\delta_0>0\),

$$
\boxed{
\left|
\langle u,(i[h,A]-2h)u\rangle
\right|
\le C\sqrt\delta\,\langle u,hu\rangle,
\qquad
u\in\operatorname{Ran}\mathbf1_{(0,\delta]}(h),\
0<\delta\le\delta_0.
}
\tag{2}
$$

Every estimate below uses this actual modified spectral subspace only after its operator placement has been established. It is not substituted for an original \(H\)-spectral subspace.

## Actual homogeneous source factors

The already proved zero bounds give

$$
h^{-1}C_3\in\mathcal B,\qquad
h^{-1/2}Q_h\rho^{-1}\in\mathcal B,
\qquad \rho=\langle X_3\rangle.
\tag{3}
$$

Consequently, on \(Q_hD(h)\),
\[
\|C_3^*u\|\le C\|hu\|,\qquad
\|\rho^{-1}u\|\le C\|h^{1/2}u\|,\qquad
\|Qu\|\le\|h^{1/2}u\|.
\]
The first bound is the actual inverse column of [penalty zero inverse column](su3-penalty-zero-inverse-column.md), equation (11); it is stronger here than the immediate positive-penalty square-root bound.

Use the same jointly normalized whole-band opening \(I=\chi_0U\), with \(k=E_{\mathscr E}+T_x\), as in [inverse probe opening moment](su3-inverse-probe-opening-moment.md). Its exact identities are
\[
V=\gamma II^*+K_4+B_3B_3^*,\qquad
hJ_d=I(k+\gamma)+E_h,
\]
where
\[
K_4:\mathcal H_b\to\mathcal H_{b+4},\qquad
J_d:H_b^1\to\mathcal D_b,\qquad
E_h:H_b^1\to\mathcal Y_{b+5/2}.
\]
All finite child energies are in \(E_{\mathscr E}\), and the comparison uses one full-fast inverse before their joint restriction.

Let \(\Lambda=(k+1)^{1/2}\). The form-source extension \(h^{-1}Q_h:\mathcal Y_2\to\mathcal D_0\) of [double zero probe return](su4-double-zero-probe-return.md), equation (3), makes the following identity a bounded actual column:

$$
\begin{aligned}
h^{-1}Q_hI\Lambda
={}&Q_hJ_d(k+\gamma)^{-1}\Lambda\\
&-h^{-1}Q_hE_h(k+\gamma)^{-1}\Lambda
\in\mathcal B.
\end{aligned}
\tag{4}
$$

Indeed \((k+\gamma)^{-1}\Lambda:L^2\to H^1\) is bounded for the complete center momentum. Thus

$$
\boxed{\|\Lambda I^*u\|\le C\|hu\|,\qquad u\in Q_hD(h).}
\tag{5}
$$

No upper momentum cutoff is needed for (4)–(5).

We will also use the original pre-Hardy extraction estimate in its literal form:
\[
\sum_b\|S_bL_bv\|^2
+\|r^{1/2}Q_{\mathrm f}\kappa v\|^2
\le C\bigl(\|Qv\|+\|\rho^{-1}v\|\bigr)^2.
\]
It holds before original-ground orthogonality is imposed, by the raw block absorption. Combining it with (3) proves on \(Q_hD(Q)\)

$$
\|r^{1/2}Q_{\mathrm f}\kappa v\|
+\left(\sum_b\|S_bL_bv\|^2\right)^{1/2}
\le C\|h^{1/2}v\|.
\tag{6}
$$

In particular a supported full-fast column \(W\) has a bounded \(h^{-1/2}Q_hW\) whenever \(r^{-1/2}W\) is bounded. Ordinary columns with one physical position power have the same factor by (3).

## Raw covariant column

Define the finite Hermitian matrix and its complementary child column by

$$
a_{\mathscr E}=\iota_{\mathscr E}^*A_2^0\iota_{\mathscr E},\qquad
t_{\mathscr E}
=(1-\pi_{\mathscr E})A_2^0\iota_{\mathscr E},\qquad
a_0=a_x+a_{\mathscr E}.
\tag{7}
$$

The full positive band is used. There is no assertion that \(A_2^0\) kills that band. Rather, the persistent off-band term \(t_{\mathscr E}\) is retained.

The child column \(t_{\mathscr E}\) is orthogonal to \(\ker H_2\), because \(A_2^0\) annihilates the child ground space on both sides. Its finite input consists of Schwartz positive eigenvectors. The actual raw-generator and ground-image estimates give \(\langle B\rangle t_{\mathscr E}\in\mathcal B\). Hence child Hardy proves

$$
H_2^{-1/2}(1-\Pi_0(H_2))t_{\mathscr E}\in\mathcal B.
\tag{8}
$$

When this column is lifted through the original \(L_b^*\), its pairing with a physical vector is controlled by \(\|H_2^{1/2}L_bv\|\), hence by (6). Its full center coordinate remains unrestricted.

For the actual intrinsic opening define the raw discrepancy on its source core by
\[
K_{\mathrm{raw}}=\mathcal A_{\mathrm{raw}}I-Ia_0.
\]
It has the decomposition

$$
\boxed{
K_{\mathrm{raw}}=\mathcal T+\mathcal R,\qquad
h^{-1/2}Q_h\mathcal T\in\mathcal B,\qquad
\mathcal R:H_b^1\longrightarrow\mathcal H_{b+1}.
}
\tag{9}
$$

Here \(\mathcal T\) is the finite sum of the original cut lifts of \(t_{\mathscr E}\), with the scalar source-frame factors retained. Its homogeneous factor follows from (8) and (6).

The remainder in (9) is obtained by differentiating only known finite-source kernels. To detail that placement, on one common proper frame write
\[
L_bI=w_b\iota_{\mathscr E}+d_b.
\]
The scalar \(w_b\) is the original cut at the collapsed scalar pair. Outside the fixed core it is homogeneous of degree zero in the center. Quadratic contact in the 073 column comparison gives not only its Hilbert two-power error, but on this known finite-source kernel
\[
d_b:H_c^1\longrightarrow\mathcal D^{\mathrm{ret}}_{c+2}.
\]
For the extra charge, use the product rule. The normal derivative of the amplitude difference is \(O(r^{-2}(|B|+|Y|))\), and its center derivative has the same or smaller finite-kernel bound. The finite band and its charge images have all required moments. Potential and fast gates contribute only the retained rapid kernel tails. This is not a derivative estimate for a coordinate change acting on an arbitrary vector.

The source \(a_b d_b\), followed by the original \(L_b^*\), has one physical power: on its actual input cone the raw model generator is bounded by \(r\) times the complete retained charge graph. The original output cutoff restores that same cone if a child generator produces nonlocal output. The leading term contributes \(Ia_x\), the compressed matrix in (7), and \(\mathcal T\). Its remaining scalar-frame discrepancy has two powers before the single factor \(x\cdot\nabla_x\), so also has one power on \(H^1\). Internal-neck, joint-Gram and fixed-collar terms retain their stronger bounds. Incompatible or regular charts meet this finite positive source only on those tails. These facts prove (9) without altering any row of the raw sum.

The same reasoning proves the homogeneous bound for \(F(H)\mathcal T\). A fixed \(F(H)\) preserves
\[
\|Qv\|+\|\rho^{-1}v\|,
\]
because it commutes with \(Q\) and has the original weighted scalar functional calculus. Thus an outer \(F(H)\) can be kept in front of either column in (9) when its \(h^{-1/2}Q_h\) factor is used.

## Original parent filter

Put \(f_k=F(k)\) and define the exact physical/model filter difference
\[
D_F=F(H)I-If_k.
\]
The asymmetric original-Hamiltonian identity
\[
H(I+V_*)=Ik+E_H
\]
and its two-space resolvent identity give

$$
\boxed{
D_F=V_*f_k+D_2,\qquad
D_2:L_b^2\longrightarrow\mathcal D_{b+2}.
}
\tag{10}
$$

The remainder is literally the almost-analytic integral
\[
D_2=\mathfrak A_F\!\left[
(H-z)^{-1}(zV_*-E_H)(k-z)^{-1}
\right].
\]
The actual \(V_*:H_b^1\to\mathcal Y_{b+2}\) estimate is the 073 full-fast dual gain; \(E_H\) has \(5/2\) powers. The off-real physical resolvent preserves these weighted form scales with a polynomial imaginary-part loss. The free model resolvent maps \(L_b^2\) to \(H_b^1\) with the corresponding polynomial loss. A sufficiently high almost-analytic order proves (10). No spectral-gap assertion for \(k-z\) on the support of this general fixed \(F\) is used.

A further finite-source placement needed below is

$$
\boxed{
\mathcal A_{\mathrm{raw}}V_*f_k:
L_b^2\longrightarrow\mathcal H_{b+3/2}.
}
\tag{11}
$$

Here the full-fast range is essential. Write \(v=V_*f_k\xi\), so \(Q_{\mathrm f}v=v\), \(v\in\mathcal H_{b+3/2}\) and \(v\in\mathcal D_{b+1}\). These are the actual one-inverse estimates.

The same estimates hold with any prescribed fixed internal factor \(\langle B\rangle^N\). One proves this by conjugating that same full-fast inverse with a softened internal logarithmic weight. Its gradient can be made uniformly small by a fixed softening constant; it commutes with \(P_{\mathrm f}\). The finite positive source has all resulting internal charge moments. The original weighted source estimates therefore retain their radial powers, with constants depending on \(N\). No new inverse or child projection is used.

For an original compatible proper extraction \(L_b=J^*\mu_b\), subtract \(\mu_b(B,x,0)\) against \(J^*v=0\). The homogeneous normal derivative of \(\mu_b\) is \(O(r^{-1})\), and the Gaussian bra has width \(r^{-1/2}\). Thus \(L_bv\) has three Hilbert powers. Its retained charge has \(5/2\) powers. To see the latter without differentiating an unknown coefficient twice, use \(J^*Qv\), whose raw bound is
\[
\|J^*Qv\|\le C(r^{-3/2}\|Qv\|+r^{-1}\|v\|),
\]
the term \(J^*[Q,\mu_b]v\), and the complementary charge block. The small diagonal and complementary coefficients multiplying \(S_bL_bv\) are absorbed exactly as in homogeneous extraction. The two resulting norms use only the displayed first charge of \(v\).

The nonhomogeneous gate terms do not invalidate these powers. On \(|B|\le r^\alpha\), \(\alpha<1/2\), and a sufficiently small fixed fast neighborhood, they are flat. Their other bra kernel is a Gaussian tail, or their internal support is paid by the just established arbitrary fixed internal moments of \(v\) and \(Qv\). Incompatible-chart terms have the same internal-neck qualification. Finally \(a_bL_bv\) costs one factor \(r\); the original reconstruction then proves (11).

Define the symmetric source operator \(a_F=f_ka_0f_k\). Exact expansion now gives

$$
\boxed{
K_F:=A_FI-Ia_F
=D_Fa_0f_k+F(H)K_{\mathrm{raw}}f_k
+F(H)\mathcal A_{\mathrm{raw}}D_F.
}
\tag{12}
$$

Every displayed term has both a bounded Hilbert realization and a homogeneous inverse-half-energy factor:

$$
\boxed{
K_F\in\mathcal B,\qquad
h^{-1/2}Q_hK_F\in\mathcal B.
}
\tag{13}
$$

For the first term, \(a_0f_k\) maps the full source into its weight-\(-1\) first graph. The \(D_2\) contribution therefore has one physical power. The \(V_*f_ka_0f_k\) contribution remains in the supported full fast complement and has a bounded \(r^{-1/2}\) norm, so (6) pays it. For the second term use (9), (8) and the homogeneous norm preservation of \(F(H)\). For the third term, the \(D_2\) part has two physical graph powers before the raw first-order generator, leaving one; the \(V_*f_k\) part is (11). The outer filter preserves those weights.

All high opening momenta in the original problem remain represented in (10). The model factor \(f_k\) in (12) is the exact image of the original parent filter, not an additional momentum truncation.

## Complete penalty current

On the common core the symmetric source term \(a_F\) cancels exactly:
\[
[A_F,\gamma II^*]
=\gamma(K_FI^*-IK_F^*).
\]
The bounded Hilbert factor in (13) gives a bounded extension of this commutator. Its homogeneous factor and (3)–(5) give, for \(u\in Q_hD(h)\),
\[
|\langle u,i[\gamma II^*,A_F]u\rangle|
\le C\|hu\|\,\|h^{1/2}u\|.
\]

The four-power remainder is kept. The raw homogeneous estimate and the fixed filter give
\[
\|\rho^{-1}A_Fu\|
\le C\bigl(\|Qu\|+\|\rho^{-1}u\|\bigr).
\]
Also \(h^{-1}Q_hK_4\rho\) is bounded because \(K_4\rho\) has three physical powers. Adjunction therefore gives \(\|\rho K_4u\|\le C\|hu\|\). Hence its current has the same bound.

For sufficiently low modified energy, the prescribed probe has the exact bare gap
\[
B_3^*\mathbf1_{(0,\delta]}(h)=0.
\]
Its two-sided current on that subspace is exactly zero; its existence as a bounded finite-rank current follows from the actual probe graph moments.

Restore the parent ground correction in (1). Write \(\Pi_0=\mathbf1_{\{0\}}(H)\) and
\[
D_{\mathrm p}=A-A_F
=-\Pi_0A_F-A_F\Pi_0+\Pi_0A_F\Pi_0.
\]
The range of \(A_F\Pi_0\) has one physical moment, so it has a bounded modified inverse-half-energy factor after \(Q_h\). Moreover \(\Pi_0Q_h\) is the finite lifted original-ground space, with its actual second moment; the zero inverse gives \(h^{-1}\Pi_0Q_h\) bounded. Thus, on the low modified spectral subspace,
\[
\|D_{\mathrm p}u\|
\le C\bigl(\|h^{1/2}u\|+\|hu\|\bigr).
\]
Since \(\|Vu\|\le C\|hu\|\), its added penalty current has the same required bound. All original finite-ground couplings remain present.

We conclude

$$
\boxed{
|\langle u,i[V,A]u\rangle|
\le C\|hu\|\,\|h^{1/2}u\|,
\qquad
u\in\operatorname{Ran}\mathbf1_{(0,\delta_0]}(h).
}
\tag{14}
$$

The original cut kernels preserve the physical radius core. The bounded commutator calculations therefore also give \(V\in C^1(A)\), with the same core justification as the established penalty-current construction. No higher relative regularity is asserted.

## Explicit original-current transfer

The exact original \(H\)-current of this same \(A\) is
\[
i[H,A]
=F(H)\bigl(2H+H\mathcal RQ+Q\mathcal RH\bigr)F(H),
\qquad \mathcal R\in\mathcal B,
\]
with the original ground placements understood. For a modified low-energy vector, (3) gives
\[
\|Vu\|\le C\|hu\|,\qquad
\|Hu\|=\|hu-Vu\|\le C\|hu\|.
\]
The remainder of the original current is consequently bounded by
\[
C\|hu\|\,\|h^{1/2}u\|.
\]

The original filter is still present. Because \(F=1\) near zero, the function \((F(t)^2-1)/t\) is bounded on the nonnegative axis. Therefore
\[
|\langle u,H(F(H)^2-1)u\rangle|
\le C\|Hu\|^2.
\]
Also \(\langle u,Vu\rangle=\|C_3^*u\|^2\le C\|hu\|^2\). It follows that the principal filtered \(2H\) term differs from \(2h\) by a form bounded by \(C\|hu\|^2\), with no \(H\)-to-\(h\) spectral substitution.

Finally, on \(\mathbf1_{(0,\delta]}(h)\),
\[
\|hu\|\le\sqrt\delta\,\|h^{1/2}u\|.
\]
Combine this with (14) and the preceding original-current estimates to prove (2).

In particular every sufficiently low positive shell has a strict Mourre lower estimate for this fixed \(h\) and this fixed \(A\), with its natural energy-proportional lower bound. The actual source Gram, the bare probe gap, the modified ground free-center coordinate and every retained positive point coordinate are unchanged. The conclusion supplies the first relative current. Quantitative higher-current control and the shrinking spectral-factor commutator needed for the positive-boundary Hölder problem remain separate.
