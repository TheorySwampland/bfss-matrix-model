# Wide normal occupation and harmonic target

The actual quadratic spectral field gives a wider physical occupation estimate than the previous narrow-tube argument. A threshold average controls the adverse part of its exact Cartesian divergence even when the background slice operator is singular. At the critical scale $a\asymp N^{-1/3}$, high-rank tubes with normal radius $R=o(a)$ have vanishing original Gram. This extends the radius $O(a^2)$ in the accepted narrow-tube exclusion. It gives a polynomial occupation bound on the wider region; the previous exponential estimate remains useful on its smaller region.

The proof uses the original physical form, its local kinetic bound, and an actual scalar threshold observable. It requires neither a frozen Gaussian covariance nor a small normal perturbation of the background quadratic gap. It does not yet capture the region whose normal radius is comparable to $a$ or larger, or the threshold and rank fallback.

A separate exact harmonic quotient formula retains the native deficiency metric and identifies the normalized returned charge that must be compared with the complete ordinary child charge. It yields a conditional ordinary contraction without assuming a small graph slope; the new physical estimates required for that comparison remain open.

This is a batch-69 derivation, pending independent review. The [preceding actual spectral and harmonic construction](core-quadratic-cluster-capture.md) is accepted at its stated scope. The new argument below does not extend its coarea perturbation assumption; it works directly with a globally defined Cartesian vector field.

## Original physical setting

Use the full physical Hilbert space, all its fermion components and the original Gauss constraint. Let $H\ge0$ have kinetic part $-h^2\Delta/2$, native closed form $q$, and

$$
h=(N^2-1)^{-1},\qquad
\mathfrak m=hN^{-4/3},\qquad
\Pi_E=\mathbf1_{[0,E\mathfrak m]}(H).
\tag{1}
$$

On a fixed compact annulus bounded away from zero put

$$
x=|y|_{\rm HS},\qquad
Q(y)=x^{-2}\sum_{i=1}^9y_i^2,\qquad
\operatorname{Tr}Q=1.
\tag{2}
$$

Fix $I=[t_0,t_1]\subset(0,1)$, $\Delta=t_1-t_0$, normalized Lebesgue measure $d\mu=dt/\Delta$, and a fixed profile $0\le\xi(t)\le1$ supported in $I$. Fix integers $1\le k_0\le k_1<N$ and $0<\delta<1$. On each actual spectral gap define

$$
P_t=\mathbf1_{(t,\infty)}(Q),\quad
k_t=\operatorname{rank}P_t,\quad
d_t=\operatorname{dist}(t,\operatorname{spec}Q),\quad
z_{t,i}=P_ty_i(1-P_t)+(1-P_t)y_iP_t,\quad
r_t=|z_t|_{\rm HS}.
\tag{3}
$$

These are actual variables of the physical tuple. In particular there is no commuting replacement in (3).

Choose a fixed invariant annular cutoff $0\le\vartheta(x)\le1$, with compact support inside the above annulus. Let $\eta$ be smooth, zero below one and one above two. Let $\chi$ be smooth, equal to one on $[0,1/2]$, zero on $[1,\infty)$, and between zero and one. For $0<R\le1$ define

$$
w_t(y)=\vartheta(x)^2\xi(t)^2\,
\mathbf1_{\{k_0\le k_t\le k_1\}}
\eta(d_t/\delta)^2\chi(r_t/R)^2,\qquad
A_R(y)=\int_I w_t(y)\,d\mu(t).
\tag{4}
$$

Set the integrand to zero off $d_t>\delta$, including at $y=0$. Thus $0\le A_R\le1$. A rank change takes place inside the open zero plateau $d_t<\delta$; it contributes no derivative measure to the buffered field below.

## Exact Cartesian radial divergence

For fixed $t$, let $X_t(y)=z_t(y)$ on a gap stratum. In a color frame where $Q$ is block diagonal, write

$$
y_i=\begin{pmatrix}A_i&Z_i\\ Z_i^*&B_i\end{pmatrix},\quad
S_A=\sum_iA_i^2,\quad S_B=\sum_iB_i^2,\quad
Z_A=\sum_i Z_iZ_i^*,\quad Z_B=\sum_i Z_i^*Z_i.
\tag{5}
$$

Then the high and low blocks of $x^2Q$ are $S_A+Z_A$ and $S_B+Z_B$. Its off-block part is zero, so $\sum_i(A_iZ_i+Z_iB_i)=0$. Define real operators on rectangular complex matrices by

$$
\mathcal A_t U=(S_A+Z_A)U-U(S_B+Z_B),\quad
\mathcal A_0U=S_AU-US_B,\quad
\mathcal R_ZU=Z_AU-UZ_B.
\tag{6}
$$

The actual gap makes $\mathcal A_t=\mathcal A_0+\mathcal R_Z$ invertible. No invertibility of $\mathcal A_0$ is assumed. Direct differentiation gives

$$
\boxed{\qquad
\operatorname{div}X_t
=16k_t(N-k_t)+2\operatorname{Tr}_{\mathbb R}
(\mathcal A_t^{-1}\mathcal R_Z).
\qquad}
\tag{7}
$$

Here the divergence is in the original Cartesian space of nine traceless Hermitian matrices. The following computation also checks the contribution of the moving spectral projection. At a fixed $P_t$, the map $y\mapsto z_t$ has trace $18k_t(N-k_t)$. A variation of $P_t$ has off-block entry $U$, and changes $z_i$ by

$$
\begin{pmatrix}
-UZ_i^*-Z_iU^*&UB_i-A_iU\\
B_iU^*-U^*A_i&U^*Z_i+Z_i^*U
\end{pmatrix}.
\tag{8}
$$

Applying the off-block differential of $\sum_i y_i^2$ to (8) gives $-\mathcal A_0U+\mathcal R_ZU$. The scalar normalization in (2) contributes no off-block term because $Q$ is already block diagonal. Cyclicity of the finite-dimensional derivative trace therefore gives the correction

$$
\operatorname{Tr}_{\mathbb R}
[\mathcal A_t^{-1}(-\mathcal A_0+\mathcal R_Z)]
=-2k_t(N-k_t)+2\operatorname{Tr}_{\mathbb R}
(\mathcal A_t^{-1}\mathcal R_Z),
\tag{9}
$$

which proves (7). The matrix in (8) is traceless, so restriction to the original traceless space does not alter this trace calculation. Internal eigenvalue multiplicities cause no difficulty because only the two-group Sylvester inverse occurs.

Let $\lambda_p$ be the high eigenvalues of $Q$ and $\mu_q$ its low eigenvalues. Positivity gives $0\le Z_B\le x^2Q_{\rm low}$. In a corresponding eigenbasis, (7) implies

$$
\begin{aligned}
2\operatorname{Tr}_{\mathbb R}(\mathcal A_t^{-1}\mathcal R_Z)
&=4\sum_{p\ {\mathrm{high}},\ q\ {\mathrm{low}}}
\frac{(Z_A)_{pp}-(Z_B)_{qq}}{x^2(\lambda_p-\mu_q)},\\
\operatorname{div}X_t
&\ge16k_t(N-k_t)-4B_t,\qquad
B_t:=\sum_{p\ {\mathrm{high}},\ q\ {\mathrm{low}}}
\frac{\mu_q}{\lambda_p-\mu_q}.
\end{aligned}
\tag{10}
$$

The negative term can be large at an individual threshold. Its threshold average has a better bound.

## Threshold integral of the negative term

For a fixed actual tuple, retain one eigenbasis of $Q$ only for the following finite sum. It is not differentiated. For every ordered pair $\lambda_p>\lambda_q$,

$$
\int_I\mathbf1_{\{\lambda_q<t<\lambda_p\}}
\frac{\lambda_q}{\lambda_p-\lambda_q}\,dt
\le\lambda_q.
\tag{11}
$$

Only $p$ with $\lambda_p>t_0$ can occur. Their number is at most $t_0^{-1}$ because $\operatorname{Tr}Q=1$. Summing (11) over $p,q$ proves the pointwise estimate

$$
\boxed{\qquad
\int_I B_t(y)\,d\mu(t)\le\frac1{t_0\Delta}.
\qquad}
\tag{12}
$$

Zero eigenvalues contribute zero. Removing any rank, gap or normal-radius subfamily can only decrease this nonnegative integral. Thus (12) remains valid with every weight in (4). There is no factor counting local charts or a selected eigenbasis.

## Differentiating only in the radial direction

The slice relation following (5) gives $dP_t[X_t]=0$. Consequently

$$
X_t r_t=r_t,\qquad
X_t x=r_t^2/x,\qquad
D Q[X_t]=2x^{-2}\left(\sum_i z_{t,i}^2-r_t^2 Q\right),\qquad
|X_t d_t|\le C r_t^2.
\tag{13}
$$

The last bound is uniform on the fixed annulus. It holds almost everywhere for the spectral distance, including changes of the nearest eigenvalue. It is much smaller than multiplying the full gradient bound for $d_t$ by $|X_t|$.

Define the buffered global vector field

$$
Y_R(y)=\int_I w_t(y)X_t(y)\,d\mu(t),\qquad
d_0=16k_0(N-k_1).
\tag{14}
$$

For each fixed $N,\delta,R$, this is a compactly supported Lipschitz vector field. Spectral gap buffering makes extension by zero legitimate; matrix eigenvalue multiplicities inside either group do not affect its regularity. It is equivariant under color and spatial rotations.

Cauchy--Schwarz in the probability label measure gives

$$
|Y_R|^2\le
\left(\int_Iw_t\,d\mu\right)
\left(\int_Iw_t r_t^2\,d\mu\right)
\le R^2A_R^2\le R^2A_R.
\tag{15}
$$

Use (7), (10) and the product rule. The normal cutoff derivative is bounded below by a fixed constant, because $X_t(r_t/R)=r_t/R$ where it is active. The gap cutoff derivative has absolute value at most $CR^2/\delta$ by (13). The annular cutoff contributes at most $CR^2$. The threshold profile has no $y$ derivative. Equation (12) therefore proves the global weak divergence inequality

$$
\boxed{\qquad
\operatorname{div}Y_R\ge d_0 A_R-C\mathcal E_R,
\qquad
\mathcal E_R=\frac1{t_0\Delta}+1+\frac{R^2}{\delta}.
\qquad}
\tag{16}
$$

The constant depends on the fixed annulus and cutoff profiles, not on $N,k_0,k_1,t_0,\Delta,\delta,R$. The harmless $R^2$ term has been absorbed using $R\le1$. Inequality (16) is on the whole Cartesian space; its right-hand constant can, if desired, be multiplied by a fixed larger annular support indicator.

The full gradients of the individual cutoff functions do not enter (16). In particular there is no $\delta^{-2}$ scalar localization cost in this argument.

## Actual physical occupation bound

For every $u\in\operatorname{Ran}\Pi_E$ there is a uniform local kinetic estimate on a fixed annulus containing the support of $Y_R$:

$$
h^2\int_{\operatorname{supp}Y_R}|\nabla u|^2
\le C_E\|u\|^2.
\tag{17}
$$

To see this, choose an invariant smooth cutoff $\zeta$ equal to one there and supported in a slightly larger fixed annulus. Complete it to a sine--cosine scalar row with bounded derivatives. Nonnegativity of the full physical form and the exact IMS identity give
$q[\zeta u]\le q[u]+Ch^2\|u\|^2\le(E\mathfrak m+Ch^2)\|u\|^2$.
On this support the nonnegative quartic term can be dropped and the full Yukawa operator is bounded below by a fixed $-V_0$, uniformly in $N$. Thus the kinetic form of $\zeta u$ is bounded by $C_E\|u\|^2$, which implies (17). This is a bound using the norm of the original vector. It is not a Rayleigh bound relative to the norm of a selected packet.

Integration by parts in the original Cartesian spinor frame, followed by (15) and (17), gives, with $a_u=\langle u,A_Ru\rangle$,

$$
\begin{aligned}
d_0a_u
&\le C\mathcal E_R\|u\|^2
   +2\left|\operatorname{Re}\int
   \langle u,Y_R\cdot\nabla u\rangle\right|\\
&\le C\mathcal E_R\|u\|^2
   +C_E(R/h)\,a_u^{1/2}\|u\|.
\end{aligned}
\tag{18}
$$

The integration by parts holds first for the original physical core and then by local form approximation. Equivariance ensures that the construction respects the physical constraint. It neither trivializes the fermion bundle in a moving frame nor omits its connection; the proof is already in the original Cartesian frame.

Young's inequality in (18) proves the operator bound

$$
\boxed{\qquad
\Pi_E A_R\Pi_E
\le C_E\left[
\frac{R^2}{h^2d_0^2}
+\frac1{d_0}\left(\frac1{t_0\Delta}+1+\frac{R^2}{\delta}\right)
\right]\Pi_E.
\qquad}
\tag{19}
$$

In fact (18)--(19) hold on any original form subspace with $q[u]\le E\mathfrak m\|u\|^2$, since the only spectral input was the original form ceiling in (17). This is different from the nested exponential exclusion in the preceding note, whose iteration uses the actual spectral relation $H\Pi_E=\Pi_EH$. No claim of the exponential estimate for a mere form subspace is made here.

Let $\mathcal B_{R,v}$ be any measurable region on which $A_R\ge v>0$. For example, take the inner annulus where $\vartheta=1$ and require a $\mu$-measure at least $v$ of thresholds in the plateau $\{\xi=1\}$ satisfying
$k_0\le k_t\le k_1$, $d_t\ge2\delta$ and $r_t\le R/2$.
Then

$$
\Pi_E\mathbf1_{\mathcal B_{R,v}}\Pi_E
\le\frac{C_E}{v}\left[
\frac{R^2}{h^2d_0^2}
+\frac1{d_0}\left(\frac1{t_0\Delta}+1+\frac{R^2}{\delta}\right)
\right]\Pi_E.
\tag{20}
$$

This is an occupation statement for the actual original physical vectors and their actual threshold geometry.

## Critical scale and wider radius

Take

$$
t_0\asymp\Delta\asymp a^2,\qquad
\delta\asymp a^4,\qquad
k_0\asymp k_1\asymp a^{-2}=o(N).
\tag{21}
$$

Then $d_0\asymp Na^{-2}$ and (19) becomes

$$
\boxed{\qquad
\|A_R^{1/2}\Pi_E\|^2
\le C_E\left[
(Na^2R)^2+\frac1{Na^2}+\frac{R^2}{Na^2}
\right].
\qquad}
\tag{22}
$$

The smaller term $a^2/N$ is absorbed. Thus every radius

$$
R=o(R_*),\qquad R_*=(Na^2)^{-1},\qquad Na^2\longrightarrow\infty
\tag{23}
$$

has vanishing original Gram. For $a=h^\gamma$ with $1/8<\gamma<1/4$, one has $R_*/a^2\to\infty$. There are therefore radii $a^2\ll R\ll R_*$ where (22) proves new exclusion beyond the accepted narrow-tube range.

At the critical scale $a\asymp h^{1/6}\asymp N^{-1/3}$, choose $R=\epsilon_N a$ with $0<\epsilon_N\le1$. Equations (20) and (22) give

$$
\boxed{\qquad
\|A_{\epsilon_Na}^{1/2}\Pi_E\|^2
\le C_E(\epsilon_N^2+N^{-1/3}),\qquad
\|\mathbf1_{\mathcal B_{\epsilon_Na,v}}\Pi_E\|^2
\le(C_E/v)(\epsilon_N^2+N^{-1/3}).
\qquad}
\tag{24}
$$

Any $\epsilon_N\to0$ is admissible. For example, $\epsilon_N=1/\log(2+N)$ extends the excluded normal radius from order $a^2$ to $a/\log(2+N)$ with an explicit vanishing Gram bound. No ordinary child has been projected onto a kernel, and no source covariance has been replaced by a classical volume estimate.

The estimate does not exclude tubes at an arbitrary fixed multiple of $a$: its first term is then a fixed constant. It also does not assert that $A_R$ has a positive lower bound on the threshold fallback. The region $r_t\gtrsim a$, insufficient threshold measure, rank complements and annular complements remain to be retained in any complete physical observation row.

## Actual curvature observation of the remainder

There is also a direct relation between this occupation estimate and an actual curvature gate. Put $\omega=y/x$ and define

$$
\rho=\left\|\sum_i\omega_i^2\right\|_{\mathrm{op}}^{1/2},\qquad
\kappa_{\mathrm{HS}}
=\left(\sum_{i<j}\|[\omega_i,\omega_j]\|_{\mathrm{HS}}^2\right)^{1/2}.
\tag{25}
$$

The Hilbert--Schmidt aggregate in (25) is not the maximum operator-norm commutator used in the older selected-frame collar. Let $0\le b(y)\le1$ be an actual scalar multiplier supported where $\rho\le C_\rho a$. No derivative of $b$ is needed for the following Gram assertions. Define the same threshold weight without its normal cutoff,

$$
G=b^2\vartheta^2\int_I
\xi(t)^2\mathbf1_{\{k_0\le k_t\le k_1\}}
\eta(d_t/\delta)^2\,d\mu(t),\qquad
\widetilde A_R=b^2A_R.
\tag{26}
$$

In a fixed eigenbasis of the actual $Q$, layer cake gives the exact identity and its Cauchy--Schwarz bound

$$
\begin{aligned}
\int_0^\infty r_t(y)^2\,dt
&=\sum_{p,q}|\lambda_p-\lambda_q|
       \sum_i|(y_i)_{pq}|^2\\
&\le |y|_{\mathrm{HS}}
 \left(\sum_i\|[Q,y_i]\|_{\mathrm{HS}}^2\right)^{1/2}
 \le Cx^2\rho\,\kappa_{\mathrm{HS}}.
\end{aligned}
\tag{27}
$$

For the last inequality use
$[Q,\omega_j]=\sum_i\{\omega_i,[\omega_i,\omega_j]\}$ and
$\sum_i\|\omega_i\|_{\mathrm{op}}^2\le9\rho^2$.
Since $1-\chi(r/R)^2\le Cr^2/R^2$ and $\Delta\asymp a^2$, equations (26)--(27) imply the pointwise actual-tuple inequality

$$
0\le G-\widetilde A_R
\le C b^2\,\frac{\kappa_{\mathrm{HS}}}{aR^2}.
\tag{28}
$$

Choose a smooth angle $\Theta$ equal to zero on $(-\infty,1]$ and $\pi/2$ on $[2,\infty)$. For $\eta_0>0$ let
$H_{\eta_0}=\sin\Theta(\kappa_{\mathrm{HS}}/(\eta_0a^3))$ and let
$L_{\eta_0}$ be the corresponding cosine. Then $H_{\eta_0}^2+L_{\eta_0}^2=1$, while $L_{\eta_0}$ is supported on $\kappa_{\mathrm{HS}}\le2\eta_0a^3$. These are commuting scalar multipliers. Equation (28) gives

$$
\boxed{\begin{aligned}
\Pi_E H_{\eta_0}G H_{\eta_0}\Pi_E
&\ge\Pi_EG\Pi_E-\Pi_E A_R\Pi_E
       -C\eta_0\frac{a^2}{R^2}\Pi_E,\\
\Pi_E H_{\eta_0}(b\vartheta)^2 H_{\eta_0}\Pi_E
&\ge\Pi_EG\Pi_E-\Pi_E A_R\Pi_E
       -C\eta_0\frac{a^2}{R^2}\Pi_E.
\end{aligned}}
\tag{29}
$$

At the critical scale and $R=ca$, the loss in this positive Gram observation is at most
$C_E(c^2+N^{-1/3})+C\eta_0/c^2$.
Thus, after first choosing $c$ small and then $\eta_0$ smaller, any already occupied buffered rank/threshold shell is observed with an arbitrarily small fixed Gram loss by actual curvature of order at least $\eta_0a^3$.
This does not assume that the shell $G$ occupies the entire original source.

More explicitly, choose $c=1/\log(2+N)$ and $\eta_0=c^4$. The actual scalar output $H_{\eta_0}b\vartheta\Pi_Eu$ then captures the original $G$-Gram up to $O(\log^{-2}(2+N)+N^{-1/3})$, and is supported where $\kappa_{\mathrm{HS}}>a^3/\log^4(2+N)$. The second line of (29) proves this directly from $G\le(b\vartheta)^2$, without differentiating a new threshold row.

The new gate does not yet have a mass-order form budget. On the active annulus and stated shell,
$|\nabla\kappa_{\mathrm{HS}}|\le Ca$, so its complete sine--cosine row costs

$$
C h^2\eta_0^{-2}a^{-4}
\tag{30}
$$

in the physical IMS form. At $a\asymp h^{1/6}$ this is $C\eta_0^{-2}h^{4/3}$, above $\mathfrak m\asymp h^{5/3}$. Introducing the shell cutoff itself additionally costs $Ch^2a^{-2}$. Equation (29) is therefore an actual original-Gram statement, not an unproved leading-one form capture of the curvature branch.

For comparison, the local physical potential bound gives
$\int b^2\vartheta^2\kappa_{\mathrm{HS}}^2|u|^2\le C_Es^{-2}\|u\|^2$, where $s\asymp N^{1/2}$.
Combining it with (28) only bounds the wide-threshold occupation by $C_E/(asR^2)$. At the critical scale this becomes small only for $R^2\gg N^{-1/6}$, leaving a substantial interval beyond $R_*\asymp N^{-1/3}$. The elementary potential moment therefore does not close the remaining normal-radius gap.

## Exact harmonic quotient with its native boundary

The accepted harmonic extension has a more explicit target formula that does not require a small charge-graph slope. This is a separate conditional native interface; it does not assert a complementary gap in the newly observed wide region.

Let $D$ be the actual closed physical charge, $J:\mathcal H_s\to\mathcal H$ the original vacuum isometry retaining the complete ordinary slow module, $P=JJ^*$ and $Q_c=I-P$. Keep the original complementary domain $\mathcal V$. Assume the actual compression

$$
C=Q_cD|_{\mathcal V}
\quad\hbox{is closed and satisfies}\quad
\|Cv\|\ge\gamma_C\|v\|,\qquad
K=C^\dagger,\qquad \Pi_C=CK.
\tag{31}
$$

The notation $Q_c$ distinguishes this Hilbert-space projection from the color matrix $Q(y)$ in (2). The gap, native boundary and cokernel in (31) are retained. As in the preceding harmonic construction, $A=D|_{\mathcal V}$ is closed with closed range, and $L=I-A^\dagger D$ gives the actual energy-minimizing extension.

Define the bounded fixed-parameter operator $Z=J^*DK$ from $Q_c\mathcal H$ to $\mathcal H_s$, extended by zero on $(I-\Pi_C)Q_c\mathcal H$, and put $M=I+ZZ^*$. Boundedness is the same native closed-graph conclusion used in the preceding construction; no uniform small bound on $Z$ is assumed. For every ordinary coefficient in the actual domain
$\mathcal D_J=\{f:Jf\in\operatorname{Dom}D\}$, set

$$
Bf=Q_cDJf,\qquad A_0f=J^*DJf,\qquad
Tf=A_0f-ZBf,\qquad c_f=(I-\Pi_C)Bf.
\tag{32}
$$

All expressions use the complete actual charge. In particular $K$ is not a frozen inverse. The harmonic extension $U_Hf=LJf$ has the exact formulas

$$
\boxed{\begin{aligned}
U_Hf&=Jf-KBf-KZ^*M^{-1}Tf,\\
DU_Hf&=JM^{-1}Tf-Z^*M^{-1}Tf+c_f,\\
q_{\mathcal G}[U_Hf]
&=\|M^{-1/2}Tf\|^2+\|c_f\|^2.
\end{aligned}}
\tag{33}
$$

Indeed $\operatorname{Ran}A$ is the graph $\{JZr+r:r\in\operatorname{Ran}C\}$. Insert its orthogonal projection into $L$, and use
$(I+Z^*Z)^{-1}Z^*=Z^*(I+ZZ^*)^{-1}$.
The three components on the second line of (33) lie respectively in $P\mathcal H$, $\operatorname{Ran}C$ and its native orthogonal complement. Their squared norms give the last line. This proves (33) on the stated actual domain; no new self-adjoint realization of a formal Schur expression is introduced.

The difference from the charge graph is small at low energy even if $KB$ itself is large:

$$
\|U_Hf-(Jf-KBf)\|
\le\gamma_C^{-1}\|M^{-1/2}Tf\|
\le\gamma_C^{-1}q_{\mathcal G}[U_Hf]^{1/2}.
\tag{34}
$$

For the first inequality use
$\|K\|\le\gamma_C^{-1}$ and
$\|Z^*M^{-1/2}\|\le1$.

The original minimal physical charge is symmetric. When its compressed $C$ has this inherited symmetry on $\mathcal V$, the native deficiency contribution to the norm can also be exposed. Define

$$
d_f=(I-\Pi_C)KBf.
\tag{35}
$$

Symmetry gives $Z^*f=K^*Bf$ on $\mathcal D_J$ and
$\Pi_CK\Pi_C=K^*\Pi_C$. Consequently

$$
\Pi_CKBf=Z^*f-K^*c_f,\qquad
\|Jf-KBf\|^2
=\|f\|^2+\|Z^*f-K^*c_f\|^2+\|d_f\|^2.
\tag{36}
$$

For the first identity involving $Z^*$, pair $DJf$ with $Kr\in\mathcal V$ and use the original symmetry of $D$. For the second, pair two vectors in $\operatorname{Ran}C$ and use symmetry of $C$. These identities do not replace the native range projection by the identity.

Combining (34)--(36) gives the boundary-sensitive comparison

$$
\boxed{\qquad
\left|\|U_Hf\|-
  \bigl(\|M^{1/2}f\|^2+\|d_f\|^2\bigr)^{1/2}\right|
\le\frac{\sqrt2}{\gamma_C}\,
q_{\mathcal G}[U_Hf]^{1/2}.
\qquad}
\tag{37}
$$

The two errors are bounded by
$\gamma_C^{-1}\|c_f\|$ and
$\gamma_C^{-1}\|M^{-1/2}Tf\|$; their squares sum to the energy in (33). Thus the estimate does not ask that $\|KBf\|$ be a small fraction of $\|f\|$.

## Ordinary target still required

Equations (33) and (37) identify two concrete requirements for an ordinary-child comparison. With $a_f=M^{1/2}f$, the exact charge expression that must be compared with the complete ordinary slow charge $S$ is

$$
\mathscr R=M^{-1/2}TM^{-1/2},\qquad
q_{\mathcal G}[U_Hf]=\|\mathscr R a_f\|^2+\|c_f\|^2,
\qquad a_f\in M^{1/2}\mathcal D_J.
\tag{38}
$$

The norm simultaneously retains the deficiency metric $\|d_f\|^2$. It is not enough to estimate $T-S$ before the two metric factors, or to declare the positive factor $M$ harmless. Nor may $\Pi_C$ be deleted solely because a frozen complementary oscillator has a gap.

A complete ordinary contraction would therefore need a proved comparison of $\mathscr R$ with $S$ on the actual filtered domain, control of $d_f$, and identification of the relevant harmonic form core with the closure of the represented vectors $U_H\mathcal D_J$. Those domain and normalized-residual statements are not proved here. The accepted small-parameter physical ledger supplies its earlier native ordinary comparison in its established range; it does not automatically make these new requirements uniform at the critical wide-normal scale.

A sufficient interface can be stated without a small graph slope. Suppose the native domain splitting
$P\operatorname{Dom}D\subset\operatorname{Dom}D$ and
$\mathcal V=\operatorname{Dom}D\cap Q_c\mathcal H$ has been established on the actual patch. Then each harmonic form vector is $u=U_Hf$ for $f=J^*u\in\mathcal D_J$. Suppose further that

$$
\begin{aligned}
\|d_f\|&\le\beta\|u\|
       +\kappa_0\gamma_C^{-1}q_{\mathcal G}[u]^{1/2},\\
M^{1/2}f&\in\operatorname{Dom}S,\\
\|SM^{1/2}f-M^{-1/2}Tf\|
&\le\eta_1q_{\mathcal G}[u]^{1/2}+\rho_1\|u\|.
\end{aligned}
\tag{39}
$$

These are hypotheses on the actual domain and full returned charge. Let $F_t=f(H_{\mathcal G}/t)$ be the accepted harmonic cutoff, with $0\le f\le1$, equal to one below $1/2$ and zero above one. Put
$a_t=\sqrt{2t}/\gamma_C$ and
$\delta_t=\beta+(\kappa_0+\sqrt2)\sqrt t/\gamma_C$.
Then

$$
\mathcal O_t=(1+a_t)^{-1}M^{1/2}J^*F_tP_{\mathcal G}
\tag{40}
$$

is a contraction into the full ordinary Hilbert space, and for every original form vector $\psi$,

$$
\begin{aligned}
\|S\mathcal O_t\psi\|
&\le
 \frac{(1+\eta_1)\sqrt{1+t/\gamma_A^2}}{1+a_t}
       q[\psi]^{1/2}
 +\frac{\rho_1}{1+a_t}\|\psi\|,\\
0\le\|\psi\|^2-\|\mathcal O_t\psi\|^2
&\le(4/t+3/\gamma_A^2)q[\psi]
       +2(a_t+\delta_t)\|\psi\|^2
       \quad(\delta_t<1),
\end{aligned}
\tag{41}
$$

where $\gamma_A\ge\gamma_C$ is the actual gap of $A=D|_{\mathcal V}$.
For contraction, the filtered vector $v=F_tP_{\mathcal G}\psi$ obeys
$q_{\mathcal G}[v]\le t\|v\|^2$, and (37) gives
$\|M^{1/2}J^*v\|\le(1+a_t)\|v\|$.
The deficiency estimate in (39) and (37) also give the lower bound
$\|M^{1/2}J^*v\|\ge(1-\delta_t)\|v\|$.
Combining it with the accepted harmonic-filter Gram bound proves the second line of (41); the normalized charge estimate in (39) proves the first line.

Consequently the explicit conditions

$$
\mathfrak m\ll t\ll\gamma_C^2,\qquad
\beta,\eta_1\longrightarrow0,\qquad
\kappa_0=O(1),\qquad \rho_1=o(\sqrt{\mathfrak m})
\tag{42}
$$

would give a leading-one ordinary form comparison and vanishing Gram defect on an actual input row with total form $O(\mathfrak m)$ times the original norm. This integrates true row energies; it does not assign a separate spectral ceiling to each output. The hypotheses (39), including the domain assertion, are not proved in a new large-slope regime here.

The [accepted physical coefficient ledger](core-quadratic-uniform-native-return.md) makes the missing charge estimate more concrete. Write its complete source and return row as $B=B_0+b$ and $J^*D|_{\mathcal V}=B_0^*+r$, and set
$T_0=A_0-B_0^*KB_0$.
Then the exact source correction is

$$
T-T_0=-B_0^*Kb-rKB_0-rKb.
\tag{43}
$$

For the accepted finite pair $Y_0=E'^\dagger B_0$ and its metric
$M_0=I+Y_0^*Y_0$, the normalized residual has the exact decomposition, wherever all terms have their stated original domains,

$$
\begin{aligned}
M^{-1/2}Tf-SM^{1/2}f
={}&M^{-1/2}\bigl[(T-T_0)+(T_0-M_0S)+(M_0-M)S\bigr]f\\
&+[M^{1/2},S]f.
\end{aligned}
\tag{44}
$$

Thus an actual metric comparison, its ordinary-domain commutator, the complete source correction and the returned-charge remainder all have to be controlled in the same normalized metric. Positivity of $M$ does not prove any of these estimates. The finite-pair metric is not substituted for the actual $M$ in (33)--(42).

All factors of $S$ in this open comparison are ordinary child Hamiltonians, centers and spectator Clifford modules with the inherited parameters. None is replaced by a kernel. The unconditional new progress of this batch is the actual occupation estimate (19)--(24) and its positive curvature-Gram consequence (29). The missing mass-order form control of that curvature branch and the actual estimates (39) for the ordinary harmonic comparison remain explicit.

## Seventieth-batch continuation

The seventieth batch constructs complete large-gap curvature rows with a mass-order form cost at fixed parameters and a small original-spectral low-curvature Gram. It also bounds the actual harmonic source and buffered deficiency while retaining the original projection in its contraction. Small-gap fallback, the ordinary domain and normalized energy comparison remain. See the [harmonic return interface](core-quadratic-harmonic-return.md).
