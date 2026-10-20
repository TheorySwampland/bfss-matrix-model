# Binary logarithmic radiation window

Date: 2026-10-20. Batch: 064. Status: the exact original-source radiation and source-exhaustive current bounds now hold in every window of width comparable to $h\log(1/h)$ centered in the Gaussian core. A growing-order compact spectral filter achieves this with the same fixed-order physical flowbox. An elementary compactness argument identifies why the available absolute Fourier-tail estimate cannot reach fixed $Ch$ windows. It does not prove that physical radiation fails in such windows. The deductions await independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no forum, partner unit, or unchanged coefficient certificate was used.

## Result

Keep the original normalized physical source $s_h$, exact reducing channel $W$, source-exhaustive cap $\widehat\beta_h$, and ordered incoming current from [principal radiation](binary-principal-radiation-tensor.md). In the notation of [the preceding window theorem](binary-mesoscopic-radiation-window.md), put

$$
\begin{aligned}
a_h&=\mathscr F_{\rm ch}s_h,&
c_h&=i\sqrt{\frac h{2\pi}},\\
\widehat\beta_h&=c_ha_h+\epsilon_h,&
\|\epsilon_h\|_2&\le Ch^{11/2},\\
\gamma_h&=\widehat\beta_h+r_h,&
\|r_h\|_2&\le Ch^{7/2},\\
j_h(E)&=h^{-1}\operatorname{Re}
\langle\gamma_h(E),\widehat\beta_h(E)\rangle .
\end{aligned}
\tag{1}
$$

Fix $L>0$. Let $t_0>0$ be a fixed buffered regular $P004$ propagation time, as specified below. Choose a fixed $A$ with $A\log2>6$, and, for sufficiently small $h$, define

$$
N_h=\lceil A\log(1/h)\rceil,\qquad
\delta_h=\frac{16N_hh}{t_0},\qquad
I_{c,h}=[E_c-\delta_h,E_c+\delta_h],
\qquad |E_c-E_0|\le L\nu\sqrt h,
\tag{2}
$$

where $E_0=\nu^2/2+4a_0$. The speed and physical buffers are fixed as in the original source construction. Uniformly for every prescribed center in (2),

$$
\boxed{
\begin{aligned}
\|\mathbf1_{I_{c,h}}a_h\|_2
&\ge c_Lh^{9/4}\sqrt{\delta_h}
\asymp h^{11/4}\sqrt{\log(1/h)},\\
\|\mathbf1_{I_{c,h}}\widehat\beta_h\|_2
&\ge c_Lh^{11/4}\sqrt{\delta_h}
\asymp h^{13/4}\sqrt{\log(1/h)},\\
\int_{I_{c,h}}j_h(E)\,dE
&\ge c_Lh^{9/2}\delta_h
\asymp h^{11/2}\log(1/h).
\end{aligned}}
\tag{3}
$$

The comparison symbols in the last expressions describe the scale of the displayed lower bounds, not upper bounds on the actual source or cap. The same displayed lower bounds remain valid for a larger concentric window: apply the source mass bound on the inner window, then use the exact cap identity and the global $r_h$ bound for the larger window. No source or cap is redesigned.

At these centers the exact smoothed resolvent satisfies

$$
\operatorname{Im}
\langle s_h,P_{\rm ch}(H-E_c-i\delta_h)^{-1}s_h\rangle
\ge c_Lh^{9/2}.
\tag{4}
$$

This is a nonzero-imaginary-part statement. Neither (3) nor (4) evaluates the exact channel density at $E_c$.

## Physical input

The accepted finite-time late passage supplies a normalized bright detector $d_h$ in a fixed regular outgoing phase box. Its exact switched action, original radial Gaussian, odd squeezed tangential profile, physical angular sector and full Clifford transport are retained. At the original final time,

$$
u_h=e^{-it_fH/h}s_h
=b_vh^{5/2}d_h+e_h+w_h,\qquad
b_v>0,\qquad \|e_h\|\le Ch^{17/6}.
\tag{5}
$$

The field $w_h$ is outside the buffered matched late $P004$ range and phase box at this finite time. It includes the order-one intact triangle. A finite higher matched cutoff removes its pairing with a detector staying in the smaller box to the required fixed order. It is not discarded globally. The original order-three source discrepancy and other small matched $P$ histories belong to $e_h$; the exact phase is not frozen in obtaining its bound.

The four-history completion gives

$$
\xi_h=W\alpha_h,\qquad
\|\xi_h-d_h\|\le Ch^5.
\tag{6}
$$

All retained histories and exact filtered child spectral components remain in $\alpha_h$. There is no new capture claim about a coefficient after a shrinking energy filter.

Choose $t_0$ so that physical propagation of this smaller detector box for $|\tau|\le t_0$ stays in a larger regular box. The complete positive-current quantum flowbox on this fixed tube has

$$
H\mathcal V_h-\mathcal V_hM_E=h^6R_h,\qquad
d_h=\mathcal V_hD_h+O(h^5),\qquad
c_Lh^{-1/2}\le\|D_h(E)\|^2\le C_Lh^{-1/2}
\tag{7}
$$

on a slightly enlarged Gaussian core. These are the fixed filtered graph bounds of [the local profile](binary-mesoscopic-radiation-window.md#local-energy-profile). The block diagonalization, conormal, Gram, endpoint and energy-dependent switched action are included in $\mathcal V_h$. Its physical residual order remains six in this note. Locality errors on fixed nested collars can be chosen $O(h^6)$.

The new construction changes only the exact scalar spectral filter. In particular it does not require $N_h$ derivatives of the Hamiltonian, an $N_h$-order physical reconstruction, or a growing family of local source graphs.

## Compact filter

For an integer $N\ge2$, let $p_N$ be the $N$-fold convolution of the uniform probability measure on
$[-1/(8N),1/(8N)]$. Define

$$
\psi_N=\mathbf1_{[-3/8,\,3/8]}*p_N .
\tag{8}
$$

This bounded compact filter satisfies

$$
0\le\psi_N\le1,\qquad
\operatorname{supp}\psi_N\subset[-1/2,1/2],
\qquad
\psi_N=1\ \text{on }[-1/4,1/4].
\tag{9}
$$

It is a compact spline of increasing regularity; it need not be $C^\infty$. For every $N\ge2$, its Fourier transform is integrable and the exact functional calculus used below is valid. With
$\widehat\psi(t)=\int e^{-itx}\psi(x)\,dx$,

$$
\widehat\psi_N(t)
=\frac{2\sin(3t/8)}t
\left(\frac{\sin(t/(8N))}{t/(8N)}\right)^N.
\tag{10}
$$

Here and below the quotient at zero is understood by continuity.

For $|t|\ge16N$, the absolute value of the last factor is at most
$(8N/|t|)^N$. Direct integration therefore gives

$$
\int_{|t|>16N}|\widehat\psi_N(t)|\,dt
\le\frac4N\,2^{-N}.
\tag{11}
$$

Two uniform moment bounds control the local comparison:

$$
\int|\widehat\psi_N(t)|\,dt
\le C\log(N+1),\qquad
\int|t|\,|\widehat\psi_N(t)|\,dt
\le C\sqrt N .
\tag{12}
$$

For the second bound, use $|t\widehat\psi_N(t)|\le2|\operatorname{sinc}(t/(8N))|^N$ and change variables to $u=t/(8N)$. On $|u|\le1$, $\operatorname{sinc}u$ is bounded by $e^{-cu^2}$; on $1\le|u|\le2$ its absolute value has a fixed upper bound below one; on $|u|\ge2$ use $|u|^{-1}$. The integral is $O(N^{-1/2})$ before multiplication by $N$. For the first bound, split at $|t|=1$ and $|t|=\sqrt N$, using the same estimates and the factor $2/|t|$. All constants in (11)--(12) are independent of $N$.

## Exact short-time comparison

Set

$$
\psi_{c,h}(E)=\psi_{N_h}((E-E_c)/\delta_h),
\qquad
v_{c,h}=\psi_{c,h}(H)d_h .
\tag{13}
$$

The exact spectral theorem gives

$$
v_{c,h}=\frac1{2\pi}\int
\widehat\psi_{N_h}(t)
e^{it(H-E_c)/\delta_h}d_h\,dt .
\tag{14}
$$

The physical time is $ht/\delta_h$. By (2), the boundary $|t|=16N_h$ corresponds exactly to $|\tau|=t_0$. The contribution of all larger physical times is bounded, using only exact unitarity, by

$$
C N_h^{-1}2^{-N_h}=O(h^6).
\tag{15}
$$

It includes every possible long-time return. It is small because the filter is changing with $h$, not because the physical evolution is assumed to be nonreturning.

For $|t|\le16N_h$, Duhamel in the fixed flowbox gives a pointwise error $Ch^6|t|/\delta_h$. Equation (12) bounds its integrated norm by

$$
C\frac{h^6\sqrt{N_h}}{\delta_h}
\le C\frac{h^5}{\sqrt{N_h}} .
\tag{16}
$$

The fixed-collar error contributes at most
$Ch^6\log(N_h+1)=o(h^5)$. The $O(h^5)$ detector replacement in (7) is passed through the bounded exact filter before this comparison. Therefore

$$
v_{c,h}
=\mathcal V_h(\psi_{c,h}D_h)+O(h^5),
\qquad
|\langle v_{c,h},w_h\rangle|=O(h^5).
\tag{17}
$$

The second assertion uses the same short-time matched phase separation from (5), the same fixed collar bound, and the full long-time estimate (15).

The plateau and support in (9) have lengths bounded independently of $N_h$. Equations (7) and (17) consequently imply

$$
\|v_{c,h}\|\asymp h^{-1/4}\sqrt{\delta_h},
\qquad
\langle v_{c,h},d_h\rangle
\ge c_Lh^{-1/2}\delta_h .
\tag{18}
$$

The last pairing is real and nonnegative because the exact filter is nonnegative. Its lower bound follows from the local plateau, not from a pointwise assumption about the global channel transform.

Using (5),

$$
\begin{aligned}
\operatorname{Re}\langle v_{c,h},u_h\rangle
&\ge c_Lh^2\delta_h
-Ch^{31/12}\sqrt{\delta_h}-Ch^5\\
&\ge c_L' h^2\delta_h .
\end{aligned}
\tag{19}
$$

The first error relative to the leading term is
$O(h^{1/12}/\sqrt{N_h})$; the second is $O(h^2/N_h)$. The growing filter order has not consumed the positive $1/12$ passage margin.

Filter the already completed detector using exact intertwining:

$$
\widetilde v_{c,h}
=\psi_{c,h}(H)\xi_h
=W\psi_{c,h}(K)\alpha_h,\qquad
\|\widetilde v_{c,h}-v_{c,h}\|\le Ch^5.
\tag{20}
$$

It lies in the original reducing channel and has exact energy support inside $I_{c,h}$. Normalize it and back-propagate by $t_f$. Cauchy--Schwarz then gives

$$
\|\mathbf1_{I_{c,h}}a_h\|_2
\ge
\frac{\operatorname{Re}\langle\widetilde v_{c,h},u_h\rangle}
{\|\widetilde v_{c,h}\|}
\ge c_L h^{9/4}\sqrt{\delta_h}.
\tag{21}
$$

This proves the first line of (3) with the full physical spectral measure retained through every comparison.

## Current consequence

Let $B_{c,h}=\|\mathbf1_{I_{c,h}}\widehat\beta_h\|_2$. Equation (1) yields

$$
\begin{aligned}
B_{c,h}
&\ge c_Lh^{11/4}\sqrt{\delta_h},\\
\int_{I_{c,h}}j_h(E)\,dE
&\ge h^{-1}\left(B_{c,h}^2-Ch^{7/2}B_{c,h}\right)\\
&\ge
\left(1-C\frac{h^{1/4}}{\sqrt{N_h}}\right)
h^{-1}B_{c,h}^2
\ge c_Lh^{9/2}\delta_h .
\end{aligned}
\tag{22}
$$

Thus the full unchanged source-exhaustive cap has positive integrated current in every logarithmic window. The exact positive source channel spectral measure also gives (4), since the Poisson kernel is at least $1/(2\delta_h)$ on $I_{c,h}$.

There is a positive-measure bright subset in each such window. Exclude fibers on which
$\|r_h(E)\|>\|\widehat\beta_h(E)\|/2$ or
$\|\epsilon_h(E)\|>\|\widehat\beta_h(E)\|/2$.
Their total cap mass is $O(h^7)$, whereas the window mass is at least
$c h^{13/2}N_h$. Removing also fibers with
$\|\widehat\beta_h(E)\|^2<B_{c,h}^2/(8\delta_h)$ leaves at least half the actual cap mass in the window. On this subset, almost everywhere,

$$
\|a_h(E)\|\ge c_Lh^{9/4},\qquad
\|\widehat\beta_h(E)\|\ge c_Lh^{11/4},\qquad
j_h(E)\ge c_Lh^{9/2}.
\tag{23}
$$

The same subset carries a fixed positive fraction of the actual source channel mass there. As before, no lower bound on its Lebesgue measure or membership of the chosen center is asserted.

## Fixed-width limitation

The absolute-tail argument has a precise obstruction at fixed $Ch$ width. Scale energy by $s=(E-E_c)/h$ and fix constants $C,t_0,c>0$. Consider any family of filters satisfying

$$
0\le f_h\le1,\qquad
\operatorname{supp}f_h\subset[-C,C],\qquad
\int f_h(s)\,ds\ge c,
\qquad
\widehat f_h\in L^1.
\tag{24}
$$

There is a constant $\varepsilon(C,t_0,c)>0$ such that

$$
\boxed{
\int_{|t|>t_0}|\widehat f_h(t)|\,dt
\ge\varepsilon(C,t_0,c).}
\tag{25}
$$

To prove this, suppose a sequence violates (25). Weak-* compactness in
$L^\infty([-C,C])$ gives a subsequential limit $f$ with the same nonnegativity, support and positive integral. Testing against $e^{-its}$ gives pointwise Fourier convergence. Bounded support and bounded mass give equicontinuity in $t$, hence locally uniform convergence. Vanishing absolute tails then imply $\widehat f(t)=0$ for $|t|>t_0$. But
$\widehat f(z)=\int_{-C}^Ce^{-izs}f(s)\,ds$ is an entire function. Its vanishing on a real open interval forces it to vanish identically, contradicting $\widehat f(0)\ge c$.

The natural raw bright overlap at width $Ch$ is only $O(h^3)$. An absolute Fourier-tail bound bounded away from zero cannot be paired with the norm-one complement $w_h$ to prove that overlap. The signed short-time phase separation does not estimate the total variation of its spectral leakage outside the window.

Equation (25) is a limitation of this specific use of unitarity and absolute Fourier tails. It is not a lower bound on the actual operator tail or its pairing with $s_h$: oscillatory cancellation and source-specific propagation might make either much smaller. Consequently it does not disprove $Ch$-window radiation, smaller-window radiation, or a pointwise lower bound. Such a result needs a new physical estimate on the complete returning field, a suitable source-restricted global energy graph, or another mechanism that exploits the actual spectral cancellation.

## Actual clock budget

The alternative global graph route can be stated for the actual completion error with a substantially relaxed power budget. Retain its complete physical Cook defect, including the terminal channel birth and every collar term:

$$
e_h=Wa_{\rm out,h}-J_0f_h
=\frac ih\int_0^\infty e^{itH/h}\mathcal F_h^\sharp(t)\,dt,
\qquad
\|\mathcal F_h^\sharp(t)\|\le Ch^6(1+t)^{-3},
\qquad
\|e_h\|\le Ch^5.
\tag{26}
$$

Let $\Pi$ be a fixed smooth strictly open channel cutoff commuting with $K$, with every outer momentum bounded away from zero. On its energy representation $T_K=ih\partial_E$. A sufficient source-specific estimate is, for some fixed $\varepsilon>0$,

$$
\boxed{
\int_0^\infty
\|(T_K-t)\Pi W^*\mathcal F_h^\sharp(t)\|\,dt
\le Ch^{3/2+\varepsilon}.}
\tag{27}
$$

It must include membership in the closed time-operator graph. The exact Cook identity and
$T_Ke^{itK/h}=e^{itK/h}(T_K-t)$ would then give

$$
\|T_K\Pi W^*e_h\|\le Ch^{1/2+\varepsilon},
\qquad
\|\mathscr F_K\Pi W^*e_h\|_\infty
\le Ch^{9/4+\varepsilon/2}+Ch^5
=o(h^{9/4}).
\tag{28}
$$

The last implication is the one-dimensional Hilbert-valued Sobolev estimate, using $\|\Pi W^*e_h\|\le Ch^5$. This is exactly the precision needed for the new local bright signal. The explicit $t$ term in (27) is already $O(h^6)$ before division by $h$, so it is harmless at this budget. The unknown bound allows a loss approaching $h^{-9/2}$ relative to the $h^6$ source. No such source-restricted strong graph bound has yet been proved.

The known physical fractional moment does not supply (27). The [actual terminal estimate](binary-completed-source-real-boundary.md#dyadic-terminal-estimate) gives
$\|\rho^\theta\chi(H)\mathcal F_h^\sharp(t)\|\le C_\theta h^6(1+t)^{\theta-3}$ for every fixed $\theta<1$. The [prepared endpoint](binary-quadratic-clock-comparison.md#same-history-and-prepared-endpoint) explicitly proves the half-position estimate for $e_{0,h}=\chi_0(H)e_h$. Its proof extends to every fixed $0\le\theta<1$:

$$
\boxed{\|\rho^\theta e_{0,h}\|\le C_\theta h^5.}
\tag{29}
$$

For that extension, interpolate the energy-filtered linear position-growth estimate in the first cited note, obtaining
$\|\rho^\theta e^{itH/h}\chi_1(H)f\|
\le C_\theta(\|\rho^\theta f\|+(1+t)^\theta\|f\|)$.
Apply it to the actual filtered defect and integrate
$h^{-1}h^6(1+t)^{\theta-3}$. The global energy factors remain nested as in the displayed half-moment proof.

The terminal dyadic estimate costs $[1-2^{\theta-1}]^{-1}$ and fails to give the first physical moment at $\theta=1$. More basically, (29) is a spatial moment before applying $W^*$; it is not an energy Sobolev bound afterward. The available quadratic clock identity is bounded on captured seed seminorms, so it cannot be polarized into the unrestricted output norm in (27). Its mixed identity still contains the complete physical residence term where the exterior clock commutator equals $-I$ in the compact core. Writing the defect as a temporal coboundary moves that term to the actual prepared endpoint and does not remove it.

## Scope

The compact-filter construction reaches $h\log(1/h)$ while retaining a fixed sixth-order physical residual and fixed propagation time. This is stronger than taking an exponent $a<1$ increasingly close to one in the preceding theorem, whose constants and required finite derivative order were not uniform in that limit.

The current and resolvent conclusions still concern the unchanged original source and source-exhaustive cap. Exact energy filtering is applied only to a detector already lying in the constructed reducing channel. The physical clock return term from [the pointwise bridge](binary-mesoscopic-radiation-window.md#remaining-pointwise-bridge) remains present. Neither the present estimates nor the [two-column local radiation interface](binary-two-column-radiation.md) establish a value of the full global channel density at a prescribed energy or injectivity on the complete core matching kernel.
