# Protected core nonlinear remainder

The absence of a core-color row in the linear selected bracket is an exact Clifford-symbol protection. It does not remove the derivative Yukawa term or the quadratic selected-field contribution to the core curvature. After averaging the sixteen original supercharges, the latter has a useful signed excitation bound which can preserve the coefficient of the intrinsic core Hamiltonian, provided its scalar debt is paid at the cold inverse temperature.

An unrestricted buffer gives a different obstruction already at zero selected field: it shifts the core curvature by a retained quadratic multiplier. That obstruction and the exact linear-column protection are recorded in [protected core curvature obstruction](protected-core-curvature-obstruction.md). The present note derives the derivative and nonlinear remainders, and gives the precise row support after merging the buffer into the core. None of these statements supplies the missing actual moving kinetic comparison.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The existing centered-curvature, physical-normal, and full-Yukawa bounds below are used as inputs without a new review. These deductions have not undergone independent review.

## Color support

Let \(P_0\) be the protected core of rank \(n_0\), let \(P_a\) be halo cells of ranks \(n_a\), and let \(Q\) be the retained buffer. Put
\[
\mathfrak k=\mathfrak{su}(P_0),\qquad
q_h=\sum_a n_a,\qquad
q_b=\operatorname{rank}Q.
\]
The selected color space \(E\) contains every \(P_0\)-to-halo rectangle and may contain halo-to-halo rectangles. It contains neither buffer-incident colors nor diagonal core colors. Write
\[
X=A+Y,\qquad
A=b+V+\beta,
\tag{1}
\]
where \(b\) is diagonal in the core/halo cells, \(V\) has only halo-to-halo components, \(\beta\) contains all buffer-incident components, and \(Y\) is supported on \(E\).
The internal core variable is defined by \(b_{00,I}=c_{0,I}P_0+B_{0,I}\); its scalar center does not enter the core commutators or intrinsic core Hamiltonian.

Use the Hermitian bracket \([X,Y]_R=-i[X,Y]\), and let
\[
(\mathcal L_A Y)_{IJ}
=[A_I,Y_J]_R+[Y_I,A_J]_R.
\tag{2}
\]
Direct block multiplication gives
\[
\boxed{P_{\mathfrak k}\mathcal L_A Y=0.}
\tag{3}
\]
No near field has a core leg, and no selected field has a buffer leg. This is true even when \(\beta\) is arbitrarily large.

For real symmetric \(\mathrm{Cl}(9)\) matrices \(\Gamma^I\), put
\(\Gamma^{IJ}=\frac12[\Gamma^I,\Gamma^J]\).
For a unit spinor \(v\), with \(\{\theta_\alpha^a,\theta_\beta^b\}=\delta_{\alpha\beta}\delta_{ab}\), use the convention
\[
Q_v=N^{-1/2}\sum_{I,a}\theta_a^T\Gamma^Iv\,p_I^a
-N^{1/2}\sum_{I<J,a}\theta_a^T\Gamma^{IJ}v\,[X_I,X_J]_R^a.
\tag{4}
\]
Changing the common convention for the potential sign changes the corresponding Yukawa sign, but not any estimate below.

Both the momentum and potential coefficient vectors of the intrinsic core charge \(Q_{0,v}(B_0)\) lie in \(\mathbb R^{16}\otimes\mathfrak k\). Selected momentum rows lie in \(\mathbb R^{16}\otimes E\), while (3) puts every linear selected potential row in \(\mathbb R^{16}\otimes\mathfrak k^\perp\). Thus the complete frozen fast phase-column space is orthogonal to both parts of the core charge, for every \(v\). Restricting selected momentum to an intrinsic normal subspace preserves this row orthogonality.

This is a statement about coefficient vectors. Operators also differentiate the coefficients, so it does not assert that the differential core and fast operators anticommute.

## Derivative Yukawa term

Let \(T_0\) be the core kinetic term in (4), and let \(L_{\mathrm{lin}}\) be the potential term with \([X_I,X_J]_R\) replaced by \((\mathcal L_A Y)_{IJ}\). For a core basis element \(t_a\), differentiating the linear bracket with respect to \(B_{0,I}^a\) produces the selected core-to-halo color \([t_a,Y_j]_R\).

Define the real spinor matrix
\[
S_j(v)=\sum_I(\Gamma^Iv)(\Gamma^{Ij}v)^T.
\tag{5}
\]
The pointwise Clifford anticommutator vanishes by (3), but the derivative anticommutator is exactly
\[
\boxed{
\{T_0,L_{\mathrm{lin}}\}
=i\sum_{\substack{a\in\mathfrak k,\ b\in E_{0h}\\j}}
\theta_a^T S_j(v)\theta_b\,[t_a,Y_j]_R^b.}
\tag{6}
\]
Here \(E_{0h}\) denotes the selected core-to-halo colors. No buffer or halo-only color contributes to this particular derivative.

For an orthonormal spinor basis \(v_\alpha\), averaging (5) gives
\[
\overline{S_j}:=\frac1{16}\sum_\alpha S_j(v_\alpha)
=-\frac1{16}\sum_I\Gamma^I\Gamma^{Ij}
=-\frac12\Gamma^j.
\tag{7}
\]
There are eight nonzero summands in the last Clifford sum. Hence
\[
\boxed{
\overline{\{T_0,L_{\mathrm{lin}}\}}
=-\frac i2
\sum_{\substack{a\in\mathfrak k,\ b\in E_{0h}\\j}}
\theta_a^T\Gamma^j\theta_b\,[t_a,Y_j]_R^b.}
\tag{8}
\]

This is half of the full core-to-selected Yukawa block. In unrestricted Cartesian selected coordinates, the other half comes from differentiating the quadratic core-output multiplier \(P_{\mathfrak k}[Y,Y]_R\) with the selected kinetic term. The complete mixed block is
\[
F_{\mathfrak k,E}(Y)=
-i\sum_{\substack{a\in\mathfrak k,\ b\in E_{0h}\\j}}
\theta_a^T\Gamma^j\theta_b\,[t_a,Y_j]_R^b
\tag{9}
\]
in the convention (4).

If the selected kinetic term is projected to an intrinsic normal plane, that projected derivative alone need not supply the entire second half. Its missing derivative directions are part of the complete Gauss and moving-coordinate calculation. Formula (8) must not be turned into a claim that the full original Yukawa operator has disappeared, or that its coefficient can be halved. The estimates below retain the original \(F(Y)\) directly.

## Quadratic core output

Set
\[
F^0_{IJ}=[B_{0,I},B_{0,J}]_R,\qquad
C^\beta_{IJ}=P_{\mathfrak k}[\beta_I,\beta_J]_{R,00},
\qquad
C^Y_{IJ}=P_{\mathfrak k}[Y_I,Y_J]_{R,00}.
\tag{10}
\]
Equation (3) gives the exact identity
\[
\boxed{
P_{\mathfrak k}[X_I,X_J]_R
=F^0_{IJ}+C^\beta_{IJ}+C^Y_{IJ}.}
\tag{11}
\]
In matrix entries, before multiplication by \(-i\),
\[
[Y_I,Y_J]_{00}
=\sum_a
\bigl(Y_{I,0a}Y_{J,a0}-Y_{J,0a}Y_{I,a0}\bigr).
\tag{12}
\]
Only core-to-halo selected fields contribute, even when additional halo-to-halo fields are selected.

The sixteen-spinor average of the squared core potential multiplier is exactly
\[
\frac N2\sum_{I<J}
\|F^0_{IJ}+C^\beta_{IJ}+C^Y_{IJ}\|_{\mathrm{HS}}^2.
\tag{13}
\]
For a fixed spinor, the bilinear potential cross instead contains the Gram matrix
\[
N\sum_{\substack{I<J\\K<L}}
\langle F^0_{IJ},C^Y_{KL}\rangle
(\Gamma^{IJ}v)^T(\Gamma^{KL}v).
\tag{14}
\]
Its four-form part need not vanish after color projection. The sixteen-spinor average removes that part and gives the physical curvature cross
\[
\boxed{
C_0(Y)=N\sum_{I<J}\langle F^0_{IJ},C^Y_{IJ}\rangle.}
\tag{15}
\]

There is also a fixed-spinor core-momentum cross with \(C^Y\). Since \(C^Y\) is independent of \(B_0\), it is a scalar first-order term
\[
\{T_0,L_{\mathfrak k}(C^Y)\}
=-\sum_{\substack{a\in\mathfrak k\\I,\ J<K}}
(\Gamma^Iv)^T\Gamma^{JK}v\,
(C^Y_{JK})^a p_I^a.
\tag{16}
\]
Its spinor average is zero, because
\(\operatorname{Tr}(\Gamma^I\Gamma^{JK})=0\).
Thus preserving a particular fixed-spinor square and preserving the averaged intrinsic core Hamiltonian are different algebraic requests. In the raw unrestricted fixed-spinor calculation, a nonzero coefficient in (16) cannot be bounded by a finite scalar error while retaining the same core momentum square with coefficient one and no additional core derivative control.

With unrestricted buffer, (13) is already shifted at \(Y=0\): the baseline curvature is \(F^0+C^\beta\). No bound involving only the internal radius of \(B_0\) controls \(C^\beta\). The frozen protection therefore concerns an affine core row, not the unshifted intrinsic core Hamiltonian. The separate curvature-obstruction note gives the corresponding example in the enlarged ordinary chart; no claim about failure of an original nearest-point class is made here.

## Signed core-curvature budget

This section isolates (15), with the buffer curvature absent or handled separately. It uses the scalar-center normal plane. It does not transplant its centering identity to a noncommuting moving normal plane.

Suppose the core-to-halo scalar gaps satisfy \(r_{0a}\ge\rho\), and
\[
\max_I\|B_{0,I}\|_{\mathrm{op}}\le R,\qquad
S_0=\sum_{I<J}\|F^0_{IJ}\|_{\mathrm{HS}}^2.
\tag{17}
\]
For the contribution of one core-to-halo pair, write
\[
C_{0a}(Y)=\frac N2y_{0a}^TM_{0a}y_{0a},
\qquad
K_{B,0a}
=\frac{|p_{0a}|^2}{2N}
+\frac{Nr_{0a}^2|y_{0a}|^2}{2}
-\frac{16n_0n_a}{2}r_{0a}.
\tag{18}
\]
The established [centered normal curvature](centered-normal-curvature.md) identities, with only the core curvature retained, give
\[
\operatorname{Tr}M_{0a}=0,\qquad
\|M_{0a}\|\le16R^2,\qquad
\operatorname{Tr}M_{0a}^2\le4n_aS_0.
\tag{19}
\]

Fix \(\varepsilon>0\), \(0<\theta<1\), and assume
\[
16R^2\le\theta\varepsilon\rho^2,
\qquad d_\theta=(1+\sqrt{1-\theta})^2.
\tag{20}
\]
The signed oscillator comparison then gives
\[
\boxed{
\pm C_0(Y)\ge
-\varepsilon\sum_aK_{B,0a}
-\frac{S_0}{\varepsilon d_\theta}
\sum_a\frac{n_a}{r_{0a}^3}.}
\tag{21}
\]
This bounds the signed form, not multiplication by \(|C_0(Y)|\). The first-order scalar-center vacuum expectation is zero, which is why the remaining debt is inverse-cubic in the gap.

Since there are thirty-six spatial pairs and
\(\|F^0_{IJ}\|_{\mathrm{HS}}\le2\sqrt{n_0}R^2\),
\[
S_0\le144n_0R^4.
\]
Therefore
\[
\boxed{
\pm C_0(Y)\ge
-\varepsilon K_{B,0h}
-C\frac{n_0q_hR^4}{\varepsilon\rho^3}.}
\tag{22}
\]

Using the coarse radius in this last step converts the entire residual term into a scalar debt. It does not spend any fraction of the core kinetic, potential, or Yukawa operator. Spending only a fraction of the core potential would not be an equivalent replacement.

For the actual frozen noncommuting intrinsic normal quadratic operator, the relevant input is instead [normal Hodge vacuum debt](normal-hodge-vacuum-debt.md), together with its physical quadratic implementation. Under its small-curvature hypothesis and with actual pair gaps comparable to \(r_{0a}\), it includes the original fast fermion mass and gives the exact excitation decomposition below. The bound on \(|E_{\mathrm{vac}}|\) is a sum of nonnegative block-curvature contributions; its core term is
\[
H_f(b)=K_B+K_F+E_{\mathrm{vac}}(b),
\qquad K_B,K_F\ge0,
\]
\[
\mathcal E_{\mathrm{vac},0}
=C S_0\sum_a\frac{n_a}{r_{0a}^3}
\le C\frac{n_0q_hR^4}{\rho^3}.
\tag{23}
\]
If all halo internal curvatures vanish, this core term bounds the full vacuum debt. Otherwise their own terms remain in the bound. Formula (23) does not estimate a quadratic operator with an arbitrary retained buffer background inserted in place of the block-diagonal background used by that theorem.

## Full linear Yukawa budget

The mixed block (9) is only part of the original \(F(Y)\). To retain all fermions, let \(n=n_0+q_h+q_b\), and apply [offblock Yukawa square](offblock-yukawa-square.md) to the partition with one block containing \(P_0+Q\), and the halo cells as the other blocks. Every selected field is offblock for this partition, even though some of its offblock directions are not selected. Its rank defect obeys
\[
\Delta_*=n^2-(n-q_h)^2-\sum_a n_a^2\le2nq_h.
\tag{24}
\]

For any fixed real selected normal subspace and an orthonormal basis \(e_\mu\), the full Yukawa coefficients satisfy
\[
\sum_\mu B(e_\mu)^2\le8064\,n\Delta_*.
\tag{25}
\]
This estimate acts on the complete original adjoint fermion module, including every buffer-incident fermion. Projection to the selected subspace only removes a sum of positive coefficient squares.

If a positive bosonic frequency matrix on that fiber satisfies \(\Omega\ge s>0\), let \(K_B\) be its positive bosonic excitation operator. The exact annihilation-square completion in [physical normal excitation bound](physical-normal-excitation-bound.md) gives, for every \(\eta>0\),
\[
\boxed{
\pm F(Y)\ge-\eta K_B
-\frac{4032\,n\Delta_*}{N\eta s^2}.}
\tag{26}
\]

Thus the derivative Yukawa remainder can be paid from fast excitation without changing the intrinsic core fermion operator, when that positive fast excitation has actually been established. No separate core or fast neutrality assumption enters (26). The retained term \(F(\beta)\) is a different multiplication operator and is not bounded by (26).

## Cold temperature qualification

Even a completed frozen comparison of the form
\[
H\ge H_{\mathrm{core}}+K_{\mathrm{fast}}-E,\qquad
K_{\mathrm{fast}}\ge0,
\tag{27}
\]
only gives, for \(0<\tau\le\beta\),
\[
\boxed{
\beta H\ge
\beta H_{\mathrm{core}}+\tau K_{\mathrm{fast}}-\beta E.}
\tag{28}
\]
Positivity of \(H\) alone does not replace \(\beta E\) by \(\tau E\) while leaving the core coefficient at \(\beta\).

The scalar debt in (21) is generally real. If \(M\ne0\) is traceless and its eigenvalues are \(\mu_l\), then the exact bottom of
\(\varepsilon K_B+(N/2)y^TMy\) is
\[
\frac{\varepsilon r}{2}
\sum_l\left(\sqrt{1+\frac{\mu_l}{\varepsilon r^2}}-1\right)<0.
\tag{29}
\]
Its leading small-curvature term is
\(-\operatorname{Tr}M^2/(16\varepsilon r^3)\).
Thus the condition \(R/\rho\to0\) by itself does not ensure an extensive cold scalar budget. For example, \(R=D^\alpha\), \(\rho\ge cD/\log(\mathrm e+D)^s\), and fixed \(\alpha<3/4\) make the core contribution in (22) uniformly \(O(n_0q_h/\varepsilon)\); merely \(\alpha<1\) does not.

The actual Gauss/Schur map, moving derivatives, affine buffer curvature, retained \(F(\beta)\), and the other nonlinear potential terms remain separate. The moving principal map is analyzed in [protected core Gauss principal](protected-core-gauss-principal.md), which distinguishes its mixed core derivative from a fixed affine core derivative. Equations (21)–(26) are useful controlled remainders, not a proof of (27) for the unrestricted-buffer chart.

## Enlarged-core row defect

There is a useful algebraic reformulation if the old buffer is incorporated into the cold core. Put
\[
\widetilde P=P_0+Q,\qquad
\widetilde{\mathfrak k}=\mathfrak{su}(\widetilde P),\qquad
\mathfrak k_{\mathrm{def}}
=\widetilde{\mathfrak k}\ominus\mathfrak{su}(P_0).
\]
Then
\[
\boxed{
\dim\mathfrak k_{\mathrm{def}}=2n_0q_b+q_b^2.}
\tag{30}
\]
The first summand is the real \(P_0\)-to-\(Q\) rectangle. The second is the \(Q\)-block algebra together with its relative center.

Keep the old selected core-to-halo fields \(Y\), and retain \(Z=Q\)-to-halo fields. Let \(\widetilde B\) be the complete coupled matrix tuple on \(\widetilde P\), including the old \(P_0\)-to-\(Q\) entries. Then, before multiplying by \(-i\), the only enlarged-core entries of \(\mathcal L_A Y\) are
\[
(\mathcal L_A Y)_{IJ,0Q}
=\sum_a
\bigl(Y_{I,0a}Z_{J,aQ}-Y_{J,0a}Z_{I,aQ}\bigr),
\]
\[
(\mathcal L_A Y)_{IJ,Q0}
=\sum_a
\bigl(Z_{I,Qa}Y_{J,a0}-Z_{J,Qa}Y_{I,a0}\bigr).
\tag{31}
\]
Its \(00\) and \(QQ\) blocks vanish. Hence the linear leakage into enlarged-core Clifford rows is supported on only \(2n_0q_b\) real color directions.

The extra affine enlarged-core curvature from the retained external field is
\[
\widetilde P[Z_I,Z_J]\widetilde P,
\]
whose only nonzero block is \(QQ\). Its traceless projection lies in the \(q_b^2\)-dimensional second summand of \(\mathfrak k_{\mathrm{def}}\). In particular it has no \(\mathfrak{su}(P_0)\) component. The old buffer curvature in (11) is now part of the intrinsic coupled enlarged-core commutator \([\widetilde B_I,\widetilde B_J]\), rather than an external shift of \(F^0\).

This is a rank-support statement, not a magnitude or angle estimate. The coefficients in (31) can still be arbitrarily large when \(Z\) is unrestricted, and merging may enlarge the cold core's internal radius. The rank-one magnetic example in [weak kinetic Clifford obstruction](weak-kinetic-clifford-obstruction.md) already shows that a low-rank phase-column defect does not by itself permit a coefficient-one cold kinetic form extraction with a finite scalar error. A rank-weighted frozen heat estimate could use the small defect dimension, but transferring it to the actual coupled core Hamiltonian requires a separate operator or heat comparison. No such transfer is inferred from (30)–(31).
