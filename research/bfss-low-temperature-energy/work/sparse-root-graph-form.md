# Sparse root graph form

## Result and boundary

A fixed sparse slow graph supports a positive averaged supercharge form even when its color space is not a Lie algebra. A parity split of the exact BFSS structure tensor gives an all-state comparison that retains every coordinate and Majorana generator. Graph degree and length-two path counts control its extra terms on explicit amplitude caps. Retaining the slow leakage inside the reference improves the scalar error to `N²[2Δσ²τ²+τ⁴]` before the coherent coefficient loss, so it vanishes with the fast cap for bounded degree and bounded local slow amplitude. The slow diagonal spread does not enter this error. The resulting reference is an interacting graph model, not a tensor product of canonical BFSS children and fast oscillators.

There is also an actual three-color obstruction to an uncapped scalar comparison retaining a positive fraction of the ordinary slow quartic. A stronger capped-fast example quantifies a necessary loss in that retained coefficient. These obstructions concern the proposed comparison, not the original thermal claim.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The normalization below uses the completed [operator audit](operator-audit.md#positivity) and the discriminant argument in the completed [coherent curvature form](coherent-curvature-form.md). All 26 numbered displays, the full-coordinate form closure, the retained Gauss constraint, and the obstruction transcription passed the [independent review](sparse-root-graph-form-review.md). Earlier canonical sources remain unchanged. Independent derivation is recorded in [the graph supercharge note](../msg/live-graph-supercharge18.md), [the graph bound note](../msg/live-graph-bound18.md), and [the obstruction note](../msg/live-graph-obstruction18.md).

## Fixed graph and physical variable

Choose a commuting reference `D_I^0=diag(d_{I1}^0,...,d_{IN}^0)`, with `sum_i d_i^0=0` and `d_i^0∈R^9`. Fix a simple undirected graph `E` on the color labels; the motivating choice is `ij∈E` when `|d_i^0−d_j^0|≤R`. Freeze only this graph for the following identities. The diagonal matrices `D_I=diag(X_I)` remain fully dynamical coordinates. Let `S` be the real Hilbert–Schmidt orthogonal color projection onto all traceless diagonal matrices and the two Hermitian root colors for every edge in `E`. Let `F=I−S`. Write

\[
X_I=B_I+Y_I=D_I+A_I+Y_I,
\qquad B_I\in S,\quad Y_I\in F,
\qquad (A_I)_{ii}=0.
\tag{1}
\]

No coordinate or fermion is discarded. Both real root colors of each unordered pair are included, and every diagonal color is slow. The color basis obeys `Tr(t^a t^b)=δ_ab` and `[t^a,t^b]=i f^{abc}t^c`. Put

\[
\Delta=\max_i\deg_E(i),\qquad
m_{ij}=|N_E(i)\cap N_E(j)|\quad(ij\notin E,\ i\ne j),
\qquad \mu=\max_{ij\in F}m_{ij},
\tag{2}
\]

where the maximum over an empty fast set is zero. Thus `μ≤Δ`. The count `m_ij` measures precisely the slow length-two paths whose endpoint pair is fast.

## Exact parity deformation

Assign `σ_a=+1` to a slow color and `σ_a=−1` to a fast color. Define two real totally antisymmetric tensors

\[
f_{\rm e}^{abc}=\frac{1+\sigma_a\sigma_b\sigma_c}{2}f^{abc},
\qquad
f_{\rm o}^{abc}=\frac{1-\sigma_a\sigma_b\sigma_c}{2}f^{abc}.
\tag{3}
\]

The even tensor retains triples with zero or two fast color indices; the odd tensor retains triples with one or three. Neither is asserted to satisfy Jacobi. For `ν=e,o`, write

\[
C_{\nu,IJ}^a=f_\nu^{abc}x_I^b x_J^c,
\qquad
W_{\nu,\alpha}=\sqrt N
\sum_{I<J,a,\beta} C_{\nu,IJ}^a\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a,
\]
\[
K_\alpha=\frac1{\sqrt N}
\sum_{I,a,\beta}\Gamma^I_{\alpha\beta}\psi_\beta^a p_I^a,
\qquad Q_\alpha(\lambda)=K_\alpha+W_{{\rm e},\alpha}+\lambda W_{{\rm o},\alpha}.
\tag{4}
\]

These are symmetric operators on the full flat compact smooth core, with the original complete Clifford space. The traced square calculation uses only total antisymmetry and the gamma traces; it does not require Jacobi. Therefore, for every real `λ`,

\[
\boxed{
\frac1{16}\sum_\alpha Q_\alpha(\lambda)^2
=H_{\rm e}+\lambda(\mathcal R+F_{\rm o})+\lambda^2V_{\rm o},
}
\tag{5}
\]
\[
H_{\rm e}=T+V_{\rm e}+F_{\rm e}\ge0,
\qquad V_\nu=\frac N2\sum_{I<J,a}(C_{\nu,IJ}^a)^2,
\qquad
\mathcal R=N\sum_{I<J,a}C_{{\rm e},IJ}^a C_{{\rm o},IJ}^a,
\]
\[
F_\nu=\frac i2\sum_{I,a,b,c,\alpha,\beta}
f_\nu^{abc}x_I^c\Gamma^I_{\alpha\beta}\psi_\alpha^a\psi_\beta^b.
\tag{6}
\]

At `λ=1`, this is the exact physical `H_N`. In particular the mixed term includes every odd-triple Yukawa coupling, rather than estimating it after removing fermions. The same quadratic discriminant argument as in the completed coherent source gives

\[
|\langle\mathcal R+F_{\rm o}\rangle_f|
\le2\sqrt{q_{H_{\rm e}}[f]\,\langle V_{\rm o}\rangle_f},
\]
\[
\boxed{
H_{N,m}\ge\theta H_{\rm e}+M_m
-\frac\theta{1-\theta}V_{\rm o},\qquad 0<\theta<1,
\qquad M_m=\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2.
}
\tag{7}
\]

These statements hold on all core states, with arbitrary correlations and finite spectator factors. They preserve the original mass coefficient. The operator tuple in (4) is closable by its smooth first-order coefficients; its graph closure defines the positive averaged supercharge form. On a fixed open domain where the scalar bounds below hold, the same form-Cauchy argument as the completed coherent source extends (7) to the relevant Dirichlet form closure. This is a fixed-projection form statement; no physical moving-frame conclusion is inferred.

## Location of the extra term

Use Hermitian commutator coefficients

\[
C_{BB,IJ}=-i[B_I,B_J],\qquad
C_{BY,IJ}=-i([B_I,Y_J]+[Y_I,B_J]),\qquad
C_{YY,IJ}=-i[Y_I,Y_J].
\]
\[
\begin{aligned}
C_{{\rm e},IJ}&=S(C_{BB,IJ}+C_{YY,IJ})+F C_{BY,IJ},\\
C_{{\rm o},IJ}&=F(C_{BB,IJ}+C_{YY,IJ})+S C_{BY,IJ}.
\end{aligned}
\tag{8}
\]

This is the exact root-index bookkeeping. For a two-block decomposition the odd tensor vanishes because block parity is a Lie algebra automorphism. With three or more blocks, a triangle through three blocks can already produce a fast–fast–fast tensor. For a general graph, the new odd terms are the slow–slow leakage into a fast root, the slow–fast product returning to a slow root, and the fast–fast product returning to a fast root.

Since diagonal multiplication preserves each root space,

\[
F C_{BB}=F(-i[A,A]),\qquad
S C_{BY}=S(-i([A,Y]+[Y,A])).
\tag{9}
\]

The diagonal coordinates `D`, including their arbitrarily large total spread, disappear from these two extra terms. The linear diagonal–fast commutator remains in the even reference while the error depends on local off-diagonal amplitude. A lower gap for variable `D` would require a further restriction and is not inferred from the fixed reference graph.

## Path count and scalar cap

Put

\[
w^A_{ij}=\sum_I|(A_I)_{ij}|^2,
\qquad s_i^A=\sum_jw^A_{ij},
\qquad
w^Y_{ij}=\sum_I|(Y_I)_{ij}|^2,
\qquad s_i^Y=\sum_jw^Y_{ij}.
\tag{10}
\]

Hermiticity makes both weights symmetric. For every fast ordered pair `ij`, the slow leakage is the sum over its `m_ij` common slow neighbors. Cauchy–Schwarz over those neighbors and the exterior-product identity in the nine spatial components give

\[
\sum_{I<J}|[A_I,A_J]_{ij}|^2
\le m_{ij}\sum_{k\in N_E(i)\cap N_E(j)}w^A_{ik}w^A_{kj}.
\]
\[
\boxed{
\sum_{I<J}\|F[A_I,A_J]\|_{\rm HS}^2
\le\mu\sum_i(s_i^A)^2.
}
\tag{11}
\]

For the mixed slow output, the diagonal vanishes because slow and fast root supports are disjoint. A slow ordered pair has at most `deg(i)+deg(j)≤2Δ` admissible oriented mixed paths. Applying the same wedge estimate, and then enlarging the output sum, gives

\[
\boxed{
\sum_{I<J}\|S([A_I,Y_J]+[Y_I,A_J])\|_{\rm HS}^2
\le4\Delta\sum_i s_i^A s_i^Y.
}
\tag{12}
\]

Assume explicit caps

\[
s_i^A\le\sigma^2\quad\text{for every }i,
\qquad \sum_IY_I^2\le\tau^2 I.
\tag{13}
\]

The second is a full matrix Gram cap, not merely an entry or Hilbert–Schmidt cap. It implies `s_i^Y≤τ²` and `sum_I ||Y_I||HS²≤Nτ²`. The elementary commutator square estimate also gives

\[
\sum_{I<J}\|[Y_I,Y_J]\|_{\rm HS}^2
\le2\operatorname{Tr}\left(\sum_IY_I^2\right)^2
\le2N\tau^4.
\tag{14}
\]

In (8), the two odd-output sectors are orthogonal. Splitting the two terms in its fast-output sector with any `a>0`, equations (11)–(14) imply

\[
\boxed{
V_{\rm o}\le N^2\left[
\frac{1+a}{2}\mu\sigma^4
+2\Delta\sigma^2\tau^2
+(1+a^{-1})\tau^4
\right]I.
}
\tag{15}
\]

Combining (7) and (15) is an explicit all-state scalar comparison in which graph data replace block rank in the new nonlinear error. The local-amplitude cap is essential to this particular conclusion. If `|A_ij|_{R^9}≤h` on each slow edge, one may use `σ²≤Δh²`; the sharper vertex-weighted expression in (11) is preferable when the amplitudes vary.

A sparse graph with fixed `Δ,μ,σ` and a shrinking fast cap does not automatically make (15) vanish per `N²`: the slow-leakage term `μσ⁴` remains. The leakage-retaining construction below removes that term from the error, while retaining an interacting reference.

## Slow projected supercharge

There is a second exact positive form that identifies the leakage and its associated fermionic coupling more directly. Keep only slow derivatives and slow output in the superpotential:

\[
Q_{S,\alpha}(\lambda)=K_{S,\alpha}
+\sqrt N\sum_{I<J,\beta}
\left(SC_{BB,IJ}+\lambda FC_{BB,IJ}\right)^a
\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a.
\]
\[
\boxed{
\frac1{16}\sum_\alpha Q_{S,\alpha}(\lambda)^2
=H_S^{\rm proj}+\frac\lambda2 F_{SF}(B)
+\lambda^2V_{\rm leak},
}
\tag{16}
\]
\[
H_S^{\rm proj}=T_S+\frac N2\sum_{I<J}\|SC_{BB,IJ}\|^2+F_{SSS}(B)\ge0,
\qquad
V_{\rm leak}=\frac N2\sum_{I<J}\|FC_{BB,IJ}\|^2,
\]
\[
F_{SF}(B)=i\sum_{I,a,c\in S,\ u\in F,\alpha,\beta}
f^{auc}B_I^c\Gamma^I_{\alpha\beta}\psi_\alpha^a\psi_\beta^u.
\tag{17}
\]

The factor `1/2` in (16) is necessary: only the slow derivative color contributes to the full mixed Yukawa. Thus

\[
|\langle F_{SF}\rangle_f|
\le4\sqrt{q_{H_S^{\rm proj}}[f]\,\langle V_{\rm leak}\rangle_f},
\qquad
\pm F_{SF}\le\varepsilon H_S^{\rm proj}
+4\varepsilon^{-1}V_{\rm leak}.
\tag{18}
\]

This preserves all slow fermions and uses the full fast Clifford factor as a spectator at `λ=0`. It is not a canonical BFSS child Hamiltonian: the projected structure tensor generally violates Jacobi. The scalar control from (11) applies to its leakage.

## Sparse Clifford coefficient

A useful coarse replacement of the fundamental-color representation estimate does not need a graph Lie algebra. For one slow Majorana species, with `{c_a,c_b}=δ_ab`, define

\[
M_S=\sum_{a\in S}c_a\otimes t^a.
\]

For the normalized real and imaginary root pair of an edge, each off-diagonal entry of `M_S` is one CAR creation or annihilation operator, of norm one. The operator-valued matrix Schur estimate therefore bounds the off-diagonal part by `Δ`. Each diagonal entry is a real Clifford combination of Cartan generators, with square `(1−1/N)I/2`. Consequently

\[
\boxed{
\|M_S\|\le\Delta+\sqrt{\frac{1-1/N}{2}}.
}
\tag{19}
\]

This is an `O((Δ+1)²)` squared-norm bound, already independent of rank on a bounded-degree graph. It is deliberately not stated as a sharp linear-degree estimate. Left and right fundamental actions can each use (19), and their difference is bounded by twice its right-hand side without any false Lie-representation claim. A sharper graph-specific estimate may help constants but is unnecessary for the bounded-degree conclusion here.

This does not replace every fermionic multiplicity by graph degree. The separate [full-fermion calculation](../msg/live-graph-fermion18.md) shows that on a path graph, a slow boson `B_2=s t_12^R` has fast–fast Yukawa operator norm `8 sqrt(2)(N−3)|s|`, although `Δ=2`. Each of the `N−3` common fast neighbors contributes a physical root-triangle block. The graph reference retains this term coherently; bounding and discarding its whole operator norm would still pay a rank factor.

## Gauss law and moving frame

The physical Gauss generators remain exactly

\[
G^a=f^{abc}\left(x_I^bp_I^c-\frac i2\psi_\alpha^b\psi_\alpha^c\right).
\tag{20}
\]

No replacement by `f_e` or by the projected slow tensor is made. Equations (5), (7), and (16) hold on the full flat space before restriction and hence as expectations on any physical singlet core vector where the stated support condition applies. They do not assert that `H_e` or `H_S^proj` preserves the full singlet subspace. In general the fixed graph projection commutes only with a subgroup of the physical color action; nonclosure also prevents assigning an independent slow Gauss algebra.

A graph constructed from a moving simultaneous eigenframe needs a physical local chart, an equivariant projection, the exact induced kinetic form, and control of graph changes at the threshold. None is supplied by the frozen identities. In particular, a coordinate-dependent graph projection inside (4) would create additional derivative terms. Restricting the fixed-frame cap to singlets is not a substitute for proving a nonempty invariant local domain or constructing the chart.

## Leakage-retaining reference

The nondecaying term in (15) can be retained exactly. Write `L_IJ=F C_BB,IJ`, let `W_L` be its cubic superpotential column with the same normalization as (4), and define

\[
Q_{{\rm r},\alpha}=K_\alpha+W_{{\rm e},\alpha}+W_{L,\alpha},
\qquad
H_{\rm r}=\frac1{16}\sum_\alpha Q_{{\rm r},\alpha}^2\ge0.
\]
\[
Q_\alpha=Q_{{\rm r},\alpha}+W_{{\rm err},\alpha},
\qquad
C_{{\rm err},IJ}=S C_{BY,IJ}+F C_{YY,IJ}.
\tag{21}
\]

All coordinate derivatives and the full fermion space remain in `H_r`. Its potential and Yukawa content can be written explicitly as

\[
\boxed{
H_{\rm r}=H_{\rm e}+V_{\rm leak}
+N\sum_{I<J}\langle L_{IJ},F C_{BY,IJ}\rangle_{\rm HS}
+\frac12 F_{SF}(B).
}
\tag{22}
\]

The inner product is real on Hermitian matrices. The half-Yukawa factor is exactly the slow derivative contribution in (16). Thus positivity is the full square in (21), including the signed cubic source and mixed fermionic term in (22); the separate displayed summands need not be positive.

The two output sectors of `C_err` are orthogonal. Equations (12)–(14) give `V_err=(N/2)sum_{I<J}||C_err,IJ||HS²≤N²(2Δσ²τ²+τ⁴)`. Applying the same square discriminant to `Q_r+λW_err` proves

\[
\boxed{
H_{N,m}\ge\theta H_{\rm r}+M_m
-\frac\theta{1-\theta}N^2
\left(2\Delta\sigma^2\tau^2+\tau^4\right)I,
\qquad 0<\theta<1.
}
\tag{23}
\]

Equivalently, before the scalar cap, the exact difference `H_N−θH_r+θ V_err/(1−θ)` is `(1−θ)/16` times the sum of squares of `Q_r,α+W_err,α/(1−θ)`. This direct identity needs no antisymmetry or Jacobi claim for the retained output tensor. It also makes explicit that every kinetic direction remains in the estimate. Although `V_err(B,0)=0` pointwise, derivatives of `W_err` in fast directions can be nonzero there; (23) is not a frozen-fast-coordinate inequality.

For a family with uniformly bounded `Δ,σ,L`, take `τ²=L²/R`, `θ=1−R^{-1/2}`, and `R>1`. The scalar allowance in (23), divided by `N²`, is at most `2Δσ²L²/R^{1/2}+L⁴/R^{3/2}`. The coefficient of the complete graph reference tends to one. These are purely form-comparison consequences; no fast gap or oscillator trace is being claimed for `H_r`.

This reference retains the full slow commutator rather than replacing it by its slow-output projection. The price is the explicit quartic interaction `N<L,F C_BY>`, which is cubic in `B` and linear in `Y`, and its paired half-Yukawa term. In particular, (23) does not decouple the reference into independent slow and fast Hamiltonians. The original Gauss and fixed-frame qualifications remain exactly those above.

## Obstruction and next requirement

The independent obstruction note gives actual degree-two three-color examples. Write `H_ij=E_ij+E_ji` and `A_ij=E_ij−E_ji`, take `R/2<s<R`, and let `D_1=diag(−s,0,s)`. The slow graph is the path `1–2–3`, with `Δ=2` and `μ=1`. Put

\[
M=H_{12}+H_{23}+iA_{13},\qquad
P=M^2-2I=i(A_{12}+A_{23})+H_{13},
\qquad X_2=tM,\quad X_3=tP.
\tag{24}
\]

Both `M,P` have zero diagonal and commute. With all other coordinates zero except `X_1=D_1`, the actual quartic is `V_full=12Ns²t²`, while the slow quartic is `V_slow=4Ns²t²+4Nt⁴`. The background fast harmonic term is `8Ns²t²`. For every fixed `θ>0`, therefore,

\[
V_{\rm full}-\theta V_{\rm slow}
=4N\left[(3-\theta)s^2t^2-\theta t^4\right]
\longrightarrow-\infty.
\tag{25}
\]

Here `N=3` suffices; no large-rank limit is used. No finite scalar depending only on the graph and fixed gaps can repair this proposed comparison. Subtracting a positive background fast harmonic only strengthens the obstruction.

Even a fixed fast cap requires a nonzero coefficient loss if slow amplitudes are unbounded. Set `M_0=H_12+H_23`, `H_0=diag(−1/3,2/3,−1/3)`, and take `X_2=tM_0`, `X_3=b(H_0+H_13)`. The identity `H_0+H_13=M_0²−4I/3` makes these commute. If `b>0` and `sqrt(s²+b²)<R<2s`, the actual diagonal centers still define the same path graph, and the fast Gram cap is at most `b²I`. Directly,

\[
V_{\rm full}-\theta V_{\rm slow}-V_{\rm fast,lin}
=2N\left[(1-\theta)s^2-\theta b^2\right]t^2.
\tag{26}
\]

Thus no finite scalar works when `θ>s²/(s²+b²)`; coefficient one fails for every nonzero `b`. This quantifies a necessary loss of order `b²/s²` in that particular decoupled reference. The obstruction note also describes compact singlet packets whose Yukawa expectation vanishes and whose kinetic and mass costs are only quadratic in `t`, so the uncapped quartic obstruction persists at the physical all-state form level. The pointwise identities (24)–(26) already suffice to disprove a corresponding scalar quartic inequality.

These examples are consistent with (23): the local slow-amplitude cap fails as `t` grows, and the retained reference contains the interactions responsible for cancellation. They do not rule out a capped graph comparison with the necessary coefficient loss.

The strongest proved endpoint is (23): an exact positive interacting graph reference with a near-unit all-state scalar comparison controlled by degree and local amplitude, with no discarded slow-leakage penalty. The next substantive requirement is to control the retained cubic source and its paired mixed Yukawa without losing the full graph reference, and to derive geometric or energetic control on the weighted slow amplitudes. A heat theorem would additionally require the physical moving-frame and Gauss-domain construction, reference trace control, and coverage. No global thermal conclusion follows from the present algebra.
