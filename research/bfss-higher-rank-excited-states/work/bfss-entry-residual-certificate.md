# BFSS entry residual certificate

Date: 2026-10-12. Status: a constructive a posteriori certificate for the actual finite matching matrix. Every error below is reduced to a local differential residual, a certified bounded-core gap, a boundary tail norm, or an explicit exterior inverse constant. No numerical certificate is evaluated here, and the new deduction awaits independent review. The geometry is the actual smooth invariant interface of the [finite core reduction](finite-core-radiation-matrix.md); it is not replaced by a spherical interface.

This note makes the entry formulas in [matching observability](matching-observability-obstruction.md#first-physical-matrix-element) quantitative. It complements the actual-row formulation in [BFSS boundary radiation rank](bfss-boundary-radiation-rank.md). Its output is a rigorous exclusion test at a specified energy and reducing sum, provided the finite computations and constants listed below are certified. It does not turn an approximate null vector into an exact embedded eigenfunction.

## Local operator and norm

On the bounded core $\Omega$ let

$$
H_D=-\tfrac12\Delta_D+V(X),\qquad
V=V_4I+V_F,\quad V_4\ge0,\quad
V_F(X)=\sum_{\mu=1}^{72}X_\mu Y_\mu.
\tag{1}
$$

The constant Hermitian fermion matrices $Y_\mu$ are fixed by the specified SU(3) Hamiltonian. Put $R_c=\sup_{X\in\Omega}|X|$. Coefficient bounds give explicit numbers

$$
v_F\ge\left(\sum_\mu\|Y_\mu\|^2\right)^{1/2},\qquad
c_-:=v_FR_c,\qquad
\|V\|_{L^\infty(\Omega)}\le c_+.
\tag{2}
$$

For example, a sum of absolute Clifford coefficients bounds each $\|Y_\mu\|$, because $\|\psi_\alpha^a\psi_\beta^b\|\le1/2$. The scalar quartic polynomial supplies the remaining part of $c_+$ by interval or coefficient bounds on $\Omega$. These bounds can be coarse; their validity, rather than their sharpness, is what is used.

Choose $\mu_0=c_-+1$ and define, also on unrestricted core $H^1$ functions,

$$
\|u\|_a^2=q_H[u]+\mu_0\|u\|^2
\ge\tfrac12\|\nabla u\|^2+\|u\|^2.
\tag{3}
$$

The real-energy form $q_E=q_H-E\langle\cdot,\cdot\rangle$ has continuity constant

$$
|q_E(v,u)|\le C_q\|v\|_a\|u\|_a,
\qquad C_q=1+E+\mu_0.
\tag{4}
$$

The same construction on a fixed exterior collar uses its local potential bound. No global upper bound on the BFSS potential is required.

## Certified core gap

If $\delta=\operatorname{dist}(E,\sigma(H_D))>0$ is certified and an approximate zero-trace solution has strong residual $r$, then its exact error satisfies

$$
\boxed{\begin{aligned}
\|e\|_2&\le\delta^{-1}\|r\|_2,\\
\|e\|_a&\le
\left[\delta^{-1}+(E+\mu_0)\delta^{-2}\right]^{1/2}\|r\|_2,\\
\|e\|_a&\le
\left[1+(E+\mu_0)/\delta\right]\|r\|_{a^*}.
\end{aligned}}
\tag{5}
$$

These are spectral-theorem bounds for $(H_D-E)^{-1}$, not quasi-optimality estimates that presume Galerkin stability. The antidual norm can itself be bounded locally: if $r=r_0-\nabla\cdot r_1$, then

$$
\|r\|_{a^*}\le
\left(\|r_0\|_2^2+2\|r_1\|_2^2\right)^{1/2}.
\tag{6}
$$

Smooth spectral trial functions give an ordinary $L^2$ residual. A piecewise trial must include its interelement flux jumps or use a certified equilibrated-flux representation; its Galerkin coefficient residual alone is not (6).

A complete list of verified Dirichlet eigenvalue enclosures and a verified lower bound on the omitted spectrum can supply $\delta$. Ritz upper bounds alone cannot do so. There is also a direct finite Schur construction using only a kinetic cutoff and the actual polynomial potential.

Let $P$ be the spectral projection onto finitely many eigenfunctions of the Dirichlet kinetic operator $K_D=-\Delta_D/2$ on this same $\Omega$, restricted to the specified physical symmetry space. Suppose its omitted kinetic spectrum is at least $K_{\rm cut}$. For $Q=1-P$,

$$
C_Q=Q(H_D-E)Q\ge gQ,
\qquad g=K_{\rm cut}-c_--E>0.
\tag{7}
$$

Define the finite matrix and coupling

$$
B_c=P(H_D-E)P,\qquad L=QVP.
\tag{8}
$$

The exact core Schur matrix obeys the computable enclosure

$$
\boxed{\quad
B_c-g^{-1}L^*L\ \le\ S_c:=B_c-L^*C_Q^{-1}L\ \le\ B_c,
\qquad L^*L=PV^2P-(PVP)^2.
\quad}
\tag{9}
$$

The matrices on the right require finitely many integrals of the actual potential and its square. On the actual smooth core the kinetic eigenfunctions are not generally polynomials; their approximation and integration errors must be enclosed. If each ordered eigenvalue interval

$$
\left[\lambda_j(B_c-g^{-1}L^*L),\lambda_j(B_c)\right]
\tag{10}
$$

excludes zero, let $s_c>0$ be the smallest certified distance of these intervals from zero. Block factorization gives

$$
\|(H_D-E)^{-1}\|
\le(1+\|L\|/g)^2\max\{s_c^{-1},g^{-1}\}.
\tag{11}
$$

The reciprocal of the right side is an admissible $\delta$ in (5). Certified matrix integration errors enlarge (10), rather than being ignored.

Kinetic eigenvalue lower enclosures can come from verified elliptic computation or domain monotonicity using an enclosing ball. Any multiplicity count must include the fermion and symmetry multiplicities. A conforming approximation $W$ to the first kinetic spectral subspace can be used if a subspace error $\|P-P_W\|\le\eta<1$ is certified. For $u\perp W$, positivity of $K_D$ gives the weaker but explicit tail bound

$$
q_K[u]\ge(1-\eta^2)K_{\rm cut}\|u\|^2.
\tag{12}
$$

Such a subspace error requires residual bounds, an outside spectral gap, and a verified count of the enclosed modes. An incomplete Ritz list does not establish it. With an arbitrary conforming $W$, replace $L$ in (8) by $Q(H_D-E)W$; its norm and Gram matrix are then differential-residual integrals. Equations (7)--(11) remain valid when their tail lower bound is certified.

## Pole-safe augmentation

At or near a core pole, there is no need to divide by a small enclosed eigenvalue. Retain an entire finite conforming zero-trace space $W:\mathbb C^d\to H_0^1(\Omega)$, orthonormal in $L^2$, and certify

$$
Q(H_D-E)Q\ge gQ>0,\qquad Q=1-WW^*.
\tag{13}
$$

The kinetic-cutoff construction above is one way to achieve this. Choose a boundary extension $e_b$ orthogonal to $W$. For coordinates $z=(b,a)$, put

$$
v_z=e_b+Wa,\qquad
u_z=v_z-C_Q^{-1}Q(H_3-E)v_z.
\tag{14}
$$

The interior effective form is exactly

$$
F_{{\rm int},E}(z',z)
=q_E(v_{z'},v_z)
-\langle Q(H_3-E)v_{z'},C_Q^{-1}Q(H_3-E)v_z\rangle.
\tag{15}
$$

It retains the entire finite core block and every interior Dirichlet pole. The finite $a$-equation is part of matching. This is an exact augmentation of the actual operator, even when $W$ is a specified trial space rather than an exact eigenspace. It changes the auxiliary matrix dimension, not its physical kernel. If $W$ is the exact pole space, this recovers the usual pole augmentation; away from its singularities an invertible retained core block may subsequently be eliminated.

An approximate interior field $\widetilde u_z$ is chosen with the exact trace $b$ and exact coordinate $W^*\widetilde u_z=a$. Its relevant local residual is

$$
r_z^{\rm int}=Q(H_3-E)\widetilde u_z.
\tag{16}
$$

Equations (5) hold with $\delta=g$ on the complementary space. In particular the energy error $e_z^{\rm int}$ is bounded directly by this residual. No unknown pole eigenfunction must be inserted into the computation. An approximately imposed trace or coordinate constraint must first be corrected by a controlled extension; its correction norm is added to the residual bound.

## Exterior error

Fix a weight $1<s<5/4$ and the actual exterior inverse from [global exterior Feshbach reduction](global-exterior-feshbach.md). Write explicit certified constants as

$$
\|\mathscr R_{\rm ext}^+\rho\|_{a,\rm collar}
\le C_{\rm loc}\|\rho\|_{Y_s^{\rm phys}},
\qquad
\|\mathcal A_{\rm flux}\mathscr R_{\rm ext}^+\rho\|
\le C_{\rm amp}\|\rho\|_{Y_s^{\rm phys}}.
\tag{17}
$$

The second map includes the $\sqrt{k_a/2}$ normalization. A suitable physical source norm is the sum of the radially weighted complementary form-antidual norm $\|\widetilde r^sQ_{\rm c}\rho\|_{\mathcal D_{\rm c}^*}$ and the retained source norm $\|\mathcal I^*\rho\|_{Y_s}$. The full inverse formula and its weighted coupling estimates supply (17) for this norm, including the massive complement. Compact-source norms can be bounded by local $L^2$ or flux residuals as in (6). For an approximate outgoing field with exact trace $b$, its full differential residual is

$$
\rho_b^{\rm ext}=(H_3-E)\widetilde u_b^{\rm ext}.
$$

If this residual belongs to the stated source space and the approximation belongs to the correct outgoing class, uniqueness gives the actual error bounds

$$
e_b^{\rm ext}\le C_{\rm loc}\|\rho_b^{\rm ext}\|_{Y_s^{\rm phys}},
\qquad
e_b^{\rm amp}\le C_{\rm amp}\|\rho_b^{\rm ext}\|_{Y_s^{\rm phys}}.
\tag{18}
$$

Alternatively the known channel contraction $\mathcal K=G_0^+V_E$, $\|\mathcal K\|\le\theta<1$, certifies a computed retained vector through

$$
\|w-\widetilde w\|_{X_{-s}}
\le\frac{\|(I+\mathcal K)\widetilde w-g\|_{X_{-s}}}{1-\theta}.
\tag{19}
$$

For $N$ exact Neumann terms the numerator is at most $\theta^N\|g\|$. Errors in operator applications and complementary reconstruction must be included in that numerator and the physical reconstruction bound. The exterior field can therefore be enclosed either by a full physical residual or by an enclosed Neumann residual; a truncated formal expansion without its remainder is insufficient.

An approximate internal eigenfunction or wave number cannot simply be used to infinity and called a small compact residual: its error can leave a nondecaying outgoing source outside $Y_s^{\rm phys}$. The tail must use the exact channel data with certified enclosures, or an error treatment compatible with (17)--(19). This is a specific remaining computational input, not an error controlled merely by local quadrature.

## Boundary functional error

Let $\mathcal B=H^{1/2}(\Sigma)$ with norm $\|b\|_{\mathcal B}=\|B_\Sigma^{1/2}b\|_2$, where $B_\Sigma=(1-\Delta_\Sigma)^{1/2}$. Fix bounded interior and compact exterior trace extensions. Let $C_{\rm base}$ bound $(b,a)\mapsto e_b+Wa$ in the core energy norm, and let $C_{\rm ext,base}$ bound the exterior collar extension in its local energy norm. These are geometric extension constants and finitely many norms of the retained $W$ vectors.

The exact augmented boundary output of $z=(b,a)$ can be evaluated against $z'=(c,d)$ as

$$
\langle z',\widehat M_Ez\rangle
=q_{{\rm int},E}(e_c+Wd,u_z)
+q_{{\rm ext},E}(e_c^{\rm ext},u_b^{\rm ext}).
\tag{20}
$$

The exterior test is compact, so every integral is local. Replacing the two exact fields by their approximations defines a computable functional $\widetilde\ell_z$. Equations (4), (5), and (18) imply

$$
\boxed{\quad
\|\widehat M_Ez-\widetilde\ell_z\|_{\rm dual}
\le C_qC_{\rm base}e_z^{\rm int}
+C_{q,\rm collar}C_{\rm ext,base}e_b^{\rm ext}
=:\epsilon_z.
\quad}
\tag{21}
$$

Validated integration errors are added separately to the finite rows being computed and to the high-residual norm below. Formula (20) avoids estimating a normal derivative from an uncontrolled pointwise numerical derivative.

For the infinite high boundary residual, a useful computable representation follows by integration by parts in the approximate fields. If $\widetilde g_z$ is their summed conormal mismatch, then the boundary part of $\widetilde\ell_z$ is

$$
\langle c,\widetilde g_z\rangle
+\langle e_c,r_z^{\rm int}\rangle
+\langle e_c^{\rm ext},\rho_b^{\rm ext}\rangle.
\tag{22}
$$

The interior extension is orthogonal to $W$, which is why only (16) occurs. The last two terms have dual norms bounded by the corresponding extension constants times the local residual norms. Thus an approximate conormal is usable when these volume residual terms are retained.

The infinite conormal tail can be bounded without computing every boundary mode. If $Q_L=\mathbf1_{(L,\infty)}(B_\Sigma)$ and coefficients up to $K>L$ are computed, then

$$
\|Q_L\widetilde g_z\|_{\mathcal B^*}^2
\le\sum_{L<b_j\le K}\frac{|\langle\varphi_j,\widetilde g_z\rangle|^2}{b_j}
+K^{-1}\|\widetilde g_z\|_{L^2(\Sigma)}^2.
\tag{23}
$$

Here $B_\Sigma\varphi_j=b_j\varphi_j$. Higher verified boundary regularity improves the final factor to $K^{-2t-1}\|B_\Sigma^t\widetilde g_z\|_2^2$. For smooth basis functions the required boundary integrals and derivatives are explicit local expressions. The norm of the full conormal on the last term is conservative and avoids any unverified tail cancellation.

## Exact high-boundary correction

Choose a cutoff $L$ with a certified high-block coercivity bound

$$
\operatorname{Re}\langle q,D_Eq\rangle\ge c_D\|q\|_{\mathcal B}^2,
\qquad D_E=Q_L\widehat M_EQ_L,
\qquad c_D>0.
\tag{24}
$$

This is the quantitative version of the already established high-boundary estimate. A numerical certificate must state $L$ and $c_D$, not only cite a sufficiently large cutoff. One can obtain it from a verified order-zero comparison constant $C_0$ in the two conormal maps and the free geometric comparison: $c_D\ge1-C_0/L$. The needed comparison constants reduce to local collar elliptic/trace bounds, the polynomial potential bounds, the core inverse bound (5) or (13), and (17). For example, subtracting a cutoff free harmonic Poisson field leaves a zero-trace correction with a computable $L^2$ source; its conormal is bounded by local Dirichlet $H^2$ regularity and the stated inverse constants. Finite retained-core terms add finite-rank smooth bounds. This also records which geometric constants must be quantified if they have not yet been evaluated.

Normalize the retained finite coordinates with their inherited boundary/retained-core norm. For the $i$th unit coordinate $x_i$, choose a finite approximate high lift $\widetilde z_i=x_i+\widetilde q_i$. Form its approximate interior/exterior fields and (20). Let $h_i$ be a certified bound for $\|Q_L\widetilde\ell_i\|_{\mathcal B^*}$, using (22)--(23), with integration errors included. Then the exact lift satisfies

$$
\boxed{\quad
\|\mathcal L_Ex_i-\widetilde z_i\|_{\mathcal B}
\le d_i:=\frac{h_i+\epsilon_i}{c_D}.
\quad}
\tag{25}
$$

This bound controls the omitted infinite high boundary response. Solving only a finite high block without (23)--(25) would not be an exact Schur certificate.

An explicit global bound $K_{\widehat M}$ for the augmented boundary form follows from the same data. For example, with $\kappa=1+(E+\mu_0)/\delta$ or $1+(E+\mu_0)/g$,

$$
K_{\rm int}\le C_qC_{\rm base}^2(1+\kappa C_q).
\tag{26}
$$

If the exterior extension source has norm at most $C_{\rm src}\|b\|_{\mathcal B}$, then

$$
K_{\rm ext}\le
C_{q,\rm collar}C_{\rm ext,base}
(C_{\rm ext,base}+C_{\rm loc}C_{\rm src}),
\qquad K_{\widehat M}\le K_{\rm int}+K_{\rm ext}.
\tag{27}
$$

The source constant is computed from the fixed compact extension, its derivatives, the collar potential bound, and the chosen weighted norms. The optical identity also gives $\|T_{\partial,E}\|\le\sqrt{K_{\rm ext}}$.

## Finite certificate

Set the numerical matching column to the low part of $\widetilde\ell_i$, and obtain its radiation column from the outgoing amplitudes of the approximate exterior field. Denote these matrices by $\widetilde M$ and $\widetilde T$. With certified finite-row integration errors $\eta_i$ and amplitude errors $\eta_i^{\rm amp}$ added, (21), (25), and (27) give

$$
\boxed{\begin{aligned}
\|M-\widetilde M\|&\le\epsilon_M,
&\epsilon_M^2&=\sum_i
(\epsilon_i+K_{\widehat M}d_i+\eta_i)^2,\\
\|T-\widetilde T\|&\le\epsilon_T,
&\epsilon_T^2&=\sum_i
(e_i^{\rm amp}+\sqrt{K_{\rm ext}}d_i+\eta_i^{\rm amp})^2.
\end{aligned}}
\tag{28}
$$

These column bounds imply operator-norm bounds without assuming statistical independence of errors. Put $\widetilde A=(\widetilde M+\widetilde M^*)/2$; then $\|A-\widetilde A\|\le\epsilon_M$.

Choose any fixed $\rho>0$. If an interval, rational, or otherwise verified finite calculation proves

$$
\widetilde A^2+\rho^2\widetilde T^*\widetilde T\ge\gamma I,
\qquad
\boxed{\ \sqrt\gamma>
\sqrt{\epsilon_M^2+\rho^2\epsilon_T^2},\ }
\tag{29}
$$

then the actual stacked map $(A,\rho T)^{\mathsf T}$ is injective. Therefore

$$
\boxed{\ker(H_3|_{\mathscr M}-E)=0.}
\tag{30}
$$

A verified positive Cholesky or $LDL^*$ test for the shifted finite Gram matrix can establish the first inequality. A floating-point singular value without an enclosure does not. The reduced radiation-free mixing test from the companion note can replace this full Gram test if its subspace and block errors are also enclosed. Equation (29) is now an executable error budget: its tolerances are determined by the actual differential residuals, omitted-spectrum bounds, boundary tail, and exterior remainder above.

## Basis and computational scope

A conforming local basis can use a fixed smooth boundary-defining factor times polynomial gauge covariants with fermion coefficients. Gauge invariance can be imposed by exact contraction with SU(3) invariant tensors or exact finite-degree representation projection; the desired ordinary Spin(9) sum and conjugation sign are then retained. The basis must include combined boson/fermion invariants, not only scalar trace polynomials times constant singlets. The polynomial BFSS operator acts explicitly on every such function. Its strong residual includes the resulting higher polynomial degrees and derivatives of the boundary factor; no finite polynomial closure is assumed.

For polynomial data on simple integration domains, moments can be exact. On the actual smooth interface, interval quadrature, verified geometric bounds, and basis-approximation errors are needed. Monte Carlo error bars do not supply the deterministic bounds in (5), (23), or (28). Conforming polynomial spaces can be used for the Poisson solves even when a separate verified kinetic spectral calculation supplies the complement gap.

The main size limit is substantial: the SU(3) core has 72 bosonic coordinates and the specified fermion space has dimension $2^{64}$, or $2^{63}$ in one parity. Sparse creation/annihilation operations and symmetry reduction can avoid materializing the full fermion matrix, but an arbitrary finite occupation truncation is not invariant under the Yukawa term; its leakage must appear in the residual. A practical computation should first target a small collection of symmetry-adapted columns and use the residual budget to decide whether expansion is useful. The complete positivity certificate still requires control of the whole finite matching space, or a separately certified reduction of it.

No gap, inverse constant, boundary cutoff, or Gram lower bound has been numerically supplied by this note. The new result is the explicit chain from local BFSS data to a certified error in the actual finite matrix, including every core pole and the infinite high boundary response. Failure of (29) means only that this particular certificate is inconclusive.
