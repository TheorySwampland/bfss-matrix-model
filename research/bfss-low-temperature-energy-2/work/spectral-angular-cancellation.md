# Spectral angular cancellation

Status: an exact auxiliary cancellation for the complete Hermitian cross-block color-angular current, including its moving-frame term. It holds for any ordered block partition, unequal gaps, and the balanced fast vacuum or root thermal state, with an arbitrary slow fermion state. Unlike the isolated weighted Casimir, this complete angular term cancels the entire cross-block contact without a width/gap error.

The actual interacting Gibbs density is not replaced by this auxiliary state. The result identifies a full-current combination whose signed correlation must be controlled in that density. The complementary slow angular term, transverse kinetic term, and internal/center cubic correlation remain.

The [entry](../ENTRY.md) was reread in full. This extends [spectral-center current](spectral-center-current.md). Two byproducts are retained below: a uniform estimate for the isolated Casimir with two noncentral blocks, and an exact positive Casimir defect for three or more central blocks. The latter is cancelled by the nongauge part of the complete angular term; it is not an obstruction to the complete auxiliary cancellation.

## Spectral chart

Work on a chart where the spectrum of \(X_1\) is separated into ordered groups of fixed ranks \(n_1,\ldots,n_K\). Let \(P_p(X_1)\) be the corresponding spectral projectors. On the real traceless Hermitian color space set

\[
P_{\mathfrak h}Y=\sum_pP_pYP_p,\qquad
P_{\mathfrak m}=1-P_{\mathfrak h}.
\tag{1}
\]

Here \(\mathfrak h\) is block diagonal and \(\mathfrak m\) is cross block. The projectors are smooth on the chart. In a diagonal frame use \(\lambda_a\) for the eigenvalues; a sum over cross roots contains each pair in different groups once.

Take the spectral gradient \(v=f(X_1)_0\). More generally the argument applies to a gauge-equivariant gradient \(v\) with \([v,X_1]=0\), \(P_{\mathfrak m}v=0\), and symmetric Jacobian \(R_v=Dv\) commuting with \(P_{\mathfrak m}\). Its cross-root eigenvalue is

\[
\omega_{ab}=\frac{v_a-v_b}{\lambda_a-\lambda_b}.
\tag{2}
\]

Besides a scalar spectral function, this includes the arithmetic block-center field

\[
v=\sum_p c_pP_p,\qquad
c_p=\frac{\operatorname{Tr}(P_pX_1)}{n_p}.
\tag{3}
\]

It is the gradient of \(\frac12\sum_p n_pc_p^2\). Its horizontal Jacobian is the orthogonal projection onto the \(K-1\) traceless block-center directions.

The full spinor-averaged kinetic current has the established decomposition

\[
\overline J_{K,v}
=\frac12\operatorname{Tr}_{\rm ad}R_v
+T_{\rm col}+K_{\rm tr},
\qquad
T_{\rm col}=\frac18 O^v\cdot S.
\tag{4}
\]

Put \(L_a=S_{a,v}:=\sum_bS_{ab}v^b\), with \(S_{ab}=-i\sum_\beta[\psi_\beta^a,\psi_\beta^b]/2\). Symmetry of \(R_v\) gives \(\sum_a\partial_aL_a=0\), hence

\[
T_{\rm col}=-\frac1{16}\sum_a\{L_a,p_1^a\}.
\]

Define its Hermitian parts by

\[
\boxed{
T_{\mathfrak m}=-\frac1{16}\sum_a
\{(P_{\mathfrak m}L)_a,p_1^a\},\qquad
T_{\mathfrak h}=-\frac1{16}\sum_a
\{(P_{\mathfrak h}L)_a,p_1^a\}.
}
\tag{5}
\]

Then \(T_{\rm col}=T_{\mathfrak m}+T_{\mathfrak h}\). These definitions retain derivatives of the spectral projectors.

## Gauss identity with the frame term

For a cross root choose

\[
t_{ab,+}=\frac{E_{ab}+E_{ba}}{\sqrt2},\qquad
t_{ab,-}=-\frac{i(E_{ab}-E_{ba})}{\sqrt2},\qquad
H_{ab}=E_{aa}-E_{bb},\qquad
\Delta_{ab}=\lambda_a-\lambda_b.
\]

The formulas are independent of a simultaneous reversal of the root orientation. Write \(A_c=G_c^{\rm tr}+G_c^{\rm F}\), where \(G^{\rm tr}\) is the orbital gauge charge of the other eight matrices. Gauss' law gives

\[
p_{1,ab,+}\Phi=-\frac{A_{ab,-}}{\Delta_{ab}}\Phi,
\qquad
p_{1,ab,-}\Phi=\frac{A_{ab,+}}{\Delta_{ab}}\Phi
\tag{6}
\]

on physical vectors. With momenta placed on the right, the ordered angular expression is

\[
T_{\rm ord}
=\sum_{\rm cross}\frac{
S_{ab,+;v}A_{ab,-}-S_{ab,-;v}A_{ab,+}}
{8\Delta_{ab}}.
\tag{7}
\]

It is not separately Hermitian. The missing term is fixed by the geometry of (1):

\[
\operatorname{div}P_{\mathfrak m}
=-2B,\qquad
B=\sum_{\rm cross}\frac{H_{ab}}{\Delta_{ab}}.
\tag{8}
\]

To verify (8), vary \(X_1\) in each of the two real directions of a cross root. Covariance of the spectral projectors under the compensating infinitesimal gauge rotation gives a contribution \(-H_{ab}/\Delta_{ab}\) from each direction. Block-diagonal variations do not change the group projectors. Summing gives (8).

Since \(P_{\mathfrak m}R_v\) is symmetric, its contraction with the antisymmetric tensor \(S\) vanishes. Therefore

\[
\operatorname{div}(P_{\mathfrak m}L)
=-2S_{B,v}.
\]

Expanding the anticommutator in (5) gives
\(T_{\mathfrak m}=T_{\rm ord}-iS_{B,v}/8\).
Equivalently, the fermion commutator identity

\[
[S_{ab,+;v},G_{ab,-}^{\rm F}]
-[S_{ab,-;v},G_{ab,+}^{\rm F}]
=2iS_{H_{ab},v}
\]

proves the exact physical-space formula

\[
\boxed{
T_{\mathfrak m}
=\sum_{\rm cross}\frac{
\{S_{ab,+;v},A_{ab,-}\}
-\{S_{ab,-;v},A_{ab,+}\}}
{16\Delta_{ab}}.
}
\tag{9}
\]

All terms in (9) are Hermitian. The coefficients commute with \(A_c\), because \(G^{\rm tr}\) differentiates only \(X_{i>1}\), and \(G^{\rm F}\) acts on fermions. Thus (9) includes the frame correction before a fast-state expectation is taken.

There is also a measure interpretation. The cross-gauge Jacobian is
\(\mathcal J_{\rm cross}=\prod_{\rm cross}|\Delta_{ab}|^2\), and
\(\nabla_{\mathfrak h}\log\mathcal J_{\rm cross}=2B\).
The self-adjoint slow momentum for this measure is
\(p_{\rm rad}=p_{\rm flat}-iB\).
Its contribution to the remaining slow angular operator cancels the same ordering term in (7). Formula (5) makes this correction intrinsic, without replacing a radial momentum by a bare derivative.

## Full auxiliary cancellation

Take an even auxiliary fast fermion state with root-diagonal two-point function

\[
\begin{aligned}
\mathbb E_{\rm f}(\psi_{ab,+,\beta}\psi_{ab,+,\gamma})
&=\frac12\delta_{\beta\gamma},\\
\mathbb E_{\rm f}(\psi_{ab,-,\beta}\psi_{ab,-,\gamma})
&=\frac12\delta_{\beta\gamma}.
\end{aligned}
\tag{10}
\]

Different root planes have zero two-point function. The mixed \(+,-\) covariance may have the usual imaginary multiple of \(\Gamma^1\), with a different coefficient for each root. The balanced instantaneous fast vacuum and every independent root thermal state have these properties, including unequal gaps. Partial expectation leaves the slow fermions as operators.

Set \(\zeta_\beta=v\cdot\psi_\beta^{\rm slow}\) and
\(\eta_{ab,\beta}=H_{ab}\cdot\psi_\beta^{\rm slow}\). The only contributing part of \(G^{\rm F}_{ab,\mp}\) in the products below contains one fast and one slow fermion. Its part with two fast fermions gives three fast fermions in total and vanishes by parity. Direct CAR contraction gives

\[
\begin{aligned}
\mathbb E_{\rm f}
(S_{ab,+;v}G_{ab,-}^{\rm F})
&=-\frac12\sum_\beta\zeta_\beta\eta_{ab,\beta},\\
\mathbb E_{\rm f}
(S_{ab,-;v}G_{ab,+}^{\rm F})
&=+\frac12\sum_\beta\zeta_\beta\eta_{ab,\beta}.
\end{aligned}
\tag{11}
\]

The mixed \(+,-\) covariance contributes nothing: its coefficients would be \(f_{-,u,-}\) or \(f_{+,u,+}\), both zero. Therefore (11) is independent of the thermal occupation of each fast root. The adjoint products reverse the order of \(\zeta,\eta\), and
\(\{\zeta_\beta,\eta_{ab,\gamma}\}=(v_a-v_b)\delta_{\beta\gamma}\).
The \(G^{\rm tr}\) terms have zero fast expectation by parity. Substitution into (9) proves

\[
\boxed{
\mathbb E_{\rm f}T_{\mathfrak m}
=-\sum_{\rm cross}\frac{v_a-v_b}{\lambda_a-\lambda_b}
=-\frac12\operatorname{Tr}_{\rm ad}(P_{\mathfrak m}R_v).
}
\tag{12}
\]

This is a partial-expectation identity on arbitrary slow fermions. No four-fast-fermion Wick calculation is needed. If one instead starts from the ordered expression (7), it produces the extra term
\(-\sum_{\rm cross,\beta}[\zeta_\beta,\eta_{ab,\beta}]/(16\Delta_{ab})\);
(8) cancels it exactly. Discarding that term without the frame correction would not be a valid operator reduction.

The remaining kinetic expression is consequently

\[
\boxed{
\mathbb E_{\rm f}\overline J_{K,v}
=\frac12\operatorname{Tr}_{\rm ad}(P_{\mathfrak h}R_v)
+\mathbb E_{\rm f}(T_{\mathfrak h}+K_{\rm tr}).
}
\tag{13}
\]

For the arithmetic center field (3), the explicit contact in (13) is exactly \((K-1)/2\). For a staircase constant throughout every retained band, its horizontal Jacobian is zero inside that chart. Neither statement removes the slow angular or transverse current. In particular, these operators still couple center fermions to internal momenta. Derivatives of a moving fast state in the remaining \(p_1\) term stay inside \(\mathbb E_{\rm f}T_{\mathfrak h}\); (13) does not identify that term with a free center current.

The expectation in (12) is taken after the Gauss reduction. It is an auxiliary operation, not an assertion that the original singlet Gibbs density factors into fast and slow states. Equation (5), and hence the full current combination

\[
\mathcal E_{\mathfrak m}
=\frac12\operatorname{Tr}_{\rm ad}(P_{\mathfrak m}R_v)
+T_{\mathfrak m},
\qquad
\mathbb E_{\rm f}\mathcal E_{\mathfrak m}=0,
\tag{14}
\]

remains a concrete actual-state target. Its Gibbs expectation includes fast/slow fermion correlations and the mixed orbital/fermion correlation in (9). The internal cubic term recorded in the preceding note is untouched.

## Noncentral two-block Casimir

The isolated Casimir has a useful uniform estimate even though (12) is stronger for the complete angular term. Take two ordered blocks with

\[
\lambda_a=c_A+\delta_a,\qquad
\lambda_b=c_B+\delta_b,\qquad
R=c_A-c_B>2A,\qquad |\delta_a|,|\delta_b|\le A,
\qquad g=R-2A.
\]

Let \(v\) be constant on each block, put \(q=v_A-v_B\ge0\),
\(\omega_{ab}=q/(\lambda_a-\lambda_b)\), and \(\omega_0=q/R\).
Let \(D\) multiply both real directions of each cross root by \(\omega_{ab}\).
Define

\[
r_a=\sum_{b\in B}\omega_{ab},\qquad
c_b=\sum_{a\in A}\omega_{ab},\qquad
H_\omega=\operatorname{diag}\bigl((r_a)_{a\in A},(-c_b)_{b\in B}\bigr).
\tag{15}
\]

With the original Yukawa convention and the slow fermions only, the exact vacuum identity is

\[
\boxed{
\mathbb E_{\rm f,\infty}(G^{\rm F}\cdot DG^{\rm F})
=4N\operatorname{Tr}_{\mathfrak m}D-F_{\rm slow}(H_\omega).
}
\tag{16}
\]

For example, writing \(A_u\) for the slow adjoint action on the cross-root space and \(J\) for its complex structure, the antisymmetric contraction has coefficient

\[
-\frac12\operatorname{Tr}_{\mathfrak m}
(D[A_u,A_v]J)
=f_{uvw}H_\omega^w.
\]

The symmetric contraction gives \(4N\operatorname{Tr}D\). This proves (16), including the sign in the stipulated Yukawa convention.

Thus the contact/Casimir remainder
\(\mathcal R_\infty=\sum_{a,b}\omega_{ab}
-(8N)^{-1}\mathbb E_{\rm f,\infty}(G^{\rm F}\cdot DG^{\rm F})\)
has the exact normalized norm

\[
\boxed{
\frac{\|\mathcal R_\infty\|}{N^2}
=\frac{
\sum_{a<a'}|r_a-r_{a'}|
+\sum_{b<b'}|c_b-c_{b'}|}
{N^3}.
}
\tag{17}
\]

Each internal root supplies sixteen commuting Majorana bilinears to
\(F_{\rm slow}(H_\omega)\), giving its norm \(8\) times the sum in (17).
If \(|\omega_{ab}-\omega_0|\le\delta\omega\), rank counting gives

\[
\frac{\|\mathcal R_\infty\|}{N^2}
\le\frac{n_An_B(N-2)}{N^3}\delta\omega
\le\frac{\delta\omega}{4}.
\]

For the displayed divided differences,
\(|r_a-r_{a'}|\le qn_B|\delta_a-\delta_{a'}|/g^2\), and similarly for columns. Consequently

\[
\boxed{
\frac{\|\mathcal R_\infty\|}{N^2}
\le\frac{qA\,n_An_B(N-2)}{N^3g^2}
\le\frac{qA}{4g^2}
\le\omega_0\frac AR\quad(R\ge4A).
}
\tag{18}
\]

At auxiliary inverse temperature \(\beta\), put
\(t_{ab}=\tanh(\beta(\lambda_a-\lambda_b)/2)\).
The slow quadratic remainder has internal-root coefficients

\[
\kappa^A_{aa'}=\sum_b
(\omega_{ab}t_{a'b}-\omega_{a'b}t_{ab}),\qquad
\kappa^B_{bb'}=-\sum_a
(\omega_{ab}t_{ab'}-\omega_{ab'}t_{ab}).
\]

At zero temperature these are the eigenvalue differences in (15). At finite temperature they need not come from a single diagonal matrix, but the normalized norm \(\|\mathcal R_\beta\|/N^2\) is still the sum of their absolute values divided by \(N^3\). Since \(1-t_{ab}\le2e^{-\beta g}\), one obtains

\[
\boxed{
\frac{\|\mathcal R_\beta-\mathcal R_\infty\|}{N^2}
\le\frac{\omega_{\max}}2e^{-\beta g},
\qquad \omega_{\max}=\frac qg,
}
\tag{19}
\]

and therefore

\[
\frac{\|\mathcal R_\beta\|}{N^2}
\le\omega_0\left(\frac AR+e^{-\beta(R-2A)}\right)
\quad(R\ge4A).
\tag{20}
\]

These bounds are uniform in rank and act on arbitrary slow fermions after the auxiliary fast partial expectation. The full angular combination (12) has zero remainder even here; (18)–(20) quantify what is left if only its adjoint Casimir projection is retained.

## Multiblock Casimir defect

For ordered central blocks \(c_1<\cdots<c_K\), let
\(\omega_{pq}=(v_q-v_p)/(c_q-c_p)\) and
\(M_{pq}=n_p+n_q+2\sum_{p<r<q}n_r\).
The exact vacuum compression of the whole real block-pair charge square is

\[
\boxed{
\mathbb E_{\rm f,\infty}
\sum_{c\in\mathfrak m_{pq}}(G_c^{\rm F})^2
=8n_pn_qM_{pq}\,\mathbf1_{\rm slow}.
}
\tag{21}
\]

Scalarity is asserted after summing the complete block-pair space, not necessarily for each individual generator in a nonabelian block.

To derive (21), split \(G_c^{\rm F}=X_c+Y_c\) into terms with one slow and one fast fermion, and terms with two fast fermions. Odd fast parity removes the mixed product. The symmetric covariance in \(\sum_cX_c^2\) gives \(8n_pn_q(n_p+n_q)\); the slow adjoint Casimir on
\(\operatorname{Hom}(\mathbb C^{n_q},\mathbb C^{n_p})\) is \(n_p+n_q\).
Its antisymmetric covariance is a trace
\(\operatorname{Tr}_{\mathfrak m_{pq}}(J[A_u,A_v])/2=0\),
so no slow bilinear remains.

For \(Y_c^2\), a third block strictly between \(p,q\) contributes \(16n_pn_qn_r\); a block outside their interval contributes zero. In a \(\Gamma^1\) eigenbasis, the two cases are respectively a fast pair-creation/annihilation term and a number-conserving bilinear annihilating the vacuum. Counting the sixteen spin components proves (21).

It follows that the contact left after the Casimir alone is

\[
\boxed{
\mathbb E_{\rm f,\infty}
\left[
\sum_{p<q}n_pn_q\omega_{pq}
-\frac1{8N}G^{\rm F}\cdot D_fG^{\rm F}
\right]
=\frac1N\sum_{p<q<r}n_pn_qn_r
(\omega_{pq}+\omega_{qr}-\omega_{pr})\mathbf1_{\rm slow}.
}
\tag{22}
\]

For a nondecreasing spectral function each triple bracket is nonnegative, because

\[
\omega_{pq}+\omega_{qr}-\omega_{pr}
=\frac{(c_r-c_q)\omega_{pq}+(c_q-c_p)\omega_{qr}}{c_r-c_p}.
\]

For \(v_p=c_p\), (22) is \(e_3(n_1,\ldots,n_K)/N\). With all singleton blocks it equals \((N-1)(N-2)/6\), and three macroscopic blocks already give an \(O(N^2)\) value.

This positive defect does not survive in the complete auxiliary current: (12) shows that the corresponding nongauge angular contribution supplies exactly its negative. Thus retaining the entire Hermitian color-angular term is essential. The actual Gibbs estimate must control the complete combination (14), together with the slow and potential terms, rather than infer cancellation from a weighted gauge Casimir alone.
