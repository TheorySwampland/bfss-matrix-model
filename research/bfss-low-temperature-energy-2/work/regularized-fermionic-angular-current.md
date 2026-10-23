# Regularized fermionic angular current

The complete fermionic cross-angular term, together with its contact, is an ordinary commutator of a slow Majorana and a bounded odd cubic operator. Its cubic norm has scale \(N^{3/2}/R\), independently of the number of spectral bands. The direct Majorana KMS estimate therefore controls this entire fermionic combination in the actual Gibbs state.

A smooth root weight makes the result global through all eigenvalue collisions. It retains every fermionic spin and occupation channel, including pair creation, three creation, and number-conserving terms. No full-Yukawa frequency gap, fast-vacuum expectation, or derivative estimate of the cubic operator is needed.

The mixed transverse orbital charge and the complementary part of the kinetic current remain separate. The result does not by itself control the complete current or prove the original low-temperature proposition.

The [entry](../ENTRY.md) was reread in full. The starting Hermitian angular reduction is [spectral angular cancellation](spectral-angular-cancellation.md). The actual-state estimate is the abstract commutator theorem in [smoothed Majorana coherent current](smoothed-majorana-coherent-current.md), equation (22c).

## Soft root weight

Use the real Hilbert space of traceless Hermitian color matrices, with \(\operatorname{Tr}(t_at_b)=\delta_{ab}\). For \(x=X_1\), define the real skew-adjoint operator

\[
\mathsf D_x=-i\operatorname{ad}_x,
\]

and, for \(R>0\), set

\[
\boxed{
P_R=-\mathsf D_x^2(R^2I-\mathsf D_x^2)^{-1},
\qquad
J_R=\mathsf D_x(R^2I-\mathsf D_x^2)^{-1}.
}
\tag{1}
\]

These are globally smooth, color-equivariant functions of \(x\). The operator \(P_R\) is self-adjoint and positive, while \(J_R\) is real skew-adjoint. They annihilate the centralizer of \(x\), and

\[
0\le P_R\le I,\qquad
\boxed{\|J_R\|\le\frac1{2R}.}
\tag{2}
\]

In a diagonal frame, choose one orientation of each unordered root and put

\[
t_{ab,+}=\frac{E_{ab}+E_{ba}}{\sqrt2},\qquad
t_{ab,-}=-\frac{i(E_{ab}-E_{ba})}{\sqrt2},
\qquad H_{ab}=E_{aa}-E_{bb},
\qquad \Delta_{ab}=\lambda_a-\lambda_b.
\]

Then \(\mathsf D_xt_{ab,+}=\Delta_{ab}t_{ab,-}\) and \(\mathsf D_xt_{ab,-}=-\Delta_{ab}t_{ab,+}\). Thus \(P_R\) has root-plane weight

\[
a_R(\Delta)=\frac{\Delta^2}{\Delta^2+R^2},
\]

and \(J_R\) has the real root-rotation coefficient

\[
j_R(\Delta)=\frac{\Delta}{\Delta^2+R^2}
=\frac{a_R(\Delta)}{\Delta}.
\tag{3}
\]

The last expression is extended by zero at \(\Delta=0\). No separated chart or fixed band rank is required.

Let \(v=[g(x)]_0\), initially with \(g\) smooth and globally Lipschitz, and set \(L_g=\operatorname{Lip}(g)\). Its Jacobian \(R_v=Dv\) is symmetric. At a diagonal \(x\), its root-plane eigenvalue is

\[
\omega_{ab}=\frac{v_a-v_b}{\lambda_a-\lambda_b}.
\tag{4}
\]

Its remaining block acts on the Cartan space, on which \(P_R=0\). Consequently \(P_RR_v=R_vP_R\) is symmetric.

## Divergence and Hermitian reduction

Define

\[
B_R=\sum_{a<b}j_R(\Delta_{ab})H_{ab}.
\tag{5}
\]

The exact divergence identity is

\[
\boxed{\operatorname{div}P_R=-2B_R.}
\tag{6}
\]

Here the divergence contracts the derivative coordinate with one matrix index of the symmetric color-space operator. At a simple-spectrum diagonal \(x\), a Cartan perturbation does not rotate the eigenframe, and \(P_R\) annihilates every Cartan vector throughout that diagonal family. Such directions therefore contribute zero to the divergence. An off-diagonal root perturbation has zero first-order eigenvalue variation, so differentiating its weight produces no \(a_R'\) term. Covariance of the frame gives

\[
\bigl(dP_R[t_{ab,+}]\bigr)t_{ab,+}
=-\frac{a_R(\Delta_{ab})}{\Delta_{ab}}H_{ab},
\qquad
\bigl(dP_R[t_{ab,-}]\bigr)t_{ab,-}
=-\frac{a_R(\Delta_{ab})}{\Delta_{ab}}H_{ab}.
\]

Summing proves (6). Smoothness of (1) extends the identity through collisions. In particular, \(B_R=-\tfrac12\operatorname{div}P_R\) has a smooth intrinsic extension there.

Use the fermion convention

\[
S_{ab}=-\frac i2\sum_{\beta=1}^{16}[\psi_\beta^a,\psi_\beta^b],
\qquad
L_a=\sum_bS_{ab}v^b,
\qquad
\zeta_\beta=v\cdot\psi_\beta.
\]

Symmetry of \(P_RR_v\) gives

\[
\operatorname{div}(P_RL)=-2S_{B_R,v}.
\tag{7}
\]

Define the Hermitian angular current

\[
T_R=-\frac1{16}\sum_a\{(P_RL)_a,P_1^a\}.
\tag{8}
\]

On physical singlets, Gauss' law and (7) give the exact reduction

\[
\boxed{
T_R
=\sum_{a<b}\frac{j_R(\Delta_{ab})}{16}
\left(
\{L_{ab,+},G^{\rm tr}_{ab,-}+G^{\rm F}_{ab,-}\}
-\{L_{ab,-},G^{\rm tr}_{ab,+}+G^{\rm F}_{ab,+}\}
\right).
}
\tag{9}
\]

This is the weighted version of the Hermitian angular formula in the source note. The divergence in (7) is precisely its frame term; it has not been dropped. Since \(j_R\) depends only on \(X_1\), it commutes with both charges in (9).

Let \(T_R^{\rm F}\) and \(T_R^{\rm tr}\) be the terms in (9) containing the indicated charges. The contact assigned to this angular component is

\[
\mathcal C_R=\frac12\operatorname{Tr}_{\rm ad}(P_RR_v)
=\sum_{a<b}a_R(\Delta_{ab})\omega_{ab}.
\tag{10}
\]

Define the full fermionic combination

\[
\mathcal E_R^{\rm F}=\mathcal C_R+T_R^{\rm F}.
\tag{11}
\]

## Exact ordinary commutator

For a root Majorana, \(\{\psi_{ab,\pm,\beta},\zeta_\beta\}=0\). Thus

\[
L_{ab,\pm}=-i\sum_\beta\psi_{ab,\pm,\beta}\zeta_\beta.
\tag{12}
\]

For Hermitian \(G,\psi,\zeta\) with \(\{\psi,\zeta\}=0\), direct multiplication gives

\[
\boxed{
[\zeta,\{\psi,G\}]
=-2\{\psi\zeta,G\}+\{[G,\psi],\zeta\}.
}
\tag{13}
\]

The fermionic gauge convention obeys

\[
[G^{\rm F}_{ab,-},\psi_{ab,+,\beta}]
=-i\psi_{H_{ab},\beta},
\qquad
[G^{\rm F}_{ab,+},\psi_{ab,-,\beta}]
=i\psi_{H_{ab},\beta}.
\]

For each spin, the difference of the last terms in (13) is therefore

\[
-2i\{\psi_{H_{ab},\beta},\zeta_\beta\}
=-2i(v_a-v_b).
\tag{14}
\]

Define the odd Hermitian cubic and its anti-Hermitian normalization by

\[
\begin{aligned}
\mathscr L_{\beta,R}
&=\sum_{a<b}j_R(\Delta_{ab})
\left(
\{\psi_{ab,+,\beta},G^{\rm F}_{ab,-}\}
-\{\psi_{ab,-,\beta},G^{\rm F}_{ab,+}\}
\right),\\
K_{\beta,R}&=-\frac i{16}\mathscr L_{\beta,R}.
\end{aligned}
\tag{15}
\]

Substitution of (12)–(14) into (9) gives

\[
T_R^{\rm F}
=-\mathcal C_R
+\frac i{32}\sum_{\beta=1}^{16}
[\zeta_\beta,\mathscr L_{\beta,R}].
\]

Hence the exact identity is

\[
\boxed{
\mathcal E_R^{\rm F}
=-\frac12\sum_{\beta=1}^{16}
[\zeta_\beta,K_{\beta,R}].
}
\tag{16}
\]

This is an ordinary commutator, not a graded one. In particular, it preserves the actual thermal coherence. The scalar contact is exactly the term required by (14); no auxiliary fast expectation has been taken.

The anticommutator of a Majorana and a quadratic fermion generator has pure Clifford degree three: its linear contractions cancel. Therefore every \(K_{\beta,R}\) in (15) is a pure odd cubic. Formula (16) includes all its spin and occupation channels, rather than only its pair or three-creation projection.

## Cubic norm independent of bands

Write

\[
G_a^\gamma=-\frac i2\sum_{b,c}f_{abc}\psi_\gamma^b\psi_\gamma^c,
\qquad G_a^{\rm F}=\sum_{\gamma=1}^{16}G_a^\gamma,
\qquad
\sum_{b,c}f_{abc}f_{dbc}=2N\delta_{ad}.
\]

The one-flavor adjoint Clifford Casimir is scalar:

\[
\sum_a(G_a^\gamma)^2=c_NI,\qquad
c_N=\frac{N(N^2-1)}4.
\tag{17}
\]

The fourth Clifford grade vanishes by Jacobi; the scalar contraction gives the displayed constant.

For a real skew-adjoint color operator \(J\), use exterior Clifford multiplication to define

\[
C_{\beta\gamma}(J)
=-\frac i2\sum_{a,b,c,d}
f_{abc}J_{ad}\,
\psi_\beta^d\wedge\psi_\gamma^b\wedge\psi_\gamma^c.
\tag{18}
\]

For distinct spins,

\[
C_{\beta\gamma}(I)=\sum_a\psi_\beta^aG_a^\gamma.
\]

Clifford multiplication and the Lie commutator give

\[
\begin{aligned}
C_{\beta\gamma}(I)^2
&=\frac{c_N}{2}I-\sum_aG_a^\beta G_a^\gamma\\
&=\frac{3c_N}{2}I
-\frac12\sum_a(G_a^\beta+G_a^\gamma)^2.
\end{aligned}
\tag{19}
\]

Thus its norm is at most \(\sqrt{3c_N/2}\). To insert \(J\), first divide it by \(\|J\|\), apply a real CAR contraction to the \(\beta\) flavor, and leave the \(\gamma\) flavor fixed. A unitary CAR dilation followed by an even ancillary expectation is unital and completely positive. Because (19) contains only one \(\beta\)-flavor factor, it maps the cubic exactly to (18), with no extra contraction. Therefore

\[
\|C_{\beta\gamma}(J)\|
\le\sqrt{\frac{3c_N}{2}}\|J\|,
\qquad \beta\ne\gamma.
\tag{20}
\]

The equal-spin case has the same bound. Its Kostant cubic is

\[
C_{\beta\beta}(I)
=-\frac i2\sum_{a,b,c}f_{abc}\psi_\beta^a\psi_\beta^b\psi_\beta^c,
\]

with exact square

\[
C_{\beta\beta}(I)^2
=\frac3{16}\sum_{a,b,c}f_{abc}^2I
=\frac{3c_N}{2}I.
\tag{21}
\]

The only possible nonscalar grade in this square is four, and Jacobi cancels it. Since \(J\) is skew-adjoint, \(\psi_\beta\mapsto e^{tJ}\psi_\beta\) is an orthogonal CAR rotation, implemented by unitaries. The derivative of the cubic under this rotation is

\[
\delta_JC_{\beta\beta}(I)=3C_{\beta\beta}(J):
\]

the three exterior insertions coincide by antisymmetry of \(f\). The degree-three Bernstein bound along this unitary orbit gives

\[
\|\delta_JC_{\beta\beta}(I)\|
\le3\|J\|\|C_{\beta\beta}(I)\|.
\]

This proves (20) also for \(\beta=\gamma\), without a decoupling or band-count loss.

The coordinate-free form of (15) is

\[
\mathscr L_{\beta,R}
=2\sum_{\gamma=1}^{16}C_{\beta\gamma}(J_R),
\qquad
K_{\beta,R}=-\frac i8\sum_{\gamma=1}^{16}
C_{\beta\gamma}(J_R).
\tag{22}
\]

Equations (2), (20), and (21) prove the global full-module bound

\[
\boxed{
\|K_{\beta,R}(x)\|
\le\sqrt{\frac{3N(N^2-1)}2}\,\|J_R\|
\le\sqrt{\frac38}\frac{N^{3/2}}R.
}
\tag{23}
\]

No color-band decomposition enters this estimate. The cubic retains all sixteen spin contributions to \(G^{\rm F}\).

For comparison, the same proof applies on an arbitrary separated spectral partition to the skew root operator \(J_{\mathfrak m}\) with coefficient \(1/\Delta_{ab}\) on cross roots and zero within blocks. If all retained cross gaps are at least \(G\), then

\[
\boxed{
\|K_{\beta,\mathfrak m}\|
\le\sqrt{\frac32}\frac{N^{3/2}}G,
}
\tag{24}
\]

uniformly in the number and ranks of the bands. The ordinary-commutator identity (16) then holds for the complete hard cross contact and fermionic angular term. The soft construction (1) avoids the need for such a chart.

## Actual Gibbs estimate

The operators \(K_{\beta,R}\) are globally bounded, gauge equivariant, odd, and anti-Hermitian. Their smooth dependence on \(x\) follows from (1) and (22). The direct Majorana KMS theorem requires no estimate of \([H,K_{\beta,R}]\).

Use its notation

\[
t_N=\frac{\langle T\rangle}{N^2},\qquad
v_N=\frac{\langle V\rangle}{N^2},\qquad
w_{\perp,N}=\frac{\langle W_\perp\rangle}{N^2}.
\]

Applying that theorem to (16) and (23), with an arbitrary smoothing parameter \(a>0\), gives the explicit actual-state estimate

\[
\boxed{
\frac{|\langle\mathcal E_R^{\rm F}\rangle_{\beta,s}|}{N^2}
\le\frac{2\sqrt6\,L_g}{R}
\left\{
\beta\left[
\sqrt{t_N+\frac1{4a}}
+\sqrt{v_N+a w_{\perp,N}}
\right]
+\sqrt a
\right\}.
}
\tag{25}
\]

The theorem smooths only the slow Majorana and transfers the Hamiltonian commutator to it by ordinary KMS. Its complete kinetic estimate is the completely positive anti-Wick inequality; its complete Yukawa estimate uses the commutator potential and the Gaussian radius error. Thus (25) includes the actual correlated Gibbs state and every term of that transfer.

The result extends from bounded smooth \(g\) to globally Lipschitz probes of at most linear growth by the clipping argument in the Majorana theorem. Its constants depend only on \(L_g\); the operators in (23) do not depend on the probe amplitude. This includes \(g(u)=u\) and smooth staircase probes with their actual Lipschitz constants retained.

Let \(L(s)=1+\log(1/s)\), and choose

\[
a(s)=\sqrt{\frac{s}{L(s)}}.
\tag{26}
\]

The established actual moments \(t_N+v_N\le C s^{-1/2}L(s)^{1/2}\) and \(w_{\perp,N}\le C L(s)/s\) imply

\[
\boxed{
\frac{|\langle\mathcal E_R^{\rm F}\rangle|}{N^2s}
\le C_I\frac{L_g}{R}\,s^{-5/4}L(s)^{1/4},
}
\tag{27}
\]

uniformly in rank and on the stated compact positive temperature interval \(I\). For bounded \(L_g\) and \(R=s^{-\alpha}\), the envelope is integrable for \(\alpha>1/4\), allowing \(\alpha<1/2\).

For a staircase with spacing \(\mathsf L\) and \(L_g\le C_g\mathsf L/R\), equation (27) becomes

\[
\frac{|\langle\mathcal E_R^{\rm F}\rangle|}{N^2s}
\le C_I\frac{\mathsf L}{R^2}
s^{-5/4}L(s)^{1/4}.
\tag{28}
\]

With \(R=s^{-\alpha}\), \(\mathsf L=s^{-\gamma}\), this is integrable if \(2\alpha-\gamma>1/4\). The choice

\[
\alpha=\frac38,\qquad \gamma=\frac7{16}
\]

has \(\alpha<\gamma<1/2\) and gives the envelope \(Cs^{-15/16}L(s)^{1/4}\). This conclusion now has a cubic estimate uniform in the number of bands; no sum of individual band bounds is used.

## Remaining current

The exact regularized decomposition of the spinor-averaged kinetic current is

\[
\overline J_{K,v}
=\mathcal E_R^{\rm F}+T_R^{\rm tr}
+\left[
\frac12\operatorname{Tr}_{\rm ad}((I-P_R)R_v)
+T_{I-P_R}
\right]
+K_{\rm tr},
\tag{29}
\]

where

\[
T_{I-P_R}
=-\frac1{16}\sum_a\{((I-P_R)L)_a,P_1^a\}.
\]

Equation (25) controls the first term in (29). It does not control \(T_R^{\rm tr}\), the complementary angular/contact term, or the transverse spin-angular current \(K_{\rm tr}\). Any further potential contribution to the full supercharge current also remains outside this theorem.

In particular, the transverse orbital charge is retained in the exact Hermitian formula (9), and has not been replaced by a fermion charge or eliminated by total singletness. The new result supplies the entire fermionic cancellation component of the actual Gibbs current, with a global regularization and compatible mass scales. Completing the current reconstruction and the remaining estimates is still necessary.
