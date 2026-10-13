# Full angular image of the low radial range

For the different premise of a true full Dirichlet packet on a fixed annulus, the forty-first-batch [full radial equation](core-joint-variance.md) proves $\|R\Pi_\eta\|+h^2\|\partial_x^2\Pi_\eta\|+h\|K_\alpha\partial_x\Pi_\eta\|\le C(\eta+h)$. This does not alter the retained angular premise of the estimates below.

The thirty-ninth-batch [scalar-image theorem](core-scalar-image.md) distinguishes true full Dirichlet packets from retained angular packets and advances the scalar image. The [Yukawa-packet theorem](core-yukawa-packet.md) removes the finite-degree restriction for the true full packet and controls every fixed polynomial in the scalar potential and Yukawa multiplier below the radial scale. Its matrix multiplier identity retains the noncommuting derivative term. These wider-window results do not supply a mass-window count or full centered coefficient norms.

## Result

The actual finite-degree support and the [radial-equation estimate](core-radial-equation.md) control a second full angular charge image of every retained low spectral vector. All norms below include the outgoing angular components. Put

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\Lambda_N=1+\sqrt{d/N},\qquad
\zeta_N=\varepsilon+h+\Lambda_N\sqrt\varepsilon.
\tag{1}
$$

Let $P$ be a fixed retained angular projection satisfying the common ordinary-degree and potential bounds, let $L_P$ be its exact normalized Dirichlet form restriction on a fixed interval $I\Subset(0,\infty)$, and let $\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L_P)$. Write $\widehat L$ for the full normalized physical annular Dirichlet Hamiltonian, before angular restriction. For every $\phi\in\operatorname{Ran}\Pi_\varepsilon$,

$$
\boxed{\begin{aligned}
\|K_\beta q_\alpha\|_{L^2}
+\|K_\beta(K_\alpha-K_\gamma)\phi\|_{L^2}
&\le C\Lambda_N\sqrt\varepsilon\,\|\phi\|,\\
\|q_\alpha\|_{L^2(I;\mathcal G_N)}
+\|(K_\alpha-K_\gamma)\phi\|_{L^2(I;\mathcal G_N)}
&\le C\Lambda_N\sqrt\varepsilon\,\|\phi\|,\\
\|K_\beta K_\alpha\phi\|_{L^2}
+\|\widehat L\phi\|_{L^2}
&\le C\zeta_N\|\phi\|,
\end{aligned}}
\tag{2}
$$

where $q_\alpha=(h\partial_x-K_\alpha)\phi$ and $\mathcal G_N$ is the full scaled angular graph norm defined below. The charge labels in (2) are arbitrary. Constants are independent of rank, angular dimension, and spectral multiplicity.

At the massive-window scale $\varepsilon=O(h^{5/3})$, one has $\Lambda_N=O(h^{-1/4})$ and $\zeta_N=O(h^{7/12})$. In particular,

$$
\boxed{
\|K_\beta K_\alpha\Pi_\varepsilon\|
+\|\widehat L\Pi_\varepsilon\|
=O(h^{7/12}).
}
\tag{3}
$$

The stronger exponent in (3), compared with applying the global potential-multiplier bound directly to $K_\alpha\phi$, uses the weighted radial derivative estimate. The full Hamiltonian residual in (3) tends to zero in normalized units; it is not bounded at the much smaller energy scale $\varepsilon$.

The exact multiplier identity also has a quantitative full-column version. With the normalized operators $a_\alpha,b_\alpha,f,V$ defined below, and with $\delta$ denoting subtraction of the sixteen-label mean,

$$
\boxed{
[\delta b_\alpha,f]=-[\delta a_\alpha,V],
\qquad
\|[\delta b_\alpha,f]P\|
=\|[\delta a_\alpha,V]P\|
\le\frac{C}{\sqrt{Nd}}=O(h^{3/4}).
}
\tag{4}
$$

Finite angular bandwidth and the same-charge algebra further give a full Yukawa-image form estimate:

$$
\boxed{
\mathcal E[f\phi]
\le C\left(\varepsilon+\frac1{Nd}\right)\|\phi\|^2
=O(h^{3/2})\|\phi\|^2=o(h)\|\phi\|^2.
}
\tag{4a}
$$

Here $f\phi$ is a full physical Dirichlet vector and is not projected back into $\operatorname{Ran}P$. The last two expressions use $\varepsilon=O(h^{5/3})$.

These are thirty-eighth-batch derivations, pending independent review. They establish small full graph images, a full normalized Hamiltonian residual, and a Yukawa image with energy below the scale $h$. They do not prove $\|\delta a_\alpha\phi\|+\|\delta b_\alpha\phi\|\to0$, a bound on the remaining angular rank, or the requested point-spectrum conclusion.

## Actual angular domain

Use the normalization of [Approximate radial variance](core-approximate-variance.md):

$$
\begin{gathered}
a_\alpha=hA_\alpha,\qquad
b_\alpha=\sqrt{d/N}\,B_\alpha,\qquad
f=F/\sqrt{Nd},\qquad V=(d/N)v,\\
K_\alpha(x)=x^{-1}a_\alpha+x^2b_\alpha,
\qquad
\mathcal U=h^2\bigl[-\Delta_S+a_0(a_0-1)\bigr],
\qquad a_0=(9d-1)/2.
\end{gathered}
\tag{5}
$$

The actual BFSS identities on the physical angular core are

$$
\begin{gathered}
a_\alpha^2-ha_\alpha=\mathcal U,
\qquad b_\alpha^2=2V,
\qquad \{a_\alpha+h,b_\alpha\}=2f,\\
K_\alpha^2+hK_\alpha'
=R(x):=x^{-2}\mathcal U+2xf+2x^4V,
\qquad \widehat L=-h^2\partial_x^2+R(x).
\end{gathered}
\tag{6}
$$

The last expression is independent of the charge label. The prime differentiates only the displayed radial coefficient. The same-charge square in (6) is taken before angular compression.

The retained projection satisfies

$$
\operatorname{Ran}P\subset
\bigoplus_{\ell\le C_0d}\mathcal H_\ell,
\qquad PVP\le C_1P.
\tag{7}
$$

Here $\mathcal H_\ell$ is the ordinary angular harmonic space, with the physical gauge condition and fermion fiber understood. The original common projection and its high-color, two-sided-potential replacement satisfy (7). The proof does not require $P$ to commute with ordinary degree or with potential multiplication.

The free angular operator $A_\alpha$ preserves ordinary harmonic degree. Its two possible eigenvalues at degree $\ell$ are $a_0+\ell$ and $1-a_0-\ell$. The actual $B_\alpha$ is a multiplier of ordinary polynomial degree at most three. Consequently, on every fixed enlargement of the degree range in (7),

$$
\|a_\alpha u\|+h\|\nabla_Su\|\le C\|u\|.
\tag{8}
$$

The full scalar estimate $0\le v\le4/9$ and $b_\alpha^2=2V$ give

$$
\|b_\alpha\|\le C\sqrt{d/N},
\qquad
\|K_\alpha(x)u\|\le C_I\Lambda_N\|u\|
\tag{9}
$$

on that degree range. Equation (9) is an estimate on an enlarged full angular space, not only on $\operatorname{Ran}P$. Its rank factor is kept explicitly.

Define the graph norm on the physical angular space by

$$
\|u\|_{\mathcal G_N}^2
=\|u\|^2+h^2\|\nabla_Su\|^2+\|\sqrt V\,u\|^2.
\tag{10}
$$

Equations (8)--(9) imply $\|u\|_{\mathcal G_N}\le C\Lambda_N\|u\|$ on every fixed degree enlargement. On $\operatorname{Ran}P$ itself, the sharper bound $\|Pu\|_{\mathcal G_N}\le C\|Pu\|$ follows from (7). These two estimates have different scopes.

## Full graph of the defect

For a retained Dirichlet form vector $\phi=P\phi$, the exact energy is

$$
\mathcal E[\phi]
=\frac1{16}\sum_{\alpha=1}^{16}\|q_\alpha\|^2,
\qquad q_\alpha=(h\partial_x-K_\alpha)\phi.
\tag{11}
$$

Assume first only $\mathcal E[\phi]\le\varepsilon\|\phi\|^2$. Each $q_\alpha$ has angular degree at most $C_0d+3$: its radial derivative term is in $\operatorname{Ran}P$, the free term preserves degree, and the potential term increases it by at most three. Also

$$
D_{\alpha\gamma}\phi
:=(K_\alpha-K_\gamma)\phi
=q_\gamma-q_\alpha.
\tag{12}
$$

Thus (11) bounds the full $L^2$ norms of $q_\alpha$ and $D_{\alpha\gamma}\phi$ by $C\sqrt\varepsilon\|\phi\|$. Applying (8)--(10) to these actual full images proves

$$
\begin{aligned}
\|a_\beta q_\alpha\|
+\|a_\beta D_{\alpha\gamma}\phi\|
&\le C\sqrt\varepsilon\|\phi\|,\\
\|b_\beta q_\alpha\|
+\|b_\beta D_{\alpha\gamma}\phi\|
&\le C\sqrt{d/N}\sqrt\varepsilon\|\phi\|,\\
\|q_\alpha\|_{L^2(I;\mathcal G_N)}
+\|D_{\alpha\gamma}\phi\|_{L^2(I;\mathcal G_N)}
&\le C\Lambda_N\sqrt\varepsilon\|\phi\|.
\end{aligned}
\tag{13}
$$

The first line of (2) follows. In particular, the small defect has a small full angular graph norm at the massive-window scale. No outgoing potential image has been replaced by a retained compression.

There is also a strong full-Hilbert version of the [curvature transport equation](core-defect-transport.md#full-weak-estimate). For distinct labels, let $C_\alpha$ be the actual unitary radial Clifford multiplier and $T_{\alpha\beta}=C_\alpha K_\beta C_\alpha$. The exact equation is

$$
h\partial_x(D_{\alpha\beta}\phi)
=T_{\alpha\beta}D_{\alpha\beta}\phi+D_{\alpha\beta}q_\beta.
\tag{14}
$$

Multiplication by $C_\alpha$ changes ordinary degree by at most one. Since it is unitary and commutes with scalar $V$, (8)--(9) bound $T_{\alpha\beta}$ by $C\Lambda_N$ on the enlarged degree range. Equations (12)--(14) therefore give

$$
\|h\partial_x(D_{\alpha\beta}\phi)\|_{L^2(I;\mathcal H_{\rm ang})}
\le C\Lambda_N\sqrt\varepsilon\|\phi\|.
\tag{15}
$$

This statement requires only the low-form premise, and strengthens the earlier dual-angular estimate to a full angular Hilbert norm, with the explicit factor $\Lambda_N$. For the low spectral range, the radial-equation estimate improves (15) further to $C(\varepsilon+h)\|\phi\|$.

## Second full image

Now take $\phi\in\operatorname{Ran}\Pi_\varepsilon$. Set

$$
W(x)=\frac1{16}\sum_\alpha(K_\alpha P)^*(K_\alpha P).
\tag{16}
$$

The positive-matrix radial identity proves

$$
\|h^2\phi''\|+\|W\phi\|
+\|W^{1/2}h\phi'\|
+\|h q_\alpha'\|
\le C(\varepsilon+h)\|\phi\|.
\tag{17}
$$

The derivative term in (17) keeps every angular component of the charge defect. More specifically, because $h\phi'\in\operatorname{Ran}P$ almost everywhere, (16) gives the exact equality

$$
\frac1{16}\sum_\beta\|K_\beta h\phi'\|^2
=\|W^{1/2}h\phi'\|^2.
\tag{18}
$$

Equations (17)--(18) bound each full $K_\beta h\phi'$ by $C(\varepsilon+h)\|\phi\|$. Use the charge defect before applying the second angular operator:

$$
K_\beta K_\alpha\phi
=K_\beta h\phi'-K_\beta q_\alpha.
\tag{19}
$$

The first term is controlled by (18), and the second by (13). This proves

$$
\|K_\beta K_\alpha\phi\|
\le C\bigl(\varepsilon+h+\Lambda_N\sqrt\varepsilon\bigr)\|\phi\|.
\tag{20}
$$

Applying (9) directly to the weaker estimate $\|K_\alpha\phi\|\le C\sqrt{\varepsilon+h}\|\phi\|$ would give only $O(h^{1/4})$ at the massive-window scale. The improvement to $O(h^{7/12})$ in (20) comes from the weighted derivative in (18), not from a uniform bound for $K_\beta$ on arbitrary outgoing vectors.

The same-charge identity (6) and the uniform full-column bound for $K_\alpha'P$ give $\|R\phi\|\le C\zeta_N\|\phi\|$. Equivalently, one can use the exact factorization directly:

$$
\widehat L\phi
=(-h\partial_x-K_\alpha)q_\alpha.
\tag{21}
$$

Equations (13) and (17) prove the bound for $\widehat L\phi$ in (2). Since the radial derivative preserves $\operatorname{Ran}P$,

$$
P\widehat L\phi=L_P\phi,
\qquad
(I-P)\widehat L\phi=(I-P)R\phi,
\qquad
\|(I-P)\widehat L\Pi_\varepsilon\|\le C\zeta_N.
\tag{22}
$$

Thus (22) also controls the full outgoing Hamiltonian column on the low spectral range. At each fixed rank, finite smooth angular support and the retained radial $H^2\cap H^1_0$ domain put $\phi$ in the full annular Hamiltonian domain, so (21)--(22) are strong $L^2$ identities. They impose no Dirichlet condition on $q_\alpha$: its endpoint value is generally $h\phi'$, and the charge image is not asserted to be a Dirichlet trial vector.

## Multiplier commutator

Commuting $b_\alpha$ through the same-charge anticommutator in (6) gives

$$
\begin{aligned}
2[b_\alpha,f]
&=[b_\alpha,\{a_\alpha+h,b_\alpha\}]\\
&=[b_\alpha^2,a_\alpha+h]
=-2[a_\alpha,V].
\end{aligned}
\tag{23}
$$

Subtract the label average to obtain the exact identity in (4). Both sides are multiplication operators, although $a_\alpha$ itself is first order.

For a real scalar $q$, the actual angular Leibniz rule has the form $[A_\alpha,q]=-C_\alpha c(G_\alpha)$, where $C_\alpha$ is unitary and $c(G_\alpha)^2=|\nabla_Sq|^2I$. Therefore

$$
\|[A_\alpha,v]u\|^2
=\int|\nabla_Sv|^2|u|^2,
\qquad
[a_\alpha,V]=N^{-1}[A_\alpha,v].
\tag{24}
$$

The actual force bound $|\nabla_Sv|^2\le8v$, together with $PvP\le C(N/d)P$, yields

$$
\|[a_\alpha,V]P\|^2
\le\frac8{N^2}\|PvP\|
\le\frac{C}{Nd}.
\tag{25}
$$

Centering costs only a fixed constant, proving (4). The bound holds on the whole retained angular range and hence also after radial integration. In particular, using $\|f\|\le4\sqrt2$,

$$
\|\delta b_\alpha(f\phi)\|
\le4\sqrt2\|\delta b_\alpha\phi\|
+\frac{C}{\sqrt{Nd}}\|\phi\|.
\tag{26}
$$

Equation (26) is a conditional full-image propagation statement for the centered potential constraint. If its full norm on $\phi$ were known to vanish, its full norm on $f\phi$ would vanish as well. Equation (26) alone gives no radial spectral localization of $f\phi$, and the bound (25) by itself gives no stronger force localization than the existing potential first moment. A separate actual bandwidth argument below controls the form energy of $f\phi$.

For completeness, the same-charge square also gives the exact full differential commutator

$$
\begin{aligned}
[\widehat L,K_\alpha]
&=-h^2K_\alpha''-2h^2K_\alpha'\partial_x
+h[K_\alpha',K_\alpha],\\
[K_\alpha,K_\alpha']&=3[a_\alpha,b_\alpha].
\end{aligned}
\tag{27}
$$

All mixed full columns $a_\beta a_\alpha P$, $a_\beta b_\alpha P$, and $b_\beta a_\alpha P$ are uniformly bounded, as proved in the [second-potential-moment calculation](core-approximate-variance.md#second-potential-moment). Thus (27), the bounded columns of $K_\alpha'$ and $K_\alpha''$, and $\|h\phi'\|\le C\sqrt{\varepsilon+h}\|\phi\|$ give

$$
\|[\widehat L,K_\alpha]\phi\|
\le C\bigl[h+h\sqrt{\varepsilon+h}+h^2\bigr]\|\phi\|
=O(h)\|\phi\|
\tag{28}
$$

at the massive-window scale. The $O(h)$ commutator is still larger than $\varepsilon$.

## Yukawa image below the radial scale

The same-charge algebra yields a small kinetic-Yukawa commutator without estimating a contracted derivative of the fermion multiplier. From (6),

$$
\begin{aligned}
2[a_\alpha,f]
&=[a_\alpha,\{a_\alpha+h,b_\alpha\}]\\
&=[a_\alpha^2,b_\alpha]+2h[a_\alpha,b_\alpha]\\
&=[\mathcal U,b_\alpha]+3h[a_\alpha,b_\alpha].
\end{aligned}
\tag{29}
$$

Let $E_\ell$ be the ordinary harmonic-degree projection and $E_{\le M}=\sum_{\ell\le M}E_\ell$. The scalar angular operator $\mathcal U$ has eigenvalue

$$
\mu_\ell=h^2(\ell+a_0)(\ell+a_0-1),
\qquad
|\mu_{\ell+s}-\mu_\ell|\le C h
\quad(\ell\le C_0d,\ |s|\le3).
\tag{30}
$$

Terms with a negative degree are omitted. Decompose the actual degree-three multiplier into its finitely many harmonic shifts,

$$
b_\alpha=\sum_{|s|\le3}b_{\alpha,s},
\qquad
b_{\alpha,s}=\sum_\ell E_{\ell+s}b_\alpha E_\ell,
\qquad
\|b_{\alpha,s}\|\le\|b_\alpha\|.
\tag{31}
$$

The norm bound follows from the orthogonality of the input degree blocks and of their output degree blocks for each fixed $s$. Apply (30) to each block in (31). Equations (9) and (30)--(31) prove

$$
\|[\mathcal U,b_\alpha]E_{\le C_0d}\|
\le C h\|b_\alpha\|
\le C h\sqrt{d/N}
=\frac{C}{\sqrt{Nd}}.
\tag{32}
$$

This estimate uses the full multiplier norm on the degree enlargement, so it remains valid when $P$ does not commute with degree. The mixed-column bound gives $\|[a_\alpha,b_\alpha]P\|\le C$. Combining (23), (25), (29), and (32), and using $h\le C/\sqrt{Nd}$, yields

$$
\boxed{
\|[a_\alpha,f]P\|
+\|[b_\alpha,f]P\|
+\sup_{x\in I}\|[K_\alpha(x),f]P\|
\le\frac{C_I}{\sqrt{Nd}}.
}
\tag{33}
$$

The multiplier $f$ is independent of $x$ and has uniformly bounded norm. For every retained low-form vector, not only an eigenvector, the full product rule is therefore

$$
(h\partial_x-K_\alpha)(f\phi)
=f q_\alpha-[K_\alpha,f]\phi,
\qquad
\mathcal E[f\phi]
\le C\left(\varepsilon+\frac1{Nd}\right)\|\phi\|^2.
\tag{34}
$$

This proves (4a). At fixed rank $f$ is a smooth physical angular multiplier of degree one. Hence $f\phi$ belongs to the full physical Dirichlet form domain and has zero radial trace. All terms in (34) retain their complete outgoing images. No radial or angular compression is made on $f\phi$.

There is an actual full-Hamiltonian spectral consequence. Let $\widehat\Pi_\tau=\mathbf1_{[0,\tau]}(\widehat L)$. Nonnegativity of the full Hamiltonian and (34) give

$$
\boxed{
\|(1-\widehat\Pi_\tau)f\Pi_\varepsilon\|
\le C\left(\frac{\varepsilon+(Nd)^{-1}}{\tau}\right)^{1/2}.
}
\tag{35}
$$

For example, $\tau=h^{5/4}=o(h)$ gives a norm loss $O(h^{1/8})$ at the massive-window scale. This is spectral capture for the full annular Hamiltonian; it is not capture in the retained projection $P$ or at energy $O(\varepsilon)$.

## Remaining separation

Let $\delta K_\alpha=K_\alpha-16^{-1}\sum_\beta K_\beta$, with the mean taken before compression. The full constraint and its derivative separate the fixed coefficients algebraically:

$$
\delta K_\alpha=x^{-1}\delta a_\alpha+x^2\delta b_\alpha,
\qquad
\delta b_\alpha=\frac{\delta K_\alpha'+\delta K_\alpha/x}{3x},
\qquad
\delta a_\alpha=\frac{2x\delta K_\alpha-x^2\delta K_\alpha'}3.
\tag{36}
$$

The estimates above control $\delta K_\alpha\phi$ and $(\delta K_\alpha\phi)'$, which are different from the coefficient derivative $\delta K_\alpha'\phi$. Indeed,

$$
h\delta K_\alpha'\phi
=h\partial_x(\delta K_\alpha\phi)
-\delta K_\alpha h\phi'.
\tag{37}
$$

Both terms on the right of (37) are $O(\varepsilon+h)\|\phi\|$ by (17)--(18). Division by $h$ therefore gives only $\|\delta K_\alpha'\phi\|=O(1)\|\phi\|$. The stronger angular graph images in (2) do not supply the additional $o(h)$ bound required in (37).

Likewise, the [mean-drift identity](core-constraint-propagation.md#mean-drift-separation) controls $\Pi_\varepsilon\xi P\delta a_\alpha P\Pi_\varepsilon$ and $\Pi_\varepsilon\xi P\delta b_\alpha P\Pi_\varepsilon$ by $O(h^{1/3})$ for bounded real radial multipliers $\xi$. It controls matrix elements between low states. Neither (2), (22), nor (28) transfers the full images $\delta a_\alpha\phi$ and $\delta b_\alpha\phi$ into a radial spectral range on which that estimate closes: $\zeta_N/\varepsilon$ diverges, and the available commutator scale is $h$ rather than $o(h)$.

There is a separate distinction between a low radial vector and the whole retained angular range. The identity $b_\alpha^2=2V$ implies

$$
(b_\beta b_\alpha)^*(b_\beta b_\alpha)=4V^2,
\qquad
\|b_\beta b_\alpha P\|=2\|VP\|.
\tag{38}
$$

The available angular first moment gives only $\|VP\|\le C\sqrt{d/N}$. The stronger established bound $\|V\phi\|\le C\|\phi\|$ applies to low radial form vectors. A compressed-potential spectral definition of $P$ cannot replace $VP$ by $PVP$ in (38); the outgoing component remains part of the identity.

The Yukawa image now has the sub-$h$ form and spectral control (34)--(35). The corresponding statement for $V\phi$ has not been proved here. Its full product rule contains $Vq_\alpha$, and the direct multiplier estimate for that term is only $C(d/N)\sqrt\varepsilon\|\phi\|=O(h^{1/3})\|\phi\|$. A scalar IMS calculation for retained low vectors must also retain $(I-P)\widehat L\phi$ from (22); the retained eigen-equation cannot be used as the full equation after multiplication by $V^2$.

The new full graph estimates and Yukawa-image control therefore quantify the outgoing error without removing the central constraint-separation problem. Further progress requires an actual estimate that controls the full centered kinetic and potential images, or an independent count mechanism that uses their cancellation. No variance gap, invariant potential-kernel bundle, or rank bound is supplied here.
