# Energy constraint for adaptive quadratic extraction

The rank-adaptive quadratic row encounters a quantitative analytic obstruction before its improved tree geometry reaches the scale $a\asymp h^{1/6}$. A commuting background with bounded Hilbert--Schmidt radius has an allowed high-quadratic split with $k\asymp a^{-2}$, nearest cross-block root distance $d\asymp a^3$, and quadratic spectral gap $\Delta\asymp a^4$. The actual modified vacuum and the complete finite source retain these small root distances. A physical Dirichlet tube also has a lower bound that includes its full normal dimension.

These are necessary conditions for particular actual capture and return constructions. They do not exhibit a low-energy BFSS state on the bad background, and do not disprove finite-mass accumulation or a different native extraction. In particular, no pointwise occupation estimate is substituted for the original mass-window hypothesis. All retained children remain ordinary interacting children; this note does not replace their forms or their original Gram by a kernel count.

This is a batch-67 derivation, pending independent review. The [adaptive descent](core-quadratic-adaptive-descent.md), [exact physical slice](core-quadratic-slice.md), and [complete finite source](core-quadratic-mass-coefficient.md) are used at their stated scopes. The new physical tube bound below is proved directly in the original Cartesian spinor space.

## Parameter and dense background

Use the inherited parent parameters and distinguish the physical mass scale from a normal dimension:

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad \varepsilon=h/s,\qquad
\mathfrak m=hN^{-4/3}.
\tag{1}
$$

For an even integer $M<N$, put

$$
\begin{aligned}
d_M&=\sqrt{\frac{12}{M(M^2-1)}},&
x_j&=d_M\left(j-\frac{M+1}{2}\right),\\
b_1&=\operatorname{diag}(x_1,\ldots,x_M,0,\ldots,0),&
b_i&=0\quad(i>1),\qquad a=M^{-1/2}.
\end{aligned}
\tag{2}
$$

This tuple is traceless, commuting, and has $|b|_{\rm HS}=1$. Consider an actual high-quadratic cut with threshold

$$
t\in[a^2/1296,2a^2/1296],\qquad
P=\mathbf1_{(t,\infty)}(b_1^2),\qquad Q=1-P.
\tag{3}
$$

Take $t$ off the spectrum. For all sufficiently large $M$, both boundary magnitudes are bounded above and below by constant multiples of $a$. Consequently, if $M=o(N)$,

$$
k=\operatorname{rank}P\asymp M=a^{-2},\qquad
n=N-k\asymp N,\qquad
d_{e_0}=d_M\asymp a^3,\qquad
\Delta:=\min\operatorname{spec}(b_{1,P}^2)
-\max\operatorname{spec}(b_{1,Q}^2)\asymp a^4.
\tag{4}
$$

Here $e_0=(r_0,s_0)$ is a same-sign adjacent cross-block pair. The last relation follows from $(x_{r_0}^2-x_{s_0}^2)=(x_{r_0}+x_{s_0})d_M$. There are also $k(N-M)$ cross-block pairs from a nonzero high color to a zero color, each with root distance comparable to $a$. These conclusions hold throughout the specified threshold interval, rather than for a threshold chosen to avoid a particular bad pair.

The geometry in (2)--(4) has zero background curvature. Thus its small root distance is not removed by the small-curvature collar alone. It remains a geometric background, not an asserted member of the physical low-energy spectral image.

## Physical tube bound

Write an actual quadratic slice as $y=b+z$, with $z=E_bt\in\ker L_b$. Let

$$
q=2kn,\qquad d_\perp=8q=16kn,\qquad
\mathcal A_0=L_bV_b,\qquad
\mathcal A_y=\mathcal A_0+R_zZ_z.
\tag{5}
$$

The maps use the notation of the exact slice: $R_z\beta=\sum_i\{\beta_i,z_i\}$ and $Z_z\xi=([\xi,z_i])_i$. A fixed real complex-structure factor in $\mathcal A_0$ does not affect its singular values. Suppose the background quadratic gap is at least $\Delta>0$. On a tube $|z|\le R$,

$$
\|\mathcal A_0^{-1}\|\le\Delta^{-1},\qquad
\|\mathcal A_0^{-1}R_zZ_z\|\le C R^2/\Delta=:\rho.
\tag{6}
$$

Take $R^2\le c\Delta$, for a sufficiently small absolute constant $c$. The exact Cartesian measure in these coordinates is

$$
dy=j(b,t)\,db\,dt\,d\dot g,\qquad
j(b,t)=\frac{|\det_{\mathbb R}\mathcal A_y|}
{\sqrt{\det_{\mathbb R}(L_bL_b^*)}}.
\tag{7}
$$

Consider the radial vector field $X=t\cdot\partial_t$ at fixed $b$ and $\dot g$. Its ambient Cartesian pushforward is $\operatorname{Ad}_g z$, so $|X|=|z|$. Since $R_zZ_z$ is homogeneous of degree two and the denominator in (7) is independent of $t$,

$$
\begin{aligned}
\operatorname{div}_{dy}X
&=d_\perp+2\operatorname{Tr}_{\mathbb R}
 [\mathcal A_y^{-1}R_zZ_z],\\
\left|\operatorname{Tr}_{\mathbb R}
 [\mathcal A_y^{-1}R_zZ_z]\right|
&\le q\frac{\rho}{1-\rho},\qquad
\operatorname{div}_{dy}X\ge d_\perp/2.
\end{aligned}
\tag{8}
$$

For a smooth physical spinor $u$ compactly supported in this tube and in the coordinate patch, integration by parts in the original Cartesian fermion frame gives

$$
\frac{d_\perp}{2}\|u\|^2
\le-2\operatorname{Re}\int\langle u,Xu\rangle\,dy
\le2R\|u\|\|\nabla_yu\|.
\tag{9}
$$

The fermionic Gauss constraint does not change this identity. The vector field is an actual ambient vector field, and the original spinor frame is fixed. Equivalently, a moving frame must retain its full metric connection. Thus

$$
\boxed{\quad
q_{\rm kin}[u]=\frac{h^2}{2}\|\nabla_yu\|^2
\ge\frac{h^2d_\perp^2}{32R^2}\|u\|^2.
\quad}
\tag{10}
$$

This extends by closure to the physical Dirichlet form domain on the tube. A finite chart partition is unnecessary: the radial field is invariant under changes of normal frame and under the residual block gauge. Compact support or the Dirichlet closure supplies the boundary condition.

Suppose also that the actual Cartesian support has $|y|\le R_{\rm safe}$. The quartic bosonic potential is nonnegative. The Yukawa multiplication operator obeys

$$
\|V_F(y)\|\le C\lambda N^{3/2}|y|
\le C_0R_{\rm safe}=:V_{\rm safe}.
\tag{11}
$$

Indeed, the one-particle matrix is a fixed Clifford sum of $\operatorname{ad}y_i$. Its Hilbert--Schmidt norm is at most $C\sqrt N|y|$, its dimension is $O(N^2)$, and its trace norm is at most $CN^{3/2}|y|$. The norm of its fermionic quantization is bounded by a fixed multiple of that trace norm. Here $\lambda N^{3/2}=N/\sqrt{N^2-1}$ is uniformly bounded. Equations (10)--(11) give the full physical bound

$$
\boxed{\quad
q_{\rm phys}[u]\ge
\left[\frac{h^2d_\perp^2}{32R^2}-V_{\rm safe}\right]\|u\|^2.
\quad}
\tag{12}
$$

No oscillator vacuum, frozen slow vector, averaged charge, or omitted Spin term enters (12).

## Original Gram consequence

Let $\mathcal E$ be an actual input subspace, and let $Z_\alpha$ be physical analysis rows whose outputs belong to the tube domains above. Their spectral and scalar labels may be continuous. Suppose their already paid physical form row satisfies

$$
\int q_{{\rm phys},\alpha}[Z_\alpha u]\,d\alpha
\le E\mathfrak m\|u\|^2,\qquad u\in\mathcal E.
\tag{13}
$$

For each row set $g_\alpha=h^2d_{\perp,\alpha}^2/(32R_\alpha^2)-V_{{\rm safe},\alpha}$. Physical nonnegativity and (12) imply, for every $g_*>0$,

$$
\boxed{\quad
\int_{g_\alpha\ge g_*}Z_\alpha^*Z_\alpha\,d\alpha
\le\frac{E\mathfrak m}{g_*}I_{\mathcal E}.
\quad}
\tag{14}
$$

This is an operator Gram bound on the original subspace. In particular, a row with original Gram bounded below by $c_0I_{\mathcal E}$ cannot have all its outputs in these tubes unless $g_*\le E\mathfrak m/c_0$. The statement is conditional on the actual paid row (13); it does not assume that an arbitrary scalar localization has negligible IMS cost.

On the dense geometry, take $R^2\le c\Delta\asymp a^4$. Since $d_\perp\asymp Na^{-2}$, (12) becomes

$$
g\ge c_1N^{-2}a^{-8}-V_{\rm safe}.
\tag{15}
$$

At $a\asymp N^{-1/3}\asymp h^{1/6}$ this is $g\ge c_2N^{2/3}-V_{\rm safe}$. If one imposes the stronger uniform geometric tube $R\lesssim d_M\asymp a^3$, the first term is instead at least $c_3N^{-2}a^{-10}\asymp N^{4/3}$. Consequently, constant original Gram and an $O(\mathfrak m)$ physical form row are incompatible with these high-rank narrow tubes at the critical scale.

For bounded $R_{\rm safe}$, merely avoiding a growing positive lower bound in the quadratic-gap tube requires

$$
Na^4\gtrsim1,\qquad
a\gtrsim N^{-1/4}\asymp h^{1/8}.
\tag{16}
$$

This necessary condition uses the full Yukawa bound and therefore is conservative. It applies to the stated physical tube architecture; it does not say that all relevant low-energy configurations have this rank or this gap.

## Complete finite source at a small root

The following calculation concerns the complete leading finite source with its uncut modified Gaussian and Slater section. It does not identify the frozen inverse with the actual minimal native inverse. At a collinear commuting background, write $d_e=|x_r-x_s|$ for a cross root, and let $\nu_e=\nabla_{\rm Cartan}d_e$ in the complete traceless diagonal slow space. Then $|\nu_e|^2=2$. Both internal child Cartan spaces are included in this statement.

The quadratic constraint on root $e$ is $(x_r+x_s)z_1=0$, so its normal space has eight complex transverse coordinates. A nonzero quadratic gap ensures $x_r+x_s\ne0$. Its actual modified frozen Gaussian is

$$
\Omega_{B,e}(z_e)=\left(\frac{d_e}{\pi\varepsilon}\right)^4
\exp\left(-\frac{d_e|z_e|^2}{2\varepsilon}\right).
\tag{17}
$$

This formula also holds when the selected spinor direction has a nonzero component along the spatial axis. The resulting magnetic cross term is a color rotation, which annihilates the radial Gaussian. The selected symbol remains in its admitted nondegenerate angular collar. The occupied Slater space depends on the sign and spatial direction of the root, and is constant under its positive radial variation. At this commuting background $B_{s0}=0$, so the actual graph-modified frozen oscillator has no additional curvature correction.

For an explicit verification, put $\mu=v^{\mathsf T}\Gamma^1v$, $A_i=\Gamma^iv$ and $B_i=\Gamma^{1i}v$ for $i>1$. Real Clifford symmetry gives $A_i^{\mathsf T}A_j=B_i^{\mathsf T}B_j=\delta_{ij}$ and $A_i^{\mathsf T}B_j=-\mu\delta_{ij}$. The bosonic square is therefore an isotropic oscillator plus its color-rotation generator. The complex kinetic/potential combinations acting on (17) are mutually isotropic and have positive anticommutator eigenvalues proportional to $1\pm\mu$. For $|\mu|<1$ they define a unique normalized fermionic vacuum and annihilate $\Omega_B\Omega_F$. This proves the actual selected-vacuum formula, including the magnetic term.

Put $y_e=\sqrt{d_e/\varepsilon}\,z_e$ and include all other root vacua and the full fermionic vacuum in the following vectors:

$$
b_e=\frac{|y_e|^2-8}{\sqrt8}\Omega,\qquad
\langle b_e,b_f\rangle=\delta_{ef},\qquad
\partial_{d_e}\Omega=-\frac{\sqrt2}{d_e}b_e.
\tag{18}
$$

Indeed, under $|\Omega|^2$, $\mathbb E|y_e|^2=8$ and $\operatorname{Var}(|y_e|^2)=8$. The $b_e$ are neutral isotropic two-boson vectors.

Retain all the words in the accepted complete source:

$$
\begin{aligned}
B_0/h=Q_0\biggl[&-i\sum_a\theta_s(C_se_a)
(\nabla_a^{\rm intr}+Y_a^{\rm old})\Omega
+\mathfrak G_0\Omega+\theta_s(B_{s2}(E_bx))\Omega\\
&-\widehat E'S_1\Omega
+\frac12\theta_s(T_x^*T_xB_{s0})\Omega\biggr]
=\sum_\mu\theta_\mu n_\mu .
\end{aligned}
\tag{19}
$$

Here $Q_0=1-|\Omega\rangle\langle\Omega|$, $\widehat E'=E'/\sqrt\lambda$, and the density is already combined with the full Gauss term in $\mathfrak G_0$. For an orthonormal traceless diagonal color generator $t_a$, let $u_a=\Gamma^1v\otimes t_a$ be the radial slow kinetic Clifford direction. Write $P_b$ for the projection onto the span of the $b_e$. The entire projected source, including all slow Clifford coefficients, is

$$
\boxed{\begin{aligned}
P_bB_0&=i\sqrt2h\sum_e|b_e\rangle
\frac{\theta_s(\Gamma^1v\otimes\nu_e)}{d_e},\\
\langle b_e,n_{u_a}\rangle
&=i\sqrt2\,\frac{\nu_{e,a}}{d_e}.
\end{aligned}}
\tag{20}
$$

To prove the full first line of (20), consider every word of (19). The exact old shear is $-E_b^*V_b(L_bV_b)^{-1}R_z\beta$, which vanishes for every slow $\beta$ at the collinear point because $E_b^*V_b=0$. Its symmetric fast divergence also vanishes. The bank $b_e$ is torus-neutral, so a charged off-diagonal slow color cannot occur in its coefficient. Every remaining Cartan variation stays in a commuting tuple. Its longitudinal variation gives the frequency derivative in (18); a transverse variation changes only the root direction to first order. The resulting normal-frame angular term has zero isotropic Gaussian projection, and a Slater variation creates a fermion pair. Thus the intrinsic word contributes precisely the first line of (20). The combined Gauss/density word has no boson creation, and the isotropic projection of normal quadratic curvature is zero because its spatial coefficient is antisymmetric. The last word of (19) vanishes since $B_{s0}=0$.

The graph Spin word requires a further calculation to exclude transverse slow coefficients in the same bank. Let $J_{\rm col}$ be the real complex structure on a root color plane. Up to ordering signs, $H_e=J_{\rm col}/d_e$ and the Cartan part of $Z_z^*$ has color factor $J_{\rm col}z$, so $H_eZ_z^*$ has factor $-z/d_e$, with no remaining color rotation. The same-root part of $S_1\Omega$ is therefore a sum of terms proportional to $z_{e,i,r}\theta_f(\Gamma^1v\otimes e_r)\theta_s(\Gamma^iv\otimes\nu_e)\Omega/d_e$, with $i>1$ and $r=1,2$. On the other hand, $E'b_e$ is proportional to $-i\sum_{i,r}z_{e,i,r}\theta_f(\Gamma^iv\otimes e_r)\Omega$. Gaussian integration pairs equal $i,r$. The fast Slater complex structure is, up to ordering sign, $\Gamma^1\otimes J_{\rm col}$. Its contracted covariance is therefore $\tfrac12v^{\mathsf T}\Gamma^i\Gamma^1v+\tfrac i2(v^{\mathsf T}\Gamma^iv)(J_{\rm col})_{rr}=0$: the real term is skew and the color diagonal of $J_{\rm col}$ is zero. Hence $\langle E'b_e,S_1\Omega\rangle=0$ for the entire slow Clifford column. Terms with a different root are orthogonal. This proves that the full $b_e$ projection of $-\widehat E'S_1\Omega$ vanishes. Showing only $T_zu_a=0$ would not have established the full first line of (20).

Consequently, the radial principal block of the full source coefficient Gram obeys

$$
G_{\rm rad}\succeq
2\sum_e\frac{\nu_e\nu_e^{\mathsf T}}{d_e^2}.
\tag{21}
$$

This is a weighted color graph Laplacian. Replacing $\nu_e$ by its projection onto the single relative center would incorrectly change its squared norm from $2$ to $1/k+1/n$ and remove ordinary internal child directions.

## Finite inverse and positive metric

On the actual neutral radial bank, the frozen supersymmetry identity gives $E'^2b_e=2\lambda d_eb_e$. Define $c_e=E'b_e/\sqrt{2\lambda d_e}$. These are orthonormal one-boson/one-fermion vectors and

$$
E'^{\dagger}b_e=\frac{c_e}{\sqrt{2\lambda d_e}},\qquad
\langle c_e,E'^{\dagger}n\rangle
=\frac{\langle b_e,n\rangle}{\sqrt{2\lambda d_e}}.
\tag{22}
$$

The second identity shows that other source banks cannot cancel (20) after projection to $c_e$. Let $P_c$ project onto their span. For the complete uncut finite pair $Y_0=E'^{\dagger}B_0$, its entire $c_e$ column is therefore $\pm i\sqrt\varepsilon\,\theta_s(\Gamma^1v\otimes\nu_e)/d_e^{3/2}$. The common sign only records the placement of the odd fast inverse relative to the slow Clifford generator.

Retain the complete slow Clifford module, with $\{\theta_\mu,\theta_\nu\}=\delta_{\mu\nu}I$. Since $\Gamma^1v\otimes\nu_e$ is real with squared norm two, $\theta_s(\Gamma^1v\otimes\nu_e)^*\theta_s(\Gamma^1v\otimes\nu_e)=I$. Orthogonality of the root banks now gives scalar operator identities and hence statewise lower bounds:

$$
\begin{aligned}
\mathcal S_p&:=\sum_{e\ \mathrm{cross}}d_e^{-p},\\
B_0^*P_bB_0&=2h^2\mathcal S_2I,
&B_0^*B_0&\succeq2h^2\mathcal S_2I,\\
Y_0^*P_cY_0&=\varepsilon \mathcal S_3I,
&Y_0^*Y_0&\succeq\varepsilon \mathcal S_3I.
\end{aligned}
\tag{23}
$$

These bounds hold for every slow spinor in the stated commuting collinear fiber, including the residual-Gauss subspace. No child kernel or chosen slow spinor is used. A normalized Clifford trace would give the same trace lower bounds, but would not by itself imply (23); the full same-bank cancellation above is essential. The conclusion still does not identify the physical mass-row image with this geometric fiber or prove its occupation on a neighborhood.

On the dense family (2)--(4), the sum has the sharper order

$$
\mathcal S_3\asymp a^{-9}+(N-M)a^{-5}.
\tag{24}
$$

For the lower bound, use the adjacent same-sign pair and the $k(N-M)$ zero-bulk pairs. For the upper bound, same-sign crossing pairs at distance $jd_M$ have multiplicity at most $j$ at each of the two boundaries, giving $Cd_M^{-3}\sum_{j\ge1}j^{-2}$. Opposite-sign nonzero pairs have distance at least $ca$ and number $O(M^2)$, contributing $O(a^{-7})$, which is smaller. Zero-bulk pairs give the remaining term in (24).

Thus a uniform perturbative return mechanism requiring $\|Y_0\|\to0$ must satisfy

$$
\varepsilon a^{-9}\to0,\qquad
\varepsilon(N-M)a^{-5}\to0,\qquad
\boxed{a\gg\varepsilon^{1/9}\asymp h^{5/36}.}
\tag{25}
$$

For $M=o(N)$ the second inequality is weaker. At $a=h^{1/6}$, the first contribution to (23) is of order $h^{-1/4}\asymp N^{1/2}$, and the zero-bulk contribution is of order $N^{1/6}$. This identifies an exact term that cannot be removed by decreasing a coarse common inverse-gap exponent.

The actual minimal native inverse remains $K=C^{\dagger}$ on its original physical complementary domain, with its range projection. Equations (22)--(25) do not replace $K$ by $E'^{\dagger}$ and do not give a lower bound on the full returned operator $A_0-B^*KB-S$. They show that the positive finite-pair metric $Y_0^*Y_0$ cannot be assumed uniformly small in the stated critical geometry. A different energy-weighted inverse argument would need additional information about the actual image of the slow coefficient.

## Limit of ordinary energy weighting

The background commutator potential in (2) vanishes, while both weights in (23) are positive. Hence a pointwise curvature estimate for the diagonal Berry mean cannot be reused as an estimate for this off-diagonal source or finite pair. Their different behavior already occurs in a commuting configuration.

There is also a distinction between the two distance powers at the level of ordinary form domains. For a genuine free relative center $r\in\mathbb R^9$, with $d=\sqrt2|r|$, Hardy's inequality gives

$$
\int d^{-2}|f|^2\le\frac2{49}\int|\nabla_rf|^2.
\tag{26}
$$

Using (26) in a many-pair source requires the actual sum of pair derivative Grams. The resulting color graph Laplacian carries a degree factor. Furthermore, the internal Cartan variables of unresolved ordinary children are not independent global free centers. Thus (26) alone is not a rank-uniform source estimate for the present extraction.

An ordinary free-center energy, norm, and radius moment do not control the $d^{-3}$ moment. For a smooth compact outer cutoff $\chi$, consider

$$
f(r)=\chi(|r|)|r|^{-\alpha},\qquad 3<\alpha<7/2.
\tag{27}
$$

The norm, gradient norm and radius moment are finite, but $\int|r|^{-3}|f|^2=\infty$. Indeed the radial powers for the gradient and weighted integrals are respectively $r^{6-2\alpha}$ and $r^{5-2\alpha}$. Smooth inner cutoffs give smooth vectors with uniformly bounded $H^1$ norm and divergent weighted moment. Their free physical form is $O(h^2)=o(\mathfrak m)$ and their support stays in a fixed ball. This example concerns ordinary form data as the geometric buffer shrinks; it is not asserted to belong to the image of the native physical capture map. It identifies the extra state-dependent information an energy-weighted improvement must provide.

## Actual vacuum cutoff and reference Gram

The Gaussian (17) gives independent root variables. In orthonormal real normal coordinates,

$$
S:=|z|^2=\sum_e\frac{\varepsilon}{2d_e}X_e,
\qquad X_e\sim\chi^2_{16},\qquad
\mu_S:=\mathbb ES=8\varepsilon \mathcal S_1.
\tag{28}
$$

Let $0\le\chi\le1$ be a scalar cutoff supported in a normal set $T$, and write $p_\chi=\mathbb E\chi^2$. Coarea flattening and graph Spin rotation are unitary and commute with this cutoff, so the following fiber Gram statements are unchanged in physical coordinates:

$$
\begin{aligned}
J_\chi\eta&=\chi\Omega\eta,&
J_\chi^*J_\chi&=p_\chi I,&p_\chi&\le\mathbb P(T),\\
\widehat J_\chi&=p_\chi^{-1/2}J_\chi,&
|\Omega^*\widehat J_\chi|^2
&=\frac{(\mathbb E\chi)^2}{\mathbb E\chi^2}I
\le\mathbb P(T)I.
\end{aligned}
\tag{29}
$$

The second line assumes $p_\chi>0$ and follows from Cauchy--Schwarz on $T$. The normalized cut lift has its own Gram equal to the identity; the quantity on the second line is its overlap with the original uncut vacuum. Confusing these two Grams would conceal a loss of capture.

For $0<\vartheta<1$, the exact Laplace transform yields

$$
\mathbb Ee^{-uS}=\prod_e(1+u\varepsilon/d_e)^{-8},\qquad
\mathbb P(S\le\vartheta\mu_S)
\le e^{8(1-\vartheta)}\vartheta^8.
\tag{30}
$$

To obtain the inequality, normalize $w_e=d_e^{-1}/\mathcal S_1$, use $\prod_e(1+vw_e)\ge1+v$, and take $v=\vartheta^{-1}-1$ in the exponential Markov bound. In particular, $R^2=o(\varepsilon \mathcal S_1)$ forces both quantities in (29) to zero for a ball cutoff.

For the dense family, $\mathcal S_1\asymp Na^{-3}$ when $Na^2\to\infty$. The zero-bulk roots already supply $16k(N-M)$ independent real Gaussian coordinates of variance at least $c\varepsilon/a$. The nonzero cross roots contribute only $O(a^{-5})$ to $\mathcal S_1$: at grid separation $jd_M$ there are $O(j)$ crossing pairs, with $j=O(M)$. A chi-square Laplace bound on just the zero-bulk coordinates gives

$$
\mathbb P(S\le R^2)
\le\left(\frac{CR^2a}{\varepsilon k(N-M)}\right)^{8k(N-M)}
\quad\text{when the displayed base is less than one}.
\tag{31}
$$

Consequently a fixed positive captured fraction in a ball requires $R^2\gtrsim\varepsilon Na^{-3}$. The two geometric ball choices above impose the following necessary scale tests:

$$
\begin{array}{c|c|c}
\text{support restriction}&\text{necessary for constant capture}
&\text{power threshold for }a=h^\gamma\\ \hline
R^2\lesssim a^4&a^7\gtrsim\varepsilon N&\gamma\le3/28\\
R\lesssim a^3&a^9\gtrsim\varepsilon N&\gamma\le1/12.
\end{array}
\tag{32}
$$

These are necessary tests, not sufficient native estimates. The power equalities require constants to be examined separately. At $a=N^{-1/3}$, the ratios $a^7/(\varepsilon N)$ and $a^9/(\varepsilon N)$ are respectively $N^{-5/6}$ and $N^{-3/2}$. Equation (31) bounds the captured Gram by $\exp[-cN^{5/3}\log N]$ in either case. Polynomial changes in rank or gap estimates cannot compensate for this loss.

## Actual graph row coupling

Independent rootwise tubes do not by themselves control the actual graph. The exact collinear map is $T_z=-C_fHZ_z^*C_s^*$, and its longitudinal root coefficient has magnitude $|H_e|=d_e^{-1}$. Choose the nearest pair $e_0=(r_0,s_0)$ in (4), fix one transverse component $i>1$, and vary the ordinary bulk coordinate $\beta_B^i$ between $s_0$ and the $L=N-M$ zero colors. Its contribution to the $e_0$ output of $Z_z^*\beta$ is a linear functional with coefficients $z_i(r_0,s')$ over those zero colors. Hermitian Hilbert--Schmidt normalization changes only an absolute constant. Since $C_f$ and $C_s$ are isometric on these columns,

$$
\boxed{\qquad
\|T_z\|^2\ge\frac{c}{d_{e_0}^2}
\sum_{s'\ \mathrm{zero}}|z_i(r_0,s')|^2.
\qquad}
\tag{33}
$$

These are physical transverse slow shape variations. An infinitesimal bulk gauge orbit at this collinear background has only first spatial component, so the row in (33) is not an unused gauge direction.

The sum in (33) has the law of an absolute normalization multiple of $(\varepsilon/(2|x_{r_0}|))\chi^2_{2L}$, with $|x_{r_0}|\asymp a$ and $d_{e_0}\asymp a^3$. Therefore a cutoff supported in $\|T_z\|\le\eta$ satisfies

$$
\mathbb P(T)\le
\left(\frac{C\eta^2a^7}{\varepsilon L}\right)^L
\quad\text{when the base is less than one}.
\tag{34}
$$

Thus $a^7/(\varepsilon N)\to0$ forces collapse for the actual small-graph support even if a ball is replaced by rootwise tubes. For fixed $\eta$, positive capture requires $a^7\gtrsim\varepsilon N$, the first scale in (32). If one requires the graph norm to tend to zero on almost all of the reference mass, the necessary condition is $\varepsilon N a^{-7}\to0$. In a pure power regime this means $\gamma<3/28$. At the critical scale, (34) is at most $(CN^{-5/6})^{N-M}$.

For comparison, a single nearest-root condition $|z_{e_0}|\le\eta d_{e_0}$ gives only $\mathbb P(T)\le C(\eta^2d_{e_0}^3/\varepsilon)^8=O(N^{-4})$ at the critical scale. Its vanishing relative variance would require $\varepsilon a^{-9}\to0$, as in (25). The stronger graph condition comes from a small target denominator coupled to the entire zero-bulk row. An energy-weighted bank that treats each root independently has not yet controlled this coupling.

## Cutoff source and finite bank

The frozen fast charge has an exact cutoff identity. Its kinetic columns on the normal space are isometric and $\theta(w)^2=|w|^2/2$, so for the normalized cut lift in (29),

$$
\|E'\widehat J_\chi\eta\|^2
=\frac{h^2}{2p_\chi}\mathbb E|\nabla\chi|^2\|\eta\|^2
\ge c_v\lambda d_{\min}(1-\mathbb P(T))\|\eta\|^2.
\tag{35}
$$

The lower bound uses the actual selected fast gap on a fixed nondegenerate angular collar $|v^{\mathsf T}\Gamma^1v|\le1-c_v$. This cutoff vector has odd fast parity and is perpendicular to the cut vacuum. At the critical scale, $\lambda d_{\min}\asymp N^{-5/2}$ exceeds $\mathfrak m\asymp N^{-10/3}$ by $N^{5/6}$. Equation (35) is a lower bound on this exact cutoff source; it does not exclude cancellation with the other odd terms in the complete physical charge.

There is also a finite-bank Gram consequence. The normalized one-boson bank has vectors $\xi_{e,j}\Omega$, with $\xi_{e,j}=\sqrt{2d_e/\varepsilon}\,z_{e,j}$. For a ball cutoff, its unnormalized Gram $\Gamma_1$ satisfies

$$
\operatorname{Tr}\Gamma_1
=\mathbb E\left[\chi^2\sum_{e,j}\xi_{e,j}^2\right]
\le\frac{2d_{\max}R^2}{\varepsilon}\mathbb P(S\le R^2),\qquad
\|\Gamma_1\|\le\operatorname{Tr}\Gamma_1.
\tag{36}
$$

Tensoring with the normalized one-fermion factor gives the corresponding one-boson/one-fermion bank bound. The exponential loss in (31) therefore also defeats a near-identity unnormalized bank Gram, despite the polynomial factor in (36). Renormalizing the bank requires its actual Gram inverse and does not restore closeness to the original bank.

## Scope of the native conclusion

The new statements distinguish three operators that cannot be interchanged. Equation (14) concerns a paid physical row and its original input Gram. Equation (23) concerns the complete uncut finite source and its exact frozen finite-pair inverse. Equations (29), (34), and (36) concern actual cut reference lifts or their finite banks. Together they give quantitative necessary conditions for the present narrow-tube and perturbative-return architecture, including explicit failures at $a\asymp h^{1/6}$.

They do not prove an extension of the established native range $0<\gamma<2^{-26}$. Nor do they prove that the mass window puts substantial weight on the dense commuting geometry. A successful improvement must either prove an actual-image exclusion or occupation estimate strong enough to pay these distance and row weights, or construct a capture and native return that remains valid when the graph and finite-pair metrics are not uniformly small. Ordinary child energy and a radius bound alone do not provide that estimate, as (27) illustrates. No child kernel projection, assumed fiber Rayleigh bound, or modified original Gram has been introduced.

In particular, using the statewise finite-pair bound (23) to exclude an actual mass row would additionally require its quantitative persistence on a positive-measure geometric collar and a proved upper bound for the actual integrated finite-pair occupation. The exact commuting-fiber identity alone supplies neither of those two inputs.

## Sixty-eighth-batch continuation

The [sixty-eighth-batch cluster theorem](core-quadratic-cluster-capture.md) proves exponentially small original-spectral occupation of specified critical high-rank narrow tubes, constructs a scalar cluster row with its ordinary fallback, and gives conditional actual-gap harmonic energy minimization. Wide normal occupation, fallback capture and comparison of the harmonic target with ordinary child forms remain open; the earlier complete native range is not enlarged by these statements alone.
