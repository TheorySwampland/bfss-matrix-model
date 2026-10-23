# Center scalar frame

The natural center frame on a regular Moreau centroid branch has an exact quadratic-form comparison with the geometric projected kinetic energy. Its additive cost is at most \(CN^2/g^2\), where \(g\) is the retained center gap. Thus its normalized additive cost is \(O(\kappa^{-1})\) when \(g^2\gtrsim\kappa\). No derivative of the Moreau Hessian or the oblique inverse is needed.

This is a frame-cost estimate. It does not prove subplanarity of the actual center kinetic energy or an independent-center pressure formula. The [entry](../ENTRY.md) was reread in full. The geometric inputs are [regular centroid current](regular-centroid-current.md) and [entropy centroid compaction](entropy-centroid-compaction.md).

## Natural frame

Work on a smooth single-active Moreau branch with fixed block ranks \(n_p\). Use

\[
\Pi=I_{\mathbb R^9}\otimes P_c,\qquad
r=9(k-1),\qquad
d_{\mathfrak m}=N^2-\sum_pn_p^2,\qquad
J=A_B^+H,\qquad
\|J\|\le\frac{\Lambda}{g}.
\tag{1}
\]

Here \(H=DB\), \(0\le H\le\Lambda I\), and \(g\) is the output-center gap. Choose the orthonormal center frame \(e_a(X)\), \(1\le a\le r\), by fixed linear combinations of the labeled block projections and the nine spatial basis vectors. Its derivative is

\[
De_a[v]=A_{e_a}Jv,\qquad
\langle e_b,De_a[v]\rangle=0,
\qquad A_Yh=(-i[Y_I,h])_I.
\tag{2}
\]

The second identity follows because a commutator of block-scalar matrices with an interblock generator is orthogonal to every block-scalar matrix. This natural frame therefore has no internal rotation within the center subspace.

Define

\[
d_a=\operatorname{div}e_a=\operatorname{Tr}(A_{e_a}J),\qquad
h=\sum_aA_{e_a}Je_a,\qquad
D_a=-i\left(e_a\cdot\nabla+\frac{d_a}{2}\right).
\tag{3}
\]

Then \(h\perp\operatorname{ran}\Pi\). All identities below are initially quadratic-form identities on smooth physical vectors supported compactly inside the branch.

## Exact form identity

Let \(P_\mu=-i\partial_\mu\) and define the vector of symmetric projected momenta by

\[
K_\mu=\frac12\sum_\nu\{\Pi_{\mu\nu},P_\nu\}.
\]

Differentiating \(\Pi=\sum_ae_a\otimes e_a\) gives

\[
\boxed{
\operatorname{div}\Pi=\sum_ae_ad_a+h,\qquad
K=\sum_ae_aD_a-\frac i2h,\qquad
\sum_\mu\|K_\mu\psi\|^2
=\sum_a\|D_a\psi\|^2+\frac14\|h\psi\|^2.
}
\tag{4}
\]

The last identity is pointwise orthogonality of the two displayed vector terms, followed by integration. It keeps the full wavefunction, including internal, off-block, gauge, and fermionic dependence.

The commutator trace identity
\(\langle A_e,A_f\rangle_{\mathrm{HS}}=2N\langle e,f\rangle\)
and Bessel's inequality give

\[
\sum_ad_a^2\le2N\|J\|_{\mathrm{HS}}^2
\le\frac{2Nd_{\mathfrak m}\Lambda^2}{g^2}.
\]

For the remaining vector, center completeness gives
\(\sum_a|A_{e_a}^*v|^2\le2|v|^2\).
Indeed its cross-block weights are \(1/n_p+1/n_q\le2\). Applying Cauchy--Schwarz to
\(\langle v,h\rangle=\sum_a\langle A_{e_a}^*v,Je_a\rangle\)
therefore proves

\[
\boxed{
\sum_ad_a^2\le\frac{2Nd_{\mathfrak m}\Lambda^2}{g^2},
\qquad
|h|^2\le\frac{2r\Lambda^2}{g^2}.
}
\tag{5}
\]

## Kinetic comparison

Write

\[
T_\Pi[\psi]=\frac{\|\Pi\nabla\psi\|^2}{2N},\qquad
T_{\mathrm{frame}}[\psi]=\frac1{2N}\sum_a\|D_a\psi\|^2,\qquad
T_K[\psi]=\frac1{2N}\sum_\mu\|K_\mu\psi\|^2.
\]

For every \(\varepsilon>0\), equations (4)--(5) and the elementary two-term square bound prove

\[
\boxed{
\begin{aligned}
T_K[\psi]
&\le(1+\varepsilon)T_\Pi[\psi]
+\left[
\frac{(1+\varepsilon^{-1})d_{\mathfrak m}\Lambda^2}{4g^2}
+\frac{r\Lambda^2}{4Ng^2}
\right]\|\psi\|^2,\\
T_\Pi[\psi]
&\le(1+\varepsilon)T_{\mathrm{frame}}[\psi]
+\frac{(1+\varepsilon^{-1})d_{\mathfrak m}\Lambda^2}{4g^2}\|\psi\|^2.
\end{aligned}
}
\tag{6}
\]

Dropping the last term in the first line gives the upper bound for \(T_{\mathrm{frame}}\). Since \(d_{\mathfrak m}\le N^2\) and \(r\le9(N-1)\), the additive cost divided by \(N^2\) is \(O_\varepsilon(\Lambda^2/g^2)\).

For a positive subnormalized state \(\eta\) supported in the branch, let \(p=\operatorname{Tr}\eta\le1\) and \(\tau_\Pi=N^{-2}\operatorname{Tr}(\eta T_\Pi)\). If \(g\ge g_0>0\) there, the direct square comparison also gives

\[
\boxed{
\frac{|\operatorname{Tr}\eta(T_{\mathrm{frame}}-T_\Pi)|}{N^2}
\le\frac{\Lambda}{g_0}\sqrt{p\,\tau_\Pi}
+\frac{\Lambda^2p}{4g_0^2}.
}
\tag{7}
\]

The additional \(T_K-T_{\mathrm{frame}}\) contribution is nonnegative and at most \(r\Lambda^2p/(4N^3g_0^2)\) after normalization. These are form-trace statements and require no factorization of \(\eta\).

For \(g_0^2\gtrsim\kappa=s^{-2\alpha}\), the additive normalized cost in (6), divided by \(s\), is integrable for every \(\alpha>0\). The factor \((1+\varepsilon)T_\Pi\) is retained. If an actual localized kinetic budget satisfies \(\tau_\Pi\le C_Is^{-1/2}\log(e/s)^{1/2}\), then the difference bound (7), divided by \(s\), is integrable for \(\alpha>1/4\). For a localized actual Gibbs state \(f\rho f\), the derivative cost of \(f\) must be retained in obtaining that kinetic budget. No transition cutoff is inserted for free.

## Coordinate limitation

There is a useful conditioned center map. Put \(z_a=\langle e_a,X\rangle=\langle e_a,B\rangle\). Since \(De_a[v]\) is orthogonal to \(B\), its derivative satisfies \(Dz=e^{\mathsf T}H\). The regular formula \(H=\Pi+DM^{-1}D^*\) implies

\[
I\le Dz\,Dz^{\mathsf T}=e^{\mathsf T}H^2e\le\Lambda^2I.
\tag{8}
\]

This bounds the coarea Jacobian between \(1\) and \(\Lambda^r\); it does not bound its derivative.

For completeness, in a full local coordinate chart \((z,\xi)\), retain every fiber coordinate in \(\xi\). Let \(j\) be its volume Jacobian, \(u=j^{1/2}\psi\), and \(\mathcal D=\partial-\tfrac12\,d\log j\). Write the inverse metric in blocks as
\(g^{-1}=\left(\begin{smallmatrix}A&B\\B^*&C\end{smallmatrix}\right)\).
The exact scalar kinetic form is

\[
\boxed{
T[\psi]=\frac1{2N}\int
\left[
\left|A^{1/2}(\mathcal D_z+A^{-1}B\mathcal D_\xi)u\right|^2
+\left|(C-B^*A^{-1}B)^{1/2}\mathcal D_\xi u\right|^2
\right]\,dz\,d\xi .
}
\tag{9}
\]

The center--fiber derivative coupling and the half-density connection remain in (9). Internal and off-block interactions remain in the full Hamiltonian. Equations (6)--(8) do not remove this coupling, establish a pressure envelope independent of the center kinetic coefficient, or prove that the actual center kinetic energy is subplanar. The frame budget is complete on regular-branch support; partition transitions and a global pressure deformation are not resolved here.
