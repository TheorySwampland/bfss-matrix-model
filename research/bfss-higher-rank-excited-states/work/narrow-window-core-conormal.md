# Narrow-window core conormal

Date: 2026-10-14. Status: a new smooth spectral-window construction for the actual compact-core BFSS quasimodes. It gives superalgebraically small complete conormal and outgoing radiation in a shrinking-window exact matching chart, together with an approximate Hermitian null vector of defect $o(h)$. The argument uses finite propagation for the auxiliary wave equation and the nonnegative physical form. It gives no exact matching kernel, Hermitian crossing, or positive eigenvalue. The deduction awaits independent review.

Batch 033 continuation: the [conormal-adapted finite chart](conormal-adapted-core-matching.md) retains the complete interior-window conormal range and makes radiation exactly zero on every pure core coordinate throughout a fixed neighboring-energy chart. Thus the positive-singular-value projection estimate below is unnecessary for this vector after that change of chart. The new [polynomial-time core rate](polynomial-time-core-quasimode.md) supplies conservative defect $O(h^{1+\epsilon})$ and window $w=h^{1+\epsilon/2}$, for fixed $\epsilon<1/8$.

The unit [ENTRY.md](../ENTRY.md) was read in full. The input is the actual compactly supported fixed-sector quasimode from [core quasimode matching](core-quasimode-matching.md), the distant interface of [finite core radiation matrix](finite-core-radiation-matrix.md), and its existing physical trace normalization. This note improves the loss $O(\delta_h/w_h)$ in that note's sharp-projection conormal estimate by smoothing inside the same retained spectral window.

## Result

Work after the exact core dilation, in the fixed ordinary sector and conjugation sign of the compact-core construction:

$$
P_h=-\frac{h^2}{2}\Delta+V_4+hV_F,
\qquad E=h^{-4/3},
\qquad \|u_h\|=1,
\qquad \delta_h=\|(P_h-1)u_h\|=o(h).
\tag{1}
$$

The support of $u_h$ is contained in one fixed compact core. Choose the exact matching interface sufficiently far out that its bounded interior contains $B_{4c/h}$ for one fixed $c>0$. This is an admissible choice of the established matching chart: its interface may always be enlarged. In physical coordinates this only additionally requires an inscribed radius $4cE$. The existing sufficient exterior radius of order $(1+E)^6$ in [high-energy radiation scale](high-energy-radiation-scale.md) already exceeds this requirement. No assumption that its exterior inverse is valid at radius exactly $E$ is made.

Let $P_{h,D}$ be the actual interior Dirichlet operator and let

$$
Z_h=\mathbf 1_{[1-w_h,1+w_h]}(P_{h,D})\mathscr H_{\rm int},
\qquad 0<w_h\le\frac12,
\qquad 2\delta_h<w_h.
\tag{2}
$$

There is $a_h\in Z_h$ such that, for every integer $N\ge1$,

$$
\boxed{\begin{aligned}
\|a_h\|^2&\ge 1-4\delta_h^2/w_h^2,\\
\|(P_{h,D}-1)a_h\|&\le\delta_h,\\
\|C_{Z_h}^*a_h\|_{\beta_h^*}
&\le\epsilon_{N,h},
\qquad \epsilon_{N,h}=C_N\left(1+\frac{w_h}{h^2}\right)^{-N}.
\end{aligned}}
\tag{3}
$$

Here $C_{Z_h}^*$ is the complete interface conormal, including all boundary modes. The norm $\beta_h$ is the actual physical energy trace norm from the earlier matching note. The constants $C_N$ are independent of the interface's further enlargement and of $w_h\in(0,1/2]$.

There is a sufficiently large finite exact boundary reduction retaining all of $Z_h$, in the induced $\beta_h\oplus L^2(Z_h)$ norm, whose optical form is

$$
M_h^{[w_h]}=A_h^{[w_h]}-i(T_h^{[w_h]})^*T_h^{[w_h]}.
$$

For the normalized retained vector $x_h=(0,a_h)/\|a_h\|$, it obeys

$$
\boxed{\begin{aligned}
\|M_h^{[w_h]}x_h\|,\quad
\|A_h^{[w_h]}x_h\|
&\le\frac{\delta_h+2\epsilon_{N,h}}
{\sqrt{1-4\delta_h^2/w_h^2}},\\
\|T_h^{[w_h]}x_h\|
&\le\frac{\sqrt2\epsilon_{N,h}}
{\sqrt{1-4\delta_h^2/w_h^2}}.
\end{aligned}}
\tag{4}
$$

Unlike an estimate for a general approximate null vector of $A-iT^*T$, (4) does not require an independent bound on $\|T\|$. Its stronger conclusion uses the particular vector's exactly zero raw boundary coordinate and its small complete conormal.

In particular, $w_h=h$ gives

$$
\|M_h^{[h]}x_h\|,\ \|A_h^{[h]}x_h\|
\le(1+o(1))\delta_h+O(h^\infty)=o(h),
\qquad
\|T_h^{[h]}x_h\|=O(h^\infty).
\tag{5}
$$

Thus an actual shrinking scaled window retains an approximate Hermitian null vector with superalgebraically small radiation. The earlier sharp-projection estimate gave only $o(1)$ for the matching defect at $w_h\asymp h$.

## Smooth spectral filter

Choose once and for all a real function $\chi\in C_c^\infty((-1,1))$ with $0\le\chi\le1$ and $\chi=1$ on $[-1/2,1/2]$. Define

$$
a_h=\chi\left(\frac{P_{h,D}-1}{w_h}\right)u_h.
\tag{6}
$$

The original compact vector is in $D(P_{h,D})$ and has the same residual there. Spectral calculus immediately gives

$$
a_h\in Z_h,
\qquad
\|u_h-a_h\|\le2\delta_h/w_h,
\qquad
\|a_h\|^2\ge1-4\delta_h^2/w_h^2,
\qquad
\|(P_{h,D}-1)a_h\|\le\delta_h.
\tag{7}
$$

The norm estimate uses the spectral mass in $|\lambda-1|\le w_h/2$, where the filter is exactly one. The filter and the invariant interface preserve all imposed symmetries. Since $Z_h$ is finite-dimensional, $a_h$ is a finite sum of smooth actual Dirichlet eigenfunctions; no approximate interior spectral operator enters.

## Auxiliary wave propagation

The physical Dirichlet operator is nonnegative. Its auxiliary wave equation

$$
\partial_t^2v+P_{h,D}v=0
\tag{8}
$$

has Euclidean propagation speed $h/\sqrt2$. This is a property of the principal differential term, not of the Schrödinger evolution. The smooth matrix multiplication potential changes no wave characteristic. A local energy argument on the bounded Dirichlet domain proves finite propagation, with a lower-order shift if needed there; no uniform bound for that shift is needed to obtain the exact support statement. Restriction to the physical invariant sector commutes with this evolution. On that sector nonnegativity also gives $\|\cos(t\sqrt{P_{h,D}})\|\le1$.

For fixed $k\ge0$, put

$$
g_{k,w}(s)=s^{2k}\chi\left(\frac{s^2-1}{w}\right).
\tag{9}
$$

This is an even smooth function supported in two intervals of length $O(w)$ near $s=\pm1$. Rescaling each interval and integrating its Fourier transform by parts gives, uniformly for $0<w\le1/2$,

$$
|\widehat g_{k,w}(t)|\le C_{k,N}w(1+w|t|)^{-N-1},
\qquad
\int_{|t|\ge L}|\widehat g_{k,w}(t)|\,dt
\le C_{k,N}(1+wL)^{-N}.
\tag{10}
$$

The cosine functional calculus expresses $P_{h,D}^ka_h$ as the integral of $\cos(t\sqrt{P_{h,D}})u_h$ against this Fourier transform. If a bounded multiplication cutoff $\zeta$ has support at distance at least $d$ from $\operatorname{supp}u_h$, the part with $|t|<\sqrt2d/h$ vanishes exactly. Hence

$$
\boxed{
\|\zeta P_{h,D}^ka_h\|
\le C_{k,N}\|\zeta\|_\infty
\left(1+\frac{wd}{h}\right)^{-N}.
}
\tag{11}
$$

This estimate has no elliptic or trace constant at the distant interface. In particular, in the entire region $|x|\ge c/(2h)$, the cases $k=0,1$ have upper bound $C_N(1+w_h/h^2)^{-N}$. Dirichlet reflections cannot reach that region earlier than the direct propagation distance.

## Conormal estimate

Choose a smooth invariant radial multiplier $\rho_h$ which vanishes for $|x|\le c/h$ and equals one for $|x|\ge2c/h$. Its first two derivatives are $O(h)$ and $O(h^2)$. It equals one near the whole matching interface, even if that interface is much farther away.

Write $\mathcal V_h$ for the global physical form space with norm

$$
\|v\|_{\mathcal V_h}^2=q_{P_h}[v]+\|v\|^2.
\tag{12}
$$

Dirichlet vectors below are extended by zero; they belong to this global form space. The exact IMS identity and (11) give

$$
q_{P_h}[\rho_ha_h]
=\operatorname{Re}\langle\rho_ha_h,\rho_hP_{h,D}a_h\rangle
+\frac{h^2}{2}\|a_h\nabla\rho_h\|^2,
\qquad
\|\rho_ha_h\|_{\mathcal V_h}\le\epsilon_{N,h}.
\tag{13}
$$

The nonnegativity used in (13) is the physical global form's nonnegativity. No free-boundary interior form is assumed positive.

To control the operator commutator, take an invariant cutoff $\eta_h$ equal to one around $\operatorname{supp}\nabla\rho_h$, supported in $c/(2h)\le|x|\le3c/h$, with derivative $O(h)$. The same IMS argument bounds $q_{P_h}[\eta_ha_h]+\|\eta_ha_h\|^2$ by $\epsilon_{N,h}^2$. On this annulus $V_4\ge0$ and the linear fermion term satisfies $hV_F\ge-CI$, uniformly in $h$. Consequently

$$
\|h\nabla a_h\|_{L^2(\operatorname{supp}\nabla\rho_h)}
\le\epsilon_{N,h}.
\tag{14}
$$

Here and below $C_N$ may increase. Since

$$
[P_h,\rho_h]
=-h^2\nabla\rho_h\cdot\nabla
-\frac{h^2}{2}\Delta\rho_h,
$$

equations (11) and (14) give

$$
\|P_{h,D}(\rho_ha_h)\|
\le\epsilon_{N,h}.
\tag{15}
$$

Define the physical trace norm exactly as in the window matching construction:

$$
\beta_h(b)=\inf\left\{
\|e_b\|_{\mathcal V_h}:
\operatorname{tr}_\Sigma e_b=b,
\quad P_{Z_h}(e_b)_{\rm int}=0
\right\}.
\tag{16}
$$

The conormal of $a_h$ is that of $\rho_ha_h$, because their difference vanishes near the interface. Green's identity therefore gives, up to the common orientation convention,

$$
\langle b,C_{Z_h}^*a_h\rangle
=q_{P_h}(e_b,\rho_ha_h)
-\langle(e_b)_{\rm int},P_{h,D}(\rho_ha_h)\rangle.
\tag{17}
$$

Cauchy–Schwarz in the nonnegative global form, (13), and (15) imply

$$
|\langle b,C_{Z_h}^*a_h\rangle|
\le\beta_h(b)\epsilon_{N,h}.
\tag{18}
$$

In fact the estimate holds for every physical extension, so imposing its orthogonality to $Z_h$ causes no additional constant. This proves (3). The proof estimates a genuine conormal through the localized operator graph norm; it does not infer control of a normal derivative from a small $L^2$ tail alone.

## Exact finite reduction

Represent the augmented matching operator in $\mathscr B_h\oplus Z_h$, where $\mathscr B_h=(H^{1/2}(\Sigma),\beta_h)$, using the trace Riesz map. The established construction gives

$$
\mathbf M=
\begin{pmatrix}I_{\mathscr B_h}&0\\0&0_{Z_h}\end{pmatrix}
+\mathcal K,
\qquad \mathcal K\text{ compact},
\qquad \mathbf M=\mathbf H-i\mathbf R^*\mathbf R,
\tag{19}
$$

where $\mathbf R$ acts only on the boundary coordinate. Choose a finite orthogonal projection $\Pi$ retaining all of $Z_h$, and set $Q=1-\Pi$. Compactness permits all three bounds

$$
\|Q\mathcal KQ\|\le\frac12,
\qquad
\|\Pi\mathcal KQ\|\le\frac12,
\qquad
\|Q\mathcal K\Pi\|\le\frac12.
\tag{20}
$$

Then $D=Q\mathbf MQ$ is invertible with $\|D^{-1}\|\le2$, and

$$
M=\Pi\mathbf M\Pi
-\Pi\mathbf MQD^{-1}Q\mathbf M\Pi
\tag{21}
$$

is the finite exact outgoing reduction. The extra third bound in (20), which is available by the same compactness, lets the adjoint reduction be estimated with the same constants.

For the unnormalized retained vector $x=(0,a_h)$, write

$$
r=\mathbf Mx
=\begin{pmatrix}
R_{\beta_h}^{-1}C_{Z_h}^*a_h\\
(P_{h,D}-1)a_h
\end{pmatrix},
\qquad d=Qr.
\tag{22}
$$

Thus $\|r\|\le\delta_h+\epsilon_{N,h}$ and $\|d\|\le\epsilon_{N,h}$. The high correction has norm at most $2\epsilon_{N,h}$. Equation (20) gives

$$
\|Mx\|\le\delta_h+2\epsilon_{N,h}.
\tag{23}
$$

Because $x$ has zero raw boundary coordinate, $\mathbf R x=0$, and therefore $\mathbf M^*x=\mathbf Mx=r$. Apply the same argument to the adjoint Schur complement, using the third bound in (20). It yields

$$
\|M^*x\|\le\delta_h+2\epsilon_{N,h},
\qquad
\|\operatorname{Re}M\,x\|\le\delta_h+2\epsilon_{N,h}.
\tag{24}
$$

For the stronger radiation estimate, $\langle x,\mathbf Mx\rangle=\langle a_h,(P_{h,D}-1)a_h\rangle$ is real. Using $\mathbf M^*x=\mathbf Mx$ again, (21) gives the exact scalar identity

$$
\langle x,Mx\rangle
=\langle x,\mathbf Mx\rangle-\langle d,D^{-1}d\rangle.
\tag{25}
$$

The optical identity and $\|D^{-1}\|\le2$ imply

$$
\|Tx\|^2
=\operatorname{Im}\langle d,D^{-1}d\rangle
\le2\|d\|^2
\le2\epsilon_{N,h}^2.
\tag{26}
$$

Dividing (23), (24), and (26) by the norm lower bound in (7) proves (4). The finite boundary cutoff and its dimension can depend on $h$ and $w_h$. No uniform comparison to a prescribed original finite chart follows.

## Narrower window and physical scale

The window can shrink faster than $h$ while retaining the same conclusions. For example set

$$
w_h=h\max\left\{\sqrt{\delta_h/h},h^{1/2}\right\}.
\tag{27}
$$

Then $w_h=o(h)$, $\delta_h/w_h\to0$, and $w_h/h^2\ge h^{-1/2}$. Equations (3)–(4) consequently still give Hermitian and matching defects at most $(1+o(1))\delta_h+O(h^\infty)$ and radiation $O(h^\infty)$. No rate beyond the already proved $\delta_h=o(h)$ is assumed.

For $w_h=h$, the original interior spectral window is

$$
[E-E^{1/4},E+E^{1/4}].
\tag{28}
$$

The adaptive choice (27) narrows its half-width to $Ew_h=o(E^{1/4})$. Neither statement bounds the number of actual interior modes in that window. The original Hamiltonian's residual remains

$$
\|(H_3-E)\widetilde u_h\|=E\delta_h=o(E^{1/4}),
\tag{29}
$$

which need not tend to zero absolutely.

All matrix estimates here use the scaled energy-one matching form. In original coordinates its physical extension norm is $\bigl(E^{-1}q_{H_3}[e]+\|e\|^2\bigr)^{1/2}$, after the unitary dilation and its induced trace identification. The matrix represents the matching form divided by $E$. This specifies the normalization; its singular values are not silently those of an unnormalized physical-energy chart. Restoring a fixed power of $E$ preserves the superalgebraic conormal and radiation conclusion, but does not improve (29).

The exact high lift has boundary norm $O(h^\infty)$ for either (5) or (27). The regular interior Poisson map on the spectral complement has norm $O(1+w_h^{-1})$ in the same physical trace norm, as established in the earlier window construction. Hence its reconstructed interior field differs from $a_h$ by $O(h^\infty)$ for these choices. Equation (7) then shows that the normalized reconstruction has core mass tending to one. No global $L^2$ claim is made for its outgoing exterior field.

## Remaining obstruction

The result produces a nearly radiation-free approximate vector for the actual Hermitian matching matrix in a specified enlarged chart. In particular, that Hermitian matrix has an eigenvalue within $o(h)$ of zero. It does not put any vector in its exact kernel or force an eigenvalue to cross zero as the physical energy changes.

The conormal in (3) is small, not asserted to vanish. Also, $a_h$ combines different interior energies. Cauchy uniqueness for the conormal of one exact Dirichlet pole space does not turn this narrow-window combination into an actual pole vector. The exact-pole constraint and residual boundary matrix in [stationary core spectral response](stationary-core-spectral-response.md) still apply only at that specified pole energy. Passing from (4) to the exact joint kernel remains a separate stationary spectral problem.

There is no hidden division by a vanishing window projection: (7) and $\delta_h/w_h\to0$ give $\|a_h\|\to1$. There can still be a vanishing radiation gap. If $N_h=\ker T_h^{[w_h]}$ and $\sigma_{+,h}$ is the smallest positive singular value of $T_h^{[w_h]}$, then the useful projection estimate is

$$
\operatorname{dist}(x_h,N_h)
\le\frac{\|T_h^{[w_h]}x_h\|}{\sigma_{+,h}}.
\tag{30}
$$

No high-energy lower bound for $\sigma_{+,h}$ has been established. Thus even superalgebraically small radiation does not supply controlled projection onto the exact radiation-free space. A derivative identity there also needs quantitative control of its energy variation and of the remaining full matching equation; a frozen-space derivative alone does not supply those controls.

The actual nonnegative core–lead model in the earlier [no-crossing example](core-quasimode-matching.md#no-crossing-model) makes the last distinction particularly sharp. In its physical trace normalization,

$$
\widetilde A_L(e)=
\begin{pmatrix}1-e&\gamma_L^{-1/2}\\\gamma_L^{-1/2}&0\end{pmatrix},
\qquad \gamma_L=L\sqrt{\kappa+1},
\qquad \widetilde T_L(e)(1,0)=0.
\tag{31}
$$

At $e=1$, the unit vector $(1,0)$ has Hermitian defect $\gamma_L^{-1/2}$. Taking $L=\exp(1/h)$ makes that defect $O(h^\infty)$ while its radiation is exactly zero. Nevertheless $\det\widetilde A_L(e)=-\gamma_L^{-1}\ne0$ at every continuum energy $e>\kappa$. This is a varying auxiliary model, not BFSS, but it rules out inferring a Hermitian crossing from the qualitative strength of (4) alone. Uniform additional control of the full stationary coupling is required.
