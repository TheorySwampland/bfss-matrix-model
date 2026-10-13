# Projected defect transport with outgoing source

## Result

The actual sixteen-charge curvature identity gives a quantitative transport equation for the pairwise drift defects on the fixed common angular space from the [joint radial reduction](core-joint-radial-transport.md). The equation retains the outgoing columns. Its source has the same order as the first-order charge defect, with constants independent of rank and of the angular dimension.

If the normalized radial energy in that reduction is at most $\varepsilon$, the retained pairwise defects $d_{\alpha\beta}$ obey

$$
\sum_{\alpha<\beta}\left(
\|d_{\alpha\beta}\|_{L^2}^2+
\|h\partial_xd_{\alpha\beta}\|_{L^2}^2\right)
\le C\varepsilon,
\qquad h=d^{-1},\quad d=N^2-1.
\tag{1}
$$

For Dirichlet radial sections this also gives

$$
\sup_x\sum_{\alpha<\beta}\|d_{\alpha\beta}(x)\|^2
\le C\varepsilon/h.
\tag{2}
$$

At the required mass-window scale $\varepsilon=O(N^{-10/3})$, the squared pointwise bound is $O(N^{-4/3})$. The full pairwise defects satisfy a corresponding weak derivative estimate in an explicit scaled angular dual norm. No regularity of the full constraint kernel or positive variance gap is assumed.

These estimates do not bound a radial spectral multiplicity. In particular, (1) controls a semiclassical derivative and does not show slow motion on the fixed radial interval. This is a supporting thirty-fourth-batch derivation for [Approximate radial variance](core-approximate-variance.md), pending independent review.

## Notation and energy

Let $I=[\rho_-,\rho]\subset(0,\infty)$ be the fixed radial interval, and let $P$ be the actual fixed projection in the joint reduction. Write $P^\perp=I-P$. In this note $K_\alpha$ denotes the full angular column operator, before compression:

$$
K_\alpha(x)=\frac{A_\alpha}{dx}
+\frac{\mathfrak s_N^3}{d}x^2B_\alpha,
\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
\frac{\mathfrak s_N^3}{d}=\sqrt{d/N}.
\tag{3}
$$

Thus $K_\alpha=A_\alpha/(dx)+\sqrt{d/N}\,x^2B_\alpha$. Define

$$
\begin{gathered}
m_\alpha=PK_\alpha P,\qquad
l_\alpha=P^\perp K_\alpha P,\\
q_\alpha=(h\partial_x-K_\alpha)\phi,
\qquad
f_\alpha=(h\partial_x-m_\alpha)\phi,
\qquad g_\alpha=l_\alpha\phi,
\end{gathered}
\tag{4}
$$

for $\phi=P\phi\in H^1_0(I;\operatorname{Ran}P)$. The orthogonal decomposition is $q_\alpha=f_\alpha-g_\alpha$, and the exact normalized charge energy is

$$
\mathcal E[\phi]
=\frac1{16}\sum_{\alpha=1}^{16}\|q_\alpha\|_{L^2(I)}^2
=\frac1{16}\sum_\alpha
\left(\|f_\alpha\|_{L^2}^2+\|g_\alpha\|_{L^2}^2\right).
\tag{5}
$$

Take $\|\phi\|_{L^2}=1$ and $\mathcal E[\phi]\le\varepsilon$. The normalization can be removed by homogeneity. The physical Hamiltonian form is $d^2\mathcal E/(2\mathfrak s_N^2)$.

## Uniform column bound

In addition to $\|K_\alpha P\|\le C$, one needs the conjugated full column

$$
T_{\alpha\beta}=C_\alpha K_\beta C_\alpha,
\qquad \|T_{\alpha\beta}P\|\le C.
\tag{6}
$$

This bound holds for the actual common projection. The multiplier $C_\alpha$ is linear in the sphere coordinate, so $C_\alpha P$ has ordinary degrees at most one above those of $P$. The degree bound is still $O(d)$, giving $\|A_\beta C_\alpha P\|\le Cd$. Moreover $v$ is scalar, so it commutes with $C_\alpha$. Since $B_\beta^2=2v$ and $C_\alpha^2=I$,

$$
\|B_\beta C_\alpha P\|^2
=\|2PC_\alpha vC_\alpha P\|
=\|2PvP\|\le CN/d.
\tag{7}
$$

The constants in (6) consequently depend only on the fixed cutoff parameters. This proves bounds for full outgoing columns as well as retained matrices; it does not assert that the full $K_\alpha$ are uniformly bounded on the angular Hilbert space.

## Exact projected equation

For $\alpha\ne\beta$, set

$$
\begin{gathered}
D_{\alpha\beta}=K_\alpha-K_\beta,
\qquad s_{\alpha\beta}=m_\alpha-m_\beta,
\qquad L_{\alpha\beta}=l_\alpha-l_\beta,\\
d_{\alpha\beta}=s_{\alpha\beta}\phi,
\qquad z_{\alpha\beta}=L_{\alpha\beta}\phi,\\
t_{\alpha\beta}=PT_{\alpha\beta}P,
\qquad t^\perp_{\alpha\beta}=P^\perp T_{\alpha\beta}P.
\end{gathered}
\tag{8}
$$

The [actual curvature factorization](radial-compatibility-curvature.md#curvature-propagation), at the natural scale, is the operator identity

$$
(h\partial_x-T_{\alpha\beta})D_{\alpha\beta}
=D_{\alpha\beta}(h\partial_x-K_\beta).
\tag{9}
$$

Apply it to $\phi$ and then project with $P$. Since
$D_{\alpha\beta}\phi=d_{\alpha\beta}+z_{\alpha\beta}$ and
$q_\beta=f_\beta-g_\beta$, self-adjointness of $D_{\alpha\beta}$ and $T_{\alpha\beta}$ gives

$$
\boxed{\quad
(h\partial_x-t_{\alpha\beta})d_{\alpha\beta}
=s_{\alpha\beta}f_\beta
+(t^\perp_{\alpha\beta})^*z_{\alpha\beta}
-L_{\alpha\beta}^*g_\beta.
\quad}
\tag{10}
$$

The last two terms are the exact outgoing source. Their omission would replace the actual full-column curvature relation with an unjustified relation for compressed charges.

All coefficient columns on the right of (10) have uniform norm by (6) and the joint reduction. Also

$$
D_{\alpha\beta}\phi=q_\beta-q_\alpha,
\qquad
\sum_{\alpha<\beta}\|D_{\alpha\beta}\phi\|_{L^2}^2
\le256\mathcal E[\phi].
\tag{11}
$$

The second assertion is the Hilbert-space variance identity for sixteen rows. Consequently every term on the right of (10), as well as $t_{\alpha\beta}d_{\alpha\beta}$, is bounded in $L^2$ by $C\sqrt\varepsilon$. Summing the fixed number of pair equations proves (1), with no angular dimension factor. No derivative of the charge error $q_\beta$ is needed.

The identities first hold on compact smooth radial tests. At each fixed rank all angular images in question are smooth and have finite degree support. Density in $H^1_0(I;\operatorname{Ran}P)$ therefore gives (10) and its estimates on the stated form domain.

## Pointwise consequence

The direct-sum vector $\mathbf d=(d_{\alpha\beta})_{\alpha<\beta}$ has zero endpoint traces. The one-dimensional Hilbert-valued inequality gives

$$
\|\mathbf d(x)\|^2
=2\operatorname{Re}\int_{\rho_-}^{x}
\langle\mathbf d(y),\mathbf d'(y)\rangle\,dy
\le2\|\mathbf d\|_{L^2}\|\mathbf d'\|_{L^2}.
\tag{12}
$$

Together with (1) this proves (2). In particular, the retained pair defects are uniformly $O(N^{-2/3})$ in norm at the mass-window scale. This statement concerns the retained pairwise differences; it is not a pointwise estimate for the entire retained variance, which also contains the outgoing mean term.

## Full weak estimate

One can retain the entire pair defect without assuming that $K_\alpha$ is uniformly bounded on its image. Define the angular graph norm

$$
\|\psi\|_{\mathcal G_N}^2
=\|\psi\|^2+d^{-2}\|\nabla_S\psi\|^2
+\frac dN\|\sqrt v\,\psi\|^2.
\tag{13}
$$

Its completion and dual are taken on the physical angular space. The actual algebra $A_\alpha^2-A_\alpha=-\Delta_S+a(a-1)$ implies

$$
\|A_\alpha\psi\|
\le\|\nabla_S\psi\|+(a+1)\|\psi\|,
\qquad a=(9d-1)/2.
\tag{14}
$$

Also $\|B_\alpha\psi\|=\sqrt2\|\sqrt v\,\psi\|$. The linear Clifford multiplier obeys

$$
\|\nabla_S(C_\alpha\psi)\|
\le\|\nabla_S\psi\|+\sqrt{9d-1}\,\|\psi\|.
\tag{15}
$$

For (15), polarizing $C_\alpha(\omega)^2=I$ gives Clifford coefficients for the ambient linear multiplier; the sum of squared tangential derivatives of that multiplier is $(9d-1)I$. Since $C_\alpha$ commutes with $v$, it follows that, uniformly on $I$ and in rank,

$$
\|D_{\alpha\beta}\psi\|
+\|T_{\alpha\beta}\psi\|
\le C\|\psi\|_{\mathcal G_N}.
\tag{16}
$$

Equation (9) now has the distributional form

$$
h\partial_x(D_{\alpha\beta}\phi)
=T_{\alpha\beta}D_{\alpha\beta}\phi
+D_{\alpha\beta}q_\beta.
\tag{17}
$$

For a smooth angular and compact radial test $\psi$, test the two angular operators on the right against $\psi$ using their self-adjointness. Equations (5), (11), and (16) give

$$
\boxed{\quad
\|h\partial_x(D_{\alpha\beta}\phi)\|_{L^2(I;\mathcal G_N^*)}
\le C\sqrt\varepsilon,
\qquad
\|D_{\alpha\beta}\phi\|_{L^2(I;\mathcal H_{\rm ang})}
\le C\sqrt\varepsilon.
\quad}
\tag{18}
$$

The constants are uniform; the explicitly scaled test norm records the needed angular derivative and potential weight. On the actual $P$ space, the degree and potential bounds give $\|P\psi\|_{\mathcal G_N}\le C\|P\psi\|$, consistently recovering a strong retained derivative estimate. No bound for $K_\alpha D_{\alpha\beta}\phi$ in the full angular Hilbert norm is used.

## Outgoing pointwise estimate

A complementary estimate uses only the bounded derivative of the retained mean. Put $\overline m=16^{-1}\sum_\alpha m_\alpha$. The mean and variance form gives $\|(h\partial_x-\overline m)\phi\|_{L^2}^2\le\varepsilon$. Integration by parts at the Dirichlet endpoints yields

$$
\|h\phi'\|_{L^2}^2+\|\overline m\phi\|_{L^2}^2
=\|(h\partial_x-\overline m)\phi\|_{L^2}^2
-h\int_I\langle\phi,\overline m'\phi\rangle\,dx
\le\varepsilon+Ch.
\tag{19}
$$

All $l_\alpha$ and $l_\alpha'$ are uniformly bounded. Therefore

$$
\|h\partial_xg_\alpha\|_{L^2}
\le h\|l_\alpha'\phi\|_{L^2}
+\|l_\alpha h\phi'\|_{L^2}
\le C\sqrt{\varepsilon+h}.
\tag{20}
$$

Together with $\sum_\alpha\|g_\alpha\|_{L^2}^2\le16\varepsilon$ and the zero endpoint traces, this gives

$$
\sup_x\sum_\alpha\|g_\alpha(x)\|^2
\le\frac C h\sqrt{\varepsilon(\varepsilon+h)}.
\tag{21}
$$

In the regime $\varepsilon\le h$, the right side is $C\sqrt{\varepsilon/h}$. At the mass-window scale it is $O(N^{-2/3})$. This is weaker than (2) for retained pair defects, but it controls the complete outgoing charge array. In combination with (2), the exact retained variance consequently satisfies

$$
\sup_x\langle\phi(x),J(x)\phi(x)\rangle
\le C\left[\frac\varepsilon h
+\frac{\sqrt{\varepsilon(\varepsilon+h)}}h\right]
=O(N^{-2/3})
\tag{22}
$$

at that scale. These are absolute bounds for a radially normalized section; they do not divide by $\|\phi(x)\|^2$ and do not control the variance of an angular profile at radii where its radial norm is small. Equation (19) and the outgoing estimate were contributed by the parent radial-variance task; the proof here fixes their constants and scope.

## Limitation

The ordinary derivative bound following from (1) is $C\sqrt\varepsilon/h$, which is $O(N^{1/3})$ at the mass-window scale. Thus (1) preserves the small charge defect in the semiclassical norm but does not show slow macroscopic motion. Likewise, (10) has a self-adjoint drift; an evolution estimate obtained by absolute-value Gronwall can cost $\exp(C|I|/h)$.

The equation therefore cannot by itself separate the centered $A$ and $B$ constraints, replace the outgoing variance by a compressed one, or bound the number of low radial states. Its usable content is the exact outgoing transport source, a rank-independent weak estimate for the full defect, and the retained pointwise consequence (2).
