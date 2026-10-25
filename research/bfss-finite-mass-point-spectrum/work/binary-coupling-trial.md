# Physical trial for the binary coupling

Batch-99 update: the [quadratic core trial](binary-quadratic-core-trial.md) evaluates the next physical harmonic channel $(Y^2-(80/3)r^2)\phi$, its fourth moment and the complete three-channel radial form. Every three-profile trial has $q\ge(63/4)\|r^{-1}v\|^2$ and positive-test ratio at most $7/18$. This genuine additional fermion channel still cannot certify nonzero coupling.

## Result

Batch 98 evaluates concrete families for the positive compact-source test from [global compact coupling](binary-compact-source-coupling.md). It does not obtain a positive residue. It does establish three strict limitations for actual physical trials, together with a successful fast correction whose remaining cost can be evaluated.

* Every scalar dressing of the coordinate-independent invariant fermion singlet fails the test by a fixed factor.
* Adding its first Yukawa-generated angular channel still fails, even with two independently optimized radial profiles.
* Every trial supported sufficiently far out fails for an exterior source. A successful trial must carry a definite amount of mass through a fixed transition annulus.

The leading fast excitation of the outward cutoff source can be removed by compact physical corrections. This lowers its energy from order $R^{10}$ to order $R^7$, but its weighted source norm and regular response remain of order $R^{11}$. Explicit radial inequalities prevent this corrected family from supplying the desired positive sign.

Throughout, retain the full physical rank-two Hamiltonian, complete fermion module and whole zero projection. Set

$$
\begin{gathered}
H=T+V_B+Y,\quad T=-\tfrac12\Delta_{\mathbb R^{27}},\quad
\rho=\langle X\rangle,\quad P_+=1-P_0,\\
G=HF,\quad w=P_0G=-\tfrac{11}{2}A_2^*1,\quad
p=\|w\|^2,\quad
B_G=a^{-1}\|\rho G\|^2,
\end{gathered}
\tag{1}
$$

where $G$ is the constructed compact physical source and $a>0$ is any valid full reduced Hardy constant. The positive test is $|\langle G,v\rangle|^2>B_Gq[v]$. No zero-state value at the origin is assumed.

## Size of the full Hardy constant

The preceding batch constructed actual common-charge sections $V(c)$ with constant Cartan data in the nontrivial Spin$(9)$ types $44\oplus84$. Use one such section and a scalar physical radial cutoff $f$. The original charge product rule gives exactly

$$
q[fV(c)]=\frac12\int|\nabla f|^2|V(c)|^2.
\tag{2}
$$

The cutoff section stays in a nontrivial Spin$(9)$ type and is therefore orthogonal to the entire singlet zero kernel. On successively more distant logarithmic annuli its leading measure is the nine-dimensional Cartan measure. Choosing the usual radial Hardy approximants, and using the finite asymptotic correction and $L^2$ remainder already proved for $V(c)$, gives

$$
\boxed{a\le\frac{49}{8}.}
\tag{3}
$$

This upper bound is witnessed by actual physical sections, not by an uncoupled comparator. No existence or uniqueness assertion about an $L^2$ zero vector is needed.

## Origin fermion seed

The finite-dimensional, coordinate-independent Spin$(9)\times SU(2)$ singlet $\phi$ is normalized to one. Its existence and explicit construction are the fermionic result of [Hoppe, Lundholm and Trzetrzelewski, arXiv:0809.5270v2, section 2, equation (4)](https://arxiv.org/pdf/0809.5270v2); using this vector does not assume that an unknown zero state has a nonzero value at the origin.

For every physical scalar $f(X)$, the Yukawa expectation vanishes pointwise:

$$
\langle\phi,Y(X)\phi\rangle=0,
\qquad
q[f\phi]=\frac12\|\nabla f\|^2+\int V_B|f|^2.
\tag{4}
$$

Indeed the coefficient of $X_i^a$ in the first expectation transforms as a vector under both Spin$(9)$ and the gauge group; an invariant vector $\phi$ has zero expectation of that coefficient. Since $V_B\ge0$, the ordinary ambient $27$-dimensional Hardy inequality gives

$$
q[f\phi]\ge\frac{625}{8}\|r^{-1}f\phi\|^2
\ge\frac{625}{8}\|\rho^{-1}f\phi\|^2.
\tag{5}
$$

Weighted Cauchy--Schwarz and (3) therefore prove the uniform limitation

$$
\boxed{
|\langle G,f\phi\rangle|^2
\le\frac{49}{625}\,B_Gq[f\phi].
}
\tag{6}
$$

It holds for every complete weighted source $G$, not only a selected leading component. The scalar $f$ may be anisotropic, non-Gaussian, or a polynomial times a cutoff. Hence improving only the scalar profile of this fixed fermion seed cannot pass the positive test.

## First Yukawa channel

The next actual fermionic correction can also be evaluated. In the canonical trace normalization, with $x_i\in\mathbb R^3$,

$$
V_B=\sum_{i<j}|x_i\times x_j|^2,
\qquad
Y=i\sqrt2\sum_{\mathrm{cyc}(a,b,c),i}
x_i^a\theta^{bT}\gamma^i\theta^c.
\tag{7}
$$

For the invariant seed, the exact contraction is

$$
\sum_{i,a}(\partial_{x_i^a}Y)^2\phi=720\phi,
\qquad
\langle\phi,Y(X)^2\phi\rangle=\frac{80}{3}r^2.
\tag{8}
$$

To derive it, put $M^b_{\alpha\beta}=\theta^b_\alpha\theta^b_\beta-\delta_{\alpha\beta}/2$ and split this antisymmetric spinor matrix into gamma ranks two and three. For distinct colors, denote their contracted products by $C_j^{bc}=\sum_{\alpha,\beta}(M^b)^{(j)}_{\alpha\beta}(M^c)^{(j)}_{\alpha\beta}$. Gauge singletness gives $(C_2^{bc}+C_3^{bc})\phi=-4\phi$. Gamma orthogonality gives $C_2^{bc}=-\sum_{i<j}J_{ij}^bJ_{ij}^c$, with $J_{ij}^b=(i/4)\theta^{bT}\gamma^{ij}\theta^b$. Each single-color fermion representation $44,84,128$ has Casimir $18$, so total Spin$(9)$ singletness yields $C_2^{bc}\phi=9\phi$ and $C_3^{bc}\phi=-13\phi$. Gamma conjugation has coefficients $5,-3$ on these two ranks. For each color this gives $72+2(5\cdot9-3(-13))=240$; summing colors and using covariance proves (8).

Set $n=X/r$ and define the pointwise unit angular section $\eta_1(n)=\sqrt{3/80}\,Y(n)\phi$. It is pointwise orthogonal to $\phi$ and has angular Laplacian eigenvalue $26$. For arbitrary independent radial profiles,

$$
v=h_0(r)\phi+h_1(r)\eta_1(n),
\tag{9}
$$

the exact compressed form, with the common sphere area suppressed, is

$$
\begin{aligned}
q[v]=\int_0^\infty r^{26}\Bigl[&
\tfrac12(|h_0'|^2+|h_1'|^2)+13r^{-2}|h_1|^2\\
&+\tfrac8{29}r^4(|h_0|^2+|h_1|^2)
+2\sqrt{80/3}\,r\operatorname{Re}(\overline h_0h_1)
\Bigr],dr.
\end{aligned}
\tag{10}
$$

Here the spherical average of $V_B(n)$ is $8/29$. Both diagonal averages coincide since $\eta_1$ has unit pointwise norm. The diagonal Yukawa terms vanish, including the degree-three invariant expectation, while (8) gives the displayed off-diagonal entry. Thus no unknown fermion matrix element remains in this two-channel form.

Radial Hardy on each component and pointwise minimization with $z=r^3$ give

$$
\begin{aligned}
q[v]&\ge c_{\mathrm{rad}}\|r^{-1}v\|^2,\\
c_{\mathrm{rad}}
&=\min_{z\ge0}\left[
\frac{677}{8}+\frac8{29}z^2
-\sqrt{\frac{169}{4}+\frac{80}{3}z^2}\right]
=\frac{104437}{1740}.
\end{aligned}
\tag{11}
$$

In particular,

$$
\boxed{
|\langle G,v\rangle|^2
\le\frac{21315}{208874}\,B_Gq[v]
<0.103\,B_Gq[v].
}
\tag{12}
$$

This is a limitation of the complete two-channel radial family, including all $(1-bY)f(r)\phi$, independent radial corrections and compact radial cutoffs. It is not just a failure of one Gaussian parameter.

For a concrete evaluated example, take normalized $f_\alpha\propto e^{-\alpha r^2/2}$. In the orthonormal basis $f_\alpha\phi$, $\sqrt{\alpha/360}\,f_\alpha Y\phi$, the Hamiltonian and $r^{-2}$ matrices are

$$
\begin{pmatrix}
27\alpha/4+54\alpha^{-2}&\sqrt{360/\alpha}\\
\sqrt{360/\alpha}&29\alpha/4+62\alpha^{-2}
\end{pmatrix},
\qquad
\operatorname{diag}(2\alpha/25,2\alpha/27).
\tag{13}
$$

Optimizing both coefficients and $\alpha$ gives the sharper family constant

$$
c_{\mathrm{Gauss}}
=-\frac{27775}{8}+\frac{25}{2}\sqrt{80290}
=70.0612642487\ldots .
\tag{14}
$$

The exact stationary value was also evaluated with `uv run` and symbolic algebra. Gaussian trial energy alone is not being used as a spectral witness.

## Exterior trial

There is a stronger exterior Hardy inequality in the total Spin$(9)$-singlet sector. For each $\epsilon>0$, a finite physical radius $R_\epsilon$ exists such that

$$
\boxed{
q[v]\ge\left(\frac{121}{8}-\epsilon\right)
\|r^{-1}v\|^2,
\qquad
\operatorname{supp}v\subset\{r>R_\epsilon\},
\qquad v\text{ a total singlet}.
}
\tag{15}
$$

Here is the derivation from the accepted physical profile theorem. On any fixed annulus, rescale a hypothetical failing sequence to unit radius. Its rescaled charge graph is bounded. The corrected physical tests and profile norm exhaustion used in [weighted global selection](binary-global-selection.md) give

$$
\|Q_Cu\|^2\le\liminf q_{h_j}[v_j],
\qquad
\|r_C^{-1}u\|^2
=\lim\|r^{-1}v_j\|^2.
\tag{16}
$$

The second statement follows by applying norm exhaustion after bounded radial multipliers on that annulus. At rank two the only proper partition is $1+1$. Equivariance passes the total singlet condition to its full Cartan coefficient. Of the relative fermion types $44,84,128$, only the $44$ pairs with a scalar spherical harmonic to form a singlet, and its orbital degree is two. Thus $u=f(s)Y_*$. The actual limiting free form is

$$
\frac12\int_0^\infty
\left(|f'|^2+18s^{-2}|f|^2\right)s^8\,ds
\ge\frac{121}{8}\int_0^\infty|f|^2s^6\,ds.
\tag{17}
$$

This contradicts a fixed-annulus failure. A quadratic partition in $\log r$, of width $L$, has IMS error at most $C L^{-2}\|r^{-1}v\|^2$. First choose $L$ large, then take the physical annular onset radius large. Summing the annular inequalities proves (15). This argument treats arbitrary physical normal components through profile exhaustion; it does not assume that the unknown trial is a prescribed finite fast jet.

For a source and trial supported in this exterior, weighted Cauchy--Schwarz, (3) and (15) imply

$$
\boxed{
\frac{|\langle G,v\rangle|^2}{B_Gq[v]}
\le\frac{49}{121-8\epsilon}<1
}
\tag{18}
$$

when $\epsilon$ is sufficiently small. A nonsinglet part of $v$ cannot improve the numerator for the singlet source $G$ and only adds nonnegative energy, so the limitation holds for arbitrary physical exterior trials as well. It is uniform over radial shape, fast dressing and the number of trial coefficients.

The same estimate quantifies necessary participation in a fixed transition annulus. Take $v$ to be its total singlet part, which suffices for the test. Choose scalar functions $\eta,\zeta$ with $\eta^2+\zeta^2=1$, with $\eta=0$ below $R_*$ and $\eta=1$ above $2R_*$, where $R_*$ is large enough for (15). Write $\gamma=121/8-\epsilon$ and bound the IMS density by $C R_*^{-2}$ on $\mathcal A_* =\{R_*<r<2R_*\}$. Positivity of the other localized form gives

$$
q[v]\ge\gamma\|\rho^{-1}\eta v\|^2
-\frac{C}{R_*^2}\|\mathbf1_{\mathcal A_*}v\|^2.
\tag{19}
$$

For $G$ supported above $2R_*$, a strictly positive coupling test requires

$$
\boxed{
\frac{C}{R_*^2}\|\mathbf1_{\mathcal A_*}v\|^2
>(\gamma-a)\|\rho^{-1}\eta v\|^2.
}
\tag{20}
$$

The radius in this statement is fixed before moving the source outward. A successful trial must cross this fixed region with the indicated mass; an exterior-only optimization cannot suffice.

## Compact fast correction

Now move the raw cutoff source to a radius $R$. Write $t=s/R$, choose a fixed smooth $\eta$ equal to zero below $1$ and one above $K>1$, and put $\varepsilon=R^{-3/2}$. In the actual normalized fast chart,

$$
H=R(\mathcal A_0+\varepsilon\mathcal A_1
+\varepsilon^2\mathcal A_2+\cdots),
\quad \mathcal A_0=tH_0,
\quad
G_R^{\mathrm{raw}}=g_0+\varepsilon g_1+O_{\mathrm{fast}}(\varepsilon^2).
\tag{21}
$$

Let $P$ be the full fast-ground projection and $N=1-P$. The leading source is $g_0=\gamma+n_0$, where

$$
\gamma(t)Y_*=-\frac12(t^2\eta''+12t\eta')Y_*.
\tag{22}
$$

For the intrinsic radial cutoff the normal coefficient is $n_0=-t\eta'\mathcal A_{\mathrm{fast}}\chi\,Y_*$. For a native-radius cutoff, use its complete actual normal coefficient instead; the following inverse construction is unchanged.

Define compact physical normal sections

$$
\begin{aligned}
c_0&=-\mathcal A_0^{-1}n_0,\\
b&=\mathcal A_0^{-1}N\mathcal A_1\gamma,\\
c_1&=-\mathcal A_0^{-1}
\left[N(g_1+\mathcal A_1c_0)+b\right],\\
C_R&=R^{-1}(c_0+\varepsilon c_1).
\end{aligned}
\tag{23}
$$

All displayed inverses act only on the positive fast oscillator space. The original density, symmetry identifications and physical Gaussian gate are retained, so $C_R\in C_c^\infty\cap\mathcal D(H)$. The complete corrected source satisfies

$$
\widetilde G_R=G_R^{\mathrm{raw}}+HC_R
=\gamma+\varepsilon(\gamma_1-b)+O_{\mathrm{fast}}(\varepsilon^2),
\qquad \gamma_1=P(g_1+\mathcal A_1c_0).
\tag{24}
$$

The first correction cancels the order-one fast excitation. The second puts the remaining normal coefficient on the actual low-energy graph. Merely canceling $n_0$ would not justify the next energy formula.

The established physical Schur identity is

$$
P(\mathcal A_2-\mathcal A_1\mathcal A_0^{-1}\mathcal A_1)P
=h,
\qquad
h=-\frac12\left(\partial_t^2+\frac8t\partial_t-\frac{18}{t^2}\right).
\tag{25}
$$

For normalized $Y_*$ set $M_j=\int_1^Kt^{8+j}|\gamma|^2dt$ and $q_\gamma=q_h[\gamma]$. Then the actual source has

$$
\boxed{
\begin{aligned}
\|\widetilde G_R\|^2&=R^9(M_0+o(1)),\\
\|\rho\widetilde G_R\|^2&=R^{11}(M_2+o(1)),\\
q[\widetilde G_R]&=R^7(q_\gamma+o(1)).
\end{aligned}
}
\tag{26}
$$

These statements include the actual exterior correction. Indeed, write the exact growing representative as a sufficiently long finite jet plus $u\in\mathcal D(H)$. On the native annulus, local elliptic estimates and the quartic coefficient bound give $\|[H,\eta_R]u\|=o(R)$ and $\|Q[H,\eta_R]u\|=o(R^3)$. They are negligible compared with $R^{9/2}$ and $R^{7/2}$ in (26). A direct way to obtain the derivative bounds is to use the local estimate $\|\nabla u\|\le C(R\|u\|+R^{-1}\|Hu\|)$, then $\|\nabla^2u\|\le C(R^4\|u\|+\|Hu\|)$, on slightly enlarged annuli. The tail norms of $u$ and $Hu$ tend to zero. Gaussian gate errors are smaller than every required power.

Projection invariance is exact. For the anchor $G=HF$, put $D_R=\eta_RF+C_R-F\in\mathcal D(H)$. Then

$$
\widetilde G_R=G+HD_R,
\qquad P_0\widetilde G_R=P_0G=w.
\tag{27}
$$

For $r_{0,R}=\langle\widetilde G_R,H^{-1}P_+\widetilde G_R\rangle$, the complete source identity is

$$
\boxed{
r_{0,R}=r_0+2\operatorname{Re}\langle P_+G,D_R\rangle+q[D_R].
}
\tag{28}
$$

If $D_R=-F$ on $\operatorname{supp}G$, its cross term is $-2\operatorname{Re}\langle G,F\rangle-2\operatorname{Re}\langle w,D_R\rangle$. The whole-zero term remains present. Even its crude $O(R^{13/2})$ bound is lower order than the regular leading term. The product-form identity and the actual free leading channel give

$$
\boxed{
r_{0,R}=R^{11}(b_\eta+o(1)),
\qquad b_\eta=\frac12\int_1^Kt^{12}|\eta'|^2dt.
}
\tag{29}
$$

The compact fast correction changes this response only at order $R^8$: its leading change is $-R^8\int\langle n_0,\mathcal A_0^{-1}n_0\rangle t^8dt$. Thus the genuine improvement from $R^{10}$ to $R^7$ in source energy does not remove the $R^{11}$ continuum budget.

## Radial optimization of the corrected source

Writing $\gamma=t^2f$, the free quadrupole form becomes the radial form in dimension thirteen:

$$
q_\gamma=\frac12\int t^{12}|f'|^2dt,
\quad M_0=\int t^{12}|f|^2dt,
\quad M_2=\int t^{14}|f|^2dt.
\tag{30}
$$

Integration by parts gives $13M_0=-2\operatorname{Re}\int t^{13}\overline f f'$, hence

$$
\boxed{q_\gamma M_2\ge\frac{169}{8}M_0^2.}
\tag{31}
$$

The source-moment certificate $p\ge\|\widetilde G_R\|^2-\sqrt{B_{\widetilde G_R}q[\widetilde G_R]}$ therefore has leading coefficient at most $-6M_0/7$. Even if one replaced the full Hardy constant by its maximal possible singlet value $121/8$, that coefficient would remain at most $-2M_0/11$. The latter upper bound on a singlet Hardy constant follows from corrected physical quadrupole Hardy approximants at infinity, with the whole-zero projection paid by its established moments. This failure is uniform over the fixed smooth radial profiles in (22).

Optimizing a leading open trial as well as the cutoff does not help. The exact free inverse is $h^{-1}\gamma=(\eta-1)t^2$. Put $L=\log K$, $x=\log t$, and $z(x)=e^{11x/2}\dot\eta(x)$. Then

$$
b_\eta=\tfrac12\|z\|^2,
\qquad
M_2=\tfrac14\left(\|z'\|^2+\tfrac{121}{4}\|z\|^2\right)
\ge\left(\frac{121}{8}+\frac{\pi^2}{2L^2}\right)b_\eta.
\tag{32}
$$

Thus every free leading open trial $f$ obeys

$$
\boxed{
\frac{|\langle\gamma,f\rangle|^2}{(M_2/a)q_h[f]}
\le\frac{a}{121/8+\pi^2/(2L^2)}
\le\frac{49}{121}<1.
}
\tag{33}
$$

For trials supported outside the inner radius, the exact response is still smaller: it is $b_\eta-11/2$. Equation (18) supplies the corresponding uniform physical obstruction, including trial families whose number of coefficients or radial shapes vary with $R$.

There is also an exact lower bound on the weighted source norm. The two radial moments fixed by the cutoff are

$$
\int_1^K\frac{\gamma(t)}t\,dt=-\frac{11}{2},
\qquad \int_1^Kt^{10}\gamma(t)\,dt=0.
\tag{34}
$$

The first alone gives $M_2\ge1331/4$. In fact, put $A_K=(1-K^{-11})/11$, $B_K=(K^{11}-1)/11$ and $L_K=\log K$. Minimization of the weighted $L^2$ norm with both moments retained gives the exact infimum

$$
\boxed{
\inf M_2
=\frac{121}{4}\frac{B_K}{A_KB_K-L_K^2}
>\frac{1331}{4}.
}
\tag{35}
$$

This is the inverse of the two-by-two Gram of $t^{-11}$ and $1$ in $L^2(t^{10}dt)$. The minimizing coefficient is proportional to $B_Kt^{-11}-L_K$; integrating (22) gives a monotone cutoff with vanishing first endpoint derivatives. Smooth endpoint approximations attain the same infimum. As $K\to\infty$, the infimum tends to $1331/4$, approached by

$$
\eta(t)=1-t^{-11}(1+11\log t),\qquad
\gamma(t)=-\frac{121}{2}t^{-11},\qquad b_\eta\longrightarrow11.
\tag{36}
$$

Smooth outer truncation and endpoint repair give admissible compact sources approaching this limit. Hence neither fast correction nor optimal radial shaping can lower the weighted budget from order $R^{11}$ to a fixed-core scale. The asymptotic formulas for the physical family require fixed smooth profiles or uniformly controlled profile families; the exact radial inequalities and the uniform exterior theorem have the broader stated scope.

## Next action

The trial calculations give a concrete restriction on the next search. Scalar dressing of the invariant origin seed is excluded, and its first Yukawa angular channel with arbitrary radial profiles is still far above the required quotient. All sufficiently exterior trials are excluded, including unrestricted normal components. Moving or smoothing the source outward increases a regular continuum budget that the known positive test must subtract.

A remaining candidate must therefore combine actual participation in a fixed physical core with fermionic correlations beyond the scalar seed, and must leave the two-channel radial restriction in (9). Allowing dependence on the independent bosonic invariants inside the Yukawa channel, or adding further fermionic angular channels, is not covered by the two-channel bound. Those changes require a controlled interior energy and source-overlap calculation; no sign for that calculation is obtained here.

These family limitations do not prove that the tested vectors have zero overlap with a true zero state. They show that their energy and weighted norm cannot certify the compact-source residue through the established continuum bound. The original nonzero amplitude and finite-mass point-spectrum questions remain unresolved.

## Provenance

The own-unit entry and preceding coupling note were reread in full. One focused helper derived the compact fast correction, complete projected source identity and radial source estimates. A second evaluated the invariant fermion seed, its Yukawa Casimir and the exact two-channel radial form. The route lead derived the uniform exterior singlet Hardy inequality, the necessary transition-annulus mass, the finite-width two-moment optimization and the exact Gaussian stationary value. During synthesis the root read the primary fermionic construction in section 2, equation (4), of the linked article; only the coordinate-independent invariant vector is imported. Only this unit and temporary resources were used; no forum, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. Only this new note was written; shared metadata and publication remain with the root. The new derivation awaits independent review.
