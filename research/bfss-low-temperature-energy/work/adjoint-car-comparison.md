# Adjoint CAR comparison

This note gives an exact fermionic compression from the singlet sector of an internal BFSS block into sixteen copies of its adjoint multiplicity space. On a bounded-amplitude domain it proves an adjoint heat-trace lower bound with an energy allowance \(18M\), independent of the block rank and ambient coupling coefficient. The reverse constant-fermion contractions do not form an injective family, so this argument does not supply a charged-to-singlet upper bound.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [two-block Gauss heat comparison](two-block-gauss-heat.md) fix the physical conventions and explain the need to distinguish multiplicity traces from full isotypic traces.

## Hilbert space and operator

Fix an internal block rank \(n\ge2\), an ambient coefficient \(N\ge n\), and \(d_n=n^2-1\). Let \(\Omega\subset\mathbb R^{9d_n}\) be a nonempty gauge-invariant open Dirichlet domain satisfying

\[
\max_I\|A_I\|_{\rm op}<M,
\qquad M>0.
\tag{1}
\]

Parity invariance is not required for this note. The complete internal fermion space \(\mathcal F_n\) has dimension \(2^{8d_n}\), with
\(\{\psi_\alpha^a,\psi_\beta^b\}=\delta_{\alpha\beta}\delta_{ab}\).
On \(\mathcal H=L^2(\Omega)\otimes\mathcal F_n\), let

\[
\begin{aligned}
H&=H_{\rm sc}+F,\\
H_{\rm sc}
&=-\frac{\Delta}{2N}
+\frac N2\sum_{I<J}\|[A_I,A_J]\|_{\rm HS}^2
+\frac{Nm^2}{2}\sum_I\operatorname{Tr}A_I^2,
\qquad m\ge0,
\end{aligned}
\tag{2}
\]

where \(F\) is the original BFSS Yukawa term. Thus the kinetic, quartic, fermion, and mass coefficients retain their ambient normalization.

Write

\[
\mathcal H_0=\mathcal H^{SU(n)},
\qquad
\mathcal M_{\rm adj}
=(V_{\rm adj}\otimes\mathcal H)^{SU(n)}.
\tag{3}
\]

The adjoint representation is self-dual. If
\(\mathcal H=\bigoplus_\lambda V_\lambda\otimes\mathcal M_\lambda\),
then the second space in (3) is canonically isometric to the adjoint multiplicity space: the invariant line in
\(V_{\rm adj}\otimes V_{\rm adj}\) is normalized to unit length. Consequently,

\[
Z_0(u)=\operatorname{Tr}_{\mathcal H_0}e^{-uH_0},
\qquad
Z_{\rm adj}(u)
=\operatorname{Tr}_{\mathcal M_{\rm adj}}e^{-u h_{\rm adj}}
\tag{4}
\]

are a singlet trace and a multiplicity trace. The full adjoint isotypic trace would be \(d_n Z_{\rm adj}\); it is not used below.

The operators in (4) are the restrictions of \(H\) and \(1_{V_{\rm adj}}\otimes H\), respectively, with their Dirichlet form domains. Equation (1) makes \(\Omega\) bounded, the quartic and Yukawa coefficients bounded, and all these heat traces finite for \(u>0\), including at \(m=0\).

## Exact isometry and compression

For a singlet \(\phi\), define

\[
S_\alpha\phi
=\sum_{a=1}^{d_n}e_a\otimes\psi_\alpha^a\phi
\in\mathcal M_{\rm adj},
\qquad
J\phi=\frac1{\sqrt{8d_n}}
(S_1\phi,\ldots,S_{16}\phi).
\tag{5}
\]

The first assertion follows from covariance of the fermions and invariance of the adjoint metric. The CAR imply

\[
S_\alpha^*S_\alpha
=\sum_a(\psi_\alpha^a)^2
=\frac{d_n}{2}1,
\qquad
J^*J=1.
\tag{6}
\]

Thus \(J\) is an isometry from the singlet Hilbert space into sixteen copies of the adjoint multiplicity space.

The exact compression identity is

\[
\boxed{
J^*\left(\bigoplus_{\alpha=1}^{16}h_{\rm adj}\right)J
=H_0-\frac{F}{4d_n}.
}
\tag{7}
\]

Here (7) is first an identity of quadratic forms on the compact smooth singlet core; \(F\) on its right side is restricted to the singlet space.

To prove it, enumerate the \(16d_n\) Majoranas as \(\psi_p\). Every homogeneous Clifford quadratic satisfies

\[
\sum_{p=1}^{16d_n}\psi_pF\psi_p
=(8d_n-2)F.
\tag{8}
\]

Indeed, for a monomial \(\psi_r\psi_s\) with \(r\ne s\), every index \(p\notin\{r,s\}\) contributes
\(\frac12\psi_r\psi_s\), and each of the two remaining indices contributes
\(-\frac12\psi_r\psi_s\). The Yukawa operator is a sum of precisely such monomials, with no scalar term.

The scalar differential operator in (2) commutes with every constant fermion matrix. Hence

\[
\sum_p\psi_pH\psi_p
=8d_nH_{\rm sc}+(8d_n-2)F
=8d_nH-2F,
\]

which proves (7). In particular, the ambient kinetic coefficient \(1/(2N)\) is unchanged.

Constant fermion multiplication preserves \(H_0^1(\Omega)\) and commutes with the scalar form terms. The Yukawa operator is bounded on (1). Therefore (5) preserves the Dirichlet form domains, and (7) extends to them by closure. No assumption that the image of \(J\) is invariant under the target Hamiltonian is needed.

## Heat and count consequence

On (1),

\[
\|F\|\le72d_nM.
\tag{9}
\]

For completeness, diagonalize one matrix \(A_I\), with eigenvalues \(\lambda_1,\ldots,\lambda_n\). Its fermion contribution has norm

\[
\|F_I\|
=8\sum_{a<b}|\lambda_a-\lambda_b|
\le8n(n-1)M
\le8d_nM.
\]

This follows either by diagonalizing its fermion root oscillators or from the quadratic-Majorana formula
\(\|F_I\|=\frac14\operatorname{Tr}|\Gamma_I\otimes\operatorname{ad}A_I|\).
Summing the nine contributions gives (9).

Equations (7)–(9) imply

\[
J^*\left(\bigoplus_{\alpha=1}^{16}h_{\rm adj}\right)J
\le H_0+18M.
\tag{10}
\]

Let \(\mathcal N_0(E)\) and \(\mathcal N_{\rm adj}(E)\) count the corresponding eigenvalues, including multiplicity, below or equal to \(E\). The image under \(J\) of a singlet spectral subspace at energy at most \(E\) has the same dimension and target Rayleigh quotient at most \(E+18M\). The min–max principle therefore gives

\[
\boxed{
\mathcal N_0(E)
\le16\,\mathcal N_{\rm adj}(E+18M).
}
\tag{11}
\]

Equivalently, the ordered eigenvalues of the sixteen-copy target are bounded above by the singlet eigenvalues plus \(18M\). Summing their Boltzmann weights yields

\[
\boxed{
Z_{\rm adj}(u)
\ge\frac1{16}e^{-18uM}Z_0(u),
\qquad u>0.
}
\tag{12}
\]

The factor sixteen counts the target copies in (5); there is no extra adjoint dimension factor. This is a lower bound for the actual adjoint multiplicity trace, uniform in \(m\ge0\), \(n\), and the ambient \(N\).

## Reverse-frame obstruction

The reverse linear contractions are

\[
T_\alpha\Psi
=\sum_a\psi_\alpha^a\Psi_a,
\qquad
\Psi\in\mathcal M_{\rm adj}.
\tag{13}
\]

Their pointwise Gram matrix on \(V_{\rm adj}\otimes\mathcal F_n\) is

\[
\left(\sum_\alpha T_\alpha^*T_\alpha\right)_{ab}
=\sum_\alpha\psi_\alpha^a\psi_\alpha^b.
\tag{14}
\]

Its diagonal entries are \(8\), but (14) is not \(8\) times the identity: the off-diagonal Clifford bilinears remain. When \(d_n>16\), the domain of the combined contraction has dimension
\(d_n\dim\mathcal F_n\), whereas its target has dimension
\(16\dim\mathcal F_n\). It therefore has a nonzero common kernel, so it cannot yield a pointwise lower frame bound.

In fact, no family of constant equivariant fermion-only contractions
\(V_{\rm adj}\otimes\mathcal F_n\to\mathcal F_n\) can be injective, for any \(n\ge2\). Choose a highest weight \(\lambda\) occurring in the finite representation \(\mathcal F_n\) that maximizes its pairing with the Weyl vector. If \(\vartheta\) is the highest root, then \(V_{\lambda+\vartheta}\) occurs in
\(V_{\rm adj}\otimes V_\lambda\), while it cannot occur in \(\mathcal F_n\): its Weyl-vector pairing is strictly larger than the chosen maximum. Every such contraction kills this irreducible summand by Schur's lemma.

These are also obstructions on actual smooth equivariant sections, rather than only on an auxiliary fiber. The kernel is an invariant subspace of
\(V_{\rm adj}\otimes\mathcal F_n\). The generic simultaneous-conjugation orbit of nine matrices has only the center as stabilizer, which acts trivially on all the present representations. A local gauge slice in the open domain (1) therefore identifies the associated kernel bundle with a nonzero product fiber. A compactly supported smooth section of that bundle, extended equivariantly along the compact gauge orbit, lies in the adjoint Dirichlet core and is annihilated by the contractions.

This rules out the constant-fermion reverse-frame argument. It does not exclude coordinate-dependent maps, derivative maps, or a different charged-to-singlet heat comparison. No low-energy property of these kernel sections is asserted.

The [complete independent review](adjoint-car-comparison-review.md) passed all fourteen equations, including the isometry, exact compression, multiplicity normalization, heat and count directions, Dirichlet closure, and actual smooth-section reverse-frame obstruction.
