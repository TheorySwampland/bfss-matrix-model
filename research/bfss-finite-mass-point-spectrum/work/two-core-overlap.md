# Actual two-core overlap

## Result

The smooth spectral-cut root frame has an actual physical ground-row comparison in the $SU(3)$ $2+1$ channel. This includes different slicing axes, their fast Gaussian overlap, the change of the internal coordinate, and arbitrary internally excited input coefficients. On the small-internal output tube every active root cut preserves the same rank-two cluster. The remaining grouping changes are controlled by the tail of the fixed output child state.

The comparison gives a partial-channel moment theorem for actual $SU(3)$ eigenstates. Its extension to a fixed positive child point level uses the first-moment and finite-multiplicity theorem already proved for $SU(2)$.

The stronger [Quadratic two-core comparison](two-core-second-jet.md) now proves the same actual point-channel conclusion at **every** fixed child point level, including $\nu=\varepsilon$, with a bound uniform on a bounded parent-energy interval after choosing one sufficient frame radius. It combines a quadratic physical overlap and exact scalar synthesis with the complete five-halves source in [Eigenstate fast source](eigenstate-fast-source.md). The original nonresonant argument below is retained.

**Theorem.** Construct the actual $SU(3)$ common-fast root frame $F$ with the scalar weights of [Smooth spectral-cut frame](spectral-cut-frame.md), a fixed sufficiently large radius $R_0$, and the existing fast gates and collars. Write

$$
F\psi=(\eta_{\rm core},\eta_f).
\tag{1}
$$

Identify each ordered exterior product, by its fixed color permutation and graded tensor identification, with the canonical $SU(2)$ child and its nine-dimensional relative center. Let $P_\nu=\mathbf1_{\{\nu\}}(H_2)$, where $\nu\ge0$ is an actual child point level. Let $J_\nu$ be an isometric insertion of this eigenspace into the internal factor and let $J_{\nu,\oplus}$ act in every exterior label. If

$$
H_3\psi=\varepsilon\psi,
\qquad \varepsilon>0,
\qquad \nu\ne\varepsilon,
$$

then, with $\rho=|c|$,

$$
\boxed{
\rho^{1/2}J_{\nu,\oplus}^*\eta_f\in L^2.
}
\tag{2}
$$

For a fixed child level and frame radius the quantitative bound is

$$
\boxed{
\|\rho^{1/2}J_{\nu,\oplus}^*\eta_f\|
\le C_{\nu,R_0}
\left(1+\frac{\sqrt\nu+\sqrt\varepsilon}
 {\sqrt{|\nu-\varepsilon|}}\right)
(1+\sqrt\varepsilon)\|\psi\|.
}
\tag{3}
$$

In particular, $\nu=0$ is always nonresonant at positive parent energy and has a constant uniform in $\varepsilon$ apart from the displayed factor $1+\sqrt\varepsilon$. The actual reconstructed physical component

$$
\mathcal R_\nu\psi
=F_f^*J_{\nu,\oplus}J_{\nu,\oplus}^*F_f\psi
\tag{4}
$$

also has a finite first physical-radius moment. The map $\mathcal R_\nu$ is a bounded positive reconstruction operator; it is not asserted to be an orthogonal projection.

No first moment or separate internal kinetic norm is assumed for the arbitrary coefficient coupled into the projected row. The conclusion does not cover the full physical state, the full child continuous spectrum, the resonant level $\nu=\varepsilon$, or an unrestricted sum over child point levels. It is a root-frame statement, not a closure theorem for every ground-core component of an adaptive forest.

The new physical comparison is proved below. Its inputs are the actual all-form analysis and complete source from [Common-frame connection](common-frame-connection.md), the common-section estimates in [Smooth common fast band](common-fast-band.md), and massive free division from [Propagation in an actual child sector](recursive-channel-propagation.md). The finite positive child eigenspaces and their first moments come from [Rank-two channel propagation](forest-channel-propagation.md). The stipulated zero state has the stronger moments in [Ground measure](ground-measure.md). This note belongs to the sixteenth exploration batch.

## Canonical product and label

Use the canonically normalized block coordinate

$$
b_i(x,c)=
\begin{pmatrix}
x_i-c_iI_2/\sqrt6&0\\
0&2c_i/\sqrt6
\end{pmatrix},
\qquad x_i\in\mathfrak{su}(2),
$$

$$
u=|x|,
\qquad \rho=|c|,
\qquad B^2=u^2+\rho^2.
\tag{5}
$$

The center points from the rank-two block toward the singleton. This convention is kept for both signs of $c_e$. For $c_e>0$ the ordered cross cut has rank $k=2$; for $c_e<0$ it has rank $k=1$. A fixed permutation puts the rank-two factor first in the latter chart. This is a change of the ordered representation, not a physical identification of $c$ with $-c$.

All exterior labels can therefore be treated in one canonical product space

$$
\mathcal H_s=\mathcal H_2\widehat\otimes
 L^2(\mathbb R^9_c;\mathcal F_c).
\tag{6}
$$

The label Hilbert space is

$$
\mathscr L=\bigoplus_{e=1}^9\bigoplus_{k=1}^2
 L^2([-1,1],d\tau).
\tag{7}
$$

The cut parameter $\tau$ has no kinetic derivative. The fixed changes of ordered representation also identify every canonical slow charge with

$$
D_{s,\alpha}=Q_{2,\alpha}+\Pi_2D_{c,\alpha},
\qquad
D_{s,\alpha}^2=H_2-\tfrac12\Delta_c.
\tag{8}
$$

In particular its canonical form obeys

$$
q_s[\xi]=q_2[\xi]+\tfrac12\|\nabla_c\xi\|^2.
\tag{9}
$$

Thus the actual coefficient form controls the center derivative even when it does not separately control an unweighted internal gradient. All actual exterior outputs have the ordinary zero-extension domain established by the common-frame theorem.

Write

$$
F=\mathcal A V,
\qquad G=FF^*,
\qquad
K_\alpha=\mathcal A\mathcal C_\alpha\mathcal A^*,
$$

$$
\mathcal C_\alpha=[Q_{3,\alpha},V]V^*
 +V[Q_{3,\alpha},V]^*.
\tag{10}
$$

Besides their boundedness, the actual operators have the useful critical estimate

$$
\boxed{\ \|G\|\le1,\qquad \|\rho K_{ff,\alpha}\|\le C.\ }
\tag{11}
$$

To prove the second bound, use $B\le r$ on the gated slice and fiberwise contraction to obtain $\|B\mathcal A r^{-1}\|\le1$ on exterior output. The scalar connection is a multiplication operator on physical copies, and the quadratic partition and symbol estimate give $\|r\mathcal C_\alpha\|\le C$. The radial transition is supported where $r\asymp R_0$, so it obeys the same estimate. Since $\rho\le B$ and $\|\mathcal A^*\|\le1$, (11) follows. It is an operator bound on arbitrary coefficient input.

## Internal regularity supplied by the child state

Let $m_\nu=\dim\ker(H_2-\nu)$ and choose an orthonormal basis $\phi_1,\ldots,\phi_{m_\nu}$. The zero eigenspace is the stipulated one-dimensional ground space. For $\nu>0$, finiteness of $m_\nu$ follows from the bounded-energy point-multiplicity corollary in [Rank-two channel propagation](forest-channel-propagation.md).

Define the basis-independent finite constants

$$
A_{1,\nu}^2=
\sum_{a=1}^{m_\nu}\int u|\phi_a(x)|^2\,dx,
\qquad
K_\nu^2=
\sum_{a=1}^{m_\nu}\|\nabla_x\phi_a\|^2.
\tag{12}
$$

The first constant is finite by the actual child moment theorems. The second follows from it rather than being an additional hypothesis. Write

$$
H_2=-\tfrac12\Delta_x+V(x)+\mathcal Y(x),
\qquad V\ge0,
\qquad \|\mathcal Y(x)\|\le Cu.
\tag{13}
$$

For a real compact radial cutoff $f$, the eigenvalue equation and the charge product rule give

$$
q_2[f\phi_a]=\nu\|f\phi_a\|^2
 +\tfrac12\int|\nabla f|^2|\phi_a|^2.
\tag{14}
$$

First apply (13)--(14) on the local physical smooth core, then use charge-form closure and the bounded Yukawa term on each cutoff ball. Cutoffs tending to one give

$$
\boxed{
\tfrac12K_\nu^2+
\sum_a\int V|\phi_a|^2
\le m_\nu\nu+C A_{1,\nu}^2<\infty.
}
\tag{15}
$$

For the ground state $\Omega_2$, the same argument with weighted cutoffs gives

$$
\int\langle x\rangle^s
 \bigl(|\nabla\Omega_2|^2+V|\Omega_2|^2\bigr)<\infty,
\qquad 0\le s<4.
\tag{16}
$$

Indeed the right side uses only the accepted moment of order $s+1<5$. Only the unweighted derivative in (15) is needed below. No conclusion about an arbitrary excited input coefficient's internal gradient is drawn from this calculation.

## Which physical cut can overlap

Fix a small constant $a>0$, to be chosen below using only the fixed rank and the established fast-band constants. Consider an exterior output chart on

$$
\rho\ge R_*,
\qquad u\le2a\rho,
\qquad |t|\le2.
\tag{17}
$$

Choose $R_*$ larger than a fixed multiple of $R_0$. If an input axis weight $\omega_f(X)$ is nonzero, then $\|X_f\|\ge r/4$. Since $X=b(x,c)+t$, (17) implies

$$
|c_f|\ge c_*\rho
\tag{18}
$$

for a fixed $c_*>0$, when $a$ is small and $R_*$ is large. The two eigenvalues near $-c_f/\sqrt6$ lie in an interval of width at most $C(u+2)$; the remaining eigenvalue lies near $2c_f/\sqrt6$, separated by at least $c_*\rho$.

The spectral-cut weight vanishes unless the selected gap is greater than $2\epsilon_3r$, where $\epsilon_3=(16\,3^{3/2})^{-1}$. Choose $a$ and $R_*$ so that the two-eigenvalue interval has width strictly smaller than $2\epsilon_3r$. Every cut through that interval then has zero weight on an open neighborhood: each possible cut parameter is within $\epsilon_3r$ of an eigenvalue. Its first derivatives vanish there as well.

Consequently,

$$
\boxed{
\text{On (17), every nonzero input root weight or derivative
 selects the same rank-two spectral cluster as the output.}
}
\tag{19}
$$

This applies to both Gram blocks and connection blocks, since the latter contain $[Q,a_e]a_f-a_e[Q,a_f]$. It does not identify arbitrary root cuts away from (17). Those contributions will remain in an output-tail term next to $J_{\nu,\oplus}^*$.

The common fast cutoff is also one on a sufficiently small version of (17). The slow curvature satisfies $\delta_b\le Cu^2$. The proved bound $e_0\le C\delta_b^2/B^3$, together with the fast gap of order $B\asymp\rho$, gives $e_0/\delta_0\le C(u/\rho)^4$. Reducing $a$ puts the whole segment from $b(0,c)$ to $b(x,c)$ in the common-band plateau. This concerns only the near tube; outside it all original band cutoffs are retained.

## Change of the actual slice

Use complex off-block coordinates

$$
t_i=\begin{pmatrix}0&z_i\\z_i^*&0\end{pmatrix},
\qquad z_i\in\mathbb C^2,
\qquad z_e=0,
$$

$$
\Delta_i=x_i-\kappa c_iI_2,
\qquad \kappa=\sqrt{3/2}.
\tag{20}
$$

On a same-cluster $e/f$ overlap from (19), $\Delta_e$ and $\Delta_f$ are invertible with inverse norm at most $C/\rho$. Select the canonical small off-block rotation

$$
S_f=\begin{pmatrix}0&s_f\\-s_f^*&0\end{pmatrix},
\qquad X'_i=e^{-S_f}X_i e^{S_f},
\qquad (X'_f)_{\rm off}=0.
\tag{21}
$$

It is the direct rotation of the nearby rank-two spectral subspace, equals the identity rotation at $t=0$, and is covariant under the residual block group. No diagonalization inside the rank-two block occurs. The implicit equation for the off-block part, or the resolvent formula for that spectral subspace, gives

$$
s_f=-\Delta_f^{-1}z_f+O(|t|^3/\rho^3).
\tag{22}
$$

The expansion is odd in $t$: conjugation by $\operatorname{diag}(I_2,-1)$ changes $t$ and $S_f$ to their negatives and leaves $b$ fixed. Write $S_f^{(1)}$ for the linear term. The block-diagonal and off-block coordinates satisfy

$$
\begin{aligned}
b'_i-b_i
&=[t_i,S_f^{(1)}]
 +\tfrac12[[b_i,S_f^{(1)}],S_f^{(1)}]
 +O(|t|^4/\rho^3),\\
z'_i
&=z_i-\Delta_i\Delta_f^{-1}z_f
 +O(|t|^3/\rho^2).
\end{aligned}
\tag{23}
$$

The sign in the first commutator follows the convention (21). Only its size is used. In particular, with $b'=(x',c')$,

$$
|x'-x|+|c'-c|\le C|t|^2/\rho,
\qquad
\|D_{x,c}(x'-x,c'-c)\|
\le C|t|^2/\rho^2.
\tag{24}
$$

Every further slow derivative gains another factor $\rho^{-1}$ on the enlarged cone. This follows by differentiating the inverse Sylvester map; all its denominators remain at least $c_*\rho$.

Let $M_{fe}(b)$ denote the linear fast map in (23). Its real determinant and the physical slice density are

$$
\mu_e(b)=|\det_{\mathbb C}\Delta_e|^2,
\qquad
|\det_{\mathbb R}M_{fe}(b)|
=\frac{\mu_e(b)}{\mu_f(b)}.
\tag{25}
$$

For the full coordinate map $\Phi_{fe}:(b,t)_e\mapsto(b',t')_f$,

$$
|\det D\Phi_{fe}|
=\frac{\mu_e(b)}{\mu_f(b')}
=|\det M_{fe}(b)|\bigl(1+O(|t|^2/\rho^2)\bigr).
\tag{26}
$$

Thus the flattened pullback from the $f$ slice to the $e$ slice is

$$
|\det D\Phi_{fe}|^{1/2}
 U_{S_f}^*\Psi_f(b',t'),
\tag{27}
$$

where $U_{S_f}$ is the fermionic gauge rotation. In particular its leading half-density is $(\mu_e/\mu_f)^{1/2}$, with the positive square root. The reciprocal belongs to the reverse pushforward and is not used in (27).

Equations (24)--(26), including the Jacobian bounds, are essential for the row estimate. Bounds on displacement alone would not suffice. A product of direct rotations can acquire a block-diagonal holonomy; it is residual block gauge, starts at order $|t|^2/\rho^2$, and acts with the ordinary physical covariance. It introduces no independent internal eigenbasis or angular phase.

## Fast section at the collapsed block

Put $C=b(0,c)$ and $n=c/\rho$. There are four real off-block colors and $32$ fast bosonic coordinates. With root frequency $r_f=\kappa\rho$, the normalized collapsed bosonic Gaussian in an $e$ slice is

$$
\chi_e^B(C,t)
=\left(\frac{r_f}{\pi}\right)^8 |n_e|^2
\exp\left[-\frac{r_f}{2}
 \left(|t|^2-|n\mathbin{\cdot}t|^2\right)\right].
\tag{28}
$$

Here $t_e=0$, and the normal projection is applied in the spatial index of every off-block color. The linear fast change at $x=0$ is

$$
(M_{fe}(C)t)_i=t_i-\frac{c_i}{c_f}t_f.
\tag{29}
$$

It preserves $P_{n^\perp}t$ and has positive half-density $|n_e/n_f|^2$. Consequently

$$
\boxed{
|\det M_{fe}(C)|^{1/2}
 \chi_f^B(C,M_{fe}(C)t)=\chi_e^B(C,t).
}
\tag{30}
$$

Both normalization and exponent agree. The fermionic section is the same even neutral product of the two root vacua in these canonical block coordinates. The residual $SU(2)$ acts with determinant one on that filled negative space, and the residual central charge is zero. Opposite ordered representations differ only by the fixed permutation already included in (6). Hence their leading coefficient factor in (30) is the identity on the child and center fermions.

These are the actual common-section phases. At a collapsed commuting block the definition $\chi=P\chi_*/\|P\chi_*\|$ reduces to the selected section $\chi_*$, and its established commuting phase is the normalized positive Gaussian times the standard parallel pair vacuum. No new rephasing, and therefore no new diagonal charge term, is introduced here.

On the small tube the existing phase-sensitive derivative estimate is $\|D_b\chi_e\|\le C/\rho$. Integrating along $C+s x$ gives an $O(u/\rho)$ comparison with the collapsed section. The same estimate holds with any fixed fast oscillator moment. The linear maps $M_{fe}(b)$ and their half-densities differ from their collapsed values by $O(u/\rho)$.

The quadratic oscillator ground states and their first parameter derivatives are Gaussian times polynomials of bounded degree. Their precision matrices are uniformly comparable to $\rho I$ on the tube. These facts upgrade the preceding norm estimates to a uniform Gaussian envelope. For the exact Gram kernel, after (27), one obtains

$$
\begin{aligned}
H_{\beta\gamma}(b,t)
&=a_\beta^\infty(c)a_\gamma^\infty(c)
  |\chi_e^B(C,t)|^2I+\mathcal E^G_{\beta\gamma}(b,t),\\
\|\mathcal E^G(b,t)\|
&\le C\rho^{16}
 \left(\frac u\rho+\rho^{-3/2}\right)
 (1+|\sqrt\rho\,t|)^m e^{-c\rho|t|^2}.
\end{aligned}
\tag{31}
$$

The label norm in this formula can be taken in the corresponding square-integrated kernel norm; $\beta=(e,k,\tau)$. The fixed label measure and the spectral-cut derivative budgets supply the same bound after label contraction.

The scalar weights in (31) are those of the actual physical configuration, before extraction. Their difference from $a^\infty(c)=a(C)$ is in fact $O((u^2+|t|^2)/\rho^2)$ by the smooth spectral-cut Taylor estimate. The weaker $u/\rho$ in (31) pays for the section comparison. The gauge spin rotation costs at most $C|t|/\rho$, and the nonlinear coordinate and half-density changes obey (23)--(26); all are covered by the $\rho^{-3/2}$ Gaussian-scale remainder. Fixed fast-gate tails are exponentially small.

For the connection insert $[Q_{3,\alpha},a_\beta]a_\gamma-a_\beta[Q_{3,\alpha},a_\gamma]$. At $C$, all internal and off-block derivatives of $a$ vanish; its surviving symbol is the free-center scalar-frame connection. Smoothness and homogeneity give, on the tube,

$$
|D_xa|+|D_ta|\le C(u+|t|)/\rho^2,
\qquad
|D_ca-D_ca^\infty|\le C(u^2+|t|^2)/\rho^3.
\tag{32}
$$

The leading connection kernel has size $C/\rho$. Its error therefore satisfies

$$
\|\mathcal E^K_\alpha(b,t)\|
\le C\rho^{16}
\left(\frac u{\rho^2}+\rho^{-5/2}\right)
 (1+|\sqrt\rho\,t|)^m e^{-c\rho|t|^2}.
\tag{33}
$$

No derivative of the coefficient input has been used in (31)--(33). These are estimates of the actual kernels and of their scalar-symbol insertions.

## Internal shift in a projected row

The exact kernels act on $\xi(x',c')$, not on $\xi(x,c)$. The internal translation must not be estimated by an unproved norm of $\nabla_x\xi$.

Here is the required coordinate lemma. On a center annulus $\rho\asymp L\ge R_*$, fix gated $t$ and write

$$
\Phi_t(x,c)=(x+A_t(x,c),c+B_t(x,c)),
$$

$$
|A_t|+|B_t|\le C|t|^2/L,
\qquad
\|D A_t\|+\|D B_t\|\le C|t|^2/L^2.
\tag{34}
$$

The actual map (24) has these bounds. Smooth angular, internal-cone, and radial extensions preserve them and make $\Phi_t$ a global small perturbation of the identity. Let $U_t$ be its half-density pullback. Then

$$
\boxed{
\|J_\nu^*(U_t-I)\xi\|
\le \frac{C|t|^2}{L}
\left[(K_\nu+\sqrt{m_\nu}/L)\|\xi\|
 +\|\nabla_c\xi\|\right].
}
\tag{35}
$$

One may put a smooth output cutoff $\chi(u/(a\rho))$ next to $J_\nu^*$; its derivative adds only the already allowed $C\sqrt{m_\nu}/L$ term.

To prove (35), invert $y=x+A_t(x,c)$ at fixed $c$, writing $x=X_t(y,c)$. Put

$$
\psi_{t,y}(c)=c+B_t(X_t(y,c),c),
$$

$$
\phi_{a,t}(y,c)
=|\det D_x(x+A_t)(X_t,c)|^{-1/2}
 \phi_a(X_t(y,c)).
\tag{36}
$$

The Schur determinant identity rewrites the projected pullback exactly as

$$
(J_\nu^*U_t\xi)_a(c)
=\int\phi_{a,t}(y,c)^*
 |\det D_c\psi_{t,y}|^{1/2}
 \xi(y,\psi_{t,y}(c))\,dy.
\tag{37}
$$

The internal change has therefore moved onto the known basis vector. The fundamental theorem of calculus, (34), and (15) give

$$
\sup_c\sum_a
\|\phi_{a,t}(\cdot,c)-\phi_a\|_{L_y^2}^2
\le\frac{C|t|^4}{L^2}
 (K_\nu+\sqrt{m_\nu}/L)^2.
\tag{38}
$$

The remaining translation acts only on the center argument of $\xi$. Its Taylor integral is bounded by $C|t|^2L^{-1}\|\nabla_c\xi\|$, using Bessel's inequality and the uniformly bounded center Jacobian. This proves (35). A plain coordinate pullback has the same bound, since its missing half-density differs from one by $O(|t|^2/L^2)$.

The collapsed Gaussian envelope in (31) has bounded integral and fourth fast moment $O(L^{-2})$. Cauchy--Schwarz in $t$ therefore turns (35) into a coordinate contribution of size

$$
CL^{-2}
\left[(K_\nu+\sqrt{m_\nu}/L)\|\xi\|
 +\|\nabla_c\xi\|\right]
\tag{39}
$$

for the Gram row. The connection has one additional factor $L^{-1}$. Input and output center radii differ by $O(|t|^2/L)$, so a dyadic center decomposition has uniformly bounded overlap. Thus the annular bounds sum to global exterior estimates. No internal derivative of an arbitrary input coefficient occurs.

## Endpoint projection bound

The finite first moment in (12) is sufficient for all amplitude and far-output terms. Define

$$
\omega_\nu(R)^2
=\sum_a\int u\min(u/R,1)|\phi_a(x)|^2\,dx.
\tag{40}
$$

Then $\omega_\nu(R)\to0$. The exact elementary identity

$$
\sup_{\rho\ge R}
 \rho\min((u/\rho)^2,1)
=u\min(u/R,1)
\tag{41}
$$

shows that an amplitude error bounded by $C\min(u/\rho,1)$ gives a $\rho^{1/2}$-weighted projected row bounded by $C\omega_\nu(R)$. Quadratic scalar-weight errors are smaller. An additional factor $\rho^{-1}$ gives the same bound with a three-halves output weight for the connection.

This argument also controls a near-tube amplitude followed by the coordinate pullback in (24). Cauchy--Schwarz in $(x,t)$ uses the first-moment factor in (41), and the remaining input integral is bounded by the uniform Jacobian and Gaussian envelope. It does not require an internal moment of that input.

For clarity, keep the far output region separate. Let $\chi_{\rm far}$ be supported in $u\ge a\rho$. Then

$$
\|\rho^{1/2}J_\nu^*\chi_{\rm far}\|_{\rho\ge R}
\le a^{-1/2}
 \left(\sum_a\int_{u\ge aR}u|\phi_a|^2\right)^{1/2}.
\tag{42}
$$

By (11), this yields

$$
\begin{aligned}
\|\rho^{1/2}J_{\nu,\oplus}^*
 \chi_{\rm far}G_{ff}\|
&\le C_a\omega_\nu(aR),\\
\|\rho^{3/2}J_{\nu,\oplus}^*
 \chi_{\rm far}K_{ff,\alpha}\|
&\le C_a\omega_\nu(aR).
\end{aligned}
\tag{43}
$$

The identity for the second line is

$$
\rho^{3/2}J_\nu^*\chi_{\rm far}K
=(\rho^{1/2}J_\nu^*\chi_{\rm far})(\rho K).
\tag{44}
$$

It places the cutoff beside the output child state. It assumes neither that the overlap preserves an internal tail nor that arbitrary nonmatching root groupings have the small displacement (24). Those groupings are precisely among the terms retained in (43).

## Physical Gram and connection comparison

Let $a^\infty(c)=a(C)$ be the full spectral-cut label vector at the collapsed $2+1$ configuration. It has norm one. Extend it smoothly over a fixed center ball as a Parseval column and denote the resulting multiplication isometry by $I_\nu$. It acts trivially on the finite eigenspace and center-fermion fiber.

The child spectral projection commutes with the canonical charges and parity. Its compressed product charge is

$$
D_{\nu,\alpha}=J_\nu^*D_{s,\alpha}J_\nu,
\qquad
D_{\nu,\alpha}^2=-\tfrac12\Delta_c+\nu.
\tag{45}
$$

It is an ordinary massive free Dirac charge on a finite internal fiber. Set

$$
T_{\nu,\alpha}=\operatorname{diag}(D_{\nu,\alpha}),
\qquad
l_{\nu,\alpha}=[T_{\nu,\alpha},I_\nu],
$$

$$
C_{I,\nu,\alpha}
=l_{\nu,\alpha}I_\nu^*
 +I_\nu l_{\nu,\alpha}^*,
\qquad
M_{\nu,\alpha}=T_{\nu,\alpha}-C_{I,\nu,\alpha}.
\tag{46}
$$

Since the internal mass commutes with the scalar column,

$$
M_{\nu,\alpha}I_\nu=I_\nu D_{\nu,\alpha},
\qquad
I_\nu^*M_{\nu,\alpha}=D_{\nu,\alpha}I_\nu^*.
\tag{47}
$$

Define the actual projected errors

$$
\begin{aligned}
\mathcal E^G_\nu
&=J_{\nu,\oplus}^*G_{ff}
 -I_\nu I_\nu^*J_{\nu,\oplus}^*,\\
\mathcal E^K_{\nu,\alpha}
&=J_{\nu,\oplus}^*K_{ff,\alpha}
 -C_{I,\nu,\alpha}J_{\nu,\oplus}^*.
\end{aligned}
\tag{48}
$$

Combining (19), (31)--(33), (39), and (41)--(44) proves the physical row theorem: for any coefficient $\xi$ with one center derivative,

$$
\boxed{
\begin{aligned}
&\|\mathbf1_{\rho\ge R}\rho^{1/2}\mathcal E^G_\nu\xi\|
 +\|\mathbf1_{\rho\ge R}\rho^{3/2}
       \mathcal E^K_{\nu,\alpha}\xi\|\\
&\qquad\le
C\left[
 d_\nu(R)\|\xi\|
 +R^{-3/2}\|\nabla_c\xi\|
\right],\\
&d_\nu(R)=C_a\left[
 \omega_\nu(aR)+\sqrt{m_\nu}R^{-1}
 +K_\nu R^{-3/2}\right]\longrightarrow0.
\end{aligned}}
\tag{49}
$$

The reference far-output terms satisfy the same estimates as the actual ones, because $I_\nu I_\nu^*$ is bounded and $\rho C_{I,\nu,\alpha}$ is bounded outside the fixed ball. The estimates inside that ball follow from boundedness and finite output weights. Formula (49) therefore supplies global weighted errors on the actual coefficient form domain by (9).

For the zero state let $A_{2,0}^2=\int u^2|\Omega_2|^2$. The stronger ground moment gives $\omega_0(aR)\le C_a A_{2,0}R^{-1/2}$. In this case (49) simplifies to

$$
\boxed{
\|\mathbf1_{\rho\ge R}\rho^{1/2}\mathcal E^G_0\xi\|
 +\|\mathbf1_{\rho\ge R}\rho^{3/2}
       \mathcal E^K_{0,\alpha}\xi\|
\le C_{\Omega_2}
 \left(R^{-1/2}\|\xi\|
       +R^{-3/2}\|\nabla_c\xi\|\right).
}
\tag{50}
$$

Thus the available second ground moment already gives a polynomial rate; the fourth moment is not needed for this row theorem once the critical bound (11) is kept. For a positive child point level the first-moment theorem supplies (49), with no asserted polynomial decay rate or bound uniform over all levels.

## Actual coefficient equation

First let a physical form vector satisfy

$$
Q_{3,\alpha}\psi=q\psi,
\qquad q\ne0,
\qquad \varepsilon=q^2.
\tag{51}
$$

The complete actual frame equation and its established bounds are

$$
(D_\alpha^0-K_\alpha)\eta=q\eta+e_\alpha,
\qquad
\|B^{3/2}e_{f,\alpha}\|
 +\|\eta_f\|+\|\nabla_c\eta_f\|
\le C_{R_0}(1+|q|)\|\psi\|.
\tag{52}
$$

The three-halves source in this formula is the full source, including fast-band, section, remainder, and geometric discarded-vector terms. No piece of $K\eta$ has already been assumed to have this weight.

The actual core couplings have compact center output. Both $G_{f,{m core}}$ and $K_{f,{m core},\alpha}$ contain a core factor or its derivative and therefore physical support $r\le2R_0$. Since extraction cannot increase the slow radius, their exterior output has $\rho\le2R_0$. Hence both required weighted core rows are bounded on arbitrary core $L^2$ input.

Let $\Delta=(I-F^*F)\psi$. The known weighted reconstruction estimate gives

$$
\|(R_0+r)^{1/2}\Delta\|
\le C_{R_0}(1+|q|)\|\psi\|,
\qquad
\eta-G\eta=F\Delta.
\tag{53}
$$

Set $v_\nu=J_{\nu,\oplus}^*\eta_f$. Projection preserves the center derivative and is legitimate on the product-charge domain, because $P_\nu$ commutes with the internal charges. Equations (48), (52), and the core row give the exact equation

$$
(M_{\nu,\alpha}-q)v_\nu=h_{\nu,\alpha},
$$

$$
h_{\nu,\alpha}
=J_{\nu,\oplus}^*e_{f,\alpha}
 +\mathcal E^K_{\nu,\alpha}\eta_f
 +J_{\nu,\oplus}^*K_{f,{m core},\alpha}\eta_{\rm core}.
\tag{54}
$$

Every term belongs to $L^2$ and has a finite three-halves center weight by (49), (52), and $\rho\le B$. Its weighted norm is bounded by $C_{\nu,R_0}(1+|q|)\|\psi\|$.

The free-frame defect is also controlled without a moment of $\eta_f$. Directly from (48) and (53),

$$
\begin{aligned}
(I-I_\nu I_\nu^*)v_\nu
={}&J_{\nu,\oplus}^*(\eta_f-G_{ff}\eta_f)
 +\mathcal E^G_\nu\eta_f,\\
\eta_f-G_{ff}\eta_f
={}&(F\Delta)_f+G_{f,{m core}}\eta_{\rm core}.
\end{aligned}
\tag{55}
$$

The right side has a first center moment. Weighted analysis controls $F\Delta$, the core row has compact center output, and (49) controls the actual Gram error. This is a compatibility argument on the analyzed coefficient, not a lower bound or inversion for the ambient Gram operator.

## Nonresonant propagation

Synthesize (54) by the exact free-frame map. Equation (47) yields

$$
(D_{\nu,\alpha}-q)I_\nu^*v_\nu
=I_\nu^*h_{\nu,\alpha}.
\tag{56}
$$

The synthesized coefficient is an actual $L^2$ solution. For $\nu\ne q^2$, the massive free division theorem gives

$$
\|\rho^{1/2}I_\nu^*v_\nu\|
\le C\left(1+\frac{\sqrt\nu+|q|}{\sqrt{|\nu-q^2|}}\right)
 \|\rho^{3/2}h_{\nu,\alpha}\|.
\tag{57}
$$

Reconstruction with the finite defect in (55) proves (2)--(3) under (51). A Hamiltonian eigenstate decomposes into the two physical charge eigenspaces by

$$
\psi_\pm=\tfrac12
 \left(\psi\pm\varepsilon^{-1/2}Q_{3,\alpha}\psi\right).
\tag{58}
$$

Apply the preceding argument to each and add. All analysis and projection maps are the same in the two equations.

To prove the physical statement after (4), use $B\le\rho+u$. Inserting the finite child eigenspace gives

$$
\|B^{1/2}J_{\nu,\oplus}v_\nu\|^2
\le\|\rho^{1/2}v_\nu\|^2
 +A_{1,\nu}^2\|v_\nu\|^2.
\tag{59}
$$

The fixed fast gate has $r^2=B^2+|t|^2$ and $|t|\le2$. The established weighted synthesis estimate therefore transfers (59) to $r^{1/2}\mathcal R_\nu\psi\in L^2$.

## Scope

The theorem controls the actual $SU(3)$ root coefficient projected onto any one actual finite-dimensional child point eigenspace distinct from the parent energy. In particular it controls the bound-child ground channel while allowing arbitrary excited-child and other-root-chart inputs in its equation. It supplies a physical fast-overlap comparison that the same-product scalar-frame theorem alone did not contain.

The nonmatching-cut argument is local to an output with one tightly grouped rank-two cluster. It works because the spectral-cut support cannot split that cluster there, and its failure region is next to the fixed output child state whose first moment is known. It is not a claim that arbitrary different binary trees have the same coordinates or that every terminal all-ground sector of the forest is closed. An all-singleton output can receive an internally excited stopped-core input, and this note does not estimate that reverse situation.

At $\nu=\varepsilon$, (56) is at a genuine child threshold and (57) is unavailable with the established three-halves source. A theorem requiring a five-halves source would need additional actual source estimates here. Nor does finite multiplicity at each child level supply summability of the constants in (49) over the entire child point spectrum. The internally continuous component and these remaining channels prevent concluding a full $SU(3)$ moment theorem, finite parent point multiplicity, or a large-rank answer to #70 from the present result.
