# Convex tube quartic tilt

A positive quartic tilt remains uniformly controlled on an operator-norm tube whose width is small relative to the Gaussian restoring scale. The logarithmic integral has cost proportional to the transverse rank defect, including at an unbalanced split. The estimate uses convexity of the tilted probability density and matrix operator-norm concentration; a generic fourth moment in the full transverse dimension would give the wrong rank dependence.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The quartic normalization and rank notation follow [cross-block nonlinear rank budget](cross-block-nonlinear-rank-budget.md). The only external inequality used is the convex-domain Brascamp–Lieb variance inequality, in Proposition 2.1 of [Bobkov–Ledoux, *From Brunn–Minkowski to Brascamp–Lieb and to logarithmic Sobolev inequalities*, GAFA 10 (2000), 1028–1052](https://www.math.univ-toulouse.fr/~ledoux/BrunnMinkowski.pdf), p. 1031. That proposition explicitly permits a convex open support. The argument below derives the required moment and integral bounds from it. The deduction has not undergone independent review.

## Gaussian and tube

Consider a rank-\(n\) block at ambient coupling \(N\ge n\), split into ranks \(n_1,\ldots,n_k\). Let

\[
\Delta=n^2-\sum_i n_i^2>0,
\qquad D=8\Delta.
\tag{1}
\]

Let \(\mathcal E\) be its real \(D\)-dimensional linear normal plane, with the metric induced by

\[
|Y|^2=\sum_{I=1}^9\|Y_I\|_{\mathrm{HS}}^2.
\]

All \(Y_I\) are Hermitian \(n\times n\) matrices and have zero diagonal blocks. The usual scalar-center perpendicular normal plane has exactly this dimension. Let \(\gamma\) be a centered nondegenerate Gaussian probability measure on \(\mathcal E\), with precision matrix \(A\) satisfying

\[
A\succeq2NgI,
\qquad g>0.
\tag{2}
\]

Equivalently, its covariance is at most \((2Ng)^{-1}I\). No upper bound on the precision or on the ratios of pair gaps is assumed.

Define

\[
M(Y)=\max_I\|Y_I\|_{\mathrm{op}},
\qquad
\Omega_K=\{Y\in\mathcal E:M(Y)<K\},
\qquad K>0,
\tag{3}
\]

and the original positive quartic polynomial

\[
V_4(Y)=\frac N2\sum_{I<J}\|[Y_I,Y_J]\|_{\mathrm{HS}}^2.
\tag{4}
\]

The tube \(\Omega_K\) is open, bounded, convex, symmetric under \(Y\mapsto-Y\), and contains a neighborhood of zero in \(\mathcal E\). In particular, \(\gamma(\Omega_K)>0\).

## Hessian bound

For a pair \((I,J)\), abbreviate

\[
C=[Y_I,Y_J],\qquad
D_H=[H_I,Y_J]+[Y_I,H_J],\qquad
E_H=[H_I,H_J].
\]

Twice differentiating its contribution to (4) gives

\[
\frac{d^2}{dt^2}\Big|_{t=0}
\frac N2\|C+tD_H+t^2E_H\|_{\mathrm{HS}}^2
=N\|D_H\|_{\mathrm{HS}}^2
+2N\operatorname{Re}\langle C,E_H\rangle.
\tag{5}
\]

On \(\Omega_K\),

\[
\|D_H\|_{\mathrm{HS}}^2
\le8K^2(\|H_I\|_{\mathrm{HS}}^2+\|H_J\|_{\mathrm{HS}}^2).
\]

For the second term, use \(\|C\|_{\mathrm{op}}\le2K^2\) and
\(\|[H_I,H_J]\|_1\le2\|H_I\|_{\mathrm{HS}}\|H_J\|_{\mathrm{HS}}\). It follows that

\[
2N|\langle C,E_H\rangle|
\le4NK^2(\|H_I\|_{\mathrm{HS}}^2+\|H_J\|_{\mathrm{HS}}^2).
\]

Every coordinate index appears in eight unordered pairs. Thus the restriction to any normal direction \(H\in\mathcal E\) obeys

\[
\boxed{
D^2V_4(Y)[H,H]\le96NK^2|H|^2,
\qquad Y\in\Omega_K.
}
\tag{6}
\]

The bound contains no transverse dimension factor. The trace-norm estimate in the mixed term is needed for this conclusion.

## Tilted linear concentration

For \(0\le u\le\lambda\), define the probability measure

\[
d\mu_u(Y)
=\frac{\mathbf1_{\Omega_K}(Y)e^{uV_4(Y)}d\gamma(Y)}
{\int_{\Omega_K}e^{uV_4}\,d\gamma}.
\tag{7}
\]

Assume

\[
\boxed{\lambda K^2\le g/96.}
\tag{8}
\]

The negative logarithm of the density, apart from a constant, is
\(\Phi_u(Y)=\frac12\langle Y,AY\rangle-uV_4(Y)\).
Equations (2), (6), and (8) give

\[
D^2\Phi_u\succeq NgI
\quad\text{on }\Omega_K.
\tag{9}
\]

Put \(\rho=Ng\). The convex-domain Brascamp–Lieb inequality therefore gives

\[
\operatorname{Var}_{\mu_u}(f)
\le\rho^{-1}\mathbb E_{\mu_u}|\nabla f|^2.
\tag{10}
\]

For a real linear functional \(\ell\), the further tilt \(e^{t\ell}\mu_u\) has the same Hessian bound for every real \(t\). If
\(h(t)=\log\mathbb E_{\mu_u}e^{t\ell}\), then (10) applied in that tilted measure gives
\(h''(t)\le|\ell|^2/\rho\). The original \(\mu_u\) is even, so \(h'(0)=0\). Integrating twice yields

\[
\boxed{
\mathbb E_{\mu_u}e^{t\ell}
\le\exp\left(\frac{t^2|\ell|^2}{2\rho}\right).
}
\tag{11}
\]

This argument requires no smooth tube boundary: the cited variance inequality is stated directly on convex open supports. All functions here have finite moments because \(\Omega_K\) is bounded.

## Rank-sensitive moment

For a unit vector \(v\in\mathbb C^n\), the linear functional \(v^*Y_Iv\) has dual Euclidean norm at most one on \(\mathcal E\), since the Hilbert–Schmidt norm of \(vv^*\) is one and orthogonal restriction cannot increase it. Apply (11), a \(1/4\)-net of the complex unit sphere with at most \(9^{2n}\) points, and the operator-norm argument in [fast oscillator matrix tail](fast-oscillator-matrix-tail.md#matrix-tail). Uniformly in \(0\le u\le\lambda\),

\[
\Pr_{\mu_u}\{M>z\}
\le\min\{1,18\exp(2n\log9-\rho z^2/8)\}.
\tag{12}
\]

Let \(a=2n\log9+\log18\). For \(W=\rho M^2/8\), (12) gives

\[
\mathbb E W^2
\le2\int_0^a w\,dw
+2\int_a^\infty we^{a-w}\,dw
=a^2+2a+2\le(a+2)^2.
\]

Since \(n\ge2\), \(a+2\le7n\). Hence

\[
\boxed{
\mathbb E_{\mu_u}M^4\le\frac{3136n^2}{\rho^2}.
}
\tag{13}
\]

For an orthonormal coordinate basis of \(\mathcal E\), evenness and (10) give \(\mathbb E|Y|^2\le D/\rho\). Applying (10) once more to \(|Y|^2\) yields

\[
\boxed{
\mathbb E_{\mu_u}|Y|^4
\le\frac{D(D+4)}{\rho^2}.
}
\tag{14}
\]

Pointwise, each pair commutator obeys

\[
\|[Y_I,Y_J]\|_{\mathrm{HS}}^2
\le2M^2(\|Y_I\|_{\mathrm{HS}}^2+\|Y_J\|_{\mathrm{HS}}^2).
\]

Consequently \(V_4\le8NM^2|Y|^2\). Cauchy–Schwarz, (13), and (14) give

\[
\mathbb E_{\mu_u}V_4
\le\frac{448Nn\sqrt{D(D+4)}}{\rho^2}.
\]

A nontrivial split has \(\Delta\ge2\), hence \(D=8\Delta\ge16\). Substituting \(\rho=Ng\) and using \(\sqrt{D(D+4)}\le\sqrt{5/4}\,D\) proves

\[
\boxed{
\mathbb E_{\mu_u}V_4
\le4096\frac nN\frac{\Delta}{g^2},
\qquad 0\le u\le\lambda.
}
\tag{15}
\]

The normal dimension appears only linearly. The ambient factor \(n/N\) is retained, rather than replaced prematurely by one.

## Positive quartic integral

Set

\[
F(u)=\log\int_{\Omega_K}e^{uV_4}\,d\gamma.
\]

Then \(F'(u)=\mathbb E_{\mu_u}V_4\), and \(F(0)=\log\gamma(\Omega_K)\le0\). Integration of (15) proves

\[
\boxed{
\log\int_{\Omega_K}e^{\lambda V_4}\,d\gamma
\le\log\gamma(\Omega_K)
+4096\lambda\frac nN\frac{\Delta}{g^2}
\le4096\lambda\frac nN\frac{\Delta}{g^2},
\quad
\lambda K^2\le g/96.
}
\tag{16}
\]

Equivalently, for the Gaussian conditioned on the tube,

\[
\log\mathbb E_{\gamma(\cdot\mid\Omega_K)}e^{\lambda V_4}
\le4096\lambda\frac nN\frac{\Delta}{g^2}.
\tag{17}
\]

The unbounded Gaussian quartic exponential remains divergent. The convex tube and the scale condition (8) are essential hypotheses; (16) is not obtained by integrating the untruncated Gaussian tail.

For later form use, the relative entropy variational inequality gives, for every probability measure \(\nu\) supported in \(\Omega_K\) and absolutely continuous with respect to \(\gamma\),

\[
\boxed{
\mathbb E_\nu V_4
\le4096\frac nN\frac{\Delta}{g^2}
+\lambda^{-1}D(\nu\Vert\gamma).
}
\tag{18}
\]

Here the negative term \(\lambda^{-1}\log\gamma(\Omega_K)\) has only been dropped. Combining (18) with an appropriate Gaussian ground-state transform can yield an oscillator form comparison. Such a use must retain the chosen physical metric, domain extension, fermion normalization, and every slow-coordinate contribution; those operator transfers are not part of this probability estimate.
