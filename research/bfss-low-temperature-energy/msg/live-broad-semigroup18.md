# Broad transverse curl semigroup

This branch gives rank-independent row/column semigroup bounds for the actual axial curl and, more directly, for its metric product. The metric-product bound supplies the right semigroup in the exact differentiated Riccati equation. The transverse spectral-box constant is arbitrary. The additional requirement is small dimensionless curvature, of order `ρ/r³`, with an explicit constant depending on the spectral box. No canonical source is changed.

The Markdown style skill is applied to this note. The existing ordered scalar-inertia theorem is used as an established input; its proof is not re-audited here.

## Hypothesis

Let `m=8`, let `H=Hom(C^q,C^p)`, and let all `D_I` be the actual Hermitian block difference operators. Write

\[
e=D_1,\qquad D=(D_2,\ldots,D_9)^{\mathsf T},\qquad
T=D^*D,\qquad \Lambda=e^2+T,
\]
\[
rI\le e\le arI,\qquad \|D\|_{2\to2}\le br,\qquad
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]\le\frac{\rho^2}{r^2}I.
\tag{1}
\]

Here `a≥1`, `b≥0`, and `ρ≥0`. For tuples of any fixed spatial length set

\[
\|Y\|_{\rm rc}
=\max\left\{
\left\|\sum_jY_jY_j^*\right\|^{1/2},
\left\|\sum_jY_j^*Y_j\right\|^{1/2}
\right\}.
\tag{2}
\]

The same estimates below hold after every matrix amplification. Scalar matrices on the spatial index act with their usual Euclidean operator norm in both parts of (2).

For a Hermitian left-minus-right difference, common scalar recentering of its two child matrices gives row/column norm at most its Hilbert operator norm. Applied to `i[D_I,D_J]`, which is again a Hermitian difference, this and (1) give

\[
\|[D_I,D_J]\|_{\rm rc}\le\frac\rho r,
\qquad
\|D_j\|_{\rm rc}\le br,
\qquad
\|e\|_{\rm rc}\le ar,
\]
\[
\|D\|_{\rm rc},\ \|D^*\|_{\rm rc}\le8br.
\tag{3}
\]

This is a norm estimate; no order relation is asserted for a skew-adjoint commutator. The actual ordered difference has the factorized semigroup `e^{-te}Z=e^{-tB_1^+}Ze^{tB_1^-}`, giving `||e^{-te}||rc≤e^{-rt}` and `||e^{-2}||rc≤r^{-2}`. The established scalar-inertia theorem gives

\[
\|e^{-t\Lambda}\|_{\rm rc}\le e^{-r^2t},\qquad
\|\Lambda^{-1}\|_{\rm rc}\le r^{-2},\qquad
\|e^{-te^2}\|_{\rm rc}\le e^{-r^2t}.
\tag{4}
\]

Its completely bounded estimates imply the tuple estimates in (4) by embedding a rectangular row or column into a matrix amplification and compressing.

## Exact cancellation

Let `K=C*C` be the positive actual axial curl and `G=I+De^{-2}D*` its metric. Use transverse indices `i,j∈{2,…,9}` and define

\[
K_{ij}=\delta_{ij}\Lambda-D_jD_i,
\qquad F_{ij}=[D_i,D_j],
\qquad K=\Lambda_8-DD^*+F,
\]
\[
R_j=[D_j,e^2]+\sum_i[D_j,D_i]D_i,
\qquad R=(R_j)_j.
\tag{5}
\]

The row orientation of `R` is intentional. Direct multiplication gives

\[
(D^*K)_j
=D_j\Lambda-\sum_iD_iD_jD_i
=D_je^2+\sum_i[D_j,D_i]D_i
=e^2D_j+R_j.
\]

Consequently

\[
\boxed{D^*K=e^2D^*+R,\qquad
KD=De^2+R^*,\qquad
GK=\Lambda_8+F+De^{-2}R.}
\tag{6}
\]

No commutation of the axial difference with a transverse difference is used. Expanding `GK` before simplifying would produce a larger commutator expression; the cancellation in (6) is useful quantitatively.

Write `F` as the sum of 28 antisymmetric spatial coefficient matrices, each of Euclidean norm one, tensored with one commutator. Equations (3) imply

\[
\|F\|_{\rm rc}\le28\frac\rho r,
\qquad
\|R\|_{\rm rc},\ \|R^*\|_{\rm rc}
\le8(2a+7b)\rho.
\tag{7}
\]

The same direct expansion proves the adjoint-row estimate; it is not inferred from an abstract adjoint isometry of the row/column operator norm. In particular, putting

\[
c_0=28+128ab+448b^2,\qquad
\theta=\frac{c_0\rho}{r^3},
\]
\[
\boxed{\|GK-\Lambda_8\|_{\rm rc}\le\frac{c_0\rho}{r}
=\theta r^2.}
\tag{8}
\]

## Metric product

The bounded perturbation expansion around the scalar semigroup in (4), equivalently Duhamel followed by Gronwall, gives

\[
\boxed{\|e^{-tGK}\|_{\rm rc}
\le e^{-(1-\theta)r^2t}.}
\tag{9}
\]

Assume `θ<1`. The finite-dimensional positive Riccati solution is

\[
A=G^{-1/2}(G^{1/2}KG^{1/2})^{1/2}G^{-1/2},
\qquad AGA=K.
\tag{10}
\]

Thus `GA` is the principal square root of `GK`, since `(GA)²=GK` and `GA` is similar to the positive matrix `(G^{1/2}KG^{1/2})^{1/2}`. Applying the exact positive subordination kernel to (9) proves

\[
e^{-tGA}
=\frac{t}{2\sqrt\pi}\int_0^\infty
s^{-3/2}e^{-t^2/(4s)}e^{-sGK}\,ds,
\]
\[
\boxed{\|e^{-tGA}\|_{\rm rc}
\le e^{-r\sqrt{1-\theta}\,t}.}
\tag{11}
\]

All integrals converge in the finite-dimensional operator algebra with the displayed rank-independent norm majorants. In particular,

\[
\|(u+GA)^{-1}\|_{\rm rc}
\le\frac1{u+r\sqrt{1-\theta}},\qquad u\ge0,
\]
\[
\|(GK)^{-1/2}\|_{\rm rc}
\le\frac1{r\sqrt{1-\theta}}.
\tag{12}
\]

This argument uses the actual metric product and needs no Hodge projection or inverse of `T`, which may have a kernel.

## Precision value and derivative

Woodbury gives `G^{-1}=I-DΛ^{-1}D*`. Define

\[
v=1+64b^2,\qquad \ell=a^2+8b^2,\qquad
c_A=\frac{v(\ell+\theta)}{\sqrt{1-\theta}}.
\tag{13}
\]

Since `||G^{-1}||rc≤v`, `||Λ||rc≤ℓr²`, and `sqrt(GK)=GK(GK)^{-1/2}`, equations (8) and (12) imply

\[
\|A\|_{\rm rc}\le c_A r,
\qquad
\|A^{-1}\|_{\rm rc}\le\frac v{r\sqrt{1-\theta}}.
\tag{14}
\]

The second formula uses `A^{-1}=(GK)^{-1/2}G` and `||G||rc≤v`.

The mixed directional derivative estimates from direct difference-operator differentiation hold for arbitrary `b`. For any physical block variation `H`, put `h=||H||HS`, and write a dot for this directional derivative. With

\[
g=1+b^2,\qquad k=\sqrt{a^2+2b^2},
\]
\[
d_K=\sqrt{18}(a+8b)+2k,
\qquad
d_G=\sqrt2 b\left(8\sqrt g+\sqrt{1+64b^2}\right),
\tag{15}
\]

one has

\[
\|\dot K Y\|_{\rm HS}\le d_K r h\|Y\|_{\rm rc},
\qquad
\|\dot GY\|_{\rm HS}\le\frac{d_G}r h\|Y\|_{\rm rc}.
\tag{16}
\]

For completeness, `dot K=dot C* C+C*dot C` uses `||C||rc≤(a+8b)r`, `||C||2→2≤kr`, `||dot C Y||HS≤2h||Y||rc`, and `||dot C*W||HS≤sqrt(18)h||W||rc`. For `M=De^{-1}`, the ordered formulas `dot M=(dot D−M dot e)e^{-1}` and `dot M*=e^{-1}(dot D*−dot e M*)` give (16) using `||M||2→2≤b`, `||M*||rc≤8b`, and the row/column Cauchy–Schwarz estimates for a single block variation. No derivative of a curvature hypothesis is used.

The differentiated Riccati equation, with its exact order, is

\[
(AG)\dot A+\dot A(GA)=\dot K-A\dot G A.
\tag{17}
\]

On the Hilbert space, `||A||2→2≤kr` and `||e^{-tAG}||2→2≤sqrt(g)e^{-rt}`. Combining this left Hilbert semigroup with (11) on the right yields

\[
\dot A Y=\int_0^\infty e^{-tAG}
(\dot K-A\dot G A)e^{-tGA}Y\,dt,
\]
\[
\boxed{
\|\dot A Y\|_{\rm HS}
\le
\frac{\sqrt g\,(d_K+k c_A d_G)}{1+\sqrt{1-\theta}}
\,\|H\|_{\rm HS}\|Y\|_{\rm rc}.
}
\tag{18}
\]

Here the output Hilbert–Schmidt norm uses the complex rectangular convention. A physical real cross output contributes the usual factor `sqrt(2)`. Arbitrary directions `H`, including axial and relative-central directions, are allowed: (1) is needed only at the base point and `H` need not preserve it. The derivative conclusion is pointwise and does not assert that a curvature-restricted domain is invariant under these variations.

Equation (18) resolves the mixed first derivative of `A`. It does not by itself give the needed mixed derivative of `A^{-1/2}`: that additional step requires a row/column resolvent or semigroup estimate for `A`, rather than only for `GA`.

## Curl itself

There is also a direct semigroup estimate for the actual positive curl `K`. It has a larger curvature threshold but does not use metric-product functional calculus. Define

\[
H(t)=\int_0^t e^{-(t-s)e^2}e^{-s\Lambda}\,ds,
\qquad
S(t)=e^{-t\Lambda_8}+DH(t)D^*.
\tag{19}
\]

The order inside `H` is fixed. One has `H'=−e²H+e^{-tΛ}` and `H(0)=0`, without commuting `e²` and `Λ`. Equations (5)–(6) give the exact residual

\[
\mathcal E(t)=(\partial_t+K)S(t)
=F e^{-t\Lambda_8}
D\left(e^{-t\Lambda}D^*-D^*e^{-t\Lambda_8}\right)
R^*H(t)D^*.
\tag{20}
\]

The scalar commutator estimate is

\[
\|[D^*,\Lambda_8]\|_{\rm rc}
\le16(a+7b)\rho.
\tag{21}
\]

In (21), the notation denotes the row `D*Λ8−ΛD*`. Duhamel for the two scalar-inertia semigroups therefore bounds the middle parenthesis in (20) by `16(a+7b)ρ t e^{-r²t}`. It follows that

\[
\|S(t)\|_{\rm rc}\le(1+64b^2r^2t)e^{-r^2t},
\]
\[
\|\mathcal E(t)\|_{\rm rc}
\le\left[28\frac\rho r
+(256ab+1344b^2)r\rho\,t\right]e^{-r^2t}.
\tag{22}
\]

Fix `0<γ<1`, and set

\[
\delta_\gamma
=\left[\frac{28}{1-\gamma}
+\frac{256ab+1344b^2}{(1-\gamma)^2}\right]\frac\rho{r^3},
\qquad
M_\gamma=\frac{1+64b^2/(1-\gamma)}{1-\delta_\gamma}.
\tag{23}
\]

If `δγ<1`, variation of constants and `S(0)=I` give

\[
e^{-tK}=S(t)-\int_0^t e^{-(t-s)K}\mathcal E(s)\,ds.
\tag{24}
\]

Take the supremum of `e^{γr²t}||e^{-tK}||rc` over a finite time interval. The weighted supremum of `S` is at most `1+64b²/(1−γ)`, and the weighted `L¹` norm of the residual is at most `δγ`. Rearranging before taking the interval to infinity proves

\[
\boxed{\|e^{-tK}\|_{\rm rc}\le M_\gamma e^{-\gamma r^2t},
\qquad
\|(u+K)^{-1}\|_{\rm rc}\le\frac{M_\gamma}{u+\gamma r^2}.}
\tag{25}
\]

In particular, `γ=1/2` permits

\[
\delta_{1/2}=(56+1024ab+5376b^2)\frac\rho{r^3}<1,
\qquad
M_{1/2}=\frac{1+128b^2}{1-\delta_{1/2}}.
\tag{26}
\]

Negative fractional powers follow by integrating (25) or the heat bound. This argument gives a bounded polynomial prefactor at zero curvature, as expected from the explicit commuting Hodge formula; it does not need to divide by the potentially singular transverse inertia `T`.

## Scope

The metric-product semigroup and precision first derivative need only `c0ρ<r³`; the separately stated curl semigroup uses the larger explicit threshold in (23). Both thresholds are compatible with arbitrary fixed `a,b,ρ` once `r` is sufficiently large. These are statements about the actual noncommuting difference/curl structure, at both rectangular tuple orientations and uniformly in rank. They do not assume a small transverse amplitude, approximate simultaneous diagonalization, or a commuting interpolation of the background.

The curl identity, its norm constants, the subordination identification, and the actual-curl Volterra parametrix were independently checked by a delegated algebra branch. The check retained the conservative constant 28 for the tuple row/column norm and confirmed the finite-interval supremum argument, so no prior boundedness of the weighted curl semigroup is assumed. The remaining precision fractional-power step is being handled by the parent branch. No global configuration cover or complete thermal-limit claim follows from this note alone.
