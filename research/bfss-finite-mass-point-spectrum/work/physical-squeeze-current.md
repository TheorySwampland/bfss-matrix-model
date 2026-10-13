# Physical completion of the squeeze current

## Result and scope

There are two new physical constructions and an exact current identity. First, the actual nonunitary forest extraction admits a self-adjoint dilation differing from physical dilation by a bounded operator. Its complete charge current contains a Gram term and a signed source term. The complete expression is invariant under changing the retained coefficient connection together with its extraction source: an isolated compressed-connection Euler defect is not an independent physical remainder.

Second, an ungated Gaussian chart has a stronger bounded completion that exactly preserves its fast ground line. Its retained charge-current block is precisely the compressed slow current; every other block has a normal fast leg. Patching this completion produces a concrete physical squeeze observable. The scalar patch term is factored and estimated in [Squeeze patch for the physical observable](squeeze-kato-patch.md).

A rational isometric completion of an arbitrary contraction supplies another useful formulation. It places the unextracted physical Euler defect between two actual reconstruction defects and isolates the remaining tangent charge correction. It uses neither an inverse Gram operator nor a derivative of a square root at zero.

These are twenty-seventh-batch algebraic and operator-domain results, pending independent review. They do not prove a massive-band remainder estimate or the required eigenvector virial theorem. In particular, the stopped physical cores, the moving radius floor, and the excited-child quadratic multipliers remain present.

The inputs are [Rank costs in the actual homogeneous current](homogeneous-current-rank.md), [Squeeze current on the actual discarded frame](squeeze-discard-current.md), [Adaptive physical forest frame](adaptive-forest-frame.md), and the actual all-form analysis and synthesis estimates in those notes. The discussion uses one fixed real physical charge at a time. All physical spectral projections remain those of the original BFSS Hamiltonian.

## Actual extraction and dilation

Let $Q$ be the physical charge, $A_0$ physical isotropic dilation, $D$ a corrected coefficient charge, and $A_s$ ordinary product dilation on the coefficient space. At one child operation use exactly

$$
F=\Gamma V,\qquad
M=F^*F,\qquad N=I-M,\qquad
X=A_sF-FA_0,\qquad E=DF-FQ.
\tag{1}
$$

The symbol $N$ in this note is the reconstruction defect unless explicitly called the physical rank. To avoid ambiguity in estimates, the physical rank is denoted by $N_{\rm rank}$. The coefficient Gram operator is still $G=FF^*$; neither Gram operator is assumed invertible.

The actual formula for the dilation row is

$$
X=-\frac32\mathscr R V-i\mathscr G V-i\Gamma e,
\qquad e=E_0V,
\tag{2}
$$

where the auxiliary collar row vanishes after $V$. The squeeze row has norm at most $Cn$, the original-gate Euler row has bounded norm, and

$$
e_0=\kappa u\rho_0'(u),\qquad
e_j=\kappa u\rho_1'(u)\chi_j,
\qquad u=r/R_c,\quad \kappa=R_0^2/R_c^2.
\tag{3}
$$

Thus $\|X\|\le C(n+1)$, with no chart count, spectator-dimension factor, or inverse power of $\delta$. This bound is an Euler estimate, not the estimate for a full spatial gradient of the moving partition.

The dilation relation extends from compact chart cores to $F D(A_0)\subset D(A_s)$. One way to see this is to differentiate $e^{itA_s}Fe^{-itA_0}$ using the explicit dilation of the section, gate, and scalar partition. Its derivative is the bounded row (2), uniformly along the dilation flow. The usual strong integral identity then proves the domain inclusion. The adjoint relation gives the corresponding inclusion for $F^*$.

Define

$$
\boxed{
A_{\rm sym}=A_0+\frac12(F^*X+X^*F).
}
\tag{4}
$$

This is a self-adjoint operator on $D(A_0)$ by bounded perturbation. On that domain it can also be written

$$
A_{\rm sym}=F^*A_sF+\frac12(NA_0+A_0N).
\tag{5}
$$

Equation (4), rather than an unproved self-adjointness assertion about the separate terms of (5), defines the operator. The correction has norm at most $\|X\|$. Its boundedness alone gives neither $C^1(Q)$ regularity nor a physical eigenvector virial theorem.

## Complete signed physical current

Write

$$
r_0=i[Q,A_0]-Q,\qquad
r_D=i[D,A_s]-D,\qquad
J=F^*E+E^*F,\qquad
\mathfrak d_A(B)=i[B,A]-B.
\tag{6}
$$

The notation $J$ denotes a symmetric source form when $E$ is only charge-graph bounded: $J[x,y]=\langle Fx,Ey\rangle+\langle Ex,Fy\rangle$. No everywhere-defined adjoint source is assumed. Commutators in this section are first identities on a common compact physical core, or their charge forms, with inner product linear in the second argument. In particular, $\mathfrak d_{A_0}(J)$ means the differentiated source form there.

The complete identity is

$$
\boxed{
\begin{aligned}
i[Q,A_{\rm sym}]-Q
={}&F^*r_DF+\frac12(Nr_0+r_0N)\\
&-\frac12\mathfrak d_{A_0}(J)
+i(X^*E-E^*X).
\end{aligned}}
\tag{7}
$$

This is a physical current, not an insertion of a coefficient current alone. For the ordinary BFSS dilation, $r_0=-3B_{\rm quad}$, where $B_{\rm quad}$ is the quadratic multiplication part of the physical supercharge.

For the derivation use

$$
[Q,M]=F^*E-E^*F,\qquad
[M,A_0]=X^*F-F^*X.
\tag{8}
$$

The pullback part of (5) has current

$$
i[Q,F^*A_sF]
=F^*i[D,A_s]F+i(F^*A_sE-E^*A_sF).
\tag{9}
$$

Furthermore $F^*DF=\tfrac12\{M,Q\}+\tfrac12J$. Combining (9) with the current of $\tfrac12\{N,A_0\}$ cancels the Gram-weighted main charge. Substituting $A_sF=FA_0+X$ leaves $\tfrac12J+\tfrac i2[A_0,J]+i(X^*E-E^*X)$, which is the last line of (7).

The source derivative in (7) is not supplied by a weighted bound on $Eu$ alone. Moving $A_0$ onto $Eu$ without a justified form calculation would introduce an additional hypothesis. Equation (7) identifies this row explicitly instead of treating the fast-discard estimate as a bound on it.

## Exact connection invariance

For any symmetric coefficient correction $K$ on the common core, replace

$$
D\longmapsto D+K,\qquad
E\longmapsto E+KF.
\tag{10}
$$

The actual observable (4) does not change. The right side of (7) does not change either, because

$$
\mathfrak d_{A_0}(F^*KF)
=F^*\mathfrak d_{A_s}(K)F
+i(X^*KF-F^*KX).
\tag{11}
$$

Indeed the three changes in (7) are, respectively, $F^*\mathfrak d_{A_s}(K)F$, $-\mathfrak d_{A_0}(F^*KF)$, and $i(X^*KF-F^*KX)$; their sum is exactly zero.

For the actual scalar connection put

$$
D_0=T^{\rm new}+\widetilde W,\qquad
D=D_0-K,\qquad K=\Gamma\mathcal C\Gamma^*,\qquad
\mathsf D=(I-\Gamma^*\Gamma)V.
\tag{12}
$$

The two matching source descriptions are

$$
\begin{aligned}
E&=\widetilde{\mathcal R}V+\Gamma\mathcal C\mathsf D,\\
E_0:=D_0F-FQ&=\widetilde{\mathcal R}V+\Gamma L
=E+KF.
\end{aligned}
\tag{13}
$$

Thus (7) can use either $(D,E)$ or $(D_0,E_0)$. The squeeze, moving-floor, and original-gate pieces of $\mathfrak d_{A_s}(K)$ all participate in this invariance. Their factorization through the actual discard remains useful algebra, but their isolated smallness cannot be credited as a physical improvement without the matching source and Gram terms.

For clarity, the source symmetry does not discard a linear term. With $R=\widetilde{\mathcal R}V$ only in this display and $d=\mathsf D u$, exact algebra gives

$$
\begin{aligned}
F^*E_0+E_0^*F
&=F^*R+R^*F-(\mathsf D^*L+L^*\mathsf D),\\
F^*E+E^*F
&=F^*R+R^*F+(\mathsf D^*L+L^*\mathsf D)
-2\mathsf D^*\mathcal C\mathsf D.
\end{aligned}
\tag{14}
$$

These follow from $V^*L=0$, $\mathcal CV=L$, and $\Gamma^*F=V-\mathsf D$. They retain the actual discard and contain no division by a partition factor. Differentiating (14) is a separate operation; the identities themselves do not bound a derivative of the discard.

## Forest composition

Let $F_j:\mathcal K_{j-1}\to\mathcal K_j$ be the actual sequential child contractions, including identity padding, and let $A_j$ be ordinary dilation of every canonical bosonic coordinate at stage $j$. Put

$$
P_0=I,\qquad P_j=F_j\cdots F_1,\qquad
X_j=A_jF_j-F_jA_{j-1},\qquad
E_j=D_jF_j-F_jD_{j-1}.
\tag{15}
$$

Here $P_j$ denotes a prefix map, not a spectral projection. If there are $m$ stages, the exact telescoping formulas are

$$
\begin{aligned}
X_{\rm tot}:=A_mP_m-P_mA_0
&=\sum_{j=1}^mF_m\cdots F_{j+1}X_jP_{j-1},\\
E_{\rm tot}:=D_mP_m-P_mQ
&=\sum_{j=1}^mF_m\cdots F_{j+1}E_jP_{j-1},\\
I-P_m^*P_m
&=\sum_{j=1}^mP_{j-1}^*(I-F_j^*F_j)P_{j-1}.
\end{aligned}
\tag{16}
$$

The accepted stopping forest has $m\le N_{\rm rank}-1$. Since each local child rank is at most $N_{\rm rank}$, equation (2) gives the conservative bound

$$
\|X_{\rm tot}\|\le C N_{\rm rank}^2.
\tag{17}
$$

It follows that (4) defines a physical self-adjoint observable for the complete forest, with an $O(N_{\rm rank}^2)$ bounded correction. Equation (7) applies with $(F,D,A_s,X,E)=(P_m,D_m,A_m,X_{\rm tot},E_{\rm tot})$. This is an operator construction, not a useful massive-band bound on its Euler defect.

A change of an intermediate $D_j$ cancels between the adjacent terms in the source sum (16); changing the terminal $D_m$ is governed by (10)--(11). Thus keeping inherited connections or transferring them into the source are exactly equivalent descriptions of this physical current.

The formulas also allow bounded ground-preserving modifications of the stage dilations. Such modifications must be included in $X_j$ and $r_{D_j}$. They do not justify dropping the excited-child multiplier $-3\Pi_n B_{n,\alpha}\Pi_n$ or the commutator of the modified dilation with other retained coefficient terms.

## Exact ground-line completion in one chart

There is a stronger construction before scalar-frame and gate contraction. On an interior simple-band chart let

$$
T=J^*U,\qquad TT^*=I,\qquad
P=T^*T,\qquad Z=I-P,\qquad
R_f=(A_t\chi^{\rm f})^*U.
\tag{18}
$$

These are the ungated chart maps. Gaussian homogeneity and the exact zero squeeze overlap give

$$
X_0:=A_sT-TA_0=-\frac32R_f,\qquad
X_0T^*=0.
\tag{19}
$$

Define

$$
\boxed{
\begin{aligned}
A_{\rm chart}
&=A_0+T^*X_0+X_0^*T\\
&=A_0-\frac32(T^*R_f+R_f^*T)
=T^*A_sT+ZA_0Z.
\end{aligned}}
\tag{20}
$$

The first line defines a bounded symmetric perturbation on the chart dilation domain. It obeys

$$
TA_{\rm chart}=A_sT,\qquad
[A_{\rm chart},P]=0.
\tag{21}
$$

In particular this uses the full symmetric normal correction, twice the squeeze coefficient in (4). The half-symmetric construction is not asserted to be an optimal choice.

Let $D_0=TQT^*$ be the actual compressed chart charge, including its exact slow diagonal. Then the retained current block is exactly

$$
\boxed{
P\bigl(i[Q,A_{\rm chart}]-Q\bigr)P
=T^*\bigl(i[D_0,A_s]-D_0\bigr)T.
}
\tag{22}
$$

To prove (22), use the orthogonal decomposition $P\oplus Z$. The observable is block diagonal by (21), whereas the compressed charge has diagonal $D_0$ and the actual normal off-diagonal charge column. The latter cannot enter the retained-retained block of the commutator. The other blocks still contain that column and its generator derivative; their estimates are not asserted here.

## Actual gated physical squeeze observable

Return to the actual contraction. Let $\mathsf H=\Gamma^*\mathscr R$ as in the squeeze-discard note, with zero core component. The chart correction in (20) suggests the globally defined bounded operator

$$
\boxed{
A_{\rm K}=A_0-\frac32V^*(\mathsf H+\mathsf H^*)V.
}
\tag{23}
$$

The original gates, smooth common-band factors, and auxiliary collars remain in $\mathsf H$. Thus (23) is a physical self-adjoint operator on $D(A_0)$ with correction norm $O(n)$. No common physical anisotropic vector field is assumed.

For a diagonal copied-space correction $B=-\tfrac32(\mathsf H+\mathsf H^*)$, put $\mathcal A=A_0^\oplus+B$. Direct scalar partition algebra gives

$$
\begin{aligned}
i[Q,A_{\rm K}]-Q
={}&V^*\bigl(i[\mathcal Q,\mathcal A]-\mathcal Q\bigr)V
+\mathcal R_{\rm patch},\\
\mathcal R_{\rm patch}
={}&-\frac{3i}{2}\left[
V^*(\mathsf H+\mathsf H^*)L
-L^*(\mathsf H+\mathsf H^*)V\right].
\end{aligned}
\tag{24}
$$

The ordinary-dilation partition contribution cancels: it is $-(e^*L+L^*e)=0$, since the scalar factors are real and the components of $L$ are skew-adjoint multiplication operators. This does not remove the moving floor from $\mathsf H$, the actual partition, or the remaining current.

The [physical patch calculation](squeeze-kato-patch.md) proves an exact factorization of $\mathcal R_{\rm patch}$ through the actual discard, an original-gate overlap, and the scalar fast-jet remainder. This is a contribution to the commutator of the explicit physical observable (23), rather than the connection term of an auxiliary coefficient charge. It therefore survives the connection invariance observation in the appropriate sense. The gated local block current in the first line of (24) still needs its complete physical estimate. Equation (22) alone does not identify that term with an exact retained projection.

There is also a useful crude bound that needs no forced-state hypothesis:

$$
\|\mathcal R_{\rm patch}\|
\le Cn\|L\|
\le Cn(n^2+\delta)R_0^{-1}.
\tag{24a}
$$

For a vector in the actual massive band (35), this bounded contribution to a legitimate Hamiltonian current has absolute value at most $C_{a}\sqrt{N_{\rm rank}}\|\mathcal R_{\rm patch}\|q[u]$. Thus the scalar patch by itself is already perturbative at the established floor. The sharper weighted factorization records additional tail structure; the unresolved gated local current and stopped cores are not controlled by (24a).

## Rational isometric completion

There is a general completion that avoids a singular defect square root. For the actual full contraction $F$, retain $M=F^*F$, $N=I-M$, and set

$$
R=(I+M)^{-1},\qquad
\mathcal J=\begin{pmatrix}2FR\\ NR\end{pmatrix}:
\mathcal H\longrightarrow\mathcal K\oplus\mathcal H.
\tag{25}
$$

Since $4M+N^2=(I+M)^2$, one has $\mathcal J^*\mathcal J=I$ and $\|R\|\le1$. The second component is the actual physical reconstruction defect, followed by a bounded function of that same defect. In particular $NR=RN$ and $\|NRu\|\le\|Nu\|$. This last statement is unweighted; it does not assert a weighted norm bound for $R$.

Put

$$
C_A=[A_0,M]=F^*X-X^*F,\qquad
C_Q=[Q,M]=F^*E-E^*F.
\tag{26}
$$

The exact identity $[B,R]=-R[B,M]R$ gives the completed rows

$$
\begin{aligned}
X_{\mathcal J}
:=(A_s\oplus A_0)\mathcal J-\mathcal JA_0
&=\begin{pmatrix}2XR-2FRC_AR\\-2RC_AR\end{pmatrix},\\
E_{\mathcal J}
:=(D\oplus Q)\mathcal J-\mathcal JQ
&=\begin{pmatrix}2ER-2FRC_QR\\-2RC_QR\end{pmatrix}.
\end{aligned}
\tag{27}
$$

Their tangent parts are symmetric:

$$
\begin{aligned}
\mathcal J^*X_{\mathcal J}
&=2R(F^*X+X^*F)R,\\
T:=\mathcal J^*E_{\mathcal J}
&=2R(F^*E+E^*F)R.
\end{aligned}
\tag{28}
$$

Consequently

$$
\boxed{
A_{\mathcal J}
=A_0+2R(F^*X+X^*F)R
}
\tag{29}
$$

is self-adjoint on $D(A_0)$, with bounded correction at most $4\|X\|$. It equals the isometric compression $\mathcal J^*(A_s\oplus A_0)\mathcal J$ on that domain.

For the charge identities one must also preserve the physical charge domain under $R$. The actual forest estimates supply this at a sufficiently large constant in the established floor. More explicitly, the all-form analysis and synthesis bounds imply

$$
\|[Q_\alpha,M]u\|_{\rm rms}
\le a\,q[u]^{1/2}+b\|u\|,
\qquad a\le C\bar\kappa(2+\bar\kappa).
\tag{30}
$$

Here $\bar\kappa=CN_{\rm rank}^{81/4}R_0^{-3/2}$ is the accepted forest graph coefficient and $b$ is finite with the accepted polynomial rank dependence. Increasing the constant in $R_0\ge C_0N_{\rm rank}^{27/2}$ makes $a<1$. The series

$$
R=\frac12\sum_{k=0}^{\infty}(N/2)^k
\tag{31}
$$

then converges on the physical charge graph domain: $q[Nu]^{1/2}\le(1+a)q[u]^{1/2}+b\|u\|$, so summation gives

$$
q[Ru]^{1/2}\le\frac{q[u]^{1/2}+b\|u\|}{1-a}.
\tag{32}
$$

This justifies the strong charge version of (27) on that domain. It does not give the stronger weighted source estimate for $ERu$ from a statement proved only for an eigenmultiplet $u$.

Let $\mathcal P=\mathcal J\mathcal J^*$ and define the normal completed rows

$$
x_\perp=(I-\mathcal P)X_{\mathcal J},\qquad
e_\perp=(I-\mathcal P)E_{\mathcal J}.
\tag{33}
$$

Compression of the full block commutator gives the exact reduced identity

$$
\boxed{
\begin{aligned}
i[Q,A_{\mathcal J}]-Q
={}&4RF^*r_DFR+RN r_0NR\\
&+i(x_\perp^*e_\perp-e_\perp^*x_\perp)
-\mathfrak d_{A_{\mathcal J}}(T).
\end{aligned}}
\tag{34}
$$

To verify the sign, first compress the charge to $Q+T=\mathcal J^*(D\oplus Q)\mathcal J$. The difference between the compressed commutator and the commutator of the compressed operators is the normal pairing $i(x_\perp^*e_\perp-e_\perp^*x_\perp)$. Passing from $Q+T$ back to the physical $Q$ subtracts $\mathfrak d_{A_{\mathcal J}}(T)$.

The term $RN r_0NR$ has two actual reconstruction-defect legs. This is stronger algebraically than the anticommutator in (7). The tangent correction $T$ is indispensable: omitting its Euler current would replace the physical charge by a different compressed charge. None of (27)--(34) differentiates a defect square root or assumes an inverse for $M$ or $G$.

## Actual massive band and remaining estimate

The actual band is

$$
P_{\rm band}=\mathbf1_{[a/(2N_{\rm rank}),b/(2N_{\rm rank})]}(H_{N_{\rm rank}}),
\qquad 0<a<b.
\tag{35}
$$

The band is not replaced by a coefficient spectral band in any construction above. The [massive-band Hardy criterion](mass-window-hardy-weight.md#euler-current-criterion) can be applied only after the complete physical remainder and the appropriate virial approximation have been bounded on (35).

Three concrete expressions are now available for that next step: the source derivative and Gram term in (7), the gated local block current plus the controlled scalar patch term in (24), or the tangent current and normal pairing in (34). The chart identity (22) and the rational defect sandwich in (34) remove specific algebraic sources of leakage, but do not remove the interacting stopped cores. Replacing ordinary child dilation by its ground-preserving repair retains the excited-child quadratic multiplier established in the preceding note.

The moving floor remains the actual $R_c(z)=\sqrt{R_0^2+\delta^2|z|^2}$, with $\delta=(8\sqrt{N_{\rm rank}})^{-1}$ in the forest. No argument here lowers its established rank scale, assumes additional decay of the inherited forcing, or turns an $O(N_{\rm rank}^2)$ bounded observable correction into an $o(N_{\rm rank}^{1/3})$ critical Euler remainder. The new physical observable and exact signed reductions are the completed progress; uniform massive point-spectrum exclusion remains open.
