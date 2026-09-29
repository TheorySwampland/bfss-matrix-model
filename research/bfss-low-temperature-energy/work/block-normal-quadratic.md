# Block normal quadratic comparison

The true Euclidean normal space of a partially noncommuting block background admits a dimension-independent quadratic vacuum bound controlled by internal commutators. For two blocks, the same estimate extends to the complete nonlinear normal-fiber Hamiltonian: the cubic term vanishes exactly, the remaining quartic is positive, and all normal Yukawa terms can be absorbed into ordinary oscillator excitation. No scalar mass, fast-vacuum restriction, or upper bound on the normal amplitude is needed for this frozen-fiber conclusion.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. This argument uses the full quadratic Hessian in the actual background-normal space. It does not identify that Hessian with the off-shell axial model in [full fast cancellation](full-fast-cancellation.md). The [block normal geometry](block-normal-geometry.md#partially-noncommuting-branch) supplies a separate physical form lift retaining the entire horizontal square. Internal kinetic comparison and a collision-block heat trace remain separate requirements.

## Normal quadratic operator

For two Hermitian block tuples \(B^p,B^s\), let \(\mathcal H=\operatorname{Hom}(\mathbb C^{n_s},\mathbb C^{n_p})\), \(h=n_pn_s\), and define self-adjoint operators

\[
D_I Z=B_I^pZ-ZB_I^s,
\qquad S=\sum_{I=1}^9D_I^2\ge r^2 1,
\qquad r>0.
\tag{1}
\]

Write \(D:\mathcal H\to\mathcal H^9\) for the column operator, \(U=DS^{-1/2}\), and \(P=1-UU^*\). Thus \(U\) is an isometry and \(\operatorname{Ran}P=\ker D^*\), the complex normal space of dimension \(8h\). Put

\[
C_{IJ}=[D_I,D_J],
\qquad \mathscr C=(C_{IJ})_{I,J=1}^9,
\qquad \mathscr H=1_9\otimes S+2\mathscr C,
\qquad J^2=\sum_{I<J}\|C_{IJ}\|_{\rm HS}^2.
\tag{2}
\]

The matrix \(\mathscr C\) is self-adjoint on \(\mathcal H^9\), since \(C_{JI}=C_{IJ}^*\). Assume

\[
\|2\mathscr C\|\le\kappa r^2,
\qquad 0\le\kappa<1.
\tag{3}
\]

The physical normal Hessian is

\[
L=P\mathscr H P\big|_{\operatorname{Ran}P}
\ge(1-\kappa)r^2,
\qquad \Omega=\sqrt L.
\tag{4}
\]

To check (4), the cross linear commutator map has square \(1_9S-DD^*+\mathscr C\). Pairing the internal background commutator with the quadratic cross commutator contributes one further \(\mathscr C\). The \(-DD^*\) term vanishes on \(\ker D^*\). This includes the background-curvature term; discarding it would change the physical Hessian.

In real orthonormal normal coordinates, the oscillator is \(H_b=p^2/(2N)+(N/2)y^TL_{\mathbb R}y\). Its ground energy is \(E_b=\operatorname{Tr}_{\operatorname{Ran}P}\Omega\), because each complex normal coordinate represents two real oscillators. The cross fermion operator is \(d\Gamma(\sum_I\Gamma^I\otimes D_I)\), with ground energy \(E_f=-\tfrac12\operatorname{Tr}|\sum_I\Gamma^I\otimes D_I|\).

## Vacuum estimate

The comparison is

\[
\boxed{
E_b\ge8\operatorname{Tr}\sqrt S
-\frac{1+(1-\kappa)^{-3/2}}{r^3}J^2,
\qquad
E_b+E_f\ge-\frac{1+(1-\kappa)^{-3/2}}{r^3}J^2.
}
\tag{5}
\]

No bound on the largest frequency or individual \(D_I\) appears.

Here is a proof that keeps the gauge compression explicit. Operator concavity of the square root gives

\[
\operatorname{Tr}_{P}\sqrt{P\mathscr H P}
\ge\operatorname{Tr}\sqrt{\mathscr H}
-\operatorname{Tr}\sqrt{U^*\mathscr H U}.
\tag{6}
\]

Indeed, compression to \(P\) bounds the left side below by \(\operatorname{Tr}(P\sqrt{\mathscr H}P)\), while compression to \(U\) bounds \(\operatorname{Tr}(U^*\sqrt{\mathscr H}U)\) above by the last term in (6).

The linear perturbation of \(\operatorname{Tr}\sqrt{1_9S}\) in direction \(2\mathscr C\) vanishes, because the spatial diagonal entries of \(\mathscr C\) vanish. Also

\[
\operatorname{Tr}(2\mathscr C)^2=8J^2.
\]

For a positive matrix bounded below by \(a\), the second derivative of \(\operatorname{Tr}\sqrt{A+tK}\) is at least \(-\operatorname{Tr}K^2/(4a^{3/2})\), as in the [trace-square-root estimate](full-fast-cancellation.md#fermion-estimate). Along the present segment, \(a=(1-\kappa)r^2\). Taylor's integral remainder therefore gives

\[
\operatorname{Tr}\sqrt{\mathscr H}
\ge9\operatorname{Tr}\sqrt S
-\frac{J^2}{(1-\kappa)^{3/2}r^3}.
\tag{7}
\]

For the gauge compression, define

\[
F_{\rm curv}=\sum_{I,J}C_{IJ}^*C_{IJ},
\qquad K=\sum_I D_ISD_I-S^2.
\]

Direct expansion gives the exact identity

\[
D^*\mathscr H D=S^2+F_{\rm curv}-K,
\qquad
U^*\mathscr H U
=S+S^{-1/2}(F_{\rm curv}-K)S^{-1/2}.
\tag{8}
\]

The sign of the weighted \(K\) term is favorable. In an eigenbasis of \(S\), with eigenvalues \(s_a\), every decreasing real function \(f\) satisfies

\[
\operatorname{Tr}f(S)K
=\frac12\sum_{I,a,b}
\bigl(f(s_a)-f(s_b)\bigr)(s_b-s_a)
|(D_I)_{ab}|^2\ge0.
\tag{9}
\]

Use \(f(s)=s^{-3/2}\). Tangent concavity of the trace square root, (8), and \(\operatorname{Tr}F_{\rm curv}=2J^2\) yield

\[
\operatorname{Tr}\sqrt{U^*\mathscr H U}
\le\operatorname{Tr}\sqrt S
+\tfrac12\operatorname{Tr}S^{-3/2}(F_{\rm curv}-K)
\le\operatorname{Tr}\sqrt S+\frac{J^2}{r^3}.
\tag{10}
\]

Equations (6), (7), and (10) prove the bosonic estimate. For the fermions, the square of \(\sum_I\Gamma^I\otimes D_I\) is \(1_{16}\otimes S\) plus a Clifford-curvature term with zero spin trace. Tangent concavity gives \(\operatorname{Tr}|\sum_I\Gamma^I\otimes D_I|\le16\operatorname{Tr}\sqrt S\), proving the second part of (5).

Condition (3) guarantees the boson gap, but does not by itself supply a fermion gap. A complete oscillator heat estimate additionally follows if

\[
\left\|\sum_{I<J}\Gamma^I\Gamma^J\otimes C_{IJ}\right\|
\le\eta r^2,
\qquad \eta<1.
\]

Then both excitation gaps are at least \(g=r\min\{\sqrt{1-\kappa},\sqrt{1-\eta}\}\), and the full quadratic heat trace is at most \(\exp[\beta(1+(1-\kappa)^{-3/2})J^2/r^3]\coth(\beta g/2)^{16h}\). This assertion concerns the quadratic cross system only.

## Complete two-block normal fiber

Now let \(B=B^1\oplus B^2\) be a traceless block-diagonal background of total rank \(N\). Keep its full internal quartic \(V_{\rm int}(B)\) and internal fermion multiplication operator \(F_{\rm int}(B)\). Let \(Y\) be a cross-block normal tuple satisfying \(\sum_I[B_I,Y_I]=0\). Assume (1) and (3) with \(\kappa=1/2\), and put \(c_*=1+2\sqrt2\), \(d=N^2-1\).

For two blocks, \(L_BY\) is cross block and \(Q(Y)\) is block diagonal. Their cubic pairing therefore vanishes exactly. The complete potential is

\[
V(B+Y)=V_{\rm int}(B)
+\frac N2\langle y,L_{\mathbb R}y\rangle
+\frac N2\|Q(Y)\|^2.
\tag{11}
\]

Let \(N_b=H_b-E_b\ge0\), and let \(F_{\rm exc}=F_{\rm cross}(B)-E_f\ge0\). Then the full frozen normal-fiber operator, on the complete fermion space, satisfies

\[
\boxed{
-\frac{\Delta_Y}{2N}+V(B+Y)+F(B+Y)
\ge V_{\rm int}(B)+F_{\rm int}(B)
+\tfrac12N_b+F_{\rm exc}
-\frac{c_*J^2}{r^3}-\frac{480d}{r^2}.
}
\tag{12}
\]

To prove (12), first drop only the last nonnegative term in (11). The remaining cross quadratic energy is \(N_b+F_{\rm exc}+E_b+E_f\), with vacuum defect controlled by (5). Write the normal Yukawa term as \(F(Y)=\sum_j y_jB_j\) in an orthonormal real eigenbasis of \(\Omega\). The full coefficient Casimir bound gives \(\sum_jB_j^2\le240Nd\). Completing the ordinary oscillator annihilation squares, exactly as in [normal-fiber completion](normal-fiber-completion.md#complete-fermion-comparison), gives

\[
F(Y)\ge-\delta N_b
-\frac{120d}{\delta\,\lambda_{\min}(\Omega)^2}.
\]

Use \(\delta=1/2\) and \(\lambda_{\min}(\Omega)^2\ge r^2/2\). This gives the last term in (12), with no projection on fermion states. The argument holds on the complete normal space and every Dirichlet subdomain by compact-core approximation; no amplitude cutoff on \(Y\) was used.

The commutator defect has the internal potential scale. Tracefreeness of block commutators gives

\[
J^2=n_2\sum_{I<J}\|[B_I^1,B_J^1]\|^2
+n_1\sum_{I<J}\|[B_I^2,B_J^2]\|^2
\le2V_{\rm int}(B).
\tag{13}
\]

Thus (12) loses at most \(\varepsilon V_{\rm int}\), where \(\varepsilon=2c_*/r^3\). Retaining a coherent internal BFSS Hamiltonian requires control of its kinetic coefficient as well; the frozen statement does not supply it automatically.

## Actual physical form

Choose a smooth local branch of partially noncommuting two-block configurations as in [block normal geometry](block-normal-geometry.md#partially-noncommuting-branch). Assume the normal addition map is injective on a gauge-invariant domain over that branch, (1) and (3) hold throughout the base with a uniform \(r>0\), and \(\max_I\|Y_I\|_{\rm op}<r/32\). The branch qualification and injectivity are explicit hypotheses, not consequences of the gap alone.

The exact normal metric retains \(-\Delta_Y/(2N)\). Flattening its vertical Jacobian costs at most \(11q/r^2\), where \(q=2n_1n_2\le d\), and leaves the complete horizontal form \(K_{\rm hor}^{J}\). Combining that geometric identity with (12) gives the actual physical inequality on the compact smooth singlet Dirichlet core:

\[
\boxed{
\widetilde H^D_{\Omega,N,m}
\ge K_{\rm hor}^{J}
+V_{\rm int}(B)+F_{\rm int}(B)
+\tfrac12N_b(B)+F_{\rm exc}(B)
+M_m(B)+M_m(Y)
-\frac{c_*J(B)^2}{r^3}-\frac{491d}{r^2}.
}
\tag{14}
\]

The mass splitting is exact because the branch is a cone and \(B\) is tangent, while \(Y\) is normal. On relatively compact base subpatches, the signed internal multiplication terms are bounded, so (14) extends to closed Dirichlet forms by the same core argument as in the normal-tube source. On an unbounded base, no global closed-form comparison is asserted until the internal kinetic and signed multiplication terms have been controlled together. In particular, one must not close a discarded internal kinetic term against \(F_{\rm int}\) alone.

Equation (14) retains the actual internal kinetic geometry in \(K_{\rm hor}^{J}\), including its real Jacobian drift. It does not replace this form by a flat internal Laplacian or an internal BFSS Hamiltonian with unchanged coefficients. A coarse uniform ellipticity loss would disrupt internal supersymmetric cancellation; a further argument must preserve or compensate that loss. Accordingly, neither (12) nor (14) is yet a collision-block heat-trace theorem or a bound on Gibbs position weight.

## Independent check

The complete source and both geometric constructions passed the [independent block normal review](block-normal-review.md), including the physical compact-core lift and its closure limitation.

Two separate algebraic audits checked the exact gauge-compression identity, the spectral-pairing sign in (9), the compression-concavity directions, the trace-Hessian constant, and the physical normal Hessian. A noncommuting finite-matrix check with three complex color coordinates gave gauge-identity residual \(3.75\times10^{-15}\), positive weighted \(K\)-trace \(0.0116009\), and bosonic defect \(-0.00281127\), above the predicted lower bound \(-0.0182878\). The numerical check tests the algebra and normalization; the proof is (6)–(10).
