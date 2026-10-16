# Angular coercivity for the actual vacuum commutator

## Result

The full weighted one-occupation equation has an exact square completion. It produces a positive angular operator on the complete moving vacuum bundle,

$$
\boxed{
J_h=h^2P_0(-\Delta_S)P_0
+\left(\frac92-h\right)^2P_0
-\left(q^0+\frac{3h}{2}\right)^2\ge0.
}
\tag{1}
$$

Here the compression of the angular Laplacian includes the moving projection and all remaining fermion modes. It is defined on the physical angular form domain, with the actual balanced positive-potential patch retained. The positivity is a consequence of the complete sixteen-charge system, including its non-scalar CAR weight; it is not an estimate obtained by deleting the covariant connection.

For the actual vacuum representative $\psi$, its angular energy is $o(h)$. The same is true for the actual radial derivative $v_0=\mathscr D\psi/\sqrt h$. The second assertion uses a new native form estimate:

$$
\boxed{
\left\|\frac{\mathscr Dt}{\sqrt h}
-\frac{\mathscr D\psi}{\sqrt h}\right\|_{\mathcal H_{\mathsf A}}\longrightarrow0,
\qquad
\|Q_\alpha^0\mathscr D\psi\|=o(h).
}
\tag{2}
$$

Consequently both actual angular amplitudes concentrate in the $o(h)$ spectral range of $J_h$. These are new positive estimates on the original observed packet. They do not yet imply the required norm convergence
$h^{-1}[Q_\alpha^0,B^0]\psi\to0$.
The sixty-seventh-batch derivations below are pending independent review.

## Actual interface

Use the notation and accepted actual input of the [vacuum equation](core-negative-vacuum-equation.md). In particular,

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad D_N=9d,\quad
s=\sqrt{d/N},\quad \mathsf A=L/h,\quad S_\alpha=Q_\alpha/\sqrt h,\\
t=gu,\quad
\psi=Ft,\quad F=\varphi P_0,\quad
\|t-\psi\|_{\mathcal H_{\mathsf A}}=o(1),\quad
q_{\mathsf A}[t]+q_{\mathsf A}[\psi]=o(1),\\
\mathscr D=h(y\cdot\nabla+D_N/2),\quad
\nu=\sqrt{2U},\quad \nu_d=\nu/x,\quad \eta=\nu/x^2,\\
Q_\alpha^0=P_0Q_\alpha P_0,\quad
B=\Phi+2U,\quad B^0=P_0BP_0,\quad
f^0=P_0(\Phi/x)P_0,\quad q^0=f^0/\eta,\\
U_i=E_y e_i^{\rm ext}/x,\quad V_i=B_y e_i^{\rm ext}/\nu,\quad
e_i=c(U_i),\quad P_i=\nu c(V_i),\quad R_i=xe_i,\\
a_i=e_i-iP_i/\nu,\quad
M_{ij}=\langle U_i,V_j\rangle,\quad H=I+iM,\quad
\beta_i=\tfrac12\sum_l(H^{-1/2})_{il}a_l.
\end{gathered}
\tag{3}
$$

The norm $\|z\|_{\mathcal H_{\mathsf A}}^2=\|z\|^2+q_{\mathsf A}[z]$ is that of the original physical Hamiltonian or its native full Dirichlet realization. All vectors and pairings below retain that realization. The actual compact observations lie in a fixed annulus, with $x,\nu$ bounded above and below, $s\|\mathcal A_y\|\le C$ and $cI\le H\le(2-c)I$ for a fixed $c>0$. The projection $P_0$, the fixed smooth gap mask $\varphi$, $M$, $H$ and $q^0$ are angular. Canonical vacuum multipliers are uniformly bounded on the native form space and its dual.

The accepted complete response equation is

$$
k_\alpha=h^{-1}[Q_\alpha^0,B^0]\psi+o_{L^2}(1),
\qquad
\mathfrak E_h=\frac1{16h^2}\sum_\alpha
\|\nu_d^{-1}[Q_\alpha^0,B^0]\psi\|^2+o(1).
\tag{4}
$$

The norm-small radial defect is not assumed small in the native form norm. Equation (4) and the full weighted positive form below are accepted inputs, not independently re-audited here.

## Completing the full CAR square

On an exact vacuum section, let

$$
u_{i\alpha}=P_0a_iQ_\alpha P_0,
\qquad
\mathcal T=P_0(\mathscr D+B/\nu_d+h/2)P_0,
\qquad
\sigma=-2ix^{-1}\mathcal T.
$$

The complete one-occupation equation from the vacuum equation is

$$
u=I\sigma+\mathcal A^0,
\qquad (\mathcal A^0)^{\mathsf T}=-\mathcal A^0.
\tag{5}
$$

Transpose here concerns the two external spin labels; it is not an operator adjoint. Define

$$
\mathcal C=\mathcal A^0-iM\sigma.
\qquad
u=H\sigma+\mathcal C,
\qquad
\operatorname{tr}\mathcal C=0.
\tag{6}
$$

The order in $M\sigma$ is part of the definition: the matrix multiplier acts after the scalar external-label operator $\sigma$. No commutation of $\sigma$ with $H$ is needed. For every compact physical vacuum section $z$,

$$
\boxed{
\sum_\alpha\langle u_{\cdot\alpha}z,H^{-1}u_{\cdot\alpha}z\rangle
=16\|\sigma z\|^2
+\sum_\alpha\langle\mathcal C_{\cdot\alpha}z,
H^{-1}\mathcal C_{\cdot\alpha}z\rangle.
}
\tag{7}
$$

Indeed, the first square equals $\sum_\alpha\langle\sigma z,H_{\alpha\alpha}\sigma z\rangle=16\|\sigma z\|^2$. Its cross term is twice the real part of
$\sum_\alpha\langle\sigma z,\mathcal C_{\alpha\alpha}z\rangle$, which vanishes by (6). Thus (7) retains exactly the cross terms that were bounded, but not resolved, in the earlier unweighted comparison.

The operator $\mathcal C$ is purely angular and homogeneous of degree $-1$. To see the cancellation with all lower terms retained, use the coefficient notation of the vacuum equation:

$$
\begin{gathered}
r_{i\alpha,j}=\tfrac12(E_y e_i^{\rm ext}\cdot E_j e_\alpha^{\rm ext}
-E_y e_\alpha^{\rm ext}\cdot E_j e_i^{\rm ext}),\\
b_{i\alpha,j}=\tfrac12(B_i\cdot E_j e_\alpha^{\rm ext}
-B_\alpha\cdot E_j e_i^{\rm ext}),\quad
b^{\tan}_{i\alpha}=b_{i\alpha}+\nu M_{i\alpha}n,\quad n=y/x,\\
C^R_{i\alpha}=\sum_j\kappa_{j\alpha}\kappa_{ji},\quad
C^B_{i\alpha}=\sum_j\kappa_{j\alpha}c(DB_i e_j),\quad
\kappa_{j\alpha}=c(E_j e_\alpha^{\rm ext}),\quad
g_\nu=\nabla\log\nu.
\end{gathered}
$$

The relations $r\cdot n=0$ and $b\cdot n=-\nu M$ give

$$
\begin{aligned}
\mathcal C_{i\alpha}
={}&-\frac{2ih}{x}\,r_{i\alpha}\cdot\nabla^0
-\frac{2h}{\nu}\,b^{\tan}_{i\alpha}\cdot\nabla^0
-\frac{ih}{x}P_0C^R_{[i\alpha]}P_0
-\frac h\nu P_0C^B_{[i\alpha]}P_0\\
&-\frac{hD_N}{x}M_{i\alpha}P_0
-\frac2\nu M_{i\alpha}\Phi^0
-ih\bigl(U^{\mathsf T}E(g_\nu)\bigr)_{[i\alpha]}P_0
+h\bigl(V^{\mathsf T}E(g_\nu)\bigr)_{i\alpha}P_0,
\qquad \Phi^0=P_0\Phi P_0.
\end{aligned}
\tag{8}
$$

Here $\nabla_j^0=P_0\partial_jP_0$. Subtracting $iM\sigma$ cancels the radial derivative, the $2\nu M$ term and the separate $hM/x$ term. The dimension term in (8) comes from $\mathscr D$ and remains of order one after scaling; the even moving-frame terms also remain. Every displayed term has degree $-1$. Consequently $x\mathcal C$ acts only on the angular variable and on the entire unselected Fock factor.

## The positive angular operator

Let $r=\log x$, $\rho=e^{3r}$ and let a hat denote the unitary radial half-density transform $\widehat z=x^{D_N/2}z$. Put

$$
A_{q^0}=h\partial_r+q^0+\eta\rho,
\qquad
\mathcal D_\alpha=xQ_\alpha^0,
\qquad
\mathcal C^S=x\mathcal C.
\tag{9}
$$

In this notation $\mathcal D_\alpha$ includes the factor $h$; the corresponding operator in the preceding vacuum equation was $\mathcal D_\alpha/h$. Both operators in the last two definitions in (9) are angular and contain their full covariant connections.

The higher-occupation charge component is a zero-order angular multiplier:

$$
\Pi_{\ge2}Q_\alpha z=-ihx^{-1}\Xi_\alpha z,
\qquad
\Xi_\alpha=x\Pi_{\ge2}\sum_j
\kappa_{j\alpha}(\partial_jP_0)P_0,
\qquad \|\Xi_\alpha\|\le C.
\tag{10}
$$

The derivative of the section in its vacuum fibre and the linear potential cannot create two occupations; (10) is the remaining derivative of the projection. Its bound is the accepted double-annihilator estimate on the complete frame. It is retained here as a nonnegative term.

Define the angular form

$$
\begin{aligned}
j_h[\xi]={}&\frac1{16}\sum_\alpha\|\mathcal D_\alpha\xi\|^2
+\frac1{64}\sum_\alpha
\langle\mathcal C^S_{\cdot\alpha}\xi,
H^{-1}\mathcal C^S_{\cdot\alpha}\xi\rangle\\
&+\frac{h^2}{16}\sum_\alpha\|\Xi_\alpha\xi\|^2.
\end{aligned}
\tag{11}
$$

All norms in (11) use the physical angular Hilbert space. Equations (7), (9), (10) and the accepted exact charge-form decomposition give

$$
\boxed{
q_L[z]
=\|x^{-1}(A_{q^0}+h/2)\widehat z\|^2
+\int_{\mathbb R}e^{-2r}j_h[\widehat z(r,\cdot)]\,dr.
}
\tag{12}
$$

This is an exact form identity, not a comparison up to $O(h^2)$. In particular the complete $H^{-1}$ cross term has been resolved by (7), and its positive remainder is part of $j_h$.

For clarity, the scalar radial computation identifies the same form in familiar angular coordinates. The full physical Hamiltonian is $L=-h^2\Delta+2\Phi+2U$. On a vacuum section its half-density quadratic form is

$$
\begin{aligned}
q_L[z]=\int e^{-2r}\bigg[
\|h\partial_r\widehat z\|_S^2
+h^2\|\nabla_S\widehat z\|_S^2
+\frac{h^2D_N(D_N-4)}4\|\widehat z\|_S^2\\
\hspace{35mm}
+\langle\widehat z,(2\eta\rho q^0+\eta^2\rho^2)\widehat z\rangle_S
\bigg]dr.
\end{aligned}
\tag{13}
$$

The angular derivative in (13) differentiates the complete section; it therefore includes the derivative of $P_0$. Meanwhile integration by parts against $e^{-2r}dr$ gives

$$
\begin{aligned}
\|x^{-1}(A_{q^0}+h/2)\widehat z\|^2
=\int e^{-2r}\bigg[
\|h\partial_r\widehat z\|_S^2
+\Big\langle\widehat z,
\Big((q^0)^2+3hq^0+\frac54h^2
+2\eta\rho q^0+\eta^2\rho^2\Big)\widehat z\Big\rangle_S
\bigg]dr.
\end{aligned}
\tag{14}
$$

Subtracting (14) from (13), using $hD_N=9$, yields exactly

$$
j_h[\xi]
=h^2\|\nabla_S\xi\|^2
+\left(\frac92-h\right)^2\|\xi\|^2
-\left\|\left(q^0+\frac{3h}{2}\right)\xi\right\|^2.
\tag{15}
$$

Equations (11) and (15) prove (1), including its constant. They also give a useful Hardy-type inequality on the actual vacuum bundle:

$$
\left\|\left(q^0+\frac{3h}{2}\right)\xi\right\|^2
\le h^2\|\nabla_S\xi\|^2
+\left(\frac92-h\right)^2\|\xi\|^2.
\tag{16}
$$

At fixed rank, start with smooth compact physical vacuum sections in a balanced angular enlargement of the actual support. The right side of (15) is an angular Dirichlet form plus a bounded Hermitian multiplier on this patch. Its nonnegative closure defines the Friedrichs operator $J_h$. This construction is compatible with the original native boundary condition. It does not introduce a self-adjoint Dirichlet supercharge or a new spectral-window invariance. The local multiplier $q^0$ need not be continued through the bad-gap region.

Applying (12) to the actual $\psi$, using $q_L[\psi]=o(h)$ and the fixed radial annulus, proves

$$
\int j_h[\widehat\psi(r,\cdot)]\,dr=o(h).
\tag{17}
$$

For each fixed $\delta>0$, the spectral theorem for this angular form gives the genuine actual concentration estimate

$$
\boxed{
\|\mathbf1_{[\delta h,\infty)}(J_h)\widehat\psi\|^2=o(1).
}
\tag{18}
$$

No positive lower bound $J_h\ge ch$ on all vacuum sections has been proved. The new statement is concentration of the actual amplitude in its small angular-energy sector, with an explicit positive form controlling every term of that sector.

## A native commutator with the vacuum

The next estimate supplies angular information for an actual differentiated vector, without substituting an uncontrolled radial profile. On the actual support and a fixed enlargement,

$$
\boxed{
[\mathsf A,F]:\mathcal H_{\mathsf A}\longrightarrow L^2
\quad\hbox{is uniformly bounded},\qquad F=\varphi P_0.
}
\tag{19}
$$

Here the smooth gap mask is fixed as a function of the fixed-size frame matrix. No new Hessian bound on the original observation cutoff $g$ is required.

First consider its scalar coefficients. The accepted first-derivative bounds are
$\|DU_i\|_{\rm op}+\|DV_i\|_{\rm op}\le C$ and
$\|\nabla U\|+\|\operatorname{Hess}U\|_{\rm op}\le C$.
For $M_{ij}=\langle U_i,V_j\rangle$, the only second-derivative term not immediately controlled by these bounds and the explicit radial derivatives is the contraction with $D^2B_j$. For unit coordinate vectors $\xi,\zeta$,

$$
|\langle U_i,D^2B_j[\xi,\zeta]\rangle|
\le Cs\max_\sigma\|(U_i)_\sigma\|_{\rm op}|\xi||\zeta|
\le C|\xi||\zeta|.
\tag{20}
$$

The last inequality is the balanced color-matrix bound on $U_i$. The finite number of spin entries is independent of rank. Also

$$
\operatorname{Hess}\nu
=\nu^{-1}\operatorname{Hess}U
-\nu^{-3}\nabla U\otimes\nabla U.
\tag{21}
$$

Thus the full Hessian operator norms of $M_{ij}$ are bounded. Fixed $16$-dimensional Fréchet calculus on the gap $H\ge cI$ gives bounded full gradients and Hessians of every scalar entry in $H^{-1/2}$, and of a fixed smooth gap mask. The same is true for $x^{-1}$ and $\nu^{-1}$ on the annulus. For each such scalar coefficient $m$,

$$
[\mathsf A,m]=-2\nabla m\cdot h\nabla-h\Delta m,
\qquad
h|\Delta m|\le hD_N\|\operatorname{Hess}m\|_{\rm op}\le C.
\tag{22}
$$

The local ordinary kinetic estimate bounds $h\nabla:\mathcal H_{\mathsf A}\to L^2$. Therefore (22) is uniformly bounded between these spaces. The accepted complete Clifford identities are

$$
[\mathsf A,P_\alpha]=2K_\alpha,
\qquad
[\mathsf A,R_\alpha]=-2iQ_\alpha+6iP_\alpha,
\qquad
K_\alpha:\mathcal H_{\mathsf A}\to L^2\ \hbox{uniformly bounded}.
\tag{23}
$$

Combining (22)--(23) with $e_i=x^{-1}R_i$, $a_i=e_i-i\nu^{-1}P_i$ and the finite definition of $\beta_i$ proves the same bound for $[\mathsf A,\beta_i]$ and its adjoint. All their factors are already bounded native form multipliers. Finally,
$P_0=\prod_{i=1}^{16}(1-\beta_i^*\beta_i)$.
The finite product rule proves (19). A buffer equal to one on the actual support is used only to interpret the local expressions; derivatives of a buffer outside this support are not charged to the actual vector.

## The actual radial derivative

The accepted actual dilation source from the [radial-leakage theorem](core-negative-radial-leakage.md), transferred from $g\mathscr Du$ to $\mathscr D(gu)$ by its native-small cutoff correction, states

$$
\begin{gathered}
v=\mathscr Dt/\sqrt h,\qquad
\|v\|_{\mathcal H_{\mathsf A}}\le C,\\
(\mathsf A-W)v=e_h,\quad W=6\nu_d,\quad
\|e_h\|_{\mathcal H_{\mathsf A}'}\to0,\\
S_\alpha v=-3P_\alpha t+o_{L^2}(1).
\end{gathered}
\tag{24}
$$

The Ward identity $\{S_\alpha,R_\alpha\}=-2i\mathscr D/\sqrt h$, together with the native multiplier bound for $R_\alpha$, implies
$\mathscr D/\sqrt h:\mathcal H_{\mathsf A}\to L^2$ uniformly on the compact enlargement. Since $F$ is angular, it commutes with $\mathscr D$. Hence

$$
v_0=Fv=\mathscr D\psi/\sqrt h,
\qquad r_h=v-v_0=\mathscr D(t-\psi)/\sqrt h=o_{L^2}(1).
\tag{25}
$$

Both $v_0$ and $r_h$ have bounded native form norm because $F$ does. Commuting the actual weak equation in (24) with $1-F$ gives the exact form identity

$$
\mathsf A r_h=Wr_h+(1-F)e_h-[\mathsf A,F]v.
\tag{26}
$$

Here $W$ is scalar, so it commutes with $F$. Pair with $r_h$. The first term tends to zero by its norm convergence, the second by the bounded native form norm and the dual-small source, and the third by (19), the bounded form norm of $v$ and $\|r_h\|\to0$. Therefore

$$
q_{\mathsf A}[r_h]
=\langle r_h,Wr_h\rangle
+e_h((1-F)r_h)-\langle r_h,[\mathsf A,F]v\rangle=o(1),
\qquad
\boxed{\|v-v_0\|_{\mathcal H_{\mathsf A}}\to0.}
\tag{27}
$$

This is a form-norm improvement for the actual derivative. It uses its actual weak frequency equation; norm closeness to a radial model would not supply (26).

Equations (24), (27) and $t-\psi=o_{\mathcal H_{\mathsf A}}(1)$ yield

$$
S_\alpha v_0=-3P_\alpha\psi+o(1).
\tag{28}
$$

Since $P_0P_\alpha\psi=0$ and $v_0$ is exactly a vacuum section, compression proves $Q_\alpha^0v_0=o(\sqrt h)$, or equivalently the second statement in (2). Its native-domain meaning is now justified by $v_0\in\mathcal H_{\mathsf A}$.

## Angular concentration of the differentiated amplitude

There is more information in the complete one-occupation part of (28). The exact CAR relation
$\{a_i,P_\alpha\}=-2i\nu H_{i\alpha}$ gives

$$
u_{i\alpha}v_0
=6i\sqrt h\,\nu H_{i\alpha}\psi+o(\sqrt h).
\tag{29}
$$

Taking its trace and antisymmetric part, with the full matrix weight unchanged, gives

$$
\sigma v_0=6i\sqrt h\,\nu\psi+o(\sqrt h),
\qquad
\mathcal A^0_{i\alpha}v_0
=-6\sqrt h\,\nu M_{i\alpha}\psi+o(\sqrt h).
\tag{30}
$$

By (6), the two leading terms cancel exactly in the completed angular operator:

$$
\boxed{
Q_\alpha^0v_0=o(\sqrt h),\qquad
\mathcal C_{i\alpha}v_0=o(\sqrt h).
}
\tag{31}
$$

The remaining term (10) is bounded by $Ch\|v_0\|$. Equations (11), (31) and the fixed annulus therefore imply

$$
\boxed{
\int j_h[\widehat v_0(r,\cdot)]\,dr=o(h),\qquad
\|\mathbf1_{[\delta h,\infty)}(J_h)\widehat v_0\|^2=o(1)
\quad(\delta>0).
}
\tag{32}
$$

Thus the angular positive system controls both the actual amplitude and its first scaled radial derivative. The nonzero leading charge energy of $v_0$ lies in the trace square of (12). In fact (30) gives
$\mathcal T v_0=-3\sqrt h\,x\nu\psi+o(\sqrt h)$,
consistent with $q_L[v_0]/h=9\|\nu\psi\|^2+o(1)$ from the actual source. No unweighted replacement of $H^{-1}$ has entered this conclusion.

## Remaining estimate

The new estimates supply a positive angular operator and native control of an actual differentiated vector. They strengthen the admissible angular amplitudes in (4): both $\psi$ and $\mathscr D\psi/\sqrt h$ lie asymptotically in its small angular-energy sector. A strict lower bound for this sector, or control of the derivative of the norm-small radial constraint, is still needed to conclude

$$
\frac1{h^2}\sum_\alpha
\|\nu_d^{-1}[Q_\alpha^0,B^0]\psi\|^2\longrightarrow0.
\tag{33}
$$

In particular $Q_\alpha^0\mathscr D\psi=o(h)$ controls one term in the derivative of the constraint. It does not by itself bound $Q_\alpha^0(B^0\psi/\nu_d)$ at the same scale. The small radial trace residual is only norm-small at scale $\sqrt h$, and applying a charge to it remains the unresolved operation. The radial profile from the preceding vacuum equation still has no supplied angular form-small error and is not substituted into (4).

The formula (15) also does not turn the full moving-frame curvature into an $O(h)$ error. Its angular kinetic term includes that curvature, the physical Gauss constraint and every unselected fermion mode. The finite $O(h)$ projected connection from the preceding theorem does not bound the complete twice-contracted curvature. Removing these terms would destroy the argument for (11).

The parallel higher-source route retains the same actual vacuum response; the new vacuum and angular interfaces here can be applied to it when their domains match. No higher-source skewness is used as a positivity assertion in this note. The present conclusions are (12), (18), (27), (31) and (32), not disappearance of the mean, a strict angular spectral gap, or a resolution of the original finite-mass point-spectrum problem.

## Provenance

The new derivations are the exact weighted completion (5)--(8), the positive angular form and its explicit Hardy expression (9)--(18), the native vacuum commutator (19)--(23), the form-norm concentration of the actual radial derivative (24)--(28), and its angular spectral concentration (29)--(32). The two existing helpers supplied the angular square completion and the native commutator calculation. All physical charge identities, the actual negative constraint branch, the original native realization and the full Fock space were retained. Accepted inputs were used without a new audit of unchanged proofs. No external source, search snippet, download, numerical research calculation, other research unit, local or linked partner derivation, additional helper, old-note edit, index edit, git action or forum action was used.

## Sixty-eighth-batch continuation

The [sixty-eighth-batch angular theorem](core-vacuum-angular-gap.md) gives actual local strong compressed equations, $\|\theta J_h\psi\|=O(h)$ with its radial source retained, and a uniform subcritical physical form gap. The [parallel Gauss theorem](core-vacuum-zero-source.md) excludes a fixed strip above the centrifugal threshold for the actual packet on its existing balanced support. Neither controls the surviving compressed commutator globally.
