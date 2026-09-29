# Gaussian fast quartic control

This note proves a rank-uniform quadratic-form bound for the quartic commutator potential on a small operator-norm cone in the full regular Cartan normal fiber. The bound applies to arbitrary vector-valued wavefunctions, including every fermion state. It uses the actual commutator polynomial, rather than its coarser fourth-power radius bound. This distinction removes one unwanted power of rank from the scalar error in the nonlinear fast-oscillator comparison.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The assertion is about a frozen normal fiber. It does not by itself compare the complete configuration-space kinetic metric or prove a global BFSS heat bound.

## Fiber and statement

Fix a regular commuting diagonal nine-tuple \(D\). For each positive root \(a<b\), let

\[
\Delta_{ab}=(D_{I,b}-D_{I,a})_{I=1}^9,
\qquad \omega_{ab}=|\Delta_{ab}|\ge r>0.
\]

Let \(\mathcal Y_D\) be the real normal space consisting of Hermitian nine-tuples with zero diagonal and \(\Delta_{ab}\cdot Y_{ab}=0\) for every root. It has sixteen real coordinates per positive root. All coordinates below are orthonormal for \(\sum_I\operatorname{Tr}Y_I^2\); thus each complex raw off-diagonal entry carries the usual factor of two in its squared norm. The positive operator \(\Omega\) acts by \(\omega_{ab}\) on that root's sixteen real normal coordinates.

Write \(d=N^2-1\), and define the nonnegative oscillator excitation operator

\[
\mathcal K_\Omega
=-\frac1{2N}\Delta_Y
+\frac N2\langle Y,\Omega^2Y\rangle
-\frac12\operatorname{Tr}_{\mathcal Y_D}\Omega.
\tag{1}
\]

This is an energy operator, not an unweighted occupation number. Its normalized scalar ground state \(g\) has density \(d\mu=g^2dY\), a Gaussian with covariance \((2N\Omega)^{-1}\) on \(\mathcal Y_D\). Set

\[
q(Y)^2=\sum_{I<J}\|[Y_I,Y_J]\|_{\rm HS}^2,
\qquad
\mathcal U_{\epsilon,r}
=\{Y\in\mathcal Y_D:\max_I\|Y_I\|_{\rm op}<\epsilon r\}.
\]

For every \(\epsilon>0\) and every finite-dimensional auxiliary Hilbert space, the following inequality holds on the Dirichlet form domain of \(\mathcal U_{\epsilon,r}\), extended by zero to the normal space:

\[
\boxed{
\frac N2\langle q(Y)^2\rangle_\psi
\le128\epsilon^2\langle\mathcal K_\Omega\rangle_\psi
+\frac{18d}{r^2}\|\psi\|^2.
}
\tag{2}
\]

The brackets are unnormalized quadratic forms. No upper bound on any ratio \(\omega_{ab}/\omega_{cd}\) is needed. The scalar term is \(O(N^2/r^2)\), with a numerical constant independent of the fiber, rank, and auxiliary dimension.

## Gaussian reference moment

Embed the normal Gaussian in the ambient real space of nine traceless Hermitian matrices. Its covariance \(C\) obeys

\[
0\le C\le c1,
\qquad c=\frac1{2Nr}.
\tag{3}
\]

For either real color coordinate of a root, its spatial covariance is

\[
\mathbb E_\mu Y_I^aY_J^a
=\frac{\delta_{IJ}-\widehat\Delta_{ab,I}\widehat\Delta_{ab,J}}
{2N\omega_{ab}}.
\tag{4}
\]

Different real root colors have zero covariance, and Cartan colors vanish identically. Thus \(\mathbb E_\mu[Y_I,Y_J]=0\): the only nonzero same-color contraction is multiplied by \(f^{aac}=0\). Spatial correlations within a root do not change this conclusion.

For fixed \(I<J\) and color \(c\), the real coefficient of \(-i[Y_I,Y_J]\) is the quadratic polynomial

\[
Q_{IJ,c}(Y)=\sum_{a,b}f^{abc}Y_I^aY_J^b
=\langle Y,M_{IJ,c}Y\rangle,
\]

where \(M_{IJ,c}\) is a real symmetric matrix with cross-spatial blocks \(f^{abc}/2\) and their transposes. The prescribed color normalization gives

\[
\operatorname{Tr}M_{IJ,c}^2
=\frac12\sum_{a,b}(f^{abc})^2=N.
\]

The centered Gaussian quadratic variance and (3) yield

\[
\mathbb E_\mu Q_{IJ,c}^2
=2\operatorname{Tr}(CM_{IJ,c}CM_{IJ,c})
\le2c^2\operatorname{Tr}M_{IJ,c}^2=2Nc^2.
\tag{5}
\]

For the inequality, use \(\|C^{1/2}MC^{1/2}\|_{\rm HS}\le c\|M\|_{\rm HS}\). It is valid even though the ambient covariance has a kernel. Summing the \(d\) color components and the 36 unordered spatial pairs proves

\[
\boxed{\mathbb E_\mu q^2\le\frac{18d}{Nr^2}.}
\tag{6}
\]

## Clipped Lipschitz extension

On the convex set \(\max_I\|Y_I\|_{\rm op}\le a\), the differential of the commutator tuple satisfies

\[
\begin{aligned}
\sum_{I<J}\|[\dot Y_I,Y_J]+[Y_I,\dot Y_J]\|_{\rm HS}^2
&\le8a^2\sum_{I<J}
(\|\dot Y_I\|_{\rm HS}^2+\|\dot Y_J\|_{\rm HS}^2)\\
&=64a^2\sum_I\|\dot Y_I\|_{\rm HS}^2.
\end{aligned}
\tag{7}
\]

The norm of that tuple, namely \(q\), is therefore \(8a\)-Lipschitz on the set, including its zero locus by the reverse triangle inequality.

Let \(f_a(x)=\max\{-a,\min\{a,x\}\}\), applied spectrally to each Hermitian matrix, and define

\[
\widetilde q(Y)=q(f_a(Y_1),\ldots,f_a(Y_9)),
\qquad a=\epsilon r.
\tag{8}
\]

Spectral clipping is the Hilbert–Schmidt orthogonal projection onto the closed Hermitian operator-norm ball, so it is nonexpansive. Combining it with (7) shows that \(\widetilde q\) is globally \(8\epsilon r\)-Lipschitz. It equals \(q\) on the cone.

There is also the pointwise contraction

\[
\widetilde q(Y)\le q(Y).
\tag{9}
\]

To verify it for each pair, diagonalize the first Hermitian matrix and use \(|f_a(x)-f_a(y)|\le|x-y|\) entrywise to obtain \(\|[f_a(A),B]\|_{\rm HS}\le\|[A,B]\|_{\rm HS}\). Apply the same argument to the second matrix. The clipping map need not preserve the normal constraint or tracelessness: it is used only to extend a scalar function from that constraint space. Equations (6) and (9) give

\[
\|\widetilde q\|_{L^2(\mu)}^2\le\frac{18d}{Nr^2}.
\tag{10}
\]

## Excitation controls transport

Take first a normalized smooth compactly supported vector \(\psi\) in the cone, and put \(f=\psi/g\). The exact oscillator ground-state transform gives

\[
\langle\mathcal K_\Omega\rangle_\psi
=\frac1{2N}\int\|\nabla f\|^2d\mu.
\tag{11}
\]

The scalar probability \(d\nu=\|f\|^2d\mu\) is the full spatial probability of this vector, with all auxiliary components summed. The weak derivative inequality \(|\nabla\|f\||\le\|\nabla f\|\) preserves the bound uniformly in the auxiliary dimension.

For a Gaussian of covariance at most \(c1\), logarithmic Sobolev and quadratic transport inequalities give

\[
D(\nu\Vert\mu)
\le2c\int\|\nabla f\|^2d\mu,
\qquad
W_2(\nu,\mu)^2\le2cD(\nu\Vert\mu).
\tag{12}
\]

The standard-covariance forms are stated in [Ledoux, Nourdin, and Peccati, *Stein's method, logarithmic Sobolev and transport inequalities*, equation (1.1) and the introductory Talagrand inequality](https://arxiv.org/pdf/1403.5855). A linear covariance change and the largest covariance eigenvalue give (12). The measure is nondegenerate on its own normal space; its degenerate ambient realization in (3) is irrelevant here. Approximation extends the inequalities from smooth positive densities to the density used above.

Using (3) and (11) in (12) proves

\[
\boxed{
W_2(\nu,\mu)^2
\le\frac{2}{Nr^2}\langle\mathcal K_\Omega\rangle_\psi.
}
\tag{13}
\]

This is a Gaussian reference argument on the fast fiber. It makes no positivity assumption about an interacting Euclidean BFSS path weight.

## Quartic form bound

For any coupling of \(\nu\) and \(\mu\), Minkowski's inequality and the global Lipschitz bound give

\[
\|\widetilde q\|_{L^2(\nu)}
\le\|\widetilde q\|_{L^2(\mu)}
+8\epsilon r\,W_2(\nu,\mu),
\]

where the optimal coupling, or a minimizing sequence, gives the displayed Wasserstein distance. Since \(\nu\) is supported in the cone, (10) and (13) imply

\[
\sqrt{\langle q^2\rangle_\psi}
\le\sqrt{\frac{18d}{Nr^2}}
+8\sqrt2\,\epsilon
\sqrt{\frac{\langle\mathcal K_\Omega\rangle_\psi}{N}}.
\tag{14}
\]

Apply \((x+y)^2\le2x^2+2y^2\), then multiply by \(N/2\). This proves (2) with exactly the constants 18 and 128.

Homogeneity gives the unnormalized version. The cone is bounded at every fixed rank. Smooth compactly supported approximation in its Dirichlet form domain, followed by lower semicontinuity of the oscillator form and continuity of its bounded quartic multiplication, extends the bound to that domain. The same estimate holds for mixed densities with finite oscillator excitation by summing a spectral decomposition. No restriction to a Gaussian trial family, a fast vacuum, or a low-occupation subspace is imposed.

## Use and scope

The bound controls the entire nonlinear commutator remainder by a small fixed fraction of the ordinary fast oscillator excitation and an error proportional to \(d/r^2\). It is suited to the exact divergence-free normal-fiber completion, where a coarse \(|Y|^4\) estimate instead creates an \(N^3/r^2\) scalar error. The cone parameter can be chosen as a numerical constant independently of rank and mass.

The remaining physical localization problem is distinct. A frozen-fiber estimate does not remove the slow variables, the normal-bundle connection, the exact Jacobian, singular commuting configurations, or gauge constraints from the complete thermal trace. Those terms require an additional form and trace argument.
