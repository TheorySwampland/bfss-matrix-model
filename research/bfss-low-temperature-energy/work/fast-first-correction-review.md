# Fast first-correction review

The complete [fast first-correction calculation](fast-first-correction.md), equations (1)–(24), passes independent review. The exact norm, negative frozen Schur coefficient, complete two-copy compression, and rank-first saturation all hold with the stated constants. The conclusions concern the frozen two-block fiber and do not claim a physical supersymmetric cancellation.

The [entry](../ENTRY.md), [problem](../input/problem.md), and source were read. The \(SU(2)\) special case was derived independently before reading the source; it gives the same coefficients as the general two-block calculation below.

## Clifford coefficient

For a unit fast color generator \(t\), write the real skew commutator operator in slow-fast order as

\[
C_t=
\begin{pmatrix}0&-D_t^{\mathsf T}\\D_t&0\end{pmatrix},
\qquad
C_q=
\begin{pmatrix}0&0\\0&J_q\end{pmatrix}.
\]

The color Casimir gives \(\|C_t\|_{\rm HS}^2=2N\), so \(\operatorname{Tr}D_t^{\mathsf T}D_t=N\). The identity part of the fast-vacuum Majorana covariance contracts \(B_{t,u}^2\) to

\[
\frac14\operatorname{Tr}_{16}(1)\,
\operatorname{Tr}(D_t^{\mathsf T}D_t)=4N.
\]

The remaining slow quadratic Clifford coefficient vanishes after summing over \(t\). Indeed,

\[
[C_t,[C_q,C_t]]|_{\mathfrak s}
=-2D_t^{\mathsf T}J_qD_t.
\]

The sum of the corresponding matrix double commutators is the block-scalar matrix in source equation (8), whose commutator action on \(\mathfrak s\) is zero. Thus the sum of these slow Clifford coefficients vanishes identically. For every normal spatial vector, \(\Gamma(u)\Gamma(n)\Gamma(u)=-\Gamma(n)\), so the color cancellation applies with the same spin factor.

There are \(2h\) real fast color directions and eight normal spatial directions. The resulting operator identity is therefore

\[
P_F\sum_jB_j^2P_F=64Nh\,P_F.
\]

It is an identity on the complete slow fermion space. The calculation neither assumes nor averages a particular slow fermion state.

## Resolvent and quartic

Every \(B_jP_F\) creates exactly one fast fermion, while \(x_j\phi_r\) is a one-boson state of norm \((2Nr)^{-1/2}\). Hence

\[
H_0F_1J=2rF_1J,\qquad
J^\ast F_1^2J=\frac{32h}{r}\,1.
\]

Dividing by \(2r\), respectively by \((2r)^2\), verifies the source's Schur contribution \(16h/r^2\) and correction norm \(8h/r^3\).

The two-block covariance graph is bipartite and all normal spatial projectors coincide. Its squared inverse-gap row sum is

\[
\frac{n_1n_2^2+n_2n_1^2}{r^2}
=\frac{Nh}{r^2}.
\]

The coefficient \(56/(8N)=7/N\) therefore gives \(V_0=7h/r^2\). The frozen second-order expression is exactly \(-9h/r^2\).

For the independent rank-two check, the sixteen normal Yukawa coefficients each have compressed square \(8\). Thus \(\langle F_1^2\rangle=64/(Nr)\), its resolvent contribution is \(32/(Nr^2)\), and the direct quartic expectation is \(14/(Nr^2)\). At \(N=2\), their difference is \(-9/r^2\), as required.

## Complete additive span

The one-boson matrix element of the quartic follows from Gaussian integration by parts:

\[
\langle1_j|V_4|1_k\rangle
=\delta_{jk}V_0+\sigma^2\mathbb E(\partial_j\partial_kV_4),
\qquad \sigma^2=(2Nr)^{-1}.
\]

The averaged Hessian is a real symmetric invariant quadratic form. Spatial \(SO(8)\) invariance and the left-right block-unitary action force it to be scalar on the one-boson space. The relative \(U(1)\) in the stabilizer prevents an additional real symmetric complex-bilinear invariant. Homogeneity fixes its trace:

\[
\sigma^2\mathbb E\Delta V_4=4V_0.
\]

Consequently the one-boson compression is \((1+4/(16h))V_0\). This is an operator identity before coupling to fermions, so it remains valid for the correlated one-boson/one-fast-fermion vectors \(F_1J\chi\).

The normalized second copy \(J_1=\sqrt{r/(32h)}F_1J\) is isometric and orthogonal to \(J\). Parity makes the unwanted matrix entries zero, giving the exact compression

\[
V_0\,1+
\begin{pmatrix}
0&\sqrt{32h/r}\\
\sqrt{32h/r}&2r+7/(4r^2)
\end{pmatrix}
\]

tensored with the identity on the slow fermion space. The displayed lowest eigenvalue and gain bound in source equation (21) follow directly. The gain is at most \(\sqrt{32h/r}=O(N)\) at fixed \(r\) and fixed positive limiting block fractions. Thus division by \(N^2\) leaves \(7f(1-f)/r^2\). Allowing different slow fermion vectors in the two copies or rank-dependent additive coefficients does not change this minimum.

## Unitary derivative and scope

The one-particle Yukawa perturbation exchanges the slow zero eigenspace with the fast eigenspaces \(\pm r\). Therefore

\[
\operatorname{ad}_{F_0}^2F_1=r^2F_1,\qquad
S=-\frac{[F_0,F_1]}{2r^2},
\qquad
SJ=-\frac{F_1J}{2r}.
\]

The last identity equals the resolvent corrector. The three second-order expectation coefficients are \(+8h/r^2\) from \(F_0\), \(+8h/r^2\) from the boson kinetic derivative, and \(-32h/r^2\) from the Yukawa term. Their sum is \(-16h/r^2\).

Pointwise fermion multiplication by \(e^S\) is unitary and commutes with every scalar bosonic multiplication operator. In particular the quartic expectation has no exponential remainder. Bounds on the kinetic and fermionic remainders at finite dressing strength, and on the physical coordinate geometry, are separate from the derivative calculation reviewed here.

The source retains this distinction correctly. A negative frozen Schur coefficient is not a zero physical static potential, and the additive-span saturation is not an obstruction to a connected unitary dressing. No mathematical correction remains necessary.
