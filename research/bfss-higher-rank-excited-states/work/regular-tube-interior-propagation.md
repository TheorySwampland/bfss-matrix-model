# Regular tube interior propagation

Date: 2026-10-14. Status: actual full-space versus regular-tube Dirichlet propagation for constructed interior packets. A wave-functional-calculus argument gives a superpolynomial **filtered** comparison on fixed sufficiently short intervals, and hence an $O(h)$ comparison on the shrinking crossing windows. A second argument gives an $O(h)$ comparison on any fixed interval on which the Taylor packet has a controlled boundary-collar tail. The unit [ENTRY](../ENTRY.md) was reread in full. This is new work following [regular band dressed dynamics](regular-band-dressed-dynamics.md), not an audit.

## Result

Let $x=X/L$, $h=L^{-3/2}$, and perform the unitary spatial dilation of the actual physical BFSS Hilbert space. The full scaled Hamiltonian is

$$
\mathbb H_h=H_N/L
=-\frac{h^2}{2}\Delta_x+h^{-2}V_4(x)+V_F(x)\ge0,
\tag{1}
$$

in these coordinates. Let $\Omega$ be a fixed normalized regular tube with compact base, separated from every collision stratum, and let $H_{\Omega,h}\ge0$ be its actual physical Dirichlet realization. Both operators have the same differential expression inside $\Omega$. Write $\mathcal E$ for zero extension from the tube into the full physical Hilbert space.

The original tube coordinates are $x=b+ht$. Thus the normalized tube $|ht|<\varepsilon$ and its boundary are fixed in $x$, even though the occupied fast wavefunction has normal width $O(h)$.

For an interior multiplier $\zeta$ with

$$
\operatorname{dist}(\operatorname{supp}\zeta,\partial\Omega)\ge\delta>0,
\tag{2}
$$

take $\psi\in C_c^\infty(\mathbb R)$ supported, on the nonnegative spectral axis, below $\Lambda_{\rm cut}$. If

$$
2T\sqrt{\Lambda_{\rm cut}}<\delta,
\tag{3}
$$

then for every fixed $K$,

$$
\boxed{
\sup_{|\tau|\le T}
\left\|
\left(
e^{-i\tau\mathbb H_h/h}\psi(\mathbb H_h)\mathcal E
-\mathcal E e^{-i\tau H_{\Omega,h}/h}\psi(H_{\Omega,h})
\right)\zeta
\right\|\le C_Kh^K.
}
\tag{4}
$$

Both nonlocal energy filters are kept exactly in (4). No finite propagation speed is asserted for the Schrödinger group.

Applying (4) also at $\tau=0$ and then using unitarity gives the equivalent filtered-initial-state comparison

$$
\sup_{|\tau|\le T}
\|e^{-i\tau\mathbb H_h/h}\mathcal E\psi(H_{\Omega,h})\zeta
-\mathcal E e^{-i\tau H_{\Omega,h}/h}\psi(H_{\Omega,h})\zeta\|
=O(h^K)
\tag{4a}
$$

for every fixed $K$. The initial tube-filtered vector in (4a) need not remain compactly supported.

For a compactly supported fixed-band packet $u_h=I_hf_h$ satisfying (2), suppose its model energy tail outside a fixed cutoff is $O(h)$. Here $I_h=J_{h,M}$ is the actual finite-band embedding and $M$ is fixed. Then (4), the actual form comparison, and the [dressed band theorem](regular-band-dressed-dynamics.md#result) give

$$
\boxed{
\sup_{|\tau|\le T}
\left\|
e^{-i\tau\mathbb H_h/h}\mathcal E I_hf_h
-\mathcal E I_h e^{-i\tau B_h/h}f_h
\right\|\le Ch,
}
\tag{5}
$$

where $B_h$ is the complete first-order Taylor generator. Its energy cutoff is understood through the explicit $O(h)$ tail argument below; it is not assumed to preserve spatial support.

In particular, (5) applies on a crossing interval of total length $2\rho_h$, $\rho_h=h^{3/10}$, for sufficiently small $h$, with a fixed positive interior collar. The error is $O(h)=o(h^{2/3})$.

## Wave locality

For each fixed $h$, the wave equation associated with (1) has scalar principal part

$$
\partial_s^2w-\tfrac{h^2}{2}\Delta_xw
$$

and a smooth Hermitian matrix zeroth-order coefficient. Its propagation speed is $h/\sqrt2$, and hence at most $h$. Large $h$-dependent zeroth-order coefficients do not enlarge its domain of dependence. A local wave-energy argument on a compact cone may use a large lower-bound shift or Grönwall constant for that cone; zero initial data on the cone still gives exact zero. No such shift is made in the spectral calculus of (1).

The gauge-equivariant physical subspace and an invariant tube/cutoff are preserved by these local equations. Thus uniqueness before a wave reaches the boundary gives

$$
\boxed{
\cos(s\sqrt{\mathbb H_h})\mathcal E\zeta
=\mathcal E\cos(s\sqrt{H_{\Omega,h}})\zeta,
\qquad |s|<\delta/h.
}
\tag{6}
$$

This equality is first obtained for smooth interior data and extends by density. It uses the actual Dirichlet wave equation; it does not identify a Dirichlet Hamiltonian with the square of a Dirac operator having an unspecified boundary condition. Nonnegativity of the actual full and Dirichlet Hamiltonians supplies the uniform bounds $\|\cos(s\sqrt H)\|\le1$.

Define

$$
a(r)=\psi(r^2),\qquad
F_{\tau,h}(r)=e^{-i\tau r^2/h}a(r).
\tag{7}
$$

This is an even smooth function supported in $|r|\le\sqrt{\Lambda_{\rm cut}}$. Fourier functional calculus gives

$$
e^{-i\tau H/h}\psi(H)
=\frac1{2\pi}\int_{\mathbb R}
\widehat F_{\tau,h}(s)\cos(s\sqrt H)\,ds.
\tag{8}
$$

Equation (6) removes the part $|s|<\delta/h$ from the difference of the two operators in (8). For the remainder, write $s=\sigma/h$:

$$
\widehat F_{\tau,h}(\sigma/h)
=\int e^{-i(\sigma r+\tau r^2)/h}a(r)\,dr.
\tag{9}
$$

For $|\sigma|\ge\delta$ and $|\tau|\le T$, condition (3) gives

$$
|\sigma+2\tau r|\ge\kappa|\sigma|,
\qquad
\kappa=1-2T\sqrt{\Lambda_{\rm cut}}/\delta>0.
\tag{10}
$$

Repeated integration by parts therefore proves, for every fixed $k$,

$$
|\widehat F_{\tau,h}(\sigma/h)|
\le C_kh^k|\sigma|^{-k},
\qquad
\int_{|s|\ge\delta/h}|\widehat F_{\tau,h}(s)|\,ds
\le C_kh^{k-1}.
\tag{11}
$$

The cosine norm bound and arbitrary choice of $k$ prove (4). Constants depend on the fixed energy cutoff and the margin in (3), not on the size of $h^{-2}V_4$. At $\tau=0$ this also proves the interior comparison of the two nonlocal spectral filters.

The same proof permits an interior seed operator in place of $\zeta$, provided its range is supported at distance $\delta$ from the boundary and its norm is uniformly bounded. The shape of the seed inside that support, its fast oscillations, and its spin polarization are unrestricted in this filtered theorem.

## Packet energy tail

Let $A_h$ be the exact band compression in the tube and put $H_0=A_h\oplus D_h$. The established global mixed-form estimate gives

$$
\|\psi(H_{\Omega,h})-\psi(H_0)\|\le Ch,
\qquad
\|\psi(A_h)-\psi(B_h)\|\le Ch^2.
\tag{12}
$$

Thus, for a normalized retained packet, if

$$
r_h:=\|(1-\psi(B_h))f_h\|,
$$

then

$$
\boxed{
\|(1-\psi(H_{\Omega,h}))I_hf_h\|
\le r_h+Ch.
}
\tag{13}
$$

When $I_hf_h$ has the interior support (2), equation (4) at $\tau=0$ transfers the same estimate to the actual full-space filter:

$$
\|(1-\psi(\mathbb H_h))\mathcal E I_hf_h\|
\le r_h+Ch+O(h^K).
\tag{14}
$$

Now decompose both bare propagators into their filtered and unfiltered parts. Use (4) for the former and unitarity with (13)–(14) for the latter. This gives the actual boundary comparison

$$
\boxed{
\sup_{|\tau|\le T}
\|e^{-i\tau\mathbb H_h/h}\mathcal E I_hf_h
-\mathcal E e^{-i\tau H_{\Omega,h}/h}I_hf_h\|
\le C(r_h+h).
}
\tag{15}
$$

Choose the cutoff in a fixed energy interval below the actual complementary gap. The same $r_h$ estimate permits insertion and removal of the Taylor filter in the dressed theorem, giving (5) when $r_h=O(h)$.

A concrete supply of such packets is a compactly cut off coherent state in a local Cartan coordinate patch, extended with the physical gauge/Weyl transformation law. Use a smooth occupation-block frame and a polarization in a fixed collection of principal occupation blocks whose energies agree at the contact point $(b_*,\xi_*)$. In $n=9(N-1)$ physical Cartan coordinates its local expression is

$$
f_h(b)=h^{-n/4}\beta(b)
e^{i\xi_*\cdot(b-b_*)/h}
\varphi\!\left(\frac{b-b_*}{\sqrt h}\right)a(b),
\tag{16}
$$

with $\varphi$ Schwartz, $\beta$ supported a fixed distance inside the regular patch, and $a(b)$ a smooth section of those occupation blocks. Normalize it after the cutoff. Let $e_*$ be the common principal energy at the contact point. The diagonal principal operator preserves these smooth occupation blocks. Rescaling $b-b_*=\sqrt h\,y$ therefore gives

$$
\|(B_h-e_*)f_h\|\le C\sqrt h,
\qquad
\|(B_h-e_*)^2f_h\|\le Ch.
\tag{17}
$$

For the second estimate, the diagonal block residual squared is $O(h)$; applying the complete order-$h$ matrix coupling to any uniformly bounded finite semiclassical graph also costs $O(h)$. Smooth cutoff tails are superpolynomial. A fixed spectral cutoff equal to one near $e_*$ now satisfies

$$
\|(1-\psi(B_h))f_h\|
\le C\|(B_h-e_*)^2f_h\|=O(h).
\tag{18}
$$

This argument deliberately requires only two powers. A first-order matrix coupling to a nonresonant principal energy can make higher powers of $B_h-e_*$ remain $O(h)$; arbitrary superpolynomial full-matrix energy localization is not inferred from coherent spatial localization alone.

The fast part of $I_h$ already has compact support strictly inside the normal tube. Its fixed-$M$ oscillator tails permit an additional smaller fast cutoff with superpolynomial error, including the required kinetic graph. Therefore the packet (16) can be made to satisfy (2) in both slow and fast directions. Its actual full-space quadratic-form energy is bounded: zero extension of the interior physical packet preserves its form, and the established compressed estimate controls that form by its bounded model graph.

Incoming packets obtained by short diagonal-block transport may be used as well when their propagated spatial cutoff and second energy-residual bounds have been established. Those are explicit packet hypotheses; a nonlocal energy filter is not declared spatially compact.

## Form-graph refinement

For longer fixed intervals the wave cone in (3) may reach the boundary even when a particular packet remains inside. The dressed theorem admits a useful refinement that handles this case with actual localization sources.

Under its notation $H=H_{\Omega,h}$ and $H_0=A_h\oplus D_h$, the relative form estimate implies the weighted functional-calculus bound

$$
\boxed{
\|(H_0+1)^{1/2}[\chi(H)-\chi(H_0)]\|\le Ch.
}
\tag{19}
$$

To prove it, write the form difference as $K^{1/2}SK^{1/2}$, where $K=H_0+1$ and $\|S\|=O(h)$. In the resolvent identity, multiplying on the left by $K^{1/2}$ produces

$$
K^{1/2}(H-z)^{-1}K^{1/2}\,S\,
K^{1/2}(H_0-z)^{-1}.
\tag{20}
$$

The first factor is $O(|\operatorname{Im}z|^{-1})$ by form comparability and the spectral bound for $(H+1)(H-z)^{-1}$; the last has the same bound. The same almost-analytic integral used for the unweighted comparison therefore proves (19). The analogous $A_h,B_h$ bound has size $O(h^2)$.

For the Taylor reconstruction $\mathcal J_h^{\rm Tay}=\chi(H)I_h\vartheta(B_h)$, these bounds and form comparability give

$$
\|(H+1)^{1/2}(\mathcal J_h^{\rm Tay}-I_h\vartheta(B_h))\|
\le Ch.
\tag{21}
$$

Its already proved defect $R_h=H\mathcal J_h^{\rm Tay}-\mathcal J_h^{\rm Tay}B_h$ has norm $O(h^2)$ and has its range in a fixed bounded spectral subspace of $H$, because every term has the left factor $\chi(H)$. Thus

$$
\|(H+1)^{1/2}R_h\|\le Ch^2.
\tag{22}
$$

Duhamel now works in the actual form graph, since the $H$ group preserves that graph. Equations (21)–(22) give

$$
\boxed{
\left\|(H+1)^{1/2}
\left[e^{-i\tau H/h}I_h\vartheta(B_h)
-I_h e^{-i\tau B_h/h}\vartheta(B_h)\right]\right\|
\le Ch(1+|\tau|).
}
\tag{23}
$$

On the compact normalized tube $\|V_F(x)\|\le C$, while $V_4\ge0$. Consequently

$$
\|h\nabla_xv\|\le C\|(H+1)^{1/2}v\|,
\tag{24}
$$

with a harmless fixed change of the constant/positive shift. Thus (23) controls the actual ambient kinetic graph needed by a spatial commutator, not only the wavefunction norm.

## Collar theorem

Choose an invariant $\eta\in C_c^\infty(\Omega)$ equal to one on a smaller product tube. Let $\zeta_s$ be a slow-base collar cutoff equal to one wherever $\eta$ is not identically one in the slow variable or has a slow derivative. Fix a normalized retained input $g_h$, put

$$
f_h(\tau)=e^{-i\tau B_h/h}\vartheta(B_h)g_h,
\qquad
u_\Omega(\tau)=e^{-i\tau H/h}I_h\vartheta(B_h)g_h,
\tag{25}
$$

and define the explicit model collar error

$$
\epsilon_h(T)=\sup_{|\tau|\le T}
\left(\|\zeta_sf_h(\tau)\|
+\|\zeta_s h\nabla^Mf_h(\tau)\|\right).
\tag{26}
$$

The model energy filter gives a bounded global model graph. Fixed-$M$ oscillator moments show that $I_hf_h(\tau)$ and its actual kinetic derivative have $O(h^K)$ tails for every fixed $K$ in a fast collar $|x-b|\ge\varepsilon_0>0$. Therefore

$$
\begin{aligned}
\|(1-\eta)I_hf_h(\tau)\|&\le C\epsilon_h(T)+C_Kh^K,\\
\|\mathbf1_{\operatorname{supp}d\eta}\,h\nabla_x I_hf_h(\tau)\|
&\le C\epsilon_h(T)+C_Kh^K.
\end{aligned}
\tag{27}
$$

Equation (23) supplies the same two estimates for $u_\Omega(\tau)$ with an additional $Ch(1+T)$.

Multiplication by $\eta$, followed by zero extension, maps the tube operator domain to the full-space operator domain. This follows from interior elliptic regularity and the compact support of $\eta$; it does not hold for uncut zero extension of an arbitrary Dirichlet vector. The actual differential identity is

$$
[H,\eta]
=-h\nabla\eta\cdot(h\nabla_x)-\frac{h^2}{2}\Delta\eta.
\tag{28}
$$

All potentials commute with this scalar cutoff. Hence $\mathcal E\eta u_\Omega(\tau)$ solves the full-space equation with the explicit source $-\mathcal E[H,\eta]u_\Omega(\tau)$. Full-space unitarity and Duhamel give

$$
\begin{aligned}
&\|e^{-i\tau\mathbb H_h/h}\mathcal E u_\Omega(0)
-\mathcal E\eta u_\Omega(\tau)\|\\
&\quad\le\|(1-\eta)u_\Omega(0)\|
+\frac1h\int_0^{|\tau|}\|[H,\eta]u_\Omega(s)\|\,ds.
\end{aligned}
\tag{29}
$$

For negative times use the corresponding reversed parameterization. Equations (23)–(28) bound the right side, and the final removal of $\eta$ uses (27). For every fixed $T$,

$$
\boxed{
\begin{aligned}
\sup_{|\tau|\le T}
\|e^{-i\tau\mathbb H_h/h}\mathcal E I_h\vartheta(B_h)g_h
-\mathcal E u_\Omega(\tau)\|
&\le C_T\bigl(h+\epsilon_h(T)\bigr),\\
\sup_{|\tau|\le T}
\|e^{-i\tau\mathbb H_h/h}\mathcal E I_h\vartheta(B_h)g_h
-\mathcal E I_hf_h(\tau)\|
&\le C_T\bigl(h+\epsilon_h(T)\bigr).
\end{aligned}
}
\tag{30}
$$

The omitted fixed-$K$ fast tail can be chosen smaller than $h$. Thus superpolynomial model collar localization gives an $O(h)$ actual full-space comparison on fixed times. More generally $\epsilon_h(T)=o(h^{2/3})$ is sufficient for an $o(h^{2/3})$ boundary error.

This theorem retains the slow and fast cutoff sources explicitly. Its initial datum has bounded actual full-space form energy by the compressed comparison and zero-extension form identity. The intermediate actual spectral filters used to prove (23) remain nonlocal; their contribution to the collar is controlled by the weighted bound (21), not silently assigned compact support.

## Application and limit

For the shrinking quadratic or simple crossing packets, the support/energy-tail construction (16)–(18) and the wave theorem already suffice. The time separation between incoming and outgoing packets is $2h^{3/10}\to0$, while the normal and slow boundary distances remain fixed. Therefore the strict short-time condition (3) eventually holds, independently of any subtle matrix branch transport. Cutting an incoming coherent packet to the fixed interior collar changes it by its established spatial moment tail; an $O(h)$ such change is already acceptable here.

For a longer fixed interval, a classical path remaining in the interior is useful only after it has been promoted to the model collar estimate (26). In a coupled matrix system that estimate must cover every significantly populated branch. Formula (30) is the precise criterion for importing a proved wavepacket or microlocal localization result; a single scalar trajectory is not substituted for it.

The result removes the artificial regular-tube boundary for the constructed interior packets and time regimes stated above. It does not compare all low-energy full-space states with a single tube, control a packet that meets a collision stratum, or prove global radiation or positive point spectrum. The [quadratic packet theorem](quadratic-crossing-wavepacket.md) now identifies the leading coefficient for prepared full-space packets. The [complete decorated kernel](decorated-crossing-kernel.md) leaves a higher-order passage question for derivative-dark input. Subsequent propagation and actual matching into collision or escape regions remain separate.
