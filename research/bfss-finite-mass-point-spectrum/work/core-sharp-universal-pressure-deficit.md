# Sharp universal averaged pressure deficit

## Result

The [universal fractional determinant theorem](core-universal-fractional-determinant.md) discarded two positive remainders when passing from its gamma channel to the actual bosonic matrix. Keeping both improves its quantitative coefficient to the exact small-parameter value. For every Hermitian nine-tuple, use

$$
\begin{gathered}
A=\sum_{i=1}^9\gamma_i\otimes D_i,\qquad B=A^2,\qquad K=\|A\|,\\
\Lambda=\sum_iD_i^2,\qquad X_{ij}=D_iD_j,\qquad
M_{ij}=\delta_{ij}\Lambda-D_jD_i,\qquad H=M+X=Q(B),\\
\mathcal C=\sum_{i<j}\|[D_i,D_j]\|_{\mathrm{HS}}^2.
\end{gathered}
\tag{1}
$$

Then

$$
\boxed{
\Delta(u):=\log\det(I+uM)-\frac12\log\det(I+uB)
\ge\frac{4u^2\mathcal C}{(1+uK^2)^2},\qquad u\ge0.
}
\tag{2}
$$

The number four cannot be increased in a bound with the same denominator valid for every $u$: for every fixed noncommuting tuple, $\Delta(u)=4\mathcal C u^2+O(u^3)$ as $u\downarrow0$. This is optimality of this uniform coefficient, not equality in (2) at positive $u$.

The pressure and zero-point consequences improve the former coefficient $7/9$ to one:

$$
\boxed{
\begin{gathered}
\mathcal P_c:=\frac12\operatorname{Tr}\log\cosh(c|A|)
-\operatorname{Tr}\log\cosh(c\sqrt M)
\le-c^4f_0(cK)\mathcal C,\\
\operatorname{Tr}\sqrt M-\frac12\operatorname{Tr}|A|
\ge\frac{\mathcal C}{K^3}\quad(K>0),\\
f_0(x)=\frac{\tanh x-x\operatorname{sech}^2x}{x^3},\qquad f_0(0)=\frac23.
\end{gathered}
}
\tag{3}
$$

All color kernels are retained. The result applies to every actual BFSS adjoint tuple. It does not assert comparison for arbitrary scalar concave functions or physical spectral exclusion. This batch-79 derivation is pending independent review.

## Trace identity

The accepted normalized gamma channel has

$$
Q(B)=H,\qquad Q^*(X)=\frac1{16}B,
\qquad \operatorname{Tr}Q(Z)=\frac9{16}\operatorname{Tr}Z,
\qquad 0\le X\le H\le K^2I.
\tag{4}
$$

The second identity follows directly by inserting $X_{ij}=D_iD_j$ into $Q^*(X)=16^{-1}\sum_{ij}\gamma_i\gamma_jX_{ij}$. All traces in this note are unnormalized. Write $n$ for the color dimension. The Clifford and block traces give

$$
\begin{gathered}
\operatorname{Tr}B^2=16\operatorname{Tr}\Lambda^2+16\mathcal C,
\qquad \operatorname{Tr}H^2=9\operatorname{Tr}\Lambda^2+2\mathcal C,\\
\operatorname{Tr}X^2=\operatorname{Tr}\Lambda^2,
\qquad \operatorname{Tr}HX=\operatorname{Tr}\Lambda^2+\mathcal C,\\
\boxed{\operatorname{Tr}MX=\mathcal C},\qquad
\operatorname{Tr}M^2=8\operatorname{Tr}\Lambda^2.
\end{gathered}
\tag{5}
$$

For the mixed identity, $H_{ij}=\delta_{ij}\Lambda+[D_i,D_j]$. Pairing the terms $i,j$ and $j,i$ in $\sum_{ij}\operatorname{Tr}[D_i,D_j]D_jD_i$ gives $-\operatorname{Tr}[D_i,D_j]^2$ once for each unordered pair, hence $\mathcal C$. The other last-line identities follow from $M=H-X$.

## Weighted inverse-Jensen remainder

For $t>0$, set

$$
R(t)=Q((B+tI)^{-1})-(H+tI)^{-1}\ge0,
\qquad
W(t)=\frac19\operatorname{Tr}H(H+tI)^{-1}
-\operatorname{Tr}X(H+tI)^{-1}.
\tag{6}
$$

Inverse Jensen gives positivity of $R(t)$. The exact, stronger form of the weighted resolvent comparison is

$$
\boxed{W(t)=\operatorname{Tr}\left(X+\frac t9I\right)R(t).}
\tag{7}
$$

Indeed, (4) implies

$$
\operatorname{Tr}\left(X+\frac t9I\right)Q((B+tI)^{-1})
=\frac1{16}\operatorname{Tr}(B+tI)(B+tI)^{-1}=n.
\tag{8}
$$

Subtracting its $(H+tI)^{-1}$ counterpart and using $\operatorname{Tr}H(H+tI)^{-1}=9n-t\operatorname{Tr}(H+tI)^{-1}$ proves (7).

The scalar function $g_t(s)=(s+t)^{-1}$ has $g_t''(s)\ge2/(K^2+t)^3$ on $[0,K^2]$. Scalar Jensen in each eigenvector of $H=Q(B)$, followed by the trace identity in (4), therefore gives

$$
\begin{aligned}
\operatorname{Tr}R(t)
&\ge\frac{\operatorname{Tr}[Q(B^2)-H^2]}{(K^2+t)^3}
=\frac{7\mathcal C}{(K^2+t)^3},\\
&\boxed{W(t)\ge\frac{7t\mathcal C}{9(K^2+t)^3}.}
\end{aligned}
\tag{9}
$$

The last inequality uses $X\ge0$ and $R(t)\ge0$ in (7). It does not assume that these two matrices commute. The scalar Jensen step applies to the convex function $g_t(s)-s^2/(K^2+t)^3$; no operator convexity of that adjusted function is needed.

For $f_u(s)=\log(1+us)$, $u>0$, integrate (9) against $dt/t$ over $[1/u,\infty)$. The positive Stieltjes formula from the universal theorem gives

$$
\begin{aligned}
\frac19\operatorname{Tr}f_u(H)
-\operatorname{Tr}f_u(H)H^{-1}X
&=\int_{1/u}^{\infty}W(t)\,\frac{dt}{t}\\
&\ge\frac{7\mathcal C}{18(K^2+1/u)^2}
=\frac7{18}k_u\mathcal C,\\
k_u&=\frac{u^2}{(1+uK^2)^2}.
\end{aligned}
\tag{10}
$$

Here and below $H^{-1}$ means its support inverse. Because $X$ vanishes on $\ker H$, the displayed products and integrals are well-defined there by zero extension.

## Compression-Jensen remainder

On the support of $H$, put

$$
Z=H^{-1/2}XH^{-1/2},\qquad C_0=(I-Z)^{1/2}.
\tag{11}
$$

The nonzero spectra of $M=H^{1/2}C_0^2H^{1/2}$ and $C_0HC_0$ agree. Apply scalar concavity to $f_u(s)+k_us^2/2$ using the isometry with components $C_0$ and $Z^{1/2}$ and the input $\operatorname{diag}(H,0)$. Taking its output trace yields

$$
\begin{aligned}
\operatorname{Tr}f_u(M)
-\operatorname{Tr}C_0f_u(H)C_0
&\ge\frac{k_u}{2}
\left(\operatorname{Tr}C_0H^2C_0
-\operatorname{Tr}(C_0HC_0)^2\right)\\
&=\frac{k_u}{2}\left(\operatorname{Tr}HX-\operatorname{Tr}X^2\right)
=\frac12k_u\mathcal C.
\end{aligned}
\tag{12}
$$

For clarity, scalar Jensen suffices here: in each eigenvector of the compressed input, the squared matrix elements of the isometry define a probability distribution on the spectrum of $\operatorname{diag}(H,0)$. Summing the resulting scalar inequalities gives (12). The matrix entries $C_0$ and $H$ need not commute. The quadratic trace difference follows by substituting $C_0^2=I-Z$ and cycling the trace.

Combining (10), (12), and $\operatorname{Tr}C_0f_u(H)C_0=\operatorname{Tr}f_u(H)-\operatorname{Tr}f_u(H)H^{-1}X$ proves the strengthened fractional bridge for this actual Gram matrix:

$$
\boxed{
\operatorname{Tr}f_u(M)-\frac89\operatorname{Tr}f_u(H)
\ge\left(\frac12+\frac7{18}\right)k_u\mathcal C
=\frac89k_u\mathcal C.
}
\tag{13}
$$

This strengthened quantitative statement uses the Hermitian Gram structure in (4)–(5). The earlier nonquantitative fractional comparison continues to apply to arbitrary positive $X$.

## Assembly and sharp coefficient

The same scalar strong-concavity argument for the gamma channel, already proved in the universal theorem, is

$$
\operatorname{Tr}f_u(H)-\frac9{16}\operatorname{Tr}f_u(B)
\ge\frac72k_u\mathcal C.
\tag{14}
$$

Add (13) to $8/9$ times (14). The coefficients are $8/9+28/9=4$, proving (2). The first trace moments satisfy $\operatorname{Tr}M=\operatorname{Tr}B/2$, while (5) gives $\operatorname{Tr}B^2/2-\operatorname{Tr}M^2=8\mathcal C$. The logarithmic Taylor expansion consequently has leading term $4\mathcal C u^2$, proving the coefficient claim.

The positive cosh product and the convergent derivative identity from the universal theorem are

$$
\log\cosh(c\sqrt s)=\sum_{j\ge0}\log(1+u_js),\qquad
u_j=\frac{4c^2}{\pi^2(2j+1)^2},\qquad
\sum_{j\ge0}\frac{u_j^2}{(1+u_jK^2)^2}=\frac{c^4}{4}f_0(cK).
\tag{15}
$$

Summing (2) gives the first estimate in (3); dividing by $c$ and taking $c\to\infty$ gives the second. If $K=0$, all $D_i$ and all deficits vanish, so no division by zero is required.

## Actual native normalization

Use the notation of the [actual pressure-heat interface](core-universal-pressure-heat-interface.md): $d_N=N^2-1$, $\beta=td_N$, $c=t\sqrt{d_N/N}$, and $\tau(y)\le M_0/\sqrt N$. Its exact adjoint identities and cap give

$$
\mathcal C=\frac{4N^2}{d_N}U(y),\qquad K\le\frac{6M_0}{\sqrt N},
\qquad
\boxed{\frac{\mathcal P_c(y)}{d_N}
\le-4t^4f_0(6tM_0)U(y).}
\tag{16}
$$

The last inequality uses that $f_0$ is decreasing, as follows from its positive resolvent series in (15), and $cK\le6tM_0$. Every affine, stiffness, quartic, source and localization term in the actual heat interface remains present. Its particular small-ball assembly obstruction persists with the improved coefficient: the linear upper bound on the certified pressure gain becomes $tU_{\max}/(54M_0^3)$, and its Fisher term still diverges as the window radius tends to zero. The present result strengthens the available local gain; it supplies no new localization map or bound on the actual heat from below.

## Positive Stieltjes function

The same proof gives the sharp curvature coefficient for the entire positive Stieltjes class already covered by the universal theorem. For $t>0$, let $f_t(s)=s/(s+t)$. Its compression-Jensen and gamma-channel curvature is $k_t=2t/(K^2+t)^3$. Its weighted bridge remainder is exactly $W(t)$ in (6), rather than an integral of that quantity. Consequently (9) and (12) give

$$
\begin{aligned}
\operatorname{Tr}f_t(M)-\frac89\operatorname{Tr}f_t(H)
&\ge\frac{t\mathcal C}{(K^2+t)^3}
+\frac{7t\mathcal C}{9(K^2+t)^3},\\
\operatorname{Tr}f_t(H)-\frac9{16}\operatorname{Tr}f_t(B)
&\ge\frac{7t\mathcal C}{(K^2+t)^3},\\
&\boxed{\operatorname{Tr}f_t(M)-\frac12\operatorname{Tr}f_t(B)
\ge\frac{8t\mathcal C}{(K^2+t)^3}.}
\end{aligned}
\tag{17}
$$

For $K>0$, integrate (17) against a positive measure in

$$
f(s)=a s+\int_{(0,\infty)}\frac{s}{s+t}\,d\mu(t),\qquad a\ge0,
\qquad f(K^2)<\infty.
\tag{18}
$$

The linear part cancels by the first trace identity. Positive integration and differentiation at the positive point $K^2$ give

$$
\boxed{
\operatorname{Tr}f(M)-\frac12\operatorname{Tr}f(B)
\ge-4f''(K^2)\mathcal C.
}
\tag{19}
$$

The derivative is finite: $t/(K^2+t)^3\le [K^4]^{-1}K^2/(K^2+t)$, and the latter is integrable by (18). Truncation of the measure and monotone convergence justify every trace integral, including spectral zero modes. Formula (19) gives (2)–(3) directly for the logarithm, square root and log-cosh function. It is a theorem for (18), not an extension to every scalar concave function.

## A sixth-moment replacement for the operator cap

The positive remainder has an exact decomposition that also replaces the largest frequency by a commutator-weighted spectral mean. Define

$$
J_C(u)=\operatorname{Tr}f_u(M)-\operatorname{Tr}C_0f_u(H)C_0,
\qquad
J_Q(u)=\operatorname{Tr}f_u(H)-\frac9{16}\operatorname{Tr}f_u(B).
\tag{20}
$$

The inverse-resolvent representation of $J_Q$ is $J_Q(u)=\int_{1/u}^{\infty}\operatorname{Tr}R(t)\,dt$. Thus (7), (10) before estimation, and the fractional decomposition give

$$
\boxed{
\Delta(u)=J_C(u)+J_Q(u)
+\int_{1/u}^{\infty}\operatorname{Tr}X R(t)\,\frac{dt}{t}.
}
\tag{21}
$$

All three terms are nonnegative. This identity explains why the two Jensen variances, $\mathcal C$ and $7\mathcal C$, together recover the coefficient four. It also avoids using the top of the frequency spectrum to estimate these variances.

Here is the scalar estimate needed for that refinement. Let $p_{ab}\ge0$ be a finite scalar Jensen coupling, normalized in each output row, with output mean $a=\sum_b p_{ab}b$. Summing over its output rows, define

$$
V=\sum_{a,b}p_{ab}(b-a)^2>0,
\qquad
L=\frac{\sum_{a,b}p_{ab}(b-a)^2(2a+b)}{3V}
=\frac{\sum_{a,b}p_{ab}b^3-\sum_a a^3}{3V}.
\tag{22}
$$

The resolvent Jensen gap has the exact form

$$
\begin{aligned}
\sum_{a,b}\frac{p_{ab}}{t+b}-\sum_a\frac1{t+a}
&=\sum_{a,b}\frac{p_{ab}(b-a)^2}{(t+a)^2(t+b)}\\
&\ge\frac{V}{(t+L)^3},\qquad t>0.
\end{aligned}
\tag{23}
$$

For the last step use the probability measure $p_{ab}(b-a)^2/V$. The function $(a,b)\mapsto(t+a)^{-2}(t+b)^{-1}$ is convex on the nonnegative quadrant: its logarithm is convex, and the exponential preserves convexity. Jensen first replaces $a,b$ by their averages under this measure. Weighted arithmetic–geometric mean then bounds $(t+\langle a\rangle)^2(t+\langle b\rangle)$ above by $(t+L)^3$. The second identity in (22) follows by expansion and the row mean identity.

Apply (22) to the isometric compression defining $J_C$ and the unital gamma channel defining $J_Q$. Their eigenvector matrix elements give exactly such row couplings, including the zero input in the compression. Their variances and spectral means are

$$
\begin{gathered}
V_C=\mathcal C,\qquad
L_C=\frac{\operatorname{Tr}MH^2-\operatorname{Tr}M^3}{3\mathcal C}
=\frac{2\operatorname{Tr}M^2X+\operatorname{Tr}MX^2}{3\mathcal C},\\
V_Q=7\mathcal C,\qquad
L_Q=\frac{\frac9{16}\operatorname{Tr}B^3-\operatorname{Tr}H^3}{21\mathcal C},
\qquad L_*:=\frac{L_C+7L_Q}{8}.
\end{gathered}
\tag{24}
$$

These formulas are used only when $\mathcal C>0$. Both means are positive and at most $K^2$. The first numerator follows from $\operatorname{Tr}C_0H^3C_0=\operatorname{Tr}H^3-\operatorname{Tr}XH^2=\operatorname{Tr}MH^2$; the second follows from normalized trace preservation of $Q$. All products are ordinary finite-dimensional traces, so these expressions are invariant under changes of color and spin basis.

Integrate (23) from $1/u$ to infinity for each of the two Jensen gaps in (21), and then use scalar convexity of $s\mapsto(1+us)^{-2}$. The result is

$$
\boxed{
\begin{aligned}
\Delta(u)
&\ge\frac{u^2\mathcal C}{2}
\left[\frac1{(1+uL_C)^2}+\frac7{(1+uL_Q)^2}\right]\\
&\ge\frac{4u^2\mathcal C}{(1+uL_*)^2}.
\end{aligned}
}
\tag{25}
$$

More generally, for the resolvent function $f_t$, its two Jensen gaps are $t$ times their inverse gaps and the residual term is $\operatorname{Tr}XR(t)$. Applying (23), convexity of $s\mapsto(t+s)^{-3}$, and then positive integration in (18) proves

$$
\boxed{
\begin{gathered}
\operatorname{Tr}f(M)-\frac12\operatorname{Tr}f(B)
\ge-4f''(L_*)\mathcal C,\\
\mathcal P_c\le-c^4f_0(c\sqrt{L_*})\mathcal C,\qquad
\operatorname{Tr}\sqrt M-\frac12\operatorname{Tr}|A|
\ge\frac{\mathcal C}{L_*^{3/2}}.
\end{gathered}
}
\tag{26}
$$

Thus an actual scalar bound $NL_*(y)\le\ell_0$ suffices in place of the color operator cap for the pressure conclusion:

$$
\boxed{\frac{\mathcal P_c(y)}{d_N}
\le-4t^4f_0(t\sqrt{\ell_0})U(y).}
\tag{27}
$$

This follows from the same exact adjoint normalization as (16) and $d_N/N^2\le1$. A bound on this sixth-to-fourth trace ratio can tolerate isolated high frequencies; none is assumed to be controlled by the existing second- or fourth-moment packet constraints. Formula (27) is therefore an additional sufficient finite-dimensional input, not an established source observation or a new physical localization theorem.

## Provenance

The exact own-unit ENTRY was reread in full. The accepted inputs are the universal gamma-channel construction, its trace identities and its positive cosh product. The new arguments are the weighted inverse-Jensen identity (7), its integrated quantitative remainder (10), and the retained compression variance (12). Together they give the optimal coefficient for the denominator in (2). Every step is analytic; no numerical certificate, representation scan, external source or unchanged-proof rerun is a premise. The original increasing-rank exact positive point-spectrum question remains unresolved.
