# Averaged cubic cancellation in the principal core

Date: 2026-10-14. Batch: 035. Status: a complete physical linear-slice mode count, explicit periodic symplectic frames, an exact vanishing averaged cubic tensor, and a conditional sharper quantum route; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. No new quantum quasimode theorem is claimed.

The batch-036 [squeezed quantum construction](squeezed-quantum-core.md) uses this cubic cancellation to derive actual $O(h^{4/3})$ physical quasimodes. It quantizes only the required pure-position cubic by an exact multiplication phase, constructs a direct nonzero fixed-type section and half-return sequence, and records the phase-space graph transfer and weighted operator estimate. The new construction awaits independent review.

## Result

The principal SU(3) breathing orbit has **45 transverse configuration directions in its physical symplectic slice** after removing the gauge orbit, the broken spatial-rotation orbit, and the breathing action–phase pair. The list includes seven active color-spin-two, total-spin-three directions with scalar coefficient $\lambda=2$. Their periodic solution is $q(t)$, but they are not gauge or spatial-rotation modes. Omitting them would leave the normal-form calculation incomplete.

For all 45 modes, the complete Cartesian cubic Hamiltonian restricted to the physical periodic linear Floquet frame has zero fast average, including the terms containing slow momenta. Half-period parity eliminates every allowed tensor except the shear–active-spin-three–active-spin-one tensor. That last tensor vanishes identically in the BFSS cubic potential by an exact color/spatial contraction. Consequently it supplies no cubic normal-form obstruction. In particular, the invariant averaged cubic on the periodic physical Jacobi fields vanishes after the symmetry constraints are imposed.

The slow quadratic kinetic form is indefinite: the seven $\lambda=2$ and three $\lambda=12$ physical blocks have negative coefficients in the frame below. Together with the negative quartic in [mixed polarization](nonlinear-mixed-polarization.md), this rules out using a positive slow Hamiltonian as the justification for improved localization. It does **not** obstruct an $O(h^{4/3})$ residual for a compact squeezed test packet: slow kinetic energy, quartic configuration energy, and the retained linear matrix-fermion term all have that size when

$$
Q_{\mathrm{slow}}=O(h^{1/3}),\qquad
P_{\mathrm{slow}}=O(h^{2/3}).
\tag{1}
$$

Turning this power counting into a quasimode for the actual physical operator still requires the equivariant canonical/quantum construction, its global orbit identifications, and a quantitative nonzero fixed-type projection. The established actual result remains [polynomial-time core quasimode](polynomial-time-core-quasimode.md), with residual $O(h^{1+\epsilon})$ for $0<\epsilon<1/8$.

## Physical mode

Use the Cartesian principal generators $(T_i)_{jk}=-i\epsilon_{ijk}$ and the unit-amplitude orbit

$$
Y_i=qT_i\quad(i=1,2,3),\qquad Y_a=0\quad(a=4,\ldots,9),
$$

$$
q''=-2q^3,\qquad r=q',\qquad r^2=1-q^4,\qquad
q(t+T)=-q(t),\quad r(t+T)=-r(t),
\tag{2}
$$

where $P=2T$ is the full period and $q(0)=1$, $r(0)=0$. The [complete linear calculation](high-energy-orbit-stability.md#principal-su3-embedding-and-symmetry-mode) gives the following normal slice after removing the eight gauge pairs, eighteen broken spatial-rotation pairs, and one radial pair.

| Amplitude | Color/spatial origin | Dimension | $\lambda$ | Periodic edge solution $f$ | Half-period sign |
| --- | --- | ---: | ---: | --- | ---: |
| $s$ | Active $V_1$, total spin two | 5 | 0 | $1$ | $+$ |
| $c$ | Active $V_2$, total spin three | 7 | 2 | $q$ | $-$ |
| $a$ | Active $V_2$, total spin one | 3 | 12 | $qr$ | $+$ |
| $b$ | Perpendicular $V_2$, six spatial copies | 30 | 6 | $r$ | $-$ |

The removed longitudinal $\lambda=2$ modes have total spin equal to their color spin. The physical seven-dimensional $c$ block instead has total spin three and zero color divergence. The removed perpendicular rotation modes have color spin one. Neither removal touches the $c$ block.

The connected stabilizer of the combined gauge-and-spatial orbit is the diagonal Spin(3) times Spin(6). It still acts on this slice, through

$$
V_2\oplus V_3\oplus V_1\oplus(V_2\otimes\mathbb R^6).
\tag{3}
$$

Its momentum map starts quadratically. Thus 45 is a **slice count**, not a claim of 45 independent canonical pairs on a smooth final zero-angular-momentum quotient. A generic further zero-momentum quotient removes 18 additional pairs, while the breathing point itself is singular. In a fixed quantum Spin(9) type, the appropriate replacement is the stabilizer covariance of a normal-slice section, including the fermion representation.

## Periodic symplectic frame

Choose each real profile trace-orthonormal, so its scalar kinetic mass is one. Define

$$
\mu=\langle q^2\rangle>0,\qquad W'=q^2-\mu,\qquad W(0)=0.
\tag{4}
$$

$W$ is odd in time and $T$-periodic. A scalar frame has the form

$$
\binom{z}{\pi}
=\begin{pmatrix}f&g\\f'&k\end{pmatrix}
\binom{Q}{P_s},\qquad
k=g'+\kappa f,\qquad
fk-gf'=1.
\tag{5}
$$

Here $P_s$ denotes the scalar slow momentum, not the orbit period. The transformed equation is $\dot Q=\kappa P_s$, $\dot P_s=0$. Smooth frames with no turning-point or collapse singularity are

| $\lambda$ | $f$ | $g$ | $k$ | $\kappa$ |
| --- | --- | --- | --- | --- |
| 0 | $1$ | $0$ | $1$ | $1$ |
| 2 | $q$ | $-r-qW$ | $q^3-rW$ | $-\mu$ |
| 6 | $r$ | $q/2$ | $r$ | $1/2$ |
| 12 | $qr$ | $-1+3q^4/2-3qrW/2$ | $9q^3r/2-3(1-3q^4)W/2$ | $-3\mu/2$ |

For example, the identities

$$
\frac1{q^2}=-\left(\frac rq\right)'-q^2,
$$

$$
\frac1{q^2r^2}
=\left(-\frac rq+\frac{q^3}{2r}\right)'-\frac32q^2
\tag{6}
$$

give the $\lambda=2,12$ frames by reduction of order; the displayed polynomial formulas extend smoothly across the apparent poles. Substitution of $r'=-2q^3$, $W'=q^2-\mu$, and $r^2=1-q^4$ proves both determinant one and the scalar equation. The two columns of each frame have the same half-period sign as $f$ in the preceding table.

At amplitude $A$, evaluate the unit functions at $At$ and replace $g$ by $g/A$ and $f'$ by $Af'$. The determinant and $\kappa$ are unchanged. In particular the quadratic slow Hamiltonian can be taken as

$$
H_2=\frac12|p_s|^2-\frac\mu2|p_c|^2
-\frac{3\mu}{4}|p_a|^2+\frac14|p_b|^2.
\tag{7}
$$

These are actual parabolic Floquet coordinates. Squeezing a Cartesian coordinate without this frame would leave an order-$h^{2/3}$ quadratic potential and would not realize (1).

## Cubic tensor

Write the physical fluctuation as

$$
Z_i=S_{ij}T_j+C_i+A_i,\qquad
Z_a=B_a,
\tag{8}
$$

where $S$ is real symmetric traceless, $C$ is the total-spin-three component of an active real symmetric traceless color matrix, $A$ is its total-spin-one component, and each $B_a$ is a real symmetric traceless color matrix. The coefficients in (8) are the physical configurations obtained from the appropriate frame (5), so each includes its slow-coordinate and slow-momentum column.

The cubic potential is the third-order term of

$$
V(X)=-\frac12\sum_{I<J}\operatorname{Tr}[X_I,X_J]^2.
\tag{9}
$$

Two algebraic selections exhaust its possible physical tensors.

* The color automorphism $\mathfrak c(X)=-X^{\mathsf T}$ fixes $V_1$ and negates $V_2$. It fixes the breathing background and preserves (9), so a nonzero cubic contains an even number of $V_2$ factors.
* Independent reversal of a perpendicular spatial coordinate preserves (9). A cubic involving a perpendicular profile therefore contains two profiles in that spatial coordinate, and its remaining physical factor is a shear.

Consequently the list is

$$
SSS,\quad SCC,\quad SAA,\quad SCA,\quad SBB.
\tag{10}
$$

Every coefficient also contains one background factor $q$. The first, second, third, and fifth entries in (10) are odd under $t\mapsto t+T$, for every choice of coordinate or momentum column of the Floquet frame. They average to zero as full cubic polynomials, not merely at zero slow momentum.

The potentially exceptional $SCA$ tensor is identically zero. Under the diagonal SO(3), the scalar multiplicity in $V_2\otimes V_3\otimes V_1$ is one. It is therefore sufficient to test one triple with nonzero standard invariant. Take

$$
S=\operatorname{diag}(1,-1,0),\qquad v=e_3,
$$

$$
(A_i)_{jk}=\delta_{ij}v_k+\delta_{ik}v_j-\frac23\delta_{jk}v_i,
$$

$$
(C_i)_{jk}=\frac16\partial_i\partial_j\partial_k
\bigl[x_3(x_1^2-x_2^2)\bigr].
\tag{11}
$$

The harmonic cubic makes $C$ fully symmetric and trace free, so it lies in total spin three; $A$ lies in total spin one. Their scalar invariant is

$$
\sum_{ijk}S_{ij}(C_i)_{jk}v_k=\frac23\ne0.
\tag{12}
$$

For $X_i=qT_i+uS_{ij}T_j+v_0C_i+wA_i$, the coefficient of $quv_0w$ in each pair's potential is

| Pair $(i,j)$ | Coefficient in $-\operatorname{Tr}[X_i,X_j]^2/2$ |
| --- | ---: |
| $(1,2)$ | $-32/3$ |
| $(1,3)$ | $16/3$ |
| $(2,3)$ | $16/3$ |

Their sum is zero. Equations (11)–(12) and the one-dimensional invariant space prove vanishing for **every** $S,C,A$. Hence, in the full physical linear Floquet frame,

$$
\boxed{\langle H_3(\theta,Q,P_s)\rangle_\theta=0.}
\tag{13}
$$

Even without this stronger tensor cancellation, the exceptional pure-configuration coefficient would be proportional to $q^3r=(q^4)'/4$ and would average to zero. The exact tensor cancellation matters because it also removes the possible averaged $s\,c\,p_a$ and $s\,p_c\,a$ terms.

The pair coefficients and the two new frame formulas were checked by exact rational `uv run --with sympy` calculations. The proof is the displayed finite matrix contraction and identities, not a numerical sign test or a rerun of an unchanged certificate.

## Constraint and canonical meaning

Equation (13) is an exact statement about the cubic jet restricted to the physical linear slice. A literal averaged coefficient is coordinate dependent after a nonlinear Darboux change, so it should not be promoted to a coordinate-independent assertion that every reduced chart has zero cubic coefficients.

The intrinsic pure-configuration assertion is especially direct. With $P_s=0$, all four columns in the mode table are periodic Jacobi fields. The cubic coefficient of the averaged action on such fields is unchanged by a second-order periodic correction to the loop: its contribution is the second variation paired with a Jacobi field, which vanishes by integration by parts. Thus the second-order correction needed to enforce the broken gauge/spatial momentum constraints cannot restore an averaged cubic potential. At zero slow momentum the residual stabilizer momentum map vanishes as well: each irreducible block has proportional configuration and velocity, and the stabilizer does not mix the four summands of (3).

There is also no cubic homological obstruction in the full slice polynomial. Let $\theta$ be the fast angle, $\omega(J)>0$ its frequency on a compact positive-action interval, and set

$$
D=\omega(J)\partial_\theta,\qquad
N=\sum_\nu\kappa_\nu p_\nu\partial_{Q_\nu}.
\tag{14}
$$

On zero-mean cubic polynomials, $D^{-1}$ is a bounded periodic primitive and $N^4=0$. Since $D$ and $N$ commute, the cubic equation has the finite solution

$$
(D+N)G_3=-H_3,\qquad
G_3=-\sum_{k=0}^{3}(-D^{-1}N)^kD^{-1}H_3.
\tag{15}
$$

This includes the free-particle drift; solving only $DG_3=-H_3$ would not remove the complete cubic jet. The construction respects the stabilizer and canonical-conjugation symmetries. An additional equivariant canonical slice chart changes the cubic jet by a cubic homological coboundary, which can be included in its generator. Thus (13) gives a removable cubic class, rather than an uncomputed resonant cubic coefficient.

For reduction, one must still carry out this construction in the phase-space symplectic slice with the residual momentum map, or on its equivariant bundle. The configuration orbit collapses at $q=0$, whereas the phase-space group orbit remains nondegenerate because $r\ne0$. A single configuration-space gauge slice is consequently insufficient. The calculations here identify the complete cubic data and a finite-order classical removal; they do not supply the global equivariant quantum implementation of that removal.

After this step the expected classical form is

$$
h(J)+H_2(P_s)+V_{4,\mathrm{av}}(Q)
+\text{terms of weight at least five},
\qquad w(Q)=1,\quad w(P_s)=2,
\tag{16}
$$

after a further finite averaging at weight four. Computing every component of $V_{4,\mathrm{av}}$ is unnecessary for an upper residual estimate on a compact smooth profile; smooth bounded coefficients suffice. Its known negative mixed-perpendicular restriction remains $-16b^4/21$ in the normalization of [the exact subsystem](nonlinear-mixed-polarization.md#floquet-coordinate-and-fixed-action-coefficient). No positivity statement is used in (16).

## Matrix-fermion transport

The actual operator is

$$
P_h=-\frac{h^2}{2}\Delta+V_4+hV_F.
\tag{17}
$$

Along the orbit, write $M=V_F(T_1,T_2,T_3,0,\ldots,0)$ and

$$
\Theta(t)=\int_0^tq(s)\,ds,\qquad
U(t)=e^{-iM\Theta(t)},\qquad U(P)=I.
\tag{18}
$$

The [transport calculation](breathing-orbit-fermion-transport.md) proves this on the complete Clifford module. A mode with periodic configuration profile $f(t)Z$ contributes the averaged linear matrix

$$
\mathcal F_f(Z)=\frac1P\int_0^P
f(t)e^{iM\Theta(t)}V_F(Z)e^{-iM\Theta(t)}\,dt.
\tag{19}
$$

The $c$ modes have $f=q=\Theta'$, so (19) vanishes as the integral of a function of $\Theta$ over a closed excursion. The $a$ modes also vanish. Indeed the exact equations give

$$
q^2=\cos(2\Theta),\qquad r=-\sin(2\Theta),
\tag{20}
$$

and $qr=\Theta'[-\sin(2\Theta)]$, again a closed-excursion derivative. This statement does not assume that $M$ commutes with the perturbation matrix.

The shear and perpendicular averages need not vanish by these arguments. If $\operatorname{ad}_M(N)=[M,N]$, time-reflection symmetry rewrites them as

$$
\mathcal F_1(Z)=\left\langle
\cos\!\bigl(\Theta\operatorname{ad}_M\bigr)
\right\rangle V_F(Z),
$$

$$
\mathcal F_r(Z)=-i\left\langle
\sin(2\Theta)\sin\!\bigl(\Theta\operatorname{ad}_M\bigr)
\right\rangle V_F(Z).
\tag{21}
$$

These are finite Hermitian matrices on the fiber. Their actual restrictions to the chosen equivariant quantum bundle have not been evaluated here. They can be retained: $hQ$ has size $h^{4/3}$ in (1), while $hP_s$ has size $h^{5/3}$. Quadratic changes of position from the cubic canonical transformation likewise contribute $hQ^2=O(h^{5/3})$ to the fermionic symbol. Identity monodromy of (18) therefore does not justify dropping the transverse fermion term, but no vanishing of (21) is required for the proposed residual exponent.

## Quantum requirement

Suppose one constructs an equivariant quantum normal form around the full group-saturated phase-space orbit, including (18), with a fast section satisfying all orbit identifications. A unit slow profile $\phi\in C_c^\infty(\mathbb R^{45})$ would be rescaled as

$$
\phi_h(Q)=h^{-45/6}\phi(Q/h^{1/3}).
\tag{22}
$$

The exponent in (22) concerns a linear-slice realization before imposing the residual stabilizer covariance. The chosen covariance must subsequently be respected, rather than treating the singular quotient as Euclidean space.

For such a profile the estimates are elementary:

$$
\|P_s^2\phi_h\|=O(h^{4/3}),\quad
\|Q^4\phi_h\|=O(h^{4/3}),\quad
\|hQ\phi_h\|=O(h^{4/3}),
\tag{23}
$$

and monomials of weight at least five are smaller under the corresponding symbol bounds. An inverted quartic and a negative quadratic kinetic coefficient give the same norm estimates as positive ones. One needs no bound state of an effective quartic operator to obtain this **upper residual** for a fixed compact profile. This is why the newly proved classical escape does not by itself rule out an improved core quasimode.

The outstanding construction has four concrete requirements.

1. **Canonical and quantum lift.** Extend the action-dependent frames through the fast pair, implement (15) and the required averaging by controlled equivariant Fourier-integral/pseudodifferential operators, and bound the resulting operator remainder on (22). The cubic generating phase is $G_3/h=O(1)$ at this squeeze, so a merely first-order expansion of its unitary is inadequate. Scalar subprincipal and ordering terms generated by the lift must be included.
2. **Orbit holonomy.** Patch phase-space charts through collapse and both turning points, retain the metaplectic identification and the exact fermion transport, and solve the fast quantization condition. The half-period point is also related to the initial point by a spatial rotation; fixed-type covariance imposes its extra identification even though $U(P)=I$. A full-period scalar phase condition alone does not verify that identification.
3. **Fixed type and nonzero norm.** Produce a nonvanishing physical section in the already used ordinary type $(6,6,6,0)$ and negative canonical-conjugation sign, with the correct residual stabilizer action and fermionic gauge generator. An isotropic normal test profile can preserve a known stabilizer seed, but its compatibility with the global transport must be established. If one projects an ambient anisotropic packet instead, its norm loss and the projected residual must be estimated at the same scale. Dividing an unprojected $O(h^{4/3})$ error by a shrinking projection norm is insufficient.
4. **Actual domain and localization.** Transfer the section back to the actual physical BFSS operator, prove the required microlocal and graph-norm remainder estimates, and apply a fixed invariant compact cutoff with an error no larger than $O(h^{4/3})$. At the collapse the construction must use the full Clifford fiber, not a singular instantaneous positive-energy fermion subspace.

If these steps succeed, a sequence of fast quantization parameters would give scaled core residual $O(h^{4/3})$. Since $E=h^{-4/3}$, this corresponds to an $O(1)$ **absolute original-energy residual**, not a vanishing absolute residual. Going beyond this exponent would require further work, such as an effective slow equation or a longer controlled propagation and spectral-center selection. The indefinite slow kinetic form, negative quartic direction, and retained matrices (21) would then become substantive spectral/dynamical questions.

The present new result is that a missing physical mode and a possible cubic resonance do **not** block the $h^{1/3}$–$h^{2/3}$ route. Its unresolved part is the actual equivariant quantum realization, not a positive-quartic classical stability premise.
