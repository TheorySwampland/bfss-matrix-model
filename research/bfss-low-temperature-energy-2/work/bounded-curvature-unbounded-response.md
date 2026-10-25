# Bounded curvature with unbounded directional response

The ordinary entropy of the directional inverse-gap remainder cannot be bounded from an absolute curvature remainder estimate, even after selecting the best maximal-spectrum core direction. A fixed \(4\times4\) family with fixed nonzero supported source has bounded original matrices, bounded curvature error, and identically zero displacement penalty, but its directional remainder diverges for **every** maximal-spectrum core direction.

This is an obstruction to separating the remainder from its structured model in [weighted directional remainder cover](weighted-directional-remainder-cover.md). It does not contradict that conditional covering theorem or the desired quotient entropy bound for the original tuple. In this example the actual tuple family is bounded and converges; only the two reconstructed summands diverge.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new explicit Hermitian calculation.

## Fixed source and actual tuple

Take \(n=4\), \(d\ge2\), and

\[
\mathbb C^4=Q\oplus W,\qquad
\dim Q=\dim W=2.
\tag{1}
\]

Let

\[
\sigma_x=
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\quad
\sigma_y=
\begin{pmatrix}0&-i\\i&0\end{pmatrix},
\quad
\sigma_z=
\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\tag{2}
\]

Write \(e_1,e_2\) for the standard basis of \(Q\) and \(u,v\) for that of \(W\). Fix \(a>0\) and vary \(0<\delta\le a\). Define the traceless Hermitian tuple

\[
\begin{aligned}
C_1(\delta)&=
\begin{pmatrix}
\delta\sigma_z&a e_1u^\dagger\\
aue_1^\dagger&a\sigma_z
\end{pmatrix},
&
C_2(\delta)&=
\begin{pmatrix}
\delta\sigma_x&a e_2u^\dagger\\
aue_2^\dagger&a\sigma_x
\end{pmatrix},\\
C_i(\delta)&=0&& (i>2).
\end{aligned}
\tag{3}
\]

The block-diagonal part of either nonzero matrix has operator norm at most \(a\); its incident off-diagonal part has norm \(a\). In particular, the convenient uniform estimate

\[
\boxed{\max_i\|C_i(\delta)\|_{\mathrm{op}}\le3a}
\tag{4}
\]

holds. The sharper bound \(2a\) would also suffice. Moreover, \(C(\delta)\) converges in operator norm as \(\delta\downarrow0\).

Use the Hermitian curvature convention \([A,B]_R=-i[A,B]\). Define a source independent of \(\delta\) by

\[
J_{12}=0_Q\oplus2a^2\sigma_y,
\qquad
J_{21}=-J_{12},
\qquad
J_{ij}=0\text{ otherwise},
\tag{5}
\]

and let

\[
R_{ij}(\delta)=[C_i(\delta),C_j(\delta)]_R-J_{ij}.
\tag{6}
\]

The source is nonzero, tracefree, and has exact common support \(W\) of rank two.

## Bounded residual calculation

The \(Q\)-corner of the ordinary commutator is

\[
\begin{aligned}
[C_1,C_2]_{QQ}
&=[\delta\sigma_z,\delta\sigma_x]
+a^2(e_1e_2^\dagger-e_2e_1^\dagger)\\
&=i(a^2+2\delta^2)\sigma_y.
\end{aligned}
\tag{7}
\]

Set

\[
c_\delta=a^2+2\delta^2.
\tag{8}
\]

The \(QW\)-corner is

\[
\begin{aligned}
T_\delta:=[C_1,C_2]_{QW}
&=\delta\sigma_z(ae_2u^\dagger)
+ae_1u^\dagger(a\sigma_x)\\
&\quad-\delta\sigma_x(ae_1u^\dagger)
-ae_2u^\dagger(a\sigma_z)\\
&=a^2e_1v^\dagger-a(2\delta+a)e_2u^\dagger.
\end{aligned}
\tag{9}
\]

The incident products in the \(WW\)-corner vanish because \(e_1^\dagger e_2=0\), so

\[
[C_1,C_2]_{WW}=[a\sigma_z,a\sigma_x]
=2ia^2\sigma_y.
\tag{10}
\]

Consequently

\[
\boxed{
R_{12}(\delta)=
\begin{pmatrix}
c_\delta\sigma_y&-iT_\delta\\
iT_\delta^\dagger&0
\end{pmatrix}.
}
\tag{11}
\]

The two rank-one terms in (9) are Hilbert–Schmidt orthogonal. The two-form norm therefore obeys the exact identity and uniform estimate

\[
\boxed{
\begin{aligned}
|R(\delta)|^2
&=\|R_{12}(\delta)\|_{\mathrm{HS}}^2\\
&=2c_\delta^2+
2a^2\bigl[a^2+(2\delta+a)^2\bigr]\\
&\le38a^4
\qquad(0<\delta\le a).
\end{aligned}
}
\tag{12}
\]

No source coefficient or residual norm diverges as the core gap closes.

## Every maximal core direction

For any unit \(t\in S^{d-1}\), set

\[
\rho=\sqrt{t_1^2+t_2^2},
\qquad
X_t=\sum_i t_iQC_iQ
=\delta(t_1\sigma_z+t_2\sigma_x).
\tag{13}
\]

The largest possible number of distinct core eigenvalues is two. A direction achieves this maximum exactly when \(\rho>0\). For such a direction, define

\[
N_t=\frac{t_1\sigma_z+t_2\sigma_x}{\rho},
\qquad
N_t^2=I,
\qquad
N_t\sigma_y=-\sigma_yN_t.
\tag{14}
\]

Then \(X_t=\delta\rho N_t\) has distinct eigenvalues \(\pm\delta\rho\). Its spectral blocks are one-dimensional, so the scalar-compression condition used in the directional reconstruction is automatic.

The contracted \(Q\)-corner residual has only two nonzero components:

\[
R_{t1}^{Q}=-t_2c_\delta\sigma_y,
\qquad
R_{t2}^{Q}=t_1c_\delta\sigma_y.
\tag{15}
\]

By (14), \(\sigma_y\) is entirely off-diagonal in the spectral decomposition of \(X_t\). Thus none of (15) is discarded as a within-eigenspace term.

Define \(E_i\) by the directional prescription

\[
P_\alpha E_iP_\beta
=\frac{iP_\alpha R_{ti}^{Q}P_\beta}
{\lambda_\alpha-\lambda_\beta}
\quad(\alpha\ne\beta),
\qquad
P_\alpha E_iP_\alpha=0.
\tag{16}
\]

If \(R_{ti}^{Q}=q_i\sigma_y\), its explicit solution is

\[
E_i=\frac{iq_i}{2\delta\rho}N_t\sigma_y,
\qquad
q_1=-t_2c_\delta,\quad
q_2=t_1c_\delta.
\tag{17}
\]

Indeed, \(iN_t\sigma_y\) is Hermitian, is off-diagonal for \(N_t\), has operator norm one, and satisfies

\[
[\delta\rho N_t,E_i]=iq_i\sigma_y.
\tag{18}
\]

Since its squared Hilbert–Schmidt norm is two, (17) gives

\[
\boxed{
\begin{aligned}
\sum_i\|E_i\|_{\mathrm{HS}}^2
&=\frac{c_\delta^2}{2\delta^2},\\
\max_i\|E_i\|_{\mathrm{op}}
&=\frac{c_\delta}{2\delta}
\frac{\max\{|t_1|,|t_2|\}}{\rho}
\ge\frac{c_\delta}{2\sqrt2\,\delta}.
\end{aligned}
}
\tag{19}
\]

Both conclusions are uniform over every maximal-spectrum direction, including directions with arbitrarily small positive \(\rho\). They are also unchanged by the core unitary diagonalizer. For fixed \(a>0\), the last member of (19) tends to infinity as \(\delta\downarrow0\).

## Consequence for ordinary noise entropy

Allow an arbitrary rule that chooses, separately for each \(\delta\), one maximal-spectrum core direction and one diagonalizing core basis. Equation (19) implies that the resulting set of remainders is unbounded in ordinary tuple operator norm. Therefore, for every fixed finite mesh \(\epsilon>0\), it has no finite ordinary \(\epsilon\)-net:

\[
\boxed{
\mathcal N\bigl(\{E(\delta):0<\delta\le a\},
\|\cdot\|_{\mathrm{op},\infty},\epsilon\bigr)=\infty.
}
\tag{20}
\]

A finite union of finite-radius balls is bounded, which proves (20) without a volume argument. Taking a gauge quotient of the remainder alone cannot remove this norm divergence either.

The same family violates a uniform dyadic rank-profile bound. For any fixed threshold \(\tau>0\), at least one residual component has an eigenvalue of magnitude at least \(c_\delta/(2\sqrt2\,\delta)\), so its dyadic band index tends to infinity. Hence

\[
J_\tau(E(\delta))\longrightarrow\infty.
\tag{21}
\]

In contrast, the original family \(C(\delta)\) is bounded and convergent. For its directional decomposition
\(C=M+(E\oplus0)\), the triangle inequality gives

\[
\|M\|_{\mathrm{op},\infty}
\ge\|E\|_{\mathrm{op},\infty}
-\|C\|_{\mathrm{op},\infty},
\tag{22}
\]

so the model diverges as well, with cancellation between the two summands. Counting the noise independently loses this cancellation.

## Compatibility with zero penalty

Fix any positive prescribed constants \(D,A,L\). Choose \(a>0\) so small that

\[
3a\le D,\qquad
3a\le2L,\qquad
\sqrt{38}\,a^2\le2A.
\tag{23}
\]

Then the entire family has the original operator radius \(D\), and, because \(n=4\),

\[
|R(\delta)|\le A\sqrt n.
\tag{24}
\]

For the displacement penalty

\[
\mathcal P_{\tau,L}(C)
=\inf_{\|Y\|_{\mathrm{op},\infty}\le L}
\langle C/2+Y,\,
\Omega_C\tanh(\tau\Omega_C/2)(C/2+Y)\rangle,
\tag{25}
\]

Here \(\Omega_C=(\mathcal L_C^\dagger\mathcal L_C)^{1/2}\), with \((\mathcal L_CY)_{ij}=[C_i,Y_j]_R+[Y_i,C_j]_R\), as in [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md). Take \(Y=-C/2\). It is traceless Hermitian and admissible by (4), (23), and makes the vector in the quadratic form zero. Positivity therefore yields

\[
\boxed{\mathcal P_{\tau,L}(C(\delta))=0
\quad\text{for every }\tau>0,\ 0<\delta\le a.}
\tag{26}
\]

Thus a small or even zero penalty does not imply bounded ordinary entropy for this specific inverse-gap remainder at the fixed supported source.

## Boundary

The source (5), the support \(W\), and the ambient size remain fixed throughout. The obstruction is not a union over badly chosen maximal directions: (19) holds for every one of them. It applies to the directional response construction at this fixed support and source.

It does not exclude changing the correction, changing the supported source or support, or using a different decomposition altogether. It also does not exclude an estimate that keeps the model and remainder correlated in the original matrix variables. The desired quotient entropy concerns \(C\), whose family here is compact after including \(\delta=0\), and is not contradicted by (20).
