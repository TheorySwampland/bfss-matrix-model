# Stationary high-energy observation

Date: 2026-10-14. Status: an exact stationary matching identity, a conditional radiation bound, and a fixed-angular-type core quasimode obstruction. The quasimodes are for the actual physical SU(3) Hamiltonian after its exact dilation. They are not eigenfunctions and are not asserted to lie in the Hermitian matching kernel.

Batch 033 continuation: [polynomial-time core quasimodes](polynomial-time-core-quasimode.md) use the complete ambient parabolic linear flow and a finite Hermite expansion to obtain actual compact residual $O(h^{1+\epsilon})$ for every fixed $\epsilon<1/8$, in the negative signed sector. The [conormal-adapted chart](conormal-adapted-core-matching.md) puts the filtered core vector exactly in the radiation kernel while retaining its conservative defect. Neither construction supplies a matching zero.

The unit [ENTRY.md](../ENTRY.md) was reread in full. This note uses the [finite core radiation matrix](finite-core-radiation-matrix.md), its [fixed-coordinate reconstruction](matching-kernel-energy-derivative.md), and the [high-energy radiation scale](high-energy-radiation-scale.md). The compact classical orbit is the principal-embedding orbit of [the breathing calculation](high-energy-orbit-stability.md); its stability calculation is not repeated. The new point is the fixed-sector stationary construction and the precise estimate still needed between local packet conversion and matching.

## Result

Fixed total angular type does not supply the missing high-energy mass transport to a regular triangle crossing. In the fixed ordinary type

$$
\lambda_0=(6,6,6,0),
\tag{1}
$$

there are a fixed conjugation sign, a sequence $h_n\downarrow0$, and normalized actual physical vectors $u_n$ such that

$$
P_{h_n}=-\frac{h_n^2}{2}\Delta+V_4+h_nV_F,
\qquad
\|(P_{h_n}-1)u_n\|=o(h_n),
\tag{2}
$$

while their mass remains in a fixed compact region of the core-scaled configuration space. Their principal semiclassical support can be restricted to the compact group saturation of a noncommuting trapped orbit. The conjugation sign is fixed after subsequence selection; no assertion of this construction in both prescribed signs is needed.

Consequently, for a uniformly bounded detector $B_h$ supported in the distant regular channel region $|x|\gtrsim h^{-1}$, an estimate

$$
\boxed{
\|u\|\le C\left(\|B_hu\|
+h^{-1}\|(P_h-1)u\|\right)
}
\tag{3}
$$

cannot hold with $C$ independent of $h$, even in the one fixed sector (1) and the selected fixed sign. The same conclusion holds for a detector whose microlocal support misses the entire trapped core saturation.

This does not rule out a weaker estimate with growing constants, nor an estimate restricted specifically to the exact Hermitian matching kernel. It does rule out deriving the needed global mass observation from a uniform nontrapping-type stationary estimate at loss $h^{-1}$. The local prepared-packet laws do not address this obstruction.

For the actual finite matching matrix, a different exact statement holds. Its reconstruction satisfies

$$
(H_3-E)\Psi_Ex=J_E^*M_Ex,
\qquad
M_E=A_E-iT_E^*T_E.
\tag{4}
$$

Thus on $\ker A_E$ the stationary defect is $-iJ_E^*T_E^*T_Ex$. Section [Matching estimate](#matching-estimate) turns a specified mass-coverage bound and a specified stationary transmission bound into a lower bound for $T_E|_{\ker A_E}$. Neither of those two inputs is supplied by a local prepared-packet transition coefficient.

## Scale and moment map

The exact core dilation is

$$
X=E^{1/4}x,\qquad h=E^{-3/4},\qquad
E^{-1}H_3\simeq P_h.
\tag{5}
$$

On compact $x$ sets, the principal Hamiltonian is the scalar function

$$
p(x,\xi)=\frac12|\xi|^2+V_4(x).
\tag{6}
$$

The fermion potential is a matrix subprincipal term on that scale. It must be retained in quantum propagation, but does not change the principal characteristics on a compact core region.

In one fixed ordinary angular type, every total angular generator has bounded operator norm on its finite magnetic factor. If $J^{\mathrm{orb}}_{ij}$ is the orbital generator and $S_{ij}$ the fixed finite fermionic matrix, then

$$
hJ^{\mathrm{orb}}_{ij}u
=h(J^{\mathrm{tot}}_{ij}-S_{ij})u=O(h)
\tag{7}
$$

in norm. Exact Gauss invariance gives the analogous relation for the gauge generators. Every compact-core principal measure of a normalized fixed-type family is therefore supported on

$$
\mathcal J_{ij}(x,\xi)
=\operatorname{Tr}(x_i\xi_j-x_j\xi_i)=0,
\qquad
\mathcal G(x,\xi)=\sum_i[x_i,\xi_i]=0.
\tag{8}
$$

Equation (8) is a zero-momentum condition, not a requirement that the matrices commute. A fixed angular type also does not make an individual vector's scalar measure invariant under all spatial rotations. Rotation invariance can be obtained by averaging the full magnetic multiplet; it is not needed below.

## Trapped core

Take the principal SU(2) embedding in SU(3), with Hermitian generators $[T_i,T_j]=i\epsilon_{ijk}T_k$. Let

$$
x_i(t)=q(t)T_i\quad(i=1,2,3),\qquad
x_i(t)=0\quad(i>3),\qquad
\ddot q=-2q^3.
\tag{9}
$$

With turning amplitude $3^{-1/4}$ this orbit has principal energy one in the stated trace normalization. Both moment maps in (8) vanish: the gauge terms are commutators of proportional matrices, and the spatial terms cancel by symmetry of $\operatorname{Tr}T_iT_j$.

Write $\gamma$ for the compact phase-space orbit and $\mathcal S$ for its saturation under gauge and spatial rotations. For $q\ne0$ the matrices in (9) are noncommuting. At $q=0$ they meet the singular collision configuration, rather than a regular separated Cartan triangle. Thus $\mathcal S$ is an invariant compact set on the constrained energy shell that misses every regular commuting triangle crossing at finite separated shape.

The group-and-period average

$$
\mu_\gamma(a)=\frac1{\operatorname{Per}(\gamma)}
\int_0^{\operatorname{Per}(\gamma)}\int_G
a(g\gamma(t))\,dg\,dt
\tag{10}
$$

is an invariant probability measure satisfying the energy, gauge, and zero-angular-momentum constraints. This already defeats a geometric-control assertion based solely on those principal constraints. The construction below supplies actual fixed-sector quasimodes, so the obstruction is not only a formal choice of a classical measure.

No stability premise is used. The known parabolic degeneracy of this embedding does not prevent propagation over each fixed finite time. The time length will tend to infinity only through a diagonal choice of smaller $h$.

## Fixed-sector seed

The angular label is fixed at (1). Central and fermionic compatibility must be checked before projecting a packet near the special orbit. We do this at nearby generic configurations and take $h$ small only after the generic configuration has been fixed.

View a configuration as a linear map $x:\mathbb R^9\to\mathfrak{su}(3)\simeq\mathbb R^8$. There are generic configurations, arbitrarily close to the turning configuration of (9), for which the effective gauge-and-rotation action is free. Here is a direct stabilizer check.

Take $x$ of rank eight and let $C=xx^t$ have simple spectrum. If $(g,R)$ stabilizes $x$, then $\operatorname{Ad}_g$ commutes with $C$. An orthogonal matrix commuting with a simple-spectrum real symmetric matrix is diagonal with entries $\pm1$ in its eigenbasis; hence $\operatorname{Ad}_g^2=I$. A nonidentity inner involution of $\mathfrak{su}(3)$ has eigenspace dimensions $4+4$. Symmetric matrices commuting with one such involution form a space of dimension $10+10=20$, and its conjugacy class has dimension four. Their union therefore has dimension at most $24<36=\dim\operatorname{Sym}(8)$. A generic simple-spectrum $C$ commutes with no such nonidentity inner involution.

It follows that $g$ is central. Then $xR=x$ forces $R$ to be identity on the eight-dimensional row space of $x$; its remaining one-dimensional action is also identity because $\det R=1$. The full stabilizer in $\mathrm{SU}(3)\times\mathrm{Spin}(9)$ is therefore just

$$
Z_3\times\{\pm1\}.
\tag{11}
$$

Rank-eight configurations with the stated Gram property are dense. Rescaling a nearby configuration by a scalar close to one preserves this property and can impose $V_4(x)=1$.

The gauge center acts trivially on the fermion Clifford module: its lift acts trivially on the Clifford generators and could only be $\pm I$, while its order divides three. The nontrivial Spin(9) center acts as fermion parity, up to the fixed overall convention, and both eigenspaces are nonzero. The integral type (1) has central character $+1$. Choose a nonzero linear map

$$
T:V_{\lambda_0}\longrightarrow\mathscr F_{3,+}
\tag{12}
$$

into the matching central eigenspace. Since (11) is the complete stabilizer, this is exactly the required stabilizer intertwiner; no additional unverified isotropy constraint remains.

For a fixed generic configuration $x_n$, choose a local normal slice $s$ and a compact Gaussian amplitude $a_h(s)$ of width $\sqrt h$. On its saturated tubular neighborhood set

$$
v_{h,v}^{(n)}((g,k)(x_n+s))
=D_{\mathscr F}(g,k)\,T\,D_{\lambda_0}(k)^{-1}v\;a_h(s).
\tag{13}
$$

Equation (12) makes this well-defined under (11). Extended by zero after a smooth slice cutoff, it is exactly gauge invariant and belongs to the ordinary $\lambda_0$ isotypic space. The map $v\mapsto v_{h,v}^{(n)}$ is a nonzero representation intertwiner, hence injective. Normalize any nonzero column.

For each fixed $n$, all slice coefficients are smooth with finite bounds. The Gaussian has semiclassical momenta of size $\sqrt h$, potential variation of size $\sqrt h$, and fixed group derivatives. Since $V_4(x_n)=1$,

$$
\|v_h^{(n)}\|=1,
\qquad
\|(P_h-1)v_h^{(n)}\|=O_n(\sqrt h),
\tag{14}
$$

and its principal support is $G\cdot(x_n,0)$. No constant in (14) is asserted uniform as $x_n$ approaches the singular orbit.

## Diagonal time average

Set $T_n=n$, and choose $x_n$ so close to the turning point of $\gamma$ that the principal trajectories from $G\cdot(x_n,0)$ remain within $1/n$ of $\mathcal S$ for $|t|\le n$. This follows from continuous dependence of the smooth Hamiltonian flow over each fixed finite interval. It does not require stability for times increasing uniformly with $h$.

For fixed $n$, propagate the exact seed by

$$
U_h(t)=e^{-itP_h/h}.
$$

On a compact phase-space neighborhood of those trajectories the principal symbol is scalar and smooth, and $V_F$ is a bounded smooth matrix. A finite-time local parametrix has phase generated by (6) and matrix amplitude transported by the subprincipal coefficient. Its residual can be made arbitrarily small in powers of $h$ on this fixed interval; Duhamel's formula and exact unitarity transfer the localization to $U_h(t)v_h^{(n)}$. No long-time uniform parametrix is being used.

In particular, if $A_n$ is a bounded microlocal cutoff equal to identity near those trajectories and supported in a slightly larger neighborhood of $\mathcal S$, then

$$
\sup_{|t|\le n}
\|(1-A_n)U_h(t)v_h^{(n)}\|=o_n(1).
\tag{15}
$$

All the trajectories lie in one fixed compact configuration set. A configuration cutoff equal to one on a larger fixed set also satisfies (15).

Fix nonzero $\chi\in C_c^\infty((-1,1))$ and define, for a real spectral center $e$,

$$
w_{n,h}(e)=\int_{\mathbb R}\chi(t/n)
e^{ite/h}U_h(t)v_h^{(n)}\,dt.
\tag{16}
$$

The averaging preserves the exact gauge and angular sector. The smooth compactly supported seed is in the operator domain; exact evolution preserves that domain, and the compact time integral is a Bochner integral in its graph norm. Thus the residual below is an actual operator-domain residual. Fourier Plancherel gives

$$
\begin{aligned}
\int_{\mathbb R}\|w_{n,h}(e)\|^2\,de
&=2\pi hn\|\chi\|_2^2,\\
\int_{\mathbb R}\|(P_h-e)w_{n,h}(e)\|^2\,de
&=\frac{2\pi h^3}{n}\|\chi'\|_2^2.
\end{aligned}
\tag{17}
$$

The second identity follows by integrating the time derivative onto $\chi(t/n)$. For $B_n=1-A_n$, the same identity gives

$$
\int_{\mathbb R}\|B_nw_{n,h}(e)\|^2\,de
=2\pi h\int_{\mathbb R}|\chi(t/n)|^2
\|B_nU_h(t)v_h^{(n)}\|^2\,dt
=o_n(hn).
\tag{18}
$$

There is also concentration of the averaging norm in $I_n=(1-1/n,1+1/n)$. To see it, use the spectral measure of $v_h^{(n)}$: (14) makes its mass outside $(1-1/(2n),1+1/(2n))$ tend to zero. For the remaining spectral values, the time Fourier transform of $\chi(t/n)$ has Schwartz tails at the fixed gap $1/(2n)$. Thus

$$
\int_{\mathbb R\setminus I_n}\|w_{n,h}(e)\|^2\,de=o_n(hn).
\tag{19}
$$

Choose $h_n$ sufficiently small, after $n,x_n,A_n$ have been fixed, so that (19) is at most $1/n$ of the total norm integral and (18) is at most $1/n^2$ of it. Also require $h_n\downarrow0$. On $I_n$, compare the integral of

$$
\frac{n^2}{h_n^2}\|(P_{h_n}-e)w_{n,h_n}(e)\|^2
+n^2\|B_nw_{n,h_n}(e)\|^2
\tag{20}
$$

with the integral of $\|w_{n,h_n}(e)\|^2$. Equations (17)–(19) bound their ratio independently of $n$. Therefore there is $e_n\in I_n$ with nonzero $w_{n,h_n}(e_n)$ for which, after normalization,

$$
\|u_n\|=1,\qquad
\|(P_{h_n}-e_n)u_n\|\le C_\chi\frac{h_n}{n},
\qquad
\|B_nu_n\|\le\frac{C_\chi}{n}.
\tag{21}
$$

This norm-selection step is needed: a time average can have very small norm at a preassigned spectral center, so the residual estimate cannot be divided by an unproved lower bound there.

Because charge conjugation commutes with $P_h$ and the ordinary projector, decompose each $u_n$ into its two signs. One component has norm at least $1/\sqrt2$. Select it, normalize, and pass to a subsequence on which its sign is fixed. Use a conjugation-invariant compact core cutoff, or the union of the two conjugate microlocal neighborhoods, in (18). The bounds (21) then change only by a fixed factor. This produces one fixed sign, not an unproved assertion about both signs.

Finally, the nearby centers $e_n\to1$ can be made exactly one by homogeneity. Under $x=e_n^{1/4}y$,

$$
e_n^{-1}P_{h_n}\simeq P_{\widetilde h_n},
\qquad \widetilde h_n=h_ne_n^{-3/4}.
\tag{22}
$$

The dilation commutes with all the imposed symmetries and tends to identity in core coordinates. Renaming $\widetilde h_n$ as $h_n$ gives (2), with the same compact localization. This is a diagonal $o(h)$ construction. It supplies no uniform logarithmic-time estimate, no specified decay rate beyond that sequence, and no quantum eigenvalue.

## Observation consequence

Let $K$ be a fixed compact configuration set containing the preceding core localization. If $\|B_h\|\le C_B$ and $B_h=B_h(1-\chi_K)$, then (21) gives $\|B_{h_n}u_n\|\to0$. This includes bounded finite-occupation triangle detectors whose spatial supports have $|x|\asymp h^{-1}$. Substituting these vectors into (3) makes its right side tend to zero while its left side is one. Thus (3) is false in the exact fixed type and sign constructed above.

The counterexample also survives a fixed energy filter. If $f\in C_c^\infty((0,\infty))$ equals one near energy one, spectral calculus gives $\|(1-f(P_h))u_n\|\le C_f\|(P_h-1)u_n\|=o(h_n)$. Replacing $u_n$ by the normalized $f(P_{h_n})u_n$ preserves the symmetries, residual bound, and vanishing remote observation.

In original units the quasimodes have energies $\mathcal E_n=h_n^{-4/3}\to\infty$, core size $O(\mathcal E_n^{1/4})$, and residual

$$
\|(H_3-\mathcal E_n)\widetilde u_n\|
=o(\mathcal E_n^{1/4}).
\tag{23}
$$

Equation (23) is not a small absolute-error eigenstate approximation for the fixed unscaled Hamiltonian. The meaningful conclusion here is the scaled $o(h)$ obstruction to (3). It neither produces a nonzero vector in $\ker A_E$ nor estimates $T_E$ on that space.

For actual high-energy eigenstates, the moment-map constraints and compact-core transport alone still allow concentration on $\mathcal S$. The quasimodes show why excluding that concentration requires additional quantitative information; they do not prove that a sequence of eigenstates with this concentration exists.

## Matching estimate

Fix an energy and one of the finite ordinary reducing sums covered by the exact matching construction. In its fixed chart let

$$
J_Eu=(P_L\operatorname{tr}_\Sigma u,
P_{Z_E}u_{\mathrm{int}}),
\tag{24}
$$

where $Z_E$ is the retained interior Dirichlet pole space. Let $\Psi_Ex$ be the complete regular interior plus outgoing exterior reconstruction with high boundary equations solved. Its defining variational identity is

$$
q_H(v,\Psi_Ex)-E\langle v,\Psi_Ex\rangle
=\langle J_Ev,M_Ex\rangle
\tag{25}
$$

for compactly supported physical form tests. Indeed, tests in $\ker J_E$ annihilate the left side by the reconstruction equations, and an extension of a general finite coordinate gives the finite matching form. Equation (25) includes the interior pole residual and the interface conormal defect. This proves (4), with $J_E^*$ interpreted as a form-dual map rather than an unbounded pointwise delta function.

Choose a local physical test norm $\mathcal V_E$ containing the interface and pole support, and write

$$
D_E=\|J_E\|_{\mathcal V_E\to\mathbb C^{n_E}}\,\|T_E\|.
$$

On the Hermitian matching kernel,

$$
\boxed{
\|(H_3-E)\Psi_Ex\|_{\mathcal V_E'}
\le D_E\|T_Ex\|,\qquad x\in\ker A_E.
}
\tag{26}
$$

This is an actual structural estimate: small radiation on $\ker A_E$ produces a small stationary defect of the full reconstructed field, with the stated chart-dependent factor. No uniform bound for $D_E$ has been proved.

Let $\chi_E$ be one on the bounded interior and a full interface collar, and set

$$
N_E(x)=\|\chi_E\Psi_Ex\|_2.
\tag{27}
$$

This is a positive norm on the finite coordinate space. If the reconstructed field vanishes on that whole region, its boundary value and interior pole coordinate vanish, hence $J_E\Psi_Ex=x=0$. The norm (27) avoids comparing radiation to an arbitrarily rescaled coordinate basis.

For a proposed triangle or channel detector $B_E$, the following two estimates would suffice:

$$
\begin{aligned}
N_E(x)&\le C_{\mathrm{cov}}(E)
\left[\|B_E\Psi_Ex\|
+r(E)\|(H_3-E)\Psi_Ex\|_{\mathcal V_E'}\right],\\
\|B_E\Psi_Ex\|&\le C_{\mathrm{out}}(E)\|T_Ex\|
+s(E)\|(H_3-E)\Psi_Ex\|_{\mathcal V_E'},
\qquad x\in\ker A_E.
\end{aligned}
\tag{28}
$$

The first is stationary mass coverage of the genuine matching reconstruction. The second is stationary transmission to actual distorted outgoing amplitudes, including all coherent returns and the exterior reconstruction. Combining (26) and (28) gives the precise conditional estimate

$$
\boxed{
\|T_Ex\|\ge
\frac{N_E(x)}{
C_{\mathrm{cov}}(E)
\left[C_{\mathrm{out}}(E)+(r(E)+s(E))D_E\right]},
\qquad x\in\ker A_E.
}
\tag{29}
$$

Finite constants in (28) at each relevant energy would already exclude the joint kernel there; quantitative high-energy control requires corresponding control of those constants. Neither line of (28) is established by the local packet work. The constructed quasimodes rule out one proposed unrestricted route to the first line, namely a uniform estimate of the form (3). They do not disprove (28) on its much smaller, globally matched domain.

In particular, compact core quasimodes must not be inserted into $\ker A_E$ by declaration. Relating their small differential residual to a finite matching coordinate requires a reference inverse or a matching error estimate. Its large near-resonant constants can carry precisely the core trapping exposed above.

## Propagation distance

The vacuum-based exterior inverse has the necessary onset $R(E)\gtrsim E$, and the fixed-parent channel tower has turning radii of that order. Under (5), that is the remote scale

$$
R_x(E)\gtrsim E^{3/4}=h^{-1}.
\tag{30}
$$

The finite-occupation regular channel scale has semiclassical parameter $h_{\mathrm{ch}}=E^{-3/2}=h^2$. A time of order one in that channel scaling corresponds to a time of order $h^{-1}$ in the core scaling. For the core principal Hamiltonian (6), $p=1$ gives $|\dot x|=|\xi|\le\sqrt2$. Any principal trajectory traveling from a fixed compact core to radius $ch^{-1}$ therefore takes at least

$$
T_{\mathrm{core}}\ge\frac{ch^{-1}-O(1)}{\sqrt2}.
\tag{31}
$$

Equation (31) is a statement about this classical flow, not finite propagation speed of the Schrödinger equation. It makes clear why a fixed-time compact-core parametrix and a separate local channel passage do not automatically compose into (28). Uniform propagation through the intervening scales, including growing occupations and collision neighborhoods, is required. Moreover, $hV_F(x)$ is no longer uniformly subprincipal at $|x|\asymp h^{-1}$, so the compact-core symbol cannot simply be extrapolated to the channel interface.

## Remaining alternative

The local triangle calculation addresses a specified prepared family once it reaches a regular crossing. A stationary eigenstate could instead place its dominant mass in the trapped noncommuting core, in a binary-channel regime with growing internal and relative angular actions, or in polarizations that do not follow the observed triangle-to-long-pair path. The first alternative now has the actual quasimode obstruction above. The second is compatible with the admitted fixed-parent channel tower; fixed total type does not bound its separate actions. The frozen $\mathbf{35}_S$ subspace of [moving bend algebra](moving-bend-channel-algebra.md) demonstrates the third alternative at the coefficient-model level, without being asserted to be an exact BFSS invariant subspace.

These are different possible failures of mass coverage or transmission, not constructions of BFSS eigenstates. An absence argument based on local crossings must establish the estimates in (28), or replace them by another globally propagated observation controlling every alternative on $\ker A_E$. The exact finite matching problem remains undecided.

The subsequent [core quasimode matching calculation](core-quasimode-matching.md) makes this distinction quantitative. A compact cutoff of the constructed quasimodes has zero coordinate in a pole-free unaugmented boundary chart and forces reference amplification. Retaining a fixed scaled window of interior Dirichlet modes instead exposes an $o(h)$ singular value in an exact finite matching matrix with a physical trace norm. Explicit radiation-norm and Hermitian-gap estimates are still required to relate that approximate vector to $\ker A_E$; a nonnegative core–lead model shows why even a near-real outgoing pole need not force a Hermitian crossing.

The subsequent [stationary core transmission calculation](stationary-core-transmission.md) proves quantitative coverage of genuine matching reconstructions by a complete exterior collar, with loss $C(1+\sqrt E\,R^{-7/2})e^{C(1+R^3)}$ and the exact interface/pole source retained. It does not prove coverage by a regular-crossing subset. Infinitely many actual radiation-free exterior Poisson fields show that collar-to-radiation control must use the Hermitian core matching condition. The remaining transmission estimate on that kernel is still open.

The subsequent [core-sign construction](extremal-angular-selection.md#core-sign) gives an explicit principal-orbit stabilizer intertwiner with negative canonical conjugation sign in $(6,6,6,0)$. The existing quasimode construction can therefore retain that sign throughout. In that same sector the genuine regular-tube long-pair projector vanishes exactly; this removes one proposed detector, without producing an eigenstate or a matching-kernel vector.
