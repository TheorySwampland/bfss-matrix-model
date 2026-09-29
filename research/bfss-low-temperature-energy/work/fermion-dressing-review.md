# Fermion dressing review

The derivative estimate and dilute singlet count in [smooth-frequency multiplicity](smooth-multiplicity.md) pass independent review. Together with the previously reviewed [smooth-frequency trial](smooth-frequency-trial.md) and [inverse-gap bound](inverse-gap-bound.md), they give exponentially many actual singlet eigenstates below every fixed positive energy density, for sufficiently small positive regulator mass. This statement does not prove the thermal limits or the target equation of state.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), and [Gram entropy](gram-entropy.md) were read. This review reconstructs the representation argument and CAR normalization independently; separate algebra and representation checks agreed. Write \(d=N^2-1\), use \(q=8\) for the number of complex fermion species, and reserve \(m\) for the scalar regulator mass.

## Cutoff density

Let \(F_s=\sum_b c_{sb}^{\dagger}c_{sb}\), \(F=\sum_sF_s\), and let \(\rho\) be the normalized orthogonal projection onto the fermion singlets with \(F\le K\). The cutoff and singlet projections commute. The density is invariant under \(SU(N)\times U(q)\), commutes with each \(F_s\), and obeys

\[
\langle c_{sa}^{\dagger}c_{tb}\rangle
=p\delta_{st}\delta_{ab},\qquad
p=\frac{\langle F\rangle}{qd}.
\tag{1}
\]

The density is also real symmetric in the occupation basis associated with a real orthonormal basis of Hermitian color matrices. Indeed, the adjoint gauge matrices and their exterior powers are real orthogonal; their Haar average is a real orthogonal projection. The degree cutoff is real diagonal. This reality property is essential to the pair-covariance argument below; gauge invariance alone would not imply it.

## Color representation

For every \(N\ge3\),

\[
\Lambda^2\mathfrak{sl}_N
=\mathfrak{sl}_N\oplus R\oplus\overline R,
\qquad
\dim_{\mathbb C}R=\frac{d(d-3)}4.
\tag{2}
\]

Here is an explicit highest-weight proof, avoiding an unsupported irreducibility assertion. The bracket map \(\Lambda^2\mathfrak{sl}_N\to\mathfrak{sl}_N\) is surjective and supplies the adjoint summand. In its kernel, the nonzero vectors

\[
E_{1N}\wedge E_{1,N-1},\qquad
E_{1N}\wedge E_{2N}
\]

are annihilated by all simple raising operators. Their respective highest weights are

\[
\lambda_+=2\omega_1+\omega_{N-2},\qquad
\lambda_-=\omega_2+2\omega_{N-1}=\lambda_+^*.
\]

For \(N=3\), these formulas mean \(3\omega_1\) and \(3\omega_2\). They are distinct from each other and from the adjoint weight for every \(N\ge3\). The partition for \(\lambda_+\) is \((3,1^{N-3},0,0)\); the Weyl dimension product gives

\[
\dim R
=\frac{(N-1)(N-2)(N+1)(N+2)}4
=\frac{d(d-3)}4.
\]

The dimensions of the three exhibited irreducibles sum to \(d(d-1)/2\), exhausting the exterior square and proving (2).

Compact conjugation exchanges the inequivalent \(R\) and \(\overline R\). Hence the real orthogonal complement \(W\) of the adjoint summand in \(\Lambda^2V\) is irreducible over \(\mathbb R\), with

\[
\dim_{\mathbb R}W=\frac{d(d-3)}2.
\tag{3}
\]

Any invariant real symmetric operator on \(W\) is scalar: each of its real eigenspaces is invariant, so irreducibility leaves one eigenvalue. One should not claim that every invariant real operator is scalar; \(W\) has complex type. At \(N=3\), (2) reads \(28=8+10+\overline{10}\), and \(\dim_{\mathbb R}W=20\), so no exceptional denominator or representation coincidence occurs. At \(N=2\), \(\Lambda^2V=V\) and there is no complement.

## Pair estimate

For a complex skew color matrix \(A\), set

\[
B_s(A)=\frac12\sum_{b,c}A_{bc}c_{sb}c_{sc},\qquad
Q_s(A)=\langle B_s(A)^{\dagger}B_s(A)\rangle.
\]

The color covariance is a positive Hermitian form. For real \(A\), all matrices \(B_s(A)\) have real entries, so the reality of \(\rho\) makes its covariance real symmetric. Gauge invariance and (2)–(3) therefore make it scalar on the adjoint and \(W\), with no cross block; the same conclusion extends to complex coefficients.

Normalize \(f_{abc}\) by \(f_{acd}f_{bcd}=C_A\delta_{ab}\), where \(C_A=2N\). For one species put

\[
J_{a,s}=-if_{abc}c_{sb}^{\dagger}c_{sc},\qquad
C_{a,s}^{\dagger}=\frac12f_{abc}c_{sb}^{\dagger}c_{sc}^{\dagger}.
\]

CAR and Jacobi give the exact operator identity

\[
\sum_aJ_{a,s}^2
=C_AF_s-2\sum_aC_{a,s}^{\dagger}C_{a,s}.
\tag{4}
\]

For example, normal ordering the left side gives

\[
\sum_aJ_{a,s}^2=C_AF_s
+f_{abc}f_{ade}c_{sb}^{\dagger}c_{sd}^{\dagger}c_{sc}c_{se}.
\]

Jacobi gives \(f_{abc}f_{ade}-f_{adc}f_{abe}=f_{abd}f_{ace}\). Antisymmetrizing the creator indices therefore changes the quartic coefficient to \(f_{abd}f_{ace}/2\), which is exactly \(-2\sum_aC_{a,s}^{\dagger}C_{a,s}\) after reversing the annihilators. The norm of the color matrix \((f_{abc})_{bc}\) is \(C_A^{1/2}\), so positivity in (4) and averaging over the \(d\) adjoint directions give

\[
Q_s(A_{\rm ad})
\le\frac{\langle F_s\rangle}{2d}\|A_{\rm ad}\|_{\rm HS}^2.
\tag{5}
\]

In the coordinate basis \(b<c\) of \(\Lambda^2V\), the total trace of the pair covariance is

\[
\sum_{b<c}\langle n_{sb}n_{sc}\rangle
=\frac12\langle F_s(F_s-1)\rangle.
\]

Divide by (3), and use \(\|A\|_{\rm HS}^2=2\sum_{b<c}|A_{bc}|^2\), to obtain

\[
Q_s(A_W)
\le\frac{\langle F_s(F_s-1)\rangle}{2d(d-3)}
\|A_W\|_{\rm HS}^2.
\tag{6}
\]

No Wick or Gaussian factorization has been assumed. Species phase invariance kills \(\langle B_s^{\dagger}B_t\rangle\) for \(s\ne t\), and total number invariance kills two-creation and two-annihilation cross terms. With \(B(A)=\sum_s B_s(A)\), CAR and (1) give the exact identity

\[
\begin{aligned}
\langle(B-B^{\dagger})^{\dagger}(B-B^{\dagger})\rangle
={}&\frac q2\|A\|_{\rm HS}^2
-\frac{\langle F\rangle}{d}\|A\|_{\rm HS}^2
+2\sum_sQ_s(A).
\end{aligned}
\tag{7}
\]

The negative middle term is the Pauli depletion that must be retained. On the cutoff space,

\[
\sum_sF_s(F_s-1)\le(K-1)F.
\]

Consequently, (5)–(7) imply

\[
\boxed{
\langle(B-B^{\dagger})^{\dagger}(B-B^{\dagger})\rangle
\le\frac q2\|A\|_{\rm HS}^2
}\qquad(K\le d-3).
\tag{8}
\]

The slightly larger range \(K\le d-2\) also follows, but is unnecessary. For \(N=2\), the adjoint estimate alone proves (8) without a cutoff restriction.

## Number current

Define self-adjoint generators

\[
L_{bc}=-i\sum_s(c_{sb}^{\dagger}c_{sc}-c_{sc}^{\dagger}c_{sb}),
\qquad b<c.
\]

The one-species \(\mathfrak{so}(d)\) Casimir is exactly

\[
\sum_{b<c}L_{bc,s}^2=F_s(d-F_s).
\tag{9}
\]

This also follows by squaring each two-mode current, obtaining \(n_b+n_c-2n_bn_c\), and summing. Operator Cauchy–Schwarz over species gives

\[
\sum_{b<c}L_{bc}^2
\preceq q\sum_sF_s(d-F_s)\preceq qdF.
\tag{10}
\]

The adjoint current annihilates every vector in the support of \(\rho\). Its covariance therefore vanishes, including all cross terms with \(W\). The covariance on \(W\) is real symmetric and invariant, hence scalar. Reality here also follows without a real density: a commutator of two currents is another current, and its one-point function vanishes by gauge invariance. Dividing (10) by (3), with the same factor of two between the skew-matrix and exterior-square norms, proves

\[
\boxed{
\langle d\Gamma(M)^{\dagger}d\Gamma(M)\rangle
\le\frac{q\langle F\rangle}{d-3}\|M\|_{\rm HS}^2
}
\tag{11}
\]

for real skew \(M\). At \(N=2\), the entire current vanishes on singlets.

## Dressing derivative

Let \(\theta=\arctan(D_X/a)\), and take the explicit spin lift

\[
U_a(X)=\exp\left[-\frac i4\psi^{\mathsf T}
(\Gamma^2\otimes\theta)\psi\right].
\tag{12}
\]

For Majorana CAR \(\{\psi_i,\psi_j\}=\delta_{ij}\), its induced rotation is \(U_a^{\dagger}\psi U_a=O\psi\), with \(O=\exp(-i\Gamma^2\otimes\theta/2)\). The angle eigenvalues lie strictly between \(-\pi/2\) and \(\pi/2\); the vacuum overlap stays positive, fixing the same vacuum phase as in the original trial. Smooth functional calculus and the explicit exponential ensure global smoothness and gauge equivariance, including eigenvalue collisions.

Put \(c=\cos(\theta/2)\), \(s=\sin(\theta/2)\). In an adapted spin basis, \(O^{\mathsf T}\partial_ZO\) has diagonal block \(M=c\,\partial_Zc+s\,\partial_Zs\) and off-diagonal block \(iA\), where \(A=c\,\partial_Zs-s\,\partial_Zc\). The color matrix \(M\) is real skew, and \(A\) is imaginary skew. Its spin generator is

\[
U_a^{\dagger}\partial_ZU_a
=d\Gamma(M)+B(A)-B(A)^{\dagger}.
\tag{13}
\]

In a \(D_X\)-eigenbasis, writing \(H=D_Z\), the coefficients are

\[
M_{rs}=\frac{1-\cos((\theta_r-\theta_s)/2)}{\kappa_r-\kappa_s}H_{rs},
\quad
A_{rs}=\frac{\sin((\theta_r-\theta_s)/2)}{\kappa_r-\kappa_s}H_{rs},
\tag{14}
\]

with continuous divided-difference values on coincident eigenvalues. Because \(|\theta_r-\theta_s|<\pi\), the squared coefficient ratio is \(\tan^2((\theta_r-\theta_s)/4)\le1\). Thus

\[
\|M\|_{\rm HS}^2\le\|A\|_{\rm HS}^2,
\qquad
g_F(X;Z)=\frac q2\|A\|_{\rm HS}^2=4\|A\|_{\rm HS}^2.
\tag{15}
\]

The last normalization independently agrees with the divided differences of \(a/\sqrt{x^2+a^2}\) and \(x/\sqrt{x^2+a^2}\) in the original trial. Number invariance kills the current-pair cross term in (13). Equations (8), (11), and (15) establish the claimed bound:

\[
\boxed{
\operatorname{Tr}\rho(\partial_ZU_a)^{\dagger}(\partial_ZU_a)
\le\left(1+\frac{2\langle F\rangle}{d-3}\right)g_F(X;Z)
}\qquad(N\ge3,\ K\le d-3).
\tag{16}
\]

There is no omitted factor from the eight species, the Majorana normalization, or the exterior-square norm.

## Singlet count

The rank-restriction argument passes in every degree. For an invariant alternating form on \(\mathbb C^q\otimes\mathfrak{sl}_M\), first extend through \(A\mapsto A-\operatorname{tr}(A)1_M/M\). Schur–Weyl duality identifies the invariant multilinear matrix tensors with permutation contractions, hence products of traces of words. The spanning statement has no restriction on the tensor degree; see Theorem 5.18.4 and Proposition 5.19.1 of [Etingof et al., Introduction to Representation Theory](https://math.mit.edu/~etingof/representationtheorybook.pdf). Use the same contractions and species tensors at rank \(N\ge M\), and alternate the complete arguments. Restriction under \(A\mapsto\operatorname{diag}(A,0)\) reproduces every word trace, proving surjectivity. This is a map on invariant forms; dimension comparison for invariant vectors follows by duality. It is not an assertion that a block-included singlet vector stays invariant under \(SU(N)\).

Exterior duality with the trivial top determinant pairs degree \(r\) with \(q(M^2-1)-r\). Thus at least half of the full singlet dimension lies at or below the middle degree. The established positive character-integral bound is

\[
\log\dim\mathcal F_{s,M}^{(q)}
\ge\frac{q-1}{4}M(M-1)
+q(M-1)\log2-M(1-\log2)-\log M!.
\]

For \(q=8\), \(0<\delta\le4\), take \(M=\lfloor\sqrt{\delta/4}\,N\rfloor\). Its middle degree is at most \(\delta N^2\); the finite-rank correction is \(O(N\log N)\). Therefore

\[
\boxed{
\liminf_{N\to\infty}\frac1{N^2}
\log\dim\mathcal F_{s,N,\,F\le\lfloor\delta N^2\rfloor}
\ge\frac{7\delta}{16}.
}
\tag{17}
\]

Fermionic signs are handled by alternation of both the species and matrix arguments. Small-rank trace identities impose relations on the contractions, but do not obstruct their spanning property or their lift.

## Energy consequence

The dressing isometry preserves orthogonality and the entropy (17). The two-point function (1) scales the dressed Majorana covariance by \(1-2p\). Its Yukawa increase is therefore

\[
8p\,\mathbb E_L\operatorname{Tr}(D_X^2R_X)
\le L\langle F\rangle.
\]

The last step uses \(D_X^2R_X\preceq|D_X|\), \(\operatorname{Tr}D_X^2=2N\operatorname{Tr}X^2\), and Gaussian Cauchy–Schwarz. For the derivative increase, (16) and the original identity \(\sum_b(g_B+g_F)=2\mathcal B(X)\) give

\[
\frac1{2N}\mathbb E_L\sum_b
\left[\operatorname{Tr}\rho(\partial_bU_a)^{\dagger}(\partial_bU_a)-g_F(X;t^b)\right]
\le\frac{2\langle F\rangle}{d-3}\frac{\mathbb E_L\mathcal B(X)}N.
\tag{18}
\]

Fix \(0<\delta<1\); then \(K=\lfloor\delta N^2\rfloor\le d-3\) for all sufficiently large \(N\). Write

\[
b(a,L)=\frac{2\sqrt2}{\pi L}\operatorname{arsinh}\frac{\sqrt2L}{a}.
\]

The reviewed inverse-gap estimates and (18) imply the following bound for the mean energy \(\overline E_{N,m}\) of the dressed orthonormal family:

\[
\boxed{
\limsup_{N\to\infty}\frac{\overline E_{N,m}}{N^2}
\le\frac14(L^{-2}+m^2L^2)
+2(a^2+m^2)b(a,L)+(8+2\delta)b(a,L)^2+\delta L.
}
\tag{19}
\]

For any desired \(u>0\), first keep \(a>0\) fixed and take \(L\) large, then take a fixed \(\delta\in(0,1)\) sufficiently small, and finally take \(m\) small. These choices make the right side strictly below any prescribed fraction of \(u\), while (17) remains strictly positive. Every step respects the rank-first limit order.

For completeness, a mean-energy bound suffices for an actual spectral count. If a rank-\(A\) orthogonal family has mean energy at most \(E\) under a nonnegative Hamiltonian, and \(n(\Lambda)\) denotes its spectral count below \(\Lambda\), then the sum of its energy expectations is at least \(\Lambda[A-n(\Lambda)]\). Hence

\[
n(\Lambda)\ge A\left(1-\frac E\Lambda\right).
\]

Using \(\Lambda=uN^2\) and a fixed energy fraction below one leaves the entropy exponent in (17) unchanged. Thus for every \(u>0\) there are \(m_0(u)>0\) and \(s(u)>0\) such that, for every fixed \(0<m<m_0(u)\),

\[
\liminf_{N\to\infty}\frac1{N^2}
\log\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,uN^2]}(H_{N,m})
\ge s(u)>0.
\tag{20}
\]

Neither the proof nor (20) controls the rate at which \(s(u)\) vanishes as \(u\downarrow0\) sharply enough to obtain the proposed thermal power law. No full-sequence planar thermal limit is inferred.
