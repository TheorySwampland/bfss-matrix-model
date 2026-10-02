# Corner coupling flow review

The complete [Corner coupling flow](corner-coupling-flow.md), including all nineteen numbered equations and its unnumbered arguments, passes this independent review. The exact interaction flow, the smooth physical singlet test, the negative-coupling instability, and the actual Gibbs virial identity have each been rederived. The coordinate dilation preserves the entropy of the corner marginal; the preceding partial trace need not preserve the entropy of the original state. The source states this distinction explicitly.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [Interacting rank control](interacting-rank-control.md) were read. The latter fixes the inherited Haar identity, the fourth-moment estimate for the actual Gibbs state, and the normalization of the alternating color tensor. No claim about a full-sequence thermal limit is used in this review.

## Coverage

| Source equation | Independent check | Result |
| --- | --- | --- |
| (1)–(3) | Rank normalization, partial trace, unitary dilation, and all four Hamiltonian coefficients | Pass |
| (4)–(6) | Nonnegativity of the added quartic, bracket-kernel embedding, and exact Haar closure | Pass |
| (7)–(8) | Direction of the observable flow, stable coefficient region, and semigroup identity | Pass |
| (9)–(11) | Physical energy defect and actual Gibbs virial identity with finite form expectations | Pass |
| (12)–(14) | Physical singlet state, operator domain, and every Gaussian moment | Pass |
| (15)–(17) | Conditional noise cancellation, exact positive defect, and all input energy terms | Pass |
| (18)–(19) | Unique inverse coefficient and singlet unboundedness for every negative added coupling | Pass |

Source (1)–(3), the physical defect (9), and the physical test apply for \(N>n\ge2\). The closed interaction identities (6)–(8) require \(N>n\ge3\). The source distinguishes these ranges explicitly and does not define a rank-two \(W_n\).

## Dilation coefficient

Write \(d=N^2-1\), \(d_n=n^2-1\), \(C=N^2-4\), \(\theta=n/N\), and \(\delta=d_n/d\). The undilated corner expectations of \(T,M,F\) have coefficients \(\delta/\theta,\delta\theta,\delta\theta\). The first two follow from color isotropy and the respective physical coefficients \(1/(2n)\) and \(nm^2/2\). For the Yukawa term, its alternating three-color tensor has squared norm \(2nd_n\) in the corner and \(2Nd\) in the full space. Their ratio is \(\delta\theta\). The symmetric invariant tensor cannot contribute to the alternating color contraction.

The unitary in source (2) sends the position expectation to \(sX\) and the momentum expectation to \(s^{-1}P\). Consequently its factors on \(T,M,F,V\) are \(s^{-2},s^2,s,s^4\). With \(s=\theta^{-1/2}\), these are \(\theta,\theta^{-1},\theta^{-1/2},\theta^{-2}\). They give the first three lines of source (3) immediately. They also identify the oscillator annihilation operator exactly:

\[
\sqrt{\frac n2}\,sX+\frac{i}{\sqrt{2n}}s^{-1}P
=\sqrt{\frac N2}\,X+\frac{i}{\sqrt{2N}}P.
\]

The exact inherited Haar coefficients can be rewritten as

\[
b_{N,n}=\frac{2\theta(1-\theta)N\delta}{C},
\qquad a_{N,n}=\theta^2\delta-\frac{b_{N,n}}N.
\]

Before dilation the quartic is \(\theta a_{N,n}V_N+nb_{N,n}G_N/4\). Multiplication by \(\theta^{-2}\) gives

\[
\delta\left(\theta-\frac{2(1-\theta)}C\right)V_N
+\delta\frac{N^2(1-\theta)}{2C}G_N,
\]

which verifies every coefficient in source (3). These are exact finite-rank statements with the prescribed Hamiltonian coefficients. No mass or temperature rescaling has been introduced.

Partial trace produces an \(SU(n)\)-invariant density matrix, which can have nontrivial charge support. The subsequent unitary commutes with that group action and preserves the entropy and charge probabilities of this marginal. Entropy preservation does not apply to the partial trace itself. No singlet output or Gibbs output is inferred.

## Bracket kernel

With the orthonormal wedge convention and the prescribed trace metric,

\[
L_rL_r^*=rI,
\qquad
\|P_{\mathrm{ad},r}(A\wedge B)\|^2
=\frac1r\|[A,B]\|_{\mathrm{HS}}^2.
\]

Summing over ordered species gives \(4V_r/r^2\). Subtracting this from the squared wedge norm \(G_r\), and multiplying by \(r^2/[2(r^2-4)]\), proves source (4)–(5), including \(W_r\ge0\).

The real decomposition used in the Haar source is

\[
\Lambda^2\mathfrak h_r=\mathfrak h_r\oplus\mathcal W_r,
\qquad
\dim\mathcal W_r=\frac{(r^2-1)(r^2-4)}2.
\]

For \(r\ge3\), the complexification of the second real summand is the conjugate pair with highest weights \(2\omega_1+\omega_{r-2}\) and \(2\omega_{r-1}+\omega_2\); at \(r=3\) these become \(3\omega_1\) and \(3\omega_2\). This is a real irreducible summand of complex type. An invariant self-adjoint real operator is scalar on it: the extra invariant complex structure is skew-adjoint and cannot occur in such an operator.

Let \(J\) denote the isometric corner embedding. Bracket preservation implies \(J\mathcal W_n\subset\mathcal W_N\). Thus the invariant average of the projection onto \(J\mathcal W_n\) is supported on \(\mathcal W_N\), is scalar there, and has trace \(\dim\mathcal W_n\). It is exactly

\[
\frac{d_n(n^2-4)}{dC}P_{\mathcal W_N}.
\]

The remaining prefactor is

\[
\frac{n^2}{2(n^2-4)}
\frac{N^2}{n^2}
\frac{d_n(n^2-4)}{dC}
=\delta\frac{N^2}{2C}.
\]

This proves the first part of source (6). Substitution of the definition of \(W_N\) into the quartic line of source (3) proves the second part. At rank two the bracket kernel has dimension zero and the displayed definition of \(W_2\) is \(0/0\); no continuity argument supplies the missing rank-two observable.

The finite fourth radial moment assumed in the source is appropriate. To distinguish the radius from the rank, put \(\mathcal R(X)^2=\sum_I\operatorname{Tr}X_I^2\). Since \(G_r\le\mathcal R(X)^4\) and \(W_r\le r^2G_r/[2(r^2-4)]\), that assumption gives the required added-quartic integrability. Generic finite physical energy alone does not imply this fourth moment in commuting valleys. The actual Gibbs state has the needed estimate from the inherited interacting source.

## Interaction flow

Linearity of the established expectation identities gives precisely

\[
\Phi_\theta(v,\xi,u)
=(\theta v,\sqrt\theta\,\xi,u+(1-\theta)v).
\]

This is a statement about the adjoint of the channel on invariant input expectations. It is not a transformation of Gibbs measures. Direct composition gives \(\Phi_\theta\Phi_\zeta=\Phi_{\theta\zeta}\), and direct substitution verifies both invariants in source (8).

For \(v,u\ge0\), the nonnegative quartics can be retained in the closed form. At fixed positive mass the pointwise bound \(\|F_r(X)\|\le c_r|X|\) makes every finite real Yukawa coefficient form-bounded relative to the oscillator with arbitrarily small relative bound. This gives the claimed lower-bounded confining family. It does not extend to the inverse physical coefficients with negative \(u\).

At the physical coefficient vector, source (3)–(4) differ from the original Hamiltonian by

\[
(\sqrt\theta-1)F_N+(1-\theta)(W_N-V_N)
=(1-\theta)\left(W_N-V_N-\frac{F_N}{1+\sqrt\theta}\right).
\]

This verifies source (9), including its sign and normalization.

## Gibbs stationarity

For the actual positive-mass Gibbs state, its finite energy and heat trace give finite entropy. The inherited moment estimates give separate integrability of \(T,V,M,|F|\), and give integrability of \(W\) through the fourth radial moment. A common bosonic dilation commutes with the gauge action. Its conjugation of the Gibbs density matrix preserves entropy and singlet support and has finite energy for every \(R>0\).

The Gibbs variational principle therefore gives a minimum at \(R=1\) of the explicit scalar function

\[
E(R)=R^{-2}\langle T\rangle+R^4\langle V\rangle
+R\langle F\rangle+R^2\langle M\rangle.
\]

Its derivative yields \(2\langle T\rangle=4\langle V\rangle+\langle F\rangle+2\langle M\rangle\). Combining this with \(H=T+V+F+M\) gives

\[
\langle F\rangle=\frac23\langle H\rangle
-2\langle V\rangle-\frac43\langle M\rangle.
\]

No generator-domain or unbounded-commutator identity is needed. As an additional algebraic check, the virial identity makes the entire energy difference equal to

\[
E(R)-E(1)=(R-1)^2\left[
\frac{2R+1}{R^2}\langle T\rangle
+(R^2+2R+3)\langle V\rangle+\langle M\rangle
\right]\ge0.
\]

Substituting the displayed expression for \(\langle F\rangle\) into source (9) gives all four coefficients in source (11). Its \(\theta\uparrow1\) value is \(\langle W-H/3+2M/3\rangle\). The fourth-moment and energy estimates give extensive bounds; neither this derivation nor those bounds establish a sign or a subextensive size for this quantity.

## Gaussian moment

The polynomial shear \((X_1,X_2,\ldots)\mapsto(X_1,X_2-\mathcal P(X_1),\ldots)\) has Jacobian one and polynomial inverse. The factors of \(\varepsilon\) are instead part of the Gaussian covariance and normalization. Pulling back this Gaussian by the shear gives the precise wavefunction in source (13). Polynomially weighted derivatives remain polynomially weighted Gaussian functions after the change of variables, proving the Schwartz assertion.

Both the shear and the Gaussian are equivariant under simultaneous conjugation. The fermion vacuum is invariant because the eight complex adjoint species transform by number-preserving color rotations with zero generator trace. Its two-fermion color contraction is proportional to \(\delta_{ab}\), so the alternating Yukawa color tensor has zero vacuum expectation pointwise in the bosonic coordinates. The resulting vector is an actual physical singlet with \(\langle F_N\rangle=0\), not a group average of a nonsinglet vector.

Schwartz decay gives all polynomial coordinate and momentum moments. Every polynomial differential expression appearing in the Hamiltonian maps this vector to another Schwartz vector. Smooth invariant compact cutoffs converge in the required graph and form norms, so the test uses the prescribed closure and regulator form. It is not a distribution supported on a commuting locus.

For the exact moments, put \(S_k=\operatorname{Tr}A^k\). The completeness relations for a trace-orthonormal traceless Hermitian basis are

\[
\sum_a t^aBt^a=\operatorname{Tr}(B)I-\frac BN,
\qquad
\sum_a(t^a)^2=\frac dN I.
\]

Wick contraction gives

\[
\mathbb ES_4=\frac{d(2N^2-3)}{N^3}.
\]

For a separate check of the cubic moment, define the real symmetric tensor \(q_{abc}=\operatorname{Tr}(t^{(a}t^bt^{c)})\). The completeness identities give

\[
\sum_a q_{aab}=0,
\qquad
\sum_{a,b,c}q_{abc}^2=\frac{d(N^2-4)}{2N}.
\]

The first identity removes every Wick pairing internal to a cubic factor. The six remaining pairings therefore give

\[
\mathbb ES_3^2=\frac6{N^3}\sum_{a,b,c}q_{abc}^2
=\frac{3d(N^2-4)}{N^4}.
\]

For any homogeneous degree-four polynomial \(Q(A)\), Gaussian integration by parts gives \(\mathbb E[S_2Q]=(d+4)\mathbb EQ/N\). Also \(NS_2\) is \(\chi_d^2\). These facts reproduce the third and fourth lines of source (14). Finally,

\[
\begin{aligned}
\mathbb E g(A,\mathcal P(A))
&=\mathbb E(S_2S_4)-\frac1N\mathbb ES_2^3-\mathbb ES_3^2\\
&=\frac d{N^4}\left[(N^2+3)(N^2-4)-3(N^2-4)\right]\\
&=\frac{d(N^2-4)}{N^2}.
\end{aligned}
\]

This is the moment of one unordered pair. The ordered \(G_N\) contains it twice, as the source explicitly states.

## Noise cancellation

For an independent traceless Gaussian \(C\), the same completeness identities give

\[
\mathbb EC^2=\frac d{N^2}I,
\qquad
\mathbb E(CBC)=-\frac B{N^2}
\quad(\operatorname{Tr}B=0),
\qquad
\mathbb E(\operatorname{Tr}BC)^2=\frac1N\operatorname{Tr}B^2.
\]

They prove both identities in source (15). Substitution into the source's unordered-pair expression for \(W_N-V_N\) gives zero conditionally on \(B\).

For the pair \((A,\mathcal P(A)+\varepsilon C_2)\), expansion in its second argument has zero mean linear term in \(C_2\); the quadratic noise term vanishes in \(W-V\) by the conditional identity. The remaining pair \((A,\mathcal P(A))\) commutes. For every pair involving \(X_j\), \(j\ge3\), condition on the other variables and use independence of \(C_j\). This includes the terms involving the nonlinear function of \(A\), and accounts for every unordered species pair.

The sole surviving expectation is consequently

\[
\frac{N^2}{N^2-4}\mathbb E g(A,\mathcal P(A))=d.
\]

Multiplication by \(\delta(1-\theta)\), with the zero Yukawa expectation, proves both identities in source (16). In a macroscopic rank sequence \(n/N\to\theta_0\in(0,1)\), its exact excess \((1-\theta)d_n\) is of order \(N^2\). This rules out a universal subextensive energy error on all physical singlet states of uniformly bounded energy density. It does not by itself control the entropy of the output or the Gibbs weight of this family.

## Input energy

The differential of \(\mathcal P\) is the self-adjoint real map

\[
D\mathcal P_A(H)=\{A,H\}-\frac{2\operatorname{Tr}(AH)}N I.
\]

Completeness gives the exact squared Hilbert–Schmidt norm

\[
\sum_a\|D\mathcal P_A(t^a)\|^2
=\frac{2(N^2-4)}N\operatorname{Tr}A^2.
\]

The \(A\)-component of the wavefunction's logarithmic gradient in source (13) is \(-N[A-\varepsilon^{-1}D\mathcal P_A(C_2)]/2\). Its mean cross term under the corresponding probability density is zero by conditioning on \(A\). Each of the other eight components is \(-NC_j/(2\varepsilon)\). Inserting their mean squared norms into the kinetic coefficient \(1/(2N)\) yields exactly the first line of source (17).

The identity

\[
\mathbb E\operatorname{Tr}\mathcal P(A)^2
=\frac{d(N^2-4)}{N^3}
\]

and the eight independent noise variances give the displayed mass energy. For the quartic, the eight pairs involving \(A\) contribute \(8\varepsilon^2d\); the seven pairs between \(\mathcal P(A)\) and the remaining noises contribute \(7(1-4/N^2)\varepsilon^2d\); the 28 pairs among the eight noise matrices contribute \(28\varepsilon^4d\). All cross terms average to zero. Their sum is the third line of source (17).

Thus all energy formulas pass with the physical kinetic and ordered-quartic normalizations. For fixed positive \(\varepsilon\) and fixed mass, their constants are independent of rank and the full input energy is \(O(N^2)\).

## Inverse instability

Solving the three affine equations \(\Phi_\theta(v,\xi,u)=(1,1,0)\) gives source (18) uniquely. Its negative \(u\) is outside the stable region already proved.

At any fixed rank \(r\ge3\), source (16)–(17) give \(\langle W_r\rangle=\langle V_r\rangle+(r^2-1)\), while \(\langle V_r\rangle\to0\) as \(\varepsilon\downarrow0\). For any finite \(v,\xi\) and \(u<0\), one can therefore fix a strictly positive \(\varepsilon\) with \(v\langle V_r\rangle+u\langle W_r\rangle<0\). No singular limiting wavefunction is used.

Only after fixing this smooth singlet does one let its common dilation parameter \(R\) increase. The kinetic, mass, and quartic factors are \(R^{-2},R^2,R^4\), while the Yukawa expectation remains zero. The negative quartic coefficient then proves source (19) and unboundedness below on genuine singlets. If desired, each dilated vector can be approximated by invariant compactly supported vectors with the same expectation to any fixed accuracy. Hence the instability is already visible on the original invariant smooth core; it is not an artifact of an enlarged domain.

## Scope

The source proves an exact closed interaction family and a precise obstruction to matching its physical endpoint by the inverse flow. It also supplies a valid physical test of the universal energy comparison and a rigorous thermal reformulation of the defect. The test is not the actual Gibbs state, and the thermal reformulation has no proved sign. Neither statement settles a pressure comparison.

The source correctly retains both missing issues: the corner output can be charged, and its interaction defect needs control in any variational argument. Full-sequence rank convergence, mass removal, and the prescribed low-temperature coefficient remain unresolved by this result.
