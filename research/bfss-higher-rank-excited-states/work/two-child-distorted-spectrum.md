# Two-child distorted spectrum

Date: 2026-10-14. Batch: 041. Status: exact spectrum and form inverse of the complete two-child channel model, including physical equal-block exchange. This is a channel theorem, not a global SU(4) Fredholm theorem. The new BFSS deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

Batch047 update, 2026-10-16: the already established [SU(2) eigenfunction theorem](su2-positive-eigenfunction-decay.md) proves that the full positive point spectrum is finite below every finite ceiling, including near zero. Consequently $\mathcal P_2+\mathcal P_2$ and $(\{0\}\cup\mathcal P_2)+(\{0\}\cup\mathcal P_2)$ are finite below every ceiling. The hypothetical zero-accumulation warning in the original limited-input derivation below does not occur for the actual BFSS child. The [fixed-rank positive-threshold theorem](fixed-rank-positive-threshold.md) incorporates this stronger input together with the corresponding SU(3) finiteness result; the original channel derivation is retained.

## Result

Put $A=H_2(i\theta)$, $a=e^{-2i\theta}$, and take the small fixed nonzero angle allowed by the [actual child theorem](su2-distorted-essential-spectrum.md). Let $\mathcal H_2$ be the full physical child Hilbert space and $\mathcal Q_2=D(H_2^{1/2})$ its actual cancelling form domain. Define the labeled two-child and free-center channel forms by

\[
B=A\otimes I+I\otimes A,
\qquad
\mathcal A=B\otimes I+aK_c,
\qquad K_c=-\tfrac12\Delta_c,\quad c\in\mathbb R^9.
\tag{1}
\]

The finite relative-center Clifford module is present throughout and can be tensored into every space. Neither child is cut off in position, energy, angular momentum or fermionic decoration. Then

\[
\boxed{
\sigma(B)=\sigma(A)+\sigma(A),
\qquad
\sigma(\mathcal A)=\sigma_{\mathrm{ess,F}}(\mathcal A)
=\Sigma_{22,\theta}:=\sigma(A)+\sigma(A)+a[0,\infty).
}
\tag{2}
\]

Both sums are already closed. The same spectrum and Fredholm essential spectrum hold after the physical equal-block exchange identification, with its graded child permutation, center reversal and relative Clifford action. Off the displayed channel set there is a locally uniform inverse from the full channel form dual to its form domain.

Writing $\mathcal P_2=\sigma_{\rm p}(H_2)\cap(0,\infty)$ and $\Lambda_2=\{0\}\cup\mathcal P_2$, the positive-real channel set is exactly

\[
\boxed{
\Sigma_{22,\theta}\cap(0,\infty)
=(\Lambda_2+\Lambda_2)\cap(0,\infty).
}
\tag{3}
\]

The zero in $\Lambda_2$ denotes the child's spectral threshold. No normalizable child zero mode is assumed. If positive child eigenvalues accumulate at zero, their two-child sums can accumulate at positive child energies; local finiteness of $\mathcal P_2$ away from zero does not by itself exclude this effect.

## Closed product form

Choose $C_0$ large enough and write $S_2=H_2+C_0\ge1$. The child common-form estimate gives

\[
\operatorname{Re}q_{2,i\theta}[u]
\ge c\|u\|_{\mathcal Q_2}^2-C\|u\|^2,
\qquad
|q_{2,i\theta}[u,v]|
\le C\|u\|_{\mathcal Q_2}\|v\|_{\mathcal Q_2}.
\tag{4}
\]

The product form domain is the intersection

\[
\mathcal V_{12}
=D((S_2\otimes I)^{1/2})\cap D((I\otimes S_2)^{1/2}),
\tag{5}
\]

with the sum of the two squared form norms. On algebraic form tensors the two forms act on their own factors and extend continuously to (5). Their sum, after a bounded scalar shift, is coercive and closed sectorial. Its associated operator is the $B$ in (1).

The relevant external theorem is Reed–Simon, [*Tensor products of closed operators on Banach spaces*, Theorem 5, pp. 120–121](https://math.caltech.edu/SimonPapers/30.pdf). For generators of holomorphic semigroups on a uniform tensor cross norm, it identifies the closure of the algebraic tensor sum with the tensor-semigroup generator and gives its spectrum as the sum of the two spectra. A scalar shift makes the present semigroups bounded in a sector; subtracting that shift restores the asserted formula. The Hilbert tensor norm is a uniform cross norm. This imported theorem is used for nonnormal operators; a spectral-theorem diagonalization of either distorted child is not used.

Here the operator in that theorem equals the operator associated with (5). Indeed, let $T(t)=e^{-tA}$. For a finite sum of vectors from $D(A)\otimes D(A)$, $T(t)\otimes T(t)$ solves the weak evolution equation for the product form. Each factor stays in its operator domain, so differentiating and pairing with form tensors gives the equation directly. Density extends the pairing to (5). Coercivity gives uniqueness of this weak evolution by the usual energy identity after an exponential scalar shift. The form semigroup and the tensor semigroup therefore agree on a dense initial space and hence on the whole product Hilbert space. Their generators coincide. This establishes the required realization; it does not assume an identity between an operator domain and an intersection of square-root domains for a nonself-adjoint operator.

The theorem now yields the first equality in (2). The remaining channel assertions are proved below on the actual product form space.

## Closed spectral sum

The [physical-sheet exclusion](su3-binary-model-spectrum.md#physical-sheet-pole-exclusion) places the complete child spectrum in the closed wedge between the positive real axis and $a[0,\infty)$. In particular

\[
\operatorname{Re}\mu\ge0,
\qquad |\operatorname{Im}\mu|\le C_\theta\operatorname{Re}\mu
\quad(\mu\in\sigma(A)).
\tag{6}
\]

If $\mu_n+\nu_n$ converges, the real parts of both summands are bounded. Equation (6) bounds their imaginary parts as well. A subsequence converges in each closed child spectrum, proving closedness of $\sigma(A)+\sigma(A)$. The same argument treats a convergent sequence $\mu_n+\nu_n+a\lambda_n$, since $\operatorname{Re}a>0$ bounds $\lambda_n\ge0$. This proves closedness of $\Sigma_{22,\theta}$ without taking an unspecified additional closure.

Every child spectral point has approximate eigenvectors with bounded operator graph norm. Off the rotated ray it is a finite isolated pole and has an eigenvector; on the ray the actual child construction supplies singular sequences. Products of these vectors give approximate eigenvectors for every sum point of $B$. This observation will also supply the essential lower inclusion after adding the freely translating center.

## Full energy inverse

The complete labeled channel form domain is

\[
\mathcal V_{22}
=L^2_c(\mathcal V_{12})\cap
H^1_c(\mathcal H_2\otimes\mathcal H_2),
\tag{7}
\]

including the finite relative Clifford factor. Fourier transformation in $c$ gives $B+a\lambda$, $\lambda=|\xi|^2/2$. For a fixed bounded spectral parameter $z$,

\[
\operatorname{Re}(q_B[u]+(a\lambda-z)\|u\|^2)
\ge c\|u\|_{\mathcal V_{12}}^2
+(\operatorname{Re}a\,\lambda-C-\operatorname{Re}z)\|u\|^2.
\tag{8}
\]

For large $\lambda$ this is uniformly coercive in the norm

\[
\|u\|_{\mathcal V_{12,\lambda}}^2
=\|u\|_{\mathcal V_{12}}^2+\lambda\|u\|^2.
\tag{9}
\]

It gives a uniform form-dual inverse and an $L^2$ inverse bounded by $C/(1+\lambda)$. If $z\notin\Sigma_{22,\theta}$, every remaining Fourier fiber is invertible by the first equality in (2). Its Hilbert resolvent is uniformly bounded on the compact remaining parameter interval by norm continuity.

For clarity, the Hilbert inverse gives the necessary form inverse without a nonself-adjoint square-root assertion. Let $\mathbb B(w):\mathcal V_{12}\to\mathcal V_{12}^*$ be the form map $q_B-w$, choose $c_0$ so that $\mathbb B(-c_0)$ is coercive, and set

\[
u_0=\mathbb B(-c_0)^{-1}F,
\qquad
u=u_0+(w+c_0)(B-w)^{-1}u_0.
\tag{10}
\]

The energy estimate (4) for the sum makes the Hilbert resolvent bounded into $\mathcal V_{12}$. Thus (10) is a bounded form solution of $\mathbb B(w)u=F$. Uniqueness and the affine dependence on $w$ give norm continuity of the inverse. On a compact Fourier interval, (9) is uniformly equivalent to the unweighted product form norm. Combining these bounds with (8) and integrating the fibers proves

\[
\boxed{
\| (\mathcal A-z)^{-1}\|_{\mathcal V_{22}^*\to\mathcal V_{22}}
\le C_{\theta,z},
\qquad z\notin\Sigma_{22,\theta}.
}
\tag{11}
\]

The constant is locally uniform off the closed channel set. No inverse-distance estimate for a nonnormal child or tensor sum is claimed. Equation (11), rather than spectral-set information alone, is the input needed for a small actual Schur perturbation.

## Essential spectrum and exchange

Fix $z=\mu+\nu+a\lambda$ in $\Sigma_{22,\theta}$. Take normalized child approximate eigenvectors $u_n,v_n$ for $\mu,\nu$, and normalized smooth center packets $f_n$ with free residual at $\lambda$ tending to zero. Translate the center packets to $R_ne$, with widths $L_n\to\infty$ and $L_n/R_n\to0$. Then

\[
\Psi_n=u_n\otimes v_n\otimes f_n\otimes\zeta
\]

has unit norm, is weakly null by its escaping center support, and satisfies

\[
\|(\mathcal A-z)\Psi_n\|\to0.
\tag{12}
\]

Algebraic operator tensors belong to the realization already identified above. These are operator-domain singular sequences; no assumption about fast vacuum reconstruction is used in the model theorem. Equation (12) rules out Fredholmness, proving the second equality in (2) for the labeled space.

Let $\mathscr W$ denote the actual equal-block exchange on the retained channel. It is a unitary involution commuting with the form and the associated operator: it permutes the two child factors with their fermionic grading, reverses $c$, and acts on the relative Clifford factor. The exact finite action and its vacuum character belong to the physical channel construction; the argument needs only these involution and commutation properties. Any convention representing physical sections by one of the two eigenspaces is treated in the same way.

The resolvent in (11) commutes with $\mathscr W$ and restricts to each eigenspace. Conversely, $\Psi_n$ and $\mathscr W\Psi_n$ have disjoint center supports for large $n$. Therefore

\[
\Psi_n^{\pm}=2^{-1/2}(I\pm\mathscr W)\Psi_n
\tag{13}
\]

has exactly unit norm, is weakly null, and retains the vanishing residual in (12). This includes $\lambda=0$: wide packets with no carrier momentum suffice. It proves equality of the spectral and essential sets after the physical exchange identification. Projecting onto a specified ordinary Spin(9) type is an additional restriction, and (13) does not claim the same channel set in every such type.

## Positive threshold geometry

For $\theta>0$, the imaginary parts of $\mu$, $\nu$ and $a\lambda$ are all nonpositive. A positive real sum requires each imaginary part to vanish and $\lambda=0$. The real child spectrum is $\Lambda_2$, by the [real-pole correspondence](su2-real-distorted-pole.md) and the zero essential threshold. The opposite angle has the same conclusion with reversed signs. This proves (3).

The two-child sum is countable on the positive real axis, but the available child theorem only asserts local finiteness away from zero. If $e_j\in\mathcal P_2$ tends to zero, then for each $E\in\mathcal P_2$ the distinct channel thresholds $E+e_j$ tend to $E$. Such accumulation is compatible with (2)–(3).

There is nevertheless an exact restriction on positive accumulation points. Suppose distinct sums $x_n+y_n\in\Lambda_2+\Lambda_2$ converge to $E>0$. Their nonnegative summands are bounded. If both stay bounded away from zero, local finiteness of $\mathcal P_2$ leaves only finitely many pairs, a contradiction. Along a subsequence one summand therefore tends to zero and the other tends to $E$. Closedness and local finiteness of the child real set imply $E\in\mathcal P_2$. Hence

\[
\bigl((\Lambda_2+\Lambda_2)'\bigr)\cap(0,\infty)
\subset\mathcal P_2,
\tag{14}
\]

where the prime denotes accumulation points. In particular the two-child thresholds are locally finite on every compact subset of $(0,\infty)\setminus\mathcal P_2$. This statement preserves the possible accumulation at inherited child thresholds rather than declaring all higher-rank thresholds locally finite.

## Application boundary

This note resolves the nonnormal tensor-spectrum and full form-inverse issue for the SU(4) $2+2$ channel. To identify an actual global SU(4) essential spectrum, one still needs the compatible global full-supersymmetric deformation, actual channel Schur comparisons and overlap parametrices for all partitions, including $3+1$, $2+1+1$ and complete breakup. The channel spectral theorem does not supply them.

In particular the normalizable factors of a child eigenvector product are accompanied by free center motion. Their energy sums belong to the essential channel set, and they do not furnish SU(4) eigenstates. Every nonreal child pole also remains in (2), with its full translated ray after addition of the free center. The original all-rank positive-point assertion is unchanged by this model calculation alone.
