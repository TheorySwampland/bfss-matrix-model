# Ordered live curl comparison

An actual live two-block form comparison is available on an explicit ordered spectral box and the row/column cross-coordinate cap. It retains a common coefficient on every term of the complete child Hamiltonian, the complete live oscillator annihilation square, the positive live orbital remainder, every remaining fast fermion excitation, and the original scalar regulator. Its scalar allowance is extensive. A background-curvature trace norm remains as a separate multiplication defect; a stated commutator-column restriction bounds that defect extensively as well.

This note does not freeze the block derivatives in the angular square. It provides a quadratic-form estimate, not a product heat bound. The separate [bounded-shear Gaussian cap theorem](bounded-shear-gaussian-cap.md) resolves the support mismatch on this box for the cap radii specified there, since (2) implies `||De^{-1}||≤b`. Its cap-supported child embedding does not turn the live differential square into a frozen oscillator.

The [problem](../input/problem.md) fixes the physical normalization. The proof uses the completed [coherent curvature form](coherent-curvature-form.md), [ordered curl curvature defect](ordered-curl-curvature-defect.md), [ordered oblique kinetic form](ordered-oblique-block-kinetic.md), and [Gaussian derivative estimate](ordered-gaussian-fisher.md). The separately reviewed axial supercharge formula is not needed for this proof.

All 26 numbered displays, the physical moving-divergence normalization, and the actual Dirichlet form closure passed the [independent review](ordered-live-curl-comparison-review.md).

## Domain

Let `N=p+q`, with `p≥q≥1`, and `h=pq`. Use the exact ordered axial chart with `Y_1=0`. On the complex rectangular color space `H=Hom(C^q,C^p)`, put

\[
D_I Z=B_I^+Z-ZB_I^-,\qquad e=D_1,\qquad
D=(D_2,\ldots,D_9)^{\mathsf T}.
\tag{1}
\]

Fix constants `r>0`, `a≥1`, `b≥0`, and `L>0`, and assume throughout the chosen invariant open Dirichlet domain that

\[
rI\le e\le arI,\qquad \|D\|_{\rm op}\le br.
\tag{2}
\]

The inequalities can be imposed strictly to define the open domain. In particular `||D||²=||Σ_{j=2}^9D_j²||`. They allow arbitrary noncommutation within each child. They bound the difference operators, rather than requiring each child to be a small perturbation of its scalar center. There is no normal-map injectivity assumption: this is the exact ordered oblique chart.

For `Y_j=((0,Z_j),(Z_j^*,0))`, also impose the two row/column caps

\[
\left\|\sum_{j=2}^9Z_jZ_j^*\right\|_{\rm op}\le\frac{L^2}{r},\qquad
\left\|\sum_{j=2}^9Z_j^*Z_j\right\|_{\rm op}\le\frac{L^2}{r}.
\tag{3}
\]

Thus `|Y|²≤2qL²/r`. All real coordinate norms use the full physical Hilbert--Schmidt normalization. The finite coefficient space contains all slow and fast fermions and may contain any finite external representation. Residual block equivariance is retained.

Let `C` be the positive axial curl, with components `ez_j` and `D_i z_j-D_j z_i`, and define

\[
K=C^*C,\quad G=I+De^{-2}D^*,\quad
\Omega=(G^{1/2}KG^{1/2})^{1/2},\quad
A=G^{-1/2}\Omega G^{-1/2},\quad AGA=K.
\tag{4}
\]

Here `A` is Gaussian precision, not the angular inertia. The same letters denote realifications when acting on the physical real cross space. Set

\[
g=1+b^2,\qquad k=(a^2+2b^2)^{1/2},
\]
\[
u=(\sqrt2+\sqrt7)\sqrt g+(\sqrt8+1)b,\qquad
c_A=\frac{k^2u}{2},\qquad c_W=k+bc_A.
\tag{5}
\]

These constants depend only on the stated spectral box.

## Physical derivative row

Choose a real Hilbert--Schmidt orthonormal basis `t^a` of the complete traceless block-diagonal color space, including the relative central direction. On rectangular matrices let

\[
T_aZ=t^{a,+}Z-Zt^{a,-}.
\]
\[
\sum_aT_a^2=NI_{\mathcal H}.
\tag{6}
\]

For a proof, first use independent orthonormal bases of all Hermitian `p×p` and `q×q` matrices. Completeness gives `Σ(t^{a,+})²=pI_p` and `Σ(t^{a,-})²=qI_q`, so the sum of difference-operator squares is `(p+q)I`. Removing the common scalar direction changes nothing because its difference operator is zero. Orthogonal changes of the real color basis preserve the sum.

Let `E_{ja}=∂_{B_j^a}D`, with `j=2,...,9`, be the column having `T_a` in its `j`th slot. Then

\[
\sum_{j,a}E_{ja}E_{ja}^*=NI_{\mathcal H^8},\qquad
\sum_{j,a}E_{ja}^*E_{ja}=8NI_{\mathcal H}.
\tag{7}
\]

Write `δ` for the derivatives indexed by `(j,a)`, and give a column of operators its ordinary operator norm into the corresponding Hilbert direct sum. For the curl derivative, each transverse pair occurs twice in `ΣδCδC^*`, while each axial input occurs in seven pairs in `ΣδC^*δC`. Consequently

\[
\sum_\delta(\delta C)^*\delta C=7NI_{\mathcal H^8},\qquad
\sum_\delta\delta C(\delta C)^*\le2NI_{\mathcal H^{36}}.
\tag{8}
\]

The first eight curl rows have zero transverse derivative. Distinct output pairs for a fixed varied spatial index use distinct input slots, so there are no omitted off-diagonal entries in the second sum.

The box (2) implies

\[
I\le G\le gI,\qquad r^2I\le K\le k^2r^2I,\qquad
\frac r{\sqrt g}I\le A\le krI,\qquad \Omega\ge rI.
\tag{9}
\]

For the upper curl bound, use `||D_i z_j-D_j z_i||²≤2||D_i z_j||²+2||D_j z_i||²` and `ΣD_j²≤b²r²I`. The precision bounds follow from `A²≤AGA=K≤gA²`. The frequency bound follows from `G^{1/2}KG^{1/2}≥r²G≥r²I`.

Differentiating `K=C^*C` and using (8) gives

\[
\bigl\|(\delta K)_\delta\bigr\|_{\rm col}
\le\sqrt N(\sqrt2+\sqrt7)kr.
\tag{10}
\]

For example, the column with entries `(δC)^*C` has norm at most `sqrt(2N)||C||`; the column with entries `C^*δC` has norm at most `sqrt(7N)||C||`.

Put `M=De^{-1}`. Only transverse block derivatives are being taken, so `δM=E_δe^{-1}`. Equations (7) and `e≥rI` give

\[
\bigl\|(\delta M)_\delta\bigr\|_{\rm col}\le\frac{\sqrt{8N}}r,
\qquad
\bigl\|((\delta M)^*)_\delta\bigr\|_{\rm col}\le\frac{\sqrt N}r,
\]
\[
\bigl\|(\delta G)_\delta\bigr\|_{\rm col}
\le\frac{b\sqrt N}{r}(\sqrt8+1).
\tag{11}
\]

The two terms in `δG=δM M^*+MδM^*` give the displayed bound. No scalar sum of individual operator norms, which would introduce an extra rank factor, is used.

## Precision derivative

Let

\[
\mathcal L=A^{1/2}GA^{1/2},\quad
B_\delta=A^{-1/2}\delta A A^{-1/2},\quad
Z_\delta=A^{-1/2}\delta K A^{-1/2}
-A^{1/2}\delta G A^{1/2}.
\tag{12}
\]

Differentiating the Riccati identity gives

\[
B_\delta\mathcal L+\mathcal L B_\delta=Z_\delta,
\qquad
B_\delta=\int_0^\infty e^{-t\mathcal L}Z_\delta e^{-t\mathcal L}\,dt.
\tag{13}
\]

The positive matrices `L` and `Ω=G^{1/2}AG^{1/2}` have the same spectrum, since they are the two Gram matrices of the invertible matrix `A^{1/2}G^{1/2}`. Thus `L≥rI`. Taking the direct-sum operator norm inside (13) yields

\[
\bigl\|(B_\delta)_\delta\bigr\|_{\rm col}
\le\frac1{2r}\bigl\|(Z_\delta)_\delta\bigr\|_{\rm col},
\qquad
\bigl\|(\delta A)_\delta\bigr\|_{\rm col}
\le c_A\sqrt N.
\tag{14}
\]

Indeed, (9)--(11) give `||(Z_δ)_δ||col≤k u sqrt(N)`, and multiplication by `A^{1/2}` on both sides contributes at most `||A||≤kr`. This proves the second bound with exactly the constant in (5).

For the coefficient

\[
W=e^{-2}D^*A,
\qquad
\delta W=e^{-2}E_\delta^*A+e^{-2}D^*\delta A,
\]
\[
\boxed{\quad
\bigl\|(\delta W)_\delta\bigr\|_{\rm col}
\le\frac{c_W\sqrt N}{r}.
\quad}
\tag{15}
\]

The first term is bounded by `k sqrt(N)/r` using (7); the second is bounded by `bc_A sqrt(N)/r` using (14) and `||e^{-2}D^*||≤b/r`. Fixed unitary identifications between real Hermitian and anti-Hermitian cross spaces change none of these bounds.

## Live moving term

Use the exact physical real maps `L_IK=[K,B_I]` and `C_YK=([K,Y_j])_{j≥2}`. In this paragraph only, write

\[
E=L_1^*L_1,\quad S=E+D^*D,\quad G=I+DE^{-1}D^*,\quad
\Xi[f]=\ell f-C_Y^*P_Bf,
\]
\[
\Pi_{\rm live}f=P_Yf-DS^{-1}\Xi[f],\qquad
\mathcal B_{\rm live}f=G^{1/2}\Pi_{\rm live}f-iN\Omega G^{-1/2}Yf.
\tag{16}
\]

The orbital charge `ell` contains the complete fermion and external generators. It may mix their factors. The exact momentum completion and its adjoint-correct divergence identity give

\[
q_{T_Y}+q_{\rm ang}+\langle V_{\rm lin}\rangle
=\frac1{2N}\|\mathcal B_{\rm live}f\|^2
+\frac1{2N}\|S^{-1/2}\Xi[f]\|^2
+\int(E_{\rm B}+\mathcal V_{\rm move})|f|^2,
\tag{17}
\]
\[
E_{\rm B}=\tfrac12\operatorname{Tr}_{\mathbb R}\Omega,
\qquad
\mathcal V_{\rm move}
=\frac12\operatorname{div}_B(C_YE^{-1}D^*AY).
\tag{18}
\]

The coefficient in (18) follows from the source formula by `S^{-1}D^*G=E^{-1}D^*` and `G^{1/2}ΩG^{-1/2}=GA`. All block derivatives in (16)--(18) remain live.

The map `C_Y` is independent of `B`, and its first spatial component is zero. In fixed real color coordinates, ad-invariance gives

\[
C_Y^*t^{ja}=-(\partial_{B_j^a}D)^*Y.
\tag{19}
\]

Equations (7), (15), and Cauchy--Schwarz over the physical derivative index therefore imply

\[
\begin{aligned}
|\mathcal V_{\rm move}(B,Y)|
&\le\frac12
\left(\sum_{j,a}|C_Y^*t^{ja}|^2\right)^{1/2}
\left(\sum_{j,a}|(\partial_{B_j^a}W)Y|^2\right)^{1/2}\\
&\le\frac{Nc_W}{2r}|Y|^2
\le\frac{Nq}{r^2}c_WL^2.
\end{aligned}
\tag{20}
\]

Only the absolute value is used; the real-identification signs in (19) cannot affect (20). The factor one half in (18) is retained in the physical real normalization.

## Actual form comparison

Let `H_ch` be the sum of the two complete ambient-normalized canonical child Hamiltonians and the free relative-center operator, before any child-singlet projection. Let `ε_f(B)` and `F_ex(B)=F_f(B)−ε_f(B)≥0` be the complete fast fermion minimum and excitation. For `0<ε,η<1`, define

\[
\mathcal E_{a,b,L,\varepsilon,\eta}
=\frac{Nq}{r^2}\left[
\frac74\frac{1-\varepsilon}{\varepsilon}L^4
+\left(\frac{16}{\eta}+c_W\right)L^2
\right],
\tag{21}
\]
\[
\Delta_{\rm curl}(B)
=\operatorname{Tr}_{\mathcal H}\sqrt{
 e^{-1}\!\left(\sum_{I<J}[D_I,D_J]^*[D_I,D_J]\right)e^{-1}}.
\tag{22}
\]

Then on the actual transformed compact equivariant core supported in (2)--(3),

\[
\boxed{
\begin{aligned}
q_{\widetilde H_{N,m}}[f]\ge{}&
(1-\varepsilon)q_{H_{\rm ch}}[f]
+\frac1{2N}\|\mathcal B_{\rm live}f\|^2
+\frac1{2N}\|S^{-1/2}\Xi[f]\|^2\\
&+(1-\eta)\langle f,F_{\rm ex}(B)f\rangle
+\langle f,[M_m(B)+M_m(Y)]f\rangle\\
&-\langle f,\Delta_{\rm curl}(B)f\rangle
-\mathcal E_{a,b,L,\varepsilon,\eta}\|f\|^2.
\end{aligned}
}
\tag{23}
\]

To prove it, apply the completed coherent curvature/full-fermion comparison. It spends exactly `εH_ch`, replaces the signed internal-curvature coupling and cross quartic by a loss at most `(1−ε)V_Y/ε`, and spends `ηF_ex` to bound the full mixed Yukawa term by `8N|Y|²/(ηr)`. On the eight-coordinate cap, `V_Y≤(7/4)NqL^4/r²`; this accounts for the first two constants in (21). Apply the exact live identity (17), estimate (20), and then the frozen spectral inequality `E_B+ε_f≥−Δ_curl`. The last inequality is a pointwise statement about the actual coefficient matrices and is valid inside the live form; no block derivative is frozen in this use.

Thus the child kinetic, quartic, and slow Yukawa terms all have the common coefficient `1−ε`. The fast kinetic terms have their exact coefficients inside (16)--(17), the complete fast scalar zero point is canceled before the curvature defect is retained, and the fast fermion excitation has coefficient `1−η`. Both mass terms keep coefficient one. There is no discarded bare block kinetic term and no bound on the external charge.

Since `N≤2p`, the scalar allowance in (21) is at most the displayed bracket times `2pq/r²`. The constants may grow with `a` and `b`; this is not an ordered-gap-only estimate.

## Curvature restriction and closure

Fix `ρ≥0`. If the background domain additionally satisfies

\[
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]
\le\frac{\rho^2}{r^2}I_{\mathcal H},
\tag{24}
\]

then

\[
\Delta_{\rm curl}(B)\le\frac{\rho pq}{r^2}.
\tag{25}
\]

Under (24), equation (23) therefore has the extensive scalar remainder `E_{a,b,L,ε,η}+ρpq/r²`. Commuting backgrounds satisfy (24) with zero curvature; use `ρ>0` when defining a nonempty open Dirichlet domain by a strict commutator restriction. This is an additional restriction and has not been proved to cover the required configuration region.

Even without (24), the box makes `Δ_curl` bounded for fixed `N,r,a,b`. For example, putting `S_9=Σ_{I=1}^9D_I²≤(a²+b²)r²I`, the elementary inequality for each commutator gives

\[
\sum_{I<J}[D_I,D_J]^*[D_I,D_J]
\le2\|S_9\|S_9,
\qquad
\Delta_{\rm curl}\le\sqrt2(a^2+b^2)pqr.
\tag{26}
\]

For the first inequality expand `||[D_I,D_J]v||²≤2||D_ID_Jv||²+2||D_JD_Iv||²` and sum the unordered pairs, then enlarge to all ordered pairs.

The common core inequality extends to the actual Dirichlet form closure. Each of the two first-order columns in (16) has smooth coefficients and a densely defined formal adjoint on this core, hence is closable. The complete child form and all other retained positive multiplication forms are closed after their core closures. Equations (21) and (26) provide a bounded scalar lower correction, so (23) bounds the sum of all retained nonnegative forms by the physical form plus a fixed multiple of the norm. Applying the inequality to differences of a physical-core approximating sequence extends each retained term and passes the inequality to the limit. This argument works with arbitrary boundary regularity of the invariant open domain and with arbitrary finite external factors.

## Scope

Equation (23) is a genuine complete live quadratic-form comparison on (2)--(3), and (24)--(25) specify when every negative remainder is extensive. The geometry is broader in some directions than a narrow scalar-center cone, but it is not a global configuration-space cover. In particular, `e≤arI`, `||D||≤br`, the row/column cap, and any imposed commutator-column restriction are actual hypotheses.

The live annihilation square still differentiates the block variables. Its positive presence does not imply a tensor-product fast heat factor or a rank-uniform excitation estimate relative to a fixed reference oscillator. The prescribed thermal limits and coefficient remain open.
