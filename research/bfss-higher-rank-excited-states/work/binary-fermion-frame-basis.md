# Binary fermion frame basis

Date: 2026-10-23. Batch: 094. Status: a complete finite invariant basis for the remaining child-linear neutral frame and quadratic-child two-fermion multiplier, and its exact commutator map. The [entry](../ENTRY.md) was read fully. This is a calculation of the available physical tensor classes; it does not substitute unknown physical coefficients by symmetry arguments.

The [fourth-order center ledger](binary-fourth-order-center-coupling.md) confines its remaining coefficient to a child-independent two-fermion momentum term and a quadratic-child two-fermion multiplier. A proposed removal by a child-linear fermion frame must match both. The calculation below gives that matching test explicitly, with all child and center neutral fermions retained.

## Clifford convention

At fixed center direction $e$, write the nine child color vectors as $h=B_e\in\mathbb R^3$ and $v_\alpha=B_\alpha\in\mathbb R^3$, $1\le\alpha\le8$, in a transverse orthonormal frame. Let $E(w)$ be the real color matrix $E(w)u=w\times u$. Put

$$
\mathfrak f(M)=\frac i2\eta^TM\eta,
\qquad M^T=-M,\qquad
D(B)=\sum_i E(B_i)\otimes\Gamma_i.
\tag{1}
$$

The neutral Majoranas are ordered by the three child colors followed by the center color, with sixteen real spin components per color and anticommutator equal to the identity. A $48\times48$ child matrix is embedded into the upper child block of the full $64\times64$ matrix when used in (1). The actual trace-orthonormal SU(2) Yukawa term is

$$
Y(B)=-\sqrt2\,\mathfrak f(D(B)),
\qquad
[\mathfrak f(M),\mathfrak f(N)]=i\mathfrak f([M,N]).
\tag{2}
$$

For example, $B^3$ alone gives $Y=i\sqrt2\,B_i^3\eta^1\Gamma_i\eta^2$, fixing the sign in (2). No neutral vacuum is chosen. The kinetic and quartic child operators act as the identity on this Clifford factor.

For a real $48\times16$ column $X$, write

$$
\operatorname{cross}(X)=
\begin{pmatrix}0&X\\-X^T&0\end{pmatrix}.
\tag{3}
$$

Every frame matrix below is real antisymmetric, so its image under $\mathfrak f$ is Hermitian. Common radial coefficients such as $m^{-4}$ are suppressed during the child calculation and restored afterward.

## Linear frame

There are seven independent SU(2)- and stabilizer-Spin(8)-invariant frame matrices homogeneous of degree one in $B$. Three act in the child block:

$$
\begin{aligned}
A_0&=E(h)\otimes I_{16},\\
A_1&=E(h)\otimes\Gamma_e,\\
A_2&=\sum_\alpha E(v_\alpha)\otimes\Gamma_\alpha.
\end{aligned}
\tag{4}
$$

Four have the cross form (3), with their color-$a$ spin blocks given by

$$
\begin{aligned}
X_{0,a}&=h_aI_{16},&
X_{1,a}&=h_a\Gamma_e,\\
X_{2,a}&=\sum_\alpha v_{\alpha,a}\Gamma_\alpha,&
X_{3,a}&=\sum_\alpha v_{\alpha,a}\Gamma_e\Gamma_\alpha.
\end{aligned}
\tag{5}
$$

Set $A_{3+r}=\operatorname{cross}(X_r)$, $0\le r\le3$. A general frame is $A(B)=\sum_{r=0}^6g_rA_r(B)$, where the real $g_r$ can contain the common radial normalization.

Completeness is finite tensor algebra. In a child-child block, one input adjoint and two external adjoint colors require the color epsilon tensor. Its antisymmetry requires a symmetric spin matrix. The real symmetric spin endomorphisms have Clifford degrees zero, one and four; one $B$ and the distinguished $e$ supply only $hI$, $h\Gamma_e$ and $v_\alpha\Gamma_\alpha$. In a child-center block the color contraction is the identity and either spin transpose symmetry is allowed, adding $v_\alpha\Gamma_e\Gamma_\alpha$. A center-center block cannot absorb one adjoint. This proves (4)–(5) exhaust the class.

## Quadratic multiplier

The corresponding invariant real antisymmetric matrices homogeneous of degree two in $B$ have dimension eight. Use the following three child-block matrices:

$$
\begin{aligned}
P_0&=I_3\otimes\sum_\alpha(h\cdot v_\alpha)\Gamma_e\Gamma_\alpha,\\
P_1&=\sum_\alpha(hv_\alpha^T+v_\alpha h^T)\otimes\Gamma_e\Gamma_\alpha,\\
P_2&=\sum_\alpha E(h\times v_\alpha)\otimes\Gamma_\alpha.
\end{aligned}
\tag{6}
$$

Four are cross matrices $P_{3+r}=\operatorname{cross}(Z_r)$, with

$$
\begin{aligned}
Z_{0,a}&=\sum_\alpha(h\times v_\alpha)_a\Gamma_\alpha,\\
Z_{1,a}&=\sum_\alpha(h\times v_\alpha)_a\Gamma_e\Gamma_\alpha,\\
Z_{2,a}&=\sum_{\alpha<\beta}(v_\alpha\times v_\beta)_a\Gamma_\alpha\Gamma_\beta,\\
Z_{3,a}&=\sum_{\alpha<\beta}(v_\alpha\times v_\beta)_a\Gamma_e\Gamma_\alpha\Gamma_\beta.
\end{aligned}
\tag{7}
$$

The last matrix is supported on the center-center block:

$$
(P_7)_{00}=\sum_\alpha(h\cdot v_\alpha)\Gamma_e\Gamma_\alpha.
\tag{8}
$$

To see completeness, split a child-child coefficient into its color-symmetric and color-antisymmetric parts. The symmetric part pairs with a spin-antisymmetric matrix and gives exactly the two contractions in $P_0,P_1$. The antisymmetric color part pairs with a spin-symmetric matrix; only the transverse vector formed from $h$ and $v_\alpha$ survives, giving $P_2$. A child-center block has the color cross product and permits the four spin structures in (7). A center-center block has the color dot product and only the antisymmetric spin structure in (8).

This also checks possible higher Clifford ranks: with only two child vectors and $e$, no independent alternating spatial tensor of rank four is available. A stabilizer epsilon tensor needs eight transverse indices. Clifford duality introduces no additional endomorphism. These statements concern the degree-two, two-fermion multiplier, not arbitrary higher coefficients of the Hamiltonian.

The [new exact integer calculation](binary_fermion_frame_basis.py) gives Gram ranks seven and eight on each of two explicit generic child configurations, confirming independence. The tensor enumeration proves spanning; the finite rank calculation is not used as a substitute for it. Its [record](binary_fermion_frame_basis.json) contains the exact commutator coefficient matrix.

## Actual child commutator

The full Yukawa multiplier in (2) is essential here. Ordinary color and gamma multiplication give

$$
\boxed{\begin{array}{c|l}
\text{frame}&[A_r,D]\\ \hline
A_0&P_2\\
A_1&P_1-2P_0\\
A_2&2P_0-P_1\\
A_3&P_3\\
A_4&-P_4\\
A_5&-P_4-2P_5\\
A_6&-P_3+2P_6
\end{array}}
\tag{9}
$$

For the first three rows use $[E(u),E(v)]=E(u\times v)$ and

$$
\{E(u),E(v)\}=uv^T+vu^T-2(u\cdot v)I_3.
\tag{10}
$$

For a cross column, $[\operatorname{cross}(X),D]$ has child-center block $-D X$. The four choices in (5), with $\Gamma_e\Gamma_\alpha=-\Gamma_\alpha\Gamma_e$, give the remaining four rows. The factors two in the final two rows come from summing both orders of a transverse pair before restricting to $\alpha<\beta$. Equation (9) holds as an exact matrix polynomial, including noncommuting child directions.

For the physical child Hamiltonian $H_2=T+V+Y$, the frame generator $G=\mathfrak f(A(B))$ obeys

$$
\boxed{
i[G,H_2]
=-\sum_{i,a}\mathfrak f(\partial_{B_i^a}A)p_{B_i^a}
+\sqrt2\,\mathfrak f([A,D]).}
\tag{11}
$$

There is no scalar ordering term: $A$ is child-linear, so its second derivative vanishes. The quartic potential commutes with $G$. The constant momentum matrices commute with their corresponding momenta, so the first term is already Hermitian. A center derivative of the common $m^{-4}$ coefficient belongs to a later radial order and is not silently included in (11).

## Matching condition

Suppose the actual remaining order-four pair is expressed as

$$
R_4=\sum_{i,a}\mathfrak f(M_{i,a}(C))p_{B_i^a}
+\mathfrak f\!\left(\sum_{j=0}^7v_j(C)P_j(B)\right).
\tag{12}
$$

The momentum coefficient fixes its possible child-linear removing frame uniquely:

$$
A(B)=-\sum_{i,a}B_i^aM_{i,a}.
\tag{13}
$$

After expanding (13) in (4)–(5), write its coefficients as $g_r$. The necessary and sufficient quadratic-multiplier equalities for $R_4=i[G,H_2]$ within this frame class are

$$
\boxed{
\begin{aligned}
v_0&=2\sqrt2(g_2-g_1),& v_1&=\sqrt2(g_1-g_2),\\
v_2&=\sqrt2g_0,&v_3&=\sqrt2(g_3-g_6),\\
v_4&=-\sqrt2(g_4+g_5),&v_5&=-2\sqrt2g_5,\\
v_6&=2\sqrt2g_6,&v_7&=0.
\end{aligned}}
\tag{14}
$$

In particular every frame-generated multiplier satisfies the two independent restrictions

$$
v_0+2v_1=0,\qquad v_7=0.
\tag{15}
$$

The map from seven frame coefficients to eight potential coefficients has rank six. Its one-dimensional kernel is $A_1+A_2=D$, whose commutator with $D$ vanishes. This is not a kernel of the full pair map: its momentum contribution in (11) is nonzero. Thus a compatible multiplier alone does not identify the frame, whereas the momentum term does.

Equations (13)–(14) also make a useful zero case exact. If the actual momentum coefficient vanishes, no nonzero child-linear frame is available to remove a surviving quadratic multiplier. Its physical coefficients must then be computed and shown to vanish, or retained as an actual order-four remainder. Vanishing of a scalar-point contraction or of one commuting-child sample cannot replace that computation.

## Determining configuration

Three sparse child configurations determine every coefficient of a quadratic multiplier in (6)–(8). With $u_1,u_2,u_3$ an oriented color basis, take

$$
\begin{array}{c|ccc}
&h&v_1&v_2\\ \hline
\mathrm I&u_1&u_1&0\\
\mathrm{II}&u_1&u_2&0\\
\mathrm{III}&0&u_1&u_2
\end{array}
\tag{16}
$$

All other transverse vectors vanish. Nonzero rescalings of the displayed vectors give the same determination. At configuration I only $P_0,P_1,P_7$ survive. Their child-color scalar, distinguished child-color diagonal, and center diagonal blocks are independent, so a zero full matrix fixes $v_0=v_1=v_7=0$. At II, after this, the child block $E(u_3)\otimes\Gamma_1$ fixes $v_2$, while the two independent cross spin matrices $\Gamma_1$ and $\Gamma_e\Gamma_1$ fix $v_3,v_4$. At III the remaining cross matrices $\Gamma_1\Gamma_2$ and $\Gamma_e\Gamma_1\Gamma_2$ fix $v_5,v_6$.

Thus full-matrix zero on all three configurations proves zero of this entire invariant quadratic multiplier. A scalar trace, a selected neutral expectation, or a test on configuration I alone would not suffice. This finite determination applies only after the actual physical coefficient has been placed in the stated invariant degree-two class.

## Physical scope

All bases are invariant under the full child gauge action and covariant under rotations of $e$ and the transverse frame. They preserve the physical gauge-singlet space while retaining its entire Clifford carrier. The original Gauss identity can first convert a scalar color-momentum term into the two-fermion momentum coefficient of (12), as in the preceding ledger; it must not be used afterward to drop the fermion color contribution.

The classification is an ambient tensor identity on the full physical section core. It does not divide by a child energy gap, assume an invariant prepared eigenspace, or identify a coefficient from an effective-action analogy. It gives a finite explicit test for the actual coefficients being computed separately. No higher-rank eigenstate, effective attraction or long-time statement follows. The new deductions await independent review.
