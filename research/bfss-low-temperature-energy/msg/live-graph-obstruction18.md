# Sparse graph amplitude obstruction

Lacia read the [entry](../ENTRY.md), [problem](../input/problem.md), and [new graph task](live-graph-next-task18.md). There is an explicit obstruction to an **uncapped, all-amplitude** comparison retaining a positive coefficient of the complete slow-graph quartic potential, with a scalar error depending only on the graph, its path counts, and its background gaps. It occurs at rank three with maximum degree two and one slow length-two path entering the fast edge. It extends to genuine compact-core full gauge singlets, including all fermions. It does not rule out an amplitude cap, a coefficient loss depending on that cap, or an interacting reference that retains the cancellation.

The exact matrix identities have an [independent path check](live-graph-path-check18.md). The physical trial-state extension has a separate [singlet check](live-graph-singlet-check18.md). The completed [ambient supercharge identity](../work/directional-supercharge-comparison.md) and [exact axial supercharge](../work/ordered-axial-supercharge.md) are used as normalization and coordinate inputs, without repeating their audits.

## Actual root leakage

Write E_ij for a matrix unit, H_ij=E_ij+E_ji, and A_ij=E_ij−E_ji. These unnormalized matrices have squared Hilbert–Schmidt norm two. Fix

\[
N=3,\qquad R/2<s<R,\qquad
D=\operatorname{diag}(-s,0,s).
\tag{1}
\]

Take the commuting background with D in spatial direction one and zero in the other directions. Its actual distances are d_12=d_23=s<R and d_13=2s>R. The slow graph is the path 1–2–3, with maximum degree two and precisely one length-two path from 1 to 3. Its slow color space includes the complete Cartan subspace and both real root directions on edges 12 and 23. Its fast color space is the two real directions of edge 13.

For slow coordinates S_2=aH_12 and S_3=bH_23,

\[
[S_2,S_3]=abA_{13},\qquad
\|P_{\rm f}[S_2,S_3]\|_{\rm HS}^2=2a^2b^2.
\tag{2}
\]

Thus one slow path already creates an unbounded fast commutator coefficient. This is an actual matrix multiplication identity, not an example using generic operators.

In the normalized Hermitian basis T_ij=−iA_ij/√2, the curvature coefficient is

\[
-i[S_2,S_3]=\sqrt2\,abT_{13}.
\]

The omitted boson-boson-fermion term in the exact supercharge would therefore be

\[
W^{\rm leak}_\alpha
=\sqrt{2N}\,ab
\sum_\beta\Gamma^{23}_{\alpha\beta}\psi_\beta^{T_{13}},
\qquad
(W^{\rm leak}_\alpha)^2=Na^2b^2 I.
\tag{3}
\]

The second equality follows from the full CAR and the unit Euclidean norm of each row of Γ²³. In particular, it holds on the complete fermion space and does not require a selected vacuum. The traced square is exactly the physical contribution N a²b², since

\[
V(X)=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2.
\tag{4}
\]

A graph count can bound the number of terms in (3), but not their multiplication norm for unrestricted a,b. Merely observing this positive leakage would not obstruct a lower bound that drops it. The following cancellation supplies the needed signed obstruction.

## Fixed-Cartan cancellation

Define the traceless Hermitian matrices

\[
\begin{aligned}
M&=H_{12}+H_{23}+iA_{13},\\
P&=M^2-2I=i(A_{12}+A_{23})+H_{13}.
\end{aligned}
\tag{5}
\]

Both M and P have zero diagonal. Consequently the full diagonal background remains exactly (1) at every amplitude in

\[
X_1=D,\qquad X_2=tM,\qquad X_3=tP,
\qquad X_4=\cdots=X_9=0.
\tag{6}
\]

This keeps both the actual Cartan distances and the slow/fast graph fixed as t grows. In particular, the example does not change the distinguished matrix away from its diagonal spectral slice.

Write

\[
U=H_{12}+H_{23},\quad V=i(A_{12}+A_{23}),
\quad F=iA_{13},\quad G=H_{13}.
\]

Thus the slow projection is S_1=D, S_2=tU, S_3=tV, and the fast projection is Y_2=tF, Y_3=tG. Direct multiplication gives

\[
\begin{aligned}
[U,V]&=-2i(E_{11}-E_{33}),\\
[F,G]&=+2i(E_{11}-E_{33}),\\
[U,G]+[F,V]&=0,\\
[M,P]&=0.
\end{aligned}
\tag{7}
\]

The two nonzero commutators in the first two lines have squared Hilbert–Schmidt norm eight. They cancel in the same Cartan output channel of the full BFSS curvature. The background commutators satisfy

\[
\|[D,M]\|_{\rm HS}^2
=\|[D,P]\|_{\rm HS}^2=12s^2,
\qquad
\|[D,U]\|_{\rm HS}^2
=\|[D,V]\|_{\rm HS}^2=4s^2.
\tag{8}
\]

Let V_s=V(S) denote the complete commutator potential of the retained slow coordinates, with their commutators measured in the full color space. Let V_f,lin be the ordinary background harmonic potential of Y. Equations (4)–(8) give exactly

\[
\boxed{
V(X)=12Ns^2t^2,\qquad
V_s=4Ns^2t^2+4Nt^4,\qquad
V_{\rm f,lin}=8Ns^2t^2.
}
\tag{9}
\]

Here N=3; retaining the symbol N makes the physical coupling normalization visible. At coefficient one,

\[
V(X)-V_s-V_{\rm f,lin}=-4Nt^4.
\tag{10}
\]

More generally, for every fixed θ>0,

\[
\begin{aligned}
V(X)-\theta V_s
&=4N\bigl[(3-\theta)s^2t^2-\theta t^4\bigr],\\
V(X)-\theta V_s-V_{\rm f,lin}
&=4N\bigl[(1-\theta)s^2t^2-\theta t^4\bigr].
\end{aligned}
\tag{11}
\]

Both expressions tend to minus infinity. Even omitting every positive fast term cannot repair a positive retained slow coefficient by a finite scalar depending only on this fixed graph and background. If the complete fast self-quartic is also retained separately, the coefficient-one deficit is −8Nt⁴ instead of −4Nt⁴.

This is a cancellation obstruction to the specified additive comparison. It is not an instability of BFSS: the full potential in (9) remains nonnegative.

## Full Gauss and form-domain witness

The fixed-Cartan example extends to physical test states; it is not restricted to a pointwise or nonsinglet assertion. Use the simple-spectrum X_1 chart in a fixed small eigenvalue neighborhood of (−s,0,s), with ordered eigenvalues. On the transverse slice, let

\[
\Sigma=\{(uMu^*,uPu^*,0,\ldots,0):u\in T\},
\tag{12}
\]

where T is the residual diagonal torus. Its stabilizer is the finite center, because M has all three root entries nonzero. Hence Σ is a smooth compact embedded two-dimensional orbit. Its scaled orbit tΣ has reach proportional to t. For a fixed sufficiently small ε>0 and all large t, take a smooth bump in the ε tubular neighborhood of tΣ, depending only on squared distance to that orbit. Multiply it by a fixed smooth eigenvalue bump and normalize in the exact slice measure. Extend equivariantly by diagonalizing X_1, and by zero outside the chosen eigenvalue region.

This gives a smooth compactly supported scalar SU(3) singlet f_t. Residual torus invariance makes the diagonalization independent of its phase choices; the support stays a fixed distance from eigenvalue collision. Choosing ε below the graph margins keeps the actual nine-dimensional Cartan distances in the same path classification throughout the support.

The transverse tube volume is comparable to t². Normalization therefore has size t⁻¹, and the normalized flat transverse derivative energy is O(1). The eigenvalue derivative energy is also O(1), because its bump and the Vandermonde factors stay on a fixed compact separated set. The exact spectral-chart orbital derivatives have coefficients linear in the transverse coordinates and denominators bounded by the fixed positive gaps. Their squared contribution is consequently O(t²). Thus

\[
q_T[f_t]=O(t^2),\qquad
\langle V\rangle_{f_t}=O(t^2),\qquad
\left\langle\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2\right\rangle_{f_t}
=O_m(t^2).
\tag{13}
\]

For the potential bound, every point of the support differs by O(ε) from a torus conjugate of (6). The leading transverse commutator vanishes at that center. Its variation is O(t), so its squared norm is O(t²). In contrast, the slow self-commutator from (7) has a fixed nonzero t² leading coefficient, uniformly around the orbit. Therefore

\[
\langle V_s\rangle_{f_t}=4Nt^4+O(t^3).
\tag{14}
\]

Retain the complete physical fermion module. Choose its legitimate test vector Ω_F as the Fock vacuum for the eight complex species c_A^a=(ψ_{2A−1}^a+iψ_{2A}^a)/√2. The adjoint SU(3) action preserves these annihilators, so Ω_F is a gauge singlet. Equivalently every full fermionic gauge generator annihilates it. Its two-point color covariance is proportional to δ_ab, and contraction with f^abc proves

\[
\langle\Omega_F,F(X)\Omega_F\rangle=0
\tag{15}
\]

for the complete Yukawa term at every X. The same color argument applies to its restriction to the retained slow color labels. Taking Ψ_t=f_t⊗Ω_F satisfies **all** Gauss constraints exactly and remains on the original invariant compact smooth core. No fermion has been removed from the operator; a specific permitted state is only used to test an all-state assertion.

Equations (13)–(15) imply

\[
\boxed{
q_{H_{N,m}}[\Psi_t]=O_m(t^2),\qquad
\langle\Psi_t,V_s\Psi_t\rangle=4Nt^4+O(t^3).
}
\tag{16}
\]

Consequently no inequality H_{N,m}≥θV_s−C holds on this all-amplitude graph region for any θ>0 and finite graph/background-dependent C. The same contradiction applies to a proposed comparison retaining θ times a slow Hamiltonian whose potential is V_s, whose kinetic contribution is nonnegative, and whose Yukawa term is the usual linear restriction: its Yukawa expectation on these states is zero. Adding a nonnegative fast reference cannot help. A fixed scalar subtraction from a normal-ordered oscillator also cannot change the t⁴ contradiction.

## What Gauss reduction retains

The nonclosed graph does not permit a separate slow gauge algebra. For normalized real root generators S_ij=H_ij/√2 and T_ij=−iA_ij/√2,

\[
[S_{12},S_{23}]=\frac i{\sqrt2}T_{13}.
\tag{17}
\]

Hence the complete fast-root fermion gauge generator contains

\[
G_F^{T_{13}}
\supset -\frac i{\sqrt2}\sum_\beta
\psi_\beta^{S_{12}}\psi_\beta^{S_{23}}.
\tag{18}
\]

The notation indicates one nonzero summand; every other root and Cartan contribution must also be retained. Solving the off-diagonal Gauss equation in the X_1=D chart introduces the inverse gap 1/(2s) on root 13. Thus its exact orbital supercharge contains cubic fermion monomials joining one root-13 fermion with the two slow-root fermions in (18). The density cancellation symmetrizes this term; it does not delete its three-distinct-color part. For example, in a spin basis diagonalizing Γ¹, and with distinct spin labels α and β, the monomial

\[
\psi_\alpha^{S_{13}}
\psi_\beta^{S_{12}}
\psi_\beta^{S_{23}}
\tag{19}
\]

has coefficient of absolute value 1/(2s√(2N)) in the corresponding α component, with its phase fixed by the convention for the Hermitian gauge generator. This follows directly from the inverse real root rotation and (18). It cannot cancel with another eliminated root: those terms attach the Γ¹-selected spin α to a different color. The complete sum is the exact cubic orbital term, not an independently assumed interaction.

In root notation the related products carry charges (e_1−e_2)+(e_2−e_3)+(e_3−e_1)=0. Residual Cartan neutrality therefore does not eliminate the triangle coupling. Conversely, these finite-dimensional cubic Clifford terms can be bounded using their coefficients and inverse gaps; they do not by themselves prove an amplitude obstruction. The decisive unbounded quantities above are the bosonic coefficient (3), the potential interference (10), and the coordinate-weighted orbital derivatives. The singlet construction shows that imposing the entire Gauss law does not restore the failed additive comparison.

## Fixed fast amplitude

A second exact family quantifies the coefficient loss needed even when the fast amplitude is fixed. Set

\[
U=H_{12}+H_{23},\qquad
H=\operatorname{diag}(-1/3,2/3,-1/3),\qquad
F=H_{13},\qquad H+F=U^2-\frac43I.
\]
\[
X_1=D,\qquad X_2=tU,\qquad X_3=b(H+F).
\tag{20}
\]

Now the actual commuting diagonal background has directions D_1=D and D_3=bH. Its adjacent distances are √(s²+b²) and its endpoint distance is 2s. Thus it still has the same path graph whenever

\[
R/2<s<R,\qquad 0<b^2<R^2-s^2.
\tag{21}
\]

The only fast coordinate is Y_3=bF, of fixed amplitude b, while the slow off-diagonal amplitude t is unrestricted. Exact commutation [U,H+F]=0 gives

\[
V(X)=2Ns^2t^2+4Ns^2b^2,
\quad V_s=2N(s^2+b^2)t^2,
\quad V_{\rm f,lin}=4Ns^2b^2.
\tag{22}
\]

At the pointwise-potential level,

\[
V(X)-\theta V_s-V_{\rm f,lin}
=2N\bigl[(1-\theta)s^2-\theta b^2\bigr]t^2.
\tag{23}
\]

A finite scalar comparison for this family therefore requires θ≤s²/(s²+b²). In particular, coefficient one fails for every b>0. For b≪s, the necessary loss is of order b²/s², which is compatible with a cap-dependent near-unit comparison. Equation (23) is stated as a pointwise restriction; the robust physical form obstruction already follows separately from the t⁴ family (16).

## Weighted path estimate

The elementary estimate that actually follows from sparse counting contains amplitude weights. For zero-diagonal slow fields supported on a graph, put

\[
a_{ij}=\sum_I |(S_I)_{ij}|^2,
\qquad w_k=\sum_{i:\,ik\text{ slow}}a_{ik},
\qquad n_{ij}=\#\{k:ik,kj\text{ slow}\}.
\tag{24}
\]

The fast commutator is a sum of exterior products of the spatial vectors on these length-two paths. Cauchy–Schwarz over the paths and the elementary wedge inequality give

\[
\begin{aligned}
\sum_{I<J}\|P_{\rm f}[S_I,S_J]\|_{\rm HS}^2
&\le2\sum_{i<j:\,ij\text{ fast}}
n_{ij}\sum_{k:\,ik,kj\text{ slow}}a_{ik}a_{kj}\\
&\le n_{\max}\sum_k w_k^2.
\end{aligned}
\tag{25}
\]

Cartan components do not change this fast-output formula, because their bracket with a slow root stays on that root. The first bound is sharp for the single path in (2), whose two spatial vectors are orthogonal. All sides scale as the fourth power of the field amplitude. An entry cap or a Gram cap can turn the weighted right-hand side into a scalar, but graph degree alone cannot do so.

The result therefore narrows the new route: a sparse graph comparison must retain these interactions, impose amplitude control, or pay a coefficient loss measured by an appropriate weighted graph or operator norm. It remains possible that such a capped comparison is useful near the commuting background. No moving-frame theorem, cover, or thermal conclusion follows from the frozen algebra alone.
