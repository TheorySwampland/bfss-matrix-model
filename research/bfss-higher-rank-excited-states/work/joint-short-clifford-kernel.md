# Joint short Clifford kernel

Date: 2026-10-14. Status: exact finite-fiber algebraic deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full. This note determines the joint kernel of the two short-root Cartan contractions inside the physical fast common merging kernel. The input is the root Clifford normalization of [the internal crossing algebra](internal-crossing-algebra.md) and the physical common merging subspace stated below. No transport or radiation conclusion is inferred.

## Result

Fix one root orientation. Let $V=8_V$ be the bosonic vector, $S=8_S$ its fast fermion spinor, and $E=8_{S'}$ the opposite spinor carrying the Clifford generator index. Each Clifford module is $U=V\oplus S$, with parity $+1$ on $V$ and $-1$ on $S$. Use four graded Clifford families

$$
\gamma_1=q_1,\qquad \gamma_2=q_2,\qquad
\gamma_3=\zeta_1,\qquad \gamma_4=\zeta_2,
\qquad
\{\gamma_{i,A},\gamma_{j,B}\}=2\delta_{ij}\delta_{AB}I.
\tag{1}
$$

The two fast modules are numbered $1,2$, and the two orthogonal Cartan modules are numbered $3,4$. Their joint Hilbert space has dimension $16^4=65536$. Normalize the adjacent Cartan roots by

$$
\eta_1=\zeta_1,\qquad
\eta_2=-\tfrac12\zeta_1+\tfrac{\sqrt3}{2}\zeta_2,
\qquad
\{\eta_{1,A},\eta_{2,B}\}=-\delta_{AB}I.
\tag{2}
$$

Define Hermitian operators

$$
T_{ij}=i\sum_{A=1}^8\gamma_{i,A}\gamma_{j,A},\qquad
A_1=T_{13},\qquad
A_2=-\tfrac12T_{23}+\tfrac{\sqrt3}{2}T_{24}.
\tag{3}
$$

There is no factor $1/2$ in $T_{ij}$. Nonzero scalar length factors in an individual root Yukawa operator do not change its kernel. Let the physical common kernel for merging over every bend and aspect ratio be

$$
N=\operatorname{Sym}^2_0(S)
\subset S_1\otimes S_2\subset U_1\widehat\otimes U_2.
\tag{4}
$$

The symmetric traceless $35_S$ in (4) uses the fixed identification $S_1\simeq S_2\simeq S$. The exact answer is

$$
\boxed{
(N\widehat\otimes U_3\widehat\otimes U_4)
\cap\ker A_1\cap\ker A_2
=\operatorname{Sym}^4_0(S)
\subset S_1\otimes S_2\otimes S_3\otimes S_4.
}
\tag{5}
$$

Its dimension is

$$
\binom{11}{4}-\binom92=330-36=294.
\tag{6}
$$

The equality is for the four active Clifford modules in (1); any additional untouched factor tensors through it.

## Pair contraction

For any two families, the operator $T=i\sum_A\gamma_{1,A}\gamma_{2,A}$ exchanges both factor parities. Its squared action on a fixed parity block is

$$
\begin{aligned}
T^2\big|_{X\otimes X}
&=64P_1+16P_{28},\qquad X=V\ \text{or}\ S,\\
T^2\big|_{V\otimes S}
&=36P_{8_{S'}}+4P_{56_{S'}},
\end{aligned}
\tag{7}
$$

and the same mixed formula holds on $S\otimes V$. Thus the same-parity singular values are $8,4,0$, with multiplicities $1,28,35$, while the mixed-parity singular values are $6,2$, with multiplicities $8,56$. For the half-normalized operator $T/2$, all displayed singular values are halved.

One derivation uses the eight commuting involutions $J_A=i\gamma_{1,A}\gamma_{2,A}$. Combining the two families into eight complex fermions identifies the pair module with $\Lambda^*E$, and $T$ has eigenvalue $8-2k$ on exterior degree $k$, up to an irrelevant overall sign. The even-degree representations are

$$
1,\quad 28,\quad 35_V\oplus35_S,\quad 28,\quad1,
$$

and the odd-degree representations are

$$
8_{S'},\quad56_{S'},\quad56_{S'},\quad8_{S'}.
$$

The squared eigenvalues on the scalar, adjoint, and symmetric traceless same-parity summands are therefore $64,16,0$. They are $36,4$ on the mixed gamma-trace and gamma-traceless summands. Equivalently, if $P_\gamma$ is the rank-eight gamma-trace projector on a mixed block, its squared contraction is $4I+32P_\gamma$, which is strictly positive.

For a same-parity coefficient tensor $X$, the first identity in (7) can be written without a representation label:

$$
T^2X=8\bigl(X-X^t+(\operatorname{tr}X)I\bigr),
\qquad
\|TX\|^2=16\|\operatorname{Alt}X\|^2
+8|\operatorname{tr}X|^2.
\tag{8}
$$

Consequently

$$
\ker T\big|_{X\otimes X}=\operatorname{Sym}^2_0(X),
\qquad
\ker T\big|_{V\otimes S}=0.
\tag{9}
$$

These statements apply to nonadjacent factors as well. A graded lift uses intervening parity operators. On each fixed parity block these contribute only a scalar sign to the two-factor contraction, so neither its kernel nor its squared singular values change.

## Joint kernel

The operators $T_{ij}$ generate the family-index $\mathfrak{so}(4)$ algebra. Explicitly,

$$
[T_{ij},T_{kl}]
=2i\bigl(\delta_{jk}T_{il}-\delta_{ik}T_{jl}
-\delta_{jl}T_{ik}+\delta_{il}T_{jk}\bigr).
\tag{10}
$$

The two operators in (3) generate all six pair contractions:

$$
[A_1,A_2]=iT_{12},\qquad
[T_{12},A_1]=-2iT_{23},
$$

$$
T_{24}=\frac{2}{\sqrt3}\left(A_2+\tfrac12T_{23}\right),
\qquad
[T_{12},T_{24}]=2iT_{14},\qquad
[T_{13},T_{14}]=-2iT_{34}.
\tag{11}
$$

A common kernel of two operators is annihilated by their commutator. Thus

$$
\ker A_1\cap\ker A_2
=\bigcap_{1\le i<j\le4}\ker T_{ij}.
\tag{12}
$$

Take a vector on the left side of (5). Its first two factors belong to $S$. The $T_{13}$ condition forces factor $3$ into $S$: a component with factor $3$ in $V$ encounters the invertible mixed-parity contraction in (7), and its output parity is orthogonal to the output from factor $3$ in $S$. Therefore the two components cannot cancel. Applying the same argument to $T_{14}$ forces factor $4$ into $S$.

The vector now lies in $S^{\otimes4}$. By (9), each equation $T_{ij}\psi=0$ states that its $i,j$ indices are symmetric and have zero contraction. Invariance under all transpositions is precisely complete symmetry; the pair contractions are precisely the trace conditions on a symmetric rank-four tensor. Their common solution is $\operatorname{Sym}^4_0(S)$.

Conversely, a completely symmetric traceless rank-four tensor belongs to $N\otimes U_3\otimes U_4$ and satisfies every pair condition in (9). It is therefore annihilated by $A_1,A_2$. This proves both inclusions in (5).

An explicit nonzero vector is available in a real orthonormal spinor basis. Set

$$
v=\frac{e_1+ie_2}{\sqrt2},\qquad
\psi=v\otimes v\otimes v\otimes v.
\tag{13}
$$

Its Hermitian norm is one, while its invariant complex bilinear contraction is $v\cdot v=0$. Hence $\psi$ is symmetric and traceless and is annihilated by both short-root contractions. Real and imaginary parts give real tensor witnesses as well.

## Scope

The $294_S$ in (5) belongs to the fixed physical four-factor frame. It is distinct from a frozen relative-fast–relative-Cartan $35_S$ kernel. It is also distinct from the $35_V$ kernel of the all-bend active aspect derivative in [the aspect-ratio rotation](aspect-ratio-clifford-rotation.md): the latter is a bosonic source–bend coefficient space.

Equation (5) shows that requiring both short-root Cartan contractions to annihilate the physical all-aspect merging kernel does not eliminate that kernel. It identifies its exact surviving finite-dimensional representation. Preservation by the full BFSS slow operator, coupling to the opposite orientation, and any radiation consequence require separate input.
