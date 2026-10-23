# Full-inertia fermionic current

The regularized gauge-tangent spin current for all nine matrices, together with its assigned scalar contact, is exactly an ordinary commutator of the probe Majorana with an odd cubic fermion operator. Total Gauss law replaces its orbital charge by the total fermion charge; there is no transverse orbital remainder inside this gauge-tangent component. The cubic has a global operator-norm bound of order \(N^{3/2}/R\), without a skew-adjointness assumption on the rectangular inverse.

This note proves algebra and the cubic norm only. The [equivariant Majorana theorem](equivariant-majorana-current.md) supplies the actual thermal estimate for the represented component. The complementary contact, complementary spin current, and potential current remain explicit. No estimate of those terms or of the complete thermal current is asserted.

The [entry](../ENTRY.md) was reread in full. This extends [regularized fermionic angular current](regularized-fermionic-angular-current.md) from one distinguished matrix to the full configuration. The AI forum is closed and no partner unit is used.

## Full gauge filter

Let \(\mathfrak h\) be the real Hilbert space of traceless Hermitian \(N\times N\) matrices, with \(\operatorname{Tr}(t_at_b)=\delta_{ab}\). Put \(\mathcal Q=\mathfrak h^9\), write \(\mu=(I,a)\) for a configuration index, and use

\[
\mathsf D_X=-i\operatorname{ad}_X,\qquad
(A_Xh)_I=\mathsf D_{X_I}h,\qquad
\mathcal I_X=A_X^*A_X.
\]

For \(R>0\), define

\[
J_R=(\mathcal I_X+R^2I)^{-1}A_X^*:\mathcal Q\longrightarrow\mathfrak h,
\qquad
P_g=A_XJ_R,\qquad P_h=I-P_g.
\tag{1}
\]

These are smooth and gauge equivariant. The singular-value formula \(u\mapsto u/(u^2+R^2)\) gives

\[
\boxed{\|J_R\|\le\frac1{2R},\qquad 0\le P_g\le I.}
\tag{2}
\]

The notation \(P_g\) denotes a soft gauge filter; it is not generally idempotent. No positive lower bound on the gauge inertia is assumed.

Let \(B:\mathcal Q\to\mathcal Q\) be a smooth equivariant gradient field. Thus \(DB=(DB)^*\), and equivariance gives

\[
DB\,A_X=A_B.
\tag{3}
\]

Use real symmetric \(\operatorname{Spin}(9)\) gamma matrices, and define

\[
\sigma_{\alpha,Ia}=\sum_{\beta=1}^{16}\Gamma^I_{\alpha\beta}\psi_\beta^a,
\qquad
\zeta_\alpha=\sum_{I,a}B_I^a\sigma_{\alpha,Ia},
\qquad
L_{\alpha,\mu}=-\frac i2[\sigma_{\alpha,\mu},\zeta_\alpha].
\tag{4}
\]

For each fixed \(\alpha\), the nine row vectors \(\Gamma^I_{\alpha\cdot}\) are orthonormal. Consequently

\[
\{\sigma_{\alpha,\mu},\sigma_{\alpha,\nu}\}=\delta_{\mu\nu}.
\tag{5}
\]

The field \(L_\alpha\) is Hermitian. Symmetry of \(DB\) implies \(\operatorname{div}L_\alpha=0\).

## Contact and Hermitian reduction

With \(P_\mu=-i\partial_\mu\), the spinor-averaged kinetic probe current is

\[
\begin{aligned}
J_{K,B}
&=\frac1{16}\sum_\alpha
i\left[\sum_\mu\sigma_{\alpha,\mu}P_\mu,\zeta_\alpha\right]\\
&=\frac12\operatorname{Tr}_{\mathcal Q}(DB)
-\frac1{16}\sum_{\alpha,\mu}\{L_{\alpha,\mu},P_\mu\}.
\end{aligned}
\tag{6}
\]

Assign to the gauge-filtered part

\[
\mathcal C_g=\frac12\operatorname{Tr}_{\mathcal Q}(P_gDB)
=\frac12\operatorname{Tr}_{\mathfrak h}(J_RA_B),
\qquad
T_g=-\frac1{16}\sum_{\alpha,\mu}
\{(P_gL_\alpha)_\mu,P_\mu\}.
\tag{7}
\]

The trace identity follows from (3). It does not require \(P_g\) and \(DB\) to commute.

In the unit's convention the total bosonic gauge generator is

\[
G_a^{\rm orb}=\sum_{I,b,c}f_{abc}X_I^bP_I^c
=-(A_X^*P)_a,
\qquad
G_a^{\rm orb}+G_a^{\rm F}=0
\quad\text{on physical singlets}.
\tag{8}
\]

Each column of \(A_X\) is a divergence-free linear rotation field. Therefore, writing \(H_{\alpha,a}=(J_RL_\alpha)_a\),

\[
\sum_\mu\{(A_XH_\alpha)_\mu,P_\mu\}
=\sum_a\{H_{\alpha,a},(A_X^*P)_a\}.
\]

The color vector \(H_\alpha\) is gauge equivariant, so
\(\sum_a[G_a^{\rm orb}+G_a^{\rm F},H_{\alpha,a}]=0\). Applying this contracted covariance identity and (8) to physical vectors proves the exact Hermitian reduction

\[
\boxed{
T_g=-\frac1{16}\sum_{\alpha,a}
\{(J_RL_\alpha)_a,G_a^{\rm F}\}
\quad\text{on physical singlets}.
}
\tag{9}
\]

This step retains derivatives of the moving gauge filter. Replacing only a rightmost momentum by Gauss law without the contracted covariance identity would not justify the anticommutator formula.

## Ordinary commutator

Define the real linear fermion fields

\[
\tau_{\alpha,a}
=\sum_\mu(J_R)_{a\mu}\sigma_{\alpha,\mu},
\qquad
K_{\alpha,R}
=\frac i{16}\sum_a\{\tau_{\alpha,a},G_a^{\rm F}\}.
\tag{10}
\]

The operator \(K_{\alpha,R}\) is gauge invariant, odd and anti-Hermitian. Its Clifford grade is exactly three: the anticommutator of a linear Majorana and a quadratic fermion generator cancels the linear contractions.

For any linear Majoranas \(\zeta,\tau\) and even \(G\), with \(\{\zeta,\tau\}\) scalar, direct multiplication gives

\[
\boxed{
[\zeta,\{\tau,G\}]
=-\{[\tau,\zeta],G\}+\{[G,\tau],\zeta\}.
}
\tag{11}
\]

No orthogonality condition \(\{\zeta,\tau\}=0\) is needed. In the convention

\[
G_a^{\rm F}=-\frac i2\sum_{\gamma,b,c}
f_{abc}\psi_\gamma^b\psi_\gamma^c,
\qquad
[G_a^{\rm F},\psi_\beta^d]=i\sum_e f_{ade}\psi_\beta^e,
\]

the spin trace \(\sum_{\alpha,\beta}\Gamma^I_{\alpha\beta}\Gamma^J_{\alpha\beta}=16\delta_{IJ}\) gives

\[
\boxed{
\sum_{\alpha,a}\{[G_a^{\rm F},\tau_{\alpha,a}],\zeta_\alpha\}
=16i\operatorname{Tr}_{\mathfrak h}(J_RA_B).
}
\tag{12}
\]

Indeed, the scalar contraction before the spin sum is
\(i(J_R)_{a,Id}f_{ade}B_J^e\Gamma^I_{\alpha\beta}\Gamma^J_{\alpha\beta}\), and \((A_B)_{Id,a}=f_{ade}B_I^e\).

Since \((J_RL_\alpha)_a=-i[\tau_{\alpha,a},\zeta_\alpha]/2\), equations (9)–(12) yield

\[
T_g=-\frac12\sum_\alpha[\zeta_\alpha,K_{\alpha,R}]
-\frac12\operatorname{Tr}_{\mathfrak h}(J_RA_B).
\]

Thus the complete gauge-tangent fermionic combination is

\[
\boxed{
\mathcal E_g:=\mathcal C_g+T_g
=-\frac12\sum_{\alpha=1}^{16}[\zeta_\alpha,K_{\alpha,R}].
}
\tag{13}
\]

This is an ordinary commutator identity on the physical core. It uses the full configuration's total Gauss law and contains every spin channel.

## Rectangular cubic estimate

Let \(V=\mathbb R^{16}\otimes\mathfrak h\) be the real Majorana one-particle space. For fixed \(\alpha\), let \(S_\alpha:V\to\mathcal Q\) be the row-gamma map in (4), and put

\[
M_\alpha=S_\alpha^*J_R^*:\mathfrak h\longrightarrow V.
\]

Equation (5) says \(S_\alpha S_\alpha^*=I_{\mathcal Q}\). Hence

\[
\tau_{\alpha,a}=\psi(M_\alpha e_a),\qquad
\boxed{\|M_\alpha\|=\|J_R\|\le\frac1{2R}.}
\tag{14}
\]

For an arbitrary real map \(M:\mathfrak h\to V\), define the Hermitian exterior cubic

\[
C_\gamma(M)
=-\frac i2\sum_{a,b,c}f_{abc}
\psi(Me_a)\wedge\psi_\gamma^b\wedge\psi_\gamma^c.
\tag{15}
\]

No skew condition on \(M\) is meaningful or needed. The required bound is

\[
\boxed{
\|C_\gamma(M)\|
\le\frac{3\sqrt3}{2}
\sqrt{\frac{3N(N^2-1)}8}\,\|M\|.
}
\tag{16}
\]

Here is a completely positive contraction proof that also covers overlap between the distinguished leg and the other two legs. Start with two independent real adjoint Majorana flavors \(\eta,\xi\), and set

\[
C_0=\sum_a\eta^aG_a^\xi,
\qquad
G_a^\xi=-\frac i2f_{abc}\xi^b\xi^c,
\qquad
c_N=\frac{N(N^2-1)}4.
\]

The one-flavor Casimir and distinct-flavor square identities from the preceding angular-current note are

\[
\sum_a(G_a^\xi)^2=c_NI,
\qquad
C_0^2=\frac{3c_N}{2}I
-\frac12\sum_a(G_a^\eta+G_a^\xi)^2.
\]

Consequently \(\|C_0\|\le\sqrt{3c_N/2}\).

For \(m=\|M\|>0\), define a real map from the two source color copies into \(V\) by

\[
T(\eta(z))=a\,Mz/m,\qquad
T(\xi(z))=b\,\iota_\gamma z,
\qquad
a=\frac1{\sqrt3},\quad b=\sqrt{\frac23},
\tag{17}
\]

where \(\iota_\gamma\) is inclusion of the \(\gamma\)-flavor color space. Its norm is at most one, even when the two ranges overlap, because

\[
TT^*=a^2MM^*/m^2+b^2\iota_\gamma\iota_\gamma^*\le I_V.
\]

A real one-particle contraction induces a unital completely positive Clifford map sending each exterior grade to the corresponding exterior power of that contraction. To see this directly, dilate \(T\) to the isometry \(v\mapsto Tv\oplus(I-T^*T)^{1/2}v\), apply the induced Clifford embedding, and take the tracial conditional expectation over the ancillary modes. Every positive ancillary exterior grade has zero expectation. The resulting map is norm contractive and preserves the stated exterior formula.

It therefore sends \(C_0\) exactly to \(ab^2C_\gamma(M)/m\). Since \(ab^2=2/(3\sqrt3)\), this proves (16). If \(M=0\), the assertion is immediate. This argument replaces the skew-rotation argument used for the equal-spin cubic in the one-matrix note.

Finally, (10) and the pure-grade observation give

\[
K_{\alpha,R}=\frac i8\sum_{\gamma=1}^{16}C_\gamma(M_\alpha).
\tag{18}
\]

Equations (14), (16), and (18) imply the full-module bound

\[
\boxed{
\|K_{\alpha,R}(X)\|
\le\frac9{4\sqrt2}
\frac{\sqrt{N(N^2-1)}}R
\le\frac9{4\sqrt2}\frac{N^{3/2}}R.
}
\tag{19}
\]

This estimate is uniform over the full configuration space, including singular gauge orbits. The row-gamma isometry avoids a separate sum over nine spatial directions. No spectral-band count, fast-vacuum compression, or occupation assumption enters it.

## Exact remaining term

The kinetic decomposition following from (6) and (13) is

\[
J_{K,B}=\mathcal E_g+\mathcal C_h+T_h,
\quad
\mathcal C_h=\frac12\operatorname{Tr}_{\mathcal Q}(P_hDB),
\quad
T_h=-\frac1{16}\sum_{\alpha,\mu}
\{(P_hL_\alpha)_\mu,P_\mu\}.
\tag{20}
\]

All spatial-spin angular terms are already included in the nine-coordinate fields \(L_\alpha\); there is no omitted distinguished-matrix transverse term. For the full supercharge probe, the remaining multiplication current is

\[
J_{L,B}
=-\frac{iN}{32}
\sum_{I,J,K,a,d,\beta,\gamma}
F_{IJ}^aB_K^d(\Gamma^{IJ}\Gamma^K)_{\beta\gamma}
[\psi_\beta^a,\psi_\gamma^d],
\qquad F_{IJ}=-i[X_I,X_J].
\tag{21}
\]

Thus its exact residual is \(\mathcal C_h+T_h+J_{L,B}\). Equations (13) and (19) isolate and bound the cubic for the full gauge-tangent contribution; they do not control this residual or assert an estimate for the whole current.
