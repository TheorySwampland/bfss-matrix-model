# Fermion rotation susceptibility

The complete entry, problem, [susceptibility task](pinned-susceptibility-task18.md), [cross-operator comparison](pinned-cross-operator-response18.md), [thermal fluctuation subcheck](pinned-yukawa-fluctuation-subcheck18.md), and [parent mechanism](pinned-susceptibility-mechanism18.md) were read. Only this message file is written. The actual Gaussian label law stays fixed, and every state below is a genuine Gibbs state on the original full-singlet Hilbert space.

There is a separate quantitative upper mechanism: the 120 fermion rotation directions have an extensive total Kubo–Mori susceptibility, uniformly at all positive Yukawa coefficients in the deletion interval. The estimate follows from an exact finite-dimensional rotation Casimir and a Gibbs Ward identity. The radial Yukawa source is exactly orthogonal to every one of these directions in the same Kubo–Mori metric. Thus this supplies new transverse upper control but does not bound the requested radial removal remainder.

## State and moment

Fix \(m>0\), \(\beta\in[\beta_-,\beta_+]\Subset(0,\infty)\), \(\kappa>0\), and the original Gaussian instrument at resolution \(1/N\). Its law \(p_j\), branches \(\rho_j\), and raw centers \(C_j\) are not changed when \(\lambda\) varies. Write

\[
\begin{gathered}
d=N^2-1,\qquad R^2=\sum_I\operatorname{Tr}X_I^2,\qquad
U_j=\kappa N^2\|Q-C_j\|_{\mathrm F}^2,\\
H_{j,\lambda}=T+V+M+\lambda F+U_j,\qquad
\Gamma_{j,\lambda}=Z_{j,\lambda}^{-1}e^{-\beta H_{j,\lambda}},\qquad
\mu_{j,\lambda}=\langle F\rangle_{j,\lambda}.
\end{gathered}
\tag{1}
\]

Use the centered Kubo–Mori covariance with no factor of \(\beta\) in its definition. The parent mechanism, equations (13)–(18), proves the common coefficient domain, heat finiteness, Duhamel differentiation, and a summable moment dominator on every fixed compact coefficient interval. In particular, for \(0<\lambda_0\le\lambda\le L<\infty\), there is a constant \(B_R=B_R(m,I,\kappa,L)\), independent of rank, such that

\[
\sup_{\lambda\in[\lambda_0,L]}
\sum_jp_j\langle R^2\rangle_{j,\lambda}\le B_RN,
\qquad
\|F(X)\|\le\sqrt{32Nd}\,R.
\tag{2}
\]

Cauchy–Schwarz therefore gives

\[
\sup_{\lambda\in[\lambda_0,L]}
\sum_jp_j|\mu_{j,\lambda}|
\le\sqrt{32B_R}\,N\sqrt d
\le C_FN^2,
\qquad C_F:=\sqrt{32B_R}.
\tag{3}
\]

This also proves absolute countable finiteness before summing the Ward identities. Bosonic inversion fixes \(U_j\), including for an arbitrary raw center, and changes \(F\) to \(-F\). Thus \(\mu_{j,\lambda}\le0\) for \(\lambda>0\). In the actual deletion problem \(1-c\ge5/9\), so one may take \(\lambda_0=5/9\) and \(L=1\).

## Fermion orbit

Let \(\psi_r^a\), \(1\le r\le16\), be the real fermions in the normalization \(\{\psi_r^a,\psi_s^b\}=\delta_{rs}\delta_{ab}\). For \(r<s\) put

\[
G_{rs}=i\sum_{a=1}^{d}\psi_r^a\psi_s^a,
\qquad
\delta_{rs}A=i[G_{rs},A],
\qquad
T_{rs}=E_{rs}-E_{sr},
\qquad
L_{rs}=\delta_{rs}F.
\tag{4}
\]

Each \(G_{rs}\) is a bounded self-adjoint operator at fixed rank, is even in the CAR algebra, and commutes with the complete gauge action. Its unitary orbit preserves the physical space and every bosonic form domain. A direct CAR commutator gives \(\delta_{rs}\psi=T_{rs}\psi\). Consequently the Yukawa gamma matrices change by

\[
\delta_{rs}\Gamma^I=[\Gamma^I,T_{rs}],
\qquad
\delta_{rs}^2\Gamma^I=[T_{rs},[T_{rs},\Gamma^I]].
\tag{5}
\]

Here the notation means substitution of the displayed spin matrix into the Yukawa bilinear; no boson or color rotation is made. The bosonic Hamiltonian and pin commute with every generator in (4).

For a real symmetric \(s\times s\) matrix \(S\), elementary multiplication of the matrix units yields

\[
\sum_{r<s}[T_{rs},[T_{rs},S]]
=-2sS+2\operatorname{tr}(S)I.
\tag{6}
\]

Indeed \(\sum T_{rs}^2=-(s-1)I\) and \(\sum T_{rs}ST_{rs}=S^{\mathsf T}-\operatorname{tr}(S)I\). The prescribed real gamma matrices are symmetric and traceless. Taking \(s=16\) in (6) therefore proves the exact operator identity

\[
\boxed{\displaystyle
\sum_{1\le r<s\le16}\delta_{rs}^2F=-32F.
}
\tag{7}
\]

There are 120 generators. No assertion that all resulting operators are linearly independent is needed.

## Ward upper bound

For one generator, set \(H(t)=e^{itG_{rs}}H_{j,\lambda}e^{-itG_{rs}}\). Its heat trace is constant, while \(H'(0)=\lambda L_{rs}\) and \(H''(0)=\lambda\delta_{rs}^2F\). The first and second Duhamel derivatives give

\[
\langle L_{rs}\rangle_{j,\lambda}=0,
\qquad
\beta\lambda^2
\operatorname{Cov}_{{\rm KM},j,\lambda}(L_{rs},L_{rs})
=\lambda\langle\delta_{rs}^2F\rangle_{j,\lambda}.
\tag{8}
\]

In particular the curvature on the right is nonnegative for a positive coefficient. Summing (8) and using (7) gives

\[
\boxed{\displaystyle
\sum_{r<s}
\operatorname{Cov}_{{\rm KM},j,\lambda}(L_{rs},L_{rs})
=-\frac{32\mu_{j,\lambda}}{\beta\lambda}.
}
\tag{9}
\]

All terms on the left are nonnegative. Equations (3) and (9), with Tonelli's theorem, imply the rank-uniform actual-label upper estimate

\[
\boxed{\displaystyle
\sup_{\lambda\in[\lambda_0,L]}
\sum_jp_j\sum_{r<s}
\operatorname{Cov}_{{\rm KM},j,\lambda}(L_{rs},L_{rs})
\le\frac{32C_F}{\beta_-\lambda_0}\,N^2.
}
\tag{10}
\]

For any real coefficients \(t_{rs}\), positivity of the covariance matrix bounds the Kubo–Mori variance of \(\sum t_{rs}L_{rs}\) by \(\sum t_{rs}^2\) times the sum in (10). Thus (10) controls every source in this fermion rotation span. When expressed as the pressure Hessian for independent linear Hamiltonian sources, the covariance has the additional factor \(\beta^2\).

The justification does not require an unbounded rotation generator or a formal commutator trace. The finite fermion unitaries preserve the common form domain exactly. Rotated gamma matrices have the same one-particle Hilbert–Schmidt norm; their first two rotation derivatives have norms bounded by a fixed multiple of it. Hence the radius and \(F^2\) dominators from the parent mechanism also justify the derivatives in (8). This is valid inside the full-singlet heat trace.

## Orthogonal radial source

For a fixed observable \(A\) with the stated finite moments, differentiate its expectation along the same unitary orbit in two ways. Unitary conjugation of the state gives \(-\langle\delta_{rs}A\rangle\); linear response to \(H'(0)=\lambda L_{rs}\) gives \(-\beta\lambda\operatorname{Cov}_{\rm KM}(A,L_{rs})\). Therefore

\[
\boxed{\displaystyle
\beta\lambda\operatorname{Cov}_{{\rm KM},j,\lambda}(A,L_{rs})
=\langle\delta_{rs}A\rangle_{j,\lambda}.
}
\tag{11}
\]

Take \(A=F\), and then take \(A=G_B:=N^2\operatorname{tr}(BQ)\), where \(B\) is any fixed real symmetric flavor matrix. The first equality in (8), and the fact that \(G_B\) is bosonic, yield

\[
\operatorname{Cov}_{{\rm KM},j,\lambda}(F,L_{rs})=0,
\qquad
\operatorname{Cov}_{{\rm KM},j,\lambda}(G_B,L_{rs})=0.
\tag{12}
\]

Thus the new transverse sector is exactly orthogonal both to the radial Yukawa direction and to the Gram sector controlled by the pin-strength comparison. Bounding its covariance cannot bound the norm of the orthogonal radial source. This is a limitation of this particular actual-model Ward mechanism, not a counterexample to an extensive radial BFSS susceptibility.

The parent's equations (19)–(21) already identify a concrete sufficient remaining estimate. With its explicitly computed Clifford-four operator \(\mathcal F_4\), an upper bound at scale \(N^2\) for the following quantity would suffice:

\[
\sum_jp_j\left[
\langle\mathcal F_4\rangle_{j,\lambda}
-\mu_{j,\lambda}^2\right].
\tag{13}
\]

The scalar CAR contraction is already extensive. Neither (10) nor (12) supplies a sign or such an upper bound for (13). All subtractions here are within each actual label; no additional classical variance of label means is introduced.

## Finite orbit comparison

The same orbit gives a finite relative-entropy estimate, beyond the local Hessian statement. For real coefficients satisfying \(\sum_{r<s}t_{rs}^2=1\), put

\[
G=\sum_{r<s}t_{rs}G_{rs},\qquad
T_0=\sum_{r<s}t_{rs}T_{rs},\qquad
V_u=e^{iuG},\qquad F_u=V_uFV_u^*.
\tag{14}
\]

The real skew matrix \(T_0\) has squared Hilbert–Schmidt norm two. Its singular values occur in equal pairs, so \(\|T_0\|_{\rm op}\le1\). Conjugation preserves the one-particle Hilbert–Schmidt norm, and two commutators multiply its upper bound by at most four. The CAR trace-norm estimate used in (2) therefore gives \(\|\partial_u^2F_u(X)\|\le4\sqrt{32Nd}\,R\), uniformly for every real \(u\).

The rotated reference has the same partition function, and its logarithm is conjugated by \(V_u\). Thus the relative entropy has the exact finite identity

\[
D(\Gamma_{j,\lambda}\Vert V_u\Gamma_{j,\lambda}V_u^*)
=\beta\lambda\langle F_u-F\rangle_{j,\lambda}.
\tag{15}
\]

Its first derivative at zero vanishes by (8). Taylor's formula, the preceding second-derivative bound, and (2)–(3) control its actual-label average by \(2\beta_+LC_Fu^2N^2\). The direct bound \(\|F_u-F\|\le2\sqrt{32Nd}\,R\) gives the same estimate without \(u^2\). Combining them proves

\[
\boxed{\displaystyle
\sup_{\lambda\in[\lambda_0,L]}
\sum_jp_jD(\Gamma_{j,\lambda}\Vert V_u\Gamma_{j,\lambda}V_u^*)
\le2\beta_+LC_F\min\{u^2,1\}\,N^2.
}
\tag{16}
\]

The finite Yukawa moments justify (15) before summation; all its relative entropies are nonnegative. Every rotation acts on the physical Hilbert space and retains the actual label law. This is a quadratic reference-change cost for fermion rotations. Such a rotation preserves the one-particle norm and does not implement the contraction \(F\mapsto(1-c)F\).

## Review and boundary

An independent checker verified the CAR commutators, the coefficient \(32\) in (7), the sign and single power of \(\beta\) in (9), the full Ward identity (11), and both orthogonalities in (12). The parent separately completed the common-domain and countable moment argument used in (2). The exact connected Clifford-four calculation was independently checked by both branches and is linked rather than duplicated here.

The checker subsequently read all first 13 equations in this complete file and passed their moment and scope conditions. The finite-orbit identity, its second-derivative constant, and the improvement to \(\min\{u^2,1\}\) in (16) were also checked independently.

The result is a new extensive upper susceptibility statement for genuine physical pinned Gibbs states throughout the required positive coefficient interval. It neither transfers a covariance bound to the original Gaussian conditional branches nor proves \(\sum_jp_jD(\Gamma_{j,1}\Vert\Gamma_{j,1-c})=O(c^2N^2)\). A return from a selected nearby radial coefficient still requires control of that same radial susceptibility; the controlled fermion rotations do not implement radial coefficient deletion.
