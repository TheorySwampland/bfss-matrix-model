# Short-sector coherent passage

Date: 2026-10-14. Status: a complete nonzero normalized source/output coefficient for the actual canonical finite-ray ODE, with its internal transport, virtual contribution, endpoint preparation and controlled remainder. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full. This advances the local breaking coefficient of [the short-sector calculation](short-sector-higher-coupling.md) to a coherent passage. It does not assert a BFSS packet or radiation theorem.

## Result

On the symmetric trace-zero, zero-angular-momentum triangle trajectory below, the normalized protected-$294$ source $\Psi$ and normalized long-pair target $\Phi$ in (6) have the complete invariant selected contact coefficient

$$
\boxed{\langle\Phi,\mathcal R_P\Psi\rangle
=-\frac{3i\sqrt2}{4}.}
\tag{1}
$$

The direct canonical second coefficient contributes $-i\sqrt2$, and the cubic first-order jet after exact internal transport contributes $+i\sqrt2/4$. Thus the internal term partially cancels the direct merger. Formula (1) is their signed sum, rather than an isolated Hamiltonian entry or an independently variable bend Gram.

For $\nu\ne0$, $\rho=h^{3/10}$, and the explicitly matched incoming and outgoing endpoints defined in (24), the exact finite-dimensional evolution obeys

$$
\boxed{
\mathcal A_h(\Phi,\Psi)
=-\frac{3i\sqrt2}{4}\,c_0|\nu|^{-2/3}h^{4/3}
+O(h^{7/5}),\qquad
c_0=3^{-1/6}\Gamma(1/3).
}
\tag{2}
$$

Its selected target probability is

$$
|\mathcal A_h|^2
=\frac98c_0^2|\nu|^{-4/3}h^{8/3}
+O(h^{41/15}).
\tag{3}
$$

All constants are for fixed nonzero $\nu$ and a fixed regular neighborhood. The total long-pair probability is at least this selected probability. The calculation does not determine every other long-pair component or the complete kernel.

## Ray

Choose orthonormal spatial vectors $e,u$, and write the centers as

$$
c_1=-a e-\frac z3u,\qquad
c_2=\frac{2z}3u,\qquad
c_3=a e-\frac z3u.
\tag{4}
$$

Use the actual incoming triangle Hamiltonian, whose kinetic energy on this symmetric plane is $\dot a^2+\dot z^2/3$ and whose potential is $2r+2a$, where $r=\sqrt{a^2+z^2}$. Its equations and initial data are

$$
\ddot a=-1-\frac ar,\qquad
\ddot z=-\frac{3z}{r},\qquad
a(0)=1,\quad\dot a(0)=0,\quad z(0)=0,\quad\dot z(0)=\nu\ne0.
\tag{5}
$$

The trace and $\sum_jc_j\wedge\dot c_j$ vanish identically in this parametrization. In particular the initial velocity is $(-\nu u/3,2\nu u/3,-\nu u/3)$, rather than zero momentum. Uniqueness gives even $a(t)$ and odd $z(t)$; $a(t)=1-t^2+O(t^4)$ and $z(t)=\nu t-\nu t^3/2+O(t^5)$. The common scalar kinetic term cancels from occupation gaps. The long-pair, triangle and double-short energies are respectively $4a$, $2a+2r$ and $4r$, so the outgoing long-pair gap is $\delta_P=2a-2r=-\nu^2t^2+O(t^4)$. Thus $\kappa=-\nu^2$ and the cubic gap coefficient is zero. This follows the source Hamiltonian force, including the evolving slow momentum.

## Source

Keep the fixed-$e$ root oscillator and canonical off-resonant convention of [the second-order vertex](second-order-crossing-vertex.md#convention). In particular, retain every neutral occupation at the event energy $4$, including the exceptional occupations; only the complementary nonzero fast-energy gaps are inverted.

Let $S_-=\ker(\gamma^e+I)$, choose real orthonormal $s_1,s_2\in S_-$, and put $v=(s_1+is_2)/\sqrt2$. Then $v^*v=1$ and $v^tv=0$. In the four-family realization of [the moving short sector](moving-short-sector.md), $v^{\otimes4}$ is a normalized element of $\operatorname{Sym}^4_0(S_-)$: its first two factors are the fast short fermions and its last two factors are the protected Cartan coefficient $\sigma_+=v\otimes v$.

In the other Cartan chirality set $E_j=\eta_{13,-,j}$, with $\{E_i,E_j\}=2\delta_{ij}$, and choose a normalized real vector $\sigma_0$ in its collective real Clifford module. Set $\sigma=(I+iE_1E_2)\sigma_0/\sqrt2$ and $D_v=(E_1+iE_2)/\sqrt2$. The real skew symmetry of $E_1E_2$ gives $\|\sigma\|=1$ and $\|D_v\sigma\|=\sqrt2$. Let $\chi$ be a normalized vector in the opposite relative Cartan module, and let $w$ be any real unit transverse boson polarization. Define

$$
\begin{aligned}
\Psi&=F_{12}^\dagger(v)F_{23}^\dagger(v)B_{31}^\dagger(w)\Omega
\otimes\sigma_+\otimes\sigma\otimes\chi,\\
\Phi&=F_{13}^\dagger(v)B_{31}^\dagger(w)\Omega
\otimes\sigma_+\otimes\frac{D_v\sigma}{\sqrt2}\otimes\chi.
\end{aligned}
\tag{6}
$$

Both states have norm one, are torus neutral, and have fast energy $4$ at the event. The source belongs to the old permanently short $294$ factor, with the other orientation long. Write $D\Psi=\sqrt2\Phi$ for this particular Cartan-linear merger, retaining the displayed fast-creator-before-Cartan convention. This notation does not replace any Cartan Clifford operator by an expectation value.

## Canonical second coefficient

The zero-momentum merger in [the higher-coupling calculation](short-sector-higher-coupling.md#gauss-spin-square) remains the complete selected block at the nonzero momentum (5):

$$
\langle\Phi,B_{PT}(0)\Psi\rangle=\sqrt2.
\tag{7}
$$

Here $B$ includes the direct second coefficient and $-PH_1Q(H_f-4)^{-1}QH_1P$. The additional momentum-dependent terms are excluded by their actual support, as follows.

The selected transition removes two fast fermions on roots $12,23$, creates one on root $13$, and has one Cartan Clifford factor. It therefore needs three external fast Clifford fields and one Cartan field. In the direct Gauss-momentum square, only the product of a two-fast spin term and a Cartan-root spin term has this support. Orbital times Cartan-root spin has only one fast Clifford field; slow–spin and slow–orbital terms also have insufficient Clifford support. The quartic potential, density, ordering and frame-square terms cannot supply the required Cartan and three-fast fields. The surviving spin-square coefficient is exactly the previously computed positive $D$.

At collinearity write $H_1=Y_{\rm CR}+Y_3+B_\xi$, where $B_\xi$ is the full momentum-contracted frame connection. Their total fast degrees are respectively $2,3,2$; their fast fermion parities are odd, even, even; and only $Y_{\rm CR}$ has a Cartan field. The triangle-to-pair occupation change has odd total fast degree, while the selected $FF\to F$ change is fast-odd. Only $Y_3Y_{\rm CR}$ and its reverse order survive both support tests. They are momentum independent. Their four Clifford fields must all be external; contracting one internally would leave too few. All four selected external fields lie in $S_-$, whereas a transverse Yukawa gamma pairs opposite $\gamma^e$ chiralities. Both virtual paths consequently vanish. The same obstruction includes paths which remove and recreate the bosonic spectator.

The first Moyal correction of the canonical off-resonant dressing has zero retained compression in the constant occupation-label frame. This completes (7) at the physical crossing momentum; no zero-momentum substitution is being made.

## Internal jet

Let $C_{PT}^{\rm raw}(t)$ be the complete order-$h$ triangle-to-pair vertex, let $G_j(t)$ be the full within-principal-block order-$h$ generator, and solve

$$
i\dot U_j=G_jU_j,\qquad U_j(0)=I,
\qquad q(t)=U_P(t)^*C_{PT}^{\rm raw}(t)U_T(t).
\tag{8}
$$

The collinear $G_T(0)=Y_T$ preserves the old protected sector: its positive short action vanishes and its opposite long action preserves the positive protected factor. Every first merging map annihilates that factor. Therefore, with $L=(C_{PT}^{\rm raw})'(0)=\nu K_u^*$,

$$
LY_T^n\Psi=0\qquad(n\ge0).
\tag{9}
$$

The raw interoccupation vertex is odd in $z$ in the parallel symmetric frame, as used in [the complete contact calculation](complete-dark-contact-coefficient.md#coefficient-support). Equations (4)–(5) therefore give $(C_{PT}^{\rm raw})''(0)=0$. Moreover the entire raw interoccupation vertex is Cartan-free and even in fast fermion parity: Cartan-root, slow-momentum and rootwise frame terms cannot make its three-root occupation change. Consequently

$$
\langle\Phi,(C_{PT}^{\rm raw})^{(m)}(0)\Psi\rangle=0
\qquad(m\ge0).
\tag{10}
$$

Equation (10) is a selected statement; it does not claim that every raw cubic output vanishes. Differentiating (8), using (9), gives $q(0)\Psi=q'(0)\Psi=q''(0)\Psi=0$, and gives the selected cubic jet

$$
\langle\Phi,q'''(0)\Psi\rangle
=-3i\langle\Phi,L G_T'(0)\Psi\rangle.
\tag{11}
$$

In particular every two-Yukawa term is included and vanishes by (9); target internal derivatives multiply the same vanished lower moments. The remaining derivative is the actual noncollinear Cartan-root coefficient, including the fixed-slice Gauss-spin correction, rather than a bare spin-frame rotation. The long spectator direction is fixed, and the short directions have derivatives $-u,+u$ per unit bend. Thus $G_T'(0)=\nu Y'_{T,u}$ in the selected calculation. Other contributions have zero occupation compression, as detailed in [the noncollinear coefficient](short-sector-higher-coupling.md#noncollinear-coefficient).

Here its phase can be computed explicitly. Take a transverse orthonormal basis indexed by $i$ and set

$$
J_i=\gamma(u)\gamma_i|_{S_-},\qquad
M_i=\frac{u_iI+J_i/2}{\sqrt2}.
\tag{12}
$$

The actual splitting derivative has $K_{BF,i}=K_{FB,i}=M_i$. The primary internal matrix element $C'_{\rho,i}=\gamma_i\gamma(n'_\rho)\eta_{\rho,-}/(2\sqrt2)$ and its adjoint give, with unchanged spectator and Cartan factors suppressed,

$$
Y'_{T,u}\Psi
=\frac1{2\sqrt2}\sum_i\left[
B_{12,i}^\dagger F_{23}^\dagger(v)\eta_{12,-}(J_iv)
+F_{12}^\dagger(v)B_{23,i}^\dagger\eta_{23,-}(J_iv)
\right]\cdots.
\tag{13}
$$

The two signs are both positive: the opposite root-direction derivatives compensate the opposite short-fermion annihilation-order signs. Merging (13) with $M_i^t$ and using $\eta_{12,-}+\eta_{23,-}=E$ gives

$$
K_u^*Y'_{T,u}\Psi
=\frac14\sum_i\left(u_iI+\frac12J_i^t\right)v\,E(J_iv)\cdots
=\frac12D\Psi.
\tag{14}
$$

For the last equality, $J_i^t=2u_iI-J_i$ and

$$
\sum_iJ_iv\otimes J_iv=(v^tv)I=0.
\tag{15}
$$

The triality identity follows for real $v$ because the eight vectors $J_iv$ are mutually orthogonal with squared length $v^tv$, and extends polynomially to complex $v$. Equations (13)–(15) fix the relative phase that a Gram computation leaves undetermined. They show that the same bend $u$ both produces the internal derivative and supplies the merger.

Now $LG_T'(0)\Psi=\nu^2D\Psi/2$ in the selected long-fermion/bosonic-spectator sector. For the smooth divided column $F_P=q\Psi/\delta_P$, (11) and $\kappa=-\nu^2$ yield

$$
\left\langle\Phi,F_P'(0)\right\rangle
=\frac{\langle\Phi,q'''(0)\Psi\rangle}{6\kappa}
=\frac{i\sqrt2}{4}.
\tag{16}
$$

The invariant combination $F_P'(0)-iB_{PT}(0)\Psi$ is therefore precisely (1). Its value is independent of the nonzero bend speed before multiplication by the scalar cubic-phase factor.

## Protected graph

A further step is necessary to turn (16) into an actual finite-evolution law. The source (6) is dark toward the long pair but is generally bright toward the double-short occupation: the negative long spectator can split. Thus the one-block all-outgoing-dark hypothesis of [renormalized dark passage](renormalized-dark-passage.md#dressed-evolution) cannot be applied directly to this source.

Instead retain the whole fixed collinear protected space

$$
\mathcal M=\mathcal H_{\mathrm{short},+}\widehat\otimes\mathcal E_-,
\qquad \mathcal H_{\mathrm{short},+}=\operatorname{Sym}^4_0(S_-),
\tag{17}
$$

where $\mathcal E_-$ contains both the negative long and negative short factors with their Cartan module. The space $\mathcal M$ has components in the triangle and double-short blocks, has no long-pair component, and contains $\Psi$. The principal matrix preserves it. The actual collinear internal generator and every first-bend interoccupation coefficient preserve it, by [the moving short sector](moving-short-sector.md#cluster-consequence). Hermiticity makes it reducing for those coefficients.

Remove the exact within-block transport $U=\bigoplus_jU_j$ first, writing the canonical finite-ray Hamiltonian as

$$
H_h^{\mathrm I}=\Lambda+hC+h^2B+O(h^3),\qquad C_{jj}=0.
\tag{18}
$$

The remainder and the finitely many coefficient derivatives used here are uniformly bounded on a fixed small regular interval. Equivalently, one can take the exact ODE with the actual canonical coefficients truncated at $h^2$; the result is unchanged by any such bounded $h^3$ remainder. The equal-spacing exceptional occupations are retained. Their first-order edges to the main cluster vanish identically by [occupation support](simple-crossing-wavepacket.md#occupation-support), so they introduce no omitted first-order path.

Let $M$ project onto (17) and $N=I-M$. In this internal frame $C(0)=0$. Its first derivative reduces $\mathcal M$. Its second derivative also reduces $\mathcal M$: the raw second derivative is zero on the symmetric ray, and the remaining terms are commutators of the first-bend coefficient with $G(0)$, both of which reduce $\mathcal M$. Hence

$$
NC(t)M=O(t^3).
\tag{19}
$$

On this symmetric trajectory, the distinct principal gaps are nonzero integer multiples of $2(r-a)=\nu^2t^2+O(t^4)$. This includes the exceptional occupations, whose energy is $4r$. For distinct principal blocks define an anti-Hermitian $S$ by

$$
N_jS_{jk}M_k
=-\frac{N_jC_{jk}M_k}{\lambda_j-\lambda_k},
\qquad MS N=-(NSM)^*,
\qquad MSM=NSN=0.
\tag{20}
$$

There is no division between equal principal energies: their complete first-order block was included in $G$, so $C$ has no such entry. Equation (19) makes $S$ smooth with $S(t)=O(t)$. Put $T_h=e^{hS}$ and conjugate (18). Then

$$
H_h^{\mathrm d}=\Lambda+hA+h^2E+O(h^3),\qquad
A=C+[\Lambda,S],\qquad [A,M]=0,
\tag{21}
$$

$$
E=B+[C,S]+\tfrac12[[\Lambda,S],S]-i\dot S.
\tag{22}
$$

In particular $A(0)=0$ and $\|A(t)\|\le C|t|$. Since $P_PM=0$, the exact evolution generated by $\Lambda+hA$ has identically zero outgoing long-pair amplitude from $\Psi$, even though its triangle and double-short components interact. At the contact, $C(0)=S(0)=0$ and the principal matrix is scalar, so

$$
\langle\Phi,E_{PT}(0)\Psi\rangle
=\langle\Phi,(B_{PT}(0)\Psi+iF_P'(0))\rangle
=\frac{3\sqrt2}{4}.
\tag{23}
$$

This construction includes the bright double-short propagation coherently; it does not discard that channel or replace successive amplitudes by probabilities.

## Endpoint

Let $V_h(t,s)$ be the original canonical finite-ray propagator, before removing $G$ or applying $T_h$. Let $D_\Lambda(t,s)$ be the exact principal phase propagator. Prepare and observe

$$
\begin{aligned}
\psi_{\mathrm{in},h}
&=U(-\rho)T_h(-\rho)D_\Lambda(-\rho,0)\Psi,\\
\mathcal A_h(\Phi,\Psi)
&=\left\langle\Phi,
D_\Lambda(0,\rho)T_h(\rho)^*U(\rho)^*
V_h(\rho,-\rho)\psi_{\mathrm{in},h}\right\rangle.
\end{aligned}
\tag{24}
$$

Every preparation and extraction factor in (24) is unitary, so the source is exactly normalized. The order-$h$ source correction in this specified dressed frame is zero. The full canonical off-resonant endpoint reconstruction is understood if one represents this retained ODE in the larger fast fiber; it is fixed by the convention preceding (7).

Removing the factors $T_h$ would change the observable. In the selected channel (16) gives $\langle\Phi,F_P(t)\rangle=i\sqrt2t/4+O(t^2)$, and the bare first-order Born integral contains

$$
-h\left[e^{i\Phi_P(t)/h}F_P(t)\right]_{-\rho}^{\rho},
\qquad \Phi_P(t)=\int_0^t\delta_P(s)\,ds.
\tag{25}
$$

Its natural size is $h\rho=h^{13/10}$, larger than $h^{4/3}$. Formula (2) concerns (24), with these endpoints matched. Smooth order-$h$ changes of the retained frame alter $F_P'(0)$ and $B_{PT}(0)$ by opposite contributions in $F_P'(0)-iB_{PT}(0)\Psi$, as in [the contact covariance proof](renormalized-dark-passage.md#frame-invariance); the physical endpoints must be transformed with the same change. Thus (1) is a passage coefficient for a specified physical preparation and extraction, not a frame-specific bare matrix element.

## Finite evolution

For completeness, the error estimate can be proved without a full matrix exponential or an all-outgoing-dark source hypothesis. Use the exact propagator of $\Lambda+hA$ as the unperturbed evolution in (21). It preserves $\mathcal M$. One Duhamel action of $h^2E$ is therefore the first action that can reach the long pair. In the principal interaction frame, each unperturbed $A$ propagator differs from the identity by $O(\rho^2)$, since $A(t)=O(t)$. Replacing these propagators on both sides of the single $hE$ interaction costs $O(h\rho^3)$. Subsequent $E$ actions cost $O(h^2\rho^2)$, and the Hamiltonian $O(h^3)$ remainder costs $O(h^2\rho)$. Thus

$$
\mathcal A_h
=-ih\int_{-\rho}^{\rho}e^{i\Phi_P(t)/h}
\langle\Phi,E_{PT}(t)\Psi\rangle\,dt
+O(h\rho^3+h^2\rho^2+h^2\rho).
\tag{26}
$$

The constant contact amplitude in (23), the quadratic gap, and the cubic oscillatory integral give

$$
\int_{\mathbb R}e^{i\kappa t^3/(3h)}dt
=c_0|\kappa|^{-1/3}h^{1/3}.
\tag{27}
$$

The integral is understood by its oscillatory tails. Replacing the smooth amplitude by its contact value costs $O(h\rho^2)$. Replacing the exact phase by its cubic part costs $O(\rho^5)$ using the generic quadratic-contact estimate; the symmetric ray actually has a smaller phase error. The two cubic tails cost $O(h^2/\rho^2)$ after the outer factor $h$. Consequently the full remainder in (26) is

$$
O(h\rho^2+\rho^5+h^2/\rho^2
+h\rho^3+h^2\rho^2+h^2\rho)=O(h^{7/5})
\tag{28}
$$

at $\rho=h^{3/10}$. Equations (23), (26) and (27) prove (2). This also shows why all first-order triangle–double-short paths are harmless at the claimed precision after the protected-space dressing: their pure first-order evolution cannot leave $\mathcal M$, and their modification of a second-order escape is contained in $O(h\rho^3)$.

## Scope

The old $294$ protection fails in a complete selected coherent finite-ray passage, already at order $h^{4/3}$ in amplitude, for the explicitly normalized source (6). The source differs from the paired active-image dark inclusion whose entire contact coefficient cancels in [the complete dark contact result](complete-dark-contact-coefficient.md); that cancellation does not apply to this permanently short source. The new calculation uses a single physical bend, the actual symmetric zero-angular-momentum principal trajectory, both direct and virtual second coefficients, the complete selected internal third jet, and a fixed normalized endpoint convention.

The coefficient has not been promoted to a BFSS packet estimate. Spatial and momentum fluctuations, normalized physical angular projection, reconstruction with sufficiently small PDE error, and propagation into an escaping channel remain separate requirements. In particular this local result does not decide the existence of higher-rank positive point spectrum.

The subsequent [short-sector packet theorem](short-sector-crossing-packet.md) proves the corresponding normalized actual local BFSS matrix-PDE passage for an axis-covariant coherent preparation, with the same selected coefficient and $O(h^{7/5})$ error. Fixed angular normalization and outgoing radiation remain separate.
