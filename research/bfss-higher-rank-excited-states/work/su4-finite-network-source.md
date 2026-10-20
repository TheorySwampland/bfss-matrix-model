# SU(4) finite network source

Date: 2026-10-20. Batch: 066. Status: exact finite source-space algebra and a three-row counterexample to independent pair inverse substitution. The assumptions below are structural hypotheses; this note does not identify the actual geometric network with them or prove a new boundary estimate. In particular its compressed candidate is not identified with the original physical return. The unit [entry](../ENTRY.md) was read in full.

## Complete row and common source

Let $\mathscr X=\bigoplus_{a=1}^n\mathscr X_a$, $\mathscr H=\bigoplus_{a=1}^n\mathscr H_a$, and let $C_a:\mathscr X_a\to\mathscr H_a$ be bounded source columns. Let $L_a$ be self-adjoint and nonnegative, retaining its complete child or spectator when present. Write

$$
L=\operatorname{diag}L_a,\qquad
C=\operatorname{diag}C_a,\qquad
B=L+CC^*,
$$

$$
D(z)=\operatorname{diag}M_a(z)
=1-C^*(B-z)^{-1}C,\qquad
N(z)=D(z)^{-1}
=1+C^*(L-z)^{-1}C.
\tag{1}
$$

All identities initially hold for nonreal $z$. They also hold at an ordinary common resolvent point. A boundary identity requires the displayed factors to have already established actions on the specified source spaces.

The coherent common source is an **actual isometry**

$$
W:\mathscr F\longrightarrow\mathscr X,\qquad
Wf=(W_af)_a,\qquad
\sum_aW_a^*W_a=1_{\mathscr F}.
\tag{2}
$$

For example, $W_a=U_aw_a$ works when $U_a:\mathscr F\to\mathscr X_a$ are actual isometries, the $w_a$ are self-adjoint scalar multipliers, and $\sum_aw_a^2=1$. An actual cut contraction $U_a$ cannot simply be declared isometric: the exact condition is $\sum_aw_aU_a^*U_aw_a=1$.

Take $\mathscr G=\operatorname{Ran}(1-WW^*)$ and let $Z:\mathscr G\to\mathscr X$ be its inclusion, or use any isometric parametrization of this complement. Then

$$
W^*Z=0,\qquad WW^*+ZZ^*=1,\qquad U=[W,Z]\text{ is unitary}.
\tag{3}
$$

This formulation does not require a globally trivial complementary bundle. Individual row weights may vanish. In a spatially varying construction, boundedness of $W,Z$ on weighted and form spaces, and any differentiated frame term, remain additional obligations.

## Exact network interface

Put

$$
A(z)=W^*D(z)W,\qquad J=CW,\qquad K=CZ.
\tag{4}
$$

The compressed candidate and its direct-sum interface have the exact realizations

$$
\boxed{
A(z)=1-J^*(B-z)^{-1}J,\qquad
L_{\mathrm{int}}=B-JJ^*=L+KK^*.
}
\tag{5}
$$

In particular $L_{\mathrm{int}}$ is self-adjoint on $D(L)$ and nonnegative. This operator acts on $\bigoplus_a\mathscr H_a$; it is not thereby identified with the original physical Hamiltonian. Its complete block is

$$
(L_{\mathrm{int}})_{ab}
=\delta_{ab}(L_a+C_aC_a^*)-C_aW_aW_b^*C_b^*.
\tag{6}
$$

Its off-diagonal block is an actual coupling, even though the number of rows is finite. The exact inverse is

$$
\boxed{
A(z)^{-1}=1+J^*(L_{\mathrm{int}}-z)^{-1}J.
}
\tag{7}
$$

Equivalently, define the full complementary return

$$
S_Z(z)=Z^*N(z)Z
=1+K^*(L-z)^{-1}K.
\tag{8}
$$

The positive perturbation identity gives

$$
\boxed{
S_Z(z)^{-1}=1-K^*(L_{\mathrm{int}}-z)^{-1}K,
}
\tag{9}
$$

and block inversion of $U^*N(z)U$ gives

$$
\boxed{
A(z)^{-1}
=W^*NW-(W^*NZ)S_Z^{-1}(Z^*NW).
}
\tag{10}
$$

The defect in simply averaging the complete row inverses is

$$
A(W^*NW)
=1-(W^*DZ)(Z^*NW).
\tag{11}
$$

Thus the two-row formula in [comparable interface source](su4-comparable-interface-source.md), equations (32)–(40), extends exactly to one complementary source containing all difference coordinates. Independent pair theorems do not supply the inverse in (9) without controlling the whole network interface.

## Physical identification

Even exact matching of all complete rows does not identify (4) with the physical return. For example take two identical rows

$$
M=(T-z)(T+\gamma-z)^{-1},\qquad
W=(c,s)^{\mathsf T},\qquad c^2+s^2=1,
\tag{11a}
$$

where $c,s$ are spatial multipliers. The direct-sum compression is

$$
A=cMc+sMs
=M+c[M,c]+s[M,s],
\tag{11b}
$$

which need not equal $M$. A coherent physical source assembled before forming the return can instead have column $I_0(c^2+s^2)=I_0$, with physical return exactly $M$. Both the scalar partition and the source matching can be exact while (11b) retains its nonlocal current. Consequently the present algebra solves the inverse representation of the compressed candidate only. Physical identification requires the actual coherent source comparison and its resolvent correction; it cannot follow from a zero column-matching remainder alone.

## Exact staged compression

Suppose the prescribed common embedding factors through a genuine hierarchy of isometries,

$$
W=V_1V_2\cdots V_m,\qquad
V_j:\mathscr E_j\longrightarrow\mathscr E_{j-1},
\quad \mathscr E_0=\mathscr X,\quad \mathscr E_m=\mathscr F.
\tag{12}
$$

Let $Z_j$ parametrize the orthogonal complement of $V_j$. Define $D_0=D$, $D_j=V_j^*D_{j-1}V_j$, and $N_j=D_j^{-1}$. Associativity gives $D_m=A$ exactly. At every stage the inverse must be updated by

$$
N_j
=V_j^*N_{j-1}V_j
-
(V_j^*N_{j-1}Z_j)
(Z_j^*N_{j-1}Z_j)^{-1}
(Z_j^*N_{j-1}V_j).
\tag{13}
$$

A binary tree with disjoint child groups is a special case. After the first merge, its effective row is the complete compressed return $D_1$, with inverse $N_1$ from (13). It is not one of the original row inverses. An analytic two-row theorem can be applied again only if its hypotheses hold for this new effective row.

The corresponding global complement is the orthogonal sum of

$$
\widetilde Z_j=V_1\cdots V_{j-1}Z_j,\qquad
\sum_j\widetilde Z_j\widetilde Z_j^*=1-WW^*.
\tag{14}
$$

Nevertheless its return contains all blocks

$$
(S_Z)_{ij}=\widetilde Z_i^*N\widetilde Z_j
=\delta_{ij}
+(C\widetilde Z_i)^*(L-z)^{-1}(C\widetilde Z_j).
\tag{15}
$$

Orthogonality of the source differences does not make (15) diagonal. Sequential Schur elimination is exact precisely because it updates both the remaining diagonal and off-diagonal blocks.

For scalar weights, a tree can be built measurably by normalizing the weights within each branch and retaining its total weight for the next merge. A branch with zero total weight needs a specified completion. Smoothness of these normalized branch weights at a zero is not automatic. For a common scalar source with smooth nonnegative $w=(w_a)$ and $|w|=1$, a nonsingular global completion is instead available from

$$
e=(1,\ldots,1)/\sqrt n,\qquad
H(w)=2\frac{(e+w)(e+w)^*}{|e+w|^2}-1,\qquad H(w)e=w.
\tag{16}
$$

Composing $H(w)$ with a fixed orthogonal matrix whose first column is $e$ gives $[W,Z]$. The denominator is bounded away from zero, including where individual weights vanish. Formula (16) does not provide a completion for arbitrary vector-source embeddings without their actual bundle and form-space information.

## Three-row obstruction

The failure already occurs for positive scalar complete products. Set $C_a=1$, $z=0$, and

$$
L=\operatorname{diag}(1/3,1,3),\qquad
B=\operatorname{diag}(4/3,2,4),\qquad
D=\operatorname{diag}(1/4,1/2,3/4),\qquad
N=\operatorname{diag}(4,2,4/3).
\tag{17}
$$

Choose the binary-tree frame

$$
W=\frac{(1,1,1)^{\mathsf T}}{\sqrt3},\qquad
z_1=\frac{(1,-1,0)^{\mathsf T}}{\sqrt2},\qquad
z_2=\frac{(1,1,-2)^{\mathsf T}}{\sqrt6},\qquad
Z=[z_1,z_2].
\tag{18}
$$

Here $A=1/2$, whereas

$$
G=W^*NW=\frac{22}{9},\qquad
b=W^*NZ=\left(\frac2{\sqrt6},\frac{10}{9\sqrt2}\right),\qquad
S_Z=
\begin{pmatrix}
3&1/\sqrt3\\
1/\sqrt3&17/9
\end{pmatrix}.
\tag{19}
$$

The exact correction gives $G-bS_Z^{-1}b^*=2=A^{-1}$. Replacing the interface inverse by the two separate diagonal inverses gives instead

$$
G-\frac{|b_1|^2}{(S_Z)_{11}}
-\frac{|b_2|^2}{(S_Z)_{22}}
=\frac{290}{153}
\ne 2.
\tag{20}
$$

Eliminating the first difference exactly updates the remaining entries to

$$
G'=\frac{20}{9},\qquad
b_2'=\frac{4\sqrt2}{9},\qquad
S_{22}'=\frac{16}{9},
\qquad
G'-|b_2'|^2/S_{22}'=2.
\tag{21}
$$

In particular the second inverse uses
$S_{22}'=S_{22}-S_{21}S_{11}^{-1}S_{12}$ and
$b_2'=b_2-b_1S_{11}^{-1}S_{12}$.
These are exactly the feedback terms omitted in (20). Tensoring every scalar with the identity on an infinite-dimensional function space makes the same discrepancy a noncompact operator; finite row count does not repair it.

## Sufficient cross comparison

There are precise conditions under which existing block inverse information is enough.

* Exact reduction: the complementary block decomposition is valid without a correction when $\widetilde Z_i^*N(z)\widetilde Z_j=0$ for $i\ne j$. A sufficient physical condition is that the columns $C\widetilde Z_i$ take values in mutually orthogonal reducing subspaces of $L$. Source orthogonality alone is insufficient.
* Small correction: on explicitly specified spaces, write $S_Z=S_0+E$, with $S_0$ block diagonal. If $S_0^{-1}:Y\to X$, $E:X\to Y$, and $\|S_0^{-1}E\|_{X\to X}<1$ uniformly in the required spectral set, the exact inverse is $(1+S_0^{-1}E)^{-1}S_0^{-1}$. All cross blocks enter $E$.
* Compact correction: if $S_0^{-1}E$ is compact and continuous on $X$, the same factorization gives a Fredholm family of index zero. It retains a possible finite kernel and requires the corresponding border or kernel argument; it does not imply invertibility.

The comparison can be checked directly at the full row level. Write $\widetilde Z_{aj}$ for the $a$th component of $\widetilde Z_j$, choose a reference return $N_j^0$ on its source, and define

$$
E_{aj}=N_a\widetilde Z_{aj}-\widetilde Z_{aj}N_j^0.
\tag{22}
$$

Then the exact identity is

$$
(S_Z)_{ij}
=\delta_{ij}N_j^0+\sum_a\widetilde Z_{ai}^*E_{aj}.
\tag{23}
$$

For scalar multiplication coordinates, (22) includes both complete-row differences and commutators:
$N_a z_{aj}-z_{aj}N_j^0=z_{aj}(N_a-N_j^0)+[N_a,z_{aj}]$.
A source-column matching estimate by itself does not estimate these complete nonlocal return terms. A boundary use of (23) must specify their weighted domains and target spaces.

## Contraction and scope

If the actual candidate $W$ is merely a contraction, the literal compression $W^*DW$ starts with $W^*W$, not with the identity. There is an exact way to represent the return relative to the direct-sum reference $B$ with column $J=CW$: enlarge the redundant source by $\mathscr F$, put

$$
\widehat C=[C,0],\qquad
\widehat D=D\oplus1,\qquad
\widehat W=
\binom{W}{(1-W^*W)^{1/2}}.
\tag{24}
$$

Then $\widehat W$ is isometric, $\widehat C\widehat W=J$, and

$$
\widehat W^*\widehat D\widehat W
=W^*DW+(1-W^*W)
=1-J^*(B-z)^{-1}J.
\tag{25}
$$

The defect and its identity return are retained; replacing $W$ by a convenient normalized map would change $J$. Formula (24) asserts a Hilbert-space identity, not a weighted or differentiated bound for its square root. For a noncontractive prescribed map there is no such positive defect completion.

Consequently a finite coherent tree can represent the full compression exactly, with the original Gram and all intermediate feedback retained. Algebra alone does not verify coherence, the required graph-space bounds, or a full finite-network boundary theorem for the actual SU(4) geometry.
