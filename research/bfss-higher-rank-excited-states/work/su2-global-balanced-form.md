# Global SU(2) balanced form

Date: 2026-10-14. Batch: 038. Status: a global, gauge-equivariant balanced deformation with a holomorphic common closed form on the actual SU(2) physical form domain. This supplies the first complete child operator for a recursive higher-rank construction. It is not an essential-spectrum or resonance theorem, and it does not settle the positive point spectrum. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

The preceding [compact child form](compact-child-balanced-form.md) works on an SU(3) binary tube with a fixed compact child and artificial Dirichlet boundaries. At rank two there is no smaller nonabelian child. A fixed-width tube about the commuting variety and its complement therefore cover every direction at infinity with uniform form estimates. The [SU(2) balanced chart](su2-balanced-chart.md) supplies the required global geometry and the exact inner kinetic identity.

Let $H_2$ be the actual physical SU(2) BFSS Hamiltonian at the original coupling, with nonnegative closed form $q_0$ and physical form domain $\mathcal Q_2$. There is a gauge- and Spin(9)-equivariant real coordinate deformation $\Phi_s$, defined for real $s$ near zero and holomorphic as a complex ambient-valued function of $s$, such that every commuting tuple satisfies $\Phi_s(X)=e^sX$. For sufficiently small complex $s$, the pulled-back differential expression extends to a holomorphic family of closed sectorial forms $q_s$ with exactly the common domain $\mathcal Q_2$. In particular,

\[
\boxed{\qquad
|q_s[u]-q_0[u]|
\le C|s|\bigl(q_0[u]+C\|u\|^2\bigr),
\qquad u\in\mathcal Q_2.
\qquad}
\tag{1}
\]

The constants depend on two fixed tube cutoffs, but neither on the point at infinity nor on an exhaustion of the child. For real $s$, the associated operator is the exact unitary coordinate pullback of $H_2$. For small complex $s$, it is the sectorial realization defined by the same closed form construction. There is no artificial tube boundary in the final realization.

The claim is on the cancelling supersymmetric form domain. It does not assert that the bosonic kinetic and potential forms are individually bounded by $q_0+1$. Indeed they are not, even on a fast-vacuum valley family. This distinction is the reason for the balanced inner prescription.

## Global map and potential

Use the normalization $\operatorname{Tr}(t_at_b)=\delta_{ab}$ and $[t_a,t_b]=i\sqrt2\epsilon_{abc}t_c$. Represent a tuple by a real $9\times3$ matrix $X$. Let $\lambda_1\ge\lambda_2\ge\lambda_3\ge0$ be the eigenvalues of $X^TX$, and put

\[
\rho^2=|X|^2=\lambda_1+\lambda_2+\lambda_3,
\qquad r=\sqrt{\lambda_1},
\qquad \delta^2=\lambda_2+\lambda_3.
\tag{2}
\]

The commuting variety is the rank-at-most-one variety, and $\delta$ is its Frobenius distance. Fix $K>0$ and $R_0\gg K$. Where $r>R_0$ and $\delta<2K$, the principal color line is separated. Let $P$ be its projector and write

\[
C=XP,
\qquad Y=X(1-P),
\qquad X=C+Y.
\tag{3}
\]

Choose a fixed smooth invariant cutoff $\chi$, equal to one for $r\ge2R_0$, $\delta\le K$, and supported in $r>R_0$, $\delta<2K$. Use $\delta^2$ for the cutoff near zero, so no nonsmooth distance function is differentiated there. The product $\chi Y$ extends smoothly by zero off this separated chart. Define

\[
\boxed{\qquad
\Phi_s(X)=e^sX+(e^{-s/2}-e^s)\chi(X)Y(X).
\qquad}
\tag{4}
\]

The companion chart proves uniform bounds for the first three spatial derivatives of $\chi Y$ and $\|\chi Y\|\le2K$. Thus

\[
\|D\Phi_s-I\|_\infty\le C|s|,
\quad \|D^2\Phi_s\|_\infty\le C|s|,
\quad |\Phi_s(X)-e^sX|\le C|s|K.
\tag{5}
\]

For small real $s$, the map is a global diffeomorphism by the Lipschitz perturbation of the identity argument. The inverse Jacobian matrix $(D\Phi_s)^{-1}$ and a near-one branch of $\log\det D\Phi_s$ are uniformly holomorphic in a small complex disk. This is analyticity of the direct map and its matrix coefficients. No parameter analyticity of the inverse spatial map is needed or claimed; the cutoff is smooth in $X$.

The SU(2) quartic potential is exactly

\[
V(X)=\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_2\lambda_3
=r^2\delta^2+\lambda_2\lambda_3.
\tag{6}
\]

In particular,

\[
V(X)\ge\frac13\rho^2\delta^2.
\tag{7}
\]

The weaker constant $1/3$ suffices here, directly from $r^2\ge\rho^2/3$. In the separated chart write $X=(re,z_2,z_3)$ and $Z=(z_2,z_3)$ with $z_\alpha\perp e$. Then $\delta=|Z|$ and $\lambda_2\lambda_3=\det(Z^TZ)$.

There is a particularly simple global transformed-potential estimate. In the support of $\chi$, put

\[
a_s=e^s,
\qquad b_s(X)=e^s+(e^{-s/2}-e^s)\chi(X).
\]

Equation (4) scales $C$ by $a_s$ and $Y$ by $b_s$. Orthogonality gives the exact polynomial continuation

\[
V(\Phi_sX)=a_s^2b_s(X)^2r^2|Z|^2+b_s(X)^4\det(Z^TZ).
\tag{8}
\]

Outside that support it is simply $e^{4s}V(X)$. Both nonnegative summands of (6) consequently give

\[
|V(\Phi_sX)-V(X)|\le C|s|V(X)
\tag{9}
\]

uniformly on the whole real configuration space, also for complex $s$. All potential evaluations at complex arguments mean polynomial bilinear continuation. For the actual finite-dimensional linear fermion multiplier,

\[
\|V_F(X)\|\le C\rho,
\qquad
\|V_F(\Phi_sX)-V_F(X)\|\le C|s|\rho.
\tag{10}
\]

## Differential pullback on the physical core

Let $j_s=\det D\Phi_s$, $A_s=(D\Phi_s)^{-1}(D\Phi_s)^{-T}$, and $g_s=\tfrac12\nabla\log j_s$. For real $s$ the ambient half-density pullback is the unitary

\[
(U_s f)(X)=j_s(X)^{1/2}f(\Phi_s(X)).
\tag{11}
\]

Gauge equivariance makes $U_s$ preserve the physical space. Spin(9) and the finite discrete symmetries preserved by the original tuple action are also preserved. On smooth compact physical vectors the kinetic form is

\[
t_s[u,v]=\frac12\int
(\nabla\bar u-g_s\bar u)^T A_s
(\nabla v-g_sv)\,dX.
\tag{12}
\]

In (12), every coefficient is continued holomorphically in $s$; neither $A_s$ nor the coefficient in the first factor is complex-conjugated. For real $s$, (12) is precisely the unitary pullback of the Euclidean kinetic form. Add $V(\Phi_sX)+V_F(\Phi_sX)$ to define $q_s$ initially on this core. The coefficient bounds in (5) imply

\[
|t_s[u]-t_0[u]|\le C|s|\bigl(t_0[u]+\|u\|^2\bigr).
\tag{13}
\]

This estimate alone is not a global physical form estimate, because $t_0$ can be large on a nearly cancelling fast vacuum. Its use below is restricted to the outer region where the physical form controls it.

## Outer coercivity

Consider a physical compactly supported vector whose support lies either in a fixed compact set or in $\delta\ge K/3$. On the latter set, (7) implies $V\ge K^2\rho^2/27$. Thus, for every $\epsilon>0$,

\[
C\rho\le\epsilon V+C_{\epsilon,K}.
\tag{14}
\]

On the compact part the fermion multiplier is bounded. Taking, for example, $\epsilon=1/2$ yields

\[
t_0[u]+\langle u,Vu\rangle
\le C\bigl(q_0[u]+C\|u\|^2\bigr).
\tag{15}
\]

Equations (9), (10), (13), and (15) prove (1) on that outer support. In particular this covers the entire transition of the deformation cutoff. The transition does not have to preserve fast cancellation, since fixed positive distance from the commuting variety gives a quadratic confining lower bound there.

## Inner cancellation

On the smaller tube $r>2R_0$, $|Z|<K$, the map is exactly

\[
(re,Z)\longmapsto(e^sre,e^{-s/2}Z).
\tag{16}
\]

The slice retains the full finite Clifford module, residual SO(2) gauge condition, principal-line reversal, and normal-bundle connection. Its exact density relative to $d^9(re)\,dZ$ is

\[
j(r,Z)=\frac{\det(r^2I_2-Z^TZ)}{r^2}.
\tag{17}
\]

After flattening this density, define $t_c$ to be the radial plus horizontal center kinetic form, and $t_Z=\tfrac12\|\nabla_Zu\|^2$. The supersymmetric fast form is that of

\[
H_f(r,e)=\frac12p_Z^2+r^2|Z|^2+rM(e)\ge0,
\qquad V_F(C)=rM(e).
\tag{18}
\]

With the normalization of (6), the bosonic oscillator frequency is $\sqrt2r$, and its zero point is cancelled by the lowest eigenvalue of $rM(e)$. The nonnegative statement in (18) holds before projecting to a fast vacuum. Smooth vectors supported in $|Z|<K$ can be extended by zero in each fast fiber, so the same estimate holds on every inner localized core vector.

The exact principal-axis metric from the companion chart has a flat fast derivative block. Its remaining angular/gauge squares and density term differ from $t_c$ by at most $C_Kr^{-2}$ in the horizontal center kinetic form, plus a bounded inverse-square multiplier. This is stronger than a generic slow-fast metric comparison: there is no leading fast derivative error. Consequently,

\[
|q_0[u]-(t_c[u]+q_f[u])|
\le C_KR_0^{-2}t_c[u]+C_K\|u\|^2,
\qquad q_f[u]=\langle u,H_fu\rangle.
\tag{19}
\]

Here $\det(Z^TZ)$ and $V_F(Y)$ are bounded on the fixed tube. For $R_0$ sufficiently large, $q_0+C_K$ and $t_c+q_f+1$ therefore define equivalent norms on the inner core.

The parameter-dependent kinetic identity is anchored at the actual undeformed metric:

\[
t_s=t_0+(e^{-2s}-1)t_c+(e^s-1)t_Z+\mathcal E_s,
\quad
|\mathcal E_s[u]|
\le C_K|s|R_0^{-2}(t_c[u]+\|u\|^2).
\tag{20}
\]

The exact potential and fermion transformations on this tube are

\[
\begin{aligned}
V(\Phi_sX)&=e^s r^2|Z|^2+e^{-2s}\det(Z^TZ),\\
V_F(\Phi_sX)&=e^srM(e)+e^{-s/2}V_F(Y).
\end{aligned}
\tag{21}
\]

Combine (20) and (21) on the compact core **before taking closure**. The three unbounded fast terms have the identical coefficient and become $(e^s-1)q_f$. Thus

\[
q_s-q_0=(e^{-2s}-1)t_c+(e^s-1)q_f+\mathcal E_s
 +(e^{-2s}-1)\det(Z^TZ)+(e^{-s/2}-1)V_F(Y).
\tag{22}
\]

The last two terms are bounded multipliers on this tube. Equivalence (19) now proves (1) on the inner support. Formula (22) extends to the common local physical form closure, even when the separate expectations of $t_Z$, $r^2|Z|^2$, and $rM(e)$ are infinite. It would be invalid to extend these three terms separately and only then subtract infinities.

## Physical IMS gluing

Choose a fixed smooth invariant partition $\eta_b^2+\eta_o^2=1$, with $\eta_b=1$ for $r\ge3R_0$, $\delta\le K/3$, and support in $r>2R_0$, $\delta<2K/3$. Choose it through a smooth angle so the square-root complement is smooth. The balanced piece is supported strictly where $\chi=1$. The support of $\eta_o$ lies in a fixed compact set or in $\delta\ge K/3$, so the outer estimate applies. The partition has bounded derivatives, is constant through all principal-eigenvalue collisions, and preserves the physical gauge condition.

The exact IMS identity for (12) is

\[
\sum_{j=b,o}q_s[\eta_ju]-q_s[u]
=\frac12\int\sum_{j=b,o}(\nabla\eta_j)^TA_s(\nabla\eta_j)|u|^2\,dX.
\tag{23}
\]

All first-order density terms cancel because $\sum_j\eta_j\nabla\eta_j=0$. The right side is bounded by $C\|u\|^2$, and its difference from the $s=0$ right side is at most $C|s|\|u\|^2$. Applying the two local estimates, then the undeformed IMS identity, proves

\[
\begin{aligned}
|q_s[u]-q_0[u]|
&\le C|s|\sum_j(q_0[\eta_ju]+C\|\eta_ju\|^2)+C|s|\|u\|^2\\
&\le C|s|\bigl(q_0[u]+C\|u\|^2\bigr).
\end{aligned}
\tag{24}
\]

Every term in this deduction is an actual physical compact-core form. The final estimate contains no partition-dependent boundary condition.

## Common closure and analytic matrix element

Take $C_0$ large and use $\|u\|_{\mathcal Q_2}^2=q_0[u]+C_0\|u\|^2$. Polarization of (24) gives bounded sesquilinear perturbations on this space. For $|s|$ small enough, their relative bound is less than $1/2$. Hence

\[
\operatorname{Re}q_s[u]+C_1\|u\|^2\ge c\|u\|_{\mathcal Q_2}^2,
\qquad
|\operatorname{Im}q_s[u]|\le C\|u\|_{\mathcal Q_2}^2.
\tag{25}
\]

Completeness of the original physical form domain proves closedness and sectoriality. The core coefficients are holomorphic and the bounds locally uniform, so approximation in the same form norm extends holomorphy to every pair of vectors in $\mathcal Q_2$. This defines the associated global operator $H_2(s)$. For real $s$, $U_s$ maps the smooth compact physical core bijectively to itself. Equation (12) and uniqueness of closure give $H_2(s)=U_sH_2U_s^{-1}$.

There is also a direct dense set of analytic test vectors for matrix elements, without analytically inverting the smooth-cutoff map. Take physical projections of polynomial times $e^{-a|X|^2}$, $a>0$. Their span is dense by the Hermite expansion and compact group projection. Since $\Phi_sX=e^sX+O_s(K)$, its squared bilinear norm has a uniformly positive real quadratic part for sufficiently small $s$. Therefore

\[
\psi_s(X)=j_s(X)^{1/2}\psi(\Phi_sX)
\tag{26}
\]

is a holomorphic $L^2$ vector on that dense set, by Gaussian domination of its parameter derivatives. For $z$ sufficiently negative so that all small-$s$ operators have a resolvent, the scalar identity

\[
\langle\psi_{\bar s},(H_2(s)-z)^{-1}\varphi_s\rangle
=\langle\psi,(H_2-z)^{-1}\varphi\rangle
\tag{27}
\]

holds first for real $s$ by unitarity and then for complex $s$ by the identity theorem. The first slot uses $\bar s$ because the Hilbert inner product is conjugate-linear there. This establishes an actual analytic deformation identity in a common initial resolvent region. It does not yet continue the resolvent through positive real energies: that requires additional Fredholm and essential-spectrum information.

## Higher-rank limitation

The construction is global at rank two because the complement of a fixed-width tube about rank-one matrices is controlled by (7). It therefore supplies a whole SU(2) child form, rather than only a child cutoff. It also avoids leaving an exhausting child frozen, the situation excluded by the [frozen-child distortion obstruction](frozen-child-distortion.md).

This does not immediately give a global SU(3) form. In a binary region with an unbounded child $B$, the compact-child kinetic error can depend on $|B|^2/r^2$. On an external fast vacuum, charging such an error to a separate fast kinetic form can cost $|B|^2/r$, which is unbounded on a nested escape region. A recursive construction must adapt the external normal bundle to the child's escaping root geometry, or prove a cancellation estimate that retains the complete child and outer oscillator together. Neither the present rank-two form nor the fixed-$K$ SU(3) estimate supplies that bound.

Even at rank two, identifying the deformed essential spectrum requires control of the fast complement, vacuum connection and Schur remainder. A small relative physical form perturbation alone does not prove rotation of the continuum. No essential-spectrum formula, meromorphic continuation across the positive axis, real-eigenvalue exclusion or all-rank spectral conclusion is asserted in this note.
