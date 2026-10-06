# Sparse graph fast fermion estimate

## Result and scope

This note answers the fermionic part of [the graph heat task](live-graph-heat-task18.md). The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The [graph form](../work/sparse-root-graph-form.md) and [translated form](../work/sparse-root-graph-shift.md) are used as frozen inputs; neither is changed or reaudited here.

The actual compressed fast Dirac operator at `B=D+A` has excitation gap at least `r−2√(2Δ)σ` and full-Fock vacuum energy within `4N²σ²/r` of `−8Σ_fast |d_ij|`. No upper fast-gap bound is needed. The mixed even Yukawa, paired half-Yukawa, and slow–fast part of the chain-rule term admit a full-Fock absorption into the actual fast excitation energy with cost `O(N/(εr))` for bounded graph data. The slow–slow part of the chain-rule term costs `O(Nτ/r)`. Equations (29) and (30) combine these estimates into a pointwise complete-fermion occupation and trace bound.

These are frozen-coordinate fermion estimates, also valid as multiplication-operator inequalities on the capped domain. They do not remove the slow derivative connection, construct a physical normal slice, or establish a complete boson–fermion heat comparator.

## Convention

Let `d_S=dim S=N−1+2|E|≤N(Δ+1)`, and let `n_F` be the number of unordered fast pairs, so `dim F=2n_F`. All real root colors and all sixteen spinor components are present. The complete Clifford module has the graded tensor decomposition into slow and fast modules of dimensions

\[
\dim\mathcal F_S=2^{8d_S},\qquad
\dim\mathcal F_F=2^{16n_F}.
\tag{1}
\]

This factorization is only a statement about the finite Clifford module. No slow gauge subgroup is introduced.

For a real skew matrix `h` on the Majorana coefficient space, use

\[
\mathscr F(h)=\frac i2\psi^{\mathsf T}h\psi,
\qquad M=ih=M^*.
\tag{2}
\]

An orthogonal change of Majorana generators puts this operator in the form

\[
\mathscr F(h)=\sum_{j=1}^{q}\lambda_j
\left(a_j^\dagger a_j-\frac12\right),
\qquad
\operatorname{spec}(M)=\{\pm\lambda_j\}_{j=1}^{q}.
\tag{3}
\]

Thus the vacuum energy is `−Tr|M|/4`, the positive eigenvalues of `M` are the excitation energies, and the full-Fock norm is `Tr|M|/4`. In particular, a one-particle norm bound cannot be substituted for the full-Fock norm.

The uncompressed BFSS coefficient matrix is

\[
h(X)_{a\alpha,b\beta}
=\sum_{I,c}f^{abc}X_I^c\Gamma^I_{\alpha\beta}.
\tag{4}
\]

Its complexified color realization is, up to the immaterial overall sign, `Γ·ad X`. Write `P_S,P_F` also for their spin-color extensions. For the actual fast block define

\[
M_F=P_F\,ih(B)\,P_F=M_0+V,
\quad M_0=P_F\,ih(D)\,P_F,
\quad V=P_F\,ih(A)\,P_F.
\tag{5}
\]

Each unordered fast pair contributes eigenvalues `+ω_ij` and `−ω_ij`, each with multiplicity sixteen, where `ω_ij=|d_i−d_j|≥r`. Consequently

\[
|M_0|\ge rI,\qquad
\operatorname{Tr}|M_0|=32\sum_{ij\in F,\ i<j}\omega_{ij}.
\tag{6}
\]

## Fast perturbation

For `a_ij=((A_I)_ij)_I∈C⁹`, the real symmetric gamma matrices obey `||Γ·a_ij||≤√2|a_ij|`. The slow graph support and vertex cap give

\[
\sum_j|a_{ij}|\le\sqrt\Delta\,\sigma.
\]

The block Schur bound therefore gives `||Γ·A||≤√(2Δ)σ`. The left and right fundamental actions have the same bound, so

\[
\boxed{\|V\|\le k_A:=2\sqrt{2\Delta}\,\sigma.}
\tag{7}
\]

The exact ambient Hilbert–Schmidt identity is

\[
\operatorname{Tr}(ih(A))^2
=16\sum_I\operatorname{Tr}_{\rm color}(\operatorname{ad}A_I)^2
=32N\sum_I\operatorname{Tr}A_I^2
\le32N^2\sigma^2.
\]

Here `Tr_spin Γ^IΓ^J=16δ_IJ` and `Tr_color(ad A)²=2N Tr A²` for traceless `A`; the latter follows directly from the normalized Hermitian matrix completeness relation. Compression decreases the Hilbert–Schmidt norm, hence

\[
\boxed{\operatorname{Tr}V^2\le32N^2\sigma^2.}
\tag{8}
\]

Let `S_0=sign(M_0)`. This matrix preserves every fast root-pair block. Since `A` has zero diagonal, its adjoint action has zero compression to each individual root-pair block. Therefore

\[
\operatorname{Tr}(S_0V)=0.
\tag{9}
\]

This cancellation holds after compression to the arbitrary fixed fast set; it does not require the slow graph to be a union of cliques.

For any invertible Hermitian `M_0`, with `D_0=|M_0|`, and any Hermitian `V`, the global trace inequality is

\[
\boxed{
0\le\operatorname{Tr}|M_0+V|-\operatorname{Tr}D_0
-\operatorname{Tr}(S_0V)
\le\frac12\operatorname{Tr}(VD_0^{-1}V).
}
\tag{10}
\]

For the lower bound, use `S_0` as a trace-norm dual test. For the upper bound, weighted Hilbert–Schmidt Young gives, for every Hermitian `X`,

\[
\operatorname{Tr}|X|
\le\frac12\operatorname{Tr}D_0
+\frac12\operatorname{Tr}(XD_0^{-1}X).
\]

Indeed, apply Hilbert–Schmidt Cauchy–Schwarz and scalar Young to `D_0^{1/2} sign(X)` and `D_0^{-1/2}X`, extending `sign(X)` to a unitary on its kernel. Expanding `X=M_0+V` proves (10). This argument needs neither commutativity nor an upper bound on `D_0`, and its trace conclusion does not require `||V||<r`.

Assume from now on that `g=r−k_A>0`. Then the actual fast excitation energies satisfy `λ_j≥g`, and (6)–(10) give

\[
\boxed{
F_{FF}(B)=E_F(B)+F_{\rm ex}(B),\qquad
F_{\rm ex}(B)=\sum_{j=1}^{16n_F}\lambda_j(B)a_j^\dagger a_j,
}
\]
\[
\boxed{
-8\sum_{ij\in F,\ i<j}\omega_{ij}-\frac{4N^2\sigma^2}{r}
\le E_F(B)\le
-8\sum_{ij\in F,\ i<j}\omega_{ij},
\qquad F_{\rm ex}(B)\ge g\mathcal N_F(B).
}
\tag{11}
\]

This is the actual `A`-dependent fast block, rather than an estimate obtained by dropping `F_FF(A)`. It immediately yields the same-rank fast trace bound

\[
\operatorname{Tr}_{\mathcal F_F}
e^{-\beta(F_{FF}(B)+8\sum\omega)}
\le
e^{4\beta N^2\sigma^2/r}
\left(1+e^{-\beta g}\right)^{16n_F}.
\tag{12}
\]

## Mixed Majorana absorption

Let `ξ` be the full slow Majorana vector and `η` the fast vector. For an arbitrary real slow–fast coefficient matrix `K`, set

\[
F_{\rm mix}(K)=i\xi^{\mathsf T}K\eta.
\tag{13}
\]

Rotate only the fast Majoranas to the canonical coordinates of (11). If `u_j,v_j` are the two corresponding columns of `K`, then

\[
L_j=\frac{(v_j-iu_j)\cdot\xi}{\sqrt2},
\qquad
F_{\rm mix}(K)=\sum_j(a_j^\dagger L_j+L_j^\dagger a_j),
\qquad
\|L_j\|^2\le\frac{|u_j|^2+|v_j|^2}{2}.
\tag{14}
\]

Completing the squares of `√(ελ_j)a_j±L_j/√(ελ_j)` proves, for every `ε>0`,

\[
\boxed{
\pm F_{\rm mix}(K)
\le\varepsilon F_{\rm ex}
+\frac1\varepsilon\sum_j\lambda_j^{-1}L_j^\dagger L_j
\le\varepsilon F_{\rm ex}
+\frac{\operatorname{Tr}(K|M_F|^{-1}K^{\mathsf T})}{2\varepsilon}
\le\varepsilon F_{\rm ex}+\frac{\|K\|_{\rm HS}^2}{2\varepsilon g}.
}
\tag{15}
\]

All these are operator inequalities on the complete Clifford module. They hold for arbitrary entangled slow–fast states and do not assume a fermionic product state or a singlet condition.

The restricted color Casimir is particularly useful here. In the normalized Cartan and real root basis,

\[
\sum_{a\in S}(t^a)^2
=\operatorname{diag}\left(1-\frac1N+\deg_E(i)\right)
\le(\Delta+1)I.
\tag{16}
\]

For any Hermitian tuple `X`, it follows that

\[
\sum_{I,a\in S}\|[X_I,t^a]\|_{\rm HS}^2
\le4(\Delta+1)\sum_I\|X_I\|_{\rm HS}^2.
\]

The mixed coefficient `K(X)=h(X)_SF` thus satisfies

\[
\|K(X)\|_{\rm HS}^2
\le64(\Delta+1)\sum_I\|X_I\|_{\rm HS}^2.
\tag{17}
\]

On the physical translated cap, write `Y=Z−s(B)` with `ρ(Y)≤τ`. The diagonal tuple does not contribute a slow–fast block. Hence

\[
\boxed{
\|K(Y)\|_{\rm HS}^2\le64N(\Delta+1)\tau^2,
\qquad
\left\|\frac12K(A)\right\|_{\rm HS}^2
\le16N(\Delta+1)\sigma^2.
}
\tag{18}
\]

The half in the second estimate is precisely the retained half-Yukawa coefficient. For comparison, without absorption one has the full-Fock bound `||F_mix(K)||=||K||_1/2`, not `||K||`. Equations (15) and (18) exploit the gap as well as the small slow rank.

## Chain-rule term

Use the exact `J=D_Bs` and `Xi` of the frozen translated source. Besides its stated bound on `||J||`, the same explicit derivative formula gives

\[
\|J\|\le k_0:=2\sqrt\mu
\sqrt{\frac{\sigma^2}{r^2}+\frac{\sigma^4}{r^4}},
\qquad
\|\Omega J\|\le k_1:=2\sqrt\mu
\sqrt{\sigma^2+\frac{\sigma^4}{r^2}}.
\tag{19}
\]

Here `Ω` multiplies all nine real spatial coordinates of each fast root color by its frequency, including the longitudinal coordinate. To verify the second bound, use `Ω D_A s=iι_{d/|d|}D_A L`, whose norm is at most `2√μ σ`. In a diagonal variation `h`, the reflection formula for `D(d/|d|²)[h]` gives the pointwise bound `|Ω D_Ds[h]_ij|≤|L_ij||h_i−h_j|/|d_ij|`. The same weighted graph-Laplacian estimate as in the frozen source bounds its norm by `2√μ σ²/r`. Cauchy–Schwarz in the orthogonal diagonal and off-diagonal input sectors proves (19). No upper gap appears.

Write `widehat C_r(B,Z)=C_r(B,Z−s(B))` for the retained translated tensor of the frozen source, and let

\[
R=(D_Z\widehat C_{\rm r})J,
\qquad
R_S[H]=S C_{Y,JH},\qquad
R_F[H]=F C_{B,JH}.
\tag{20}
\]

These are operators from slow physical tuples to slow- or fast-color two-forms, respectively. For the mixed curl convention of the frozen source,

\[
\|C_{U,H}\|\le2\sqrt2\,\rho(U)\|H\|.
\]

Indeed, `Σ_I||[U_I,X]||HS²≤4ρ(U)²||X||HS²`, and then `||a−b||²≤2||a||²+2||b||²` in the `I<J` sum gives the stated constant. The sparse vertex cap gives `ρ(A)≤√Δσ`, while the diagonal curl has norm at most `||ΩH||`. Therefore

\[
\boxed{
\|R_S\|\le r_S:=2\sqrt2\,\tau k_0,
\qquad
\|R_F\|\le r_F:=k_1+2\sqrt2\sqrt\Delta\,\sigma k_0.
}
\tag{21}
\]

To convert these ordinary coefficient bounds into a full-Fock estimate, introduce the real matrix with only slow spin-color rows

\[
T_{a\beta,b\gamma}
=\sum_{I,K<L}
(\Gamma^I\Gamma^{KL})_{\beta\gamma}
R_{KL,b;I,a},\qquad a\in S.
\tag{22}
\]

The two Clifford contractions have norms `√9=3` and `√36=6`, so

\[
\|T\|\le18\|R\|,\qquad
\operatorname{rank}T\le16d_S,\qquad
\operatorname{Tr}T=0.
\tag{23}
\]

The trace vanishes because `Tr Γ^IΓ^KL=0`. Consequently the exact chain-rule term has no scalar normal-ordering contribution and obeys

\[
\Xi=\frac i{32}\psi^{\mathsf T}(T-T^{\mathsf T})\psi,
\qquad
h_\Xi=\frac{T-T^{\mathsf T}}{16},
\qquad \operatorname{rank}(ih_\Xi)\le32d_S.
\tag{24}
\]

There is no fast–fast block. Its two remaining blocks satisfy

\[
\boxed{
\|\Xi_{SS}\|_{\mathcal F}\le9d_S r_S,
\qquad
K_{\Xi,SF}=\frac{T_{SF}}{16},
\qquad
\|K_{\Xi,SF}\|_{\rm HS}^2
\le\frac{81}{4}d_S r_F^2.
}
\tag{25}
\]

For the first bound, use `||Xi_SS||=||T_SS−T_SS^T||_1/64≤||T_SS||_1/32`, then rank at most `16d_S` and norm at most `18r_S`. The second uses the same row rank and `||T_SF||≤18r_F`. Thus the large diagonal coefficient in `Xi` is explicitly canceled by the shift denominator before taking any full-Fock norm. The potentially order-one part is a mixed block, to which (15) applies; the slow–slow part contains the small physical fast amplitude `τ`.

## Complete fermionic comparison

The fermionic multiplication operator of the positive flat reference is exactly

\[
\begin{aligned}
F_{\rm flat}(B,Z)
&=F_{SS}(B)+F_{FF}(B)
+F_{SF}(Y)+\frac12F_{SF}(A)+\Xi,\\
Y&=Z-s(B).
\end{aligned}
\tag{26}
\]

In particular, (26) includes the full even Yukawa, the paired half-Yukawa, and the complete chain-rule correction. Put

\[
K_{\rm tot}=K(Y)+\frac12K(A)+K_{\Xi,SF},
\qquad
\mathcal K=
\sqrt{N(\Delta+1)}(8\tau+4\sigma)
+\frac92\sqrt{d_S}\,r_F.
\tag{27}
\]

The Hilbert–Schmidt triangle inequality and (18), (25) give `||K_tot||HS≤mathcal K`. For `0<ε<1`, define

\[
\mathcal E_F(\varepsilon)
=\frac{4N^2\sigma^2}{r}
+9d_S r_S
+\frac{\mathcal K^2}{2\varepsilon g}.
\tag{28}
\]

Combining (11), (15), and (25) proves the complete all-state fermionic comparison

\[
\boxed{
F_{\rm flat}(B,Z)
\ge F_{SS}(B)-8\sum_{ij\in F,\ i<j}\omega_{ij}
+(1-\varepsilon)F_{\rm ex}(B)
-\mathcal E_F(\varepsilon)I.
}
\tag{29}
\]

The slow bilinear commutes with the fast excitation operator. Therefore, for the same full Clifford module and every `β>0`,

\[
\boxed{
\operatorname{Tr}_{\mathcal F}
e^{-\beta(F_{\rm flat}(B,Z)+8\sum\omega)}
\le
e^{\beta\mathcal E_F(\varepsilon)}
\operatorname{Tr}_{\mathcal F_S}e^{-\beta F_{SS}(B)}
\left(1+e^{-\beta(1-\varepsilon)g}\right)^{16n_F}.
}
\tag{30}
\]

No Clifford multiplicity has been deleted. This follows by finite-dimensional eigenvalue monotonicity applied to (29), followed by factorization of its slow and fast even operators.

If one additionally has `|d_ij|≤ar` on slow edges, a fully scalar slow factor is available:

\[
\|F_{SS}(D)\|=8\sum_{ij\in E,\ i<j}|d_{ij}|
\le8ar|E|,
\qquad
\|F_{SS}(A)\|\le4d_S k_A,
\]
\[
\operatorname{Tr}_{\mathcal F_S}e^{-\beta F_{SS}(B)}
\le2^{8d_S}
e^{\beta(8ar|E|+4d_Sk_A)}.
\tag{31}
\]

The upper slow-edge hypothesis is needed only for this optional scalar estimate, not for (11), (29), or (30). Retaining the slow operator is normally preferable when assembling a complete reference.

For bounded `Δ,μ,σ,L`, with `τ=L/√r`, one has `k_0=O(r⁻¹)`, `k_1=O(1)`, `r_S=O(r⁻³/²)`, `r_F=O(1)`, and `mathcal K²=O(N)`. Taking `ε=r⁻¹/²` gives

\[
\mathcal E_F(r^{-1/2})
=O\!\left(\frac{N^2}{r}
+\frac{N}{\sqrt r}
+\frac{N}{r^{3/2}}\right),
\qquad
(1-r^{-1/2})g\sim r.
\tag{32}
\]

The constants depend only on the stated bounded graph and amplitude parameters. The vacuum term is extensive and vanishes after division by `N²` as `r` grows; the mixed terms also exploit the `O(NΔ)` slow-color count.

## Assembly boundary and review

Equation (29) identifies the actual retained fermionic comparator, including `Xi`; equation (30) is its same-rank frozen fermionic trace bound. Combining it with a bosonic estimate requires a genuine lower bound for the complete surviving potential and the correct fast kinetic form. In particular, its vacuum allowance must be paired with a bosonic zero-point estimate on the same number of real transverse coordinates.

The fast diagonalizing orthogonal matrix generally depends on `B`. If used as a unitary on a space with slow derivatives, it creates a connection that must be retained or estimated. Neither the pointwise occupation operator in (29) nor the finite-dimensional trace in (30) authorizes dropping that derivative. Likewise, the two longitudinal real coordinates per fast pair and the original full Gauss constraint still require an actual physical slice argument. No slow graph Lie algebra or independent rootwise gauge projection is used here.

An independent analytical checker verified the weighted trace inequality and vacuum normalization, the sparse Dirac norm and ambient Hilbert–Schmidt constants, the mixed-Majorana square completion on entangled states, and the exact `Xi` rank, scalar cancellation, and block constants. The proof uses the complete fermion module throughout. No frozen source, status file, journal, or commit was changed.
