# SU(4) reference filtered domain

Date: 2026-10-20. Batch: 058. Status: a self-adjoint realization, physical weight comparison, and bounded first current for the balanced generator filtered by the actual inherited-penalty Hamiltonian. The proof does not require a reference supercharge or commutation of the reference spectral factor with an original supercharge. Higher geometric regularity and positivity of the assembled corrected current remain separate statements. These deductions await independent review.

The unit [entry](../ENTRY.md) was read in full. The forum is closed and there is no partner unit.

## Statement

Use the actual bounded positive penalty in [inherited threshold reference](su4-inherited-threshold-reference.md) and [inherited penalty comparison](su4-inherited-penalty-comparison.md). Write

$$
h=H_4+V_4,\qquad
\mathcal V=D((H_4+1)^{1/2})=D((h+1)^{1/2}),\qquad
\rho=\langle X\rangle.
\tag{1}
$$

The equality in (1) is equality of spaces with equivalent norms. Positivity gives the more useful one-sided estimate
$\|(H_4+1)^{1/2}u\|\le\|(h+1)^{1/2}u\|$.
Let $G$ be the complete balanced geometric generator of [complete current domain](su4-complete-current-domain.md) and [balanced flow regularity](su4-balanced-flow-regularity.md). Its physical compact smooth core is denoted by $\mathcal C$.

For real $F\in C_c^\infty(\mathbb R)$ put $F_h=F(h)$. The operator $F_hGF_h$, initially on $\mathcal C$, is essentially self-adjoint. Its closure $A_0$ satisfies

$$
\boxed{
D(\rho)\subset D(A_0),\qquad
\|A_0u\|\le C_F\|\rho u\|,\qquad
\|\rho A_0u\|\le C_F\|\rho^2u\|
\quad(u\in D(\rho^2)).
}
\tag{2}
$$

Both $\mathcal C$ and $D(\rho)$ are cores for $A_0$. Moreover,

$$
\boxed{
\langle A_0\rangle^s\rho^{-s}\in\mathcal B
\quad(0\le s\le1),\qquad
h\in C^1(A_0),\qquad
i[h,A_0]=F_h\,i[h,G]\,F_h\in\mathcal B.
}
\tag{3}
$$

The rightmost sandwich in (3) uses the form operator
$i[h,G]\in\mathcal B(\mathcal V,\mathcal V^*)$.
Every spectral factor in this result is a function of $h$ itself.

Beyond the first geometric form commutator already established in the penalty comparison, the direct realization below needs only two bounded commutators of the penalty with the scalar multiplication $\rho$:

$$
[\rho,V_4],\qquad [\rho,[\rho,V_4]]\in\mathcal B.
\tag{4}
$$

These are proved from the actual finite-column kernels below. A second commutator with $G$ is not an input to (2)--(3). Conditions (4) are sufficient for this proof; no necessity claim is intended.

## Scalar spatial commutator of the penalty

Expand the finite positive sum defining $V_4$ into its positive column terms

$$
V_4=\sum_\nu K_\nu K_\nu^*.
\tag{5}
$$

A column coefficient, including the positive penalty size or finite-probe coefficient, is absorbed into $K_\nu$. Each $K_\nu$ applies an actual cut Gaussian embedding, possibly nested, to a fixed internal column and the identity on its unchanged spectators. This expansion uses the original cutoffs and has no intervening nonlocal spectral factor.

For a nested $31\to211$ column, the finite internal column is a positive SU(2) eigenfunction $\phi(B)$ and the spectator tuple is $s=(x,y)$. For a $22$ summand, the other complete SU(2) child is included in $s$ together with the exterior center. For a lifted finite $W_3$ column, take $B=B_3$ and $s=y$. The positive SU(2) columns are Schwartz. The prescribed $W_3$ columns have every required finite spatial moment; the present argument uses only $\langle B_3\rangle^2\phi\in L^2$.

In mass-normalized trace coordinates, orthogonality of each block decomposition gives

$$
\rho^2=1+|s|^2+|B|^2+\sum_{\text{node}}|Z_{\text{node}}|^2.
\tag{6}
$$

The nested form follows by applying the same identity inside the retained child. Physical gauge reconstruction preserves the trace norm. Exact half-density transformations intertwine scalar multiplication, and the finite normal-frame and fermionic identifications are unitary. Alternatively, the following argument needs only the uniform inequality in (7), so an equivalent normalized chart does not change it.

Set $r(s)=\sqrt{1+|s|^2}$. On the original fixed fast supports,

$$
|\rho-r(s)|
\le |B|+\sum_{\text{node}}|Z_{\text{node}}|
\le |B|+C.
\tag{7}
$$

For one column map $K$, let $K_j$ be its kernel multiplied by $(\rho-r(s))^j$, with $K_0=K$. This is a mixed input-output multiplier: it is not an assertion that $\rho$ and $r$ act on the same Hilbert space. Iterated normalization of the actual Gaussian fibers, (7), and boundedness of the cutoffs give

$$
M_j:=\|K_j\|
\le C_j\|\langle B\rangle^j\phi\|,
\qquad j=0,1,2.
\tag{8}
$$

The constants are uniform in all uncut spectators. In particular, two large independent center variables do not enter the right side of (8).

The kernel of $P=KK^*$ joins two physical points through the same spectator tuple. Consequently its scalar commutators are

$$
\begin{aligned}
[\rho,P]&=K_1K^*-KK_1^*,\\
[\rho,[\rho,P]]
&=K_2K^*-2K_1K_1^*+KK_2^*.
\end{aligned}
\tag{9}
$$

These identities can first be tested on bounded radial and spectator truncations and then extended by (8). They imply

$$
\|[\rho,P]\|\le2M_0M_1,\qquad
\|[\rho,[\rho,P]]\|
\le2M_0M_2+2M_1^2.
\tag{10}
$$

Summing the finitely many terms in (5) proves (4). The proof does not require column derivatives or moments of auxiliary eigenvectors. It does not claim that the penalty is Schwartz or compact in all parent variables. Its spectator identities remain present.

## Reference functional calculus with a charge on the left

Fix one original physical supercharge $Q=Q_\alpha$, so that $Q^2=H_4$. Let

$$
c_\rho=[\rho,Q].
\tag{11}
$$

The charge is first order and $\rho$ is a smooth scalar multiplier with bounded gradient. Therefore $c_\rho$ is bounded, and $[\rho,c_\rho]=0$. Multiplication by $e^{it\rho}$ preserves $\mathcal V$, with a graph bound on bounded time intervals, because its commutator with $Q$ is the bounded multiplier $itc_\rho$.

As forms from $\mathcal V$ to $\mathcal V^*$,

$$
\begin{aligned}
\delta_\rho h&:= [\rho,h]
=c_\rho Q+Qc_\rho+[\rho,V_4],\\
\delta_\rho^2h&=2c_\rho^2+[\rho,[\rho,V_4]].
\end{aligned}
\tag{12}
$$

The first line is a bounded form operator. The second line is bounded on the Hilbert space. The conjugated form is twice strongly differentiable: its charge part is the square of $Q+itc_\rho$, and its penalty part has the two bounded commutators in (4). This justifies the following resolvent identities through the form scale, rather than by assigning an operator domain to the separate term $Qc_\rho$.

For $R(z)=(h-z)^{-1}$,

$$
\begin{aligned}
\delta_\rho R
&=-R(\delta_\rho h)R,\\
\delta_\rho^2R
&=2R(\delta_\rho h)R(\delta_\rho h)R
-R(\delta_\rho^2h)R.
\end{aligned}
\tag{13}
$$

Here $R:\mathcal V^*\to\mathcal V$ is bounded for nonreal $z$, with the usual polynomial bounds in $|\operatorname{Im}z|^{-1}$ on bounded real spectral sets. Every expression in (13) is therefore bounded from the Hilbert space into $\mathcal V$. In particular,

$$
Q\,\delta_\rho^jR(z)\in\mathcal B,
\qquad j=0,1,2.
\tag{14}
$$

An almost analytic formula with sufficiently many vanishing powers at the real axis gives

$$
\delta_\rho^jF_h\in\mathcal B(\mathcal H,\mathcal V),
\qquad j=0,1,2.
\tag{15}
$$

No relation between the spectral supports of $h$ and $H_4$ is used. For $j=0$, boundedness of $QF_h$ also follows directly from $h\ge Q^2$.

Define

$$
B_\alpha=Q_\alpha F_h,\qquad
B_\alpha^*=F_hQ_\alpha
\tag{16}
$$

as bounded operators. They are generally different. The product rule and (15) give

$$
\begin{aligned}
[\rho,B_\alpha]
&=c_{\rho,\alpha}F_h+Q_\alpha[\rho,F_h],\\
[\rho,[\rho,B_\alpha]]
&=2c_{\rho,\alpha}[\rho,F_h]
+Q_\alpha[\rho,[\rho,F_h]],
\end{aligned}
\tag{17}
$$

and every term is bounded. Taking adjoints proves the same conclusion for $B_\alpha^*$. Thus $F_h,B_\alpha,B_\alpha^*$ all have two bounded scalar spatial commutators.

For each such factor $T$, the resulting weight identities imply

$$
\begin{aligned}
\|\rho Tu\|&\le C_T\|\rho u\|,
&&u\in D(\rho),\\
\|[T,\rho^2]u\|&\le C_T\|\rho u\|,
&&u\in D(\rho),\\
\|\rho^2Tu\|&\le C_T\|\rho^2u\|,
&&u\in D(\rho^2).
\end{aligned}
\tag{18}
$$

For example, expand $[T,\rho^2]=[T,\rho]\rho+\rho[T,\rho]$ and commute the second $\rho$ once more. The bounded second commutator in (17) is precisely what controls this operation for $Q_\alpha F_h$.

## Symmetric sixteen-charge realization

Write the balanced vector field as $v(X)$, to distinguish it from the penalty $V_4$. Retain the exact Clifford multipliers $C_\alpha(v)$ and $K_v$ of [complete current domain](su4-complete-current-domain.md):

$$
\sum_{\alpha=1}^{16}\{Q_\alpha,C_\alpha(v)\}
=16G+K_v.
\tag{19}
$$

The multiplication $K_v$ is bounded, and
$\|C_\alpha(v)u\|\le C\|\rho u\|$.
Both multipliers commute with $\rho$. The cancellation of the quadratic charge potential in (19) is unchanged by the choice of a spectral factor.

Define on $D(\rho)$

$$
\boxed{
A_0^{\rm pre}
=\frac1{16}\sum_{\alpha=1}^{16}
\left(B_\alpha^*C_\alpha(v)F_h
+F_hC_\alpha(v)B_\alpha\right)
-\frac1{16}F_hK_vF_h.
}
\tag{20}
$$

Each product in (20) is defined by (18). The two terms in a parenthesis are adjoints as forms on $D(\rho)$, so the operator is symmetric there. Crucially, the first factor is $B_\alpha^*$ in the first term; replacing it by $B_\alpha$ would incorrectly commute $Q_\alpha$ through $F_h$.

The first line of (18) and the linear growth of $C_\alpha(v)$ give

$$
\|A_0^{\rm pre}u\|\le C_F\|\rho u\|.
\tag{21}
$$

We next identify (20) with the ordinary geometric sandwich on $\mathcal C$. The original $G$ flow preserves $\mathcal V$. Since the norms in (1) are equivalent, it also preserves the reference form graph. The already established form commutator

$$
C_h:=i[h,G]
=i[H_4,G]+i[V_4,G]
\in\mathcal B(\mathcal V,\mathcal V^*)
\tag{22}
$$

can be integrated along this flow. The form resolvent identity yields $h\in C^1(G)$, and hence $F_h\in C^1(G)$. In particular $F_hD(G)\subset D(G)$.

For $u\in\mathcal C$, the vector $F_hu$ belongs to $D(G)\cap\mathcal V\cap D(\rho)$. The weak identity (19) extends to this intersection by spatial cutoff and local smooth approximation: its pairings involve only $Q_\alpha w$, $C_\alpha(v)w$, and $Gw$, all in $L^2$. It follows that

$$
A_0^{\rm pre}u=F_hGF_hu,\qquad u\in\mathcal C.
\tag{23}
$$

This identifies a genuine operator sandwich without assuming any commutation of $F_h$ with a charge.

## Nelson comparison and spatial graph

Take the self-adjoint multiplication $N=\rho^2\ge1$. The compact smooth physical space $\mathcal C$ is a core for $N$. For a typical term $B_\alpha^*C_\alpha(v)F_h$, expand its commutator with $N$ in a quadratic form. Move the multiplier $C_\alpha(v)$ to the opposite slot in the first term, and take the adjoint of the other commutator in the second term. This gives bounds of the form

$$
\|C_\alpha(v)B_\alpha u\|\,
\|[F_h,N]u\|
+\|[N,B_\alpha]u\|\,
\|C_\alpha(v)F_hu\|
\le C_F\|\rho u\|^2.
\tag{24}
$$

The adjoint term has the same bound, and the bounded multiplication $K_v$ is simpler. Equations (18), (21), and (24) therefore give

$$
\|A_0^{\rm pre}u\|\le C_F\|Nu\|,
\qquad
\left|
\langle A_0^{\rm pre}u,Nu\rangle
-\langle Nu,A_0^{\rm pre}u\rangle
\right|
\le C_F\langle u,Nu\rangle.
\tag{25}
$$

Nelson's commutator theorem proves essential self-adjointness on $\mathcal C$. Denote the closure by $A_0$. Approximation in the $\rho$ graph and (21) show that this closure contains the operator (20) on $D(\rho)$, with the same bound. Since $\mathcal C\subset D(\rho)$, the latter space is also a core.

For $u\in D(\rho^2)$, commute one $\rho$ through the left bounded factor in each term of (20). The remaining product contains at most $\rho C_\alpha(v)$, bounded by $C\rho^2$, followed by a factor preserving $D(\rho^2)$ through (18). Consequently

$$
\|\rho A_0u\|\le C_F\|\rho^2u\|.
\tag{26}
$$

The assertion that $A_0u\in D(\rho)$ follows by approximation and closedness of $\rho$. This proves the full statement (2), including the map $A_0:D(\rho^2)\to D(\rho)$.

The estimate $A_0\rho^{-1}\in\mathcal B$ gives
$\langle A_0\rangle\rho^{-1}\in\mathcal B$.
Interpolation of these Hilbert scales proves the first assertion in (3).

## First reference commutator

The $G$-regularity used after (22) also gives a convenient operator core for the resolvent calculation. For $u\in D(G)$,

$$
\|F_hGF_hu\|
\le C_F(\|Gu\|+\|u\|),
\tag{27}
$$

because $[G,F_h]$ is bounded. Approximate $u$ by vectors of $\mathcal C$ in the $G$ graph. Equations (23), (27), and closedness of $A_0$ show

$$
D(G)\subset D(A_0),\qquad
A_0u=F_hGF_hu\quad(u\in D(G)).
\tag{28}
$$

The space $D(G)$ is an $A_0$ core since it contains $\mathcal C$.

For nonreal $z$, $R(z)\in C^1(G)$, so it preserves $D(G)$. On that core, the resolvent commutes with $F_h$ and the exact identity is

$$
[R(z),A_0]=F_h[R(z),G]F_h.
\tag{29}
$$

The first geometric form commutator and the form resolvent identity make the right side bounded. It can be written

$$
i[R(z),A_0]
=-R(z)B_0R(z),\qquad
B_0=F_hC_hF_h\in\mathcal B.
\tag{30}
$$

The usual core commutator criterion now gives $R(z)\in C^1(A_0)$, hence $h\in C^1(A_0)$, and identifies its full bounded current with $B_0$. This proves the remaining assertions in (3).

This argument concerns the reference resolvent. It does not claim $Q_\alpha\in C^1(A_0)$, since the new spectral factor generally does not commute with $Q_\alpha$. Nor does it replace a reference energy factor by an old $H_4$ factor.

## Bounded correction

For any specified bounded self-adjoint correction $D$, the operator
$A=A_0+D$ is self-adjoint on $D(A_0)$ and retains
$\langle A\rangle^s\rho^{-s}\in\mathcal B$ for $0\le s\le1$.
If $D=F_h dF_h$ with bounded $d$, then

$$
i[h,D]
=i\bigl((hF_h)dF_h-F_hd(hF_h)\bigr)\in\mathcal B,
\tag{31}
$$

and $h\in C^1(A)$ follows by the bounded resolvent perturbation identity. Regularity of the added current still needs its own proof.

The stronger map $A:D(\rho^2)\to D(\rho)$ holds if the specified $D$ also preserves $D(\rho)$ with a bounded graph norm. Boundedness of $D$ alone does not establish that stronger assertion.

For the actual correction
$D=F_h\sum_aI_a(d_a\otimes1_C)I_a^*F_h$
in [reference current realization](su4-reference-current-realization.md), the original cut-lift geometry supplies this extra property even if a compact child term has no weighted operator bound of its own. Let $r_C=\langle C\rangle$ on the complete product space of a top-level channel. On the support of its actual cut embedding,

$$
\rho(X)\asymp r_C(C),\qquad
\rho I_ar_C^{-1}\in\mathcal B,\qquad
r_CI_a^*\rho^{-1}\in\mathcal B.
\tag{32}
$$

The child cone bounds its complete child radius by a fixed multiple of the exterior center radius, and the original fast support is bounded. Compact inner activation regions satisfy the same comparison after adding one to the radii. Both bounds in (32) retain the physical cutoff in $I_a$.

Since every child operator commutes with the unchanged exterior multiplication $r_C$, the exact weighted factorization is

$$
\rho I_a(d_a\otimes1_C)I_a^*\rho^{-1}
=(\rho I_ar_C^{-1})(d_a\otimes1_C)
(r_CI_a^*\rho^{-1})\in\mathcal B.
\tag{33}
$$

The parent endpoint factors preserve $D(\rho)$ by (18), so $D$ does too. Thus the actual $A=A_0+D$ satisfies $A:D(\rho^2)\to D(\rho)$. An internal nonlocal factor $F_3(h_3)$ or the compact time-average part of $d_3$ does not undermine (33): it acts in the complete child space, while the original parent output cutoff is applied after it. No parent cone is commuted through that child factor. The same argument works for every fixed scalar power of the physical radius once the endpoint calculus below is used.

## Fixed higher weight and source

The scalar argument extends to every prescribed finite order. For a fixed integer $N$, assume the internal columns in (5) have moments through order $N$. This holds for the positive SU(2) columns and the prescribed finite $W_3$ columns at every required finite $N$. Equations (7)--(8) then give bounded $K_j$ for $0\le j\le N$, and the exact kernel identity is

$$
\operatorname{ad}_\rho^j(KK^*)
=\sum_{\ell=0}^j(-1)^\ell\binom j\ell
K_{j-\ell}K_\ell^*,
\qquad j\le N.
\tag{34}
$$

Consequently $\operatorname{ad}_\rho^jV_4$ is bounded at every fixed order. There is no claim of constants uniform as $j\to\infty$. The two centers of a nested column remain unrestricted in (34).

The charge contribution to $\operatorname{ad}_\rho^jh$ vanishes for $j\ge3$. Its first derivative is a form operator, its second is bounded by (12), and its higher derivatives are precisely $\operatorname{ad}_\rho^jV_4$. Differentiating $(h-z)R(z)=1$ in the form scale gives the induction

$$
\delta_\rho^jR(z)
=-\sum_{k=1}^j\binom jk
R(z)(\delta_\rho^kh)\delta_\rho^{j-k}R(z).
\tag{35}
$$

Each rightmost differentiated resolvent maps $\mathcal H$ to $\mathcal V$, each differentiated Hamiltonian maps $\mathcal V$ to $\mathcal V^*$, and the left resolvent maps $\mathcal V^*$ back to $\mathcal V$. Induction gives polynomial nonreal-parameter bounds at each fixed order. Almost analytic functional calculus therefore yields, for every $\chi\in C_c^\infty(\mathbb R)$,

$$
\delta_\rho^j\chi(h)\in\mathcal B(\mathcal H,\mathcal V),
\qquad
\delta_\rho^j(Q_\alpha\chi(h))\in\mathcal B,
\qquad j=0,1,\ldots,N.
\tag{36}
$$

For the second assertion use
$\delta_\rho^j(Q_\alpha\chi(h))
=Q_\alpha\delta_\rho^j\chi(h)
+j c_{\rho,\alpha}\delta_\rho^{j-1}\chi(h)$,
with the second summand omitted for $j=0$. Taking adjoints gives the corresponding weighted bounds for $\chi(h)Q_\alpha$.

Define

$$
L_a^2=\{u:\rho^au\in L^2\},\qquad
\mathcal D_a=\{u:\rho^au\in\mathcal V\},\qquad
\mathcal Y_a=(\mathcal D_{-a})^*.
\tag{37}
$$

For every prescribed finite real $a$, (36) proves

$$
\boxed{
\chi(h):L_a^2\longrightarrow\mathcal D_a,\qquad
\chi(h):\mathcal D_a\longrightarrow\mathcal D_a,\qquad
\chi(h):\mathcal Y_a\longrightarrow L_a^2.
}
\tag{38}
$$

For integer weights the first map follows by expanding
$\rho^n\chi(h)\rho^{-n}$ or
$\rho^{-n}\chi(h)\rho^n$ into the finitely many commutators in (36). Multiplication by a negative power of $\rho$ preserves $\mathcal V$. Intermediate real weights follow by interpolation: the imaginary multipliers $\rho^{it}$ preserve $\mathcal V$ with at most linear growth in $|t|$, because their charge commutator is bounded by $C|t|$. The second map in (38) follows from the first and $\mathcal D_a\subset L_a^2$.

For clarity, the source map can also be seen from a dual-source representation. For one fixed physical supercharge $Q$,

$$
\mathcal Y_a
=\{f_0+Qf_1:\ f_0,f_1\in L_a^2\},
\tag{39}
$$

with the infimum norm equivalent to the dual norm; $Qf_1$ is interpreted distributionally. To obtain (39), represent a continuous functional on $\mathcal D_{-a}$ through the pair $(\rho^{-a}u,Q\rho^{-a}u)$ and move $\rho^{-a}$ through $Q$. The extra commutator has coefficient bounded by $C_a\rho^{-a-1}$ and is absorbed into $f_0$. Formula (36) and its adjoint show that both $\chi(h)$ and the bounded extension of $\chi(h)Q$ preserve $L_a^2$. Applying them to (39) proves the last map in (38).

One may strengthen the last map to $\chi(h):\mathcal Y_a\to\mathcal D_a$: choose a second compact smooth factor $\chi_1=1$ near $\operatorname{supp}\chi$, and factor $\chi(h)=\chi_1(h)\chi(h)$ between the last and first maps of (38). In particular smooth compact reference spectral images of compact smooth probes retain every prescribed finite spatial and weighted form moment.

The same extension survives addition of a positive finite-rank parent probe whose columns have these moments. Its iterated scalar commutators are finite sums of weighted rank-one kernels, so (34)--(39) apply to that final reference Hamiltonian as well.

## Scope

The construction supplies the operator realization required by the inherited-reference assembly. It proves neither a strict Mourre estimate nor a Dini modulus for every persistent corrected current. Those assertions must use the reference product models and the actual reference spectral factors. Nothing in this domain theorem addresses the return from $h$ to the original $H_4$ at an inherited threshold.
