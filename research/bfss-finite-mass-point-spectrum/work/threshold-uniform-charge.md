# Uniform division through an internal threshold

## Result

An additional center power on the **undifferentiated charge source** removes the internal-threshold loss for a canonical product charge. In center dimension $d>6$, let

$$
D=-\frac i{\sqrt2}\Gamma\cdot\nabla_c+M,
\qquad M=M^*,\qquad \{M,\Gamma_j\}=0,
\qquad h=M^2\ge0.
\tag{1}
$$

The center Clifford matrices preserve $D(M)$; the product realization is the one in [Propagation in an actual child sector](recursive-channel-propagation.md). Write $r=|c|$ and $\langle r\rangle=(1+r^2)^{1/2}$. For every real $q$, an actual solution satisfies

$$
\boxed{
u\in D(D),\quad (D-q)u=f,\quad
\langle r\rangle^{5/2}f\in L^2
\quad\Longrightarrow\quad
\|\langle r\rangle^{1/2}u\|
\le C_d(1+|q|)\|\langle r\rangle^{5/2}f\|.
}
\tag{2}
$$

The constant is independent of the spectrum, multiplicity, and threshold structure of $h$. It includes an atom at $h=q^2$, singular or absolutely continuous spectrum there, and mixtures of these. No internal derivative $Mf$ or differentiated source $Df$ is assumed. The result therefore applies to an actual canonical BFSS product charge in its nine relative-center coordinates, provided its **complete** source has the indicated stronger weight.

The proof extends the scalar closed-threshold estimate in [Internal threshold division](threshold-division.md) to both sides of the threshold, and then keeps the first-order numerator before taking the internal direct integral. It does not improve the currently established source of the full physical forest from weight $3/2$ to weight $5/2$, or identify its compressed frame with a single product charge. Those remain separate tasks. Written 2026-10-12, sixteenth batch. The forum communication of a related regularized scalar estimate by the partner is recorded in the [source record](source.md); the argument below is given in full and does not use the partner's unpublished derivation.

## Scalar division family

For $\delta\in\mathbb R$ there is one linear regularized division map $S_\delta$ in the Fourier variable $\xi\in\mathbb R^d$ satisfying, for $0\le a\le1$,

$$
\begin{aligned}
\|S_\delta g\|_{\dot H^a_\xi}
&\le C_{d,a}\|g\|_{\dot H^{2+a}_\xi},\\
\|S_\delta(\Gamma\cdot\xi\,g/\sqrt2)\|_{\dot H^a_\xi}
&\le C_{d,a}\|g\|_{\dot H^{1+a}_\xi}.
\end{aligned}
\tag{3}
$$

Both constants are uniform for all real $\delta$ and all Hilbert multiplicity spaces. The second line uses the same scalar regularization on the indicated numerator. It is not a claim that multiplication by $\xi$ preserves the source space in the first line.

### Hardy estimate

The elementary weighted Hardy inequality is

$$
\||\xi|^{-\beta-1}g\|
\le \frac{2}{d-2\beta-2}
\||\xi|^{-\beta}\nabla_\xi g\|,
\qquad d>2\beta+2.
\tag{4}
$$

For compact smooth functions away from the origin this follows by integrating the divergence of $\xi|\xi|^{-2\beta-2}|g|^2$, and then by Cauchy--Schwarz. Cutoff and completion give its homogeneous Sobolev version. Applying (4) to derivatives, with $\beta=0,1,2$, proves

$$
\begin{aligned}
\|g/|\xi|^2\|+\|\nabla g/|\xi|\|
&\le C_d\|g\|_{\dot H^2},\\
\|g/|\xi|^3\|+\|\nabla g/|\xi|^2\|
+\|\nabla^2g/|\xi|\|
&\le C_d\|g\|_{\dot H^3}.
\end{aligned}
\tag{5}
$$

These estimates also control the corresponding lower-order inhomogeneous Sobolev norms on any fixed annulus bounded away from the origin. The requirement $d>6$ permits the last endpoint. All arguments use Hilbert norms and do not depend on multiplicity.

### Closed side

For $\delta\ge0$, take the ordinary multiplier

$$
S_\delta g(\xi)=\frac{g(\xi)}{|\xi|^2/2+\delta}.
\tag{6}
$$

Its multiplier and first derivative are bounded by $C|\xi|^{-2}$ and $C|\xi|^{-3}$, respectively, uniformly in $\delta$. Equation (5) gives

$$
S_\delta:\dot H^2\longrightarrow L^2,
\qquad S_\delta:\dot H^3\longrightarrow\dot H^1.
\tag{7}
$$

The linear-numerator multiplier is bounded by $C|\xi|^{-1}$, with derivative bounded by $C|\xi|^{-2}$. The first two Hardy levels give its endpoint maps $\dot H^1\to L^2$ and $\dot H^2\to\dot H^1$.

### Open side

For $\delta<0$, put $k=\sqrt{-2\delta}$ and $\xi=k\zeta$. First construct a regularization for $(|\zeta|^2-1)^{-1}$. Choose a fixed radial cutoff $\chi$, supported where $||\zeta|-1|<1/4$, and equal to one in a smaller annulus. Away from this annulus use the multiplier

$$
\frac{1-\chi}{|\zeta|^2-1}.
\tag{8}
$$

Its value and first derivative satisfy the same inverse-square and inverse-cube bounds as above. In the annulus write $t=|\zeta|-1$, $\omega=\zeta/|\zeta|$, and choose a fixed cutoff $\kappa$ equal to one on the radial segments from $0$ to the support of $\chi$. Define the regularized annular part by

$$
Ng(t,\omega)=\frac{\chi(t)}{2+t}
\int_0^1\partial_t(\kappa g)(\theta t,\omega)\,d\theta.
\tag{9}
$$

The annular Jacobian is uniformly equivalent to $dt\,d\omega$. The dilation inequality

$$
\|v(\theta t,\omega)\|_{L^2(dt\,d\omega)}
\le\theta^{-1/2}\|v\|_{L^2(dt\,d\omega)}
\tag{10}
$$

and $\int_0^1\theta^{-1/2}d\theta<\infty$ give an $H^1\to L^2$ bound in (9). Differentiating tangentially or normally gives an $H^2\to H^1$ bound; a normal derivative introduces the additional harmless factor $\theta$. On the fixed annulus, (5) bounds the first localized norm by the global $\dot H^2$ norm and the second by the global $\dot H^3$ norm. Adding (8) proves (7) for this regularization at unit sphere radius.

For the linear numerator, apply exactly (9) to $\Gamma\cdot\zeta\,g$. Its localized $H^1$ and $H^2$ norms are bounded by the localized norms of $g$ at the same orders. The ordinary and twice-iterated Hardy inequalities bound these by global $\dot H^1$ and $\dot H^2$, respectively. The off-annulus linear-numerator multiplier has the inverse-first-power bounds already used on the closed side.

Returning to $\xi$, the scalar regularization has a factor $2/k^2$. Under $\xi=k\zeta$ the norm obeys

$$
\|g(k\,\cdot)\|_{\dot H^b}
=k^{b-d/2}\|g\|_{\dot H^b}.
\tag{11}
$$

Thus the two-derivative difference cancels the scalar factor $k^{-2}$. The linear numerator contributes one factor $k$, and its one-derivative difference cancels the remaining $k^{-1}$. All four endpoint estimates are uniform as $k\downarrow0$ and as $k\to\infty$. Interpolation of the same operators between their endpoints proves (3). No trace-constrained source space is interpolated.

### Identification with a solution

Suppose $v\in L^2$ solves

$$
(|\xi|^2/2+\delta)v=g
\tag{12}
$$

and $g$ has the Sobolev regularity in (3). For $\delta<0$, its localized numerator has an $H^1$ normal trace. Since $g/t$ is $L^2$, this trace vanishes. The fundamental theorem of calculus identifies (9) with the actual quotient $g/[t(2+t)]$. Off the sphere the identification is immediate. For $\delta\ge0$ the zero set is empty or a single point, so the same conclusion follows almost everywhere. Consequently $S_\delta g=v$ whenever the given solution is in $L^2$.

For a sum of a linear and a constant numerator, the **sum** has zero trace. The pieces separately need not. Linearity of (9) is why the two estimates in (3) may nevertheless be combined without imposing a separate shell cancellation on each piece.

## Product charge

Decompose the internal space by the spectral theorem for $h=M^2$. On a fiber $h=\lambda$ the charge $M_\lambda$ is bounded, $\|M_\lambda\|=\sqrt\lambda$, and the inverse formula is

$$
\widehat u_\lambda
=S_{\lambda-q^2}
\left[
\left(\frac{\Gamma\cdot\xi}{\sqrt2}+M_\lambda+q\right)
\widehat f_\lambda
\right].
\tag{13}
$$

For an actual $L^2$ solution this formula follows by multiplying its first-order Fourier equation by the opposite Clifford factor, and then using the preceding solution identification. Initially it may be read on bounded internal spectral intervals; no global $Mf$ is required.

On $0\le\lambda\le2(1+q^2)$, (3) yields

$$
\|r^a u_\lambda\|
\le C_{d,a}\left(
\|r^{1+a}f_\lambda\|
+(1+|q|)\|r^{2+a}f_\lambda\|
\right),\qquad 0\le a\le1.
\tag{14}
$$

Here Fourier homogeneous Sobolev norms are exactly physical homogeneous position-weight norms. On the complementary sector,

$$
\lambda>2(1+q^2)
\quad\Longrightarrow\quad
\frac{\lambda-q^2}{\lambda+q^2}>\frac13.
\tag{15}
$$

The separated-sector division theorem in [Propagation in an actual child sector](recursive-channel-propagation.md#division-away-from-a-child-threshold) therefore gives

$$
\|r^a u_\lambda\|\le C_{d,a}\|r^{1+a}f_\lambda\|.
\tag{16}
$$

That theorem includes $q=0$ on this positive internal sector by its displayed Fourier proof; the normalized mass numerator is then uniformly bounded. The closed-side scalar regularization used in (13) is the ordinary quotient, so the two constructions agree on this sector.

Direct integration proves (14) with the full norms on the right and a fixed larger constant. The family is measurable: the only parameters are $\lambda-q^2$ in the explicit formulas and the bounded fiber operator $M_\lambda$. Position weights commute with this direct integral. Combining the cases $a=0$ and $a=1/2$ gives (2).

More precisely, a single linear operator $\mathcal B_q$ defined by (13) on the low sector and by the same closed quotient on the high sector satisfies

$$
\begin{aligned}
\mathcal B_q:Y_0&\longrightarrow X_0,&
Y_0&=L^2(\langle r\rangle^4dc;\mathcal K),&X_0&=L^2,\\
\mathcal B_q:Y_1&\longrightarrow X_1,&
Y_1&=L^2(\langle r\rangle^5dc;\mathcal K),&X_1&=L^2(\langle r\rangle dc;\mathcal K),
\end{aligned}
\tag{17}
$$

with both norms at most $C_d(1+|q|)$. It agrees with every actual $L^2$ solution whose source belongs to $Y_0$. Right Hermitian involutions in a multiplet equation are handled by diagonalizing the right action and applying the theorem at $q$ and $-q$.

## Exact frame consequence

Let $V$ be an exact scalar Parseval frame over the **same** product charge (1), and let

$$
L=\operatorname{diag}(D)V-VD,
\qquad \mathcal C=LV^*+VL^*,
\qquad \mathcal D=\operatorname{diag}(D)-\mathcal C.
\tag{18}
$$

Under the domain and bounded-commutator hypotheses in the earlier [exact product-frame theorem](recursive-channel-propagation.md#ground-row-in-an-exact-product-frame), $V^*\mathcal D=DV^*$ and $VV^*$ reduces $\mathcal D$. Suppose

$$
(\mathcal D-q)\eta=e,
\qquad \langle r\rangle^{5/2}e\in L^2,
\qquad z=(I-VV^*)\eta\in X_1.
\tag{19}
$$

Then $u=V^*\eta$ solves $(D-q)u=V^*e$, and scalar synthesis is contractive in every center weight. Consequently

$$
\boxed{
\|\langle r\rangle^{1/2}\eta\|
\le C_d(1+|q|)\|\langle r\rangle^{5/2}e\|
+\|\langle r\rangle^{1/2}z\|.
}
\tag{20}
$$

This includes the whole interacting-child spectrum and needs no child projection or resonance exception. It does require the exact same-product geometry and the stronger complete source; neither follows just from scalar partition admissibility.

## Perturbation consequence

The two-space realization (17) permits a noncircular absorption argument. Suppose $W:X_j\to Y_j$ is bounded for $j=0,1$, and

$$
\max_{j=0,1}\|W\|_{X_j\to Y_j}
<\frac1{C_d(1+|q|)}.
\tag{21}
$$

For an actual $u\in X_0$ solving $(D-q)u=f-Wu$ with $f\in Y_1$, solution identification first gives
$u=\mathcal B_qf-\mathcal B_qWu$ in $X_0$.
The Neumann series converges in both $X_0$ and $X_1$. Its $X_0$ uniqueness identifies the two limits with the original solution, so $u\in X_1$ without an assumed moment. An exterior multiplication perturbation $W=o(\langle r\rangle^{-2})$ meets (21) after increasing the exterior radius, uniformly for bounded $q$. A cutoff commutator on a fixed annulus is absorbed into $f$.

Through arbitrary internal thresholds, this criterion requires inverse-square smallness. The previously available critical inverse-first-power connection bound does not satisfy it. Thus this consequence supplies a precise target for a physical comparison, rather than an absorption of the presently uncontrolled geometric row.

## Critical source power

The source exponent in (2) is sharp for a uniform statement of this form. Fix $q>0$, take $M=q\beta$ with $\beta^2=1$ and $\{\beta,\Gamma_j\}=0$, and let $\beta v_+=v_+$. For a normalized smooth annular profile $\phi_R(c)=R^{-d/2}\phi(c/R)$, put

$$
u_R=\frac{D+q}{2q}(\phi_Rv_+),
\qquad
(D-q)u_R=-\frac1{4q}\Delta\phi_R\,v_+.
\tag{22}
$$

Then $u_R=\phi_Rv_++O_{L^2}(R^{-1})$, with the correction in the opposite $\beta$ sector. Hence $\|r^{1/2}u_R\|\asymp R^{1/2}$, whereas the $r^p$ source norm is $O(R^{p-2})$. A scale-independent source-only bound requires $p\ge5/2$. This is the same abstract threshold mechanism already exhibited by the paired-charge examples; it is not an actual BFSS eigenstate or a counterexample to a correlated physical source estimate.

The remaining physical question is now particularly concrete: can the actual eigenstate equation supply this additional source power, including fast-complement, coordinate-overlap, and retained-core terms? If it can, (2) removes the spectral division obstruction even at resonant child energies. The result itself gives no existence or exclusion statement for positive BFSS point spectrum, and no rank-uniform estimate for Physics Atlas #70.
