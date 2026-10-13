# Stability of the rotating SU(2) orbit

Date: 2026-10-13. Status: explicit constrained classical linearization, exact equal-radius spectrum, exact axial quadrupole instability, and a numerical pilot of full angular-momentum reduction. This studies dynamics rather than the energy-versus-breakup comparison in [variational route](variational-route.md). No quantum eigenvalue is constructed or excluded.

## Result

Rotation changes the conclusion of [breathing-orbit stability](high-energy-orbit-stability.md): the off-block spin-$1/2$ perturbations of the reducible SU(3) embedding become oscillatory at equal radii. Nevertheless, that orbit has exact free relative motion at fixed full angular momentum. The principal SU(3) rotator has seven nongauge zero-frequency Jordan blocks in its linear symplectic slice, including after fixing the full SO(9) momentum and removing its orbit tangents. Those shape directions have representatives satisfying the nonlinear Gauss and fixed-momentum equations. Thus neither equal-radius embedding provides a strictly elliptic normal linear flow.

The principal axial family is worse: for $r_1=r_2=1$, $r_3=\rho>0$, every $\rho\ne1$ has an explicitly identified physical hyperbolic quadrupole mode. A triaxial numerical example also has hyperbolicity after the same full momentum reduction. No claim about every triaxial shape is needed or established.

The equal-radius principal orbit is not proved nonlinearly unstable. In particular an explicit fixed-momentum path along each of its radial zero directions raises the energy at fourth order. Degeneracy rules out a positive quadratic normal form, while leaving a nonlinear degenerate construction open.

## Rotating frame

For $[T_i,T_j]=i\epsilon_{ijk}T_k$, take

\[
X_{2i-1}=r_i\cos(\omega_it)T_i,
\qquad X_{2i}=r_i\sin(\omega_it)T_i,
\qquad\omega_i^2=\sum_{j\ne i}r_j^2.
\]

The other three matrices vanish. This is a relative equilibrium of the specified bosonic BFSS principal Hamiltonian. Unequal frequencies need not give a closed orbit in the original frame, but the relative equilibrium is stationary in the rotating frame.

Write the perturbations as

\[
\begin{pmatrix}\delta X_{2i-1}\\\delta X_{2i}\end{pmatrix}
=\begin{pmatrix}\cos\omega_it&-\sin\omega_it\\
\sin\omega_it&\cos\omega_it\end{pmatrix}
\begin{pmatrix}u_i\\v_i\end{pmatrix}.
\]

Put $L_i=[T_i,\cdot]$, $K_r=\sum_i r_i^2L_i^2$, and $\Omega=\operatorname{diag}(\omega_i)$. Direct differentiation gives

\[
\ddot u-2\Omega\dot v+Qu=0,
\qquad
\ddot v+2\Omega\dot u+Bv=0,
\]

where

\[
\begin{aligned}
B_{ij}&=\delta_{ij}(K_r-\omega_i^2),\\
Q_{ij}&=\delta_{ij}(K_r-\omega_i^2)
+r_ir_j(L_iL_j-2L_jL_i).
\end{aligned}
\]

The three unused spatial perturbations satisfy $\ddot w_a+K_rw_a=0$. The linear Gauss equation is

\[
\sum_i r_iL_i(\dot u_i-2\omega_i v_i)=0.
\]

The two copies of $-\omega_i v_i$ come respectively from varying momentum in the radial coordinate and varying position in the tangential coordinate. Omitting either term would give the wrong physical spectrum.

For equal radii $r_i=r$, use $\tau=rt$ and primes for its derivatives. Then $\omega/r=\sqrt2$, $B/r^2=L^2-2$, and $Q/r^2=\mathcal A-2$, with the breathing-orbit operator

\[
\mathcal A_{ij}=L^2\delta_{ij}-L_iL_j+2i\epsilon_{ijk}L_k.
\]

On color spin $\ell$, put $b=\ell(\ell+1)$. If $a$ is an eigenvalue of $\mathcal A$, the ansatz $e^{i\sqrt{s}\tau}$ gives

\[
(a-2-s)(b-2-s)-8s=0.
\]

The complete physical frequency list is therefore:

| Sector | Multiplicity per color-spin copy | Squared frequency $s$ |
| --- | --- | --- |
| Active total spin $\ell+1$ | $2\ell+3$ for each branch | $(\ell-1)(\ell-2)$ and $(\ell+1)(\ell+2)$ |
| Active total spin $\ell$, after Gauss/gauge | $2\ell+1$ | $\ell(\ell+1)+6$ |
| Active total spin $\ell-1$, for $\ell\ge1$ | $2\ell-1$ for each branch | $\ell(\ell-1)$ and $(\ell+2)(\ell+3)$ |
| Three unused spatial directions | $3(2\ell+1)$ | $\ell(\ell+1)$ |

For the longitudinal sector, Gauss reads $u'=2\sqrt2v$, and the remaining equation is $v''+(b+6)v=0$. The static longitudinal $u$ is gauge. Consequently its unreduced zero branch contributes no physical pair. Color spin zero must be treated separately as exact free motion in the original frame.

All integer-spin nonzero branches are oscillatory. Among positive half-integer color spins, the only negative branch is $\ell=3/2$, total spin $5/2$, with $s=-1/4$ and growth rate $r/2$. Thus the breathing criterion based on any half-integer color spin does not carry over to rotation.

## Physical SU(3) spectrum

The principal embedding has color decomposition $V_1\oplus V_2$. After Gauss/gauge reduction but before fixing angular momentum, the spectrum is:

| Color spin | Squared frequency and real configuration multiplicity |
| --- | --- |
| $1$ | $0\times6$, $2\times9$, $6\times5$, $8\times3$, $12\times1$ |
| $2$ | $0\times7$, $2\times3$, $6\times15$, $12\times12$, $20\times3$ |

Each zero-frequency branch is a nontrivial Jordan block. Explicit solutions along a fixed profile in the indicated representation are

\[
\begin{array}{c|c}
(\ell,J)&(u,v)\\\hline
(1,2)&(-\sqrt2D,\ C+D\tau)\\
(1,0)&(D/\sqrt2,\ C+D\tau)\\
(2,3)&(C+D\tau,\ -D/\sqrt2).
\end{array}
\]

The six color-spin-one zero directions are generated by the $U(3)/SO(3)$ rotation orbit: in complex coordinates $Z_i=X_{2i-1}+iX_{2i}=re^{i\omega t}T_i$, a real symmetric generator $iS\in\mathfrak u(3)$ gives $u=0$, $v_i=rS_{ij}T_j$. Its trace and traceless parts give total spins zero and two. Antisymmetric rotations can be compensated by the embedded gauge group.

The seven color-spin-two zero directions have total spin three. Spatial rotations of the background contain only the color matrices $T_i$, hence only color spin one. A gauge tangent in color spin two belongs to total spin two, not three. Therefore neither kind of tangent removes these seven shape directions.

For the reducible embedding, the additional color content is $V_0\oplus2V_{1/2}$ instead of $V_2$. The two half-spin copies together have real spectrum

\[
s=\frac34\quad(20),\qquad
s=\frac{15}4\quad(8),\qquad
s=\frac{27}4\quad(4).
\]

This is gyroscopic stabilization of the breathing off-block instability. It does not make the quadratic rotating energy positive. The $s=3/4$ active branch has negative rotating-frame energy, whereas the unused-space modes at the same frequency have positive energy. For example, in the active scalar block $a=-1/4$, $b=3/4$, taking $u=U\cos\sqrt{s}\tau$, $v=V\sin\sqrt{s}\tau$ gives energy $-9U^2/16$ for $s=3/4$ and $9U^2/8$ for $s=15/4$. The opposite signs at coincident frequency do not themselves prove nonlinear instability.

Its centralizer supplies nine inertial free coordinates. This escape also survives exact fixed angular momentum: for a centralizer matrix $S$, add $X_7=(c+tv)S$, $P_7=vS$. All mixed traces with $T_i$ vanish, the added angular tensor is zero, and Gauss holds exactly. Thus this reducible rotator cannot be normally confining at fixed full momentum.

## Full angular-momentum reduction

Fix the entire tensor

\[
\mu_{IJ}=\operatorname{Tr}(X_IP_J-X_JP_I),
\]

not only its three selected plane entries. At equal radii its SO(9) stabilizer is $U(3)\times SO(3)$. On the principal gauge quotient the spatial orbit has dimension $30$, and the moment-stabilizer orbit has dimension six. The linear constraint space modulo gauge and moment-stabilizer tangents has phase dimension

\[
144-(8+30)-(8+6)=92.
\]

This is a linear symplectic slice. The remaining diagonal SO(3) and unused-space SO(3) isotropy groups act on it, with moment conditions starting at quadratic order. It must not be mistaken for a smooth $92$-dimensional final quotient. The reducible embedding has a further gauge U(1) stabilizer and a $94$-dimensional analogous slice.

The color-spin-one part reduces to six ordinary oscillators, with $s=6$ of multiplicity five and $s=12$ of multiplicity one. All linear angular-momentum derivatives vanish on color-spin-two perturbations, because that color representation is trace-orthogonal to every $T_i$. The complete principal slice spectrum is consequently

\[
s=0\ (7),\quad 2\ (3),\quad 6\ (20),\quad12\ (13),\quad20\ (3).
\]

The surviving zero modes are not solely artifacts of linearizing a singular moment level. At $r=1$, set $c=\operatorname{Tr}T_i^2=2$, $J=c\sqrt2$, and choose any radial zero-mode profile $A_i$ in color spin two, total spin three. Put

\[
Q_i=T_i+\epsilon A_i,
\quad M_{ij}=\operatorname{Tr}(Q_iQ_j),
\quad B_j=J\sum_k(M^{-1})_{jk}Q_k.
\]

Initial data $X_{2i-1}=Q_i$, $X_{2i}=0$, $P_{2i-1}=0$, $P_{2i}=B_i$ satisfy exact Gauss and exactly the original angular tensor, because $\operatorname{Tr}Q_iB_j=J\delta_{ij}$. Their tangent is $\delta X_{2i-1}=A_i$, $\delta P_{2i}=\sqrt2A_i$, precisely the zero-frequency radial direction. Its norm is invariant under the residual compact rotations, so that quotient cannot discard all of these shape variations.

There is a useful nonlinear caution. Define $G_{ij}=\operatorname{Tr}A_iA_j\ge0$. Along this exact fixed-momentum path, $M=2I+\epsilon^2G$. The quadratic change in potential is $\epsilon^2\operatorname{tr}G$, and the cubic change vanishes: in the real spin-one representation, color spin one is antisymmetric and spin two symmetric, so the relevant cubic trace pairs orthogonal color types. The exact energy difference is

\[
E(\epsilon)-E(0)
=\epsilon^4\left[
\operatorname{tr}\frac{G^2}{2I+\epsilon^2G}
+\frac12\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2
\right]>0
\]

for a nonzero profile and sufficiently small nonzero $\epsilon$. Thus these paths are flat only to second order. Relaxation in other directions and a complete nonlinear normal form have not been analyzed.

## Exact axial instability

Set $r=(1,1,\rho)$ and $a=\rho^2>0$. Every principal embedding of SU(N) with $N\ge3$ contains color spin two, so the following calculation applies beyond SU(3). With $e_\pm=(1,\pm i,0)/\sqrt2$ and standard color states $|m\rangle$, the total magnetic-zero physical subspace has basis

\[
e_z\otimes|0\rangle,
\qquad\frac{e_+\otimes|-1\rangle-e_-\otimes|1\rangle}{\sqrt2}.
\]

Both vectors obey the weighted divergence constraint, and $\Omega$ preserves this property. The exact matrices on this subspace are

\[
Q=\begin{pmatrix}4&2\sqrt6\rho\\2\sqrt6\rho&6\end{pmatrix},
\quad B=4I,
\quad\Omega=\operatorname{diag}(\sqrt2,\sqrt{1+a}).
\]

Eliminating $v$ gives

\[
\begin{aligned}
\det[(4-s)(Q-sI)-4s\Omega^2]
&=(s-2)(s-12)\\
&\quad\times[s^2-4(a+4)s-16(a-1)].
\end{aligned}
\]

The last factor has roots

\[
s_\pm=2\left[a+4\pm\sqrt{a^2+12a+12}\right].
\]

For $a>1$, $s_-<0$, with growth rate

\[
\kappa_0=\sqrt{2\left(\sqrt{a^2+12a+12}-a-4\right)}.
\]

For $0<a<1$, use the magnetic $m=\pm3$ sector instead. Its scalar coefficients are $Q=3(a-1)$, $B=3a+1$, and $\omega^2=1+a$, giving

\[
s=a-1,\quad9a+3;
\qquad\kappa_3=\sqrt{1-a}>0.
\]

Those highest-weight profiles are also Gauss-free. All these modes lie in color spin two, hence have zero linearized full spatial momentum and cannot be spatial symmetry tangents. The $m=0$ unstable block is fixed by the remaining axial diagonal rotation. For the $|m|=3$ unstable block, real growing eigenvectors have zero quadratic residual momentum: that momentum is conserved by the linearized Hamiltonian flow but would otherwise grow as $e^{2\kappa_3t}$. The unused-space rotations act trivially on these active perturbations. The hyperbolicity therefore survives the physical momentum constraint rather than arising from changing a conserved rotation charge.

## Pilot and source

The [program](rotating-orbit-probe.py) constructs the full $144\times144$ canonical rotating-frame flow. It imposes every linear Gauss component and all $36$ derivatives of the spatial moment tensor, then removes gauge and moment-stabilizer orbit tangents. It records the residual compact-isotropy caveat through the name “linear slice.” Run:

```sh
uv run research/bfss-higher-rank-excited-states/work/rotating-orbit-probe.py
```

The [result](rotating-orbit-result.json) confirms the principal equal-radius slice dimension $92$, kernel dimension seven, and squared-flow kernel dimension fourteen. For $(1,1,1.01)$ it finds positive growth rates $0.1095823$ twice and $0.1265024$ once. The triaxial example $(0.99,1,1.01)$ has rates $0.0868640$, $0.1757232$, and $0.1774240$. Constraint-preservation and quotient-representative defects are at floating-point roundoff. The numerical examples support the explicit calculations and illustrate a triaxial case; they are not an interval-certified classification.

The equal-radius integer-spin frequency formulas are already present in Savvidy and Savvidy, [*Stability of the rotating ellipsoidal D0-brane system*, hep-th/0009029](https://arxiv.org/html/hep-th/0009029), equations (19), (24)–(25), and (33). The distinction between oscillatory spectrum, Jordan drift, and momentum reduction is retained here rather than interpreting nonnegative squared frequencies as a complete nonlinear stability theorem. The half-integer reducible sector follows from the explicit same finite-spin algebra.

Axenides, Floratos, and Perivolaropoulos, [*Quadrupole Instabilities of Relativistic Rotating Membranes*, hep-th/0105292](https://arxiv.org/html/hep-th/0105292), derives the anisotropic rotating-frame equations and finds quadrupole instability, with the corresponding matrix-model interpretation. The axial factors above give an explicit finite-SU(3) realization and explain why fixing the full rotation tensor does not remove those modes. No novelty claim for the older fluctuation spectra is intended.

## Remaining scope

Within the isotropic SU(2)-embedding family, every irreducible embedding at $N\ge3$ contains the physical quadrupole zero block, and every reducible embedding has a nontrivial centralizer and exact free relative motion. Axial anisotropy of the irreducible family creates hyperbolicity. These results make this family a poor direct source of nondegenerate elliptic quasimodes.

They leave degenerate quantization, other relative equilibria, and other trapped trajectories open. A stable classical orbit, a semiclassical oscillator, or a quasimode would still not prove an exact normalizable embedded eigenstate of the full supersymmetric BFSS operator. The previous breakup-energy obstruction remains a separate issue.
