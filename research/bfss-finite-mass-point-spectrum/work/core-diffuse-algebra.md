# Horizontal uncertainty on the diffuse core

## Result

The actual scalar curl has a dimension-uniform inverse-potential constraint. It supplies weighted control absent from a product of potential and derivative moments, requires no simultaneous diagonalization or invariant block, and applies to Hilbert-space-valued functions before imposing physical Gauss invariance.

Use the Cartesian normalization of [scalar active kinetic control](core-curl-coercivity.md):

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
r^2=\sum_{i=1}^9\|y_i\|_{\rm HS}^2,
\qquad
v=\frac12\sum_{i<k}\|[y_i,y_k]_{\mathfrak g}\|_{\rm HS}^2,
\qquad U=s^2v.
\tag{1}
$$

Here $U(y)=r^4V(y/r)$ is the Cartesian scaled potential; it is not the angular function denoted by $V$ in the earlier notes. Put

$$
\begin{aligned}
X_{a,ki}&=[y_k,\partial_i]_{\mathfrak g}^a,\\
\mathscr C_{a,ki}&=X_{a,ki}-X_{a,ik}\quad(k<i),\\
\mathcal K[z]&=h^2\sum_{a,k,i}\|X_{a,ki}z\|^2,
\qquad
\mathcal H[z]=h^2\sum_{a,k<i}\|\mathscr C_{a,ki}z\|^2.
\end{aligned}
\tag{2}
$$

For every compactly supported $H^1$ vector $z$, with values in any fixed finite-dimensional Hermitian space, one has

$$
\boxed{
s^2\mathcal H[z]
\ge32\left(1-\frac1{2N}\right)^2
\int\frac{r^4}{U}\,|z|^2
+\frac{32N-16}{Nd}\|z\|^2.
}
\tag{3}
$$

The integral is interpreted by monotone regularization. In particular it is finite whenever the left side is finite. The common zero set of the commutators has Lebesgue measure zero, so its assigned pointwise value does not change the integral.

There is also a sharper bound retaining the actual one-particle frequency

$$
A(y)=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i,
\qquad \mu(y)=\|A(y)\|.
\tag{4}
$$

On the support condition $s\mu\le M$, define $b_M(r)=(r^2-hM^2/4)_+$. Then

$$
\boxed{
s^2\mathcal H[z]
\ge32\int\frac{b_M(r)^2}{U}\,|z|^2.
}
\tag{5}
$$

Thus a compact annular observation with fixed $M$, nonzero norm and bounded scaled potential has curl energy of order at least $s^{-2}$. This cost is present in addition to the fact that physical Gauss fixes the gauge divergence; it cannot be attributed entirely to that divergence. It is not asserted to be an additional orthogonal summand of ordinary kinetic energy.

The [frequency-dependent scalarization](core-balanced-kinetic.md) provides an upper bound of the same order for an actual diffuse mass observation. Combining that upper bound with (3) or (5) yields an inverse-potential moment estimate and a joint potential–frequency observation bound below. It does not yet give a positive gap for the complete supercharge. These are new fiftieth-batch direct derivations, pending independent review. No external literature is used.

## Exact divergence

Let $c_{a,ki}=[y_k,y_i]_{\mathfrak g}^a$ for $k<i$. All fields in (2) have zero ordinary divergence. Skew-adjointness of the real color bracket gives

$$
\nabla v\cdot\nabla
=\sum_{a,k<i}c_{a,ki}\mathscr C_{a,ki},
\qquad
\sum_{a,k<i}c_{a,ki}^2=2v.
\tag{6}
$$

For example, the $i$th color component of $\nabla v$ is

$$
\partial_i v=\Lambda_y y_i,
\qquad
\Lambda_y=\sum_k\operatorname{ad}_{y_k}^{*}\operatorname{ad}_{y_k}.
\tag{7}
$$

Taking a divergence in (6), or differentiating each pair potential directly, gives

$$
\boxed{
\sum_{a,k<i}\mathscr C_{a,ki}c_{a,ki}
=\Delta v=16Nr^2.
}
\tag{8}
$$

Indeed the Laplacian in $y_i$ of $\frac12\|[y_i,y_k]\|^2$ equals $2N\|y_k\|^2$, by the trace-normalized adjoint Casimir. Every matrix occurs in eight pairs. There is no fermion dimension in this calculation.

The homogeneity of $v$ and (6) give two further exact identities:

$$
\sum_{a,k<i}c_{a,ki}\mathscr C_{a,ki}r^2=8v,
\qquad
\sum_{a,k<i}c_{a,ki}\mathscr C_{a,ki}v=|\nabla v|^2.
\tag{9}
$$

Also

$$
|\nabla v|^2
\le\|\Lambda_y\|\sum_i\langle y_i,\Lambda_y y_i\rangle
=4\|\Lambda_y\|v
\le8r^2v.
\tag{10}
$$

For the last inequality, a Hermitian matrix $Y$ has eigenvalue span at most $\sqrt2\|Y\|_{\rm HS}$, so $\|\operatorname{ad}_Y\|^2\le2\|Y\|_{\rm HS}^2$. Summing gives $\|\Lambda_y\|\le2r^2$. The spinor partial-trace identity from the preceding kinetic work separately gives

$$
\|\Lambda_y\|\le\mu(y)^2,
\qquad |\nabla v|^2\le4\mu(y)^2v.
\tag{11}
$$

## Product uncertainty

Pair (8) with $|z|^2$ and integrate by parts. Equations (6) and Cauchy–Schwarz yield

$$
16N\int r^2|z|^2
\le2\left(2\int v|z|^2\right)^{1/2}
\left(\sum_{a,k<i}\|\mathscr C_{a,ki}z\|^2\right)^{1/2}.
\tag{12}
$$

Thus, without normalizing $z$,

$$
\boxed{
\begin{aligned}
\mathcal H[z]\int U|z|^2
&\ge32s^{-2}\left(\int r^2|z|^2\right)^2,\\
\mathcal K[z]\int U|z|^2
&\ge16s^{-2}\left(\int r^2|z|^2\right)^2.
\end{aligned}
}
\tag{13}
$$

The second line also follows from $\mathcal H\le2\mathcal K$. These inequalities are homogeneous in the unnormalized observation and contain no charge, energy or gauge premise.

## Weighted completion

For $\epsilon>0$ and a positive constant $\kappa$, complete the square with the real multiplier

$$
f_{a,ki}=\frac{\kappa r^2c_{a,ki}}{v+\epsilon}.
\tag{14}
$$

Since each $\mathscr C$ is divergence-free,

$$
\frac{\mathcal H[z]}{h^2}
\ge\int\left(\sum_{a,k<i}\mathscr C_{a,ki}f_{a,ki}
-\sum_{a,k<i}f_{a,ki}^2\right)|z|^2.
\tag{15}
$$

Equations (8)–(10) make the integrand on the right at least

$$
\begin{aligned}
&\frac{16\kappa Nr^4}{v+\epsilon}
+\frac{8\kappa v}{v+\epsilon}
-\frac{\kappa r^2|\nabla v|^2+2\kappa^2r^4v}{(v+\epsilon)^2}\\
&\hspace{1cm}\ge
\frac{(16\kappa N-8\kappa-2\kappa^2)r^4}{v+\epsilon}
+\frac{8\kappa v}{v+\epsilon}.
\end{aligned}
\tag{16}
$$

Choose $\kappa=4N-2$. The first numerator coefficient is $2\kappa^2$. Both displayed terms are nonnegative and increase as $\epsilon$ decreases. Monotone convergence gives

$$
\mathcal H[z]
\ge2(4N-2)^2h^2\int\frac{r^4}{v}|z|^2
+8(4N-2)h^2\|z\|^2.
\tag{17}
$$

Substitute $U=s^2v$ and $s^4h^2=N^{-2}$ to obtain (3). The last term becomes $(32N-16)/(Nd)$ after multiplication by $s^2$.

To retain small frequency, put $R=r^2$, $c=hM^2/4$, $b(R)=(R-c)_+$ and, now with $\epsilon$ in scaled-potential units, use

$$
w(y)=\frac{b(R)}{U+\epsilon}.
\tag{18}
$$

Equations (8)–(11) imply on $s\mu\le M$

$$
\begin{aligned}
\operatorname{div}(w\nabla v)
&=\frac{16NRb}{U+\epsilon}
+\frac{8vb'}{U+\epsilon}
-\frac{s^2b|\nabla v|^2}{(U+\epsilon)^2}\\
&\ge\frac{16N(R-c)b}{U+\epsilon}
\ge\frac{16Nb^2}{U+\epsilon}.
\end{aligned}
\tag{19}
$$

Here $b'\ge0$, $U/(U+\epsilon)\le1$ and $M^2/s^2=NhM^2=4Nc$ were used. The positive part is legitimate by monotone Lipschitz approximation. Set $I_\epsilon=\int b^2(U+\epsilon)^{-1}|z|^2$. Integration by parts and (6) give

$$
16NI_\epsilon
\le2\left(\frac2{s^2}I_\epsilon\right)^{1/2}
\left(\mathcal H[z]/h^2\right)^{1/2}.
\tag{20}
$$

If $I_\epsilon>0$, divide and square; if it vanishes the result is immediate. Since $h^2N^2s^2=s^{-2}$, one obtains $s^2\mathcal H[z]\ge32I_\epsilon$. Monotone convergence proves (5). No derivative of the frequency norm occurs in (19).

## Physical upper bound

Now let $z$ be a compact physical form vector supported in $r\le\rho$, $s\mu\le M$, and put $n=\|z\|$, $e=q_L[z]$. The intermediate curl-plus-Gauss bound in [the balanced kinetic calculation](core-balanced-kinetic.md#potential-remainder-and-scalarization), before the additional curvature estimate needed for $\mathcal K$, is

$$
\boxed{
s^2\mathcal H[z]
\le C_\rho\left[
(1+M)n(n+\sqrt e)
+M\sqrt{e/h}\,(n+\sqrt e)
+M^2e\right].
}
\tag{21}
$$

This follows by retaining the frequency $a=M/s$ in that calculation's full first-charge-commutator estimate and fermion scalarization correction. Its exact intermediate identity is

$$
\sum_\alpha\|\mathscr P_{A,\alpha}z\|^2
=16\left(\mathcal H[z]+h^2\sum_a\|D_az\|^2\right)
-14h^2\sum_j\langle z,[\mathcal J(A),F_j]\partial_jz\rangle.
\tag{22}
$$

The final term is retained and bounded in (21). On physical vectors $D_a$ is the fermion color generator up to the fixed factor $i$. The nonnegative Gauss square can therefore be dropped to bound $\mathcal H$, but neither it nor (3) can be added to an ordinary orbit-energy lower bound without an additional orthogonality or Schur-complement argument.

Combining (5) and (21) proves the useful joint constraint

$$
\boxed{
\int\frac{(r^2-hM^2/4)_+^2}{U}|z|^2
\le\frac{C_\rho}{32}\left[
(1+M)n(n+\sqrt e)
+M\sqrt{e/h}\,(n+\sqrt e)
+M^2e\right].
}
\tag{23}
$$

In particular, the squared norm observed where $U\le\eta(r^2-hM^2/4)_+^2$ is at most $\eta$ times the right side of (23). This bound uses the existing vector $z$ and introduces no additional localization energy.

## Actual diffuse observation

Let $u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L)$, $\|u\|=1$, where $L$ is the actual global physical Hamiltonian or its native full Dirichlet realization, and $\varepsilon\le C_0h^{5/3}$. Take a fixed real scalar cutoff $\chi$ supported in $r_-<r<r_+$, strictly inside the Dirichlet domain when applicable. Use the actual angular frequency cutoff from [small configuration frequency](core-configuration-frequency.md):

$$
G=\beta(s\mu(\omega)/M_0),\qquad
w=G\chi u,\qquad M_0\ge2.
\tag{24}
$$

Then $s\mu(y)\le M:=2r_+M_0$ on its support. The actual first-derivative charge product rule gives

$$
q_L[w]\le C_{\chi,M_0}(\varepsilon+h^2+h^2s^2)
=O_{\chi,M_0}(h^{3/2}),\qquad \|w\|\le C_\chi.
\tag{25}
$$

This statement uses no preservation of a Dirichlet spectral interval by a charge. It only uses the true physical form, a Lipschitz scalar multiplier and the bound $|\nabla G|\le C_{\chi,M_0}s$.

If $n=\|w\|$, equations (21), (23) and (25) imply

$$
\boxed{
\begin{aligned}
s^2\mathcal H[w]&\le C_{\chi,M_0}(n^2+h^{1/4}n+h),\\
\int\frac{r^4}{U}|w|^2
&\le C_{\chi,M_0}(n^2+h^{1/4}n+h).
\end{aligned}
}
\tag{26}
$$

The second line follows directly from (3); alternatively (5) gives it for sufficiently large rank because $r\ge r_->0$. Thus, for every $\eta>0$,

$$
\boxed{
\|\mathbf1_{\{U\le\eta r^4\}}w\|^2
\le C_{\chi,M_0}\eta(n^2+h^{1/4}n+h).
}
\tag{27}
$$

No division by a possibly small observed norm has occurred. If $n\ge b_0>0$, the normalized inverse-potential moment is uniformly bounded and (27) is a relative joint observation estimate.

There is also an explicit lower curl cost. Since $v=\frac14\sum_i\langle y_i,\Lambda_y y_i\rangle\le\mu(y)^2r^2/4$, one has $U\le M^2r^2/4$ on this support. The product identity (13) consequently gives

$$
\boxed{
\mathcal H[w]\ge\frac{128r_-^2}{M^2s^2}\|w\|^2,
\qquad
\mathcal K[w]\ge\frac{64r_-^2}{M^2s^2}\|w\|^2.
}
\tag{28}
$$

These constants use the product identity (13), so no finite-rank loss is needed. They show that the actual nonvanishing diffuse observation necessarily carries curl at the natural $N^{-1}$ squared scale. The conclusion is separate from the accepted order-one ordinary orbital energy and order-$Nd$ fermion Casimir forced by its Yukawa expectation.

## Normalized trace and limitation

Set $Y_i=\sqrt N\,y_i$ and $\tau_N=N^{-1}\operatorname{Tr}$. Then exactly

$$
r^2=\tau_N\sum_iY_i^2,
\qquad
U=\frac{d}{2N^2}\sum_{i<k}\tau_N\bigl([Y_i,Y_k]^*[Y_i,Y_k]\bigr).
\tag{29}
$$

The simultaneous unitary coordinate dilation carries $[y_k,\partial_i]$ to $[Y_k,\partial_{Y_i}]$. A diffuse bounded tuple can have nonzero normalized commutator potential and growing irreducible color dimension. Nothing in this argument approximates it by a commuting tuple or by a direct sum of bounded-rank invariant blocks.

The new inequality excludes a joint horizontal annihilation faster than the natural scale on a compact diffuse observation. It also makes inverse potential, rather than only its first moment, part of the coupled constraint. The constants in the accepted upper scalarization estimate are not sharp enough here to exclude an explicit range of fixed $M$ beyond the existing geometric or complete-charge restrictions. The full scalarization correction in (22) itself has the natural scale, and the actual potential-charge and derivative interference remains. Therefore (28) is not a new positive lower bound for $q_L[w]$, does not prove that the observation has nonzero norm, and does not bound the number of surviving channels or determine the positive point spectrum.

All integrations begin with compact smooth vector-valued functions. Polynomial coefficients and compact $H^1$ approximation extend the identities to the stated form domains. The regularized multipliers in (14) and (18) are used only inside the integrations by parts; they are not applied as spectral localizations or assumed to preserve a charge domain. Extension by zero handles compactly supported Dirichlet form vectors. No external source or numerical calculation enters this derivation.

## Fifty-first-batch continuation

The [signed-balance theorem](core-diffuse-equality.md) retains the full horizontal fermion correction after exact physical Gauss cancellation. It also strengthens the actual Hardy estimate by a completed-square defect at least $c\|w\|^2-Ch^{1/2}$. Equal-plane curl brackets, a real-curvature cancellation and an $18N$ adjoint–fermion coupling bound prove this quantitative obstruction to natural-scale saturation. The full signed angular term remains uncontrolled; neither a Hamiltonian gap nor nonvanishing observed probability follows.
