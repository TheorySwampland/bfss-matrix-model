# Binary source range capture

Date: 2026-10-22. Batch: 076. Status: a finite residual certificate for exhaustive coupling of specified original Gaussian contact packets to the complete physical point kernel in their exact sector. The certificate fits a separately justified capture frame by original source columns plus full physical range columns. A direct graph-core argument makes the test eventually complete at fixed energy when those source columns already cover the point eigenspace. No finite certificate or uniform growing-energy constant is evaluated here. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The original source is the fixed-operator family of [source family point coupling](binary-source-family-point-coupling.md). Its capture input is the complete physical frame of [physical Gaussian moment certificate](physical-gaussian-moment-certificate.md), with the sector and scaling qualifications retained in [prepared point frame](binary-prepared-point-frame.md). This note derives a new finite stopping test rather than rerunning an old moment certificate.

## Same source and sector

Fix \(h>0\) and one physical energy normalization. Work in the exact ordinary type and physical sign of the original contact family, or in a separately declared invariant sector containing it. Write \(H\) for the full self-adjoint physical Hamiltonian on that sector.

Choose finitely many admitted shell centers \(\nu_1,\ldots,\nu_s\) inside the fixed interval of the original construction. The source column is

$$
S=(S_h(\nu_1),\ldots,S_h(\nu_s)):
\mathscr C\longrightarrow\mathscr H,\qquad
S_h(\nu)v=\frac{\mathcal L_h(b_{h,\nu}\otimes v)}{n_h(\nu)}.
\tag{1}
$$

Every original filter, endpoint map, physical lift and exact positive normalization remains in (1). The coefficient space \(\mathscr C\) is the direct sum of the actual ordinary representation spaces, with its specified Hilbert norm. Each multiplet is normalized, but their joint Gram \(S^*S\) need not be the identity. No independent normalization of the concatenated column is made.

Let \(I\) be a prescribed positive energy interval. Retain an actual complete physical Hermite capture frame

$$
A:\mathbb C^D\longrightarrow\mathscr H,\qquad
A^*A=I_D,\qquad
P_EAA^*P_E\ge\kappa P_E
\quad(E\in I),\qquad
P_E=\mathbf1_{\{E\}}(H),\quad \kappa>0.
\tag{2}
$$

The capture inequality is an explicit input. It requires the physical moment or core-mass constant and the resulting oscillator cutoff. If a full physical capture frame is first built, restrict it to the same exact sector using its commuting ordinary-type and sign projections. A family in one ordinary sector cannot establish coverage of orthogonal sectors.

All constants below can depend on \(h\), \(I\), the frame cutoff, and the source parameters. The same unitary dilation must transport the Hamiltonian, source, correction columns and capture estimate when changing energy normalization.

## Source plus physical range

For finite coefficient maps \(C:\mathbb C^D\to\mathscr C\) and
\(V:\mathbb C^D\to D(H)\), consider the actual residual

$$
\mathcal R_E=A-SC-(H-E)V,\qquad
\delta_E=\|\mathcal R_E\|.
\tag{3}
$$

For an \(E\)-eigenvector \(\psi\), self-adjointness gives

$$
A^*\psi=C^*S^*\psi+\mathcal R_E^*\psi.
\tag{4}
$$

The range term is exactly zero in (4). It is not an approximation to an outgoing field and has no radiation condition. From (2),

$$
\boxed{
\sqrt\kappa\,\|\psi\|
\le \|C\|\,\|S^*\psi\|+\delta_E\|\psi\|.
}
\tag{5}
$$

If \(\delta_E<\sqrt\kappa\) and \(C\ne0\), then

$$
\boxed{
P_ESS^*P_E\ge\beta_E^2P_E,\qquad
\beta_E=\frac{\sqrt\kappa-\delta_E}{\|C\|}>0.
}
\tag{6}
$$

This is exhaustive point observability by the actual finite original source column. If \(C=0\) and \(\delta_E<\sqrt\kappa\), equations (2)--(5) instead imply \(P_E=0\).

A point eigenvector satisfying the exact common-family condition
\(\zeta\mathcal L_h^*\psi=0\) is orthogonal to every column in (1). A successful test contradicts its existence. Where a complete physical matching chart reconstructs the eigenspace by \(\Psi_E:\mathcal K_E\to\operatorname{Ran}P_E\), (6) is exactly

$$
\Psi_E^*SS^*\Psi_E\ge
\beta_E^2\Psi_E^*\Psi_E.
\tag{7}
$$

The right side is the physical mass metric of the full stationary kernel. No identity matrix replaces it in arbitrary matching coordinates.

The range correction in (3) is an auxiliary certificate, not a change to \(S\). It allows components of \(A\) orthogonal to the point eigenspace to be fitted by the physical equation, instead of demanding a direct norm approximation of \(A\) by prepared packets alone.

## Actual finite matrix

Choose an orthonormal basis \(G_N\) of the complete physical polynomial-Gaussian space through oscillator degree \(N\), in the same sector and a fixed positive width. Let \(N\) be large enough to contain \(A\), and define

$$
Z_N(E)=(H-E)G_N,\qquad
B_N(E)=[\,S,\ Z_N(E)\,].
\tag{8}
$$

Every column of \(G_N\) belongs to \(D(H)\). For the BFSS differential expression, \(HG_N\) is a polynomial Gaussian through degree at most \(N+4\). All output components remain, including those outside the input cutoff.

The finite matrices to assemble are

$$
J_N(E)=B_N(E)^*B_N(E),\qquad
K_N(E)=B_N(E)^*A.
\tag{9}
$$

Their blocks are the actual physical pairings

$$
J_N(E)=
\begin{pmatrix}
S^*S&S^*(H-E)G_N\\
[(H-E)G_N]^*S&[(H-E)G_N]^*[(H-E)G_N]
\end{pmatrix},
\qquad
K_N(E)=
\binom{S^*A}{[(H-E)G_N]^*A}.
\tag{10}
$$

No Hamiltonian derivative of \(S\) is required. In particular,

$$
G_N^*H^2G_N=(HG_N)^*(HG_N)
\ne(G_N^*HG_N)^2
\quad\text{in general}.
\tag{11}
$$

The polynomial-Gaussian blocks are finite Gaussian integrals with the full Clifford and gauge factors. The mixed source blocks still require the actual \(\mathcal L_h\) and its original normalization. They are not replaced by bare radial Gaussian overlaps.

Since \(K_N(E)\) lies in the range of \(J_N(E)\), define

$$
X_N(E)=J_N(E)^\dagger K_N(E)
=\binom{C_N(E)}{D_N(E)},\qquad
V_N(E)=G_ND_N(E).
\tag{12}
$$

The Moore--Penrose inverse here is only a finite Gram inverse. It is not an inverse of the physical Hamiltonian or matching operator. Completing the square gives, for every finite coefficient matrix \(X\),

$$
\begin{aligned}
[A-B_NX]^*[A-B_NX]
={}&\mathfrak R_N(E)
+[X-X_N]^*J_N(E)[X-X_N],\\
\mathfrak R_N(E)
={}&I_D-K_N(E)^*J_N(E)^\dagger K_N(E)\ge0.
\end{aligned}
\tag{13}
$$

The least-squares residual norm is
\(\delta_N(E)=\|\mathfrak R_N(E)\|^{1/2}\).
Equations (5)--(6) prove the finite stopping test

$$
\boxed{
\|\mathfrak R_N(E)\|<\kappa
\quad\Longrightarrow\quad
\ker(H-E)\cap\ker S^*=\{0\}.
}
\tag{14}
$$

When \(C_N(E)\ne0\), its quantitative constant is
\((\sqrt\kappa-\sqrt{\|\mathfrak R_N(E)\|})/\|C_N(E)\|\).
This certifies the original source coupling rather than assuming it from one bright column.

## Regularization and finite error

A positive regularization avoids a rank decision for the Gram matrix. Set

$$
X_{N,\tau}=(J_N+\tau I)^{-1}K_N
=\binom{C_{N,\tau}}{D_{N,\tau}},\qquad \tau>0.
\tag{15}
$$

Direct multiplication gives

$$
\boxed{
[A-B_NX_{N,\tau}]^*[A-B_NX_{N,\tau}]
\le
\mathfrak U_{N,\tau}
:=
I_D-K_N^*(J_N+\tau I)^{-1}K_N.
}
\tag{16}
$$

The difference is exactly \(\tau X_{N,\tau}^*X_{N,\tau}\ge0\). Thus
\(\|\mathfrak U_{N,\tau}\|<\kappa\)
is another sufficient finite test, with the coefficients in (15).

If a computed source \(\widetilde S\) has a certified error
\(\|\widetilde S-S\|\le\varepsilon_S\), retain its computed coefficient matrices and the exact range column. Then

$$
\|A-SC-(H-E)V\|
\le
\|A-\widetilde SC-(H-E)V\|
+\varepsilon_S\|C\|.
\tag{17}
$$

Any additional error in the range column, Gaussian integral or finite arithmetic must be added to this actual residual bound. Small source approximation error is not harmless when \(\|C\|\) is large. No uncertified numerical Gram is assigned the exact conclusion (14).

## Polynomial-Gaussian graph core

The complete polynomial-Gaussian correction space is an operator core for the actual BFSS Hamiltonian in the declared sector. A direct argument uses the physical polynomial expression

$$
H=-\frac{h^2}{2}\Delta+h^{-2}V_4(X)+V_F(X),
\qquad V_4\ge0,\qquad
\|V_F(X)\|\le c|X|.
\tag{18}
$$

At fixed \(h\), local elliptic regularity gives \(u\in H^2_{\rm loc}\) for \(u\in D(H)\). Let \(\chi_R\) be a radial cutoff equal to one on \(|X|\le R\) and zero on \(|X|\ge2R\). On a slightly larger annulus, the real quadratic-form identity with a second cutoff \(\eta_R\) gives

$$
\|h\nabla u\|_{\{R\le|X|\le2R\}}
\le C_h\left(
\|u\|^{1/2}\|Hu\|^{1/2}
+(1+R)^{1/2}\|u\|
\right).
\tag{19}
$$

For (19), retain the nonnegative quartic term, bound the matrix Yukawa expectation below by \(-c(1+R)\|\eta_Ru\|^2\), and absorb the cutoff-gradient term \(O(h^2R^{-2})\|u\|^2\). The estimate can use global norms on the right; no eigenfunction decay or channel assumption is involved.

The commutator is
\([H,\chi_R]u=-h^2\nabla\chi_R\cdot\nabla u-(h^2/2)(\Delta\chi_R)u\).
Equation (19) implies

$$
\|[H,\chi_R]u\|\longrightarrow0,\qquad
\chi_Ru\longrightarrow u
\quad\text{in the graph norm of }H.
\tag{20}
$$

Compactly supported local elliptic smoothing then approximates \(\chi_Ru\) in that graph norm by smooth compactly supported vectors. Averaging over the compact gauge group and projecting to the fixed ordinary type and sign preserve the approximation because those physical symmetries commute with \(H\).

For a smooth compactly supported vector, complete Hermite truncations converge in the Schwartz topology. The polynomial differential expression (18) is continuous on that topology, so convergence also holds in the graph norm of \(H\). The Hermite cutoff commutes with the same physical projections. Consequently

$$
\overline{\bigcup_N\operatorname{Ran}G_N}^{\,D(H)}
=D(H)
\quad\text{in the declared sector}.
\tag{21}
$$

This keeps the entire physical polynomial-Gaussian space. It is not a fixed fast-vacuum approximation or a closure claim for one prepared orbit. The correction spaces \(G_N\) are not replaced by powers of a single initial source.

## Eventual completeness at fixed energy

Assume that a specified finite original source column already observes the entire point eigenspace at \(E\):

$$
P_ESS^*P_E\ge\alpha_E^2P_E,\qquad \alpha_E>0.
\tag{22}
$$

The capture hypothesis makes the eigenspace finite dimensional. The map
\(T_E=P_ES:\mathscr C\to\operatorname{Ran}P_E\)
is onto. Choose \(C=T_E^\dagger P_EA\).
Then \(P_E(A-SC)=0\), and \(\|C\|\le\alpha_E^{-1}\).
Self-adjointness gives

$$
\overline{\operatorname{Ran}(H-E)}
=\operatorname{Ran}(I-P_E).
\tag{23}
$$

There are finitely many columns of \(A-SC\). Approximate each by an actual \((H-E)V\), then approximate those domain vectors in the graph norm using (21). For every \(\delta>0\), some finite \(N\) and coefficients therefore satisfy

$$
\|A-SC-(H-E)G_ND\|<\delta.
\tag{24}
$$

In particular some finite test (14) succeeds. Conversely, success implies (22) with the explicit constant in (6), unless it excludes the eigenspace altogether.

There is also an exact obstruction. If a normalized
\(\psi\in\ker(H-E)\cap\ker S^*\) exists, then for every \(C,D,N\),

$$
\|A-SC-(H-E)G_ND\|
\ge\|A^*\psi\|
\ge\sqrt\kappa.
\tag{25}
$$

Thus no valid finite residual test can falsely certify a source family that misses a physical point vector. The continuous spectral subspace and any other point energies remain in the range approximation; they are not discarded.

For the entire original radial family, absence of an undetected point vector implies that some finite set of actual sample multiplets spans the finite point eigenspace. Equations (21)--(24) then provide a finite successful certificate. This gives no bound on the required source sample number, Hermite degree, correction norm or source conditioning.

## Interval coverage

A certificate at one energy can cover an interval without recomputing a physical inverse. Keep its coefficients \(C_0,V_0\) fixed. Then

$$
\begin{aligned}
\mathcal R_E
&=\mathcal R_{E_0}+(E-E_0)V_0,\\
\delta_E
&\le\delta_{E_0}+|E-E_0|\|V_0\|.
\end{aligned}
\tag{26}
$$

If (2) holds throughout \(I\), the same original source column observes every possible point eigenspace in the subinterval where

$$
\delta_{E_0}+|E-E_0|\|V_0\|<\sqrt\kappa.
\tag{27}
$$

The corresponding lower bound follows from (6). This retains the actual correction norm rather than extending a center calculation by an unspecified continuity argument.

No physical threshold is removed from (3)--(27). The full Hamiltonian, every threshold channel and every physical point atom remain. On growing-energy windows the capture fraction, frame size, correction norm, source-pairing error and energy normalization all remain explicit; no uniform power of \(h\) is asserted.

## Remaining calculation

The new object is the finite residual Gram (13), or its regularized upper bound (16), built from the original Gaussian contact source and complete physical range columns. Its strict comparison with \(\kappa\) would turn the radial extraction condition into exhaustive coupling to the stationary point kernel in the same sector.

Neither the source blocks \(S^*(H-E)G_N\) nor a successful residual margin have been evaluated here. The capture constant also requires its quantitative physical input. The graph-core theorem supplies eventual completeness of this conditional bridge, not a proof that the original family is cyclic. No Cook detector point bound, compact on-shell source cancellation, source-independent port visibility or truncated Hamiltonian square is used.
