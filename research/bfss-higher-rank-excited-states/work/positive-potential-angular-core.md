# Positive-potential angular core

Date: 2026-10-12. Status: new regularization, smooth-symbol, supported-form, and localization derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. The first result extends the anisotropic core estimate through radius $k^{2/3}$ on every fixed normalized noncommuting configuration shape. A color-independent corollary covers every Gram shape of rank at least three, including unequal active radii and arbitrary further collapse. The later [global core](#global-core-with-a-separated-largest-row) removes the shape restriction through radius $k^{7/12}$ when the fourth angular row is positive and the largest row has a fixed scaled gap. It does not decide positive point spectrum.

## Result

Let $\nu=(\nu_1,\nu_2,\nu_3,\nu_4)$ be an integral dominant orbital SO(9) type and put $n=\nu_1>0$. For the ordered spatial Gram eigenvalues of $X\in\mathbb R^{9\times8}$ write

$$
q_1\ge\cdots\ge q_8\ge0,\qquad q_9=0,\qquad Q=\rho^2=\sum_{i=1}^8q_i.
$$

The actual SU(3) quartic potential satisfies the established color-invariant lower bound

$$
V_4(X)\ge B(q):=\frac{Q^2}{4}-\frac12\sum_{i=1}^8q_i^2
+\frac14(2q_1-Q)_+^2.
\tag{1}
$$

For any fixed $0<b\le1/4$, define

$$
L_b=\frac2{\sqrt b},\qquad
\epsilon_b=\frac1{704L_b^3}=\frac{b^{3/2}}{5632},\qquad
N_b=\frac{249744}{\epsilon_b}.
\tag{2}
$$

If $n\ge N_b$, the actual bosonic quadratic form on type $\nu$, supported where $V_4(X)\ge bQ^2$, obeys

$$
\boxed{
T+V_4\ge F(\nu_2,\nu_3,\nu_4)+\frac{n^2}{44Q}.
}
\tag{3}
$$

The large constants are convenient proof constants, not expected onset scales. The condition is explicitly $n\ge Cb^{-3/2}$. There is no lower bound on any individual positive Gram eigenvalue, no restriction on ratios of active radii, and no restriction on the fourth angular row. Since $V_4\ge B$, the stronger hypothesis $B(q)\ge bQ^2$ gives a color-independent Gram corollary. In particular, (3) holds uniformly on a sufficiently small fixed neighborhood of every normalized Gram shape of rank at least three, once $n$ is sufficiently large for that neighborhood. The actual potential formulation additionally treats rank-two noncommuting configurations.

The estimate is an actual positive supported-form inequality. No negative multiplier divergent at Gram collapse appears in its conclusion.

## Geometry of the scalar potential

The formula (1), its SU(3) color origin, and its coordinatewise monotonicity were proved in [full-classical-obstruction.md](full-classical-obstruction.md#coordinate-reduction). They are used here, rather than an assumption of an arbitrary coercive quartic potential.

A useful quantitative characterization is

$$
\boxed{
B(q)\ge q_2q_3-\frac{q_3^2}{4}\ge\frac34q_2q_3\ge\frac34q_3^2.
}
\tag{4}
$$

Indeed, decrease $q_1$ to $q_2$ and delete $q_4,\ldots,q_8$. Monotonicity decreases $B$. Since $q_2\ge q_3$, the remaining tuple $(q_2,q_2,q_3)$ lies in the balanced branch of (1), whose value is the first expression in (4). Conversely, direct substitution shows $B(q_1,q_2,0,\ldots,0)=0$. Therefore

$$
B(q)=0\quad\Longleftrightarrow\quad q_3=0.
\tag{5}
$$

This is an assertion about the lower potential $B$. The physical quartic potential can remain positive at a rank-two Gram coordinate; (3) still applies there when its normalized value stays positive. Since $V_4$ is a sum of squared commutator norms, $V_4=0$ precisely when all $X_i$ commute. Simultaneous diagonalization then puts the color span in the two-dimensional Cartan algebra of SU(3), so a commuting configuration has Gram rank at most two. The converse does not hold.

On the normalized compact simplex $Q=1$, the positive-$B$ sets exhaust its complement of rank at most two. Formula (4) also gives the explicit sufficient condition

$$
q_3/Q\ge\eta>0\quad\Longrightarrow\quad B(q)/Q^2\ge3\eta^2/4.
\tag{6}
$$

## Regularized Gram comparison

Initially work at a full-rank Gram fiber with $q_8>0$. For $0<\epsilon\le1/8$, increase all eight potentially nonzero eigenvalues by the same amount:

$$
q_i'=q_i+\epsilon Q\quad(1\le i\le8),\qquad q_9'=0,
\qquad Q'=(1+8\epsilon)Q.
\tag{7}
$$

The finite-dimensional angular operators satisfy

$$
A(q):=\sum_{i<j}\frac{J_{ij}^2}{q_i+q_j}\ge A(q').
\tag{8}
$$

This is termwise operator order and uses no commutation among the summands. The orbit-gradient inequality gives $T\ge A(q)/2$ on the multiplicity fiber. Apply the existing [coadjoint angular comparison](anisotropic-angular-quantization.md#result) to $A(q')$:

$$
\frac12A(q')\ge\frac12m_\nu(q')-129n\mathcal W(q'),
\qquad
\mathcal W(q')=\sum_{i<j}\frac1{q_i'+q_j'}.
\tag{9}
$$

There are twenty-eight edges among the first eight indices and eight edges to index nine. Consequently

$$
\mathcal W(q')\le\frac{28}{2\epsilon Q}+\frac8{\epsilon Q}
=\frac{22}{\epsilon Q}.
\tag{10}
$$

The [same-coordinate classical radius proof](classical-radius-gap.md#scalar-comparison) uses the scalar potential $B$ throughout its nuclear-majorization and exchange-concavity reduction. It therefore gives, at the auxiliary Gram tuple itself,

$$
\frac12m_\nu(q')+B(q')\ge F(\nu_2,\nu_3,\nu_4)+\frac{n^2}{11Q'}.
\tag{11}
$$

This does not infer a lower bound with $B$ from a lower bound with the larger physical potential. One can realize each skew matrix in the coadjoint minimization by the momentum formula in [anisotropic-angular-quantization.md](anisotropic-angular-quantization.md#actual-coordinate-comparison), and then apply the scalar proof directly.

For any nonnegative tuple of total mass $R$, every first derivative of $B$ is between zero and $R/2$. On the balanced branch it is $R/2-q_i$. On a dominant branch, the derivative of the dominant coordinate is zero and each other derivative is the sum of the remaining nondominant coordinates, at most $R/2$. The derivatives agree at the interface. Integrating along (7) therefore gives

$$
0\le B(q')-B(q)\le4\epsilon QQ'
\le8\epsilon Q^2.
\tag{12}
$$

Combining (8)--(12) with $V_4\ge B(q)$ proves the regularized comparison

$$
\boxed{
T+V_4\ge F(\nu_2,\nu_3,\nu_4)
+\frac{n^2}{22Q}
-\frac{2838n}{\epsilon Q}-8\epsilon Q^2.
}
\tag{13}
$$

The regularization has replaced the singular trace-weight error by a finite inverse-radius error and a potential error. The latter can be absorbed at moderate radius, while positivity of the original potential handles the larger radius.

## Radius split

The internal threshold function is coordinatewise nondecreasing and homogeneous of degree $4/3$. Its equal-charge value gives the simple bound

$$
F(\nu_2,\nu_3,\nu_4)\le F(n,n,n)
=\frac9{2^{4/3}}n^{4/3}<4n^{4/3}.
\tag{14}
$$

In the region $Q\le L_bn^{2/3}$, choose $\epsilon=\epsilon_b$ from (2). Then

$$
8\epsilon_b Q^2\le8\epsilon_bL_b^3\frac{n^2}{Q}
=\frac{n^2}{88Q}.
\tag{15}
$$

For $n\ge N_b$, the other error in (13) also satisfies

$$
\frac{2838n}{\epsilon_bQ}\le\frac{n^2}{88Q}.
\tag{16}
$$

The two errors subtract $1/44$ from the original coefficient $1/22$, proving (3) in this region.

In the complementary region $Q\ge L_bn^{2/3}$, the actual-potential shape hypothesis gives

$$
V_4\ge bQ^2\ge bL_b^2n^{4/3}=4n^{4/3}\ge F.
\tag{17}
$$

The universal angular estimate, using $q_i+q_j\le Q$, is

$$
T\ge\frac{\mathcal C_9(\nu)}{2Q}\ge\frac{n^2}{2Q}.
\tag{18}
$$

Equations (17)--(18) are stronger than (3). This radius split is a pointwise comparison of the fiber lower bounds. It introduces no radial partition of unity and hence no additional localization error.

## Form and total type

Every comparison is spatially invariant. The auxiliary tuple $q'$ is used only in a finite-dimensional angular inequality; no coordinate change, differentiation of an eigenframe, or change of the physical potential is performed.

Integrate the positive bound (3) over full-rank Gram fibers. Their complement is a set of ambient measure zero. The final lower multiplier is nonnegative and independent of the smallest Gram eigenvalues, so kinetic-form approximation and Fatou's lemma give the supported closed-form statement through Gram collapse. Cutoffs at $Q=0$ may be removed with the integrability supplied by (18).

For ordinary or exact positive-superspin labels $\lambda^{(k)}$ with $\lambda^{(k)}/k$ in a compact dominant set and $\lambda^{(k)}_3/k\ge a>0$, the finite fermion representation shifts orbital highest weights by a fixed bounded amount. The [local Lipschitz estimate for $F$](anisotropic-angular-quantization.md#total-angular-type), including its one-sided zero-third-internal-row boundary, then gives on $B(q)\ge bQ^2$

$$
\boxed{
H_3\ge F(\lambda^{(k)}_2,\lambda^{(k)}_3,\lambda^{(k)}_4)
-C_bk^{1/3}+\frac{c k^2}{\rho^2}-B_3\rho
}
\tag{19}
$$

for all sufficiently large $k$. Here the supported region can be the larger set $V_4(X)\ge bQ^2$; the positive-$B$ cone is only a sufficient Gram condition. The scalar $c>0$ can be chosen from the compact angular set. Constants and the onset of large $k$ may depend on $b$. Exact superspin uses its fixed ordinary tensor-factor shift as well. Spatially invariant multiplication preserves the finite sum of ordinary types needed in the proof; preservation of exact superspin is unnecessary.

## Conditional localization

Assume a normalized actual eigenfunction in one of these sectors satisfies

$$
E_k\le F(\lambda^{(k)}_2,\lambda^{(k)}_3,\lambda^{(k)}_4)+C_Ek^{1/3}.
\tag{20}
$$

This is an explicit energy hypothesis. An arbitrary anisotropic threshold upper remainder is not assumed proved here.

Fix $b>0$ and choose $c_0>0$ sufficiently small. On the outer region

$$
V_4(X)/Q^2\ge b,\qquad \rho\le c_0k^{2/3},
$$

(19)--(20) imply

$$
q_3[v]-E_k\|v\|^2\ge c_1k^2\int\rho^{-2}|v|^2.
\tag{21}
$$

Indeed $B_3\rho$ is absorbed because $\rho^3\le c_0^3k^2$, and the smallest retained radius barrier has order $k^{2/3}$, exceeding the $O(k^{1/3})$ energy error.

The shape function $\beta(X)=V_4(X)/Q(X)^2$ is smooth away from $X=0$. Since $V_4$ is a fixed quartic polynomial, $|\nabla V_4|\le C Q^{3/2}$, $V_4\le C Q^2$, and $|\nabla Q|=2\sqrt Q$ imply

$$
|\nabla\beta|^2\le C/Q.
\tag{22}
$$

For every fixed number of steps, nested shape and radius cutoffs between $\beta\ge2b$, $\rho\le(c_0/2)k^{2/3}$ and the outer region satisfy

$$
|\nabla\chi_j|^2\le C_{b,N}\rho^{-2}\chi_{j+1}^2.
\tag{23}
$$

The exact localized eigenfunction identity and (21) give

$$
\int\rho^{-2}|\chi_j\psi_k|^2
\le\frac{C_{b,N}}{k^2}\int\rho^{-2}|\chi_{j+1}\psi_k|^2.
\tag{24}
$$

The initial weighted norm is polynomially bounded by (18), the eigenfunction identity with an outer radial cutoff, $V_4\ge0$, and $V_F\ge-B_3\rho$. Specifically it is $O(k^{-2/3})$ in a ball of radius $O(k^{2/3})$. Iteration through any fixed number of layers proves

$$
\boxed{
\left\|\mathbf1_{\{\rho\le(c_0/2)k^{2/3},\;V_4(X)/Q^2\ge2b\}}\psi_k\right\|
=O(k^{-\infty}).
}
\tag{25}
$$

Thus every fixed positive-potential cone is excluded from the core for the eigenfunction sequence in (20). On the normalized sphere $Q=1$, the zero locus of $V_4$ is precisely the commuting variety. Compactness gives a positive minimum of $V_4$ on the complement of any fixed neighborhood of that variety. Possible mass in the core must therefore approach normalized commuting configurations. By (6), the same conclusion in particular excludes every fixed region $q_3/Q\ge\eta>0$, after choosing $b$ small enough. This treats unequal rank-three and rank-four strata, without restricting the fourth angular row.

## Lower-rank penalty and remaining limitation

There is a useful exact complementary angular penalty, although it does not close the argument. Let $C_7$ be the Casimir of SO(7) on indices $3,\ldots,9$. The adjacent orthogonal branching rules used in [sector-extension.md](sector-extension.md) and [regular-singleton-occupation.md](regular-singleton-occupation.md) give

$$
\boxed{
C_7\ge\nu_3(\nu_3+5)+\nu_4(\nu_4+3).
}
\tag{26}
$$

In detail, SO(9) to SO(8) highest weights interlace as

$$
\nu_1\ge\mu_1\ge\nu_2\ge\mu_2\ge\nu_3\ge\mu_3\ge\nu_4\ge|\mu_4|,
$$

and SO(8) to SO(7) interlacing gives $\mu_1\ge\tau_1\ge\mu_2\ge\tau_2\ge\mu_3\ge\tau_3\ge|\mu_4|$. Hence $\tau_1\ge\nu_3$, $\tau_2\ge\nu_4$, and $\tau_3\ge0$. The SO(7) Casimir is $\tau_1(\tau_1+5)+\tau_2(\tau_2+3)+\tau_3(\tau_3+1)$. The minimum in (26) is attained by the chain $\mu=(\nu_2,\nu_3,\nu_4,0)$ and $\tau=(\nu_3,\nu_4,0)$.

Since each denominator within these seven indices is at most $2q_3$, positivity yields

$$
T\ge\frac{\nu_3(\nu_3+5)+\nu_4(\nu_4+3)}{4q_3}.
\tag{27}
$$

Thus a high third row suppresses collapse at fixed physical radius. But (27) does not supply the sharp full coefficient $F$ when physical radius and shape degenerate together. For example, a separating configuration at the edge of the core can have $q_1\asymp k^{4/3}$ and $q_2,q_3\asymp k^{2/3}$. Then $B/Q^2\asymp k^{-4/3}$, outside every fixed positive-$B$ cone; the penalty (27) is merely of the threshold order $k^{4/3}$. Its coefficient need not dominate $F$.

The explicit constants in (2) permit a varying $b$ only when $b\gtrsim n^{-2/3}$, still too large for that separated geometry. In the physical SU(2)+1 channel the actual $V_4/Q^2$ can have the same $k^{-4/3}$ scale, so replacing $B$ by $V_4$ does not eliminate this example. Consequently (3) and (27) together do not prove a global anisotropic core or nonbinding theorem. The new reduction is that fixed unequal-radius or rank-three/four Gram collapse is no longer itself an obstruction: the unresolved all-shape region approaches the normalized commuting variety, necessarily of Gram rank at most two, with simultaneous scale separation.

## Global core with a separated largest row

There is a second improvement that removes the shape restriction at a smaller, still useful radius. It uses smoothness of the classical threshold as a function of the angular matrix. Let $h=k^{-1}$, $X=k^{1/3}x$, and let $H_h=k^{-4/3}H_3$ be the unitarily rescaled physical Hamiltonian. Fix a compact set of scaled ordinary highest weights

$$
\nu=h\lambda,\qquad
\nu_1\le M,\qquad \nu_4\ge a>0,\qquad \nu_1-\nu_2\ge a>0.
\tag{28}
$$

There is $\epsilon>0$, depending only on $a,M$, such that for all sufficiently small $h$, every normalized vector of ordinary type $\lambda$ supported in $|x|\le R$, with $1\le R\le\epsilon h^{-1/4}$, satisfies

$$
\boxed{
\langle H_h\rangle\ge F(\nu_2,\nu_3,\nu_4)+\frac{\nu_1^2}{176R^2}.
}
\tag{29}
$$

There is no configuration-shape condition in (29). Equivalently, for every physical ball radius $\mathcal R$ with $k^{1/3}\le\mathcal R\le\epsilon k^{7/12}$,

$$
\boxed{
q_3[u]\ge\left[F(\lambda_2,\lambda_3,\lambda_4)
+\frac{\lambda_1^2}{176\mathcal R^2}\right]\|u\|^2,
\qquad \operatorname{supp}u\subset\{|X|\le\mathcal R\}.
}
\tag{30}
$$

The condition on the largest-row gap is substantive. Ties among the three lower rows are allowed. Fixed fermion shifts also give the corresponding superspin supported estimate after an $O(k^{1/3})$ threshold correction, but no assertion that radial multiplication preserves exact superspin is needed or made.

### Smooth scalar value

For positive charges $w=(w_1,w_2,w_3)$, put $r_i=e^{z_i}$. The defining objective for $F$ becomes

$$
\Phi(w,z)=\frac12\sum_iw_i^2e^{-z_i}+\sum_{i<j}e^{z_i+z_j}.
\tag{31}
$$

Its Hessian in $z$ is positive definite: the kinetic terms already contribute a strictly positive diagonal matrix. Its sublevel sets are compact. Indeed, the kinetic terms bound each $r_i$ below, and the pair products then bound each $r_i$ above. Thus it has one minimizer, analytic in $w$ by the implicit function theorem. The value $F$ is analytic and symmetric on the positive octant.

To retain smoothness when lower charges coincide, an elementary matrix argument is useful. For positive Hermitian $3\times3$ matrices $A,R$, define

$$
\phi(A,R)=\frac12\operatorname{Tr}(AR^{-1})
+\frac12\bigl[(\operatorname{Tr}R)^2-\operatorname{Tr}(R^2)\bigr].
\tag{32}
$$

At $A_0=\operatorname{diag}(w_i^2)$, the scalar minimizing matrix $R_0=\operatorname{diag}(r_i)$ is a critical point because

$$
w_i^2=2r_i^2(r_j+r_l).
\tag{33}
$$

The Hessian in the matrix variable $R$ is positive definite there. In diagonal directions this follows from the positive Hessian of (31), since the first derivative vanishes. For each off-diagonal Hermitian entry $K_{ij}$, its coefficient in $D_R^2\phi[K,K]$ is

$$
2+2r_l(r_i^{-1}+r_j^{-1})>0,
\tag{34}
$$

where $l$ is the remaining index. Diagonal and distinct off-diagonal directions do not mix. The matrix implicit function theorem therefore supplies an analytic critical matrix and critical value near $A_0$.

Diagonalizing a nearby $A$ gives a critical matrix by applying the unique scalar minimizer to its eigenvalues. This matrix converges to $R_0$, including at a repeated eigenvalue, because symmetry and uniqueness force equal minimizing radii for equal charges. Hence the local critical value is exactly $F(\sqrt{\operatorname{eig}A})$. This proves its matrix analyticity without excluding lower-charge coincidences.

### Smooth angular value

Let $c$ be the Cartan skew matrix with nonnegative skew singular values $\nu$. For a real skew matrix $L$, define

$$
G(L)=F(s_2(L),s_3(L),s_4(L)).
\tag{35}
$$

Under (28), the three lower positive eigenvalues of $iL$ near $ic$ are separated both from zero and from the largest positive eigenvalue. Their Riesz spectral projection, and a locally chosen orthonormal frame for its range, are analytic functions of the real entries of $L$. The square of the compressed Hermitian matrix is positive definite. Apply (32)--(34) to this square to prove that $G$ is analytic near $c$, including ties among $\nu_2,\nu_3,\nu_4$.

Compactness of (28) gives a uniform radius $r>0$ and a uniform Hessian bound. Taylor's theorem gives a quadratic lower support for $|L-c|\le r$. Since $G\ge0$, increasing its constant gives the global inequality

$$
\boxed{
G(L)\ge G(c)+DG(c)[L-c]-C|L-c|^2
\qquad\text{for every real skew }L.
}
\tag{36}
$$

For example, outside the radius $r$ it is enough to take additionally $C\ge\sup_c[G(c)/r^2+\|DG(c)\|/r]$. The norm here is the edge norm $|L|^2=\sum_{i<j}L_{ij}^2$; changing to the matrix Hilbert--Schmidt norm only changes constants.

### Husimi estimate

Use the exact Gaussian Husimi identities from [localized-coherent-bound.md](localized-coherent-bound.md#angular-concentration), now with $\delta^2=h$. It suffices to prove the invariant supported estimate on total highest-weight vectors. With $J=L+hS$ and target Cartan matrix $c$, their exact first moment is

$$
\int(\ell-c)\,d\mu_\psi=-h\langle S\rangle.
\tag{37}
$$

The fermion spin matrix is bounded. If the energy is at most a fixed $E_0$ larger than the relevant target coefficients and $1\le R\le h^{-1/4}$, positivity of $V_4$ and the linear Yukawa bound give $\langle p^2\rangle\le2(E_0+B_3hR)\le C$. The exact angular variance formula then implies

$$
D_\psi:=\int|\ell-c|^2\,d\mu_\psi\le C_Dh(1+R^2)\le2C_DhR^2.
\tag{38}
$$

Averaging (36), retaining (37), therefore improves the former Lipschitz loss $O(\sqrt D)$ to

$$
\int G(\ell)\,d\mu_\psi\ge G(c)-Ch-CD_\psi.
\tag{39}
$$

For the classical inverse-radius remainder, the unchanged Cauchy--Schwarz argument in [classical-radius-gap.md](classical-radius-gap.md#exact-coherent-state-consequence) gives

$$
\int\frac{s_1(\ell)^2}{|x|^2}\,d\mu_\psi
\ge\frac{(\nu_1-\sqrt{D_\psi})_+^2}{\langle|x|^2\rangle+36h}.
\tag{40}
$$

The exact Hamiltonian anti-Wick symbol contributes losses $18h+12h\langle|x|^2\rangle+216h^2+B_3h\sqrt{\langle|x|^2\rangle+36h}$. Combining (38)--(40) yields

$$
\langle H_h\rangle\ge G(c)
+\frac{(\nu_1-\sqrt{D_\psi})_+^2}{11(R^2+36h)}
-C_*hR^2.
\tag{41}
$$

For $R\le\epsilon h^{-1/4}$ and sufficiently small $h$, uniformly in (28), the numerator is at least $\nu_1^2/4$ and $R^2+36h\le2R^2$. Choose $\epsilon$ so that $C_*\epsilon^4\le a^2/176$. The last error in (41) is then at most $\nu_1^2/(176R^2)$, proving (29). Vectors with energy above $E_0$ satisfy (29) immediately after choosing $E_0$ large enough. Rotation invariance extends the highest-weight proof to the whole ordinary isotypic component.

### Scale for global gluing

The radius $k^{7/12}$ strictly exceeds the exterior complementary-gap scale $k^{8/15}$ arising from $R^5\gtrsim\tau_k^2$ when $\tau_k\asymp k^{4/3}$. Thus an intermediate joining radius can be chosen, for example

$$
R_k=k^{9/16},\qquad \frac8{15}<\frac9{16}<\frac7{12}.
\tag{42}
$$

If an exact anisotropic threshold estimate $\tau_k=F(\lambda_2,\lambda_3,\lambda_4)+O(k^{1/3})$ and an occupation-uniform threshold-relative complement bound are supplied, (30) provides the actual core margin required in the existing [rectangular gluing argument](rectangular-global-gluing.md). At (42) that margin is of order $k^{7/8}$, larger than the threshold remainder and the IMS cost. Equation (30) is established independently of those exterior inputs; this note does not silently assume that their anisotropic extension is already proved.

The smooth argument does not cover a tied largest row. At a target with $\nu_1=\nu_2=A>0$, perturb the first two Cartan entries to $A+t,A-t$. Then

$$
G(L_t)=F(A-|t|,\nu_3,\nu_4)
=G(c)-\frac{A}{r_1^*}|t|+O(t^2).
\tag{43}
$$

This downward cusp has no affine quadratic lower support. Consequently the step from (36) to (39) cannot be asserted uniformly across the wall $\nu_1=\nu_2$. The positive-potential cone theorem (3) remains valid there, and the existing rectangular theorem treats the exact four-row rectangle by a different angular argument.
