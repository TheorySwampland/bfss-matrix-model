# Spectral variance and kinetic polarization of the spin source

Batch-95 update: the [actual multiplet spin gap](point-multiplet-spin-gap.md) shows that the compact kernel columns below cannot be complete positive-energy point multiplets. The point charge equations force right-$44$ mass $11/64$, where $|\mathcal C|\ge1/8$, hence $\|\mathcal C\Psi\|^2\ge11/4096$. The resonant part can still cancel against the retained nonresonant and zero responses; no near-energy capture follows without the complete charge-normal residual estimate.

## Result and scope

The bounded spin source has an explicit Yukawa torque, an exact zero-energy response and a positive defect from free kinetic polarization on every actual primitive point multiplet. These give quantitative spectral information, while retaining the distinction between physical source capture and a different polarization defect.

The finite spin representation alone does not supply a positive source variance: the spin-source operator has an exact kernel on nonzero smooth compact physical columns at every rank. Those columns are not asserted to be point states. The actual source still has no proved positive near-energy capture or uniformly vanishing norm in the mass window.

Keep the notation of [the bounded spin theorem](point-bounded-spin-source.md): $H\Psi=E\Psi$, $E=q^2>0$, $Q_\alpha\Psi=q\Psi\Gamma_\alpha$, $\|\Psi\|_{\rm col}=1$, $d=N^2-1$, and

$$
\begin{gathered}
\mathcal B_2U=\sum_{i<j}S_{ij}UR_{ij},
\qquad
\mathcal C=2I-\tfrac14\mathcal B_2,
\qquad
\|\mathcal B_2\|\le18d,\\
\mathcal Y=\mathscr P\mathcal C\Psi
=(\sqrt H-q)^2\mathscr P f\Psi,
\qquad f=r^2/2,\qquad P_E\mathcal Y=0,\\
M_N^2=\frac{81}{4}d^2-4,
\qquad \|\mathcal Y\|\le M_N.
\end{gathered}
\tag{1}
$$

Here $\mathscr P$ remains the full physical sixteen-charge resonant projection on positive energy, and $P_E$ is the whole physical atom. Define

$$
P_0=\mathbf1_{\{0\}}(H),
\qquad
\kappa_N=4\sqrt{2N(N^2-1)},
\qquad
m_2=\|r\Psi\|^2.
\tag{2}
$$

The torque $\mathcal T=[H,\mathcal C]$ is multiplication by a matrix linear in position and quadratic in physical fermions. The new estimates include

$$
\boxed{
\begin{gathered}
\|\mathcal T(X)\|\le3\kappa_Nr,\\
P_0\mathcal C\Psi=E P_0f\Psi,
\qquad
\|\mathcal Y\|^2+E^2\|P_0f\Psi\|^2\le M_N^2,\\
\|\chi_\delta(H/E)\mathscr P\mathcal T\Psi\|
\le2\delta E M_N,
\qquad 0<\delta\le\tfrac14.
\end{gathered}
}
\tag{3}
$$

The last line is a near-energy estimate for the actual torque with an explicit width gain and no upper position moment. It follows from $\mathscr P\mathcal T\Psi=(H-E)\mathcal Y$; it must not be divided by $H-E$ to claim capture of $\mathcal Y$ in that same window.

There is also an actual point-state lower bound. If $\Pi_D$ is the full simultaneous polarization of the free kinetic charges on the original physical Hilbert space, then

$$
\boxed{
\|(I-\Pi_D)\Psi\|^2
\ge\frac1{(18d+10)^2}.
}
\tag{4}
$$

This is a kinetic-polarization defect. The projection $\Pi_D$ mixes physical $H$ energies, so (4) is not exterior occupation or Ward-source capture. These batch-94 conclusions await independent review; the original existence question remains unresolved.

## Actual Yukawa torque

Use the [physical coefficient convention](radial-spinor-energy.md#coefficient-convention):

$$
\begin{gathered}
H=K+V_B+\mathsf F,
\qquad K=-\tfrac12\Delta,
\qquad
\mathsf F(X)=-\frac i2\theta^tM_X\theta,\\
M_X=\sum_i\operatorname{ad}(X_i)\otimes\gamma^i,
\qquad
G_{ij}=I_d\otimes\gamma^{ij},
\qquad
S_{ij}=\frac i4\theta^tG_{ij}\theta.
\end{gathered}
\tag{5}
$$

The bracket is $[X,Y]=(XY-YX)/i$ on trace-orthonormal Hermitian color coordinates. Both $M_X$ and $G_{ij}$ are real skew matrices on the $16d$ fermion coefficients. Since $K$ and the scalar potential $V_B$ commute with the constant spin operator,

$$
\boxed{
\begin{aligned}
[\mathsf F,S_{ij}]&=\frac14\theta^t[M_X,G_{ij}]\theta,\\
\mathcal T U=[H,\mathcal C]U
&=-\frac1{16}\sum_{i<j}
\theta^t[M_X,G_{ij}]\theta\,UR_{ij}.
\end{aligned}
}
\tag{6}
$$

This is an anti-Hermitian multiplication operator, as a commutator of two self-adjoint operators should be. Every product in (6) applied to the point column is an actual closed-domain product by primitive Schwartz regularity.

For a real skew matrix $A$, the CAR give $\|\theta^tA\theta\|\le\tfrac12\operatorname{Tr}|A|$. The color normalization gives $\|\operatorname{ad}X\|_{\rm HS}^2=2N\|X\|^2$. Since $[\gamma^k,\gamma^{ij}]$ is zero unless $k=i$ or $j$,

$$
\|[M_X,G_{ij}]\|_{\rm HS}^2
=128N\left(\|X_i\|^2+\|X_j\|^2\right).
\tag{7}
$$

Thus, with $r_{ij}^2=\|X_i\|^2+\|X_j\|^2$,

$$
\|[\mathsf F,S_{ij}]\|
\le\frac18\operatorname{Tr}|[M_X,G_{ij}]|
\le\kappa_Nr_{ij},
\qquad
\sum_{i<j}r_{ij}^2=8r^2.
\tag{8}
$$

The right Clifford row has the exact Casimir $\sum_{i<j}R_{ij}^2=18I$. Apply the operator-row inequality to the first line of (6), and the corresponding column inequality to $U\mapsto(UR_{ij})_{i<j}$. This proves

$$
\|\mathcal T(X)\|
\le\frac14\sqrt8\,\kappa_Nr\sqrt{18}
=3\kappa_Nr.
\tag{9}
$$

The estimate has no extra factor $d$ from the many-body norm of $S_{ij}$.

## Spectral moment with the full polarization retained

Let $\nu$ be the positive physical spectral measure of $\mathcal Y=\mathscr P\mathcal C\Psi$. It has no mass at zero or at $E$. Since $H$ commutes with $\mathscr P$,

$$
(H-E)\mathcal Y
=\mathscr P\mathcal T\Psi.
\tag{10}
$$

This gives the actual second-moment and annulus estimates

$$
\boxed{
\begin{aligned}
\int_{(0,\infty)}(\lambda-E)^2\,d\nu(\lambda)
&=\|\mathscr P\mathcal T\Psi\|^2
\le9\kappa_N^2m_2,\\
\|\mathbf1_{\{|H-E|\ge\omega E\}}\mathcal Y\|
&\le\min\left\{M_N,
\frac{3\kappa_N\sqrt{m_2}}{\omega E}\right\},
\qquad\omega>0.
\end{aligned}
}
\tag{11}
$$

The explicit cost $m_2$ is finite by primitive regularity. No rank-uniform upper bound for it is inserted. Consequently (11) is not a uniform small estimate on a fixed relative annulus in the mass window.

Conversely, on the actual source shell $|H/E-1|\le2\delta$, (10) and the bounded spin norm imply

$$
\|\chi_\delta(H/E)\mathscr P\mathcal T\Psi\|
\le2\delta E\|\mathcal Y\|
\le2\delta E M_N.
\tag{12}
$$

This proves the last line of (3) without an upper moment. It is a bound on the projected linear Yukawa torque, with its correlations retained. The original Ward source satisfies $W=(\sqrt H+q)\mathcal Y/3$; the torque instead has an additional factor $H-E$. The additional zero is precisely why its estimate cannot be reversed at the physical atom.

To display the first moment honestly, let $\nu_{\rm nr}$ be the spectral measure of $(P_+-\mathscr P)\mathcal C\Psi$, where $P_+=I-P_0$. The exact double-commutator identity and the complete spectral decomposition give

$$
\boxed{
\begin{aligned}
\int_{(0,\infty)}(\lambda-E)\,d\nu(\lambda)
={}&\frac12\langle\Psi,[\mathcal C,[H,\mathcal C]]\Psi\rangle_{
\rm col}\\
&-\int_{(0,\infty)}(\lambda-E)\,d\nu_{\rm nr}(\lambda)
+E\|P_0\mathcal C\Psi\|^2.
\end{aligned}
}
\tag{13}
$$

The nonresonant integral retains both sides of $E$, and the final term comes from the negative centered energy of the zero atom. Neither may be dropped to give the first moment a positive sign. The polynomial multiplier domain makes all displayed moments and commutator pairings finite.

## Exact zero-energy response

The zero atom can be evaluated without assigning it a normalized-charge polarization. Use the same projected spin-commutator calculation as in the preceding note, now with $P_0Q_\alpha=0$. It gives

$$
qP_0\mathcal B_2\Psi
=P_0(20D_{\rm av}+8M_{\rm av}),
\tag{14}
$$

where $D_{\rm av}=\operatorname{av}_\alpha D_\alpha\Psi\Gamma_\alpha$ and $M_{\rm av}=\operatorname{av}_\alpha M_\alpha\Psi\Gamma_\alpha$ retain the actual kinetic and quadratic charge parts. The point equation gives $P_0D_{\rm av}=-P_0M_{\rm av}$. The [zero block of the exact Ward primitive](point-quadratic-ward-resonance.md#physical-joint-polarization), equation (18), gives

$$
P_0M_{\rm av}=\frac{Eq}{3}P_0f\Psi.
\tag{15}
$$

Equations (14)--(15) prove

$$
\boxed{
P_0\mathcal B_2\Psi=-4E P_0f\Psi,
\qquad
P_0\mathcal C\Psi=E P_0f\Psi.
}
\tag{16}
$$

In particular, the full variance separates as

$$
\boxed{
\|\mathcal Y\|^2+E^2\|P_0f\Psi\|^2
=\frac1{16}\|\mathcal B_2\Psi\|^2-4
-\nu_{\rm nr}((0,\infty))
\le M_N^2.
}
\tag{17}
$$

The physical $E$ atom in the other polarizations remains inside $\nu_{\rm nr}$. It has zero centered energy in (13), but it need not have zero norm in (17).

The squared torque also has its full positive decomposition:

$$
\|\mathcal T\Psi\|^2
=\int(\lambda-E)^2\,d\nu
+\int(\lambda-E)^2\,d\nu_{\rm nr}
+E^4\|P_0f\Psi\|^2.
\tag{18}
$$

Thus (9) controls the combined resonant, nonresonant and zero responses; the positive summands are not assigned to the resonant source alone.

## Free kinetic polarization and an actual point defect

Let $D_\alpha$ be the kinetic supercharges on the original physical Hilbert space, so $D_\alpha^2=K=-\Delta/2$. The kinetic operator has no $L^2$ zero eigenvector. Define its bounded normalized charges and full simultaneous projection by

$$
L_\alpha^D=D_\alpha K^{-1/2},
\qquad
\Pi_D=\prod_{\alpha=1}^{16}
\frac{I+L_\alpha^D\mathsf R_\alpha}{2}.
\tag{19}
$$

These commute with the physical gauge action. The inverse-square-root expression is understood through its bounded Fourier multiplier, with the measure-zero momentum origin omitted. It has no relation to the zero eigenspace of the interacting $H$.

At a nonzero momentum $p$, write $k=|p|/\sqrt2$. Every $U$ in the kinetic resonant fiber satisfies $D_\alpha(p)U=kU\Gamma_\alpha$. The spin matrices commute with $k$, and the rank-two gamma sum of the preceding note has no potential part at this fiber. Its exact commutator calculation consequently gives $2k\Pi_D\mathcal B_2U=20kU$. Therefore

$$
\boxed{
\Pi_D\mathcal B_2\Pi_D=10\Pi_D,
\qquad
\Pi_D\mathcal C\Pi_D=-\tfrac12\Pi_D.
}
\tag{20}
$$

This is an operator identity on genuine physical $L^2$ columns, obtained by the Fourier direct integral. No plane wave is used as a point state.

For the actual primitive point multiplet, the bounded spin theorem gives $\langle\Psi,\mathcal B_2\Psi\rangle=8$. Put $A=\mathcal B_2-10I$ and $u=(I-\Pi_D)\Psi$. Then

$$
\Pi_DA\Pi_D=0,
\qquad
\langle\Psi,A\Psi\rangle=-2,
\qquad
\|A\|\le18d+10.
\tag{21}
$$

Expanding one factor at a time, and keeping the vanishing compatible compression, yields

$$
2
\le|\langle u,A\Psi\rangle|
+|\langle\Pi_D\Psi,Au\rangle|
\le2(18d+10)\|u\|.
\tag{22}
$$

This proves (4). The lower bound is of order $N^{-4}$ for the squared defect. It requires neither an upper coordinate moment nor a rank assumption on the point multiplet's total angular momentum. Because $\Pi_D$ generally does not commute with the interacting Hamiltonian, the result cannot be substituted for a lower bound on the resonant near-energy measure $\nu$.

## Why a finite-spin gap cannot supply capture

The operator $\mathcal C$ itself has no positive lower singular-value bound, even on the smooth physical core. This can be shown within the actual fermion and right-column representations.

For a physical Spin(9) type $V_\lambda$ and a right type $V_\rho$, the diagonal action on columns has generator $S_{ij}U-UR_{ij}$. On a diagonal irreducible summand $V_\mu$, its Casimir identity is

$$
\mathcal B_2
=\tfrac12\left(C_\lambda+C_\rho-C_\mu\right).
\tag{23}
$$

Every one-color physical Clifford module and the right Clifford factor contain $84=\Lambda^3\mathbb R^9$, whose Casimir is 18. The tensor product $84\otimes84^*$ contains $126=\Lambda^4\mathbb R^9$. Indeed, the equivariant map

$$
(\alpha,\beta)\longmapsto
\sum_{a=1}^9(\iota_a\alpha)\wedge(\iota_a\beta)
\tag{24}
$$

is nonzero: $\alpha=e^{123}$ and $\beta=e^{145}$ give $e^{2345}$. The irreducible four-form has Casimir 20, so on this summand

$$
\boxed{
\mathcal B_2=(18+18-20)/2=8,
\qquad \mathcal C=0.
}
\tag{25}
$$

The physical $d$-color fermion module contains an $84$ for every $d\ge1$. For odd $d$, retain one $84$ and pair the other factors into singlets. For even $d$, the nonzero wedge-and-Hodge map $84\otimes84\to84$, $(\alpha,\beta)\mapsto*(\alpha\wedge\beta)$, supplies the first $84$, and the remaining factors can again be paired. These are representation inclusions, with no factorization premise imposed on a point state.

To retain the physical gauge constraint, choose a regular bosonic configuration whose joint centralizer is the center, and a compact local slice near its orbit. A nonzero column $v$ from (25), multiplied by a smooth slice bump, extends gauge equivariantly along the compact gauge orbit. The adjoint-fermion gauge action is trivial on the center and commutes with $\mathcal C$, so this defines a nonzero smooth compact physical column $U$ satisfying

$$
\mathcal CU=0,
\qquad
\mathscr P\mathcal CU=0.
\tag{26}
$$

The support can be chosen inside the regular orbit tube, with the bump vanishing near its boundary. Thus no singular-orbit extension or boundary condition is introduced. Equation (26) is an actual physical test construction; it does not satisfy a claimed point equation. It shows that a capture bound based only on the finite spin spectrum of $\mathcal C$ cannot replace the missing dynamics of the actual point state.

## Remaining near-energy question and provenance

The actual source retains the bounded representation $X_{q,\delta}=(\sqrt H+q)\chi_\delta(H/E)\mathcal Y/(3q)$. Equations (11)--(18) add explicit torque moments and the exact zero block. Equation (4) forces a positive kinetic-polarization defect on the actual point column. None controls the near-energy mass of $\nu$ from below, and the torque moment introduces the explicitly retained $m_2$ when used to bound an energy annulus. The genuine physical kernel (26) excludes a purely finite-spin lower-gap argument.

The concrete missing information is still the interacting near-energy correlation of $\mathscr P\mathcal C\Psi$, together with its spatial occupation. The positive kinetic defect and the signed variance decomposition locate distinct requirements rather than identifying them with that correlation.

The unit entry and the published bounded spin note were reread in full. The Markdown style skill remains applied. The physical coefficient convention, primitive Schwartz domain, quadratic Ward identity and single-color Spin(9) Casimir are accepted own-unit inputs. One focused helper derived the sharp torque row estimate and finite-spin physical-kernel construction; the route lead derived the zero block, full variance decomposition, near-shell torque bound and kinetic-polarization defect. Only this new own-unit note is written. No unchanged proof is broadly re-audited, and no external source, other research unit, forum, AGENTS2.md, shared metadata or commit is used.
