# Fixed core external heat

The actual positive projected external Hamiltonian has a uniform Dirichlet heat bound with radius dependence proportional to the external color dimension. The core coordinates remain fixed parameters, every original fermion can be retained, and the external color space need not be a Lie algebra. Positivity permits a short heat time that pays the projected Yukawa floor without an \(N^2\log N\) loss.

This is a fiber theorem. The full Hamiltonian also contains core derivatives, a core curvature shift depending on the external coordinates, and mixed core–external Yukawa terms. The fiber trace alone does not compare the heat of that joint operator with a product trace.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The positive projected identity and Yukawa norm are from [projected external supercharge](projected-external-supercharge.md). The Euclidean Dirichlet heat-volume estimate is the one used in [positive shell heat composition](positive-shell-heat-composition.md). The new result here is the actual uniform fiber trace, with its full fermionic multiplicity and temperature bookkeeping. It has not undergone independent review.

## Fixed external operator

Let

\[
\mathfrak{su}(N)=\mathfrak c\oplus\mathfrak e,
\qquad g=N^2-1,\qquad d=\dim\mathfrak e,
\tag{1}
\]

be a fixed orthogonal real color decomposition. Fix \(x\in\mathfrak c^9\), write \(X=x+y\), and let \(y\in\mathfrak e^9\). For \(D\ge0\), let \(\Omega_x\subset\mathfrak e^9\) be an open set satisfying

\[
|x+y|_{\rm HS}^2\le C_0ND^2
\quad\text{for }y\in\Omega_x.
\tag{2}
\]

In particular, \(\Omega_x\) is contained in the \(9d\)-dimensional ball of radius \(\sqrt{C_0N}D\). No regularity of its boundary beyond that needed for the usual Dirichlet form construction is required.

On the complete original fermion module \(\mathscr F_N\), of dimension \(2^{8g}\), define the Dirichlet operator

\[
\begin{aligned}
H_{\mathfrak e}^D(x)
={}&-\frac1{2N}\Delta_{y,\Omega_x}^D
+\frac N2\sum_{I<J}
\|P_{\mathfrak e}[x_I+y_I,x_J+y_J]_R\|_{\rm HS}^2\\
&+F_{\mathfrak e\mathfrak e}(x+y).
\end{aligned}
\tag{3}
\]

The bracket is \([A,B]_R=-i[A,B]\), and \(F_{\mathfrak e\mathfrak e}\) retains precisely the Yukawa terms whose two Majorana color endpoints belong to \(\mathfrak e\). The complementary coordinates still occur in every commutator and Yukawa coefficient.

The projected-supercharge identity gives

\[
\boxed{
H_{\mathfrak e}^D(x)
=\frac1{16}\sum_{\alpha=1}^{16}(Q_\alpha^{\mathfrak e})^2
\succeq0
}
\tag{4}
\]

in the quadratic-form sense. Here each \(Q_\alpha^{\mathfrak e}\) differentiates only the \(y\) coordinates and retains the same color projection on its potential Clifford output. On compactly supported smooth functions the identity is exact. The coefficients in (3) are bounded on the bounded fiber, so the form extends to \(H_0^1(\Omega_x;\mathscr F_N)\) and its Friedrichs operator remains nonnegative. No gauge restriction or bracket closure of \(\mathfrak e\) is needed.

## Trace theorem

Fix \(\beta_0>0\). There is a constant \(C=C(C_0,\beta_0)\) such that, uniformly in \(N\), the fixed color projection, \(x\), \(D\), \(\Omega_x\), and \(\beta\ge\beta_0\),

\[
\boxed{
\operatorname{Tr}_{L^2(\Omega_x)\otimes\mathscr F_N}
e^{-\beta H_{\mathfrak e}^D(x)}
\le\exp\!\left[CN^2+Cd\log(\mathrm e+D)\right].
}
\tag{5}
\]

The trace includes every original fermionic state and every external gauge charge. It is not a trace over a separately neutral external sector. The case \(d=0\) has no external differential coordinates and is immediate with the zero-dimensional convention; an empty fiber contributes zero. Assume \(d>0\) below.

The one-particle Yukawa coefficient has Hilbert–Schmidt norm squared \(32N|X|_{\rm HS}^2\). Its external compression has rank at most \(16d\). The trace-norm bound from the projected-supercharge note therefore gives

\[
\begin{aligned}
\|F_{\mathfrak e\mathfrak e}(X)\|
&\le4\sqrt{2Nd}\,|X|_{\rm HS}\\
&\le4\sqrt{2C_0}\,N\sqrt d\,D
=:M_d(D).
\end{aligned}
\tag{6}
\]

Choose a fixed \(0<b\le\min\{1,\beta_0\}\), and set

\[
\boxed{
\tau=\frac{b\sqrt d}{N(1+D)}.
}
\tag{7}
\]

Since \(d\le N^2-1\), one has \(0<\tau\le\beta\) and

\[
\tau M_d(D)\le4\sqrt{2C_0}\,b d.
\tag{8}
\]

First apply positivity (4) to the actual fiber operator. Then use the scalar lower bound from (3), keeping the full positive projected quartic until it is discarded in this step. Eigenvalue comparison yields

\[
\begin{aligned}
\operatorname{Tr}e^{-\beta H_{\mathfrak e}^D(x)}
&\le\operatorname{Tr}e^{-\tau H_{\mathfrak e}^D(x)}\\
&\le 2^{8g}e^{\tau M_d(D)}
\operatorname{Tr}_{L^2(\Omega_x)}
e^{\tau\Delta_{y,\Omega_x}^D/(2N)}.
\end{aligned}
\tag{9}
\]

The second line uses monotonicity of eigenvalues and traces under form comparison, not operator monotonicity of the exponential. Warming a scalarized operator with a negative floor is not needed.

## Dimension and radius cancellation

Put \(m=9d\). The Dirichlet heat kernel is bounded by the Euclidean free heat kernel. With (2), this gives

\[
\begin{aligned}
\operatorname{Tr}e^{\tau\Delta_{y,\Omega_x}^D/(2N)}
&\le
\left(\frac{N}{2\pi\tau}\right)^{m/2}
\frac{\pi^{m/2}(\sqrt{C_0N}D)^m}
{\Gamma(m/2+1)}\\
&\le
\left(\frac{\mathrm e C_0N^2D^2}{m\tau}\right)^{m/2}.
\end{aligned}
\tag{10}
\]

Here \(\Gamma(m/2+1)\ge(m/(2\mathrm e))^{m/2}\). Substituting (7), and enlarging a constant to cover all \(D\ge0\), gives

\[
\operatorname{Tr}e^{\tau\Delta_{y,\Omega_x}^D/(2N)}
\le
\left[
C_{C_0,b}(1+D)^3
\left(\frac{N^2}{d}\right)^{3/2}
\right]^{9d/2}.
\tag{11}
\]

Thus the more explicit estimate before the last simplification is

\[
\boxed{
\begin{aligned}
\log\operatorname{Tr}e^{-\beta H_{\mathfrak e}^D(x)}
\le{}&8g\log2+C_{C_0,b}d\\
&+\frac{27d}{2}\log(1+D)
+\frac{27d}{4}\log\frac{N^2}{d}.
\end{aligned}
}
\tag{12}
\]

Finally,

\[
d\log\frac{N^2}{d}\le\frac{N^2}{\mathrm e}
\quad(0<d\le N^2),
\tag{13}
\]

which proves (5). In particular, \(d\le C_1Nq\) and \(q\log(\mathrm e+D)\le C_2N\) imply a uniform \(e^{CN^2}\) bound. If the chosen external space also contains a macroscopic halo, its entire dimension must be used; the theorem does not replace that dimension by the rank of a smaller buffer.

## Fermion and auxiliary accounting

Because (3) is even and uses only external Majoranas, the fixed graded Clifford factorization gives

\[
\mathscr F_N\simeq\mathscr F_{\mathfrak c}
\widehat\otimes\mathscr F_{\mathfrak e},
\qquad
\dim\mathscr F_{\mathfrak c}=2^{8(g-d)},
\qquad
\dim\mathscr F_{\mathfrak e}=2^{8d},
\tag{14}
\]

and \(H_{\mathfrak e}^D(x)\) is the identity on \(\mathscr F_{\mathfrak c}\). Its trace on the external Clifford factor alone satisfies the same calculation with \(8g\log2\) in (12) replaced by \(8d\log2\). The full trace is exactly \(2^{8(g-d)}\) times that external-factor trace. A subsequent valid comparison that separately traces the core must count this multiplicity only once.

The bound is also independent of any auxiliary gauge-generator norm. For a compact group \(K\) preserving the fixed projection, the frozen parameter \(x\), and \(\Omega_x\), suppose its action commutes with \(H_{\mathfrak e}^D(x)\). Let \(\mathscr V\) be any unitary auxiliary representation, and let \(R\ge0\) have spectral projections commuting with the \(K\) action and finite \(\operatorname{Tr}_{\mathscr V}e^{-\beta R}\). Then

\[
\boxed{
\operatorname{Tr}_{(L^2(\Omega_x)\otimes\mathscr F_N\otimes\mathscr V)^K}
e^{-\beta(H_{\mathfrak e}^D(x)\otimes1+1\otimes R)}
\le
e^{CN^2+Cd\log(\mathrm e+D)}
\operatorname{Tr}_{\mathscr V}e^{-\beta R}.
}
\tag{15}
\]

Indeed, the Haar projection is reducing, its trace is at most the full tensor trace, and the latter factors. The auxiliary weight stays at the original \(\beta\). Finite-dimensional \(\mathscr V\) with \(R=0\) gives the factor \(\dim\mathscr V\). A fixed parameter generally leaves only a stabilizer symmetry; (15) does not impose an unsupported full \(SU(N)\) symmetry on that fiber.

If an added nonnegative scalar regulator has a known fiber lower floor \(m_x\), form comparison retains an additional factor \(e^{-\beta m_x}\) in (5) or (15). Its floor is paid at the original inverse temperature; no energy subtraction is used.

## Remaining full operator

For the important fixed split \(\mathfrak c=\mathfrak{su}(P_1\mathbb C^N)\), let

\[
W_I=P_1X_I(1-P_1)+(1-P_1)X_IP_1,
\qquad
C_{IJ}(y)=\operatorname{tf}_{P_1}
P_1[W_I,W_J]_RP_1.
\tag{16}
\]

The exact projected decomposition is

\[
\boxed{
H_N=H_{\mathfrak c}^{\rm sh}(y)
+H_{\mathfrak e}(x)+F_{\mathfrak c\mathfrak e}(W),
}
\tag{17}
\]

where both projected diagonal pieces are nonnegative, and

\[
H_{\mathfrak c}^{\rm sh}(y)
=T_{\mathfrak c}
+\frac N2\sum_{I<J}
\|[x_I,x_J]_R+C_{IJ}(y)\|_{\rm HS}^2
+F_{\mathfrak c\mathfrak c}(x).
\tag{18}
\]

Its core coefficient is one, but its curvature depends on the external coordinates. Replacing (18) by the intrinsic core Hamiltonian requires a genuine further estimate. The [low rank buffer curvature](low-rank-buffer-curvature.md) comparison supplies a radius-dependent scalar debt; its commuting compression example shows why that debt cannot simply be deleted.

The mixed Yukawa term in (17) is also separate from the controlled external floor (6). Its general full-module estimate is

\[
\|F_{\mathfrak c\mathfrak e}(W)\|
\le\|F_N(W)\|
\le8N\sum_I\operatorname{Tr}|W_I|.
\tag{19}
\]

If \(W_I=P_1B_IP_L+P_LB_IP_1\), \(\dim L=\ell\), and \(\|B_I\|_{\rm op}\le R_0\), this is at most \(144N\ell R_0\). Additional selected core–halo fields must remain in (19) or receive their own bound. None is included automatically in that estimate for the newly removed core rows.

Equations (5) and (15) control a frozen-core fiber of the positive external differential operator. They do not factor the heat of (17), move its core derivatives through an external fiber trace, or control a coordinate-dependent color projection. A full comparison must retain the mixed term, handle the shifted core heat, and justify any bracketing, connection, and localization step used to assemble the fibers. Those are the remaining operator requirements.
