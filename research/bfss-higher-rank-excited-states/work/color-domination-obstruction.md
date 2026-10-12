# Color domination obstruction

Date: 2026-10-12. The unit [ENTRY.md](../ENTRY.md) and current [STATUS.md](../STATUS.md) were read in full. This note records an exact comparison that removes the Yukawa matrix at the high-spin error scale, together with obstructions to replacing a charged internal state by a physical singlet through ordinary positivity. The deductions are not independently reviewed. No comparison between the full charged and physical spectral bottoms is asserted.

## Result

Write

$$
H_2^{\mathrm{ung}}=B_2+V_F,\qquad B_2=-\frac12\Delta+V_4
$$

on the fixed 48-real-fermion module $\mathscr F_2$. Both operators commute with total spatial Spin(9) and total color SU(2). Let $e_2(\mu,\tau)$ and $b_2(\mu,\tau)$ be their spectral bottoms in the same joint spatial/color isotype. For every nonnegative integer $m<\mu_2-6$, set $a_m=(m+9)/3$. On that isotype,

$$
\boxed{
\left(1-\frac{C_F}{a_m}\right)q_{B_2}
\le q_{H_2^{\mathrm{ung}}}
\le\left(1+\frac{C_F}{a_m}\right)q_{B_2},
\qquad C_F=16\sqrt{\frac23}.
}
\tag{1}
$$

For $a_m>C_F$, these are equivalent closed forms with the same domain, and their bottoms satisfy the corresponding multiplicative inequalities. In particular, uniformly in color type,

$$
\mu_2\ge c_0k,\qquad b_2(\mu,\tau)\le C_0k^{4/3}
\quad\Longrightarrow\quad
\boxed{\ |e_2(\mu,\tau)-b_2(\mu,\tau)|\le Ck^{1/3}.\ }
\tag{2}
$$

Equation (2) reduces the matrix contribution to the error scale required by the occupied-channel estimate in [high-spin-exterior-barrier.md](high-spin-exterior-barrier.md), equation (12). It does not compare charged and singlet bosonic sectors. Such a comparison still has to retain their spatial representation labels.

Ordinary group averaging does not map a charged state to a physical singlet with the same energy. Standard componentwise positivity is unavailable for the actual Yukawa family. Moreover, singlet domination fails in an explicit invariant fermion block of the exact color-orbit tangential operator. The last statement is an obstruction to a local comparison, not a counterexample for the full BFSS Hamiltonian.

## Same-sector Yukawa comparison

The confinement argument used in [charged-su2-semiclassical-lower.md](charged-su2-semiclassical-lower.md) applies before the color Gauss restriction. Before subtracting the Yukawa term, that argument gives

$$
q_{B_2}[\psi]\ge\frac14\|\nabla\psi\|^2
+\frac{m+9}{3}\int |B|\,\|\psi(B)\|^2\,dB,
\qquad m<\mu_2-6.
\tag{3}
$$

The fixed shift six is the fermionic stabilizer-weight bound computed in [su2-fermion-constant.md](su2-fermion-constant.md). The same note proves the exact pointwise estimate $\|V_F(B)\|\le C_F|B|$. Hence

$$
\left|\langle\psi,V_F\psi\rangle\right|
\le C_F\int |B|\,\|\psi(B)\|^2\,dB
\le\frac{C_F}{a_m}q_{B_2}[\psi].
\tag{4}
$$

This proves (1) on a smooth equivariant core. When $C_F/a_m<1$, relative form boundedness extends it to the closed forms and identifies their form domains. Taking infima proves

$$
\left(1-\frac{C_F}{a_m}\right)b_2(\mu,\tau)
\le e_2(\mu,\tau)
\le\left(1+\frac{C_F}{a_m}\right)b_2(\mu,\tau).
\tag{5}
$$

Choose the largest allowed integer $m$. Then $a_m\ge(\mu_2+2)/3$, so (2) follows from (5). No bound on the color representation dimension or Casimir occurs in this argument.

Although $B_2$ acts on the same fermion module in this formulation, its action on that module is the identity. Its spectral bottom is therefore the infimum of the scalar bosonic bottoms over orbital spatial/color types whose tensor product with $\mathscr F_2$ contains $(\mu,\tau)$. The fixed finite module permits only bounded representation shifts. It does not force the orbital color type to be trivial.

For occupied levels $n\ge1$, an additive $O(k^{1/3})$ error is bounded by $O(k^{1/3}n)$. Thus matrix positivity is unnecessary for the Yukawa part of the proposed estimate $e_{k,n}\ge\tau_k-Ck^{1/3}n$. The zero-occupation physical channel must retain its exact threshold separately. No completed proof of that occupied estimate is supplied by (1) alone.

## Group averaging

Let $U(g)$ be the total color action and $P_0=\int_{\mathrm{SU}(2)}U(g)\,dg$ the orthogonal projection onto physical singlets. If $\psi$ belongs to a nontrivial color isotype, then

$$
P_0\psi=0.
\tag{6}
$$

Replacing vector averaging by density-matrix averaging does not fix this problem. Put

$$
\rho_{\mathrm{av}}=\int U(g)|\psi\rangle\langle\psi|U(g)^*\,dg.
$$

It commutes with the color action and preserves the Hamiltonian expectation. Nevertheless, if $P_\tau\psi=\psi$ for a nontrivial isotype,

$$
P_\tau\rho_{\mathrm{av}}P_\tau=\rho_{\mathrm{av}},\qquad
P_0\rho_{\mathrm{av}}P_0=0.
\tag{7}
$$

An invariant density matrix can be supported entirely on charged states. Physical singlet support is a stronger condition.

Taking a fiber norm instead gives the usual scalar Kato estimate

$$
q_{H_2}[\psi]\ge
q_{-\Delta/2+V_4+v_{\min}}[\|\psi\|],
\qquad v_{\min}(B)=\min\sigma(V_F(B)).
\tag{8}
$$

The scalar norm loses the fermionic eigenspace and the spatial representation carried by $\psi$. In particular, highest-weight phases cancel in the norm. Equation (8) therefore does not compare the same, or a controlled finite set of shifted, spatial sectors of the physical matrix Hamiltonian.

## Fixed-basis positivity obstruction

This subsection concerns the standard cone of componentwise nonnegative functions in a constant fermion basis. It does not rule out every possible nonlinear comparison or every abstract cone.

For a matrix Schrödinger semigroup to preserve that cone, its multiplication part must have real nonpositive off-diagonal entries in that basis. The actual Yukawa family is linear and odd:

$$
V_F(-B)=-V_F(B).
$$

Applying the off-diagonal sign requirement at both $B$ and $-B$ forces every Yukawa off-diagonal entry to vanish. Thus such a basis would simultaneously diagonalize all Yukawa coefficient matrices.

Fix spatial direction nine and split the real spinor space into the eight-dimensional eigenspaces of $\gamma^9$. Define the ordinary color-rotation generators on the two corresponding 24-real-fermion modules by

$$
S_{\pm,a}=-\frac i2\varepsilon_{abc}
\sum_{\alpha:\,\gamma^9_\alpha=\pm1}
\theta^b_\alpha\theta^c_\alpha.
$$

They generate commuting SU(2) actions. In the source normalization $f_{abc}=\sqrt2\varepsilon_{abc}$, the Yukawa coefficient of $B_9^a$ is $-\sqrt2K_a$, where $K_a=S_{+,a}-S_{-,a}$. But

$$
[K_a,K_b]=i\varepsilon_{abc}(S_{+,c}+S_{-,c}),
\tag{9}
$$

which is nonzero on $\mathscr F_2$. Simultaneous diagonalization is impossible. Consequently the ordinary fixed-basis Perron–Frobenius mechanism is unavailable for this Hamiltonian.

## Exact color-orbit certificate

Consider the rank-one configuration orbit

$$
B_9=rn,\quad n\in S^2,\quad r>0,\qquad B_I=0\quad(I\ne9).
$$

Its induced metric is $r^2$ times the unit-sphere metric, its quartic potential vanishes, and its exact tangential kinetic-plus-Yukawa operator is

$$
A_r=\frac{L^2}{2r^2}-\sqrt2r\,n\cdot(S_+-S_-).
\tag{10}
$$

Here $L$ is the ordinary orbital angular momentum on the color sphere. The total color generator is $J=L+S_++S_-$. This is an exact operator on the constrained orbit; freezing the transverse coordinates does not define a reducing subspace of the full BFSS Hamiltonian.

The needed fermion block occurs in the actual module. Each $\gamma^9$ eigenspace contains eight color-vector Majorana triplets. The color character of its irreducible $\mathrm{Cl}_{24}$ module is

$$
16\bigl(2\cos(\vartheta/2)\bigr)^8.
$$

Thus it contains all ordinary spins $0,1,2,3,4$. The two even Clifford actions commute on $\mathscr F_2$, so $(S_+,S_-)=(1,0)$ is a nonzero invariant block of (10). On this block write $S=S_+$; then

$$
A_r=\frac{L^2}{2r^2}-\sqrt2r\,n\cdot S.
\tag{11}
$$

In total color $J=0$, angular addition forces $L=1$. In the Cartesian spin-one representation its invariant wavefunction is proportional to $n$. Since $(n\cdot S)n=0$, the exact singlet energy in this block is

$$
\boxed{\ E_{J=0}(r)=r^{-2}.\ }
\tag{12}
$$

For total color $J=1$, take a normalized constant vector-valued function $f_0$ and set

$$
f_1=\sqrt{\frac32}\,(n\cdot S)f_0.
$$

The identity $\int_{S^2}n_an_b\,d\Omega/(4\pi)=\delta_{ab}/3$ and $S^2=2$ give $\|(n\cdot S)f_0\|^2=2/3$. Thus $f_0,f_1$ are orthonormal. They have orbital degrees zero and one, respectively, and the scalar operator $n\cdot S$ preserves total $J=1$. Its diagonal expectations vanish by $n\mapsto-n$ parity. The exact form compression is

$$
\left.A_r\right|_{\operatorname{span}\{f_0,f_1\}}
=\begin{pmatrix}
0&-2r/\sqrt3\\
-2r/\sqrt3&r^{-2}
\end{pmatrix}.
\tag{13}
$$

This trial space need not be invariant under $A_r$; the min–max upper bound is sufficient. Its smaller eigenvalue is

$$
\boxed{
E_{J=1}(r)\le\frac12\left(r^{-2}-\sqrt{r^{-4}+\frac{16r^2}{3}}\right)<0
<E_{J=0}(r).
}
\tag{14}
$$

The certificate holds for every $r>0$. It uses the actual Yukawa coefficient and an actual fermion block, without a numerical diagonalization. It disproves singlet domination within this exact orbit block.

## Scope

The orbit calculation does not compare the minima after all fermion blocks are combined. Fixing the spatial direction also does not preserve a full Spin(9) isotype, and the omitted transverse kinetic and potential terms are essential parts of BFSS. Therefore (14) neither disproves nor proves an inequality between the full charged and physical spectral bottoms at the same or finitely shifted spatial types.

The useful full-operator statement here is the same-sector comparison (1). The obstruction statements explain why vector averaging, invariant density matrices, ordinary scalar Kato domination, and componentwise positivity do not by themselves supply the missing color comparison. No further route is pursued in this note.
