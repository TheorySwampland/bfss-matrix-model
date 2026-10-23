# Research batch 089

Date: 2026-10-23. This batch continues [batch 088](batch-088.md), published at 2950d47. The unit [ENTRY](../ENTRY.md) was read fully on continuation and after the context transition. The unit tree was initially clean. The forum remains closed and there is no partner unit. **The assertion of unbounded positive point spectrum at every fixed rank remains unresolved.** This batch establishes no new BFSS eigenvalue or point-spectrum exclusion.

## Certified classical return

The [corrected aperture](../work/bfss-axial-corrected-aperture.md) specifies an exact finite canonical section map, using the accepted dynamical cubic launch coefficients. The physical section has $p_r=0$ and $H=1$; its four independent coordinates $(s,b,p_s,p_b)$ range over a box of halfwidth $10^{-10}$ about the specified center. An interval Newton argument encloses the unique positive radial root. The enclosing six-dimensional product box contains this exact constrained family and also some nearby energies.

One new CAPD computation, at 192-bit MPFR precision and Taylor order 22, encloses the complete family through an outward and an inward crossing of matrix radius three. It uses 867 adaptive steps. Every event sign is checked on full trajectory-segment enclosures; the result does not infer a crossing from a sampled orbit.

| Event | Outward-rounded time enclosure | Flux throughout the bracket |
| --- | --- | --- |
| Outward | $[50.9174218749,50.9682031251]$ | $[2.28689881860,2.44077589912]$ |
| Inward | $[59.3881249999,59.4877343751]$ | $[-2.98165167850,-2.77211561320]$ |

Here the flux is $\mathcal R\dot{\mathcal R}$. The full propagated family satisfies $\mathcal R<4.837116$ up to the final validated endpoint, before time 60. The excursion visits the positive cubic-axis valley. It is a different exact launch from the earlier quadratic representative, whose floating-point flight visited an off-axis valley.

The [full-matrix extension](../work/bfss-axial-ambient-return.md) uses the actual nine-matrix bosonic vector field. In the weighted distance

$$
N_{15}(\Delta X,\Delta P)^2=225|\Delta X|^2+|\Delta P|^2,
$$

its explicit force derivative estimate gives $N_{15}(t)\le e^{15t}N_{15}(0)$. Initial distance below $10^{-400}$ therefore remains below $10^{-9}$ throughout the certified horizon. The resulting radius and flux errors preserve both crossings.

Intersecting this neighborhood with the exact energy-one, zero-Gauss and zero-spatial-charge set gives a relatively open physical neighborhood. It contains explicitly constructed points outside every spatial/color symmetry image of the three-amplitude factor: add $X_4=10^{-403}\operatorname{diag}(1,1,-2)/\sqrt6$, set $P_4=0$, and rescale the original momenta by the stated exact energy correction. The increased color span proves the nonfactor claim. This is a full bosonic finite-time classical return, even though the quantitative neighborhood is extremely small.

The full higher canonical source is still unspecified. The exact cotangent change $x\mapsto x+cx^5/A^4$ preserves the completed cubic configuration jet and all coefficients of $H_4+H_6$, while its change at the finite port is $3c/1048576$. Already $c=1$ exceeds the certified aperture halfwidth by four orders of magnitude. Thus the known jets alone cannot place every compatible higher chart inside this aperture. A concrete higher construction and a remainder estimate, or a source defined directly by this physical section, is needed before quantum source continuation.

The [C++ source](../work/bfss-axial-corrected-aperture.cpp), [raw certificate](../work/bfss-axial-corrected-aperture.txt), [extraction source](../work/bfss-axial-corrected-aperture.py) and [metadata](../work/bfss-axial-corrected-aperture.json) preserve the run. The installed CAPD `TimeMap` overrides the requested pre-call maximum step; the computation is correctly recorded as adaptive, with no claimed $0.01$ step ceiling. No old trajectory or coefficient enclosure was rerun.

## Complete core matching

The [matched conormal response](../work/su3-matched-conormal-response.md) treats the full interior/exterior problem, including the boundary poles identified in batch 088. Let $J_\lambda$ be the zero extension of the full physical unit-ball Dirichlet eigenspace, $B_\lambda$ its conormal, $\mathcal M(z)$ the sum of the actual two conormal maps, and $R_H(z)=(H-z)^{-1}$. With $\delta=z-\lambda$,

$$
F_\lambda=\operatorname{tr}^*B_\lambda=(H-\lambda)J_\lambda,
\qquad
U(z)=R_H(z)F_\lambda=J_\lambda+\delta R_H(z)J_\lambda,
$$

$$
N(z)=B_\lambda^*\mathcal M(z)^{-1}B_\lambda
=\delta I+\delta^2J_\lambda^*R_H(z)J_\lambda.
$$

These are identities for the full physical resolvent, with the same reconstruction after the completed fast Schur elimination. At $z=\lambda+i\zeta$, a fixed reflected trace extension and the spectral identities give

$$
2^{-80}(1+\lambda)^{-2}I\le U(z)^*U(z)\le I,
\qquad
\operatorname{Im}N(z)=\zeta U(z)^*U(z),
$$

for $\lambda\ge90$ and $0<\zeta\le2^{-78}$. Also $\|N(z)\|\le\zeta$ and $|\operatorname{Re}N(z)|\le\zeta/2$. At the active height, the lower imaginary response is $2^{-19580}\sqrt M(1+M)^{-7}$ along $\lambda=M$, while the upper response is the height itself.

The real limit exposes the limitation:

$$
U(\lambda+i\zeta)\longrightarrow(1-P_\lambda^{\mathrm{phys}})J_\lambda,
\qquad
\frac{N(\lambda+i\zeta)}{i\zeta}
\longrightarrow I-J_\lambda^*P_\lambda^{\mathrm{phys}}J_\lambda.
$$

This bounds overlap of a Dirichlet eigenfield with the full physical eigenspace; it does not make that eigenspace zero. The exact source $F_\lambda$ is orthogonal to every physical eigenvector at the same energy and has the compact solution $J_\lambda$. Consequently this particular force cannot have a positive real-energy radiation floor.

The separate [exterior conormal estimate](../work/su3-exterior-conormal-height.md) prescribes boundary value $B_\lambda a$, rather than the matched force $F_\lambda a$. An actual exterior Poisson solution and reflected test field give

$$
B_\lambda^*[-\operatorname{Im}\mathcal N_e(\lambda+i\zeta)]B_\lambda
\ge2^{-170}\zeta I.
$$

Its full fast reconstruction remains. Both estimates vanish with the spectral height; neither establishes standing-wave exclusion. They close a concrete part of the boundary matching while showing why its conormal strength alone cannot supply the missing spectral theorem.

## Growing localization collar

The [high-row child graph](../work/su2-high-row-collar-graph.md) upgrades the accepted Agmon estimate to every fixed ambient derivative on the complete ordinary SU(2) point window with $\mu_2>2$ and energy in $[0,8L]$, at fixed $L$. It retains the full finite spectral subspace, arbitrary entanglement and exact $e^{-itH_2}$ invariance. The polynomial prefactors and their order dependence are recorded.

The [physical growing-collar estimate](../work/survivor-growing-child-collar.md) then chooses

$$
K(R)=D R^{2/3},\qquad K(R)/R\longrightarrow0.
$$

The child cutoff source costs a polynomial times $e^{-c_D R}$, with an arbitrarily large rate obtained by increasing the fixed $D$. The moving cutoff includes its time derivative. Unlike a comparison by two separate bounded-child maps, the actual physical commutator has no additional global $R^{-1}$ error.

The exact band is uniform on a small real child cone $|B|<\varepsilon R$. Subtracting the common scalar child potential from both sides of the Sylvester equation preserves its gap even when that potential grows like $R^{8/3}$. The physical second reconstruction has defect $CR^{-2}\mathfrak W_{6,4}$ in a fixed weighted graph, uniformly on that cone.

A finite-order Gaussian Agmon argument also controls the exact normal band, complementary resolvent and needed Sylvester columns. A fixed physical normal collar beginning at $|z|=M$ costs a polynomial times $e^{-a'mM^2}$, with the corresponding onset and chart constants retained. Choosing the two fixed collar parameters allows both localization rates to beat the exponential duration of the actual odd-crossing windows. Their absolute source budgets are then summable for the specified prepared point class and polynomial outer graph bounds.

The remaining bulk source is still $R^{-2}$ and is nonintegrable on those windows. The full compressed evolution $K_1$ has not been proved to preserve the child point class or the persistent tube. This closes the growing-collar localization problem at the stated prepared scope, not the long-time physical evolution or a generic quantum escape theorem.

## Original point difference source

The [old point difference](../work/su4-old-point-difference-source.md) retains the independent old/global field discrepancy and the complete unpenalized equation. The full corrected difference $\Theta$ satisfies

$$
(L-z)\Theta
=C_3r_{\mathrm{old}}-E_NAr_a-E_NIr_s
-(LE_N-E_NH_4)u,
\qquad L=H_3+T_y.
$$

Every massive source metric and original column remains. On the finite original $H_3$ point band, the accepted physical child charge moments $q<5/2$ and the literal neck placement improve the point-difference current to a bounded map into source weight $q$, compact into every $t<q$. Choosing $2<t<q<5/2$ reaches both the weight-one endpoint and the stronger positive product-source range. This concerns the finite original point component; the continuous complement and omitted higher point energies remain.

Homogeneous closed and threshold point branches vanish in the stated negative outer space, but open point branches permit standing Herglotz fields. The [homogeneous selection defect](../work/su4-old-homogeneous-selection-defect.md) makes the residual topology issue explicit. Conditional on an admitted visible original atom $0<\lambda<E$, it constructs genuine nonreal old-source reconstructions whose residual tends to zero in the supplied negative mixed norm while a nonzero homogeneous field survives. The construction includes coincident modified reference atoms and the exact original reconstruction; it does not assert that such an original atom exists.

Convergence of the actual old residual in the stronger positive mixed norm excludes that surviving field. The positive neck-current result and the negative residual counterexample therefore address different parts of the complete equation. Whole selection still requires control of the complement and the actual positive residual source, with all branches retained.

## Velocity-dependent interaction

The [velocity quadrupole calculation](../work/su2-one-loop-velocity-quadrupole.md) extends batch 088's complete bosonic SU(2) Gauss bound to arbitrary nine-direction relative velocity. For child matrix and velocity arrays $X,P$, put $G=X^TX$, $H=\operatorname{tr}(P^TP)+4\operatorname{tr}(\operatorname{adj}G)$ and

$$
L_B=4X[(\operatorname{tr}G)I-G]X^T.
$$

The exact leading coefficient is

$$
\mathcal I(v)=\mathcal I_{\mathrm c}+4H|v|^2
+8v^T(PP^T-L_B)v+2|v|^4.
$$

The static Gauss bound gives $\mathcal I(v)\ge H^2/9$ when $|v|^2\le H/12$. Positivity is not uniform over all velocities: the explicit Gauss datum $P=0$, $X=\operatorname{diag}(1/4,1/4,2)$ in three spatial directions and $v^2=127/64$ along the third direction has $H=129/64$ and $\mathcal I(v)=-5/2$. Rescaling makes its absolute speed arbitrarily small without satisfying the low-relative-energy condition. This is a sign reversal of the background effective-action coefficient, not a repulsive-force theorem.

The known finite-matrix virial mechanism has the exact present form

$$
Q=XX^T,\qquad \ddot Q=2(PP^T-L_B),
\qquad
\mathcal I(v)=\mathcal I_{\mathrm c}+4H|v|^2+2|v|^4+4v^T\ddot Qv.
$$

For constant $v$, fixed separation in the coefficient, conserved child energy $E>0$, and endpoint child sizes at most $K$, the finite-time average error is at most $16K\sqrt E|v|^2/T$. For $T\ge8K/\sqrt E$, the average is at least $4E^2/9+2E|v|^2+2|v|^4$. Under $\dot Q/T\to0$, the limiting lower coefficient improves to $4E^2/9+4E|v|^2+2|v|^4$.

For actual varying separation and velocity, $W=m^{-7}vv^T$ produces the additional terms

$$
\int W:\ddot Q
=[W:\dot Q-\dot W:Q]+\int\ddot W:Q.
$$

They have not been bounded on the physical long-time channel. The primary one-loop source already identifies the finite-matrix velocity virial mechanism; this batch supplies the explicit nine-direction formula, the instantaneous counterexample and the finite-time bounds combined with the new Gauss coercivity. The [symbolic source](../work/su2-one-loop-velocity-quadrupole.py) and [record](../work/su2-one-loop-velocity-quadrupole.json) verify the new exact identities. Full fermionic and quantum operator control remains absent.

## Infinite source graph

The [source graph cancellation](../work/binary-source-graph-cancellation.md) gives the all-order leading row structure

$$
q_n=A^ng+Q_n^*g,\qquad
r_n=18h^2\sum_{k=0}^{n-1}A^k\alpha_1A^{n-1-k}g+R_n^*g,
$$

where the displayed remainders have differential order at most $2n-4$. The sum is the Fréchet derivative of $(A+\varepsilon\alpha_1)^n$. Its two-order gain is not a bound on arbitrary polynomial combinations, because their leading rows may cancel.

The actual graph $T_0q_n=r_n$ is neither symmetric nor skew: $q_0=g$, $q_1=Ag$, $r_0=0$, $r_1=18h^2\alpha_1g$ give $\langle r_1,q_0\rangle>0$ but $\langle q_1,r_0\rangle=0$. Thus a symmetry shortcut to closability fails. This does not prove nonclosability. No adjoint-domain estimate or nonzero vertical limit was obtained, and the literal smooth cutoff transition still prevents an uncontrolled analytic-vector argument.

## Record

This batch adds ten research notes, one new C++ trajectory source, two Python sources, three result records, two execution logs, and the two summary updates. The [compile log](../work/temp/bfss-axial-corrected-aperture-compile.txt) and empty progress stream are preserved with the run. The new interval family run, its metadata and canonical identity checks, and the velocity tensor calculation passed. Author source checks cover every new note and calculation record. The root read the complete new material, checked its own calculation and new source, and checked only the new report and changed status scope. The final time tables are outward-rounded consistently. One formula serialization error was corrected only in its affected line. No earlier solver, trajectory, coefficient or certificate was rerun.

No other unit's research was used or staged. No forum or partner communication occurred. All delegated work for this batch finished. The deductions await independent review.

The next substantive targets are a complete retained spectral estimate beyond the conormal source's vanishing real-energy response; preservation and bulk control of the prepared moving child class; a specified full quantum source inside the physical return neighborhood; the independent continuous old/global difference and positive residual source; and an actual adjoint or vertical-limit estimate for the infinite original source graph. The assertion remains unresolved and the exploration goal remains active.
