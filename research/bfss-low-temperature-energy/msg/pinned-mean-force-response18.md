# Pinned mean-force response

The completed [pinned Gibbs source](../work/gaussian-pinned-gibbs.md) and the [next rank task](pinned-rank-next-task18.md) were read. The true pinned reference remains the output of the full physical Gibbs state with its Gram pin. The construction below does not identify it with a lower-rank Gibbs density. A new quantitative reduction is available: the Gram pin itself transfers to every naturally dilated corner with average cost \(O_{m,I,\kappa}(n)\), uniformly over \(N>n\). Thus the normalized cost of introducing an actual rank-\(n\) quadratic Gram pin in the retained charged comparison is \(O(1/n)\). The remaining exact mean-force difference is still an interaction operator and has not been bounded by the pin.

The new Haar variance lemma, its sharpened polarization, and the countable separated-reference identities have passed the complete [independent fourth-moment audit](pinned-haar-fourth-review18.md), which was read here in full. The parent has independently read and passed all 34 equations, including the new one-sided rank transfer and final charged-pin replacement. No frozen source or canonical file is changed.

## Exact conditional reference

Use the complete original Gaussian bins \(p_j,\rho_j\), initially at \(\epsilon=1/n\), unprojected centers \(C_j=\epsilon j\), full pinned Gibbs states \(\Gamma_j^{\rm pin}\), and pinned label law \(r_j\) of the completed source. All exact identities and the Haar estimates hold at every positive resolution; the finer choice \(\epsilon=1/N\) is treated below. The natural corner dilation, extended by the identity on the full color complement \(B\), is denoted by \(U\). Set
\[
\mu_j=U\rho_jU^*,\qquad
\nu_j=U\Gamma_j^{\rm pin}U^*.
\tag{1}
\]
These are states on \(A\otimes B\) with the same dilated full-singlet support; \(\nu_j\) is faithful on that support. Its marginals need only be considered on their supports. The complete \(A\otimes B\) channel here is unitary, so the recorded divergence obeys exactly
\[
D(p\Vert r)+\sum_jp_jD(\mu_j\Vert\nu_j)
=\mathfrak D_{\rm pin}
\le L_{\rm pin}:=\log C_{\rm lat}+\beta e_\epsilon
+\frac{225}{2}\beta\kappa N^2\epsilon^2.
\tag{2}
\]
A further fixed trace channel would replace the equality by an inequality. Retaining the full \(B\) gives the strongest support information and keeps the original joint corner remainder.

On the relevant supports define dimensionless modular operators
\[
K_{A,j}=-\log\nu_{A,j},\quad
K_{B,j}=-\log\nu_{B,j},\quad
K_{AB,j}=-\log\nu_j.
\tag{3}
\]
Only their form expectations on \(\mu_j\) are used. They are finite and summable: the original branch entropies and their average are finite, each marginal divergence is bounded by the full one, and \(\operatorname{Tr}\mu K=D(\mu\Vert\nu)+S(\mu)\). No common operator domain for their differences is assumed.

For the same fixed \(0\le\theta\le1\) as in the retained overlap comparison, define the mean-force expectation and its nonnegative divergence remainder by
\[
\begin{aligned}
\mathfrak m_{\theta,j}
&=(1-\theta)\operatorname{Tr}\mu_{A,j}K_{A,j}
+\theta\left(\operatorname{Tr}\mu_jK_{AB,j}
-\operatorname{Tr}\mu_{B,j}K_{B,j}\right),\\
\mathfrak r_{\theta,j}
&=(1-\theta)D(\mu_{A,j}\Vert\nu_{A,j})
+\theta\left[D(\mu_j\Vert\nu_j)
-D(\mu_{B,j}\Vert\nu_{B,j})\right]\ge0.
\end{aligned}
\tag{4}
\]
The last inequality is relative-entropy monotonicity, not a separate variational principle for a charged corner. In particular
\[
\begin{aligned}
\mathfrak m_{\theta,j}-\mathfrak r_{\theta,j}
&=(1-\theta)S_{A,j}+\theta(S_{N,j}-S_{B,j}),\\
D(p\Vert r)+\sum_jp_j\mathfrak r_{\theta,j}
&\le\mathfrak D_{\rm pin}.
\end{aligned}
\tag{5}
\]
The gap in the second line is explicitly
\((1-\theta)\sum_jp_j[D(\mu_j\Vert\nu_j)-D(\mu_{A,j}\Vert\nu_{A,j})]
+\theta\sum_jp_jD(\mu_{B,j}\Vert\nu_{B,j})\ge0\).
Thus the original label divergence has not been absorbed into a conditional mean-force term.

Let \(\bar\mu=\sum_jp_j\mu_j\) and \(\Omega_{JAB}=\bigoplus_jp_j\mu_j\). The conditional information is retained through the finite identity
\[
\begin{aligned}
\sum_jp_j\bigl[(1-\theta)S_{A,j}
+\theta(S_{N,j}-S_{B,j})\bigr]
={}&(1-\theta)S(\bar\mu_A)
+\theta[S(\bar\mu)-S(\bar\mu_B)]\\
&-(1-\theta)\chi_A-\theta I(J:A\mid B)_\Omega.
\end{aligned}
\tag{6}
\]
Every entropy is finite; \(0\le\chi_A,I(J:A\mid B)\le H_J\). This information term belongs to the actual branch ensemble. It is not a conditional information computed in \(\Xi\), nor does (2) make it vanish.

## Actual charged expression

Use the original corner charge law \(s_{\lambda|j}\), carrier sum \(L_j\), charged heat excess \(\langle a_\lambda\rangle_j\), and two relative entropies \(R_{{\rm sec},j},R_{{\rm joint},j}\) from the [complete Gaussian construction](../work/gaussian-gram-conditioning.md#joint-reference). With \(R_{\theta,j}=(1-\theta)R_{{\rm sec},j}+\theta R_{{\rm joint},j}\), their exact finite combination is
\[
\begin{aligned}
\mathcal C_{\theta,j}
&:=\langle a_\lambda\rangle_j+2(1-\theta)L_j
-R_{\theta,j}-\theta H(s_{\cdot|j})\\
&=(1-\theta)S_{A,j}+\theta(S_{N,j}-S_{B,j})
-H(s_{\cdot|j})-\beta E_{A,j}-\log Z_n^s\\
&=\mathfrak m_{\theta,j}-\beta E_{A,j}
-\log Z_n^s-H(s_{\cdot|j})-\mathfrak r_{\theta,j}.
\end{aligned}
\tag{7}
\]
This includes the actual charge probabilities and the actual conditional boundary in the existing joint reference. A change to a lower-rank Gibbs reference has not been made.

The upper comparison also contains \(2\theta h_j\), the interaction \(k_j\), and the remaining overlap gap. Equation (7) alone does not bound their sum. The useful next question is which explicit part of \(\mathfrak m_{\theta,j}-\beta E_{A,j}\) can be separated at a vanishing normalized cost.

## Haar variance lemma

Let \(X\) be any traceless Hermitian \(N\times N\) matrix, \(P\) a Haar-uniform orthogonal projection of complex rank \(n\), \(2\le n<N\), and
\[
f_P(X)=\operatorname{Tr}(PXPX)-\frac1n(\operatorname{Tr}PX)^2,
\qquad
\alpha=\frac{n^2-1}{N^2-1}.
\tag{8}
\]
Then
\[
\mathbb E_P f_P(X)=\alpha\operatorname{Tr}X^2,\qquad
\operatorname{Var}_P f_P(X)
\le\frac{32\alpha^2(1-x)}{n}(\operatorname{Tr}X^2)^2,
\qquad x=n/N.
\tag{9}
\]
The expectation is the established irreducible-adjoint compression average. Here is a finite calculation of the variance, so the stronger second assertion does not rely on an unproved concentration claim.

For \(N\ge4\), conjugation invariance and \(\operatorname{Tr}X=0\) give
\[
\operatorname{Var}f_P(X)
=A_{N,n}(\operatorname{Tr}X^2)^2+B_{N,n}\operatorname{Tr}X^4,
\tag{10}
\]
where direct fourth tensor moments give
\[
\begin{aligned}
A_{N,n}
={}&\frac{2(N-n)(n^2-1)}
{N^2n(N^2-9)(N^2-4)(N^2-1)^2}\\
&\quad{}\cdot
\left(N^5n-3N^4n^2+6N^4-4N^3n
+6N^2n^2-15N^2+15Nn+9n^2+9\right),\\
B_{N,n}
={}&\frac{2(N-n)(n^2-1)
(2N^2n^2-3N^2-5Nn-3n^2-3)}
{Nn(N^2-9)(N^2-4)(N^2-1)}.
\end{aligned}
\tag{11}
\]
For completeness, the fourth moment can be reproduced without integration: in Schur–Weyl decomposition,
\[
\mathbb E P^{\otimes4}
=\sum_{\lambda\vdash4}\frac{s_\lambda(1^n)}{s_\lambda(1^N)}
\frac{f^\lambda}{24}\sum_{\pi\in S_4}\chi_\lambda(\pi)V_\pi.
\tag{12}
\]
The scalar \(s_\lambda(1^n)/s_\lambda(1^N)\) follows by taking the trace on the \(U(N)\) factor after conjugation averaging. The Schur dimension is the hook product \(\prod_{(i,k)\in\lambda}(z+k-i)/h_{ik}\). Contract (12) against \(X^{\otimes4}\) with permutation \((12)(34)\), then subtract \(2/n\) times the contraction with \((12)\), and add \(1/n^2\) times the contraction with the identity. Only the output cycle types \((2,2)\) and \((4)\) survive. Finally subtract the square of the mean in (9). These steps give (10)–(11).

The bracket in \(B_{N,n}\) is nonnegative: it increases with \(n\ge2\), and at \(n=2\) it is \(5(N-3)(N+1)\). Since \(\operatorname{Tr}X^4\le(\operatorname{Tr}X^2)^2\), it suffices to bound \((A+B)/\alpha^2\). The bracket in \(A\) is at most \(3N^5n\), by dropping its negative terms and using \(N\ge4\), \(n<N\). Also
\((N^2-9)(N^2-4)\ge(21/64)N^4\) and \(n^2-1\ge3n^2/4\). Therefore
\[
\frac{A}{\alpha^2}\le\frac{512(1-x)}{21n^2},\qquad
\frac{B}{\alpha^2}\le\frac{1024(1-x)}{63n},\qquad
\frac{A+B}{\alpha^2}\le\frac{1792(1-x)}{63n}<\frac{32(1-x)}{n}.
\tag{13}
\]
The factor \(1-x\) in all three estimates is the original \(N-n\) in (11), which has not been discarded. The only missing rank pair is \(N=3,n=2\). There \(0\le f_P(X)\le\operatorname{Tr}X^2\), so its variance is at most \(\alpha(1-\alpha)(\operatorname{Tr}X^2)^2\); \((1-\alpha)/\alpha=5/3<32(1-x)/n=16/3\). Thus (9) is valid at every allowed rank.

## Corner Gram transport

Write \(X_{I,A}\) for the traceless \(n\times n\) corner in the original coordinates, \(Y_I=x^{-1/2}X_{I,A}\) for its natural dilation, and
\[
Q^{(n)}_{IJ}=\frac1n\operatorname{Tr}(Y_IY_J)
=\frac{N}{n^2}\operatorname{Tr}(X_{I,A}X_{J,A}),\qquad
c_{N,n}=\frac{\alpha}{x^2}
=\frac{N^2(n^2-1)}{n^2(N^2-1)}\le1.
\tag{14}
\]
The scalar lemma polarizes to the Frobenius bound
\[
\mathbb E_{\rm Haar}\left\|Q^{(n)}-c_{N,n}Q\right\|_{\rm F}^2
\le\frac{32c_{N,n}^2(1-x)}{n}(\operatorname{tr}Q)^2.
\tag{15}
\]
One may diagonalize the \(9\times9\) flavor Gram matrix at each fixed configuration before proving this bound. The nine resulting matrices are Hilbert–Schmidt orthogonal. For two such matrices \(X,Y\), polarizing the centered \(f_P\), applying \((a-b)^2\le2(a^2+b^2)\), and optimizing their relative scalar normalization gives
\[
\mathbb E\left|
\operatorname{Tr}(X_AY_A)-\alpha\operatorname{Tr}(XY)
\right|^2
\le\frac{32\alpha^2(1-x)}{n}\operatorname{Tr}X^2\operatorname{Tr}Y^2.
\tag{16}
\]
Summing diagonal and off-diagonal entries yields (15). Frobenius invariance removes the temporary flavor diagonalization.

Every original branch has gauge-invariant configuration law, and \(Q,C_j\) are unchanged by the Haar action. Thus the cross term against \(Q-C_j\) vanishes exactly after Haar averaging, not merely by Cauchy–Schwarz. Equations (2) of the pinned source and (15) give the new averaged estimate
\[
\boxed{
\sum_jp_j\operatorname{Tr}\mu_{A,j}
\left\|Q^{(n)}-c_{N,n}C_j\right\|_{\rm F}^2
\le c_{N,n}^2\left[
\frac{32(1-x)}{n}\langle(\operatorname{tr}Q)^2\rangle_\rho
+\frac{225}{2}\epsilon^2\right].
}
\tag{17}
\]
The actual bound \(\langle\|Q\|_{\rm F}^2\rangle_\rho\le C_Q\) makes the first term at most \(288C_Q(1-x)/n\). This is uniform in \(N>n\), including arbitrarily small \(n/N\); it uses actual fourth radial moments and every original bin. It asserts no concentration around a single deterministic center.

For any fixed \(\kappa_A>0\), introduce the genuine corner multiplication pin
\[
U^A_j=\kappa_A n^2
\left\|Q^{(n)}-c_{N,n}C_j\right\|_{\rm F}^2,\qquad
\overline U_A=\sum_jp_j\operatorname{Tr}\mu_{A,j}U^A_j.
\tag{18}
\]
The new estimate is
\[
\boxed{
\frac{\overline U_A}{n^2}
\le\kappa_Ac_{N,n}^2
\left[\frac{32(1-x)}{n}\langle(\operatorname{tr}Q)^2\rangle_\rho
+\frac{225}{2n^2}\right]
=O_{m,I,\kappa_A}(n^{-1}).
}
\tag{19}
\]
This does not require a moment estimate for the pinned reference weighted by the original center law: all expectations in (17)–(19) are on the actual Gaussian branches.

## Quantitative mean-force reduction

Define only the finite scalar expectation
\[
\mathfrak b_{\theta,j}
=\mathfrak m_{\theta,j}-\beta E_{A,j}
-\beta\operatorname{Tr}\mu_{A,j}U^A_j.
\tag{20}
\]
It is the exact conditional mean-force difference from the lower-rank Hamiltonian plus its transported Gram pin. No locality or boundedness of a corresponding formal operator difference is assumed. Combining (7) and (19) gives
\[
\boxed{
\begin{aligned}
\frac1{d_n}\sum_jp_j\mathcal C_{\theta,j}
={}&\frac{\sum_jp_j\mathfrak b_{\theta,j}-\log Z_n^s
-\sum_jp_jH(s_{\cdot|j})
-\sum_jp_j\mathfrak r_{\theta,j}}{d_n}
+\frac{\beta\overline U_A}{d_n},\\
0\le\frac{\beta\overline U_A}{d_n}
\le{}&\frac43\beta\kappa_Ac_{N,n}^2
\left[\frac{32(1-x)}{n}\langle(\operatorname{tr}Q)^2\rangle_\rho
+\frac{225}{2n^2}\right].
\end{aligned}
}
\tag{21}
\]
The true mean-force reference, the favorable divergence remainder, original label divergence (5), and actual conditional information (6) all remain. Equation (21) quantitatively removes the Gram-pin mismatch from the leading charged comparison. It leaves an explicit mean-force difference to estimate, rather than claiming that difference follows from small input relative entropy.

The statement is fixed-mass: \(C_Q\) may diverge as \(m\downarrow0\). Neither (19) nor (21) controls the remaining \(\mathfrak b_{\theta,j}\), whose dependence on color angular interactions and the full singlet support survives fixing \(Q\). An independent actual-model bound on a surviving Yukawa or commutator term is being checked separately. No full pressure, energy, or mass-removal conclusion is claimed.

## Full pin separation

The [parent's proposed pin separation](pinned-rank-response18.md#possible-pin-separation) has a further consequence of the same lemma. In original coordinates \(Q=Q_A+Q_B\), let
\[
U_{A,j}=\frac{\kappa N^2}{\alpha}\|Q_A-\alpha C_j\|^2,\qquad
U_{B,j}=\frac{\kappa N^2}{1-\alpha}\|Q_B-(1-\alpha)C_j\|^2.
\tag{22}
\]
These obey exactly
\[
\mathcal V_{\rm sep}:=U_{A,j}+U_{B,j}-U_j
=\frac{\kappa N^2}{\alpha(1-\alpha)}
\|Q_A-\alpha Q\|^2\ge0.
\tag{23}
\]
In particular the extra operator does not depend on the center. Equation (15), in the undilated coordinates, now gives
\[
\boxed{
\begin{aligned}
\overline{\mathcal V}_{\rm sep}
:=\sum_jp_j\langle\mathcal V_{\rm sep}\rangle_j
&\le32\kappa\frac{n-n^{-1}}{1+x}
\langle(\operatorname{tr}Q)^2\rangle_\rho\\
&\le288\kappa C_Q\,\frac{n-n^{-1}}{1+x}.
\end{aligned}
}
\tag{24}
\]
The exact simplification is
\(\alpha N^2(1-x)/[n(1-\alpha)]=(n-n^{-1})/(1+x)\).
This is the parent's sharper target with constant \(32\), including its crucial \(1-\alpha\) cancellation. It costs \(O(n)\) even when the corner is almost all the full matrix.

The separated pin is not fully gauge invariant. Let \(H_j^{\rm sep}\) be the restriction of its positive form sum \(H+U_{A,j}+U_{B,j}\) to the original full physical space. Smooth compactly supported physical vectors form a dense domain for it; its heat trace is finite and nonzero. Its Gibbs state \(\Gamma_j^{\rm sep}\) remains a full physical reference. It is not the product of Gibbs states for the two visible multiplication pins.

Write \(Z_j^{\rm sep}\) for its heat trace, \(\mathcal Z_{\rm sep}=\sum_jZ_j^{\rm sep}\), and \(r_j^{\rm sep}=Z_j^{\rm sep}/\mathcal Z_{\rm sep}\). Form ordering and min–max give \(Z_j^{\rm sep}\le Z_j^{\rm pin}\), so \(\mathcal Z_{\rm sep}<\infty\); it is positive. The finite-energy variational lower bound and (24) supply the required absolute logarithm sums with the actual \(p_j\). Therefore the same recorded chain rule as for the original pin gives
\[
\begin{aligned}
\mathfrak D_{\rm sep}
&:=D(p\Vert r^{\rm sep})
+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm sep})\\
&=\mathfrak D_{\rm pin}
+\beta\overline{\mathcal V}_{\rm sep}
+\log\frac{\mathcal Z_{\rm sep}}{\mathcal Z_{\rm pin}}\\
&\le L_{\rm pin}
+32\beta\kappa\frac{n-n^{-1}}{1+x}
\langle(\operatorname{tr}Q)^2\rangle_\rho.
\end{aligned}
\tag{25}
\]
Thus \(\mathfrak D_{\rm sep}/N^2=O_{m,I,\kappa}(n^{-2}+n/N^2)\), with the new reference's classical label divergence retained. The inequality does not silently identify the two label laws. If the old label law \(r\) is retained instead, the analogous direct sum has
\[
D(p\Vert r)+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm sep})
\le\mathfrak D_{\rm pin}+\beta\overline{\mathcal V}_{\rm sep}.
\tag{26}
\]
Here each reference block has weight \(r_j\), independent of the new heat trace, so (26) retains exactly the original label divergence.

Equations (25)–(26) are substantive reference changes, beyond the modular identity (21). All data-processing statements can now use the true marginal of \(\Gamma_j^{\rm sep}\), still a coupled full physical state. Since \(\overline{\mathcal V}_{\rm sep}=O(n)\), the extra pin coupling is subleading at the corner scale. The original full Hamiltonian, its mean force, and its Gauss constraint have not been separated, and the original \(O(N^2/n^2)\) divergence need not be \(o(n^2)\) at extreme ratios.

## Full-rank resolution

The root's [resolution refinement](pinned-resolution-refinement18.md) passes a direct check. At \(\epsilon=1/N\), the completed exact instrument identities give
\[
e_{1/N}=\frac{5\langle R^2\rangle_\rho}{2N}\le\frac52C_R,\qquad
\overline U\le\frac{225}{2}\kappa,\qquad
\log C_{\rm lat}=45\log\left(1+\sqrt{\frac{\pi}{\beta\kappa}}\right).
\tag{27}
\]
Let \(C_{\rm pin}\) be the right side of (2) with these bounds substituted; it is fixed-mass and uniform in both ranks. Equations (24)–(26) prove
\[
\boxed{
\begin{aligned}
D(p\Vert r^{\rm sep})
+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm sep})
&\le C_{\rm pin}
+32\beta\kappa\frac{n-n^{-1}}{1+x}
\langle(\operatorname{tr}Q)^2\rangle_\rho,\\
\frac{\mathfrak D_{\rm sep}}{d_n}
&=O_{m,I,\kappa}(n^{-1}),\qquad N>n.
\end{aligned}
}
\tag{28}
\]
The same upper bound holds with the original label divergence \(D(p\Vert r)\) in the first line. This last claim uses (26), not equality of the two label laws. Any fixed corner-plus-boundary channel reduces the branch divergences, so its true separated-reference marginals inherit the uniform corner-normalized bound. The mean-force formulas (3)–(6) can use either true reference throughout.

### One-sided rank transfer at this resolution

The earlier \(O((1+\log n)/n^2)\) absolute \(\mathcal K\)-transfer is not obtained just by setting \(\epsilon=1/N\), because \(H_J=O(1+\log N)\). There is, however, a useful new one-sided \(O(1/n)\) transfer. It follows from the exact pressure accounting and small-dimensional Cartan entropy, without asserting a bound for every rare branch.

Write \(e_{N,n}[\sigma]\) for the entropy correction in source (26), and put
\[
a_{N,n}:=\frac1{\gamma d}-\frac1{d_n}
=\frac{N-n}{n(N+1)d_n}\ge0.
\tag{29}
\]
At any resolution, mean charge preservation and concavity give \(\delta H_{\rm ch}\le0\). The already proved entropy changes obey \(\delta S_A,\delta S_D\le b_\epsilon\), while nonnegativity of every branch Cartan entropy gives \(\delta h\ge-h[\rho]\). Therefore
\[
\delta e_{N,n}
\le\frac{h[\rho]}{\gamma d}
+b_\epsilon\left(a_{N,n}+\frac1d\right),
\qquad
\mathcal K[\rho]-\sum_jp_j\mathcal K[\rho_j]
=\frac{\mathfrak D}{d}+\delta e_{N,n},
\tag{30}
\]
where \(\mathfrak D=\sum_jp_jD(\rho_j\Vert\rho)
\le\beta e_\epsilon+H_J\). The sign of the second identity follows from
\(\delta(\mathcal K+e_{N,n})=-\mathfrak D/d\).

At \(\epsilon=1/N\), \(b_\epsilon\le\beta e_\epsilon=O(1)\), \(h[\rho]\le\Lambda(n-1)\), and \(H_J=O(1+\log N)\). Since \((1+\log N)/(N^2-1)\) decreases for \(N\ge3\), equations (29)–(30) prove
\[
\boxed{
\mathcal K[\rho]
\le\sum_jp_j\mathcal K[\rho_j]
+\frac{\Lambda}{n}
+O_{m,I}\!\left(\frac{1+\log n}{n^2}\right),
\qquad N>n.
}
\tag{31}
\]
Here \(h[\rho]/(\gamma d)\le\Lambda N/[n(N+1)]\), and \(a_{N,n}\le4/(3n^3)\). Thus the refined reference theorem is compatible with a vanishing original-to-branch upper comparison at all rank ratios. This is a newly derived one-sided result with the weaker \(O(1/n)\) rate; it does not silently reuse the sharper earlier absolute allowance.

## Charged pin replacement audit

The complete [parent derivation](pinned-rank-response18.md#complete-charged-pin-replacement) passes an independent algebra, sign, and countable-domain check. For \(U^A_j\) in (18), define the canonical comparison Hamiltonians \(H_{n,m,\lambda}+U^A_j\) and their heat traces \(Z^A_{\lambda,j}\), including the singlet trace \(Z^A_{s,j}\). Keep the original charge probabilities, carrier pairs, and actual conditional boundary state fixed. Both changes of the sector and joint remainders are then exactly
\[
R^A_{\bullet,j}-R_{\bullet,j}
=\beta\operatorname{Tr}\mu_{A,j}U^A_j
+\sum_\lambda s_{\lambda|j}
\log\frac{Z^A_{\lambda,j}}{Z_\lambda},
\qquad \bullet\in\{\mathrm{sec},\mathrm{joint}\}.
\tag{32}
\]
The common boundary modular term cancels only within the same bin and the same reference change. Neither boundary states nor charge probabilities are made constant across bins. The two fixed weights in \(R_\theta\) sum to one, so substituting both heat and relative-entropy changes in the complete \(\mathcal C_\theta\) gives
\[
\boxed{
\mathcal C_{\theta,j}
=\mathcal C^A_{\theta,j}
+\beta\operatorname{Tr}\mu_{A,j}U^A_j
+\log\frac{Z^A_{s,j}}{Z_n^s}
\le\mathcal C^A_{\theta,j}
+\beta\operatorname{Tr}\mu_{A,j}U^A_j.
}
\tag{33}
\]
Min–max for the positive pin supplies the last sign. All charged logarithms have canceled, rather than being separately discarded.

The new sector Gibbs factors are faithful in each nonempty charge sector. The averaged pin expectation is finite by (17). Common lower bounds and sector Gibbs variation prove absolute summability of the new charged partition logarithms. For the new singlet logarithm, the fixed invariant Gaussian trial state with full fermion vacuum has energy \(O_{m,I}(n^2)\) and Gram second moment \(O(1)\), uniformly in rank. Its Gibbs variational bound gives
\(-\log Z^A_{s,j}\le C_{m,I,\kappa_A}n^2(1+\|C_j\|^2)\).
The actual label second moment is finite and uniformly bounded at both resolutions. These facts establish finiteness before averaging (32)–(33), including the new joint cross entropy.

Consequently (17) gives the explicit useful inequality
\[
\boxed{
\begin{aligned}
\frac1{d_n}\sum_jp_j\mathcal C_{\theta,j}
&\le\frac1{d_n}\sum_jp_j\mathcal C^A_{\theta,j}\\
&\quad+\frac43\beta\kappa_Ac_{N,n}^2
\left[\frac{32(1-x)}{n}\langle(\operatorname{tr}Q)^2\rangle_\rho
+\frac{225}{2}\epsilon^2\right].
\end{aligned}
}
\tag{34}
\]
It is \(O(1/n)\) at either \(\epsilon=1/n\) or \(1/N\), uniformly over every \(N>n\). The unchanged Cartan, overlap, and interaction terms can remain beside it in the full rank bound; (31) supplies the one-sided transfer when the finer resolution is chosen. This is a change of the canonical comparison reference inside the retained charged expression, distinct from the true mean-force marginals controlled by (28). An inequality relating those two reference families beyond the retained identities is still needed for full pressure closure.

## Readback and verification

The full 34-equation response passed author readback. The complete independent fourth-moment audit was then read and passes: its character contraction reproduces both coefficients in (11), its explicit bounds prove (13) for every \(N\ge4\), its direct endpoint handles \((N,n)=(3,2)\), and its pointwise flavor diagonalization proves the Frobenius estimate without an extra dimension factor. Its form and countable-logarithm arguments justify both versions of the separated reference. These conclusions do not rely on the parent's alternative third-moment/Poincaré derivation.

The first targeted structural pass checked 34 consecutive equation tags, six then-existing local links and anchors, paired math delimiters and environments, control bytes, and trailing whitespace; the path-specific diff check passed. The audit link added above is to the completed file. No whole-unit validation or commit was run here.

## Durable source assembly

The parent assigned sole authorship of [corner Gram pin transport](../work/corner-gram-pin-transport.md). Its 27-equation source is complete and passed full author readback. It contains the exact \(32\) Haar bound, the actual pin transport, both physically restricted recorded-reference comparisons, the full-resolution \(O(1/n)\) theorem and same-rank pressure sandwich, and the complete charged canonical-pin replacement. The full independent source review is assigned to the fourth-moment reviewer. The companion [fine pinned rank comparison](../work/fine-pinned-rank-comparison.md) owns the one-sided transfer and true-pinned modular accounting; only its stable scope is cited in the transport source.

The updated fourth-moment audit's fine-resolution, same-rank pressure, and charged-reference sections were read in full and pass. The source uses its exact normalized simplification \(\mathcal B_{N,n}/d_n=32\kappa\langle(\operatorname{tr}Q)^2\rangle/[n(1+x)]\). Targeted verification passed for the new source and this response: 27 and 34 consecutive tags, thirteen then-existing local links and anchors, paired math delimiters and environments, control bytes, whitespace, and the path-specific diff check. No broader validation was rerun.

The independent [cross-operator response](pinned-cross-operator-response18.md) was also read in full and passes its CAR normalization, exact full-singlet compression, parity comparison, shared heat/reference budget, and recorded-state signs. It supplies a separate \(O((N-n)/N)\) normalized control on removal of the actual fixed-cut Yukawa coupling, retaining the quartic coupling and physical constraint. It is not inserted into the transport source's scope.

## Final transport freeze

The complete [durable transport review](../work/corner-gram-pin-transport-review.md) has now been read in full and passes. It independently checks all 27 source equations, the expanded permutation contraction, the low-rank endpoint, support and countable arguments, the same-rank pressure signs, and the complete charged cancellation. The parent has also read and passed the complete source and review.

The final source backlink to that review has been added and read back; the path-specific diff check passes. The reviewer reports a passing final structural check of the complete source and review. No settled formula check or broader validation was repeated. The source is now frozen, with its stated unresolved mean-force and full-pressure scope retained.
