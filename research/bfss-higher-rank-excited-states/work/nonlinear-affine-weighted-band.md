# Nonlinear affine weighted band

Date: 2026-10-23. Batch: 087. The [entry](../ENTRY.md) was read in full. This note supplies uniform normal moments and parameter derivatives for the exact nonlinear affine spectral band. It removes the specific weighted-column gap left at the end of [binary physical kinetic source](binary-physical-kinetic-source.md). The band count and its first Yukawa graph are accepted from [nonlinear affine band](survivor-nonlinear-affine-band.md), with the complete bounded-child quadratic fiber retained when the child has a component parallel to the center.

The result concerns the full affine fiber, with all normal variables and the whole neutral Clifford factor. No finite-Hermite cutoff or internal neutral spectral gap is introduced. It is a fixed finite-order regularity statement; its constants may depend on that order. No propagation theorem or exponential time scale follows from it.

## Scaled operator

Let $m\ge m_0(K)$, $|B|\le K$, and put $x=\sqrt m\,z$. Subtract the scalar child potential $V(B)$ before dividing the affine operator by $m$. In a fixed covariant center frame the resulting exact operator is

$$
\mathcal H_m(B)
=H_0+m^{-1}L_1(B,x)+m^{-2}L_2(B,x)
+m^{-3/2}V_Y(x)+m^{-3}V_4(x).
\tag{1}
$$

Here $H_0$ is the supersymmetric oscillator with zero fast ground energy, $L_1$ is linear in $B$ and polynomial of degree at most two in $x$, and $L_2$ is quadratic in $B$ and quadratic in $x$. The full neutral fermion multiplier is included in $L_1$. The normal Yukawa multiplier is linear in $x$, and the exact scalar quartic satisfies $V_4\ge0$. Thus

$$
\mathcal H_m=-\tfrac12\Delta_x+\mathcal W_m(x),
\qquad
\mathcal W_m(x)\ge c|x|^2-C_K,
\qquad
\|\partial_x^\beta\mathcal W_m(x)\|
\le C_{K,\beta}\langle x\rangle^4,
\tag{2}
$$

uniformly for the finite derivative orders used below. The Clifford space is finite dimensional and all inequalities are matrix inequalities. The positive quartic remains in the operator and its domain. It is not assumed to be bounded relative to $H_0$ as an operator.

The accepted band count, after increasing $m_0$, gives a spectral projection $P_m$ of rank $d=2^{32}$ such that

$$
\operatorname{spec}(\mathcal H_m|_{P_m})\subset[-1/8,1/8],
\qquad
\operatorname{spec}(\mathcal H_m|_{1-P_m})\subset[3/4,\infty).
\tag{3}
$$

The contour $\Gamma=\{\zeta:|\zeta|=1/2\}$ is fixed, and

$$
R_m(\zeta)=(\mathcal H_m-\zeta)^{-1},
\qquad \sup_{\zeta\in\Gamma}\|R_m(\zeta)\|\le4.
\tag{4}
$$

For a vector-valued function write $\mathfrak s_{a,k}(u)=\sum_{|\beta|\le k}\|\langle x\rangle^a\partial_x^\beta u\|$, with nonnegative integers $a,k$. These are ordinary Schwartz seminorms expressed in $L^2$.

## Weighted energy estimate

Suppose $(\mathcal H_m-\zeta)u=f$, with $\zeta$ in a fixed bounded set and $u\in D(\mathcal H_m)$. Use a bounded, smoothly saturated version $w_L$ of $\langle x\rangle^a$, whose derivative satisfies $|\nabla w_L|\le C_a\langle x\rangle^{a-1}$. The exact real weighted identity is

$$
q_m[w_Lu]-\operatorname{Re}\zeta\,\|w_Lu\|^2
=\operatorname{Re}\langle w_L^2u,f\rangle
+\tfrac12\|\nabla w_L\,u\|^2.
\tag{5}
$$

It follows first for compactly supported smooth vectors and then by the form closure and bounded-weight approximation. The lower bound in (2) controls $\nabla(w_Lu)$ and $|x|w_Lu$. Its negative constant can be absorbed outside a fixed ball; inside that ball $w_L$ is bounded uniformly in $L$. Furthermore

$$
|\langle w_L^2u,f\rangle|
\le\|\langle x\rangle w_Lu\|
\,\|\langle x\rangle^{a-1}f\|.
\tag{6}
$$

Young's inequality absorbs the first factor. Passing to the limit yields, with $a_-=\max(a-1,0)$,

$$
\|\langle x\rangle^{a+1}u\|
+\|\langle x\rangle^a\nabla u\|
\le C_{K,a}\left(
\|\langle x\rangle^{a_-}f\|
+\|\langle x\rangle^{a_-}u\|+\|u\|
\right).
\tag{7}
$$

The constants are uniform in $m$. The argument uses the actual positive quartic only through the lower bound; it does not absorb that quartic into an oscillator graph. For $u=R_m(\zeta)f$, (4) and induction in $a$ give every polynomial moment of $u$ and its first derivative in terms of finitely many moments of $f$.

The same induction proves uniform moments on the exact band. Indeed, if $u=P_mv$, then $\mathcal H_mu=P_m\mathcal H_mP_mv$. At each step the weighted norm of this right side is bounded by the previously established weighted norm of $P_m$, times the uniformly bounded operator $\mathcal H_mP_m$. Starting from $\|P_m\|=1$ proves

$$
\|\langle x\rangle^aP_m\|
+\|\langle x\rangle^a\nabla P_m\|\le C_{K,a}.
\tag{8}
$$

No choice of a neutral eigenline is required for this induction.

## Normal derivative bootstrap

The equation gives $-\Delta u/2=f+(\zeta-\mathcal W_m)u$. Multiplying by $\langle x\rangle^a$ and applying the constant-coefficient $H^2$ estimate to that weighted vector bounds its second derivatives by the weighted right side and the first-derivative commutator with the weight. By (2), only four additional polynomial moments of $u$ are needed. They have already been supplied by (7).

Differentiate the equation a fixed number of times. Every new term is a polynomial coefficient of degree at most four multiplying a previously controlled derivative of $u$, or a derivative of $f$. Repeating the same weighted $H^2$ argument therefore proves: for every fixed $a,k$ there are finite indices $A,L$ such that

$$
\boxed{
\sup_{m\ge m_0,\ |B|\le K,\ \zeta\in\Gamma}
\mathfrak s_{a,k}(R_m(\zeta)f)
\le C_{K,a,k}\mathfrak s_{A,L}(f).
}
\tag{9}
$$

The indices and constants are not claimed optimal. In particular $R_m$ is a uniform continuous map from the Schwartz space to itself. Equation (9) does not assert that a single resolvent maps arbitrary $L^2$ input into the Schwartz space.

For band vectors, the same bootstrap uses $\partial_x^\beta P_m\mathcal H_mP_m$, which is controlled by the preceding derivative step and (3). It yields

$$
\boxed{\mathfrak s_{a,k}(P_m\,\cdot)\le C_{K,a,k}\quad\text{as an }L^2\text{-operator bound}.}
\tag{10}
$$

This covers every fixed normal derivative order, in particular all orders up to four required by a second-order physical correction.

## Child derivative

For fixed $m>0$, variation of $B$ has a common form domain. Its differences are quadratic polynomial multipliers. Estimate (7) with $a=1$ gives $\|\langle x\rangle^2R_m(\zeta)\|\le C_K$, so the usual resolvent identity directly proves norm differentiability in $B$, without an assumption about the limiting domain at $m=\infty$. From (1),

$$
\partial_B\mathcal H_m=m^{-1}\partial_BL_1+m^{-2}\partial_BL_2,
\qquad
\partial_B^2\mathcal H_m=m^{-2}\partial_B^2L_2,
\qquad \partial_B^j\mathcal H_m=0\ (j\ge3).
\tag{11}
$$

Hence the $j$th nonzero coefficient derivative is $O_K(m^{-j})$ as a quadratic polynomial multiplier. Differentiating the contour formula for $P_m$ gives finite sums of products of resolvents and the factors in (11), with total derivative order $j$.

For completeness, the smoothing of the differentiated projection is not inferred from an unweighted resolvent product alone. Multiply each differentiated contour expression on the right by $P_m$. Its innermost $R_m(\zeta)P_m$ has all the uniform seminorms (10). Successive polynomial multipliers and resolvents then use (9), giving

$$
\mathfrak s_{a,k}((\partial_B^jP_m)P_m\,\cdot)
\le C_{K,a,k,j}m^{-j}.
\tag{12}
$$

Differentiate $P_m^2=P_m$. The resulting identity writes $\partial_B^jP_m$ as its two terms with one outer $P_m$, plus products of lower derivatives. Since parameter derivatives of an orthogonal projection are self-adjoint for real directions, the unweighted bound on $P_m\partial_B^jP_m$ equals that on $(\partial_B^jP_m)P_m$. An induction, followed by (10) on the left $P_m$, proves

$$
\boxed{
\mathfrak s_{a,k}(\partial_B^jP_m\,\cdot)
\le C_{K,a,k,j}m^{-j}
}
\tag{13}
$$

for every fixed finite order $j$, including mixed child-coordinate derivatives. In particular four slow derivatives are available. The whole low band is differentiated; its internal eigenvalues may cross.

## Center derivative and normalized column

The same finite-order argument applies to derivatives in the positive parameter $m$ after (1). Every such coefficient derivative is a polynomial multiplier with an additional inverse power of $m$. At each fixed positive $m$, the quartic coefficient stays positive in a neighborhood, so ordinary local resolvent differentiation is legitimate on its common polynomial Schrödinger domain. No uniform operator bound for the bare multiplier $V_4R_m$ is assumed. Instead, the contour products with a right $P_m$ are estimated in Schwartz seminorms exactly as in (12), and the differentiated projection identity gives the bound on all inputs. The resulting bound $O(m^{-j})$ for $j$ radial derivatives is sufficient here; no sharper radial power is needed.

Let $I_q$ be the full quadratic fast ground column with its neutral identity in this scaled frame. It and its fixed parameter derivatives have uniform Schwartz seminorms, with a factor $m^{-j}$ for $j$ child or radial derivatives. The known angle estimate makes $I_q^*P_mI_q$ positive with a fixed lower bound. Define

$$
\boxed{
I_m=P_mI_q\,(I_q^*P_mI_q)^{-1/2}.
}
\tag{14}
$$

This is an exact isometry onto the nonlinear affine band. Finite-dimensional inverse-square-root differentiation, (13), and Leibniz' rule show that $I_m$ has all the same weighted derivative estimates. This is a normalized exact spectral column, rather than the finite Yukawa graph trial column.

Return to $z$ by the unitary dilation. Differentiating that dilation in $m$ contributes $m^{-1}$ times the usual dilation generator, which preserves the fixed Schwartz estimates. Covariant differentiation of a center direction on a fixed angular patch contributes the corresponding bounded frame generators with their physical factor $r^{-1}$. Since $m\asymp r\asymp R$, for every fixed finite multiindex order one obtains

$$
\boxed{
\|z^\alpha\partial_z^\beta\nabla_b^\gamma I_m\|
\le C_{K,\alpha,\beta,\gamma}
R^{(|\beta|-|\alpha|)/2-|\gamma|}.
}
\tag{15}
$$

Coarse Clifford and frame actions are retained as bounded actions on these columns; they need not preserve the band. The unrestricted orbital derivatives of a coefficient still belong to its full slow graph, as in the physical kinetic note. Formula (15) supplies polynomially small tails of any fixed order on the collar $|z|\ge1/2$, with the same conclusion after any of the finitely many derivatives used in a physical source. No Gaussian tail estimate is needed or asserted here.

## Complementary Sylvester inverse

There is a useful direct consequence for a physical correction. Let $H^{\mathrm{aff}}$ be the unscaled affine operator, $A=I_m^*H^{\mathrm{aff}}I_m$ its complete band matrix, and $Q_m=1-P_m$. If $F$ is a complementary column with prescribed finite scaled Schwartz seminorms, the unique spectral-gap solution of

$$
H^{\mathrm{aff}}|_{Q_m}\,X-XA=F
\tag{16}
$$

has the contour representation with one complementary resolvent and one band-matrix resolvent around $V(B)+m\Gamma$. Each resolvent contributes $m^{-1}$ and the contour length contributes $m$. Equation (9), with the finite band projection removed from the complementary resolvent, therefore gives

$$
\boxed{
\mathfrak s_{a,k}(X)
\le C_{K,a,k}m^{-1}\mathfrak s_{A,L}(F)
}
\tag{17}
$$

for suitable finite input seminorms. Differentiating the contour equation gives the same bound for any fixed finite number of spatial or time derivatives, in terms of the corresponding derivatives of $F$ and of the bounded base parameters. In particular an $O(R^{-1})$ source whose required derivatives remain $O(R^{-1})$ produces an $O(R^{-2})$ correction with those derivative bounds. There is no requirement that differentiating the geometric source itself gain another inverse power of $R$.

Equations (15) and (17) are the weighted input for an exact-band physical reconstruction. The true gauge metric, density, slow differential coupling, time connection and localization source must still be assembled in the full BFSS operator. The present result alone neither removes those sources nor controls an exponentially long crossing. The new deductions await independent review.
