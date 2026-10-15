# Completed core leakage floor

Date: 2026-10-16. Batch: 045. Status: the actual complete compact Clifford frame has Hamiltonian and charge leakage bounded above and below by positive multiples of $h^{4/3}$. The lower bound survives its exact occupation, superspin, and carrier selection. Combined with the admitted distorted rays in that same superspin block, it excludes the circular background-resolvent norm majorant for this frame. It does not exclude a smaller source-specific self-energy or prove a resonance or an excited eigenstate. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The inputs are the [high-angular compact profile](high-angular-compact-core.md), the exact [compact Clifford frame](compact-clifford-core-frame.md), the normal transfer and moment formula in [compact core resolvent certificate](compact-core-resolvent-certificate.md), and the [fixed-support normal estimate](characteristic-normal-profile.md). The exact selected-block ray theorem is in [distorted superspin threshold ray](distorted-superspin-threshold-ray.md). This note supplies the coupling lower bound left conditional there.

## Result and scale

Write

$$
E=h^{-4/3},\qquad T_h=E(P_h-1),\qquad
\Pi_h=J_hJ_h^*,\qquad
\delta_h=\|(1-\Pi_h)P_hJ_h\|,
\tag{1}
$$

where $J_h$ is the exactly orthonormal complete frame extracted from the fixed $(10,10,10,0)$ compact profile. Its canonical conjugation sign is minus. The finite selection may depend on $h$ as in the frame construction. Then constants $c,C>0$ and $h_0>0$ exist such that

$$
\boxed{
c h^{4/3}\le\delta_h\le C h^{4/3},\qquad
c h^{4/3}\le\|(1-\Pi_h)Q_{\alpha,h}J_h\|
\le C h^{4/3}
}
\tag{2}
$$

for $0<h<h_0$ and every charge index $\alpha$. These are normalized Hamiltonian and charge conventions, $Q_{\alpha,h}^2=P_h$. The original-energy Hamiltonian coupling is $E\delta_h\asymp1$.

The constants depend on the fixed compact normal profile and its finite representation data. No lower estimate for an uncomputed Gram eigenvalue or a background inverse is assumed.

## Leading selection preserves compact support

Let $\mathcal H_{\mathrm{in}}$ be the inherited normal-section Hilbert space of the original compact profile and $\mathcal D_0$ its smooth compact domain. Include its finite ordinary carrier factor when necessary. The full normal differential expression on this domain is

$$
K=\frac12D_y^{\mathsf T}G D_y+V_4(y)I+F_1(y),
\qquad y\in\mathbb R^{45},
\tag{3}
$$

with the established invertible kinetic matrix of signature $(35,10)$ and analytic Hermitian polynomial coefficients. The harmless finite constant fiber term, if included in the chosen convention, changes none of the arguments below. The operator is symmetric on $\mathcal D_0$ and preserves it.

Fix temporarily one choice of the occupation, superspin, and carrier indices. A raw odd column has the form

$$
f_h=\frac{A_hU_h\phi}{n_h},\qquad
n_h=\|A_hU_h\phi\|,
\tag{4}
$$

where $\phi\in\mathcal D_0$ is fixed, $U_h$ is the corrected linear profile transfer, and $A_h$ is the actual denominator-cleared polynomial/Haar operator. The established leading operator $A_0$ replaces $P_h$ by $1$ and each charge by its principal energy-one symbol on the breathing orbit, retaining the physical rotation integral.

There is a bounded operator

$$
A_0:\mathcal H_{\mathrm{in}}\longrightarrow
\mathcal H_{\mathrm{out}}
\tag{5}
$$

whose range lies in the finite ordinary envelope of the selected completed multiplet. Both $A_0$ and its Hilbert adjoint preserve smoothness and a fixed invariant normal support ball. Here this assertion includes the source/output carrier projections.

To see it without choosing incompatible body-frame matrices, work first on the induced normal bundle over the compact orbit. A principal charge is multiplication by a smooth bounded fiber matrix $q_\alpha(g,t)$, independent of the normal variable $y$. In the transported fermion frame its orbit-time dependence is removed by

$$
\dot q_\alpha+i[V_F(X_0),q_\alpha]=0.
\tag{6}
$$

Physical rotations are unitary bundle pullbacks. Their linear action on the normal fiber is orthogonal. Consequently each of these operators and its adjoint commutes with multiplication by a scalar radial function of $|y|$. Finite products retain this property. The compact Haar integrals and ordinary carrier projections retain it as well; their smoothness follows by differentiating under the compact integral. Their operator norms are finite, since all fiber coefficients and representation dimensions are fixed.

The inherited half-return condition must be treated on this full bundle. The principal charge symbol is the symbol of a globally defined physical charge, so it respects the deck gluing between the source and output bundles. If $B_{\mathrm{in}}$ and $B_{\mathrm{out}}$ denote these unitary gluing maps, then

$$
A_0B_{\mathrm{in}}=B_{\mathrm{out}}A_0,
\qquad
B_{\mathrm{in}}A_0^*=A_0^*B_{\mathrm{out}}.
\tag{7}
$$

The same observation handles gauge covariance and the canonical conjugation sign. It does not require a single fixed charge matrix to commute with a source-only body-frame half-return matrix. In particular, the bounded positive operator

$$
W=A_0^*A_0
\tag{8}
$$

maps $\mathcal D_0$ into itself and preserves its radial support bound. Its adjoint construction includes projection back onto the source ordinary carrier, which is another compact-group integral of the same kind.

## Quotient symmetry gives a commuting compact operator

The accepted transfer identities imply, for all $\chi,\psi\in\mathcal D_0$,

$$
\langle A_0\chi,A_0K\psi\rangle
=\langle A_0K\chi,A_0\psi\rangle.
\tag{9}
$$

This follows by taking the limit of the exact physical symmetry of $T_h$ on the two compact selected columns. The inner product is conjugate linear in its first argument. By (8), equation (9) is

$$
\langle\chi,WK\psi\rangle
=\langle K\chi,W\psi\rangle.
\tag{10}
$$

Since $W\psi\in\mathcal D_0$ and $K$ is symmetric there, density of $\mathcal D_0$ in its inherited sector gives the actual identity

$$
\boxed{KW\psi=WK\psi,\qquad\psi\in\mathcal D_0.}
\tag{11}
$$

Both sides are smooth compact sections. Thus (11) is also an identity of the ambient differential expressions. Equivalently, arbitrary tests may be averaged over the compact covariance and unitary gluing conditions, since the difference belongs to the inherited sector.

This step uses preservation of the compact domain by $W$. Quotient symmetry by itself would not exclude an eigenvector in an abstract quotient. No claim that $A_0$ is invertible, or that its range is an unprojected normal eigenspace, is needed.

## Positive selected variance

Set

$$
n=\|A_0\phi\|>0,\qquad
M=\|A_0\|,\qquad
\mu=\frac{\langle A_0\phi,A_0K\phi\rangle}{n^2},
\qquad
\sigma=\frac{\|A_0(K-\mu)\phi\|}{n}.
\tag{12}
$$

The mean $\mu$ is real by (9). Suppose $\operatorname{supp}\phi\subset\overline B_R$. The fixed-support estimate for (3), valid for every real center and every finite fiber, is

$$
\|(K-\lambda)v\|\ge c_R\|v\|,
\qquad \operatorname{supp}v\subset\overline B_R,
\quad v\in C_c^\infty,
\tag{13}
$$

with $c_R>0$. Its proof uses the positive $G^2$ commutator to obtain compactness and analytic noncharacteristic uniqueness to exclude compactly supported distributional eigenfunctions. It requires no choice of a self-adjoint extension at normal infinity.

Apply (13) to the actual compact section $W\phi$. Equations (8) and (11) give

$$
\begin{aligned}
c_R\|W\phi\|
&\le\|(K-\mu)W\phi\|\\
&=\|A_0^*A_0(K-\mu)\phi\|\\
&\le M n\sigma,
\end{aligned}
\qquad
n^2=\langle\phi,W\phi\rangle
\le\|\phi\|\,\|W\phi\|.
\tag{14}
$$

Therefore

$$
\boxed{
\sigma\ge\frac{c_R n}{M\|\phi\|}>0.
}
\tag{15}
$$

In particular, zero selected variance would produce the nonzero compact eigenfunction $W\phi$, which (13) excludes. The quantitative estimate (15) also controls the finite choice of selected component.

Indeed the actual frame selection has a uniform lower bound on $n_h$, including the odd-column normalization. The finite-profile expansion gives $n_h^2=n^2+O(h^{1/3})$. Only finitely many choices of $A_0$ occur. Their norm maximum is finite, and the support radius and source profile are fixed. For all sufficiently small $h$, every index selected by the frame construction has $n$ bounded below by a common positive constant. Hence the corresponding $\sigma$ has a uniform positive lower bound. A fixed-index subsequence is convenient for notation but is not necessary for the conclusion.

## From variance to the full frame coupling

The exact frame formulas are

$$
J_h^*P_hJ_h=a_h^2I+\Delta_h\Pi_E,
\qquad
\|(1-\Pi_h)Q_{\alpha,h}J_h\|=\sqrt{\Delta_h},
\tag{16}
$$

where $a_h^2\to1$ and $\Pi_E$ is the even occupation projection on the coefficient space. The normal transfer gives

$$
E(a_h^2-1)=\mu+O(h^{1/3}),\qquad
E^2a_h^2\Delta_h=\sigma^2+O(h^{1/3}).
\tag{17}
$$

The second formula is the actual variance of $T_h$ in the odd column (4). All errors are uniform over the finite index selection. From (15)–(17),

$$
\sqrt{\Delta_h}\asymp E^{-1}=h^{4/3}.
\tag{18}
$$

It remains essential to check that completion has not absorbed the variance into another frame column. Let $v$ be any unit odd coefficient vector and put $f_h=J_hv$. Equation (16) gives exactly

$$
\Pi_hP_hf_h=a_h^2f_h,
\qquad
\|(1-\Pi_h)P_hf_h\|^2
=\|(P_h-a_h^2)f_h\|^2
=a_h^2\Delta_h.
\tag{19}
$$

Thus the variance is entirely off the **whole** completed frame, not merely off the one-dimensional span of $f_h$. Consequently

$$
\delta_h\ge a_h\sqrt{\Delta_h}\ge c h^{4/3}.
\tag{20}
$$

The established full-frame estimate $\|(P_h-\lambda_h)J_h\|=O(h^{4/3})$ supplies the matching upper bound. This proves (2). Charge leakage and Hamiltonian leakage have the same order; they have not been identified as equal norms.

## Consequence for the circular norm test

Use the deformation that is the identity near the compact frame and its coupling. The selected superspin projector fixes both the core columns and their rows, so the physical coupling in (1) is precisely the coupling used in the exact deformed block.

The admitted threshold rays in that block force any real-centered Fredholm circle near normalized energy one to have radius $r_h=O(h^2)$. At its lower point, the background resolvent, if it exists, obeys

$$
\|(B_{h,\theta}-z)^{-1}\|\ge c h^{-2}.
\tag{21}
$$

Finite-rank removal of the core does not change this essential-ray obstruction. Combining (2) and (21), the full-frame operator-norm majorant satisfies

$$
\boxed{
\frac{\delta_h^2}{r_h}
\sup_{|z-x_h|=r_h}\|(B_{h,\theta}-z)^{-1}\|
\ge c' h^{-4/3}\longrightarrow\infty.
}
\tag{22}
$$

If the circle meets the background spectrum, the proposed resolvent majorant is unavailable already. Otherwise (22) excludes its required smallness for this actual completed frame. This closes the previous conditional step without replacing the selected superspin by an ordinary enlargement.

Equation (22) concerns a sufficient estimate that uses the norm of the whole background inverse. It does not bound the signed or matrix-valued source-specific self-energy from below. Cancellation, a sharper compact-source response, a noncircular argument, or a different family of growing-support normal profiles remains outside this obstruction. The leakage floor is a statement about this fixed compact profile construction, not about absence of physical resonances or higher-rank normalizable excited states.
