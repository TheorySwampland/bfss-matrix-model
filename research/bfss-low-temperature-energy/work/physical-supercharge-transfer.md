# Physical supercharge transfer reduction

This canonical source preserves every mathematical expression and proof from the frozen [continuation](../msg/gibbs-stress19.md). Only this provenance paragraph and relative links were adjusted. The [canonical review](physical-supercharge-transfer-review.md) records the complete independent review of the three-source package: 98 numbered displays, six unnumbered displays, and all prose. The frozen review SHA256 is `d2b399d408a821461f02f110fe2dea48831a8e35efb4958d6332a38109da7131`; its source hashes identify the reviewed versions. The separate supercharge-transfer diagnostic is outside this package.

The actual force estimate \(\langle|\nabla V|^2\rangle=O(N^3)\) remains open. This continuation proves a new actual-Gibbs lower bound for the cubic fermion term in a physical supercharge identity. The bound uses 81 gauge-invariant crossed Yukawa multipliers and the full Gauss constraint. Consequently one additional estimate, an order-\(N^2\) sixth energy-transfer moment of the original supercharges, would close the force target and the previously established Haar corner-variance target. No improved force exponent or large-rank limit is claimed here.

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [force reduction](quartic-response-force.md), [force review](quartic-response-force-review.md), [spectral response](quartic-spectral-response.md), [spectral review](quartic-spectral-response-review.md), [thermal check](../msg/quartic-response-thermal18.md), and [earlier conditional and supersymmetry obstruction](../msg/single-trace-excess-response18.md). The operator normalization is that of the [operator audit](operator-audit.md). The detailed new calculations are the [physical odd probe](../msg/gibbs-odd19.md) and [cubic cross calculation](../msg/gibbs-odd-cross19.md). They concern precisely the prescribed ordinary full-singlet Gibbs trace, nine traceless matrices, sixteen adjoint Majoranas, fixed positive scalar mass, and inverse temperature in a compact interval. They use neither charged KMS matrix elements nor a positive fermionic path weight.

## New thermal estimate

Write

\[
H=T+V+F+M,
\qquad M=\frac{Nm^2}{2}R^2,
\qquad d=N^2-1,
\qquad G=\nabla V,
\qquad U=\langle|G|^2\rangle.
\tag{1}
\]

The massless physical supercharges have the original normalization

\[
Q_\alpha=K_\alpha+W_\alpha,
\qquad
K_\alpha=\frac1{\sqrt N}p_I^a\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad
W_\alpha=\frac{\sqrt N}{2}B_{IJ}^a\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a,
\tag{2}
\]

where \(B_{IJ}^a=f^{abc}x_I^bx_J^c\). For a real gauge-equivariant field \(f\), define physical odd operators

\[
\begin{aligned}
\mathcal B_\alpha(f)&=\Gamma^I_{\alpha\beta}\psi_\beta^a f_I^a,
&\mathcal B_\alpha(f)^2&=\frac12|f|^2\mathbf1,\\
\mathsf A_{IJ}^a&=\frac12f^{abc}(x_I^bp_J^c-x_J^bp_I^c),
&\mathcal R_\alpha&=\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a\mathsf A_{IJ}^a,\\
\mathcal C_G&=\sum_\alpha\{\mathcal B_\alpha(G),\mathcal R_\alpha\}.
\end{aligned}
\tag{3}
\]

Every color slot is contracted. Individual \(\mathsf A_{IJ}^a\) need not preserve singlets, but each \(\mathcal R_\alpha\), \(\mathcal B_\alpha(G)\), and the complete expressions in (3) do. The spatial-pair sum in \(\mathcal R\) is ordered. The first-order principal part of \(\mathcal C_G\) cancels by CAR and \(\operatorname{tr}(\Gamma^I\Gamma^{JK})=0\); it is a cubic matrix-valued multiplication operator.

The new result is

\[
\boxed{
\langle\mathcal C_G\rangle\ge-\eta U-C_{\eta,m,I}N^3
\quad\text{for every }\eta>0,
\qquad I\Subset(0,\infty).
}
\tag{4}
\]

This is an expectation estimate for the actual Gibbs state. Its proof uses a physical thermal sign that is unavailable from an absolute pointwise bound. The sixth-moment reduction below needs exactly this one-sided estimate.

## Physical multiplier

Let \(L_I\) be the real antisymmetric adjoint matrix

\[
(L_I)_{ab}=f^{acb}x_I^c,
\qquad \mathcal S=\sum_JL_J^2.
\tag{5}
\]

All matrix products in the following display act on the complete one-particle spin-color space; the quadratic CAR expression acts on the complete fermion Fock space. Direct differentiation of \(G\), followed by its color and gamma contraction, gives

\[
\begin{aligned}
\mathcal C_G&=-F(G)+\mathcal J_G+\mathcal T_G,\\
\mathcal J_G&=-4Ni\,\psi^{\mathsf T}
\left(\sum_K\Gamma^K\otimes\{\mathcal S,L_K\}\right)\psi,\\
\mathcal T_G&=-\frac{3Ni}{2}\,\psi^{\mathsf T}
\left(\sum_{I,J,K}\Gamma^{IJK}\otimes L_I[L_J,L_K]\right)\psi.
\end{aligned}
\tag{6}
\]

For the traceless coefficient matrices here, only the antisymmetric part contributes to the quadratic CAR expression. The detailed cross calculation derives (6) without assuming that matrix-valued momentum components commute.

The key insertion is the complete collection

\[
J_{Ia}=\partial_{x_I^a}F,
\qquad
Y_{IJ}=\sum_a x_J^aJ_{Ia},
\qquad 1\le I,J\le9.
\tag{7}
\]

Each \(Y_{IJ}\) is a Hermitian physical linear multiplier. The gamma direction in \(J_I\) and the spatial matrix \(X_J\) are allowed to differ. Retaining all 81 such insertions is what produces the useful cubic current.

For \(\mathcal Q(A)=(i/2)\psi^{\mathsf T}A\psi\), CAR gives

\[
[\mathcal Q(A),\mathcal Q(B)]=i\mathcal Q([A,B]).
\]

In particular \(F=\mathcal Q(-\sum_K\Gamma^K\otimes L_K)\) and \(Y_{IJ}=\mathcal Q(-\Gamma^I\otimes L_J)\). The two finite-dimensional identities

\[
\sum_I\Gamma^I\Gamma^K\Gamma^I=-7\Gamma^K,
\qquad
L_{G_K}=N\left(2\sum_JL_JL_KL_J-\{\mathcal S,L_K\}\right)
\tag{8}
\]

therefore imply

\[
\boxed{
\mathcal C_G
=\frac N2\sum_{I,J}[Y_{IJ},[F,Y_{IJ}]]
-\frac92F(G)+\mathcal T_G.
}
\tag{9}
\]

The sign of the first term matters: ordinary physical spectral positivity controls it from below after adding the kinetic double commutator.

## Thermal sign

Because \(V+M\) is scalar multiplication, it commutes with every \(Y_{IJ}\). For a physical Gibbs eigenbasis \(Hu_a=E_au_a\), with \(p_a=e^{-\beta E_a}/Z_s\), the finite form double commutator obeys

\[
\langle[Y_{IJ},[H,Y_{IJ}]]\rangle
=\sum_{a,b}(p_a-p_b)(E_b-E_a)|(Y_{IJ})_{ab}|^2\ge0.
\tag{10}
\]

The kinetic correction has an exact favorable Gauss term:

\[
\begin{aligned}
\sum_{I,J}[Y_{IJ},[T,Y_{IJ}]]
&=\frac9N\left(\sum_{I,a}J_{Ia}^2+Q_B\cdot Q_F\right)\\
&=\frac9N\left(\sum_{I,a}J_{Ia}^2-C_F\right)
\quad\text{on singlets},
\qquad C_F=\sum_a(Q_F^a)^2.
\end{aligned}
\tag{11}
\]

The first-order term in a matrix-valued double commutator cannot be omitted. Here \([J_{Ib},J_{Ia}]=-if^{abc}Q_F^c\); summing it produces \(+Q_B\cdot Q_F\). The physical relation \(Q_Bu=-Q_Fu\) converts that term to \(-C_F\).

To bound the remaining current square, diagonalize the real symmetric \(\Gamma^I\). Each \(J_{Ia}\) becomes a signed sum of sixteen single-species charges \(q_\beta^a=-(i/2)f^{abc}\psi_\beta^b\psi_\beta^c\). The exact one-species identity and the operator Cauchy inequality give

\[
\sum_a(q_\beta^a)^2=\frac{Nd}{4}\mathbf1,
\qquad
\sum_aJ_{Ia}^2\le64Nd\mathbf1,
\qquad
\sum_{I,J}[Y_{IJ},[T,Y_{IJ}]]\le5184d\mathbf1
\quad\text{on singlets}.
\tag{12}
\]

The one-species calculation contracts the scalar Clifford term with \(\sum_{a,b,c}(f^{abc})^2=2Nd\); Jacobi kills the degree-four term. No fermion mode is discarded. Equations (10)–(12) prove

\[
\sum_{I,J}\langle[Y_{IJ},[F,Y_{IJ}]]\rangle\ge-5184d.
\tag{13}
\]

The remaining two terms in (9) are controlled at the required order. The established complete-CAR force-current bound gives

\[
\frac92|\langle F(G)\rangle|
\le\eta U+\frac{162Nd}{\eta}.
\tag{14}
\]

For the three-gamma term use \([L_J,L_K]=L_{B_{JK}}\), \(\|L_X\|_{\rm HS}^2=2N|X|^2\), and Schatten Cauchy. With a rank-independent numerical constant,

\[
\|\mathcal T_G\|\le C N^{3/2}R\sqrt V,
\qquad
\langle\|\mathcal T_G\|\rangle
\le C N^{3/2}\langle R^2\rangle^{1/2}\langle V\rangle^{1/2}
=O_{m,I}(N^3).
\tag{15}
\]

Substitution in (9) yields the explicit form of the new bound,

\[
\langle\mathcal C_G\rangle
\ge-\eta U-\left(2592+\frac{162}{\eta}\right)Nd
-C N^{3/2}\langle R\sqrt V\rangle,
\tag{16}
\]

and hence (4).

For the physical domain, initially replace \(Y_{IJ}\) by \(h_L(R)Y_{IJ}\), where \(h_L(R)=h(R/L)\), \(0\le h\le1\), \(h=1\) near zero, and \(h\) is a smooth compactly supported radial cutoff. Every cutoff multiplier preserves singlets. The kinetic identity acquires only

\[
\frac1N\left((h_L')^2+\frac{2h_Lh_L'}R\right)\sum_{I,J}Y_{IJ}^2
\tag{17}
\]

in addition to \(h_L^2\) times (11). The bound \(\sum_{I,J}Y_{IJ}^2\le576NdR^2\mathbf1\) makes (17) bounded by a fixed-rank constant on the cutoff annulus and gives convergence to zero under the actual radial moments. The cubic multiplication terms are integrable by the same moments. This proves cutoff removal in (13). Equivalently, the established weighted-gradient moments put every linear \(Y_{IJ}u_a\) in the physical form domain and make the physical spectral form absolutely convergent. Neither argument invokes cyclicity of an unbounded trace.

## Transfer criterion

The mass breaks supercharge conservation by a physical multiplier of only first degree:

\[
[H,Q_\alpha]=i\sqrt N m^2\mathcal B_\alpha(X),
\qquad
[H,\mathcal B_\alpha(X)]=\frac i{\sqrt N}(-K_\alpha+2W_\alpha).
\tag{18}
\]

Thus \(\operatorname{ad}_H^2Q_\alpha=m^2(3K_\alpha-2Q_\alpha)\). In the physical eigenbasis, with \(\omega_{ab}=E_b-E_a\),

\[
(K_\alpha)_{ab}
=\frac{\omega_{ab}^2+2m^2}{3m^2}(Q_\alpha)_{ab},
\qquad
(W_\alpha)_{ab}
=\frac{m^2-\omega_{ab}^2}{3m^2}(Q_\alpha)_{ab}.
\tag{19}
\]

Define the positive even measure

\[
d\overline\nu_Q(\omega)
=\frac1{16}\sum_{\alpha,a,b}(p_a+p_b)|(Q_\alpha)_{ab}|^2
\,d\delta_{E_b-E_a}(\omega),
\qquad
\mathfrak m_j=\int\omega^j\,d\overline\nu_Q.
\tag{20}
\]

The already proved fixed-mass estimates control three moments:

\[
\mathfrak m_0=2\langle H-M\rangle=O(N^2),
\qquad
\mathfrak m_2=Nm^4\langle R^2\rangle=O(N^2),
\qquad
\mathfrak m_4=2m^4\langle T+4V-2F\rangle=O(N^2).
\tag{21}
\]

The fourth-moment relation is new as a physical transfer formula. Its compatibility with (19) reproduces the already known massive virial identity; no virial identity is counted as a new estimate.

The exact multiplication and differential commutators are

\[
[T,W_\alpha]=-\frac i{\sqrt N}\mathcal R_\alpha,
\qquad
[F,W_\alpha]=-\frac i{\sqrt N}\mathcal B_\alpha(G).
\tag{22}
\]

The first uses \(\Delta W=0\); Jacobi removes the three-gamma contribution in the second. Set

\[
\mathcal P_6
=\int\omega^2(\omega^2-m^2)^2\,d\overline\nu_Q
=\mathfrak m_6-2m^2\mathfrak m_4+m^4\mathfrak m_2\ge0.
\tag{23}
\]

Combining (19), (22), and the CAR square in (3) gives the exact positive-square identity

\[
\boxed{
\frac N{9m^4}\mathcal P_6
=\frac18\sum_\alpha\left\langle
\bigl(\mathcal B_\alpha(G)+\mathcal R_\alpha\bigr)^2\right\rangle
=U+\frac18\sum_\alpha\langle\mathcal R_\alpha^2\rangle
+\frac18\langle\mathcal C_G\rangle.
}
\tag{24}
\]

Inserting (4), taking for example \(\eta=4\), and retaining the nonnegative \(\mathcal R^2\) term proves the unconditional estimate

\[
\boxed{
U\le\frac{2N}{9m^4}\mathcal P_6+C_{m,I}N^3.
}
\tag{25}
\]

Consequently the new sufficient target is

\[
\boxed{
\mathfrak m_6=O_{m,I}(N^2)
\quad\Longleftrightarrow\quad
\mathcal P_6=O_{m,I}(N^2)
\quad\Longrightarrow\quad
\langle|\nabla V|^2\rangle=O_{m,I}(N^3).
}
\tag{26}
\]

The equivalence uses only (21). The final implication is sufficient; its converse is not asserted. In particular no separate upper estimate for every antisymmetric momentum component is assumed.

The radial transfer already established in the force source then gives \(\langle R^2|\nabla V|^2\rangle=O(N^4)\), the sufficient matrix response estimate \(\langle\operatorname{Tr}K_0^2\rangle=O(N^4)\), and the desired fixed-deletion Haar variance \(O(N^2)\). Those are consequences conditional on the new sixth-moment estimate, not conclusions established in this continuation.

## Remaining gap

The new thermal sign is essential. If only \(X_1\) is nonzero, then \(G=0\), but

\[
\mathcal C_G=-8iN\,\psi^{\mathsf T}(\Gamma^1\otimes L_1^3)\psi
\tag{27}
\]

is generally nonzero and can be made arbitrarily large in absolute value by scaling \(X_1\). Thus an absolute pointwise absorption by \(|G|^2\) is false. The crossed-Yukawa spectral argument proves the needed lower expectation bound without making that false replacement. On the commuting example it has the favorable sign in negative-Yukawa sectors, but the proof of (4) does not assume conditional fermionic equilibration.

There is no generic implication from (21) to \(\mathfrak m_6=O(N^2)\). For example the positive even measures

\[
\mu_N=N^2\delta_0+\frac{N^2}{2L_N^4}
(\delta_{L_N}+\delta_{-L_N}),
\qquad L_N\longrightarrow\infty,
\tag{28}
\]

have zeroth, second, and fourth moments bounded by constants times \(N^2\), while their sixth moment is \(N^2L_N^2\). This is only a test of an inference about positive measures, not a model of BFSS supercharge matrix elements. A successful estimate must exploit additional Hamiltonian structure to control high energy transfers.

The physical odd source also gives a resolvent identity and a Duhamel commutator bound in the supporting note. Fermionic Matsubara frequencies supply a resolvent parameter; they do not give a positive lower cutoff on physical energy transfers. The special identity \(\{Q_\alpha,\mathcal B_\alpha(\nabla\phi)\}=i\sqrt N[H,\phi]\) has zero thermal expectation by ordinary stationarity of a physical scalar multiplier. It does not imply that general odd anticommutators vanish in the ordinary trace. Neither observation bounds the sixth positive transfer moment.

The concrete remaining task is therefore to control \(\mathcal P_6/N^2\), or equivalently the second energy-transfer moment of the quadratic physical superpotential \(W_\alpha\), uniformly in rank at fixed positive mass and temperature interval. The complete cubic lower-bound calculation eliminates one actual thermal obstruction from that route. It does not supply the outstanding high-transfer estimate, an improved force power, potential-pin transport, full-sequence energy limits, mass removal, or the low-temperature coefficient.

## Check record

The odd-operator, supercharge-transfer, and force-current identities were derived in the focused physical odd probe. The cubic color/gamma decomposition was independently derived twice. The 81-current double-commutator sign, the retained kinetic first-order term, and the one-species Casimir were independently checked by the cross calculation and a separate algebra check. Lacia read both complete supporting sources and reconstructed the crossed-multiplier argument for this synthesis. The physical odd source author then read this complete synthesis, all 28 numbered displays and prose, and passed the equations, domain passage, rank orders, and conditional scope. Its sole wording correction clarified that the coefficient matrices used here are traceless before taking their antisymmetric parts; that correction is incorporated. The supporting notes retain the detailed calculations and their review boundaries. No canonical status, journal, or commit was changed by this subtask.
