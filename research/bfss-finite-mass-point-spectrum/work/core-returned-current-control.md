# Native control and surviving returned current

## Result

The physical returned Clifford multipliers from [physical reconstruction](core-covariant-physical-reconstruction.md) are uniformly bounded on the original native form space in both orientations. This closes their domain-transfer gap and determines a nonzero physical low-energy part of the complete returned current.

Use the prior notation

$$
\begin{gathered}
H=\delta^2C_G,\quad
C=\delta G,\quad K=[C,B]/h,\quad W=K\psi,\quad
R=[\mathsf A,H],\\
R_\alpha^{\rm pos}=c(E_ye_\alpha),\quad
U_{a\alpha}=s\,c(E_{A_ay}e_\alpha),\qquad
M_\alpha=C^*U_\alpha
=\frac{i}{2h}[H,R_\alpha^{\rm pos}]+iR_\alpha^{\rm pos}.
\end{gathered}
\tag{1}
$$

The new multiplier theorem is

$$
\boxed{
\|M_\alpha z\|_{\mathcal H_{\mathsf A}}
+\|M_\alpha^*z\|_{\mathcal H_{\mathsf A}}
\le C\|z\|_{\mathcal H_{\mathsf A}}
}
\tag{2}
$$

on the existing buffered cap. It uses the complete first-order commutator with $\mathsf A$ and the original form closure; no preservation of a supercharge spectral domain is assumed.

For the actual packet, retain the complete returned source

$$
\mathcal I_{\rm ret}
=\sum_\alpha C^*\left(
\frac{[Q_\alpha U_\alpha,B]}h
+iaR_\alpha^{\rm pos}U_\alpha\right),
\qquad a=3\nu_d^2.
\tag{3}
$$

Then

$$
\boxed{
\mathcal I_{\rm ret}\psi-8U\psi
=o_{\mathcal H_{\mathsf A}'}(1),\qquad
\mathbf1_{[0,e]}(\mathsf A)\mathcal I_{\rm ret}\psi
=8U\psi+o_{L^2}(1)\quad(e>0\text{ fixed}).
}
\tag{4}
$$

One complete zeroth-order contribution has an exact value:

$$
\boxed{
\mathcal I_{\rm conn}
:=-i\sum_{\alpha,j}C^*
[\Gamma_{j\alpha}(\partial_jU_\alpha),B]
=-36C^*K=-36\Phi+9R.
}
\tag{5}
$$

Consequently

$$
\boxed{
\mathcal I_{\rm conn}\psi=72U\psi+o_{L^2}(1),\qquad
\mathbf1_{[0,e]}(\mathsf A)
(\mathcal I_{\rm ret}-\mathcal I_{\rm conn})\psi
=-64U\psi+o_{L^2}(1).
}
\tag{6}
$$

The remaining expression in (6) retains all kinetic, force, potential and position terms. Their combined actual source has a nonzero low-energy norm and negative pairing with the original packet; no sign or separate norm bound is assigned to its kinetic term.

These statements prove a quantitative surviving physical current. They do not prove raw-response disappearance or a contradiction. In particular omitting the connection term would remove an actual $72U\psi$ contribution and change the required balance. These seventy-third-batch derivations are pending independent review.

## Actual input and domain

Use the original full physical Hamiltonian or its original native Dirichlet realization, with

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad
s=\sqrt{d/N},\quad \delta=hs,\quad \delta^2N=h,\\
L=-h^2\Delta+2\Phi+2U,\qquad
\mathsf A=L/h,\qquad
S_\alpha=Q_\alpha/\sqrt h.
\end{gathered}
\tag{7}
$$

The complete spin trace supplies the ambient form and the local ordinary derivative bound

$$
q_{\mathsf A}[z]=\frac1{16}\sum_\alpha\|S_\alpha z\|^2,\qquad
\|h\nabla z\|\le C\|z\|_{\mathcal H_{\mathsf A}}.
\tag{8}
$$

The actual physical packet has the accepted properties

$$
\begin{gathered}
\|\psi\|\le C,\qquad q_{\mathsf A}[\psi]=o(1),\qquad
\|B\psi\|=O(\sqrt h),\\
\|k_\alpha\|\le C,\qquad
k_\alpha=o_{\mathcal H_{\mathsf A}'}(1),\qquad
U\ge u_->0\text{ on the support}.
\end{gathered}
\tag{9}
$$

The same positive-potential cap and fixed buffer are retained. In particular $s\|\mathcal A(y)\|\le C$, $|y|\le C$, and $|\nabla U|\le C$ there. There is no new inertia cutoff.

The previous physical-reconstruction theorem gives

$$
\begin{gathered}
\|R\psi\|_{\mathcal H_{\mathsf A}}=o(1),\qquad
C^*K=\Phi-\tfrac14R,\\
8U\psi=\sum_\alpha M_\alpha k_\alpha
+\mathcal I_{\rm ret}\psi+o_{L^2}(1),\qquad
\|\mathcal I_{\rm ret}\psi\|\le C.
\end{gathered}
\tag{10}
$$

The last bound is for the complete source on the actual vector. It does not give separate estimates for every term of its differential expansion.

## Complete multiplier commutator

The multiplier $M_\alpha$ is linear in $y$, so $\Delta M_\alpha=0$. Its exact Hamiltonian commutator is

$$
\mathscr J_{M,\alpha}:=[\mathsf A,M_\alpha]
=-2\sum_j(\partial_jM_\alpha)h\partial_j
+\frac2h[\Phi,M_\alpha].
\tag{11}
$$

The scalar $U$ commutes with $M_\alpha$. The complete color-Casimir transition estimate from the previous batch says

$$
\|[H,c(v)]\|\le Ch|v|.
\tag{12}
$$

For a real momentum $p$, linearity gives

$$
\sum_j(\partial_jM_\alpha)p_j
=\frac{i}{2h}[H,c(E_pe_\alpha)]+ic(E_pe_\alpha).
\tag{13}
$$

Since $|E_pe_\alpha|\le C|p|$, its norm is at most $C|p|$. The derivative coefficients are constant. Plancherel therefore proves the full first-order estimate

$$
\left\|\sum_j(\partial_jM_\alpha)h\partial_jz\right\|
\le C\|h\nabla z\|.
\tag{14}
$$

This estimate concerns the actual gradient of one vector. It does not assert that the arbitrary coordinate-to-fiber coefficient row has bounded norm.

The multiplier $M_\alpha$ has Clifford degree at most three and bounded operator norm on the cap. The quadratic $\Phi$ has one-particle commutator frequencies bounded by $Ch$ there. The fixed-degree Fourier argument therefore gives

$$
\|[\Phi,M_\alpha]/h\|\le C\|M_\alpha\|\le C.
\tag{15}
$$

The adjoint has the same estimates. Combining (8), (11), (14), and (15) proves

$$
\boxed{
\|\mathscr J_{M,\alpha}z\|
+\|[\mathsf A,M_\alpha^*]z\|
\le C\|z\|_{\mathcal H_{\mathsf A}}.
}
\tag{16}
$$

In particular the full kinetic term of the multiplier commutator is paid, rather than replaced by a matrix norm estimate with a coordinate-dimension loss.

## Native multiplier from the block flow

A local form argument turns (16) into both orientations of (2). On the direct sum of two physical copies, define the self-adjoint multiplication block

$$
\mathbb M_\alpha=
\begin{pmatrix}
0&M_\alpha^*\\
M_\alpha&0
\end{pmatrix},
\qquad
\mathsf A_\oplus=
\begin{pmatrix}
\mathsf A&0\\
0&\mathsf A
\end{pmatrix}.
\tag{17}
$$

It is bounded on the cap, is gauge invariant, and preserves the spatial support of a vector. Its exponential preserves the original boundary trace. The exact commutator bound is

$$
\|[\mathsf A_\oplus,\mathbb M_\alpha]z\|
\le C\|z\|_{\mathcal H_{\mathsf A_\oplus}}.
\tag{18}
$$

For a compact native core vector supported in the cap, put
$z_t=e^{it\mathbb M_\alpha}z$ and
$f(t)=q_{\mathsf A_\oplus}[z_t]+\|z\|^2$.
At fixed rank this is a smooth compactly supported core calculation. Positivity of the original form and (18) yield

$$
|f'(t)|
\le C\|z\|\,f(t)^{1/2}.
\tag{19}
$$

Thus

$$
\|e^{it\mathbb M_\alpha}z\|_{\mathcal H_{\mathsf A_\oplus}}
\le
\|z\|_{\mathcal H_{\mathsf A_\oplus}}
+C|t|\,\|z\|.
\tag{20}
$$

Choose a fixed smooth compactly supported scalar function $g$ equal to the identity on an interval containing the spectrum of $\mathbb M_\alpha(y)$ throughout the cap. Its Fourier transform has an integrable first moment. The Fourier representation of $g(\mathbb M_\alpha)$ and (20) show

$$
\|\mathbb M_\alpha z\|_{\mathcal H_{\mathsf A_\oplus}}
\le C\|z\|_{\mathcal H_{\mathsf A_\oplus}}.
\tag{21}
$$

Here $g(\mathbb M_\alpha)z=\mathbb M_\alpha z$ because the vector has the stated support. Extend by the original form closure. This proves (2) simultaneously for $M_\alpha$ and $M_\alpha^*$.

Only the existing scalar buffer is needed to test a supported distribution against arbitrary physical form vectors. Multiplying that test by the buffer first and then applying (2) supplies the local adjoint bound. No second derivative of the buffer, new Dirichlet supercharge, or supercharge invariance of a spectral subspace enters this proof.

## Physical low-energy source

The adjoint bound in (2) transfers the accepted raw dual convergence:

$$
M_\alpha k_\alpha=o_{\mathcal H_{\mathsf A}'}(1).
\tag{22}
$$

Equation (10) now proves the first part of (4). Each bounded spectral projection maps the native form dual to $L^2$, with

$$
\|\mathbf1_{[0,e]}(\mathsf A)f\|
\le\sqrt{1+e}\,\|f\|_{\mathcal H_{\mathsf A}'}.
\tag{23}
$$

The scalar multiplier $U$ preserves actual form-smallness:

$$
q_{\mathsf A}[U\psi]
\le Cq_{\mathsf A}[\psi]+Ch\|\psi\|^2=o(1).
\tag{24}
$$

Hence
$\|(1-\mathbf1_{[0,e]}(\mathsf A))U\psi\|=o(1)$
for every fixed $e>0$. Equations (22)--(24) give the full low-energy conclusion in (4).

For every fixed interval $I\Subset(0,\infty)$,

$$
\|\mathbf1_I(\mathsf A)\mathcal I_{\rm ret}\psi\|=o(1).
\tag{25}
$$

This is compatible with its nonzero low-energy part. More quantitatively,

$$
\begin{gathered}
\|\mathbf1_{[0,e]}(\mathsf A)\mathcal I_{\rm ret}\psi\|
=8\|U\psi\|+o(1),\\
\operatorname{Re}\langle\psi,\mathcal I_{\rm ret}\psi\rangle
=8\langle\psi,U\psi\rangle+o(1).
\end{gathered}
\tag{26}
$$

The pairing uses the bounded actual form norm of $\psi$. Thus if
$m=\liminf\|\psi\|>0$, then

$$
\liminf\|\mathcal I_{\rm ret}\psi\|\ge8u_-m,\qquad
\liminf\operatorname{Re}\langle\psi,\mathcal I_{\rm ret}\psi\rangle
\ge8u_-m^2.
\tag{27}
$$

The current cannot be made small in the native dual on a nonzero positive-potential observation. No claim of fixed-$\mathsf A$ norm tightness for the entire current is required for (26)--(27).

## Exact connection contribution

Retain the complete product expansion of (3):

$$
\begin{aligned}
\mathcal I_{\rm ret}
=\sum_\alpha C^*\bigg(
&-i\sum_j[\Gamma_{j\alpha}U_\alpha,B]\partial_j
-i\sum_j\Gamma_{j\alpha}U_\alpha(\partial_jB)\\
&-i\sum_j[\Gamma_{j\alpha}(\partial_jU_\alpha),B]
+\frac1h[P_\alpha U_\alpha,B]
+iaR_\alpha^{\rm pos}U_\alpha
\bigg),
\end{aligned}
\tag{28}
$$

where $Q_\alpha=-ih\sum_j\Gamma_{j\alpha}\partial_j+P_\alpha$.
The operator ordering is part of the formula. In particular, this remains the ambient product before imposing a physical Gauss-reduced expression on any intermediate covariant column.

The differentiated orbit Clifford coefficient has the exact full spin trace

$$
\sum_{j,\alpha}\Gamma_{j\alpha}\partial_jU_{a\alpha}
=-36isG_a=-\frac{36i}{h}C_a.
\tag{29}
$$

For each spatial direction this is the Clifford generator identity
$\sum_{b,\beta}c(e_b\otimes e_\beta)c(A_ae_b\otimes e_\beta)=-4iG_a$;
there are nine spatial directions. Therefore the third term in (28) is

$$
\begin{aligned}
\mathcal I_{\rm conn}
&=-i\sum_aC_a\left[-\frac{36i}{h}C_a,B\right]\\
&=-36\sum_aC_aK_a
=-36C^*K
=-36\Phi+9R.
\end{aligned}
\tag{30}
$$

This is an exact multiplier identity on the full fermion space. Since $B\psi=O(\sqrt h)$ and $R\psi=o(1)$,

$$
\mathcal I_{\rm conn}\psi-72U\psi
=-36B\psi+9R\psi=o_{L^2}(1).
\tag{31}
$$

Its factor $72$ is thus an actual order-one source contribution, not a normalization artifact or a discarded frame derivative.

## Required remaining cancellation

Define the combined remaining operator, with the kinetic term included,

$$
\begin{aligned}
\mathcal I_{\rm rem}:=\mathcal I_{\rm ret}-\mathcal I_{\rm conn}
=\sum_\alpha C^*\bigg(
&-i\sum_j[\Gamma_{j\alpha}U_\alpha,B]\partial_j
-i\sum_j\Gamma_{j\alpha}U_\alpha(\partial_jB)\\
&+\frac1h[P_\alpha U_\alpha,B]
+iaR_\alpha^{\rm pos}U_\alpha
\bigg).
\end{aligned}
\tag{32}
$$

Equations (4), (24), and (31) give

$$
\begin{gathered}
\mathcal I_{\rm rem}\psi+64U\psi
=o_{\mathcal H_{\mathsf A}'}(1),\\
\mathbf1_{[0,e]}(\mathsf A)\mathcal I_{\rm rem}\psi
=-64U\psi+o_{L^2}(1),\\
\operatorname{Re}\langle\psi,\mathcal I_{\rm rem}\psi\rangle
=-64\langle\psi,U\psi\rangle+o(1).
\end{gathered}
\tag{33}
$$

The combined expression has a bounded actual $L^2$ realization because $\mathcal I_{\rm ret}\psi$ and $\mathcal I_{\rm conn}\psi$ do. If $m=\liminf\|\psi\|>0$, then

$$
\liminf\|\mathcal I_{\rm rem}\psi\|\ge64u_-m.
\tag{34}
$$

Thus the complete low-energy balance is $72U\psi-64U\psi=8U\psi$. The remaining source is not negligible and cannot have nonnegative real pairing with $\psi$ on a nonzero surviving observation.

This does not isolate the kinetic term in (32). The force, potential and position terms can contribute to the required negative pairing, and no separate smallness statement for them is established. In particular the conclusion does not justify discarding a matrix current and does not yield an exclusion theorem.

## Norm separation and charge pairing

The native multiplier theorem also separates the mandatory current from the remaining returned raw norm. Put

$$
Y_h=\sum_\alpha M_\alpha k_\alpha.
\tag{35}
$$

It is bounded in $L^2$ and tends to zero in the native dual. Since $U\psi$ has bounded native form norm,
$\langle U\psi,Y_h\rangle=o(1)$.
The actual norm identities (10), (31) therefore give

$$
\boxed{
\begin{aligned}
\|\mathcal I_{\rm ret}\psi\|^2
&=64\|U\psi\|^2+\|Y_h\|^2+o(1),\\
\|\mathcal I_{\rm rem}\psi\|^2
&=4096\|U\psi\|^2+\|Y_h\|^2+o(1).
\end{aligned}
}
\tag{36}
$$

These statements do not presume norm disappearance of $Y_h$. Any nonzero returned raw norm adds to the required current norm; it cannot cancel the low-energy contribution in norm.

There is also a direct full-charge interpretation of the positive pairing in (26). Define the covariant differential column

$$
T_{a\alpha}=[Q_\alpha,C_a].
\tag{37}
$$

Because $C Q_\alpha\psi=o(\sqrt h)$ and
$Q_\alpha(C\psi)=O(\sqrt h)$, the complete trace gives

$$
q_{\mathsf A}[C\psi]
=\frac1{16h}\sum_{a,\alpha}\|T_{a\alpha}\psi\|^2+o(1).
\tag{38}
$$

With $P_\alpha=c(\mathcal B_\alpha)$ and the same real skew color generator $A_a$ as in (1), the full differential coefficient is

$$
T_{a\alpha}
=\delta h\sum_jc((A_a\otimes I)E_je_\alpha)\partial_j
+i\delta c((A_a\otimes I)\mathcal B_\alpha).
\tag{39}
$$

Thus the known actual covariant Ward energy and (26) give

$$
\operatorname{Re}\langle\psi,\mathcal I_{\rm ret}\psi\rangle
=\frac1{8h}\sum_{a,\alpha}\|T_{a\alpha}\psi\|^2+o(1)
=2q_{\mathsf A}[C\psi]+o(1).
\tag{40}
$$

Moving a charge through the constant row $C^*$ is legitimate here. For example the term paired as
$\langle C\psi,Q_\alpha V_\alpha\psi\rangle$
becomes
$\langle C Q_\alpha\psi+T_\alpha\psi,V_\alpha\psi\rangle$,
and the first part is small using
$\|V_\alpha\|_{\rm col}=O(h^{-1/2})$.
The second part survives. Regrouping it with the complete
$C^*\mathcal K_\alpha^\perp U_\alpha$ term returns the same Ward balance; it does not cancel the current.

Equation (40) retains the kinetic, potential and cross terms inside the full square (39). It is a useful positive representation of the complete pairing, but it is not a stronger exclusion inequality than the accepted $q_{\mathsf A}[C\psi]=4\langle\psi,U\psi\rangle+o(1)$.

## Remaining step and provenance

The native row obstruction for the particular returned Clifford multiplier $M_\alpha$ is now removed. What survives is a concrete, quantitatively nonzero physical current with a known low-energy component. An absorption argument would have to control the complete remainder (32) sharply enough to conflict with its forced negative pairing (33), or derive additional restrictions on the original packet. The current cannot simply be assigned zero by transferring the raw fixed-band escape.

The original inverse-inertia phase curvature and raw-response norm tightness remain unresolved. The present result is unweighted and does not silently extend its Casimir mechanism to moving inertia coefficients.

The new derivations are the full commutator estimate (11)--(16), local block-flow proof (17)--(21), low-energy returned-source theorem (22)--(27), exact connection and remainder balance (28)--(34), and norm separation (35)--(36). Equations (37)--(40) record the scope of the targeted charge-pairing attempt. They use the accepted actual source and Casimir transition of [physical reconstruction](core-covariant-physical-reconstruction.md). One targeted helper independently developed the multiplier commutator, evaluated (29)--(30), and checked the complete charge pairing. All fermions, the complete Gauss relation, original native domain, and complete kinetic current are retained. No external source, forum, partner, other research unit, shared status edit, or git action was used.
