# Yukawa current Casimir check

The complete [entry](../ENTRY.md), prescribed [problem](../input/problem.md), and [Yukawa instrument task](pinned-yukawa-instrument-task18.md) govern this calculation. This message independently derives the exact derivative current and a rank-uniform operator bound with all sixteen Majorana components retained. The representation-theoretic calculation and a separate sign check both pass. The decisive derivation was reported to the parent before this file was written. Only this message file is owned; no completed source or canonical file is changed.

The result, in exactly the convention \(\operatorname{Tr}(t^at^b)=\delta_{ab}\), is

\[
\boxed{
J_I^a=\frac i2f^{abc}\Gamma^I_{\alpha\beta}
\psi_\alpha^b\psi_\beta^c,
\qquad
\sum_{I=1}^9\sum_{a=1}^{N^2-1}(J_I^a)^2
\le240N(N^2-1)\,\mathbf1
\le240N^3\,\mathbf1.
}
\tag{1}
\]

This is an ambient fermion operator inequality and therefore holds on the complete physical Hilbert space. It does not discard fermionic sectors or assume that a sector is a singlet. The current-square estimate controls one ingredient of the proposed measurement work; it does not by itself control the anti-Hermitian connection or its momentum cross term.

## Current normalization

Let \(d=N^2-1\), and write \([t^a,t^b]=if^{abc}t^c\). The real \(f^{abc}\) are totally antisymmetric. The original Yukawa term is

\[
\begin{aligned}
F
&=-\frac12\sum_{I,\alpha,\beta}
\operatorname{Tr}\bigl(\psi_\alpha\Gamma^I_{\alpha\beta}
[X_I,\psi_\beta]\bigr)\\
&=\frac i2\sum_{I,a,b,c,\alpha,\beta}
x_I^af^{abc}\Gamma^I_{\alpha\beta}
\psi_\alpha^b\psi_\beta^c
=\sum_{I,a}x_I^aJ_I^a.
\end{aligned}
\tag{2}
\]

For example, the color trace before antisymmetrizing is
\(\operatorname{Tr}(t^b[t^a,t^c])=if^{acb}=-if^{abc}\), fixing the positive sign in (2). Equivalently this agrees with the completed operator convention \(F=(i/2)f^{abc}x_I^c\Gamma^I_{\alpha\beta}\psi_\alpha^a\psi_\beta^b\).

The coefficient of \(i\psi_\alpha^b\psi_\beta^c\) is real and antisymmetric in the combined color/spinor indices, because \(f\) is antisymmetric and \(\Gamma^I\) is symmetric. Thus every \(J_I^a\) is Hermitian. It is a constant quadratic Clifford operator, independent of the bosonic coordinates. No differentiation domain is required for the current operator itself.

## Eight Majorana sector

Fix one spatial index \(I\). The real symmetric matrix \(\Gamma^I\) squares to the identity. Conjugation by any other gamma matrix reverses it, so its positive and negative eigenspaces both have dimension eight. A real orthogonal spinor basis change therefore puts it in the form \(\operatorname{diag}(I_8,-I_8)\). The transformed Majoranas \(\chi_{+,r}^a,\chi_{-,r}^a\), \(1\le r\le8\), retain the CAR normalization \(\{\chi_{\sigma,r}^a,\chi_{\tau,s}^b\}=\delta_{\sigma\tau}\delta_{rs}\delta_{ab}\).

Define the Hermitian sector color charges

\[
Q_\pm^a=-\frac i2f^{abc}
\sum_{r=1}^8\chi_{\pm,r}^b\chi_{\pm,r}^c.
\]

Then the sign and coefficient of the current are exactly

\[
J_I^a=Q_-^a-Q_+^a,
\qquad
Q_F^a:=Q_+^a+Q_-^a
=-\frac i2f^{abc}\sum_{\alpha=1}^{16}\psi_\alpha^b\psi_\alpha^c.
\tag{3}
\]

The total \(Q_F^a\) is independent of the chosen spatial index and spinor basis. Direct use of the CAR gives

\[
[Q_\pm^a,\chi_{\pm,r}^b]
=if^{abc}\chi_{\pm,r}^c,
\qquad
[Q_\pm^a,Q_\pm^b]=if^{abc}Q_\pm^c,
\qquad
[Q_+^a,Q_-^b]=0.
\tag{4}
\]

The last equality follows because the two charges are even quadratic operators on disjoint Majorana sets. The diagonalizing spinor basis may be chosen with determinant one, by changing the sign of an eigenvector if necessary; its Clifford implementation preserves fermion parity. In any case the bound is on the full fermion space and uses no parity restriction.

Pair the eight real modes of one sector into four complex adjoint fermions:

\[
c_p^a=\frac{\chi_{2p-1}^a+i\chi_{2p}^a}{\sqrt2},
\qquad p=1,\ldots,4,
\qquad \{c_p^a,c_q^{b\dagger}\}=\delta_{pq}\delta_{ab}.
\]

The charge becomes

\[
Q^a=-if^{abc}\sum_{p=1}^4c_p^{b\dagger}c_p^c.
\tag{5}
\]

There is no normal-ordering shift: the possible contraction is proportional to \(f^{abb}=0\). Consequently, as a color representation, the sector is

\[
\mathcal F_8
\simeq\Lambda^\bullet(\mathfrak{sl}_N(\mathbb C)\otimes\mathbb C^4)
\simeq\bigl(\Lambda^\bullet\mathfrak{sl}_N(\mathbb C)\bigr)^{\otimes4}.
\tag{6}
\]

Its dimension is \(2^{4d}\). The two sectors together have the original dimension \(2^{8d}\); no fermion has been removed. Tensor-product grading causes no change to the even charge operators.

## Highest weight bound

Use the usual positive roots \(\alpha=e_i-e_j\), \(i<j\), in the traceless diagonal Cartan, and put \(\rho=\tfrac12\sum_{\alpha>0}\alpha\). The adjoint representation has each root once and \(N-1\) zero weights. An exterior-algebra occupation basis therefore has weights

\[
\mu=\sum_{\alpha>0}s_\alpha\alpha,
\qquad s_\alpha\in\{-1,0,1\}.
\]

Indeed the root \(\alpha\) and its negative can each be occupied zero or one time; their occupation difference is \(s_\alpha\). Zero-weight occupations do not affect \(\mu\). Thus

\[
2\rho-\mu=\sum_{\alpha>0}(1-s_\alpha)\alpha
\]

belongs to the nonnegative integral span of positive roots. For four exterior factors, every weight \(\nu\), and therefore every irreducible highest weight \(\lambda\) in (6), obeys

\[
8\rho-\lambda\in\sum_{\alpha>0}\mathbb Z_{\ge0}\alpha,
\qquad \lambda\le8\rho.
\tag{7}
\]

This is a bound on all irreducible summands, including multiplicities, rather than an assertion that the sector is irreducible. The weight \(8\rho\) itself occurs: occupy every positive-root mode in every one of the four factors. Since no greater weight occurs, this supplies a highest-weight vector of weight \(8\rho\).

## Casimir convention

The trace-orthonormal metric on diagonal traceless Hermitian matrices is the Euclidean metric on vectors \((h_1,\ldots,h_N)\) with sum zero. Thus \(|e_i-e_j|^2=2\). With this metric the quadratic Casimir is

\[
C(\lambda)=(\lambda,\lambda+2\rho),
\qquad
\|\rho\|^2
=\sum_{i=1}^N\left(\frac{N+1-2i}{2}\right)^2
=\frac{N(N^2-1)}{12}.
\tag{8}
\]

The absence of an extra factor \(1/2\) is essential. To check it directly, the two real trace-orthonormal generators for a positive root are \((E_{ij}+E_{ji})/\sqrt2\) and \(i(E_{ji}-E_{ij})/\sqrt2\). Their contribution to the Casimir is \(E_{ij}E_{ji}+E_{ji}E_{ij}\). On a highest-weight vector the raising operators vanish, leaving the Cartan contribution \(|\lambda|^2\) plus \(\sum_{\alpha>0}(\lambda,\alpha)=(\lambda,2\rho)\). This proves (8) in the stated normalization. As an additional check, the fundamental Casimir is \((N^2-1)/N\) and the adjoint Casimir is \(2N\), consistent with \(f^{acd}f^{bcd}=2N\delta_{ab}\).

Both \(\lambda\) and \(8\rho\) are dominant. Since their difference is in the positive root cone,

\[
C(8\rho)-C(\lambda)
=(8\rho-\lambda,10\rho+\lambda)\ge0.
\]

Every positive root has nonnegative inner product with a dominant weight; the \(10\rho\) term makes this manifest. The sector charge Casimir consequently has the operator bound

\[
\boxed{
C_8:=\sum_a(Q^a)^2
\le C(8\rho)\,\mathbf1
=80\|\rho\|^2\,\mathbf1
=\frac{20}{3}N(N^2-1)\,\mathbf1.
}
\tag{9}
\]

This proof applies to all \(N\ge2\). The compact color representation is unitary, so its finite-dimensional irreducible decomposition makes the scalar Casimir bounds an operator inequality.

## Current square

For the fixed spatial direction, write \(C_\pm=\sum_a(Q_\pm^a)^2\) and \(C_F=\sum_a(Q_F^a)^2\). Equation (3) gives the exact operator identity

\[
\sum_a(J_I^a)^2=2(C_++C_-)-C_F.
\tag{10}
\]

Using (9) in both sectors and retaining positivity of \(C_F\) proves

\[
\sum_a(J_I^a)^2
\le\frac{80}{3}N(N^2-1)\,\mathbf1-C_F
\le\frac{80}{3}N(N^2-1)\,\mathbf1.
\tag{11}
\]

The spinor diagonalization may differ with \(I\), but \(C_F\) does not. Summing the nine valid operator inequalities therefore proves (1), and also the slightly stronger statement

\[
\boxed{
\sum_{I,a}(J_I^a)^2+9C_F
\le240N(N^2-1)\,\mathbf1.
}
\tag{12}
\]

No simultaneous diagonalization of the nine gamma matrices is asserted. Restricting the resulting inequality to physical singlets is permitted, but setting the fermionic charge \(Q_F\) itself to zero in a general physical state would not be: the full Gauss constraint includes its bosonic charge as well. Dropping the nonnegative \(C_F\) gives the unconditional bound required by the instrument task.

For one fixed \(I\), the constant \(80N(N^2-1)/3\) in the last inequality of (11) is sharp on the fermion space. Each sector contains the representation of highest weight \(8\rho\). It is self-dual, because the longest Weyl element maps \(\rho\) to \(-\rho\). Coupling the two copies to a total color singlet gives \(C_F=0\) and \(C_+=C_-=80\|\rho\|^2\), attaining (11). No sharpness of the nine-direction sum 240 is claimed.

## Instrument boundary

Every current is bounded at fixed rank and acts only on the finite fermion factor, so (1) and (12) have no bosonic form-domain caveat. They justify an \(O(N^3)\) bound for the total current square in arbitrary states, including the complete actual Gibbs state and physical conditional branches.

The separate kinetic-channel problem is not solved by this estimate. In particular, it supplies no identity \(\int g\,\partial g=0\) for noncommuting matrix-valued Kraus functions. The anti-Hermitian connection and its momentum cross term must remain in the exact channel calculation. An \(O(1)\) bound for the positive derivative-square contribution, when obtained from (1) with the correct Fourier normalization, cannot be promoted to an \(O(1)\) total measurement-work bound without additional control of that cross term.
