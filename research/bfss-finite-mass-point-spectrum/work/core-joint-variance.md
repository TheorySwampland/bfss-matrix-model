# Full annular radial equation and centered curvature

## Result

The true full physical Dirichlet packet on a fixed natural annulus obeys a radial second-derivative estimate at the scale of the semiclassical parameter. The angular space is not compressed. The proof uses the actual same-charge square, the scalar-potential image theorem, and radial convexity of the complete angular Hamiltonian coefficient.

Put

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
I=(\rho_-,\rho_+),\quad 0<\rho_-<\rho_+<\infty,\\
a_\alpha=hA_\alpha,\qquad
b_\alpha=\sqrt{d/N}\,B_\alpha,\qquad
f=F/\sqrt{Nd},\qquad V=(d/N)v,\\
K_\alpha=x^{-1}a_\alpha+x^2b_\alpha,\qquad
q_\alpha=h\partial_x-K_\alpha,\\
U=a_\alpha^2-ha_\alpha
=h^2\left[-\Delta_S+\nu(\nu-1)\right],\qquad
\nu=(9d-1)/2,\\
R(x)=x^{-2}U+2xf+2x^4V,\qquad
L=-h^2\partial_x^2+R(x),\qquad
\Pi_\eta=\mathbf1_{[0,\eta]}(L).
\end{gathered}
\tag{1}
$$

Here radial half-density coordinates are understood, and $L$ is the full normalized physical Dirichlet Hamiltonian. In particular, $U\ge0$ is independent of the charge label. Fix $E_0<\infty$. Uniformly for $0\le\eta\le E_0$, every charge label, and every $u\in\operatorname{Ran}\Pi_\eta$,

$$
\boxed{
\|Ru\|+h^2\|u''\|+h\|K_\alpha u'\|
\le C_{I,E_0}(\eta+h)\|u\|.
}
\tag{2}
$$

The complete same-label charge images satisfy

$$
\boxed{
\|q_\alpha u\|\le\sqrt\eta\,\|u\|,\qquad
\|K_\alpha q_\alpha u\|+h\|\partial_x(q_\alpha u)\|
\le C_{I,E_0}(\eta+h)\|u\|.
}
\tag{3}
$$

The second estimate is an angular graph and radial derivative estimate for each of the sixteen full charge images. It imposes no Dirichlet condition on those images and makes no assertion about $K_\beta q_\alpha$ for different labels. At the mass window $\eta=O(h^{5/3})$, the right sides in (2) and the second part of (3) are $O(h)$. These estimates hold on the entire true spectral packet, with no multiplicity factor.

There is also an exact centered commutator identity and an actual bound on its curvature term, proved below. Neither result separates the full norms of $\delta a_\alpha u$ and $\delta b_\alpha u$. This is a forty-first-batch derivation, pending independent review. Its scope is the fixed annulus; no extension of (2) to the origin is asserted.

## Scalar image input

The [true scalar-image theorem](core-scalar-image.md#result) gives, for every fixed integer $m\ge0$,

$$
\|V^m\Pi_\eta\|\le C_{m,I,E_0},\qquad
\mathcal E[V^mu]\le
C_{m,I,E_0}\left(\eta+\frac1{Nd}\right)\|u\|^2,
\tag{4}
$$

where $\mathcal E$ is the form of $L$. For $m=0$ use the sharper $\mathcal E[u]\le\eta\|u\|^2$. The same norm assertion holds for every fixed nonnegative real power of $V$. Since $N^2=d+1$, one has $(Nd)^{-1}\le h^{3/2}\le h$ for the ranks in question.

The actual same-charge identities from [mean-drift separation](core-constraint-propagation.md#mean-drift-separation) read

$$
\{a_\alpha+h,b_\alpha\}=2f,\qquad
b_\alpha^2=2V,\qquad
R=K_\alpha^2+hK_\alpha',\qquad
K_\alpha'=-x^{-1}K_\alpha+3xb_\alpha.
\tag{5}
$$

The scalar multiplier $V$ commutes with $b_\alpha$, and $|b_\alpha|=\sqrt{2V}$. No commutation between $b_\alpha$ and $f$ is assumed.

## Weighted radial first derivative

For a physical Dirichlet form vector $w$, integration by parts gives

$$
\mathcal E[w]
=h^2\|w'\|^2+\|K_\alpha w\|^2
-h\operatorname{Re}\langle K_\alpha w,x^{-1}w\rangle
+3h\langle w,xb_\alpha w\rangle.
\tag{6}
$$

The annular lower radius bounds $x^{-1}$. Apply Young's inequality to the third term and use $|b_\alpha|=\sqrt{2V}$ in the fourth. This proves

$$
\boxed{
h^2\|w'\|^2+\tfrac12\|K_\alpha w\|^2
\le\mathcal E[w]
+C_Ih\|V^{1/4}w\|^2+C_Ih^2\|w\|^2.
}
\tag{7}
$$

Apply (7) to $w=V^mu$. Its radial derivative is $V^mu'$ because $V$ is independent of $x$. Equations (4) and the moment bounds give

$$
\boxed{
h\|V^mu'\|+\|K_\alpha V^mu\|
\le C_{m,I,E_0}\sqrt{\eta+h}\,\|u\|.
}
\tag{8}
$$

In particular, $V^{1/2}\le1+V^2$ and the cases $m=0,1$ imply

$$
h^2\left(\|u'\|^2+\|V^{1/4}u'\|^2\right)
\le C_{I,E_0}(\eta+h)\|u\|^2.
\tag{9}
$$

The noncommutation of $K_\alpha$ and $V$ causes no error in (8): the image theorem applies to the actual vector $V^mu$, before taking its charge form.

## Radial convexity and square identity

Direct differentiation of the full coefficient gives

$$
R'=6\mathcal C-2x^{-1}R,\qquad
R''=6x^{-4}U+24x^2V\ge0,\qquad
\mathcal C=f+2x^3V.
\tag{10}
$$

The positivity here is an operator-form identity on the full angular space. To control its expectation, use

$$
a_\alpha u=xK_\alpha u-x^3b_\alpha u.
\tag{11}
$$

Equations (4), (8), and $b_\alpha^2=2V$ give $\|a_\alpha u\|^2\le C(1+\eta)\|u\|^2$. Consequently

$$
0\le\langle u,Uu\rangle
=\|a_\alpha u\|^2-h\langle u,a_\alpha u\rangle
\le C(1+\eta)\|u\|^2,
\qquad
\int_I\langle u,R''u\rangle\,dx
\le C(1+\eta)\|u\|^2.
\tag{12}
$$

Although $R$ is not positive, (5) supplies the angular form bound

$$
\langle z,Rz\rangle
\ge\tfrac12\|K_\alpha z\|^2
-C_Ih\|V^{1/4}z\|^2-C_Ih^2\|z\|^2
\tag{13}
$$

for every angular form vector $z$, at each $x\in I$. This is the same Young inequality as in (7), without a radial integration or radial boundary condition on $z$.

Expansion of the actual equation, followed by two integrations by parts, gives

$$
\boxed{
\|Lu\|^2
=h^4\|u''\|^2+\|Ru\|^2
+2h^2\int_I\langle u',Ru'\rangle\,dx
-h^2\int_I\langle u,R''u\rangle\,dx.
}
\tag{14}
$$

Both boundary terms vanish because $u$ has zero trace. Insert (13) with $z=u'(x)$. The resulting negative terms satisfy, by (9),

$$
C_Ih^3\|V^{1/4}u'\|^2+C_Ih^4\|u'\|^2
\le C_{I,E_0}h(\eta+h)\|u\|^2.
\tag{15}
$$

Since the entire spectral packet obeys $\|Lu\|\le\eta\|u\|$, equations (12)--(15) prove

$$
\boxed{
h^4\|u''\|^2+\|Ru\|^2+h^2\|K_\alpha u'\|^2
\le C_{I,E_0}(\eta+h)^2\|u\|^2.
}
\tag{16}
$$

Taking square roots proves (2). This argument uses neither a uniform operator bound on $R''$ nor a bounded angular compression. It uses only the packet expectation in (12) and the scalar-image control of the radial derivative in (9).

## Complete charge image and domain

Equations (4), (5), and (8) imply

$$
h\|K_\alpha'u\|\le C_{I,E_0}h\|u\|.
\tag{17}
$$

Now use the exact equalities

$$
\begin{aligned}
h\partial_x(q_\alpha u)
&=h^2u''-hK_\alpha'u-hK_\alpha u',\\
K_\alpha q_\alpha u
&=hK_\alpha u'-Ru+hK_\alpha'u.
\end{aligned}
\tag{18}
$$

Equations (16)--(18) prove the second part of (3). The first part is the actual charge-form identity $\|q_\alpha u\|^2=\mathcal E[u]$.

At each fixed rank, the original annulus is a bounded smooth Euclidean domain, the fermion module is finite dimensional, and the Hamiltonian has smooth polynomial coefficients. The full Dirichlet realization has compact resolvent and smooth eigenfunctions up to its boundary. Its gauge-invariant subspace is a reducing subspace. Hence its bounded spectral range consists of finite sums of smooth physical Dirichlet eigenfunctions. Angular derivatives of their zero boundary trace vanish, so $Ru$ has zero trace and the first boundary term in (14) vanishes. The second term contains $u$ itself and also vanishes. All expressions involving $K_\alpha u'$, $R''u$, and the charge derivative are therefore well defined before estimating them. No rank-uniform elliptic regularity constant is used; the uniform estimates are (4), (7), and (13)--(16).

In particular, $q_\alpha u$ generally has boundary value $hu'$. It has not been inserted as a Dirichlet trial vector in this proof.

## Centered curvature identity

Let a bar denote the arithmetic average over the sixteen labels, and define

$$
\delta a_\alpha=a_\alpha-\overline a,\qquad
\delta b_\alpha=b_\alpha-\overline b,\qquad
D_\alpha=\delta a_\alpha+x^3\delta b_\alpha
=x(K_\alpha-\overline K).
\tag{19}
$$

Thus $D_\alpha$ is $x$ times the centered drift, not the centered drift itself. Set

$$
\mathfrak R_\alpha
=[a_\alpha,b_\alpha]
-\frac1{16}\sum_\beta[a_\beta,b_\beta].
\tag{20}
$$

From $\{a_\alpha+h,b_\alpha\}=2f$ and $b_\alpha^2=2V$ one obtains

$$
[b_\alpha,f]=-[a_\alpha,V],\qquad
[U,b_\alpha]=2[a_\alpha,f]-3h[a_\alpha,b_\alpha].
\tag{21}
$$

Since $b_\alpha$ is independent of $x$, it commutes with the radial kinetic operator. Substitution in (1) gives

$$
\begin{aligned}
[L,b_\alpha]
&=2x^{-2}[a_\alpha,f]+2x[a_\alpha,V]
-3hx^{-2}[a_\alpha,b_\alpha]\\
&=2x^{-2}[a_\alpha+x^3b_\alpha,\mathcal C]
-3hx^{-2}[a_\alpha,b_\alpha].
\end{aligned}
\tag{22}
$$

Centering proves the exact full differential identity

$$
\boxed{
[L,\delta b_\alpha]
=2x^{-2}[D_\alpha,\mathcal C]
-3hx^{-2}\mathfrak R_\alpha.
}
\tag{23}
$$

There is useful cancellation inside its final term. The same anticommutator gives

$$
[a_\alpha,b_\alpha]
=2\mathcal C-2hb_\alpha-2xb_\alpha K_\alpha,
\qquad
\boxed{
\mathfrak R_\alpha
=-2h\delta b_\alpha
-2x\left(b_\alpha K_\alpha
-\frac1{16}\sum_\beta b_\beta K_\beta\right).
}
\tag{24}
$$

The common $\mathcal C$ term cancels exactly. To estimate the remaining products, the actual angular Leibniz rule and force bound give

$$
\|[K_\alpha,V]u\|^2
\le\frac{C_I}{Nd}\langle u,Vu\rangle.
\tag{25}
$$

Thus $VK_\alpha u=K_\alpha Vu-[K_\alpha,V]u$ and (8) imply $\|VK_\alpha u\|\le C\sqrt{\eta+h}\|u\|$. Because $b_\alpha^2=2V$,

$$
\|b_\alpha K_\alpha u\|^2
=2\langle K_\alpha u,VK_\alpha u\rangle
\le C_{I,E_0}(\eta+h)\|u\|^2.
\tag{26}
$$

Equations (24)--(26) prove the actual curvature estimate

$$
\boxed{
\|\mathfrak R_\alpha\Pi_\eta\|
\le C_{I,E_0}\sqrt{\eta+h}.
}
\tag{27}
$$

At the mass window the final term in (23) is consequently $O(h^{3/2})$ in norm on the full packet.

For comparison, the [improved full polynomial-image theorem](core-force-packet.md#mixed-image-and-joint-constraint), completed in this batch, gives, with $r_\eta=\eta+h^{7/4}$,

$$
\|[D_\alpha,\mathcal C]\Pi_\eta\|
\le C_{I,E_0}\sqrt{r_\eta}.
\tag{28}
$$

Indeed $D_\alpha p(V,f)u=x(\overline q-q_\alpha)p(V,f)u$ is bounded by $C_p\sqrt{r_\eta}\|u\|$. This controls $D_\alpha\mathcal C u$. For the opposite order use $\|f\|\le4\sqrt2$ and $VD_\alpha u=D_\alpha Vu-[D_\alpha,V]u$. The new weighted force estimate bounds the last commutator by $C_Ih\sqrt{(d/N)\eta+\sqrt{d/N}}\|u\|\le C_I\sqrt{r_\eta}\|u\|$, including the fixed centering factor. Hence it also controls $\mathcal C D_\alpha u$. This retains the complete angular images and does not invoke invariance of the spectral packet under the multipliers.

In particular, (23), (27), and the uniform bound on $\delta b_\alpha\Pi_\eta$ imply the genuine full Hamiltonian-image estimate

$$
\|L\delta b_\alpha\Pi_\eta\|
\le C_{I,E_0}\sqrt{\eta+h^{7/4}}.
\tag{29}
$$

Here $\delta b_\alpha L\Pi_\eta$ is bounded using $L\Pi_\eta\mathcal H\subset\operatorname{Ran}\Pi_\eta$. At fixed rank the smooth multiplier preserves the Dirichlet operator domain on the annulus. The estimate in (29) does not put this image into a spectral window below $h$.

## Unclosed norm separation

Let $\delta K_\alpha=K_\alpha-\overline K$. The exact coefficient separation is

$$
\delta b_\alpha
=\frac{\delta K_\alpha'+x^{-1}\delta K_\alpha}{3x},\qquad
\delta a_\alpha
=\frac{2x\delta K_\alpha-x^2\delta K_\alpha'}3.
\tag{30}
$$

The charge form controls $\|\delta K_\alpha u\|\le2\sqrt\eta\|u\|$. The new theorem controls both terms on the right of

$$
h\delta K_\alpha'u
=h\partial_x(\delta K_\alpha u)-\delta K_\alpha hu'
\tag{31}
$$

by $C(\eta+h)\|u\|$. Division by $h$ therefore still gives only an order-one bound at the mass window. A sufficient further condition for separate norm smallness is the actual cancellation

$$
\big\|h\partial_x(\delta K_\alpha\Pi_\eta)
-\delta K_\alpha h\partial_x\Pi_\eta\big\|=o(h),
\qquad \eta\longrightarrow0.
\tag{32}
$$

Under (32), equation (30) gives $\|\delta a_\alpha\Pi_\eta\|+\|\delta b_\alpha\Pi_\eta\|\to0$. Equations (2)--(3) supply an $O(h)$ bound for the left side of (32) at the mass window, not its required improvement. Equivalently, (23) exposes the remaining mixed commutator $[D_\alpha,\mathcal C]$ after the explicit curvature term has been made $O(h^{3/2})$.

Although (10) is a positive radial convexity identity, $U$, $f$, and $V$ need not have a common angular spectral resolution. No scalar harmonic-oscillator reduction or conclusion that $\overline b$ approaches $-\sqrt{2V}$ follows from (10) alone. The proved result is the full annular radial and charge graph control in (2)--(3), together with the centered identities and bounds (23)--(29). A separate centered-norm theorem, a coupled angular count, and global radial capture remain open.

## Forty-second-batch continuation

The [forty-second-batch interior theorem](core-centered-transport.md) strengthens the mixed charge-image graph to $O(h^{4/3})=o(h)$ at mass energy, including compact observation of the actual global packet. Thus the derivative of the whole centered drift image is now individually $o(h)$. The other ordered term remains: separate centered-potential smallness is equivalent locally to $\delta K_\alpha\overline K\Pi_\varepsilon=o(h)$. The new theorem remains interior and imposes no boundary condition on charge images.
