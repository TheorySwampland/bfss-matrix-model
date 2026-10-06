# Pinned Haar fourth-moment review

## Review verdict

The requested fourth-moment calculation in [the mean-force response](pinned-mean-force-response18.md#haar-variance-lemma) passes. The two exact coefficients in its equation (11) are correct. Its updated equations (9), (13), (15), and (16) correctly retain the factor \(1-x=(N-n)/N\). The flavor polarization introduces no additional dimension factor. The resulting full pin-separation estimate and both recorded relative-entropy changes in equations (22)–(26) also pass, with the countable and physical-support details given below.

The fourth-moment route independently proves the sharper target in [the parent response](pinned-rank-response18.md#required-haar-estimate) with constant \(32\). This review does not depend on the alternative third-moment/Poincaré derivation in that response. The true separated reference remains a Gibbs state on the original full-singlet Hilbert space; this audit does not identify it with a product reference or control the remaining interaction mean force.

## Fourth moment

Write \(t_2=\operatorname{Tr}X^2\), \(t_4=\operatorname{Tr}X^4\), \(x=n/N\), and \(\alpha=(n^2-1)/(N^2-1)\). The traceless compression of \(X\) into the range of \(P\) is its orthogonal projection onto the corresponding embedded real \(su(n)\) space. Averaging this orthogonal projection over the irreducible adjoint representation gives
\[
\mathbb E f_P(X)=\alpha t_2.
\tag{1}
\]
This also shows directly that \(0\le f_P(X)\le t_2\).

For \(N\ge4\), all five partitions of four occur in Schur–Weyl decomposition. The conjugation average of \(P^{\otimes4}\) is central in the permutation algebra. On the \(U(N)\) factor indexed by \(\lambda\), its scalar is the ratio of the traces of the projection onto the corresponding \(U(n)\) factor and the identity. Consequently
\[
\mathbb E P^{\otimes4}
=\sum_{\lambda\vdash4}r_\lambda\frac{f^\lambda}{24}
\sum_{\pi\in S_4}\chi_\lambda(\pi)V_\pi,
\qquad
r_\lambda=\frac{s_\lambda(1^n)}{s_\lambda(1^N)}.
\tag{2}
\]
The character inverse in a central idempotent is immaterial here, since every character of \(S_4\) is real and constant on inverse classes. The same projection law is obtained by averaging over \(SU(N)\) or \(U(N)\).

The dimension and character data used in the independent contraction are as follows. The column \(h_\lambda(z)\) differs from \(s_\lambda(1^z)\) by a constant depending only on \(\lambda\), so \(r_\lambda=h_\lambda(n)/h_\lambda(N)\).

| \(\lambda\) | \(f^\lambda\) | \(h_\lambda(z)\) | \(\chi(1^4)\) | \(\chi(2,1,1)\) | \(\chi(2,2)\) | \(\chi(3,1)\) | \(\chi(4)\) |
| --- | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| \((4)\) | 1 | \(z(z+1)(z+2)(z+3)\) | 1 | 1 | 1 | 1 | 1 |
| \((3,1)\) | 3 | \(z(z-1)(z+1)(z+2)\) | 3 | 1 | −1 | 0 | −1 |
| \((2,2)\) | 2 | \(z^2(z^2-1)\) | 2 | 0 | 2 | −1 | 0 |
| \((2,1,1)\) | 3 | \(z(z-1)(z-2)(z+1)\) | 3 | −1 | −1 | 0 | 1 |
| \((1,1,1,1)\) | 1 | \(z(z-1)(z-2)(z-3)\) | 1 | −1 | 1 | 1 | −1 |

There is no assumption that \(n\ge4\): a numerator dimension vanishes when the partition has more than \(n\) rows, while every denominator above is nonzero for \(N\ge4\).

In the contraction for \(f_P(X)^2\), the three extra permutations are \(\sigma_{22}=(12)(34)\), \(\sigma_2=(12)\), and the identity, with respective weights \(1,-2/n,1/n^2\). Since \(\operatorname{Tr}X=0\), a product permutation contributes only when its cycle type is \((2,2)\) or \((4)\). Summing the characters of all 24 permutations gives the following complete contraction table:

| \(\lambda\) | \(K_{\lambda,22}\) | \(K_{\lambda,4}\) |
| --- | --- | --- |
| \((4)\) | \(3-6/n+3/n^2\) | \(6-12/n+6/n^2\) |
| \((3,1)\) | \(1+2/n-3/n^2\) | \(2+4/n-6/n^2\) |
| \((2,2)\) | \(6+6/n^2\) | \(0\) |
| \((2,1,1)\) | \(1-2/n-3/n^2\) | \(-2+4/n+6/n^2\) |
| \((1,1,1,1)\) | \(3+6/n+3/n^2\) | \(-6-12/n-6/n^2\) |

Thus the independently reproducible rational formulas are
\[
A_{N,n}=\sum_{\lambda\vdash4}
\frac{f^\lambda r_\lambda}{24}K_{\lambda,22}-\alpha^2,
\qquad
B_{N,n}=\sum_{\lambda\vdash4}
\frac{f^\lambda r_\lambda}{24}K_{\lambda,4}.
\tag{3}
\]
Their algebraic simplifications are precisely the two expressions in source equation (11). Only \(A\) has the subtraction of the squared mean. There is no missing trace subtraction, factor of \(24\), or real-versus-complex projection correction.

## Coefficient bound

Set
\[
\begin{aligned}
D_4&=(N^2-9)(N^2-4),\\
P_A&=N^5n-3N^4n^2+6N^4-4N^3n
+6N^2n^2-15N^2+15Nn+9n^2+9,\\
P_B&=2N^2n^2-3N^2-5Nn-3n^2-3.
\end{aligned}
\tag{4}
\]
For \(N\ge4\), the exact coefficient formulas give
\[
\frac{A}{\alpha^2}
=\frac{2(N-n)P_A}{N^2nD_4(n^2-1)},
\qquad
\frac{B}{\alpha^2}
=\frac{2(N-n)(N^2-1)P_B}{NnD_4(n^2-1)}.
\tag{5}
\]
The derivative of \(P_B\), viewed as a polynomial in real \(n\ge2\), is positive for \(N\ge4\), and \(P_B|_{n=2}=5(N-3)(N+1)\). Hence \(B\ge0\). It follows that
\(At_2^2+Bt_4\le(A+B)t_2^2\), regardless of the sign of \(A\).

For completeness, dropping the negative terms in \(P_A\) and using \(N\ge4\), \(n\ge2\), and \(n\le N\) gives the explicit estimate
\[
\frac{P_A}{N^5n}
\le1+\frac34+\frac38+\frac{15}{256}
+\frac9{256}+\frac9{2048}
=\frac{4553}{2048}<3.
\tag{6}
\]
Also \(P_B\le2N^2n^2\), \(D_4\ge21N^4/64\), and \(n^2-1\ge3n^2/4\). Substitution in (5), preserving \((N-n)/N\), proves exactly
\[
\frac{A}{\alpha^2}\le\frac{512(1-x)}{21n^2},
\qquad
\frac{B}{\alpha^2}\le\frac{1024(1-x)}{63n},
\qquad
\frac{A+B}{\alpha^2}
\le\frac{1792(1-x)}{63n}
<\frac{32(1-x)}n.
\tag{7}
\]
The last addition uses \(1/n^2\le1/(2n)\). These are the updated source equation (13).

For the only omitted pair \((N,n)=(3,2)\), (1) and \(0\le f_P(X)\le t_2\) imply
\(\operatorname{Var}f_P(X)\le\alpha(1-\alpha)t_2^2\).
Here \(\alpha=3/8\), and
\[
\frac{1-\alpha}{\alpha}=\frac53
<\frac{32(1-x)}n=\frac{16}3.
\tag{8}
\]
Thus the sharpened scalar lemma holds at every allowed rank. There is no use of a singular specialization of the fourth-moment denominators at \(N=3\).

As an additional exact check, restricting (2) to the four partitions with at most three rows gives \(\mathbb E f_P(X)^2=7t_2^2/48+t_4/12\) at \((N,n)=(3,2)\). The traceless three-dimensional identity \(t_4=t_2^2/2\) then gives \(\operatorname{Var}f_P(X)=3t_2^2/64\), consistent with the coarser endpoint estimate used above.

## Gram polarization

Define the centered quadratic and bilinear forms
\[
g_P(X)=f_P(X)-\alpha\|X\|_{\mathrm{HS}}^2,
\qquad
b_P(X,Y)=\operatorname{Tr}(X_AY_A)-\alpha\operatorname{Tr}(XY),
\qquad
K=\frac{32\alpha^2(1-x)}n.
\tag{9}
\]
The scalar lemma says \(\mathbb E g_P(X)^2\le K\|X\|_{\mathrm{HS}}^4\).
For \(\operatorname{Tr}(XY)=0\), let \(a=\|X\|_{\mathrm{HS}}^2\), \(b=\|Y\|_{\mathrm{HS}}^2\). The case \(ab=0\) is immediate. Otherwise rescale
\(X'=(b/a)^{1/4}X\), \(Y'=(a/b)^{1/4}Y\), which preserves the bilinear form and makes both squared norms equal to \(\sqrt{ab}\). Polarization then gives
\[
\begin{aligned}
\mathbb E b_P(X,Y)^2
&=\frac1{16}\mathbb E
\bigl[g_P(X'+Y')-g_P(X'-Y')\bigr]^2\\
&\le\frac18\mathbb E
\bigl[g_P(X'+Y')^2+g_P(X'-Y')^2\bigr]\\
&\le\frac K8\bigl[(2\sqrt{ab})^2+(2\sqrt{ab})^2\bigr]
=Kab.
\end{aligned}
\tag{10}
\]
This is source equation (16), with its stated orthogonality hypothesis. A general nonorthogonal pair need not satisfy this particular bound by the same argument; the temporary flavor diagonalization supplies exactly the hypothesis needed.

At each fixed configuration, an orthogonal flavor rotation diagonalizes the positive real Gram matrix of the nine Hermitian matrices. This makes the rotated matrices pairwise Hilbert–Schmidt orthogonal. The diagonal entries use the scalar lemma, and the off-diagonal entries use (10). Summing all 81 ordered entries gives \(K(\sum_I\|X_I\|_{\mathrm{HS}}^2)^2\). Frobenius invariance removes the rotation. It is a pointwise argument and requires no differentiable choice of diagonalizing basis.

With \((Q_A)_{IJ}=N^{-1}\operatorname{Tr}(X_{I,A}X_{J,A})\), the resulting estimates are
\[
\begin{aligned}
\mathbb E\|Q_A-\alpha Q\|_{\mathrm F}^2
&\le\frac{32\alpha^2(1-x)}n(\operatorname{tr}Q)^2,\\
\mathbb E\|Q^{(n)}-c_{N,n}Q\|_{\mathrm F}^2
&\le\frac{32c_{N,n}^2(1-x)}n(\operatorname{tr}Q)^2,
\qquad c_{N,n}=\alpha/x^2.
\end{aligned}
\tag{11}
\]
The second line is source equation (15). The exact comparison with the parent's target is
\[
\frac{\alpha^2(1-x)/n}{\alpha(1-\alpha)n/N^2}
=\frac{1-n^{-2}}{1+x}\le1.
\tag{12}
\]
Therefore that target holds with constant \(32\), with the slightly smaller displayed ratio also available.

## Pin transport

Every original branch has a gauge-invariant position law. At fixed configuration \(\mathbb E Q_A=\alpha Q\), while \(Q\) and every raw center \(C_j\) are unchanged by the Haar action. Hence the cross term between the centered corner Gram and \(Q-C_j\) vanishes exactly. Combining (11) with the completed Gaussian-bin estimate proves the updated source equations (17)–(19), including every bin and the unchanged coefficient \(225/2\).

For the full split, the pointwise identity
\[
\frac{\|Q_A-\alpha C_j\|^2}{\alpha}
+\frac{\|Q_B-(1-\alpha)C_j\|^2}{1-\alpha}
-\|Q-C_j\|^2
=\frac{\|Q_A-\alpha Q\|^2}{\alpha(1-\alpha)}
\tag{13}
\]
proves source equation (23). The extra multiplication potential \(\mathcal V_{\rm sep}\) is nonnegative and independent of \(j\). Its average on the complete original ensemble equals its average on the original Gibbs position law, because that ensemble preserves all nonnegative multiplication expectations in mean. Tonelli's theorem and (11) give
\[
\begin{aligned}
0\le\sum_jp_j\langle\mathcal V_{\rm sep}\rangle_j
&\le32\kappa\frac{\alpha N^2(1-x)}{n(1-\alpha)}
\langle(\operatorname{tr}Q)^2\rangle_\rho\\
&=32\kappa\frac{n-n^{-1}}{1+x}
\langle(\operatorname{tr}Q)^2\rangle_\rho.
\end{aligned}
\tag{14}
\]
Since \((\operatorname{tr}Q)^2\le9\|Q\|_{\mathrm F}^2\), the coefficient \(288\kappa C_Q\) in source equation (24) is correct. The cancellation of \(1-\alpha\) is uniform even for \(n=N-1\). The resulting additional relative-entropy cost is \(O(n)\), hence \(O(1/n)\) after corner normalization.

## Physical reference

The noninvariance of \(U_{A,j}+U_{B,j}\) under the full gauge group does not invalidate its restricted positive form. Let \(\mathcal H_s\) be the original full-singlet Hilbert space. On \(\mathcal H_s\), add its nonnegative multiplication form to the closed semibounded form of \(H\). The intersection domain is dense: compactly supported smooth physical vectors lie in it and are dense in \(\mathcal H_s\). The sum form is closed, so it defines a self-adjoint semibounded \(H_j^{\rm sep}\) on this same space.

The form ordering is
\[
H_j^{\rm sep}\ge H_j^{\rm pin}\ge H
\quad\text{on }\mathcal H_s.
\tag{15}
\]
The original fixed-mass operator has compact resolvent. Form-domain inclusion and min–max therefore imply compact resolvent for the two pinned operators and
\(0<Z_j^{\rm sep}\le Z_j^{\rm pin}\le Z_N^s<\infty\).
Their Gibbs densities are faithful on \(\mathcal H_s\), so every physical branch is supported in each relevant reference. The operation here is restriction of a quadratic form; it does not require the ambient multiplication operator to preserve \(\mathcal H_s\), and it does not produce a tensor product Gibbs operator.

Here are explicit countable integrability checks for source equations (25)–(26). Denote the separated branch energy by
\[
E_j^{\rm sep}
=\langle H\rangle_j+\langle U_j\rangle_j
+\langle\mathcal V_{\rm sep}\rangle_j.
\tag{16}
\]
The first term has an absolutely summable average because \(H\) has a fixed lower bound and the complete instrument has finite mean energy. The two added terms are nonnegative, with finite weighted sums by the completed pin estimate and (14). Thus \(\sum_jp_j|E_j^{\rm sep}|<\infty\), and every branch with positive weight has finite separated form energy. Its entropy and the average branch entropy are finite by the completed Gaussian construction.

The Gibbs variational inequality and the uniform partition upper bound give
\[
-\beta E_j^{\rm sep}
\le S(\rho_j)-\beta E_j^{\rm sep}
\le\log Z_j^{\rm sep}\le\log Z_N^s.
\tag{17}
\]
In particular
\[
\sum_jp_j|\log Z_j^{\rm sep}|
\le(\log Z_N^s)_+
+\beta\sum_jp_j(E_j^{\rm sep})_+<\infty.
\tag{18}
\]
The analogous pinned logarithm sum is already established, or follows in the same way. The unweighted sum obeys
\(0<\mathcal Z_{\rm sep}\le\mathcal Z_{\rm pin}<\infty\).
Consequently the new label law has no zero-probability reference block, its logarithm is integrable against \(p\), and \(D(p\Vert r^{\rm sep})\) is finite because \(H(p)<\infty\).

Every branch has the finite Gibbs identity
\[
D(\rho_j\Vert\Gamma_j^{\rm sep})
=-S(\rho_j)+\beta E_j^{\rm sep}+\log Z_j^{\rm sep}.
\tag{19}
\]
All three terms are absolutely summable with weight \(p_j\). Therefore the countable direct-sum chain rule and subtraction of the two recorded identities are justified as finite quantities. They give exactly
\[
\mathfrak D_{\rm sep}-\mathfrak D_{\rm pin}
=\beta\overline{\mathcal V}_{\rm sep}
+\log\frac{\mathcal Z_{\rm sep}}{\mathcal Z_{\rm pin}},
\tag{20}
\]
which proves source equation (25). If the original label law is retained instead, the exact change is
\[
\beta\overline{\mathcal V}_{\rm sep}
+\sum_jp_j\log\frac{Z_j^{\rm sep}}{Z_j^{\rm pin}}
\le\beta\overline{\mathcal V}_{\rm sep},
\tag{21}
\]
proving source equation (26) with its original label divergence intact. The infinite sum in (21) is a finite real number by (18), rather than an undefined subtraction of divergent partition terms.

The stated \(O(n^{-2}+n/N^2)\) full-rank normalized bound follows from the completed \(L_{\rm pin}\) estimate and (14). Its new \(O(n)\) contribution is uniform at the corner scale. The earlier input divergence still need not be \(o(n^2)\) at extreme rank ratios, exactly as the source states.

## Fine-resolution check

The extended transport scope uses the exact identities of [Gaussian pinned Gibbs comparison](../work/gaussian-pinned-gibbs.md) at \(\epsilon=1/N\). This change of resolution gives
\[
e_{1/N}\le\frac52C_R,
\qquad \overline U\le\frac{225}{2}\kappa,
\qquad
C_{\rm pin}:=45\log\left(1+\sqrt{\frac\pi{\beta\kappa}}\right)
+\frac52\beta C_R+\frac{225}{2}\beta\kappa.
\tag{22}
\]
The completed recorded pinned comparison is bounded by \(C_{\rm pin}\), independently of both ranks. Combining it with (14), and using \((n-n^{-1})/(n^2-1)=1/n\), gives the explicit corner-normalized estimate
\[
\frac{\mathfrak D_{\rm sep}}{d_n}
\le\frac{C_{\rm pin}}{d_n}
+\frac{32\beta\kappa}{n(1+x)}
\langle(\operatorname{tr}Q)^2\rangle_\rho.
\tag{23}
\]
The same bound holds with the original label law retained, by (21). Applying one fixed trace-preserving quantum channel to every branch and its corresponding genuine reference preserves its validity by data processing. In particular the output reference is the actual marginal of the separated full physical Gibbs state.

The same-rank pressure sandwich follows from the exact recorded identity, not from a proposed tensor factorization. In that identity the omitted terms are \(\Delta_N\ge0\) and \(H_J-\chi_N\ge0\). Nonnegativity of the recorded divergence and the upper partition-sum bound imply
\[
-\beta\left(e_{1/N}+\overline U
+\overline{\mathcal V}_{\rm sep}\right)
\le\log\frac{\mathcal Z_{\rm sep}}{Z_N^s}
\le45\log\left(1+\sqrt{\frac\pi{\beta\kappa}}\right).
\tag{24}
\]
Thus the absolute difference of these rank-\(N\) pressures, divided by \(N^2\), is \(O((1+n)/N^2)\). Dividing the unnormalized difference by \(d_n\) instead also gives a uniform \(O(1/n)\) bound. Neither interpretation is a comparison with a rank-\(n\) partition function. The earlier entropy allowance for the full rank-comparison functional requires its separately assigned fine-resolution argument.

## Canonical charged replacement

The replacement in the complete charged expression also passes an independent check. Let \(\mu_j\) be the actual branch after natural corner dilation, \(s_{\lambda|j}\) its charge law, and \(\tau_{j\lambda}\) its own conditional boundary state. The transported corner pin \(U^A_j\) commutes with the embedded \(SU(n)\) action. Hence it defines positive closed form additions on the canonical multiplicity Hamiltonians \(H_{n,m,\lambda}\), with Gibbs densities \(\Gamma^A_{\lambda,j}\) and heat traces \(Z^A_{\lambda,j}\). Each new Gibbs density is faithful on the same multiplicity space as its original counterpart.

In the sector reference replace only \(\Gamma_\lambda\) by \(\Gamma^A_{\lambda,j}\). In the coherent joint reference make exactly the same replacement in every diagonal reference block, keeping the actual charge weights, carrier singlet pairs, and \(\tau_{j\lambda}\) fixed. The actual state's off-diagonal charge coherence is retained. On finite-energy form expectations the Gibbs logarithm identity gives, for both references,
\[
R^A_{\bullet,j}-R_{\bullet,j}
=\beta\langle U^A_j\rangle_{\mu_j}
+\sum_\lambda s_{\lambda|j}
\log\frac{Z^A_{\lambda,j}}{Z_\lambda},
\qquad \bullet\in\{\mathrm{sec},\mathrm{joint}\}.
\tag{25}
\]
For the joint reference the unchanged boundary and charge logarithms cancel within each bin. Positivity of block density matrices ensures the actual coherent joint state is supported on the direct sum of its diagonal block supports. Faithfulness of the new Gibbs factors therefore preserves the support condition for relative entropy.

The change of each charged heat term is
\[
a^A_{\lambda,j}-a_\lambda
=\log\frac{Z^A_{\lambda,j}}{Z_\lambda}
-\log\frac{Z^A_{s,j}}{Z_n^s}.
\tag{26}
\]
Both coefficients in \(R_\theta=(1-\theta)R_{\rm sec}+\theta R_{\rm joint}\) sum to one. Subtracting (25) from the averaged change in (26) cancels all charged logarithms and yields
\[
\mathcal C_{\theta,j}
=\mathcal C^A_{\theta,j}
+\beta\langle U^A_j\rangle_{\mu_j}
+\log\frac{Z^A_{s,j}}{Z_n^s}
\le\mathcal C^A_{\theta,j}
+\beta\langle U^A_j\rangle_{\mu_j}.
\tag{27}
\]
The final sign is min–max for a positive pin on the rank-\(n\) singlet space. In particular a separate upper estimate on individual charged heat excesses is unnecessary for this replacement and would lose the exact cancellation.

Here are the additional countable checks. A common lower bound for the ambient rank-\(n\) Hamiltonian also bounds every charged multiplicity Hamiltonian with its pin. The finite averaged corner energy and (11) imply absolute summability of the sector energies \(E^A_{j\lambda}\) with weights \(p_js_{\lambda|j}\). Applying the sector Gibbs inequality to the actual normalized multiplicity state gives
\[
-\beta E^A_{j\lambda}
\le\log Z^A_{\lambda,j}
\le\log Z_\lambda
\le\log Z_n^{\rm amb}.
\tag{28}
\]
Consequently the new charged logarithms are absolutely summable against the full joint bin/charge law. The old boundary cross entropy and charge entropy remain integrable, while the new corner contribution differs only by the finite pin energy and these summable logarithms. This proves finiteness of the new coherent joint cross entropy before (25) is averaged.

The new singlet logarithm admits a separate uniform bound. Use the normalized real Gaussian wave function proportional to \(\exp(-nR_n^2/2)\) tensored with the full fermion vacuum. This is a physical pure singlet state with all original fermion modes present. Each scalar coordinate has variance \(1/(2n)\). Its kinetic, mass, and quartic expectations are \(O_{m}(n^2)\); its Yukawa expectation vanishes by scalar centering. Direct Gaussian moments give
\[
\left\langle\|Q^{(n)}\|_{\mathrm F}^2\right\rangle_{\rm trial}
=\frac{9d_n^2+90d_n}{4n^4}=O(1),
\qquad
-\log Z^A_{s,j}\le C_{m,I,\kappa_A}n^2(1+\|C_j\|^2).
\tag{29}
\]
The second estimate follows from Gibbs variation and \(c_{N,n}\le1\). The raw-center estimate
\(\sum_jp_j\|C_j\|^2\le2\langle\|Q\|^2\rangle_\rho+225\epsilon^2\)
follows directly from the completed bin bound. Together with \(Z^A_{s,j}\le Z_n^s\), it supplies absolute summability of the singlet logarithms at either resolution. The carrier average and all unchanged reference entropy terms were already finite, so both complete charged expressions in (27) are integrable before subtraction or averaging.

Finally, the explicitly controlled normalized allowance is
\[
\frac1{d_n}\sum_jp_j\mathcal C_{\theta,j}
\le\frac1{d_n}\sum_jp_j\mathcal C^A_{\theta,j}
+\frac{n^2}{d_n}\beta\kappa_Ac_{N,n}^2
\left[\frac{32(1-x)}n
\langle(\operatorname{tr}Q)^2\rangle_\rho
+\frac{225}{2}\epsilon^2\right].
\tag{30}
\]
Using \(n^2/d_n\le4/3\) gives the source's stated form. This is \(O(1/n)\) uniformly for all \(N>n\) at \(\epsilon=1/n\) and at \(\epsilon=1/N\). It concerns the canonical comparison reference inside the full charged expression; equation (23) concerns the true physically constrained reference. Their identification is neither needed nor established.

## Verification

The 24-permutation character contractions were enumerated independently. Exact symbolic simplification with SymPy 1.14.0, executed through \(\texttt{uv}\), made the differences between (3) and both source coefficients identically zero as rational functions; a second independent calculation agreed. Exact rational arithmetic also matched them for all 3,080 rank pairs with \(4\le N\le80\). A separate exact rational check verified coefficient positivity where required, every inequality in (7), and the target comparison (12) for all 12,560 pairs with \(4\le N\le160\). These finite checks supplement the explicit algebraic derivation and uniform inequalities above; the exceptional rank pair was handled analytically in (8) and checked by its valid four-partition contraction.

No frozen source, canonical document, or commit was changed by this audit.
