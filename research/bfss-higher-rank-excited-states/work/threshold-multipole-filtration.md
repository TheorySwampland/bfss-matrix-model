# Threshold multipole filtration

Date: 2026-10-12. Status: new research derivation, not independently reviewed. This note combines the existing actual-eigenfunction residual gain with a radial inverse above its first weighted endpoint. It removes the Schwartz-source hypothesis from the finite multipole classification at an admitted SU(3) threshold. The conclusions remain conditional on the local extraction and reconstruction results cited below; they construct no positive eigenvalue.

## Result

Fix an actual SU(3) eigenvalue $E>0$ and an exact superspin/color sector $(\kappa,\chi)$ with $\kappa_3>6$. Use the complete internal energy-$E$ multiplets and the smooth recoupling of [threshold channel decay](threshold-channel-decay.md#smooth-positive-energy-recoupling). Let

$$
\mathscr L_{E,\kappa,\chi}
=\{\ell\ge0:N_{E,\kappa,\chi}(\ell)>0\}
=\{\ell_1<\cdots<\ell_m\}.
\tag{1}
$$

This set is finite. If it is empty, the existing nonadmitted-threshold theorem already makes every eigenvector in the sector Schwartz. Suppose it is nonempty and put $L=\ell_m$.

For every such actual eigenvector $\psi$, precisely one of the following occurs:

* $\psi$ is Schwartz in the full ambient matrix coordinates.
* There is an admitted degree $\ell_j\in\mathscr L_{E,\kappa,\chi}$ such that

    $$
    \boxed{
    \int\langle X\rangle^p|\psi(X)|^2\,dX<\infty
    \quad\Longleftrightarrow\quad
    0\le p<2\ell_j+5,
    \qquad p\ge0.
    }
    \tag{2}
    $$

The second alternative is determined by the first nonzero member of a finite sequence of actual threshold multipole maps. Each map is defined only after preceding cancellations have supplied the moments needed to define it. No Schwartz residual is assumed.

In particular there is a finite full-eigenfunction criterion:

$$
\boxed{
\psi\in\mathcal S
\quad\Longleftrightarrow\quad
\langle X\rangle^{L+5/2}\psi\in L^2.
}
\tag{3}
$$

The multipole kernels are reducing supersymmetric subspaces of the fixed eigenspace. They therefore select complete positive-energy supermultiplets. Supersymmetry imposes exact intertwining relations on each obstruction, but does not force an admitted obstruction to vanish.

## Existing analytic input

Write $r=\langle y\rangle$, $K=H_2-\Delta_y/2$, $Q_E=\mathbf1_{\{E\}}(H_2)$, and let $P$ be the exact channel superspin/color projector. Denote the extraction operator by $\mathcal C$ to distinguish it from the angular bound $L$. For one fixed extraction define

$$
u=Q_EP\mathcal C\psi,
\qquad
g=Q_E\left[1-(1+E)(1+K)^{-1}\right]P\mathcal C\psi.
\tag{4}
$$

The exact threshold equation is

$$
\frac{|p|^2}{2}\widehat u(p)
=\left(1+E+\frac{|p|^2}{2}\right)\widehat g(p).
\tag{5}
$$

The following are the inputs from [actual threshold complement reconstruction](threshold-complement-reconstruction.md), its lowered-cutoff extension, and [the polynomial bootstrap](high-superspin-polynomial-moment.md):

* If the full eigenvector and its finite normalized-charge orbit have weight $a\ge0$, then $r^{a+5/2}g\in L^2$. The projected charge defects $Q_EP(S_\alpha\mathcal C-\mathcal C Q_\alpha)\psi$ have the same weight.
* Away from the internal energy $E$, division gives output center weight $a+1/2$. The superspin projection error has weight $a+1$, and the actual fast complement has weight $a+3/2$.
* If the threshold coefficient also has weight $a+1/2$, reconstruction gives the full ambient weight $a+1/2$. The weighted eigenvalue identity propagates any established full weight to the entire finite charge orbit.
* All finite full spatial moments imply ambient Schwartz regularity by the elliptic argument in the polynomial bootstrap.

Each prescribed finite range of weights can use one fixed sufficiently small tube, one extraction, and finitely many fast-kernel orders. Arbitrarily many weights need not share one tube. The proof of (3) below explicitly accommodates this distinction.

## Finite angular range

On the relevant complete internal energy-$E$ fiber, the smooth Fourier multiplier $U_E(p)$ satisfies

$$
U_E(p)^*S_\alpha(p)U_E(p)
=\sqrt{E+|p|^2/2}\,a_\alpha.
\tag{6}
$$

Both $U_E$ and $U_E^*$ preserve every finite center-weight space. They commute with $|p|^2$ and intertwine the exact superspin action with the action on

$$
\bigoplus_\eta
V_\eta\otimes\mathbb C^{n_{E,\eta}}
\otimes F_{\mathrm{rel}}\otimes L^2(\mathbb R^9),
\qquad F_+=44\oplus84,\quad F_-=128.
\tag{7}
$$

The active Clifford module $F_a$ is separate. In this frame the admissible degrees are exactly

$$
N_{E,\kappa,\chi}(\ell)
=\sum_{\eta,\epsilon:\ \epsilon(-1)^\ell=\chi}
n_{E,\eta}
\dim\operatorname{Hom}_{\operatorname{Spin}(9)}
\left(V_\kappa,V_\eta\otimes F_\epsilon\otimes\mathcal H_\ell\right).
\tag{8}
$$

Every relevant complete internal multiplet lies in the compact-resolvent internal sum $\Pi_{>2}$, since $\kappa_3>6$ implies that all its ordinary constituents have second coordinate greater than two. Thus only finitely many $\eta$ and multiplicities occur at this fixed energy.

For each constituent $V_\mu\subset V_\eta\otimes F_\epsilon$, tensor reciprocity gives

$$
V_\kappa\subset V_\mu\otimes\mathcal H_\ell
\quad\Longrightarrow\quad
\mathcal H_\ell\subset V_\kappa\otimes V_\mu^*.
\tag{9}
$$

The right side is finite dimensional. More explicitly its first-coordinate weight bound gives $\ell\le\kappa_1+\mu_1\le\kappa_1+\eta_1+2$. Therefore (1) is finite; a usable upper bound is

$$
L\le\left\lfloor\kappa_1+\max_\eta\eta_1+2\right\rfloor.
\tag{10}
$$

There is no expansion of $U_E$ followed by an assumption that its angular degree remains fixed. The exact conjugated superspin action itself gives (7)–(8), at every radius. Consequently the transformed coefficient and source have precisely a finite collection of scalar orbital degrees. The smooth multiplier can mix the original orbital coordinates; its exact representation identity and its weight bounds are what justify working in the transformed frame.

Write $\widetilde u=\mathcal F^{-1}U_E^*\widehat u$ and $\widetilde g=\mathcal F^{-1}U_E^*\widehat g$. Equation (5) is unchanged for these two vectors, and all their polynomial-weight properties agree with those of $u,g$.

## Radial inverse beyond the endpoint

For a scalar harmonic degree $\ell$ in dimension nine, including any finite Hilbert multiplicity, put

$$
\mathcal L_\ell
=-\partial_r^2-\frac8r\partial_r
+\frac{\ell(\ell+7)}{r^2},
\qquad b_\ell=\ell+\frac52.
\tag{11}
$$

Here the $r$ in the radial formula is $|y|$; inhomogeneous weights remain $\langle y\rangle$. Its regular, decaying inverse is

$$
\mathcal L_\ell^{-1}h(r)
=\frac1{2\ell+7}\left[
r^{-\ell-7}\int_0^r t^{\ell+8}h(t)\,dt
+r^\ell\int_r^\infty t^{1-\ell}h(t)\,dt
\right].
\tag{12}
$$

For $s>b_\ell$, the assumption $\langle r\rangle^{s+2}h\in L^2(r^8dr)$ makes

$$
M_\ell(h)=\int_0^\infty r^{\ell+8}h(r)\,dr
\tag{13}
$$

absolutely convergent. If it is zero, replace the first integral in (12) by minus its integral from $r$ to infinity. With logarithmic radius $r=e^x$, define

$$
w(x)=r^{s+9/2}\mathcal L_\ell^{-1}h(r),
\qquad z(x)=r^{s+13/2}h(r),
\qquad
\alpha=b_\ell-s<0,\qquad\beta=\ell+\frac92+s>0.
\tag{14}
$$

Then

$$
w(x)=\frac1{2\ell+7}\int_0^\infty
\left(e^{-\beta t}-e^{\alpha t}\right)z(x+t)\,dt.
\tag{15}
$$

The kernel has one sign, because $\beta>-\alpha$. Its $L^1$ norm is exactly $1/[(-\alpha)\beta]$. Young's inequality proves

$$
\boxed{
\|r^s\mathcal L_\ell^{-1}h\|_{L^2(r^8dr)}
\le
\frac{\|r^{s+2}h\|_{L^2(r^8dr)}}
{|b_\ell-s|(\ell+9/2+s)},
\quad s>b_\ell,\quad M_\ell(h)=0.
}
\tag{16}
$$

For $0\le s<b_\ell$, the existing inverse estimate has the identical bound without a cancellation condition. The inhomogeneous version follows by combining the estimate at $s$ with the estimate at zero. General sources follow by approximation in the $\langle r\rangle^{s+2}$ norm, preserving (13) by subtracting a fixed compactly supported smooth source with the required moment. The moment is a continuous functional on that source space. Convergence at output weight zero identifies the limit with the given $L^2$ inverse; an $L^2$ solution of the homogeneous Laplace equation is zero.

Thus one canceled radial moment allows passage through the only weighted endpoint of that fixed angular degree. There is no sequence of further radial obstructions within the same degree.

For the nonzero case, let $\eta(r)$ vanish near zero and equal one for large $r$, and put $v_\ell=\eta(r)r^{-\ell-7}$. The source $\mathcal L_\ell v_\ell$ is compactly supported and has moment $2\ell+7$. Subtract it with coefficient $M_\ell(h)/(2\ell+7)$ and apply (16). For every $s>b_\ell$ for which the source has weight $s+2$,

$$
\boxed{
\mathcal L_\ell^{-1}h
=\frac{M_\ell(h)}{2\ell+7}\eta(r)r^{-\ell-7}+R,
\qquad \langle r\rangle^sR\in L^2.
}
\tag{17}
$$

This is a weighted $L^2$ expansion and requires only the displayed finite source weight. It is not a pointwise asymptotic statement.

## Actual finite filtration

Choose one extraction with all finite orders needed through input weight $L+3$. In the smooth frame decompose $\widetilde g$ into the finite degrees (1). The threshold equation is

$$
\widetilde u=\widetilde g+2(1+E)(-\Delta_y)^{-1}\widetilde g.
\tag{18}
$$

At the first degree $\ell_1$, the established angular-refined threshold argument gives every full input weight $a<b_{\ell_1}$. Consequently its source has every weight $a+5/2<\ell_1+5$. Choose $0<\varepsilon<1/2$ and $a=b_{\ell_1}-\varepsilon$. The source weight is $\ell_1+5-\varepsilon>\ell_1+9/2$, so its degree-$\ell_1$ moment is defined. Formula (17), with $s=\ell_1+3-\varepsilon>b_{\ell_1}$, gives

$$
\widetilde u_{\ell_1}
=\frac{2(1+E)}{2\ell_1+7}
M_{\ell_1}(\widetilde g_{\ell_1})
\eta(r)r^{-\ell_1-7}+R_{\ell_1},
\qquad \langle r\rangle^sR_{\ell_1}\in L^2.
\tag{19}
$$

If this moment is nonzero, orthogonality of the angular and multiplicity components implies that $\widetilde u$ fails weight $b_{\ell_1}$. A full eigenfunction with that weight would yield a threshold coefficient with the same weight, by weighted extraction, the gapped exact projector, and the smooth recoupling. Hence the full eigenfunction also fails that weight. Its already-proved weights below $b_{\ell_1}$ give (2).

If the moment is zero, (16) crosses the endpoint. For every higher admitted degree, $s<\ell_1+3<b_{\ell_2}$, so its ordinary inverse estimate applies. The source weight $s+2=a+5/2$, the nonthreshold gain, projection error, and actual complementary estimate therefore reconstruct the full weight $s>b_{\ell_1}$. Repeated half-power gains now continue up to the next admitted endpoint. At an already canceled degree (16) applies; at a degree whose endpoint is still ahead the original inverse estimate applies. A step can be made slightly smaller to avoid landing exactly on an endpoint.

Repeat this procedure at $\ell_2$, then $\ell_3$, and so on. At stage $j$ all full weights $a<b_{\ell_j}$ are available; the source has weight $\ell_j+5-\varepsilon$, which defines the next moment. If it is nonzero, the exact full moment range is (2) with $\ell_j$. If it vanishes, the same argument crosses this endpoint. No source moment is evaluated before its absolute convergence has been proved.

In the fixed eigenspace $\mathfrak E_{E,\kappa,\chi}$, this constructs linear maps $\mathcal M_j$ and a finite filtration

$$
\mathfrak E^{(0)}=\mathfrak E_{E,\kappa,\chi},
\qquad
\mathcal M_j:\mathfrak E^{(j-1)}\longrightarrow\mathscr T_{\ell_j},
\qquad
\mathfrak E^{(j)}=\ker\mathcal M_j.
\tag{20}
$$

The target records the finite internal and degree-$\ell_j$ harmonic moment. Coefficients are taken against conjugate spherical harmonics, so the maps are complex-linear; the invariant self-duality of $\mathcal H_{\ell_j}$ identifies the resulting dual harmonic representation with the one in (8). Intrinsically,

$$
\boxed{
\mathfrak E^{(j)}
=\{\psi\in\mathfrak E_{E,\kappa,\chi}:
\langle X\rangle^{\ell_j+5/2}\psi\in L^2\}.
}
\tag{21}
$$

Although the coefficient maps use an extraction, their kernels in (21) are intrinsic.

## Final endpoint and Schwartz regularity

Suppose the full eigenfunction has weight $b_L=L+5/2$. For any extraction suited to the next finite bootstrap step, the threshold coefficient has this weight. The new residual estimate gives its source weight $L+5$, so every moment (13) for $\ell\le L$ is defined. If any such moment were nonzero, (17) would contradict the known coefficient weight $b_L\ge b_\ell$. Thus every admitted moment vanishes for this extraction.

Equation (16) now applies at output weight $b_L+1/2$ to every degree. Reconstruction gives that full weight. At every later step one may choose a new tube and extraction with the finitely many required kernel orders: the already-established full weight $b_L$ forces all of its admitted moments to vanish by the same argument. The half-power gain therefore iterates to every finite weight. Ambient elliptic regularity makes $\psi$ Schwartz.

This proves (3), (2), and

$$
\mathfrak E^{(m)}
=\mathfrak E_{E,\kappa,\chi}\cap\mathcal S.
\tag{22}
$$

It does not require an all-order fixed tube or an all-order fixed fast-kernel construction.

## Charge compatibility

The coefficient maps satisfy a stronger algebraic property than mere invariance of their kernels. On the fixed source eigenspace write $Q_\alpha=\sqrt E\,c_\alpha$, with $\{c_\alpha,c_\beta\}=2\delta_{\alpha\beta}$. Let

$$
D_\alpha=S_\alpha u-\sqrt E\,u c_\alpha,
\qquad t=|p|^2/2.
\tag{23}
$$

Here $u$ is viewed as the extraction map on the eigenspace. Multiplying the exact defect identity by $t$ and using (5) gives

$$
t\widehat D_\alpha
=(1+E+t)\left(S_\alpha\widehat g-\sqrt E\,\widehat g c_\alpha\right).
\tag{24}
$$

In the smooth frame it becomes

$$
t\widehat{\widetilde D}_\alpha
=(1+E+t)\left(
\sqrt{E+t}\,a_\alpha\widehat{\widetilde g}
-\sqrt E\,\widehat{\widetilde g}c_\alpha\right).
\tag{25}
$$

At stage $j$, both the transformed source and defect have center weight $\ell_j+5-\varepsilon$ with $0<\varepsilon<1/2$. Their Fourier transforms therefore have continuous derivatives through order $\ell_j$. The degree-$\ell_j$ harmonic part of the Taylor polynomial of a function divisible by $t$ is zero. Also $\sqrt{E+t}-\sqrt E$ is divisible by $t$. Taking that harmonic part in (25) consequently proves

$$
\boxed{a_\alpha\mathcal M_j=\mathcal M_jc_\alpha.}
\tag{26}
$$

The equivalent radial moment differs by only a nonzero degree-dependent normalization and Fourier phase. Ordinary rotation and color covariance of the extraction, recoupling, and harmonic projection give their corresponding intertwining identities as well.

The fixed eigenspace has finite multiplicity by the previously established bounded-energy point-spectrum result in the high-superspin sum. Write

$$
\mathfrak E^{(j-1)}\cong
F_c\otimes V_\kappa\otimes\mathbb C^{q_{j-1}}.
\tag{27}
$$

After choosing the irreducible multiplicity decomposition of its target, the Clifford and Spin(9) Schur lemmas give

$$
\boxed{
\mathcal M_j=I_F\otimes I_{V_\kappa}\otimes B_j,
\qquad
B_j:\mathbb C^{q_{j-1}}
\longrightarrow\mathbb C^{N_{E,\kappa,\chi}(\ell_j)}.
}
\tag{28}
$$

Thus every obstruction kernel and every nonzero singular-value space comprises complete supermultiplets. In particular

$$
\|\mathcal M_jc_I\psi\|=\|\mathcal M_j\psi\|,
\qquad
q_{j-1}-q_j\le N_{E,\kappa,\chi}(\ell_j),
\tag{29}
$$

and

$$
\dim\left(\mathfrak E_{E,\kappa,\chi}/
(\mathfrak E_{E,\kappa,\chi}\cap\mathcal S)\right)
\le256\dim V_\kappa
\sum_{\ell\in\mathscr L_{E,\kappa,\chi}}
N_{E,\kappa,\chi}(\ell).
\tag{30}
$$

If the extraction preserves an additional fermion grading, the matrices $B_j$ respect its matching multiplicity blocks. This adds a selection rule and does not alter the cancellation argument.

## Algebraic limitation

Even Schwartz charge defects and exact normalized-charge compatibility permit a nonzero admitted multipole. In the smooth frame choose a nonzero degree-$\ell$ harmonic polynomial map $T_\ell(p)$ satisfying the admitted Spin(9)/color condition and $a_\alpha T_\ell=T_\ell c_\alpha$. Let $\zeta$ be radial, smooth, compactly supported, and equal to one near zero. Set

$$
\widehat{\widetilde u}(p)=\frac{\zeta(p)T_\ell(p)}t,
\qquad
\widehat{\widetilde h}(p)=t\widehat{\widetilde u}(p)
=\zeta(p)T_\ell(p).
\tag{31}
$$

The coefficient is in $L^2(\mathbb R^9)$. Its exact charge defects are

$$
\widehat{\widetilde D}_\alpha(p)
=\frac{a_\alpha\widehat{\widetilde h}(p)}
{\sqrt{E+t}+\sqrt E},
\tag{32}
$$

which are smooth and compactly supported. Its regularized residual is $\widehat{\widetilde g}=\widehat{\widetilde h}/(1+E+t)$, also smooth and compactly supported, with a nonzero degree-$\ell$ harmonic moment. Applying $U_E$ preserves the symmetry identities and Schwartz regularity of these sources and defects. The coefficient still has the exact moment ceiling $2\ell+5$.

This is an abstract channel extraction from a finite positive-energy supermultiplet, not an actual BFSS eigenfunction. If an additional source grading is prescribed, choose a matching target multiplicity block; without that extra choice the example asserts compatibility with the Clifford, Spin(9), and color actions. It shows that the undetermined matrices $B_j$ in (28) contain dynamical information. Neither the charge algebra, the finite angular restriction, nor unlimited source decay sets them to zero. A new BFSS identity or a separate spectral construction would be needed to determine them.
