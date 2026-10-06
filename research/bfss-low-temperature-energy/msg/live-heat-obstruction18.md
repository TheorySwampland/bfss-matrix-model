# Live heat obstruction with a retained matrix potential

This branch answers the direct matrix-valued diamagnetic question in [the live continuation task](live-next-task18.md). It gives exact heat-trace counterexamples, including a fixed Dirichlet domain, a smooth positive matrix potential, and an arbitrarily small constant pure gauge connection. At every fixed inverse temperature the heat-trace ratio can be unbounded while the connection and domain remain fixed. It also identifies a partial-trace Golden–Thompson route that these counterexamples do **not** exclude.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The BFSS target and its limit order are unchanged. These are generic connection counterexamples, not a BFSS configuration counterexample and not a disproof of the desired live estimate on the ordered spectral box. The new point is an actual spectral and heat-trace obstruction; it does not repeat the existing ordered-fermion-path sign argument.

## Finite-dimensional counterexample

On `C²(site) ⊗ C²(fiber)`, let the Pauli matrices have their usual normalization and set, for `m>0`,

\[
K_U=\begin{pmatrix}I&-U\\-U^*&I\end{pmatrix},\qquad
V=\begin{pmatrix}m(I+\sigma_z)&0\\0&m(I-\sigma_z)\end{pmatrix},\qquad
H_U=K_U+V.
\tag{1}
\]

Both `K_U` and `V` are positive semidefinite. Compare `U=σ_x` with `U=I`, keeping exactly the same `V`. The unitary `G=diag(I,σ_x)` satisfies

\[
G^*H_{\sigma_x}G=K_I+I_{\rm site}\otimes m(I+\sigma_z),
\]

so

\[
\operatorname{spec}H_{\sigma_x}=\{0,2m,2,2+2m\},\qquad
\operatorname{spec}H_I=
\{1+m-\sqrt{1+m^2},\,1+m+\sqrt{1+m^2}\},
\tag{2}
\]

where each eigenvalue in the second set has multiplicity two. Consequently

\[
\begin{aligned}
Z_{\sigma_x}(\beta)&=4e^{-\beta(1+m)}\cosh\beta\cosh(\beta m),\\
Z_I(\beta)&=4e^{-\beta(1+m)}\cosh\!\left(\beta\sqrt{1+m^2}\right),\\
Z_{\sigma_x}(\beta)&>Z_I(\beta)\qquad(\beta,m>0).
\end{aligned}
\tag{3}
\]

For strictness, `f(s)=cosh√s` is strictly convex on `[0,∞)` by its power series. Thus

\[
\cosh a\cosh b
=\frac{f((a+b)^2)+f((a-b)^2)}2
>f(a^2+b^2)\qquad(ab\ne0).
\]

This is a two-vertex tree, so the link connection is pure gauge. Gauging it away also rotates the second matrix potential. Keeping that potential fixed is exactly the invalid step in a proposed same-potential diamagnetic comparison.

## Smooth Dirichlet counterexample

Fix `Ω=(0,ℓ)`, let `T_D=−∂_x²` be the Dirichlet Laplacian, and put

\[
\lambda_D=\frac{\pi^2}{\ell^2},\qquad
p=-i\partial_x,\qquad
U_a(x)=e^{iax\sigma_y},\qquad
V_a(x)=U_a(x)m(I-\sigma_z)U_a(x)^*.
\tag{4}
\]

For `a,m>0`, define

\[
H_a=(p-a\sigma_y)^2+V_a(x),\qquad H_0=p^2+V_a(x)
\tag{5}
\]

by their closed forms on the **same** space `H₀¹(Ω;C²)`. All coefficients are smooth and bounded for fixed parameters, the potential is nonnegative, both operators have compact resolvent, and both heat traces are finite. Multiplication by `U_a` preserves this Dirichlet form domain; there is no boundary twist or domain enlargement. Since `U_a p U_a*=p−aσ_y`,

\[
H_a=U_a[T_D+m(I-\sigma_z)]U_a^*,\qquad
Z_a(\beta)=(1+e^{-2m\beta})Z_D(\beta),
\tag{6}
\]

where `Z_D(β)=Σ_{n≥1}e^{−βn²λ_D}`.

Meanwhile `min spec H₀>λ_D`. Equality would force equality in the Dirichlet Poincaré inequality and in the nonnegative potential term. The first forces `f(x)=sin(πx/ℓ)c` for a constant nonzero spinor `c`; the second forces `c∈ker V_a(x)` for every interior `x`. These one-dimensional kernels rotate when `a≠0`, and have zero common intersection. Compact resolvent ensures the bottom is attained, so the inequality is strict. Therefore

\[
Z_a(\beta)>Z_0(\beta)
\quad\hbox{for all sufficiently large }\beta.
\tag{7}
\]

This remains true for arbitrarily small `a=||A||∞`. In fact Golden–Thompson gives the non-strict reverse comparison at every temperature:

\[
Z_0(\beta)
\le\operatorname{Tr}(e^{-\beta T_D}e^{-\beta V_a})
=Z_D(\beta)(1+e^{-2m\beta})=Z_a(\beta).
\tag{8}
\]

The strict large-`β` conclusion needs no infinite-dimensional equality criterion for Golden–Thompson. The standard trace inequality is used only for the optional all-temperature non-strict statement; see [Golden's original paper](https://journals.aps.org/pr/abstract/10.1103/PhysRev.137.B1127).

## No correction depending only on the connection

The failure is larger than a missing universal `O(||A||²)` scalar error. Keep the interval, fiber rank two, inverse temperature `β>0`, and any constant `a>0` fixed. For `K>a`, choose

\[
U_K(x)=e^{iKx\sigma_y},\qquad m=4K^2,\qquad
V_K(x)=m[I-U_K(x)\sigma_zU_K(x)^*],
\]
\[
H_a^{(K)}=(p-a\sigma_y)^2+V_K(x),\qquad
H_0^{(K)}=p^2+V_K(x).
\tag{9}
\]

The potential eigenvalues are `0` and `8K²`. The connection `A=aσ_y` is independent of `K`; all its derivatives and its curvature vanish. Conjugating by `U_K*` gives

\[
U_K^*H_a^{(K)}U_K=(p+c\sigma_y)^2+m(I-\sigma_z),\qquad c=K-a.
\tag{10}
\]

For a gauged spinor `(u,v)∈H₀¹(Ω;C²)`, the quadratic form on the right is

\[
\|u'\|^2+\|v'\|^2+c^2(\|u\|^2+\|v\|^2)
+2m\|v\|^2+4c\operatorname{Re}\langle u',v\rangle.
\tag{11}
\]

For any `δ>0`, the cross term has absolute value at most

\[
\delta\|u'\|^2+\frac{4c^2}{\delta}\|v\|^2.
\]

Taking `δ=2c²/m<1` and then applying Poincaré gives

\[
\lambda_D+c^2-\frac{2c^2\lambda_D}{m}
\le\min\operatorname{spec}[(p+c\sigma_y)^2+m(I-\sigma_z)]
\le\lambda_D+c^2.
\tag{12}
\]

The upper bound uses `(u,v)=(φ₁,0)`, with `φ₁` the normalized first Dirichlet eigenfunction. In particular,

\[
\min\operatorname{spec}H_0^{(K)}-
\min\operatorname{spec}H_a^{(K)}
\ge2Ka-a^2-\frac{\lambda_D}{2}.
\tag{13}
\]

There is also a direct bound at every **fixed** `β`, without taking a low-temperature limit. For `c=K`, the form estimate before Poincaré says

\[
U_K^*H_0^{(K)}U_K
\ge K^2+\begin{pmatrix}\frac12T_D&0\\0&T_D\end{pmatrix}.
\]

Eigenvalue monotonicity and the trial-state upper bound in (12) therefore imply

\[
Z_0^{(K)}(\beta)
\le e^{-\beta K^2}[Z_D(\beta/2)+Z_D(\beta)],\qquad
Z_a^{(K)}(\beta)
\ge e^{-\beta[\lambda_D+(K-a)^2]}.
\]

Hence

\[
\boxed{
\frac{Z_a^{(K)}(\beta)}{Z_0^{(K)}(\beta)}
\ge
\frac{\exp\{\beta(2Ka-a^2-\lambda_D)\}}
 {Z_D(\beta/2)+Z_D(\beta)}
\longrightarrow\infty\quad(K\to\infty).
}
\tag{14}
\]

Thus no finite multiplicative correction depending only on `β`, the fixed domain, fiber rank, the connection norm, and any finite list of its derivative or curvature bounds can turn removal of the connection into a heat upper bound with an arbitrary matrix potential retained. The trace monotonicity used here follows from the min–max principle; no claim that the exponential is operator monotone is made.

The varying potential is essential to this uniform impossibility result. It does **not** rule out a correction controlled by its variation, by connection–potential commutators, by a complete supersquare, or a comparison allowing a kinetic or complete-child coefficient loss. Adding transverse scalar Dirichlet Laplacians yields the same counterexample on rectangular domains in any dimension, since their common heat factor cancels in (14). A common positive rescaling of all operators only rescales `β`.

## Residual charge

The failure survives a retained ordinary invariant trace. Let a compact residual group have an irreducible representation `V_λ`, attach a factor `V_λ` and an external compensating factor `V_λ*`, and let either counterexample act on its original Hilbert space tensored with the identity. The combined invariant subspace is the original Hilbert space tensored with the one-dimensional space `(V_λ⊗V_λ*)^G`. Its ordinary invariant heat trace is exactly the original counterexample trace. The label `λ` can be nontrivial.

A version in which the group moves a base coordinate is equally explicit. Add a circle coordinate `θ`, its scalar kinetic energy `−∂_θ²`, and an external `U(1)` charge `−q`, for any integer `q`. Under circle translation the invariant sections are `e^{iqθ}f(x)` with the compensating external vector. On that sector the heat trace is `e^{−βq²}Z_a(β)` or `e^{−βq²}Z_0(β)`. Every ratio above is unchanged. Dirichlet boundary conditions remain imposed at the two ends of the `x` interval.

These constructions show that adding equivariance does not repair a false generic matrix-potential comparison. They do not identify the counterexample with the specific BFSS block representation or its potential.

There is a separate caution about applying even scalar diamagnetism after a charge projection. On a circle, `(p_θ−α)²` restricted to the fixed charge `q` has heat trace `e^{−β(q−α)²}`, which exceeds `e^{−βq²}` when `q>0` and `0<α<2q`. The usual full scalar heat-trace inequality therefore cannot simply be asserted charge by charge. A charge-preserving proof must keep the actual projected operator or representation multiplicity.

## What Golden–Thompson can retain

Scalar or vector-bundle diamagnetism remains valid with a scalar potential. More generally, if a fixed orthogonal decomposition `C^d=⊕E_j` is preserved by the connection and `V(x)|E_j=v_j(x)I`, then each summand is dominated by its scalar heat kernel. For full traces this yields

\[
\operatorname{Tr}e^{-\beta[(p-A)^2+V]}
\le\sum_j(\dim E_j)\operatorname{Tr}e^{-\beta[T_D+v_j]}
=\operatorname{Tr}e^{-\beta[T_D+V]}.
\tag{15}
\]

This is a compatibility hypothesis on the connection and the matrix potential; it fails in (4) and (9). For a vector-bundle formulation of the underlying semigroup domination, see [Güneysu, *On generalized Schrödinger semigroups*](https://arxiv.org/abs/1109.0151). Equation (15) is a full-trace statement and does not assert an arbitrary charge-projected analogue.

Ordinary Golden–Thompson can also bound `Tr exp[−β(T_A+V)]` by `Tr(e^{−βT_A}e^{−βV})`, and a diagonal heat-kernel bound can then retain the local factor `tr exp[−βV(x)]`. That bound loses the exact slow Hamiltonian `T_D+V`; it is not the sought child thermal trace.

There is, however, a genuinely different route that does retain that Hamiltonian. Let `S` be the complete slow Hilbert space, `F` the complete fast space, and suppose a form comparison produces

\[
H\ge H_{\rm ch}\otimes I_F+L-C,
\tag{16}
\]

with the actual common Dirichlet domain treated correctly. Assume the combined residual projection `P` commutes separately with `H_ch⊗I_F` and `L`. Golden–Thompson on the invariant subspace gives the positive sandwich

\[
\operatorname{Tr}_P e^{-\beta H}
\le e^{\beta C}\operatorname{Tr}
\left[(e^{-\beta H_{\rm ch}/2}\otimes I_F)
P e^{-\beta L}
(e^{-\beta H_{\rm ch}/2}\otimes I_F)\right].
\tag{17}
\]

Under the appropriate trace-ideal hypotheses, define the positive partial trace

\[
R_\beta=\operatorname{Tr}_F(Pe^{-\beta L}).
\tag{18}
\]

It may initially be interpreted as an extended positive quadratic form. If an actual bound `R_β≤C_βI_S` is proved, then

\[
\operatorname{Tr}_P e^{-\beta H}
\le e^{\beta C}C_\beta\operatorname{Tr}_S e^{-\beta H_{\rm ch}}.
\tag{19}
\]

This comparison never removes a connection from `H_ch` and never modifies its potential. The counterexamples above do not contradict it: subtracting `p²+V` from `(p−A)²+V` leaves the indefinite difference `(p−A)²−p²`, not a positive independent fast square.

The coarse bound (19) retains only a full slow trace. To retain representation information, write

\[
S=\bigoplus_\lambda V_\lambda\otimes M_\lambda,\qquad
H_{\rm ch}=\bigoplus_\lambda I_{V_\lambda}\otimes h_\lambda.
\]

An actual operator estimate

\[
R_\beta\le
\bigoplus_\lambda
\frac{w_{\lambda^*}(\beta)}{\dim V_\lambda}
I_{V_\lambda}\otimes I_{M_\lambda}
\tag{20}
\]

would give exactly

\[
\operatorname{Tr}_P e^{-\beta H}
\le e^{\beta C}\sum_\lambda
w_{\lambda^*}(\beta)\operatorname{Tr}_{M_\lambda}e^{-\beta h_\lambda}.
\tag{21}
\]

The factor `1/dim V_λ` is required for a multiplicity trace. When the group moves the slow coordinate, `R_β` is an operator on that coordinate and cannot be replaced by a fiberwise projection at a fixed point.

For a constant scalar shear on `L²(R_x)⊗L²(R_y)`, the desired unprojected partial trace is exact. Set

\[
L_s=(p_y+s p_x)^2+\omega^2y^2-\omega,\qquad\omega>0.
\]

Fourier transform in `x`. At momentum `k`, multiplication by a phase removes the constant shift `sk` from `p_y`, so each fast fiber has eigenvalues `2ωn`, `n≥0`. Thus

\[
\operatorname{Tr}_y e^{-\beta L_s}
=\frac{1}{1-e^{-2\beta\omega}}I_{L^2(\mathbb R_x)}.
\tag{22}
\]

This is an actual partial-trace identity, independent of the slow momentum. It demonstrates why a live partial-trace bound deserves investigation even though same-potential matrix diamagnetism fails. It does not establish (22) with variable coefficients, the ordered cap, or residual block charges.

## Consequence for the ordered live square

In [the ordered live comparison](../work/ordered-live-curl-comparison.md),

\[
\Pi_{\rm live}
=P_Y-DS^{-1}\ell+DS^{-1}C_Y^*P_B.
\tag{23}
\]

The last term differentiates the block coordinate carrying the complete child potential. A proposed scalar domination that erases this transport while holding that potential fixed needs a new compatibility estimate; positivity, a small connection coefficient, zero curvature, and a Dirichlet cap do not themselves provide such an estimate. Equation (14) proves that assertion for generic matrix potentials even on a fixed smooth domain.

The existing [two-block Gauss heat theorem](../work/two-block-gauss-heat.md) uses a different mechanism: after canonicalization its remaining connection differentiates only the residual-fixed scalar center. Golden–Thompson separates complementary center and internal variables, and a positive projected internal diagonal can be paired with a scalar center heat-kernel bound. Its assumptions are not supplied merely by writing (23) as a connection. The present live term moves `B`, and the residual group also acts on `B`.

Two routes remain logically open: a structure-specific comparison that controls the connection jointly with the full child supersquare, or an actual operator partial-trace bound of the form (18)–(20) for the live fast square on the specified box and cap. The latter does not require scalarizing the child matrix potential. This branch establishes the obstruction and the exact abstract alternative; it does not claim either missing BFSS estimate.

## Independent check

An independent branch checked the two-site spectra and strict inequality, the smooth Dirichlet domain argument, the signs in `U_K*(p−aσ_y)U_K=p+(K−a)σ_y`, all constants in (11)–(14), and the fixed-temperature divergence in (14). The proof is analytic; no numerical discretization is used as evidence. The partial-trace lemma follows directly from the positive Golden–Thompson sandwich with the stated commutation and trace assumptions; applying it to the actual live operator remains an open task.

## Annihilation-square partial-trace diagnostic

The following additional model directly tests a possible unit vacuum prefactor in the surviving partial-trace route. It is a positive annihilation square, unlike the indefinite difference discussed after (19). This model has a full fast line, not the finite row/column cap, so it diagnoses a proposed general lemma and is not an actual capped BFSS operator.

Let `α,γ>0` with `α≠γ`, and on `L²(R_y;C²)` set

\[
\mathsf A=\begin{pmatrix}\alpha&0\\0&\gamma\end{pmatrix},\qquad
J=i\sigma_y=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
Q_a=\partial_y+\mathsf A y+aJ,\qquad L_a=Q_a^*Q_a.
\tag{24}
\]

Use the closure of the form `||Q_af||²` on smooth compactly supported sections. It has the harmonic-oscillator form domain, compact resolvent, and finite heat trace. The connection is constant, anti-Hermitian, and arbitrarily small when `a` is small; the two eigenvalues of the precision `A` remain the fixed positive numbers `α,γ`.

Every solution of `Q_af=0` is normalizable. Indeed,

\[
\frac{d}{dy}\|f(y)\|^2=-2y\langle f(y),\mathsf A f(y)\rangle
\]

because `J*=-J`. Integrating separately on the two half-lines gives

\[
\|f(y)\|^2\le\|f(0)\|^2e^{-\min(\alpha,\gamma)y^2}.
\tag{25}
\]

The first-order ODE has two linearly independent solutions, so `dim ker L_a=2` for every real `a`. Let `P_a` be its orthogonal kernel projection and let

\[
T_a=\operatorname{Tr}_{L^2(\mathbb R_y)}P_a
\]

be the `2×2` partial trace. It is positive and `tr T_a=2`. At `a=0` it equals `I₂`. Nevertheless it is not equal to `I₂` for sufficiently small nonzero `a` when `α≠γ`.

Here is an explicit perturbative calculation. Write

\[
q_\nu=\partial_y+\nu y,\qquad
\phi_\nu(y)=(\nu/\pi)^{1/4}e^{-\nu y^2/2}.
\]

The operator `σ_zR_y`, where `R_yf(y)=f(−y)`, anticommutes with `Q_a`. Thus the two vacuum branches can be chosen orthonormal with opposite `σ_zR_y` parities. Their first derivatives at zero are

\[
\psi_1(a)=\phi_\alpha e_1+a\chi e_2+O(a^2),\qquad
q_\gamma\chi=\phi_\alpha,
\]
\[
\psi_2(a)=\phi_\gamma e_2-a\xi e_1+O(a^2),\qquad
q_\alpha\xi=\phi_\gamma,
\tag{26}
\]

where `χ,ξ` are the unique odd solutions. Their explicit integral representation is

\[
(q_\nu^{-1,\mathrm{odd}}\phi_\mu)(y)
=e^{-\nu y^2/2}\int_0^y e^{\nu t^2/2}\phi_\mu(t)\,dt.
\]

The parity makes `T_a` diagonal. Normalization of the two vectors in (26) gives

\[
(T_a)_{11}=1+a^2(\|\xi\|^2-\|\chi\|^2)+O(a^4),\qquad
(T_a)_{22}=2-(T_a)_{11}.
\tag{27}
\]

The even remainder follows from `σ_zQ_aσ_z=Q_{-a}` and the diagonal form of `T_a`. Analytic dependence near zero follows either from the isolated two-dimensional spectral projection of the analytic oscillator form family, or directly from the ODE solutions and their positive Gram matrix. The oscillator gap at zero is `2min(α,γ)`.

The coefficient in (27) can be evaluated exactly. Put

\[
z=\frac{\gamma-\alpha}{\gamma+\alpha},\qquad
c(z)=\frac{\sqrt{1-z^2}}2\frac{\arcsin z}{z},\qquad c(0)=\frac12.
\tag{28}
\]

Then

\[
\|\xi\|^2=\frac{c(z)}\alpha,\qquad
\|\chi\|^2=\frac{c(z)}\gamma.
\]

For completeness, `||q_ν^{-1,odd}φ_μ||²=⟨φ_μ,(q_νq_ν*)^{-1}φ_μ⟩`. In the frequency-`ν` oscillator basis, the probability of level `2n` in `φ_μ` is

\[
\sqrt{1-z^2}\binom{2n}{n}\left(\frac{z^2}{4}\right)^n,
\qquad z=\frac{\mu-\nu}{\mu+\nu}.
\]

The eigenvalue of `q_νq_ν*` there is `2ν(2n+1)`. Summing uses

\[
\sum_{n\ge0}\frac{\binom{2n}{n}(z^2/4)^n}{2n+1}
=\int_0^1\frac{dt}{\sqrt{1-z^2t^2}}
=\frac{\arcsin z}{z}.
\]

Since `c(z)>0`, equations (27)–(28) give

\[
\boxed{
\|T_a\|=1+a^2c(z)\left|\frac1\alpha-\frac1\gamma\right|+O(a^4)>1
}
\tag{29}
\]

for sufficiently small nonzero `a`. For example, `α=1,γ=3` gives the coefficient `π√3/18`.

As `τ→∞`, the partial trace of `e^{−τL_a}` converges in matrix trace norm to `T_a`. This follows from the compact-resolvent gap above the exact kernel and the finite total heat trace. Therefore a bound

\[
\operatorname{Tr}_{y}e^{-\tau L_a}
\le\frac{1}{1-e^{-2\tau\min(\alpha,\gamma)}}I_2
\quad\hbox{for every }\tau>0
\tag{30}
\]

is false: the right side tends to `I₂`, whereas (29) shows that the left limit has norm strictly greater than one. The same conclusion holds for any proposed scalar fast factor whose limit is one, with no connection-dependent prefactor.

This does not preclude a factor `1+O(a²/min(α,γ))`, a scalar energy allowance, or a sharper representation-dependent partial-trace estimate. It shows that positivity of a live annihilation square and a uniform positive precision interval alone do not give the exact scalar oscillator partial-trace bound with a unit vacuum prefactor. The partial trace can redistribute the two exact zero modes unevenly across the retained coefficient space while preserving the total number of zero modes.

The same independent branch checked the ODE decay bound, the analytic and parity arguments, both first-order vacuum equations, the exact Gaussian sum, and the coefficient in (29). Equivalently, `e^{−τL_a}≥P_a` implies `Tr_y e^{−τL_a}≥T_a`, so once the proposed scalar factor in (30) falls below `||T_a||`, failure is immediate.
