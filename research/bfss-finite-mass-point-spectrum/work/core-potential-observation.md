# Exponential potential observation in the natural core

The thirty-seventh-batch [lower potential observation](core-constraint-propagation.md#threshold-corollary) complements the upper bound below. For every fixed $\theta<81/8$, the actual core low spectrum has exponentially small norm where $r^2\mathcal V/d^2\le\theta$. Together the observations give a two-sided compressed-potential retained band, with the full Dirichlet low spectrum preserved to every polynomial order.

## Result

The entire actual low spectral subspace is exponentially suppressed where the positive quartic potential exceeds the pointwise Yukawa bound by a fixed factor, inside a fixed natural-radius annulus. The same scalar IMS proof applies to the actual Dirichlet low subspace.

Put

$$
d=N^2-1,\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
\kappa_N=4\sqrt{2Nd},\qquad
\Pi_{N,b}=\mathbf1_{[0,b/(2N)]}(H_N).
\tag{1}
$$

For fixed $0<\rho_0<\rho_1$, $b>0$ and $\tau>1$,

$$
\boxed{
\left\|\mathbf1_{\{\rho_0\mathfrak s_N\le r\le\rho_1\mathfrak s_N\}}
\mathbf1_{\{V(X)\ge\tau\kappa_Nr\}}
\Pi_{N,b}\right\|
\le C e^{-c\sqrt{Nd}}.
}
\tag{2}
$$

All constants depend only on the fixed parameters. Every physical rotation type, both parities and the continuous spectral subspace are retained.

Writing $V(X)=r^4v(\omega)$, for every fixed $\rho,b>0$ there is a constant $C_{b,\rho}$ such that

$$
\boxed{
\left\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
\mathbf1_{\{v(\omega)>C_{b,\rho}N/d\}}\Pi_{N,b}\right\|
\le C e^{-c\sqrt{Nd}}.
}
\tag{3}
$$

The observed core therefore has angular quartic potential $O(N^{-1})$ up to exponential error. This is separate from the [ordinary angular-band observation](core-angular-band.md): multiplication by $v(\omega)$ does not commute with harmonic projections. Neither estimate proves radial mass capture or a retained low-level count.

These are thirty-first-batch derivations pending independent review. The input is the original physical form with $V\ge0$, the established sharp bound $F(X)\ge-\kappa_Nr$, and the canonical commutator-square expression for $V$. No new external spectral theorem is used.

## Rank-independent gradient

For the canonical normalization,

$$
V(X)=\frac12\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2,
\qquad r^2=\sum_I\|X_I\|_{\rm HS}^2.
\tag{4}
$$

For a variation $Y$, define $(\mathcal T_XY)_{IJ}=[Y_I,X_J]+[X_I,Y_J]$. The Hermitian matrix bound $\|[A,B]\|_{\rm HS}\le\sqrt2\|A\|_{\rm HS}\|B\|_{\rm HS}$ follows by diagonalizing $A$ and bounding each squared eigenvalue difference by twice the squared eigenvalue norm. It gives

$$
\begin{aligned}
\|\mathcal T_XY\|^2
&\le2\sum_{I<J}
\bigl(\|[Y_I,X_J]\|^2+\|[X_I,Y_J]\|^2\bigr)\\
&\le4\sum_{I\ne J}\|Y_I\|^2\|X_J\|^2
\le4r^2|Y|^2.
\end{aligned}
\tag{5}
$$

Differentiating (4), whose commutator vector has norm $\sqrt{2V}$, proves

$$
\boxed{|\nabla V|^2\le8r^2V.}
\tag{6}
$$

There is no color-dimension factor. Away from $r=0$, put $z=V/(\kappa_Nr)$. Then

$$
|\nabla z|
\le\frac{2\sqrt2\,\sqrt V}{\kappa_N}+\frac zr.
\tag{7}
$$

When $z$ lies in a fixed compact positive interval and $r$ is in a fixed natural-radius annulus, this gives

$$
|\nabla z|\le C\left(
\sqrt{\frac{\mathfrak s_N}{\kappa_N}}+\mathfrak s_N^{-1}
\right).
\tag{8}
$$

Only the transition region of the potential cutoff will use this bound.

## Local form barrier

Choose fixed $1<\tau_0<\tau_1=\tau$ and enlarge the target annulus to

$$
\frac{\rho_0}{2}\mathfrak s_N<r<2\rho_1\mathfrak s_N.
\tag{9}
$$

For every physical form vector supported there with $z\ge\tau_0$, positivity of kinetic energy and the pointwise Yukawa bound imply

$$
q_H[u]\ge\langle u,(V-\kappa_Nr)u\rangle
\ge(\tau_0-1)\kappa_N\frac{\rho_0}{2}\mathfrak s_N\|u\|^2
=:\nu_N^2\|u\|^2.
\tag{10}
$$

Here $\nu_N^2\asymp\kappa_N\mathfrak s_N\asymp N^{7/3}$.

## Spectral IMS absorption

For an integer $J\ge1$, take nested radial contractions $\chi_j$ in the enlarged annulus. Require $\chi_{j-1}=1$ on the support of $\chi_j$ and its derivative, $|\nabla\chi_j|\le CJ/\mathfrak s_N$, and $\chi_J=1$ throughout the target annulus. Such cutoffs use inner and outer collars with fixed total widths proportional to $\mathfrak s_N$.

Let $g$ be smooth and nondecreasing, zero below zero and one above one. Define

$$
w=\frac{\tau_1-\tau_0}{J},\qquad
t_j=\tau_0+(j-1)w,\qquad
G_j=g((z-t_j)/w),\qquad
X_j=\chi_jG_j,\qquad X_0=I.
\tag{11}
$$

For $j\ge2$, $G_{j-1}=1$ on the support of $G_j$ and its derivative because $t_j=t_{j-1}+w$. Hence (7)--(8) and radial nesting give the pointwise estimate

$$
|\nabla X_j|
\le CJ\left(\mathfrak s_N^{-1}
+\sqrt{\frac{\mathfrak s_N}{\kappa_N}}\right)X_{j-1}.
\tag{12}
$$

The first step uses $X_0=1$. Each $X_j$ is a bounded smooth gauge-invariant scalar multiplier supported away from the origin. It preserves the physical form domain. In the global proof it has compact radial support.

Set $E=b/(2N)$ and $m_j=\|X_j\Pi_{N,b}\|$. For a unit vector $u$ in that spectral range, the actual scalar IMS identity is

$$
q_H[X_ju]
=\operatorname{Re}\langle X_j^2u,H_Nu\rangle
+\frac12\|\,|\nabla X_j|u\|^2.
\tag{13}
$$

Its spectral term satisfies

$$
\begin{aligned}
|\langle X_j^2u,H_Nu\rangle|
&=|\langle u,\Pi_{N,b}X_j^2\Pi_{N,b}
H_N\Pi_{N,b}u\rangle|\\
&\le E\|\Pi_{N,b}X_j^2\Pi_{N,b}\|
=E m_j^2.
\end{aligned}
\tag{14}
$$

The two bounded operators need not commute: the norm of their product is bounded by the product of their norms. This does not assert a pointwise local energy inequality for a spectral packet.

Take the supremum in (13), apply the actual form gap (10), and absorb (14). Equations (10) and (12) give

$$
(\nu_N^2-E)m_j^2
\le CJ^2\left(\mathfrak s_N^{-2}
+\frac{\mathfrak s_N}{\kappa_N}\right)m_{j-1}^2.
\tag{15}
$$

At large rank its square-root ratio is bounded by

$$
CJ\left(\frac1{\sqrt{\kappa_N\mathfrak s_N^3}}
+\frac1{\kappa_N}\right)
\le CJ\left(\frac1d+\frac1{\sqrt{Nd}}\right),
\tag{16}
$$

since $\kappa_N\mathfrak s_N^3=4\sqrt2\,d^2$. Taking $J=\lfloor c\sqrt{Nd}\rfloor$ with a sufficiently small fixed coefficient makes this ratio at most one half. Therefore

$$
m_J\le2^{-J}\le Ce^{-c\sqrt{Nd}}.
\tag{17}
$$

The final cutoff equals one on the target annulus wherever $z\ge\tau_1$. This proves (2), with no eigenvector premise.

## Dirichlet realization

Let $H_R$ be the actual physical Dirichlet Hamiltonian on $B_R$, $R=\rho_1\mathfrak s_N$. The same proof yields

$$
\boxed{
\left\|\mathbf1_{\{\rho_0\mathfrak s_N\le r<R\}}
\mathbf1_{\{V\ge\tau\kappa_Nr\}}
\mathbf1_{[0,b/(2N)]}(H_R)\right\|
\le Ce^{-c\sqrt{Nd}}.
}
\tag{18}
$$

Only the inner radial collar is needed. Choose $\chi_j$ vanishing below $\rho_0\mathfrak s_N/2$ and equal to one above the successive inner collars, with no outer cutoff. Multiplication preserves the Dirichlet zero trace, so (13) holds for the actual Dirichlet form. Equation (14) uses that realization's own spectral projection. The barrier (10) uses only the lower radial support. No selected-charge invariance or identification with a global spectral subspace enters the argument.

## Angular potential consequence

For the global statement choose

$$
0<\rho_*<\min\{\rho,c_*\},\qquad
c_*=\left(\frac{81}{32\sqrt2}\right)^{1/3}.
\tag{19}
$$

The [whole-window radial barrier](low-window-radial-bound.md#spectral-small-ball-comparison) gives $\|\mathbf1_{\{r\le\rho_*\mathfrak s_N\}}\Pi_{N,b}\|\le Ce^{-cN^2}$. On the remaining annulus, the condition

$$
v(\omega)\ge
\frac{4\sqrt2\,\tau}{\rho_*^3}\frac Nd
\tag{20}
$$

implies

$$
\frac{V(X)}{\kappa_Nr}
=\frac{r^3v(\omega)}{\kappa_N}\ge\tau,
\qquad
\frac{\kappa_N}{\mathfrak s_N^3}=4\sqrt2\,\frac Nd.
\tag{21}
$$

Combining (2) with the inner radial observation proves (3).

For the Dirichlet realization, its own inner radial observation follows from scalar IMS. Choose fixed $0<\rho_*<\rho^*<\min\{c_*,\rho_1\}$ and nest radial cutoffs supported in $r<\rho^*\mathfrak s_N$, ending with a cutoff equal to one on $r\le\rho_*\mathfrak s_N$. On their support, radial Hardy and the Yukawa bound give

$$
q_{H_R}[v]\ge
\left[
\frac{(D-2)^2}{8(\rho^*\mathfrak s_N)^2}
-\kappa_N\rho^*\mathfrak s_N
\right]\|v\|^2
\ge c\frac{d^2}{\mathfrak s_N^2}\|v\|^2
\tag{22}
$$

at large rank. Their gradient costs $CJ/\mathfrak s_N$. The same spectral IMS recurrence has ratio $CJ/d$, so $J=cd$ proves $Ce^{-cd}$ suppression of the entire Dirichlet low range in the inner ball. Combining this with (18) proves the Dirichlet version of (3) on the whole ball.

The angular-potential and ordinary angular-degree observations both apply to the original low subspace. Their projectors are not interchangeable, and no joint commuting spectral decomposition is asserted.

The thirty-second-batch [common angular-space theorem](core-joint-radial-transport.md) supplies a different construction: a bounded polynomial filter and an angular buffer capture the actual Dirichlet low space in the low spectrum of a finite angular compression of $v$. Its exact form restriction preserves all low eigenvalues and multiplicities with exponential mass-scaled error, while retaining the outgoing columns of all sixteen charges. This does not make the original degree and potential multiplication projectors commute.

## Scope

The estimate excludes substantial observed low-energy norm in a compact region where the quartic potential dominates the maximal adverse Yukawa contribution. It does not compare $V$ with the state's signed Yukawa expectation, identify a particular matrix geometry, or prove that the remaining allowed region carries an exact bound state. The retained core count, radial capture and original point-spectrum question remain unresolved.
