# Commuting normal projection in Schatten four

For commuting background tuples, the Hilbert–Schmidt orthogonal normal projection has rank-independent Schatten \(4\) bounds, including the row and column tuple norms that control matrix quartic moments. These bounds hold at arbitrary background amplitude and spectral width. They do not assert an operator-norm bound or extend the proof to noncommuting backgrounds.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. All eighteen equations passed an [independent review](commuting-normal-schatten-four-review.md). The proof below is a finite-matrix argument: a sign-multiplier identity controls the fourth Schatten norm, and a spherical average constructs the required Riesz multipliers. No infinite-dimensional transference or unproved multiplier theorem is used.

## Statement and norm

Let \(A_1,\ldots,A_9\) be mutually commuting Hermitian \(n\times n\) matrices, and let \(B_1,\ldots,B_9\) be mutually commuting Hermitian \(q\times q\) matrices. On \(W=\operatorname{Mat}_{n\times q}(\mathbb C)\), with its unnormalized Hilbert–Schmidt inner product, set

\[
D_I Z=A_IZ-ZB_I,\qquad
D Z=(D_IZ)_{I=1}^9,\qquad
G=D^*D=\sum_{I=1}^9D_I^2,
\qquad
P=1-DG^{-1}D^*.
\tag{1}
\]

Assume \(G>0\). The Schatten norm is \(\|Z\|_4=\bigl[\operatorname{Tr}((Z^*Z)^2)\bigr]^{1/4}\). For a tuple \(Y=(Y_1,\ldots,Y_9)\), use

\[
\begin{aligned}
\|Y\|_{\ell^2(S_4)}
&=\left(\sum_I\|Y_I\|_4^2\right)^{1/2},\\
\|Y\|_{\mathrm C4}
&=\left[\operatorname{Tr}\!\left(\left(\sum_IY_I^*Y_I\right)^2\right)\right]^{1/4},\\
\|Y\|_{\mathrm R4}
&=\left[\operatorname{Tr}\!\left(\left(\sum_IY_IY_I^*\right)^2\right)\right]^{1/4}.
\end{aligned}
\tag{2}
\]

The column norm is the Schatten \(4\) norm of the vertical block matrix with entries \(Y_I\); the row norm is the Schatten \(4\) norm of the horizontal block matrix. The traces in their definitions run over \(\mathbb C^q\) and \(\mathbb C^n\), respectively. Put \(c_4=1+\sqrt2\) and \(\kappa_9=35/128\).

**Theorem.** For every such commuting background,

\[
\boxed{
\begin{aligned}
\|PY\|_{\ell^2(S_4)}
&\le(1+9c_4^2)\|Y\|_{\ell^2(S_4)}
=(28+18\sqrt2)\|Y\|_{\ell^2(S_4)},\\
\|PY\|_{\mathrm C4}
&\le C_{\mathrm{rc}}\|Y\|_{\mathrm C4},\\
\|PY\|_{\mathrm R4}
&\le C_{\mathrm{rc}}\|Y\|_{\mathrm R4},
\qquad
C_{\mathrm{rc}}=1+\frac{c_4^2}{\kappa_9^2}<79.
\end{aligned}
}
\tag{3}
\]

The constants are independent of \(n,q\), the amplitudes of \(A,B\), the width of their joint spectra, and the smallest eigenvalue of \(G\). They remain valid when each matrix entry is replaced by an arbitrary finite square matrix and the Schatten norms use the resulting product trace. This last assertion concerns Schatten \(4\) amplification, not complete boundedness in the operator norm.

## Ordered sign multiplier

For any finite real label list \(\lambda_1,\ldots,\lambda_M\), define

\[
\mathcal H(X)_{ab}
=\operatorname{sgn}(\lambda_a-\lambda_b)X_{ab},
\qquad
\mathcal E(X)_{ab}
=1_{\{\lambda_a=\lambda_b\}}X_{ab}.
\tag{4}
\]

Use \(\operatorname{sgn}(0)=0\). The map \(\mathcal E\) is the trace-preserving conditional expectation onto the equal-label diagonal blocks. The following identity includes every possible tie:

\[
\mathcal H(X)\mathcal H(Z)
=\mathcal H\!\left(\mathcal H(X)Z+X\mathcal H(Z)\right)
-XZ+\mathcal E(X)\mathcal E(Z).
\tag{5}
\]

Indeed, put \(s=\lambda_a-\lambda_b\) and \(t=\lambda_b-\lambda_c\). The scalar coefficient identity

\[
\operatorname{sgn}(s)\operatorname{sgn}(t)
=\operatorname{sgn}(s+t)
\bigl[\operatorname{sgn}(s)+\operatorname{sgn}(t)\bigr]
-1+1_{\{s=t=0\}}
\tag{6}
\]

holds when \(s,t\) have the same sign, opposite signs, or one or both vanish. Multiplying by \(X_{ab}Z_{bc}\) and summing over \(b\) proves (5), without commuting the matrix factors.

Since \(\mathcal H(X^*)=-\mathcal H(X)^*\), equation (5) with \(Z=X^*\) gives

\[
\begin{aligned}
\mathcal H(X)\mathcal H(X)^*
={}&XX^*-\mathcal E(X)\mathcal E(X)^*\\
&-\mathcal H\!\left(\mathcal H(X)X^*
-X\mathcal H(X)^*\right).
\end{aligned}
\tag{7}
\]

For the first line, put \(U=XX^*\) and \(V=\mathcal E(X)\mathcal E(X)^*\). The equal-label block decomposition shows directly that \(\mathcal E(U)\ge V\): their difference is the sum of the omitted positive products between distinct blocks. Also \(\mathcal E(V)=V\), so trace preservation gives

\[
\operatorname{Tr}(UV)
=\operatorname{Tr}(\mathcal E(U)V)
\ge\operatorname{Tr}(V^2),
\qquad
\|U-V\|_2^2
\le\operatorname{Tr}(U^2)
=\|X\|_4^4.
\tag{8}
\]

The argument does not assert \(U-V\ge0\). The map \(\mathcal H\) contracts \(S_2\), because its matrix-entry coefficients have absolute value at most one. Schatten Hölder here is just Hilbert–Schmidt Cauchy–Schwarz, \(\|LQ\|_2\le\|L\|_4\|Q\|_4\). Taking \(S_2\) norms in (7), and using (8), therefore gives

\[
\|\mathcal H(X)\|_4^2
\le\|X\|_4^2+
2\|\mathcal H(X)\|_4\|X\|_4,
\qquad
\boxed{\|\mathcal H(X)\|_4\le c_4\|X\|_4.}
\tag{9}
\]

For rectangular \(X\), with row labels \(\alpha_a\) and column labels \(\beta_b\), embed it as the upper-right block of a square matrix with label list \((\alpha,\beta)\). This embedding preserves the Schatten norm exactly, so

\[
\left\|
\bigl(\operatorname{sgn}(\alpha_a-\beta_b)X_{ab}\bigr)_{ab}
\right\|_4
\le c_4\|X\|_4.
\tag{10}
\]

Replacing entries by finite matrix blocks repeats the labels and leaves the proof unchanged. Equations (5)–(10) therefore hold at every finite Schatten amplification, including repeated labels within an amplification block.

## Commuting Riesz multiplier

Simultaneously diagonalize the \(A_I\), and separately simultaneously diagonalize the \(B_I\). Let \(x_a,y_b\in\mathbb R^9\) be their joint eigenvalue vectors. These changes of basis preserve all norms in (2). Put \(v_{ab}=x_a-y_b\). The assumption \(G>0\) means \(v_{ab}\ne0\) for every pair. Define

\[
(\mathcal R_I Z)_{ab}
=\frac{(v_{ab})_I}{|v_{ab}|}Z_{ab}.
\tag{11}
\]

Then \(\mathcal R_I=D_IG^{-1/2}\), and

\[
(PY)_I
=Y_I-\mathcal R_I\sum_J\mathcal R_JY_J.
\tag{12}
\]

Let \(\sigma\) be normalized rotation-invariant measure on the unit sphere \(S^8\). Rotation symmetry gives

\[
\int_{S^8}u\,\operatorname{sgn}(u\cdot v)\,d\sigma(u)
=\kappa_9\,\frac v{|v|},
\qquad
\kappa_9=\int_{S^8}|u_1|\,d\sigma(u)=\frac{35}{128}.
\tag{13}
\]

For completeness, the first-coordinate density is \((35/32)(1-s^2)^3\) on \([-1,1]\); integrating \(2(35/32)\int_0^1s(1-s^2)^3\,ds\) gives the stated value. The vector integral in (13) is parallel to \(v\), and its component along \(v/|v|\) is \(\kappa_9\).

For a fixed \(u\), let \(\mathcal H_u\) be the rectangular sign multiplier with row labels \(u\cdot x_a\) and column labels \(u\cdot y_b\). Equations (10) and (13) give

\[
\mathcal R_I Z
=\kappa_9^{-1}\int_{S^8}u_I\,\mathcal H_u(Z)\,d\sigma(u),
\qquad
\|\mathcal R_I Z\|_4\le c_4\|Z\|_4.
\tag{14}
\]

The second assertion uses \(\int|u_I|\,d\sigma=\kappa_9\), so there is no additional angular constant for an individual component.

If \(\mathcal R Z=(\mathcal R_IZ)_I\) and \(\delta Y=\sum_I\mathcal R_IY_I\), equation (14) yields

\[
\|\mathcal R Z\|_{\ell^2(S_4)}
\le3c_4\|Z\|_4,
\qquad
\|\delta Y\|_4
\le3c_4\|Y\|_{\ell^2(S_4)}.
\tag{15}
\]

Since \(P=1-\mathcal R\delta\), these two inequalities prove the first line of (3).

## Row and column bound

For a real unit vector \(u\in\mathbb R^9\), block-matrix multiplication gives

\[
\|(u_IZ)_I\|_{\mathrm C4}
=\|(u_IZ)_I\|_{\mathrm R4}
=\|Z\|_4,
\qquad
\left\|\sum_Iu_IY_I\right\|_4
\le\min\{\|Y\|_{\mathrm C4},\|Y\|_{\mathrm R4}\}.
\tag{16}
\]

For example, \((\sum_Iu_IY_I)^*(\sum_Iu_IY_I)\le\sum_IY_I^*Y_I\) proves the column inequality, and its adjoint version proves the row inequality. If \(0\le L\le Q\), then \(\operatorname{Tr}L^2\le\operatorname{Tr}Q^2\), since \(\operatorname{Tr}[(Q-L)(Q+L)]\ge0\). This justifies passage from those matrix inequalities to (16).

Using the angular representation (14) as a tuple-valued integral, (10) and (16) imply

\[
\begin{aligned}
\|\mathcal R Z\|_{\mathrm C4},
\ \|\mathcal R Z\|_{\mathrm R4}
&\le\frac{c_4}{\kappa_9}\|Z\|_4,\\
\|\delta Y\|_4
&\le\frac{c_4}{\kappa_9}
\min\{\|Y\|_{\mathrm C4},\|Y\|_{\mathrm R4}\}.
\end{aligned}
\tag{17}
\]

Indeed, the first line averages the tuple \((u_I\mathcal H_u Z)_I\). For the second line, interchange the finite sum and integral to write \(\delta Y=\kappa_9^{-1}\int\mathcal H_u(\sum_Iu_IY_I)\,d\sigma(u)\). No comparison between the two tuple norms is required. Combining (17) with (12) proves both remaining lines of (3).

As a concrete quartic consequence, define Hermitian off-diagonal matrices

\[
Z_I(Y)=
\begin{pmatrix}0&Y_I\\Y_I^*&0\end{pmatrix}.
\]

Then

\[
\begin{aligned}
\sum_{I,J}\operatorname{Tr}\bigl(Z_I(Y)^2Z_J(Y)^2\bigr)
&=\|Y\|_{\mathrm R4}^4+\|Y\|_{\mathrm C4}^4,\\
\sum_{I,J}\operatorname{Tr}\bigl(Z_I(PY)^2Z_J(PY)^2\bigr)
&\le C_{\mathrm{rc}}^4
\sum_{I,J}\operatorname{Tr}\bigl(Z_I(Y)^2Z_J(Y)^2\bigr).
\end{aligned}
\tag{18}
\]

Thus this particular fourth-moment control has no rank loss, even for broad commuting spectra.

## Scope

The projection in (1) is exactly the Hilbert–Schmidt orthogonal normal projection, and its norm on the Hilbert–Schmidt tuple space is one. The different constants in (3) concern different, explicitly defined fourth-power norms. Growth of its operator-tuple norm with rank does not contradict (3).

The argument uses simultaneous diagonalization within each background tuple. For noncommuting \(A_I\) or noncommuting \(B_I\), the multiplier formula (11) and scalar angular identity no longer represent \(D_IG^{-1/2}\). No noncommuting extension is proved here. Likewise, the result does not estimate derivatives of the projection in the background, construct a norm-preserving fermion or boson carrier, compare the physical heat trace, or establish an ordered thermal limit.

If desired, coincident joint eigenvalue vectors can be included by replacing \(G^{-1}\) with its Moore–Penrose inverse and assigning every \(\mathcal R_I\) the value zero on \(v_{ab}=0\). The same sign average vanishes there, and the proof then gives the same bounds for that explicitly modified projection.
