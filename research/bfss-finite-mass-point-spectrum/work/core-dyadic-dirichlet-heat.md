# Dyadic Dirichlet heat with an actual color compression

Batch-97 update: the [finite operator theorem](core-retained-block-heat.md) improves the chronological approximation in operator norm using physical nonnegativity, with polynomial slice cost and explicit finite spectral-count certificates. This does not improve the displayed absolute full-trace error by itself. The [Gaussian overlap theorem](core-chronological-gaussian-overlap.md) inserts an exact noncommuting affinity into the actual two-slice endpoint formula and derives an extensive integrated gain, with proper color handled by a true-form lift.

## Result and scope

The proper physical Dirichlet heat trace has a decreasing sequence of dyadic upper certificates that retains the kinetic operator and the actual compressed potential at every time slice. The first improvement over its Dirichlet Golden--Thompson bound is exactly one half of a Hilbert--Schmidt commutator square. The two-slice certificate also has a positive endpoint Gram formula, including the physical gauge kernel.

A killed Brownian-bridge argument supplies an explicit finite-slice error estimate at native scale $h=(N^2-1)^{-1}$. It pays the gauge displacement of the bridge endpoints, the full retained fermion dimension and the potential variation. This proves convergence to the actual heat trace and gives a certified two-sided interval. No sign of an individual chronological matrix trace is assumed.

The initial certificate here uses the actual Dirichlet kinetic heat. It is not identified with the full-space Mehler majorant whose floors were studied earlier. A subtraction proved here cannot be transferred to a different majorant without a separate comparison. No strict capacity bound or source capture is established. These batch-96 derivations await independent review.

## The original compressed operator

Let $\Omega\subset\mathbb R^{9d}$ be bounded, open and gauge invariant. Fix a constant orthogonal fermion color projection $P$ commuting with the gauge representation. It may be a genuine proper two-sided Casimir window. On $P\mathcal F_N$, use

$$
\begin{gathered}
d=N^2-1,\qquad n=9d,\qquad h=d^{-1},\qquad r_P=\dim(P\mathcal F_N),\\
\Phi_P(y)=P\Phi(y)P\big|_{P\mathcal F_N},\qquad
V_P(y)=2U(y)I_P+2\Phi_P(y),\\
D_{\Omega,P}=-h^2\Delta_\Omega^D+V_P,\qquad
A=-h\Delta_\Omega^D,\qquad B=h^{-1}V_P,\qquad
D_{\Omega,P}/h=A+B.
\end{gathered}
\tag{1}
$$

All operators in (1) are restricted to the physical subspace of $L^2(\Omega;P\mathcal F_N)$. The kinetic restriction is self-adjoint and its heat is trace class. The potential is a bounded self-adjoint multiplication operator at each fixed rank. Gauge covariance makes that multiplication preserve the physical space. The field is compressed before exponentiation throughout this note; $e^{-s\Phi_P}$ is never replaced by $Pe^{-s\Phi}P$.

No rotation or parity sector is selected. If the domain is rotation invariant, the construction also commutes with the original rotation action. The native heat time is $t$, so the heat in question is $e^{-tD_{\Omega,P}/h}$, equivalently $e^{-tdD_{\Omega,P}}$.

For $\delta>0$ and an integer $m\ge1$, define

$$
S_\delta=e^{-\delta A/2}e^{-\delta B}e^{-\delta A/2},
\qquad
Z_m(t)=\operatorname{Tr}_{\rm phys}(S_{t/m})^m,
\qquad
Z(t)=\operatorname{Tr}_{\rm phys}e^{-t(A+B)}.
\tag{2}
$$

Each $S_\delta$ is a positive trace-class operator. Thus $Z_m$ is a positive global operator trace even though a path expansion of it need not have a positive matrix trace on each path.

## Monotonicity and the exact heat limit

The certificates satisfy

$$
\boxed{
Z(t)\le Z_{2m}(t)\le Z_m(t),\qquad
Z_m(t)\longrightarrow Z(t)\quad(m\to\infty).
}
\tag{3}
$$

The trace inequality used for the middle comparison is the Araki--Lieb--Thirring inequality in the following exact form:

$$
\operatorname{Tr}(X Y X)^{rq}
\le\operatorname{Tr}(X^rY^rX^r)^q,
\qquad X,Y\succeq0,\quad r\ge1,\quad q>0.
\tag{4}
$$

The finite-dimensional statement, including its direction for $r\ge1$, was checked in [Audenaert, Theorem 1, page 1](https://arxiv.org/pdf/math/0701129v2). Only $r=2$ and integer $q=m$ are needed here. To apply (4) on the physical Hilbert space, truncate to finite kinetic spectral subspaces. The truncated positive factors converge strongly and are uniformly bounded; every positive power of the kinetic heat converges in every Schatten class. The products on both sides of (4) therefore converge in trace norm. This gives the required infinite-dimensional instance without an assumption that the potential commutes with a kinetic cutoff.

With $\delta=t/m$, substitute $X=e^{-\delta A/4}$ and $Y=e^{-\delta B/2}$ in (4). Its left side is $Z_{2m}$ and its right side is $Z_m$.

The limit in (3) follows from the killed-bridge construction and estimate below. In particular, it is a trace limit at the actual Dirichlet realization and the actual proper color restriction. Applying the dyadic comparison along $m,2m,4m,\ldots$ then proves the first inequality in (3). No rank limit is taken in that argument.

Consequently a strict heat threshold is detected by some finite dyadic certificate:

$$
Z(t)<K
\quad\Longleftrightarrow\quad
\exists j\ge0:\ Z_{2^j}(t)<K,
\qquad K>0.
\tag{5}
$$

This assertion does not supply a uniform number of slices in rank. The quantitative cost is stated below.

## The first chronological deficit

Put $X=e^{-tA/2}$ and $Y=e^{-tB/2}$. Cyclicity gives $Z_1=\operatorname{Tr}X^2Y^2$ and $Z_2=\operatorname{Tr}XYXY$. Expanding the commutator square proves

$$
\boxed{
Z_1(t)-Z_2(t)=
\frac12\|[e^{-tA/2},e^{-tB/2}]\|_{\rm HS}^2.
}
\tag{6}
$$

The products are Hilbert--Schmidt because the kinetic factor is smoothing and the potential factor is bounded. Thus the first actual two-slice bound is

$$
Z(t)\le Z_1(t)
-\frac12\|[e^{-tA/2},e^{-tB/2}]\|_{\rm HS}^2.
\tag{7}
$$

This subtracts a positive quantity from the same Dirichlet certificate, at the same proper compression. It is not a lower bound obtained by reversing Golden--Thompson.

More generally, define $\mathcal D_j=Z_{2^j}-Z_{2^{j+1}}\ge0$. Equation (3) gives the exact total deficit

$$
\sum_{j=0}^{\infty}\mathcal D_j=Z_1-Z.
\tag{8}
$$

If an initial certificate has value $Z_1$ and a target is $K<Z_1$, the first refinement succeeds exactly when the square in (6) exceeds $2(Z_1-K)$. A refinement to $2^j$ slices succeeds exactly when the first $j$ deficits sum to more than $Z_1-K$. An exponential initial floor therefore requires a correspondingly large cumulative deficit; positivity alone does not supply it.

## The physical endpoint formula

Let $k_s^D(x,y)$ be the scalar kernel of $e^{hs\Delta_\Omega^D}$. Write $U_g^P$ for the gauge representation on $P\mathcal F_N$. Extending the physical kinetic operator by zero on its orthogonal complement gives the matrix kernel

$$
\mathcal K_s^P(x,y)
=\int_{SU(N)}k_s^D(x,gy)U_g^P\,dg,
\qquad
\mathcal K_s^P(y,x)=\mathcal K_s^P(x,y)^*.
\tag{9}
$$

The Haar measure is normalized. Put $E_t(y)=e^{-tV_P(y)/(2h)}$. Equations (6) and (9) identify the positive deficit as

$$
\boxed{
\mathcal D_0=
\frac12\int_{\Omega^2}
\left\|
\mathcal K_{t/2}^P(x,y)E_t(y)
-E_t(x)\mathcal K_{t/2}^P(x,y)
\right\|_{\rm HS(P\mathcal F_N)}^2\,dx\,dy.
}
\tag{10}
$$

There is also an exact positive formula for the two-slice upper certificate:

$$
\boxed{
Z_2(t)=\int_{\Omega^2}
\left\|
E_t(x)^{1/2}\mathcal K_{t/2}^P(x,y)E_t(y)^{1/2}
\right\|_{\rm HS(P\mathcal F_N)}^2\,dx\,dy.
}
\tag{11}
$$

Indeed this is the squared Hilbert--Schmidt norm of $Y^{1/2}XY^{1/2}$. The two actual matrix exponentials and the gauge-averaged kernel remain in one endpoint expression. In particular, expanding the square does not authorize replacing its two gauge integrals by independent suppression factors.

## A native Lipschitz budget on a nonconvex domain

For the explicit error estimate, suppose

$$
\Omega\subset
\left\{y:|y|\le R,\quad
\tau(y):=\left\|\sum_i y_i^2\right\|_{\rm op}^{1/2}
\le M/\sqrt N\right\},
\qquad M,R>0.
\tag{12}
$$

The containing set in (12) is convex: $\tau$ is the operator norm of the matrix row $(y_1,\ldots,y_9)$. The domain $\Omega$ itself need not be convex.

The actual quartic normalization and its derivative are

$$
U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad
(\nabla U(y))_k=
\frac dN\sum_j[y_j,[y_j,y_k]].
\tag{13}
$$

The commutator operator has norm at most $4\tau(y)^2$, so the gradient norm on the containing set is at most $4dM^2R/N^2\le4M^2R$. The accepted linear-field bound gives $\|\Phi_P(y)-\Phi_P(z)\|\le4\sqrt2|y-z|$. Integrate the derivative along the straight segment in the convex containing set, even when that segment leaves $\Omega$. It follows that

$$
\boxed{
\|B(y)-B(z)\|\le L_B|y-z|,
\qquad L_B:=8d(M^2R+\sqrt2),
\qquad
B(y)\succeq-b_-I,\quad b_-:=8\sqrt2\,dR.
}
\tag{14}
$$

The lower bound uses $U\ge0$ and remains valid after the proper compression. A sharper known Lipschitz or lower-potential bound may replace these explicit constants.

## Killed bridges and a quantified trace limit

Use free Brownian motion with generator $h\Delta$ and impose the ordinary indicator that its whole path stays in $\Omega$. For a fixed path, let $F(t,0)$ be the chronological solution driven by $-B(X_s)$. Let $F_m(t,0)$ use the piecewise constant right-endpoint samples at the uniform mesh $\delta=t/m$.

On surviving paths, all sampled and intermediate positions are in the set (12). Duhamel's formula for these finite-dimensional evolutions and (14) give

$$
\|F_m(t,0)-F(t,0)\|
\le e^{tb_-}L_B
\sum_{j=1}^m
\int_{(j-1)\delta}^{j\delta}
|X_s-X_{j\delta}|\,ds.
\tag{15}
$$

This uses only operator norms. A chronological product, or its trace with a gauge unitary, need not be positive.

The physical trace introduces bridges between $x$ and $gx$, with one unitary $U_g^P$ in the fiber trace. For a free bridge between arbitrary endpoints $x,z$, its increment over a time separation $u$ has affine mean of norm $u|z-x|/t$ and covariance $2hu(1-u/t)I_n$. Since $nh=9$, integration over the mesh gives

$$
\begin{aligned}
\mathbb E_{x\to z}
\sum_{j=1}^m\int_{(j-1)\delta}^{j\delta}
|X_s-X_{j\delta}|\,ds
&\le\frac{|z-x|t}{2m}
+\frac{2\sqrt2\,t^{3/2}}{\sqrt m},\\
|gx-x|\le2R
\quad&\Longrightarrow\quad
\text{the first term is at most }Rt/m.
\end{aligned}
\tag{16}
$$

The nonzero drift term is necessary for this bound on a gauge-projected trace. An ordinary diagonal bridge with identical endpoints has zero affine drift instead.

The killed indicator is retained in both the exact and discrete heat representations. In estimating the nonnegative error bound in (15), it can be dropped after the Lipschitz estimate has been established on surviving paths. This is why no convexity of the actual domain is needed.

For completeness, the bounded-potential bridge formula here identifies the actual heat rather than a formal path integral. Expand the chronological solution in its absolutely convergent Dyson series. Scalar killed-kernel composition identifies each term with the corresponding bounded-perturbation Duhamel term for $A+B$. Similarly, multiplying the exact Dirichlet kinetic kernels between mesh points gives the same killed bridge with the Euler product $F_m$. Cyclicity identifies its integrated trace with $Z_m$. The gauge projection inserts one unitary and commutes with both operators. Thus the ordinary killed indicator is common to both formulas, including on an irregular open domain in the Dirichlet form realization.

The free kernel is bounded by $(4\pi ht)^{-n/2}$, and the absolute fiber trace with a gauge unitary is at most $r_P$ times the operator norm. Equations (15)--(16) therefore prove

$$
\boxed{
\begin{gathered}
0\le Z_m(t)-Z(t)\le\mathcal E_m(t),\\
\mathcal E_m(t)=
r_P\,\operatorname{Vol}(\Omega)\,
(4\pi ht)^{-9d/2}
e^{8\sqrt2\,tdR}\,L_B
\left(\frac{Rt}{m}
+\frac{2\sqrt2\,t^{3/2}}{\sqrt m}\right).
\end{gathered}
}
\tag{17}
$$

The absolute estimate and its limit are first proved without a sign assumption; combining that limit with the dyadic comparison establishes the nonnegative left side. This also completes the proof of (3).

The corresponding certified interval is

$$
\max\{0,Z_m-\mathcal E_m\}\le Z\le Z_m.
\tag{18}
$$

Its lower side comes from an explicit approximation error, not from a lower bound on a Golden--Thompson majorant.

## The slice cost is explicit

Let

$$
\mathcal A_N(t)=
r_P\,\operatorname{Vol}(\Omega)\,
(4\pi ht)^{-9d/2}
e^{8\sqrt2\,tdR}L_B.
\tag{19}
$$

An absolute error at most $\varepsilon_{\rm tr}>0$ is guaranteed, for example, by

$$
m\ge
\max\left\{
\frac{2\mathcal A_N(t)Rt}{\varepsilon_{\rm tr}},
\frac{32\mathcal A_N(t)^2t^3}{\varepsilon_{\rm tr}^2}
\right\}.
\tag{20}
$$

One can take the next dyadic integer. This is a sufficient bound and is not asserted to be an intrinsic minimum number of slices.

To display its rank cost, use $r_P\le256^d$ and $\operatorname{Vol}\Omega\le\operatorname{Vol}B_{9d}(R)$. For fixed $t,M,R>0$ and any integer sequence $m_N\ge1$, Stirling's formula gives

$$
\limsup_{N\to\infty}
\left[
\frac1d\log\mathcal E_{m_N}(t)
+\frac{\log m_N}{2d}
\right]
\le
\log256+\frac92\log\frac{eR^2}{18t}
+8\sqrt2\,tR.
\tag{21}
$$

Thus the general-purpose error estimate can require exponentially many slices for absolute accuracy at growing rank. No rapid rank-uniform convergence is inferred. A better source-specific kernel, retained fermion dimension or negative-potential bound could improve that cost, but has not been inserted without proof.

The operator identities and dyadic monotonicity also hold with a scalar harmonic Dirichlet reference: replace $A$ by $A+\omega^2|y|^2/h$ and $B$ by $B-\omega^2|y|^2/h$. Their sum is unchanged. For each fixed rank and reference, boundedness on $\Omega$ gives the same convergence argument with the corresponding scalar killing weight and adjusted constants. Formula (17), as displayed, is the free-kinetic version; it is not claimed unchanged under that replacement.

## Remaining interface

Equations (7), (10)--(11) and (17) give actual proper-compressed Dirichlet heat certificates with chronological information. They retain the original kinetic scale, scalar potential, gauge constraint, boundary killing and compressed field. A source count may use these traces in its ordinary spectral estimate, but the commutator deficit or a finite-slice value must still be bounded strongly enough on its actual target domain.

The Brownian construction does not replace the quartic action by its free-bridge mean, and it does not turn a chronological matrix trace into a classical density. The exact positive endpoint formulas are consequences of global operator factorization. They leave open the quantitative deficit needed to overcome the previously established static comparison floors.

## Provenance

The unit entry was reread in full and the relevant batch-95 state was inspected. The accepted own-unit inputs are the original Dirichlet realization, native normalization and complete linear-field bound. The imported trace inequality is precisely (4), checked in Audenaert's arXiv:math/0701129v2, Theorem 1, at the fixed version linked above. Its use on the physical space, the exact first deficit, endpoint kernels, native Lipschitz constants, killed-bridge trace estimate and explicit slice cost are given here. No pathwise matrix positivity is imported.

The Markdown style skill remains applied. Work is confined to this research unit and temporary files. No AGENTS2.md, other research unit, forum, shared metadata edit or commit is part of this focused derivation.
