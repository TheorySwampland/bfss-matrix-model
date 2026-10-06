# Physical separated pin review

**Verdict: passed.** Lacia independently checked all thirteen equations of [physical separated pin](physical-separated-pin.md), including the mixed character contraction, exceptional rank, physical form identity, coefficient estimates, and conditional consequence of the additional trace moment. Every coefficient, sign, rank factor, and constant \(5,10,13,15\) is correct. The canonical transcription preserves the checked equations and their scope.

The completed [pin transport theorem](corner-gram-pin-transport.md) supplies the fourth projection moment and recorded-reference identities. The decisive mixed contraction was independently recomputed in the separate [character check](../msg/pin-twirl-character-check18.md), without reading the derivation's scratch program. The [detailed first audit](../msg/pin-twirl-review18.md) records the complete calculation. The full [entry](../ENTRY.md) and [problem](../input/problem.md) were read in the continuation work.

The physical separated pin is exactly the invariant quartic in (7), as an equality of restricted closed forms. The additional single-trace estimate (13) would imply the stated sharper costs, but is not established for actual Gibbs states. The concrete physical Gaussian-orbit construction below shows that the listed radius and energy bounds alone cannot imply it. That supporting example and its constants also passed an independent final check; it is explicitly a non-Gibbs example.

## Mixed contraction

For the traceless compressions

\[
X_P=PXP-\frac{\operatorname{Tr}(PX)}nP,
\qquad
Y_P=PYP-\frac{\operatorname{Tr}(PY)}nP,
\]

one has \(g_P(X,Y)=\operatorname{Tr}(X_PY_P)\in\mathbb R\). Its mean is \(\alpha\operatorname{Tr}(XY)\), either by the adjoint-projector mean or directly from the second projection moment. Thus the variance uses the real square, and centering subtracts only \(\alpha^2(\operatorname{Tr}XY)^2\).

The independent contraction constructs the five \(S_4\) characters from the trivial and sign representations, the standard letter representation, its sign twist, and the pairing representation with its constant line removed. For \(\mathcal X=X\otimes Y\otimes X\otimes Y\), the extra permutation combination is exactly

\[
V_{(12)(34)}-\frac2nV_{(12)}+\frac1{n^2}I.
\]

Only nine resulting permutations survive tracelessness: one pairing contributes \(\operatorname{Tr}(X^2)\operatorname{Tr}(Y^2)\), two pairings contribute \((\operatorname{Tr}XY)^2\), four four-cycles contribute \(\operatorname{Tr}(X^2Y^2)\), and two alternating four-cycles contribute \(\operatorname{Tr}(XYXY)\).

Writing character values by cycle class as \(\chi_1,\chi_2,\chi_{22},\chi_3,\chi_4\), direct permutation multiplication gives

\[
\begin{aligned}
K_a&=(1+n^{-2})\chi_{22}-2n^{-1}\chi_4,\\
K_b&=\chi_1+\chi_{22}-2n^{-1}(\chi_2+\chi_4)+2n^{-2}\chi_{22},\\
K_c&=2\chi_2+2\chi_4-4n^{-1}(\chi_3+\chi_{22})+4n^{-2}\chi_4,\\
K_e&=2\chi_2-4n^{-1}\chi_3+2n^{-2}\chi_4.
\end{aligned}
\]

Substituting the independently constructed characters reproduces every entry of the source's mixed table. Multiplication by \(f^\lambda h_\lambda(n)/(24h_\lambda(N))\), summation, and subtraction of \(\alpha^2\) only from the \(b\) column give exactly (3)–(4). The independent symbolic calculation checks all four rational differences as identically zero; the character tables and finite sums in its record are sufficient to reproduce the calculation without the temporary script. No omitted invariant term survives the mixed contraction.

The scalar specialization \(Y=X\) is a consistency check, not the derivation of the mixed terms. It gives the known two coefficients because the first two and last two trace classes merge.

## Exceptional rank

At \((N,n)=(3,2)\), the four admissible partition prefactors are

\[
\left(t_{(4)},t_{(31)},t_{(22)},t_{(211)}\right)
=\left(\frac1{72},\frac1{40},\frac1{72},0\right).
\]

The four mixed uncentered coefficients are therefore

\[
\left(\frac{23}{720},\frac{41}{360},\frac1{90},\frac{13}{180}\right).
\]

Subtracting \(\alpha^2=9/64\) from the second entry gives exactly equation (5). No rank-four denominator is evaluated at its singular point.

There is also an independent check that does not use the projection character sum. Write \(P=I-uu^*\) with a Haar unit vector \(u\in\mathbb C^3\), put \(t=\operatorname{Tr}(XY)\) and \(C=XY+YX\), and expand

\[
g_P(X,Y)=t-u^*Cu+\frac12(u^*Xu)(u^*Yu).
\]

The elementary unit-vector moment formula through order four gives the alternative valid coefficient vector

\[
\left(\frac1{1440},-\frac{257}{2880},\frac{49}{360},\frac{97}{720}\right).
\]

The difference from (5) is \((1/32,1/16,-1/8,-1/16)\), which multiplies the identically zero polynomial

\[
\operatorname{Tr}(X^2)\operatorname{Tr}(Y^2)
+2(\operatorname{Tr}XY)^2
-4\operatorname{Tr}(X^2Y^2)-2\operatorname{Tr}(XYXY).
\]

This identity is the degree-two polarization coefficient of the traceless three-dimensional relation \(\operatorname{Tr}Z^4=(\operatorname{Tr}Z^2)^2/2\). It verifies both the exceptional formula and the source's warning about nonunique coefficient presentations.

## Invariant physical pin

For a fixed configuration, the corner Gram entry is \(g_P(X_I,X_J)/N\). Hence the factor \(N^2\) in (6) cancels the two Gram denominators when its Haar average is expressed through the variance. Summing the four invariants over all ordered flavor pairs gives

\[
\begin{aligned}
\sum_{I,J}\operatorname{Tr}(X_I^2)\operatorname{Tr}(X_J^2)
&=N^2(\operatorname{tr}Q)^2,\\
\sum_{I,J}(\operatorname{Tr}X_IX_J)^2
&=N^2\|Q\|_{\rm F}^2,\\
\sum_{I,J}\operatorname{Tr}(X_I^2X_J^2)&=\operatorname{Tr}S^2.
\end{aligned}
\]

For Hermitian \(X,Y\),

\[
\|[X,Y]\|_{\rm HS}^2
=2\operatorname{Tr}(X^2Y^2)-2\operatorname{Tr}(XYXY).
\]

With \(V_N=(N/4)\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2\), this proves (8) and its exact coefficient \(-2eV_N/N\) in (7). The term has a negative sign. The full quartic remains nonnegative because it is the Haar average of (6), not because each displayed invariant coefficient is positive.

The physical form identity (9) is valid on its complete natural form domain. For an invariant fermion-valued vector, its pointwise norm is gauge invariant because the fermionic gauge action is unitary. For every nonnegative scalar multiplication function \(V\), Haar averaging and Tonelli therefore give

\[
\int V(X)|f(X)|^2\,dX
=\int\overline V(X)|f(X)|^2\,dX,
\]

including infinite values. Thus the multiplication-form domains on the physical space agree, not merely their compact-core values. Polarization gives the corresponding sesquilinear equality. The positive form additions to \(H_{N,m}+U_j\) are consequently identical closed forms and have the same associated self-adjoint operator.

Equivalently, on a suitable invariant multiplication core, \(P_{\rm phys}M_VP_{\rm phys}=M_{\overline V}P_{\rm phys}\). This uses the combined orbital and fermionic action; it does not drop the fermionic singlet condition. No projection is moved through an exponential. The genuine separated reference is therefore exactly the full-rank physical Gibbs state of the invariant right side of (9), with the original interaction and Gauss constraint retained.

## Coefficient allowance

For \(N\ge4\), divide (4) by

\[
\alpha(1-\alpha)
=\frac{(n^2-1)(N-n)(N+n)}{d^2}.
\]

The useful normalized coefficients become

\[
\frac a{\alpha(1-\alpha)}
=\frac{dP_a}{N^2n\Delta(N+n)},
\qquad
\frac b{\alpha(1-\alpha)}
=\frac{P_b}{N^2n\Delta(N+n)},
\]
\[
\frac{c+e}{\alpha(1-\alpha)}
=\frac{2dP_B}{Nn\Delta(N+n)},
\qquad P_c+P_e=NP_B.
\]

All denominators are positive. Also \(\Delta\ge21N^4/64\), because each of \(1-9/N^2\) and \(1-4/N^2\) is increasing for \(N\ge4\).

The polynomial \(P_a\) is concave in \(n\), with the two positive endpoint values stated in the source. Thus \(a\ge0\). Using \(P_a\le(3/2)N^3n\), \(d\le N^2\), and \(N+n\ge N\) gives the slightly stronger upper estimate

\[
\frac a{\alpha(1-\alpha)}
\le\frac{32}{7N^2}<\frac5{N^2}.
\]

Dropping only the negative terms of \(P_b\), then using \(n<N\) and \(N\ge4\), gives exactly the sum \(6588/2048\) in (11). Consequently

\[
\frac b{\alpha(1-\alpha)}
\le\frac{6588}{2048}\frac{64}{21N^2}
=\frac{549}{56N^2}<\frac{10}{N^2}.
\]

No lower estimate on \(b\) is needed. The known polynomial \(P_B\) is nonnegative; directly, it increases in \(n\ge2\) and equals \(5(N-3)(N+1)\) at \(n=2\). With \(P_B\le2N^2n^2\),

\[
0\le\frac{c+e}{\alpha(1-\alpha)}
\le\frac{256n}{21N^2}<\frac{13n}{N^2}.
\]

Finally,

\[
\partial_nP_e=2N(N^2-4)n-(N^2+6)>0
\quad(N\ge4,\ n\ge2).
\]

At \(n=2\), its value \(3N^3-2N^2-17N-12\) is positive at \(N=4\) and has positive derivative thereafter. This proves \(e\ge0\) on the entire stated range.

For the exceptional pair, the corresponding normalized values are

\[
\frac a{\alpha(1-\alpha)}=\frac{92}{675},
\qquad
\frac b{\alpha(1-\alpha)}=-\frac{77}{675},
\qquad
\frac{c+e}{\alpha(1-\alpha)}=\frac{16}{45},
\qquad e=\frac{13}{180}>0.
\]

They obey all bounds in (10) directly. Thus (10) holds for every allowed rank pair.

Because \(V_N\ge0\) and \(e\ge0\), its contribution in (7) may be discarded for an upper bound. Positivity of \(Q\) gives \(\|Q\|_{\rm F}^2\le(\operatorname{tr}Q)^2\). The two first normalized allowances then add to \(5+10=15\), proving exactly (12). A negative value of \(b\) causes no issue: replacing it by its positive upper bound remains valid.

## Actual-state consequence

Every original Gaussian branch is physical, so its separation expectation equals that of \(\mathcal W_{N,n}\). The forgotten instrument preserves integrable multiplication expectations. Consequently

\[
\overline{\mathcal V}_{\rm sep}
=\langle\mathcal W_{N,n}\rangle_\rho
\le\kappa\left[
15\langle(\operatorname{tr}Q)^2\rangle_\rho
+\frac{13n}{N^2}\langle\operatorname{Tr}S^2\rangle_\rho
\right].
\]

The existing fourth-radius bound alone gives the stated \(O(n)\) estimate through \(\operatorname{Tr}S^2\le(\operatorname{Tr}S)^2\). If the additional actual-Gibbs estimate (13) holds uniformly, then \(n/N<1\) makes the new separation allowance uniformly \(O(1)\).

At resolution \(1/N\), the completed pin theorem already bounds the original pin divergence, IMS cost, pin expectation, and lattice logarithm by fixed-rank-independent constants. Substituting this improved separation allowance in its exact recorded and pressure identities gives precisely the claimed \(O(1)\) divergence, \(O(n^{-2})\) corner-normalized bound, and \(O(N^{-2})\) same-rank normalized pressure difference. The original or separated label laws retain their distinct definitions; no new factorization is introduced.

A weaker estimate \(\langle\operatorname{Tr}S^2\rangle\le C N^{2-\delta}\) gives a cost \(O(1)+O(nN^{-\delta})\). For nearly full corners this is \(O(1)+O(N^{1-\delta})\), exactly as stated.

## Why the extra moment is substantive

The nonimplication warning can be verified by physical states rather than only by pointwise matrix examples. Fix \(\omega>0\), let \(u\) range uniformly over unit vectors in \(\mathbb C^N\), and put

\[
M_u=\sqrt N\left(uu^*-\frac IN\right).
\]

Let \(\phi_u\) be the normalized scalar oscillator Gaussian of frequency \(\omega\), translated by \(M_u\) in the first matrix and by zero in the other eight. Normalize the positive gauge average \(f_N=\int\phi_u\,du\), and tensor it with an invariant fermion vacuum. This is a physical singlet Schwartz vector at every fixed rank.

Every product \(\phi_u\phi_v\), after division by its positive overlap, is a Gaussian probability density of coordinate variance \(\sigma^2=(2N\omega)^{-1}\), centered at

\[
\overline M_{uv}=\frac{M_u+M_v}{2}
=\sqrt N\left(\frac{uu^*+vv^*}{2}-\frac IN\right)
\]

in the first matrix. Thus the normalized position law of \(f_N\) is a positive mixture of these pair Gaussians. Their means have squared Hilbert–Schmidt norm at most \(N-1\), so uniformly \(\langle R^2\rangle=O(N)\) and \(\langle R^4\rangle=O(N^2)\).

The matrix \((uu^*+vv^*)/2\) has an eigenvalue at least \(1/2\). For \(N\ge4\), \(\operatorname{Tr}\overline M_{uv}^4\ge N^2/256\). Convexity of \(A\mapsto\operatorname{Tr}A^4\) on Hermitian matrices and \(\operatorname{Tr}S^2\ge\operatorname{Tr}X_1^4\) therefore give

\[
\langle\operatorname{Tr}S^2\rangle_{f_N}\ge\frac{N^2}{256}.
\]

These same states have \(O(N^2)\) physical energy at fixed mass. For the scalar oscillator \(H_{\rm osc}=T+N\omega^2R^2/2\), its Gaussian matrix-element ratio is

\[
\frac{\langle\phi_u,H_{\rm osc}\phi_v\rangle}
{\langle\phi_u,\phi_v\rangle}
=\frac{9(N^2-1)\omega}{2}
+\frac{N\omega^2}{2}\operatorname{Tr}(M_uM_v)
\le C_\omega N^2.
\]

Positive overlaps give the same upper bound for \(f_N\), hence also for its kinetic energy. On each pair Gaussian, the elementary adjoint covariance contraction gives

\[
\langle V_N\rangle
=\frac{4N}{\omega}\operatorname{Tr}\overline M_{uv}^2
+\frac{9(N^2-1)}{\omega^2}
=O(N^2)
\]

uniformly in \(u,v\). The mass expectation is \(O(N^2)\). The invariant fermion vacuum has zero Yukawa expectation because its two-point color tensor is proportional to \(\delta^{ab}\), which kills the structure constant. Hence the complete energy is \(O(N^2)\) while the new single-trace moment is of order at least \(N^2\).

This construction validates the source's claim that gauge invariance, bounded normalized radius moments, and an extensive energy bound alone do not imply (13). It is not a Gibbs-state counterexample. The actual Gibbs estimate remains a new required input, and neither the exact twirl nor this review factors the original interaction or its constrained heat trace.
