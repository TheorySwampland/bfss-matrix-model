# Positive threshold low child projection

Date: 2026-10-20. Batch: 067. Status: a uniform separation estimate between the complete low-child continuum and an inherited fine opening, including conic cutoff currents and the actual Gram transport in one shared outer fast frame. The estimate uses the positive spectator-energy separation and needs no moment of a child continuum vector. The unsplit geometric current within the low-child sector and changes between different outer fast frames remain in the actual coherent construction. The unit [entry](../ENTRY.md) was reread in full.

The closed [physical current regularity](fixed-rank-physical-current-regularity.md) supplies the genuine child zero-energy boundary response. This note addresses a different issue: a child spectral factor does not commute with the physical conic cutoff or the dressed column. The needed identities use the complete-child [deep return source](su4-deep-child-return-source.md), the [actual exterior fast inverse](su4-positive-threshold-resolvent.md), and the [comparable interface source](su4-comparable-interface-source.md).

## Separated spectator energy

Work in one mass-normalized $31$ product chart. Write

$$
h=H_3,\qquad P_3=1-\mathbf1_{\{0\}}(h),\qquad
L_3=h+T_y,\qquad T_y=-\frac12\Delta_y.
\tag{1}
$$

Fix an inherited positive fine opening $e=\tau>0$ and its complete finite leaf fiber. In the associated refined chart,

$$
L_f=H_2+T_x+T_y,\qquad
\pi_e=\mathbf1_{\{e\}}(H_2).
\tag{2}
$$

All child, Jacobi, Clifford, and physical symmetry factors are retained. In particular the first factor in (1) is the actual complete child Hamiltonian.

Take $0\le f\le1$ smooth, supported in $[0,1]$ on the nonnegative spectral axis, and equal to one near zero. Put

$$
F_\delta=f(h/\delta)P_3,\qquad 0<\delta\le\delta_0.
\tag{3}
$$

This is a bounded spectral filter; it is not asserted to be an orthogonal projection. Let $g$ be smooth and supported in $[\tau-\varepsilon,\tau+\varepsilon]$, with

$$
\delta_0+2\varepsilon<\tau.
\tag{4}
$$

The spectral theorem gives the exact support implications

$$
\begin{aligned}
F_\delta g(L_3)&:
&&\tau-\varepsilon-\delta_0\le T_y\le\tau+\varepsilon,\\
g(L_f)\pi_e&:
&&0\le T_y\le\varepsilon.
\end{aligned}
\tag{5}
$$

The second line follows from $T_x\ge0$ after fixing $H_2=e=\tau$. Thus choose two smooth compactly supported functions of nonnegative kinetic energy, $\kappa_{\rm hi}$ and $\kappa_{\rm lo}$, which equal one on the respective intervals in (5) and have disjoint supports. Then

$$
\begin{aligned}
F_\delta g(L_3)&=\kappa_{\rm hi}(T_y)F_\delta g(L_3),\\
g(L_f)\pi_e&=\kappa_{\rm lo}(T_y)g(L_f)\pi_e.
\end{aligned}
\tag{6}
$$

The caps and their positive momentum separation can be fixed uniformly for all $\delta\le\delta_0$. This includes the limit $\delta\downarrow0$. No positive gap for $h$ on $P_3$ has been used.

The statement is independent of the chosen orthogonal Jacobi frame: on the fine opening the total free kinetic energy is at most $\varepsilon$, hence so is the kinetic energy of any one orthogonal spectator coordinate. Each coarse path uses its own actual common spectator when applying (5).

## Uniform annular cutoff estimate

Let $r=\langle y\rangle$, let $\beta=\langle B\rangle$ be the complete child radius, and take an annular scalar cutoff $\theta_R(y)$ supported where $r\asymp R$. A typical relative-cone multiplier is

$$
a_R(B,y)=\theta_R(y)\chi(\beta/r),
\tag{7}
$$

with the original smooth relative-cone profile. Padded cutoffs have the same form. For every finite derivative order,

$$
\sup_{B,y}\left|\partial_y^\alpha a_R(B,y)\right|
\le C_\alpha R^{-|\alpha|}.
\tag{8}
$$

Although $\beta$ is unbounded, derivatives of the relative-cone factor are supported where $\beta/r$ lies in a fixed compact interval. This is why the constants in (8) do not require a moment of the input vector.

More generally, regard $A_R(y)$ as a bounded operator on the complete child Hilbert space. It may be a finite product of relative-cone multipliers and factors such as $F_\delta$, with at least one annular factor and with all conic padding retained. Since $F_\delta$ is independent of $y$ and has norm at most one, the product rule gives

$$
\sup_y\|\partial_y^\alpha A_R(y)\|
\le C_\alpha R^{-|\alpha|},
\tag{9}
$$

uniformly in $\delta$. Noncommutation of $F_\delta$ with the child-radius multipliers does not affect this argument; their order is unchanged.

For the separated caps in (6), (9) implies

$$
\boxed{
\max\Bigl\{
\|\kappa_{\rm hi}(T_y)A_R\kappa_{\rm lo}(T_y)\|,
\|\kappa_{\rm lo}(T_y)A_R\kappa_{\rm hi}(T_y)\|
\Bigr\}
\le C_N R^{-N}
}
\tag{10}
$$

for every prescribed finite $N$. Here and below constants may depend on $\tau,\varepsilon,\delta_0$, the fixed cutoff profiles, and the requested number of derivatives, but not on $\delta$.

For completeness, extend the annular multiplier by zero in the spectator coordinate. Its operator-valued Fourier transform satisfies

$$
\|\widehat A_R(k)\|
\le C_M R^9(1+R|k|)^{-M}.
\tag{11}
$$

This follows by integration by parts after $y=RY$; the rescaled support has fixed volume and (9) bounds every required derivative. Between the two caps, the Fourier variables $p,q$ satisfy $|p-q|\ge c_\tau>0$. Schur integration of (11) gives $C_MR^{9-M}$, which proves (10) after choosing $M>N+9$. This proof applies to the operator-valued multiplier directly and makes no child spectral or spatial approximation.

The same argument and the Schwartz kernels of the smooth caps give, for fixed real weights $s,t$,

$$
\|r^t\kappa_{\rm hi}(T_y)A_R
\kappa_{\rm lo}(T_y)r^s\|
\le C_{N,s,t}R^{s+t-N}.
\tag{12}
$$

Input or output regions separated from the annulus have arbitrarily faster tails. A total child-plus-spectator weight can replace an exterior weight only in a slot with its actual conic cutoff still present. Spectral filters are nonlocal in the child, so a cone is never moved through $F_\delta$.

In particular,

$$
\boxed{
\|\kappa_{\rm hi}(T_y)[F_\delta,a_R]
\kappa_{\rm lo}(T_y)\|
\le C_NR^{-N}.
}
\tag{13}
$$

Indeed $F_\delta$ commutes with both caps, and the two summands use (10). Padded versions such as $\chi_p[F_\delta,a_R]\chi_p$ obey the same estimate by (9). This is the uniform estimate relevant to the opening/low-child cross term.

## Current form

The same separation controls the raw cutoff current between these two sectors without upgrading that current on the whole product space. On the complete product form domain

$$
\mathcal V_3=D((L_3+1)^{1/2}),
\tag{14}
$$

the scalar charge product rule gives

$$
[L_3,a_R]=[h,a_R]+[T_y,a_R],\qquad
[h,a_R]=Q_3[Q_3,a_R]+[Q_3,a_R]Q_3.
\tag{15}
$$

The child commutator $[Q_3,a_R]$ is a bounded multiplication coefficient with norm $O(R^{-1})$ and $y$-derivatives of order $k$ bounded by $C_kR^{-1-k}$. Its child variables are retained. The spectator part is

$$
[T_y,a_R]=-\nabla_y a_R\cdot\nabla_y-\frac12\Delta_y a_R.
\tag{16}
$$

Apply the proof of (10) to the multiplication coefficients in (15)--(16). The child charge commutes with the spectator caps and is placed in its form slot. The spectator derivative is bounded after either compact kinetic cap. Consequently

$$
\boxed{
\|\kappa_{\rm hi}(T_y)[L_3,a_R]
\kappa_{\rm lo}(T_y)\|_{\mathcal V_3\to\mathcal V_3^*}
\le C_NR^{-N}.
}
\tag{17}
$$

The same estimate holds with $F_\delta$ adjacent to either cap. Fixed upper-energy factors supply the required form graph, so weighted annular estimates follow as in (12). This does not require control of an ordinary Cartesian child derivative by the child energy.

To apply (17) to an actual fine-to-coarse child comparison, first retain its spectator tensor factor. A child section independent of $y$ commutes with $T_y$. A child fast inverse realized on its fixed child exterior times $\mathbb R_y^9$ also commutes with $T_y$ by direct integral. Relative-cone cutoffs are then kept as the multipliers in (9). If a proposed comparison uses a domain or additional coefficient depending on $y$, its spectator commutation or its own transport estimate must be supplied separately.

Thus the low-child/opening block of the geometric current is rapidly decreasing after the exact energy factors and their actual common spectator identification. The low-child/low-child block has no such separated caps. Its unsplit current still has only its original one-power form bound.

## Actual fast Gram transport

The preceding estimates are statements on the complete slow model. Their use in a physical return must respect the actual asymmetric column identity.

Use one shared normalized outer fast frame $J_0$ and keep the actual cut columns and dressed columns:

$$
I_p=J_0\chi_p,\qquad
D_p(z)=J_0\chi_p+V_p(z),\qquad
J_0^*V_p(z)=0.
\tag{18}
$$

Here $V_p$ is the actual fast-only correction formed with the one exterior fast inverse, including its outer recut. The deep-source construction gives on an annulus, with its admitted separated radial estimates,

$$
\|V_p(z)u\|\le CR^{-3/2}\|u\|_{\mathcal V_p},
\qquad
\|V_p(z)u\|_{\mathcal D}\le CR^{-1}\|u\|_{\mathcal V_p}.
\tag{19}
$$

All conic padding stays in the maps in (18). The shared frame means exactly the same physical outer fast projection, not merely two close normalized sections. Let $X^\sharp(z)=X(\bar z)^*$. Fast orthogonality proves

$$
\boxed{
I_p^*D_q(z)=\chi_p^*\chi_q,\qquad
D_p^\sharp(z)I_q=\chi_p^*\chi_q,
}
\tag{20}
$$

and

$$
\boxed{
D_p^\sharp(z)D_q(z)
=\chi_p^*\chi_q+V_p^\sharp(z)V_q(z).
}
\tag{21}
$$

These are exact identities on the admitted common slow form graphs. In particular, a spectral filter kept on its original slow side encounters the actual conic Gram in (20), to which (9)--(13) apply. There is no missing linear fast correction in that retained Gram.

The final term of (21) has the form bound

$$
|\langle u,V_p^\sharp V_qv\rangle|
\le CR^{-3}\|u\|_{\mathcal V_p}\|v\|_{\mathcal V_q}.
\tag{22}
$$

At fixed weights its near-diagonal block is $O(R^{s+t-3})$. Thus it has a strictly decaying tail whenever $s+t<3$, including equal threshold weights $1<s<5/4$. The single exterior inverse supplies the retained off-diagonal radial bounds. With the prescribed smooth upper-energy factors and conic cuts, local elliptic regularity and Rellich compactness give the usual local compactness before dyadic summation. This is a quadratic dressed-Gram remainder; no derivative of the fast inverse is needed for (20)--(22).

The identities remain valid if the slow cut factors $\chi_p$ are replaced by the actual ordered slow comparison maps into this same outer frame, provided their graph bounds and spectator identifications are retained. A child dressing can therefore remain in the slow map; it is not replaced by a leaf vector.

There is a useful exact warning about a stronger assertion. For a padded cutoff $\chi_{\rm pad}$ equal to one on the original cut $\chi$, define the bounded physical filter

$$
\widehat F_{\delta,\rm pad}
=(J_0\chi_{\rm pad})F_\delta(J_0\chi_{\rm pad})^*.
\tag{23}
$$

It is a cut filter, not a physical spectral projection. With $D=J_0\chi+V$ and the same actual frame,

$$
\boxed{
\widehat F_{\delta,\rm pad}D-DF_\delta
=J_0\chi_{\rm pad}[F_\delta,\chi]-VF_\delta.
}
\tag{24}
$$

The first term has the separated-cap estimate above. The second retains the orders in (19) and is not individually a three-power source. Equations (20)--(22), or the original asymmetric source identity, are the correct way to exploit its fast orthogonality. Replacing (24) by a claim that a physical child projection commutes with $D$ would lose this term.

If two paths use different outer frames $J_{0,p}$ and $J_{0,q}$, the linear pairings $J_{0,p}^*V_q$ need not vanish. An extraction difference of size $R^{-3/2}$ alone does not give the three-power conclusion in (22). Their full common-frame comparison, source discrepancy, and reflected Gram remain as in the comparable-interface and coherent-source constructions. This note does not replace that comparison by an unproved derivative bound for $D$.

## Why an unsplit commutator is insufficient

There is no uniform rapid bound for $[F_\delta,\chi(\beta/r)]$ without the spectator caps. Even the free child model shows the issue. Take $h=-\Delta_B/2$ with no ground state and let $\delta=cR^{-2}$. On an outer spectator annulus with $r\asymp R$, dilation $B=RB'$ transforms

$$
[f(h/\delta),\chi(|B|/R)]
\quad\hbox{into}\quad
[f(-\Delta_{B'}/(2c)),\chi(|B'|)].
\tag{25}
$$

For nonconstant choices the latter is a fixed nonzero operator. Hence no bound tending to zero with $R$ can hold uniformly in this joint low-child scaling. The genuine child zero-energy weighted LAP does not remove this elementary spectral-cutoff effect.

The result proved here uses the positive total energy in an essential way. The low-child corner puts a definite positive kinetic energy in the outer spectator, whereas the inherited opening puts all spectator kinetic energies near zero. That separation makes the cross transport rapidly decreasing, even as the complete child energy tends to zero. It does not make the low-child sector finite dimensional, remove its complete-child response, or cancel its internal raw synthesis current. The global coherent principal must still retain that sector and the actual cross-frame source identities.
