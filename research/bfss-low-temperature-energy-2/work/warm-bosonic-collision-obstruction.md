# Warm bosonic collision obstruction

The mixed nine-matrix/group integral produced by warming the whole physical trace has collision regions with a rank-quadratic power of the radius after the kinetic prefactor is restored. Its generic commuting-stratum codimension therefore cannot give a uniform bound of the form \(\exp(CN^2)y^{cN}\). The obstruction already comes from one rank-\((N-1)\) collided block and one separated color.

This is a lower bound on the proposed positive bosonic majorant. It does not refute an angular heat bound for the original fixed-temperature supersymmetric Hamiltonian. It identifies information lost by warming the internal block together with the exterior fast modes.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. All estimates below are elementary local coordinate and volume estimates. The scalar trace and coupling conventions are unchanged. No independent review has been commissioned.

## Mixed integral

Fix \(a,b,h>0\), with \(h<1/4\). Let

\[
d_N=N^2-1,\qquad r_N=N-1,\qquad \lambda\ge1,
\]

and define the normalized shell

\[
\mathcal S_{N,\lambda}
=\left\{Z\in\mathfrak{su}(N)_{\mathrm{Herm}}^9:
1-h\lambda^{-1/3}
<\frac{|Z|}{\sqrt{2N}}
<1+h\lambda^{-1/3}\right\}.
\tag{1}
\]

Use Hilbert–Schmidt Lebesgue measure on the matrix coordinates and Haar probability measure on \(SU(N)\). Consider

\[
\begin{aligned}
I_N(\lambda)
=\int_{\mathcal S_{N,\lambda}}dZ\int_{SU(N)}dg\,
\exp\bigg[
&-aN\lambda\sum_{I<J}\|[Z_I,Z_J]\|_{\mathrm{HS}}^2\\
&-bN\lambda\sum_I
\|Z_I-gZ_Ig^\dagger\|_{\mathrm{HS}}^2
\bigg].
\end{aligned}
\tag{2}
\]

Changing the two fixed positive coefficients does not affect the exponents below. A shell of fixed normalized thickness makes the lower bound only stronger.

For the warming scale \(\tau\asymp y^{-1}\) and the change \(X=yZ\), one has \(\lambda=y^3\). The coordinate Jacobian and scalar free heat prefactor together supply, up to rank-dependent constants independent of \(y\),

\[
y^{9d_N}\tau^{-9d_N/2}
\asymp \lambda^{9d_N/2}.
\tag{3}
\]

Thus the relevant positive majorant contains \(\lambda^{9d_N/2}I_N(\lambda)\). Additional factors depending on \(N\) but not \(\lambda\) cannot change its large-\(\lambda\) power at fixed rank.

## Collided block box

Put \(n=N-1\), and decompose the traceless Hermitian color space orthogonally as

\[
\mathfrak{su}(N)_{\mathrm{Herm}}
=\mathfrak{su}(n)_{\mathrm{Herm}}
\oplus\mathbb RT
\oplus\mathfrak m,
\qquad
T=\operatorname{diag}(n^{-1/2}I_n,-\sqrt n).
\tag{4}
\]

Here \(\dim\mathfrak m=2n\), \(\|T\|_{\mathrm{HS}}^2=N\), and \(T\) commutes with the embedded \(\mathfrak{su}(n)\). The elements of \(\mathfrak m\) are precisely the Hermitian off-diagonal \(n\)-by-one rectangles and their adjoints.

Choose \(u\) in a fixed small positive-area patch of \(S^8\) around \(e_1\), and write

\[
Z_I=\rho u_I T+Y_I+W_I,
\qquad
Y_I\in\mathfrak{su}(n)_{\mathrm{Herm}},
\quad W_I\in\mathfrak m.
\tag{5}
\]

Take \(\rho\) in an interval centered at \(\sqrt2\), of width \(c_h\lambda^{-1/3}\), and impose

\[
\|Y_I\|_{\mathrm{HS}}\le\varepsilon_0\lambda^{-1/4},
\qquad
\|W_I\|_{\mathrm{HS}}\le\varepsilon_0\lambda^{-1/2},
\tag{6}
\]

where \(c_h,\varepsilon_0>0\) are fixed sufficiently small numbers. Orthogonality gives

\[
|Z|^2=N\rho^2+\sum_I\|Y_I\|_{\mathrm{HS}}^2
+\sum_I\|W_I\|_{\mathrm{HS}}^2.
\tag{7}
\]

The last two sums are \(O(\lambda^{-1/2})\). Since \(\lambda^{-1/2}=o(\lambda^{-1/3})\), for all sufficiently large \(\lambda\) this entire box lies in the shell (1), after decreasing \(c_h\) if needed. Its center-coordinate volume is bounded below by a positive rank-dependent constant times \(\lambda^{-1/3}\): the eight angular center coordinates have fixed volume, while the radial coordinate has the specified shell thickness.

For the group variable, use the local coordinates

\[
g=k(A,\theta)e^{iB},
\qquad
k(A,\theta)=e^{iA}e^{i\theta T},
\tag{8}
\]

with \(A\in\mathfrak{su}(n)_{\mathrm{Herm}}\), \(B\in\mathfrak m\), and \(\theta\in\mathbb R\). The differential at zero is the direct-sum identification (4). Thus (8) is a local diffeomorphism, and its Haar density is bounded below by a positive constant on a sufficiently small fixed coordinate neighborhood.

Restrict

\[
\|A\|_{\mathrm{HS}}\le\varepsilon_0\lambda^{-1/4},
\qquad
\|B\|_{\mathrm{HS}}\le\varepsilon_0\lambda^{-1/2},
\qquad |\theta|\le\theta_0,
\tag{9}
\]

where \(\theta_0>0\) is fixed small enough to remain in that neighborhood. This uses all group directions: their dimensions are \(n^2-1\), \(2n\), and one.

## Bounded action

Let \(C_I=\rho u_IT\). All \(C_I\) commute, and every \(C_I\) commutes with every \(Y_J\). The terms in a matrix commutator therefore have orders

\[
\begin{array}{c|c}
\text{term}&\text{Hilbert--Schmidt size}\\ \hline
[Y_I,Y_J]&O_N(\lambda^{-1/2})\\
[C_I,W_J]&O_N(\lambda^{-1/2})\\
[Y_I,W_J]&O_N(\lambda^{-3/4})\\
[W_I,W_J]&O_N(\lambda^{-1})
\end{array}
\tag{10}
\]

by \(\|[U,V]\|_{\mathrm{HS}}\le2\|U\|_{\mathrm{op}}\|V\|_{\mathrm{HS}}\). Consequently

\[
\lambda\sum_{I<J}\|[Z_I,Z_J]\|_{\mathrm{HS}}^2\le C_N.
\tag{11}
\]

The group displacement has the same bound. The block-diagonal unitary \(k(A,\theta)\) commutes with \(C\). Its action on \(Y\) satisfies

\[
\|e^{iA}Y_Ie^{-iA}-Y_I\|_{\mathrm{HS}}
\le2\|A\|_{\mathrm{op}}\|Y_I\|_{\mathrm{HS}}
\le C_N\lambda^{-1/2}.
\tag{12}
\]

Its displacement of \(W_I\) is at most \(2\|W_I\|_{\mathrm{HS}}\). Finally, the integral commutator formula for unitary conjugation gives

\[
\|e^{iB}Z_Ie^{-iB}-Z_I\|_{\mathrm{HS}}
\le2\|B\|_{\mathrm{op}}\|Z_I\|_{\mathrm{HS}}
\le C_N\lambda^{-1/2}.
\tag{13}
\]

Combining the two unitary factors in (8) by the triangle inequality proves

\[
\lambda\sum_I\|Z_I-gZ_Ig^\dagger\|_{\mathrm{HS}}^2\le C_N.
\tag{14}
\]

Equations (12)–(14) use the product coordinates directly. There is no Baker–Campbell–Hausdorff truncation or unestimated mixed \(A,B\) term.

On this whole region, the integrand in (2) is therefore at least \(e^{-C_N'}>0\), uniformly as \(\lambda\to\infty\). No uniformity of this lower constant in \(N\) is needed for the conclusion below.

## Volume exponent

The integration dimensions and scale losses are

\[
\begin{array}{c|c|c}
\text{variable}&\text{dimension}&\text{volume power}\\ \hline
(Y_I)_{I=1}^9&9(n^2-1)&\lambda^{-9(n^2-1)/4}\\
(W_I)_{I=1}^9&18n&\lambda^{-9n}\\
A&n^2-1&\lambda^{-(n^2-1)/4}\\
B&2n&\lambda^{-n}\\
\rho&1&\lambda^{-1/3}\\
u,\theta&8+1&1
\end{array}
\tag{15}
\]

All coordinate Jacobians are bounded above and below by positive rank-dependent constants on the chosen patches. Combining (11), (14), and (15), there are \(c_N>0\) and \(\lambda_N<\infty\) such that

\[
\boxed{
I_N(\lambda)
\ge c_N\lambda^{-A_N-1/3},
\qquad \lambda\ge\lambda_N,
\qquad
A_N=\frac52[(N-1)^2-1]+10(N-1)
=\frac52N^2+5N-10.
}
\tag{16}
\]

The use of all nine cross-coordinate components in (6) is deliberately conservative. Allowing the longitudinal cross component to follow a gauge orbit can improve an \(O(N)\) part of the exponent, but is unnecessary for the rank-quadratic conclusion.

The generic commuting-stratum estimate under consideration would instead require

\[
I_N(\lambda)\le K_N
\lambda^{-\frac92(d_N-r_N)}
=K_N\lambda^{-\frac92(N^2-N)}
\tag{17}
\]

with a finite constant \(K_N\). For every \(N\ge4\),

\[
\frac92(N^2-N)-\left(A_N+\frac13\right)
=2N^2-\frac{19}{2}N+\frac{29}{3}>0.
\tag{18}
\]

Thus (16) contradicts (17) as \(\lambda\to\infty\) even at fixed rank. A finite power of \(\log\lambda\) multiplying (17) does not repair this power mismatch.

## Restored heat prefactor

Restoring (3) gives the explicit lower growth

\[
\boxed{
\lambda^{9d_N/2}I_N(\lambda)
\ge c_N\lambda^{\,2N^2-5N+31/6}
=c_N y^{\,6N^2-15N+31/2},
\qquad \lambda=y^3.
}
\tag{19}
\]

Consequently there are no constants \(C,c\), independent of rank and radius, for which this positive majorant is bounded by
\(\exp(CN^2)y^{cN}\) for all \(N\) and all sufficiently large \(y\).
Choose a fixed \(N\) large enough that the exponent in (19) exceeds \(cN\), and then send \(y\to\infty\). The possibly very small \(c_N\) and any fixed rank-dependent prefactors cannot prevent the contradiction.

This remains an obstruction in the existing shrinking orbit tubes. Suppose their angular radius is comparable to \(y^{-\alpha}\), with \(0<\alpha<3/4\), around the two-block commuting point used above. Restrict \(u\) to a cap of radius \(c y^{-\alpha}\) instead of a fixed patch. Its eight-dimensional volume costs \(y^{-8\alpha}\). The internal and cross angular perturbations have sizes \(O_N(y^{-3/4})\) and \(O_N(y^{-3/2})\), so for large \(y\) they remain inside that tube. The lower exponent in (19) becomes

\[
6N^2-15N+\frac{31}{2}-8\alpha,
\tag{20}
\]

which is still quadratic in rank. In particular the weak tube exponent \(1/17496\) does not exclude this collision box.

## Meaning of the ten-matrix region

Inside the large collided block, the nine internal matrices and the small group logarithm all have scale \(\lambda^{-1/4}\). Their leading action is the bosonic quartic action for ten Hermitian matrices. The volume exponent \(10(n^2-1)/4\) in (16) is exactly its homogeneous scaling. The center and off-block directions add only terms of order \(N\) to that exponent.

Finite-rank bosonic Yang–Mills integral convergence is established by [Austing–Wheater, *The Convergence of Yang-Mills Integrals*, hep-th/0101071](https://arxiv.org/abs/hep-th/0101071); ten matrices are within their convergent range for every \(SU(n)\), \(n\ge2\). That convergence theorem neither changes the local lower bound (16) nor supplies a rank-uniform constant for the different mixed integral (2).

The problem here is therefore not merely a missing convergence citation. The positive majorant itself retains the entropy of a large internal bosonic block at the warmed inverse temperature. An argument that preserves the internal Hamiltonian at the original inverse temperature, while warming only suitably separated fast variables, could still be viable. Such an argument requires a block-sensitive operator comparison; the generic stationary codimension of the whole warmed integral does not provide it.

Nothing in this note is a lower bound for the actual fixed-temperature physical heat trace. A divergent or excessively large upper majorant does not imply the corresponding behavior of the operator it bounds. The ordered BFSS thermal proposition remains unaffected by this scoped obstruction.
