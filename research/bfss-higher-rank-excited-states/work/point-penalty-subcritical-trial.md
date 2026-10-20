# Point penalty subcritical trial

Date: 2026-10-20. Batch: 064. Status: an explicit fixed-energy parent-overlap inequality, a necessary-and-sufficient trial criterion allowing growing moments, and finite matrix certificates conditional on independently bounded physical background constants. The trial matrices have an exact gauge-singlet Gaussian/Fock realization. No BFSS trial satisfying a finite existence certificate, and no numerical background bound, is claimed.

The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the [critical physical reduced resolvent](su3-positive-threshold-endpoint.md), the [residual-moment penalty bound](point-penalty-continuum-scale.md), the [physical penalty form core](point-spectrum-confinement-penalty.md), and the [exact superspin restriction](point-penalty-exact-superspin.md). The [specified BFSS Hamiltonian](../input/69-bfss-higher-rank-excited-states.md) fixes the polynomial and Clifford normalization. No unchanged certificate or independent review is rerun.

## Fixed energy and explicit constant

Fix a physical energy $e>0$ at rank three, and write

$$
H=H_3,\qquad \rho=\langle X\rangle,\qquad
P=\mathbf1_{\{e\}}(H),\qquad Q=1-P.
\tag{1}
$$

The actual point space is finite dimensional and has finite second position moment. It may be zero. The accepted positive-window theorem, including its finite true pole subtraction, gives a finite constant at this fixed energy:

$$
\sup_{0<\mu\le\mu_0}
\|\rho^{-1}Q(H-e-i\mu)^{-1}Q\rho^{-1}\|
\le K_e,
\qquad \mu_0>0.
\tag{2}
$$

At a nonthreshold energy the same conclusion follows from the accepted nonthreshold theorem. Removing only $P$ rather than a slightly larger finite point band changes the constant by the finite contributions of the other separated poles.

For a quantitative certificate, $K_e$ and $\mu_0$ must have independent certified bounds. Define

$$
C_e=\max\{2K_e,\mu_0^{-1}\}.
\tag{3}
$$

The existence of a qualitative constant in (2) is enough for the asymptotic trial criterion below. It does not supply the numerical value needed in a finite certificate.

## Parent overlap from one trial

For every $w\in QD(H)$,

$$
\boxed{
\|\rho^{-1}w\|^2
\le C_e\|(H-e)w\|\,\|w\|.
}
\tag{4}
$$

Here is the constant calculation. Put $q=\|w\|$ and $\eta_w=\|(H-e)w\|$. The imaginary resolvent identity gives

$$
\|\rho^{-1}Q(H-e-i\mu)^{-1}Q\|^2
\le K_e/\mu.
\tag{5}
$$

Self-adjointness removes the mixed term in the squared norm, so

$$
\|\rho^{-1}w\|^2
\le\frac{K_e}{\mu}
\|((H-e)-i\mu)w\|^2
=\frac{K_e}{\mu}(\eta_w^2+\mu^2q^2).
\tag{6}
$$

If $0<\eta_w/q\le\mu_0$, choose $\mu=\eta_w/q$ to obtain $2K_e\eta_wq$. If $\eta_w/q>\mu_0$, use $\|\rho^{-1}w\|^2\le q^2\le\mu_0^{-1}\eta_wq$. If $\eta_w=0$, then $w=0$ because the full point projection at $e$ was removed. This proves (4).

Now take an arbitrary normalized physical trial

$$
u\in D(H)\cap D(\rho),\qquad
\eta(u)=\|(H-e)u\|,\qquad
m(u)=\|\rho u\|^2.
\tag{7}
$$

It need not be orthogonal to the unknown parent space. Let $q=\|Qu\|$. Since $Q$ reduces $H$,

$$
\begin{aligned}
q^2
&=|\langle u,Qu\rangle|
\le \|\rho u\|\,\|\rho^{-1}Qu\|\\
&\le \sqrt{m(u)}\,
\bigl(C_e\eta(u)q\bigr)^{1/2}.
\end{aligned}
\tag{8}
$$

Consequently

$$
\boxed{
\|(1-P)u\|
\le \bigl(C_e\eta(u)m(u)\bigr)^{1/3},
\qquad
\|Pu\|^2
\ge1-\bigl(C_e\eta(u)m(u)\bigr)^{2/3}.
}
\tag{9}
$$

No moment bound on $Pu$ or $Qu$, and no commutation between $P$ and $\rho$, is used in (8). Only the moment of the actual trial vector is needed.

In particular a finite verified trial with

$$
\boxed{C_e\eta(u)m(u)<1}
\tag{10}
$$

proves that $e$ is an actual parent eigenvalue. This is an existence certificate using an upper trial estimate, provided the continuum background constant (2) has been independently certified. An ordinary small residual alone is insufficient.

## Necessary-and-sufficient subcritical sequence

The following criterion contains no unknown projection or numerical constant in its trial data:

$$
\boxed{
e\in\sigma_{\rm p}(H)
\quad\Longleftrightarrow\quad
\inf_{\substack{\|u\|=1\\u\in D(H)\cap D(\rho)}}
\|(H-e)u\|\,\|\rho u\|^2=0.
}
\tag{11}
$$

If $P\ne0$, a normalized parent vector has zero residual and finite moment. Conversely, any sequence with

$$
\eta(u_n)m(u_n)\longrightarrow0
\tag{12}
$$

has $\|Qu_n\|\to0$ by (9). Since $P$ has finite rank, a subsequence converges strongly to a normalized vector in $\operatorname{Ran}P$.

The moments in (12) may grow. Thus the new criterion does not require a separately imposed uniform moment bound. It proves physical $L^2$ tightness from the residual-moment product itself. Since $\rho\ge1$, it also implies $\eta(u_n)\to0$ at the specified fixed energy.

There is a multiplicity version. For a finite-dimensional physical trial space $\mathcal V$, define

$$
\Phi_e(\mathcal V)
=\sup_{\substack{u\in\mathcal V\\\|u\|=1}}
\|(H-e)u\|\,\|\rho u\|^2.
\tag{13}
$$

If $C_e\Phi_e(\mathcal V)<1$, the map $P:\mathcal V\to\operatorname{Ran}P$ is injective, and its least singular value is at least

$$
\sqrt{1-(C_e\Phi_e(\mathcal V))^{2/3}}.
\tag{14}
$$

Therefore

$$
\boxed{
\operatorname{rank}P\ge r
\quad\Longleftrightarrow\quad
\text{there are $r$-dimensional physical spaces $\mathcal V_n$
with }\Phi_e(\mathcal V_n)\to0.
}
\tag{15}
$$

Necessity follows by approximating any $r$ parent vectors in the common $H$ and $\rho$ graph. Sufficiency follows from injectivity for large $n$. For a fixed exact superspin form restriction, the same reasoning applies inside that reducing subspace of $H$; the actual sector projection is retained as in the preceding note.

## Critical exponent

At an actual positive child opening $e=\tau$, the accepted physical reduced packets satisfy

$$
\|f_R\|=1,\qquad P_\tau f_R=0,\qquad
\|(H-\tau)f_R\|\le CR^{-2},\qquad
cR\le\|\rho f_R\|\le CR.
\tag{16}
$$

Equation (4) supplies the matching lower order for their residual. These genuine continuum packets obey

$$
\|(H-\tau)f_R\|\,\|\rho f_R\|^s\longrightarrow0
\quad\text{for every }s<2,
\tag{17}
$$

despite having zero parent component. The square of the moment norm in (11) is therefore the critical threshold power for distinguishing these packets.

The exponent $1/3$ in (9) is also optimal at an opening whenever a parent vector $\psi$ exists. Take

$$
u_{q,R}=\sqrt{1-q^2}\,\psi+qf_R,
\qquad q\downarrow0,\quad qR\longrightarrow\infty.
\tag{18}
$$

The terms are orthogonal, $\|Qu_{q,R}\|=q$, the residual is comparable to $qR^{-2}$, and the second moment is comparable to $q^2R^2$. The fixed parent moment controls the cross term. Thus $\eta(u_{q,R})m(u_{q,R})\asymp q^3$. No uniform replacement of $1/3$ by a larger exponent can hold for this class.

## Finite trial matrix

Let $v_1,\ldots,v_r$ be linearly independent physical vectors in the common graph. Define the finite Hermitian matrices

$$
\begin{aligned}
G_{ij}&=\langle v_i,v_j\rangle,\\
X_{ij}(e)&=\langle(H-e)v_i,(H-e)v_j\rangle,\\
Y_{ij}&=\langle\rho v_i,\rho v_j\rangle.
\end{aligned}
\tag{19}
$$

Then $G>0$, $X\ge0$, and $Y\ge G$. Let $\widehat X=G^{-1/2}XG^{-1/2}$ and $\widehat Y=G^{-1/2}YG^{-1/2}$. The exact trial quantity is

$$
\Phi_e(\mathcal V)
=\max_{\|a\|=1}
\sqrt{a^*\widehat Xa}\,(a^*\widehat Ya).
\tag{20}
$$

A simple sufficient bound uses
$\sqrt{\|\widehat X\|}\,\|\widehat Y\|$. There is also an exact one-parameter reduction:

$$
\boxed{
\Phi_e(\mathcal V)
=\frac{2}{3\sqrt3}
\inf_{\delta>0}
\frac{\lambda_{\max}(\widehat X+\delta\widehat Y)^{3/2}}
{\delta}.
}
\tag{21}
$$

For completeness, the joint numerical range of two Hermitian matrices is convex. One can see this by compressing to the span of two trial vectors: the expectations of two Hermitian $2\times2$ matrices are the projection of a Bloch sphere to a filled ellipse. On that convex set maximize $x^{1/3}y^{2/3}$. At a maximizer with $x>0$, its supporting line has slope $\delta=2x/y$, and the maximum of $x+\delta y$ is $3x$. This gives equality in (21). The upper inequality is the scalar maximization

$$
\max_{\eta^2+\delta m\le L}\eta m
=\frac{2L^{3/2}}{3\sqrt3\,\delta}.
\tag{22}
$$

If $X=0$, both sides of (21) vanish by taking $\delta\downarrow0$. Thus no high-dimensional nonlinear search over trial coefficients is necessary for the optimal test on a fixed complex trial space.

In particular, the following strict finite inequalities are a certificate:

$$
\boxed{
G>0,\qquad
bG-X(e)-\delta Y>0,\qquad
4C_e^2b^3<27\delta^2.
}
\tag{23}
$$

They imply $C_e\Phi_e(\mathcal V)<1$, and hence $\operatorname{rank}P\ge r$. For rational or algebraic input, positive definiteness can be checked by exact Hermitian elimination; the scalar comparison in (23) has no fractional powers. Interval enclosures may be used if their strict margins survive.

The scalar threshold behind (23) is

$$
b_e(\delta)=3\left(\frac{\delta}{2C_e}\right)^{2/3}.
\tag{24}
$$

It is exactly the reduced penalty floor obtained by minimizing $\eta^2+\delta m$ subject to $\eta m\ge C_e^{-1}$. The overlap inequality adds information about the angle of the trial space to the true point space, beyond the codimension min-max statement alone.

## Exact BFSS Gaussian realization

The finite data (19) can be computed from the specified physical Hamiltonian without constructing its entire Clifford matrix or squaring a truncated Hamiltonian.

At rank three there are $72$ real bosonic coordinates and $64$ complex fermionic creation operators. Pair the real Majorana generators by

$$
a_r^a=\frac{\psi_{2r-1}^a+i\psi_{2r}^a}{\sqrt2},
\qquad
\{a_r^a,a_s^{b*}\}=\delta_{rs}\delta_{ab},
\qquad
1\le r\le8,\quad1\le a\le8.
\tag{25}
$$

The color action is number preserving in this choice because it acts on the adjoint color index identically in each paired spinor component. The Fock vacuum is gauge invariant; the possible vacuum generator constant is the trace of an adjoint generator and vanishes.

For fixed positive rational $\omega$, use finite vectors of the form

$$
v(x)=P(x,a^*)\,|0\rangle\,
\exp(-\omega|x|^2/2),
\tag{26}
$$

where $P$ is a finite bosonic polynomial with finitely many fermion monomials. Impose gauge invariance by solving the exact Gauss-generator kernel on the chosen finite polynomial/Fock space. The Gauss action preserves bosonic degree and fermion number. With an algebraic trace-orthonormal color basis and algebraic gamma matrices, this is finite algebraic linear algebra.

The kinetic action is explicit:

$$
-\frac12\Delta\bigl(Pe^{-\omega|x|^2/2}\bigr)
=e^{-\omega|x|^2/2}
\left[
-\frac12\Delta P+\omega x\cdot\nabla P
+\left(36\omega-\frac{\omega^2|x|^2}{2}\right)P
\right].
\tag{27}
$$

The bosonic potential multiplies by a quartic polynomial. The Yukawa term is linear in $x$ and quadratic in the fermions, so it changes occupation number by at most two. Therefore a trial with bosonic degree at most $N$ and fermion number at most $q$ has its exact $Hv$ represented within bosonic degree $N+4$ and occupation at most $q+2$.

All entries of (19) are then finite Gaussian moments and finite CAR contractions. With normalized Gaussian measure the bosonic moments are products of

$$
\int x^{2n}\,d\gamma_\omega(x)
=\frac{(2n-1)!!}{(2\omega)^n},
\qquad
\int x^{2n+1}\,d\gamma_\omega(x)=0.
\tag{28}
$$

No full $2^{64}\times2^{64}$ fermion matrix is needed for a specified sparse trial family: its image under the finite polynomial Hamiltonian is evaluated directly.

The residual matrix must include the entire exact image. In particular,

$$
X_{ij}(e)
=\langle Hv_i,Hv_j\rangle
-e\langle Hv_i,v_j\rangle
-e\langle v_i,Hv_j\rangle
+e^2G_{ij}.
\tag{29}
$$

Replacing this by the square of the Hamiltonian compressed to the trial space drops the positive norm of the part of $Hv_i$ outside that space. Such a replacement could create a false small residual. The degree and occupation enlargement above retains that part exactly.

The union of these physical Gaussian polynomial spaces is dense in the common $H$ and $\rho$ graph. To see this, first use the accepted compact physical form core. A compact smooth physical vector is Schwartz; its isotropic Hermite expansion converges in every Schwartz seminorm. Color averaging commutes with the isotropic oscillator and preserves each finite degree cutoff, so the finite gauge-singlet Hermite projections converge in the same seminorms. The fermion space is finite dimensional, and its finite occupation cutoffs exhaust it.

Consequently the criterion (11), and its multiplicity version (15), remain necessary and sufficient when the trial spaces are restricted to (26). The data are explicit finite integrals for the actual BFSS operator. The unresolved step is to find a family with a proved subcritical product, or to provide a numerical background constant and a strict finite witness (23). No such witness is supplied by merely taking a large basis.

## Quantified finite-penalty count

Suppose, in addition to a certified $C_e$, that a certified parent moment budget is available:

$$
Hu=eu\quad\Longrightarrow\quad
\|\rho u\|^2\le B_e\|u\|^2.
\tag{30}
$$

This is an upper bound on every actual parent vector, not a moment estimate fitted to trial vectors. It remains meaningful if there is no parent.

Let $d=\operatorname{rank}P$. Parent trial vectors and the reduced floor give

$$
\lambda_d(\delta,e)\le\delta B_e,\qquad
\lambda_{d+1}(\delta,e)\ge b_e(\delta).
\tag{31}
$$

The first inequality is omitted when $d=0$. These min-max bounds do not need an estimate of the off-diagonal parent moment block.

If

$$
\boxed{
0<\delta<\frac{27}{4C_e^2B_e^3},
\qquad
\delta B_e<t<b_e(\delta),
}
\tag{32}
$$

then the exact finite-penalty count is

$$
\boxed{
\operatorname{rank}\mathbf1_{[0,t)}(A_{\delta,e})=d.
}
\tag{33}
$$

This supplies an explicit onset from the two physical background budgets. A numerical proof of the count on the left still needs both sides of the spectral enclosure. An $r$-dimensional trial matrix below $t$ supplies a lower count. A verified global lower bound for the form on a codimension-$r$ subspace supplies the upper count. Rayleigh--Ritz upper values alone do not provide the latter.

For an exact superspin restriction, apply the same argument to its form compression and the same actual physical residual/moment. Its parent rank is a multiple of $256\dim V_\sigma$. Thus a successful nonzero exact-sector witness forces a complete parent superspin multiplet. The Gaussian trial construction above is a full physical gauge-singlet construction; assigning an exact superspin to those vectors still requires the true projector from the preceding note.

## Energy interval

A numerical search need not specify an exact eigenvalue in advance. Let $I=[e-w,e+w]\Subset(0,\infty)$, let $P_I$ be the sum of all actual point projections in $I$, and suppose the critical background estimate at center $e$ is certified with $Q_I=1-P_I$. Define $C_I$ from that bound by (3). The same proof gives

$$
\boxed{
\|(1-P_I)u\|^3
\le C_I\|(H-e)u\|\,\|\rho u\|^2.
}
\tag{34}
$$

Thus a strict finite trial certificate with $C_I$ proves actual point spectrum somewhere in $I$, without asserting that its energy equals the chosen numerical center.

For an exact count, additionally require a whole point-band moment bound

$$
\|\rho P_I\|^2\le B_I.
\tag{35}
$$

An estimate only for individual eigenvectors does not automatically give (35) with the same constant. If a point-rank upper bound $D_I$ and an individual squared-moment bound $B_I^{\rm eig}$ are available, the conservative estimate $B_I=D_I B_I^{\rm eig}$ is sufficient.

The parent trial upper bound is now $w^2+\delta B_I$. Therefore

$$
\boxed{
w^2+\delta B_I<t<
3\left(\frac{\delta}{2C_I}\right)^{2/3}
\quad\Longrightarrow\quad
\operatorname{rank}\mathbf1_{[0,t)}(A_{\delta,e})
=\operatorname{rank}P_I.
}
\tag{36}
$$

The admissible interval for $t$ is nonempty for some $\delta>0$ exactly when

$$
\boxed{
w<\frac1{C_I B_I}.
}
\tag{37}
$$

Indeed the maximum of
$3(\delta/(2C_I))^{2/3}-\delta B_I$
is $(C_I B_I)^{-2}$, attained at
$\delta=2/(C_I^2B_I^3)$.
This gives a finite energy-width and penalty budget once the independent background and whole-band moment bounds are certified.

## Background constant limitation

The condition (2) cannot be replaced by a bound measured only on the complement of a computed trial space. That space need not reduce $H$, and a narrow resonance can imitate a point vector at every fixed finite accuracy.

A concrete model is the Friedrichs operator on $\mathbb C\oplus L^2(e-a,e+a)$:

$$
H_\epsilon=
\begin{pmatrix}
e&\epsilon\langle g,\cdot\rangle\\
\epsilon g&M_x
\end{pmatrix},
\qquad g\in C_c^\infty(e-a,e+a),\quad g(e)\ne0.
\tag{38}
$$

At $\epsilon=0$ the discrete basis vector is a parent at $e$. For $\epsilon\ne0$ there is no eigenvector at $e$: a nonzero discrete component would require a continuum component proportional to $g(x)/(x-e)$, which is not square integrable, while a zero discrete component cannot give an $L^2$ eigenvector of $M_x$.

Choose $\rho^2=1\oplus(1-\partial_x^2)_{\rm D}$. The discrete basis vector has moment one and residual $\epsilon\|g\|$, and every fixed positive-penalty operator has compact resolvent. Its penalty differs from the $\epsilon=0$ penalty by a bounded $O(\epsilon)$ term. Nevertheless the true reduced constant at $e$ cannot remain bounded as $\epsilon\to0$, by (9).

This model is not BFSS. It isolates the logical requirement in a finite certificate: small trial matrices cannot certify their own missing uniform reduced-resolvent constant.

The separate [finite return certificate](threshold-return-finite-certificate.md) provides a sufficient endpoint absence test without assuming the unknown parent projection. It uses a certified one-sided compact tail and a finite Schur singular-value margin for the actual bordered return. When that margin is positive, it bounds the full inverse and excludes a parent. A small singular value does not by itself certify an exact kernel or a constant after subtraction of that unknown kernel.

The two useful outputs are therefore distinct. Equations (11) and (15) give complete fixed-energy criteria with explicit finite BFSS trial data and no numerical background constant. Equations (23) and (32)--(33) give finite certificates once the independent physical constants are certified. Neither output presently determines the unknown parent multiplicity.
