# Spectator horizontal Jacobian review

The complete [Spectator horizontal Jacobian](spectator-horizontal-jacobian.md), equations (1)–(18), passes an independent mathematical review by the planar-variational-route agent. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [Spectator volume control](spectator-volume-control.md) were read for the normalization and geometric scope.

## Determinant

The tangent decomposition into internal corner variations and the normalized orbit map is orthogonal. Pairing the mixed and orbit second fundamental forms with a normal \(Y\) gives the two negative signs in (4); normality makes \(O_D^*O_Y\) symmetric. The Schur complement of the corner identity block is exactly

\[
I+U^*W-W^*P_AW.
\]

Conjugation by \(\Gamma^{1/2}\) gives (5)–(6), including the real determinant convention. Testing \(I-S_Y\ge I/2\) on \((-P_AWk,k)\) proves \(P\ge\Gamma/2\); no upper bound on the corner matrices is used.

## Derivative

For the trace functional in (9), the inverse square root of \(P\) produces a generator frame of squared norm at most \(2\mathcal R(D)\) and an ambient tuple frame of covariance at most \(2v^2I\). The componentwise Hermitian completeness identity bounds its matrix-square sum by \(2v^2MI\). Row–column Cauchy–Schwarz therefore gives

\[
\left\|\sum_l[K_l,V_l]\right\|^2
\le144v^2M\mathcal R(D).
\]

The factor two in the trace functional gives the stated constant \(24\). Replacing \(P\) by \(\Gamma\) and \(V\) by \(O_D\) gives the sharper constant \(12\) in (10). These estimates bound the whole derivative functional and do not introduce an extra sum over ambient or tangent directions.

Differentiating the symmetrized ambient extension of \(P\) gives both identities in (11). Their operator factors have norms at most \(17/16\) and \(5/8\), respectively, so the constants \(51/2\), \(75/2\), and \(15\) in (12) follow.

For normal parallel transport, the ambient derivative is \(-S_Y\xi\). Passing to the moving block frame contributes the additional term \(-[K,Y]\). Thus (14) and (16) retain the required connection drift. The estimate \(\|K\|_{\rm HS}\le\|\xi\|/\sqrt h\), together with the cone bound, gives \(\|\widehat Y'\|\le5\|\xi\|/8\). Consequently the horizontal gradient constant is

\[
\frac{75}{2}+15\frac58=\frac{375}{8}<48,
\]

which proves both forms of (1).

## Form and scope

The horizontal metric is \((I-S_Y)^2\), and flattening only the normal Jacobian contributes the scalar derivative \(-\tfrac12\nabla^h\log J\). Using its inverse-metric bound \(4I\) and the squared triangle inequality gives precisely the factor \(8\) on the bare horizontal form and the allowance \(2304\mathcal R(D)\) in (18). The compact-core inequality extends to the indicated Dirichlet closure whenever the bare form and the weighted norm are finite.

The parameter refinement also passes: when \(\|S_Y\|\le\kappa\le1/2\) and \(\delta>0\), the coefficients are \((1+\delta)/(1-\kappa)^2\) on the bare form and \(288(1+\delta^{-1})/(1-\kappa)^2\) on the weighted norm; these follow directly from the weighted squared triangle inequality and recover (18) at \(\kappa=1/2,\delta=1\).

This review does not bound the bare connection derivative of a charged section, remove the corner-density factor, or infer a full physical recovery map. Those exclusions in the source are necessary and correctly stated. The numerical script is supplementary; the review above independently checks the analytic proof and does not rely on its output.

Conclusion: **PASS**, with no mathematical correction required. A missing LaTeX backslash before \(\operatorname{sym}\) in the initial version of (5) was repaired and the corrected source was checked.
