# Fast-complement coercivity on a scalar exterior chart

## Result and scope

This note constructs a genuine Hamiltonian inverse on the fast complement of a separated scalar chart. The estimates include every fast oscillator level. They do not use boundedness of $GR_f$ and do not impose a boundary in the fast variable.

There are two sufficient regimes. With $\rho$ the minimum separation of the scalar $e$-projections, $\kappa$ a bound on the ratio of the largest pair distance to the relevant gap, and $\tau$ the largest ratio of transverse pair distance to projected pair distance:

* A narrow open cone around collinear scalar centers admits a gap under $\tau^2(1+4N(N-1)\kappa)\le1/8$ and $\rho^3\ge32768(1+\tau^2)N H_{N-1}^2$, where $H_{N-1}$ is a harmonic number.
* Arbitrary scalar shapes with bounded $\kappa$ admit a coarser gap under $\rho_0^3\ge2^{28}\kappa^3(N^2-1)^2[N(N-1)+\kappa]$.

In both cases the Hamiltonian restricted to the fast complement is at least $\rho_0/2$, where $\rho\ge\rho_0$ on the slow chart. Its resolvent consequently has norm at most $(\rho_0/2-\varepsilon)^{-1}$ at $\varepsilon<\rho_0/2$.

The self-adjoint operator and exact Schur map below are proved on a bounded slow exterior region, with Dirichlet boundary only in the slow coordinates and the full fast fiber retained. This is an exact chart Hamiltonian, not the entire physical BFSS operator. Localization of a physical eigenvector produces an explicit source in its reduced equation. Those sources, norm exhaustion over charts, and the resulting reduced virial estimate remain to be controlled before point-spectrum exclusion follows.

The input is the accepted manuscript's [massless square and domain formula](../input/openai/threshold-bound-state/sections/02-algebra.tex) and [exact scalar slice and neutral oscillator](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), at the authority fixed by [input/README.md](../input/README.md). The previously proved [fermion bound](interior-escape.md) and [vacuum-column estimates](channel-remainder.md) are used without re-audit. All additional estimates used here are derived below.

## Operator and domain

Put $d=N^2-1$ and $m=N(N-1)$. Fix a labeled chamber in which the eigenvalues of $c_e$ are strictly ordered. The slow variables are trace-zero diagonal centers $c_a\in\mathbb R^9$; the fast variable is $z\in e^\perp\otimes\mathfrak n$, of real dimension $8m$. Write

$$
\lambda_{ab}=c_a-c_b=(\delta_{ab},v_{ab}),
\quad r_{ab}=|\lambda_{ab}|,
\quad \rho(c)=\min_{a<b}|\delta_{ab}|,
\quad \tau(c)=\max_{a<b}\frac{|v_{ab}|}{|\delta_{ab}|}.
\tag{1}
$$

Let $\Omega$ be a bounded smooth slow region whose closure stays in this chamber and has $\rho(c)\ge\rho_0>0$. Its location can be arbitrarily far from the origin. The source's spectral-window coordinates allow arbitrary $z$, so the Hilbert space is

$$
\mathcal H_\Omega=
L^2(\Omega;\mathcal H_{f,\mathrm{neutral}}\widehat\otimes\mathcal F_s).
\tag{2}
$$

The residual torus neutrality is retained. Let $q_\Omega$ be the closed Friedrichs form obtained from the exact physical Hamiltonian on smooth equivariant sections with compact slow support in $\Omega$ and Schwartz fast dependence. Denote its self-adjoint operator by $H_\Omega$. Dirichlet conditions apply to the slow boundary; no artificial fast boundary is introduced.

At each $c$, let $P(c)$ be the accepted normalized neutral fast-vacuum projector, tensored with the identity on the slow Clifford module, and let $Q=1-P$. The scalar fast Hamiltonian is

$$
H_f(c)=E(c)^2=H_B(c)+H_F(c),
\tag{3}
$$

where $H_B$ and $H_F$ are the nonnegative bosonic and fermionic excitation operators. Each root plane contributes sixteen real bosonic oscillators and sixteen complex fermionic oscillators, all of frequency $r_{ab}$. In particular,

$$
H_f(c)\ge\rho(c)Q(c).
\tag{4}
$$

This convention subtracts the bosonic zero-point energy. If $K_f$ is the transverse kinetic form and $V_2$ its quadratic potential, then

$$
K_f+V_2=H_B+E_0,
\qquad
F(c)=H_F-E_0,
\qquad
E_0(c)=8\sum_{a<b}r_{ab}.
\tag{5}
$$

The projector $P$ preserves $D(q_\Omega)$ and is bounded in its form norm. Indeed the exact potential obeys $V(c+z)\ge\rho_0^2|z|^2/2$, $F(c)$ is bounded on $\Omega$, and $\|F(z)\|\le24\sqrt{Nd}|z|$. Therefore $q_\Omega+C_\Omega\|\cdot\|^2$ is equivalent to the positive kinetic-plus-potential form. The vacuum and its slow derivatives have uniformly bounded polynomial moments on $\overline\Omega$. Applying $P$ controls slow derivatives by the slow gradient and the norm of the original section; fast derivatives, quartic moments, and gauge derivatives of the projected section are then bounded by those same quantities. It also preserves the slow zero trace at the boundary. These facts prove the asserted form-domain stability.

Consequently the restriction of $q_\Omega$ to $Q D(q_\Omega)$ defines a self-adjoint operator $C_\Omega$ on $Q\mathcal H_\Omega$. In what follows, $QH_\Omega Q$ means this form restriction. The boundedness of $\Omega$ is used for the domain statement; an unbounded slow exterior domain would require an additional global form-stability argument.

## Exact kinetic form

Let $j(c)=\prod_{a<b}\delta_{ab}^2=\mathcal D(c_e)^2$ be the slice density, with $\mathcal D$ the Vandermonde, and let $w_A=-K_e(c)^{-1}n_A$. On flat-measure sections define

$$
\begin{aligned}
(L_cp_z)_A&=\sum_{r\perp e}\langle[w_A,c_r],p_{z_r}\rangle,\\
(L_zy)_A&=\sum_{r\perp e}\langle[w_A,z_r],y_r\rangle,\\
J_A&=-\frac i2\theta^t\operatorname{ad}(w_A)\theta.
\end{aligned}
\tag{6}
$$

Here $y$ comprises the slow and fast components of the transverse momentum. The ambient gradient components tangent to the linear slice give the slow and fast Euclidean squares. Gauge equivariance expresses the missing off-diagonal $e$-momentum as the third square below. Thus the exact kinetic form is

$$
\boxed{\quad
K[\psi]=\frac12\left(
\|p_c\psi\|^2+\|p_z\psi\|^2+
\|L_cp_z\psi+L_z(p_c,p_z)\psi-J\psi\|^2
\right).
\quad}
\tag{7}
$$

The density contributes no residual scalar potential in the all-scalar chart. Conjugating the coordinate derivative by $j^{1/2}$ gives the scalar term

$$
\frac18|\nabla\log j|^2+\frac14\Delta\log j
=\frac{\Delta_{c_e}\mathcal D}{2\mathcal D}=0.
\tag{8}
$$

The Vandermonde is harmonic: its Laplacian would be an alternating polynomial of degree two less than the minimal degree of a nonzero alternating polynomial. The missing-momentum expression contains only derivatives transverse to $e$, so differentiating $j$ adds nothing to its square. Equation (7) follows first on the chart core and then by form closure.

In particular, with $K_s=\|p_c\cdot\|^2/2$ and $K_z=\|p_z\cdot\|^2/2$,

$$
K\ge K_s+K_z.
\tag{9}
$$

No estimate of individual unbounded terms in the charge remainder is needed for (7) or (9). Arbitrary slow momentum is retained in a positive square.

For a pair $\lambda=(\delta,v)$, the fast kinetic and potential matrices are

$$
G=I_8+\frac{vv^t}{\delta^2},
\qquad
\mathcal O=r^2I_8-vv^t,
\qquad
G\mathcal O=r^2I_8,
\tag{10}
$$

with real-color duplication understood. Hence $K_f=K_z+\|L_cp_z\cdot\|^2/2$, and (5) has exactly the source's fast frequencies. Away from collinearity, replacing $K_f$ by the Euclidean kinetic term would discard a real part of the oscillator.

Two additional bounds will be used for general shapes. If $|z|\le T\rho_0$, then

$$
\|L_zy\|\le2T\|y\|,
\qquad
\sum_A\|J_A\psi\|^2\le64Nd\rho_0^{-2}\|\psi\|^2.
\tag{11}
$$

The first bound collects the $A$ coefficients using $K_e^{-1}$ before applying the matrix commutator inequality; it incurs no color-dimension factor. For the second, write the gauge spin as $J(w)=\operatorname{Tr}(w\sum_{\alpha=1}^{16}A_\alpha)$, up to an irrelevant sign, with the matrices in [virial-radius.md](virial-radius.md) satisfying $\operatorname{Tr}A_\alpha^2=Nd/4$. Matrix Cauchy–Schwarz gives $\operatorname{Tr}(\sum_\alpha A_\alpha)^2\le64Nd$. Composing with $K_e^{-1}$ proves (11).

For $0<\eta<1$ and $T<1/2$, completing the positive square in (7) therefore gives

$$
K\ge(1-\eta)(1-2T)^2(K_s+K_f)
-\frac{32Nd}{\eta\rho_0^2}.
\tag{12}
$$

This is a full form estimate, with no oscillator-level cutoff.

## Weighted fermion estimate

A weighted CAR estimate improves the rank dependence of the linear fermionic term substantially. Define

$$
h_a=\sum_{b\ne a}\frac1{r_{ab}},
\qquad q_{ab}=h_a+h_b,
\qquad
\delta_* =\max_{a<b}\frac{q_{ab}}{r_{ab}^2},
\qquad
S_w=\sum_a h_a^2
=\sum_{a<b}\frac{q_{ab}}{r_{ab}}.
\tag{13}
$$

For every $\epsilon>0$, on arbitrary fast and slow fermion states,

$$
\boxed{\quad
\pm F(z)\le\epsilon H_F+
\frac{16}{\epsilon}
\sum_{i\perp e}\sum_{a<b}q_{ab}
\left[(z_i^{S_{ab}})^2+(z_i^{T_{ab}})^2\right].
\quad}
\tag{14}
$$

To derive this, normal order the quadratic fermion multiplier in the fast ground polarization. There is no slow–slow term because Cartan colors commute. There is no scalar contraction because $\operatorname{ad}(z)$ for off-diagonal $z$ has no diagonal block on an individual root plane. If $c_j$ are the complex fast annihilators, the multiplier can therefore be written

$$
F(z)=\sum_j(c_j^\dagger L_j+L_j^\dagger c_j),
$$

where each $L_j$ is Clifford-linear in fast and slow generators. Weighted Cauchy–Schwarz gives

$$
|\langle F(z)\rangle|
\le\epsilon\langle H_F\rangle
+\epsilon^{-1}\sum_j\omega_j^{-1}\|L_j\psi\|^2.
$$

The CAR bound $L_j^\dagger L_j\le\{L_j,L_j^\dagger\}$ turns the second term into a scalar coefficient square. For $F=(i/2)\theta^tM(z)\theta$, Majorana-to-Nambu conversion bounds the resulting scalar by

$$
\operatorname{Tr}_f(\Omega_f^{-1}M(z)M(z)^t)
=16\sum_{i,a<b}q_{ab}
\left[(z_i^{S_{ab}})^2+(z_i^{T_{ab}})^2\right].
\tag{15}
$$

The real root basis is trace-orthonormal. For one unit root vector, its weighted bracket-square sum is

$$
\frac2{r_{ab}}+
\sum_{c\ne a,b}\left(\frac1{r_{ac}}+\frac1{r_{bc}}\right)
=q_{ab};
$$

the spin trace contributes $\operatorname{tr}(\gamma_i\gamma_j)=16\delta_{ij}$. This proves (15) and (14).

The derivation is valid for differently oriented pair centers, not just collinear centers. Each pair ground polarization is obtained by an orthogonal rotation among its thirty-two real fermions. The frequency matrix is $r_{ab}I$ on that root plane and commutes with this rotation, leaving (15) invariant. The vacuum covariance remains block diagonal by root plane, so the absent scalar contraction remains absent. These rotations are used only in a pointwise algebraic estimate; no derivative of a moving basis is taken.

Put $\beta=1+\tau^2$. The Gaussian precision on a pair has smallest eigenvalue $\delta_{ab}^2/r_{ab}\ge r_{ab}/\beta$. The oscillator coordinate inequality therefore gives

$$
\sum_{i\perp e}\left[(z_i^{S_{ab}})^2+(z_i^{T_{ab}})^2\right]
\le\frac\beta{r_{ab}}(2\mathcal N_{B,ab}+16)
\tag{16}
$$

as a quadratic-form inequality. Combining (14) and (16) yields

$$
F(z)\ge-\epsilon H_F
-\frac{32\beta\delta_*}{\epsilon}H_B
-\frac{256\beta S_w}{\epsilon}.
\tag{17}
$$

Only the explicit weighted constant $S_w$ is lost; the full bosonic zero-point energy is preserved. Ordering the $e$-projections gives $r_{ab}\ge|a-b|\rho$, and hence

$$
\delta_*\le\frac{4H_{N-1}}{\rho^3},
\qquad
S_w\le\frac{4NH_{N-1}^2}{\rho^2}.
\tag{18}
$$

All these inequalities include arbitrary oscillator and fermionic occupation numbers. Restriction to neutral states preserves them.

## Actual gap near collinear centers

Set $\beta=1+\tau^2$ and $q=\beta^{-1}$. Since the exact quartic potential is a sum of bracket squares, it retains the $e$-component contribution

$$
V(c+z)\ge V_e=\frac12\sum_{r\perp e}\|[c_e,z_r]\|^2.
$$

On a pair, $V_2=\frac12(r^2|z|^2-|v\cdot z|^2)\le\beta\delta^2|z|^2/2$. Equation (10) also gives $K_f\le\beta K_z$. Thus the full physical slice, including all gauge and slow derivatives, satisfies

$$
\boxed{\quad
H_\Omega\ge K_s+qH_f-(1-q)E_0+F(z).
\quad}
\tag{19}
$$

This comparison holds for all $z$. It neither expands nor truncates the cubic and quartic terms: it uses their original sum of nonnegative squares.

Taking $\epsilon=1/4$ in (17) gives

$$
H_\Omega\ge K_s+(q-\tfrac14)H_F
+(q-128\beta\delta_*)H_B
-1024\beta S_w-(1-q)E_0.
\tag{20}
$$

Suppose throughout $\Omega$ that

$$
\delta_*\le\frac1{512\beta},
\qquad
(1-q)\left(1+\frac{E_0}{\rho}\right)\le\frac18,
\qquad
1024\beta S_w\le\frac\rho8.
\tag{21}
$$

Then $q-128\beta\delta_*\ge q-1/4$. On $Q\psi=\psi$, equations (4) and (20) imply

$$
\boxed{\quad
q_\Omega[\psi]\ge K_s[\psi]
+\frac12\int_\Omega\rho(c)\|\psi(c)\|_f^2\,dc.
\quad}
\tag{22}
$$

In particular $C_\Omega\ge\rho_0/2$.

A simpler sufficient condition uses $r_{\max}/\rho\le\kappa$ and $E_0/\rho\le4m\kappa$:

$$
\boxed{\quad
\tau^2(1+4m\kappa)\le\frac18,
\qquad
\rho^3\ge32768(1+\tau^2)N H_{N-1}^2.
\quad}
\tag{23}
$$

This is an open, rank-dependent angular cone, not just the measure-zero collinear locus. The gap is for the actual chart Hamiltonian on arbitrary slow-dependent sections. The first inequality makes the cone narrow; the second supplies the separation scale. As before, $\kappa\ge N-1$ for an all-scalar $e$-chart.

For exactly collinear frozen centers the quartic addition is nonnegative and the metric is Euclidean. Equations (17)–(18), with $\beta=1$, give the slightly better constant

$$
\rho^3\ge16384N H_{N-1}^2
\quad\Longrightarrow\quad
Q(H_f+V_4+F(z))Q\ge\frac\rho2Q.
\tag{24}
$$

Equation (24) is a frozen-fiber statement. Equation (22), under the open-cone conditions (23), is its actual moving-chart counterpart. Keeping these two scopes separate is essential.

## Actual gap for general scalar shapes

There is also a coarser estimate without an angular cone condition. Assume on $\Omega$ that

$$
\rho(c)\ge\rho_0,
\qquad r_{\max}(c)\le\kappa\rho_0.
\tag{25}
$$

Put

$$
t=(2048\kappa d)^{-1},\qquad R=t\rho_0.
\tag{26}
$$

The small fast tube below is used only inside the proof. The final operator still has the entire fast fiber.

On $|z|\le2R$, use (12) with $T=2t$ and $\eta=2t$. The full potential satisfies

$$
V\ge(1-2\sqrt2t)^2V_2.
$$

Indeed the quadratic bracket correction has norm at most $\sqrt2|z|^2$, whereas the linear bracket has norm at least $\rho_0|z|$. Define

$$
a=(1-2t)(1-4t)^2,
\qquad q=\min\{a,(1-2\sqrt2t)^2\}\ge1-10t\ge\frac78.
$$

The pointwise bound $\|F(z)\|\le24\sqrt{Nd}|z|\le24d|z|$, together with $E_0\le4m\kappa\rho_0$, gives the near estimate

$$
H_\Omega\ge aK_s+qH_f-e_0\rho_0,
\tag{27}
$$

where

$$
e_0\le4m\kappa(1-q)+48dt
+\frac{16Nd}{t\rho_0^3}\le\frac18
\tag{28}
$$

provided $\rho_0^3\ge2^{19}\kappa Nd^2$. The first two terms of (28) are less than $1/16$ by (26), and that separation condition controls the third term by $1/16$.

Outside $|z|\ge R$, retain the exact confining $e$-potential, drop the positive missing-momentum square, and complete a scalar square. With $K_N=24\sqrt{Nd}$,

$$
H_\Omega\ge K_s+K_z+
\frac14\rho_0^2R^2-4m\kappa\rho_0-\frac{K_N^2}{\rho_0^2}.
\tag{29}
$$

Thus the far region has energy at least $\rho_0$, in addition to $K_s$, under the condition below. This step controls arbitrarily large $z$, not merely a bounded number of oscillator quanta.

Choose $\eta_R=\cos\vartheta(|z|/R)$ and $\zeta_R=\sin\vartheta(|z|/R)$, with $\vartheta=0$ below one, $\vartheta=\pi/2$ above two, and $|\vartheta'|\le2$. The radial cutoff has no slow derivative. Moreover

$$
L_z p_z\eta_R=0
$$

because $\sum_r\langle[w_A,z_r],z_r\rangle=0$. Only $L_c p_z\eta_R$ contributes from the missing-momentum square, and $\|L_c\|\le\kappa$. Therefore the exact slice IMS error is at most

$$
\iota\le\frac{4\kappa^2}{R^2}.
\tag{30}
$$

For a full-fiber vector with $P\psi=0$, localization does not preserve exact orthogonality, but its defect is controlled:

$$
P\eta_R\psi=-P(1-\eta_R)\psi,
\qquad
\|P\eta_R\psi\|^2\le T_R\|\psi\|^2,
$$

where the vacuum covariance bound gives

$$
T_R\le\sup_c\frac{\langle\chi_c,|z|^2\chi_c\rangle}{R^2}
\le\frac{4m\kappa}{t^2\rho_0^3}.
\tag{31}
$$

The sufficient condition

$$
\boxed{\quad
\rho_0^3\ge2^{28}\kappa^3d^2(m+\kappa)
\quad}
\tag{32}
$$

implies the near condition, $T_R\le1/16$, $\iota\le\rho_0/16$, and the far bound (29) with lower constant at least $\rho_0$. Applying IMS, then (4) to the near factor with its small vacuum leakage, proves

$$
\boxed{\quad
q_\Omega[\psi]\ge aK_s[\psi]+\frac{\rho_0}{2}\|\psi\|^2,
\qquad P\psi=0,
\quad a\ge\frac78.
\quad}
\tag{33}
$$

The displayed rank dependence is $\rho_0^3\gtrsim\kappa^3N^6+\kappa^4N^4$. It is deliberately conservative. Since $\kappa\ge N-1$, treating it as rank independent would be incorrect.

Equations (27)–(33) prove coercivity on the full fast fiber. They do not assume that $P$ preserves compact fast support, and they do not replace the vacuum by a Dirichlet eigenfunction in a finite fast tube.

## Frozen cubic cancellation

The cubic potential has an additional exact cancellation on the full oscillator form domain. This identity is not needed for the conservative actual-chart bound (32), but preserves useful information for improving it.

At fixed $c$, write

$$
V_2=\frac12|Lz|^2,\qquad
V_3=\langle Lz,\mathcal Q(z)\rangle,\qquad
V_4=\frac12|\mathcal Q(z)|^2,
$$

where $(Lz)_{ij}=[c_i,z_j]+[z_i,c_j]$ and $\mathcal Q(z)_{ij}=[z_i,z_j]$. Let $G$ be the fast kinetic matrix, $M$ the Gaussian precision, and $\mathcal R$ the diagonal matrix equal to $r_{ab}I$ on each root plane. Then

$$
GM=\mathcal R,
\qquad L^*L=\mathcal R^2G^{-1}.
$$

Define the quadratic vector field

$$
\mathcal A(z)=\mathcal R^{-1}L^*\mathcal Q(z).
$$

It satisfies

$$
(Mz)^tG\mathcal A=V_3,
\qquad
\mathcal A^tG\mathcal A\le2V_4,
\qquad
\operatorname{div}(G\mathcal A)=0.
\tag{34a}
$$

For the second assertion, $L\mathcal R^{-1}G\mathcal R^{-1}L^*=L(L^*L)^{-1}L^*$ is the orthogonal projection onto the range of $L$. For the divergence assertion, $G$, $\mathcal R$, and $L^*$ preserve root planes. The off-diagonal component $\mathcal Q_{ab}$ contains only products of root coordinates $z_{ac}z_{cb}$ with $c\ne a,b$; it contains no coordinate from its own root plane $ab$. Every derivative entering the divergence therefore vanishes.

Put $\mathcal H_{\rm osc}=K_f+V_2=H_B+E_0$, where $H_B$ still denotes the zero-point-subtracted excitation operator of (3). Completing the first-order square gives exactly

$$
\boxed{\quad
\mathcal H_{\rm osc}+V_3+V_4-E_0
=\frac12[p_z-i(Mz+\mathcal A)]^\dagger
G[p_z-i(Mz+\mathcal A)]
+V_4-\frac12\mathcal A^tG\mathcal A
\ge0.
\quad}
\tag{34b}
$$

The same calculation and Cauchy–Schwarz yield the stronger usable cross-term estimate

$$
\boxed{\quad
|\langle\psi,V_3\psi\rangle|
\le2\sqrt{H_B[\psi]\,V_4[\psi]}.
\quad}
\tag{34c}
$$

Thus the cubic term couples to bosonic excitation energy, rather than to the entire oscillator energy with its large zero-point term. In the convention where $H_B$ includes zero-point energy, the first factor in (34c) is $\langle H_B-E_0\rangle$.

The identities hold for arbitrary fast excitation and arbitrary fermion coefficients. Adding $F(c)=H_F-E_0$ shows that the frozen operator $K_f+V(c+z)+F(c)$ is nonnegative. This is a frozen statement with kinetic matrix $G(c)$. The actual kinetic form (7) has additional moving-slice terms, so (34b) is not by itself an improved bound for the actual chart Hamiltonian. It does isolate a cancellation which a sharper treatment of those terms can retain.

## Exact Hamiltonian Schur map

Under either (23) or (32), let $\Delta=\rho_0/2$. The form-compressed operator satisfies $C_\Omega\ge\Delta$. For real $\varepsilon<\Delta$,

$$
R_\varepsilon=(C_\Omega-\varepsilon)^{-1},
\qquad
\|R_\varepsilon\|_{L^2\to L^2}
\le\frac1{\Delta-\varepsilon}.
\tag{34}
$$

This inverse acts on the entire slow-fast chart space $Q\mathcal H_\Omega$. It is not merely a fiberwise inverse at frozen $c$.

Let $\mathcal V=D(q_\Omega)$, $\mathcal V_P=P\mathcal V$, and $\mathcal V_Q=Q\mathcal V$. Write $A$ and $C$ for the restricted forms and $B:\mathcal V_P\to\mathcal V_Q^*$ for the cross form. Since $P$ is form-stable, the decomposition is exact. The inverse in (34) extends as the Lax–Milgram inverse from $\mathcal V_Q^*$ to $\mathcal V_Q$. If

$$
(H_\Omega-\varepsilon)\varphi=f,
\qquad u=P\varphi,\quad v=Q\varphi,
$$

holds weakly, then

$$
v=R_\varepsilon(f_Q-Bu),
\tag{35}
$$

and

$$
\boxed{\quad
[A-\varepsilon-B^*R_\varepsilon B]u
=f_P-B^*R_\varepsilon f_Q.
\quad}
\tag{36}
$$

Moving-projector derivative terms, gauge terms, and density terms are contained in these exact forms. For a nonzero eigenvector of $H_\Omega$ below $\Delta$, $f=0$ and $u\ne0$ because (35) would otherwise force $v=0$.

This is a Hamiltonian Schur map. It does not establish invertibility of $QDQ-\lambda$ for a charge. Indeed, on a $Q$ vector,

$$
q_\Omega[v]=\|Dv\|^2
=\|QDv\|^2+\|PDv\|^2.
\tag{37}
$$

The last positive term can be essential to the coercivity proved here. Moreover a full Dirichlet condition generally does not define a self-adjoint first-order Dirac operator whose square is $H_\Omega$; the Friedrichs construction is $D_{\min}^*D_{\min}$. The inverse (34) avoids both mistakes.

## Physical eigenstate and boundary source

Let $H\Psi=\varepsilon\Psi$ be a physical eigenvector. Choose a smooth gauge-invariant cutoff $\chi$ with compact physical support inside the scalar chart and with slow support strictly inside $\Omega$. Let $U$ denote the exact flat slice pullback and set $\varphi=U(\chi\Psi)$. Then

$$
(H_\Omega-\varepsilon)\varphi
=U[H,\chi]\Psi=:f.
\tag{38}
$$

The compact physical support and local elliptic regularity make this source legitimate in the form equation; it can also be treated in $L^2$. In ambient Cartesian coordinates,

$$
[H,\chi]\Psi
=-\nabla\chi\cdot\nabla\Psi-\frac12(\Delta\chi)\Psi.
$$

Alternatively choose the eigenvector within its positive-energy eigenspace so that $D\Psi=\pm\sqrt\varepsilon\,\Psi$ for a fixed global self-adjoint charge. Its symbol identity gives the weak estimate

$$
|f(w)|\le a_\chi
\left(\|Dw\|+\sqrt\varepsilon\|w\|\right),
\qquad
a_\chi^2=\frac12\int|\nabla\chi|^2|\Psi|^2.
\tag{39}
$$

Equations (35)–(36) therefore reduce the localized physical eigenstate exactly, with the right side retained. A cutoff only in slice slow coordinates can have an ambient gradient growing with $z$; removing the compact physical support requires a separate moment or form argument and is not assumed here.

The existence of (34) does not supply a reduced virial estimate or exclude embedded eigenvectors. A physical conclusion still needs quantitative control of the source in (36), sufficient norm captured by controlled charts, and treatment of collision/proper-cluster regions. Absence of eigenvalues for a slow Dirichlet chart operator alone would not answer the physical problem.

## Comparison with the first-dressing lower bound

For equally spaced collinear centers,

$$
c_a=\rho\left(a-\frac{N+1}{2}\right)e,
\qquad
R_c^2=\frac{\rho^2N(N^2-1)}{12}.
$$

The noncancelling triangle estimate in [channel-remainder.md](channel-remainder.md) proves that norm-smallness of the first dressing requires $\rho\gg N^{1/3}$, equivalently $R_c\gg N^{11/6}$. The frozen full-complement gap (24) is sufficient at

$$
\rho^3\gg N(\log N)^2,
\qquad
R_c\gg N^{11/6}(\log N)^{2/3}.
\tag{40}
$$

Thus the necessary first-dressing radius exponent and this sufficient frozen-gap exponent agree, up to logarithms. The actual moving-chart statement (22) holds at the same separation power inside the angular cone (23). Neither estimate covers arbitrary shapes at the natural $N^{5/6}$ matrix-radius scale.

## Slow localization cost

The narrow cone in (23) also confines many slow coordinates. Near its smallest allowed separation, the resulting Dirichlet kinetic cost can put the entire chart Hamiltonian far above the desired energy window. This matters when applying the chart inverse to a localized physical state.

Suppose the bounded slow region obeys the absolute shell bounds

$$
\rho(c)\ge\rho_0,
\qquad r_{\max}(c)\le\kappa\rho_0,
\qquad |v_{ab}|\le\tau|\delta_{ab}|,
\qquad \tau>0.
\tag{41}
$$

The trace-zero center identity gives a bound on its total perpendicular slow radius:

$$
\sum_a|c_{a,\perp}|^2
=\frac1N\sum_{a<b}|v_{ab}|^2
\le W^2:=\frac{\tau^2(N-1)\kappa^2\rho_0^2}{2}.
\tag{42}
$$

There are $8(N-1)$ perpendicular slow coordinates. Extending a slow Dirichlet section by zero and applying the vector-valued uncertainty inequality in these coordinates yields

$$
K_s\ge\frac{8(N-1)^2}{W^2}
=\frac{16(N-1)}{\tau^2\kappa^2\rho_0^2}.
\tag{43}
$$

Let $h=H_{N-1}$, $\beta=1+\tau^2$, and $q=\beta^{-1}$. If $q-1/4\ge0$ and $q-128\beta\delta_*\ge0$, discard the two nonnegative excitation terms in (20), while retaining both negative constants. Since $E_0\le4m\kappa\rho_0$ and $S_w\le4Nh^2/\rho_0^2$, the whole chart Hamiltonian satisfies

$$
\boxed{\quad
H_\Omega\ge\frac{A_N}{\rho_0^2}-B_N\rho_0,
\qquad
A_N=\frac{16(N-1)}{\tau^2\kappa^2}-4096\beta Nh^2,
\quad
B_N=\frac{4m\kappa\tau^2}{\beta}.
\quad}
\tag{44}
$$

There is no $P$ or $Q$ restriction in (44). Its excitation-coefficient assumptions follow, for example, from $\beta\le4$ and $\rho_0^3\ge512\beta^2h$, and in particular from the stronger cone-gap conditions (23) imposed uniformly using $\rho_0$ and $\kappa$.

For a fixed $b>0$, an exact sufficient condition that the entire slow Dirichlet chart lies above $[0,b/(2N)]$ is

$$
A_N>B_N\rho_0^3+\frac{b}{2N}\rho_0^2.
\tag{45}
$$

One convenient interval which simultaneously supplies the complement gap and this whole-chart exclusion is

$$
\begin{gathered}
A_N>0,\qquad \tau^2(1+4m\kappa)\le\frac18,\\
(32768\beta Nh^2)^{1/3}\le\rho_0,
\qquad
\rho_0^3\le\frac{A_N}{2B_N},
\qquad
\rho_0^2<\frac{NA_N}{b}.
\end{gathered}
\tag{46}
$$

For $\kappa\asymp N$ and $\tau^2\asymp N^{-3}$ with fixed constants satisfying the cone condition, $A_N\asymp N^2$ and $B_N\asymp1$. At the minimal complement-gap scale $\rho_0^3\asymp N(\log N)^2$, (44) consequently gives

$$
H_\Omega\gtrsim\frac{N^{4/3}}{(\log N)^{4/3}}
\gg\rho_0\gg N^{-1}.
\tag{47}
$$

Asymptotically, the useful interval in (46) extends from order $N^{1/3}(\log N)^{2/3}$ to a sufficiently small fixed multiple of $N^{2/3}$. Thus a sharp fast-complement separation estimate can coexist with a chart supporting no low-energy Dirichlet state: a localized physical eigenstate in this region must be treated through its forced equation (38), not as an eigenstate of $H_\Omega$.

Equation (44) does not exclude low chart energies at all larger separations. Its positive localization term decreases as $\rho_0^{-2}$, while the retained angular zero-point loss grows as $\rho_0$. Beyond the upper bounds in (45)–(46), this argument loses its conclusion. The statement is specifically about bounded angular Dirichlet charts and their cutoff costs; it is not a new exclusion theorem for the physical operator.

The later [physical localization note](channel-localization.md) strengthens (43) to $K_s\ge8(N-1)^3/(\tau^2\kappa^2\rho_0^2)$ by retaining every adjacent-pair cone constraint. Under the same standard scaling, the positive coefficient is then of order $N^4$ and the useful whole-chart gap extends to $\rho_0^3\lesssim N^4$. That note also converts a whole-chart gap into probability bounds for the original low spectral subspace, with physical collars and all fast variables retained.

The concrete bottleneck has changed: an exact Hamiltonian inverse is now available on controlled scalar charts, so a whole-Fock bound on $GR_f$ is unnecessary there. The [Schur-column calculation](schur-column.md) uses this inverse to estimate the actual eliminated column and Schur form. Subsequent [projected regularity](projected-regularity.md), [actual-state Schur comparison](eigenstate-schur.md), and [corrected dilation](schur-dilation.md) supply genuine local derivative and inverse-derivative estimates, with source and boundary terms retained. Global norm capture, natural-scale and collision regions, and proper-block thresholds remain outside these local conclusions.
