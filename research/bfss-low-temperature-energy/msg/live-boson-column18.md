# Live bosonic squeeze column

This derivation concerns the ordered spectral box and physical row/column cap in [ordered live curl comparison](../work/ordered-live-curl-comparison.md). It supplies an all-state squeeze estimate with an extensive scalar correction. On the stated physical cap alone, the excitation coefficient established here contains the smaller block rank `q`. Removing that factor requires an additional row/column functional-calculus estimate which is not proved here.

The full-spatial precision column constant below was derived by the parent investigator from the Riccati argument; the transverse version is already reviewed in the source. The half-density argument is the one in [two-block bosonic squeeze](../work/two-block-bosonic-squeeze.md), with its constants made abstract before insertion.

## Setting

Let `N=p+q`, `p≥q≥1`, `n_f=16pq`, and let `r>0` be fixed across the block domain. Set

\[
rI\le e\le arI,\qquad \|D\|\le br,\qquad
g=1+b^2,\qquad k=\sqrt{a^2+2b^2}.
\]

With `K=C^*C`, `G=I+De^{-2}D^*`, and positive `AGA=K`, the established bounds are

\[
\frac r{\sqrt g}I\le A\le krI,
\qquad \mathcal L=A^{1/2}GA^{1/2}\ge rI.
\]

The physical real fast vector is `Y`; in rectangular notation its eight entries are `Y_j=((0,Z_j),(Z_j^*,0))`. Define

\[
\rho(Y)=\max\left\{
\left\|\sum_j Z_jZ_j^*\right\|^{1/2},
\left\|\sum_j Z_j^*Z_j\right\|^{1/2}
\right\}.
\]

The cap `ρ(Y)≤L/√r` implies `|Y|²≤2qL²/r` in the physical real Hilbert--Schmidt normalization. Every block derivative below includes all nine spatial directions, both child traceless algebras, and the relative central direction. Let `i=(j,a)` index their fixed real orthonormal basis. The child Clifford coefficients satisfy

\[
\{c_{\alpha i},c_{\alpha l}\}=\delta_{il},
\qquad c_{\alpha i}^*=c_{\alpha i}.
\]

They commute with all coefficient matrices on the bosonic fast space.

## Complete-block Clifford bound

For fixed `α,j`, put

\[
M_j=\sum_a c_{\alpha,ja}T_a,
\qquad T_aZ=t^{a,+}Z-Zt^{a,-}.
\]

The reviewed adjoint-Majorana fundamental-color estimate gives

\[
\left\|\sum_{a\in\mathfrak{su}(n)}c_at_a\right\|^2<2n
\]

for `n≥2`; the sum is zero for `n=1`. Decompose the complete traceless block algebra orthogonally into `su(p)`, `su(q)`, and its relative central line. The normalized relative central generator acts on the rectangular color space by the scalar

\[
\tau=\sqrt{\frac q{pN}}+\sqrt{\frac p{qN}}
=\sqrt{\frac N{pq}}.
\]

Write `M_j=M_j^+−M_j^-+τc_0`. The Clifford coefficients belonging to the three orthogonal summands anticommute; the corresponding left and right color actions commute, and `τ` is scalar. Consequently the mixed terms in the square vanish exactly:

\[
M_j^2=(M_j^+)^2+(M_j^-)^2+\frac{\tau^2}{2}I.
\]

In particular,

\[
\|M_j\|^2
\le2p+2q+\frac N{2pq}
\le\frac52N<4N,
\qquad
\boxed{\ \|M_j\|\le2\sqrt N.\ }
\]

Thus inclusion of the relative center does not invalidate the conservative constant `2√N`. The argument uses the complete child Clifford space and no child-singlet restriction.

## Precision derivative input

The full-spatial operator-column bound is

\[
\left\|(\partial_iA)_i\right\|_{\rm col}
\le c_{\rm col}\sqrt N,
\]
\[
c_{\rm col}
=\frac{k^2}{2}\left[
\sqrt g(\sqrt2+\sqrt8)
+b\left(\sqrt{8+b^2}+\sqrt g\right)
\right].
\]

Every `∂_iA` is self-adjoint, so this is also its operator-row bound. Here is the independent Clifford contraction needed in addition to that column estimate. In the axial eight curl outputs, the contracted derivative is `M_1` on each input slot. For the twenty-eight transverse outputs, it is `M_i z_j−M_j z_i`. Therefore

\[
\|\partial_{\rm Cl}C\|^2
\le4N+2\cdot7\cdot4N=60N,
\qquad
\|\partial_{\rm Cl}K\|
\le2k\sqrt{60}\,r\sqrt N.
\]

For `M=De^{-1}`,

\[
\partial_{\rm Cl}M
=(M_2,\ldots,M_9)^{\mathsf T}e^{-1}
-De^{-1}M_1e^{-1},
\]
\[
\|\partial_{\rm Cl}M\|
\le\frac{2(\sqrt8+b)\sqrt N}{r},
\qquad
\|\partial_{\rm Cl}G\|
\le\frac{4b(\sqrt8+b)\sqrt N}{r}.
\]

Contracting the Riccati Sylvester identity with the Clifford coefficients is legitimate because those coefficients commute with `A`, `G`, and the Sylvester propagator. Using `\mathcal L≥rI` gives

\[
\boxed{\quad
\left\|\sum_i c_{\alpha i}\partial_iA\right\|
\le c_{\rm Cl}\sqrt N,
\qquad
c_{\rm Cl}=k^2\left[\sqrt{60g}+2b(\sqrt8+b)\right].
\quad}
\]

For a physical block variation `H`, the direct directional bounds are

\[
\|\partial_H C\|\le2\|H\|_{\rm HS},
\qquad
\|\partial_H M\|
\le\frac{\sqrt{2g}}r\|H\|_{\rm HS},
\qquad
\|\partial_HG\|
\le\frac{2b\sqrt{2g}}r\|H\|_{\rm HS}.
\]

For the first bound, the axial output costs at most `2|H_1|²` after squaring; the transverse curl costs at most `4|H_trans|²`. The second uses `||∂_H D||≤√2|H_trans|`, `||∂_H e||≤√2|H_1|`, and Cauchy--Schwarz in the two spatial parts. Hence Riccati differentiation also gives the rank independent directional Lipschitz bound

\[
\boxed{\quad
\|\partial_HA\|
\le d_A\|H\|_{\rm HS},
\qquad d_A=k^2\sqrt g(2+\sqrt2b).
\quad}
\]

This is a matrix operator norm bound. It does not yet bound the derivative applied to a vector by that vector's row/column norm.

## Squeeze and cap

Define

\[
S=\sqrt r\,A^{-1/2},\qquad
(\mathcal U_Bu)(z)=(\det_{\mathbb R}S)^{1/2}u(Sz),
\qquad Y=Sz.
\]

It is an equivariant unitary on the complete fast bosonic space. The Gaussian with precision `A` becomes the scalar Gaussian with precision `r`. Put

\[
b_0=\nabla_z+Nrz,
\qquad a_0=\frac{b_0}{\sqrt{2Nr}},
\qquad Q=\sum_j a_{0,j}^*a_{0,j},
\qquad N_0=rQ.
\]

For the frozen bosonic excitation, one has the exact identity

\[
\mathcal U_BN_{\rm b}(A,G)\mathcal U_B^{-1}
=\sum_{j,l}a_{0,j}^*\mathcal L_{jl}a_{0,l}
\ge N_0.
\]

This statement identifies the frozen excitation only; it does not remove block derivatives from the live annihilation square.

Set `J_i=S^{-1}∂_iS=A^{1/2}∂_iA^{-1/2}`. The resolvent formula

\[
J_i=-\frac1\pi A^{1/2}\int_0^\infty
t^{-1/2}(A+t)^{-1}(\partial_iA)(A+t)^{-1}\,dt
\]

has the scalar majorant

\[
\frac{\sqrt{kr}}{2(r/\sqrt g)^{3/2}}
=\frac fr,
\qquad f=\frac{\sqrt k\,g^{3/4}}2.
\]

Consequently, with `λ=f c_col`, `μ=f c_Cl`,

\[
\boxed{
\sum_iJ_i^*J_i\le\frac{\lambda^2N}{r^2}I,
\qquad
\sum_iJ_iJ_i^*\le\frac{\lambda^2N}{r^2}I,
\qquad
\left\|\sum_i c_{\alpha i}J_i\right\|
\le\frac{\mu\sqrt N}{r}.
}
\]

The same integral and the directional precision bound give

\[
v(B,z):=\|H\longmapsto J_Hz\|
\le\frac{f d_A}r|z|.
\]

The actual transformed cap is exactly

\[
\boxed{\ \rho(S(B)z)\le L/\sqrt r.\ }
\]

It is generally block dependent. Neither the original row/column cap nor a cap with the same parameter in `z` can be substituted for this formula. The established Hilbert-space spectral bounds imply only

\[
|z|^2=\frac1r\langle Y,AY\rangle
\le k|Y|^2\le\frac{2kqL^2}r,
\]
\[
\boxed{\quad
v(B,z)^2\le v_*^2
:=\frac{2kq f^2d_A^2 L^2}{r^3}
\quad}
\]

on that exact transformed domain.

## All-state dilation estimate

Conjugation of a child derivative produces

\[
\mathcal U_B\partial_i\mathcal U_B^{-1}
=\partial_i+\mathscr M_i,
\qquad
\mathscr M_i=(T_i z)\cdot\nabla_z+\frac12\operatorname{Tr}T_i,
\qquad T_i=-J_i.
\]

The half-density term makes `\mathscr M_i` skew-adjoint on the compact core even when `T_i` is not skew. Define

\[
q_i=Nr z^{\mathsf T}T_i z-\frac12\operatorname{Tr}T_i,
\qquad
B_i=(T_i z)\cdot b_0=\mathscr M_i+q_i.
\]

The exact identity

\[
B_i^*B_i
=\mathscr M_i^*\mathscr M_i-[\mathscr M_i,q_i]+q_i^2
\]

avoids a separate squared-trace cost. Both the row and the column bound on `J_i` give

\[
\sum_i[\mathscr M_i,q_i]
\le2Nr\frac{\lambda^2N}{r^2}|z|^2.
\]

The pointwise derivative-row bound gives

\[
\sum_i\|B_i u\|^2\le v_*^2\sum_j\|b_{0,j}u\|^2.
\]

Using the oscillator form bound `|z|²≤2N_0/(Nr²)+n_f/(Nr)`, one obtains

\[
\frac1{2N}\sum_i\mathscr M_i^*\mathscr M_i
\le\left(v_*^2+\frac{2\lambda^2}{r^3}\right)N_0
+\frac{\lambda^2n_f}{r^2}.
\]

For the contracted child derivative, set

\[
\mathcal E_{\rm sq}[u]
=\frac1{16N}\sum_\alpha
\left\|\sum_i c_{\alpha i}\mathscr M_i u\right\|^2.
\]

Writing `A_α=Σ_i c_{αi}T_i`, the commutator coefficient is

\[
Z=\sum_{\alpha,i,l}c_{\alpha i}c_{\alpha l}[T_i,T_l]
=2\sum_\alpha A_\alpha^2-16\sum_iT_i^2,
\]
\[
\|Z\|\le(32\mu^2+16\lambda^2)\frac N{r^2}.
\]

The commutator of the half-density generators is the half-density generator of the matrix commutator, up to the fixed representation sign; every matrix commutator has zero trace. The matrix-valued Cauchy--Schwarz estimate bounds the remaining signed first-order form by

\[
\frac{\|Z\|}{32Nr}
\left(N_0+\frac{n_f r}{2}\right).
\]

Therefore, putting `C_sq=(5/2)λ²+μ²`,

\[
\boxed{\quad
\mathcal E_{\rm sq}
\le\left(v_*^2+\frac{C_{\rm sq}}{r^3}\right)N_0
+\frac{C_{\rm sq}n_f}{2r^2}.
\quad}
\]

On the stated physical cap this is the explicit all-state estimate

\[
\boxed{\quad
\mathcal E_{\rm sq}
\le\frac{2kq f^2d_A^2L^2+C_{\rm sq}}{r^3}N_0
+\frac{8C_{\rm sq}pq}{r^2}.
\quad}
\]

The scalar correction is extensive. No bosonic occupation cutoff, vacuum projection, Gaussian averaging, or restriction of the child Clifford space was used.

## Coherent use and limitation

The squeeze acts only on fast bosons and commutes with the complete child superpotential and child Clifford coefficients. Its child connection is pure gauge on the complete fast space. Thus for `0<θ<1`, the supercharge inequality gives

\[
\mathcal U_BH_{\rm ch}\mathcal U_B^{-1}
\ge(1-\theta)H_{\rm ch}
-\frac{1-\theta}{\theta}\mathcal E_{\rm sq}.
\]

The common child coefficient applies coherently to the child kinetic, quartic, and Yukawa terms. Any nonnegative scalar mass term commuting with the squeeze is compatible with the same comparison. This formula by itself is not a comparison of the complete live physical operator.

The displayed fallback permits absorption of the squeeze excitation loss when `r³` is sufficiently large compared with `qL²`, with constants depending on `a,b` and the desired retained coefficient. It does not provide a uniform fixed-`r` estimate in a rank-first limit.

A sufficient missing estimate is

\[
\|H\longmapsto J_Hz\|
\le\frac{C(a,b)}r\rho(Sz).
\]

It would replace `v_*²` by `C(a,b)²L²/r³` and remove `q`. The Hilbert-space column estimate for `∂A` does not imply this: it controls Hilbert--Schmidt input vectors, while the required right input is in tuple row/column norm. In the narrow scalar-center source, separate resolvent and fractional-power estimates in row/column norm provide exactly this extra input. They are not available merely by repeating that source's Neumann argument on an arbitrary bounded ordered box. This is a missing proof, not a counterexample to the desired stronger bound.

Every identity is first on smooth compact sections of the actual transformed domain. Its cap may depend on the block coordinate, but no derivative of its boundary is taken in this core argument. Residual equivariance is preserved by the squeeze. Extending a completed physical comparison to a closed Dirichlet form still requires the parent comparison's domain argument.
