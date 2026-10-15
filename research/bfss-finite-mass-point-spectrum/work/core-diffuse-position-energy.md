# Actual position energy chain and second constraint image

## Result

The strong form constraint can now be proved before resolvent regularization for the actual position, potential-charge and constraint images. In particular the original constraint image $z=Bw/\sqrt h$ satisfies

$$
\boxed{
\|Bz\|_{\mathcal H_{\mathsf A}}\le C\sqrt h,
\qquad
\|B^2w\|\le Ch,
\qquad q_L[B^2w]\le Ch^3.
}
\tag{1}
$$

If the original diffuse observation stays nonzero, then $B^2w/h$ is also nonzero and has bounded actual form energy at scale $h$. This improves the previous unregularized second-constraint estimate; it does not assume a form bound for the original charge row.

The position image and potential-charge image also obey a two-step weak equation for the same actual Hamiltonian. It gives energy tightness of the unregularized position image and improves the low-energy suppression of the original charge row from order $\sqrt\ell$ to order $\ell^2$ at scaled energy $\ell$.

A separate full-row calculation identifies a gauge- and rotation-invariant positive spin observation on the original diffuse packet. Its complete fiber spectrum has no stricter endpoint gap, and it acts on at most thirty-two real fermion directions. These limitations prevent turning the spin observation into an increasing-rank count estimate.

These fifty-sixth-batch direct derivations are pending independent review. Nonvanishing of the original diffuse observation remains a hypothesis. The full transverse coercivity, actual output-band upper count and original point-spectrum problem remain unresolved.

## Actual input and notation

Keep the original observation and Hamiltonian from the [transverse-control theorem](core-diffuse-transverse-control.md) and [strong resolvent-constraint theorem](core-diffuse-resolvent-constraint.md):

$$
\begin{gathered}
h=(N^2-1)^{-1},\qquad s=\sqrt{(N^2-1)/N},\qquad
\mathsf A=L/h,\qquad S_\alpha=Q_\alpha/\sqrt h,\\
L=-h^2\Delta+2\Phi+2U,\qquad B=\Phi+2U,\qquad Y=B/\sqrt h,\\
w=gu,\qquad g=G\chi,\qquad
u\in\operatorname{Ran}\mathbf1_{[0,\varepsilon]}(L),\quad
\|u\|=1,\quad \varepsilon\le C_0h^{5/3},\\
v_h=\frac{xG\chi Du}{\sqrt h},\qquad
z=\frac{Bw}{\sqrt h},\qquad r_\alpha=S_\alpha z,
\qquad D=h\partial_x.
\end{gathered}
\tag{2}
$$

Here $L$ is the actual global operator or its full native Dirichlet realization. The real scalar $g$ has compact interior annular support, satisfies $s\mu(y)\le M$ there and has $|\nabla g|\le Cs$. All constants below depend only on fixed observations. The form norm is
$\|f\|_{\mathcal H_{\mathsf A}}^2=\|f\|^2+q_L[f]/h$.
Every spin type and both fermion parities are retained.

Let $R_\alpha=c(E(y)e_\alpha)$ and $P_\alpha=c(sb(y)e_\alpha)$ be the position and potential parts used in the preceding theorem. Define two unregularized actual images

$$
f_\alpha=R_\alpha w,\qquad p_\alpha=P_\alpha w.
\tag{3}
$$

The new symbol $p_\alpha$ denotes a state; $P_\alpha$ denotes its Clifford multiplier. The accepted input includes

$$
\begin{gathered}
\|S_\alpha w\|\le Ch^{1/4},\qquad
\|B S_\alpha w\|\le Ch^{3/4},\qquad
\|Bw\|\le C\sqrt h,\\
\|v_h\|_{\mathcal H_{\mathsf A}}+\|z\|_{\mathcal H_{\mathsf A}}
+\sum_\alpha\|r_\alpha\|\le C,
\qquad \|Br_\alpha\|\le C\sqrt h.
\end{gathered}
\tag{4}
$$

Under $\|w\|\ge b_0>0$, the norms of $v_h,z$ and the potential expectation
$\upsilon=\langle w,Uw\rangle$ have positive lower bounds. In particular $\|p_\alpha\|^2=2\upsilon$. No form estimate for $r_\alpha$ is used.

The local estimates from the preceding theorem are

$$
\|[S_\alpha,B]f\|\le C\sqrt h\,\|f\|_{\mathcal H_{\mathsf A}},
\qquad
\|[\mathsf A,B]\|_{\mathcal H_{\mathsf A}\to
\mathcal H_{\mathsf A}'}\le C\sqrt h.
\tag{5}
$$

These are local bounds on the fixed balanced support. Multiplication by $B$ is uniformly bounded on that local form space. If $d$ is only an $L^2$ vector there, $[S_\alpha,B]d$ is interpreted in the form dual by the adjoint of the first estimate in (5), giving norm at most $C\sqrt h\|d\|$.

## Actual charge chain

Put $J=-i\mathcal D/\sqrt h$, where $\mathcal D=h(y\cdot\nabla+9(N^2-1)/2)$. In radial half-density coordinates,
$Jw=-iv_h+O_{L^2}(\sqrt h)$.
The exact anticommutators $\{S_\alpha,R_\alpha\}=2J$ and $\{S_\alpha,P_\alpha\}=2Y$, together with the accepted actual mean-charge edge, give

$$
\boxed{
\begin{aligned}
S_\alpha f_\alpha&=-2iv_h+e_\alpha,
&\|e_\alpha\|&\le Ch^{1/4},\\
S_\alpha v_h&=-3p_\alpha+k_\alpha,
&\|k_\alpha\|&\le Ch^{1/4},\\
S_\alpha p_\alpha&=2z+d_\alpha,
&d_\alpha&=-P_\alpha S_\alpha w,\\
S_\alpha z&=r_\alpha,
&\|d_\alpha\|&\le Ch^{1/4}.
\end{aligned}
}
\tag{6}
$$

The second line is the balanced actual mean edge from the transverse-control theorem, with the same potential multiplier $P_\alpha=x^2t_\alpha$ as in the accepted [radial source calculation](core-polar-variance.md#form-small-charge-remainder). It is not obtained by differentiating a norm-small remainder. The first and third lines use bounded position and potential multipliers on the observation.

All four input states in (6) are actual compact physical form vectors. In particular,

$$
\begin{aligned}
q_{\mathsf A}[f_\alpha]&=4\|v_h\|^2+O(h^{1/4}),\\
q_{\mathsf A}[p_\alpha]&=4\|z\|^2+O(h^{1/4}).
\end{aligned}
\tag{7}
$$

Applying the same charge once more in the form-dual sense yields the two weak Hamiltonian sources

$$
\boxed{
\begin{aligned}
\|\mathsf A f_\alpha-6ip_\alpha\|_{\mathcal H_{\mathsf A}'}
&\le Ch^{1/4},\\
\mathsf A p_\alpha&=2r_\alpha+S_\alpha d_\alpha,
&\|S_\alpha d_\alpha\|_{\mathcal H_{\mathsf A}'}&\le Ch^{1/4}.
\end{aligned}
}
\tag{8}
$$

For the first line, $\mathsf A f_\alpha=-2iS_\alpha v_h+S_\alpha e_\alpha$ and then (6) applies. A compact $L^2$ remainder $e$ defines $S_\alpha e$ in the form dual by pairing with $S_\alpha$ of the test vector, with norm at most $\|e\|$. This is precisely the needed interpretation of every differentiated remainder in (8). Neither remainder receives a boundary condition or an unproved form bound.

## Strong constraint before regularization

The potential error in (6) has a smaller constrained norm than its ordinary norm. The exact commutator
$[B,P_\alpha]=-ih\,c(E(\nabla U)e_\alpha)$ and (4) give

$$
\boxed{
\|Bd_\alpha\|
\le C\|B S_\alpha w\|+Ch\|S_\alpha w\|
\le Ch^{3/4}.
}
\tag{9}
$$

The force multiplier is bounded pointwise on the fixed balanced support: the accepted geometric bound is
$|\nabla U|^2\le4(s\mu)^2U$, and $U$ is bounded there. This estimate needs no derivative of $S_\alpha w$.

Initially $\|Bp_\alpha\|\le C\sqrt h$ follows from
$Bp_\alpha=P_\alpha Bw+[B,P_\alpha]w$.
Multiply the second source in (8) by $B$ in the form-dual sense. Since
$B S_\alpha d_\alpha=S_\alpha(Bd_\alpha)-[S_\alpha,B]d_\alpha$, one obtains

$$
\begin{aligned}
(1+\mathsf A)Bp_\alpha
={}&Bp_\alpha+2Br_\alpha
+S_\alpha(Bd_\alpha)-[S_\alpha,B]d_\alpha
+[\mathsf A,B]p_\alpha.
\end{aligned}
\tag{10}
$$

Every term on the right has form-dual norm $O(\sqrt h)$. The error involving $Bd_\alpha$ is $O(h^{3/4})$ by (9), and the other error is at most $C\sqrt h\|d_\alpha\|=O(h^{3/4})$ by (5). The actual Riesz map $1+\mathsf A$ therefore proves

$$
\boxed{\ \|Bp_\alpha\|_{\mathcal H_{\mathsf A}}\le C\sqrt h.\ }
\tag{11}
$$

This step is legitimate even though $d_\alpha$ is only known to be in $L^2$. It also uses the proved $Br_\alpha$ norm bound, rather than a form bound for $r_\alpha$.

Return to $S_\alpha p_\alpha=2z+d_\alpha$. Equations (5), (9) and (11) give

$$
\begin{aligned}
2\|Bz\|
&\le\|S_\alpha(Bp_\alpha)\|
+\|[S_\alpha,B]p_\alpha\|+\|Bd_\alpha\|
\le C\sqrt h,\\
\|S_\alpha(Bz)\|
&\le\|Br_\alpha\|+\|[S_\alpha,B]z\|
\le C\sqrt h.
\end{aligned}
\tag{12}
$$

Thus $\|Bz\|_{\mathcal H_{\mathsf A}}\le C\sqrt h$. The position image satisfies the same stronger conclusion directly:

$$
Bf_\alpha=\sqrt h\,R_\alpha z+2ihp_\alpha,
\qquad
\|Bf_\alpha\|_{\mathcal H_{\mathsf A}}\le C\sqrt h.
\tag{13}
$$

Here $R_\alpha$ preserves the balanced actual form space by the preceding position Ward identity, while $p_\alpha$ has bounded form energy by (7). Collecting the results,

$$
\boxed{
\|Bf_\alpha\|_{\mathcal H_{\mathsf A}}
+\|Bp_\alpha\|_{\mathcal H_{\mathsf A}}
+\|Bz\|_{\mathcal H_{\mathsf A}}
\le C\sqrt h.
}
\tag{14}
$$

These are unregularized actual images. Under nonvanishing observation each has norm bounded below. The natural uncertainty theorem from the preceding batch also gives positive lower bounds for $\|Yf_\alpha\|$, $\|Yp_\alpha\|$ and $\|Yz\|$; their actual form norms are bounded by (14).

## Second constraint image and return

Set

$$
b_2=\frac{B^2w}{h}=\frac{Bz}{\sqrt h}.
\tag{15}
$$

Equation (12) gives $\|b_2\|_{\mathcal H_{\mathsf A}}\le C$, which is exactly the upper part of (1). Its norm lower bound has a direct positive-moment proof:

$$
\boxed{
\langle w,b_2\rangle=\frac{\|Bw\|^2}{h}=\|z\|^2,
\qquad
\|b_2\|\ge\frac{\|z\|^2}{\|w\|}.
}
\tag{16}
$$

Thus for $\|w\|\ge b_0>0$ the second constraint image is nonzero, has norm of order one and satisfies $q_L[b_2]\le Ch$. Equivalently $\|B^2w\|$ has matching order $h$ and $q_L[B^2w]\le Ch^3$.

This second image is not an independent new state at positive scaled energy. In fact the same real observation gives a concrete return to the original packet. Since $w=gu$,

$$
\boxed{
\langle u,g b_2\rangle=\|z\|^2,
\qquad
\|\mathbf1_{[0,\varepsilon]}(L)g b_2\|
\ge\|z\|^2.
}
\tag{17}
$$

The scalar product rule makes $g b_2$ an actual form vector with energy $O(h)$. Equation (17) is a positive quadratic return involving the same input. It neither creates an exact spectral atom nor counts another independent original mass state. It also shows why one must not assign every descendant entirely to a positive interval of order $h$.

## Two-step spectral transfer

Let $E_I=\mathbf1_I(\mathsf A)$. For every Borel set $I\subset[0,R]$, (8) gives the bounded-band vector statements

$$
\begin{aligned}
\left\|E_I\left(p_\alpha-\frac{\mathsf A f_\alpha}{6i}\right)\right\|
&\le C\sqrt{1+R}\,h^{1/4},\\
\left\|E_I\left(r_\alpha-\frac{\mathsf A p_\alpha}{2}\right)\right\|
&\le C\sqrt{1+R}\,h^{1/4},\\
\left\|E_I\left(r_\alpha-\frac{\mathsf A^2 f_\alpha}{12i}\right)\right\|
&\le C(1+R)^{3/2}h^{1/4}.
\end{aligned}
\tag{18}
$$

All powers of $\mathsf A$ in (18) are restricted to the bounded spectral set before being interpreted. No global $D(\mathsf A^2)$ property of $f_\alpha$ is asserted. In particular, for $0<\ell\le1$,

$$
\boxed{
\|E_{[0,\ell]}p_\alpha\|\le C\ell+Ch^{1/4},
\qquad
\|E_{[0,\ell]}r_\alpha\|\le C\ell^2+Ch^{1/4}.
}
\tag{19}
$$

The second estimate is an improved bound on the original unregularized charge row. It does not use a charge commuting with a native spectral projection.

The two sources also control the high-energy tails. For $R\ge1$, the second source in (8) first gives

$$
\|\mathsf A^{1/2}E_{(R,\infty)}p_\alpha\|
\le C R^{-1/2}+Ch^{1/4}.
\tag{20}
$$

Apply the first source and use
$\|\mathsf A^{-1/2}E_{(R,\infty)}p_\alpha\|
\le R^{-1}\|\mathsf A^{1/2}E_{(R,\infty)}p_\alpha\|$.
This proves the stronger position-energy tail:

$$
\boxed{
\begin{aligned}
\|\mathsf A^{1/2}E_{(R,\infty)}p_\alpha\|^2
&\le C R^{-1}+Ch^{1/2},\\
\|E_{(R,\infty)}p_\alpha\|^2
&\le C R^{-2}+Ch^{1/2}/R,\\
\|\mathsf A^{1/2}E_{(R,\infty)}f_\alpha\|^2
&\le C R^{-3}+Ch^{1/2},\\
\|E_{(R,\infty)}f_\alpha\|^2
&\le C R^{-4}+Ch^{1/2}/R.
\end{aligned}
}
\tag{21}
$$

The potential-charge norm is therefore captured with arbitrarily small relative loss in a fixed actual interval $[\ell h,Rh]$, under the original nonvanishing observation hypothesis. The position image has a nonzero portion there: its total leading energy is $4\|v_h\|^2$, its energy below $\ell$ is at most $C\ell$, and its energy above $R$ is controlled by (21). This is energy tightness of the position image and a retained positive-band norm, not a claim that all of its norm leaves zero scaled energy.

For the previously constructed regularized charge $t_\alpha=\eta(1+\mathsf A)^{-1}r_\alpha$, buffered localization and (19) also give

$$
\|E_{[0,\ell]}t_\alpha\|^2\le C\ell^4+Ch^{1/2}.
\tag{22}
$$

The high-energy form bound for that regularized row remains available. No high-energy form bound for the unregularized $r_\alpha$ follows from (18)--(22).

## Rotation-invariant spin observation

Define the signed spin multipliers

$$
C_\alpha=iR_\alpha P_\alpha,
\qquad \overline C=\frac1{16}\sum_{\alpha=1}^{16}C_\alpha.
\tag{23}
$$

The preceding exact position Ward and (7) give, for each charge label,

$$
6\langle w,C_\alpha w\rangle
=q_{\mathsf A}[f_\alpha]-\|xS_\alpha w\|^2
=4\|v_h\|^2+O(h^{1/4}).
\tag{24}
$$

Consequently $\langle w,\overline Cw\rangle\ge c>0$ when the observation is nonvanishing. The multiplier $\overline C$ is a gauge and $\operatorname{Spin}(9)$ scalar and is parity even. Since its norm on the balanced support is bounded by a fixed $K_*$, there are fixed $\sigma,m_0>0$ such that

$$
\boxed{
\|\mathbf1_{[\sigma,\infty)}(\overline C)w\|^2\ge m_0.
}
\tag{25}
$$

This is an actual positive spin observation, conditional on the original spatial-frequency observation. The sharp projector in (25) is only used as an $L^2$ observation.

There is also a concrete physical form image with positive spin expectation. For a fixed sufficiently large integer $k$, take

$$
g_k(c)=\left(\frac{c+K_*}{2K_*}\right)^k,
\qquad w_k=g_k(\overline C)w.
\tag{26}
$$

If $\|w\|\le C_w$, choosing
$(1+\sigma/K_*)^{2k}\ge2K_*C_w^2/(\sigma m_0)$ gives

$$
\boxed{
\|w_k\|\ge c_k>0,\qquad
\langle w_k,\overline Cw_k\rangle\ge c_k'>0,
\qquad q_L[w_k]\le C_kh,
\qquad \|Bw_k\|\le C_k\sqrt h.
}
\tag{27}
$$

Indeed the positive sector in (25) contributes at least
$\sigma m_0((K_*+\sigma)/(2K_*))^{2k}$ to the spin expectation, while the entire negative sector contributes no less than $-K_*C_w^2 4^{-k}$.
Each factor $C_\alpha=iR_\alpha P_\alpha$ preserves bounded actual form energy together with bounded $Y$-norm by the preceding position and potential-charge estimates. A fixed polynomial therefore does too. The commutator bound below also directly preserves the multiplication constraint. No form regularity of the sharp spin projector is needed, and (27) does not assert a form bound for $Yw_k$.

## Complete normal spin fiber

The full spin average has an explicit quadratic structure. Write $A(y)$ for the one-particle skew Yukawa matrix, $\mathcal J(M)=-\tfrac i4c^TMc$ for its Clifford lift, and $K_y=E(y)E(y)^T$. Since $A(y)E(y)=-2b(y)$,

$$
\boxed{
\sum_\alpha C_\alpha=-s\,\mathcal J(\{A(y),K_y\}).
}
\tag{28}
$$

At $v>0$, introduce the real orthonormal frames
$e=E/x$ and $p_0=b/\sqrt{2v}$. Their overlap is the skew contraction

$$
T=e^Tp_0
=-\frac3{x\sqrt{2v}}
\sum_{i<j<k}\langle y_i,[y_j,y_k]\rangle\gamma_{ijk}.
\tag{29}
$$

Let $t_1,\ldots,t_8\in[0,1]$ be its skew singular values and put $q_0=x\sqrt{2U}$. The many-fermion signed mode weights of the spin sum are

$$
q_0(1+t_j),\qquad q_0(1-t_j)\quad(1\le j\le8).
\tag{30}
$$

For example define $a_\alpha=(c(e_\alpha)+ic(p_{0,\alpha}))/2$. Then
$\{a_\alpha,a_\beta\}=0$,
$\{a_\alpha,a_\beta^\dagger\}=\delta_{\alpha\beta}-iT_{\alpha\beta}$ and
$\sum C_\alpha/q_0=2\sum a_\alpha^\dagger a_\alpha-16$.
Diagonalizing this positive CAR matrix proves (30), including zero modes. Thus, on the complete pointwise fermion module,

$$
\boxed{
\min\operatorname{spec}\Bigl(\sum C_\alpha\Bigr)=-16q_0,
\qquad
\max\operatorname{spec}\Bigl(\sum C_\alpha\Bigr)=16q_0.
}
\tag{31}
$$

The endpoint values are attainable in that fiber. The full row therefore supplies no stricter averaged-spin endpoint gap. This is not a claim that an actual packet attains either endpoint.

The spin observation coexists with the natural multiplication constraint. Directly from (28), or from the individual mixed commutators,

$$
\begin{aligned}
[B,\sum C_\alpha]
&=ihs^2\mathcal J([A(y)^2,K_y])\\
&=h\left(\sum_\alpha R_\alpha c(E(\nabla U)e_\alpha)-64U\right),
\qquad \|[B,\overline C]\|\le Ch
\end{aligned}
\tag{32}
$$

on the balanced support. Thus a fixed spin polynomial preserves an $O(\sqrt h)$ constraint norm. This compatibility alone is not a construction of a simultaneous physical spectral state.

The possible degeneracy of the normal frames is real. For $N=2m$, take the actual configuration

$$
y_i=\frac{x}{\sqrt{3N}}\sigma_i\otimes I_m\quad(i=1,2,3),
\qquad y_i=0\quad(i>3).
\tag{33}
$$

Using the real bracket $-i[\ ,\ ]$ gives

$$
v=\frac{2x^4}{3N},\qquad
U=\frac{2(N^2-1)x^4}{3N^2},\qquad
s\|A(y)\|\le2\sqrt3x,\qquad T=-\gamma_{123}.
\tag{34}
$$

Hence all $t_j=1$ even in a bounded balanced region with potential of order one. The sharp geometric bound
$\sum_{i<j<k}\langle y_i,[y_j,y_k]\rangle^2\le(2/9)x^2v$
also follows from $\|T\|_{\mathrm{HS}}^2\le16$, and (33) attains equality. This algebraic configuration is not a proposed quantum packet.

Finally the spin sum acts only on $\operatorname{span}(E,b)$, which has real dimension at most thirty-two. Its complete-module spectral sectors therefore retain an untouched fermion factor of dimension at least $2^{8(N^2-1)-16}$. This is a pointwise full-module statement, not a dimension claim after Gauss reduction or actual Hamiltonian projection. It explains why the positive normal-spin observation alone cannot give a count suppression growing with rank.

## Remaining question and source

The new unregularized strong constraint and second constraint image are genuine improvements over the regularized branch. The actual position-potential chain also locates a positive part of the position image's energy at scale $h$, captures the potential-charge norm there, and gives a stronger low-energy bound for the original charge row.

These images are related by the same actual Hamiltonian and by a positive return to the input packet. They are not independent copies of the input space. The original charge row still lacks a high-energy form bound. The full transverse gradient still has no coercive comparison sufficient for exclusion, and neither an upper count nor nonvanishing of the original diffuse observation has been proved.

Every weak equation uses the native physical form and its actual spectral resolution. Compact physical inputs justify same-charge squaring in the interior; norm-only remainders are differentiated only in the form dual. The frequency observation uses first weak derivatives. No charge is assumed to preserve a native Dirichlet spectral interval, and no artificial boundary condition is assigned to an outgoing charge.

This note follows a complete rereading of this research unit's exact entry. It uses accepted material in this unit and new direct derivations. One existing helper developed the full normal-spin fiber and positive spin observation and has finished. There were no external sources, network searches, numerical research calculations, other research units, linked partner derivations, excluded batch material or forum activity. Unchanged accepted proofs were not independently re-audited.

## Fifty-seventh-batch continuation

The [response and phase theorem](core-diffuse-constraint-return.md) uses the strong second image to close a positive original-space double-commutator response and two actual positive return families. A complete third charge commutator controls $e^{itB/\sqrt h}$ and its quartic energy response. Raw-charge form norm, Gaussian identification and independent upper count remain open.
