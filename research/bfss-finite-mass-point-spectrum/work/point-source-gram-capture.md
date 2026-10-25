# Gram decomposition and capture of the complete coordinate source

Batch 92 continuation: the [multiplication-source theorem](point-resonant-multiplication-source.md) rewrites the actual resonant response as the full sixteen-charge projection of an explicit fermion-bilinear and cubic-matrix multiplier, after removing the entire point-energy atom. It gives a specified weighted-potential norm budget. The filtered off-atom correlation and outside-core mass remain unknown.

## Result and scope

The complete canonical coordinate source has a norm equivalent to the norm of the actual filtered physical Ward source once the global weighted transport error is small. Its component orthogonal to the analysis image is bounded by that transport error alone. The remaining Gram defect is controlled by the original observation estimate on the genuine physical source band. Neither conclusion makes the physical source itself small.

There is also an exact exterior identity. Exterior capture of the canonical source is governed by the physical Ward source outside the original root core. At each fixed actual point multiplet, increasing the root floor makes the full canonical source approach the physical Ward source in the core, while its exterior component tends to zero. Thus accurate transport at a larger floor does not produce exterior capture.

These statements retain the original forest, all of its corrections, the ordered source word and the whole physical energy atom. They sharpen the distinction left by the [whole-atom return theorem](point-coordinate-correlated-source.md). They do not resolve the increasing-rank existence question. The new conclusions await independent review.

## Actual source and global transport

Let the normalized primitive point multiplet obey

$$
H_N\Psi=q^2\Psi,\qquad
Q_\alpha\Psi=q\Psi\Gamma_\alpha,\qquad
\|\Psi\|_{\rm col}=1,\qquad
\frac a{2N}\le q^2\le\frac b{2N}.
\tag{1}
$$

Keep the original complete analysis $F=F_R$, its canonical charge $T_\alpha$, its full correction $B_\alpha$, and $D_\alpha=T_\alpha+B_\alpha$. Throughout, take $R\ge CN^{227/14}$, which is sufficient for the accepted massive-band bounds used here. Put $\eta=F\Psi$ and

$$
\begin{gathered}
V^{\rm ph}=\operatorname{av}_\alpha
C_{{\rm ph},\alpha}\Psi\Gamma_\alpha,
\qquad
V^{\rm can}=\operatorname{av}_\alpha
C_{{\rm can},\alpha}\eta\Gamma_\alpha,\\
X=q^{-1}\chi_\delta(H_N/q^2)W
=-iS^{\rm ph}V^{\rm ph},
\qquad
Z=-iS_DV^{\rm can},\qquad 0<\delta\le\tfrac14.
\end{gathered}
\tag{2}
$$

Here $W$ is the actual physical resonant Ward source and $\chi_\delta(t)=\chi((t-1)/\delta)$, with the same fixed profile as the preceding source construction. The two source words are exactly those in [the complete ordered formula](point-coordinate-correlated-source.md#unchanged-ordered-source-word). In particular, $S_D$ is not assigned a simultaneous corrected spectral projection. No connection term is omitted from it.

The [global weighted filter comparison and coordinate defect](point-mass-window-transport-budget.md#ordered-filter-cost), equations (15), (17), imply the following direct estimate without a Taylor expansion:

$$
\boxed{
Z=FX+r,\qquad \|r\|\le t,
\qquad
t=C_\delta N^{21}h_{N,R}R^{-1/2}
\left(1+\frac1{qR}\right)^{18}
+C\delta qz_{N,R},
}
\tag{3}
$$

where

$$
h_{N,R}=1+N^{18}/R,
\qquad
z_{N,R}=\min\{\sqrt2(N-1),\ CN^{7/2}R^{-1/2}\}.
\tag{4}
$$

Indeed, $V^{\rm can}=FV^{\rm ph}+Z_V$, with $\|Z_V\|\le z_{N,R}$, gives

$$
r=-i(S_DF-FS^{\rm ph})V^{\rm ph}-iS_DZ_V.
\tag{5}
$$

The inverse-radius norm of $V^{\rm ph}$ is at most $1/\sqrt2$, and $\|S_D\|\le C\delta q$. These prove (3). The constant $C_\delta$ is the established global filter constant; no uniform width bound is asserted for it. The sharper point-band error from the whole-atom theorem cannot replace this global off-band estimate in (3).

At fixed width in the mass window, $R/N^{42}\to\infty$ gives $t=o(1)$, while $R/N^{43}\to\infty$ gives $t=o(q)$. Both conditions are above the established all-form and massive-band floors. The earlier whole-atom estimate reaches $o(q)$ already when $R/N^{42}\to\infty$; that improvement remains specific to its atom output.

## Observation on the actual source band

Define the physical energy projection and Gram operators

$$
\Pi=\mathbf1_{[(1-2\delta)q^2,(1+2\delta)q^2]}(H_N),
\quad
P_E=\mathbf1_{\{q^2\}}(H_N),
\quad
G=F^*F,
\quad
K=I-G,
\quad
\mathcal N=(I-FF^*)^{1/2}.
\tag{6}
$$

The whole physical atom obeys $P_E\le\Pi$. The actual source has $X=\Pi X$ and $P_EX=0$, and it belongs to the physical simultaneous resonant polarization $\mathscr P^{\rm ph}$. Primitive regularity supplies the products in (2); subsequent estimates apply to the filtered vector $X$ itself.

The original [all-form observation estimate](adaptive-forest-frame.md#ordinary-graph-estimate), equation (15), states

$$
\begin{gathered}
0\le\langle u,Ku\rangle
\le\bar a\,q_N[u]+\bar b\|u\|^2,\\
\bar a=CN^{11/2}/R,\qquad
\bar b=C\left(N^{11/2}/R+N^{11}/R^2+N^{83/2}/R^3\right).
\end{gathered}
\tag{7}
$$

Therefore, with

$$
\epsilon=\bar a(1+2\delta)q^2+\bar b,
\qquad
\|K^{1/2}\Pi\|\le\sqrt\epsilon,
\qquad
\|K\Pi\|\le\sqrt\epsilon,
\tag{8}
$$

the actual source satisfies

$$
\boxed{
\ell:=\|X\|^2-\|FX\|^2
=\langle X,KX\rangle
\le\epsilon\|X\|^2.
}
\tag{9}
$$

The last estimate in (8) uses $0\le K\le I$. It is a square-root bound, not the generally unjustified assertion $\|K\Pi\|\le\epsilon$. No observation estimate has been applied to the unfiltered coordinate or angular input.

Combining (3) and (9), for $\epsilon<1$ and $x=\|X\|$, gives

$$
\boxed{
\sqrt{1-\epsilon}\,x-t
\le\|Z\|\le x+t,
\qquad
\bigl|\|Z\|^2-x^2\bigr|
\le\epsilon x^2+2tx+t^2.
}
\tag{10}
$$

In particular, at fixed width and $R/N^{42}\to\infty$, the assertions $\|Z\|\to0$ and $\|X\|\to0$ are equivalent. No rank bound on $x$ is needed for this equivalence. With $R/N^{43}\to\infty$, the analogous equivalence holds for $o(q)$. A positive lower source norm also transfers through (10). The conclusion identifies a missing observable rather than proving its vanishing or positivity.

## Exact Gram decomposition

Let $J$ be the orthogonal projection onto $\overline{\operatorname{Ran}F}$ in canonical space. Thus $J^\perp$ projects onto $\ker F^*$. This projection is used only for the decomposition; no inverse Gram operator or closed-range assumption is needed.

For every canonical vector, contractivity gives the exact identity

$$
\|Z\|^2=\|F^*Z\|^2+\|\mathcal NZ\|^2,
\qquad
\|\mathcal NZ\|^2
=\|J^\perp Z\|^2+\|\mathcal NJZ\|^2.
\tag{11}
$$

The second term in the first identity records both the orthogonal complement of the image and contraction within its closed range. It is not itself an orthogonal-image projection.

Since $J^\perp FX=0$, equation (3) immediately yields the source-specific absolute estimate

$$
\boxed{\|J^\perp Z\|\le t.}
\tag{12}
$$

The functional-calculus identity $\mathcal NF=FK^{1/2}$ follows first for polynomials from $(FF^*)F=F(F^*F)$ and then by uniform approximation. Consequently

$$
\begin{aligned}
\|\mathcal NFX\|^2
&=\langle X,G(I-G)X\rangle
\le\langle X,KX\rangle,\\
\boxed{\quad
\|\mathcal NZ\|\le\sqrt\epsilon\,x+t,
\qquad
\|F^*Z-X\|\le\sqrt\epsilon\,x+t.
\quad}
\end{aligned}
\tag{13}
$$

All connection, coordinate and weighted-filter effects are present in the actual remainder $r$. Equation (12) is stronger than an inference from the size of the atom return: it follows from the global comparison with this particular physical source.

To keep the physical band and polarization defects distinct, put

$$
\begin{gathered}
\Pi_W=(\Pi-P_E)\mathscr P^{\rm ph},\qquad
\Pi_{\rm pol}=(\Pi-P_E)(I-\mathscr P^{\rm ph}),\qquad
\Pi_{\rm out}=I-\Pi.\\
P_E+\Pi_W+\Pi_{\rm pol}+\Pi_{\rm out}=I,
\qquad \Pi_WX=X.
\end{gathered}
\tag{14}
$$

These are mutually orthogonal physical projections. In particular, $P_E$ remains the whole atom, including its other charge polarizations. The exact complete norm decomposition is

$$
\boxed{
\begin{aligned}
\|Z\|^2={}&
\|P_EF^*Z\|^2
+\|\Pi_WF^*Z\|^2
+\|\Pi_{\rm pol}F^*Z\|^2
+\|\Pi_{\rm out}F^*Z\|^2\\
&+\|J^\perp Z\|^2+\|\mathcal NJZ\|^2.
\end{aligned}
}
\tag{15}
$$

The whole-atom theorem bounds the first term by $\sigma^2$, where

$$
\sigma=C_{a,b}R^{-1/2}(N^{21}q+N^{19})
\left(1+\frac1{\delta qR}\right).
\tag{16}
$$

Meanwhile (13) gives

$$
\begin{gathered}
\|\Pi_WF^*Z-X\|\le\sqrt\epsilon\,x+t,\\
\left(\|\Pi_{\rm pol}F^*Z\|^2+
\|\Pi_{\rm out}F^*Z\|^2\right)^{1/2}
\le\sqrt\epsilon\,x+t.
\end{gathered}
\tag{17}
$$

The surviving term is therefore the actual off-atom resonant response $X$, up to the displayed defects. If $x\gg t$ and $\epsilon\to0$, the Gram, band and polarization defects vanish relative to the source norm. Absolute decay of $\sqrt\epsilon\,x$ must not be claimed without controlling $x$.

There is a useful equivalent statement in terms of the full returned source. Cauchy--Schwarz and (9) imply

$$
\|GX\|\,\|X\|
\ge\langle X,GX\rangle=\|FX\|^2,
\qquad
\|GX\|\ge\sqrt{1-\epsilon}\,\|FX\|.
\tag{18}
$$

Since $F^*Z=GX+F^*r$, it follows that

$$
\boxed{
\|F^*Z\|\le\|Z\|
\le(1-\epsilon)^{-1/2}\|F^*Z\|
+\left[1+(1-\epsilon)^{-1/2}\right]t.
}
\tag{19}
$$

Thus the global source comparison and band observation together justify control by the full returned norm. The whole-atom return is only one summand of that norm in (15), so its smallness alone still supplies no bound on $\|Z\|$.

## Actual normal and common-band loss

The Gram loss in (9) also has an exact positive decomposition into the actual discarded rows. At stage $j$, write $u_j=F^{(j)}X$ and let $G_j$ be the original one-child operation, padded by identities on inactive components. For each exterior row $\ell$, use its scalar partition $a_{j\ell}$, original fast gate $\zeta_{j\ell}$, exact slice unitary $U_{j\ell}$, common-section projection $P_{j\ell}=J_{j\ell}J_{j\ell}^*$, and scalar common-band cutoff $\sigma_{j\ell}$. Set $v_{j\ell}=U_{j\ell}\zeta_{j\ell}a_{j\ell}u_j$. The [actual local capture identity](common-frame-connection.md#capture-and-form-comparison), equation (34), splits further as

$$
\begin{aligned}
\ell_j:=\|u_j\|^2-\|G_ju_j\|^2
=\sum_\ell\Bigl[&
\|(1-\zeta_{j\ell}^2)^{1/2}a_{j\ell}u_j\|^2\\
&+\|\sigma_{j\ell}(I-P_{j\ell})v_{j\ell}\|^2
+\|(1-\sigma_{j\ell}^2)^{1/2}v_{j\ell}\|^2
\Bigr].
\end{aligned}
\tag{19a}
$$

These are respectively the fast-gate tail, the normal component on the retained common band, and the discarded common band. Scalar multiplication by $\sigma_{j\ell}$ commutes with the fiber projection, which proves the second split. The product $\sigma_{j\ell}(I-P_{j\ell})$ extends by zero through the common-band collar. The auxiliary chart collar is identically one on analyzed rows, so it contributes no omitted loss. The local common band in (19a) is distinct from the physical energy shell $\Pi$ in (6).

Let $\mathcal D_j$ be the three-component defect column displayed in (19a), so that $\mathcal D_j^*\mathcal D_j=I-G_j^*G_j$. The [exact forest telescope](adaptive-forest-frame.md#weighted-reconstruction), equation (29), then gives

$$
\begin{gathered}
\mathcal D X=\bigoplus_j\mathcal D_jF^{(j)}X,
\qquad
\mathcal D^*\mathcal D=K,
\qquad
\ell=\sum_j\ell_j=\|\mathcal DX\|^2,\\
\boxed{
\|\mathcal NFX\|^2
=\|\mathcal DX\|^2-\|KX\|^2.
}
\end{gathered}
\tag{19b}
$$

There are no later suffix factors in this positive loss telescope. Equation (19b) retains all three actual defect families and the distinction between $K$ and $K^{1/2}$.

The accepted all-form half-weight reconstruction estimate also applies to this filtered physical vector:

$$
\|\Omega_0^{1/2}KX\|
\le CN^{7/2}\left[\sqrt{1+2\delta}\,q+h_{N,R}\right]x,
\qquad \Omega_0=(R^2+r^2)^{1/2}.
\tag{19c}
$$

This is a bound on the actual defect, not an unfiltered angular-input estimate. Both (19b) and (19c) control a loss generated by $X$; they contain its norm and do not force the response (26) to vanish. The observation estimate (8) is already sufficient for the unweighted Gram conclusions above.

## Exact exterior observable

Let $J_0$ select the root physical-core output and let $J_{\rm ext}=I-J_0$. The original forest has the exact core row

$$
J_0Fu=\iota_0a_{0,R}u,
\qquad 0\le a_{0,R}\le1,
\tag{20}
$$

where $\iota_0$ is the isometric core inclusion. The root core is left unchanged by subsequent operations; all fast contractions and deeper stopping outputs belong to $J_{\rm ext}$. No terminal product is substituted for this decomposition.

Set

$$
c_R=\|(1-a_{0,R}^2)^{1/2}X\|.
\tag{21}
$$

Orthogonality of the core and exterior rows gives the exact identity and its immediate consequence:

$$
\boxed{
\|J_{\rm ext}FX\|^2=c_R^2-\ell,
\qquad
\bigl|\|J_{\rm ext}Z\|-c_R\bigr|
\le\sqrt\epsilon\,x+t,
\qquad
\|J_{\rm ext}Z\|\le c_R+t.
}
\tag{22}
$$

Here the same actual observation loss $\ell$ from (9) is retained. Its nonnegativity is compatible with $c_R^2\ge\ell$, as the first equality shows. More quantitatively,

$$
\left|\|J_{\rm ext}Z\|^2-c_R^2\right|
\le\epsilon x^2+2c_Rt+t^2.
\tag{23}
$$

For $x\gg t$ and $\epsilon\to0$, the exterior fraction relative to $x^2$ is consequently the fraction of this particular physical Ward source outside the root core, with a vanishing error. The existing natural-radius escape bounds do not estimate (21) at the much larger transport floor.

For a fixed actual point multiplet and fixed $\delta$, $X$ is one fixed $L^2$ vector. The original root cutoff has $a_{0,R}\to1$ pointwise as $R\to\infty$. Dominated convergence and (3), (10), (22) therefore prove

$$
\boxed{
\|Z\|\longrightarrow\|X\|,
\qquad
\|J_{\rm ext}Z\|\longrightarrow0,
\qquad
\|J_0Z-\iota_0X\|\longrightarrow0.
}
\tag{24}
$$

No upper coordinate moment is required here beyond the already established existence of the filtered source. If $X$ is nonzero, its limiting norm is entirely in the physical core. The statement is conditional on an actual point multiplet and does not assert that such a multiplet exists or that its $X$ is nonzero. In a growing-rank limit, no uniform rate for the core tail in (21) follows from this fixed-vector convergence.

## Remaining response and provenance

The precise remaining norm is $\|q^{-1}\chi_\delta(H_N/q^2)W\|$. In terms of the actual resonant quadratic-response measure

$$
d\mu_{\rm res}(\lambda)
=d\langle\mathscr P^{\rm ph}f\Psi,
\mathbf1_{d\lambda}(H_N)\mathscr P^{\rm ph}f\Psi\rangle,
\qquad f=r^2/2,
\tag{25}
$$

the accepted [joint-sector Ward identity](point-angular-ward-source.md#exact-joint-sector-source) gives

$$
\boxed{
\|X\|^2=
\int_0^\infty
\chi_\delta(\lambda/q^2)^2
\frac{(\sqrt\lambda-q)^4(\sqrt\lambda+q)^2}{9q^2}
\,d\mu_{\rm res}(\lambda).
}
\tag{26}
$$

This is the actual BFSS response measure, with every multiplicity retained. The multiplier vanishes at the entire original energy atom. A lower bound for the unpolarized quadratic response, a positive scalar mean at that atom, or an upper bound for a normal defect does not determine (26). The [physical conditional-mean calculation](point-resonant-conditional-mean.md#the-positive-mean-is-at-the-killed-atom) already distinguishes those quantities. Equation (26), together with its outside-core version (21), is the concrete unresolved response after the Gram and band decomposition.

The unit entry was reread in full. The Markdown style skill is applied. This note uses the accepted global weighted transport, original observation, exact root-core row and physical Ward algebra at their stated scopes. One focused helper derived the Gram square-root intertwining, actual normal/common-band loss decomposition and full-return consequence; the route lead derived the complete band/polarization split, quantitative norm equivalence and exterior identity. Only this new own-unit note is written. No unchanged proof is broadly re-audited, and no external source, other research unit, forum, AGENTS2.md, shared metadata or commit is used.
