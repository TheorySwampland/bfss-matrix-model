# Quadratic band-crossing transport

Date: 2026-10-13. Status: proved finite-dimensional local transport asymptotics, with explicit constants and sufficient perturbation estimates. The BFSS application is conditional on deriving this transport from the actual operator with the indicated error control. This note neither constructs a BFSS resonance nor proves radiation injectivity. The research [entry](../ENTRY.md) was read in full. The calculation is a direct derivation; no Landau–Zener formula or external crossing theorem is imported.

## Result

The [linear-graph choreography](linear-graph-choreography.md) passes through a spatially collinear, color-regular configuration at which the triangle potential and a longest-root pair potential have contact

$$
\delta(t)=W_\triangle(t)-W_{\rm pair}(t)
=\kappa t^2+O(t^3),\qquad \kappa>0.
\tag{1}
$$

For the resolved local matrix equation

$$
ih\partial_tu=
\left[
\begin{pmatrix}\delta(t)&0\\0&0\end{pmatrix}
+hV(t)
\right]u,
\tag{2}
$$

smooth order-$h$ diagonal terms can be retained exactly. In the resulting interaction frame, the off-diagonal scattering amplitude has the following leading behavior:

| Coupling at the contact | Amplitude | Probability, for a nonzero scalar coefficient |
| --- | --- | --- |
| $V_{12}(0)=c\ne0$ | $-iC_0\kappa^{-1/3}c\,h^{1/3}+o(h^{1/3})$ | $C_0^2\kappa^{-2/3}|c|^2h^{2/3}+o(h^{2/3})$ |
| $V_{12}(0)=0$, $V_{12}'(0)=b\ne0$ | $C_1\kappa^{-2/3}b\,h^{2/3}+o(h^{2/3})$ | $C_1^2\kappa^{-4/3}|b|^2h^{4/3}+o(h^{4/3})$ |

Here

$$
C_0=3^{-1/6}\Gamma(1/3)=2.2307070518\ldots,
\qquad
C_1=3^{1/6}\Gamma(2/3)=1.6262102751\ldots.
\tag{3}
$$

The contact layer is $|t|\asymp h^{1/3}$. These are small transition probabilities in the occupation, or diabatic, basis. They are not probabilities of leaving the full BFSS interaction region.

The second row applies to a whole quadratic cluster when **all** couplings between different principal-energy blocks vanish at the contact. A vanishing single matrix element is insufficient: two nonvanishing constant couplings through a third block can contribute at the same $h^{2/3}$ order as a directly linear-vanishing coupling.

The [triangle-pair coupling calculation](triangle-pair-transition.md) resolves a nonzero derivative of an actual bosonic entry and establishes collinear vanishing for the cross-occupation subprincipal block. That supplies the relevant local selection rule. The previously established [occupation comparison](high-energy-occupation-comparison.md), by itself, gives only an $O(h)$ form error and cannot determine either coefficient in the table. The subsequent [fixed-occupation refinement](regular-band-subprincipal.md) resolves the full order-$h$ compressed generator and proves an $O(h)$ comparison of its propagator with the exact band-compression propagator. The wavepacket reduction and the comparison with full BFSS evolution remain separate.

## Transport convention

Fix a sufficiently small interval $[-T,T]$, with $T$ independent of $h$, and assume all coefficient functions are smooth there. Suppose that zero is the only zero of the gap and

$$
\delta(t)=t^2k(t),\qquad k(0)=\kappa\ne0,
\qquad |k(t)|\ge c>0.
\tag{4}
$$

Both signs of $\kappa$ will be allowed in the theorem. Write $v_j=V_{jj}$ and define, with integrals centered at the contact,

$$
\begin{aligned}
\Phi(t)&=\int_0^t\delta(s)\,ds,\\
\theta(t)&=\int_0^t[v_1(s)-v_2(s)]\,ds,\\
F(t)&=\operatorname{diag}\!\left(
e^{-i\Phi(t)/h-i\int_0^t v_1},
e^{-i\int_0^t v_2}
\right),\\
u(t)&=F(t)a(t),\qquad q(t)=e^{i\theta(t)}V_{12}(t).
\end{aligned}
\tag{5}
$$

Then

$$
\partial_ta=K_h(t)a,
\qquad
K_h(t)=-i
\begin{pmatrix}
0&q(t)e^{i\Phi(t)/h}\\
\overline{q(t)}e^{-i\Phi(t)/h}&0
\end{pmatrix}.
\tag{6}
$$

The interaction scattering matrix is $a(T)=S_ha(-T)$. The original propagator is $F(T)S_hF(-T)^*$. Consequently endpoint diagonal phases do not alter the two-level transition probability.

For an equation written with a moving-frame connection,

$$
ih(\partial_t+\mathcal A_t)u=(D+hB)u,
\qquad \mathcal A_t^*=-\mathcal A_t,
\tag{7}
$$

the Hermitian transport matrix in (2) is $V=B-i\mathcal A_t$. Thus the Berry connection is part of the resolved order-$h$ transport; it is not an additional error to discard. All subsequent vanishing conditions concern this full matrix.

## Two-level theorem

Under (4) and uniform smoothness, define $q$ by (5). If $q(0)=c$, then

$$
\boxed{
S_h=I-iC_0|\kappa|^{-1/3}h^{1/3}
\begin{pmatrix}0&c\\\bar c&0\end{pmatrix}
+O(h^{1/2}).
}
\tag{8}
$$

If $q(0)=0$ and $q'(0)=b$, then

$$
\boxed{
S_h=I+C_1\operatorname{sgn}(\kappa)|\kappa|^{-2/3}h^{2/3}
\begin{pmatrix}0&b\\-\bar b&0\end{pmatrix}
+O(h^{4/5}).
}
\tag{9}
$$

The remainders are in matrix norm. Since the gauge in (5) is centered, $q(0)=V_{12}(0)$, and, when this is zero, $q'(0)=V_{12}'(0)$. Smooth diagonal transport therefore preserves the leading derivative coefficient in (9). The displayed leading corrections are anti-Hermitian, as required by unitarity.

No compact support of $V$ is required on this fixed interval. Nonstationary endpoint terms are $O(h)$ and lie below both leading orders. Alternatively one may smoothly localize the off-diagonal interaction near the contact.

### Oscillatory integral

The real change of variable

$$
x=t\left(\frac{3\Phi(t)}{\kappa t^3}\right)^{1/3}
\tag{10}
$$

extends smoothly through zero, has $x'(0)=1$, and gives $\Phi(t)=\kappa x^3/3$. The two universal oscillatory integrals are

$$
\begin{aligned}
\int_{\mathbb R}e^{i\kappa x^3/(3h)}\,dx
&=C_0|\kappa|^{-1/3}h^{1/3},\\
\int_{\mathbb R}x e^{i\kappa x^3/(3h)}\,dx
&=iC_1\operatorname{sgn}(\kappa)|\kappa|^{-2/3}h^{2/3}.
\end{aligned}
\tag{11}
$$

For example, on $x>0$ substitute $y=|\kappa|x^3/(3h)$ and use the regularized Laplace integral $\int_0^\infty y^{\alpha-1}e^{iy}\,dy=e^{i\pi\alpha/2}\Gamma(\alpha)$ for $0<\alpha<1$. Adding or subtracting the negative half-line gives (11), with $\alpha=1/3$ or $2/3$ respectively. Both integrals also converge as ordinary improper oscillatory integrals on each half-line.

If $q(0)=0$, the transformed amplitude is $bx+O(x^2)$. Its $O(x^2)$ part contributes $O(h)$: write it as $x^2r(x)$ and integrate against $(h/(i\kappa))\partial_xe^{i\kappa x^3/(3h)}$. Hence

$$
\int_{-T}^T q(t)e^{i\Phi(t)/h}\,dt
=iC_1\operatorname{sgn}(\kappa)|\kappa|^{-2/3}b\,h^{2/3}
+O(h).
\tag{12}
$$

In particular, the linear-vanishing amplitude does not cancel by oddness. The imaginary integrand $t\sin(\kappa t^3/(3h))$ is even. In the nonvanishing case the same calculation gives $C_0|\kappa|^{-1/3}c h^{1/3}+O(h^{2/3})$.

### Propagator estimate

It remains to control the full evolution rather than merely its first Born integral. The following elementary averaging observation suffices. Let $U'=KU$, with $K$ anti-Hermitian, and let $G(t)=\int_a^tK(s)\,ds$. Integration by parts gives

$$
U(t)-I=G(t)U(t)-\int_a^tG(s)K(s)U(s)\,ds,
\tag{13}
$$

so

$$
\|U-I\|\le\sup\|G\|\left(1+\int\|K\|\right).
\tag{14}
$$

Split the interval into $[-T,-\rho]$, $[-\rho,\rho]$, and $[\rho,T]$. If $q(t)=O(t^m)$, $m=0$ or $1$, integration by parts using $\Phi'=\delta$ bounds every outer primitive by

$$
C h\rho^{m-2}.
\tag{15}
$$

Indeed, $q/\delta=O(t^{m-2})$ and $(q/\delta)'=O(t^{m-3})$. The $L^1$ norm of $K_h$ on the full interval is uniformly bounded, so (14) gives the same bound for each outer propagator minus $I$.

On the inner interval $\int\|K_h\|=O(\rho^{m+1})$. The norm-convergent Dyson series there has remainder after its linear term bounded by $C\rho^{2m+2}$. Composing the three propagators and restoring the omitted outer Born integrals therefore gives

$$
\left\|S_h-I-\int_{-T}^TK_h(t)\,dt\right\|
\le C\left(\rho^{2m+2}+h\rho^{m-2}\right).
\tag{16}
$$

For $m=0$, choose $\rho=h^{1/4}$, giving $O(h^{1/2})$. For $m=1$, choose $\rho=h^{1/5}$, giving $O(h^{4/5})$. Together with (11)–(12), this proves (8)–(9). The auxiliary split radius is deliberately larger than the intrinsic $h^{1/3}$ phase layer; it is only a device for proving a remainder smaller than the leading coefficient.

## Block extension

Let the principal matrix have smooth scalar blocks

$$
D(t)=\bigoplus_j\lambda_j(t)I_{d_j}.
\tag{17}
$$

Retain the entire polarization and Clifford multiplicity in each block. Remove its order-$h$ transport exactly by solving

$$
W_j'(t)=-iV_{jj}(t)W_j(t),\qquad W_j(0)=I.
\tag{18}
$$

The dressed off-block amplitude is $q_{jk}=W_j^*V_{jk}W_k$. Its rapid phase is the integral of $\lambda_j-\lambda_k$ divided by $h$. Suppose each relevant inter-block gap has a quadratic zero

$$
\lambda_j(t)-\lambda_k(t)=\kappa_{jk}t^2+O(t^3),
\qquad \kappa_{jk}\ne0.
\tag{19}
$$

If all $q_{jk}(0)=0$, write $b_{jk}=q_{jk}'(0)=V_{jk}'(0)$. The same norm proof, with finitely many entries, gives

$$
\begin{aligned}
S_h&=I+h^{2/3}B+O(h^{4/5}),\\
B_{jk}&=C_1\operatorname{sgn}(\kappa_{jk})|\kappa_{jk}|^{-2/3}b_{jk},
\qquad B_{jj}=0.
\end{aligned}
\tag{20}
$$

Since $\kappa_{kj}=-\kappa_{jk}$ and $b_{kj}=b_{jk}^*$, $B^*=-B$. If instead some $q_{jk}(0)$ is nonzero, the constant-coupling counterpart of (8) holds entrywise at leading $h^{1/3}$ order. The error in that theorem does not identify every $h^{2/3}$ entry; second-order paths through other blocks can matter there.

For a normalized incoming block polarization $\psi$, the transition probability to another block is $h^{4/3}\|B_{jk}\psi\|^2+o(h^{4/3})$, with the appropriate incoming block transport included in $\psi$. A nonzero matrix $B_{jk}$ proves conversion for some polarizations. It does not prove a positive lower bound for all incoming polarizations, since $B_{jk}$ may have a kernel.

### Simple crossing

Some additional blocks can have a simple gap at the same event. They need not invalidate (20). Suppose

$$
\Delta_{jk}(t)=\nu_{jk}t+O(t^2),\qquad \nu_{jk}\ne0,
\qquad q_{jk}(t)=O(t).
\tag{21}
$$

Then $r_{jk}=q_{jk}/\Delta_{jk}$ is smooth, and

$$
\int q_{jk}(t)e^{i\int_0^t\Delta_{jk}/h}\,dt
=\frac h i r_{jk}(t)e^{i\int_0^t\Delta_{jk}/h}
-\frac h i\int r_{jk}'(t)e^{i\int_0^t\Delta_{jk}/h}\,dt.
\tag{22}
$$

Every partial primitive is $O(h)$. Deleting all such generator entries changes the full coupled interaction propagator by $O(h)$: integrate their primitive by parts in the Duhamel formula against the retained and full propagators. Their derivatives have uniformly bounded $L^1$ norms because the interaction generators do. This argument remains valid in the presence of the quadratic channels and is smaller than the $h^{2/3}$ term.

The same conclusion holds for uniformly nonzero principal gaps, without requiring coupling vanishing. In either use, coefficients and the relevant quotient derivatives must be bounded uniformly in $h$. A simple crossing with nonzero coupling at the event does not meet (21) and can produce an $h^{1/2}$ amplitude, larger than $h^{2/3}$.

## Diagonal unfolding

For clarity, a constant gap perturbation $d_h$ gives the canonical first Born phase

$$
\Phi_h(t)=\kappa t^3/3+d_ht,\qquad \kappa>0.
\tag{23}
$$

Define the Airy function here by its oscillatory integral, $2\pi\operatorname{Ai}(z)=\int_{\mathbb R}e^{i(s^3/3+zs)}ds$. With

$$
z=\frac{d_h}{\kappa^{1/3}h^{2/3}},
\tag{24}
$$

the canonical Born integrals are exactly

$$
\begin{aligned}
I_0&=2\pi(h/\kappa)^{1/3}\operatorname{Ai}(z),\\
I_1&=-2\pi i(h/\kappa)^{2/3}\operatorname{Ai}'(z).
\end{aligned}
\tag{25}
$$

Thus $h^{2/3}$ is the scale of a diagonal shift that changes the leading cubic-phase coefficient. An order-$h$ smooth diagonal correction has $z=O(h^{1/3})\to0$ and is already covered by (5); it preserves the leading coefficients in (8)–(9). If such a shift creates two nearby scalar zeros at distance $O(h^{1/2})$, both lie inside the $h^{1/3}$ phase layer. Treating them as independent linear crossings would not reproduce this calculation.

Equation (25) is stated as a canonical Born identity. Uniform full-propagator asymptotics over every possible growing $z$ regime are not claimed here.

## Reverse passage

Two distinct operations should be kept separate.

* Reversing the geometric velocity while retaining forward physical time changes $z(t)=vt+O(t^2)$ into $z(t)=-vt+O(t^2)$. For a potential coupling proportional to $z$, this sends $b\mapsto-b$ while leaving $\kappa\propto v^2$ unchanged. Its leading odd-coupling entry changes sign. The full transport matrix can also contain momentum-dependent terms, whose actual transformation must be included before applying this statement.
* Reversing the orientation of the exact evolution gives the inverse propagator. With endpoint interaction frames exchanged, $S_{\rm back}=S_h^{-1}=S_h^*$ exactly. Hence its leading anti-Hermitian correction changes sign. A reparametrization $t=-s$ in the differential equation produces the Hamiltonian $-H(-s)$; using $H(-s)$ alone describes a different operation.

An antiunitary physical time-reversal symmetry, when used, must also act on the Clifford and polarization frame. No identification of that action with ordinary complex conjugation is assumed.

Successive passages must be composed with their intervening dynamical and block-transport phases. Even two nonzero local coefficients can interfere destructively. Neither addition of their probabilities nor a decay width per period follows from the one-passage result.

## Remainder requirement

Let a Hermitian matrix remainder $R_h(t)$ be added to the Hamiltonian in (2). Duhamel and unitarity give the exact sufficient estimate

$$
\|\widetilde S_h-S_h\|
\le h^{-1}\int_{-T}^T\|R_h(t)\|\,dt.
\tag{26}
$$

For an otherwise unstructured remainder, sufficient conditions for preservation of the leading coefficient are therefore

| Desired amplitude | Fixed-interval sufficient condition | Sufficient supremum bound if the remainder is supported in a layer of length $O(h^{1/3})$ |
| --- | --- | --- |
| $h^{1/3}$ | $\int\|R_h\|=o(h^{4/3})$ | $\|R_h\|_\infty=o(h)$ |
| $h^{2/3}$ | $\int\|R_h\|=o(h^{5/3})$ | $\|R_h\|_\infty=o(h^{4/3})$ |

In particular, a uniformly bounded $O(h^2)$ Hamiltonian remainder on the fixed interval gives an $O(h)$ propagator error, smaller than both amplitudes. These are sufficient estimates, not necessary thresholds for every structured remainder.

There are useful improvements when structure is resolved:

* Smooth order-$h$ diagonal or equal-principal-energy block terms are incorporated in (5) or (18), rather than tested against (26).
* A smooth additional cross-block term $h r_h(t)$ is tested by the same oscillatory integral. For the constant-coupling law, uniform smallness of the appropriate smooth coefficient suffices.
* For the linear-vanishing law, a residual value $r_h(0)$ creates a competing $h^{1/3}r_h(0)$ amplitude. A useful sufficient condition is $r_h(0)=o(h^{1/3})$, $r_h'(0)=o(1)$, and uniform control of higher derivatives. Preserving the exact vanishing selection rule removes the first of these concerns. The split proof adapts by writing the residual as its small constant part plus a linearly vanishing part.

A bare $O(h)$ comparison cannot supply this information. Adding $h c\sigma_x$ respects such a comparison while changing the constant coefficient, and it dominates a previously linear-vanishing transition. There is an even sharper logical obstruction if the comparison contains no coefficient regularity: a Hermitian perturbation with entry

$$
(R_h)_{12}=h c\exp[-i\Phi(t)/h]
\tag{27}
$$

and its conjugate lower entry has norm $O(h)$ but a nonoscillating interaction generator, producing order-one transport on a fixed interval. This is a counterexample to an inference from the estimate alone; it is not a proposed BFSS coefficient. The actual BFSS polynomial structure should exclude this example, but that structure must be used in the reduction.

## BFSS specialization

The following inputs are separated to avoid turning an ODE calculation into an unsupported assertion about the physical Hamiltonian.

### Scale

At physical slow scale $L=E$, the normalized operator has $h=E^{-3/2}$. If $\tau$ denotes the semiclassical time in (2), physical time satisfies

$$
\tau=E^{-1/2}t_{\rm phys}.
\tag{28}
$$

Indeed $H_{\rm phys}=E P_h$, so $ih\partial_\tau=P_h$ corresponds to $i\partial_{t_{\rm phys}}=H_{\rm phys}$ when $d\tau/dt_{\rm phys}=Eh=E^{-1/2}$. The tangency layer $\tau=O(h^{1/3})=O(E^{-1/2})$ therefore has physical duration $O(1)$. The two conditional probability orders become $E^{-1}$ and $E^{-2}$ respectively.

### Resonant block

Let the collinear short distances be $a,b>0$ and the long distance $s=a+b$. At energy $2s$, the root occupation patterns

$$
(n_a,n_b,n_s)=(0,0,2),\quad(1,1,1),\quad(2,2,0)
\tag{29}
$$

are all resonant, whenever the corresponding physical neutral decorations are included. Their principal energies are $2r_s$, $r_a+r_b+r_s$, and $2r_a+2r_b$, forming the local ladder

$$
2r_s,\quad 2r_s+\delta,\quad 2r_s+2\delta,
\qquad \delta=r_a+r_b-r_s.
\tag{30}
$$

Thus a triangle/long-pair two-state truncation is not closed. The occupation-four block and the full bosonic, fermionic, and Cartan-Clifford multiplicity must be retained. Special length ratios can give additional resonances. At the equal-length figure-eight event, the extra single-short-root four-quantum energies have simple gaps because the two short lengths have different nonzero first derivatives. Under the full collinear cross-occupation vanishing rule, (21)–(22) control these extra simple crossings at $O(h)$.

The [coupling note](triangle-pair-transition.md) supplies the specific selection-rule input: the collinear cubic bosonic and kinetic cross-occupation terms vanish; the resonant three-root Yukawa term vanishes by chirality; rootwise Berry terms have no resonant occupation-changing entry; and Cartan–root Yukawa terms may mix decorations inside an edge-occupation block. This last mixing is precisely the nonabelian block transport retained in (18).

### Derivative coefficient

For endpoints $(-a,0)$ and $(b,0)$ with middle center $(0,z)$,

$$
\delta=\frac12\left(\frac1a+\frac1b\right)z^2+O(z^4).
\tag{31}
$$

If $z(\tau)=v_z\tau+O(\tau^2)$, then

$$
\kappa=\frac{v_z^2}{2}\left(\frac1a+\frac1b\right).
\tag{32}
$$

For the explicitly chosen polarizations in the coupling note, the normalized order-$h$ entry is

$$
V_{\rm pair,triangle}(z)
=-\frac{z}{\sqrt{2ab(a+b)}}+O(z^2),
\tag{33}
$$

up to the stated creator phase and surviving-long-polarization overlap. Both short creators have a common polarization perpendicular to the bend, and the new long-root creator is polarized in the bend direction. The kinetic contribution vanishes for this choice. Consequently its derivative is nonzero whenever $v_z\ne0$.

At the numerical figure-eight initial data, $a=b=1$, $v_z=-3v$, with $v=0.05898920827668946$. In the corresponding phase convention,

$$
\kappa=9v^2=0.03131754023799583,
\qquad b=\frac{3v}{2}=0.08848381241503418.
\tag{34}
$$

The absolute value of the predicted selected-entry amplitude coefficient is then

$$
C_1\kappa^{-2/3}|b|=1.448267431635864,
\tag{35}
$$

and its squared coefficient is $2.0974785535371416$. These numbers are conditional values in the centered local frame, for that normalized entry. They are not a transition probability established for an actual BFSS eigenfunction, a lower bound on the whole incoming polarization space, or a width of the numerical orbit. The scalar orbit itself remains a numerical candidate.

### Actual transfer

The [regular band subprincipal form](regular-band-subprincipal.md#result), equations (3)–(5), now supplies a completed precision step at fixed occupation. Let $A_h$ be the exact intrinsic band-compression operator, and let $B_h$ be the complete first-order Taylor generator, retaining the exact Berry connection. On their common physical Dirichlet band space,

$$
\sup_{|\tau|\le T}
\left\|\left(e^{-i\tau A_h/h}-e^{-i\tau B_h/h}\right)
\vartheta(B_h)\right\|
\le C_{M,\vartheta,T}h,
\qquad \vartheta\in C_c^\infty(\mathbb R).
\tag{36}
$$

That result uses the coefficient-level expansion $A_h-B_h=h^2R_h$, with $R_h:H_h^2\to L^2$ uniformly bounded, and a common uniform elliptic operator domain. Its [propagator proof](regular-band-subprincipal.md#propagator) does not infer Duhamel control from a bare form estimate. Since $O(h)=o(h^{2/3})$, replacing the exact compressed evolution by this complete Taylor evolution preserves any independently justified leading transition coefficient in (20). The refinement includes shape-metric, cubic, Yukawa, and Berry matrices; it does not select a scalar graph band.

To promote (20) and (33) to a local transition statement for the full BFSS operator, the construction must address the following points. The subsequent packet and interior-propagation notes cited below now do so for prepared local packets, without imposing a fixed parent angular sector.

* Retain the complete resonant occupation cluster and its ordinary-rotation and Clifford structure, with smooth physical frames across the color-regular collinear event.
* Use the resolved full order-$h$ symbol in compatible physical frames, including the slow-momentum-dependent kinetic term, Yukawa term, and connection. The coupling note supplies specific entries and the collinear vanishing rule; the intrinsic expansion supplies the full matrix operator. Their use in transport must preserve this frame identification and the complete resonant block.
* Derive a wavepacket or stationary microlocal reduction of $B_h$ to the finite-dimensional transport equation, with error $o(h^{2/3})$. Control packet spreading and the different outgoing principal flows. Evaluating the symbol on one classical curve alone is not that derivation.
* Control the artificial tube boundary for the physical passage. The actual Dirichlet dynamics comparison applies directly only inside that operator problem; a full-space packet needs an interior microlocal or cutoff propagation argument.

The subsequent [filtered dressing theorem](regular-band-dressed-dynamics.md#result) now closes the full-tube reconstruction step. At fixed occupation and on a fixed energy window strictly below the complementary gap, its near-isometric filtered embedding has an actual bounded $O(h^2)$ intertwining defect and hence $O(h)$ fixed-time propagation error. The proof obtains weighted complementary leakage from the full low-energy spectral equation, then combines two $O(h)$ factors in the defect. It also compares directly with the complete Taylor generator $B_h$.

The stationary Feshbach form's $O(h^2)$ Schur error is not itself interpreted as a time-local Hamiltonian. Together, (36) and the separate dressing theorem provide the required operator-comparison precision. The subsequent [quadratic crossing wavepacket theorem](quadratic-crossing-wavepacket.md) proves this PDE reduction with $O(h^{7/10})$ error, including compatible frame identification and the exceptional-band support rule. The [interior propagation theorem](regular-tube-interior-propagation.md) removes the artificial boundary for the prepared packets with $O(h)$ error. Together they establish a local full-space BFSS packet law, while parent-sector selection and global radiation remain separate.

## Limit

The useful outcome is a concrete polynomial conversion law compatible with the exact collinear selection rule: a resolved cross-occupation derivative produces an $E^{-1}$ amplitude and $E^{-2}$ selected-polarization probability at one quadratic passage. It is not exponentially suppressed in the finite-dimensional transport model.

Neither that local result nor a scalar outgoing pair trajectory establishes that all triangle states radiate. Subsequent return, interference, polarization kernels, passage through inner collision regions, and the actual outgoing matching map remain separate. In particular, no assertion about $\ker A_E\cap\ker T_E$, exact positive point spectrum, or its unboundedness for any rank follows from this note.
