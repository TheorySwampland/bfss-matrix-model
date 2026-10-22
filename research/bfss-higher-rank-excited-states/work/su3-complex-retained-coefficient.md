# SU(3) complex retained coefficient

Date: 2026-10-22. Batch: 077. This note proves a numerical holomorphic bound for the literal homogeneous leading retained supercharge coefficient in the actual binary \(2+1\) chart. It includes the prescribed positive-overlap phase, leading physical orbit and density terms, and the uncut quadratic fast moment.

The coefficient inventory is [fixed-rank retained supercharge](fixed-rank-retained-supercharge.md), equations (6)–(16). The real phase is [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), equation (23), quantified in [explicit fast-vacuum derivative](su3-explicit-fast-vacuum-derivative.md). The underlying normal-coordinate formulas are those of [explicit binary normal geometry](su3-explicit-binary-normal-geometry.md). The research [entry](../ENTRY.md) was read fully. No prior calculation is rerun.

## Bound and analytic convention

Fix a real center \(C\) with \(|C|=1\), and complexify the twenty-seven real child coordinates:
\[
B\in\mathbb C^{27},\qquad |B|\le1/64,\qquad
\omega=\sqrt{3/2}.
\tag{1}
\]
The norm of \(B\) is the complex Euclidean norm induced by the real trace-orthonormal basis. All coordinate matrices are continued with transpose, not adjoint:
\[
S=L^tL,\qquad \Pi=I-LS^{-1}L^t.
\]
The principal square-root branches agree with the positive real branches at \(B=0\). Hermitian norms are used only to estimate these holomorphic matrices.

Let \(\mathfrak a_\alpha(C,B)\) be the actual uncut degree-minus-one leading retained multiplier, normalized at \(|C|=1\). Then
\[
\boxed{\displaystyle
\sup_{|B|\le1/64}\|\mathfrak a_\alpha(C,B)\|
\le23540<65536=2^{16}.}
\tag{2}
\]
The bound is uniform in the real unit center and in the supercharge index. The finite slow Clifford module is retained completely.

## Fermion continuation and actual phase

Let \(F_0=F_f(C)\), and let \(P_0\) be its fast many-body ground projection. Its lowest eigenvalue is \(e_0=-16\omega\), and its gap is \(\omega\). For complex \(B\), the linear perturbation satisfies
\[
\|F_f(C+B)-F_0\|\le12\sqrt2\,|B|<17/64.
\tag{3}
\]
This follows by complexification of the real quadratic-fermion bound \(12|B|\); it requires no Fock-space matrix construction.

Use the Riesz circle \(|z-e_0|=\omega/2\). Since
\[
3/5<\omega/2<5/8,\qquad
3/5-17/64=107/320>1/3,
\]
the perturbed resolvent is bounded by \(3\) on the entire circle. Its projection \(P_F(B)\) is holomorphic, has rank one, and obeys
\[
\|P_F\|\le2,\qquad
\|P_F-P_0\|\le51/64.
\tag{4}
\]
The second estimate uses the resolvent identity and the unperturbed resolvent norm \(2/\omega\) on the circle.

Let \(u_C=\Omega_C\) be the prescribed scalar-center unit section, and \(\ell_C=\Omega_C^*\) its reference dual at real \(C\). Define
\[
p(B)=\ell_CP_F(B)u_C,\qquad
\chi_F(B)=\frac{P_F(B)u_C}{\sqrt{p(B)}},\qquad
\eta_F(B)=\frac{\ell_CP_F(B)}{\sqrt{p(B)}}.
\tag{5}
\]
The only adjoint in this definition is the fixed real-center reference dual; the complex projection is never adjointed. Equation (4) gives
\[
|p-1|\le51/64,\qquad |p|\ge13/64,\qquad
|p|^{-1/2}\le9/4.
\tag{6}
\]
Thus the branch with \(\sqrt p=1\) at \(B=0\) is holomorphic throughout the ball. Idempotence gives \(\eta_F\chi_F=1\), and
\[
\|\chi_F\|,\ \|\eta_F\|\le5.
\tag{7}
\]
For real \(B\), \(p=\|P_F\Omega_C\|^2\), so (5) is exactly the actual positive-overlap section and its adjoint. It introduces no replacement phase.

The first derivatives used below include all thirty-six slow directions, both center and child. They are extended complex linearly at the fixed real center. The real bounds \( \|dF_f\|\le24\) and \(\|du_C\|,\|d\ell_C\|\le8\) from the real phase module give
\[
\|D_vF_f\|\le34,\qquad
\|D_vu_C\|,\ \|D_v\ell_C\|\le12
\quad(|v|=1,\ v\in\mathbb C^{36}).
\]
Differentiating the Riesz integral, with its contour held fixed at the center in question, gives
\[
\|D_vP_F\|\le(5/8)\cdot3^2\cdot34<192,\qquad
|D_vp|\le240.
\tag{8}
\]
Consequently
\[
\begin{aligned}
\|D_v\chi_F\|
&\le(192+24)\frac94
+\frac12\cdot2\cdot240\left(\frac94\right)^3\\
&<4096.
\end{aligned}
\]
The identical estimate holds for the dual:
\[
\boxed{\qquad
\|D_v\chi_F\|,\ \|D_v\eta_F\|\le4096
\quad(|v|=1,\ v\in\mathbb C^{36}).\qquad}
\tag{9}
\]
This differentiates the actual normalized formula, including its phase. Center derivatives of the real reference and its dual are included. The resulting derivatives are holomorphic functions of \(B\).

## Complex normal matrix

In the external real color space of dimension four, write \(L=L_C+L_B\). The scalar map has singular values \(\omega\). The real identity \(\|L_B\|=|B|/\sqrt2\), followed by complexification, gives
\[
\|L_B\|\le|B|\le1/64,\qquad \|L\|\le4/3.
\]
Therefore
\[
\|S-\omega^2I\|
\le2\omega/64+1/4096
\le161/4096<1/25.
\tag{10}
\]
The Neumann series and the square-root series give
\[
\|S^{-1}\|\le7/10,\qquad
\|S^{1/2}-\omega I\|\le1/25,\qquad
\|S^{1/2}\|\le4/3.
\tag{11}
\]
Indeed the relative perturbation of \(S\) is below \(1/32\), and the absolute coefficient series for \(\sqrt{1+z}-1\) is bounded by \(|z|\) there.

Let \(Q=\Pi_C\), the real orthogonal scalar-normal projection. Expanding the difference of \(LS^{-1}L^t\) and \(L_C(\omega^{-2}I)L_C^t\) gives
\[
\|\Pi-Q\|
\le\frac7{480}+\frac7{225}+\frac5{384}
=\frac{1691}{28800}<\frac1{16}.
\tag{12}
\]
Here \(\|S^{-1}-\omega^{-2}I\|\le7/375\) was used.

The analytic Kato intertwiner is
\[
\mathcal U=
\bigl[\Pi Q+(I-\Pi)(I-Q)\bigr]
\bigl[I-(\Pi-Q)^2\bigr]^{-1/2}.
\tag{13}
\]
It satisfies \(\mathcal U^t\mathcal U=I\). From (12),
\[
\|\mathcal U-I\|
\le\frac{273}{4096}<\frac1{14},\qquad
\|\mathcal U\|,\|\mathcal U^t\|\le9/8.
\]
Its restriction \(T\) to \(N_C\) is the transpose-analytic continuation of the actual canonical normal isometry.

On the fixed thirty-two-dimensional space \(N_C\), put
\[
\widehat\Omega=T^t(I_9\otimes S^{1/2})T.
\]
Since \(T^tT=I\),
\[
\|\widehat\Omega-\omega I\|
\le(9/8)^2/25<1/16.
\]
In particular,
\[
\boxed{\displaystyle
\operatorname{Re}\widehat\Omega\ge91/80,\qquad
\|\widehat\Omega^{-1}\|\le1,\qquad
\|\widehat\Omega\|\le4/3,\qquad
\|LS^{-1}\|<1.}
\tag{14}
\]
These bounds justify the convergent complex Gaussian and its analytic normalization. Its ambient bilinear second moment is
\[
M_Y=\tfrac12T\widehat\Omega^{-1}T^t,\qquad
\|M_Y\|\le81/128<1,\qquad
\operatorname{rank}M_Y\le32.
\tag{15}
\]
No conjugate covariance is substituted for this analytic moment.

## Literal leading term

The actual leading multiplier can be bounded as the sum of four literal pieces:

* The fermion Berry coefficient, formed from \(\eta_F\,d_b\chi_F\).
* The leading physical orbit term, compressed with \(\eta_F,\chi_F\).
* The leading slow density multiplier from \(j_0=(\det S)^{1/2}\).
* The quadratic fast-bracket expectation with the uncut covariance (15).

The scalar part of the orbit contraction cancels the density term identically. Bounding the two terms separately below is therefore conservative. The bosonic Berry coefficient and the normal-rotation expectation are zero. Their real identities continue holomorphically with transpose Gaussian normalization. No discarded term is supplied by an assumed superalgebra cancellation.

### Berry coefficient

Equations (7) and (9) give
\[
|\,\eta_FD_v\chi_F\,|\le20480
\quad\text{for every unit }v\in\mathbb C^{36}.
\tag{16}
\]
This is the norm of the full complex slow covector, not a coordinatewise bound. There is no missing factor of thirty-six.

For a fixed supercharge index, the thirty-six vectors
\[
q\otimes\gamma^ie_\alpha,\qquad
q\in\text{an orthonormal basis of }\mathfrak k,\quad 1\le i\le9,
\]
are orthonormal in the slow real fermion space. For the same color this follows from the reality and Clifford relations of the gamma matrices; for distinct colors it follows from color orthogonality. With \(\{\theta_A,\theta_B\}=\delta_{AB}\), real Clifford contraction has norm \(|v|/\sqrt2\). For complex \(v=x+iy\),
\[
\|\theta(v)\|\le(|x|+|y|)/\sqrt2\le|v|.
\]
Thus complex Clifford contraction costs at most one, and
\[
\|\mathcal B_\alpha\|\le20480.
\tag{17}
\]

### Physical orbit and density

The exact leading orbit operator is
\[
Q_{\alpha,0}^{\mathrm{orb}}
=\sum_{A=1}^4\theta_f(v_A)\,\eta(n_A),\qquad
v_A=\mathcal R_\alpha LS^{-1}n_A,
\tag{18}
\]
where \(\mathcal R_\alpha\) inserts the spatial gamma column and is an isometry. Equation (14) gives \(|v_A|<1\).

The physical Gauss generator \(\eta(n_A)\) is imposed only after the exact coordinate inversion. Its one-particle matrix on all 128 real SU(3) fermions is \(\operatorname{ad}(n_A)\otimes I_{16}\). For trace-unit \(n_A\), the adjoint Casimir six gives squared Hilbert–Schmidt norm \(96\). The Majorana quadratic norm therefore obeys
\[
\|\eta(n_A)\|\le\tfrac14\sqrt{128}\sqrt{96}
=16\sqrt3<28.
\tag{19}
\]
This includes both fast and slow fermions. It is not a bound on an arbitrary ungauged orbital derivative.

The four terms in (18) consequently have total norm at most \(112\). Compression by the actual analytic section and dual costs at most \(5\cdot5\), so
\[
\|\eta_FQ_{\alpha,0}^{\mathrm{orb}}\chi_F\|\le2800.
\tag{20}
\]

For a unit complex slow direction, \(\|dL\|\le2\), whence
\[
\|dS\|\le16/3,\qquad
|d\log j_0|
=\left|\tfrac12\operatorname{Tr}(S^{-1}dS)\right|
\le2\cdot\frac7{10}\cdot\frac{16}{3}<8.
\]
This is again a full covector norm. The density coefficient is one half of its Clifford contraction, giving
\[
\|\mathcal D_\alpha\|\le4.
\tag{21}
\]

### Quadratic fast moment

For a real external tuple \(Y\), the actual quadratic charge polynomial is
\[
\mathfrak q_\alpha(Y)
=-\sum_{i<j}\theta_s([Y_i,Y_j]_{\mathbb R})
(\gamma^{ij}e_\alpha).
\]
In the binary chart the bracket is in the slow color algebra. The commutator norm bound and the CAR normalization give
\[
\|\mathfrak q_\alpha(Y)\|
\le\sum_{i<j}|Y_i||Y_j|\le4|Y|^2.
\]
Real polarization then gives, for its complexification,
\[
\|\mathfrak q_\alpha(Z)\|\le8|Z|^2.
\tag{22}
\]
Apply a Takagi decomposition to the complex symmetric covariance \(M_Y\). Its rank is at most thirty-two and its norm is below one, by (15). Contracting the polynomial with that covariance therefore gives
\[
\|\mathcal Q_\alpha\|
\le8\|M_Y\|_{\mathrm{tr}}\le256.
\tag{23}
\]
The fast fermion contraction contributes exactly \(\eta_F\chi_F=1\). Thus no additional factor from the fermion section is required in (23).

## Sum and scope

Combining the literal estimates,
\[
\boxed{\displaystyle
\|\mathfrak a_\alpha(C,B)\|
\le20480+2800+4+256
=23540<2^{16}.}
\tag{24}
\]
The scalar orbit/density cancellation, zero bosonic Berry expectation and zero skew normal-rotation expectation agree with the actual real formulas and are preserved by holomorphic continuation. The continued phase restricts exactly to the prescribed real positive-overlap phase.

Equation (24) is the complex-ball input for a subsequent Cauchy bound on normalized child derivatives and the quantitative SU(2) commuting-curvature step. It concerns the literal homogeneous uncut leading coefficient. Finite-radius metric corrections, cutoff tails and the final retained-graph assembly are separate quantities and are not included by relabeling them as part of the holomorphic leading term.
