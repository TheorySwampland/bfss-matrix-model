# Native form control of the conditional radial projection

## Result

The conditional radial projection is uniformly bounded in the actual physical form norm with energy divided by $h$. This improves the unscaled comparison in [the preceding angular-form calculation](core-negative-radial-angular-form.md). The estimate is first proved on the complete local physical form domain, then applied to the observed state and its projection error.

Let $w=Ut$ be the compact balanced negative-endpoint observation, in the logarithmic radial representation of that calculation. Let $P=TT^*$ be its smooth conditional radial projection, and let $\mathcal P_w=xP_{p+h}x^{-1}$ be the weighted version. With the collar convention stated below, the new conclusions are

$$
\boxed{
\begin{gathered}
\|Pz\|_{\mathcal H}+\|\mathcal P_wz\|_{\mathcal H}
\le C\|z\|_{\mathcal H},\qquad
\|z\|_{\mathcal H}^2=\|z\|^2+h^{-1}q_L[U^{-1}z],\\
q_L[U^{-1}Pw]+q_L[U^{-1}\mathcal P_ww]=O(h),\\
PQ_\alpha Pw=o_{L^2}(\sqrt h).
\end{gathered}
}
\tag{1}
$$

Here and below $Q_\alpha$ in the logarithmic representation means $UQ_\alpha U^{-1}$. The first line of (1) applies to every physical form vector supported in a fixed balanced annular enlargement. It is not an estimate restricted to the original packet.

The last line identifies the remaining native energy as one positive radial-charge leakage form. If

$$
A=h\partial_r+p+\eta e^{3r},\qquad
D_\alpha=[A,Q_\alpha],\qquad \xi_w=T^*w,
\tag{2}
$$

then

$$
\boxed{
\frac{q_L[U^{-1}Pw]}h
=\frac{\|(AA^*)^{-1/2}D_\alpha Pw\|^2}{h}+o(1),\qquad
\frac{q_L[U^{-1}(1-P)w]}h
=\frac{q_L[U^{-1}Pw]}h+o(1).
}
\tag{3}
$$

The source norm has the precise weak radial interpretation in (35). Its vanishing is not proved. Thus (1) is a boundedness theorem at the native scale, together with an $o(\sqrt h)$ compressed charge equation; it is not yet convergence in the native form norm.

A separate angular conclusion is the exact positive identity (42), with a $135$-component Clifford expression. A representative of the original observation can be chosen in the exact sixteen-mode fermion vacuum and saturates this positive identity to $o(h)$. The original vector obeys the source-retaining version (46). The moving vacuum projection remains inside the angular operator.

These sixtieth-batch analytic results are pending independent review. The inputs are the accepted [balanced kinetic estimate](core-balanced-kinetic.md), [full Yukawa derivative column](core-yukawa-mass-image.md), [negative occupation constraint](core-negative-occupation-constraint.md), [conditional radial kernel](core-negative-angular-compatibility.md), and [physical angular form](core-negative-radial-angular-form.md). No new external source, search snippet, download, or numerical computation is used.

## Domain and notation

Keep the complete physical Gauss condition and the compact balanced observation from the two preceding batches. Put

$$
D_N=9d,\quad h=d^{-1},\quad r=\log x,\quad
\nu=x^2\eta,\quad q=f/\eta,\quad \rho=x^3.
\tag{4}
$$

On the carrying angular region, $\eta$ has fixed positive upper and lower bounds, $s\|A_y\|$ is bounded, and $\sqrt h\,s=o(1)$. The letter $A_y$ denotes the configuration matrix; the radial differential operator $A$ is defined in (2). The angular matrices $f,q$ are bounded. The accepted full derivative column gives

$$
\|(\nabla_{S,j}q)_j\|+|\nabla_S\eta|\le C.
\tag{5}
$$

Choose the fixed negative interval $I$ with a radial buffer, and choose a fixed smooth real clamp $p=\kappa(q)$, equal to $q$ on a neighborhood of $I$ and taking values in a compact negative interval. The clamp can be chosen constant outside a fixed bounded interval, so its nonconstant part has a Schwartz Fourier transform. This acts on the entire fermion space. No sharp angular spectral projection is differentiated.

All local operator estimates below initially concern a smooth compact physical vector $z$ supported in a fixed balanced annulus. Their constants depend on that annulus and on the fixed balanced enlargement, not on $N$ or the vector. Write

$$
n_z=\|z\|,\quad H_z=\|z\|_{\mathcal H},\quad
\omega_h(z)^2=n_z^2+n_zH_z+\sqrt h\,H_z^2.
\tag{6}
$$

Physical positivity and the compact bounded negative potential imply
$\|h\nabla U^{-1}z\|\le C(n_z+\sqrt h H_z)$. This preliminary ordinary form estimate suffices to justify smooth multiplication and all resolvent manipulations at fixed $h$. Uniform native estimates are proved below, rather than assumed at that stage.

For the global realization, an uncut conditional profile is an auxiliary global physical vector. For a native Dirichlet realization, the compact input is extended by zero for the auxiliary calculation, and an enclosing radial cutoff returns the output to the original form domain. The exponential collar estimate in the section following (30) makes this replacement negligible at every fixed power of $h$. No self-adjoint Dirichlet supercharge or preservation of a Dirichlet spectral subspace is assumed.

## The full native commutator estimate

The unnormalized balanced kinetic estimate, equation (13) of the cited calculation, reads

$$
\|\delta^{-1}[Q_\alpha,\Phi]z\|^2
\le C\left[
s^{-2}n_z^2+(a/s)n_z(n_z+\sqrt e)
+a\sqrt N\sqrt e(n_z+\sqrt e)
\right],
\quad e=q_L[U^{-1}z].
\tag{7}
$$

Here $\delta=hs$, $a\le C/s$, and $s\sqrt N=h^{-1/2}$. Multiplying (7) by $s^2$ and using $\sqrt e\le\sqrt h H_z$ gives

$$
\boxed{\qquad
\|[Q_\alpha,q]z\|\le Ch\,\omega_h(z).
\qquad}
\tag{8}
$$

The passage from $\Phi$ to $q=x^{-1}\eta^{-1}\Phi$ adds only $Chn_z$: the scalar normalizing functions have bounded gradients on the annulus. In particular (8) implies the coarse operator bound $ChH_z$ on the full local physical form domain. It also has the stronger compactness property
$H_z=O(1)$ and $n_z=o(1)$ imply $[Q_\alpha,q]z=o(h)$.

For the actual angular Dirac operator $K_\alpha$ of the preceding batch, set $e_\alpha=c(E_ne_\alpha)$, $\mathfrak f_\alpha=T_\alpha/\nu$, and $n_\alpha=a_\alpha^*a_\alpha/4$, where $a_\alpha=e_\alpha-i\mathfrak f_\alpha$. The polar formula is

$$
K_\alpha=h\partial_r+\eta\rho(1-2n_\alpha)-ix e_\alpha Q_\alpha.
\tag{9}
$$

The accepted multiplication identities give
$[e_\alpha,q]=O(h)$ and $[n_\alpha,q]=O(h)$ in operator norm. Since $[\partial_r,q]=0$, commuting (9) with $q$ gives

$$
\|[K_\alpha,q]z\|\le Ch\,\omega_h(z).
\tag{10}
$$

In particular the term $x[e_\alpha,q]Q_\alpha z$ is $O(h^{3/2}H_z)$; it has not been discarded.

We need (8) and (10) for the smooth clamp, without presupposing its native form boundedness. Let $V_t=e^{itq}$. The coarse version of (8), the charge product rule, and Gronwall's inequality give

$$
H_{V_tz}\le e^{C\sqrt h|t|}H_z.
\tag{11}
$$

For $|t|\le h^{-1/4}$, this is bounded by $CH_z$. Duhamel's formula then gives, for $X=Q_\alpha$ or $K_\alpha$,
$\|[X,V_t]z\|\le Ch|t|\omega_h(z)$ on that range. To control the Fourier tail, the ordinary derivative column (5) gives the independent bound

$$
H_{V_tz}\le C\left(H_z+h^{-1/2}n_z+\sqrt h|t|n_z\right).
\tag{12}
$$

Indeed $\|h\nabla(V_tz)\|\le\|h\nabla z\|+Ch|t|n_z$, and the compact potential is bounded. The same ordinary derivative argument bounds $K_\alpha V_tz$. Integrate the small-$t$ Duhamel estimate against the Fourier transform of $\kappa$, and use its arbitrarily fast decay with (12) beyond $h^{-1/4}$. The tail can be bounded by $h^A H_z$ for any fixed $A$; since $\omega_h(z)\ge h^{1/4}H_z$, it is absorbed. Thus

$$
\boxed{
\|[Q_\alpha,p]z\|+\|[K_\alpha,p]z\|
\le Ch\,\omega_h(z)\le ChH_z.
}
\tag{13}
$$

The same fixed Fourier calculus in ordinary $L^2$, using the bounded multiplication commutators, gives
$\|[e_\alpha,p]\|+\|[n_\alpha,p]\|\le Ch$. All statements extend by physical form closure. They apply before any radial projection has been shown to preserve the native form domain.

## A holomorphic radial kernel in a strip of width square root of h

For a negative scalar parameter $z$, write

$$
a_z=-\frac{2z}{3h},\quad b=\frac{2\eta}{3h},\quad
g_z(r)=\left(\frac{3b^{a_z}}{\Gamma(a_z)}\right)^{1/2}
\exp\left[-\frac{zr}{h}-\frac{\eta e^{3r}}{3h}\right].
\tag{14}
$$

For real $z$, $g_z$ has norm one and is the kernel of $h\partial_r+z+\eta\rho$. The real projection has kernel $P_z(r,r')=g_z(r)g_z(r')$. Extend this kernel holomorphically in $z$, with no complex conjugation in the second factor. The product is unambiguous directly from its coefficient $3b^{a_z}/\Gamma(a_z)$. An analytic square root can also be used on the rectangle below.

For $u=\operatorname{Re}a_z>0$ and $v=\operatorname{Im}a_z$, its norm is exactly

$$
\|P_z\|=\frac{\Gamma(u)}{|\Gamma(u+iv)|},\qquad
\log\frac{\Gamma(u)}{|\Gamma(u+iv)|}
=\frac12\sum_{m=0}^{\infty}
\log\left(1+\frac{v^2}{(u+m)^2}\right).
\tag{15}
$$

The product formula follows by taking the modulus of the elementary Gamma product. Since $u\asymp h^{-1}$, $|\operatorname{Im}z|\le M\sqrt h$ gives $v^2/u\le C M^2$. Bounding the logarithm by its argument in (15) proves

$$
\|x^kP_zx^\ell\|\le C_{M,k,\ell}
\quad (|\operatorname{Im}z|\le M\sqrt h)
\tag{16}
$$

for every fixed real $k,\ell$, uniformly for $\operatorname{Re}z$ in a fixed negative compact interval. To obtain the weighted version, the two rank-one factor norms in (15) are multiplied by the corresponding Gamma moment ratios. Their parameters differ from $u$ by fixed constants, so they remain bounded.

The dependence on $\eta$ is also explicit:

$$
\partial_\eta P_z(r,r')
=\left[\frac{a_z}{\eta}-\frac{\rho+\rho'}{3h}\right]P_z(r,r').
\tag{17}
$$

Under the real density proportional to $|g_z|^2$, the mean of $\rho$ is $3hu/(2\eta)$ and its variance is $3h$ times that mean divided by $2\eta$. Centering the bracket in (17), and retaining its imaginary part $v/\eta$, proves
$\|x^k\partial_\eta P_zx^\ell\|\le C_{M,k,\ell}h^{-1/2}$. For real parameter spectral calculus this in particular gives
$\|\partial_\eta P(p,\eta)\|\le Ch^{-1/2}$, with $p$ held fixed.

The same estimates hold for the holomorphic weighted family
$\mathcal P_{w,z}=xP_{z+h}x^{-1}$. These estimates retain the whole Yukawa spectral calculus and introduce no dependence on the dimension of the fermion module.

## The integrated native resolvent bound

Let $R_z=(z-p)^{-1}$ and take $\tau=M\sqrt h$, where the fixed constant $M$ will be chosen sufficiently large. For $z=u+i\tau$, the ordinary spectral theorem gives

$$
\int_{\mathbb R}\|R_{u+i\tau}v\|^2\,du
=\frac{\pi}{\tau}\|v\|^2.
\tag{18}
$$

The resolvent preserves the configuration support and physical gauge condition. At fixed $h$, its bounded first derivative obtained from (5) already puts $R_zv$ in the form domain. Thus the exact identity
$Q_\alpha R_z=R_zQ_\alpha+R_z[Q_\alpha,p]R_z$ is legitimate there. With
$J=\int H_{R_{u+i\tau}v}^2\,du$, the coarse bound in (13) and (18) imply

$$
J\le\frac{C}{\tau}H_v^2+
\frac{2C_0^2h}{\tau^2}J.
\tag{19}
$$

The preliminary ordinary derivative estimate makes $J$ finite before this absorption. Choose $M^2>4C_0^2$. Then

$$
\boxed{\qquad
\int_{\mathbb R}H_{R_{u\pm i\tau}v}^2\,du
\le\frac{C_M}{\tau}H_v^2.
\qquad}
\tag{20}
$$

This is an estimate on the complete local native form domain. In particular it does not use a small-energy property of $v$ beyond the norm on its right side.

Apply the refined part of (13) inside the integral. The middle term in $\omega_h^2$ is bounded by Cauchy--Schwarz using (18) and (20). It follows that

$$
\boxed{
\int_{\mathbb R}\|[K_\alpha,p]R_{u\pm i\tau}v\|^2\,du
\le\frac{C_Mh^2}{\tau}
\left(n_v^2+n_vH_v+\sqrt hH_v^2\right).
}
\tag{21}
$$

The same formula holds with $K_\alpha$ replaced by $Q_\alpha$. At real parts separated by a fixed positive distance from the spectrum of $p$, the identical resolvent identity and a pointwise absorption yield $H_{R_zv}\le C H_v$ and the corresponding pointwise refined commutator bound. These estimates handle the short vertical sides of the contour.

## The angular commutator of the radial projection

Choose a rectangle enclosing the spectrum of $p$, with horizontal sides at imaginary part $\pm\tau$ and vertical sides a fixed positive distance from that spectrum; all real parts remain in a fixed negative interval. Holomorphic functional calculus gives

$$
P=\frac{1}{2\pi i}\oint P_zR_z\,dz,
\qquad
[K_\alpha,P]
=\frac{1}{2\pi i}\oint
\left([K_\alpha,P_z]R_z+
P_zR_z[K_\alpha,p]R_z\right)\,dz.
\tag{22}
$$

The scalar radial operator $P_z$ commutes with $R_z$ and with the angular coefficient matrices of $K_\alpha$. Its only explicit angular dependence is through $\eta$. Hence the first contour term is exactly
$\sigma_{K_\alpha}(d\eta)\,\partial_\eta P(p,\eta)$, with $p$ held fixed in this derivative. Its norm is at most $C\sqrt h$ by (5) and (17). This factorization avoids estimating a single resolvent by its absolute contour integral.

For the second term, pair with an arbitrary unit vector $u_0$. On each horizontal side, commute $P_z$ past $R_z$ in the left factor and use (16). Cauchy--Schwarz, (18) for $u_0$, and (21) for $v$ bound the pairing by

$$
C_M\left(\frac1\tau\right)^{1/2}
\left(\frac{h^2}{\tau}\omega_h(v)^2\right)^{1/2}
=C_M\frac h\tau\omega_h(v).
\tag{23}
$$

The vertical sides have length $O(\tau)$ and contribute at most $Ch\tau\omega_h(v)$ by the pointwise estimates following (21). Since $h/\tau=M^{-1}\sqrt h$, this proves

$$
\boxed{
\|x^k[K_\alpha,P]v\|
\le C_k\sqrt h\,\omega_h(v)
}
\tag{24}
$$

for every fixed output weight $x^k$. The explicit $\eta$ term is $C\sqrt h n_v$ and is absorbed in (24). The same proof applies to $\mathcal P_w$ using its holomorphic family. Scalar input weights supported on the fixed annulus can also be inserted: their native product rule is bounded uniformly.

No internal gap between eigenvalues of $p$ has been used. The only complex distance introduced in (18)–(24) is the chosen contour height $M\sqrt h$; its native resolvent bound was established by absorption on the complete form domain.

## The complete charge commutator

Set $a=x^{-1}e_\alpha$ and $H_\alpha=K_\alpha+p+2\eta\rho n_\alpha$. The exact polar formula, for any clamp $p$, is

$$
Q_\alpha=ia(H_\alpha-A),\qquad AP=0,\qquad [p,P]=0.
\tag{25}
$$

It therefore gives the exact simplification

$$
\boxed{
[Q_\alpha,P]
=iaPA+ia[K_\alpha,P]
+2ia[\eta\rho n_\alpha,P]
+[a,P]a^{-1}Q_\alpha.
}
\tag{26}
$$

The terms that separately involve radial and angular derivatives combine into the actual physical charge in the last term. Estimating them independently would lose the native scale.

Every remaining radial operator in (26) is controlled without differentiating the input. Indeed, with $F=p+\eta\rho$,

$$
A^*T=2FT,\qquad
\|A^*T\xi\|^2=\langle\xi,-6hp\,\xi\rangle.
\tag{27}
$$

Thus $\|x^kPA\|\le C_k\sqrt h$. The same Gamma variance bound gives $[\rho,P]$, $[x^{-1},P]$, and their fixed weighted versions norm $O(\sqrt h)$. Commuting $e_\alpha$ or $n_\alpha$ through the contour in (22), now using their $O(h)$ multiplication commutators with $p$, gives $[e_\alpha,P]$ and $[n_\alpha,P]$ norm $O(\sqrt h)$. The proof is again (18) on both sides of the contour, so it is dimension independent. Consequently

$$
\|x^{-1}[\eta\rho n_\alpha,P]v\|
+\|[a,P]v\|\le C\sqrt h\,n_v.
\tag{28}
$$

In the last term of (26), $a^{-1}Q_\alpha v=xe_\alpha Q_\alpha v$ is supported in the fixed annulus, and its norm is bounded by $C\sqrt h H_v$. Combining (24), (26)–(28) proves

$$
\boxed{
\|[Q_\alpha,P]v\|
\le C\sqrt h\,\omega_h(v)+ChH_v
\le C\sqrt h H_v.
}
\tag{29}
$$

In particular, if $H_v=O(1)$ and $n_v=o(1)$, then
$[Q_\alpha,P]v=o(\sqrt h)$. This is the refined conclusion needed for the projection error.

For completeness, the weighted projection has the equivalent formula
$\mathcal P_w=T m^{-1}T^*x^{-2}$, where $m=T^*x^{-2}T$. Its range is the same radial kernel and $A\mathcal P_w=0$. Also
$A^*x^{-2}T=2x^{-2}(F+h)T$, whose norm is $O(\sqrt h)$ by the shifted Gamma moments. Thus $\mathcal P_wA$ has the same bounded extension as $PA$. Repeating (26)–(29) with the weighted holomorphic family proves their counterparts for $\mathcal P_w$.

We can now prove the first line of (1), rather than assume it. The ordinary $L^2$ norms of $P$ and $\mathcal P_w$ are bounded. Moreover

$$
\|Q_\alpha Pv\|
\le\|PQ_\alpha v\|+\|[Q_\alpha,P]v\|
\le C\sqrt h H_v,
\tag{30}
$$

and similarly for the weighted projection. Physical form closure shows that these outputs belong to the global form domain and have native norm at most $CH_v$. The preliminary unscaled profile regularity from the preceding batch may also be used to justify this closure. Neither argument differentiates an $o(L^2)$ error.

## Collar and actual projection error

Choose a fixed radial cutoff $\chi_{\rm out}$ equal to one on a neighborhood of the original annular support, with a positive collar inside the native domain. The operators $(1-\chi_{\rm out})P\chi_{\rm in}$ and $(1-\chi_{\rm out})\mathcal P_w\chi_{\rm in}$ have norm $Ch^{-M_0}e^{-c/h}$, including any fixed radial polynomial weights and any fixed number of parameter derivatives. The Gamma density (14) proves this directly: for two separated radial sets, at least one factor of its rank-one kernel stays a fixed distance from the common conditional center. The complex strip norm (15) only multiplies this bound by a fixed constant.

The angular derivative assertion follows exactly as in the preceding batch: extend the scalar parameter kernel with a fixed compact parameter cutoff, bound its Fourier $L^1$ norm and first Fourier moment by finitely many parameter derivatives, and use the full column (5). This controls the whole angular derivative column without a matrix-rank factor. Applying the ordinary compact kinetic bound to the input controls the derivative falling on that input. Radial product-rule and potential terms have the same exponential estimate. Thus the uncut and compact outputs differ by an exponentially small physical form norm, including after division by $h$.

It follows that (29) and (30) give actual native Dirichlet form bounds after inserting $\chi_{\rm out}$. They also apply to the cutoff of any output remainder. This order is useful: first prove (30) for an arbitrary local form input, then infer bounded native norm for the actual profile, and only then use the refined bound on its remainder.

The original radial theorem gives $\|(1-P)w\|=o(1)$, while $H_w=O(1)$ and $Q_\alpha w=o(\sqrt h)$. Equation (30) now yields

$$
H_{Pw}+H_{(1-P)w}\le C,\qquad
q_L[U^{-1}Pw]+q_L[U^{-1}\mathcal P_ww]=O(h).
\tag{31}
$$

Put $r_w=(1-P)w$. Use (29) on its enclosing compact cutoff, and remove the exponentially small collar error. Then
$[Q_\alpha,P]r_w=o(\sqrt h)$. Since $Pr_w=0$ for the uncut auxiliary projection,

$$
PQ_\alpha r_w=-[Q_\alpha,P]r_w=o(\sqrt h),\qquad
PQ_\alpha Pw=PQ_\alpha w-PQ_\alpha r_w=o(\sqrt h).
\tag{32}
$$

This establishes the last line of (1) in the full physical form realization, with the stated negligible collar replacement for a native domain.

## The one remaining positive leakage form

The radial partner gap from the conditional kernel theorem is $AA^*\ge ch$. Let

$$
G=A^*(AA^*)^{-1}.
\tag{33}
$$

For a profile $z=T\xi$ in the physical form domain, $Az=0$. Therefore, distributionally in the radial variable,
$AQ_\alpha z=[A,Q_\alpha]z=D_\alpha z$. The unique solution orthogonal to the kernel of $A$ is

$$
(1-P)Q_\alpha z=G D_\alpha z.
\tag{34}
$$

This identity does not assume an operator-domain condition on $Q_\alpha z$. Define the radial negative graph norm by

$$
\|F\|_{A,-1}
=\sup_{\phi\ne0}
\frac{|\langle F,\phi\rangle|}{\|A^*\phi\|}.
\tag{35}
$$

For $F=AQ_\alpha z$, this norm is exactly $\|(1-P)Q_\alpha z\|$, because the closure of the range of $A^*$ is $(1-P)L^2$. The notation $\|(AA^*)^{-1/2}F\|$ means this norm, agreeing with ordinary functional calculus whenever $F\in L^2$. Formula (34) then means the unique orthogonal $L^2$ solution of $Au=F$.

The orthogonal splitting of the actual charge gives the exact positive form identity

$$
\boxed{
q_L[U^{-1}T\xi]
=\|T^*Q_\alpha T\xi\|^2
+\|(AA^*)^{-1/2}D_\alpha T\xi\|^2.
}
\tag{36}
$$

Apply (36) to $\xi_w=T^*w$ and use (32). Also $Q_\alpha r_w=Q_\alpha w-Q_\alpha Pw$, with the first term $o(\sqrt h)$ and the second $O(\sqrt h)$. This proves both statements in (3).

The source is an actual physical commutator. On the compact common core it has the simple exact expression

$$
D_\alpha
=-hQ_\alpha+3hT_\alpha+[p,Q_\alpha]
+ih\,c(E(\nabla_{\rm cart}(\eta\rho))e_\alpha).
\tag{37}
$$

Here the last Clifford contraction is the scalar multiplication commutator $[\eta\rho,Q_\alpha]$. The first two terms follow from homogeneity: the kinetic charge has radial degree $-1$ and $T_\alpha$ has degree $2$. Equation (13) and bounded scalar gradients show $D_\alpha:\mathcal H\to L^2$ has norm $O(h)$ on every fixed compact balanced annulus. This local estimate is consistent with the gap bound giving an $O(\sqrt h)$ leakage, but does not make that leakage $o(\sqrt h)$. The weak definition (35) remains valid for the uncut profile and needs no additional radial operator domain.

Thus the remaining step for native form convergence is precisely
$\|(AA^*)^{-1/2}D_\alpha Pw\|=o(\sqrt h)$. Neither the radial kernel gap nor the compressed charge equation alone proves it.

## A smaller clamping source

The radial buffer in the choice of $I$ improves the preceding batch's tail estimate. Let $E_{\rm bad}=\mathbf1_{\mathbb R\setminus I}(q)$. This projection commutes with the actual radial operator $A_q=h\partial_r+q+\eta\rho$. On the original radial support, its scalar-matrix potential $F_q=q+\eta\rho$ has $|F_q|\ge c>0$. Since $F_q'=3\eta\rho$ is uniformly bounded there,

$$
\|A_qE_{\rm bad}w\|^2
=h^2\|\partial_rE_{\rm bad}w\|^2
+\langle E_{\rm bad}w,(F_q^2-hF_q')E_{\rm bad}w\rangle
\ge c_0\|E_{\rm bad}w\|^2.
\tag{38}
$$

The actual radial theorem says $A_qw=o(\sqrt h)$, so

$$
\|E_{\rm bad}w\|=o(\sqrt h).
\tag{39}
$$

Only radial differentiation occurs in (38); no derivative of the sharp angular projection is taken. As a consequence, the clamping potential correction in equation (29) of the preceding angular-form calculation has expectation $o(h)$, improving its $O(h)$ bound. The commutator $[p-q,Q_\alpha]$ inside the leakage source is still retained; small mass by itself is not a commutator estimate.

## A positive angular deficit

This section uses the full configuration sphere and the actual physical angular Clifford frame. For the sixteen real external spinor labels define

$$
\begin{gathered}
\kappa_{\alpha,j}=c(E_je_\alpha),\qquad
\mathcal D_{S,\alpha}=\sum_j\kappa_{\alpha,j}\nabla_j^S,\\
\mathcal K_{\alpha\beta}
=\frac{hD_N}{2}\delta_{\alpha\beta}
-\frac h2(e_\alpha\mathcal D_{S,\beta}
+e_\beta\mathcal D_{S,\alpha}),\\
\overline K=\frac1{16}\sum_\alpha\mathcal K_{\alpha\alpha},\qquad
\mathcal T_{\alpha\beta}
=\mathcal K_{\alpha\beta}-\delta_{\alpha\beta}\overline K.
\end{gathered}
\tag{40}
$$

For every real unit spinor $k\in\mathbb R^{16}$, the fixed-$k$ Clifford frame is an isometric configuration Clifford frame. Hence its self-adjoint angular operator
$K(k)=\sum_{\alpha,\beta}k_\alpha k_\beta\mathcal K_{\alpha\beta}$ obeys the exact polar identity

$$
K(k)^2-2hK(k)=-h^2\Delta_S+\frac{81}{4}-9h.
\tag{41}
$$

Average this identity over the unit sphere in $\mathbb R^{16}$. Its fourth moment is
$\mathbb E(k_\alpha k_\beta k_\gamma k_\delta)
=(\delta_{\alpha\beta}\delta_{\gamma\delta}+\delta_{\alpha\gamma}\delta_{\beta\delta}+\delta_{\alpha\delta}\delta_{\beta\gamma})/(16\cdot18)$.
Since $\mathcal K_{\alpha\beta}$ is symmetric in its external indices, this gives
$\mathbb E K(k)^2=\overline K^2+\frac1{144}\sum_{\alpha,\beta}\mathcal T_{\alpha\beta}^2$. No two distinct angular operators have been commuted. Thus on the common physical angular core,

$$
\boxed{
\mathfrak d_{\rm ang}[v]
:=h^2\|\nabla_Sv\|^2+(9/2-h)^2\|v\|^2
-\|(\overline K-h)v\|^2
=\frac1{144}\sum_{\alpha,\beta}
\|\mathcal T_{\alpha\beta}v\|^2\ge0.
}
\tag{42}
$$

The identity extends by the angular form closure, and may be integrated over the logarithmic radial variable. Its coefficient $144$ is independent of the matrix rank.

## An exact fermion-vacuum representative

The accepted negative occupation theorem gives
$\|\,\|M\|_{\rm HS}t\|=o(1)$ and $a_\alpha t=o_{\mathcal H}(1)$. Choose a smooth scalar cutoff $\varrho$ equal to one near $M=0$ and supported in $\|M\|_{\rm HS}<1/2$. The established scalar multiplier estimates give $\varrho t-t=o_{\mathcal H}(1)$: its lost mass is $o(1)$ and its normalized charge commutator is $o(1)$. On this support $H_F=I+iM\ge1/2$. Define the exact canonical annihilators and vacuum projection

$$
b=\tfrac12H_F^{-1/2}a,\qquad
P_0=\prod_{j=1}^{16}(1-b_j^*b_j),\qquad
t_0=P_0\varrho t.
\tag{43}
$$

The $b_j$ have exact canonical CAR; their number projections commute. The previously established native multiplier bounds apply to the fixed smooth matrix $H_F^{-1/2}$ and to these finite products. Expanding $1-P_0$ as a sum of sixteen terms, each with a rightmost annihilator applied to $\varrho t$, proves
$t_0-t=o_{\mathcal H}(1)$. Furthermore $a_\alpha t_0=0$ exactly. The projection is physical and angular. Its bounded products and the accepted $[f,a_\alpha]=O(h)$ imply $[f,P_0]=O(h)$.

Consequently $Q_\alpha t_0=o(\sqrt h)$ and $A_qUt_0=o(\sqrt h)$: in the latter identity $P_0$ commutes with the radial derivative and only $[q,P_0]=O(h)$ is added. For every real unit $k$, the exact polar formula now has zero occupation source. Polarizing it with the finitely many vectors $e_\alpha$ and $(e_\alpha+e_\beta)/\sqrt2$ yields all $136$ symmetric equations

$$
\boxed{
(\mathcal K_{\alpha\beta}+\delta_{\alpha\beta}q)Ut_0
=o(\sqrt h),\qquad
\mathfrak d_{\rm ang}[Ut_0]=o(h).
}
\tag{44}
$$

This conclusion concerns an actual native-form representative of the observation, not a selected Yukawa eigenvector.

The original $t$ has a source which must be kept. Put

$$
n_{\alpha\beta}
=\frac{a_\alpha^*a_\beta+a_\beta^*a_\alpha}{8},\qquad
\overline n=\frac1{16}\sum_\alpha n_{\alpha\alpha}.
\tag{45}
$$

The same polarization of the exact polar formula on $w=Ut$ gives

$$
\boxed{
\begin{gathered}
(\mathcal K_{\alpha\beta}+\delta_{\alpha\beta}q
+2\eta\rho n_{\alpha\beta})w=o(\sqrt h),\\
\sum_{\alpha,\beta}
\|[\mathcal T_{\alpha\beta}
+2\eta\rho(n_{\alpha\beta}-\delta_{\alpha\beta}\overline n)]w\|^2
=o(h).
\end{gathered}
}
\tag{46}
$$

Native form closeness $t_0-t=o_{\mathcal H}(1)$ does not by itself make the bare angular deficit of the original $t$ an $o(h)$ quantity: the ordinary angular graph comparison is only at its unscaled leading order. Equation (46) is the closed statement on that original vector.

## Clifford expression and moving vacuum source

Take the $135$ real symmetric traceless matrices
$S\in\{\gamma^i,\gamma^{ijkl}\}$, normalized by $\operatorname{Tr}(S^2)=16$. Define

$$
G_S=\sum_{\alpha,\beta}S_{\alpha\beta}\mathcal K_{\alpha\beta}
=-h\sum_{\alpha,\beta}S_{\alpha\beta}
e_\alpha\mathcal D_{S,\beta}.
\tag{47}
$$

Their Hilbert--Schmidt orthogonality in the external indices gives the exact alternative form

$$
\boxed{
\mathfrak d_{\rm ang}[v]
=\frac1{2304}\sum_{135\ \mathrm{matrices}\ S}\|G_Sv\|^2.
}
\tag{48}
$$

In particular the entire $135$-row on $Ut_0$ has Gram matrix $o(h)$. This is a symmetric grade-one/four constraint, separate from the antisymmetric angular response in the preceding batches.

It does not eliminate the moving vacuum connection. On the exact vacuum,

$$
P_0e_\alpha\kappa_{j\beta}P_0
=\left([(E_n)_\alpha-i(B/\nu)_\alpha]\cdot(E_j)_\beta\right)P_0.
\tag{49}
$$

For grade-four $S$, contraction of the scalar coefficient on the right with $S_{\alpha\beta}$ is zero: its external Clifford degrees are at most three. Thus the compressed principal coefficient of $P_0G_SP_0$ vanishes, but its remaining multiplication term is

$$
-h\sum_{j,\alpha,\beta}S_{\alpha\beta}
P_0e_\alpha\kappa_{j\beta}(\nabla_j^SP_0)P_0.
\tag{50}
$$

This term is retained. The complementary component $(1-P_0)G_SP_0$ still contains angular derivatives. No smallness of the complete Berry or Born--Huang term follows merely from the zero compressed principal coefficient.

## Boundary of the conclusion

The native projection estimate is now an operator theorem on the complete local physical form domain. It permits the actual conditional radial profile and its error to be used as bounded native form inputs. The refined commutator closes the compressed physical charge equation, and the exact positive decomposition leaves only the radial-charge leakage in (3) for native form convergence.

The angular result supplies a further positive quantity saturated at order $o(h)$ on an exact fermion-vacuum representative, with every moving-frame source retained. A strictly positive native lower bound on this quantity under the simultaneous fermion-vacuum and conditional radial constraints is not established. In general the angular deficit has zero modes, including constant angular spinors, so its positivity alone is insufficient.

Neither the leakage bound nor the angular deficit currently excludes a nonzero balanced observation. The original positive point-spectrum existence question remains undecided.

## Subsequent development

The sixty-first batch uses Jacobi and the actual occupation commutator to cancel the angular radial-parameter derivative. It identifies the remaining vacuum angular source, the actual constraint-energy excess and its radial-resolvent leakage bound, while retaining the smooth clamp and complete occupation terms. See the [radial leakage theorem](core-negative-radial-leakage.md).
