# Homogeneous Moreau transport

A homogeneous Gaussian regularization preserves convexity and the exact Moreau transport composition law. Its Jacobian connection has a rank-uniform exterior cost proportional to \((\varepsilon^2w)^{-1}\). Thus one can make the field approximation and the kinetic connection integrable on the same exterior mass scale, while retaining an exact global slow–residual scaling identity.

The transport is smooth away from the origin and has finite kinetic form energy globally. The remaining balanced-transport supercharge defect is displayed at the end. No bound on that defect by the original energy is inferred from the connection estimate.

## Homogeneous smoothing

Use \(D=9(N^2-1)\), \(r=|X|\), and the convex scalar \(\Psi=2\Phi_1\) from [regularized commuting probe](regularized-commuting-probe.md). Its gradient \(B_0\) and almost-everywhere Hessian \(H_0\) satisfy

\[
\Phi\le\Psi\le\frac12|X|^2,
\qquad B_0=\nabla\Psi,
\qquad 0\le H_0\le2I.
\tag{1}
\]

For \(0<\varepsilon\le1\), put

\[
q=\frac{\varepsilon}{\sqrt D},\qquad
k=1+\varepsilon^2,
\qquad
F_\varepsilon(X)
=\frac1k\mathbb E_G\Psi((I+qG)X),
\tag{2}
\]

where the entries of the real \(D\times D\) matrix \(G\) are independent standard Gaussians. Equivalently,

\[
F_\varepsilon(X)
=\frac1k\mathbb E_Z\Psi(X+qrZ),
\tag{3}
\]

with \(Z\) a standard Gaussian vector. Formula (2), which averages linear pullbacks, proves convexity; applying convexity only to the variable-width expression (3) would not suffice.

The scalar is degree-two homogeneous, even, and invariant under the gauge and spatial actions. Since \(\mathbb E(I+qG)^{\mathsf T}(I+qG)=kI\), differentiation of (2) in the weak sense gives

\[
0\le D^2F_\varepsilon\le2I,
\qquad
\frac{\Phi(X)}k\le F_\varepsilon(X)\le\frac12r^2.
\tag{4}
\]

The lower scalar bound follows from Jensen and (1), and the upper one from the Gaussian second moment. Formula (3) makes \(F_\varepsilon\) smooth on \(r>0\). Its bounded Hessian and degree-two homogeneity extend it as a globally \(C^{1,1}\) convex function with gradient zero at the origin.

## Contracted third derivative

Let

\[
\sigma=qr,\qquad
\overline H=\mathbb E H_0(X+\sigma Z),\qquad
\overline b=\mathbb E B_0(X+\sigma Z),\qquad
\overline f=\mathbb E\Psi(X+\sigma Z),
\qquad \omega=X/r,
\qquad P=I-\omega\omega^{\mathsf T}.
\tag{5}
\]

The exact Hessian is

\[
\boxed{
kD^2F_\varepsilon
=P\overline H P+q^2\operatorname{Tr}(\overline H)P
+\omega d^{\mathsf T}+d\omega^{\mathsf T}
+a\omega\omega^{\mathsf T},
\qquad
d=\frac{P\overline b}{r},
\quad a=\frac{2\overline f}{r^2}.}
\tag{6}
\]

For a direct derivation, rotate coordinates so \(X=re_1\). The random vector \((I+qG)X\) then depends only on the first column of \(G\). Integrating the other columns in the Hessian of (2) gives, for \(i,j>1\),
\(k(D^2F_\varepsilon)_{ij}=\overline H_{ij}+q^2\delta_{ij}\operatorname{Tr}\overline H\).
Homogeneity gives \(H_0(Y)Y=B_0(Y)\), so the mixed and radial entries are \(\overline b_i/r\) and \(2\overline f/r^2\). This is (6).

The derivative of \(\overline H\) at the variable smoothing scale has a useful exact simplification. If the same convolution is first regarded as a function of independent variables \((X,\sigma)\), degree-zero homogeneity of \(H_0\) gives

\[
\sigma\partial_\sigma\overline H
=-X\cdot\nabla_X^{\rm fixed\ \sigma}\overline H.
\]

Consequently, for every fixed symmetric matrix \(M\), the third-derivative symmetry of \(\Psi\) and Gaussian differentiation imply

\[
\boxed{
\nabla_X\operatorname{Tr}(M\overline H)
=\frac P\sigma\mathbb E[H_0(X+\sigma Z)MZ],
\qquad
\left|\nabla_X\operatorname{Tr}(M\overline H)\right|
\le\frac{2D}{\varepsilon r}\|M\|.}
\tag{7}
\]

The radial variation of \(\sigma\) has become an orthogonal projection, rather than an additional Gaussian score. This prevents an extra dimension factor. Gaussian differentiation of the bounded Hessian justifies the formula distributionally and then classically after convolution.

Apply (7) to the first term of (6), with the frozen matrix \(PMP\). Derivatives of the two copies of \(P\) contribute at most \(C\|M\|/r\). For the trace term, use

\[
q^2|\operatorname{Tr}(MP)|\le\varepsilon^2\|M\|,
\qquad
\left|\nabla\operatorname{Tr}\overline H\right|
\le\frac{2D}{\varepsilon r}.
\]

Its remaining projector derivative also costs \(C\|M\|/r\). Finally,

\[
|d|+|a|\le C,
\qquad
\|Dd\|+|\nabla a|\le C/r.
\]

These follow from \(\|H_0\|\le2\), \(|B_0(Y)|\le|Y|\), \(\Psi(Y)\le|Y|^2/2\), and Gaussian second moments. For example,
\(D\overline b=\overline H+(\overline b/r-\overline H\omega)\omega^{\mathsf T}\), while
\(\nabla\overline f=\overline b+q^2r\operatorname{Tr}(\overline H)\omega\).
Thus the rank-two terms in (6) have the same stated bound. Combining these estimates proves

\[
\boxed{
|D^3F_\varepsilon(X):M|
\le C\frac{D}{\varepsilon r}\|M\|,
\qquad r>0.}
\tag{8}
\]

Here \((D^3F:M)_i=\sum_{j,k}(\partial_i\partial_j\partial_kF)M_{jk}\), and \(C\) is independent of rank. The estimate concerns this contracted tensor; a componentwise bound followed by an unrestricted trace estimate would be weaker.

## Moreau family and source error

For this fixed base scalar \(F=F_\varepsilon\), define

\[
F_\lambda(X)=\inf_Z\left\{F(Z)+\frac{|X-Z|^2}{2\lambda}\right\},
\quad q_\lambda=\nabla F_\lambda,
\quad B_\lambda=(1+\lambda)q_\lambda,
\quad r_\lambda=X-B_\lambda.
\tag{9}
\]

All these fields are homogeneous and equivariant. They are smooth on the punctured configuration space. If \(Z_\lambda\) is the proximal point, then

\[
q_\lambda=\nabla F(Z_\lambda),
\qquad X=Z_\lambda+\lambda q_\lambda.
\tag{10}
\]

For any degree-two convex \(F\le|X|^2/2\), its convex dual satisfies \(F^*(q)\ge|q|^2/2\). Euler's identity at (10) therefore gives \(q_\lambda\cdot Z_\lambda\ge|q_\lambda|^2\). Also

\[
F_\lambda(X)
=\sup_q\{X\cdot q-F^*(q)-\lambda|q|^2/2\}
\ge\sup_q\{X\cdot q-(1+\lambda)F^*(q)\}
=\frac{F(X)}{1+\lambda}.
\]

The same square expansion as in the original Moreau construction consequently proves

\[
\boxed{
|B_\lambda|^2\le X\cdot B_\lambda,
\quad |B_\lambda|\le|X|,
\quad |r_\lambda|^2\le|X|^2-2F(X)
\le d_{\mathcal M}(X)^2+\varepsilon^2|X|^2.}
\tag{11}
\]

Thus the complete-current source replacement has the previous nearest-distance error plus at most
\(C_I\varepsilon\langle w\rangle\le C_I\varepsilon\ell(s)/s\).
Choosing \(\varepsilon=s^\gamma\), \(\gamma>0\), keeps this additional error mass integrable. No minimum root separation is used.

## Exact transport law

For \(t\ge u>0\), set \(\alpha=t-u\) and

\[
S_{\lambda;t,u}(X)=uX+\alpha B_\lambda(X),
\qquad
\lambda'=\frac{(1+\lambda)t}{u}-1.
\tag{12}
\]

Then

\[
\boxed{
B_{\lambda'}(S_{\lambda;t,u}X)=tB_\lambda(X),
\qquad
r_{\lambda'}(S_{\lambda;t,u}X)=u r_\lambda(X).}
\tag{13}
\]

Indeed, writing \(X=Z+\lambda q\) with \(q=\nabla F(Z)\), the output is \(u(Z+\lambda' q)\). Homogeneity identifies its proximal point as \(uZ\) and its proximal gradient as \(uq\), which proves both identities. Therefore the exact inverse is

\[
\boxed{
S_{\lambda;t,u}^{-1}(X)
=\frac1t B_{\lambda'}(X)+\frac1u r_{\lambda'}(X).}
\tag{14}
\]

The parameter change is essential. This is not a claim that a single regularized projection is invariant under its own anisotropic transport. Unlike the singular nearest-point construction, (12) is globally one-to-one and onto, including the transition region in which \(B_\lambda\) need not commute.

## Connection bound after the envelope

Write \(Z=Z_\lambda(X)\), \(H=D^2F(Z)\), and \(K_\lambda=(I+\lambda H)^{-1}\). The transport derivative and determinant are exactly

\[
A=DS_{\lambda;t,u}
=u(I+\lambda'H)K_\lambda,
\qquad
\det A=u^D\frac{\det(I+\lambda'H)}{\det(I+\lambda H)}.
\tag{15}
\]

Hence, for \(b=\nabla_X\log\det A\),

\[
\begin{aligned}
b&=K_\lambda\,[D^3F(Z):M_*],\\
M_*&=\lambda'(I+\lambda'H)^{-1}
-\lambda(I+\lambda H)^{-1}\\
&=(\lambda'-\lambda)(I+\lambda'H)^{-1}(I+\lambda H)^{-1}.
\end{aligned}
\tag{16}
\]

The matrices in the final product commute since they are functions of the same Hessian. In particular \(0\le M_*\le(\lambda'-\lambda)I\). Since \(|X|\le(1+2\lambda)|Z|\), (8) gives

\[
\boxed{
|b(X)|
\le C\frac{\alpha(1+\lambda)(1+2\lambda)D}
{u\varepsilon|X|}.}
\tag{17}
\]

Fix \(\lambda=1\) from now on, and let \(K=u+2\alpha\), so \(uI\le A\le KI\). The exact forward and inverse half-density kinetic formulas are those in [smooth Moreau quantum transport](smooth-moreau-quantum-transport.md#physical-coordinate-unitary). For a normalized physical vector, they imply

\[
\boxed{
\begin{aligned}
\frac{q_T[U_S\psi]}{N^2}
&\le\frac{1+\eta}{u^2}\frac{q_T[\psi]}{N^2}
+C(1+\eta^{-1})\frac{\alpha^2}{u^4\varepsilon^2}
\left\langle\frac1w\right\rangle_\psi,\\
\frac{q_T[U_R\psi]}{N^2}
&\le(1+\eta)K^2\frac{q_T[\psi]}{N^2}
+C(1+\eta^{-1})\frac{\alpha^2K^2}{u^2\varepsilon^2}
\left\langle\frac1w\right\rangle_\psi.
\end{aligned}}
\tag{18}
\]

For the inverse estimate use \(|R(X)|\ge|X|/K\) when evaluating \(b(RX)\). The constants are independent of rank because \(D^2/N^4\le81\).

There is no kinetic-domain obstruction at the origin. On \(D\ge27\), the ordinary Hardy inequality gives

\[
\int\frac{|\psi|^2}{r^2}
\le\frac4{(D-2)^2}\int|\nabla\psi|^2.
\tag{19}
\]

It absorbs the inverse-square connection into the kinetic form with a rank-uniform finite coefficient at each \(\varepsilon>0\). Smooth functions supported away from the origin are dense in that form domain. Thus the punctured-space formulas extend to physical half-density unitaries on the full space, and unitary conjugation preserves von Neumann entropy. The Hardy argument establishes finite energy; it is not the small exterior-cost estimate.

On input support \(w\ge R^2\), the connection part in (18) is at most
\(C(1+\eta^{-1})\alpha^2/(\varepsilon^2R^2)\) when \(u,K\) range in fixed positive compact intervals. In a small transport step take \(\eta=\alpha\). With

\[
\varepsilon=s^\gamma,
\qquad R^2=s^{-\delta},
\qquad 0<2\gamma<\delta<1,
\tag{20}
\]

the connection cost per unit step is \(O(s^{\delta-2\gamma})\). It remains integrable after division by \(s\) for a logarithmic mass step. Equation (11) gives an integrable source error at the same scales, and the known interior source bound is integrable for \(\delta<1\). Applying an exterior localization to a Gibbs state still requires retaining its IMS term and branch entropy; the connection estimate does not omit either of those costs.

## Balanced supercharge defect

The exact composition law makes the remaining defect particularly explicit. Choose

\[
u=t^{-1/2},\qquad \alpha=t-u,
\qquad Y=R(X),\qquad B=B_1(Y),\qquad r_1=Y-B,
\qquad X=tB+ur_1.
\tag{21}
\]

For the original quadratic supercharge multiplication term \(L_\beta\), its polarization and \(tu^2=1\) give

\[
\boxed{
L_\beta(Y)
=uL_\beta(X)
+\alpha\,[u^2L_\beta(r_1)-u^{-1}L_\beta(B)].}
\tag{22}
\]

No commutativity is assumed in (22); its cross bilinear term cancels exactly. With \(c=(2N)^{-1/2}\), \(Q_\beta=c\gamma_\beta\cdot p+L_\beta\), and \(H_1=DB_1\), the coordinate unitary gives

\[
\boxed{
U_R^*Q_\beta U_R
=uQ_\beta+\alpha\mathscr D_\beta,
\quad
\mathscr D_\beta
=c\gamma_\beta\cdot H_1(Y)p
-\frac{ic}{2\alpha}\gamma_\beta\cdot b(Y)
+u^2L_\beta(r_1)-u^{-1}L_\beta(B).}
\tag{23}
\]

The first two terms together are symmetric. In fact the exact identity
\(\operatorname{div}_X H_1(RX)=b(RX)/\alpha\)
follows from Hessian symmetry and \(DR=A^{-1}\). All terms preserve the physical singlet space. For \(\alpha>0\), the physical square identity yields the conditional positive estimate

\[
\operatorname{Tr}(H_0U_R\rho U_R^*)
\le(1+\zeta)u^2\operatorname{Tr}(H_0\rho)
+(1+\zeta^{-1})\alpha^2
\frac1{16}\sum_\beta\|\mathscr D_\beta\|_\rho^2.
\tag{24}
\]

The connection component of \(\mathscr D\) is controlled by (17)–(20). Its multiplication component has the explicit positive bound

\[
\frac1{16}\sum_\beta
\left\|[u^2L_\beta(r_1)-u^{-1}L_\beta(B)]\psi\right\|^2
\le2u^4\langle V(r_1)\rangle_\psi
+2u^{-2}\langle V(B)\rangle_\psi,
\tag{25}
\]

using \(L_\beta(Z)^2=V(Z)\). The unresolved quantity is the full square in (24), including its cross terms with the tangent derivative. Bounding those derivative and multiplication pieces separately would restore the large zero-point kinetic and potential budgets. The exact balanced algebra isolates the required supersymmetric comparison; (24) is not such a comparison until that full square is bounded by the original energy and controlled defects.

The infinitesimal limit of \(\mathscr D\), as \(t\downarrow1\), is the slow operator in [balanced supercharge split](balanced-supercharge-split.md). That note obtains a positive comparison with explicit curvature and multiplication defects. [Weighted transport defect](weighted-transport-defect.md) controls all of its radius-weighted multiplication errors except the relative Clifford-curvature potential, in the original Gibbs state. These are statements about the infinitesimal split; they do not by themselves transfer its bound to the finite coefficient field \(H_1(RX)\) in (23).

## Pulled frame curvature

There is an exact cancellation available before estimating the finite transport defect separately. Let
\(\widetilde H(X)=H_1(RX)\), and define the row vector fields

\[
V_A=\sum_C\widetilde H_{AC}\partial_{X_C},
\qquad
W_A=u\partial_{X_A}+\alpha V_A
=\sum_C A_{AC}(RX)\partial_{X_C}.
\tag{26}
\]

The fields \(W_A\) are the pushforwards of the commuting Cartesian derivatives \(\partial_{Y_A}\). Consequently

\[
\boxed{
[W_A,W_B]=0,
\qquad
u\bigl(\partial_A\widetilde H_{BC}
-\partial_B\widetilde H_{AC}\bigr)
+\alpha[V_A,V_B]^C=0.}
\tag{27}
\]

The derivative here is with respect to the input coordinate \(X\). In general \(\widetilde H\) is not a Hessian in that coordinate, even though \(H_1\) is a Hessian in \(Y\). Thus its mixed curvature with the base Cartesian frame cancels its own frame curvature in the complete pulled kinetic square. A comparison that estimates \(\mathscr D^2\) alone may lose this exact cancellation. Equation (27) identifies a further possible route; it is not an estimate of the individual curvature term.
