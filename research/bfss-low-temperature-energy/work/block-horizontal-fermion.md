# Block horizontal fermion correction

The partially noncommuting branch of [block normal geometry](block-normal-geometry.md) has an exact internal Schur metric and a rank-uniform trace estimate for the associated Yukawa correction. The correction can be absorbed into a fast oscillator with an error of order \(N^2/r^2\), without the largest fast frequency. A second matrix inequality retains the full internal kinetic coefficient by paying the orbit covector norm. Neither algebraic statement identifies the remaining horizontal derivative with the canonical internal derivative.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [block geometry](block-normal-geometry.md), and [operator review](operator-review.md) fix the scope and normalization. An independent algebra audit checked the Schur identity, the stronger matrix inequality, the mixed supercharge formula, every constant in the trace estimate, and the separate variable-frame and curvature identities below.

The complete sixteen-equation argument subsequently passed the [durable generic block-horizontal audit](two-block-covariant-review.md#generic-block-horizontal-audit), including independent rederivations of the kinetic remainder and the precise physical scope.

## Shape identity

Fix a block decomposition and a block-diagonal background \(X=(X_I)_{I=1}^9\). Let \(\mathcal E\) be the real space of all block-diagonal traceless Hermitian nine-tuples, including relative block centers, and let \(\mathcal O\) be the space of cross-block anti-Hermitian matrices. Set

\[
L_XK=([K,X_I])_I,
\qquad
\Omega_{\mathrm g}^2=L_X^*L_X\ge r^2,
\qquad
U=L_X\Omega_{\mathrm g}^{-1}.
\tag{1}
\]

Thus \(U\) is an isometry from normalized orbit coordinates onto the orbit tangent. Let \(Y\) be a true normal vector, so \(Y\) is cross-block and \(\sum_I[X_I,Y_I]=0\). With the convention \(\langle S_Yv,w\rangle=\langle Y,\mathrm{II}(v,w)\rangle\), the shape operator on \(\mathcal E\oplus\mathcal O\) has the form

\[
S_Y=
\begin{pmatrix}0&\mathcal B\\\mathcal B^*&\mathcal C\end{pmatrix},
\qquad
\mathcal B=-P_{\mathcal E}C_Y\Omega_{\mathrm g}^{-1},
\qquad
C_YK=([K,Y_I])_I.
\tag{2}
\]

The zero block follows because straight block-diagonal variations have zero second fundamental form. Work on a pre-focal patch where \(\mathscr A=I-S_Y>0\). For arbitrary covectors \(h\in\mathcal E\), \(k\in\mathcal O\),

\[
\boxed{
\min_k\bigl\|\mathscr A^{-1}(h,k)\bigr\|^2
=\langle h,Gh\rangle,
\qquad G=(I+\mathcal B\mathcal B^*)^{-1}.
}
\tag{3}
\]

Indeed, writing \(v=\mathscr A^{-1}(h,k)\) leaves the constraint \([I,-\mathcal B]v=h\). Its minimum-norm solution is \(v=(Gh,-\mathcal B^*Gh)\), and the minimizing orbit covector is \(k=-(2I-\mathcal C)\mathcal B^*Gh\). In particular, the answer is independent of \(\mathcal C\).

For \(H\in\mathcal E\), put \(Z_H=\sum_I[Y_I,H_I]\). The exact current representation is

\[
\mathcal B^*H=\Omega_{\mathrm g}^{-1}Z_H,
\qquad
(\mathcal B\mathcal B^*H)_I
=P_{\mathcal E}[Y_I,\Omega_{\mathrm g}^{-2}Z_H],
\qquad
\langle H,\mathcal B\mathcal B^*H\rangle
=\|\Omega_{\mathrm g}^{-1}Z_H\|^2.
\tag{4}
\]

The projection in the middle expression is understood componentwise. Woodbury's identity gives

\[
I-G
=P_{\mathcal E}C_Y
\bigl(\Omega_{\mathrm g}^2+C_Y^*P_{\mathcal E}C_Y\bigr)^{-1}
C_Y^*P_{\mathcal E}.
\tag{5}
\]

The full color Casimir and enlargement from cross generators to all color generators imply

\[
\operatorname{Tr}(\mathcal B\mathcal B^*)
\le\frac1{r^2}\|P_{\mathcal E}C_Y\|_{\mathrm{HS}}^2
\le\frac{2N}{r^2}|Y|^2,
\qquad |Y|^2=\sum_I\|Y_I\|_{\mathrm{HS}}^2.
\tag{6}
\]

No upper bound on \(\Omega_{\mathrm g}\) enters this estimate.

## Full coefficient identity

There is also a stronger indefinite comparison:

\[
\boxed{\mathscr A^{-2}\succeq
\begin{pmatrix}I_{\mathcal E}&0\\0&-I_{\mathcal O}\end{pmatrix}.}
\tag{7}
\]

To prove it, set \(D=I-\mathcal C\) and \(\mathscr J=\operatorname{diag}(I,-I)\). Direct multiplication yields

\[
I-\mathscr A\mathscr J\mathscr A
=
\binom{\mathcal B}{\mathcal C}
(\mathcal B^*,\mathcal C)
+\begin{pmatrix}0&0\\0&2D-\mathcal B^*\mathcal B\end{pmatrix}.
\]

The Schur complement of \(\mathscr A>0\) gives \(D-\mathcal B^*\mathcal B>0\), so the right side is positive. Congruence by \(\mathscr A^{-1}\) proves (7). This works for any number of blocks, without \(\mathcal C=0\). Applied to the complete horizontal covector, it retains its \(\mathcal E\) component with coefficient one at the cost of its squared \(\mathcal O\) component. That orbit component includes the normal connection; it is not generally just a bounded fermionic gauge charge.

## Mixed supercharge identity

Let \(\mathfrak k=\mathfrak s(\bigoplus_s\mathfrak u(n_s))\) be the block color algebra, in a real Hilbert–Schmidt orthonormal Hermitian basis. Its central directions may be retained, with structure constants zero whenever a central color occurs. Write \(X_I=C_I+A_I\), with \(C_I\) block scalar and \(A_I\) block traceless, and set \(a_A=\max_I\|A_I\|_{\rm op}\). Use combined bosonic indices \(i=(I,a)\), \(j=(L,e)\), and the prescribed Clifford normalization \(\{\psi_\beta^a,\psi_\gamma^b\}=\delta^{ab}\delta_{\beta\gamma}\).

For a smooth real matrix \(R=(R_{ij})\), define symmetric first-order operators on the compact smooth core by

\[
c_{i\alpha}=\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad
K_{R,\alpha}=\frac1{2\sqrt N}\sum_{i,j}c_{i\alpha}\{R_{ij},p_j\},
\qquad
W_\alpha=\frac{\sqrt N}{2}
\sum_{J,K,b,c,d}f^{bcd}A_J^cA_K^d
\Gamma^{JK}_{\alpha\gamma}\psi_\gamma^b.
\tag{8}
\]

The spatial sum in \(W_\alpha\) is ordered. The traced mixed term is the multiplication operator

\[
\begin{aligned}
F_R&=\frac1{16}\sum_\alpha\{K_{R,\alpha},W_\alpha\}\\
&=-\frac i{16}
\sum_{I,a,L,e,K,b,d,\beta,\gamma}
R_{Ia,Le}(\Gamma^I\Gamma^{LK})_{\beta\gamma}
f^{bed}A_K^d\psi_\beta^a\psi_\gamma^b.
\end{aligned}
\tag{9}
\]

There are no derivatives of \(R\) in (9). Let \(P_{ij}=\{R_{ij},p_j\}\). Since \(P_{ij}\) commutes with the constant Clifford coefficient,

\[
\{c_{i\alpha}P_{ij},W_\alpha\}
=\{c_{i\alpha},W_\alpha\}P_{ij}
+c_{i\alpha}[P_{ij},W_\alpha].
\]

The first term vanishes after summing \(\alpha\), by \(\operatorname{tr}(\Gamma^I\Gamma^{JK})=0\). The second uses \([P_{ij},W_\alpha]=-2iR_{ij}\partial_jW_\alpha\) and

\[
\partial_{Le}W_\alpha
=\sqrt N\sum_{K,b,d}f^{bed}A_K^d
\Gamma^{LK}_{\alpha\gamma}\psi_\gamma^b.
\]

For \(R=I\), \(\sum_I\Gamma^I\Gamma^{IK}=8\Gamma^K\) gives exactly

\[
F_I=F=\frac i2f^{abd}A_K^d\Gamma^K_{\beta\gamma}
\psi_\beta^a\psi_\gamma^b,
\]

with the sign and normalization of the [operator review](operator-review.md#clifford-check).

## Trace estimate

For any two real coefficient matrices \(R,R'\), the pointwise operator bound is

\[
\boxed{\|F_R-F_{R'}\|\le72a_A\|R-R'\|_1.}
\tag{10}
\]

Here \(\|\cdot\|_1\) is the finite-dimensional nuclear norm on bosonic indices; the left side is the Clifford operator norm. Put \(E=R-R'\), viewed as a \(p\times p\) block matrix with \(p=9\), and define \((J_K)_{be}=f^{bed}A_K^d\). The adjoint action bound gives \(\|J_K\|_{\rm op}\le2a_A\). The coefficient matrix \(T\) in \(F_R-F_{R'}=-i\psi^TT\psi/16\) is

\[
T=\sum_{I,L,K\ne L}E_{IL}J_K^T\otimes\Gamma^I\Gamma^{LK}.
\]

Each displayed spin matrix is orthogonal and has nuclear norm \(16\). Hence

\[
\|T\|_1\le32(p-1)a_A\sum_{I,L}\|E_{IL}\|_1
\le32p(p-1)a_A\|E\|_1.
\tag{11}
\]

For the last inequality, a singular-value decomposition reduces the claim to \(E=uv^T\), where

\[
\sum_{I,L}\|u_Iv_L^T\|_1
=\Bigl(\sum_I\|u_I\|\Bigr)\Bigl(\sum_L\|v_L\|\Bigr)
\le p\|u\|\|v\|.
\]

The spin trace gives \(\operatorname{Tr}T=0\). Only \(T_{\rm as}=(T-T^T)/2\) contributes to the Clifford bilinear, and the prescribed CAR gives

\[
\left\|-\frac i{16}\psi^TT_{\rm as}\psi\right\|
=\frac1{32}\|T_{\rm as}\|_1
\le\frac1{32}\|T\|_1.
\]

This proves (10), including the coefficient \(p(p-1)=72\).

Choose the positive Schur coframe \(R=G^{1/2}=(I+\mathcal B\mathcal B^*)^{-1/2}\). The scalar inequality \(1-(1+t)^{-1/2}\le t/2\), followed by (6), gives

\[
\|I-R\|_1
\le\frac12\operatorname{Tr}(\mathcal B\mathcal B^*)
\le\frac{N}{r^2}|Y|^2.
\]

Consequently,

\[
\boxed{\|F_R-F\|\le\frac{72N a_A}{r^2}|Y|^2.}
\tag{12}
\]

The Hilbert–Schmidt radius in (12) is essential to the improvement over an estimate that replaces every fast coordinate by its operator-norm cutoff.

## Oscillator absorption

Let \(\Omega_{\rm f}\ge r_{\rm f}>0\) be a positive fast frequency matrix on a real fiber of dimension \(n_{\rm f}\), and define

\[
a=\nabla_Y+N\Omega_{\rm f}Y,
\qquad N_{\rm b}=\frac1{2N}\sum_j a_j^*a_j.
\]

The quadratic-form inequality

\[
|Y|^2
\le\frac{2}{N r_{\rm f}^2}N_{\rm b}
+\frac1N\operatorname{Tr}\Omega_{\rm f}^{-1}
\le\frac{2}{N r_{\rm f}^2}N_{\rm b}
+\frac{n_{\rm f}}{N r_{\rm f}}
\tag{13}
\]

follows from \(2N\Omega_{\rm f}Y=a+a^*\), \(\|v+w\|^2\le2\|v\|^2+2\|w\|^2\), and \([a_i,a_j^*]=2N(\Omega_{\rm f})_{ij}\). It holds for vector-valued functions as well. If the frequency depends on the block background, apply it on each fixed fast fiber and integrate.

Combining (12)–(13), in quadratic-form sense,

\[
\boxed{
|F_R-F|
\le\frac{144a_A}{r^2r_{\rm f}^2}N_{\rm b}
+\frac{72a_A n_{\rm f}}{r^2r_{\rm f}}.
}
\tag{14}
\]

For \(a_A\le\eta r\) and \(r_{\rm f}\ge c r\), the first coefficient is at most \(144\eta/(c^2r^3)\), and the scalar is at most \(72\eta n_{\rm f}/(cr^2)\). In the block normal fiber \(n_{\rm f}=8(N^2-\sum_s n_s^2)\), this scalar is bounded by \(576\eta N^2/(cr^2)\). No fast frequency ratio or fast ground-state projection is used.

## Variable frame identity

The absence of derivatives of \(R\) in (9) concerns the mixed term only. To identify the separate kinetic remainder, put

\[
\chi_{j\alpha}=\sum_iR_{ij}c_{i\alpha},
\qquad b_i=\sum_j\partial_jR_{ij},
\qquad d_\alpha=\sum_j\partial_j\chi_{j\alpha},
\qquad
\mathcal C_k^{\rm fr}
=\frac12\sum_{\alpha,j}[\chi_{j\alpha},\partial_j\chi_{k\alpha}],
\qquad G=R^TR.
\]

Here \(\mathcal C_k^{\rm fr}\) is skew-Hermitian. The exact canonical compact-core identity is

\[
\boxed{
\begin{aligned}
\frac1{16}\sum_\alpha K_{R,\alpha}^2
={}&-\frac1{2N}\partial_j(G_{jk}\partial_k)
-\frac1{32N}\sum_k\{\mathcal C_k^{\rm fr},\partial_k\}\\
&-\frac1{4N}\sum_{i,j}R_{ij}\partial_jb_i
-\frac1{8N}\sum_i b_i^2.
\end{aligned}
}
\tag{15}
\]

For completeness, write \(K_{R,\alpha}=-iL_\alpha/\sqrt N\), with \(L_\alpha=\chi_{j\alpha}\partial_j+d_\alpha/2\). The relations \(\{c_{i\alpha},c_{l\alpha}\}=\delta_{il}\) for each fixed \(\alpha\), followed by expansion, give

\[
\sum_\alpha L_\alpha^2
=8\partial_j(G_{jk}\partial_k)
+\mathcal C_k^{\rm fr}\partial_k
+\frac12\sum_\alpha\chi_{j\alpha}\partial_jd_\alpha
+\frac14\sum_\alpha d_\alpha^2.
\]

The last two expressions satisfy

\[
\sum_\alpha d_\alpha^2=8\sum_i b_i^2,
\qquad
\sum_{\alpha,j}\chi_{j\alpha}\partial_jd_\alpha
=8\sum_{i,j}R_{ij}\partial_jb_i+\sum_k\partial_k\mathcal C_k^{\rm fr}.
\]

The commutator sum \(\sum_{j,k}[\partial_k\chi_{j\alpha},\partial_j\chi_{k\alpha}]\) cancels under exchanging \(j,k\). Multiplication by \(-1/(16N)\) proves (15).

Normal-covariant derivatives create a separate issue even at \(R=I\). Suppose \(D_j\) are formally skew-adjoint unitary covariant derivatives which commute with the constant coefficients \(c_{i\alpha}\), and set \(\mathcal F_{jk}=[D_j,D_k]\). Then

\[
\boxed{
\frac1{16}\sum_\alpha
\left(-\frac i{\sqrt N}c_{j\alpha}D_j\right)^2
=-\frac1{2N}\sum_jD_j^2
-\frac1{64N}\sum_{\alpha,j,k}
[c_{j\alpha},c_{k\alpha}]\mathcal F_{jk}.
}
\tag{16}
\]

Split \(c_jc_k\) into its symmetric and antisymmetric parts and then antisymmetrize \(D_jD_k\); these two steps supply the two factors \(1/2\) in the curvature coefficient. If a moving fermion connection does not commute with \(c_i\), additional frame-commutator terms occur. In a normal tube, \(\mathcal F_{jk}\) can itself act as a first-order fast angular operator. No sign or smallness estimate for that operator is supplied by (16).

## Scope

Equations (12)–(14) control the induced Yukawa correction, but the coframe remainder (15) and the normal-connection issue (16) remain to be controlled before comparing the complete physical horizontal operator with an internal BFSS Hamiltonian. Similarly, (7) retains the internal component of the actual horizontal covector, not an already trivialized canonical internal momentum.

For at least three blocks, an off-block generator acting on an off-block normal vector can have a normal off-block component, so its orbit derivative contains a bosonic fast angular operator. Bounding that operator or matching the complete covariant supercharge square remains necessary for a physical multiblock heat comparison.

All differential identities above are compact-core identities. The pointwise algebraic estimates and the oscillator estimate extend by the corresponding local form closure wherever their displayed coefficients are bounded. No global branch selection, tube injectivity, collision cover, singlet heat upper bound, or ordered thermal limit is claimed here.
