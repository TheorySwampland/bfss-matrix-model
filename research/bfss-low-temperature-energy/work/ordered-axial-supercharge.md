# Ordered axial supercharge

**Unreviewed draft, frozen at the requested pause.** This current-assignment draft was saved before the branch stopped. Its twenty-seven equations have not received a complete independent source review. The assertions below are provisional and are excluded from the completed result and canonical status. No continuation or new estimate is authorized by this record.

The full BFSS supercharge has an exact expression on the ordered two-block slice with \(Y_1=0\). Its cross momentum in the distinguished direction becomes the complete orbital covector, including the live block derivative. Removing the coordinate density produces a first-order drift which cancels the fermion-generator commutator. The resulting flat-measure operator contains an explicit symmetrized cubic fermion term. Its summed square is the actual reduced Hamiltonian on the compact core and on the corresponding Dirichlet form closure.

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the Hamiltonian normalization and regulator. The [operator audit](operator-audit.md#positivity) supplies the ambient traced supercharge identity. The [ordered oblique kinetic form](ordered-oblique-block-kinetic.md) supplies the exact coordinates and harmonic density. This note retains the full potential and fermion multiplication; it proves no new heat bound or uniform estimate for the cubic term.

## Convention

Let \(N=p+q\), \(p,q\ge1\). Write \(\mathfrak k\) for the block-diagonal traceless Hermitian color space and \(\mathfrak m\) for its real cross-block orthogonal complement. Choose a real Hilbert–Schmidt orthonormal Hermitian basis, with block indices \(b\in\mathfrak k\) and cross indices \(u,a\in\mathfrak m\). Thus

\[
\operatorname{Tr}(t^at^b)=\delta_{ab},
\qquad [t^a,t^b]=if^{abc}t^c,
\qquad
\{\psi_\beta^a,\psi_\gamma^b\}
=\delta_{ab}\delta_{\beta\gamma}.
\tag{1}
\]

All \(16(N^2-1)\) Majoranas remain present. The gamma matrices have the real symmetric convention in the problem, and \(\Gamma^{IJ}=\tfrac12[\Gamma^I,\Gamma^J]\). For the full configuration \(X\), define

\[
\mathcal F_{IJ}^a(X)
=-i\operatorname{Tr}(t^a[X_I,X_J])
=f^{abc}X_I^bX_J^c,
\qquad
W_\alpha(X)=\sqrt N
\sum_{I<J,a,\beta}
\mathcal F_{IJ}^a(X)\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a.
\tag{2}
\]

Every color index in \(W\) ranges over the full traceless color space. With \(P_I^a=-i\partial_{X_I^a}\), the ambient identity is

\[
Q_\alpha
=\frac1{\sqrt N}\sum_{I,a,\beta}
\Gamma^I_{\alpha\beta}\psi_\beta^aP_I^a+W_\alpha(X),
\qquad
\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha^2=H_N.
\tag{3}
\]

This is a compact-core form identity before Gauss projection. It can therefore be tensored with any finite external representation and restricted to the total gauge-invariant subspace.

Fix the gauge-generator convention

\[
G_{\rm bos}^a=f^{abc}X_I^bP_I^c,
\qquad
G_{\rm F}^a=-\frac i2f^{abc}
\sum_\beta\psi_\beta^b\psi_\beta^c,
\qquad
G_{\rm bos}^a+G_{\rm F}^a+G_{\rm ext}^a=0.
\tag{4}
\]

Here \(G_{\rm ext}^a\) is the Hermitian generator of the finite external coefficient representation. It commutes with every Majorana. For the physical singlet problem it is zero. Equation (4) fixes the sign of every orbital covector below.

## Ordered coordinate and body covector

Use the ordered slice

\[
X_1=B_1,\qquad X_j=B_j+Y_j\quad(2\le j\le9),
\qquad Y_1=0,
\qquad
e=B_1^+\,\cdot-\,\cdot\,B_1^-\ge rI>0.
\tag{5}
\]

The \(B_I\) lie in \(\mathfrak k\), and \(Y_j\in\mathfrak m\). An open strict spectral ordering, or any invariant open Dirichlet subdomain of it, is understood. No internal amplitude restriction or exclusion of internal eigenvalue collisions is imposed.

Identify the real anti-Hermitian cross basis with \(K_a=it^a\), and define the real maps

\[
L_IK=[K,B_I],
\qquad D K=(L_2K,\ldots,L_9K),
\qquad
(C_YK)_1=0,\quad (C_YK)_j=[K,Y_j].
\tag{6}
\]

In the fixed real cross bases, \(L_1\) is invertible. Put

\[
M=L_1^{-*}=(L_1^{-1})^{\mathsf T},
\qquad A=L_1^*L_1,
\qquad
\mathfrak p(B_1)=\det_{\mathbb C}e>0,
\qquad J=|\det_{\mathbb R}L_1|=\mathfrak p^2.
\tag{7}
\]

The body tangent map for block, cross, and coset variations \((H,Z,K)\) is

\[
(H,Z,K)\longmapsto
\bigl(H+C_YK,\ Z+DK,\ L_1K\bigr).
\tag{8}
\]

Its dual map sends the coordinate covector \((\xi,\zeta,\ell)\) to the ambient body covector

\[
\bigl(\xi,\zeta,M(\ell-C_Y^*\xi-D^*\zeta)\bigr).
\tag{9}
\]

This is the inverse triangular transpose, so it fixes the order of \(M\) and the two live differential terms.

To identify the quantum orbital covector, let \(\delta_a\) be differentiation along \(X\mapsto e^{\theta it^a}Xe^{-\theta it^a}\). Directly from (4),

\[
\delta_a=-f^{abc}X_I^b\partial_{X_I^c}
=-iG_{\rm bos}^a,
\qquad
-i\delta_a=-G_{\rm bos}^a
=G_{\rm F}^a+G_{\rm ext}^a=:\ell_a.
\tag{10}
\]

Thus \(\ell\) is the complete finite orbital charge, with its sign fixed rather than absorbed into a convention. A local coset section depends only on the coset coordinate. In the co-moving fermion frame, the Majoranas in the body formula are constant; its orbital derivative is precisely the \(G_{\rm F}\) term in (10). There is no additional fermion-frame connection under a \(B\) or \(Y\) derivative at fixed coset coordinate.

## Pullback before density removal

In the fixed slice coordinates write \(P_B=-i\partial_B\), \(P_Y=-i\partial_Y\), and define

\[
\begin{aligned}
Q_\alpha^{\rm flat}
&=\frac1{\sqrt N}\left(
\sum_{I,b\in\mathfrak k,\beta}
\Gamma^I_{\alpha\beta}\psi_\beta^bP_{B_I}^b
+
\sum_{j=2}^9\sum_{u\in\mathfrak m,\beta}
\Gamma^j_{\alpha\beta}\psi_\beta^uP_{Y_j}^u
\right)
+W_\alpha(B+Y),\\
c_{\alpha u}&=\sum_\beta\Gamma^1_{\alpha\beta}\psi_\beta^u.
\end{aligned}
\tag{11}
\]

The label “flat” means that the derivative part contains only the coordinate derivatives at fixed coset coordinate. It does not identify its square with a canonical sum of child and fast Hamiltonians.

Applying (9) to the ambient derivative in (3), on a reduced equivariant section in measure \(J\,dB\,dY\), gives

\[
Q_\alpha^{\rm pre}
=Q_\alpha^{\rm flat}
+\frac1{\sqrt N}\sum_u
c_{\alpha u}
\left[M\bigl(\ell-C_Y^*P_B-D^*P_Y\bigr)\right]_u.
\tag{12}
\]

All derivatives here act to the right. Formula (12) follows from the first-order chain rule, not from choosing a square root of the reduced kinetic form. It therefore retains the zeroth-order information in the co-moving fermion frame.

## Density and Clifford cancellation

Set \(f=\mathfrak p\,\phi\), where \(\phi\) is the section in weighted measure. The density transformation obeys

\[
\mathfrak p P_B\mathfrak p^{-1}
=P_B+i\nabla_B\log\mathfrak p,
\qquad
\partial_Y\mathfrak p=0,\qquad
C_Y^*\nabla_B\mathfrak p=0.
\tag{13}
\]

Only the \(B_1\) components of the gradient can be nonzero. The last identity follows from \((C_YK)_1=0\). Thus conjugating (12) adds only the drift

\[
\frac i{\sqrt N}
\sum_{b\in\mathfrak k,\beta}
\Gamma^1_{\alpha\beta}\psi_\beta^b
\partial_{B_1^b}\log\mathfrak p
\tag{14}
\]

to its displayed derivative expression.

There is an exact real determinant identity for that drift. In the bases fixed above,

\[
(L_1)_{ua}=-f^{abu}B_1^b,
\qquad
\sum_{u,a\in\mathfrak m}M_{ua}f^{abu}
=-\partial_{B_1^b}\log|\det_{\mathbb R}L_1|
=-2\partial_{B_1^b}\log\mathfrak p.
\tag{15}
\]

Indeed, \(\partial_b\log|\det L_1|=\operatorname{Tr}(L_1^{-1}\partial_bL_1)\) and \(\partial_b(L_1)_{ua}=-f^{abu}\). This proof uses no diagonalization and remains valid at every internal collision.

The finite Clifford relation gives

\[
[\psi_\beta^u,G_{\rm F}^a]
=i\sum_{b\in\mathfrak k}f^{abu}\psi_\beta^b
\quad(a,u\in\mathfrak m),
\qquad
\frac12\sum_{u,a}M_{ua}[c_{\alpha u},\ell_a]
=-i\sum_{b,\beta}
\Gamma^1_{\alpha\beta}\psi_\beta^b
\partial_{B_1^b}\log\mathfrak p.
\tag{16}
\]

The color restriction in the first identity follows from the block/cross bracket parity. The external generators contribute no commutator. Splitting \(c_{\alpha u}\ell_a\) into one half of its anticommutator and one half of its commutator shows that (16) cancels (14) exactly.

Consequently the flat-measure pullback of the full ambient supercharge is

\[
\boxed{
\begin{aligned}
\widetilde Q_\alpha
={}&Q_\alpha^{\rm flat}
-\frac1{\sqrt N}\sum_u c_{\alpha u}
\left[M(C_Y^*P_B+D^*P_Y)\right]_u\\
&+\frac1{2\sqrt N}
\sum_{u,a\in\mathfrak m}M_{ua}
\{c_{\alpha u},\ell_a\}.
\end{aligned}
}
\tag{17}
\]

The last term is a cubic fermion multiplication operator plus the finite external-charge term. It is not removed, bounded, or replaced by its expectation. Every coefficient is smooth on the ordered region.

## Exact square of the coordinate part

The derivative omission in \(Q^{\rm flat}\) has a definite Yukawa effect. Define the linear fermion multiplication

\[
F(X)=\frac i2
\sum_{a,b,c,I,\beta,\gamma}
f^{abc}X_I^c\Gamma^I_{\beta\gamma}
\psi_\beta^a\psi_\gamma^b.
\tag{18}
\]

At \(X=B+Y\), write

\[
F(B+Y)=F_{\rm s}(B)+F_{\rm f}(B)+F_Y,
\qquad
F_Y=F(Y),
\qquad
B_\perp=(0,B_2,\ldots,B_9).
\tag{19}
\]

Here \(F_{\rm s}\) uses both fermion colors in \(\mathfrak k\), and \(F_{\rm f}\) uses both in \(\mathfrak m\). In \(F_Y\), one fermion color is block and the other cross; both ordered color orientations are included.

Let \(T_B+T_Y\) be the kinetic energy of the coordinate derivatives in (11), and let \(V_{\rm full}=V(B+Y)\). Their separate kinetic and multiplication squares have the ambient coefficients. The only difference in the mixed calculation is the omitted ambient derivative

\[
K_\alpha^{\rm miss}
=\frac1{\sqrt N}
\sum_{a\in\mathfrak m,\gamma}
\Gamma^1_{\alpha\gamma}\psi_\gamma^aP_1^a,
\qquad
\partial_{X_1^a}W_\alpha
=\sqrt N\sum_{j\ge2,b,c,\beta}
f^{bac}X_j^c\Gamma^{1j}_{\alpha\beta}\psi_\beta^b.
\tag{20}
\]

The first-order coefficient in this missing anticommutator vanishes by the gamma trace, while \((\Gamma^1)^{\mathsf T}\Gamma^{1j}=\Gamma^j\). Its derivative contribution at the slice is therefore

\[
S_{\rm miss}
=i\sum_{j\ge2,a\in\mathfrak m,b,c,\gamma,\beta}
f^{abc}X_j^c\Gamma^j_{\gamma\beta}
\psi_\gamma^a\psi_\beta^b,
\qquad
\frac1{16}S_{\rm miss}
=\frac18F_{\rm f}(B_\perp)+\frac1{16}F_Y.
\tag{21}
\]

For a block coefficient \(X_j^c=B_j^c\), parity forces \(b\in\mathfrak m\), so the complete fast color sum remains. For a cross coefficient, parity forces \(b\in\mathfrak k\); the displayed sum is one of the two equal ordered color contributions to \(F_Y\). This proves both fractions.

It follows on the full flat coordinate core, before residual gauge projection, that

\[
\boxed{
\frac1{16}\sum_\alpha(Q_\alpha^{\rm flat})^2
=T_B+T_Y+V_{\rm full}
+F_{\rm s}+F_{\rm f}
+\frac{15}{16}F_Y-\frac18F_{\rm f}(B_\perp).
}
\tag{22}
\]

Equivalently, the right side is \(T_B+T_Y+V_{\rm full}+F(B+Y)-F_{\rm f}(B_\perp)/8-F_Y/16\). There is no slow Yukawa correction and no scalar correction. The terms beyond \(Q^{\rm flat}\) in (17) are indispensable to the actual reduced Hamiltonian.

## Symmetry and physical form

The coordinate derivative coefficients in the second term of (17) have zero flat divergence. The matrix \(M\) depends only on \(B_1\), the map \(C_Y\) has no \(B_1\) component and is independent of the remaining block coordinates, and \(D\) is independent of \(Y\). Explicitly,

\[
\sum_{I,b\in\mathfrak k}
\partial_{B_I^b}(MC_Y^*)_{u,Ib}=0,
\qquad
\sum_{j,v\in\mathfrak m}
\partial_{Y_j^v}(MD^*)_{u,jv}=0.
\tag{23}
\]

Thus the derivative term is formally symmetric in flat measure. The charge term is Hermitian by its anticommutator form. This independently checks the symmetry already implied by unitary pullback.

All contractions are equivariant under \(H=S(U(p)\times U(q))\). The operator therefore preserves the residual equivariant core and patches between coset sections. The scalar density is \(H\)-invariant, and its positive smooth inverse maps compact smooth cores bijectively. This includes supports meeting internal eigenvalue collisions.

Let \(U\) denote the coordinate, co-moving-frame, and density isometry on the chosen equivariant Dirichlet core. Then (17) and the ambient identity imply

\[
\widetilde Q_\alpha=UQ_\alpha U^{-1},
\qquad
q_{\rm phys}[f]
=\frac1{16}\sum_\alpha\|\widetilde Q_\alpha f\|^2
=q_{H_N}[U^{-1}f].
\tag{24}
\]

Expanding the actual physical form gives the equivalent core expression

\[
\begin{aligned}
q_{\rm phys}[f]
={}&\frac1{2N}\int
\left(
|P_Bf|^2+|P_Yf|^2+
\left|A^{-1/2}
(\ell f-C_Y^*P_Bf-D^*P_Yf)\right|^2
\right)\,dB\,dY\\
&+\int\langle f,(V_{\rm full}+F(B+Y))f\rangle\,dB\,dY.
\end{aligned}
\tag{25}
\]

The absence of a scalar Jacobian potential in (25) is the harmonic determinant result \(\Delta_B\mathfrak p=0\) proved in the kinetic source. The live derivative \(C_Y^*P_B\), complete angular charge, and full multiplication operators remain present.

For the domain statement, take the finite column of the sixteen operators on the compact equivariant core,

\[
\mathcal Q_{\min}f=(\widetilde Q_1f,\ldots,\widetilde Q_{16}f),
\qquad
q_{\rm D}[f]=\frac1{16}
\|\overline{\mathcal Q_{\min}}f\|^2.
\tag{26}
\]

Each component is symmetric on the dense core, so the finite column is closable. Its graph closure defines the nonnegative closed Dirichlet form. Since \(U\) maps the two cores and their graph norms isometrically, (24) extends to these closures. No essential self-adjointness of an individual supercharge on an arbitrary open domain is required or asserted.

Finally the regulator remains the original positive multiplication form:

\[
q_{{\rm D},m}[f]
=q_{\rm D}[f]
+\frac{Nm^2}{2}\int(|B|^2+|Y|^2)|f|^2\,dB\,dY.
\tag{27}
\]

It is added by form sum and is not generated by the massless supersquare.

## Scope

Equation (17) is the exact live axial pullback, with its orbital sign, scalar density drift, finite fermion charge, and external representation fixed explicitly. Equation (22) identifies the noncanonical Yukawa coefficients obtained if one keeps only the coordinate part. Equations (24)–(27) supply the corresponding positive physical Dirichlet form and unchanged scalar regulator.

The cubic fermion term and the mixed block derivative in (17) have not been estimated uniformly in rank or separation. The formula supplies no fast heat factorization, canonical child comparison, pressure bound, or conclusion about the prescribed thermal limits.
