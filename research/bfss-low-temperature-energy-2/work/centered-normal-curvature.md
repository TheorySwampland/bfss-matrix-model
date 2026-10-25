# Centered normal curvature

The leading internal-curvature multiplier in a scalar-center normal oscillator admits a signed form bound with an inverse-cubic-gap debt. Its first-order vacuum shift is exactly zero. Retaining the full positive bosonic excitation operator makes the remaining debt proportional to the internal quartic potential, rather than to the rank defect times an absolute internal operator norm. A child-specific version of the debt has a telescoping cluster-depth budget.

The [entry](../ENTRY.md) was read in full, and the style-markdown skill was applied. The normal oscillator and ambient coupling convention are those of [neutral fast oscillator heat](neutral-fast-oscillator-heat.md); the conditional split data below are those of [cluster temperature-loss budget](cluster-temperature-loss-budget.md). The calculation is a new frozen-coefficient deduction, without independent review. It does not include the complete moving chart operator.

## Curvature multiplier

Use the Hermitian bracket \([X,Y]_R=-i[X,Y]\). At ambient coupling \(N\), fix blocks \(p\) of sizes \(n_p\), with total rank \(n\le N\), and scalar centers \(c_p\in\mathbb R^9\). Write

\[
r_{pq}=|c_p-c_q|>0,
\qquad
A^p_{IJ}=[B^p_I,B^p_J]_R,
\qquad
S_p=\sum_{I<J}\|A^p_{IJ}\|_{\rm HS}^2,
\qquad
V_p=\frac N2S_p.
\tag{1}
\]

The matrices \(B_I^p\) are frozen Hermitian internal block coordinates and need not commute. Each \(A^p_{IJ}\) is Hermitian and traceless. The leading curvature term in the quartic expansion is

\[
C_B(Y)=N\sum_{I<J}
\left\langle
[B_I,B_J]_R,[Y_I,Y_J]_{R,\rm diag}
\right\rangle.
\tag{2}
\]

For one pair \(p<q\), let \(Z_I\in\operatorname{Hom}(\mathbb C^{n_q},\mathbb C^{n_p})\) be the upper off-block entry of \(Y_I\). Set

\[
D_{IJ}=L_{A^p_{IJ}}-R_{A^q_{IJ}},
\qquad
\mathcal A_{IJ}=iD_{IJ}\ (I<J),
\qquad
\mathcal A_{JI}=-iD_{IJ},
\qquad
\mathcal A_{II}=0.
\tag{3}
\]

Here \(\mathcal A\) is a Hermitian operator on the nine-spatial-component complex pair space. Direct multiplication of the two off-diagonal blocks gives

\[
C_{pq}
=-2N\sum_{I<J}\operatorname{Im}
\langle Z_I,D_{IJ}Z_J\rangle
=N Z^{\dagger}\mathcal A Z.
\tag{4}
\]

Use real orthonormal color coordinates \(y\), so \(Z=(u+iv)/\sqrt2\) and \(\sum_I\|Y_I\|_{\rm HS}^2=|y|^2\) on this pair. Let \(\mathcal R(\mathcal A)\) be the usual realification of the Hermitian matrix \(\mathcal A\). The scalar-center normal space is the realification of

\[
\sum_I(c_p-c_q)_I Z_I=0.
\]

If \(P_{pq}\) denotes its orthogonal projector, define the real symmetric normal matrix

\[
M_{pq}=P_{pq}\mathcal R(\mathcal A)P_{pq}\big|_{\operatorname{ran}P_{pq}}.
\]

Then

\[
\boxed{
C_{pq}=\frac N2y^{\mathsf T}M_{pq}y,
\qquad
C_B=\sum_{p<q}C_{pq}.
}
\tag{5}
\]

The real normal dimension is \(16n_pn_q\).

## Exact centering and coefficient norm

The spatial part of the normal projector is \(I-\widehat\lambda\widehat\lambda^{\mathsf T}\), where \(\lambda=c_p-c_q\). It is real symmetric, whereas the spatial entries of \(\mathcal A\) are antisymmetric before their factor \(i\). Their trace contraction vanishes. Thus

\[
\boxed{\operatorname{Tr}M_{pq}=0.}
\tag{6}
\]

For the normalized bosonic vacuum of frequency \(r_{pq}\),

\[
\langle y_ay_b\rangle_0
=\frac{\delta_{ab}}{2Nr_{pq}},
\qquad
\langle C_{pq}\rangle_0
=\frac{\operatorname{Tr}M_{pq}}{4r_{pq}}=0.
\tag{7}
\]

The coefficient Hilbert–Schmidt norm retains the child ranks. Since the internal curvatures are traceless,

\[
\begin{aligned}
\operatorname{Tr}_{\rm Hom}D_{IJ}^2
&=n_q\|A^p_{IJ}\|_{\rm HS}^2
+n_p\|A^q_{IJ}\|_{\rm HS}^2
-2\operatorname{Tr}A^p_{IJ}\operatorname{Tr}A^q_{IJ}\\
&=n_q\|A^p_{IJ}\|_{\rm HS}^2
+n_p\|A^q_{IJ}\|_{\rm HS}^2.
\end{aligned}
\]

Every unordered spatial pair occurs twice in \(\operatorname{Tr}_{\mathbb C}\mathcal A^2\), and realification doubles that trace once more. Orthogonal compression decreases the Hilbert–Schmidt norm. Therefore

\[
\boxed{
\operatorname{Tr}M_{pq}^2
\le4\bigl(n_qS_p+n_pS_q\bigr).
}
\tag{8}
\]

A sufficient operator-norm estimate is

\[
\|M_{pq}\|
\le\max_I\sum_{J\ne I}
\left(\|A^p_{IJ}\|_{\rm op}+\|A^q_{IJ}\|_{\rm op}\right).
\tag{9}
\]

For example, if

\[
\|B_I^p\|_{\rm op}+\|B_I^q\|_{\rm op}
\le\delta_{pq}r_{pq}
\quad\text{for each }I,
\]

then the elementary commutator bound gives

\[
\boxed{\|M_{pq}\|\le16\delta_{pq}^2r_{pq}^2.}
\tag{10}
\]

Neither (8) nor (9) contains a dimension factor beyond the explicit child ranks in (8).

## Signed oscillator form bound

Let

\[
K_{pq}
=\frac1{2N}|p_y|^2+\frac{Nr_{pq}^2}{2}|y|^2
-\frac{16n_pn_q}{2}r_{pq}
=r_{pq}\mathcal N_{pq}
\succeq0
\tag{11}
\]

be the full positive bosonic excitation operator. Fix \(\varepsilon>0\) and \(0<\eta<1\), and suppose

\[
\boxed{\|M_{pq}\|\le\eta\varepsilon r_{pq}^2.}
\tag{12}
\]

Define \(d_\eta=(1+\sqrt{1-\eta})^2\). Then, as quadratic forms,

\[
\boxed{
\pm C_{pq}
\succeq-\varepsilon K_{pq}
-\frac{\operatorname{Tr}M_{pq}^2}
{4\varepsilon r_{pq}^3d_\eta}\,I.
}
\tag{13}
\]

To prove this, rescale \(t=\sqrt N\,y\), and diagonalize the real symmetric matrix \(M_{pq}\), with eigenvalues \(\mu_l\). The exact bottom of \(\varepsilon K_{pq}\pm C_{pq}\) is

\[
\frac{\varepsilon r_{pq}}2
\sum_l\left(
\sqrt{1\pm\frac{\mu_l}{\varepsilon r_{pq}^2}}-1
\right).
\tag{14}
\]

This expression retains every oscillator mode. For \(|u|\le\eta\), the exact identity

\[
\sqrt{1+u}-1-\frac u2
=-\frac{u^2}{2(1+\sqrt{1+u})^2}
\ge-\frac{u^2}{2d_\eta}
\tag{15}
\]

and \(\sum_l\mu_l=0\) prove (13). The condition (12) keeps each quadratic oscillator confining; the bound extends from the oscillator core to its form domain.

The square brackets \(\pm C_{pq}\) matter. Equation (13) says

\[
|\langle\psi,C_{pq}\psi\rangle|
\le\varepsilon\langle\psi,K_{pq}\psi\rangle
+\frac{\operatorname{Tr}M_{pq}^2}
{4\varepsilon r_{pq}^3d_\eta}\|\psi\|^2.
\]

It does not say that the positive multiplication operator \(|C_{pq}|\) satisfies that bound. Such an absolute-value estimate generally has a first-order vacuum expectation and cannot have the second-order debt in (13).

## Unequal gap and potential absorption

Let \(K_f=\sum_{p<q}K_{pq}\), assume (12) for all retained pairs, and use one common \(\varepsilon\). Equations (8) and (13) give

\[
\boxed{
\pm C_B
\succeq-\varepsilon K_f
-\frac1{\varepsilon d_\eta}
\sum_p S_p\sum_{q\ne p}\frac{n_q}{r_{pq}^3}.
}
\tag{16}
\]

Equivalently, putting

\[
a_p=\frac2{N\varepsilon d_\eta}
\sum_{q\ne p}\frac{n_q}{r_{pq}^3},
\]

one has

\[
\boxed{
\pm C_B\succeq-\varepsilon K_f-\sum_pa_pV_p.
}
\tag{17}
\]

If \(g=\min_{p<q}r_{pq}\), the simpler consequence is

\[
\pm C_B
\succeq-\varepsilon K_f
-\frac{2n}{N\varepsilon d_\eta g^3}
\sum_pV_p.
\tag{18}
\]

Thus the requested inverse-cubic-gap coefficient is obtained with no additive \(\Delta\|B\|_{\rm op}^2/g\) term. In particular, adding the internal potential to the positive scalar-center supersymmetric oscillator gives the multiplication-level comparison

\[
K_f+K_F+\sum_pV_p+C_B
\succeq
(1-\varepsilon)K_f+K_F+\sum_p(1-a_p)V_p,
\tag{19}
\]

where \(K_F\succeq0\) is its fermion excitation operator. Formula (19) is useful whenever the \(a_p\) are small. It does not include the separate internal kinetic or Yukawa term, or other cross-block multipliers from the full Hamiltonian.

## Conditional cluster-depth budget

At a rank-\(n_v\) node \(v\), let its children have ranks \(n_w\), and set

\[
q_v=n_v-\max_w n_w,
\qquad
\varepsilon_v=c\frac{q_v}{n_v},
\qquad
r_{wu}^2\ge g_v^2\ge\kappa\frac N{q_v},
\qquad c>0.
\tag{20}
\]

Keep the original ambient \(N\) in every internal potential. The child-specific coefficient in (17) satisfies

\[
\begin{aligned}
a_{v\to w}
&=\frac2{N\varepsilon_vd_\eta}
\sum_{u\ne w}\frac{n_u}{r_{wu}^3}\\
&\le\frac{2n_v\sqrt{q_v}}
{c d_\eta\kappa^{3/2}N^{3/2}}
\frac{n_v-n_w}{N}\\
&\le\frac2{c d_\eta\kappa^{3/2}}
\frac{n_v-n_w}{N}.
\end{aligned}
\tag{21}
\]

The final inequality uses \(n_v\le N\) and \(q_v\le N\). Hence along every descending path,

\[
\boxed{
\sum_{v\to w\text{ on path}}a_{v\to w}
\le\frac2{c d_\eta\kappa^{3/2}}.
}
\tag{22}
\]

The right side is independent of the depth, including a chain of single-color splits. If \(\kappa\) makes it less than one, the corresponding multiplicative coefficient losses have product at least one minus that right side. This is an algebraic budget for potential coefficients, conditional on the operator hypotheses at every node. It uses the individual child coefficients in (17); repeatedly using the coarser maximum coefficient in (18) would lose this telescoping information.

This potential budget is not yet a slowdown or inverse-temperature comparison for the slow BFSS Hamiltonian. Keeping its kinetic and Yukawa terms unchanged while replacing \(V\) by \((1-a)V\) can destroy its supersymmetric normal vacuum cancellation. For example, a transverse mode with bosonic frequency \(R\) has its positive zero-point term multiplied by \(\sqrt{1-a}\), while its matching negative fermionic term remains unchanged. The resulting shift is negative and of order \(aR\) for small \(a\), so it is not bounded uniformly along an unbounded commuting valley. Converting (22) into a slow heat estimate still requires compatible kinetic and Yukawa corrections, or a proved bound on the relevant slow radius.

The coefficient loss in (17), (19), and (22) multiplies the slow quartic potential, not the complete slow Hamiltonian. It cannot be interpreted as a temperature factor without another comparison. For example, reducing only the potential of one balanced oscillator from \(R^2x^2/2\) to \((1-a)R^2x^2/2\), while retaining its fermion ground contribution \(-R/2\), changes its lowest energy to \((\sqrt{1-a}-1)R/2\). This is a negative first-order frequency cost as \(R\) grows. Thus the path sum (22) is only a potential-coefficient budget. The associated slow kinetic and Yukawa terms, or an independent controlled bound on the slow coordinates, are needed to preserve a thermal comparison.

The perturbation hypothesis (12) remains separate. For example, (10) makes it sufficient that \(16\delta_{wu}^2\le\eta\varepsilon_v\) at a split. Neither (20) nor (22) constructs charts on which those internal-width conditions hold.

## Remaining comparison

The new estimate controls only the centered leading term (2), measured against the scalar-center normal oscillator and the actual ambient-coupling internal quartic potential. It retains the normal excitation spectrum and the unequal pair gaps. The shared Gauss constraint can be imposed afterward on these invariant form inequalities; no separate pair neutrality was used in proving them.

For a full local heat comparison, the normal metric perturbation, linear internal-block contributions, higher normal multipliers, moving coefficient derivatives, and any internal-potential coefficient already spent elsewhere must still be included. The signed bound does not permit replacing the full interacting slow block by a scalar potential or assuming a product Gibbs state. The natural-width coverage and full local Dirichlet heat estimate therefore remain open.
