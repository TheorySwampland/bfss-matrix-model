# Coupling of the radial excess and transverse energy defect

## Result

On the same actual observation in a fixed positive-potential balanced annulus, the radial excess from the [clamp-response calculation](core-negative-clamp-response.md) is a positive spatially weighted version of the raw transverse defect from the [raw-energy theorem](core-diffuse-raw-energy-defect.md). The two apparent degenerations are equivalent there: the actual radial annihilator tends to zero at its natural norm scale if and only if the common diffuse transverse source tends to zero. There is no additional degeneration assumption in applying the diffuse theorem to the established negative-endpoint observation.

Write $\nu_o=\sqrt{2U}$ for the radial potential magnitude, $\nu_d=\nu_o/x$ for the diffuse frequency coefficient, and $\kappa=\nu_d^{-1}$. If $k_\alpha$ is the actual raw transverse response, define the positive spatial functional

$$
\widehat\mu_h(b)=\langle k_1,b(y)k_1\rangle.
$$

On either of these equivalent norm-degenerating branches, the new identification is

$$
\boxed{
\mathfrak E_h=\widehat\mu_h(\kappa^2)+o(1),\qquad
c\mu_h(1)-o(1)\le\mathfrak E_h\le C\mu_h(1)+o(1).
}
\tag{1}
$$

The old measure $\mu_h$ records only the variance coordinate $\vartheta$; in general that marginal does not determine the weight in (1). The complete positive $1+135$ angular commutator response is a finite Clifford transformation of the same raw response. Its mean and trace-free pieces give an orthogonal Clifford decomposition of that response, rather than independent positive energy to add to it.

The [Hamiltonian defect theorem](core-diffuse-hamiltonian-defect.md) already places any surviving raw mass outside every fixed scaled Hamiltonian interval. The same escape holds for every angular commutator response here. The coupling identifies the radial excess with that unresolved mass. It supplies neither its vanishing nor a strict positive lower bound. The actual radial-profile leakage remains a radial-resolvent-weighted quantity bounded by $C\mathfrak E_h+o(1)$.

These sixty-third-batch analytic derivations are pending independent review. They use the accepted native statements in the linked notes, retain the complete physical Gauss condition, and apply to the original global or native full Dirichlet realization. All observations are unnormalized; no positive lower bound for their mass is assumed.

## Common actual observation

Keep

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\quad
\mathsf R=(1+\mathsf A)^{-1},\\
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3},\qquad
t=gu,\quad g=G(n)\chi(x),\quad n=y/x.
\end{gathered}
\tag{2}
$$

The same real gauge-invariant observation $g$ is used throughout. Its support and the accepted enclosing supports lie in a fixed compact interior balanced annulus. In addition to $0<x_-\le x\le x_+$ and $s\|\mathcal A(y)\|\le M$, impose the common fixed positive-potential condition $\nu_o\ge\nu_0>0$. The angular cutoff $G$ is homogeneous of degree zero. Its first derivatives have the accepted bound $Cs$; radial derivatives of $g$ involve only the fixed function $\chi$. Every spin type and both fermion parities remain present.

Use $\mathcal U$ for the unitary map from physical coordinates to log-radial coordinates, and put $w=\mathcal Ut$. This distinguishes the unitary transformation from the scalar potential $U$. The precise coefficient correspondence is

$$
\begin{gathered}
U=x^4V,\qquad \eta=\sqrt{2V},\qquad
\nu_o=x^2\eta,\qquad \nu_d=x\eta,\qquad
\kappa=\frac{x}{\nu_o}=\frac1{\nu_d},\\
B=\Phi+2U=x\mathscr C,\qquad
q_Y=f/\eta,\qquad F=q_Y+x^3\eta=\mathscr C/\eta=\kappa B,\\
\mathscr D=h(y\cdot\nabla+9d/2),\qquad
A_q=h\partial_r+F=\mathcal U(\mathscr D+F)\mathcal U^{-1}.
\end{gathered}
\tag{3}
$$

The subscript on $q_Y$ distinguishes the angular Yukawa multiplier from the norm-small defect denoted $q$ in the diffuse notes. Here that defect is called $d_h$. Set

$$
\begin{gathered}
z=Bt/\sqrt h,\qquad
v=xgD_{\rm half}u/\sqrt h,\qquad d_h=z+\nu_dv,\\
a=3\nu_d^2,\qquad W=6\nu_d,\qquad
\ell=\mathsf A\mathsf Rz+2\mathsf R(av),\\
\rho_h=\|\mathsf R\ell\|+h^{1/8},\qquad
\epsilon_h=\rho_h^{1/18}+h^{1/4},\\
\xi_h=\frac{(\mathscr D+F)t}{\sqrt h},\qquad
\mathfrak E_h=q_{\mathsf A}[\xi_h]
=h^{-2}q_L[\mathcal U^{-1}A_qw].
\end{gathered}
\tag{4}
$$

In the definition of $v$, the half-density radial derivative is pulled back to physical coordinates. The accepted actual image estimates give bounded $\mathcal H_{\mathsf A}$ norms for $t,z,v,d_h,\xi_h$, where $\|f\|_{\mathcal H_{\mathsf A}}^2=\|f\|^2+q_{\mathsf A}[f]$. None is replaced by an abstract model state.

## The exact physical bridge

The half-density identity is

$$
xD_{\rm half}=\mathscr D-h/2.
$$

Apply the product rule to the same $t=gu$ and use $F=\kappa B$. This gives the exact physical-coordinate relation

$$
\boxed{
\xi_h=\kappa d_h+r_h,\qquad
r_h=\sqrt h\left(x\partial_xg+\frac g2\right)u,
\qquad \|r_h\|_{\mathcal H_{\mathsf A}}\le C\sqrt h.
}
\tag{5}
$$

The final bound is the accepted cutoff correction in equation (22) of the raw-energy theorem. The coefficient in parentheses is another admissible balanced observation. Homogeneity of $G$ ensures that only a radial derivative of the cutoff is used; no angular Hessian enters (5).

The scalar weight $\kappa$ is bounded above and below on the actual supports. The balanced force bound gives $|\nabla\kappa|\le C$ there. Choose a bounded gauge-invariant extension agreeing with it near all actual supports, with first derivative bounded by $Cs$. On the physical native form domain, the charge product rule is

$$
S_\alpha(\kappa f)=\kappa S_\alpha f
-i\sqrt h\,c(E(\nabla\kappa)e_\alpha^{\rm ext})f.
\tag{6}
$$

Thus $\kappa$ and its bounded inverse on these supports are uniform native form multipliers. Their charge commutators are $O(\sqrt h)$ on the actual support and at worst $O(h^{1/4})$ for the enclosing extension. This justifies the multiplication in (5) for both native realizations. In particular,

$$
\mathfrak E_h=q_{\mathsf A}[\kappa d_h]+O(\sqrt h).
\tag{7}
$$

The statement concerns the same physical form after the unitary coordinate changes. No spectral invariance of a native Dirichlet charge is used.

## Equivalence of the two norm degenerations

One direction follows immediately from the accepted diffuse rigidity theorem:

$$
\|d_h\|\le C\rho_h^{1/9},\qquad
\|\xi_h\|\le C\rho_h^{1/9}+C\sqrt h.
\tag{8}
$$

For the converse, only the unconditional actual mean source is needed. Its form-dual relation $\mathsf Av+6z=O_{\mathcal H_{\mathsf A}'}(h^{1/4})$ gives

$$
\varepsilon_v=(I-\mathsf R)v+6\mathsf Rz
=O_{L^2}(h^{1/4}).
\tag{9}
$$

The accepted scalar form product rule also gives $\|[\mathsf R,\nu_d]\|\le Ch^{1/4}$ for the enclosing extension. Substitute $z=d_h-\nu_dv$ in the definition of $\ell$. Keeping the scalar resolvent commutator gives the exact identity

$$
\begin{aligned}
\ell={}&(I-\mathsf R)d_h+6\nu_d\mathsf R d_h
-\nu_d\varepsilon_v
 +[\mathsf R,\nu_d](I+6\nu_d)v.
\end{aligned}
\tag{10}
$$

All factors in (10) are bounded on the indicated actual inputs. Since $\kappa$ has a bounded inverse on their support, (5), (9), and (10) imply

$$
\boxed{
\|\ell\|\le C\|d_h\|+Ch^{1/4}
\le C\|\xi_h\|+Ch^{1/4}.
}
\tag{11}
$$

Consequently $\|\xi_h\|\to0$ if and only if $\|\ell\|\to0$ on this common fixed patch. The established negative-endpoint radial estimate is precisely $\|\xi_h\|=o(1)$, so the diffuse degeneration follows there. Conversely, diffuse degeneration supplies the radial norm relation and the native-small spin endpoint defects. This equivalence concerns these actual norm conditions; it does not assert that every auxiliary negative spectral cutoff used in constructing a radial profile follows from $\ell\to0$.

For the endpoint notation, the diffuse multipliers are $R_\alpha=xe_\alpha$ and $P_\alpha=T_\alpha$, with $e_\alpha=c(E_ne_\alpha^{\rm ext})$. Hence

$$
(P_\alpha+i\nu_dR_\alpha)t
=i\nu_o\left(e_\alpha-iT_\alpha/\nu_o\right)t.
\tag{12}
$$

The accepted native endpoint convergence therefore agrees with the sixteen negative-vacuum annihilator conditions on the positive patch. This comparison preserves the complete moving Clifford frame.

## The weighted raw energy

Let

$$
K_\alpha^{\rm raw}=[S_\alpha,B/\sqrt h],\qquad
k_\alpha=(K_\alpha^{\rm raw}+iaR_\alpha)t.
$$

On the equivalent degenerating branch, the accepted actual raw identity is

$$
k_\alpha=S_\alpha d_h+3\nu_de_\alpha^{\rm def}
+O_{L^2}(h^{1/4}),\qquad
e_\alpha^{\rm def}=(P_\alpha+i\nu_dR_\alpha)t,
\quad \|e_\alpha^{\rm def}\|_{\mathcal H_{\mathsf A}}
\le C\rho_h^{1/18}.
\tag{13}
$$

In particular $k_\alpha-S_\alpha d_h=O_{L^2}(\epsilon_h)$. Combining (5), (6), and (13) gives a strong vector coupling before taking any energy pairing:

$$
\boxed{
S_\alpha\xi_h=\kappa k_\alpha+O_{L^2}(\epsilon_h).
}
\tag{14}
$$

Every term in (14) is bounded in $L^2$. The physical charge identity on the common form domain now proves

$$
\boxed{
\mathfrak E_h
=\langle k_\alpha,\kappa^2 k_\alpha\rangle
+O(\epsilon_h),\qquad
\operatorname{Re}\langle k_\alpha,\kappa^2 k_\beta\rangle
=\delta_{\alpha\beta}\mathfrak E_h+O(\epsilon_h).
}
\tag{15}
$$

The second formula is the real polarized physical charge form applied to $\xi_h$. It retains imaginary antisymmetric pairings; no individual spin component is removed.

More generally, take any bounded real gauge-invariant scalar weight $b(y)$ with a uniform native multiplier bound and $[S_\alpha,b]=o(1)$ on these supports. After adding a fixed constant to make $b$ strictly positive, apply the polarized charge identity to $\sqrt b\,d_h$, use (13), and subtract the constant contribution. This proves

$$
\operatorname{Re}\langle k_\alpha,b k_\beta\rangle
=\delta_{\alpha\beta}\widehat\mu_h(b)+o(1),\qquad
\widehat\mu_h(b)=\langle k_1,b k_1\rangle.
\tag{16}
$$

The functional is defined for every bounded scalar weight by the displayed pairing; the polarized assertion is made for the admissible weights just specified and their uniform limits. The variance marginal used in the diffuse theorem is its pushforward:

$$
\mu_h(H)=\widehat\mu_h(H(\vartheta)),\qquad
\vartheta=3\nu_dU=\frac32x^2\nu_d^3.
\tag{17}
$$

But

$$
\kappa^2=\left(\frac{3x^2}{2\vartheta}\right)^{2/3}
\tag{18}
$$

still depends on $x$. Thus writing $\mathfrak E_h=\mu_h(\kappa^2)+o(1)$ without the spatial extension would identify different observables. Equations (15) and (17), together with the fixed positive upper and lower bounds for $\kappa^2$, prove (1). In particular $\mathfrak E_h\to0$ is equivalent to $\mu_h(1)\to0$ on this patch.

## The same Hamiltonian energy defect

There is also an energy interpretation directly in the radial constraint image. The [radial leakage calculation](core-negative-radial-leakage.md) gives

$$
\mathfrak E_h
=q_{\mathsf A}[Ft/\sqrt h]-9\|\nu_ot\|^2+o(1).
\tag{19}
$$

Since $Ft/\sqrt h=\kappa z$, this is the scalar-weighted version of the diffuse constraint-energy excess. To verify the equality of the bounded frequency term, the accepted diffuse identities give $z=-\nu_dv+o_{L^2}(1)$ and
$q_{\mathsf A}[v]=9\|T_\alpha t\|^2+o(1)=9\|\nu_ot\|^2+o(1)$, while $(\mathsf A-W)v=o_{\mathcal H_{\mathsf A}'}(1)$. Therefore

$$
\langle\kappa z,W\kappa z\rangle
=\langle v,Wv\rangle+o(1)
=9\|\nu_ot\|^2+o(1).
\tag{20}
$$

The same weak frequency relation and the scalar product rule imply $(\mathsf A-W)(\kappa\nu_dv)=o_{\mathcal H_{\mathsf A}'}(1)$; on the actual support $\kappa\nu_dv=v$. Hence the first Hamiltonian energy of this term is tight. Since $\kappa z=\kappa d_h-v$, $\kappa d_h\to0$ in norm and $q_{\mathsf A}[\kappa d_h]=\mathfrak E_h+o(1)$, Cauchy--Schwarz in the spectral form gives, for each $R\ge1$,

$$
\left|
\|\mathsf A^{1/2}\mathbf1_{(R,\infty)}(\mathsf A)\kappa z\|^2
-\mathfrak E_h\right|
\le C R^{-1/2}+R\|\kappa d_h\|^2+o_R(1).
\tag{21}
$$

One obtains (21) by bounding the low-energy part of $\kappa d_h$ by $R\|\kappa d_h\|^2$, and the high-energy part of $v$ by $C/R+o(1)$ using its weak source. Along any subsequence where $\mathfrak E_h\to e$, the iterated high-energy limit of $Ft/\sqrt h$ is exactly $e$. This locates the possible excess in the physical Hamiltonian spectrum; it does not infer energy tightness from the normal constraint law.

The raw-energy theorem also supplies $\|\mathsf Rk_\alpha\|\to0$. Thus

$$
\|k_\alpha\|_{\mathcal H_{\mathsf A}'}^2
=\langle k_\alpha,\mathsf Rk_\alpha\rangle=o(1).
\tag{22}
$$

The scalar multiplier bound for $\kappa$ passes (22) to $\kappa k_\alpha$ by duality. Equation (14) then implies

$$
\|S_\alpha\xi_h\|_{\mathcal H_{\mathsf A}'}\to0,
\qquad
\|\mathbf1_{[0,E]}(\mathsf A)S_\alpha\xi_h\|\to0
\quad(E<\infty\text{ fixed}).
\tag{23}
$$

For the last step use $\|\mathbf1_{[0,E]}(\mathsf A)f\|\le\sqrt{1+E}\|f\|_{\mathcal H_{\mathsf A}'}$. No commutation of a charge with a native Dirichlet spectral projection is required.

## Clifford decomposition of the positive angular response

All operators in this section are in the log-radial representation. Let $w_0$ be the accepted exact sixteen-mode vacuum representative of $w$, with $w_0-w=o_{\mathcal H_{\mathsf A}}(1)$. Define

$$
b_\alpha=Q_\alpha A_qw/h=\mathcal U S_\alpha\xi_h,
\qquad
X_{\alpha\beta}
=x^{-1}[\mathcal K_{\alpha\beta},q_Y]w_0/h.
\tag{24}
$$

The symmetric angular matrix $\mathcal K_{\alpha\beta}$ is the one in the native angular theorem. The accepted clamp-response identity holds for every real unit external spinor. Polarizing that identity gives the strong relation

$$
\boxed{
X_{\alpha\beta}
=-\frac i2(e_\alpha b_\beta+e_\beta b_\alpha)+o_{L^2}(1),
\qquad
b_\alpha=\mathcal U(\kappa k_\alpha)+o_{L^2}(1).
}
\tag{25}
$$

This expresses every one of the $136$ symmetric commutator responses through the same raw tuple. The remainder is uniform over the fixed sixteen external labels. The moving exact-vacuum projection has already been retained in the accepted source identity; (25) does not replace it by a constant projection.

The Clifford multipliers in (25) also preserve the required form-dual control. Equation (19) of the [resolvent-constraint theorem](core-diffuse-resolvent-constraint.md) is the exact physical identity $q_{\mathsf A}[R_\alpha f]=\|xS_\alpha f\|^2+6\langle f,C_\alpha f\rangle$, where $C_\alpha=iR_\alpha P_\alpha$ and $C_\alpha^2=2x^2U I$. On the fixed balanced annulus it proves a uniform $\mathcal H_{\mathsf A}$ multiplier bound for $R_\alpha$, hence for $e_\alpha=x^{-1}R_\alpha$ by the scalar product rule. Insert a real enclosing cutoff equal to one near all source supports. The resulting Clifford multiplier is self-adjoint and uniformly form bounded, so duality gives the same bound on $\mathcal H_{\mathsf A}'$. Combining (23) and (25) therefore proves

$$
\boxed{
\|X_{\alpha\beta}\|_{\mathcal H_{\mathsf A}'}\to0,\qquad
\|\mathbf1_{[0,E]}(\mathsf A)X_{\alpha\beta}\|\to0
\quad(E<\infty\text{ fixed}).
}
\tag{25a}
$$

Here $\mathsf A$ and its form space have been unitarily transformed with $\mathcal U$. Finite linear combinations give the same conclusion for the mean and each of the $135$ trace-free components. This passage uses the full native multiplier bound, rather than only its pointwise Clifford norm.

The finite Clifford algebra makes the previous positive $1+135$ formula particularly transparent. On sixteen-tuples, let

$$
Cb=\sum_\alpha e_\alpha b_\alpha,\qquad
(P_{\rm Cl}b)_\alpha=\frac1{16}e_\alpha Cb.
\tag{26}
$$

Since $\{e_\alpha,e_\beta\}=2\delta_{\alpha\beta}$, one has $CC^*=16I$, and $P_{\rm Cl}=C^*C/16$ is an orthogonal projection. If $\overline X=\frac1{16}\sum_\alpha X_{\alpha\alpha}$, equation (25) gives $\overline X=-iCb/16+o(1)$. A direct CAR expansion yields

$$
\sum_{\alpha,\beta}
\left\|
\frac{e_\alpha b_\beta+e_\beta b_\alpha}{2}
-\delta_{\alpha\beta}\frac{Cb}{16}
\right\|^2
=9\|(1-P_{\rm Cl})b\|^2.
\tag{27}
$$

Also $\sum_\alpha\|b_\alpha\|^2=16\mathfrak E_h$ exactly. Substituting (25)--(27) into the accepted angular fourth-moment identity gives

$$
\boxed{
\begin{aligned}
\|\overline X\|^2
&=\frac1{16}\|P_{\rm Cl}b\|^2+o(1),\\
\frac1{144}\sum_{\alpha,\beta}
\|X_{\alpha\beta}-\delta_{\alpha\beta}\overline X\|^2
&=\frac1{16}\|(1-P_{\rm Cl})b\|^2+o(1),\\
\mathfrak E_h
&=\frac1{16}\|P_{\rm Cl}b\|^2
+\frac1{16}\|(1-P_{\rm Cl})b\|^2+o(1).
\end{aligned}
}
\tag{28}
$$

The second line is the earlier $135$-component response, equivalently the $\gamma^i$ and $\gamma^{ijkl}$ sum with coefficient $1/2304$. Complete Gauss covariance commutes with every $e_\alpha$, $Q_\alpha$, and $P_{\rm Cl}$, so it preserves both summands in (28). This calculation does not force either summand to vanish and does not produce an additional lower bound for their sum.

## A remaining row obstruction after the Clifford trace

The mean projection in (28) alone does not remove the dimension growth in the full pointwise derivative contraction. This can be seen by a finite coefficient calculation. Write $\mathcal A_y$ for the one-particle skew matrix and set

$$
M_j=\frac{s}{16}\sum_\alpha
c(E_ne_\alpha^{\rm ext})c(\mathcal A_yE_je_\alpha^{\rm ext}),
\qquad H_j=E_n^{\mathsf T}\mathcal A_yE_j.
\tag{29}
$$

The matrices $M_j$ give the Clifford mean of the derivative row in the actual raw contraction. Bounded scalar factors such as $\kappa$ do not change the dimensional issue. Take the normalized trace $\tau$ on the complete fermion module. The fourth-order Clifford Wick identity gives

$$
\tau(M_jM_j^*)
=\frac{s^2}{256}\left\{
(\operatorname{Tr}H_j)^2-\operatorname{Tr}(H_j^2)
+\|\mathcal A_yE_j\|_{\rm HS}^2
\right\}.
\tag{30}
$$

The three-gamma trace gives $\operatorname{Tr}H_j=0$. The accepted full configuration contraction and the radial Jacobi identity give

$$
\sum_j\|\mathcal A_yE_j\|_{\rm HS}^2=288Nx^2,
\qquad
\mathcal A_yE_n=-\frac{2B_y}{sx},
\qquad B_y^{\mathsf T}B_y=\nu_o^2I.
\tag{31}
$$

Every color component $B_a$ of $B_y$ is a real antisymmetric gamma two-form. Thus $\sum_{i=1}^9\gamma_iB_a\gamma_i=5B_a$, and

$$
\begin{aligned}
\sum_j\operatorname{Tr}(H_j^2)
&=\frac4{s^2x^2}\sum_{a,i}
\operatorname{Tr}(B_a\gamma_iB_a\gamma_i)\\
&=-\frac{320\nu_o^2}{s^2x^2}.
\end{aligned}
\tag{32}
$$

Equations (30)--(32) therefore yield the exact trace norm

$$
\boxed{
\sum_j\tau(M_jM_j^*)
=\frac98d x^2+\frac54\nu_d^2.
}
\tag{33}
$$

Since the largest eigenvalue is at least the normalized trace, the pointwise row $(M_j)_j$ on the full fermion module has operator norm at least the square root of (33). A finite Clifford trace has not turned this row into a uniformly bounded contraction. This is only a statement about the complete pointwise row: it is not a lower bound on the physical covariant Gauss sector or on the actual derivative family. The cubic Gauss term, the force term, and possible cancellations between them and the derivative contraction remain part of the actual response.

## Remaining issue

The new bridge removes a distinction between the two unresolved defects. On either equivalent norm-degenerating branch in the common fixed positive patch, $\mathfrak E_h$ and the raw mass $\mu_h(1)$ vanish together, and every positive angular response in (28) comes from that same actual raw tuple. The pointwise calculation (33) explains why applying only the Clifford mean does not give a uniform bounded-row transfer. The same-batch [physical gradient-transfer theorem](core-diffuse-physical-gradient-transfer.md) nevertheless controls the complete actual raw response and proves norm tightness in the spectral variable $\sqrt h\,\mathsf A$. Tightness in the fixed variable $\mathsf A$ remains open; the present coupling transfers the identification of the defect without closing that stronger scale.

The accepted radial formula remains

$$
\frac{q_L[\mathcal U^{-1}Pw]}h
=\frac1h\|G_pQ_\alpha A_qw\|^2+o(1)
\le C\mathfrak E_h+o(1).
\tag{34}
$$

No equality between this radial-resolvent-weighted leakage and $\mathfrak E_h$ is asserted. A uniform estimate forcing the common raw defect to vanish, or forcing it to retain mass in a fixed physical Hamiltonian band, is still missing. Neither existence nor impossibility of that defect, an original observation lower bound, nor a finite-mass point-spectrum conclusion is proved here.

## Provenance

The new derivation is the exact bridge (5), the equivalence (8)--(11), the weighted strong and energy coupling (14)--(18), the common Hamiltonian defect description (19)--(23), the Clifford projection formula (25)--(28), and the full pointwise mean-row trace (29)--(33). Two existing helpers developed the coefficient correspondence and the finite Clifford calculations, respectively. No external source, search snippet, download, numerical research calculation, other research unit, linked partner derivation, or excluded batch material was used. Only this new note is written; unchanged accepted inputs are used without independent re-audit.

## Sixty-fourth-batch continuation

The sixty-fourth-batch continuation restricts the raw defect to four active occupation sectors, proves scaled spectral decoupling and a common radial profile, and retains the unresolved angular amplitude. See the [new derivation](core-negative-scaled-defect.md).
