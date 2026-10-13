# Approximate radial variance transport

The thirty-eighth-batch [full-image estimate](core-full-image.md) gives strong angular graph bounds for the complete defect, $O(h^{7/12})$ full second angular images and full Hamiltonian residual, and $\mathcal E[f\phi]=O(h^{3/2})$ for the uncompressed Yukawa image at the mass scale. The last estimate lies below $h$ but above the original energy window. Separate centered coefficient norms and the scalar-potential image remain open.

## Result

The thirty-fifth-batch [radial-equation estimate](core-radial-equation.md) strengthens the bounds below on the entire retained low spectral subspace. Its positive-matrix $H^2$ identity gives $\|h\mathbf q'\|\le C(\varepsilon+h)\|\phi\|$ for the complete sixteen-charge defect, including every outgoing column. At $\varepsilon\asymp h^{5/3}$, the squared derivative is $O(h^2)=o(\varepsilon)$ and the complete pointwise defect and variance are $O(N^{-5/3})$ for normalized vectors. This uses the spectral equation; the present low-form estimates retain their broader scope. No variance gap, angular dimension bound or radial level count follows.

The actual sixteen-charge curvature relation gives a quantitative replacement for the smooth-kernel hypothesis in [Full radial variance and its moving kernel](core-radial-variance.md). It applies to the fixed common angular projection from the [joint radial reduction](core-joint-radial-transport.md), including every outgoing charge column.

Let $\mathcal D$ be the retained centered drift row map, $S=\mathcal D^*\mathcal D$ its variance, $\overline m$ the retained mean, and $J$ the complete retained variance, including outgoing energy. On the fixed natural-radius interval and with $h=d^{-1}$, the actual matrices satisfy

$$
\boxed{\begin{aligned}
(h\mathcal D'+\mathcal D\overline m)^*
(h\mathcal D'+\mathcal D\overline m)&\le C J,\\
-CJ\ \le\ hS'+\{\overline m,S\}&\le CJ.
\end{aligned}}
\tag{1}
$$

The constant is independent of rank and angular dimension. These are inequalities for every retained angular vector, without a regularity assumption on a variance kernel, a positive gap, or a radial eigenvector premise.

For every normalized retained radial Dirichlet vector of normalized energy at most $\varepsilon$, they imply

$$
\boxed{\begin{aligned}
\|\mathcal D\phi\|_{L^2}^2+
\|h\partial_x(\mathcal D\phi)\|_{L^2}^2&\le C\varepsilon,\\
\sup_x\langle\phi(x),S(x)\phi(x)\rangle&\le C\varepsilon/h.
\end{aligned}}
\tag{2}
$$

The outgoing array has a weaker but still vanishing pointwise bound. Together these give

$$
\boxed{\quad
\sup_x\langle\phi(x),J(x)\phi(x)\rangle
\le C\left(\frac\varepsilon h+
\frac{\sqrt{\varepsilon(\varepsilon+h)}}h\right).
\quad}
\tag{3}
$$

At the massive-window energy $\varepsilon=b/(dN^{4/3})$, the retained centered bound in (2) is $O(N^{-4/3})$ and the complete bound in (3) is $O(N^{-2/3})$. These are absolute densities for a radially normalized vector; no division by its norm at an individual radius is made.

The same-charge Yukawa identity also controls a previously unbounded angular composition. For every such low-form vector the full, uncompressed scalar potential satisfies

$$
\left\|\frac dN v\phi\right\|_{L^2(I;\mathcal H_{\rm ang})}\le C,
\qquad
\int_I\langle\phi,v^2\phi\rangle\,dx\le C\left(\frac Nd\right)^2.
\tag{3a}
$$

Thus the complete second potential moment is of order $N^{-2}$, improving the order $N^{-1}$ bound obtainable from (5) and the uniform maximum of $v$ alone. This estimate is for actual low retained radial vectors; no such bound is claimed for every vector in the angular range of $P$.

The estimate preserves the small first-order defect in its natural derivative norm. It does not separate the centered kinetic and potential rows or bound the 256th radial level. The derivation is part of the thirty-fourth batch and is pending independent review.

## Actual retained system

Put

$$
d=N^2-1,\qquad \mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
I=[\rho_-,\rho]\subset(0,\infty),\qquad h=d^{-1}.
\tag{4}
$$

Let $P$ be the actual fixed common projection from the joint reduction. Its ordinary angular degrees are at most $C_I d$, and

$$
PvP\le C_I(N/d)P.
\tag{5}
$$

Write $P^\perp=I-P$. Before angular compression the naturally scaled drift is

$$
K_\alpha(x)=\frac{A_\alpha}{dx}
+\sqrt{\frac dN}\,x^2B_\alpha.
\tag{6}
$$

Define retained matrices and full outgoing columns by

$$
m_\alpha=PK_\alpha P,\qquad
l_\alpha=P^\perp K_\alpha P,\qquad
\overline m=\frac1{16}\sum_\alpha m_\alpha,
\qquad c_\alpha=m_\alpha-\overline m.
\tag{7}
$$

Use row maps with the normalization

$$
\mathcal D u=\frac14(c_\alpha u)_{\alpha=1}^{16},\qquad
\mathcal L u=\frac14(l_\alpha u)_{\alpha=1}^{16},\qquad
S=\mathcal D^*\mathcal D,\qquad
G=\mathcal L^*\mathcal L,\qquad J=S+G.
\tag{8}
$$

For $\phi=P\phi\in H^1_0(I;\operatorname{Ran}P)$, the exact normalized form is

$$
\begin{aligned}
\mathcal E[\phi]
&=\frac1{16}\sum_\alpha
\|(h\partial_x-K_\alpha)\phi\|_{L^2}^2\\
&=\|(h\partial_x-\overline m)\phi\|_{L^2}^2
+\|\mathcal D\phi\|_{L^2}^2
+\|\mathcal L\phi\|_{L^2}^2.
\end{aligned}
\tag{9}
$$

The physical Hamiltonian form is $d^2\mathcal E/(2\mathfrak s_N^2)$. Thus physical energy at most $b/(2N)$ corresponds exactly to

$$
\mathcal E[\phi]\le\varepsilon\|\phi\|^2,
\qquad \varepsilon=\frac b{dN^{4/3}},\qquad
\varepsilon/h=\frac b{N^{4/3}}.
\tag{10}
$$

All matrices in (7), all outgoing columns, and each fixed number of their $x$ derivatives have rank-independent bounds. A further actual column bound needed below is

$$
T_{\alpha\beta}=C_\alpha K_\beta C_\alpha,
\qquad \|T_{\alpha\beta}P\|\le C_I.
\tag{11}
$$

Indeed $C_\alpha$ is a linear angular multiplier, so $C_\alpha P$ has degree at most $C_I d+1$. This controls $A_\beta C_\alpha P/d$. Since $v$ is scalar and $B_\beta^2=2v$,

$$
\|B_\beta C_\alpha P\|^2
=\|2PC_\alpha vC_\alpha P\|
=\|2PvP\|\le C_I N/d.
\tag{12}
$$

This proves the full-column bound (11), including its outgoing part. No uniform boundedness of the full angular $K_\alpha$ on arbitrary angular vectors is asserted.

## Relative transport inequality

For $\alpha\ne\beta$, set

$$
\begin{gathered}
D_{\alpha\beta}=K_\alpha-K_\beta,\qquad
s_{\alpha\beta}=m_\alpha-m_\beta,\qquad
L_{\alpha\beta}=l_\alpha-l_\beta,\\
t_{\alpha\beta}=PT_{\alpha\beta}P,\qquad
t^\perp_{\alpha\beta}=P^\perp T_{\alpha\beta}P.
\end{gathered}
\tag{13}
$$

The scaled actual curvature identity is

$$
(h\partial_x-T_{\alpha\beta})D_{\alpha\beta}
=D_{\alpha\beta}(h\partial_x-K_\beta).
\tag{14}
$$

Equating the zero-order coefficients and compressing with the fixed $P$ gives

$$
h s_{\alpha\beta}'
=t_{\alpha\beta}s_{\alpha\beta}
+(t^\perp_{\alpha\beta})^*L_{\alpha\beta}
-s_{\alpha\beta}m_\beta
-L_{\alpha\beta}^*l_\beta.
\tag{15}
$$

Consequently

$$
\boxed{\begin{aligned}
h s_{\alpha\beta}'+s_{\alpha\beta}\overline m
={}&t_{\alpha\beta}s_{\alpha\beta}
-s_{\alpha\beta}c_\beta\\
&+(t^\perp_{\alpha\beta})^*L_{\alpha\beta}
-L_{\alpha\beta}^*l_\beta.
\end{aligned}}
\tag{16}
$$

Every coefficient multiplying a constraint row on the right has bounded norm. For every $u\in\operatorname{Ran}P$, its squared norm is therefore bounded by a constant times

$$
\|s_{\alpha\beta}u\|^2+\|c_\beta u\|^2
+\|L_{\alpha\beta}u\|^2+\|l_\beta u\|^2.
\tag{17}
$$

Use $c_\alpha=16^{-1}\sum_\beta s_{\alpha\beta}$, and sum over the fixed sixteen charge labels. The right sides of (17) are bounded by $C\langle u,Ju\rangle$. With

$$
\mathcal R=h\mathcal D'+\mathcal D\overline m,
\tag{18}
$$

this proves $\mathcal R^*\mathcal R\le CJ$, the first assertion of (1). Since $S=\mathcal D^*\mathcal D$,

$$
hS'+\{\overline m,S\}
=\mathcal R^*\mathcal D+\mathcal D^*\mathcal R.
\tag{19}
$$

For every $u$, Cauchy--Schwarz and $S\le J$ bound the absolute value of the form of (19) by $C\langle u,Ju\rangle$. This proves the second assertion of (1).

The two outgoing terms in (16) are necessary. Removing them would replace $J$ by $S$ without justification and would impose an incorrect curvature relation on the compressed charges.

## Radial defect bound

Put $f=(h\partial_x-\overline m)\phi$. The exact identity

$$
h\partial_x(\mathcal D\phi)
=\mathcal R\phi+\mathcal D f
\tag{20}
$$

and (1), (9) give

$$
\|h\partial_x(\mathcal D\phi)\|_{L^2}
\le C\left(\|J^{1/2}\phi\|_{L^2}+\|f\|_{L^2}\right)
\le C\sqrt{\mathcal E[\phi]}.
\tag{21}
$$

This estimate never differentiates the small charge error. It is uniform over an entire low-form subspace and therefore introduces no factor proportional to its dimension.

For a normalized vector with $\mathcal E\le\varepsilon$, equation (9) also gives $\|\mathcal D\phi\|_{L^2}^2\le\varepsilon$. The row vector $\mathcal D\phi$ has zero endpoint traces. The Hilbert-valued one-dimensional inequality

$$
\|w(x)\|^2
\le2\|w\|_{L^2}\|w'\|_{L^2},\qquad w\in H^1_0(I),
\tag{22}
$$

proves (2).

For comparison, the individual projected pair defect $d_{\alpha\beta}=s_{\alpha\beta}\phi$ satisfies the exact equation

$$
\begin{aligned}
(h\partial_x-t_{\alpha\beta})d_{\alpha\beta}
={}&s_{\alpha\beta}f_\beta
+(t^\perp_{\alpha\beta})^*z_{\alpha\beta}
-L_{\alpha\beta}^*g_\beta,\\
f_\beta&=(h\partial_x-m_\beta)\phi,\qquad
g_\beta=l_\beta\phi,\qquad
z_{\alpha\beta}=L_{\alpha\beta}\phi.
\end{aligned}
\tag{23}
$$

This was derived in the companion [projected defect calculation](core-defect-transport.md). Equation (16) gives its relative operator form and makes the quantitative relation to the moving-kernel identity explicit.

## Outgoing control

The bounded derivative of the retained mean yields a separate useful estimate. Integration by parts at the Dirichlet endpoints gives

$$
\begin{aligned}
\|h\phi'\|_{L^2}^2+\|\overline m\phi\|_{L^2}^2
&=\|(h\partial_x-\overline m)\phi\|_{L^2}^2
-h\int_I\langle\phi,\overline m'\phi\rangle\,dx\\
&\le\varepsilon+Ch.
\end{aligned}
\tag{24}
$$

Since $\mathcal L$ and $\mathcal L'$ are uniformly bounded,

$$
\|h\partial_x(\mathcal L\phi)\|_{L^2}
\le C\sqrt{\varepsilon+h},
\qquad
\|\mathcal L\phi\|_{L^2}\le\sqrt\varepsilon.
\tag{25}
$$

Its endpoint trace is zero as well. Applying (22) to $\mathcal L\phi$ proves

$$
\sup_x\langle\phi(x),G(x)\phi(x)\rangle
\le\frac C h\sqrt{\varepsilon(\varepsilon+h)}.
\tag{26}
$$

Adding (2) gives the complete bound (3). This argument controls the outgoing mean along with the outgoing centered rows; it does not silently discard either component.

## Second potential moment

Introduce angular operators independent of $x$,

$$
a_\alpha=A_\alpha/d,\qquad
b_\alpha=\sqrt{d/N}\,B_\alpha,\qquad
V=(d/N)v,
\qquad b_\alpha^2=2V.
\tag{26a}
$$

Here $V$ is full scalar multiplication, not its compression $PVP$. The actual same-charge identity $\{A_\alpha+1,B_\alpha\}=2F$ becomes

$$
\{a_\alpha,b_\alpha\}
=\frac{2\sqrt{d/N}}d F-2h b_\alpha.
\tag{26b}
$$

The first term has uniformly bounded norm because $\|F\|\le4\sqrt{2Nd}$. The full column $b_\alpha P$ is uniformly bounded by (5). It has ordinary degrees at most three above the upper degree of $P$, so $a_\alpha b_\alpha P$ is uniformly bounded as well. Applying (26b) gives

$$
\boxed{\quad
\|b_\alpha a_\alpha P\|\le C,
\qquad
\|\sqrt V\,a_\alpha P\|\le C.
\quad}
\tag{26c}
$$

The identity $\|b_\alpha u\|^2=2\|\sqrt V\,u\|^2$ uses full scalar multiplication, so no outgoing part is omitted. It also shows $\|b_\beta a_\alpha P\|\le C$ for every pair of charge labels. Together with the degree argument, all mixed columns with one $a$ and one $b$ are bounded uniformly. This does not yet control $b_\alpha^2P$ on the whole angular range.

For a radial vector with $\|\phi\|=1$ and $\mathcal E[\phi]\le\varepsilon$, expanding the full charge squares in (9) yields

$$
\|h\phi'\|_{L^2}^2+
\frac1{16}\sum_\alpha\|K_\alpha\phi\|_{L^2}^2
=\mathcal E[\phi]
-h\int_I\langle\phi,\overline m'\phi\rangle\,dx
\le\varepsilon+Ch.
\tag{26d}
$$

Since $K_\alpha=a_\alpha/x+x^2b_\alpha$,

$$
b_\alpha^2\phi
=x^{-2}b_\alpha K_\alpha\phi
-x^{-3}b_\alpha a_\alpha\phi.
\tag{26e}
$$

The unit-sphere bound $v\le4/9$ gives $\|b_\alpha\|\le C\sqrt{d/N}$ on the full angular space. Combining this with (26c)--(26e) and $b_\alpha^2=2V$ proves the explicit estimate

$$
\boxed{\quad
\|V\phi\|_{L^2}
\le C\left[1+\sqrt{\frac dN(\varepsilon+h)}\right].
\quad}
\tag{26f}
$$

At (10), the expression under this square root is $O(N^{-1})$, proving (3a). Every composition here is legitimate on the finite smooth angular range and its degree-three enlargement, followed by density in the radial form domain. No invariance of $P$ under $B_\alpha$ or $v$ is used.

## Full angular weak form

A quantitative full-angular transport statement also survives without treating the full $K_\alpha$ as bounded. Define the scaled physical angular graph norm

$$
\|u\|_{\mathcal G_N}^2
=\|u\|^2+d^{-2}\|\nabla_Su\|^2
+\frac dN\|\sqrt v\,u\|^2.
\tag{27}
$$

The actual identities $A_\alpha^2-A_\alpha=-\Delta_S+a(a-1)$ and $B_\alpha^2=2v$ imply $\|K_\alpha u\|\le C\|u\|_{\mathcal G_N}$. The linear Clifford multiplier satisfies

$$
\|\nabla_S(C_\alpha u)\|
\le\|\nabla_Su\|+\sqrt{9d-1}\,\|u\|,
\tag{28}
$$

and commutes with $v$. Hence $T_{\alpha\beta}$ and $D_{\alpha\beta}$ have the same graph-norm bound. Pairing (14) against graph-norm tests gives

$$
\boxed{\begin{aligned}
\|D_{\alpha\beta}\phi\|_{L^2(I;\mathcal H_{\rm ang})}
&\le C\sqrt\varepsilon,\\
\|h\partial_x(D_{\alpha\beta}\phi)\|_{L^2(I;\mathcal G_N^*)}
&\le C\sqrt\varepsilon.
\end{aligned}}
\tag{29}
$$

The full proof and the domain passage are recorded in the companion calculation. All angular vectors originating in $P$ have finite degree support, and the common-space bounds embed $\operatorname{Ran}P$ in $\mathcal G_N$ with uniform norm. The dual norm in (29) explicitly retains the angular derivative and potential weight needed for the full outgoing transport.

## Remaining count

Equations (1) and (20) are a quantitative compatibility law for approximate constraints in the actual retained system. They require neither a differentiable projection onto a full kernel nor a spectral gap above it. They control the retained transport error at the same $L^2$ order as the original charge defect.

They do not imply slow motion on the fixed radial interval: the ordinary derivative in (21) is bounded by $C\sqrt\varepsilon/h=O(N^{1/3})$ at the stated massive-window scale. A direct Gronwall estimate for (23) can still cost $\exp(C|I|/h)$, because its drift is self-adjoint rather than skew-adjoint. The signed relation in (1) supplies no positive lower bound for $S$ or $J$.

The bounds therefore do not yet limit the dimension of the instantaneous small-variance space, establish a uniform radial boundary observation, or count low radial modes. Any use of an instantaneous angular projection must also respect that (2)--(3) are absolute bounds at each radius, not bounds for a normalized angular profile where radial mass may be small. The remaining problem is to combine this actual transport control with additional information on the mean drift, the approximate-constraint multiplicity, or radial boundary behavior. The original positive point-spectrum accumulation question remains unresolved.
