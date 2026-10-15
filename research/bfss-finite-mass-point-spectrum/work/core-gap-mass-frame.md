# Core-gap mass frame

The actual compact-annular high-frequency observation admits a linear contraction into a direct integral of physical canonical two-block spaces. Its output retains the observed squared norm up to a vanishing error and has canonical energy at the original mass scale. A further canonical spectral projection gives a strict total mass window, with an explicit capture bound. The frequency threshold can also tend to zero along a sufficiently slow sequence.

The argument assembles the accepted genuine-gap scalar frame and force observation with the filtered component theorem of [Core-gap combined return](core-gap-combined-return.md). The new points are a uniform leading energy constant, simultaneous support and physical-space bookkeeping, square-summed capture, the strict canonical mass-window map, and a diagonal shrinking-gap range. A nonzero high-frequency observed norm is a hypothesis for nonzero output. The direct-integral output gives neither a point-spectrum atom nor a spectral count.

These are fifty-fifth-batch results. The original positive point-spectrum question remains open. Accepted component proofs are used at their stated scope and are not independently re-audited here.

## Setting

Use the exact scales

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,
\qquad \lambda=hs,\qquad m_N=hN^{-4/3}.
\tag{1}
$$

Thus $m_N\asymp h^{5/3}$ is the original mass-energy scale. Fix an arbitrary finite query constant $\Lambda>0$ and write

$$
\Pi_N=1_{[0,\Lambda m_N]}(L_N).
\tag{2}
$$

Here $L_N$ is the full physical Hamiltonian, or its accepted native full Dirichlet realization. Fix a real annular cutoff $0\le\chi_{\rm ann}\le1$, supported in $x_-\le |y|\le x_+$, with $x_->0$. In the Dirichlet case its support is strictly inside the domain. The annulus and its cutoffs are held fixed throughout.

For $\omega=y/|y|$, put

$$
\mu(\omega)=\left\|\sum_i\operatorname{ad}_{\omega_i}\otimes\gamma^i\right\|,
\qquad H_\nu=\alpha(\mu/\nu),\qquad
\mathcal O_{\nu,N}=H_\nu\chi_{\rm ann}\Pi_N,
\tag{3}
$$

using the accepted high-pass function, whose nonzero support is in $\mu\ge\nu$. Initially $\nu>0$ is fixed and $2/s\le\nu\le6$. Constants denoted $C_\nu$ may depend on the annulus, its cutoffs, the fixed frequency threshold and the resulting fixed channel parameters. They do not depend on $N$, the continuous threshold, the signed axis, or the active peeled rank. Where the query constant affects a rank threshold or an exponentially small observation error, that dependence is also allowed. A final section gives a common slowly shrinking choice of $\nu$.

## Scalar observation

The accepted [frequency frame](core-frequency-block.md) uses eighteen signed axes $c=(e,\sigma)$, thresholds

$$
I_\nu=[\nu/144,\nu/72],\qquad
\delta_\nu=c_*\nu^3,
\tag{4}
$$

and nonnegative scalar functions $f_{ct}$ with

$$
\sum_c\int_{I_\nu}f_{ct}^2\,dt\le1,
\qquad
\sum_c\int_{I_\nu}f_{ct}^2\,dt=1\quad\text{on }\mu\ge\nu,
\qquad
\sum_c\int_{I_\nu}|\nabla_y f_{ct}|^2\,dt
\le C|y|^{-2}\nu^{-6}.
\tag{5}
$$

On its support the projection $P_{ct}=1_{[t,\infty)}(\sigma\omega_e)$ has positive proper rank

$$
1\le k\le K(\nu):=C\nu^{-2},
\qquad \ell=N-k,
\qquad g_\nu\ge c\nu^3
\tag{6}
$$

and a genuine Cartesian component gap at least $g_\nu$. For sufficiently large $N$ we take $K(\nu)<N/2$. Rank refinement is harmless: write $f_{ctk}=f_{ct}1_{\{\operatorname{rank}P_{ct}=k\}}$. Rank is locally constant on the gap patch, and $f_{ct}$ vanishes on a whole neighborhood of gap closure. The refined functions extend by zero with the same first-derivative estimate. In particular rank refinement introduces no additional IMS term.

Let $D_{ct}$ be the angular off-block norm in that frame. The accepted [force observation](core-gap-force-observation.md), applied to the same threshold $t|y|$, permits

$$
r_{\nu,N}=C g_\nu^{-2}s^{-3/2},\qquad
\widetilde B_{ct}=\beta\bigl(|y|D_{ct}/r_{\nu,N}\bigr),
\qquad
Z_{ctk}=\widetilde B_{ct}f_{ctk}H_\nu\chi_{\rm ann}.
\tag{7}
$$

Here $\beta=1$ below one and zero above two. The condition is $g_\nu\ge Cs^{-1/2}$. The scalar derivatives of $\widetilde B$ are supported in the accepted forbidden region; their polynomial costs are absorbed by $C\exp(-cN/g_\nu)$. The coefficient of the force width in (7) is part of the $\nu$-dependent channel data.

Use the measure $\sum_c\sum_k dt$ on labels $\zeta=(c,t,k)$ and define

$$
\mathcal Z_{\nu,N}u=(Z_\zeta u)_\zeta,
\qquad R_{\nu,N}=\|\mathcal Z_{\nu,N}\Pi_N\|\le1.
\tag{8}
$$

For $u=\Pi_N\psi$, put

$$
M_\nu(u)=\int\|Z_\zeta u\|^2\,d\zeta,
\qquad
Q_\nu(u)=\int q_{L_N}[Z_\zeta u]\,d\zeta.
\tag{9}
$$

The frame theorem gives

$$
\begin{aligned}
0\le\|H_\nu\chi_{\rm ann}u\|^2-M_\nu(u)
&\le e_{\nu,N}\|\psi\|^2,\\
Q_\nu(u)
&\le\left(\Lambda m_NR_{\nu,N}^2
 +Ch^2(1+\nu^{-6})+e_{\nu,N}\right)\|\psi\|^2,
\end{aligned}
\tag{10}
$$

where $e_{\nu,N}\le C\exp(-cN/g_\nu)$ with the accepted fixed-annulus force constants. One can enlarge this error below to include the component cut-section tails; for every fixed $\nu$ these remain smaller than every power of $h$.

For clarity, the exact scalar IMS spectral pairing is

$$
\operatorname{Re}\langle\mathcal Z_{\nu,N}u,
\mathcal Z_{\nu,N}L_Nu\rangle
\le\Lambda m_NR_{\nu,N}^2\|\psi\|^2.
\tag{11}
$$

It is not replaced by $\Lambda m_NM_\nu(u)$. This distinction is necessary for a whole spectral packet. Equations (5) and (10) already integrate all thresholds and sum all ranks. Multiplying the resulting estimates by the number of labels would count the frame a second time.

## Support and physical target

Each nonzero channel in (7) has the exact binary slice of the accepted construction. Denote its density-corrected unitary by $U_\zeta$. In slice coordinates write $y=b+z$, with $z_e=0$, $|z|\le2r_{\nu,N}$ and $|b|\le x_+$. Ordering the two blocks according to the selected signed component gives

$$
\Delta_{e,\sigma,k}(b)
=\lambda_{\min}(\sigma b_e^{(k)})
 -\lambda_{\max}(\sigma b_e^{(\ell)})\ge g_\nu.
\tag{12}
$$

The moving threshold $t|y|$ chooses this ordered gap but need not become a coordinate of the slow target. Only the uniform separation in (12) is required by the component theorem.

Choose a residual-gauge-invariant scalar cutoff $\chi_{c,k}^{\rm slow}(b)$ equal to one on
$\{|b|\le x_+,\Delta_{e,\sigma,k}\ge g_\nu\}$, supported in
$\{|b|<B_1,\Delta_{e,\sigma,k}>g_\nu/2\}$, and satisfying

$$
0\le\chi_{c,k}^{\rm slow}\le1,
\qquad |\nabla\chi_{c,k}^{\rm slow}|
\le C(B_1-x_+)^{-1}+Cg_\nu^{-1},
\tag{13}
$$

where $B_1>x_+$ is fixed. Radial and gap cutoffs give this construction: the extreme eigenvalues in (12) are uniformly Lipschitz in the Hilbert--Schmidt norm. Lipschitz cutoffs suffice in the physical form domain; invariant smooth approximation yields the same first-derivative estimate if desired. No higher derivative of this cutoff is needed by the accepted filtered theorem.

The normalized cut fast section $J_{\zeta,R}$ is defined on a larger slow buffer, for example $|b|<2B_1$ and $\Delta_{e,\sigma,k}>g_\nu/4$, and with a larger fixed multiple of the force width. These fixed buffer parameters are uniform over $t$ and over $k\le K(\nu)$. The accepted center-homotopy phase construction applies on the ordered-gap set. Its constants may depend on $\nu$. All derivatives of the fast cutoff, the density, and the vacuum section belong to the accepted component estimates. We do not add a new fast cutoff after those estimates.

Fix a suitable real unit spinor $v_c$ for each of the finitely many signed axes, as in the accepted selected-charge construction. It can be kept fixed while $t$ and $k$ vary. The fast line $J_{\zeta,R}$ can depend on $v_c$; there is no claim of a common fast ground line for all sixteen charges on a noncommuting background.

The exact slice retains the original physical Gauss law as $K_0$ equivariance in the complete slow, fast and fermion variables, with $K_0=S(U(k)\times U(\ell))$. The fast section is equivariant and carries the neutral residual representation. Hence

$$
u_\zeta=U_\zeta Z_\zeta u,
\qquad \eta_\zeta=J_{\zeta,R}^*u_\zeta,
\qquad \chi_{c,k}^{\rm slow}\eta_\zeta=\eta_\zeta
\tag{14}
$$

is an ordinary physical canonical slow coefficient. Its target consists of the $SU(k)$ and $SU(\ell)$ internal physical spaces, the nine-dimensional relative center and all their fermions. The original fast-valued vector $u_\zeta$ has not been subjected to separate child singlet conditions. Those follow for the scalar coefficient from equivariance of the selected vacuum.

Let $H^{\rm can}_{k,\ell;N}\ge0$ be the global self-adjoint canonical slow Hamiltonian on this physical space. Its global physical charges satisfy, for each real unit $v$,

$$
(S_v^{\rm can})^2=H^{\rm can}_{k,\ell;N},
\qquad
|S_v^{\rm can}|=(H^{\rm can}_{k,\ell;N})^{1/2},
\tag{15}
$$

Here the operator domains matter. On the common core $[C_c^\infty(\mathfrak k_0^9)\otimes F_{\mathfrak k_0}]^{K_0}$ the supersymmetry gauge term vanishes, so $\langle S_v\phi,S_v\psi\rangle$ is the same canonical form for every real unit $v$. Each global charge is essentially self-adjoint on this core. Its constant kinetic symbol obeys $\sigma_v(\xi)^2=(h^2/2)|\xi|^2I$, and its other coefficient is a Hermitian matrix polynomial. At each fixed rank a deficiency vector has local $H^1$ regularity by this elliptic symbol. Testing its deficiency equation against invariant radial cutoffs $\vartheta_R$, with $\|[S_v,\vartheta_R]\|\le Ch/R$, bounds $\|\vartheta_Ru\|^2$ by $ChR^{-1}\|u\|^2$ and eliminates both deficiency spaces as $R\to\infty$. Compact-group averaging preserves the core and the estimate.

The graph-norm closure is therefore the closure of the same canonical form for every $v$. Compact physical child cores and the compact free-center core give a form core for their nonnegative tensor sum. Uniqueness of the operator associated to this closed form proves (15), including $\operatorname{Dom}S_v=\operatorname{Dom}(H^{\rm can}_{k,\ell;N})^{1/2}$ and $\operatorname{Dom}S_v^2=\operatorname{Dom}H^{\rm can}_{k,\ell;N}$. This global argument introduces no self-adjoint first-order Dirichlet charge on the gap patch and changes no actual complementary minimal domain. Consequently

$$
1_{[-b_\nu\sqrt h,b_\nu\sqrt h]}(S_{v_c}^{\rm can})
=1_{[0,b_\nu^2h]}(H^{\rm can}_{k,\ell;N})
 =:E_{\nu,k,N}.
\tag{16}
$$

The positive number $b_\nu$ is the uniform low-window constant in the component theorem for the chosen channel bounds. The projection (16) is independent of the selected spinor. The extracted coefficient and its fast embedding still depend on that choice.

The field over $\zeta$ is measurable. The spectral projection $P_{ct}(y)$ is jointly Borel and smooth on each gap patch. Exact slice unitaries and equivariant sections may be taken as a measurable field, or formulated intrinsically as a bundle field. A measurable orthonormal frame used to identify fibers is only a Hilbert-space identification; it supplies no new differential gauge. The derivatives are those of the accepted exact slice and connection. Thus no additional atlas partition or IMS cost is required. After the finite spatial rotation, the canonical target Hamiltonian depends on $k,N$, not on $t$.

## Uniform component energy

We first sharpen the parameter bookkeeping of the accepted filtered theorem. This step is needed before allowing $\nu$ to decrease. Write

$$
Q_\zeta=q_{L_N}[Z_\zeta u],\qquad M_\zeta=\|Z_\zeta u\|^2,
\qquad \delta=\sqrt h/s,\qquad \rho=\sqrt h/s^{3/2}.
\tag{17}
$$

Let $S_0$ be the accepted actual Schur charge and $S=S_{v_c}^{\rm can}$. The accepted reconstruction and full-core graph estimate have, uniformly in labels, the form

$$
\|S_0\eta_\zeta\|\le\sqrt{1+A_\nu/s}\,\sqrt{Q_\zeta},
\qquad
\|(S_0-S)f\|\le(A_\nu/s)\|Sf\|+A_\nu\delta\|f\|.
\tag{18}
$$

Here $A_\nu<\infty$ can include the reciprocal window constant and all fixed buffer constants. Thus

$$
\|S\eta_\zeta\|
\le\frac{\sqrt{1+A_\nu/s}}{1-A_\nu/s}\sqrt{Q_\zeta}
 +\frac{A_\nu\delta}{1-A_\nu/s}\sqrt{M_\zeta}.
\tag{19}
$$

The first coefficient tends to one for each fixed $\nu$. Retaining it avoids an unspecified $C_\nu$ multiplying the physical energy.

Set $\Omega_\zeta=\chi_{c,k}^{\rm slow}E_{\nu,k,N}$. The accepted actual double-window comparison, positive metric and low-source reciprocity give

$$
\begin{aligned}
\|[S,\chi_{c,k}^{\rm slow}]\|&\le A_\nu h,
&\|(S_0-S)\Omega_\zeta\|&\le A_\nu\delta,\\
\|L_\zeta\|&\le A_\nu/s,
&\|\Omega_\zeta^*[S_0-(I+L_\zeta)S]\Omega_\zeta\|
&\le A_\nu\rho.
\end{aligned}
\tag{20}
$$

The exponentially small buffered reciprocity error can be bounded by
$A_\nu e^{-s/A_\nu}(\sqrt{Q_\zeta}+\sqrt h\sqrt{M_\zeta})$
after increasing $A_\nu$ and the fixed-$\nu$ rank threshold. All actual complementary inverses retain their inherited minimal physical domain and compatibility column.

By (14), the discarded tail is
$r_\zeta=\eta_\zeta-\Omega_\zeta\eta_\zeta
=\chi_{c,k}^{\rm slow}(1-E_{\nu,k,N})\eta_\zeta$.
Using (19),

$$
\|r_\zeta\|
\le\frac1{b_\nu\sqrt h}
\left((1+O_\nu(s^{-1}))\sqrt{Q_\zeta}
 +C_\nu\delta\sqrt{M_\zeta}\right).
\tag{21}
$$

In the accepted filtered transfer only $S_0-S$ is moved across this tail. Equations (20)--(21) therefore contribute $O_\nu(s^{-1})\sqrt{Q_\zeta}$ to the leading coefficient and $C_\nu h\sqrt{M_\zeta}$ additively. The cutoff commutator also costs $C_\nu h\sqrt{M_\zeta}$. The double-window error costs $C_\nu\rho\sqrt{M_\zeta}$; since $h=O(\rho)$ it dominates the additive algebraic terms. The metric is absorbed with factor $(1-A_\nu/s)^{-1}$. This is the same proved filtered equation with its leading constant retained, and yields

$$
\|S\Omega_\zeta\eta_\zeta\|
\le(1+o_\nu(1))\sqrt{Q_\zeta}
 +C_\nu\rho\sqrt{M_\zeta}.
\tag{22}
$$

For each fixed $\nu$, increase the rank threshold until the first coefficient is at most $1.1$. Young's inequality then gives the uniform form

$$
\boxed{\quad
\eta_{\zeta,\rm new}=\Omega_\zeta\eta_\zeta,
\qquad
q^{\rm can}_{k,\ell;N}[\eta_{\zeta,\rm new}]
\le2Q_\zeta+F(\nu)\frac h{s^3}M_\zeta.
\quad}
\tag{23}
$$

All remaining parameter dependence is in the finite function $F(\nu)$ and the fixed-$\nu$ rank threshold. This conclusion concerns the filtered coefficient in (23). The unfiltered coefficient retains the preceding weaker additive energy bound.

The accepted improved fast-line capture and (19) also give

$$
\begin{aligned}
M_\zeta-\|\eta_\zeta\|^2
&\le F(\nu)\left(Q_\zeta/\lambda+s^{-1}M_\zeta\right),\\
\|(1-E_{\nu,k,N})\eta_\zeta\|^2
&\le F(\nu)\left(Q_\zeta/h+s^{-2}M_\zeta\right).
\end{aligned}
\tag{24}
$$

Cut-section exponential terms can be retained separately or absorbed in $F(\nu)/s$ at a larger threshold. The first deficit in (24) uses the normalized cut-section isometry $J_{\zeta,R}$; it is the squared orthogonal-complement norm in the exact physical slice.

## Linear frame extraction

Let

$$
\mathscr H_{\nu,N}^{\rm can}
=\bigoplus_{c,k}\int_{I_\nu}^{\oplus}
\mathscr H_{k,\ell;N}^{\rm phys}\,dt,
\qquad
\mathsf H_{\nu,N}=\int^{\oplus}H^{\rm can}_{k,\ell;N}\,d\zeta.
\tag{25}
$$

Define the complete linear extraction map

$$
\boxed{\quad
(\mathcal T_{\nu,N}\psi)_\zeta
=\chi_{c,k}^{\rm slow}E_{\nu,k,N}
 J_{\zeta,R}^*U_\zeta Z_\zeta\Pi_N\psi.
\quad}
\tag{26}
$$

Every factor after the scalar frame is a contraction, and (5) gives
$\|\mathcal T_{\nu,N}\|\le\|\mathcal Z_{\nu,N}\Pi_N\|=R_{\nu,N}\le1$.
The output is physically constrained and supported in the specified slow buffer in each fiber. Its dependence on the input is linear throughout; no vector-dependent threshold or channel selection has been made.

The filtering loss can be summed at the squared-tail scale. For $\chi\eta=\eta$, $0\le\chi\le1$ and an orthogonal projection $E$,

$$
\begin{aligned}
\|\eta\|^2-\|\chi E\eta\|^2
&=\|(1-E)\eta\|^2+\|(1-\chi^2)^{1/2}E\eta\|^2\\
&\le2\|(1-E)\eta\|^2.
\end{aligned}
\tag{27}
$$

The last inequality follows from $(1-\chi^2)^{1/2}\eta=0$. Applying (24), integrating, and retaining (10) proves

$$
\boxed{
\begin{aligned}
0\le\|\mathcal O_{\nu,N}\psi\|^2-\|\mathcal T_{\nu,N}\psi\|^2
\le{}&F(\nu)\left[(\lambda^{-1}+h^{-1})Q_\nu(\Pi_N\psi)
 +(s^{-1}+s^{-2})M_\nu(\Pi_N\psi)\right]\\
&+e_{\nu,N}\|\psi\|^2,\\
q_{\mathsf H_{\nu,N}}[\mathcal T_{\nu,N}\psi]
\le{}&2Q_\nu(\Pi_N\psi)
 +F(\nu)\frac h{s^3}M_\nu(\Pi_N\psi).
\end{aligned}}
\tag{28}
$$

The first line is an actual squared-norm deficit, not an estimate obtained by taking the square root of a norm error. There is no threshold-count, rank-count or fiber-dimension factor in (28).

For fixed $\nu$, equations (1), (10) and (28) imply

$$
\boxed{
\begin{aligned}
\|\mathcal T_{\nu,N}\psi\|^2
&\ge\|\mathcal O_{\nu,N}\psi\|^2-o_\nu(1)\|\psi\|^2,\\
q_{\mathsf H_{\nu,N}}[\mathcal T_{\nu,N}\psi]
&\le\left(2\Lambda m_NR_{\nu,N}^2+o_\nu(m_N)\right)\|\psi\|^2.
\end{aligned}}
\tag{29}
$$

The energy remainder can be kept as
$C h^2(1+\nu^{-6})+F(\nu)h s^{-3}R_{\nu,N}^2+e_{\nu,N}$.
The exact relevant ratios are

$$
\frac{h^2}{m_N}=hN^{4/3}=O(N^{-2/3}),\qquad
\frac{h/s^3}{m_N}=\frac{N^{4/3}}{s^3}=O(N^{-1/6}),
\qquad
\frac{m_N}{h}=N^{-4/3}.
\tag{30}
$$

At fixed $\nu$, the leading capture loss from (28) is at most $O_\nu(s^{-1})\|\psi\|^2$; all terms vanish. The energy estimate remains expressed using the whole observation norm $R_{\nu,N}$, as required by (11).

## Strict canonical mass window

For any fixed $A>0$ let

$$
\mathsf F_{A,N}=1_{[0,A m_N]}(\mathsf H_{\nu,N}),
\qquad
\mathcal Y_{\nu,A,N}=\mathsf F_{A,N}\mathcal T_{\nu,N}.
\tag{31}
$$

This is again a linear contraction. It has exact total canonical mass-window support, and the spectral theorem gives

$$
\|(1-\mathsf F_{A,N})\mathcal T_{\nu,N}\psi\|^2
\le\frac{q_{\mathsf H_{\nu,N}}[\mathcal T_{\nu,N}\psi]}{A m_N}.
\tag{32}
$$

Combining (29)--(32),

$$
\boxed{\quad
\|\mathcal Y_{\nu,A,N}\psi\|^2
\ge\|\mathcal O_{\nu,N}\psi\|^2
 -\frac{2\Lambda}{A}R_{\nu,N}^2\|\psi\|^2
 -o_\nu(1)\|\psi\|^2.
\quad}
\tag{33}
$$

For a unit input with observed squared norm at least $b>0$, taking $A\ge4\Lambda/b$ gives output squared norm at least $b/2-o_\nu(1)$. This is uniform in all labels and requires no individual label to carry a positive fraction of the norm.

A useful operator-norm version has a mass-window constant independent of $b$. If $R_{\nu,N}^2\ge b$ and a unit input satisfies
$M_\nu(\Pi_N\psi)\ge(1-\theta)R_{\nu,N}^2$, then

$$
\|\mathcal Y_{\nu,A,N}\psi\|^2
\ge\left(1-\theta-\frac{2\Lambda}{A}\right)R_{\nu,N}^2-o_\nu(1).
\tag{34}
$$

For example $\theta=1/4$ and $A\ge8\Lambda$ retain at least $R_{\nu,N}^2/2-o_\nu(1)$. Near-maximizing vectors exist by the definition of the operator norm; the assertion $R_{\nu,N}^2\ge b$ itself is not proved by this construction. The same estimates apply to any input subspace on which the observed norm has a uniform lower bound, giving a bounded-below extraction after increasing $A$.

The two outputs have distinct support properties. The prewindow output $\mathcal T\psi$ retains the compact genuine-gap slow support from (13) and has small canonical form energy. The final spectral projection in (31) is nonlocal in the slow coordinates; $\mathcal Y\psi$ has strict total spectral support but need not retain that spatial support. The theorem does not assert both exact properties for the same vector.

## Canonical normalization

The strict window in (31) is an actual window for the operator in the question after an exact dilation. To specify its center coefficient, use the unit-normalized slow central generator

$$
Z_0=\operatorname{diag}\left(
\sqrt{\frac{\ell}{kN}}I_k,-\sqrt{\frac{k}{\ell N}}I_\ell\right),
\qquad \operatorname{Tr}Z_0^2=1,
\qquad b_I=b_I^{(k)}\oplus b_I^{(\ell)}+c_IZ_0.
\tag{35}
$$

The residual central $U(1)$ acts trivially on the slow adjoint coordinates and fermions. Under the graded Clifford identification the coefficient space is
$\mathscr H_k^{\rm phys}\widehat\otimes\mathscr H_\ell^{\rm phys}\widehat\otimes[L^2(\mathbb R^9_c)\otimes F_{\rm rel}]$,
where $F_{\rm rel}$ carries the sixteen relative-center Majoranas. Accordingly

$$
H^{\rm can}_{k,\ell;N}
=H_k^{h,s}\otimes I+I\otimes H_\ell^{h,s}
 +I\otimes\left(-\frac{h^2}{2}\Delta_c\right).
\tag{36}
$$

These nonnegative summands strongly commute. The relative-center normalization is essential: the unnormalized block separation $r=\sqrt{N/(k\ell)}\,c$ would have kinetic operator $-h^2N\Delta_r/(2k\ell)$.

Let $\mathfrak h_j$ be the unrescaled canonical $SU(j)$ operator denoted $h_j$ in the supplied problem, and set the trivial rank-one internal operator $\mathfrak h_1=0$. No parameter $(1^2-1)^{-1}$ is used. Put

$$
r_N=(h/s)^{1/3},\qquad \gamma_N=(h^2s)^{2/3}=hN^{-1/3},
\qquad
(\mathcal D_N f)(x)=r_N^{d_{\rm slow}/2}f(r_Nx),
\quad d_{\rm slow}=9(k^2+\ell^2-1).
\tag{37}
$$

This is a unitary dilation of all slow coordinates, commuting with the residual gauge action. The charge coefficients obey $h/r_N=sr_N^2=h^{2/3}s^{1/3}$, so the closed forms give exactly

$$
\boxed{
\begin{aligned}
\mathcal D_NH^{\rm can}_{k,\ell;N}\mathcal D_N^{-1}
&=\gamma_N\left(\mathfrak h_k+\mathfrak h_\ell-\tfrac12\Delta_{x_c}\right),\\
1_{[0,A m_N]}(H^{\rm can}_{k,\ell;N})
&\simeq1_{[0,A/N]}
 \left(\mathfrak h_k+\mathfrak h_\ell-\tfrac12\Delta_{x_c}\right).
\end{aligned}}
\tag{38}
$$

There is no asymptotic normalization error, since $m_N/\gamma_N=N^{-1}$. The total spectral projection is bounded above by the product of the three individual $[0,A/N]$ projections. It is generally smaller, because their sum must lie in that window. On its range each child mass operator $2j\mathfrak h_j$ has spectral support in $[0,2Aj/N]$. The peeled child therefore has a mass cutoff tending to zero when $k/N\to0$, and the large child has a bounded mass cutoff. The relative-center energy remains part of the same total budget.

For comparison with a child's own normalized parameters, denote them by $h_j^{\rm sc}=(j^2-1)^{-1}$, $(s_j^{\rm sc})^2=(j^2-1)/j$ and $m_j^{\rm sc}=h_j^{\rm sc}j^{-4/3}$, for $j\ge2$. A second exact dilation gives

$$
H_j^{h,s}\simeq c_{j,N}^2 H_j^{h_j^{\rm sc},s_j^{\rm sc}},
\qquad c_{j,N}^2=\frac h{h_j^{\rm sc}}\left(\frac jN\right)^{1/3},
\qquad \frac{m_N}{c_{j,N}^2}=\frac jN m_j^{\rm sc}.
\tag{39}
$$

Thus the child cutoff in its own normalization is $A(j/N)m_j^{\rm sc}$. These are spectral-support statements in physical Hilbert spaces; they do not select a child eigenvalue or imply a zero mode.

## Shrinking frequency threshold

All constants above are finite for each fixed $\nu$, uniformly over the actual frame labels. Their complete dependence on $K(\nu)$, $g_\nu$, the force-width coefficient, the buffer and the low-window constant has not been reduced to a single explicit polynomial. This includes the actual complementary-gap threshold, the complete parity and graph estimates, finite fiber trial coefficients, and the buffered reciprocity rate. Such dependence must be retained when the gap shrinks.

Nevertheless the universal coefficient $2$ in (23) allows a diagonal argument. Choose $\nu_j=\nu_*2^{-j}$, with $0<\nu_*\le1$. Let $F_j\ge2$ dominate all fixed-$\nu_j$ constants and rank thresholds used above, their relevant reciprocal positive rates, $b_{\nu_j}^{\pm1}$, $K(\nu_j)$, $g_{\nu_j}^{-1}$, the force-width coefficient and $\nu_j^{-1}$. Make $F_j$ nondecreasing. Choose increasing integers $N_j$ such that

$$
N_j\ge F_j^j,\qquad N_j\ge\nu_j^{-j},
\tag{40}
$$

and every stated fixed-$\nu_j$ theorem and leading-coefficient absorption applies for all $N\ge N_j$. The thresholds can include query bounds $\Lambda\le j$, so that one sequence works eventually for every fixed finite $\Lambda$.

Set $\nu_N=\nu_j$ on $N_j\le N<N_{j+1}$. Then

$$
\nu_N\downarrow0,\qquad
\nu_N=h^{o(1)},\qquad g_{\nu_N}=h^{o(1)},
\qquad K(\nu_N)=h^{-o(1)},\qquad F(\nu_N)=h^{-o(1)}.
\tag{41}
$$

For example $\log F_j/\log N\le1/j$ on the $j$th plateau, proving the last assertion. Every fixed polynomial condition in $\nu_N^{-1}$ is then weaker than a positive power of $h^{-1}$. In particular $g_{\nu_N}\ge Cs^{-1/2}$, $r_{\nu_N,N}/g_{\nu_N}\to0$, and $K(\nu_N)/N\to0$. The explicit sufficient force-width condition $\nu\gg h^{1/24}$ and the scalar mass-IMS condition $\nu\gg h^{1/18}$ both hold. All buffered exponential rates included in $F_j$ still beat every fixed power of $h$.

The energy and capture budgets become

$$
\begin{aligned}
h^2(1+\nu_N^{-6})&=h^{2-o(1)}=o(m_N),\\
F(\nu_N)h/s^3&=h^{7/4-o(1)}=o(m_N),\\
F(\nu_N)/s&=h^{1/4-o(1)}\longrightarrow0.
\end{aligned}
\tag{42}
$$

The remaining terms in (28) vanish as well. Thus the linear maps (26) and (31) satisfy, for this actual shrinking-frequency frame,

$$
\boxed{
\begin{aligned}
\|\mathcal T_{\nu_N,N}\psi\|^2
&\ge\|\mathcal O_{\nu_N,N}\psi\|^2-o(1)\|\psi\|^2,\\
q_{\mathsf H_{\nu_N,N}}[\mathcal T_{\nu_N,N}\psi]
&\le\left(2\Lambda m_NR_{\nu_N,N}^2+o(m_N)\right)\|\psi\|^2,\\
\|\mathcal Y_{\nu_N,A,N}\psi\|^2
&\ge\|\mathcal O_{\nu_N,N}\psi\|^2
 -\frac{2\Lambda}{A}R_{\nu_N,N}^2\|\psi\|^2-o(1)\|\psi\|^2.
\end{aligned}}
\tag{43}
$$

This proves a slowly shrinking-gap result with slowly growing peeled rank. It supplies neither a prescribed power law $\nu_N=h^\alpha$ nor a specified logarithmic rate. An effective rate requires quantitative control of every constant entering $F_j$, not merely the explicit scalar-frame derivatives or fast Gaussian width. No nonzero limiting observed norm is implied by $\nu_N\to0$: a sequence of input states may concentrate where $\mu$ tends to zero faster.

## Scope

The completed assembly applies to the actual compact-annular high-frequency observation (3), with its force-width genuine-gap channels. It uses the complete original physical charge and density, all rotation types and fermion parities, the selected fast line and its connection, and the ordinary residual physical slow Hamiltonian. The strict window is a window of the sum of both internal Hamiltonians and the free relative-center Hamiltonian.

The label space is continuous and the slow target contains a free relative center. A nonzero vector in (31), even with the capture estimates above, is not a point eigenvector. The extraction does not by itself show a child atom, give a finite-dimensional target, or yield a count of the original spectrum. Nor has the annular high-frequency observation been shown nonzero for a hypothetical original point-spectrum sequence. These remain separate obstacles in the original question.

## Source record

The own-unit ENTRY was reread in full. Accepted inputs were read at their needed scope from [the scalar frame](core-frequency-block.md), [the actual force observation](core-gap-force-observation.md), [the actual capture construction](core-gap-capture.md), [the improved charge and capture estimate](core-gap-effective-charge.md), and [the filtered component theorem](core-gap-combined-return.md). The problem normalization is that of [the supplied input](../input/70-bfss-finite-mass-point-spectrum.md). No unchanged proof was independently re-audited.

Two existing helpers supplied new calculations in `/tmp/bfss-batch55-canonical-window.md` and `/tmp/bfss-batch55-shrinking-gap.md`; both were read in full before synthesis. The former supplied the common physical form-domain argument and exact child/center mass conversion. The latter supplied the uniform leading energy coefficient and shrinking-gap diagonal construction. Its exact squared-deficit identity improves the former helper's sufficient Cauchy--Schwarz capture estimate. Both helpers completed their tasks and stopped.

No external literature, numerical research computation, forum exchange, other research unit, partner-local or partner-linked derivation, or excluded batch-30 material was used. No new helper tree was created. Only this new note was edited by this task; no old note, STATUS, commit, or forum entry was changed. The new conclusions have complete derivations at the stated accepted-input scope and remain subject to subsequent independent review. In accordance with Owner's instruction, this batch is closed without beginning a new branch.

## Fifty-sixth-batch continuation

The [frequency dichotomy](core-gap-frequency-dichotomy.md) adds a smooth strict mass window whose output retains quantitative relative-center separation, together with a complete complementary original-Hamiltonian source. Their combined observation covers the compact annulus without selecting a frequency band of positive probability. The complementary output remains at its stated higher energy scale.
