# Bounded shear cap domain

Lacia read the complete [entry](../ENTRY.md) and [problem](../input/problem.md), then the authoritative [Gaussian Fisher source](../work/ordered-gaussian-fisher.md), [operator cap source](../work/cross-operator-cap.md), [coherent curvature source](../work/coherent-curvature-form.md), and [oblique kinetic source](../work/ordered-oblique-block-kinetic.md). This branch addresses a new sufficient hypothesis for the joint domain; it does not repeat their completed checks.

The Gaussian and operator cap are compatible on every block domain with a fixed relative shear bound. An explicit cap cutoff gives a normalized isometric child embedding with coefficient one, an extensive flat derivative allowance, and exponentially small frozen oscillator localization cost. The shear dependence is quantified and is necessary at the indicated scale. A separate Wick calculation also gives an extensive uncapped Gaussian quartic expectation. None of these statements estimates the live angular derivative or proves global coverage by bounded shear domains.

The covariance, net tail, cutoff gradient, normalized Fisher estimate, frozen oscillator cost, and correlated Gaussian Wick moment passed the [independent review](cap-domain-review18.md). The review's two qualifications, the oblique metric factor and the distinction between inner and outer cutoff radii, are explicit below.

Proposed canonical proof filename, if the parent chooses to promote this result: `work/bounded-shear-gaussian-cap.md`. No canonical file was edited by this branch.

## Relative geometric condition

Use the notation of the Gaussian source. Let \(\mathcal H=\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), \(N=p+q\), and let \(1\le s\le8\) count the transverse components under consideration. The physical case has \(s=8\). Put

\[
D_I Z=B_I^+Z-ZB_I^-,\qquad
e=D_1\ge rI>0,\qquad
D=(D_2,\ldots,D_{s+1})^{\mathsf T},\qquad
\|De^{-1}\|_{\rm op}\le S,
\quad g=1+S^2.
\tag{1}
\]

The constants \(r,S\) are fixed across the whole child-coordinate domain. The shear condition is equivalent to the following geometric inequality on rectangular differences:

\[
\sum_{j=2}^{s+1}\|B_j^+Z-ZB_j^-\|_{\rm HS}^2
\le S^2\|B_1^+Z-ZB_1^-\|_{\rm HS}^2
\qquad(Z\in\mathcal H).
\tag{2}
\]

Indeed, conjugating \(e^{-1}D^*De^{-1}\le S^2I\) by \(e\) gives \(D^*D\le S^2e^2\). There is no commutation assumption in this equivalence. This relative condition allows arbitrarily broad distinguished blocks and arbitrarily large transverse amplitudes whenever their rectangular differences satisfy (2). An absolute amplitude cap is sufficient but not required.

Let \(C\) be the positive axial curl, \(K=C^*C\ge r^2I\), and

\[
G=I+De^{-2}D^*,\qquad
AGA=K,\quad A>0,\qquad
\phi_B(z)=\left(\frac{\det(2NA)}{\pi^{spq}}\right)^{1/2}e^{-Nz^*Az}.
\tag{3}
\]

The physical coordinates are \(\sqrt2\operatorname{Re}z\) and \(\sqrt2\operatorname{Im}z\). Under the probability density \(|\phi_B|^2\), the complex vector is centered proper Gaussian: \(\mathbb E(zz^{\mathsf T})=0\).

## Covariance

The shear bound implies \(I\le G\le gI\). Therefore

\[
r^2I\le K=AGA\le gA^2,
\qquad
A\ge\frac r{\sqrt g}I,
\qquad
\boxed{\ \Sigma_B:=\mathbb E(zz^*)=(2NA)^{-1}
\le vI,\quad v=\frac{\sqrt g}{2Nr}.\ }
\tag{4}
\]

The second implication follows from the scalar spectral theorem for the positive matrix \(A\), so it does not commute \(G\) and \(K\). This is a raw axial-coordinate estimate. It retains the oblique metric exactly in the definition of \(A\).

## Cap probability

Write the transverse coordinates as \(Z_i\in\mathbb C^{p\times q}\), \(1\le i\le s\), and define the horizontal and vertical concatenations

\[
W_+=(Z_1\ \cdots\ Z_s)\in\mathbb C^{p\times sq},\qquad
W_-=(Z_1^{\mathsf T}\ \cdots\ Z_s^{\mathsf T})^{\mathsf T}
\in\mathbb C^{sp\times q},
\]
\[
\rho(z)=\max\{\|W_+\|_{\rm op},\|W_-\|_{\rm op}\}.
\tag{5}
\]

Thus the simultaneous cap from the operator-cap source is precisely

\[
\rho(z)\le\frac L{\sqrt r},\qquad
R_+=W_+W_+^*\le\frac{L^2}rI_p,\qquad
R_-=W_-^*W_-\le\frac{L^2}rI_q.
\tag{6}
\]

For any complex \(m\times n\) matrix \(W\) whose entry covariance is at most \(vI\), a fixed bilinear form \(u^*Ww\), with unit \(u,w\), is proper complex Gaussian of variance at most \(v\). Consequently

\[
\Pr\{|u^*Ww|\ge t\}\le e^{-t^2/v}.
\tag{7}
\]

For completeness, a maximal \(1/4\)-separated subset of the unit sphere in \(\mathbb C^m\cong\mathbb R^{2m}\) is a \(1/4\)-net with cardinality at most \(9^{2m}\). Disjoint radius-\(1/8\) balls lie in the radius-\(9/8\) ball, which gives the volume bound. Two such nets satisfy
\(\|W\|_{\rm op}\le2\max_{u,w}|u^*Ww|\): approximation of the maximizing unit vectors loses at most \(\tfrac12\|W\|_{\rm op}\). A union bound in (7) gives

\[
\Pr\{\|W\|_{\rm op}>t\}
\le9^{2(m+n)}e^{-t^2/(4v)}.
\tag{8}
\]

Both concatenations simply reorder the same Gaussian coordinates, so (4) applies to each; they need not be independent. Since \(p+sq\le sN\) and \(sp+q\le sN\), a second union bound yields

\[
\boxed{\quad
\Pr_B\left\{\rho(z)>\frac L{\sqrt r}\right\}
\le2\exp\left[-N\left(\frac{L^2}{2\sqrt g}-2s\log9\right)\right].
\quad}
\tag{9}
\]

The estimate is uniform over every noncommuting background satisfying (1). The displayed bound can always be replaced by its minimum with one. For example, for any fixed \(a>\tfrac12\log2\), choosing

\[
L_0^2=2\sqrt g\,(2s\log9+a),\qquad
\delta_N=2e^{-aN}<1
\tag{10}
\]

gives an inner cap of mass at least \(1-\delta_N\), uniformly for \(N\ge2\). Its radius parameter \(L_0\) is independent of rank.

## Fixed cutoff and child embedding

Fix \(L_1>L_0\), and set \(\Delta L=L_1-L_0\). Define a real Lipschitz cutoff, in the fixed raw coordinates, by

\[
\chi(z)=
\begin{cases}
1,&\sqrt r\rho(z)\le L_0,\\
(L_1-\sqrt r\rho(z))/\Delta L,&L_0<\sqrt r\rho(z)<L_1,\\
0,&\sqrt r\rho(z)\ge L_1.
\end{cases}
\]
\[
\mathcal Z(B)=\|\chi\phi_B\|^2,\qquad
\psi_B(z)=\mathcal Z(B)^{-1/2}\chi(z)\phi_B(z),\qquad
1-\delta_N\le\mathcal Z(B)\le1.
\tag{11}
\]

Both concatenation norms are one-Lipschitz in the complex Hilbert--Schmidt norm of the whole tuple; their maximum has the same property. In physical coordinates this is Lipschitz constant \(1/\sqrt2\), so

\[
|\nabla_Y\chi|^2
\le\frac r{2(\Delta L)^2}\,
\mathbf1_{\{\rho>L_0/\sqrt r\}}
\quad\text{almost everywhere}.
\tag{12}
\]

The cutoff is residual-block equivariant and invariant under transverse real orthogonal rotations. It is independent of \(B\), which is essential. In particular, the full physical scalar cutoff gradient from the exact oblique metric is

\[
|d\chi|_{\rm physical}^2
=\langle\nabla_Y\chi,G\nabla_Y\chi\rangle
\le\frac{gr}{2(\Delta L)^2}
\mathbf1_{\{\rho>L_0/\sqrt r\}}.
\tag{13}
\]

Its block covector and orbital covector vanish. Thus the live \(C_Y\) coefficient introduces no additional derivative of this particular scalar cutoff; the \(D\) term is exactly the factor \(G\) retained in (13). This statement concerns the cutoff multiplier, not the derivative of the normalized Gaussian or of a general child wavefunction.

For every real block variation \(\partial\), differentiating (11) gives an orthogonal projection identity in the real Hilbert space of real wavefunctions:

\[
\partial\psi_B
=\mathcal Z(B)^{-1/2}
\left(I-|\psi_B\rangle\langle\psi_B|\right)\chi\,\partial\phi_B,
\qquad
\langle\psi_B,\partial\psi_B\rangle=0,
\]
\[
\|\partial\psi_B\|^2
\le\mathcal Z(B)^{-1}\|\chi\partial\phi_B\|^2
\le\frac1{1-\delta_N}\|\partial\phi_B\|^2.
\tag{14}
\]

For the physical \(s=8\) block sum, the previously proved Fisher estimate consequently becomes

\[
\boxed{\quad
\frac1{2N}\sum_{I,a}\|\partial_{B_I^a}\psi_B\|^2
\le\frac{16}{1-\delta_N}\frac{pq}{r^2}.
\quad}
\tag{15}
\]

Let \(\mathcal O\) be any open block-coordinate domain on which (1) holds, and let \(H_{{\rm ch},m}\) be the complete ambient-normalized child Hamiltonian with its relative-center factor and positive mass term, on the appropriate Dirichlet form closure. For compact smooth child vectors, including arbitrary finite fermion and spectator factors, define

\[
(J_\chi f)(B,z)=f(B)\psi_B(z).
\tag{16}
\]

This is an isometry. Pointwise normalization preserves every child multiplication expectation, including the slow Yukawa operator, and the second identity in (14) cancels every flat block kinetic cross term. Therefore

\[
\boxed{\quad
q_{H_{{\rm ch},m}}[f]
\le q_{H_{{\rm ch},m}\otimes I}[J_\chi f]
\le q_{H_{{\rm ch},m}}[f]
+\frac{16pq}{(1-\delta_N)r^2}\|f\|^2.
\quad}
\tag{17}
\]

The middle child form differentiates only \(B\), exactly as in the Gaussian source. The image is supported in the simultaneous row and column cap with parameter \(L_1\). No estimate of bare child kinetic energy by complete child energy is used. The identity first holds on the indicated core and extends to the child form closure because its additional scalar is bounded. The Lipschitz cutoff belongs to the required cross Sobolev form domain; smoothing in fixed raw coordinates with arbitrarily small enlargement of the outer cap, then taking the form limit, provides compact smooth representatives when needed. The group symmetries can be preserved by compact-group averaging of the smoothing. In particular, it can be used in the capped coherent-curvature form without identifying that cap with the unbounded Gaussian domain.

## Frozen oscillator cost

At each fixed block background let \(H_{\rm osc}(B)\) be the positive realified oscillator with kinetic metric \(G/(2N)\) and potential \(NK/2\), and let \(E_0(B)\) denote its ground energy. The raw Gaussian \(\phi_B\) is its exact ground state. The ground-state transform gives

\[
q_{H_{\rm osc}(B)}[\psi_B]-E_0(B)
=\frac1{2N\mathcal Z(B)}
\int\langle\nabla_Y\chi,G\nabla_Y\chi\rangle|\phi_B|^2\,dY.
\tag{18}
\]

This identity is first obtained by integration by parts for smooth cutoffs and passes to the Lipschitz form limit. Combining (9), (12), and (13) gives

\[
\boxed{\quad
0\le q_{H_{\rm osc}(B)}[\psi_B]-E_0(B)
\le\frac{gr}{4N(\Delta L)^2}
\frac{\delta_N}{1-\delta_N}.
\quad}
\tag{19}
\]

No upper bound on \(E_0(B)\), the block amplitudes, or the oscillator frequencies enters. Equation (19) is a frozen, charge-free positive-curl statement. It does not include the live angular term, a fermion sea derivative, or scalar fast zero-point cancellation on a noncommuting background.

## Uncapped moment

There is also a direct extensive expectation bound that does not use the cutoff. If \(W\) is any centered proper complex Gaussian \(m\times n\) matrix, Wick's two contractions give the exact identity

\[
\mathbb E\operatorname{Tr}(WW^*)^2
=\operatorname{Tr}(\mathbb E WW^*)^2
+\operatorname{Tr}(\mathbb E W^*W)^2.
\tag{20}
\]

Here the notation on the right means the trace of the square of each deterministic expected Gram matrix. To see the identity explicitly, write the left side as
\(\sum_{i,j,a,b}\mathbb E[W_{ia}\overline{W_{ja}}W_{jb}\overline{W_{ib}}]\).
The first contraction sums to the first Gram square, and the second contraction sums to the second. No independence among entries is required.

If the vectorized covariance is at most \(vI\), then \(\mathbb E WW^*\le nvI_m\) and \(\mathbb E W^*W\le mvI_n\). Thus

\[
\mathbb E\operatorname{Tr}(WW^*)^2\le mn(m+n)v^2,
\]
\[
\mathbb E\operatorname{Tr}Q^2
=\mathbb E\operatorname{Tr}R_+^2+\mathbb E\operatorname{Tr}R_-^2
\le s(s+1)pqNv^2,
\qquad Q=\operatorname{diag}(R_+,R_-).
\tag{21}
\]

Insert the deterministic quartic inequality from the operator-cap source,
\(V_Y\le N(1-1/s)\operatorname{Tr}Q^2\), and (4). This proves

\[
\boxed{\quad
\mathbb E_B V_Y\le\frac{s^2-1}{4}\,g\,\frac{pq}{r^2},
\qquad
\mathbb E_B|Y|^2\le\frac{s\sqrt g\,pq}{Nr}.
\quad}
\tag{22}
\]

For \(s=8\), the quartic coefficient is \(63g/4\). Both inequalities also hold for the cutoff state with the right side divided by \(1-\delta_N\), since their integrands are nonnegative and \(0\le\chi\le1\). These are conditional Gaussian expectation estimates; they are not multiplication bounds on arbitrary correlated vectors. They can be integrated against arbitrary child density in a vector of the form (16).

## Shear dependence

The order \(L^2\asymp\sqrt{1+S^2}\) in the sufficient cap estimate cannot be replaced by a constant independent of \(S\). Take \(p=q=k\), \(N=2k\), and commuting scalar blocks with

\[
e=rI,\qquad D_2=SrI,\qquad D_j=0\quad(j\ge3).
\tag{23}
\]

This is realized by \(B_1^\pm=\pm(r/2)I_k\), \(B_2^\pm=\pm(Sr/2)I_k\). The covariance of every entry of \(Z_2\) is exactly \(v=\sqrt g/(2Nr)\), independently across entries. A single row has expected squared norm

\[
\mathbb E\sum_{j=1}^k|Z_{2,1j}|^2
=kv=\frac{\sqrt g}{4r}.
\tag{24}
\]

If \(b:=4L^2/\sqrt g<1\), the cap implies that this row norm is at most \(b\) times its mean. The exponential Markov inequality for a sum of \(k\) mean-one exponential variables gives

\[
\Pr_B\{\text{cap with parameter }L\}
\le\exp[-k(b-1-\log b)]\longrightarrow0.
\tag{25}
\]

Indeed its Laplace transform is \((1+t)^{-k}\), and optimizing \(e^{tkb}(1+t)^{-k}\) gives \(t=b^{-1}-1\). Thus a uniform nonvanishing cap probability requires at least \(L^2\ge\sqrt g/4\) in this family. The numerical net constants in (9) are deliberately coarse, but the shear scaling is correct. If \(S\) grows with rank, the cap and quartic allowances grow correspondingly; this does not repair the earlier counterexample by keeping a fixed cap.

## Remaining scope

The new result closes the raw-Gaussian/cap support mismatch under the explicit additional geometry (1). The same cap-supported vector can now be used simultaneously in the complete-child curvature theorem and the flat Gaussian derivative estimate. The scalar cutoff's full physical gradient also has the controlled bound (13).

It leaves three separate issues: obtaining rank-uniform coverage by such bounded shear domains with acceptable localization cost, controlling the live angular derivative acting on the child vector and Gaussian, and completing the fast scalar and fermionic cancellation for the actual noncommuting operator. In particular, the earlier maximal-coordinate chart counterexample has shear of order \(\sqrt N\), so it is excluded by (1), not contradicted by this result. No prescribed rank-first thermal limit follows from the present local statement.

## Promotion

At the parent's subsequent instruction, the checked argument was promoted to [Bounded shear Gaussian cap](../work/bounded-shear-gaussian-cap.md), with its [independent review](../work/bounded-shear-gaussian-cap-review.md). All displayed equations and constants were preserved. Editorial framing was removed, proof and review backlinks were added, and the source explicitly restricts the closure claim in (17) to the flat child form. Its full physical approximation statement remains on compact child-coordinate support for the compact-core coherent-curvature theorem. The earlier proposed-file paragraph records the status before this authorized promotion.

## Independent divergence verification

The exact derivation in the `Exact Euclidean-divergence obstruction` section of [live-response18.md](live-response18.md) passes this independent check, including its sign, physical factor of two, and complete block derivative sum. The result is an obstruction to an amplitude-independent Euclidean bound for that separate moving term, not for the complete Hamiltonian.

Take \(p=2,q=1,N=3\), \(e=I_2\), \(D_2=B=t\sigma_x\), and \(D_j=0\) for \(j\ge3\). These differences have a traceless physical realization

\[
B_1^+=\tfrac13I_2,\quad B_1^-=-\tfrac23,\qquad
B_2^+=t\sigma_x,\quad B_2^-=0,
\tag{D1}
\]

with all other blocks zero. The background is commuting. It belongs to any fixed open ordered chart whose specified lower gap is less than one, so the calculation does not depend on placing a point on a Dirichlet boundary.

Set \(w=\sqrt{1+t^2}\). Directly from the axial curl,

\[
G=\operatorname{diag}(w^2I_2,I_2,\ldots,I_2),\qquad
K=\operatorname{diag}(I_2,w^2I_2,\ldots,w^2I_2),
\]
\[
A=\operatorname{diag}(w^{-1}I_2,wI_2,\ldots,wI_2),\qquad
GA=AG=wI.
\tag{D2}
\]

The Riccati derivative therefore has the especially simple, full noncommuting form

\[
2w\,\delta A=\delta K-A(\delta G)A.
\tag{D3}
\]

For a variation \(\delta D_j=T\), \(j\ge3\), the off-diagonal entries are \(\delta K_{2j}=-TB\) and \(\delta G_{2j}=BT\); their opposite entries are their adjoints. Thus

\[
\delta A_{2j}=-\frac{TB+BT}{2w},\qquad
\delta W_j=T A_{jj}+B\delta A_{2j}
=\frac{(t^2+2)T-BTB}{2w},\qquad W=D^*A.
\tag{D4}
\]

For a variation \(\delta D_2=T\), one instead has \(\delta K_{22}=0\), \(\delta G_{22}=TB+BT\), and therefore

\[
\delta A_{22}=-\frac{TB+BT}{2w^3},\qquad
\delta W_2=T/w+B\delta A_{22}
=\frac{(t^2+2)T-BTB}{2w^3}.
\tag{D5}
\]

All other entries of \(\delta W\) that could contribute mixed transverse terms to this divergence vanish. These derivatives are taken in the full Hermitian block direction, including directions that leave the commuting locus; neither (D4) nor (D5) differentiates an identity known only on that locus.

The physical orthonormal block basis induces

\[
T_a=\sigma_x/\sqrt2,\ \sigma_y/\sqrt2,\ \sigma_z/\sqrt2,\ \sqrt{3/2}I_2,
\qquad
\sum_aT_a^2=3I_2,\quad
\sum_aT_aBT_a=B.
\tag{D6}
\]

The last basis vector is the relative-center direction; omitting it would change the answer. The final identity follows from \(\sum_{i=x,y,z}\sigma_iB\sigma_i=-B\) for traceless \(B\). Summing (D4) and (D5) against \(T_a\) gives respectively \((t^2+3)I_2/w\) and \((t^2+3)I_2/w^3\).

To check the sign and normalization independently, identify a cross anti-Hermitian matrix by its upper entry \(k\), so \(L_jk=-D_jk\). For a cross Hermitian coordinate with upper entry \(z_j\), the physical inner product is \(2\operatorname{Re}(z_j^*z_j')\), and \(C_Y^*t^{ja}\) has upper entry \(T_a z_j\). Consequently the factor \(1/2\) in the real divergence cancels the factor two in that inner product, while \(L_j=-D_j\) supplies the minus sign:

\[
\mathcal V_{\rm move}
=-\operatorname{Re}\sum_{j,a}z_j^*T_a(\partial_{B_j^a}W)z
=-\frac{t^2+3}{w^3}|z_2|^2
-\frac{t^2+3}{w}\sum_{j=3}^9|z_j|^2
=-\left(1+\frac2{w^2}\right)z^*Az.
\tag{D7}
\]

No \(B_1\) derivative occurs because the first spatial component of \(C_Y\) vanishes identically. This confirms that (D7) is the complete physical block divergence for the chosen oscillator precision.

With only a fixed nonzero \(z_3\) present, both Gram caps at \(r=1\) amount to \(|z_3|^2\le L^2\), while (D7) tends to \(-t|z_3|^2\) as \(t\to+\infty\). The corresponding physical norm is the fixed number \(2|z_3|^2\). Thus neither a scalar cap bound nor a multiple of the Euclidean squared norm controls this moving term below independently of the transverse amplitude.

By contrast, the precision coefficient is between one and three. In the normalized raw Gaussian, the complex dimension is \(8pq=16\), so the exact conditional expectation is

\[
\mathbb E_\phi(z^*Az)=\frac{16}{2N}=\frac83,
\qquad
\mathbb E_\phi\mathcal V_{\rm move}
=-\frac83\left(1+\frac2{w^2}\right)\in[-8,-8/3].
\tag{D8}
\]

This verifies the stated bounded Gaussian expectation as well as the pointwise precision-metric bound. It does not establish a precision-metric theorem for general backgrounds or solve the live comparison.
