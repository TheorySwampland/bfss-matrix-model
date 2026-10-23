# Quantum stress second return

Date: 2026-10-23. Batch: 092. Status: an exact second-order response for the completed child stress, with the entire child spectrum retained, and a strictly negative orientation average on a positive Schwartz eigenspace. The [entry](../ENTRY.md) was read fully. This computes a specific contribution to the next effective-order ledger; it does not identify it with the complete physical binary interaction.

The [full stress identity](quantum-child-stress-removal.md) and its [matched physical chart completion](binary-normal-chart-transfer.md) are accepted inputs. Their first-order on-shell compression vanishes. The second-order term below generally does not vanish, even though no child spectral gap is available. Its cancellation by an exact coordinate completion explains why it cannot, by itself, be called a physical attractive potential.

## Complete child response

Write the physical child Hamiltonian as $H=T+V+Y$, with the complete Yukawa operator $Y$, and fix a real symmetric spatial matrix $A$. The center coordinate is frozen in this note. Set

$$
Q_A=\sum_{i,j}A_{ij}\operatorname{Tr}(B_iB_j),
\qquad G_A=\frac i2[H,Q_A],
\qquad S_A=-\frac12[H,[H,Q_A]]=i[H,G_A].
\tag{1}
$$

The generator $G_A$ is the self-adjoint linear spatial dilation with half-density. It acts as the identity on the full Clifford fiber. The potential and Yukawa partners of $S_A$ remain essential in every formula.

Let $P$ be a finite-dimensional physical eigenspace projection at energy $\lambda>0$, with Schwartz range. The accepted high-row SU(2) window supplies such finite input spaces. It is enough that $HP=\lambda P$; no spectral isolation of $\lambda$ in the full child Hilbert space is required. All polynomial graphs used below are bounded on $P$, and every intermediate output is in the complete physical child space.

For $\eta>0$, consider the actual full-resolvent second return

$$
K_A(\eta)=-P S_A(H-\lambda-i\eta)^{-1}S_AP.
\tag{2}
$$

No complement resolvent or inverse child level spacing is inserted. Since $S_AP=i(H-\lambda)G_AP$, the spectral theorem gives

$$
K_A(\eta)
 =-(G_AP)^*\frac{(H-\lambda)^2}{H-\lambda-i\eta}G_AP.
\tag{3}
$$

For real $t$, $t^2/(t-i\eta)-t=i\eta t/(t-i\eta)$ has modulus at most $\eta$. Therefore

$$
\boxed{
\|K_A(\eta)-K_A\|\le\eta\|G_AP\|^2,
\qquad
K_A=-(G_AP)^*(H-\lambda)G_AP.}
\tag{4}
$$

The limit is a finite Hermitian matrix. It contains contributions from every lower child level and from the whole continuum, without assuming that their signs agree. Its absorptive part also obeys

$$
0\le-\operatorname{Im}K_A(\eta)
\le\eta(G_AP)^*G_AP.
\tag{5}
$$

Thus this particular second return has zero on-shell absorption. The statement concerns this source, not arbitrary perturbations of an embedded eigenstate.

There is an equivalent local differential formula. Put

$$
C_A=\frac i2[G_A,S_A].
\tag{6}
$$

Using $HP=\lambda P$ and (1),

$$
\boxed{K_A=PC_AP.}
\tag{7}
$$

Indeed $P[G_A,S_A]P=2i(G_AP)^*(H-\lambda)G_AP$. The resolvent limit (4) therefore computes a definite ordered polynomial operator on the child, rather than leaving a formal energy denominator.

## Actual polynomial

Diagonalize $A$ by a spatial rotation, with eigenvalues $a_1,\ldots,a_9$. Define

$$
T=\frac12\sum_i|p_i|^2,
\qquad
V=\sum_{i<j}V_{ij},\quad
V_{ij}=\frac12\|[B_i,B_j]\|^2,
\qquad Y=\sum_iY_i,
\tag{8}
$$

where $Y_i$ is the complete Yukawa multiplier linear in $B_i$. The normalization in (8) is that of the specified Hamiltonian. Each $V_{ij}$ has degree two in each of its two coordinate arrays. Then

$$
\begin{aligned}
G_A&=\frac12\sum_i a_i(B_i\cdot p_i+p_i\cdot B_i),\\
S_A&=\sum_i a_i|p_i|^2
-2\sum_{i<j}(a_i+a_j)V_{ij}-\sum_i a_iY_i.
\end{aligned}
\tag{9}
$$

The kinetic commutator with $G_A$ gives $-2a_i|p_i|^2$ after multiplication by $i$. On a multiplication operator it gives the spatial scaling derivative. Consequently the full second-order polynomial is

$$
\boxed{
C_A=-\sum_i a_i^2|p_i|^2
-2\sum_{i<j}(a_i+a_j)^2V_{ij}
-\frac12\sum_i a_i^2Y_i.}
\tag{10}
$$

There is no omitted scalar ordering term: the linear dilation includes its half-density constant, whose commutator is zero. Equation (10) is a full-Clifford identity on the Schwartz core. Its Yukawa summand has no pointwise sign, so it would be incorrect to read off a sign for $K_A$ directly from only its first two terms.

For the dimensionless axial tensor $T_e=I-3ee^T$, take the first axis along $e$. Its eigenvalues are $-2,1,\ldots,1$. In the corresponding parallel/transverse decomposition,

$$
C_{T_e}=-4|p_e|^2-|p_\perp|^2
-2V_{e\perp}-8V_{\perp\perp}
-2Y_e-\frac12Y_\perp.
\tag{11}
$$

Here $V_{e\perp}=\sum_{\alpha\perp e}V_{e\alpha}$ and $V_{\perp\perp}=\sum_{\alpha<\beta,\ \alpha,\beta\perp e}V_{\alpha\beta}$. Equation (11) gives the unaveraged finite response at each fixed physical center direction. It is not asserted to be negative on every vector.

## Orientation average

Let $dR$ be normalized Haar measure on $SO(9)$ and write $A_R=RAR^T$. Put

$$
s=\operatorname{tr}(A^2),\qquad t=\operatorname{tr}A.
\tag{12}
$$

The group average of a rotated kinetic coordinate is $2T/9$, that of a rotated Yukawa coordinate is $Y/9$, and that of a rotated pair potential is $V/36$. These are operator identities on the common core: spatial rotations act on both the coordinates and the physical Clifford module. Also

$$
\sum_{i<j}(a_i+a_j)^2=7s+t^2.
\tag{13}
$$

Averaging (10) therefore gives

$$
\int C_{A_R}\,dR
=-\frac{2s}{9}T-\frac{7s+t^2}{18}V-\frac{s}{18}Y.
\tag{14}
$$

The exact isotropic virial identity and the eigenvalue equation imply the matrix equalities

$$
P(2T-4V-Y)P=0,
\qquad P(T-V)P=\frac\lambda3P.
\tag{15}
$$

They hold between every pair of vectors in the degenerate input, not merely after taking a trace. Compression of (14), using (7), now yields

$$
\boxed{
\begin{aligned}
\int K_{A_R}\,dR
&=-\frac{s}{3}PTP
-\left(\frac{s}{6}+\frac{t^2}{18}\right)PVP\\
&=-\frac{s\lambda}{9}P
-\left(\frac{s}{2}+\frac{t^2}{18}\right)PVP
\le-\frac{s\lambda}{9}P.
\end{aligned}}
\tag{16}
$$

Thus every nonzero symmetric $A$ has a strictly negative orientation-averaged second return at a positive child energy. This uses the completed Yukawa term through (15). It does not impose a ground-state sign on individual spectral denominators.

For the actual frozen matched coefficient from batch 091,

$$
A_e=\frac{I-3ee^T}{2m^3},\qquad
s=\frac3{m^6},\qquad t^2=\frac9{m^6}.
\tag{17}
$$

The group orbit is parameterized by the center direction $e$. Equations (16)–(17) specialize to the explicit physical normalization

$$
\boxed{
\int_{S^8}K_{A_e}\,de
=-\frac1{m^6}P(T+V)P
\le-\frac{\lambda}{3m^6}P,}
\tag{18}
$$

where the sphere measure has total mass one. This proves that the second-return family is not identically zero. If $P$ is a rotation-invariant eigenspace, the trace of $K_{A_e}$ is independent of $e$; hence at every fixed direction its normalized trace equals $-m^{-6}\operatorname{Tr}(P(T+V)P)/\operatorname{rank}P$. Without that extra invariance, (18) remains the matrix statement about the orientation average.

## Coordinate counterterm

For the specified stress-only perturbation $H_\varepsilon=H+\varepsilon S_A$, the exact linear dilation $U_\varepsilon=e^{-i\varepsilon G_A}$ preserves the Schwartz core. Its finite Taylor expansion on any fixed prepared graph is

$$
U_\varepsilon^*H_\varepsilon U_\varepsilon
=H+\varepsilon^2C_A+O(\varepsilon^3).
\tag{19}
$$

The sign and factor agree with the complete-resolvent response (7). In particular, first-order removal does not imply that the next compression is zero.

Nevertheless the exact coordinate family

$$
\widetilde H_\varepsilon=U_\varepsilon H U_\varepsilon^*
=H+\varepsilon S_A-\varepsilon^2C_A+O(\varepsilon^3)
\tag{20}
$$

has exactly the same spectrum as $H$. Its direct quadratic counterterm cancels (19). This supplies an explicit example, within the same physical coordinate and Clifford calculus, in which the negative response (18) creates no interaction energy.

Accordingly, the actual binary order-$m^{-6}$ ledger must retain the second stress return as well as every direct coefficient, graph normalization, center contribution and any other term at that order. This note computes one exact contribution, including its sign after orientation averaging. It neither computes that complete ledger nor excludes its cancellation. The previously uncontrolled lower radial coefficients and general center-momentum expansion are also not determined by (18).

No analytic eigenvalue branch for an embedded child level is inferred from the finite matrix $K_A$. No claim of a physical attractive binary potential, a higher-rank bound state, or survival through an exponentially long window follows. The new deduction awaits independent review.
