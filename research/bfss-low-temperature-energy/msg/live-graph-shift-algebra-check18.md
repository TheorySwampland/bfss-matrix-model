# Graph leakage translation check

The proposed shift has the correct sign, is Hermitian and root-transverse, and has no missing factor from the physical real metric. It exactly completes the diagonal curl square. The retained graph reference nevertheless contains an additional slow-coordinate-dependent fast curl. Its interference with the perpendicular leakage has no fixed sign. A minimal four-color threshold graph exhibits exact cancellation, even at arbitrarily small nonzero amplitudes satisfying the stated slow and fast caps.

The [entry](../ENTRY.md), [problem](../input/problem.md), and [shift task](live-graph-shift-task18.md) were read. The conventions and exact retained reference are those of [the fixed graph response](live-graph-response18.md), especially its equations (8), (21), and (22). This note proves a fixed-coordinate identity and an algebraic limitation, not a moving-frame or heat theorem.

## Root metric and adjoint

Let `d=d_ij∈R⁹` be the actual diagonal difference on one fast root, with `|d|≥r>0`. For a complex spatial vector `y` and an antisymmetric complex two-form `l`, use

\[
(d\wedge y)_{IJ}=d_Iy_J-d_Jy_I,\qquad
(\iota_dl)_J=\sum_I d_I l_{IJ},\qquad
\|l\|^2=\sum_{I<J}|l_{IJ}|^2.
\tag{1}
\]

The sum in `ι_d` uses the antisymmetric extension `l_JI=−l_IJ`. In the complex Euclidean metric, wedge multiplication has adjoint `ι_d`, and

\[
\iota_d(d\wedge y)=|d|^2y-d(d\cdot y).
\tag{2}
\]

On Hermitian matrix tuples the physical norm on off-diagonal roots is

\[
\|Y\|_{\rm phys}^2
=2\sum_{i<j}\sum_I|(Y_I)_{ij}|^2,
\qquad
\|L\|_{\rm phys}^2
=2\sum_{i<j}\sum_{I<J}|(L_{IJ})_{ij}|^2.
\tag{3}
\]

The same factor two occurs in domain and codomain. Taking real parts of their complex inner products therefore leaves the adjoint unchanged. For the actual Hermitian diagonal curl

\[
T_dy:=(C_{DY})_{ij}=-i\,d\wedge y,
\]

the physical real adjoint is

\[
T_d^*=i\,\iota_d.
\tag{4}
\]

There is no additional factor two or one half in (4).

## Exact shift

Set `L=F C_BB`, where `C_BB,IJ=−i[B_I,B_J]`, and define rootwise

\[
(Y_0)_{ij}=i\,\frac{\iota_{d_{ij}}L_{ij}}{|d_{ij}|^2}.
\tag{5}
\]

Since `ι_dι_d=0`, it obeys `d_ij·(Y₀)_ij=0`. Hermiticity is also exact: `d_ji=−d_ij` and `L_ji=overline{L_ij}` imply

\[
(Y_0)_{ji}
=-i\,\frac{\iota_{d_{ij}}\overline{L_{ij}}}{|d_{ij}|^2}
=\overline{(Y_0)_{ij}}.
\tag{6}
\]

Define the orthogonal two-form projection and its remainder by

\[
P_{\parallel,d}=\frac{d\wedge\iota_d}{|d|^2},\qquad
L_\parallel=P_{\parallel,d}L,\qquad
L_\perp=(I-P_{\parallel,d})L.
\tag{7}
\]

Equations (2) and (4) show that this is the orthogonal projection onto the range of `T_d`, and that `ι_dL_⊥=0`. In particular,

\[
T_d(Y_0)_{ij}=(L_\parallel)_{ij}.
\tag{8}
\]

Thus the translation with the **plus** sign,

\[
Z=Y+Y_0(B),\qquad Y=Z-Y_0(B),
\]

gives the exact identity

\[
\boxed{
C_{DY}+L=C_{DZ}+L_\perp,\qquad
\|C_{DY}+L\|_{\rm phys}^2
=\|C_{DZ}\|_{\rm phys}^2+\|L_\perp\|_{\rm phys}^2.
}
\tag{9}
\]

The second identity holds even if `Y` or `Z` has a longitudinal component, because the diagonal curl kills it. The shift is the unique transverse preimage of `L_∥`; its size satisfies

\[
\|Y_0\|_{\rm phys}^2
=2\sum_{i<j\ \mathrm{fast}}
\frac{\|(L_\parallel)_{ij}\|^2}{|d_{ij}|^2}
\le r^{-2}\|L\|_{\rm phys}^2.
\tag{10}
\]

No color operator-norm estimate or endpoint Schur-multiplier assertion is inferred from this Hilbert-space identity.

## Three-color sign witness

A nonzero physical example checks the sign while preserving a diagonal distinguished coordinate. Take `N=3`, `D₁=D₂=diag(−s,0,s)`, all other diagonal coordinates zero, and slow edges `12,23`. They are the threshold edges if `R/2<√2s<R`. Put `A₂=aH₁₂`, `A₃=bH₂₃`, with every other slow off-diagonal component zero. Here `H_ij=E_ij+E_ji` and `A_ij=E_ij−E_ji`; the color matrix `A_ij` is distinguished from the tuple of slow coordinates by its two color indices.

The only leakage is `L₂₃=−iab A₁₃`, and `d₁₃=−2s(e₁+e₂)`. Formula (5) gives

\[
(Y_0)_3=-\frac{ab}{4s}H_{13},\qquad
(Y_0)_I=0\quad(I\ne3).
\tag{11}
\]

Its diagonal curl has components

\[
(C_{DY_0})_{13}=(C_{DY_0})_{23}
=-\frac{iab}{2}A_{13}.
\]

These are precisely the parallel projection of `L₂₃`. The remaining components are `(L_⊥)₁₃=+iab A₁₃/2` and `(L_⊥)₂₃=−iab A₁₃/2`. This also verifies that the inverse-gap shift is an actual Hermitian matrix tuple rather than a complex-root convention without its conjugate root.

## Complete retained potential after translation

For clarity, for two distinct tuples define the mixed coefficient

\[
C_{UV,IJ}=-i([U_I,V_J]+[V_I,U_J]),
\]

while `C_UU,IJ=−i[U_I,U_J]` denotes the quadratic coefficient, with no extra factor two. Write `B=D+A`, where `A` has only slow off-diagonal entries. The exact retained superpotential coefficient is

\[
C_{\rm r}
=S(C_{BB}+C_{YY})+F C_{BY}+L.
\tag{12}
\]

Because diagonal multiplication preserves each root space, translation produces exactly

\[
\boxed{
\begin{aligned}
C_{\rm r}^{S}(B,Z)
&=S\!\left(C_{BB}+C_{ZZ}-C_{Z,Y_0}+C_{Y_0Y_0}\right),\\
C_{\rm r}^{F}(B,Z)
&=C_{DZ}+L_\perp+F C_{A,Z}-F C_{A,Y_0}.
\end{aligned}
}
\tag{13}
\]

The actual retained potential is `N/2` times the sum of the squared physical norms of these two output sectors. In particular, both the shifted slow-output quadratic term and the `A`-dependent fast curl remain.

Put `R_A=F C_{A,Z−Y₀}`. The fast square in (13) obeys

\[
\begin{aligned}
\|C_{DZ}+R_A+L_\perp\|^2
={}&\|C_{DZ}+R_A\|^2+\|L_\perp\|^2
+2\langle L_\perp,R_A\rangle_{\rm phys}.
\end{aligned}
\tag{14}
\]

Orthogonality removes only `⟨L_⊥,C_DZ⟩`. It says nothing about the last term in (14), which can be negative. Thus one cannot retain `||C_DZ+R_A||²` and discard the remaining terms on the ground that `||L_⊥||²` is positive.

There is a useful small-rank qualification. For the three-color graph with slow roots `12,23` and only fast root `13`, `F C_AY=0` identically: a slow root multiplied with root `13` returns a slow root or zero, never root `13`. If the graph has only one slow edge, there is no slow–slow leakage. Accordingly no three-color graph supplies both nonzero leakage and the fast interference in (14). Four colors are minimal for this particular obstruction.

## Minimal capped counterexample to dropping the remainder

Let `N=4` and take

\[
D_1=\frac s2\operatorname{diag}(-1,1,3,-3),\qquad
D_I=0\quad(I\ne1),\qquad s<R<2s.
\tag{15}
\]

The actual threshold slow graph is the path `4–1–2–3`: its slow edges are `14,12,23`, and its fast edges are `13,24,34`. For nonzero real amplitudes `a,b`, set

\[
A_2=a(H_{12}+H_{14}),\qquad A_3=bH_{23},\qquad
Y_3=-bH_{34},
\tag{16}
\]

with all other off-diagonal components zero. Direct matrix multiplication gives

\[
L_{23}=-iabA_{13},\qquad
(F C_{AY})_{23}=+iabA_{13}=-L_{23}.
\tag{17}
\]

There are no additional fast-output components from either expression: `[H₁₄,H₂₃]=0` and `[H₁₂,H₃₄]=0`. Since every diagonal difference is parallel to spatial direction one while `L` has only spatial pair `23`, all of this leakage is perpendicular and `Y₀=0`. Hence this example already lies in the translated variable `Z=Y`.

The diagonal fast curl has only spatial pair `13`, color root `34`, and equals `3isb A₃₄`. Its norm and the leakage norm are

\[
\|C_{DY}\|^2=18s^2b^2,\qquad
\|L_\perp\|^2=2a^2b^2,\qquad
\langle L_\perp,F C_{AY}\rangle=-2a^2b^2.
\tag{18}
\]

Consequently

\[
\boxed{
\|C_{DY}+F C_{AY}+L_\perp\|^2
=18s^2b^2
<18s^2b^2+2a^2b^2
=\|C_{DY}+F C_{AY}\|^2.
}
\tag{19}
\]

The false dropping step has deficit `−2a²b²` at the squared-norm level, or `−Na²b²` after the physical potential coefficient `N/2`. The retained source inner product itself is `−2Na²b²` after multiplication by `N`.

This is not caused by large amplitudes. The slow vertex sums are

\[
(w_1,w_2,w_3,w_4)=(2a^2,a^2+b^2,b^2,a^2),
\]

and the fast Gram matrix is

\[
\sum_IY_I^2=b^2(E_{33}+E_{44})\le b^2I.
\tag{20}
\]

For any positive slow cap `σ` and fast cap `τ_f`, choose `0<|a|≤σ/√2` and `0<|b|≤min(σ/√2,τ_f)`. Then the vertex and fast Gram caps hold, while (19) remains strict. The example excludes an exact orthogonality-based dropping argument on the cap; it does not exclude a quantified scalar loss or a coherent comparison that retains the interaction.

## Exact operator transport

On a fixed-graph gap domain the map `Y₀(B)` is smooth. In the full flat slow/fast coordinates the map `(B,Y)↦(B,Z=Y+Y₀(B))` is triangular with real Jacobian determinant one. The associated unitary is

\[
(\mathcal U f)(B,Z)=f(B,Z-Y_0(B)).
\]

For physical real orthonormal slow coordinate `B_a` and fast coordinate `Z_\mu`, its exact momentum conjugation is

\[
\mathcal U P_{Y_\mu}\mathcal U^{-1}=P_{Z_\mu},\qquad
\mathcal U P_{B_a}\mathcal U^{-1}
=P_{B_a}+\sum_\mu(\partial_{B_a}Y_{0,\mu})P_{Z_\mu}.
\tag{21}
\]

The sign in the derivative connection is plus. The coefficient is independent of `Z`, so the displayed first-order operator is symmetric on the transformed compact core; its square includes the coefficient derivatives and must be retained as a whole.

Let `F_e(B,Y)` denote the even-reference Yukawa term, reserving the sans-serif symbol `F` for the color projection where necessary. The exact reference from the source has

\[
H_{\rm r}=T+\frac N2\|C_{\rm r}\|^2
+F_{\rm e}(B,Y)+\frac12F_{SF}(B).
\]

Therefore its translated expression is

\[
\boxed{
\widehat H_{\rm r}
=T^{\rm tr}
+\frac N2\left(\|C_{\rm r}^{S}(B,Z)\|^2+\|C_{\rm r}^{F}(B,Z)\|^2\right)
+F_{\rm e}(B,Z-Y_0(B))
+\frac12F_{SF}(B),
}
\tag{22}
\]

where `T^tr` is the sum of the exact squared momenta (21), each with coefficient `1/(2N)`. Equivalently, (22) remains the averaged square of the sixteen fully conjugated retained supercharges. The paired half-Yukawa term is unchanged because its coefficient depends only on `B`; completing the bosonic diagonal curl has not removed it.

The original regulator becomes `M_m(B,Z−Y₀(B))`. A cap in `Y` becomes its exact `B`-dependent translate in `Z`; it is not silently replaced by a centered cap. Every original Gauss generator must be conjugated by the same unitary. For a fixed graph, only its actual stabilizer action is automatically preserved by the coefficient construction; no new independent slow gauge algebra is introduced. A general moving physical chart requires its own domain and equivariance analysis.

Equations (13), (21), and (22) identify the surviving interacting operator. No product heat estimate follows just from the diagonal square completion. A subsequent estimate must control the derivative connection, the shifted slow-output curvature, the `A`-dependent fast curl and its source, the half-Yukawa contribution, the shifted regulator, and the transported cap together.

## Independent check

An independent branch verified the real-metric adjoint and shift sign, root transversality, Hermitian conjugate-root relation, the absence of a factor two, the minimal-rank qualification, and the unscaled four-color matrix example and all its norms. The cap-scaled version follows from the same bilinear matrix identities and the explicit vertex/Gram values (20). All statements are analytic identities; no numerical approximation is used.
