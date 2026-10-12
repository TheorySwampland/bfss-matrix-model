# SU(3) fixed-tail global exclusion

Date: 2026-10-12. Status: new actual signed ordinary-sector theorem, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note combines the exact fixed-tail threshold, the finite neutral-graph comparison, an occupation-independent spatial barrier, the actual Cartan number form, and the full-norm pair-collision collar. Its conclusion concerns the actual interacting Hamiltonian, including the threshold itself.

## Result

Fix integers $m>4$ and $0\le r\le m$. For integral dominant ordinary Spin(9) labels and canonical conjugation signs, write

$$
\lambda=(n,b,m,r),\qquad n\ge b,\qquad \chi\in\{+1,-1\},
\qquad \tau=\inf\sigma_{\rm ess}(H_{3,\lambda,\chi}).
\tag{1}
$$

There are $b_0,c>0$, depending only on $m,r$ and the fixed normalization, such that for $b\ge b_0$ the actual physical quadratic form obeys

$$
\boxed{
q_3[\psi]-\tau\|\psi\|^2
\ge c\int
\min\left\{b^{2/3},\frac{b^2}{\rho^2}\right\}|\psi(X)|^2\,dX,
\qquad \rho=|X|.
}
\tag{2}
$$

At $\rho=0$ the minimum is interpreted as $b^{2/3}$. The inequality holds on the full ordinary signed physical form domain. In particular,

$$
\boxed{
\inf\sigma(H_{3,\lambda,\chi})=\tau,\qquad
\sigma_{\rm p}(H_{3,\lambda,\chi})\cap(-\infty,\tau]=\varnothing.
}
\tag{3}
$$

The theorem does not exclude embedded point spectrum above the sector's own essential bottom. It does not assert the same fixed-tail coefficient or conclusion for an exact superspin sector. Half-integral tails are also outside the actual threshold theorem used here.

The [fixed-tail threshold theorem](su3-fixed-tail-threshold.md#signed-threshold) supplies the actual leading coefficient. With

$$
p_*=\left\lceil\frac{m+r-4}{2}\right\rceil,\qquad
p_{\lambda,\chi}=
\begin{cases}
p_*+1,&r=0,\ m\text{ even},\ \chi=-(-1)^{n+b},\\
p_*,&\text{otherwise},
\end{cases}
\tag{4}
$$

it gives uniformly for $n\ge b$,

$$
\tau=C_{\lambda,\chi}b^{2/3}+o(b^{2/3}),
\qquad C_{\lambda,\chi}=3p_{\lambda,\chi}^{2/3}.
\tag{5}
$$

Only finitely many coefficients occur at the fixed tail. Their distinction in the exceptional sign is retained throughout the proof.

## Exterior input

Put $R=b^{2/3}$. The actual [pair-collision collar](pair-collision-collar.md), based on [outer Schur compression](su3-fixed-tail-outer-schur.md), proves on every compatible $2+1$ annular tube

$$
q_{3,L}[u]\ge
\left(\tau+c\frac{b^2}{L^2}\right)\|u\|^2,
\qquad L\ge AR,
\tag{6}
$$

for a sufficiently large fixed $A$. Constants are independent of $n,b,L$. The statement uses the full physical norm and retains the entire internal tube $|B|\le\delta|y|$; it does not add an internal cutoff at the scale $R$.

Its angular surplus has a fixed-tail source. Outer harmonic degrees $\ell\le b/2$ force internal $\mu_2\ge b/2-2$ and an internal energy of order at least $b^{4/3}$, while $\ell>b/2$ contributes $cb^2/L^2$. The complementary gap requires only $L\ge C(1+\tau)$, which follows from (5). The actual Schur error divided by the barrier is $O(b^{-2})$ uniformly on this entire exterior.

Complete the intrinsic exterior cover by the regular three-singleton tube and the noncommuting region. In a regular singleton tube the scalar fast vacuum is absent: its two-Cartan Clifford fiber contains only lower rows with $m+r\le4$. Thus for the present $m>4$ the full-occupation [Cartan number form](su3-cartan-number-form.md) gives $q_3\ge c_\delta\rho$, after choosing the fixed tube narrow enough to absorb the zero-point loss. Outside the commuting tubes, $V_4\ge c_\delta\rho^4$ and $V_F\ge-C_F\rho$.

Increase $A$ so these latter exterior pieces exceed $\tau$ by a fixed positive multiple of $\rho$. All exterior partitions depend only on invariant shape and dyadic relative-radius ratios. Their IMS cost is $C\rho^{-2}$ and is absorbed by (6) for large $b$. Since $\rho\asymp L$ on the pair tubes, this yields

$$
q_3[u]-\tau\|u\|^2
\ge c b^2\int\rho^{-2}|u|^2
\tag{7}
$$

for exterior-supported vectors, after increasing the fixed starting radius if necessary. No fixed $R^{-2}$ error is extended unchanged to arbitrarily large $\rho$.

## Interior reduction

It remains to prove, for this fixed exterior constant $A$,

$$
q_3[u]\ge(\tau+c_A R)\|u\|^2
\qquad\text{on }\rho\le2AR
\tag{8}
$$

for all sufficiently large $b$, uniformly in $n\ge b$.

The ambient spherical centrifugal estimate, with the fixed finite fermion shift $D_F$, gives

$$
q_3[u]\ge\int
\left[\frac{(n-D_F)_+^2}{2\rho^2}-C_F\rho\right]|u|^2.
\tag{9}
$$

On the whole interior $\rho\le2AR$, this implies

$$
q_3[u]/R\ge
\left[\frac{(n/b-D_F/b)_+^2}{8A^2}-2AC_F\right]\|u\|^2.
$$

Since $\tau/R$ is uniformly bounded, choose a fixed $K=K(m,r,A)$ so this coefficient exceeds $\tau/R+1$ whenever $n\ge Kb$ and $b$ is large. The remaining interior proof may therefore assume $1\le n/b\le K$. This is a reduction within the proof, not a restriction in the theorem; the exterior input was already uniform for all $n\ge b$.

Since $n\ge b$ and $\tau/R$ is bounded, choose a small fixed $a>0$ so $\rho\le2aR$ lies above $\tau+R$ for large $b$. An invariant radial partition leaves $aR\le\rho\le2AR$ and costs $O(R^{-2})$.

Next define

$$
t(X)=\sqrt{|X|^2-s_1(X)^2},
\tag{10}
$$

where $s_1$ is the largest singular value of the full real $9$-by-$8$ configuration matrix. The [actual second-row spatial barrier](su3-second-row-spatial-barrier.md) proves, on a nearly rank-one cone,

$$
T[u]\ge\frac12
\left(\sqrt{b(b+6)}-s_F\right)_+^2
\int t(X)^{-2}|u|^2.
\tag{11}
$$

This estimate includes the full fermion module and requires no oscillator cutoff or Cartan approximation. Its mechanism is the exact Spin(9) to Spin(8) restriction: the stabilizer of the principal spatial axis has first weight at least $b$, while its orbital vector fields have squared metric norm at most $t^2$.

Choose a small fixed $\varepsilon>0$. Equations (11) and $V_F\ge-C_F\rho$ place $t\le2\varepsilon\rho$ in the annulus above $\tau+R$. The principal axis is simple on the cutoff's transition region. The invariant partition in $t/\rho$ has IMS cost $O_\varepsilon(R^{-2})$. The remaining piece obeys

$$
aR\le\rho\le2AR,\qquad t(X)\ge\varepsilon\rho.
\tag{12}
$$

The rescaled configurations $x=X/R$ in (12) form a compact set away from spatial rank one. Its commuting locus consists entirely of regular rank-two commuting tuples: commuting SU(3) tuples have at most two nonzero spatial singular values, and (12) excludes rank one. Outside any fixed small neighborhood of this compact commuting set,

$$
V_4(X)\ge cR^4,
\tag{13}
$$

which dominates the Yukawa bound and (5). The partition into this region and a fixed intrinsic commuting tube costs $O(R^{-2})$.

In the retained tube write $X=C+Y$. The function $t$ is distance to the rank-at-most-one matrix set, hence is one-Lipschitz. Taking $|Y|\le\eta\rho$ with fixed $\eta<\varepsilon/2$ gives

$$
\sqrt{q_{\min}(C^tC)}=t(C)
\ge t(X)-|Y|\ge\tfrac12\varepsilon\rho.
\tag{14}
$$

Thus $C/R$ lies in a fixed compact set $\mathcal K$ of positive-definite Cartan Gram shapes. All root separations lie between positive fixed multiples of $R$. This disposes of every $b$-dependent pair collision in the compact region before an occupation projection is introduced.

## Actual reduction to a finite band

On this regular tube, [the Cartan number form](su3-cartan-number-form.md) keeps all ambient gauge and longitudinal kinetic squares and proves

$$
q_3[u]\ge
(1-C\eta^2)T_C^{\rm hor}[u]
+(1-C\eta)\langle u,H_f(C)u\rangle
-C(\eta R+R^{-2})\|u\|^2,
\qquad H_f(C)=\sum_\alpha d_\alpha(C)N_\alpha.
\tag{15}
$$

It improves this to a principal comparison with vanishing relative error by an actual invariant fast cutoff. Choose $L=R^{-1/4}$. The part with $|Y|\gtrsim L$ has energy at least $cR^{3/2}-CR$, while the cutoff costs $O(R^{1/2})=o(R)$. On the inner strip,

$$
q_3[u]\ge(1-o(1))
\left(T_C^{\rm hor}[u]+\langle u,H_f(C)u\rangle\right)
-o(R)\|u\|^2.
\tag{16}
$$

These statements precede any occupation projection and hold on the actual Dirichlet domain.

Extend a strip coefficient by zero to the complete normal fiber. For the reference form in (16), let $P_M(C)=\mathbf1_{N\le M}$ and $Q_M=1-P_M$. They preserve ordinary spin, residual Gauss, Weyl identifications, and canonical conjugation. They need not preserve the original fast spatial support; only the comparison form is used on their images. The covariant derivative estimate gives

$$
\|D_C P_M\|\le C(M+1)/R,
$$

$$
T_C^{\rm hor}[u]\ge
(1-\zeta)\bigl(T_C^{\rm hor}[P_Mu]+T_C^{\rm hor}[Q_Mu]\bigr)
-C\zeta^{-1}(M+1)^2R^{-2}\|u\|^2.
\tag{17}
$$

The oscillator splits exactly and $H_fQ_M\ge cR(M+1)Q_M$. Choose a fixed $M$ so this high-band coefficient exceeds every value of $\tau/R$ by at least two. For this fixed $M$, take $\zeta\downarrow0$ slowly enough that the final term of (17) is $o(R)$. The high band is then uniformly above the target. This controls arbitrary actual high occupation; it does not assume that the original vector was prepared in a finite band.

## Finite-band angular limit

Set $h=b^{-1}$ and $C=Rc$. After frequency dilation of the normal oscillator, the normalized comparison form is

$$
\frac{T_C^{\rm hor}+H_f(C)}R
=\frac12\|hD_c f\|^2
+\left\langle f,\sum_\alpha d_\alpha(c)N_\alpha f\right\rangle.
\tag{18}
$$

The base lies in the fixed compact set $\mathcal K$. At fixed $M$ the fast bundle has finite rank, with connection and spatial generators bounded in smooth local frames.

All preceding partitions and comparison forms are rotation-invariant. On an isotypic component they act on the multiplicity factor and as the identity on $V_\lambda$. A vector violating a lower bound can therefore be chosen in a highest-weight line without changing its quotient. The equivariance of $P_M$ retains this property. For such a vector,

$$
hJ_{H_i}f=(n/b,1,m/b,r/b)_i f,\qquad
hJ_{E_\alpha}f=0\quad(\alpha>0).
\tag{19}
$$

The finite-fiber terms in these generators are $O(h)$. The first-order principal symbols are the Cartan and root coordinates of

$$
\mathcal L(c,p)=c_1\wedge p_1+c_2\wedge p_2.
\tag{20}
$$

Suppose a sequence of normalized finite-band vectors has bounded (18). Its base is compact and its second semiclassical momentum moment is bounded. It has a matrix-valued positive semiclassical measure of total trace mass one. This is the compactness and first-order support argument from [SU(2) semiclassical lower](su2-semiclassical-lower.md#exact-angular-and-gauge-support), applied to a fixed finite bundle. Select a subsequence with $n/b\to\kappa\in[1,K]$ and fixed parity in (4). Pair (19) with arbitrary compact phase-space test operators. The limiting measure is supported on

$$
\mathcal L=M_{(\kappa,1,0,0)}.
\tag{21}
$$

The positive-root symbols are complex combinations of real moment coordinates; their vanishing forces both real components to vanish. Equation (21) fixes the complete angular two-form. No higher momentum moment or fourth-order Casimir estimate is needed.

On each neutral occupation graph $w$, the oscillator in (18) is the scalar function $V_w(c)$. The exact stabilizer and normalizer calculation in [Cartan fast cost](su3-cartan-fast-cost.md) specifies which graphs can occur in the signed sector. Local frame descriptions preserve these representation constraints. Circulation partners exchanged by conjugation have the same energy and are included together. The kinetic principal symbol is scalar on the fast bundle, so off-diagonal entries of the matrix-valued measure cannot lower the kinetic-plus-oscillator expectation.

The [neutral-graph rotation obstruction](su3-neutral-graph-rotation-obstruction.md) gives, on (21),

$$
T_\kappa(c,p)+V_w(c)\ge C_{\lambda,\chi}
\tag{22}
$$

for every admitted graph. A connected graph has a strictly larger coefficient even after optimization over all shapes. A single-edge graph can approach equality only at breakup, where its free Jacobi radius tends to infinity. That equality is absent on $\mathcal K$.

There are finitely many graphs with $N\le M$. The shape set and the interval for $\kappa$ are compact, as is every bounded-energy momentum set. Thus a common $\delta_A>0$ satisfies

$$
T_\kappa+V_w\ge C_{\lambda,\chi}+\delta_A
\tag{23}
$$

for all the admitted phase points. Equivalently, use the explicit continuous kinetic minimum on the positive-definite Gram set. The finite sign/parity choices in (4) preserve a positive minimum gap.

Lower semicontinuity of the nonnegative kinetic term and convergence of the finite oscillator multiplier now imply that every limiting measure has energy at least the right side of (23). A contradiction argument yields, uniformly for $1\le n/b\le K$ and sufficiently large $b$,

$$
T_C^{\rm hor}[P_Mu]+\langle P_Mu,H_fP_Mu\rangle
\ge\left(C_{\lambda,\chi}+\tfrac12\delta_A\right)R
\|P_Mu\|^2.
\tag{24}
$$

This is a homogeneous inequality; the low-band component need not have unit norm. Combine (24), the high-band estimate, (16)--(17), and the actual threshold asymptotic (5). Reducing the positive gap gives the bound $\tau+c_A R$ on the complete regular compact piece.

## Global gluing

Every other interior piece exceeds the same target by (9), (11), (13), or the fast-strip estimate. Their invariant IMS errors are $O(R^{-2})$ or $O(R^{1/2})$, each $o(R)$. Summing the interior partition proves (8).

A final invariant radial partition joins (8) to (7), with transition on a fixed enlargement of $\rho\asymp AR$. Its error is $O_A(R^{-2})$. Both positive surpluses there have order $R$, since $b^2/R^2=R$. This last error is absorbed. In the whole exterior, radius-compatible IMS errors were already absorbed by (7); no fixed-scale error survives at infinity.

The resulting lower bound is $cR$ inside a fixed multiple of the interior scale and $cb^2/\rho^2$ in the exterior. Reducing $c$ gives (2). Since $\tau$ is the actual essential bottom, (2) yields $\inf\sigma H\ge\tau$, and the essential spectrum gives the opposite inequality. Its multiplier is strictly positive at every finite configuration. An eigenvector at energy $E\le\tau$ would therefore have zero norm. This proves (3).

## Scope

High occupation is controlled by the actual comparison form and an equivariant finite-band decomposition. Collapsing Cartan geometry is controlled in the compact region by the exact second-row spatial barrier, and in the exterior by the full pair-collision collar. Neither mechanism is excluded by an assumption on a trial ansatz.

The constant $b_0$ is existential. The compact angular step uses a semiclassical contradiction with a strict principal gap and does not give a numerical value of $b_0$. The auxiliary bound $K$ is chosen from the fixed tail and the exterior starting radius, so the final theorem is uniform in all $n\ge b$. A separate separated-first-row theorem remains useful when $b$ itself stays bounded. The ordinary integral, canonical-sign, and own-threshold qualifications in (1)--(3) are part of the theorem.
