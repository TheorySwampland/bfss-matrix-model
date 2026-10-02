# Noncentral gap and commuting transverse curl

An arbitrary positive first difference and eight mutually commuting Hermitian transverse differences satisfy the full frozen boson--fermion zero-point comparison. The first difference need not commute with any transverse difference. A determinant inequality proves the stronger scalar-inertia bound for the bosonic frequencies. The complete frozen heat bound retains all fast fermion modes and arbitrary finite orbital charge.

The [entry](../ENTRY.md) and [problem](../input/problem.md) fix the physical normalization. The [central-gap curl source](central-gap-curl-heat.md) proves a different class: a scalar first difference with arbitrary transverse commutators. The [ordered oblique kinetic source](ordered-oblique-block-kinetic.md) supplies the exact metric and momentum completion, and the [ordered scalar block energy](ordered-scalar-block-energy.md) supplies the quartic and fermion conventions. No live heat comparison follows solely from the frozen result here.

All twenty-eight equations and the complete charged form and heat argument passed the [independent review](noncentral-commuting-curl-heat-review.md).

## Hypothesis and quadratic form

Let \(\mathcal H\) be a complex Hilbert space of dimension \(h\). Assume

\[
D_1=e=e^*\ge rI>0,\qquad D_j=D_j^*\quad(2\le j\le9),
\qquad [D_i,D_j]=0\quad(2\le i,j\le9),
\]
\[
T=\sum_{j=2}^9D_j^2,\qquad S=e^2+T.
\tag{1}
\]

There is no hypothesis on \([e,D_j]\). The matrices and their amplitudes are otherwise arbitrary. For physical block sizes \(p,q\), set \(\mathcal H=\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), \(h=pq\), and \(D_I Z=B_I^+Z-ZB_I^-\), with the first blocks separated by a positive ordered gap.

Let \(D:\mathcal H\to\mathcal H^8\) be the column with components \(D_2,\ldots,D_9\), and let \(E=I_8\otimes e\). On \(Y=(Y_2,\ldots,Y_9)\), define the positive linear-curl matrix and the oblique metric by

\[
\langle Y,K_0Y\rangle
=\sum_{j=2}^9\|eY_j\|^2
+\sum_{2\le i<j\le9}\|D_iY_j-D_jY_i\|^2,
\qquad G=I+De^{-2}D^*.
\tag{2}
\]

Expanding the curl and using precisely the transverse mutual commutation gives

\[
(K_0)_{ij}=\delta_{ij}S-D_jD_i
=\delta_{ij}S-D_iD_j,\qquad
K_0=I_8\otimes S-DD^*,\qquad K_0D=E^2D.
\tag{3}
\]

For the last equality, the \(i\)th component is \(SD_i-D_iT=e^2D_i\), since \([D_i,T]=0\). It does not move \(e\) past \(D_i\).

The frequency operator, zero point, and uniform frequency gap are

\[
\Omega=(G^{1/2}K_0G^{1/2})^{1/2},\qquad
E_{\rm B}=\frac12\operatorname{Tr}_{\mathbb R}\Omega
=\operatorname{Tr}_{\mathcal H^8}\Omega,
\qquad \Omega\ge rI.
\tag{4}
\]

Indeed, (2) gives \(K_0\ge E^2\ge r^2I\), while \(G\ge I\). Hence \(G^{1/2}K_0G^{1/2}\ge r^2I\). The realification doubles each complex frequency. There are \(16h\) real bosonic modes; the physical coefficients \(1/(2N)\) and \(N/2\) cancel in their frequencies.

## Determinant identity

Fix \(z>0\), and put

\[
A=zI+T,\qquad R=zI+S=e^2+A,\qquad
U=\sum_{j=2}^9D_jR^{-1}D_j.
\tag{5}
\]

The identity \(D^*K_0=D^*E^2\), obtained by taking the adjoint of (3), gives

\[
zI+GK_0
=I_8\otimes R
+De^{-2}(D^*E^2-e^2D^*).
\tag{6}
\]

Apply the rectangular determinant identity to (6). The products have their displayed order. Since each \(D_j\) commutes with \(A\), one obtains

\[
\begin{aligned}
\det(zI+GK_0)
&=\det(R)^8
\det\left[I+e^{-2}(D^*E^2-e^2D^*)
(I_8\otimes R^{-1})D\right]\\
&=\det(R)^8\frac{\det(S-RU)}{\det(e^2)}.
\end{aligned}
\tag{7}
\]

In detail, the first part of the compressed product is
\(\sum_jD_je^2R^{-1}D_j=T-AU\), by \(e^2=R-A\) and \([D_j,A]=0\). The second part is \(e^2U\). Their difference is therefore \(T-RU\), proving the last line. Neither \(U\) nor \(R\) is assumed to commute with \(e\). The matrix \(GK_0\) is similar to the positive matrix \(G^{1/2}K_0G^{1/2}\), so its determinant in (7) is positive.

## Positive averaging

Define Hermitian operators

\[
L_0=\sqrt z\,A^{-1/2},\qquad
L_j=D_jA^{-1/2}\quad(2\le j\le9),\qquad
\Phi(Z)=L_0ZL_0+\sum_{j=2}^9L_jZL_j.
\tag{8}
\]

Hermiticity of each \(L_j\) uses \([D_j,A]=0\). Moreover,

\[
L_0^2+\sum_{j=2}^9L_j^2=I,
\qquad \Phi(I)=I,
\qquad \operatorname{Tr}\Phi(Z)=\operatorname{Tr}Z.
\tag{9}
\]

Thus \(\Phi\) is positive, unital, and trace preserving. The strict positive parameter \(z\) makes \(A\) invertible even if \(T\) has a kernel.

The matrix

\[
X=A^{1/2}R^{-1}A^{1/2}
\quad\hbox{satisfies}\quad 0<X<I,
\qquad \Phi(X)=zR^{-1}+U,
\]
\[
S-RU=R\bigl(I-\Phi(X)\bigr)=R\Phi(I-X).
\tag{10}
\]

The strict inequalities follow from \(R=e^2+A>A>0\). In particular \(\Phi(I-X)>0\), so the determinant on the right of (7) is also manifestly positive through (10).

For any positive unital trace-preserving map on a finite matrix space and any \(Z>0\),

\[
\log\det\Phi(Z)\ge\log\det Z.
\tag{11}
\]

An elementary proof suffices. Let \(\lambda_j,u_j\) be the eigenvalues and orthonormal eigenvectors of \(Z\), and let \(\mu_k,v_k\) be those of \(\Phi(Z)\). Define \(p_{kj}=\langle v_k,\Phi(|u_j\rangle\langle u_j|)v_k\rangle\). Positivity gives \(p_{kj}\ge0\), unitality gives each row sum one, and trace preservation gives each column sum one. Also \(\mu_k=\sum_jp_{kj}\lambda_j\). Apply scalar concavity of the logarithm to each row and sum to prove (11). This argument requires no commutation between \(Z\) and the operators defining \(\Phi\).

Applying (11) to \(Z=I-X\), and using the rectangular determinant identity once more, gives

\[
\det\Phi(I-X)\ge\det(I-X),\qquad
\det R\,\det(I-X)
=\det(R-A)=\det(e^2).
\tag{12}
\]

Combining (7), (10), and (12) proves the pointwise spectral determinant comparison

\[
\boxed{\quad
\det\bigl(zI+G^{1/2}K_0G^{1/2}\bigr)
\ge\det(zI+S)^8,
\qquad z>0.
\quad}
\tag{13}
\]

This bound allows arbitrary noncentral \(e\) and arbitrary transverse amplitudes. Mutual commutation of the transverse differences is used in both (3) and the Hermitian averaging construction (8)–(9).

## Frequency trace

For a positive finite matrix \(M\), the scalar integral applied to each eigenvalue gives

\[
\operatorname{Tr}\sqrt M
=\frac1\pi\int_0^\infty
\log\det\left(I+\frac{M}{t^2}\right)\,dt.
\tag{14}
\]

The integral is finite: its integrand is logarithmic at zero and \(O(t^{-2})\) at infinity. The scalar identity follows by differentiating with respect to a positive eigenvalue and integrating \(1/(t^2+\lambda)\), with value zero at \(\lambda=0\).

The dimensions on the two sides of (13) are equal after taking eight copies of \(S\). Divide their determinants by \(z^{8h}\), put \(z=t^2\), and integrate (14). The result is

\[
\boxed{\quad
E_{\rm B}\ge8\operatorname{Tr}\sqrt S.
\quad}
\tag{15}
\]

The same proof with \(m\) mutually commuting active transverse matrices gives the active bound \(E_{{\rm B},{\rm active}}\ge m\operatorname{Tr}\sqrt S\). Each of the \(8-m\) inactive components contributes \(\operatorname{Tr}\sqrt S\), so (15) still counts all eight transverse components. In particular, the one-direction case is included without discarding seven modes.

## Noncentral fermion comparison

Let \(\mathscr D=\sum_I\Gamma^I\otimes D_I\) be the oriented fast one-particle operator. Its anticommutator with the first gamma gives

\[
\{\Gamma^1\otimes I,\mathscr D\}=2I_{16}\otimes e,
\qquad |\mathscr D|\ge rI.
\tag{16}
\]

To verify the gap, take a normalized eigenvector \(\mathscr Dv=\lambda v\). The anticommutator identity implies \(\lambda\langle v,(\Gamma^1\otimes I)v\rangle=\langle v,(I\otimes e)v\rangle\ge r\). Since \(\|\Gamma^1\|=1\), this forces \(|\lambda|\ge r\). Replacing \(\mathscr D^2\) by \(e^2+T\) without its cross terms would be incorrect when \([e,D_j]\ne0\).

Those cross terms can instead be removed by a trace inequality. With \(J=\Gamma^1\otimes I\), transverse mutual commutation gives

\[
\mathscr D^2=I_{16}\otimes S
+\sum_{j=2}^9\Gamma^1\Gamma^j\otimes[e,D_j],
\qquad
\frac12\bigl(\mathscr D^2+J\mathscr D^2J\bigr)
=I_{16}\otimes S.
\tag{17}
\]

Trace concavity of the square root, applied to this average of two unitary conjugates, yields

\[
\operatorname{Tr}|\mathscr D|
\le16\operatorname{Tr}\sqrt S,
\qquad
\epsilon_{\rm f}=-\frac12\operatorname{Tr}|\mathscr D|,
\qquad E_{\rm B}+\epsilon_{\rm f}\ge0.
\tag{18}
\]

For a direct verification of the trace-concavity step, use \(\operatorname{Tr}\sqrt Q\le\tfrac12\operatorname{Tr}(QR^{-1}+R)\), obtained by expanding \(\|R^{-1/2}Q^{1/2}-R^{1/2}\|_{\rm HS}^2\). Apply it to each of the two positive matrices in (17), with common \(R=I_{16}\otimes\sqrt S\), and average. Thus (18) retains the complete noncentral Dirac operator.

There are \(16h\) complex fast fermion modes. On \(\mathcal F_{\rm f}=\Lambda(\mathbb C^{16}\otimes\mathcal H)\), the fast operator is unitarily equivalent, up to the fixed orientation convention, to \(F_{\rm f}=d\Gamma(\mathscr D)\). The spin trace makes \(\operatorname{Tr}\mathscr D=0\). Filling all negative modes therefore gives

\[
F_{\rm f}=\epsilon_{\rm f}+F_{\rm exc},\qquad F_{\rm exc}\ge0,
\qquad
\operatorname{Tr}_{\mathcal F_{\rm f}}e^{-\beta F_{\rm f}}
=e^{-\beta\epsilon_{\rm f}}
\prod_{k=1}^{16h}(1+e^{-\beta|\lambda_k|}),
\quad |\lambda_k|\ge r.
\tag{19}
\]

## Complete frozen charge

Freeze the background matrices in (1), and let the cross coordinate range over its full real space \(\mathbb R^{16h}\). Use the same letters for realifications of the coordinate matrices. Let \(\mathcal E=\mathcal A\otimes\mathcal F_{\rm f}\), with \(\mathcal A\) any finite-dimensional auxiliary space. Let \(\ell\) be any tuple of Hermitian matrices on \(\mathcal E\), one for each of the \(2h\) real orbital directions. Its entries can mix both coefficient factors and need not commute.

The frozen operator is defined by the confining oscillator form

\[
\begin{aligned}
q_{\rm fr}[f]={}&\frac1{2N}
\left(\|P_Yf\|^2+\|e^{-1}(\ell f-D^*P_Yf)\|^2\right)\\
&+\frac N2\|K_0^{1/2}Yf\|^2
+\langle f,(I_{\mathcal A}\otimes F_{\rm f})f\rangle.
\end{aligned}
\tag{20}
\]

Here \(N>0\) is the ambient coefficient. The matrices are constant in \(Y\), \(K_0>0\), and all coefficient shifts are finite. The usual oscillator form domain, with one square-integrable derivative and square-integrable linear coordinate multiplication, therefore gives a semibounded Friedrichs operator with compact resolvent. The compact smooth core is a form core.

Woodbury inversion and exact completion of the momentum square give

\[
G^{-1}=I-DS^{-1}D^*,\qquad
\Pi=P_Y-DS^{-1}\ell,\qquad
\mathcal B=G^{1/2}\Pi-iN\Omega G^{-1/2}Y,
\tag{21}
\]
\[
\boxed{
H_{\rm fr}
=\frac1{2N}\mathcal B^*\mathcal B
+\frac1{2N}\ell^*S^{-1}\ell
+(E_{\rm B}+\epsilon_{\rm f})I
+I_{\mathcal A}\otimes F_{\rm exc}\ge0.
}
\tag{22}
\]

The identity is first one of compact-core forms and then of their closures. It uses the exact coefficient \(e^{-2}\) in (20); replacing it by a scalar gap bound is unnecessary. In summing the annihilation squares, only \([\Pi_i,Y_j]=-i\delta_{ij}I\) enters. No commutator between two components of \(\Pi\), or between a charge component and \(F_{\rm f}\), is used. All four terms on the right of (22) are nonnegative by (18).

## Frozen heat

The scalar operator which retains the fermions only through their exact minimum is

\[
H_{\rm sc}=\frac1{2N}P_Y^*GP_Y
+\frac N2\langle Y,K_0Y\rangle+\epsilon_{\rm f}.
\qquad
\operatorname{Tr}e^{-\beta H_{\rm sc}}
\le(1-e^{-\beta r})^{-16h}.
\tag{23}
\]

Indeed its trace equals \(e^{-\beta(E_{\rm B}+\epsilon_{\rm f})}\prod_{j=1}^{16h}(1-e^{-\beta\omega_j})^{-1}\), with \(\omega_j\ge r\) by (4). This proves (23) without omitting any real cross mode.

The charged trace with the entire fast Fock space satisfies

\[
\boxed{\quad
\operatorname{Tr}e^{-\beta H_{\rm fr}}
\le(\dim\mathcal A)\coth(\beta r/2)^{16h},
\qquad \beta>0.
\quad}
\tag{24}
\]

To justify the charge-uniform step, let \(H_A\) be the covariant bosonic oscillator with momentum \(\Pi\), and let \(H_0\) be its scalar version with momentum \(P_Y\). The unitary connection has constant finite Hermitian coefficients. A constant real linear coordinate change makes its kinetic metric Euclidean. Each coordinate's covariant heat kernel is a scalar Gaussian times a unitary matrix, and Trotter subdivision with the scalar quadratic potential preserves norm domination. The positive diagonal matrix kernel consequently obeys

\[
0\le K_A(\beta;Y,Y)\le k_0(\beta;Y,Y)I_{\mathcal E}.
\tag{25}
\]

Its positivity follows from the half-time semigroup identity and self-adjointness. Thus the domination is valid even when distinct connection components do not commute.

Discard the positive constant matrix \(\ell^*S^{-1}\ell/(2N)\) by the min--max principle, apply Golden--Thompson to the remaining oscillator and the bounded finite fermion matrix, and then use (25). This gives

\[
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{\rm fr}}
&\le\operatorname{Tr}\left(e^{-\beta H_A}
e^{-\beta(I_{\mathcal A}\otimes F_{\rm f})}\right)\\
&\le(\dim\mathcal A)
\left(\operatorname{Tr}e^{-\beta H_0}\right)
\operatorname{Tr}_{\mathcal F_{\rm f}}e^{-\beta F_{\rm f}}\\
&=(\dim\mathcal A)e^{-\beta(E_{\rm B}+\epsilon_{\rm f})}
\frac{\prod_{k=1}^{16h}(1+e^{-\beta|\lambda_k|})}
{\prod_{j=1}^{16h}(1-e^{-\beta\omega_j})}.
\end{aligned}
\tag{26}
\]

All oscillator heat operators are trace class, and the fermion matrix is bounded. The Golden--Thompson passage is also justified by finite spectral compression of \(H_A\) and trace convergence against its oscillator heat bound, as detailed in the [central-gap review](central-gap-curl-heat-review.md#charged-heat-domination). Equations (4), (16), and (18) prove (24). No charge norm or Casimir occurs. For \(\ell=0\), the product in the last line of (26) is the exact full fast trace.

## Physical curvature and scope

For actual rectangular block differences, the transverse hypothesis in (1) is equivalent to commutation of the transverse matrices within each block. Indeed,

\[
[D_i,D_j]Z=[B_i^+,B_j^+]Z-Z[B_i^-,B_j^-]=0
\quad\hbox{for every rectangular }Z
\quad\Longrightarrow\quad
[B_i^+,B_j^+]=[B_i^-,B_j^-]=0.
\tag{27}
\]

To see the implication, if left multiplication by a square matrix agrees with right multiplication on every rectangular matrix, both square matrices are the same scalar times their respective identities. Applying this to the two block commutators, their individual zero traces force that scalar to vanish. The reverse implication is immediate.

On the axial slice \(Y_1=0\), terms with a first index have \([Y_1,Y_j]=0\), while terms with both indices transverse have \([B_i,B_j]=0\) by (27). Therefore the signed quadratic curvature pairing vanishes exactly, and the full quartic at these backgrounds is

\[
\mathcal R_{\rm curv}
=N\operatorname{Re}\sum_{I<J}
\langle[B_I,B_J],[Y_I,Y_J]\rangle=0,
\qquad
V(B+Y)=V_{\rm int}(B)+V_{\rm lin}(B,Y)+V_Y(Y),
\quad V_Y\ge0.
\tag{28}
\]

Consequently \(K_0\) here is the actual frozen quadratic Hessian on the axial slice. The internal potential can still contain arbitrary \([B_1,B_j]\); neither the determinant argument nor (28) sets those commutators to zero.

This is a theorem for a fixed background satisfying exact transverse commutation. That locus need not be an open block-coordinate domain. The actual moving kinetic term \(C_Y^*P_B\), cross-coordinate Yukawa mixing, and derivatives of the oscillator coefficients are not included in \(H_{\rm fr}\). The positive cross quartic in (28) does not supply control of these missing terms. No live child heat comparison, open cover by such backgrounds, or prescribed thermal limit is established here. For genuinely noncommuting transverse differences and noncentral \(e\), the general frozen zero-point comparison remains a separate problem.
