# Scalar potential image of the low radial range

The forty-first-batch [actual force theorem](core-force-packet.md) improves the true full-packet scalar-image error here from $O(h^{3/2})$ to $O(h^{7/4})$, below the original mass scale. It uses this note's moments and weaker image estimate as inputs. The separate retained-image result below keeps its stated scope.

## Result

The scalar potential image has a dimension-independent form bound on the **true full Dirichlet spectral range**, on either a fixed natural annulus or a natural ball. The entire true packet has every fixed potential moment, including the inverse-radius weighted moment. For the retained angular restriction, a separate fourth-moment argument and bounded truncation give norm capture of its full scalar image in an enlarged full Dirichlet spectral range below the scale $h$.

Use the normalization of [Full angular image](core-full-image.md#actual-angular-domain):

$$
\begin{gathered}
d=N^2-1,\qquad D=9d,\qquad h=d^{-1},\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\\
y=X/\mathfrak s_N,\qquad x=|y|,\qquad
V=(d/N)v,\qquad f=F/\sqrt{Nd},\\
\widehat L=\frac{2\mathfrak s_N^2}{d^2}H_D,
\qquad \widehat\Pi_\eta=\mathbf1_{[0,\eta]}(\widehat L).
\end{gathered}
\tag{1}
$$

Here $H_D$ is the actual physical Dirichlet realization, with no angular compression, on either $\rho_-<x<\rho$ with fixed $0<\rho_-<\rho$, or $x<\rho$ with fixed $\rho>0$. Gauge invariance, all rotation types and both parities are retained. For every fixed $E_0>0$ and every fixed real $k\ge0$,

$$
\boxed{
\sup_{0\le\eta\le E_0}
\left(\|V^k\widehat\Pi_\eta\|
+\|x^{-1}V^k\widehat\Pi_\eta\|\right)
\le C_{k,E_0}.
}
\tag{2}
$$

The constants can depend on the fixed domain radii. In particular, for every fixed integer $m\ge1$,

$$
\boxed{
\|\widehat L^{1/2}V^m\widehat\Pi_\eta\|^2
\le C_{m,E_0}\left(\eta+\frac1{Nd}\right).
}
\tag{3}
$$

At the mass-window scale $\eta=\varepsilon=b/(dN^{4/3})=O(h^{5/3})$, the right side is $O(h^{3/2})=o(h)$. More generally, it is $o(h)$ whenever $\eta=o(h)$. These statements concern operator norms on the entire spectral packet, with no multiplicity factor.

For the fixed retained projection $P$ and its exact annular form restriction $L_P$, write $\Pi_\varepsilon^{\mathrm{ret}}=\mathbf1_{[0,\varepsilon]}(L_P)$. At $\varepsilon=O(h^{5/3})$, the existing full residual estimate implies

$$
\boxed{
\|V^2\Pi_\varepsilon^{\mathrm{ret}}\|\le C,
\qquad
\|(1-\widehat\Pi_{h^{5/4}})
V\Pi_\varepsilon^{\mathrm{ret}}\|
\le C h^{5/48}.
}
\tag{4}
$$

Both images in (4) are full physical images, with every outgoing angular component included. The retained spectral premise is essential in the proof of the fourth moment. The norm capture in (4) does not assert $\mathcal E[V\phi]=o(h)$ for retained low spectral vectors; the form bound proved directly for them is for a bounded truncation of $V$.

These are thirty-ninth-batch derivations, pending independent review. They provide scalar-image moment, form and spectral estimates with the distinct scopes stated above. They do not establish separate full centered kinetic and potential constraints, a radial level count, or the original point-spectrum conclusion.

## Scalar identity and domain

In the scaled Cartesian representation the full normalized form is

$$
\mathcal E[u]
=h^2\|\nabla_yu\|^2
+\langle u,(2x^4V+2xf)u\rangle,
\qquad \|f\|\le4\sqrt2.
\tag{5}
$$

It is nonnegative because it is the actual physical Dirichlet form. The established rank-independent force bound and the scalar maximum give

$$
0\le V\le\frac49\frac dN,
\qquad
|\nabla_SV|^2\le8\frac dN V,
\qquad
|\nabla_yV^m|^2
\le8m^2\frac dN x^{-2}V^{2m-1}.
\tag{6}
$$

The last inequality is used for integers $m\ge1$. It follows by the scalar chain rule from $|\nabla_Sv|^2\le8v$, proved in [Potential observation](core-potential-observation.md#rank-independent-gradient).

For a real scalar form multiplier $g$ and $u\in\operatorname{Ran}\widehat\Pi_\eta$, scalar IMS is

$$
\mathcal E[gu]
=\operatorname{Re}\langle g^2u,\widehat Lu\rangle
+h^2\||\nabla_yg|u\|^2.
\tag{7}
$$

The required uniform spectral estimate is

$$
\begin{aligned}
|\langle g^2u,\widehat Lu\rangle|
&=|\langle u,\widehat\Pi_\eta g^2\widehat\Pi_\eta
\widehat L\widehat\Pi_\eta u\rangle|\\
&\le\eta\|g\widehat\Pi_\eta\|^2\|u\|^2.
\end{aligned}
\tag{8}
$$

This uses the product bound for two bounded operators. It does not require them to commute and does not replace the right side by $\eta\|gu\|^2$ for an individual packet vector.

On an annulus, all fixed-rank angular powers $V^m$ are smooth bounded form multipliers. On a ball their angular dependence is singular only at the origin. Hardy's inequality gives

$$
h^2\|\nabla_yw\|^2
\ge c_h\|x^{-1}w\|^2,
\qquad
c_h=\frac{h^2(D-2)^2}{4}
=\frac{(9-2h)^2}{4}\ge c>0.
\tag{9}
$$

At each fixed rank, $V^m$ is bounded and its gradient is bounded by a fixed-rank constant times $x^{-1}$. Thus Hardy makes it a bounded multiplier of $H^1_0$ into itself. It preserves the physical gauge condition and Dirichlet trace. Formula (7) follows first on smooth tests away from the origin and then by form density. No operator-domain premise for $V^mu$ is required.

## Uniform observation for a full packet

The scalar IMS argument in [Potential observation](core-potential-observation.md#spectral-ims-absorption) extends from its stated mass window to every normalized cutoff $\eta\le E_0$. The extension requires choosing each local barrier above $2E_0$; its absorption is included here.

Suppose a scalar cutoff $X_j$ has support on which the actual form has a local lower bound $\mathcal E[w]\ge\nu\|w\|^2$, with $\nu>2E_0$. Put $m_j=\|X_j\widehat\Pi_\eta\|$. Taking the supremum in (7), using (8), and estimating the derivative through a preceding cutoff gives

$$
(\nu-\eta)m_j^2
\le h^2\||\nabla X_j|\widehat\Pi_\eta\|^2.
\tag{10}
$$

The positive left coefficient is uniform for $0\le\eta\le E_0$.

For the ball, first choose a sufficiently small fixed $a_2<\rho$. On a vector supported in $x<a_2$, (5) and (9) imply

$$
\mathcal E[w]
\ge\left(c_h a_2^{-2}-8\sqrt2a_2\right)\|w\|^2.
\tag{11}
$$

Choose $a_2$ so that this barrier is uniformly above $2E_0+1$, and fix $0<a_1<a_2$. Nest $J$ radial cutoffs between these radii, with $X_J=1$ on $x\le a_1$, $X_{j-1}=1$ on the support of $X_j$ and its derivative, and $|\nabla X_j|\le CJX_{j-1}$, taking $X_0=1$. Equation (10) has square-root ratio at most $ChJ$. Choosing $J=\lfloor c/h\rfloor$ with a sufficiently small fixed coefficient proves

$$
\|\mathbf1_{\{x\le a_1\}}\widehat\Pi_\eta\|
\le Ce^{-cd}
\qquad(0\le\eta\le E_0).
\tag{12}
$$

The same argument applies to a slightly larger fixed inner ball whenever it is needed to contain a cutoff derivative.

For the upper-potential observation on a fixed annulus, (5) gives the local barrier

$$
\mathcal E[w]
\ge\left(2\rho_-^4T_0-8\sqrt2\rho\right)\|w\|^2
\quad\text{if }\operatorname{supp}w\subset\{V\ge T_0\}.
\tag{13}
$$

Choose fixed $T_0$ large enough that this exceeds $2E_0+1$. Nest scalar potential cutoffs between $T_0$ and a larger fixed $T_1$. On each transition, $V$ lies in this fixed interval, so (6) bounds their derivatives by $CJ\sqrt{d/N}$. Thus (10) has square-root ratio at most $CJ/\sqrt{Nd}$. With $J=\lfloor c\sqrt{Nd}\rfloor$, it gives an $e^{-c\sqrt{Nd}}$ bound above $V=T_1$. The angular cutoffs preserve both Dirichlet boundary traces, so no boundary invariance of a charge is needed.

For the ball, use the same upper-potential cutoffs together with nested radial cutoffs supported in $x>a_1/2$ and equal to one above $x=a_1$. The lower radial endpoint in (13) is then $a_1/2$. The additional radial derivative cost has square at most $CJ^2h^2$, which is bounded by $CJ^2/(Nd)$. Hence the same recurrence proves the high-potential observation outside $x=a_1$. Add the inner estimate (12). For either domain there are fixed $T,C,c>0$, independent of $\eta\le E_0$, such that

$$
\boxed{
\|\mathbf1_{\{V>T\}}\widehat\Pi_\eta\|
\le Ce^{-c\sqrt{Nd}}.
}
\tag{14}
$$

Every recurrence acts on the whole actual spectral range. No eigenvector reduction or spectral multiplicity estimate is used.

## Full moment and scalar image

For every fixed real $k\ge0$, equations (6) and (14) give

$$
\|V^k\widehat\Pi_\eta\|
\le T^k+
\left(\frac49\frac dN\right)^k
\|\mathbf1_{\{V>T\}}\widehat\Pi_\eta\|
\le C_{k,E_0}.
\tag{15}
$$

For the inverse-radius weighted estimate on a ball, take a fixed smooth radial cutoff $\chi=1$ near zero with its support and derivative inside a slightly larger forbidden ball covered by (12). Equations (7), (8) and (12) give, uniformly for unit vectors in the full packet,

$$
\mathcal E[\chi u]
\le\eta\|\chi\widehat\Pi_\eta\|^2
+h^2\||\nabla\chi|\widehat\Pi_\eta\|^2
\le Ce^{-cd}.
\tag{16}
$$

By (5), (9), and the same norm observation,

$$
c_h\|x^{-1}\chi u\|^2
\le\mathcal E[\chi u]+8\sqrt2\rho\|\chi u\|^2
\le Ce^{-cd}.
\tag{17}
$$

The inner contribution to $x^{-1}V^ku$ is bounded by the maximum in (6) to power $k$ times (17). On the support of $1-\chi$, the inverse radius is bounded, so (15) controls the remaining contribution. This proves (2). On an annulus it follows directly from (15).

Set $g=V^m$ in (7). Equations (6), (8), and (2), with $k=m-1/2$, now give

$$
\begin{aligned}
\mathcal E[V^mu]
&\le\eta\|V^m\widehat\Pi_\eta\|^2\|u\|^2
+8m^2\frac1{Nd}
\|x^{-1}V^{m-1/2}u\|^2\\
&\le C_{m,E_0}\left(\eta+\frac1{Nd}\right)\|u\|^2.
\end{aligned}
\tag{18}
$$

This proves (3). Nonnegativity of the actual Dirichlet operator also gives the full spectral consequence

$$
\boxed{
\|(1-\widehat\Pi_\tau)V^m\widehat\Pi_\eta\|
\le C_{m,E_0}
\left(\frac{\eta+(Nd)^{-1}}\tau\right)^{1/2}.
}
\tag{19}
$$

At $\eta=O(h^{5/3})$ and $\tau=h^{5/4}$ this loss is $O(h^{1/8})$. Formula (19) concerns the full operator in the chosen domain, rather than a selected angular restriction.

## Retained fourth moment

Now let $P$ satisfy the actual common-space bounds

$$
\operatorname{Ran}P\subset\bigoplus_{\ell\le C_0d}\mathcal H_\ell,
\qquad PVP\le C_1P,
\tag{20}
$$

and let $L_P$ be its exact normalized Dirichlet form restriction on the fixed annulus. This includes the common projection and its later high-color replacement. Throughout this section $\phi\in\operatorname{Ran}\Pi_\varepsilon^{\mathrm{ret}}$, with $\varepsilon=O(h^{5/3})$.

Write the actual full angular coefficient as

$$
\begin{gathered}
\mathcal U=h^2[-\Delta_S+a_0(a_0-1)],\qquad a_0=(9d-1)/2,\\
R(x)=x^{-2}\mathcal U+2xf+2x^4V,
\qquad \widehat L=-h^2\partial_x^2+R(x).
\end{gathered}
\tag{21}
$$

The [existing second-potential-moment estimate](core-approximate-variance.md#second-potential-moment) and [second full image estimate](core-full-image.md#second-full-image) give

$$
\|V\phi\|\le C\|\phi\|,
\qquad
\|R\phi\|\le C h^{7/12}\|\phi\|.
\tag{22}
$$

The second bound is for the angular coefficient $R(x)$ itself, not merely the full differential operator $\widehat L$. It uses the retained spectral equation and its weighted radial regularity estimate. Both bounds include all outgoing angular components.

Scalar multiplication by $V$ has ordinary-degree bandwidth four. On the degree-$\ell$ harmonic space, $\mathcal U$ has scalar eigenvalue

$$
\mu_\ell=h^2(\ell+a_0)(\ell+a_0-1),
\qquad
|\mu_{\ell+s}-\mu_\ell|\le Ch
\quad(\ell\le C_0d,\ |s|\le4).
\tag{23}
$$

Decompose $V=\sum_{|s|\le4}V_s$ into its harmonic shifts, with $V_s=\sum_\ell E_{\ell+s}VE_\ell$. Orthogonality of the input and output degree blocks for each fixed shift gives $\|V_s\|\le\|V\|$. Therefore

$$
\|[\mathcal U,V]E_{\le C_0d}\|
\le Ch\|V\|
\le\frac C N=O(h^{1/2}).
\tag{24}
$$

This uses the full scalar multiplier norm; it does not require $P$ to commute with harmonic degree. Since $V$ is scalar, it commutes with $f$, and

$$
R(V\phi)=V R\phi+x^{-2}[\mathcal U,V]\phi.
\tag{25}
$$

Equations (6), (22), and (24) imply

$$
\|R(V\phi)\|
\le C\left(\frac dN h^{7/12}+\frac1N\right)\|\phi\|
\le C h^{1/12}\|\phi\|.
\tag{26}
$$

The vector $V\phi$ has degree at most $C_0d+4$, where $\mathcal U$ has uniformly bounded norm. Thus (22) gives $\|\mathcal U(V\phi)\|+\|fV\phi\|\le C\|\phi\|$. Solve the exact identity

$$
2x^4V^2\phi
=R(V\phi)-x^{-2}\mathcal U(V\phi)-2xfV\phi.
\tag{27}
$$

The annulus stays away from zero, so (26)--(27) prove $\|V^2\phi\|\le C\|\phi\|$, the first assertion of (4). This is a fourth-moment bound on retained low spectral vectors. It is not a bound for $V^2P$ on every retained angular vector, and the proof does not apply to an arbitrary retained low-form vector without the spectral premise in (22).

## Retained truncation and full capture

Choose a fixed smooth function $F:[0,\infty)\to\mathbb R$ equal to its argument on $[0,1]$, bounded by a fixed constant, and with bounded derivative. For $M\ge1$ set $F_M(t)=MF(t/M)$. Then

$$
\|F_M\|_\infty\le CM,
\qquad \|F_M'\|_\infty\le C,
\qquad |t-F_M(t)|\le C M^{-1}t^2.
\tag{28}
$$

The retained fourth moment immediately gives

$$
\|(V-F_M(V))\Pi_\varepsilon^{\mathrm{ret}}\|
\le C M^{-1}.
\tag{29}
$$

For the full polar charge drift $K_\alpha=x^{-1}a_\alpha+x^2b_\alpha$, scalar multiplication commutes with $b_\alpha$. The actual first-order scalar Leibniz rule and [multiplier commutator bound](core-full-image.md#multiplier-commutator) give

$$
\begin{aligned}
[K_\alpha,F_M(V)]P
&=x^{-1}F_M'(V)[a_\alpha,V]P,\\
\sup_{x\in[\rho_-,\rho]}
\|[K_\alpha,F_M(V)]P\|
&\le\frac C{\sqrt{Nd}}.
\end{aligned}
\tag{30}
$$

The constant is independent of $M$. Put $q_\alpha=(h\partial_x-K_\alpha)\phi$. The full product rule is

$$
(h\partial_x-K_\alpha)(F_M(V)\phi)
=F_M(V)q_\alpha-[K_\alpha,F_M(V)]\phi.
\tag{31}
$$

The exact sixteen-charge form and (28)--(31) imply

$$
\boxed{
\mathcal E[F_M(V)\phi]
\le C\left(M^2\varepsilon+\frac1{Nd}\right)\|\phi\|^2.
}
\tag{32}
$$

This energy estimate alone holds for every retained vector of form energy at most $\varepsilon\|\phi\|^2$; only the tail estimate (29) needs the retained spectral premise. At fixed rank the smooth scalar multiplier preserves the full physical Dirichlet form domain. It is not projected back to $P$.

Combine (29), (32), and nonnegativity of the full annular Hamiltonian:

$$
\boxed{
\|(1-\widehat\Pi_\tau)V\Pi_\varepsilon^{\mathrm{ret}}\|
\le C\left[
M^{-1}+\frac{M\sqrt\varepsilon+(Nd)^{-1/2}}{\sqrt\tau}
\right].
}
\tag{33}
$$

Take $\tau=h^{5/4}$ and $M=h^{-5/48}$. At $\varepsilon=O(h^{5/3})$, the three terms in (33) are respectively $O(h^{5/48})$, $O(h^{5/48})$, and $O(h^{1/8})$. This proves the second assertion of (4). The approximating trial vector has form energy $O(h^{35/24})=o(h)$ by (32).

## Scope

For the true full ball or annular packet, (2)--(3) prove all fixed scalar moments and the full scalar-image form bound directly. Their proof uses the actual full spectral equation through the operator-norm estimate (8), with the fixed-$E_0$ absorption written explicitly in (10)--(14).

For the retained low spectral packet, (4) and (33) prove norm capture of the complete scalar image in an actual full annular spectral range with cutoff $o(h)$. They use the full angular coefficient residual in (22), preserve its outgoing term, and obtain low-energy approximants by (32). No $o(h)$ form bound for the untruncated retained image $V\phi$ follows from this argument: a small norm tail can still have large form energy. No charge-invariant Dirichlet domain, commuting retained projection, centered-constraint separation, or spectral count has been assumed.
