# SU(2) zero resolvent

Date: 2026-10-12. Status: actual all-angular SU(2) exterior construction and zero-energy limiting-absorption deduction. The free all-angular estimate and the full-core inversion are proved in the two companion notes linked below. This new deduction has not been independently reviewed. It uses only this unit's physical operator and previously established charge estimates.

## Result

Let $H=H_2$ be the actual physical relative SU(2) BFSS Hamiltonian, let $\rho=\langle X\rangle$, and let $P_{\rm c}=1-P_{\rm pp}$ remove its entire point spectrum. There is $\epsilon_0>0$ such that, for every $s>1$,

$$
\boxed{
\sup_{\substack{|z|<\epsilon_0\\\operatorname{Im}z\ne0}}
\left\|\rho^{-s}(H-z)^{-1}P_{\rm c}\rho^{-s}\right\|<\infty.}
\tag{1}
$$

Moreover the operators in (1) converge in operator norm to one bounded operator as $z\to0$ from either nonreal half-plane, with no restriction on the approach angle. Thus the incoming and outgoing zero-energy limits agree. This is uniform over all angular support. The direct proof uses $1<s<5/4$; inserting additional bounded position weights gives every $s>1$.

The zero eigenspace has finite dimension and is removed in (1). The argument does not assume ground-state existence or uniqueness. The already established finiteness of the positive point spectrum below each ceiling supplies a positive point-energy gap above zero; the companion core argument also obtains such a gap directly from the shifted resolvent bound. No absence of positive eigenvalues at higher energy follows.

The physical endpoint $s=1$ is not claimed here. The free comparison has a critical-weight bound at that endpoint, but its operator-norm continuity at zero requires the strict inequality used in the full-core argument below. For $s<1$, free continuum scaling already obstructs a bound of the form (1).

## Exterior projection without an angular cutoff

The SU(2) nonzero commuting locus has one scalar $1+1$ channel and no internal interacting block. Use the actual covariant scalar fast embedding $J$, including the slice density and smooth compact fast cutoff, from [SU(2) Schur resolvent map](su2-schur-resolvent-map.md). Its slow space is the free nine-dimensional center with the finite relative fermion factor and the physical Weyl equivariance. No ordinary harmonic degree is truncated.

As in the existing SU(2) exterior construction, choose a smooth invariant radius $r_{\rm ext}\asymp\rho$ which agrees with $r=|y|$ on the whole embedding support, and set

$$
\Omega_R=\{r_{\rm ext}>R\},\qquad
P=JJ^*,\qquad Q=1-P.
\tag{2}
$$

The compact fast support makes this a smooth physical projection on the whole exterior. There is no internal base boundary across which an uncut internal fiber would have to be extended. The projection preserves the minimal Dirichlet charge form domain and commutes with radial weights. The established global complementary compression obeys

$$
L_Q\ge c r_{\rm ext},
\qquad
R_Q(z)=(L_Q-z)^{-1}.
\tag{3}
$$

For a fixed energy disk $|z|\le E_*$, enlarge $R$ once so that (3) gives a uniform complementary form inverse on that disk. Its polynomially weighted form bounds and compact cutoff commutators were proved for the actual complex-energy operator in the cited note. Radial distance weights also give the separated-annulus exponential estimates used in [global exterior Feshbach reduction](global-exterior-feshbach.md).

Weights which are identically one on the complete support of the fast projection kernel commute with $P$ as well. The corresponding transverse distance estimate compares the whole exterior inverse with its restriction to a larger product tube. Thus the following local calculation refers to one global physical complementary inverse, rather than independent annular minimizers.

## Uniform improved Schur remainder

Use one physical charge, with blocks $A,U,B,C$ as in the SU(2) Schur note, and let $S^2=K=-\Delta_y/2$. On $r\asymp L$, its established estimates are

$$
\begin{aligned}
\|(A-S)f\|&\le C\bigl(L^{-3}\|\nabla f\|+L^{-5/2}\|f\|\bigr),\\
\|Bf\|&\le C\bigl(L^{-3/2}\|\nabla f\|+L^{-1}\|f\|\bigr),\\
\|Ug\|&\le CL^{-3/2}\|g\|_{\mathcal E},
\qquad \mathcal E=D(L_Q^{1/2}).
\end{aligned}
\tag{4}
$$

These are full slow graph estimates with uniform constants. Large angular derivatives occur inside $\|\nabla f\|$; there is no constant depending on a harmonic degree.

The [local two-sided Schur cancellation](threshold-local-schur-comparison.md) now applies with no internal operator. At energy zero it gives, for an input supported inside a larger annular tube,

$$
\left|\mathfrak f_{0,L}[f]-\tfrac12\|\nabla f\|^2\right|
\le C L^{-5/2}\|f\|_{H^1}^2.
\tag{5}
$$

Its proof uses the complementary charge graph gap $C^*C\ge cL$ and suppression of the overlap with $\ker C^*$ by interior collars. Neither step requires an angular decomposition or an internal high-spin inequality in this scalar SU(2) case.

The first annulus meets the inner Dirichlet boundary and is handled by the same strip argument as in the global exterior note. Split a zero-trace input at width $d=R^{-1/4}$. Poincaré gives $\|f_{\rm near}\|\le Cd\|\partial_rf\|$ and controls the graph norm of the split. Hence

$$
\|Bf_{\rm near}\|\le CR^{-5/4}\|f\|_{H^1}.
\tag{6}
$$

For the away part each complementary-charge collar step has factor $CR^{-1/2}/d=CR^{-1/4}$. A fixed number of steps gives

$$
\|\Pi_{\ker C^*}Bf\|^2
\le CR^{-5/2}\|f\|_{H^1}^2.
\tag{7}
$$

There is no second internal Schur step here. Thus (5) also holds on the first Dirichlet block, uniformly over all angular components.

Compare the annular complementary inverse with the one in (3) using radial and transverse collars. Their difference on an interior source is exponentially small in the collar separation. Polarization on neighboring radial blocks and exponential estimates between separated blocks then give the global form map

$$
\boxed{
V(0):\mathcal X_q\longrightarrow\mathcal Y_{q+5/2},
\qquad
\mathcal X_q=H^1_{q,0}(\{|y|>R\}),
\quad \mathcal Y_q=(\mathcal X_{-q})^*.}
\tag{8}
$$

The norm on $\mathcal X_q$ is equivalent to $\|r^qf\|+\|r^q\nabla f\|$; zero trace is imposed at $r=R$. Every prescribed finite range of $q$ is allowed, after choosing a sufficiently large fixed exterior. The relative fermion and Weyl restrictions are understood. An unrestricted-trace form extension is bounded; subtracting a compact collar extension reduces it to (8), with an exponentially decaying nonlocal collar tail.

## Complex energy and a stronger difference estimate

Let $M$ be the actual off-diagonal Hamiltonian form map, so

$$
F(z)=K-z+V(z),
\qquad
V(z)=A^*A-K+B^*B-M^*R_Q(z)M.
\tag{9}
$$

The existing complex reconstruction estimate gives

$$
\boxed{
\|r^{q+1}R_Q(z)Mf\|_{\mathcal E}
+\|r^{q+3/2}R_Q(z)Mf\|
\le C_{q,E_*}\|f\|_{\mathcal X_q}.}
\tag{10}
$$

The resolvent identity, rather than a real-energy minimization at complex $z$, now gives

$$
V(z)-V(w)=-(z-w)M^*R_Q(z)R_Q(w)M.
\tag{11}
$$

Apply the $L^2$ part of (10) to each side of the pairing. The two gains of $3/2$ add, proving

$$
\boxed{
\|V(z)-V(w)\|_{\mathcal X_q\to\mathcal Y_{q+3}}
\le C_{q,E_*}|z-w|.}
\tag{12}
$$

In particular (8) holds uniformly throughout the complex disk, with $V(z)$ in place of $V(0)$. For $1<s<5/4$,

$$
\boxed{
\|V(z)\|_{\mathcal X_{-s}\to\mathcal Y_s}
\le C_{s,E_*}R^{2s-5/2}.}
\tag{13}
$$

Thus both the complex energy dependence and the tail operator norm are controlled for the actual nonlocal Feshbach family. No compactness of its principal second-order form perturbation is asserted.

## Free estimate and uniform exterior inverse

The companion [SU(2) zero free resolvent](su2-zero-free-resolvent.md) proves the following estimates on the full nine-dimensional exterior ball, without truncating spherical harmonics:

$$
\begin{aligned}
\|G_D(z)\|_{\mathcal Y_s\to\mathcal X_{-s}}
&\le C_{s,E_*}R^{2-2s},
&&s\ge1,\quad |z|\le E_*,\\
G_D(0):\mathcal Y_{q+2}&\longrightarrow\mathcal X_q,
&&-\tfrac92<q<\tfrac52.
\end{aligned}
\tag{14}
$$

For $1<s<5/2$, the first family is operator-norm continuous at $z=0$, from either nonreal half-plane and uniformly in the approach angle. The proof starts with a radial multiplier giving the critical scalar bound

$$
\|r^{-1}G_D(z)r^{-1}\|\le1/\sqrt3.
\tag{15}
$$

After the radial unitary transformation the angular operator is $-\Delta_{S^8}+12\ge12$, which accounts for the uniformity in all harmonic degrees. Weighted Caccioppoli and duality give the graph version. The zero-energy estimate uses weighted Hardy coercivity; source cutoff and the critical bound give norm continuity. Thus no turning-radius estimate depending on a fixed angular label is being reused at zero.

Combining (13) and (14) gives

$$
\|G_D(z)V(z)\|_{\mathcal X_{-s}\to\mathcal X_{-s}}
\le CR^{-1/2}<1,
\qquad 1<s<5/4,
\tag{16}
$$

after enlarging $R$ once. This is uniform for all $z$ in the chosen disk, including zero. Therefore

$$
G_F(z)=(I+G_D(z)V(z))^{-1}G_D(z)
\tag{17}
$$

is the exact retained Dirichlet inverse. It is bounded in the displayed weighted graph spaces and norm-continuous at zero. Its incoming and outgoing zero limits coincide.

The full physical exterior inverse is the exact block reconstruction

$$
\boxed{
\mathscr R_{\rm ext}(z)s
=R_Q(z)Qs
+\mathcal T(z)G_F(z)
\bigl(J^*s-M^*R_Q(z)Qs\bigr),
\qquad
\mathcal T(z)f=Jf-R_Q(z)Mf.}
\tag{18}
$$

For physical sources $s$ with $\rho^ss\in L^2$, (10) and (17) bound (18) in the physical charge graph with weight $\rho^{-s}$, hence in weighted $L^2$. These maps are norm-continuous at zero. On each compact collar, the physical elliptic equation supplies the usual local regularity, including $H^2$ for $L^2$ forcing and the weak conormal map for form forcing. This supplies the full physical boundary Poisson and Dirichlet-to-Neumann maps; the finite relative fermion fiber is not identified with the full boundary space.

## Zero homogeneous kernel and sourced bootstrap

Suppose a physical distributional zero-energy solution lies initially in the outgoing weighted graph with exponent $-s$, $1<s<5/4$. Cut it off to a zero-trace exterior vector and perform exact elimination. Its retained coefficient satisfies

$$
(K+V(0))f=j.
\tag{19}
$$

For a homogeneous full equation, $j$ has compact collar origin and an exponentially decaying nonlocal tail. More generally, if the full equation is $Hu=g$ with $\rho^2g\in L^2$, the same elimination gives $j\in\mathcal Y_2$. This follows from the weighted complementary inverse and coupling bounds; arbitrary higher weights are not needed for this sourced statement.

There is no homogeneous free Dirichlet zero solution in $\mathcal X_{-s}$: every growing spherical-harmonic branch violates that weight, and the remaining decaying branch cannot have zero inner trace unless it vanishes. The all-angular statement also follows from the uniqueness in the weighted Hardy construction in (14). Consequently

$$
f=G_D(0)j-G_D(0)V(0)f.
\tag{20}
$$

If $f\in\mathcal X_q$, then $V(0)f\in\mathcal Y_{q+5/2}$ and (14) improves that term to $\mathcal X_{q+1/2}$. For $j\in\mathcal Y_2$, its first term is already in $\mathcal X_0$. Starting at $q=-s$, three steps therefore prove

$$
f\in\mathcal X_0\subset L^2.
\tag{21}
$$

The complementary homogeneous response is already square-integrable at the initial weight, by the $q+3/2$ gain in (10) and $s<5/4$. The independent complementary response to $g$ and the compact collar source is square-integrable as well. Thus the full $u$ belongs to $L^2$. For $g=0$ the physical maximal-domain characterization gives $u\in\ker H$.

This identifies every weighted homogeneous zero mode with an actual ground state. It uses neither $Q_\alpha u=0$ before square integrability nor a prior ground-state moment. Positivity gives the charge-zero equations only after this identification. For $g\ne0$, it proves the sourced square-integrability statement needed for the finite ground shift below.

## Full core inversion and point projection

The companion [SU(2) zero core inversion](su2-zero-core-inversion.md) completes the physical compact-boundary Fredholm step. Its inputs are now supplied by (18) and (21): a uniform exterior Dirichlet inverse norm-continuous at zero, ordinary compact-collar regularity, and the sourced zero bootstrap for $\rho^2g\in L^2$.

The full boundary operator at zero is elliptic with positive scalar order-one principal symbol. Its kernel reconstructs exactly the ground eigenspace by (21). The ground space is finite-dimensional; the companion also derives this directly from the known zero-mode moments, closed graph and local Rellich compactness. No ground-state dimension is presumed.

Let $\Pi_0$ be its orthogonal projection. The accepted [zero-mode moment](zero-mode-moment.md) gives $\rho^t\phi\in L^2$ for every $t<5/2$ and every ground vector $\phi$. In particular $\rho^2\phi\in L^2$. Implement

$$
\widetilde H=H+\mu\Pi_0,\qquad \mu>0,
\tag{22}
$$

through the companion's finite coefficient equation together with the physical boundary equation. This keeps the nonlocal finite-rank shift explicit; it is not treated as a local exterior potential. If the resulting weighted zero kernel were nonzero, (21) applied to $Hu=-\mu\Pi_0u$ would make it square-integrable. Positivity then gives

$$
0=\langle u,\widetilde Hu\rangle
=q_H[u]+\mu\|\Pi_0u\|^2,
\tag{23}
$$

so $u=0$. The index-zero boundary Fredholm operator is therefore invertible at zero. Its norm continuity supplies an inverse throughout a fixed small complex neighborhood. Reconstruction yields the weighted resolvent bound for $\widetilde H$ there.

Subtract its explicitly shifted ground term. The remaining positive point spectrum has positive distance from a sufficiently small zero neighborhood, either by the known finite point count below a ceiling or by the shifted bound itself. Removing that part costs only an unweighted spectral-theorem estimate. This proves (1) for the entire $P_{\rm c}$ without requiring a bounded weighted conjugation of the infinite positive point projection.

Compactness is used only in the compact-boundary Fredholm reduction and localized first-order cutoff commutators. The full second-order exterior remainder is controlled by the small norm (16), not asserted compact between the weighted form spaces. This distinction is necessary for arbitrary high angular and spatial frequencies.

## Scope

All steps needed for (1) are for the actual SU(2) operator: the scalar-channel projection and complementary inverse, angular-uniform $5/2$ remainder, complex difference estimate, all-angular free inverse, zero bootstrap, and full-core finite-rank shift. None is conditional on a missing SU(3) continuous-channel construction or on ground-state uniqueness.

The result extends the earlier positive-energy-only [SU(2) reduced LAP](su2-continuous-channel.md) to zero with weights $s>1$. It does not extend the lighter range $1/2<s<1$ to zero, establish a physical critical-endpoint norm limit, or prove absence of embedded positive eigenvalues away from zero. Application to an interacting SU(3) proper-cluster channel still requires its actual global channel assembly; a stronger child resolvent estimate does not by itself perform that assembly.
