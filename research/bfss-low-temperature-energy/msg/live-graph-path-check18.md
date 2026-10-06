# Sparse path potential check

## Result

There is an exact three-color BFSS potential obstruction with slow graph `1–2–3`, degree two, and one length-two slow path entering the fast edge `13`. It preserves the distinguished diagonal matrix and every actual transverse diagonal entry while all off-diagonal amplitudes vary. The full potential grows only quadratically along this family, whereas the isolated slow potential grows quartically. Therefore no finite scalar error depending only on this graph data and fixed background separation can retain any fixed positive fraction of that slow potential for all amplitudes.

This is a checked pointwise polynomial obstruction. It does not by itself prove a gauge-singlet operator counterexample, exclude an amplitude-restricted sparse estimate, or replace the separate supercharge and Gauss-constraint analysis. The full [entry](../ENTRY.md), [problem](../input/problem.md), and [graph task](live-graph-next-task18.md) were read. No source, status, or journal was changed.

## Normalization and graph

Let

\[
H_{ij}=E_{ij}+E_{ji},\qquad
A_{ij}=E_{ij}-E_{ji},\qquad
Q=E_{11}-E_{33}.
\]

Here `H_ij` and `iA_ij` are Hermitian and have squared Hilbert–Schmidt norm two. These matrices are intentionally not divided by `√2`; all amplitudes below refer to their actual matrix entries. Dividing them by `√2` gives the problem's orthonormal real color coordinates.

For Hermitian matrices, the BFSS potential in the stated convention is

\[
V_N(X)
=-\frac N4\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2
=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{1}
\]

The example has three colors, so `N=3`; the symbol `N` is retained in each formula to display the Hamiltonian prefactor. Every matrix used below is traceless, as required after center removal.

Fix

\[
D=\operatorname{diag}(-s,0,s),\qquad R/2<s<R,
\]

as the first spatial coordinate of the diagonal background, with its other eight spatial coordinates zero. The distances are `|d_1−d_2|=|d_2−d_3|=s<R` and `|d_1−d_3|=2s>R`. Thus `12,23` are slow and `13` is fast, with no threshold equality. The maximum slow degree is two. The pair `13` has one common slow neighbor, namely `2`; counting both ordered orientations only changes that fixed count to two.

The slow coordinate projection retains the Cartan and both Hermitian root directions on `12,23`. The fast coordinate projection retains both Hermitian root directions on `13`.

## Root leakage

The missing Lie closure is already explicit:

\[
[H_{12},H_{23}]=A_{13},\qquad
\|[aH_{12},bH_{23}]\|_{\rm HS}^2=2a^2b^2.
\tag{2}
\]

Thus the two slow coordinates `S_2=aH_12`, `S_3=bH_23` create a fast-root commutator with potential contribution `Na²b²`. The slow degree and fast-edge path count stay fixed while this leakage becomes arbitrarily large.

For a general slow graph, a fast pair `ik` receives

\[
([S_I,S_J])_{ik}
=\sum_{j\in\mathcal N(i)\cap\mathcal N(k)}
\bigl((S_I)_{ij}(S_J)_{jk}-(S_J)_{ij}(S_I)_{jk}\bigr).
\tag{3}
\]

Let `ℓ_ik` be the number of common slow neighbors. Cauchy–Schwarz gives the useful but amplitude-dependent bound

\[
|([S_I,S_J])_{ik}|^2
\le2\ell_{ik}\sum_{j\in\mathcal N(i)\cap\mathcal N(k)}
\left(|(S_I)_{ij}|^2|(S_J)_{jk}|^2
+|(S_J)_{ij}|^2|(S_I)_{jk}|^2\right).
\tag{4}
\]

The graph count multiplies a quartic amplitude expression. It cannot turn that expression into a finite scalar without another amplitude or energy estimate. Replacing the commutator by its slow projection would remove precisely the term (2), so it would define a different potential.

## Fixed-Cartan cancellation

The stronger example also displays negative interference. Define the slow matrices

\[
U=H_{12}+H_{23},\qquad
W=i(A_{12}+A_{23}),
\]

and the fast matrices

\[
F=iA_{13},\qquad G=H_{13}.
\]

Put

\[
M=U+F=
\begin{pmatrix}
0&1&i\\
1&0&1\\
-i&1&0
\end{pmatrix},
\qquad
P=W+G=
\begin{pmatrix}
0&i&1\\
-i&0&i\\
1&-i&0
\end{pmatrix}.
\tag{5}
\]

Direct multiplication gives

\[
M^2=2I+P,\qquad [M,P]=0.
\tag{6}
\]

Both `M` and `P` are Hermitian, traceless, and have zero diagonal. For every real amplitude `t`, choose the actual matrices

\[
X_1=D,\qquad X_2=tM,\qquad X_3=tP,
\qquad X_4=\cdots=X_9=0.
\tag{7}
\]

The diagonal nine-vectors remain exactly `d_1=(-s,0,…,0)`, `d_2=0`, and `d_3=(s,0,…,0)` for every `t`. Thus recomputing the threshold graph from the actual Cartan entries still gives the same path. Moreover `X_1=D` remains diagonal with its original simple spectrum, so this example does not require an off-diagonal distinguished coordinate or a closing distinguished spectral gap.

The transverse commutator cancellation has the exact decomposition

\[
[U,W]=-2iQ,\qquad [F,G]=2iQ,
\qquad [U,G]+[F,W]=0.
\tag{8}
\]

In particular,

\[
\|[U,W]\|_{\rm HS}^2
=\|[F,G]\|_{\rm HS}^2=8,
\]
\[
2\operatorname{Re}\langle[U,W],[F,G]\rangle_{\rm HS}=-16.
\tag{9}
\]

Here the slow-slow and fast-fast brackets cancel in the Cartan output, while the two mixed brackets cancel each other. Together with (2), this gives both types of failure relevant to a root partition: slow brackets can leak to a fast root, and squares of the separately assigned commutators can have destructive interference in a shared output. The root labels are orthogonal as coordinate subspaces; their commutator outputs need not be orthogonal.

## Exact potential accounting

The distinguished commutators satisfy

\[
\|[D,U]\|_{\rm HS}^2
=\|[D,W]\|_{\rm HS}^2=4s^2,
\]
\[
\|[D,F]\|_{\rm HS}^2
=\|[D,G]\|_{\rm HS}^2=8s^2,
\]
\[
\|[D,M]\|_{\rm HS}^2
=\|[D,P]\|_{\rm HS}^2=12s^2.
\tag{10}
\]

Use the following precise meanings for the candidate pieces:

\[
V_{\rm full}=V_N(D,tM,tP),\qquad
V_{\rm slow}=V_N(D,tU,tW),
\]
\[
V_{\rm fast,harm}
=\frac N2\left(\|[D,tF]\|_{\rm HS}^2
+\|[D,tG]\|_{\rm HS}^2\right),
\qquad
V_{\rm fast,complete}=V_N(D,tF,tG).
\]

Equations (1), (6), (8), and (10) give

\[
\boxed{
V_{\rm full}=12Ns^2t^2,
\qquad
V_{\rm slow}=4Ns^2t^2+4Nt^4,
}
\tag{11}
\]
\[
\boxed{
V_{\rm fast,harm}=8Ns^2t^2,
\qquad
V_{\rm fast,complete}=8Ns^2t^2+4Nt^4.
}
\tag{12}
\]

Therefore

\[
V_{\rm full}-V_{\rm slow}-V_{\rm fast,harm}=-4Nt^4,
\]
\[
V_{\rm full}-V_{\rm slow}-V_{\rm fast,complete}=-8Nt^4.
\tag{13}
\]

All amplitudes and coefficients in these identities are exact. In particular, the potential contains no hidden large-rank limit, asymptotic expansion, or free-oscillator replacement.

## Scalar obstruction

For every fixed `θ>0`,

\[
V_{\rm full}-\theta V_{\rm slow}
=4N\bigl((3-\theta)s^2t^2-\theta t^4\bigr)
\longrightarrow-\infty\qquad(|t|\to\infty).
\tag{14}
\]

Consequently there is no finite constant `C`, even one depending on `N,R,s,θ` and the complete fixed slow-graph combinatorics, such that

\[
V_{\rm full}\ge\theta V_{\rm slow}-C
\tag{15}
\]

holds for all amplitudes on this root partition. Adding a nonnegative retained fast harmonic or complete fast potential to the right makes the obstruction stronger. For example, retaining the full fast harmonic gives

\[
V_{\rm full}-\theta V_{\rm slow}-V_{\rm fast,harm}
=4N\bigl((1-\theta)s^2t^2-\theta t^4\bigr).
\tag{16}
\]

Thus degree two or one length-two path cannot be an amplitude-independent additive repair for this potential splitting. This failure already occurs at fixed rank three, so replacing a rank factor by a graph count cannot by itself address it.

The positive regulator alone cannot change this degree comparison. Along (7),

\[
\sum_I\operatorname{Tr}X_I^2=2s^2+12t^2,
\qquad
M_m(X)=Nm^2s^2+6Nm^2t^2.
\tag{17}
\]

For fixed `m`, it is quadratic in `t`, while the deficit in (14) is quartic. This observation is still about the multiplication part; it is not a completed treatment of the physical kinetic or fermionic form.

## Initial real example and its limit

A simpler initial witness makes the leaked-root cancellation visible but changes the distinguished matrix. For real `a,b,c`, let

\[
\widetilde X_1=D+aH_{12},\qquad
\widetilde X_2=bH_{23}+cH_{13}.
\]

Then

\[
[\widetilde X_1,\widetilde X_2]
=(ab-2sc)A_{13}+(ac-sb)A_{23},
\]
\[
V_N(\widetilde X)
=N\bigl((ab-2sc)^2+(ac-sb)^2\bigr).
\tag{18}
\]

At `a=√2s` and `c=b/√2`, the full potential vanishes for every `b`, while the slow-only potential is `3Ns²b²` and the background fast harmonic is `2Ns²b²`. This is a valid frozen-coordinate polynomial example, but its actual first matrix has a repeated eigenvalue and is not the fixed axial slice. Equations (5)–(14) remove that limitation.

The small-amplitude qualification of (18) is also exact. At fixed `a,b`, minimizing in `c` gives

\[
c_* =\frac{3sab}{a^2+4s^2},\qquad
\min_c V_N(\widetilde X)
=\frac{Nb^2(a^2-2s^2)^2}{a^2+4s^2}.
\]

Its ratio to the slow-only value `N(a²+s²)b²` is

\[
\frac{(a^2-2s^2)^2}{(a^2+s^2)(a^2+4s^2)}
\longrightarrow1\qquad(a\to0).
\tag{19}
\]

Thus this initial family does not refute every prescribed coefficient `θ<1` with arbitrarily small axial perturbation. The primary family refutes the unrestricted-amplitude comparison while keeping the axial slice fixed; it does not claim to remain in a bounded small tube around the background.

## Fixed fast amplitude

A separate real-symmetric family quantifies the loss even when the fast coordinate has a fixed bounded amplitude. Here `b` is a fixed real matrix amplitude, not a spectral-box parameter. Put

\[
M_0=H_{12}+H_{23},\qquad
H_0=\operatorname{diag}(-1/3,2/3,-1/3),\qquad
F_0=H_{13}.
\]

Since `M_0²=H_0+F_0+(4/3)I`, the matrices `M_0` and `H_0+F_0` commute. Take

\[
X_1=D,\qquad X_2=tM_0,\qquad X_3=b(H_0+F_0).
\tag{20}
\]

The actual Cartan background is now `D_1=D`, `D_3=bH_0`. Its two adjacent distances are `√(s²+b²)` and its endpoint distance is `2s`. Thus the actual graph stays the same path for all `t` provided

\[
s>R/2,\qquad s^2+b^2<R^2.
\]

The slow coordinate `tM_0` can grow without changing those diagonal centers, while the only fast coordinate is the fixed matrix `bF_0`. Direct evaluation gives

\[
V_{\rm full}=2Ns^2t^2+4Ns^2b^2,
\qquad
V_{\rm slow}=2N(s^2+b^2)t^2,
\qquad
V_{\rm fast,harm}=4Ns^2b^2.
\tag{21}
\]

Consequently

\[
V_{\rm full}-\theta V_{\rm slow}-V_{\rm fast,harm}
=2N\bigl((1-\theta)s^2-\theta b^2\bigr)t^2.
\tag{22}
\]

A finite additive scalar cannot bound this from below for all `t` unless

\[
\theta\le\frac{s^2}{s^2+b^2}.
\tag{23}
\]

Omitting the retained fast harmonic changes only a fixed constant, so the same necessary coefficient condition remains. In particular, `θ=1` fails for every nonzero fixed `b`, including arbitrarily small fast amplitudes. For small `b/s`, this family instead permits a loss of order `b²/s²`; it does not rule out a comparison with that quantitative loss. At the exact threshold in (23), the expression in (22) is zero. This is a pointwise potential statement; a physical operator argument for its quadratic leading deficit would need its own kinetic, fermionic, and Gauss analysis.

## Scope and verification

The decisive identities (5)–(14) were independently checked by a separate algebra reviewer. Exact symbolic multiplication with SymPy, executed through `uv`, also returned `P−(M²−2I)=0`, `[M,P]=0`, the bracket matrices in (8), the squared norms `12s²,12s²,8,8`, and all four potentials (11)–(12). The original family (18) and its minimizing value (19) received the same exact check. The fixed-fast family (20)–(23) was independently multiplied from the parent's proposed matrices and checked symbolically, with exactly the potentials in (21).

The fixed-Cartan family preserves every root coordinate and uses genuine traceless Hermitian BFSS matrices. It does not delete a fermion, project to an oscillator vacuum, or alter a Gauss constraint. No fermionic state or physical gauge-invariant wave packet has been constructed here, so this record does not claim an independently established full Hamiltonian form obstruction. The parent supercharge/Gauss analysis owns that step.

An estimate that retains only a slow-projected bracket would need to account separately for the discarded actual terms in (2)–(4). An estimate that retains the full slow potential must address the cancellation (8)–(14). Potential remedies require additional information, such as a quantitative amplitude cap, a suitable retained mixed form, or a different decomposition; graph counts alone do not supply that information. No conclusion about a global configuration cover or the prescribed thermal limits follows from this calculation.
