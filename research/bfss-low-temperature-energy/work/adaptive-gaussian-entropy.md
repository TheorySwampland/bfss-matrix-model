# Adaptive Gaussian entropy

This note proves an entropy obstruction for a specified class of fast trial states around any regular commuting background. Every normal root may have its own Gaussian precision, and the fermion density matrix may be arbitrary. Within this class, excitation entropy is at most a constant times the three-quarter power of the complete frozen energy density. Thus concentrating excitations on small root gaps, or adapting the Gaussian precisions to those gaps, cannot by itself improve the exponent of the existing [multiple-block lower bound](multi-block-entropy.md). A thermal Gaussian extension includes bosonic fast excitations. A separate single-matrix corollary proves the same entropy obstruction for an exact class of singlet trial states of the original Hamiltonian, with pure conditional bosonic Gaussians.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), [current status](../output/status.md), [normal-fiber comparison](normal-fiber-completion.md), and [regular-tube heat theorem](regular-tube-heat.md) fix the setting. This is an upper bound on the entropy of the stated trial class, not an upper bound on the full BFSS spectral entropy. In particular, no assertion is made about boson–fermion correlations, non-Gaussian normal states, collision blocks, or entropy carried by independent slow-coordinate labels.

## Trial class

Fix a regular commuting center-free tuple with joint eigenvalues \(D_a\in\mathbb R^9\), \(1\le a\le N\). Set

\[
\Delta_{ab}=D_b-D_a,\qquad
\omega_{ab}=|\Delta_{ab}|>0,\qquad
n_{ab}=\Delta_{ab}/\omega_{ab},\qquad
P_{ab}=1_9-n_{ab}n_{ab}^{\mathsf T}.
\tag{1}
\]

The normal coordinates satisfy \(Y_{aa}=0\), \(Y_{ba}=\overline{Y_{ab}}\), and \(P_{ab}Y_{ab}=Y_{ab}\). There are sixteen real normal coordinates per positive root. For arbitrary symmetric precisions \(\sigma_{ab}>0\), take the normalized product Gaussian ground state whose probability distribution is characterized by

\[
\mathbb E(Y_{ab,I}\overline{Y_{ab,J}})
=\frac{(P_{ab})_{IJ}}{2N\sigma_{ab}},\qquad
\mathbb E(Y_{ab,I}Y_{ab,J})=0,
\qquad a<b.
\tag{2}
\]

Different positive roots are independent. Equivalently, every orthonormal real normal coordinate on root \(ab\) has variance \(1/(2N\sigma_{ab})\). The complex matrix entry has the normalization in (2), since its real and imaginary parts each have variance \(1/(4N\sigma_{ab})\).

Tensor this pure bosonic state with any density matrix \(\rho_F\) on the complete fermion space. The fermion state may be entangled across roots, may include all Cartan modes, and need not be neutral under the residual torus. Restricting to neutral states only narrows the class. The essential restriction is that \(\rho_F\) is independent of the normal coordinate \(Y\).

Let \(H_{\rm normal}(D)\) be the complete frozen normal Hamiltonian from the cited normal-fiber note, including the quadratic, cubic, and quartic bosonic terms and both background and normal Yukawa terms. No scalar energy is subtracted from this Hamiltonian. Write

\[
\mathcal E=\operatorname{Tr}(\rho H_{\rm normal}(D)),\qquad
u=\mathcal E/N^2,\qquad
\rho=|b_\sigma\rangle\langle b_\sigma|\otimes\rho_F.
\tag{3}
\]

The inequalities below also hold when a nonnegative scalar mass potential is included in \(\mathcal E\). In that case its expectation \(\mathcal E_m\ge0\) is added to the exact energy identity; otherwise set \(\mathcal E_m=0\).

## Exact quartic expectation

Put \(r_{ab}=\sigma_{ab}^{-1}\), \(r_{aa}=0\), and \(s_a=\sum_{b\ne a}r_{ab}\). The normal quartic term is

\[
V_4(Y)=\frac N2\sum_{I<J}\|[Y_I,Y_J]\|_{\rm HS}^2.
\tag{4}
\]

For independent proper complex Gaussian vectors \(z,w\) with real symmetric covariance matrices \(C,D\), the complex exterior-product identity and Wick contraction give

\[
\mathbb E\sum_{I<J}|z_Iw_J-z_Jw_I|^2
=\operatorname{Tr}C\operatorname{Tr}D-\operatorname{Tr}(CD).
\tag{5}
\]

For a single such vector,

\[
\begin{aligned}
\mathbb E\sum_{I<J}|z_I\overline z_J-z_J\overline z_I|^2
&=\mathbb E\bigl(|z|^4-|z^{\mathsf T}z|^2\bigr)\\
&=(\operatorname{Tr}C)^2-\operatorname{Tr}(C^2).
\end{aligned}
\tag{6}
\]

For an off-diagonal output entry \(a\ne b\), the commutator is a sum over paths \(a\to c\to b\), with \(c\ne a,b\). Different paths have zero cross expectation: their independent, centered root variables cannot be paired. Equation (5) makes the contribution of one path proportional to

\[
\operatorname{Tr}P_{ac}\operatorname{Tr}P_{cb}
-\operatorname{Tr}(P_{ac}P_{cb})
=64-\operatorname{Tr}(P_{ac}P_{cb}).
\tag{7}
\]

For a diagonal output entry, each backtracking path \(a\to c\to a\) instead uses (6). Its coefficient is

\[
(\operatorname{Tr}P_{ac})^2-\operatorname{Tr}(P_{ac}^2)
=64-8=56.
\tag{8}
\]

Each diagonal summand has zero mean because \(P_{ac}\) is real symmetric. Backtracking paths through different roots therefore also have zero cross expectation. Combining all ordered output entries with the coefficient in (4) gives the exact expression

\[
\boxed{\begin{aligned}
\langle V_4\rangle
=\frac1{8N}\Bigg[
&\sum_c\sum_{\substack{a,b\ne c\\a\ne b}}
\bigl(64-\operatorname{Tr}(P_{ca}P_{cb})\bigr)r_{ca}r_{cb}\\
&+56\sum_c\sum_{a\ne c}r_{ca}^2
\Bigg].
\end{aligned}}
\tag{9}
\]

The factor \(1/(8N)\) is \((N/2)(1/(2N))^2\). Both orientations of an off-diagonal output and both diagonal outputs of a root are already included in the ordered sums; no additional factor of two is required.

For any two root directions,

\[
\operatorname{Tr}(P_{ca}P_{cb})
=7+(n_{ca}\cdot n_{cb})^2\in[7,8].
\tag{10}
\]

Every path coefficient in (9) is therefore between \(56\) and \(57\). In particular,

\[
\boxed{
\frac7N\sum_a s_a^2
\le\langle V_4\rangle
\le\frac{57}{8N}\sum_a s_a^2.}
\tag{11}
\]

The lower bound is exact when all root directions are parallel. It does not assume a bound on the ratio of any two root gaps or Gaussian precisions. There are no diagonal normal coordinates and hence no omitted trace-subtraction term in (9).

Define the normalized reciprocal-precision sum

\[
A=\frac1{N^2}\sum_{a<b}\frac1{\sigma_{ab}}.
\tag{12}
\]

Since \(\sum_a s_a=2N^2A\), Cauchy–Schwarz applied to (11) yields

\[
\boxed{\frac{\langle V_4\rangle}{N^2}\ge28A^2.}
\tag{13}
\]

This quartic lower bound is the cost missed by treating small root frequencies as independent free excitation channels.

## Excitation comparison

The background fermion operator has sixteen complex excitation modes of frequency \(\omega_{ab}\) per positive root and eight complex Cartan zero modes per independent color. Denote the root number operator by \(\widehat n^F_{ab}\), and put

\[
q_{ab}=\operatorname{Tr}(\rho_F\widehat n^F_{ab})\in[0,16].
\tag{14}
\]

The bosonic kinetic and background quadratic expectations on root \(ab\) are \(4\sigma_{ab}\) and \(4\omega_{ab}^2/\sigma_{ab}\). The fermion expectation on that root is \(-8\omega_{ab}+\omega_{ab}q_{ab}\). Thus the background zero-point energy is retained and cancels only as part of the exact identity

\[
\mathcal E
=\sum_{a<b}\left[
\frac{4(\sigma_{ab}-\omega_{ab})^2}{\sigma_{ab}}
+\omega_{ab}q_{ab}\right]
+\langle V_4\rangle+\mathcal E_m.
\tag{15}
\]

The cubic bosonic term has zero expectation by Gaussian parity. The normal Yukawa term is linear in \(Y\), so its expectation is zero by the independence of \(\rho_F\) from \(Y\). These facts explain why (15) holds for the complete frozen Hamiltonian and for arbitrary fermion correlations across roots.

For \(x\ge0\) and \(0\le q\le16\),

\[
4(1-x)^2+xq\ge q/4.
\tag{16}
\]

One proof minimizes the left side over \(x\). For \(q\le8\), the minimum is \(q-q^2/16\ge q/2\); for \(q\ge8\), the minimum is \(4\ge q/4\). Define the effective excitation energy

\[
E_\sigma=\sum_{a<b}\sigma_{ab}q_{ab}.
\tag{17}
\]

Equations (13), (15), and (16) give

\[
\boxed{
u\ge\frac{E_\sigma}{4N^2}+28A^2.}
\tag{18}
\]

In particular \(u\ge0\). Increasing a Gaussian precision far above a small geometric gap cannot evade this estimate: its oscillator mismatch pays for the corresponding effective excitation energy.

## Entropy bound

The bosonic state in (3) is pure, so \(S(\rho)=S(\rho_F)\). Use the finite-dimensional Gibbs entropy inequality for

\[
K_\sigma=\sum_{a<b}\sigma_{ab}\widehat n^F_{ab}.
\]

Its trace includes all Cartan fermions. For every \(\beta>0\),

\[
S(\rho_F)
\le\beta E_\sigma
+16\sum_{a<b}\log(1+e^{-\beta\sigma_{ab}})
+8(N-1)\log2.
\tag{19}
\]

The elementary inequality \(\log(1+e^{-x})\le e^{-x}\le1/(ex)\), for \(x>0\), implies

\[
\frac{S(\rho_F)-8(N-1)\log2}{N^2}
\le\beta\frac{E_\sigma}{N^2}+\frac{16A}{e\beta}.
\tag{20}
\]

Using the separate consequences \(E_\sigma/N^2\le4u\) and \(A\le\sqrt{u/28}\), and then minimizing in \(\beta\), proves

\[
\boxed{
\frac{S(\rho_F)}{N^2}
\le\frac{8(N-1)\log2}{N^2}
+\frac{16}{\sqrt e\,28^{1/4}}u^{3/4}.}
\tag{21}
\]

All constants are independent of rank, root directions, root gaps, Gaussian precisions, and the fermion density matrix. The root excitations need not have equal populations and need not be independently distributed.

Keeping the allocation in (18) slightly improves the constant. First minimize (20) in \(\beta\), and then maximize \(A(u-28A^2)\) over \(0\le A\le\sqrt{u/28}\). Its maximum is \(2u^{3/2}/(3\sqrt{84})\), attained at \(A=\sqrt{u/84}\). Hence (21) remains true with its coefficient replaced by

\[
16\sqrt{\frac{2}{3e\sqrt{84}}}.
\tag{22}
\]

If \(\sigma_{ab}=\omega_{ab}\) for every root, (15) has no mismatch and \(E_\sigma\) enters with coefficient one rather than one quarter. Both displayed entropy coefficients can then be divided by two. These coefficient refinements do not change the exponent.

## Bosonic excitation

The same exponent also holds if the normal bosons are in a product of isotropic thermal Gaussian states. On root \(ab\), let each of the sixteen real modes have mean occupation \(\mu_{ab}\ge0\) with respect to precision \(\sigma_{ab}\), and let \(b_{ab}=16\mu_{ab}\). The density matrix is still a product of this bosonic state and an arbitrary \(\rho_F\).

The coordinate covariance (2) is multiplied by \(2\mu_{ab}+1\). Therefore the exact quartic formula (9) holds with \(r_{ab}\) replaced by \((2\mu_{ab}+1)/\sigma_{ab}\). All its coefficients are positive, so (13), with the original \(A\), remains valid.

The root's quadratic and background-fermion energy divided by \(\sigma_{ab}\), with \(x=\omega_{ab}/\sigma_{ab}\), is

\[
\frac{b_{ab}+8}{2}(1+x^2)-8x+xq_{ab}
\ge\frac{b_{ab}+q_{ab}}4.
\tag{23}
\]

For \(q\le8\), minimization over \(x\ge0\) gives

\[
\frac{(b+q)(b+16-q)}{2(b+8)}\ge\frac{b+q}{2}.
\]

For \(q\ge8\), the minimum is \((b+8)/2\ge(b+q)/4\). Thus (18) holds with \(E_\sigma=\sum_{a<b}\sigma_{ab}(b_{ab}+q_{ab})\).

The Gibbs entropy bound for the complete effective boson-plus-fermion excitation operator uses

\[
\log Z_\sigma(\beta)
=8(N-1)\log2
+16\sum_{a<b}\log\coth(\beta\sigma_{ab}/2).
\tag{24}
\]

For \(x>0\), the positive series and \(xe^{-jx}\le1/(ej)\) give

\[
x\log\coth(x/2)
=2\sum_{\substack{j\ge1\\j\ {\rm odd}}}\frac{xe^{-jx}}j
\le\frac2e\sum_{j\ {\rm odd}}\frac1{j^2}
=\frac{\pi^2}{4e}.
\tag{25}
\]

Replacing the coefficient \(16/e\) in (20) by \(4\pi^2/e\) proves

\[
\boxed{
\frac{S(\rho)}{N^2}
\le\frac{8(N-1)\log2}{N^2}
+\frac{8\pi}{\sqrt e\,28^{1/4}}u^{3/4}.}
\tag{26}
\]

The allocation improvement replaces the last coefficient by \(8\pi\sqrt{2/(3e\sqrt{84})}\). This extension includes arbitrarily large thermal bosonic occupations and arbitrary root-dependent temperatures. It does not include squeezing correlations, non-Gaussian bosonic excitation states, or correlations between normal bosons and fermions.

## Conditional background

The pointwise estimates can be averaged over a background distribution without changing their exponent. Suppose the same entropy-bearing density matrix is transported unitarily into each conditional fiber, so its conditional entropy is constant, and let \(u\) denote the averaged frozen energy density. Averaging (18) gives

\[
u\ge\frac{\mathbb E E_\sigma}{4N^2}+28\mathbb E A^2
\ge\frac{\mathbb E E_\sigma}{4N^2}+28(\mathbb E A)^2.
\tag{27}
\]

Averaging (20), or its thermal counterpart, therefore proves the same entropy bounds. For the pure-Gaussian case, a common background envelope and pointwise unitary fermion dressing define an isometry from the initial fermion label space, so the entropy of that embedded mixed state equals the common conditional entropy exactly.

This assertion does not count entropy from independently varying background wavefunctions or from classical background mixtures. A comparison between averaged frozen energy and the actual embedded BFSS energy still requires the full coordinate metric, connection, and Jacobian. The physical tube theorem supplies such a comparison with its stated scalar error, but that error is not negligible when the minimum root gap is small. A Dirichlet cutoff of the Gaussian also changes the exact Wick and kinetic identities used here. Neither issue is silently removed by the conditional formulation.

## Actual singlet corollary

The pure-Gaussian entropy bound also applies to the following exact single-\(X_1\) spectral construction for the original regulated Hamiltonian. This corollary has its own explicit trial-class assumptions; it does not use a normal-tube approximation. Its geometry, entropy, and energy comparison passed the [independent review](adaptive-gaussian-review.md#actual-singlet-construction).

Let

\[
\mathcal W_N=\left\{\lambda\in\mathbb R^N:
\sum_a\lambda_a=0,\quad\lambda_1<\cdots<\lambda_N\right\},
\qquad
\Delta(\lambda)=\prod_{a<b}(\lambda_b-\lambda_a)>0.
\tag{28}
\]

Choose a common normalized envelope \(\phi\in C_c^\infty(\mathcal W_N)\), using flat measure on the trace-free eigenvalue hyperplane. Write \(\Lambda=\operatorname{diag}\lambda\). At each \(\lambda\), the remaining eight matrices have the decomposition

\[
Y_I=C_I+Z_I,\qquad 2\le I\le9,
\tag{29}
\]

where \(C_I\) is traceless diagonal and \(Z_I\) has zero diagonal. Take a normalized pure real Gaussian \(b_\lambda\) such that its off-diagonal roots are independent isotropic Gaussians of precision \(\sigma_{ab}(\lambda)>0\) on the sixteen real transverse coordinates. Its Cartan factor is any centered real Gaussian independent of the off-diagonal variables. Correlations among the Cartan coordinates are allowed. All precisions and covariance matrices are smooth and nondegenerate on a neighborhood of \(\operatorname{supp}\phi\). These hypotheses imply bounded positive covariance eigenvalues on that compact support at each fixed rank.

Let \(\mathcal K\) be a finite-dimensional label space and let

\[
V_\lambda:\mathcal K\longrightarrow\mathcal F_N,
\qquad V_\lambda^*V_\lambda=1_{\mathcal K},
\tag{30}
\]

be a smooth family of isometries whose images are fixed by the diagonal gauge torus \(T\subset SU(N)\). The fermion labels depend on \(\lambda\), but not on \(Y\). For a density matrix \(\rho_0\) on \(\mathcal K\), every conditional fermion density

\[
\rho_F(\lambda)=V_\lambda\rho_0V_\lambda^*
\tag{31}
\]

has the same nonzero spectrum and entropy as \(\rho_0\).

For \(\xi\in\mathcal K\), define the full wavefunction by

\[
\Psi_\xi(g\Lambda g^{-1},gYg^{-1})
=c_N^{-1/2}\Delta(\lambda)^{-1}\phi(\lambda)
U_F(g)b_\lambda(Y)V_\lambda\xi.
\tag{32}
\]

The Gaussian is torus invariant and the fermion vector is torus fixed, so the expression is independent of the residual choice of diagonalizer. The ordered chamber fixes the Weyl multiplicity. The factor \(c_N\) is the constant in the eigenvalue coarea formula with normalized orbit measure. Equation (32) is gauge equivariant in its fermion value and hence defines a physical singlet.

The coarea Jacobian is \(c_N\Delta^2\). The eight transverse matrix measures are invariant under conjugation. Their Gaussian factors and the maps (30) have unit norm pointwise, so

\[
\langle\Psi_\xi,\Psi_\eta\rangle
=\langle\xi,\eta\rangle.
\tag{33}
\]

Thus the map \(\mathcal I:\xi\mapsto\Psi_\xi\) is an exact isometry. Its mixed state \(\rho=\mathcal I\rho_0\mathcal I^*\) has

\[
S(\rho)=S(\rho_0)=S(\rho_F(\lambda)).
\tag{34}
\]

The compact support inside the regular chamber, smooth parameter dependence, and Gaussian decay ensure that this finite family belongs to the full Hamiltonian form domain. No projection or postselection is used to obtain (33).

For completeness, the exact spectral-coordinate kinetic form has no negative scalar contribution from the Vandermonde. The polynomial \(\Delta\) is harmonic: its Euclidean Laplacian would be an alternating polynomial of smaller degree than the minimal nonzero alternating polynomial. Its center-of-mass derivative vanishes, so it is also harmonic on the trace-free hyperplane. Consequently

\[
\int_{\mathcal W_N}\Delta^2
\left|\nabla_\lambda(\Delta^{-1}F)\right|^2\,d\lambda
=\int_{\mathcal W_N}|\nabla_\lambda F|^2\,d\lambda
\tag{35}
\]

for the present supported, fiber-valued functions. The remaining orbit part is a sum of squares

\[
\frac1{2N}\int
\sum_{a<b}\sum_{s=1}^2
\frac{\|(Q_B(t^s_{ab})+Q_F(t^s_{ab}))F\|^2}
{(\lambda_b-\lambda_a)^2}
\,d\lambda\,dY,
\tag{36}
\]

where \(t^1_{ab}=(E_{ab}+E_{ba})/\sqrt2\), \(t^2_{ab}=-i(E_{ab}-E_{ba})/\sqrt2\), and \(F=\phi b_\lambda V_\lambda\xi\). Equations (35)–(36) make the nonnegativity of the entire \(X_1\) kinetic contribution explicit in the flattened measure. The same conclusion also follows directly from positivity of the original \(X_1\) kinetic form.

At fixed \(\lambda\), the background frequencies are \(\omega_{ab}=\lambda_b-\lambda_a\). The off-diagonal transverse kinetic, background commutator potential, and background fermion term give exactly the root expression in (15). The transverse Cartan kinetic is nonnegative and the background commutators annihilate \(C_I\). The remaining transverse Yukawa expectation is zero because the conditional boson state is centered and its fermion factor is independent of \(Y\).

The transverse quartic contributes at least its off-diagonal-only expectation. Indeed,

\[
[Y_I,Y_J]
=[Z_I,Z_J]+[C_I,Z_J]+[Z_I,C_J].
\tag{37}
\]

Conditioning on \(Z\), the last two terms have zero mean under the independent centered Cartan Gaussian. Their cross term with \([Z_I,Z_J]\) therefore vanishes after averaging, and their squared norm has nonnegative expectation. Thus (11)–(13) apply unchanged to a lower bound on the complete transverse quartic. Finally, every scalar regulator term is nonnegative.

It follows that, for the actual mean energy density

\[
u=\frac1{N^2}\operatorname{Tr}(\rho H_{N,m}),\qquad m\ge0,
\tag{38}
\]

where \(H_{N,0}=H_N\), the full energy obeys

\[
u\ge\int_{\mathcal W_N}|\phi(\lambda)|^2
\left[\frac{E_\sigma(\lambda)}{4N^2}
+28A(\lambda)^2\right]d\lambda.
\tag{39}
\]

Average (20) against this probability measure. Its left side is constant by (34), and Jensen's inequality bounds the average of \(A\) by the square root of the average of \(A^2\). The same optimization therefore proves the actual-singlet statement

\[
\boxed{
\frac{S(\rho)}{N^2}
\le\frac{8(N-1)\log2}{N^2}
+\frac{16}{\sqrt e\,28^{1/4}}
\left[\frac{\operatorname{Tr}(\rho H_{N,m})}{N^2}\right]^{3/4}.}
\tag{40}
\]

The improved coefficient (22) is also valid. All constants are independent of rank, mass, the common envelope, and the adaptive precisions. The statement concerns the mean energy and entropy of this precisely specified singlet trial class; it is not an upper bound on the full spectral counting function.

The restriction to a common base envelope excludes entropy carried by multiple orthogonal slow-coordinate envelopes. The isometric fermion label condition excludes entropy changes through parameter-dependent filtering. The pure conditional bosonic factor excludes bosonic excitation labels. In particular, the thermal Gaussian extension (26) is not asserted here as an actual-singlet corollary: an unprojected thermal product density need not be supported on the torus-neutral sector, and enforcing that support requires a separate argument.

### Gaussian block inclusion

The previously proved [Gaussian multiple-block trial](multi-block-entropy.md#trial-subspace) belongs to the natural form-domain closure of this actual-singlet class. To see the identification, diagonalize \(X_1\) inside each already separated block. Since the full Vandermonde is the product of the cross-block Vandermonde and all internal Vandermondes, the partial-Jacobian trial becomes (32) with a common flattened envelope proportional to

\[
\phi_{\rm block}(\lambda)
=\left(\prod_i\Delta_{n_i}(\lambda^{(i)})\right)
\times\text{the common longitudinal block Gaussian, cutoff, and center factors}.
\tag{41}
\]

The off-diagonal transverse precisions are \(\omega_{i,N}\) within block \(i\) and \(r_{ij}\) between blocks \(i,j\). The full Cartan covariance is the centered Gaussian assembled from the internal block Cartans and relative-center coordinates, independent of all off-diagonal roots. The internal fermion singlets, polarized cross vacua, and relative vacuum form a fixed isometric label space that is invariant under the entire block stabilizer, hence torus neutral and independent of the transverse bosons.

The qualification about form closure concerns internal eigenvalue collisions: the envelope in (41) need not have compact support strictly inside the full chamber, even though the interblock gaps have a fixed positive lower bound. At each fixed rank, first use the stated smooth envelope approximations and, if needed, truncate tails. Then multiply the common envelope by smooth cutoffs removing internal gaps below \(\varepsilon\). It contains every internal Vandermonde and therefore vanishes at least linearly at each such wall. A cutoff gradient of size \(O(\varepsilon^{-1})\), integrated against this quadratic vanishing over a layer of width \(O(\varepsilon)\), contributes \(O_N(\varepsilon)\) to the radial form; the ordinary removed radial term also tends to zero. Internal orbital charges vanish by block invariance, and the surviving interblock orbital denominators stay bounded away from zero. Gaussian moments and compact longitudinal support control the remaining terms. The normalized cutoff family consequently converges in the full form domain while keeping every fermion label and its density-matrix eigenvalues unchanged.

Applying (40) to these approximants and passing to the limit proves it for the original Gaussian multiple-block mixed trial. This passage is at each fixed rank and needs no uniform-in-rank approximation estimate. The resulting upper exponent \(3/4\) matches the exponent achieved by optimizing the existing Gaussian block lower bound within that actual family. This is a statement about the trial family, not a matching upper bound on the BFSS spectrum. The [momentum-correlated block construction](correlated-block-entropy.md) leaves the class because its boson and fermion factors are correlated.

## Consequence and scope

For any sequence in the pure or thermal Gaussian class with frozen energy densities bounded by \(u\), the upper limit of the entropy density is at most \(C u^{3/4}\). In particular, this class cannot itself supply entropy density of order \(u^{9/14}\) with a positive coefficient as \(u\downarrow0\). The obstruction applies before gauge neutrality and is therefore not an entropy loss caused by gauge projection.

The mechanism is explicit: the same inverse precisions that make many fast channels inexpensive increase the positive quartic expectation. Oscillator mismatch prevents arbitrary precision changes from bypassing that cost. The entropy inequality treats all root gaps and occupations together, so partition optimization or selection of a near-root graph does not change this conclusion within the class.

This result is compatible with the existing \(u^{3/4}\) lower bound and with the candidate BFSS equation of state. It identifies a restriction of a variational class rather than a property of the full interacting spectrum. The actual-singlet corollary makes that restriction an exact statement for the full Hamiltonian on its specified family, while the arbitrary-direction and thermal statements retain their frozen-fiber scope. Improvements can still come from boson–fermion correlations, non-Gaussian normal states, interacting collision blocks, or additional slow-coordinate entropy. The complete theorem, including the quartic normalization, thermal entropy constant, actual-singlet comparison, and Gaussian-block form closure, passed the [independent audit](adaptive-gaussian-review.md); a separate reviewer also checked the frozen algebra and entropy constants.

## Finite verification

A direct matrix-basis calculation checked (9) at \(N=2,3,4\), using nonparallel random backgrounds and unequal precisions. For each root, an orthonormal basis of \(n_{ab}^{\perp}\) was tensored with the two Hermitian root generators normalized by \(\operatorname{Tr}(t^2)=1\). The fourth moment was contracted directly from the actual matrix commutators: for a symmetric quadratic coefficient array \(B_{pq}\), the Gaussian identity used was \(\mathbb E\|\sum_{pq}y_py_qB_{pq}\|^2=\|\sum_pv_pB_{pp}\|^2+2\sum_{pq}v_pv_q\|B_{pq}\|^2\). The resulting quartic values were respectively \(14.4148317733\), \(33.1585668024\), and \(63.4870945881\), agreeing with (9) to relative error below \(5\times10^{-16}\). This checks the ordered-root and real-coordinate normalization independently of the path derivation. A numerical sample of \(10^5\) nonnegative \(b,x\) and \(q\in[0,16]\) also satisfied (23); its proof is the preceding exact minimization.
