# Ordered bosonic squeeze

An exact equivariant coordinate squeeze converts the positive axial curl oscillator to a fixed bosonic occupation grading on the complete fast Hilbert space. Its child-derivative cost is controlled through the complete canonical child supercharges, with an extensive scalar allowance. The arbitrary bounded spectral box gives a uniform result for bounded minority rank. An additional explicit smallness condition on the transverse differences removes that rank restriction while allowing noncentral axial blocks of arbitrary fixed spectral width.

The complete charged frozen excitation also controls the same reference occupation with coefficient `1/√(1+b²)`, independently of finite external charge. The orbital remainder pays for the charge shift. These statements retain the actual transformed row/column cap; they do not remove the block derivatives from the live angular square by themselves.

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the objective and normalization. The proof uses the completed [live curl comparison](ordered-live-curl-comparison.md), [Gaussian precision estimate](ordered-gaussian-fisher.md), [complete child supersquare](coherent-curvature-form.md), and [bosonic half-density calculation](two-block-bosonic-squeeze.md). The new all-spatial derivative, charged coercivity, and row/column Riccati arguments passed the [independent review](ordered-bosonic-squeeze-review.md).

## Exact squeeze

Let `N=p+q`, `p≥q≥1`, `h=pq`, and `n_f=16h`. All matrices in the following operator formulas are in physical real coordinates. Use the actual positive axial curl and precision from the live comparison:

\[
rI\le e\le arI,\qquad \|D\|\le br,
\qquad G=I+De^{-2}D^*,\qquad AGA=K,
\]
\[
g=1+b^2,\qquad k=(a^2+2b^2)^{1/2},
\qquad \frac r{\sqrt g}I\le A\le krI.
\tag{1}
\]

Here `r>0` is a fixed reference scale, including when the relative center varies. Define

\[
S(B)=\sqrt r\,A(B)^{-1/2},\qquad
(\mathcal U_B f)(z)=\det_{\mathbb R}(S)^{1/2}f(Sz),
\]
\[
b_A=\nabla_Y+NAY,\qquad
b_0=\nabla_z+Nrz,\qquad
a_0=(2Nr)^{-1/2}b_0,\qquad N_0=r\sum_j a_{0,j}^*a_{0,j}.
\tag{2}
\]

The unitary maps the normalized actual Gaussian exactly to the scalar reference Gaussian. On the whole fast Hilbert space, not only its vacuum or a finite-degree sector,

\[
N_{\rm b}(B):=\frac1{2N}b_A^*G b_A,
\qquad
\boxed{\quad
\mathcal U_BN_{\rm b}(B)\mathcal U_B^{-1}
=a_0^*\mathcal L(B)a_0,
\qquad \mathcal L=A^{1/2}GA^{1/2}.
\quad}
\tag{3}
\]

Indeed, `AS=rS^{-1}` and the old annihilation column transforms to `S^{-1}b_0`. The two Gram matrices `L` and `Ω=G^{1/2}AG^{1/2}` have the same spectrum. Therefore

\[
rI\le\mathcal L\le k\sqrt g\,rI,
\qquad
\boxed{\quad N_0\le\mathcal U_BN_{\rm b}(B)\mathcal U_B^{-1}
\le k\sqrt g\,N_0.\quad}
\tag{4}
\]

The right side of (3) preserves the reference occupation grading. Residual conjugation covariance of `A` makes the coordinate unitary equivariant. Its reference vacuum is residual trivial.

The physical cap transforms exactly to

\[
\rho(S(B)z)\le\frac L{\sqrt r},
\qquad
\rho(Y)=\max\left\{
\left\|\sum_jZ_jZ_j^*\right\|^{1/2},
\left\|\sum_jZ_j^*Z_j\right\|^{1/2}\right\}.
\tag{5}
\]

It is not legitimate to replace this with `ρ(z)≤L/√r`. Since `||S^{-1}||≤√k`, the exact transformed cap implies the weaker physical Hilbert–Schmidt bound

\[
|z|^2\le k|Y|^2\le\frac{2kqL^2}{r}.
\tag{6}
\]

## All block derivatives

The canonical live comparison estimates only transverse block derivatives, because its moving divergence has no axial component. The squeeze differentiates every one of the nine block coordinates. Let `i=(I,a)` include the relative central color direction and let `δ` denote this complete derivative family. The physical color identity remains `Σ_aT_a²=NI`.

For the full curl derivative,

\[
\sum_i(\delta_iC)^*\delta_iC=8NI,
\qquad
\sum_i\delta_iC(\delta_iC)^*\le2NI.
\tag{7}
\]

The additional axial derivative contributes `NI` on every input slot, and `NI` on the eight axial output slots; the transverse contributions were already `7NI` and `2NI` respectively. Hence

\[
\|(\delta_iK)_i\|_{\rm col}
\le(\sqrt2+\sqrt8)kr\sqrt N.
\tag{8}
\]

Put `M=De^{-1}`. Transverse derivatives have `δM=E_i e^{-1}`, whereas axial derivatives have `δM=−M T_a e^{-1}`. The two operator sums give

\[
\|(\delta_iM)_i\|_{\rm col}
\le\frac{\sqrt{8+b^2}\sqrt N}{r},
\qquad
\|((\delta_iM)^*)_i\|_{\rm col}
\le\frac{\sqrt g\sqrt N}{r},
\]
\[
\|(\delta_iG)_i\|_{\rm col}
\le\frac{b(\sqrt{8+b^2}+\sqrt g)\sqrt N}{r}.
\tag{9}
\]

The reviewed Sylvester proof for the Riccati derivative now yields

\[
u_9=\sqrt g(\sqrt2+\sqrt8)
+b(\sqrt{8+b^2}+\sqrt g),\qquad
c_9=\frac{k^2u_9}{2},
\]
\[
\boxed{\quad
\|(\delta_iA)_i\|_{\rm col}\le c_9\sqrt N.
\quad}
\tag{10}
\]

Each derivative is self-adjoint, so its row norm has the same bound. No separate sum of individual operator norms is used.

## Clifford derivative

Let `c_{α,I,a}=Σ_βΓ^I_{αβ}ψ_β^a` be the actual slow coefficients. For fixed `α`, their anticommutator is `δ_{IJ}δ_{ab}`: the off-diagonal spatial case follows because `Γ^IΓ^J` is antisymmetric and has zero diagonal.

For fixed spatial index, write `M_I=Σ_ac_{α,I,a}T_a`. The completed [adjoint-Majorana/fundamental-color estimate](two-block-covariant-kinetic.md#internal-supercharge-curvature) bounds each block-traceless summand squared by `2p` or `2q`. Their slow Clifford factors anticommute and their left/right color actions commute, so their squares add. The relative-center term also anticommutes with their sum and has square `N/(2pq)`. Thus the convenient uniform bound is

\[
\|M_I\|\le2\sqrt N.
\tag{11}
\]

This includes rank-one children; absent traceless summands are simply zero. Contracting the curl derivative with the slow coefficients gives axial norm at most `2√N` and transverse squared norm at most `56N`, since each input slot appears in seven pairs. Therefore

\[
\left\|\sum_i c_{\alpha i}\delta_i C\right\|\le\sqrt{60N},
\qquad
\left\|\sum_i c_{\alpha i}\delta_i K\right\|\le2k\sqrt{60}\,r\sqrt N.
\tag{12}
\]

Likewise the product formula for `δM` gives contracted norm at most `2(√8+b)√N/r`; differentiating `G` costs another factor `2b`. The same Riccati Sylvester inverse commutes with the slow coefficients. It follows that

\[
c_{\rm Cl}=k^2\left[\sqrt{60g}+2b(\sqrt8+b)\right],
\qquad
\boxed{\quad
\left\|\sum_i c_{\alpha i}\delta_iA\right\|
\le c_{\rm Cl}\sqrt N.
\quad}
\tag{13}
\]

## Squeeze connection

Put `J_i=S^{-1}δ_iS`. Differentiating the negative square root gives the ordered resolvent formula

\[
J_i=-\frac1\pi A^{1/2}\int_0^\infty
t^{-1/2}(A+t)^{-1}(\delta_iA)(A+t)^{-1}\,dt.
\tag{14}
\]

Its scalar majorant on the box is

\[
\frac12\|A\|^{1/2}\lambda_{\min}(A)^{-3/2}
\le\frac f r,\qquad f=\frac{\sqrt k\,g^{3/4}}2.
\]
\[
\lambda=f c_9,\qquad \mu=f c_{\rm Cl}.
\tag{15}
\]

Consequently both operator row and column of `J_i` have norm at most `λ√N/r`, and its fixed-supercharge Clifford contraction has norm at most `μ√N/r`.

There is also a dimension-independent bound for one Hilbert–Schmidt block variation `H`. The elementary difference bound gives `||δ_HC||≤2|H|` and `||δ_HG||≤2b√(2g)|H|/r`. The Riccati equation therefore implies

\[
\|\delta_HA\|\le d_A|H|,
\qquad d_A=k^2\sqrt g(2+\sqrt2 b),
\qquad
\|J_H\|\le\frac{f d_A}{r}|H|.
\tag{16}
\]

On the actual transformed cap (5), its derivative row obeys

\[
v_*^2:=\sup_{B,z}\|H\longmapsto J_Hz\|^2
\le\frac{2kq f^2d_A^2L^2}{r^3}.
\tag{17}
\]

This is where the remaining factor `q` enters.

Conjugating a block derivative gives the anti-Hermitian half-density generator

\[
\mathcal U_B\partial_i\mathcal U_B^{-1}=\partial_i+\mathsf M_i,
\qquad
\mathsf M_i=(T_i z)\cdot\nabla_z+\frac12\operatorname{Tr}_{\mathbb R}T_i,
\qquad T_i=-J_i.
\tag{18}
\]

Define the connection-only child supercharge column

\[
\mathsf L_\alpha=-\frac i{\sqrt N}\sum_i c_{\alpha i}\mathsf M_i,
\qquad
\mathcal E_{\rm sq}=\frac1{16}\sum_\alpha\mathsf L_\alpha^*\mathsf L_\alpha.
\tag{19}
\]

The exact annihilation/half-density calculation in the completed squeeze source, now with row and column constant `λ` and Clifford constant `μ`, gives

\[
C_{\rm sq}=\frac52\lambda^2+\mu^2,
\qquad
\boxed{\quad
\mathcal E_{\rm sq}
\le\left(v_*^2+\frac{C_{\rm sq}}{r^3}\right)N_0
+\frac{C_{\rm sq}n_{\rm f}}{2r^2}.
\quad}
\tag{20}
\]

For clarity, the half-density square alone contributes `(v_*²+2λ²/r³)N_0+λ²n_f/r²`. The Clifford commutator has matrix coefficient bounded by `(32μ²+16λ²)N/r²`; its linear-vector-field form contributes at most `(μ²+λ²/2)(N_0+n_fr/2)/r³`. Their sum is exactly (20). This avoids a squared trace cost and holds on every fast state supported in the cap, with arbitrary slow/fast correlations.

Combining (17) and (20), set

\[
\beta_q=C_{\rm sq}+2kq f^2d_A^2L^2.
\]
\[
\boxed{\quad
\mathcal E_{\rm sq}
\le\frac{\beta_q}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}.
\quad}
\tag{21}
\]

## Complete child comparison

Let `H_ch,m` contain both complete ambient-normalized children, the free relative center, all slow fermions, and the original block mass. The squeeze commutes with its slow superpotential and block mass. Conjugating each full child supercharge therefore adds precisely (19). For `0<θ<1`,

\[
\boxed{\quad
\mathcal U_BH_{{\rm ch},m}\mathcal U_B^{-1}
\ge\theta H_{{\rm ch},m}
-\frac{\theta}{1-\theta}
\left[\frac{\beta_q}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}\right].
\quad}
\tag{22}
\]

In particular, for any `κ,ν>0`, the whole auxiliary form obeys

\[
\boxed{\quad
\mathcal U_B(\kappa H_{{\rm ch},m}+\nu N_{\rm b})\mathcal U_B^{-1}
\ge\kappa\theta H_{{\rm ch},m}
+\left(\nu-\frac{\kappa\theta\beta_q}{(1-\theta)r^3}\right)N_0
-\frac{8\kappa\theta C_{\rm sq}}{1-\theta}\frac{pq}{r^2}.
\quad}
\tag{23}
\]

For example, `θ=1/2` and `r³≥2κβ_q/ν` retain `κH_ch,m/2+νN_0/2` with scalar allowance `8κC_sq pq/r²`. Thus all constants are independent of the larger block rank when `q` is fixed. A growing `q` requires `r³` to grow at least proportionally to `q` within this proved bound.

No bare child kinetic term is spent. Every child kinetic, quartic, and signed Yukawa term has the same coefficient. A retained fast regulator transforms exactly to `Nm²|S(B)z|²/2`, which is at least `Nm²|z|²/(2k)` and remains nonnegative.

## Domain and limitation

All identities first hold on the smooth compact equivariant core of the exactly transformed domain (5), including any invariant open block restrictions. The coordinate map is a smooth fiberwise unitary diffeomorphism. Its transformed domain may depend on the block variable.

The auxiliary form `κH_ch,m+νN_b` is nonnegative before and after conjugation. By (4), its conjugate controls `νN_0`; by (22), it then controls the complete reference child form as well. The reverse core estimate follows from `||Q+L||²≤2||Q||²+2||L||²`, (4), and (21). Thus the two joint form norms are equivalent on this transformed core, with finite constants at each fixed parameter set and rank. Core approximation extends (22)–(23) to the corresponding Dirichlet form closures. A positive final excitation coefficient additionally gives the usual direct coercive lower comparison. No boundary regularity or product-domain hypothesis is needed.

The form in (23) contains the uncharged frozen curl excitation. The actual live square also contains the orbital charge and `C_Y^*P_B`; those terms do not disappear under this squeeze. Equation (23) is an ingredient for, rather than a substitute for, their coherent estimate.

On the arbitrary box, the unresolved rank-uniform step for growing `q` is

\[
\|H\longmapsto J_Hz\|
\stackrel{?}{\le}\frac{C(a,b)}r\,\|Y\|_{\rm rc},
\qquad Y=S(B)z.
\tag{24}
\]

It would replace (17) by a constant times `L²/r³`, without `q`, and thereby make (23) uniform at fixed large `r`. The Hilbert-space spectral bounds and operator-column estimate do not imply (24): the resolvent and Riccati propagators must also be controlled in the matrix row/column norm. The new sufficient condition proving this estimate is recorded below.

## Charged frozen coercivity

The complete charged frozen excitation has a uniform reference-number lower bound. In this paragraph use the exact physical maps `L_IK=[K,B_I]`, `D=(L_2,...,L_9)`, and `E=L_1^*L_1=e²` under the fixed cross-space identification. Write `S_ang=E+D^*D` for angular inertia, reserving `S` for the squeeze. Let `ell` be any finite Hermitian orbital charge column, including its complete slow/fast fermion and external factors. Set

\[
a_A=\frac1{\sqrt{2N}}A^{-1/2}P_Y
-i\sqrt{\frac N2}A^{1/2}Y,
\qquad
v=\frac1{\sqrt{2N}}A^{-1/2}DS_{\rm ang}^{-1}\ell,
\]
\[
q_{\rm orb}[f]=\frac1{2N}\|S_{\rm ang}^{-1/2}\ell f\|^2.
\tag{25}
\]

The complete frozen excitation has the exact identity

\[
q_{N_{\rm b}^{\ell}}[f]
=\|\mathcal L^{1/2}(a_A-v)f\|^2+q_{\rm orb}[f].
\tag{26}
\]

The exact block-square completion, now applied to the column `u=(P_Y−iNAY)f`, gives a sharper bound than separately estimating the charge shift:

\[
q_{N_{\rm b}^{\ell}}[f]
=\frac1{2N}\left(\|u\|^2+
\|E^{-1/2}(\ell f-D^*u)\|^2\right)
\ge\frac1{2N}\|u\|^2
=\|A^{1/2}a_Af\|^2.
\]
Using `A≥rI/√g` and the exact squeeze therefore yields

\[
\boxed{\quad
\mathcal U_BN_{\rm b}^{\ell}\mathcal U_B^{-1}
\ge\gamma_b N_0,
\qquad \gamma_b=\frac1{\sqrt g}.
\quad}
\tag{27}
\]

The phase convention for `a_A` differs by `−i` from (2), which changes neither the number operator nor the bound. This proof uses no commutation between distinct charge components and no charge norm. It remains valid after a block-dependent finite fermion dressing, because the frozen form contains no block derivative. Keeping the orbital term until after the exact square completion is essential.

Combining (27) with (22), for `κ,ν>0`, gives the charged version of (23), with reference excitation coefficient

\[
\nu\gamma_b-\frac{\kappa\theta\beta_q}{(1-\theta)r^3}.
\tag{28}
\]

The scalar allowance is unchanged. The same lower-bound closure argument works: nonnegativity of the conjugated child and (27) first control the reference excitation, and (22) then controls the complete reference child. Any finite coefficient space is allowed; no estimate depending on its charge norm occurs in the lower comparison.

## Uniform small-transverse regime

The [row and column precision argument](#row-and-column-precision) below establishes the required stronger estimate under

\[
0\le b\le\frac1{32(a+1)},\qquad a\ge1.
\tag{29}
\]

The axial blocks can be noncentral and have any fixed width `a`; they can fail to commute with the transverse blocks. Thus (29) is a genuine small-transverse-size hypothesis rather than a narrow perturbation of a scalar center in every direction.

Here is the mechanism and its constants. Put `E_0=I_8⊗e`, `P=De^{-2}D^*`, and `Q=C_t^*C_t`. In the induced row/column operator norm, `||P||≤s`, `||Q||≤sr²`, with `s=64b²≤1/[16(a+1)²]`. Ordered factorization gives `||e^{-tE_0}||rc≤e^{-rt}`. The Riccati equation for `A=E_0+X` is a contraction on `||X||rc≤r/2` through

\[
X=\int_0^\infty e^{-tE_0}
\left(Q-E_0PE_0-X^2-XPE_0-E_0PX-XPX\right)e^{-tE_0}\,dt.
\]

The ball-map bound is `r[s(1+(a+1/2)²)+1/4]/2≤5r/32`; its Lipschitz constant is below one. Iteration preserves Hilbert self-adjointness, and the small row/column norm implies `A≥rI/2` through spectral radius, identifying the fixed point with the actual positive Riccati solution.

The resulting semigroup gives

\[
\|A^{-1/2}\|_{\rm rc}\le\sqrt{2/r},
\qquad
\|A^{1/2}\|_{\rm rc}\le\sqrt2(a+1/2)\sqrt r.
\]

Differentiating the actual Riccati equation, with the left Sylvester propagator in Hilbert norm and the right one in row/column norm, gives the rectangular-output estimate `||(∂_H A)Y||HS≤12a ρ(Y)||H||phys`. Its physical real output is larger by `√2`. The fractional-power derivative then gives

\[
\|J_H z\|_{\rm phys}
\le\frac{24\sqrt k\,a}{r}\rho(z)\|H\|_{\rm phys}
\le\frac{D_{\rm sq}}r\rho(Y)\|H\|_{\rm phys},
\]
\[
D_{\rm sq}=24\sqrt{2k}\,a(a+1/2),
\qquad Y=Sz.
\tag{30}
\]

The last inequality uses `||S^{-1}||rc≤√2(a+1/2)`; it does not replace the transformed cap. Therefore the genuinely rank-uniform version of (21) is

\[
\beta_*=C_{\rm sq}+D_{\rm sq}^2L^2,
\qquad
\boxed{\quad
\mathcal E_{\rm sq}
\le\frac{\beta_*}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}.
\quad}
\tag{31}
\]

Every occurrence of `β_q` in (22), (23), and the charged coefficient (28) may now be replaced by `β_*`, independently of both block ranks. In particular, `θ=1/2` and `r³≥2κβ_*/(νγ_b)` retain `κH_ch,m/2+νγ_bN_0/2` with scalar allowance `8κC_sq pq/r²` on the full fast Hilbert space and exact moved cap.

## Row and column precision

This section proves the rank-uniform matrix-norm estimate used in (29)–(31). In this section only, `E=I_8⊗e`; it is not the angular inertia. All Hilbert–Schmidt norms on rectangular tuples in this section use the complex rectangular convention. A block variation always has its full physical Hilbert–Schmidt norm. The physical real cross output is `√2` times the rectangular output.

### Statement

Let `E=I_8 tensor e`, let `C_t` be the transverse curl, and retain

\[
rI\le e\le arI,\qquad \|D\|_{2\to2}\le br,
\qquad a\ge1,\qquad 0\le b\le\frac1{32(a+1)}.
\]

Set `P=De^{-2}D*`, `Q=C_t*C_t`, so that `G=I+P`, `K=E^2+Q`, and `AGA=K`. For tuples of any fixed spatial length use the rectangular row and column norm `ρ` from (5), extended to that tuple length. Then

\[
\|A-E\|_{\mathrm{rc}\to\mathrm{rc}}\le\frac r2,
\qquad
\|A^{-1/2}\|_{\mathrm{rc}\to\mathrm{rc}}
\le\sqrt{\frac2r},
\qquad
\|A^{1/2}\|_{\mathrm{rc}\to\mathrm{rc}}
\le\sqrt2\left(a+\frac12\right)\sqrt r.
\tag{R1}
\]

For every Hermitian block variation `H`, including its first spatial component and relative central component, and every rectangular axial tuple `Y`,

\[
\boxed{\| (\partial_H A)Y\|_{\mathrm{HS}}
\le12a\,\|Y\|_{\mathrm{rc}}\|H\|_{\mathrm{HS}}.}
\tag{R2}
\]

The physical real cross norm is `sqrt(2)` times the displayed output norm. Thus `12 sqrt(2) a`, or the conservative constant `17a`, proves the same estimate with a physical real cross output. All constants are independent of the block ranks.

### Elementary norm

For a Hermitian difference operator `T Z=U Z-Z V`, let the spectral intervals of `U,V` have centers `u,v` and radii `s,t`. Its Hilbert operator norm is `|u-v|+s+t`. Choosing a common scalar shift between `u` and `v` gives

\[
\|U-cI\|+\|V-cI\|=|u-v|+s+t=\|T\|_{2\to2}.
\]

Left and right multiplication act on every rectangular tuple in row and column norm with their usual matrix operator bounds. Consequently

\[
\|T\|_{\mathrm{rc}\to\mathrm{rc}}\le\|T\|_{2\to2}.
\tag{R3}
\]

A scalar matrix on the spatial index has its ordinary Hilbert operator bound in row and column norm. Writing the column `D`, its adjoint, the curl `C_t`, and its adjoint as sums of their eight spatial coefficient maps therefore gives the conservative bounds

\[
\|D\|_{\mathrm{rc}},\ \|D^*\|_{\mathrm{rc}},
\ \|C_t\|_{\mathrm{rc}},\ \|C_t^*\|_{\mathrm{rc}}
\le8br.
\tag{R4}
\]

Here each exterior multiplication or exterior contraction coefficient has spatial Hilbert norm one. For `e Z=B_1^+ Z-ZB_1^-`, ordering gives

\[
e^{-te}Z=e^{-tB_1^+}Ze^{tB_1^-},\qquad
\|e^{-tE}\|_{\mathrm{rc}}\le e^{-rt},\qquad
\|E\|_{\mathrm{rc}}\le ar.
\tag{R5}
\]

In particular `||e^{-1}||rc <= r^{-1}`. With `s=64b^2`, (R4)--(R5) imply

\[
\|P\|_{\mathrm{rc}}\le s,\qquad
\|Q\|_{\mathrm{rc}}\le sr^2,\qquad
s\le\frac1{16(a+1)^2}.
\tag{R6}
\]

### Riccati contraction

On the Banach algebra of operators on the rectangular tuple space equipped with row and column norm, define

\[
\mathcal T_E(F)=\int_0^\infty e^{-tE}F e^{-tE}\,dt,
\qquad \|\mathcal T_E\|\le\frac1{2r}.
\]

Writing `A=E+X`, the Riccati equation is equivalent to

\[
X=\mathcal T_E\bigl(Q-EPE-X^2-XPE-EPX-XPX\bigr).
\tag{R7}
\]

On `||X||rc <= r/2`, the right side divided by `r` has norm at most

\[
\frac12\left[s\left(1+\left(a+\frac12\right)^2\right)+\frac14\right]
\le\frac5{32}<\frac12.
\]

The last inequality uses `1+(a+1/2)^2 <= (a+1)^2` for `a>=1`.

Its Lipschitz constant is at most

\[
\frac12+s\left(a+\frac12\right)
\le\frac12+\frac1{16(a+1)}<1.
\tag{R8}
\]

Iteration from zero remains Hilbert self-adjoint. The resulting fixed point is Hilbert self-adjoint as well; its Hilbert operator norm is at most its row and column operator norm, because its spectral radius equals its Hilbert operator norm. Thus `E+X >= rI/2`. Uniqueness of the positive Riccati solution identifies this fixed point with the actual precision.

The bounded perturbation expansion for `E+X` and (R5) now gives

\[
\|e^{-tA}\|_{\mathrm{rc}}\le e^{-rt/2},\qquad
\|(A+u)^{-1}\|_{\mathrm{rc}}\le(u+r/2)^{-1}.
\tag{R9}
\]

The Laplace representation for the negative half power proves its bound in (R1). Multiplication by `A`, whose row and column operator norm is at most `(a+1/2)r`, proves the positive half-power bound.

### Coefficient derivative

Write `h_1=||H_1||HS`, `h_t^2=sum_{j>=2}||H_j||HS^2`, and `h^2=h_1^2+h_t^2`. Rectangular row and column Cauchy--Schwarz gives

\[
\|\dot e\,Y\|_{\mathrm{HS}}\le\sqrt2 h_1\|Y\|_{\mathrm{rc}},
\qquad
\|\dot D\,Z\|_{\mathrm{HS}}\le\sqrt2 h_t\|Z\|_{\mathrm{op}},
\qquad
\|\dot D^*Y\|_{\mathrm{HS}}\le\sqrt2 h_t\|Y\|_{\mathrm{rc}}.
\tag{R10}
\]

The first inequality also holds when `e` acts diagonally on a spatial tuple. For the full curl and its adjoint,

\[
\|\dot C Y\|_{\mathrm{HS}}\le2h\|Y\|_{\mathrm{rc}},
\qquad
\|\dot C^*W\|_{\mathrm{HS}}\le\sqrt{18}\,h\|W\|_{\mathrm{rc}}.
\tag{R11}
\]

For the first bound, the transverse square sum is at most `4 h_t^2 ||Y||rc^2`, and the axial square sum is at most `2 h_1^2 ||Y||rc^2`. For the second, each of the eight transverse output components is bounded by `sqrt(2) h_t ||W||rc`; combining that `4h_t` bound with the axial `sqrt(2)h_1` bound gives `sqrt(18)h`.

Put `g=1+b^2`, `k=sqrt(a^2+2b^2)`. Since `||C||rc <= (a+8b)r` and `||C*||2->2 <= kr`, differentiation of `K=C*C` yields

\[
\|\dot K Y\|_{\mathrm{HS}}
\le d_K r h\|Y\|_{\mathrm{rc}},
\qquad
d_K=\sqrt{18}(a+8b)+2k.
\tag{R12}
\]

For `M=De^{-1}`, retain the exact ordered formulas

\[
\dot M=(\dot D-M\dot e)e^{-1},
\qquad
\dot M^*=e^{-1}(\dot D^*-\dot e M^*).
\]

Using `||M||2->2 <= b`, `||M*||rc <= 8b`, and (R10), one obtains

\[
\|\dot M Z\|_{\mathrm{HS}}
\le\frac{\sqrt{2g}}r h\|Z\|_{\mathrm{op}},
\qquad
\|\dot M^*Y\|_{\mathrm{HS}}
\le\frac{\sqrt{2(1+64b^2)}}r h\|Y\|_{\mathrm{rc}}.
\]

Therefore

\[
\|\dot G Y\|_{\mathrm{HS}}
\le\frac{d_G}r h\|Y\|_{\mathrm{rc}},
\qquad
d_G=\sqrt2 b\left(8\sqrt g+\sqrt{1+64b^2}\right)\le18b.
\tag{R13}
\]

The final inequality uses the stated smallness condition, which implies `g<=2` and `64b^2<=1`.

### Precision derivative

The exact differentiated equation is

\[
(AG)\dot A+\dot A(GA)=R,
\qquad R=\dot K-A\dot G A.
\tag{R14}
\]

Since `||A||2->2 <= kr` and (R1) bounds its row and column norm,

\[
\|R Y\|_{\mathrm{HS}}
\le d_R r h\|Y\|_{\mathrm{rc}},
\qquad
d_R=d_K+k\left(a+\frac12\right)d_G.
\tag{R15}
\]

Both `AG` and `GA` differ from `E` in row and column operator norm by at most

\[
r\left[\frac12+s\left(a+\frac12\right)\right]\le\frac9{16}r.
\]

Hence `||exp(-tGA)||rc <= exp(-7rt/16)`. On the Hilbert space, `AG=G^{-1/2} Omega G^{1/2}` with `Omega>=rI`, so `||exp(-tAG)||2->2 <= sqrt(g) exp(-rt)`. The exact Sylvester integral gives

\[
\dot A Y=\int_0^\infty e^{-tAG}R e^{-tGA}Y\,dt,
\qquad
\|\dot A Y\|_{\mathrm{HS}}
\le\frac{16}{23}\sqrt g\,d_R h\|Y\|_{\mathrm{rc}}.
\tag{R16}
\]

For a simple constant, use `b<=1/64`, `k<=sqrt(2)a`, `g<=2`, and `d_G<=18b`. Then

\[
d_K\le\left(\frac98\sqrt{18}+2\sqrt2\right)a,
\qquad
k\left(a+\frac12\right)d_G\le\frac9{16}\sqrt2\,a,
\]

so `sqrt(g)d_R <= 95a/8 < 12a`. This proves (R2), even after discarding the improvement `16/23`.

### Fractional derivative

The same proof also controls the derivatives of the half powers. Using (R2), the two resolvent bounds with lower scale `r/2`, and the usual positive-matrix resolvent formula gives

\[
\| (\partial_H A^{-1/2})Y\|_{\mathrm{HS}}
\le\frac{12\sqrt2 a}{r^{3/2}}h\|Y\|_{\mathrm{rc}},
\qquad
\| (\partial_H A^{1/2})Y\|_{\mathrm{HS}}
\le\frac{6\sqrt2 a}{\sqrt r}h\|Y\|_{\mathrm{rc}}.
\tag{R17}
\]

Here the left resolvent uses the Hilbert lower bound `A>=r/sqrt(g)>=r/2`, while the right resolvent uses (R9). In particular

\[
\|A^{1/2}(\partial_H A^{-1/2})Y\|_{\mathrm{HS}}
\le\frac{12\sqrt{2k}a}{r}h\|Y\|_{\mathrm{rc}}.
\tag{R18}
\]

## Scope

The result acts on every fast bosonic state with arbitrary slow/fast correlations and finite external coefficient factors. It preserves residual equivariance and compares complete canonical child forms. On the arbitrary box its proved excitation loss contains the smaller block rank. Condition (29) removes that dependence by an actual row/column functional-calculus estimate, and is an additional geometric hypothesis.

The coherent squeeze estimate combines with a separately justified live-to-frozen family comparison. It does not by itself bound the live `C_Y^*P_B` contribution, provide a global configuration cover, or establish any prescribed thermal limit. No claim of the full broad-box row/column estimate is made for arbitrary transverse size.
