# Channel analysis

Research date: 2026-10-12. Scope: the undeformed full physical Hamiltonian in the problem. Both supplied papers at commit adc7f1241b42e322a6451854ab7e4b4c146bf78a are accepted as baseline; this note does not audit them.

## Result

The exact slice formula supplied with the threshold paper implies the following result: **for every \(N\geq3\), every Spin(9) isotypic restriction has noncompact resolvent.** The mechanism already occurs in the \(2+1\) channel of SU(3). It uses bounded-energy internal test functions, without assuming a lower-rank excited eigenstate. This rules out transferring the SU(2) compact-sector proof directly. It does not imply absence of embedded eigenvalues.

At \(N=3\), a different observation remains useful: a large third highest-weight coordinate forces a \(2+1\) channel to use a high angular SU(2) sector. The supplied confinement estimate gives a lower bound of order \(\lambda_3^{4/3}\) on the **channel-model threshold**. Identification with the essential threshold of the actual SU(3) restriction, and binding below that threshold, remain separate unproved steps.

## Source

* [Threshold introduction](../input/openai/threshold-bound-state/sections/01-introduction.tex), Theorem thm:main: every internal threshold kernel is a one-dimensional Spin(9) singlet.
* [Threshold fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), Lemma lem:slice and equations fast:unitary-normalization, eq:slice-charge, fast:E-coordinate, fast:R-coordinate, fast:density-term: exact gauge slice, density, and charge remainder.
* Same file, Lemma lem:fast-line: neutral even fast ground line, common to all charges at scalar centers; rotation and block-permutation covariance; uniform oscillator moments and derivatives on compact separated-center charts.
* [SU(2) paper](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), Proposition prop:confinement, equation eq:confinement: when \(\mu_2>m+M\), \(q_2\geq\frac14\|\nabla\Psi\|^2+c_m\int r|\Psi|^2\), where \(c_m=(m+9)/3-C>0\).
* \(F_{16}=44\oplus84\oplus128\) is also described by Taylor, [M(atrix) Theory: Matrix Quantum Mechanics as a Fundamental Theory, hep-th/0101126](https://arxiv.org/abs/hep-th/0101126), around equation (130). Only this finite-dimensional Clifford representation statement is used from that external source.

## A bounded form sequence suffices

For nonnegative self-adjoint \(H\), compact resolvent is equivalent to compactness of the inclusion of its form domain into its Hilbert space. It suffices to find, within one exact isotypic subspace, normalized vectors satisfying

\[
\Psi_R\rightharpoonup0,\qquad \sup_R q_H(\Psi_R)<\infty.
\]

An exact internal eigenstate, a fixed-energy Weyl sequence, and a full HVZ theorem are unnecessary for this conclusion. Disjoint escaping radial shells make the vectors orthogonal. Bounded energy expectation supplies exactly the required form bound, not an eigenvalue.

## Every rotation type occurs in the SU(3) channel

For \(3=2+1\), the slow bosonic variable consists of an internal SU(2) triple \(B=(B^1,B^2,B^3)\in(\mathbb R^9)^3\), modulo SO(3) color rotation, and a nonzero relative center vector \(y\in\mathbb R^9\). Its slow Clifford module is \(F_{16}^{\widehat\otimes4}\). The fast line has no stabilizer character.

Choose \(B^a=s_ae_a\), with three distinct positive singular values \(s_a\), and choose \(y\) with nonzero components on each of these three axes and on their orthogonal complement. A spatial rotation preserving the gauge class of \(B\) can act on its span only by sign changes commuting with the distinct singular-value matrix. Preservation of \(y\) removes every nontrivial such sign change. The stabilizer of \(([B],y)\) in Spin(9) is therefore exactly

\[
H=\operatorname{Spin}(5),
\]

fixing the four-dimensional span of \(B^1,B^2,B^3,y\). There is no remaining compensating color action. The SU(2) center acts trivially on the Clifford fiber because its action is the lift of sixteen copies of the adjoint action.

The slow fiber restricted to \(H\) contains both the singlet and the four-dimensional spin representation. Already \(44=\operatorname{Sym}^2_0\mathbb R^9\) contains \(H\)-singlets. Moreover \(128=(\mathbb R^9\otimes S_{16})\ominus S_{16}\) contains \(S_4\), since \(S_{16}|_H=4S_4\) and \(\mathbb R^9|_H=4\mathbf1\oplus\mathbf5\). Choose singlets in the other Clifford factors.

Every integral Spin(9) type contains an \(H\)-singlet, and every half-integral type contains \(S_4\). Here is an explicit branching chain. Set \(a=0\) in the integral case and \(a=1/2\) in the half-integral case:

\[
\begin{aligned}
B_4:&\quad(\lambda_1,\lambda_2,\lambda_3,\lambda_4),\\
D_4:&\quad(\lambda_2,\lambda_3,\lambda_4,a),\\
B_3:&\quad(\lambda_3,\lambda_4,a),\\
D_3:&\quad(\lambda_4,a,a),\\
B_2:&\quad(a,a).
\end{aligned}
\]

Every adjacent pair satisfies orthogonal interlacing. Frobenius reciprocity therefore puts every \(V_\lambda\) in smooth sections of the slow-fiber bundle over Spin(9)/Spin(5).

Extend a nonzero section of this type to a small invariant tubular neighborhood, multiply by a smooth compactly supported transverse cutoff, and retain a nonzero isotypic projection. The resulting slow state \(f_\lambda(B,y)\) is smooth, gauge equivariant, of exact rotation type \(\lambda\), and compactly supported in \(B\) and in a separated-center annulus for \(y\). Its internal charge norm is finite. No joint gauge-and-rotation singlet in the SU(2) Clifford module is needed.

## Lift to the full operator

Under \(X=Rx\), the original charge becomes

\[
Q_v=R^{-1}D_v(R^3,0).
\]

In the supplied exact slice set

\[
h=R^3,\qquad b=c(y)+R^{-1}B,\qquad z=R^{-3/2}t.
\]

Thus the original internal variable stays \(B=O(1)\), the original center separation is \(Ry=O(R)\), and the original fast coordinate is \(R^{-1/2}t\). In flat slice measure take the normalized product of \(f_\lambda(B,y)\) and the common fast vacuum \(\chi(c(y),t)\). Include the internal scaling normalization \(R^{9\dim\mathfrak{su}(2)/2}\), and use the inverse of the source's exact density normalization to return to the full measure. Denote the resulting equivariant lift by \(J_R\).

The source's exact formula is

\[
Q_v=R^{1/2}E_v(b)+R^{-1}D_v^s(R^3,0)+R^{-1}R_v(R^3,0).
\]

On the chosen trial product its terms obey the following estimates.

* \(E_v(c)\chi(c)=0\) for every \(v\). Smoothness and uniform oscillator bounds give \(E_v(c+R^{-1}B)-E_v(c)=O(R^{-1})\), so the fast contribution has norm \(O(R^{-1/2})\).
* Internal differentiation in \(D_v^s\) produces \(R\partial_B\), while its bracket multiplier is \(R^3[R^{-1}B,R^{-1}B]=R[B,B]\). Division by \(R\) gives precisely the internal SU(2) charge. Center derivatives, including derivatives of \(\chi(c)\), contribute \(O(R^{-1})\).
* The exact remainder contains oscillator-polynomial terms, \(tp_t\), and \(h^{-1/2}tp_b\), plus bounded spin and density terms. Here \(p_b=O(R)\), \(h^{-1/2}=R^{-3/2}\), and every required oscillator moment is bounded. After division by \(R\), its norm is \(O(R^{-1})\), or smaller.

Consequently

\[
\|Q_vJ_Rf_\lambda\|\leq\|Q_{v,2}f_\lambda\|+o(1)
\]

for every charge. The exact slice density preserves the slow norm. A finite covariant atlas handles relative directions; center-cutoff derivatives are \(O(R^{-1})\). Gaussian tails may be cut off at slowly growing oscillator radius, with vanishing form error, to obtain compactly supported core vectors.

The lift is Spin(9) equivariant, so its image stays in the selected type. It is normalized up to a vanishing cutoff error and supported where \(|X|\asymp R\). A sparse sequence of radii gives disjoint supports and a bounded form sequence. This proves noncompactness of every SU(3) isotypic resolvent.

For \(N>3\), use \(2+1+\cdots+1\). Choose the same internal \(B\) and generic separated centers. Their stabilizer is a subgroup of the above Spin(5). Restricting the common representations in \(V_\lambda\) and the slow fiber preserves an intertwiner. Extra center Clifford factors contain a Spin(5) singlet. Choose a center shape whose nontrivial singleton permutations are not spatial rotations; averaging over disjoint labeled shape patches enforces the residual gauge permutation without canceling the state. The only internal bracket is still in the fixed SU(2) block, so the same form estimate applies. This proves noncompactness for all \(N\geq3\).

## SU(3) channel threshold

Write \(e_2(\mu)=\inf\sigma(h_{2,\mu})\), and define

\[
\mathcal A_\lambda=
\left\{\mu:\mathcal H_{2,\mu}\ne0,\quad
\operatorname{Hom}_{\operatorname{Spin}(9)}
\left(V_\lambda,V_\mu\otimes F_{16}\otimes L^2(S^8)\right)\ne0
\right\}.
\]

For the channel Hamiltonian \(h_2-\frac12\Delta_y\), with orthonormal trace-metric relative coordinate, the threshold is

\[
\tau^{2+1}_\lambda=\inf_{\mu\in\mathcal A_\lambda}e_2(\mu).
\]

Fixed relative angular momentum contributes a centrifugal term decaying as \(|y|^{-2}\), hence no constant threshold. Internal point and continuous spectra both enter \(e_2\). The preceding construction proves that this infimum is finite.

The same form lift proves one half of the comparison with the actual operator:

\[
\inf\sigma_{\rm ess}(h_{3,\lambda})\leq\tau^{2+1}_\lambda.
\]

Indeed, approximate \(e_2(\mu)\) by smooth internal form-core states, couple their finite rotation type and an allowed relative spherical harmonic to \(\lambda\), and multiply by a fixed relative radial annulus profile. The lifted form expectations converge to the internal expectation. Infinitely many disjoint outer annuli and the min–max principle put the essential bottom below that expectation. Then optimize over the internal trial state and admissible \(\mu\). This argument does not require an internal eigenvector.

Let \(K=\operatorname{Spin}(8)\) fix the relative direction. By Frobenius reciprocity, an admissible \(\mu\) requires a common \(K\) type \(\nu\) in \(V_\lambda|_K\) and \(V_\mu|_K\otimes F_{16}|_K\). For a contributing internal type \(\kappa\subset V_\mu|_K\), interlacing gives

\[
\nu_2\geq\lambda_3,\qquad \kappa_2\leq\mu_2.
\]

Every orthogonal weight coordinate of \(F_{16}|_K\) has absolute value at most 2. Tensoring by it increases the second dominant coordinate by at most 2. Indeed, multiplying the Weyl numerator for \(\kappa\) by this finite weight character shows that every possible constituent has \(\nu+\rho=w(\kappa+\rho+\beta)\), where \(\beta\) is a fiber weight. Adding \(\beta\) changes the second-largest absolute coordinate by at most 2, and Weyl straightening only sorts these absolute coordinates. Therefore

\[
\boxed{\mu_2\geq\lambda_3-2.}
\]

Sufficiently large \(\lambda_3\) thus forces every internal channel into a compact SU(2) sector of the supplied theorem.

The fully separated \(1+1+1\) free orbital representation has at most two rows before tensoring the two center Clifford factors. Their combined weight-coordinate bound is 4. Thus \(\lambda_3>4\) excludes the zero-energy all-singleton channel. Permutation invariance can only remove additional types.

## Quantitative internal lower bound

Let \(S_{IJ}\) be the finite fermionic rotation generators and define

\[
s_F^2=\left\|\sum_{I<J}S_{IJ}^2\right\|,\qquad
C_2(\mu)=\sum_{i=1}^4\mu_i(\mu_i+9-2i),\qquad
A_\mu=(\sqrt{C_2(\mu)}-s_F)_+^2.
\]

Generators are normalized so the vector Casimir is 8. Pointwise Cauchy–Schwarz gives

\[
\sum_{I<J}|L_{IJ}^{\rm orb}\Psi|^2\leq r^2|\nabla\Psi|^2.
\]

Apply the triangle inequality to \(L^{\rm orb}=J-S\) on \(\Psi/r\). Radial multiplication commutes with rotations and \(J^2=C_2(\mu)\) on the whole isotypic space. Hence

\[
\|\nabla\Psi\|^2\geq A_\mu\int r^{-2}|\Psi|^2.
\]

One first works away from the origin and then takes a radial cutoff limit. Combining with the supplied confinement estimate gives

\[
e_2(\mu)\geq
\inf_{r>0}\left(\frac{A_\mu}{4r^2}+c_mr\right)
=3\,2^{-4/3}A_\mu^{1/3}c_m^{2/3}.
\]

Choose \(m\) just below \(\mu_2-M\). Then \(c_m\geq\mu_2/3-C_0\) and \(C_2(\mu)\geq2\mu_2^2\). For fixed positive constants \(c,C_1\),

\[
e_2(\mu)\geq c(\mu_2-C_1)_+^{4/3},\qquad
\tau^{2+1}_\lambda\geq c(\lambda_3-C_1-2)_+^{4/3}.
\]

This bound concerns the precisely defined channel model and follows from the accepted SU(2) coercivity inequality. Its constants are not optimized.

## Remaining step

The noncompactness construction concerns the actual full operator and is complete at the form level. The threshold lower bound concerns an asymptotic model. An equality such as

\[
\inf\sigma_{\rm ess}(h_{3,\lambda})=\tau^{2+1}_\lambda
\]

requires the reverse inequality, through an exterior localization theorem controlling degenerating internal scales, rotation projection, and gauge permutation. The supplied threshold paper controls null profiles; it does not itself state this positive-energy sector theorem. The equality is **not claimed proved here**.

Even after proving it, a positive eigenvalue requires a full SU(3) trial subspace with Rayleigh quotient strictly below the threshold. Noncompactness leaves this possible. The present result does not establish binding or unbounded positive point spectrum.
