# Weighted Yukawa matching obstruction

The weighted offblock Yukawa square cannot be bounded solely by the inverse-distance row profile, even on a dense nine-dimensional commuting grid and even after restricting to its residual Cartan-neutral fermion space. A perfect matching of short roots supports commuting color charges whose joint spin representation produces an additional factor \(N^{2/9}\). Adding the scalar-center fermion excitation energy with a rank-independent coefficient does not repair this weighted-square bound.

This is a statement about the proposed intermediate operator estimate. It does not refute a comparison retaining normal-coordinate support, complete Gauss kinetics, nonlinear interactions, or the full BFSS energy. The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read. The Markdown style skill was applied. The construction below is a new deduction without independent review.

## Weighted square

Let distinct scalar centers be \(c_a\in\mathbb R^9\), \(1\le a\le N\), with \(\sum_a c_a=0\). Write \(r_{ab}=|c_a-c_b|\). For each unordered root \(a<b\), use the trace-orthonormal real color generators

\[
T_{ab}=\frac{E_{ab}+E_{ba}}{\sqrt2},
\qquad
S_{ab}=\frac{-i(E_{ab}-E_{ba})}{\sqrt2}.
\tag{1}
\]

If \(v_{ab,\ell}\), \(1\le\ell\le8\), is an orthonormal basis of \((c_a-c_b)^\perp\), define

\[
S_w(C)=\sum_{a<b}\frac1{r_{ab}^2}
\sum_{\ell=1}^8
\left[
B(v_{ab,\ell}\otimes T_{ab})^2+
B(v_{ab,\ell}\otimes S_{ab})^2
\right].
\tag{2}
\]

Here \(B\) is the complete Yukawa coefficient from [offblock Yukawa square](offblock-yukawa-square.md), with all sixteen real adjoint Majorana flavors retained:

\[
B_{Ia}=\frac i2 f^{abc}\Gamma^I_{\alpha\beta}
\psi_\alpha^b\psi_\beta^c.
\tag{3}
\]

The sum in (2) is independent of the chosen perpendicular bases. It is positive and commutes with the residual diagonal gauge torus, because each real root plane occurs with both orthonormal color generators. The relevant row profile is

\[
R_2(C)=\max_a\frac1N\sum_{b\ne a}r_{ab}^{-2}.
\tag{4}
\]

Neither of the bounds \(S_w\preceq C N\sum_{a<b}r_{ab}^{-2}\) or \(S_w\preceq C N^3R_2(C)\), with a universal constant, holds in this setting.

## Grid and short matching

Take an even integer \(m\ge2\), set \(N=m^9\), and use the centered midpoint grid of side \(D>0\) in nine dimensions. Its mesh is

\[
h=D/m=D N^{-1/9}.
\tag{5}
\]

Match adjacent points along coordinate nine, using the first with the second point on each coordinate-nine line, the third with the fourth, and so on. This gives a perfect matching of \(p=N/2\) roots, all with displacement parallel to \(e_9\) and length \(h\). Relabel the colors so the matched pairs are \((j,N+1-j)\), \(1\le j\le p\). Relabeling has no effect on any distance profile.

The same shell count as in [dense cloud variance profile](dense-cloud-variance-profile.md#grid-and-inverse-profile) gives

\[
R_2(C)\le C_2D^{-2},
\qquad
\sum_{a<b}r_{ab}^{-2}\le\frac{C_2}{2}N^2D^{-2}.
\tag{6}
\]

Explicitly, a shell of offsets with maximum coordinate magnitude \(l\) contains at most \(Cl^8\) points, each at distance at least \(hl\). Thus a row sum is at most \(Ch^{-2}\sum_{l<m}l^6\le CND^{-2}\). Boundary points only decrease the count.

For each matched pair let \(T_j,S_j\) be (1), and put

\[
H_j=\frac{E_{jj}-E_{N+1-j,N+1-j}}{\sqrt2}.
\tag{7}
\]

These generate mutually commuting embedded \(SU(2)\) groups. Within each group, \([T_j,S_j]=i\sqrt2H_j\), and cyclic permutations give the other two relations. Since \(e_1\perp e_9\), the selected matching contribution is part of the actual normal square:

\[
S_w(C)\succeq
h^{-2}\sum_{j=1}^{p}
\left[B_1(T_j)^2+B_1(S_j)^2\right].
\tag{8}
\]

No estimate of the other positive terms is needed.

## Matching spin module

For one real Majorana flavor, use the Hermitian gauge generators

\[
q_a=-\frac i2 f^{abc}\psi^b\psi^c.
\tag{9}
\]

As derived in [offblock Yukawa square](offblock-yukawa-square.md#one-real-spin-flavor), the adjoint Clifford spin module is a sum of copies of the irreducible \(SU(N)\) representation \(V_{\rho_N}\), where

\[
(\rho_N)_a=\frac{N+1-2a}{2}.
\tag{10}
\]

The full sixteen-flavor module contains copies of \(V_{\rho_N}^{\otimes16}\) under the sixteen commuting flavor gauge actions. This can also be read directly from the spin character: each flavor contributes the positive-root product \(\chi_{\rho_N}\), and all Cartan zero directions contribute only multiplicity. Thus choosing states in that tensor product is legitimate in the original fermion module.

Let \(v_\rho\) be a highest-weight vector in one \(V_{\rho_N}\). It is highest weight for every matching \(SU(2)\), because \(E_{j,N+1-j}\) is a positive root. Its standard \(SU(2)\) spin is

\[
s_j=\frac{N+1-2j}{2},
\qquad1\le j\le p.
\tag{11}
\]

Indeed, the gauge action of \(H_j\) has highest eigenvalue
\((\rho_j-\rho_{N+1-j})/\sqrt2=\sqrt2s_j\).
The submodule generated from \(v_\rho\) by the commuting matching groups is therefore

\[
\bigotimes_{j=1}^{p}V_{s_j}.
\tag{12}
\]

Every diagonal matrix constant on each matched pair and traceless globally acts as zero on this submodule. Its value on the highest vector is zero because \(\rho_j+\rho_{N+1-j}=0\), and it commutes with every matching group. These pair-scalar generators, together with the \(H_j\), span the full diagonal Cartan algebra.

## Residual neutral state

Choose the Majorana flavor basis diagonalizing \(\Gamma^1\). Its eigenvalues consist of eight plus signs and eight minus signs: \((\Gamma^1)^2=1\), and anticommutation with another gamma matrix gives zero trace. In this basis,

\[
B_1(t)=-\bigl(Q_+(t)-Q_-(t)\bigr),
\qquad
Q_\pm(t)=\sum_{\alpha:\,\Gamma^1_{\alpha\alpha}=\pm1}
q_\alpha(t).
\tag{13}
\]

For each matched pair, couple the eight plus-flavor copies of \(V_{s_j}\) to their maximal spin \(J_j=8s_j\). Do the same in the eight minus flavors. Then couple these two equal spins to their normalized singlet

\[
\Omega_j\in[V_{J_j}\otimes V_{J_j}]^{SU(2)},
\qquad J_j=4(N+1-2j).
\tag{14}
\]

Taking the tensor product of these singlets over \(j\), inside the submodules (12) of all sixteen flavors, gives a normalized fermion state \(\Omega\). The construction imposes no permutation symmetry on the distinguishable flavor factors.

The total gauge generators \(Q_++Q_-\) of each matching \(SU(2)\) annihilate \(\Omega\). All pair-scalar Cartan generators also annihilate it by the property following (12). Hence

\[
G_F(H)\Omega=0
\quad\text{for every diagonal traceless }H.
\tag{15}
\]

Thus \(\Omega\) belongs to the exact residual Cartan-neutral fermion space of the distinct-center background. This is not a claim of full \(SU(N)\)-singlet support. The bosonic fast vacuum is also Cartan-neutral, so the construction is compatible with that residual frozen constraint.

For the trace-normalized generators, write \(Q_+(T_j)=\sqrt2J_{+,x}\), and similarly for \(S_j,H_j\). On the singlet, \(J_{-,a}\Omega_j=-J_{+,a}\Omega_j\). The reduced state of either spin is scalar, so

\[
\begin{aligned}
\left\langle\Omega_j,
\left[B_1(T_j)^2+B_1(S_j)^2\right]\Omega_j\right\rangle
&=8\left\langle J_{+,x}^2+J_{+,y}^2\right\rangle\\
&=\frac{16}{3}J_j(J_j+1).
\end{aligned}
\tag{16}
\]

This is a direct norm-square computation; it does not replace the two noncommuting generators by simultaneous eigenvalues.

Using

\[
\sum_{j=1}^{N/2}(N+1-2j)^2
=\frac{N(N^2-1)}6,
\qquad
\sum_{j=1}^{N/2}(N+1-2j)=\frac{N^2}{4},
\tag{17}
\]

equations (8), (14), and (16) yield

\[
\boxed{
\langle\Omega,S_w(C)\Omega\rangle
\ge h^{-2}\left[
\frac{128}{9}N(N^2-1)+\frac{16}{3}N^2
\right]
\ge\frac{128}{9D^2}N^{3+2/9}(1-N^{-2}).
}
\tag{18}
\]

Together with (6), this disproves both proposed profile bounds in the residual-neutral space. The mismatch diverges as \(N^{2/9}\), at every fixed \(D>0\).

## Fermion excitation energy

Let \(K_F(C)\) be the nonnegative scalar-center fermion excitation Hamiltonian: for each unordered root there are sixteen fermionic quasiparticle modes of frequency \(r_{ab}\). The diagonal fermions have zero frequency and remain unrestricted. Consequently,

\[
0\preceq K_F(C)\preceq16\sum_{a<b}r_{ab}\,1.
\tag{19}
\]

The nine-dimensional cube has diameter \(3D\), so on this grid

\[
\boxed{K_F(C)\preceq24N(N-1)D\,1.}
\tag{20}
\]

This upper bound applies in particular to \(\Omega\); no calculation of its detailed quasiparticle occupation is needed.

It follows that there are no rank-independent finite nonnegative functions \(A(D),B(D)\) for which the form inequality

\[
\frac1N S_w(C)
\preceq A(D)N^2+B(D)K_F(C)
\tag{21}
\]

holds for every grid rank, even after residual Cartan-neutral compression. Indeed, its right side has expectation at most \([A(D)+24D B(D)]N^2\), while (18) makes the left side grow as \(N^{2+2/9}/D^2\). The same conclusion holds if \(A(D)\) and \(B(D)\) are allowed to depend on finitely many inverse row profiles that stay uniformly bounded on this grid.

## Consequence for the comparison

The full unweighted partial-Casimir bound remains valid. The failure occurs when unusually short roots are selected inside many disjoint pairs: their associated color generators admit simultaneously large representation content, whereas the inverse row average divides their sparse incidence by the rank. Residual neutrality does not remove the large difference between the plus and minus gamma-flavor charges.

Equation (21) excludes a repair of this particular inverse-square annihilation-completion remainder using only the scalar-center fermion excitation energy with rank-independent coefficients. It does not exclude a direct estimate of the original linear Yukawa interaction that uses boson support, the combined boson–fermion energy denominators, or cancellations not captured by \(S_w\). In particular, it supplies no counterexample inside a prescribed small operator-norm tube, and no claim about the actual Gibbs weight of the constructed fermion states.

A successful all-root comparison must therefore retain more information than the inverse-distance row profile and the total fermion excitation energy when estimating this weighted square. The complete Gauss kinetic term, nonlinear interactions and normal-coordinate localization remain available mechanisms. None is discarded by the obstruction above.
