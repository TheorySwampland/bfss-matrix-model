# Triangle–pair transition

Date: 2026-10-13. Status: explicit finite-fiber selection and normalized matrix coefficients at a regular collinear SU(3) configuration. The calculation resolves the order-$h$ Hamiltonian coefficient itself; it is not inferred from an $O(h)$ comparison bound. No propagation theorem, radiation positivity, parent-sector occurrence, or positive-eigenvalue conclusion follows. The analytic deduction awaits independent review.

The unit [ENTRY.md](../ENTRY.md) was reread in full. The source convention is the accepted threshold manuscript at the version recorded in [input/README.md](../input/README.md), specifically `eq:square` in [the charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex) and `fast:gauge-momentum`, `fast:neutral-square` in [the exact slice calculation](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). This is a targeted continuation of [the occupation comparison](high-energy-occupation-comparison.md) and [the linear-graph orbit](linear-graph-choreography.md).

## Result

Let the labeled centers, before the irrelevant center-of-mass translation, be

$$
c_1=-a e,\qquad c_2=z\eta,\qquad c_3=b e,\qquad
a,b>0,\quad s=a+b,\quad \eta\perp e,\quad |\eta|=1.
\tag{1}
$$

Use the fixed-$e$ spectral slice, $t_e=0$, and $h=L^{-3/2}$ in the scaled Hamiltonian $H_3/L$. At $z=0$ the common triangle–pair fast energy is $2s$.

* On **every** collinear fast energy eigenspace, the order-$h$ resonant Hamiltonian has no matrix element between different total occupations on the root planes. The bosonic cubic is zero, the three-root Yukawa part has a chirality obstruction, and the resonant connection acts within those occupations. This statement includes all Clifford decorations and accidental frequency coincidences.
* The surviving order-$h$ Yukawa part converts a boson into a same-charge, same-edge fast fermion and acts nontrivially on the Cartan Clifford factor. Thus the pure bosonic triangle is not an invariant subspace even at the event.
* The direct triangle–pure-bosonic-pair coefficient is nonzero to first order in $z$ for suitable polarizations. Both potential and gauge kinetic terms contribute. With the normalization below, its tensor is

$$
\boxed{
\langle P_{k,g},(H_3/L)T_{i,j,g}\rangle
=\frac{hz}{\sqrt{2abs}}
\left[-\delta_{ij}\eta_k+
\frac{s}{a}\eta_i\delta_{jk}+
\frac{s}{b}\eta_j\delta_{ik}\right]
+O(hz^2)+O(h^2).
}
\tag{2}
$$

Here the $O(h^2)$ statement concerns smooth finite-occupation matrix coefficients with bounded semiclassical slow momentum on a compact regular chart. It is not an operator-norm claim on the unbounded full slow Hilbert space. The states and phase convention are specified below. If $i=j=f$ with $f\perp e,\eta$, and $k=\eta$, the displayed coefficient is simply $-hz/\sqrt{2abs}$.

The resonant occupation includes the double-short-pair sector as well as the triangle and longest-root pair. The exact classification, including exceptional length ratios, is recorded in [the resonant channel note](resonant-triangle-channel.md). Equation (2) cannot be used as a closed two-state model.

Including a specific mixed fermionic output gives a stronger pure-source statement: for $a\ne b$, the first transverse derivative from the **entire purely bosonic triangle space**, both orientations and the complete Cartan Clifford factor, into other resonant occupations is injective. For $a=b$ and one prescribed bend direction, its kernel has one fast bosonic dimension, tensored with the Cartan Clifford module. This is still a restriction on the input, not a kernel calculation on the full decorated triangle block.

## Normalization

Use traceless Hermitian matrices with scalar product $\operatorname{Tr}(XY)$ and real bracket $(XY-YX)/i$, exactly as in the adopted source. For $a<b$, take the orthonormal real color basis

$$
X_{ab}=\frac{E_{ab}+E_{ba}}{\sqrt2},\qquad
Y_{ab}=\frac{-i(E_{ab}-E_{ba})}{\sqrt2}.
$$

For each transverse spatial component, write the complex matrix entry and its momentum as

$$
t_{ab}=\frac{q_{ab,x}-iq_{ab,y}}{\sqrt2},
\qquad
p_{ab}=\frac{p_{ab,x}-ip_{ab,y}}{\sqrt2}.
$$

The unit bosonic creators $B_{ab,r}^\dagger$ have oriented charge $\alpha_{ab}$. At collinearity,

$$
t_{ab,r}=\frac{B_{ab,r}^\dagger+B_{ba,r}}{\sqrt{2r_{ab}}},
\qquad
p_{ab,r}=i\sqrt{\frac{r_{ab}}2}
(B_{ab,r}^\dagger-B_{ba,r}).
\tag{3}
$$

Let $\Omega$ be the normalized fast supersymmetric ground state and let $\sigma$ be an arbitrary Cartan Clifford vector. The states in (2) are

$$
\begin{aligned}
T_{i,j,g}&=B_{12,i}^\dagger B_{23,j}^\dagger
B_{31,g}^\dagger\Omega\otimes\sigma,\\
P_{k,g}&=B_{13,k}^\dagger B_{31,g}^\dagger\Omega\otimes\sigma.
\end{aligned}
\tag{4}
$$

For unit real polarizations and $\|\sigma\|=1$ these states are normalized, including when $k=g$: the two long-root creators have different oriented charges. For different long spectator or Cartan vectors, (2) has the corresponding inner-product factor. The full Cartan Clifford module is retained; no spectator spinor or total fermion parity is selected by (4).

The bosonic quadratic Hamiltonian and its fixed-$e$ oscillator trivialization change only by $O(z^2)$ along (1). A smooth choice of fermionic ground state changes by $O(z)$, but it does not alter this purely bosonic cubic coefficient. Thus the collinear oscillator operators suffice to compute its first $z$ derivative.

## Potential coefficient

Write $u_r=t_{12,r}$, $v_r=t_{23,r}$, and $w_r=t_{31,r}$. The scaled quartic potential has quadratic, $h$-cubic, and $h^2$-quartic terms. Its cubic coefficient is

$$
V_3=-\sum_{i<j}\operatorname{Tr}
\bigl([c_i,t_j]_{\rm mat}+[t_i,c_j]_{\rm mat}\bigr)
[t_i,t_j]_{\rm mat},
\tag{5}
$$

where the subscript denotes the ordinary matrix commutator, so that the minus sign accounts for the two factors of $1/i$. At (1), the only nonzero term is obtained from the diagonal component in the $\eta$ direction. Direct matrix multiplication gives

$$
V_3=-z\left[
2(u\cdot v)w_\eta-(u\cdot w)v_\eta
-(v\cdot w)u_\eta+\mathrm{c.c.}
\right].
\tag{6}
$$

This proves exact vanishing at $z=0$ and retains every transverse polarization. The transition (4) uses the conjugate monomial: annihilate $B_{12}$ and $B_{23}$, and create $B_{13}$; the $B_{31}$ is a spectator. With

$$
F=\frac1{\sqrt{8abs}},
$$

its potential matrix is

$$
\langle P_{k,g},V_3T_{i,j,g}\rangle
=zF\left[-2\delta_{ij}\eta_k+
\eta_i\delta_{jk}+\eta_j\delta_{ik}\right].
\tag{7}
$$

In particular, the $f,f\to\eta$ example has coefficient $-2zF$. No fast fermion or Cartan matrix is hidden in this formula.

## Gauge kinetic coefficient

The fixed spectral slice removes the off-diagonal $e$ momentum. It cannot be set to zero away from collinearity. The orbital part of the exact Gauss formula, after scaling and suppressing its spin term temporarily, is

$$
\frac{P_{e,ab}}{\sqrt L}
=-\frac{\sum_r(c_r^a-c_r^b)p_{ab,r}}{c_e^a-c_e^b}
-h\frac{\sum_r[t_r,p_r]_{{\rm mat},ab}}{c_e^a-c_e^b}
-h\frac{\sum_r[t_r,\xi_r]_{{\rm mat},ab}}{c_e^a-c_e^b},
\quad \xi=hp_c.
\tag{8}
$$

The last expression is the semiclassical symbol notation for the slow derivative term. Its operator version has an additional factor $h$ before $p_c$. The omitted Gauss spin term is quadratic in Clifford variables and has fast bosonic degree zero.

At order $hz$, only the cross term between the first and second terms of (8) can connect the three-root occupation to the pure long-root pair. A cross term with the slow symbol has bosonic degree two, while one with the Gauss spin term has degree one; neither changes the three distinct root modes required by (4). The relevant kinetic coefficient is

$$
\begin{aligned}
K_3={}&-\frac{z}{a^2}
\left[p_{21,\eta}
(t_{13}\cdot p_{32}-p_{13}\cdot t_{32})+\mathrm{c.c.}\right]\\
&+\frac{z}{b^2}
\left[p_{32,\eta}
(t_{21}\cdot p_{13}-p_{21}\cdot t_{13})+\mathrm{c.c.}\right].
\end{aligned}
\tag{9}
$$

All factors in each selected monomial involve distinct root modes; no unrecorded reordering contraction enters its transition coefficient. Applying (3) gives

$$
\langle P_{k,g},K_3T_{i,j,g}\rangle
=zF\left[
\frac{b+s}{a}\eta_i\delta_{jk}
+\frac{a+s}{b}\eta_j\delta_{ik}\right].
\tag{10}
$$

Adding (7) and (10) proves (2). In the $f,f\to\eta$ example both terms of (10) vanish separately. Keeping only (7) gives the right vanishing order and that example, but gives the wrong general polarization tensor.

At exact collinearity the first term in (8) vanishes. Hence its longitudinal kinetic square has no order-$h$ term there. This observation is about the coefficient, and does not claim an all-orders kinetic decoupling.

## Clifford selection

The complete fast Yukawa coefficient is

$$
Y=-\frac i2\theta^t\operatorname{ad}(t_r)\gamma^r\theta,
\qquad r\perp e.
\tag{11}
$$

It is linear in the bosonic coordinate. A matrix element between (4) would have to remove both short-root bosons and add a long-root boson. Therefore its direct matrix to the pure bosonic pair is zero, at every center configuration, regardless of its Clifford coefficient.

The stronger collinear resonant statement follows from chirality. Put $\Gamma=\gamma^e$ and $P_\varepsilon=(1+\varepsilon\Gamma)/2$. For a root $\rho$, let $\delta_\rho$ be its signed center difference along $e$. The relative-vacuum fermion creator of oriented charge $\rho$ has chirality $\operatorname{sgn}\delta_\rho$, and a chiral root Clifford field obeys

$$
[H_F,\theta_{\rho,\varepsilon}]
=\varepsilon\delta_\rho\theta_{\rho,\varepsilon}.
\tag{12}
$$

A three-root term has the form $t_\alpha\theta_\beta^t\gamma^r\theta_\gamma$ with $\alpha+\beta+\gamma=0$. Since $\{\Gamma,\gamma^r\}=0$, its two spinors have opposite chiralities, $\varepsilon,-\varepsilon$. Its possible total fast energy shift is

$$
\pm|\delta_\alpha|+
\varepsilon(\delta_\beta-\delta_\gamma).
$$

If this were zero, the root relation would imply

$$
(\delta_\beta+\delta_\gamma)^2
=(\delta_\beta-\delta_\gamma)^2,
\qquad \delta_\beta\delta_\gamma=0.
\tag{13}
$$

Distinct collinear centers exclude (13). Thus for **every** fast energy projection $P_E$,

$$
\boxed{P_EY_{\rm three\ root}P_E=0.}
\tag{14}
$$

This includes all Bose/Fermi decorations, both triangle circulations, and accidental rational frequency coincidences. In particular, the tempting energy-conserving conversion of a long-root boson into two short-root fast fermions is chirality-forbidden exactly at collinearity.

The Cartan–root term behaves differently. Define

$$
\theta_{ab}=\frac{\theta_{X_{ab}}-i\theta_{Y_{ab}}}{\sqrt2},
\qquad
\eta_{ab}=\theta_{aa}-\theta_{bb},
\qquad
F_{ab}^\dagger=P_{\operatorname{sgn}\delta_{ab}}\theta_{ab}.
$$

The notation $\eta_{ab}$ here is a Cartan Clifford vector, distinct from the spatial bend vector $\eta$. The trace metric gives

$$
\{\eta_{ab,\mu},\eta_{ab,\nu}\}=2\delta_{\mu\nu}.
$$

With fast fermions ordered before Cartan fermions, direct expansion of (11) gives

$$
Y_{\rm CR}=\sum_{a<b,r}
(t_{ab,r}\theta_{ba}^t-t_{ba,r}\theta_{ab}^t)
\gamma^r\eta_{ab}.
$$

Its resonant compression is

$$
\boxed{
Y_{\rm res}=\sum_{a\ne b,r}
\left[
-\frac{(F_{ab}^\dagger)^t\gamma^r\eta_{ab}B_{ab,r}}
{\sqrt{2r_{ab}}}+\mathrm{h.c.}
\right].
}
\tag{15}
$$

This preserves each oriented edge's **total** boson-plus-fermion occupation, not its separate boson and fermion counts. It flips fast and Cartan fermion parity together. It cannot be replaced by a scalar expectation in a selected Cartan spinor.

For a unit real transverse polarization $u$ and arbitrary Cartan vector $\sigma$,

$$
\left\|
\frac{(F_{ab}^\dagger)^t\gamma(u)\eta_{ab}}
{\sqrt{2r_{ab}}}\Omega\otimes\sigma
\right\|^2
=\frac4{r_{ab}}\|\sigma\|^2.
\tag{16}
$$

Indeed $\gamma(u)P_\varepsilon\gamma(u)=P_{-\varepsilon}$, this projector has rank eight, and every real component of the normalized Cartan difference has square one. On a product triangle with three unit real bosonic polarizations, the three missing-edge outputs are orthogonal and their total squared norm is

$$
4\left(\frac1a+\frac1b+\frac1s\right)\|\sigma\|^2.
\tag{17}
$$

Consequently there are nonzero resonant $2B+1F_{\rm fast}$ outputs at order $h$ even at $z=0$. Repeated internal action requires the whole decorated triangle block. Equation (14) says that these do not provide an order-$h$ transition to a different root occupation at the event.

## Connection selection

The local oscillator frame is a product over root planes. Its parameter derivatives are quadratic bosonic squeezing/rotation operators and quadratic fermionic frame operators, together with scalar density terms. Every nonzero term either preserves the total occupation of one root or changes it by two. There is no cross-root oscillator transformation, because the quadratic Hamiltonian remains a direct sum of root Hamiltonians.

On a fixed fast energy eigenspace a change by $\pm2$ on one root has nonzero energy shift $\pm2r_{ab}$. Hence the resonant Berry matrix preserves every root occupation, even when other frequencies coincide. Its bosonic part also preserves total bosonic parity, so it has no direct $3B\leftrightarrow2B$ matrix anywhere in the regular chart. A different frame may conjugate the whole degenerate matrix; the invariant statement is that the root-occupation splitting is preserved by the collinear resonant coefficient in the stated natural oscillator trivialization.

Combined with (14), (15), and the collinear vanishing of (5) and the order-$h$ gauge kinetic term, this proves the first result. The regular color gaps ensure smooth local frames through spatial collinearity. They do not isolate the triangle as a scalar eigenline.

## Bosonic rank

The same tensor in (2) gives a narrow finite-dimensional rank statement. Suppress the common factor $hz/\sqrt{2abs}$ and define

$$
K:\mathbb C^8\longrightarrow
\mathbb C^8\otimes\mathbb C^8,
\qquad
K_{ij,k}=-\delta_{ij}\eta_k+
x\eta_i\delta_{jk}+y\eta_j\delta_{ik},
\quad x=\frac sa,\ y=\frac sb.
\tag{18}
$$

For triangle to double-short-pair, the long-root boson is annihilated and two oppositely oriented short-root bosons are created. The original two short-root bosons survive. All momentum signs in the two-momentum monomials reverse together, so (18) is the same tensor, including the kinetic contribution.

For $f\perp\eta$, $Kf=x\eta\otimes f+yf\otimes\eta$. Also

$$
K\eta=-I_{\eta^\perp}+(x+y-1)\eta\otimes\eta.
$$

Thus $K$ is injective and

$$
D=K^*K=d_\perp P_{\eta^\perp}+d_\parallel P_\eta,
\qquad
d_\perp=x^2+y^2,\quad
d_\parallel=7+(x+y-1)^2=d_\perp+8.
\tag{19}
$$

The last equality uses $xy=x+y$. Each oriented purely bosonic triangle has dimension $8^3=512$. Its map to the $8^4=4096$ dimensional pure double-short-pair fiber is injective. Combining both triangle orientations gives a $1024$ dimensional input. Writing $W=\mathbb C^8\otimes\mathbb C^8$, the two image spaces are $W\otimes\operatorname{Ran}K$ and $\operatorname{Ran}K\otimes W$. Their intersection is $\operatorname{Ran}K\otimes\operatorname{Ran}K$, of dimension $64$. Therefore the combined map has rank $960$ and a $64$ dimensional cancellation kernel.

One can parameterize that kernel by an arbitrary complex $8\times8$ matrix $C$: its two triangle coefficients are $A=KC$ and $B=-KC^t$. Their simultaneous long-pair output is $DC-CD$. Since the eigenvalues in (19) differ, the kernel of both **purely bosonic** output maps has complex dimension

$$
\boxed{\dim_{\mathbb C}\ker(\text{long pair},\text{double short pair})
=7^2+1=50.}
\tag{20}
$$

This counts the fast bosonic polarization space before tensoring the full Cartan Clifford factor. It is not a kernel computation for the full derivative of the BFSS resonant matrix. Fermionic output, the internal transport (15), and the choice of parent rotation/parity sector remain relevant. In particular (20) supplies no symmetry-protected dark state.

## Fermionic derivative

The derivative of a three-root Yukawa coefficient resolves most of the bosonic cancellation above. Consider the transition in which $B_{31}^\dagger(w)$ is annihilated, $F_{21}^\dagger$ and $F_{32}^\dagger$ are created, and the original $B_{12}^\dagger(u)$ and $B_{23}^\dagger(v)$ survive. This lies in the mixed double-short-pair occupation. The Cartan Clifford vector is unchanged.

Expansion of (11) in matrix entries gives

$$
Y=\sum_{i,j,k,r}t_{ij,r}\theta_{jk}^t\gamma^r\theta_{ki}.
$$

The relevant color monomial is therefore exactly $+t_{13}\theta_{32}^t\gamma\theta_{21}$. At $z=0$, both created short fermions have $\Gamma$ chirality $+1$. Their moving directions along (1) are

$$
n_{21}(z)=\frac{ae+z\eta}{\sqrt{a^2+z^2}},
\qquad
n_{32}(z)=\frac{be-z\eta}{\sqrt{b^2+z^2}}.
$$

Write $S_+=\ker(\Gamma-1)$ and choose smooth spin frames

$$
U_{21}=\exp\left(\tfrac12\arctan(z/a)\gamma^\eta\Gamma\right),
\qquad
U_{32}=\exp\left(-\tfrac12\arctan(z/b)\gamma^\eta\Gamma\right).
$$

With fermions ordered $F_{32}^\dagger$ before $F_{21}^\dagger$, the matrix on these fixed eight-dimensional spin spaces is $M_z(w)=P_+U_{32}^t\gamma(w)U_{21}P_+$. Its zeroth-order term is zero by (14), and differentiation gives

$$
\boxed{
M'_0(w)=\tfrac12\left(\frac1a-\frac1b\right)
(\eta\cdot w)I_{S_+}
-\tfrac12\left(\frac1a+\frac1b\right)
\gamma^{\eta,w_\perp}\big|_{S_+},
\quad w_\perp=w-(\eta\cdot w)\eta.
}
\tag{21}
$$

Because $M_0=0$, smooth changes of spin frame do not change the vanishing or rank of this first derivative. The normalized actual coefficient is $h z M'_0(w)/\sqrt{2s}$. There is no missing order-$hz$ gauge-spin cancellation for this output: the longitudinal kinetic cross term with Gauss spin acts on the bosonic root of its momentum, and the long root has identically zero transverse center difference along (1). A short-root bosonic momentum cannot remove the long-root boson of this target. Bosonic potential and purely orbital kinetic terms cannot create its fermions, and the connection is rootwise.

For unit $u,v,\sigma$, the squared norm of the coefficient after removing $hz$ is

$$
\boxed{
\frac1s\left[
\left(\frac1a-\frac1b\right)^2|\eta\cdot w|^2
+\left(\frac1a+\frac1b\right)^2\|w_\perp\|^2
\right].
}
\tag{22}
$$

The scalar and two-form Clifford matrices are Hilbert–Schmidt orthogonal. Each unit scalar or unit two-form used here has squared matrix norm eight, proving (22), including complex polarizations.

For $a\ne b$, this is injective in $w$. Since the original short bosons retain both of their polarizations, it is injective on the whole $512$ dimensional oriented pure triangle, including entangled polarizations. The two triangle orientations have orthogonal mixed outputs: one has positive short bosons and negative short fermions, the other negative short bosons and positive short fermions. There is consequently no cancellation between them. Tensoring with the unchanged Cartan Clifford module preserves injectivity.

For $a=b$, (22) vanishes exactly when $w\in\mathbb C\eta$. The only vectors in the bosonic kernel (20) that satisfy this condition for both orientations have $C$ supported in its $\eta\eta$ entry. Hence the kernel after including the mixed output has one complex fast dimension. At $a=b$, $K\eta=-I+4\eta\otimes\eta$, and a normalized spanning vector is

$$
\begin{aligned}
\mathcal D_\eta=\frac1{4\sqrt2}\sum_{i,j}
(-\delta_{ij}+4\eta_i\eta_j)
\bigl(
B_{12,i}^\dagger B_{23,j}^\dagger B_{31,\eta}^\dagger
-B_{21,i}^\dagger B_{32,j}^\dagger B_{13,\eta}^\dagger
\bigr)\Omega.
\end{aligned}
\tag{23}
$$

The Cartan vector multiplying (23) remains arbitrary. This exhausts the direct first derivative into other resonant occupations from a pure bosonic source at $a=b$: a cubic bosonic vertex changes each of the three root occupations by one and can reach only the long pair or double short pair; a Yukawa vertex on a pure source must create two fast fermions, and resonance forces removal of the long boson and creation on the two short roots. The extra same-energy four-quantum occupation on a single short root cannot be reached by either vertex.

The vector (23) is not an invariant pure-boson state of the event matrix: already (15) converts its long-root boson into a fast fermion with nonzero norm for every nonzero Cartan vector. Whether a larger decorated subspace remains dark under internal transport has not been computed. Nor is (23) killed by all bending directions at once; the common kernel of the mixed derivative over all transverse $\eta$ is zero.

Summing over an orthonormal set of the eight bend directions makes the preceding statement quantitative. Let $\mathcal L_\eta$ be the mixed-output derivative in (21)--(22), after removing $hz$, on both pure bosonic triangle orientations and the complete Cartan factor. For any such source $\psi$,

$$
\sum_{\mu=1}^8\|\mathcal L_{\eta_\mu}\psi\|^2
=\frac1s\left[
\left(\frac1a-\frac1b\right)^2
+7\left(\frac1a+\frac1b\right)^2
\right]\|\psi\|^2.
$$

This follows by summing the orthogonal polarization projections in (22); the original short-root polarizations and the Cartan factor are unchanged. At $a=b=1$ the coefficient is exactly $14$ in the bend-coordinate convention (1). This is an aggregate derivative identity over all bend directions, not an injectivity statement for the single direction selected by one classical crossing. It may be useful when transverse wavepacket variation is retained, but no packet transition estimate is inferred here.

## Smaller contact term

There is no all-orders selection rule separating (4) at $z=0$. For example, the product of the second and third terms in (8) gives a cubic-fast kinetic coefficient of order $h^2$, linear in the semiclassical slow momentum. Let $v_{ab}=\xi_a-\xi_b$. Its triangle–pair matrix is

$$
ih^2F\left[
\frac{b+s}{a^2}(v_{12})_i\delta_{jk}
-\frac{a+s}{b^2}(v_{23})_j\delta_{ik}
+\frac{b-a}{s^2}(v_{13})_k\delta_{ij}
\right].
\tag{24}
$$

Equation (24) identifies the cubic-fast part of the longitudinal kinetic square linear in $\xi$, rather than claiming a complete effective Hamiltonian through order $h^2$. Density/ordering terms obtained by differentiating coefficients have lower fast degree and do not change this three-root coefficient. At $a=b$ and equal endpoint momenta, choose $i=\eta$, $j=k=f\perp\eta$ and $(v_{12})_\eta\ne0$; then (24) is nonzero. This is smaller than the $hz$ coupling on the quadratic-contact layer $z\sim h^{1/3}$.

## Verification and remaining step

A targeted symbolic calculation expanded the three-by-three matrix traces in (5) and (8), using independent root monomials. It returned zero for the difference between (5) and (6), and for the three polarization patterns $(f,f,\eta)$, $(\eta,f,f)$, $(f,\eta,f)$ returned the total coefficients $-2$, $2s/a$, $2s/b$ in units of $zF$. A second extraction gave the three coefficients in (24). The retained [reproducible probe](triangle-pair-transition.py), run with `uv run research/bfss-higher-rank-excited-states/work/triangle-pair-transition.py`, passes these coefficient identities and the exact $64\times8$ polarization Gram-matrix identity (19). These are algebraic checks of the displayed derivation, not numerical evidence for a BFSS spectrum.

The local first-order matrix now has a definite selection rule and a nonzero transverse derivative. The [crossing transport note](quadratic-band-crossing-transport.md) derives the finite-dimensional quadratic-contact law. The subsequent [matrix wavepacket theorem](quadratic-crossing-wavepacket.md), with [interior propagation](regular-tube-interior-propagation.md), proves the corresponding prepared-packet law for the actual full-space Hamiltonian. The [complete decorated calculation](decorated-crossing-kernel.md) extends the derivative to arbitrary Bose/Fermi input, identifies its 256-dimensional fast cancellation kernel and proves an exact positive internal-Yukawa defect on that kernel. The [transverse packet refinement](transverse-crossing-wavepacket.md) now gives the first nonzero prepared-packet coefficient on that kernel into the double-short-pair block. Parent-sector selection, passage into the escaping long-pair block, and the radiation map remain separate tasks. None of the local nonzero coefficients proves a positive radiation width or excludes an exact positive eigenstate.
