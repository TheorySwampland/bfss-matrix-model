# Regular auxiliary SU(2) reference

Lacia read the full [entry](../ENTRY.md) and [problem](../input/problem.md). This compact continuation uses the actual [tensor-color map](../work/nonlocal-singlet-projection.md), [local Yukawa compression](../work/correlated-color-amplification.md#exact-physical-marginal), and fixed-mass [actual Gibbs moment bounds](../work/singlet-rank-continuity.md#actual-gibbs-modulus). The [two-boson frame](pauli-bosonic-frame20.md) motivates the question but is not used as a thermal comparison.

A growing bosonic reference realizes a regular representation through angular momentum \(J\), at one common auxiliary occupation \(Q=6J+6\). Projection onto the complete auxiliary-color \(SU(2)\) then has an exact compressed source Gram operator. Its actual product-Gibbs defect is \(O(n^2/J^2)\). For the normalized projected state, the target Yukawa expectation is \(\langle F_n\rangle/2+O(n^3/J)\), so taking \(n\ll J\ll n^2\) removes this subgroup's thermal Gram defect at a subextensive auxiliary quadratic cost but retains the original Yukawa attenuation. No polar transport, entropy estimate, quartic comparison, or full \(SU(2n)\) projection bound is asserted.

The complete ten-equation derivation passes the [focused root review](regular-su2-reference-review21.md). The review records the root's contribution to the reference construction and the separate check of the completed proof.

## Ambient angular momentum

Fix \(m>0\), a compact inverse-temperature interval \(I\Subset(0,\infty)\), \(n\ge2\), and \(M=2n\). Let \(\rho_n\) be the actual full physical rank-\(n\) Gibbs state and \(\rho=\rho_n^{\otimes4}\). Let \(E\) be the isometric inclusion of the four independent physical source copies into their complete ambient boson/fermion Fock space. The subgroup \(\mathsf H=I_n\otimes SU(2)\) fixes source channel zero, rotates channels \(1,2,3\) as a real vector, and acts separately on the auxiliary modes. Its source representation is denoted \(U_{\rm src}\). It does not generally preserve \(\operatorname{Ran}E\).

Write \(d=n^2-1\), \(D=9d\), \(r_2=\langle R_n^2\rangle_{\rho_n}\), and \(p_2=\langle P_n^2\rangle_{\rho_n}=2n\langle T_n\rangle_{\rho_n}\). Gauge and \(\operatorname{Spin}(9)\) invariance make the one-copy bosonic covariances scalar in the \(D\) position or momentum coordinates. The complete Majorana covariance is \(\langle\psi_\alpha^a\psi_\beta^b\rangle=\delta_{\alpha\beta}\delta_{ab}/2\). Ambient expectations under \(\rho\) mean compression with \(E\) before taking the physical trace. For cyclic \((i,j,k)\), the ambient generators and a sufficient thermal bound are

\[
\begin{aligned}
L_i&=L_i^B+L_i^F,\qquad
L_i^B=\sum_{I,a}(x_{j,I}^aP_{k,I}^a-x_{k,I}^aP_{j,I}^a),
&L_i^F&=-i\sum_{\alpha,a}\psi_{j,\alpha}^a\psi_{k,\alpha}^a,\\
\langle(L_i^B)^2\rangle_\rho&\le\frac{4r_2p_2}{9d},
&\langle(L_i^F)^2\rangle_\rho&=4d,\qquad
\langle\{L_i^B,L_i^F\}\rangle_\rho=0,\\
\operatorname{Tr}\rho E^*\mathcal CE
&\le\frac{4r_2p_2}{3d}+12d
\le C_{m,I}n^2,
&\mathcal C&=\sum_{i=1}^3L_i^2.
\end{aligned}
\tag{1}
\]

For the bosonic inequality, put \(A=\sum x_jP_k\) and \(B=\sum x_kP_j\). Product factorization and the scalar covariances give \(\langle A^2\rangle=\langle B^2\rangle=r_2p_2/D\), and \((A-B)^2\le2A^2+2B^2\) as a quadratic form. The fermionic square follows from the two independent one-copy covariances. Each mixed boson/fermion term is odd in the fermions of each participating copy, so its product-Gibbs mean vanishes. These form computations require only the separate finite position and kinetic means; finite oscillator approximation gives their domain extension. The inherited bounds \(r_2=O_{m,I}(n)\) and \(p_2=O_{m,I}(n^3)\) give the last inequality. No stationarity identity for an unbounded dilation operator is needed.

## Fixed-occupation regular reference

Take an integer \(J\ge1\) and \(Q=6J+6\). In three of the nine auxiliary spatial species, use vector Bargmann variables \(u,v,w\in\mathbb C^3\). For each \(0\le j\le J\), let \(\mathcal H_j(w)\) be the degree-\(j\) harmonic polynomials in \(w\), carrying spin \(j\), and choose

\[
\begin{gathered}
\epsilon_j\in\{0,1\},\qquad
\epsilon_j\equiv Q-j\pmod2,\qquad
r_j=\frac{Q-j-3\epsilon_j}{2}\ge2j,\\
\mathcal H_j(w)\,
\det(u,v,w)^{\epsilon_j}
(u\cdot u)^a(v\cdot v)^{r_j-a},
\qquad a=0,\ldots,2j.
\end{gathered}
\tag{2}
\]

Every displayed copy has total occupation \(Q\). The determinant and the two squared lengths are invariant under the proper rotations in \(\mathsf H\). The \(2j+1\) copies are linearly independent: after removing the common nonzero determinant factor, varying \(u\cdot u\) and \(v\cdot v\) independently forces every coefficient in \(\mathcal H_j(w)\) to vanish in any proposed relation. Their invariant Bargmann inner product has the form of the spin-\(j\) identity tensored with a positive multiplicity Gram matrix. Orthonormalizing that finite matrix gives an isometric \(V_j\otimes\mathbb C^{2j+1}\) inside the same occupation sector. Distinct spins are orthogonal. The remaining auxiliary bosonic modes are in their oscillator vacuum, and all auxiliary fermions are in their exterior vacuum; no physical fermion mode is removed.

Choose orthonormal vectors \(e_{jm}\) in \(V_j\) and \(f_{jm}\) in its multiplicity space. The normalized reference and its matrix coefficient are

\[
\begin{aligned}
d_j&=2j+1,\qquad
\mathcal D_J=\sum_{j=0}^Jd_j^2
=\frac{(J+1)(2J+1)(2J+3)}3,\\
\chi_J&=\mathcal D_J^{-1/2}
\sum_{j=0}^J\sqrt{d_j}\sum_{m=-j}^j e_{jm}\otimes f_{jm},
&Q_{\rm aux}^B\chi_J&=Q\chi_J,\\
\langle\chi_J,V(h)\chi_J\rangle
&=\mathcal D_J^{-1}\sum_{j=0}^Jd_j\,\operatorname{char}_j(h).
\end{aligned}
\tag{3}
\]

Let \(W_J\) be the tensor-color isometry with this auxiliary bosonic state and the invariant auxiliary fermion vacuum. Let \(P_{\mathsf H}\) be the target projection onto this complete subgroup's singlets, and let \(P_J\) denote the ambient source projection onto spins \(0,\ldots,J\). Character orthogonality gives the exact identity

\[
\begin{aligned}
\mathcal V_J&=\sqrt{\mathcal D_J}\,P_{\mathsf H}W_J,\qquad
G_J=\mathcal V_J^*\mathcal V_J=E^*P_JE,\qquad 0\le G_J\le I,\\
a_J&=\operatorname{Tr}(\rho G_J),\qquad
1-a_J=\operatorname{Tr}\rho E^*(I-P_J)E
\le\frac{\operatorname{Tr}\rho E^*\mathcal CE}{(J+1)(J+2)}
\le\frac{C_{m,I}n^2}{(J+1)(J+2)}.
\end{aligned}
\tag{4}
\]

All representations here have integer spin, since the center of \(SU(2)\) acts trivially on the adjoint color variables. Thus the first excluded Casimir value is \((J+1)(J+2)\). The identity follows by integrating the matrix coefficient in (3) against \(U_{\rm src}(h)\), before compressing with \(E\). It makes no claim that \(P_J\) preserves the physical source space.

For sufficiently large \(J/n\), \(a_J\ge1/2\). The concrete normalized output is

\[
\Xi_J=\frac{\mathcal V_J\rho\mathcal V_J^*}{a_J},
\qquad
\operatorname{Tr}\!\left(P_{\mathsf H}W_J\rho W_J^*P_{\mathsf H}\right)
=\frac{a_J}{\mathcal D_J},
\qquad
\Xi_J\ \hbox{is supported in }\
Q_{\rm aux}^B=Q,\quad N_{\rm aux}^F=0.
\tag{5}
\]

This state is a subgroup singlet. The scaled Gram defect in (4) is small even though the actual projection success probability in (5) is of order \(J^{-3}\). The definition is a normalized filtered state, not the polar isometry applied to a selected Gibbs state.

## Actual Yukawa expectation

Let \(\mathcal O\) be the target Yukawa expression retaining only source bosonic and source fermionic fields, written on the ambient source space in the canonical dilation. Equivalently, evaluate the auxiliary bosonic coordinates at zero and compress the auxiliary fermions to their invariant vacuum. A possible term with one source boson and two auxiliary fermions vanishes through \(\operatorname{Tr}t_a=0\), so these definitions agree. Setting this invariant auxiliary sector to zero is equivariant under \(\mathsf H\). The inherited local singlet compression and pointwise Yukawa estimate therefore give

\[
\begin{gathered}
[\mathcal O,U_{\rm src}(h)]=0,\qquad
[\mathcal O,P_J]=0,\qquad
E^*\mathcal OE=\frac12F_n^{(0)},\\
\mathcal O^2\le16M(M^2-1)R_\Sigma^2,\qquad
R_\Sigma^2=\sum_{\mu=0}^3R_\mu^2,\qquad
b_n:=\operatorname{Tr}\rho E^*\mathcal O^2E
\le C_{m,I}n^4.
\end{gathered}
\tag{6}
\]

The square estimate follows by pointwise compression of \(F_M^2\le32M(M^2-1)R_M^2\). For source-only coordinates the canonical \(k=2\) dilation gives \(R_M^2=R_\Sigma^2/2\); the matrix compression inequality bounds the square of the compressed operator by the compression of its square. The final estimate uses \(\langle R_\Sigma^2\rangle_\rho=4r_2\). Also, \(R_\Sigma^2\) commutes with \(P_J\), so its output expectation is at most \(4r_2/a_J\). The fixed auxiliary occupation gives a finite auxiliary radius mean. Thus the complete target Yukawa expectation in (7) is well defined by the same pointwise square bound.

The subgroup projection preserves the auxiliary bosonic number and the auxiliary exterior vacuum separately. Every remaining Yukawa monomial either contains one auxiliary boson, which changes \(Q_{\rm aux}^B\) by one, or an odd number of auxiliary fermions. The latter has zero vacuum compression; the possible term with two auxiliary fermions and one source boson was already zero in defining \(\mathcal O\). Hence all remaining target Yukawa expectations vanish in (5). Since \(\mathcal O\) is subgroup invariant, projection and character integration now give

\[
\begin{aligned}
\operatorname{Tr}(\Xi_JF_M)
&=\frac{\operatorname{Tr}\rho E^*\mathcal OP_JE}{a_J}
=\frac{f_n-t_J}{a_J},\\
f_n&=\frac12\langle F_n\rangle_{\rho_n},\qquad
t_J=\operatorname{Tr}\rho E^*\mathcal O(I-P_J)E,\qquad
|t_J|\le\sqrt{b_n(1-a_J)}.
\end{aligned}
\tag{7}
\]

For the last inequality, apply Hilbert–Schmidt Cauchy–Schwarz to \(\mathcal OE\sqrt\rho\) and \((I-P_J)E\sqrt\rho\). The finite square moment in (6) supplies the required domains. The expectation identity can first be checked with a finite scalar radius cutoff, which commutes with the rotations, and then extended by the same square estimate. No weighted angular tail or higher moment is needed.

Equations (4), (6), and (7), together with \(|f_n|=O_{m,I}(n^2)\), yield the actual estimate

\[
\boxed{
\left|\operatorname{Tr}(\Xi_JF_M)
-\frac12\langle F_n\rangle_{\rho_n}\right|
\le\frac{\sqrt{b_n(1-a_J)}+|f_n|(1-a_J)}{a_J}
\le C_{m,I}\frac{n^3}{J}
\quad\text{when }J/n\text{ is sufficiently large}.
}
\tag{8}
\]

In the inherited small-mass, low-temperature region where \(-\langle F_n\rangle_{\rho_n}\ge c_bn^2/2\), this in particular gives

\[
\operatorname{Tr}(\Xi_JF_M)
-4\langle F_n\rangle_{\rho_n}
\ge\frac{7c_b}{4}n^2-C_{m,I}\frac{n^3}{J}.
\tag{9}
\]

Thus a reference making the subgroup Gram thermally close to the identity still leaves an extensive Yukawa deficit relative to the four source copies. This is a comparison of actual Yukawa expectations, not a lower bound on the full energy or free-energy cost.

## Quadratic shift and scope

The common reference occupation provides an exact intertwining, on finite oscillator vectors and then as a quadratic form:

\[
\begin{aligned}
Q_{M,m}^B\mathcal V_J
&=\mathcal V_J(Q_\Sigma+Q),\\
H_M^0\mathcal V_J
&=\mathcal V_J\left(H_\Sigma^0+m\left[Q+\frac{27}{2}\right]\right),
\qquad
H_\Sigma^0=\sum_{\mu=0}^3(T_n^\mu+\mathsf M_{n,m}^\mu).
\end{aligned}
\tag{10}
\]

Here \(P_{\mathsf H}\) commutes separately with source and auxiliary oscillator number. For \(n\ll J\ll n^2\), the additional auxiliary quadratic term \(m(Q+27/2)\) is \(o(n^2)\). This does not estimate the change in the normalized source quadratic expectation caused by filtering. Nor does it control output entropy, the target quartic term, the interaction pulled back by the polar map, or the subsequent full \(SU(2n)\) singlet projection. That full projection need not preserve auxiliary occupation or the auxiliary fermion vacuum. The new construction therefore identifies an actual subgroup Gram and Yukawa estimate while leaving the pressure-recovery question open.
