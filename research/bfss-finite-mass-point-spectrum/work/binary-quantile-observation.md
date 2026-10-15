# Binary quantile observation

The slow quantile-cylinder premise in the preceding log-determinant entry can be removed on an actual diffuse packet. The replacement is to average the Ward multiplier over a fixed distribution of spectral cuts before differentiating it. The interval of cuts separating a pair of eigenvalues cancels its inverse spectral gap. Finite-rank terms from a color changing sides are included.

The resulting scalar entry has the same powers of $N,\tau,a,d,p_0$ as the fixed-quantile result. An actual nine-axis scalar partition, followed by this entry, costs $o(1/N)$ at physical radius $A N^{5/6}$ when the input physical energy is $O(1/N)$ and the diffuse operator cap is fixed. A fixed central cut distribution then gives an observation of macroscopic good cuts on a prescribed fraction of the retained packet's joint mass.

This is a statement about an actual packet and a paid scalar frame. The hard cut and bridge projections in the final observation have not been applied to the state. Their subsequent connection and canonical-child charge remain uncontrolled. Dependence on a growing diffuse cap is recorded below; fixed-cap entry is not a cover of the intermediate growing-cap region.

## Convention

Use traceless Hermitian color matrices, the real Hilbert–Schmidt metric, and

\[
r^2=\sum_{i=1}^9\operatorname{Tr}X_i^2,\qquad
R^2=\left\|\sum_{i=1}^9X_i^2\right\|_{\mathrm{op}},
\qquad [U,V]_{\mathrm H}=-i(UV-VU).
\tag{1}
\]

The complete BFSS charges are denoted by $Q_{\tau,\alpha}$, with all nine kinetic rows and all quadratic potential rows retained. Use the fixed normalization

\[
\{\theta(s;u),\theta(t;v)\}
=\langle s,t\rangle\langle u,v\rangle I,\qquad
q_\tau[\psi]=\frac1{16}\sum_{\alpha=1}^{16}
\|Q_{\tau,\alpha}\psi\|^2.
\tag{2}
\]

On the original physical space this is the physical Hamiltonian form, up to the fixed convention already in use. All arguments concern actual physical charge-graph vectors. Scalar multipliers are gauge invariant, and no orbit-density change is made.

## Integrated cut

Fix an axis $e$, write $A=X_e$, and relabel its eight transverse coordinates by $i\ne e$. Let $d>0$, $0<a\le d$, and assume

\[
\sum_{i\ne e}\|X_i\|_{\mathrm{op}}\le Kd,\qquad K\ge1.
\tag{3}
\]

There is no slow quantile condition, no minimum gap, and no fast isotropy condition. The estimates in this section do not require an operator bound on $A$ itself. The diffuse application below supplies (3) as well as the additional axis bound needed to locate macroscopic cuts.

Choose a fixed smooth probability density $\omega$ satisfying

\[
\omega\ge0,\qquad \int_{\mathbb R}\omega(t)\,dt=1,\qquad
W:=\max\{1,d\|\omega\|_\infty\}<\infty.
\tag{4}
\]

Its support can be a central interval; it need not cover the axis spectrum. It is independent of $X$.

For almost every cut $t$, put

\[
P_t=1_{A>t},\qquad Q_t=1-P_t,\qquad
Z_{i,t}=P_tX_iQ_t.
\tag{5}
\]

Pad the horizontal row $Z_{h,t}=(Z_{i,t})_{i\ne e}$ and vertical column $Z_{v,t}=(Z_{i,t})_{i\ne e}^{\mathrm{col}}$ into fixed spaces of dimensions $N\times8N$ and $8N\times N$. Every cut uses normalization $N$, irrespective of the two ranks:

\[
\begin{aligned}
\Phi_{h,t}
&=\frac a{2N}\operatorname{Tr}
 \log(I+Z_{h,t}Z_{h,t}^*/a^2),
&
p_{h,t}
&=\frac1N\operatorname{Tr}
 \frac{Z_{h,t}Z_{h,t}^*}{a^2+Z_{h,t}Z_{h,t}^*},
\\
\Phi_{v,t}
&=\frac a{2N}\operatorname{Tr}
 \log(I+Z_{v,t}^*Z_{v,t}/a^2),
&
p_{v,t}
&=\frac1N\operatorname{Tr}
 \frac{Z_{v,t}^*Z_{v,t}}{a^2+Z_{v,t}^*Z_{v,t}},
\\
\Phi_t&=\tfrac12(\Phi_{h,t}+\Phi_{v,t}),
&
p_t&=\tfrac12(p_{h,t}+p_{v,t}).
\end{aligned}
\tag{6}
\]

In particular $0\le p_t\le1$. Use the real fast metric $2\operatorname{Re}\sum_i\operatorname{Tr}\delta Z_i^*\delta Z_i$. If $L_t=D_Z\Phi_t$, let $G_t$ be the physical Hermitian off-diagonal field with upper blocks $-i(L_t)_i$ and lower blocks their adjoints. Set its axis component to zero. This phase convention gives

\[
F_t=\sum_{i\ne e}\langle[A,X_i]_{\mathrm H},(G_t)_i\rangle
=D_Z\Phi_t[\mathcal L_tZ_t],
\qquad
\mathcal L_t Z=A_{P_t}Z-ZA_{Q_t}.
\tag{7}
\]

Define the actual averaged objects

\[
\bar p(X)=\int p_t(X)\omega(t)\,dt,\qquad
\bar G(X)=\int G_t(X)\omega(t)\,dt,\qquad
\bar F(X)=\int F_t(X)\omega(t)\,dt.
\tag{8}
\]

For convenient explicit constants let

\[
\mathcal H=1+KW+W(a/d).
\tag{9}
\]

The estimates needed for localization are

\[
\boxed{
|\bar G|^2\le C\bar p/N,\qquad
\|D\bar G\|_{\mathrm{nuc}}\le C\mathcal H N/a,\qquad
|D\bar p|\le C\mathcal H/a,\qquad
\bar F\ge \frac{c\,ad}{W}\bar p^2.
}
\tag{10}
\]

The derivatives in (10) are the complete Cartesian weak derivatives. The nuclear norm is for a real Hilbert-space linear map. All constants $C,c$ in formulas displaying $W,\mathcal H$ explicitly are absolute, apart from fixed spin and spatial dimensions.

### Capacity estimate

For the horizontal branch write

\[
M_t=\frac1N Z_{h,t}Z_{h,t}^*
(a^2+Z_{h,t}Z_{h,t}^*)^{-1},\qquad
N_t=\frac1N Z_{h,t}^*
(a^2+Z_{h,t}Z_{h,t}^*)^{-1}Z_{h,t}.
\]

They are positive, their operator norms are at most $1/N$, and their traces both equal $p_{h,t}$. The exact force is

\[
F_{h,t}
=a\left[
\operatorname{Tr}(A_{P_t}-t)M_t+
\operatorname{Tr}(t-A_{Q_t}^{\oplus8})N_t
\right].
\tag{11}
\]

Both contributions are nonnegative. For any $\delta>0$, the first one gives

\[
F_{h,t}\ge
a\delta\left[
p_{h,t}-\frac1N\#\{j:t<\lambda_j(A)<t+\delta\}
\right].
\tag{12}
\]

Each eigenvalue occupies an interval of cut values of length at most $\delta$. Consequently

\[
\int\frac1N\#\{j:t<\lambda_j<t+\delta\}\omega(t)\,dt
\le W\delta/d.
\tag{13}
\]

If $\bar p_h=\int p_{h,t}\omega(t)\,dt$, take $\delta=d\bar p_h/(2W)$ to obtain $\bar F_h\ge ad\,\bar p_h^2/(4W)$. The vertical branch uses its ordinary lower-color occupation matrix, of capacity $1/N$ per eigenvalue, and gives the same bound for $\bar p_v$. Averaging and applying the elementary square inequality prove the force bound in (10). This capacity argument is integrated over cuts; it imposes no density condition on the actual axis spectrum.

### Frame derivative

For each fixed regular cut, singular-value calculus gives

\[
\max_i\|(L_t)_i\|_{\mathrm{op}}\le C/N,\qquad
|G_t|^2\le Cp_t/N,\qquad
\|D_Z^2\Phi_t\|_{\mathrm{op}}\le C/(Na).
\tag{14}
\]

For example, the horizontal row of $L_{h,t}$ is

\[
\frac a{2N}(a^2+Z_{h,t}Z_{h,t}^*)^{-1}Z_{h,t}.
\]

Differentiating this resolvent expression proves the Hessian bound globally in the fast tuple. Positivity of that Hessian is unnecessary.

At a simple axis spectrum the exact inverse-gap identity is

\[
\boxed{
\int_{\lambda_k<t<\lambda_j}
\frac{\omega(t)}{\lambda_j-\lambda_k}\,dt
\le \frac Wd
\qquad(\lambda_j>\lambda_k).
}
\tag{15}
\]

The interval over which a pair is split supplies its own gap length. In a horizontal separating frame, a variation $H$ produces

\[
\begin{aligned}
S_t&=\mathcal L_t^{-1}(H_e)_{P_tQ_t},
\\
(\mathcal V_tH)_i
&=(H_i)_{P_tQ_t}-B_{i,t}S_t+S_tD_{i,t},
\\
DG_t[H]
&=[K_t(H_e),G_t]
+J_{P_t}(D_Z^2\Phi_t\,\mathcal V_tH).
\end{aligned}
\tag{16}
\]

Here $B_{i,t}=P_tX_iP_t$, $D_{i,t}=Q_tX_iQ_t$, and $K_t$ is the anti-Hermitian separating-frame generator. The first term has nuclear norm bounded by

\[
\frac CN\sum_{j\in P_t,k\in Q_t}
\frac1{\lambda_j-\lambda_k}.
\]

Its cut integral is at most $CWN/d$ by (15). The fast-coordinate variation has nuclear norm at most

\[
CN^2+CKd\sum_{j\in P_t,k\in Q_t}
\frac1{\lambda_j-\lambda_k}.
\]

After integrating and multiplying by the Hessian bound in (14), this gives $C(1+KW)N/a$. These are the full frame and shear terms, not derivatives restricted to a flat fast locus.

For the scalar occupation, let $H^{(p)}_{i,t}$ denote its fast gradient. Then

\[
\max_i\|H^{(p)}_{i,t}\|_{\mathrm{op}}\le C/(Na),
\qquad
|H^{(p)}_t|\le C/(a\sqrt N).
\tag{17}
\]

Its axis off-diagonal gradient is, up to the fixed sign convention,

\[
\mathcal L_t^{-1}Y_t,\qquad
Y_t=\sum_{i\ne e}
(B_{i,t}H^{(p)}_{i,t}-H^{(p)}_{i,t}D_{i,t}),
\qquad
\|Y_t\|_{\mathrm{op}}\le CKd/(Na).
\tag{18}
\]

Integrate each axis matrix element using (15). Each has modulus at most $CKW/(Na)$; there are at most $N^2$ such elements, so their total Hilbert–Schmidt norm is at most $CKW/a$. The direct transverse contribution is at most $C/(a\sqrt N)$.

### Crossing term

The preceding calculation alone omits the moving boundaries of the cut integral. They can be included at fixed rank cost.

When one simple axis eigenvalue crosses the cut, its color moves from one side to the other. The padded horizontal and vertical fast matrices each change by a matrix of rank at most $9$. Their Gram matrices change by rank at most $18$. The resolvent identity therefore gives

\[
\operatorname{rank}\Delta[(a^2+ZZ^*)^{-1}Z]\le27.
\tag{19}
\]

Combining this with the global operator bound on the gradient and the contraction bound on the occupation resolvent yields

\[
|\Delta G_t|\le C/N,\qquad
|\Delta p_t|\le C/N.
\tag{20}
\]

The precise signs depend on the orientation of the crossing and do not affect the bounds. Differentiating the moving integration intervals adds

\[
\sum_j\omega(\lambda_j)\Delta G_j\otimes D\lambda_j,
\qquad
\sum_j\omega(\lambda_j)\Delta p_j\,D\lambda_j.
\tag{21}
\]

The first term has nuclear norm at most $CW/d$. In the second, the spectral gradients are mutually orthogonal before the traceless projection, which is contractive; its Hilbert–Schmidt norm is at most $CW/(d\sqrt N)$. Together with (16)–(18), these terms prove the two derivative bounds in (10).

At a degenerate axis spectrum, for almost every fixed $t$ the separating projection is continuous under perturbation. The fields in (14) and the occupations are uniformly bounded. Dominated convergence therefore makes $\bar G,\bar p$ continuous at degeneracy. Their uniform derivative estimates on the simple-spectrum set extend along generic paths to local Lipschitz bounds and the stated weak derivatives. Thus (21) accounts for the crossing contribution; no singular boundary term is discarded.

Finally, Jensen's inequality and (14) give $|\bar G|^2\le C\bar p/N$. This completes (10).

## Actual charge entry

Let $\psi$ be an actual physical charge-graph vector supported in (3), and write $M=\|\psi\|^2$. If

\[
0<p_0\le\tfrac14,\qquad
\tau a^2d\,p_0^2\ge C W\mathcal H N,
\tag{22}
\]

then

\[
\boxed{
\|1_{\{\bar p\ge p_0\}}\psi\|^2
\le Ce^{-s}M+
\frac{CW^2}{N\tau^2a^2d^2p_0^3}\,q_\tau[\psi],
\qquad
s=\frac{c\,\tau a^2d\sqrt N\,p_0^{5/2}}{W\mathcal H}.
}
\tag{23}
\]

A gauge-invariant scalar angle partition with retained support $\bar p<2p_0$ has complete IMS cost

\[
\boxed{
D_{\bar p}[\psi]\le
\frac{C\mathcal H^2e^{-s}}{a^2p_0^2}M+
\frac{CW^2\mathcal H^2}{N\tau^2a^4d^2p_0^5}\,q_\tau[\psi].
}
\tag{24}
\]

These are actual scalar operations on the original physical state.

To prove them, contract the full sixteen charges with the fermionic multipliers whose color fields are $g(\bar p)\bar G_i$ and whose spin factors are $\gamma^{ie}v_\alpha$. The summed kinetic principal symbol vanishes by the spin trace. The potential contraction selects the complete eight $[A,X_i]_{\mathrm H}$ rows, and the remaining multiplication operator is a fixed Clifford contraction of $D(g\bar G)$. Therefore

\[
\tau\int g\bar F|\psi|^2
\le C\sqrt{q_\tau[\psi]}
\left(\int g^2|\bar G|^2|\psi|^2\right)^{1/2}
+C\int\|D(g\bar G)\|_{\mathrm{nuc}}|\psi|^2.
\tag{25}
\]

Take

\[
g(p)=\exp\{\zeta(\min(p,p_0)-p_0)\},\qquad
\zeta=\frac{c\,\tau a^2d\sqrt N\,p_0^{3/2}}{W\mathcal H}.
\tag{26}
\]

On $\bar p\ge p_0/2$, (22) absorbs $gD\bar G$ into the force. The derivative of the tilt is supported in $\bar p<p_0$, and

\[
|Dg|\,|\bar G|
\le \frac{C\zeta\mathcal H}{a}\,g\sqrt{\bar p/N}
\]

is absorbed by choosing the constant in $\zeta$ small enough. On $\bar p<p_0/2$ the tilt is bounded by $e^{-s}$, after a fixed adjustment of $c$.

With

\[
x=\int_{\bar p\ge p_0/2}g\bar p^2|\psi|^2,
\]

the source estimate retains its occupation factor:

\[
\int g^2|\bar G|^2|\psi|^2
\le\frac C{Np_0}
(x+p_0^2e^{-2s}M).
\]

Equation (25) consequently gives

\[
\frac{\tau ad}{W}\,x
\le \frac{C\tau ad}{W}\,p_0^2e^{-s}M
+C\sqrt{\frac{q_\tau[\psi]}{Np_0}}\,
\sqrt{x+p_0^2e^{-2s}M}.
\tag{27}
\]

Young's inequality proves (23). Take a fixed smooth angle $\beta$ with $\beta=0$ on $(-\infty,1]$ and $\beta=\pi/2$ on $[2,\infty)$, and put

\[
c_e=\cos\beta(\bar p/p_0),\qquad
b_e=\sin\beta(\bar p/p_0).
\tag{28}
\]

Its derivative is supported in $\bar p\ge p_0$. The full bound $|D\bar p|\le C\mathcal H/a$, followed by (23), proves (24).

The averaged functions and hence these multipliers are bounded locally Lipschitz on the relevant region. They are valid graph multipliers; invariant smooth approximations with harmless threshold margins give the same estimates. The Ward calculation is first performed on compact physical cores and then passed to the actual graph closure. No independent localization to an individual $p_t$ occurs in this argument.

## Macroscopic central cut

Now assume the actual packet lies in the normalized annulus and diffuse sector

\[
1\le r\le2,\qquad R\le Lr/\sqrt N.
\tag{29}
\]

This is the only packet-entry premise used in the application. This batch does not prove entry into (29).

Set $d=N^{-1/2}$. An actual nine-axis scalar partition supplies a large axis at rank-independent cost. Put $u_e=\|X_e\|_{\mathrm{HS}}^2/r^2$, choose a fixed smooth $\rho$ with $\rho=0$ for $u\le1/18$ and $\rho=1$ for $u\ge1/9$, and define

\[
\alpha_e(X)=
\frac{\rho(u_e)}{(\sum_{j=1}^9\rho(u_j)^2)^{1/2}}.
\tag{30}
\]

The denominator is at least one since $\sum_eu_e=1$. Hence

\[
\sum_e\alpha_e^2=1,\qquad
\operatorname{supp}\alpha_e\subset
\{\|X_e\|_{\mathrm{HS}}^2\ge r^2/18\},\qquad
\sum_e|D\alpha_e|^2\le C/r^2.
\tag{31}
\]

For a common constant $K\ge\max\{1,16L\}$, both (3) and $\|X_e\|_{\mathrm{op}}\le Kd$ hold on (29). On the support of $\alpha_e$, the empirical law of $S=X_e/d$ satisfies

\[
\mathbb E S=0,\qquad
\mathbb E S^2=\frac1N\operatorname{Tr}S^2\ge v:=1/18,
\qquad |S|\le K.
\tag{32}
\]

Let

\[
b=\frac v{4K},\qquad
\kappa=\frac v{4K^2}.
\tag{33}
\]

Since $\mathbb E|S|\ge v/K$ and $\mathbb ES=0$, both $\mathbb ES_+$ and $\mathbb ES_-$ are at least $v/(2K)$. But $\mathbb ES_+\le b+K\mathbb P(S\ge b)$, and similarly for the negative part. Therefore

\[
\#\{\lambda_j(S)\ge b\}\ge\kappa N,\qquad
\#\{\lambda_j(S)\le-b\}\ge\kappa N.
\tag{34}
\]

Every cut in the fixed interval $|t|\le bd/2$ consequently has

\[
\operatorname{rank}P_t\ge\kappa N,\qquad
\operatorname{rank}Q_t\ge\kappa N.
\tag{35}
\]

Choose once and for all a smooth probability density $w_b$ supported in $[-b/2,b/2]$ with $\|w_b\|_\infty\le C/b$, and use

\[
\omega_d(t)=d^{-1}w_b(t/d),\qquad
W\le C/b\le CK/v.
\tag{36}
\]

The cut distribution is fixed, so there is no derivative of a spectral-quantile selector. Equations (30)–(31) pay the only preliminary scalar selection.

## Paid scalar frame

For each axis component $\psi_e=\alpha_e\psi$, form the averaged occupation $\bar p_e$ using (36), and use the keep and tail multipliers (28). Include the fixed cut label on the retained part:

\[
\mathcal J\psi=
\left(
\{\sqrt{\omega_d(t)}\,c_e\alpha_e\psi\}_{e,t},
\{b_e\alpha_e\psi\}_e
\right).
\tag{37}
\]

This is an actual quadratic scalar frame:

\[
\sum_e\int\omega_d(t)|c_e\alpha_e|^2\,dt
+\sum_e|b_e\alpha_e|^2=1.
\tag{38}
\]

All labels are scalar and gauge invariant. The charge on the enlarged label space acts componentwise on the original physical space. Thus there is no extra label Gauss action, and the fixed factor $\sqrt{\omega_d(t)}$ adds no IMS cost.

Let

\[
D_{\mathrm{ax}}
=\frac12\int\sum_e|D\alpha_e|^2|\psi|^2\le CM.
\]

The two-angle identity cancels the derivative cross term within each axis, so

\[
\begin{aligned}
\sum_e q_\tau[\alpha_e\psi]&=q_\tau[\psi]+D_{\mathrm{ax}},
\\
q_\tau^{\mathrm{ext}}[\mathcal J\psi]
&=q_\tau[\psi]+D_{\mathrm{tot}},
\\
D_{\mathrm{tot}}
&=D_{\mathrm{ax}}+\sum_eD_{\bar p_e}[\alpha_e\psi].
\end{aligned}
\tag{39}
\]

Introduce

\[
\mathsf T_N=\frac{CW^2}{N\tau^2a^2d^2p_0^3},
\qquad
\mathsf D_N=\frac{CW^2\mathcal H^2}
{N\tau^2a^4d^2p_0^5}.
\tag{40}
\]

Equations (23)–(24) give the actual total tail and localization bounds

\[
\begin{aligned}
\sum_e\|b_e\alpha_e\psi\|^2
&\le Ce^{-s}M+\mathsf T_N(q_\tau[\psi]+CM),
\\
D_{\mathrm{tot}}
&\le CM+
\frac{C\mathcal H^2e^{-s}}{a^2p_0^2}M
+\mathsf D_N(q_\tau[\psi]+CM).
\end{aligned}
\tag{41}
\]

In particular no correlation with a source term has been assumed to cancel an IMS error.

## Physical mass-scale budget

Let the physical radius be $R_0=A N^{5/6}$, and dilate physical coordinates by $X_{\mathrm{phys}}=R_0X$. For the unitary dilation, the original coupling-one form $q$ obeys

\[
\tau=R_0^3=A^3N^{5/2},\qquad
q_\tau[\psi_{\mathrm{dil}}]=R_0^2q[\psi_{\mathrm{phys}}].
\tag{42}
\]

Take $a=\theta d=\theta N^{-1/2}$ with $0<\theta\le1$. Then

\[
\begin{aligned}
&A^3\theta^2p_0^2\ge CW\mathcal H,
\\
s&=\frac{cA^3\theta^2p_0^{5/2}N^{3/2}}{W\mathcal H},
\\
\mathsf T_N
&=\frac{CW^2}{A^6\theta^2p_0^3N^4},
\qquad
\mathsf D_N
=\frac{CW^2\mathcal H^2}
{A^6\theta^4p_0^5N^3}.
\end{aligned}
\tag{43}
\]

Writing $D_{\mathrm{tot}}^{\mathrm{phys}}=R_0^{-2}D_{\mathrm{tot}}$, (41) becomes

\[
\boxed{
D_{\mathrm{tot}}^{\mathrm{phys}}
\le \frac C{R_0^2}M
+\mathsf D_N\left(q[\psi]+\frac C{R_0^2}M\right)
+\frac{C\mathcal H^2e^{-s}}{R_0^2a^2p_0^2}M.
}
\tag{44}
\]

The physical tail mass is at most

\[
Ce^{-s}M+
\frac{CW^2}{A^4\theta^2p_0^3N^{7/3}}\,q[\psi]
+\frac{CW^2}{A^6\theta^2p_0^3N^4}M.
\tag{45}
\]

Fix $K,\theta,p_0$ and choose the fixed constant $A$ to satisfy (43). If $M=1$ and the actual input has $q[\psi]\le C_0/N$, then

\[
D_{\mathrm{tot}}^{\mathrm{phys}}
=O(N^{-5/3})+O(N^{-4})+\text{exponentially small term}
=o(1/N),
\tag{46}
\]

and the total tail mass is $O(N^{-10/3})$ plus an exponentially small term.

The nonnegative charge forms in (39) therefore allow selection of at least one normalized retained physical component $\varphi$ satisfying

\[
q[\varphi]\le
\frac{q[\psi]+D_{\mathrm{tot}}^{\mathrm{phys}}}
{1-\sum_e\|b_e\alpha_e\psi\|^2}
\le q[\psi]+o(1/N).
\tag{47}
\]

It remains in the original physical Hilbert space, in the diffuse annulus, with a large chosen axis and support $\bar p_e<2p_0$. Thus (47) is actual low-energy packet entry, not a pointwise geometric premise.

## Cut observation and bridge

For any retained component $\varphi$ and any $p_*>0$, the zero-cost fixed-label lift gives

\[
\boxed{
\int\omega_d(t)\,
\|1_{\{p_t\ge p_*\}}\varphi\|^2\,dt
\le\frac{2p_0}{p_*}\|\varphi\|^2.
}
\tag{48}
\]

This follows directly from the definition of $\bar p_e$ and its retained support. Choosing $2p_0/p_*<1$ gives a positive controlled fraction of joint packet-cut mass on good cuts. Every cut in this label distribution already has the macroscopic ranks (35).

For pointwise description on the good event only, define

\[
E_{+,t}=1_{[a^2,\infty)}(Z_{h,t}Z_{h,t}^*),\qquad
E_{-,t}=1_{[a^2,\infty)}(Z_{v,t}^*Z_{v,t}),\qquad
E_t=E_{+,t}\oplus E_{-,t}.
\tag{49}
\]

Each singular value counted contributes at least $1/2$ to its occupation trace. Hence

\[
\operatorname{rank}E_t
\le2N(p_{h,t}+p_{v,t})
=4Np_t
\le4Np_*.
\tag{50}
\]

The tuple $(1-E_{+,t})Z_{i,t}(1-E_{-,t})$ has both horizontal and vertical operator norm at most $a$. Moreover the diffuse hypothesis yields

\[
\operatorname{Tr}\!\left(E_t\sum_iX_i^2\right)
\le \operatorname{rank}(E_t)R^2
\le4L^2p_*r^2.
\tag{51}
\]

If $p_*\le\kappa/8$, both color groups after removing this bridge still have rank at least $\kappa N/2$.

Equations (48)–(51) are a joint observation on an actual retained packet. Neither the indicator in (48) nor the projections (49) have acted as graph-domain cutoffs. Thus (37) is a paid scalar frame, but it is not a tensor decomposition into canonical children.

There is a concrete distinction between the averaging used here and the remaining connection problem. Equation (15) controls one inverse gap. On an interval where the density is approximately constant, the corresponding squared connection has cut integral proportional to

\[
\int_{\lambda_k}^{\lambda_j}
\frac{\omega(t)}{(\lambda_j-\lambda_k)^2}\,dt
\asymp \frac{\omega}{\lambda_j-\lambda_k}.
\tag{52}
\]

No estimate above controls this expression for an individually selected hard cut. A small averaged occupation also does not enforce a lower axis gap. The complete bridge charge and a subsequent hard splitting therefore remain part of the next problem.

## Dependence on the diffuse cap

The explicit central-window construction has

\[
b=\frac v{4K},\qquad
\kappa=\frac v{4K^2},\qquad
W\le CK/v,\qquad
\mathcal H\le CK^2/v
\quad(K\ge1,\ v=1/18).
\tag{53}
\]

With $v$ fixed, a sufficient threshold is

\[
\tau a^2d\,p_0^2\ge CK^3N,
\qquad
s\ge \frac{c\,\tau a^2d\sqrt N\,p_0^{5/2}}{K^3}.
\tag{54}
\]

The corresponding tail and IMS energy prefactors are at most $CK^2$ and $CK^6$, respectively, multiplying their displayed denominators in (23)–(24). The exponential IMS prefactor is at most $CK^4/(a^2p_0^2)$. These are explicit sufficient bounds from this construction, not claims of optimal dependence.

If the desired bridge fraction must satisfy $p_*\le c\kappa$ and one takes $p_0=\eta p_*$ for a fixed small $\eta$, then $p_0$ is of order $\eta K^{-2}$. The sufficient natural-scale threshold consequently becomes

\[
A^3\theta^2\ge C K^7/\eta^2.
\tag{55}
\]

Thus the fixed-$A$ proof does not cover an unbounded diffuse cap $K_N$. In particular, the intermediate growing-cap region between a fixed diffuse sector and a separate high-frequency extraction is still open. Improving the cut-window construction or the cap dependence would require another estimate; it is not supplied by (46).

## Native bridge limitation

The independent bridge-charge attempt did not produce an absorbable comparison on the retained low-energy packet. A narrow graph-domain limitation explains why a rank-only comparison is insufficient.

Let $E(X)$ be a smooth rank-two bridge projection near a diffuse tuple with one isolated fast singular value above $a$. Let $\mathcal B_E$ be the orthogonal color projection onto the complement of the embedded traceless algebra on $1-E$. Define the bridge charge by symmetric quantization of the projected kinetic symbol and by projecting the full potential rows:

\[
\begin{aligned}
Q_{\mathrm b,\alpha}
={}&\frac12\sum_{i,c}
\{\theta(\gamma^iv_\alpha;\mathcal B_E T_c),-i\partial_{i,c}\}
\\
&-\tau\sum_{i<j}
\theta(\gamma^{ij}v_\alpha;\mathcal B_E[X_i,X_j]_{\mathrm H}).
\end{aligned}
\tag{56}
\]

The complementary charge is defined in the same way using $1-\mathcal B_E$. Their sum is exactly the original charge; all derivative and potential terms are retained. The principal symbol of (56) has norm one on bridge directions, even for this rank-two $E$.

For an explicit test, take a simple diagonal $A$ of spread $O(N^{-1/2})$ and Hilbert–Schmidt norm of order one. Let one transverse matrix have a single upper/lower off-diagonal entry $\sigma>a$, with $\sigma=O(N^{-1/2})$, and let its transverse diagonal blocks and all other transverse matrices vanish. Then

\[
\operatorname{rank}E=2,\qquad
\operatorname{Tr}\!\left(E\sum_iX_i^2\right)=O(1/N).
\tag{57}
\]

Near its gauge orbit, the isolated singular value

\[
\phi(X)=\sigma_1(PX_1Q)
\]

is a smooth gauge-invariant phase. At the base orbit, $D\phi$ is nonzero and entirely in the bridge color directions. Its axis derivative vanishes there because the transverse diagonal blocks vanish.

Choose invariant normalized amplitudes $a_\ell$ supported in shrinking tubes around that orbit, and a fixed gauge-singlet fermion vector $\Omega$. The physical packets

\[
\psi_\ell=e^{i\ell\phi}a_\ell(X)\Omega
\tag{58}
\]

can be chosen with tube width $\ell^{-1/3}$. Their amplitude derivatives, the full connection in (56), and the full potential are lower order than the phase derivative as $\ell\to\infty$, at fixed $N$. The CAR and concentration at the base orbit give

\[
\frac{q_{\mathrm b}[\psi_\ell]}{q_\tau[\psi_\ell]}
\longrightarrow1,
\qquad
q_\tau[\psi_\ell]\asymp \ell^2.
\tag{59}
\]

All packets are in the actual physical graph domain and retain (57), up to fixed neighborhood constants. It follows that rank and diffuse bridge mass alone cannot imply a bound

\[
q_{\mathrm b}[\psi]\le Cp_*q_\tau[\psi]+B_N\|\psi\|^2
\tag{60}
\]

on the full physical graph domain with rank-independent $C$, when $p_*$ is of order $1/N$ and $B_N$ is finite: first choose $N$ with $Cp_*<1$, and then take $\ell$ large.

This test concerns high-energy vectors. It does not exclude a bridge estimate that uses the actual low-energy information in (47). Its role is to retain that dynamical requirement, rather than treat a small bridge rank as a small coefficient in the original kinetic form.

## Remaining task and provenance

This batch removes the slow quantile premise from diffuse logdet entry and pays the actual axis and averaged-occupation scalar frame at the original $1/N$ energy scale. It also gives a quantitative good-cut observation with macroscopic groups and a small-rank bridge. The missing step is the full low-energy bridge and hard-splitting charge estimate, or another construction of canonical child packets that retains the necessary connection. Entry into the initial diffuse annulus and coverage of a growing-cap intermediate sector are separate premises or open steps, as specified above.

The derivation is new batch-56 analytical work. The preceding fixed-quantile result was used as a starting mechanism, not re-audited. One focused helper completed the integrated-cut derivative and Ward calculation; the other tested the native bridge charge and supplied the graph-domain limitation. No external source, numerical calculation, downloaded material, or neighboring research unit was used. Only this new file was written by this branch.

## Fifty-seventh-batch continuation

The [complete low-energy bridge analysis](binary-low-energy-bridge.md) derives the normal-charge cancellation beyond the small-child tube and isolates the extensive Gaussian source in the full native equation. The paid entry above remains valid. The source calculation does not close the dressed bridge or furnish a low-energy counterexample.
