# The physical angular form of the conditional radial vacuum

## Result

The conditional radial profile from [the preceding batch](core-negative-angular-compatibility.md) admits a rank-uniform comparison in the unscaled physical form norm. This closes part of the angular-derivative issue left by its $L^2$ projection theorem. It does not give a comparison in the stronger form norm with energy divided by $h$.

Let $t=\chi u$ be the accepted compact balanced negative-endpoint observation. There is a compact physical profile vector $t_{\rm prof}$, obtained from a weighted conditional radial projection, such that

$$
\boxed{
\|t-t_{\rm prof}\|=o(1),\qquad
q_L[t_{\rm prof}]=o(1),\qquad
q_L[t-t_{\rm prof}]=o(1).
}
\tag{1}
$$

On the common compact observation this also gives
$\|h\nabla(t-t_{\rm prof})\|=o(1)$. The derivative conclusion is proved from a projection estimate and physical positivity; it is not obtained by differentiating the previous $o(L^2)$ error.

The exact angular form on the conditional profile has a particularly simple scalar-matrix potential. Put

$$
q(n)=f(n)/\eta(n),\qquad \nu=x^2\eta,\qquad
c_h=\frac{81}{4}-9h.
\tag{2}
$$

On a fixed negative spectral range of $q$, let $T_+$ be the normalized radial-kernel isometry with parameter $q+h$, let $\mathcal A_+=T_+^*dT_+$, and let
$\mathcal V_+=\sum_j(d_jT_+)^*(1-T_+T_+^*)d_jT_+$. After the explicit change of amplitude given below, the profile form is

$$
\boxed{
\mathfrak e_h[\zeta]
=h^2\| (d+\mathcal A_+)\zeta\|^2
+h^2\langle\zeta,\mathcal V_+\zeta\rangle
+\langle\zeta,(c_h-q^2-3hq-h^2)\zeta\rangle.
}
\tag{3}
$$

The connection is anti-Hermitian and $\mathcal V_+\ge0$. They retain the derivatives of the complete Yukawa spectral calculus, including all internal degeneracies. No smooth eigenbasis or spectral gap between Yukawa eigenvalues is assumed. A smooth negative clamping outside the carrying range produces the explicit extra matrix potential in (29), whose expectation on the constructed amplitude is $O(h)$.

The positive term in (3) has the basis-free radial-derivative lower bound (34). Separately, the original actual state satisfies a vacuum-projected angular Dirac equation at error $o(\sqrt h)$ and a complete angular Dirac spectral comparison at error $o(1)$; these are (43) and (45). The angular Dirac operator acts on the full configuration sphere and preserves the complete physical Gauss condition.

The results constrain the remaining angular amplitude but do not yet exclude it. In particular (1) gives $o(1)$ energy, whereas the original packet has energy $O(h^{5/3})$ and the preceding native response uses energy divided by $h$.

These fifty-ninth-batch analytic derivations are pending independent review. They use the accepted [conditional radial kernel](core-negative-angular-compatibility.md), [full Yukawa derivative column](core-yukawa-mass-image.md), [balanced matrix derivative estimate](core-configuration-frequency.md), and [balanced kinetic bound](core-balanced-kinetic.md). No new external source, search snippet, download, or numerical computation is used.

## Actual radial identity and form factorization

Retain all compact, physical, balanced observation hypotheses of the preceding batch. In particular $x$ lies in a fixed annulus, $\eta=\nu/x^2$ is bounded above and below, $s\|A_y\|$ is bounded, $\sqrt h\,s=o(1)$, and sufficiently many enclosing physical cutoffs are available. Write $D_N=9d$, $h=d^{-1}$, $r=\log x$, and

$$
w(r,n)=(Ut)(r,n)=x^{D_N/2}t(x,n).
\tag{4}
$$

The measure is $dr\,dn$. The actual Hamiltonian is $L=-h^2\Delta+\nu^2+2xf$, with the complete Hermitian Yukawa operator $f(n)$ retained. Define

$$
\mathcal B=h\partial_r+q(n)+\eta(n)e^{3r}.
\tag{5}
$$

The previous actual radial theorem says
$\|\mathcal Bw\|=o(\sqrt h)$ and $\|\mathscr Ct\|=O(\sqrt h)$, where $\mathscr C=f+x^3\eta^2$.

For every compact physical smooth vector, polar integration gives the exact form identity

$$
\begin{aligned}
q_L[U^{-1}w]
={}&\|x^{-1}\mathcal Bw\|^2\\
&+\int x^{-2}\left(
h^2|\nabla_S w|^2
+\langle w,(c_h-q^2-2hq+h\eta x^3)w\rangle
\right)\,dr\,dn.
\end{aligned}
\tag{6}
$$

Here and below the derivative norm includes all tangential directions. To verify (6), the ordinary radial kinetic form after (4) is

$$
\int x^{-2}\left(h^2|\partial_rw|^2
+\frac{h^2D_N(D_N-4)}4|w|^2\right)\,dr\,dn.
\tag{7}
$$

With $F=q+\eta x^3$, the cross term in $\|x^{-1}(h\partial_r+F)w\|^2$ is $h(2F-F')=2hq-h\eta x^3$. Moreover
$F^2/x^2=q^2/x^2+2xf+\nu^2$. This proves (6), since $h^2D_N(D_N-4)/4=c_h$. The cancellation includes the full Yukawa operator, with no angular compression.

The compact ordinary kinetic bound gives

$$
\|x^{-1}h\nabla_Sw\|\le C.
\tag{8}
$$

All identities extend by physical form approximation. Formula (6) does not separate the angular operator from the physical Gauss condition.

## A smooth profile without internal eigenvalue gaps

On the carrying angular region, choose a fixed compact negative interval $I$ of $q$ such that

$$
\|\mathbf1_{\mathbb R\setminus I}(q)w\|=O(\sqrt h).
\tag{9}
$$

Such an interval follows directly from the annular bounds and $\mathscr C=\eta(q+\eta x^3)$, as in the preceding batch. Enlarge $I$ slightly and choose a fixed smooth real function $\kappa$ which equals the identity on that enlargement and takes values in a compact subset of $(-\infty,0)$. Set

$$
p=\kappa(q).
\tag{10}
$$

This is an extension of the profile parameter, not an assumption that a sharp spectral projector has bounded angular derivatives. The entire fermion space remains present. The actual and extended parameters differ only on an $O(\sqrt h)$ portion of the observed vector. Outside the angular carrying set, a smooth positive extension of $\eta$ may be used; all estimates are local to a fixed balanced enlargement.

For a scalar parameter $z$ in the resulting fixed negative interval, put

$$
\begin{gathered}
a_z=-\frac{2z}{3h},\qquad b=\frac{2\eta}{3h},\\
g_{z,\eta}(r)
=\left(\frac{3b^{a_z}}{\Gamma(a_z)}\right)^{1/2}
\exp\left[-\frac{zr}{h}-\frac{\eta e^{3r}}{3h}\right].
\end{gathered}
\tag{11}
$$

Define the isometry $T=T_{p,\eta}$ by functional calculus,
$(T\xi)(r)=g_{p,\eta}(r)\xi$. Then $T^*T=1$ and $P=TT^*$ is an orthogonal radial projection. The previous radial theorem and (9) imply

$$
\|(1-P)w\|=o(1).
\tag{12}
$$

Indeed $P$ agrees with the actual conditional kernel projection on $I$; its action on the remaining part is uniformly bounded. This argument requires no derivative of the sharp projection in (9).

The necessary coefficient-column estimates are rank uniform:

$$
\left\|(\nabla_{S,j}f)_j\right\|\le C,
\qquad |\nabla_S\eta|\le C,
\qquad
\left\|(\nabla_{S,j}p)_j\right\|\le C.
\tag{13}
$$

The first is the accepted full Yukawa coefficient bound $\|\sum_jF_j^2\|\le240Nd$, divided by $Nd$. The second follows from the balanced potential derivative estimate. Scalar normalization and a fixed smooth functional calculus give the third; the usual Fourier integral proof acts on the complete column and introduces no factor equal to the number of angular directions. The adjoint row has the same bound for these Hermitian derivatives.

## Derivative of the whole radial projection

Let $\mathcal B_p=h\partial_r+p+\eta x^3$, so $\mathcal B_pT=0$. Differentiating this equation, then projecting orthogonally to its kernel, gives

$$
N_j:=(1-P)\nabla_{S,j}T
=-\mathcal B_p^*(\mathcal B_p\mathcal B_p^*)^{-1}
B_jT,
\qquad B_j=\nabla_{S,j}p+(\nabla_{S,j}\eta)x^3.
\tag{14}
$$

The partner gap is $\mathcal B_p\mathcal B_p^*\ge ch$ uniformly, exactly as in the preceding batch. All fixed positive and negative radial moments of the kernel are bounded on the retained parameter range. Equation (13) therefore gives both source estimates

$$
T^*\sum_jB_j^2T\le C,
\qquad \sum_jB_jPB_j\le C.
\tag{15}
$$

For example the second estimate follows by expanding $B_j=\partial_jp+\eta_jx^3$, using the full derivative row, and using the bounded operator $x^3P$ and its adjoint. Consequently

$$
\sum_jN_j^*N_j\le C/h,
\qquad \sum_jN_jN_j^*\le C/h.
\tag{16}
$$

Since $dP=NT^*+TN^*$, these two bounds imply

$$
\boxed{\left\|(\nabla_{S,j}P)_j\right\|\le C h^{-1/2}.}
\tag{17}
$$

This proof uses the gap above the entire radial kernel. It never divides by the difference of two Yukawa eigenvalues. The same statement holds for the shifted parameter $p+h$.

## Weighted projection and the actual physical form

The metric appearing in (6) is $x^{-2}dr$. Its normalized kernel is particularly simple. Put

$$
m(p,\eta)=\langle g_{p,\eta},x^{-2}g_{p,\eta}\rangle_r
=b^{2/3}\frac{\Gamma(a_p-2/3)}{\Gamma(a_p)}.
\tag{18}
$$

Direct substitution in (11) gives the exact identity

$$
x^{-1}T_{p,\eta}=T_{p+h,\eta}\,m(p,\eta)^{1/2}.
\tag{19}
$$

Write $T_+=T_{p+h,\eta}$, $P_+=T_+T_+^*$, and define

$$
\mathcal P_w=xP_+x^{-1},\qquad
v=\mathcal P_ww=xT_+\zeta,
\qquad \zeta=T_+^*x^{-1}w.
\tag{20}
$$

The projection $\mathcal P_w$ is orthogonal in the weighted radial metric and has the same range as $P$. Uniform Gamma moments show that it is uniformly bounded in the ordinary radial $L^2$ space as well. Since $\mathcal P_wP=P$, (12) implies

$$
\|v-w\|=o(1).
\tag{21}
$$

Unlike an attempted derivative of (21), differentiating the bounded projection itself is controlled by (17). Since $x$ is independent of the angular variables,

$$
\begin{aligned}
\|x^{-1}h\nabla_Sv\|
&=\|h\nabla_S(P_+x^{-1}w)\|\\
&\le\|x^{-1}h\nabla_Sw\|+C\sqrt h\,\|x^{-1}w\|.
\end{aligned}
\tag{22}
$$

Thus the squared angular kinetic form of $v$ is at most that of $w$ plus $O(\sqrt h)$, by (8). More generally the bound is $(1+\epsilon)$ times the original kinetic form plus $Ch\epsilon^{-1}\|x^{-1}w\|^2$. An absolute $O(h)$ comparison has not been inferred from this estimate.

The profile satisfies $\mathcal B_pv=0$. Since $\mathcal B_qv=(q-p)v$ and $q-p$ is supported on the tail in (9), uniform radial moments give
$\|x^{-1}\mathcal B_qv\|=O(\sqrt h)$. The remaining potential in (6) passes from $w$ to $v$ with an $o(1)$ error. This follows from (21), bounded angular coefficients, and uniform higher positive and negative radial moments of $v$; a fixed radial truncation followed by Cauchy--Schwarz proves the weighted assertion. Therefore

$$
q_L[U^{-1}v]\le q_L[t]+O(\sqrt h)+o(1)=o(1)
\tag{23}
$$

whenever the uncut profile belongs to the realization in question.

For the native Dirichlet realization, or to keep a compact observation in the global realization, insert a real radial cutoff $\chi_{\rm out}=1$ near the original annular support, with a fixed positive collar inside the physical domain. Set $t_{\rm prof}=U^{-1}\chi_{\rm out}v$. The conditional kernels have uniformly exponentially small off-diagonal radial tails across this collar. Explicitly, the product of their $L^2$ masses on two separated radial sets is exponentially small: at least one set stays a fixed distance from the conditional root. This follows directly from the strictly peaked density (11), uniformly on the compact parameter range. Polynomial radial factors have the same property.

The cutoff commutes with angular differentiation and only decreases its kinetic contribution. Its radial product-rule term is $h(\partial_r\chi_{\rm out})v$, which is exponentially small; the clamping residual remains $O(\sqrt h)$. The potential change is also exponentially small. Thus (21) and (23) hold for $t_{\rm prof}$ in the actual compact physical form domain.

The functional calculus, radial projection, and cutoffs commute with the gauge action. The full physical positivity $L\ge0$ can now be used. The triangle inequality for $L^{1/2}$ gives

$$
q_L[t-t_{\rm prof}]
\le2q_L[t]+2q_L[t_{\rm prof}]=o(1).
\tag{24}
$$

On the common compact region the scalar potential is bounded and $\Phi$ is bounded below uniformly. Since the difference has norm $o(1)$, (24) implies its ordinary semiclassical gradient norm is $o(1)$. This proves (1).

## Exact angular form on the profile

On the uncut profile, $v=xT_+\zeta=T_{p,\eta}m^{-1/2}\zeta$. Hence its norm is

$$
\|v\|^2=\langle\zeta,m^{-1}\zeta\rangle.
\tag{25}
$$

Define the connection and horizontal derivative intrinsically by

$$
\mathcal A_{+,j}=T_+^*\nabla_{S,j}T_+,\qquad
N_{+,j}=(1-P_+)\nabla_{S,j}T_+,\qquad
\mathcal V_+=\sum_jN_{+,j}^*N_{+,j}.
\tag{26}
$$

Differentiating $T_+^*T_+=1$ gives $\mathcal A_+^*=-\mathcal A_+$. The orthogonal splitting of $d(T_+\zeta)$ gives exactly

$$
\|x^{-1}h\nabla_Sv\|^2
=h^2\|(d+\mathcal A_+)\zeta\|^2
+h^2\langle\zeta,\mathcal V_+\zeta\rangle,
\qquad 0\le\mathcal V_+\le C/h.
\tag{27}
$$

No separately bounded derivative of an eigenvector is used in this decomposition. The covariant derivative is defined by $T_+^*d(T_+\zeta)$; this definition also specifies its form domain.

The remaining radial integral is exact. Gamma moments give

$$
\eta\langle g_{p,\eta},xg_{p,\eta}\rangle
=(-p-h)m(p,\eta).
\tag{28}
$$

Inserting this in (6), or completing the radial square with $p$ in place of $q$, yields the exact extended effective form

$$
\boxed{
\begin{aligned}
\mathfrak e_h^{\rm ext}[\zeta]
={}&h^2\|(d+\mathcal A_+)\zeta\|^2
+h^2\langle\zeta,\mathcal V_+\zeta\rangle\\
&+\left\langle\zeta,
\left[c_h-p^2-3hp-h^2
-2(q-p)(p+h)\right]\zeta\right\rangle.
\end{aligned}
}
\tag{29}
$$

The last term proportional to $q-p$ is the retained clamping source. It vanishes on the carrying interval and has expectation $O(h)$ on the constructed amplitude, by (9), (20), and uniform radial moments. On that interval (29) reduces to (3).

For the constructed compact amplitude, the difference between the uncut form (29) and the cutoff profile form is exponentially small. Angular off-diagonal tails are also controlled: the kernel between separated radial sets and its fixed parameter derivatives have exponential bounds, while the input has bounded semiclassical angular gradient by (8). More explicitly, the scalar-parameter kernel and each fixed parameter derivative have radial Hilbert--Schmidt norm at most $Ch^{-M}e^{-c/h}$. Multiply its parameter extension by a fixed compact cutoff. Two further parameter derivatives bound the Fourier $L^1$ norm, and one additional derivative bounds its first Fourier moment. The operator-valued Fourier formula and (13) then give the same exponentially small angular derivative column without a matrix-dimension factor. Consequently

$$
\mathfrak e_h^{\rm ext}[\zeta]=o(1),\qquad
\langle\zeta,m^{-1}\zeta\rangle=\|t\|^2+o(1).
\tag{30}
$$

This is a constrained angular energy statement on an actual amplitude. It is not an $o(h)$ effective equation, and it does not discard the connection or the horizontal derivative term.

## A positive radial-profile derivative cost

The term $\mathcal V_+$ has a concrete basis-free lower bound. Let $\rho=x^3$, and define the mean and variance matrices on the shifted kernel by

$$
R=T_+^*\rho T_+=-\frac{p+h}{\eta},\qquad
\Sigma=T_+^*\rho^2T_+-R^2
=-\frac{3h(p+h)}{2\eta^2}>0.
\tag{31}
$$

Put $Y=(1-P_+)\rho T_+=\rho T_+-T_+R$. Then $Y^*Y=\Sigma$. Differentiating the mean and retaining the connection gives

$$
\nabla_{S,j}R+[\mathcal A_{+,j},R]
=N_{+,j}^*Y+Y^*N_{+,j}.
\tag{32}
$$

For any unit fermion vector $\xi$ at the angular point, Cauchy--Schwarz therefore yields

$$
\sum_j
\left|\langle\xi,
(\nabla_{S,j}R+[\mathcal A_{+,j},R])\xi\rangle\right|^2
\le4\langle\xi,\Sigma\xi\rangle
\langle\xi,\mathcal V_+\xi\rangle.
\tag{33}
$$

Equivalently,

$$
\boxed{
h^2\langle\xi,\mathcal V_+\xi\rangle
\ge\frac{h^2}{4\langle\xi,\Sigma\xi\rangle}
\sum_j\left|\langle\xi,
(\nabla_{S,j}R+[\mathcal A_{+,j},R])\xi\rangle\right|^2.
}
\tag{34}
$$

Since $\Sigma$ is of order $h$, variation of the conditional radial center has an unavoidable angular energy cost of order $h$. The covariant derivative and the full matrix variance are retained; replacing them by the derivative of a selected scalar eigenvalue would require an additional premise.

## Spectral formula at degeneracy

The connection can also be written as a spectral divided difference. For two negative scalar parameters $z,z'$ define

$$
S_h(z,z')
=\langle g_{z,\eta},g_{z',\eta}\rangle_r
=\frac{\Gamma((a_z+a_{z'})/2)}
{\sqrt{\Gamma(a_z)\Gamma(a_{z'})}}.
\tag{35}
$$

It is independent of $\eta$. For the unshifted isometry, functional differentiation gives

$$
\mathcal A_j
=\iint\frac{1-S_h(z,z')}{z-z'}
\,dE_p(z)\,(\partial_jp)\,dE_p(z'),
\tag{36}
$$

where the diagonal value is zero. The horizontal derivative kernel for the $p$ variation is

$$
n_{z,z'}(r)
=\frac{S_h(z,z')g_{z,\eta}(r)-g_{z',\eta}(r)}{z-z'},
\qquad
\|n_{z,z'}\|_r^2
=\frac{1-S_h(z,z')^2}{(z-z')^2}.
\tag{37}
$$

The diagonal limit is $\psi_1(a_z)/(9h^2)$, where $\psi_1$ is the derivative of the logarithmic derivative of $\Gamma$. The $\eta$ derivative contributes $(\partial_j\eta)\partial_\eta g_{p,\eta}$ and has zero vertical connection. For (26) replace $p$ by $p+h$ throughout. All apparent denominators in (36)--(37) have regular diagonal limits; the projection proof (14)--(17) supplies their rank-uniform horizontal bound without an eigenbasis calculation.

## The actual angular Dirac equation

Fix a supercharge index $\alpha$. Let $\kappa_{\alpha,j}=c(E_j e_\alpha)$ be its constant Cartesian Clifford frame and $e_\alpha=c(E_n e_\alpha)$ its radial Clifford multiplication. Define on the full configuration sphere

$$
\mathcal D_{S,\alpha}=\sum_j\kappa_{\alpha,j}\nabla^S_j,
\qquad
\Lambda_\alpha=-e_\alpha\mathcal D_{S,\alpha},
\qquad
\mathcal A_\alpha^{\rm ang}=\Lambda_\alpha+D_N/2,
\qquad K_\alpha=h\mathcal A_\alpha^{\rm ang}.
\tag{38}
$$

The operator $\mathcal A_\alpha^{\rm ang}$ is self-adjoint on the sphere. Its connection and spin contributions are already contained in the moving Clifford frame and $\Lambda_\alpha$. It is not identified with the total Spin(9) rotation generator. Both the Euclidean Clifford Dirac operator and $e_\alpha$ commute with the complete physical gauge action, so (38) preserves the physical Gauss condition.

Set $\mathfrak f_\alpha=T_\alpha/\nu$ and $n_\alpha=a_\alpha^*a_\alpha/4$. Since $a_\alpha=e_\alpha-i\mathfrak f_\alpha$, one has $ie_\alpha\mathfrak f_\alpha=1-2n_\alpha$. The exact polar supercharge formula is

$$
UQ_\alpha U^{-1}
=-ix^{-1}e_\alpha
\left[h\partial_r-K_\alpha
+ix^3\eta e_\alpha\mathfrak f_\alpha\right].
\tag{39}
$$

Subtract the actual radial factor (5). The result on the original vector is

$$
\boxed{
(K_\alpha+q+2x^3\eta n_\alpha)w
=\mathcal Bw-ix e_\alpha UQ_\alpha t
=o_{L^2}(\sqrt h).
}
\tag{40}
$$

This keeps the entire occupation source. The endpoint estimate only states $n_\alpha t=o_{\mathcal H}(1)$; it is not silently strengthened to $o(\sqrt h)$. Since $q+x^3\eta=\mathscr C/\eta=O_{L^2}(\sqrt h)$ on $t$, (40) implies

$$
(K_\alpha-x\nu)w=o_{L^2}(1).
\tag{41}
$$

Projecting (40) by the exact multiplication projection $1-n_\alpha$ removes the occupation source without differentiating it:

$$
\boxed{(1-n_\alpha)(K_\alpha+q)w=o_{L^2}(\sqrt h).}
\tag{42}
$$

This is the more precise vacuum-projected angular equation. In the notation used for the effective amplitude, its actual unprojected source is still $2x^3\eta n_\alpha w$:

$$
(K_\alpha+q)w=-2x^3\eta n_\alpha w+o(\sqrt h).
\tag{43}
$$

## Angular spectral constraint

The Clifford polar identities give

$$
(\mathcal A_\alpha^{\rm ang}-1)^2
=-\Delta_S+(D_N-2)^2/4.
\tag{44}
$$

For a sign check, $\Lambda_\alpha$ annihilates a constant spinor and sends $e_\alpha$ times that spinor to $-(D_N-1)$ times itself. The angular Dirac positive branch of $K_\alpha$ starts at $9/2$, while its negative branch stays uniformly below zero.

The scalar $x\nu$ is positive on the observation. A bounded positive scalar extension to an enclosing angular/radial region has derivative $O(s)$, so its commutator with $K_\alpha$ is $O(hs)=o(1)$. The resolvent product rule applied to (41) therefore gives, for every fixed bounded continuous function $F$,

$$
\boxed{F(K_\alpha)w-F(x\nu)w=o_{L^2}(1).}
\tag{45}
$$

This is a comparison with the actual angular spectral calculus. The negative angular spectral projection has norm tending to zero on $w$, and any further smooth observation supported where $x\nu\le9/2-\delta$ has norm tending to zero for fixed $\delta>0$. In the conditional radial description the corresponding leading center satisfies $-\lambda/\eta\ge9/2$ in the observed measure.

Combining (41) and (44) also gives the actual angular kinetic balance

$$
h^2\|\nabla_Sw\|^2
=\langle t,(x^2\nu^2-81/4)t\rangle+o(1).
\tag{46}
$$

Unlike a scalar lower barrier alone, (40)--(45) retain the angular Dirac branch and the complete occupation-dependent operator relation.

## The projected angular equation and its remaining source

For a direct unweighted description, write $w=T\xi+R$ with $\xi=T^*w$, $R=(1-P)w$. The exact projection of (43) is

$$
(T^*K_\alpha T+q)\xi
=-T^*K_\alpha R
-2T^*(x^3\eta n_\alpha w)
+o(\sqrt h)
\tag{47}
$$

on the genuine negative parameter range; a clamped extension retains its explicit $q-p$ source. The first term is interpreted weakly as
$\langle\zeta,T^*K_\alpha R\rangle=\langle K_\alpha T\zeta,R\rangle$. It is $o(1)$ for tests with bounded $\|K_\alpha T\zeta\|$. It has not been proved $o(\sqrt h)$ solely from the radial projection theorem.

The sharper vacuum-projected equation has the weak version

$$
\left\langle (K_\alpha+q)(1-n_\alpha)T\zeta,T\xi\right\rangle
=-\left\langle (K_\alpha+q)(1-n_\alpha)T\zeta,R\right\rangle
+o(\sqrt h)\|\zeta\|.
$$

The test is required to lie in the displayed angular graph domain. This formula retains the order of $n_\alpha$ and $q$. If the graph norm is bounded, the remaining cross source is $o(1)$; no derivative of $R$ is taken.

For the weighted compact profile constructed in (20)--(24), the newly proved physical form comparison implies $K_\alpha(w-Ut_{\rm prof})=o(1)$ as well. Thus the analogous weighted equation is an actual leading-order angular equation. This does not improve its residual to the scale in (42).

The principal coefficient compression in $T^*K_\alpha T$ is the completely positive map

$$
\mathcal T_h(B)=\int g_{p,\eta}(r)B g_{p,\eta}(r)\,dr
=\iint S_h(z,z')\,dE_p(z)B\,dE_p(z').
\tag{48}
$$

The derivative term $h\int g_{p,\eta}B_j(\partial_jg_{p,\eta})\,dr$ must also be retained. The compressed coefficients are not assumed to satisfy the original Clifford relations. Formula (48), the derivative term, and the two sources in (47) specify the remaining matrix problem without selecting eigenvectors near a degeneracy.

## Scope

The angular amplitude now has an exact effective quadratic form, a positive radial-profile derivative cost, and an actual leading-order form comparison. The original vector also obeys the sharper vacuum-projected angular Dirac equation. The current gap is the native-scale control of the profile error and the remaining projected charge source. Neither a spectral gap for the effective angular form nor exclusion of all admissible physical amplitudes has been proved. The original increasing-rank finite-mass point-spectrum question remains unresolved.

## Sixtieth-batch continuation

The [sixtieth-batch native estimate](core-negative-angular-native-scale.md) improves the projection to boundedness on the full local form space with energy divided by $h$, and closes its compressed charge equation. An exact positive radial leakage remains for native form convergence. The new angular deficit is saturated by an exact fermion-vacuum representative; the original occupation and moving-frame sources remain.
