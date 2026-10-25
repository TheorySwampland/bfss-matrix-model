# SU(2) ground force valley response

Date: 2026-10-25. Batch: 103. The [entry](../ENTRY.md) was read fully. The actual scalar-channel compression of the completed force multiplier has leading coefficient \(4\sqrt2\,r^3\). Every actual ground vector has a well-defined \(r^{-9}\) scalar-channel amplitude. The reduced zero response to the completed multiplier belongs to ordinary \(L^2\) exactly when that amplitude vanishes. Nonvanishing is not established.

The inputs are the completed [ground force domain](binary-ground-force-domain.md), [singlet ground decay](su2-singlet-ground-decay.md), actual [zero resolvent and reconstruction](su2-zero-resolvent.md), and [principal-axis geometry](su2-principal-axis-geometry.md). The new deductions retain the exact physical density, compact section normalization, complete complementary response and finite center Clifford spectator. No preceding coefficient calculation is rerun. These deductions await independent review.

## Multiplier and scalar section

Use the completed physical coefficient, with no unevaluated scalar remaining:

\[
H=-\tfrac12\Delta_B+U(B)+V_F(B),\qquad
G=\mathbf1_{\{0\}}(H),\qquad
F=\nabla_B U,\qquad
\mathcal M=\tfrac14\bigl(|F|^2+V_F(F)\bigr).
\tag{VR1}
\]

Here \(V_F(F)=F\cdot\nabla_BV_F(B)\), since the Yukawa multiplier is linear. The symbol \(\mathcal C=QHJ\) below denotes the Hamiltonian coupling to the complementary channel; it is distinct from \(\mathcal M\).

On the principal-color slice put

\[
B=(re,z_2,z_3),\qquad z_2,z_3\perp e,\qquad
S=|z_2|^2+|z_3|^2,\qquad
D=|z_2|^2|z_3|^2-(z_2\cdot z_3)^2.
\tag{VR2}
\]

The exact quartic potential is \(U=r^2S+D\). Direct ambient differentiation, evaluated on this slice, gives

\[
\begin{aligned}
F_1&=2Sre,\\
F_2&=2r^2z_2+2\bigl(|z_3|^2z_2-(z_2\cdot z_3)z_3\bigr),\\
F_3&=2r^2z_3+2\bigl(|z_2|^2z_3-(z_2\cdot z_3)z_2\bigr),\\
\tfrac14|F|^2&=r^4S+r^2(S^2+4D)+SD.
\end{aligned}
\tag{VR3}
\]

These are ambient force components, not derivatives of \(U\) with respect to a product metric guessed on the slice.

The exact physical section is \(J=\mathcal U^{-1}I\), where \(\mathcal U\) includes the intrinsic frame and the positive half-density

\[
j(r,Z)=\frac{\det(r^2I_2-Z^{\mathsf T}Z)}{r^2}.
\tag{VR4}
\]

In the flattened fiber, \(I\) is the normalized compactly cut bosonic Gaussian of frequency \(\omega=\sqrt2\,r\), times the fast fermion vacuum \(\Omega_e\), tensored with the full neutral fiber. Its bosonic factor before the cutoff is
\((\omega/\pi)^4e^{-\omega |Z|^2/2}\). The accepted [physical section construction](su2-positive-eigenfunction-decay.md#geometry) uses an even invariant cutoff whose tail begins beyond the Gaussian concentration scale; its positive normalization differs from one faster than every inverse power of \(r\).

For a multiplication operator the physical factor \(j\) cancels exactly between the two copies of \(j^{-1/2}\). Thus its compression is a flat Gaussian expectation with the actual compact cutoff retained. There is no kinetic or Berry correction to this multiplication identity. The frame rotates both \(F\) and its Clifford matrices together.

## Exact Gaussian compression

Let \(t=(2\omega)^{-1}\). The two normal vectors have eight independent Gaussian components each, with covariance \(tI_8\). Their required moments are

\[
\mathbb E S=16t,\qquad
\mathbb E S^2=288t^2,\qquad
\mathbb E D=56t^2,\qquad
\mathbb E(SD)=1120t^3.
\tag{VR5}
\]

For example, if \(p=|z_2|^2\), \(q=|z_3|^2\) and \(c=z_2\cdot z_3\), then
\(\mathbb E(p^2q)=8^2(8+2)t^3\) and
\(\mathbb E(pc^2)=8(8+2)t^3\).
Adding the equal contribution with \(p,q\) exchanged gives the final moment in (VR5).

The fast bosonic zero-point energy is \(8\omega\), so
\(V_F(re,0,0)\Omega_e=-8\omega\Omega_e\).
The first force component in (VR3) is \(2S(re)\). Its Yukawa contribution divided by four therefore has expectation
\(-4\sqrt2\,r\,\mathbb E S=-32\).
The remaining force components are odd in the normal variables and have zero expectation against the actual even compact section. The same conclusion follows from their single fast-fermion factor. It holds on the whole neutral Clifford fiber.

Equations (VR3)–(VR5) prove

\[
\boxed{
J^*\mathcal M J
=\left(4\sqrt2\,r^3+32+35\sqrt2\,r^{-3}\right)I
+E_\infty(r,e),\qquad
\|E_\infty(r,e)\|\le C_N r^{-N}\quad\text{for every }N.
}
\tag{VR6}
\]

The constant \(32\) is the scalar-force contribution \(64\) plus the Yukawa contribution \(-32\). The displayed polynomial is exact before the compact cutoff; \(E_\infty\) contains its actual normalization and tail error.

The same Gaussian moments, with higher finite powers, give the full fiber bound

\[
\|\mathcal M J(r,e)\|_{\mathcal F_{\rm neutral}\to\mathcal H_{\rm fast}}
\le Cr^3.
\tag{VR7}
\]

In particular the complementary output \(Q\mathcal M J\) has not been discarded. It need not be smaller than \(r^3\), and (VR6) is not a full-operator replacement of \(\mathcal M\) by a scalar potential.

## Actual ground amplitude

Fix \(\psi\in\operatorname{Ran}G\). Use the single proper exterior construction of the singlet-decay proof, with \(\chi=1\) near infinity and zero near the fixed auxiliary boundary \(r=R_*\):

\[
\chi\psi=Jf+g,\qquad
(K_D+V(0))f=j,\qquad
g=R_QQs-\!R_Q\mathcal C f,\qquad
s=[H,\chi]\psi.
\tag{VR8}
\]

The physical source \(s\) has bounded total support. The effective source \(j\) has every fixed \(Y_t\) weight, including its nonlocal complementary collar tail. The accepted estimates are

\[
f\in Z_q^{\rm s}\ (q<9/2),\qquad
g\in L^2_t\ (t<6),\qquad
V(0):X_q^{\rm s}\longrightarrow Y_{q+5/2}^{\rm s}.
\tag{VR9}
\]

Here \(X_q=H^1_{q,0}\), \(Y_q=(X_{-q})^*\), and
\(Z_q=\{r^qf,\ r^{q+1}\nabla f\in L^2,\ f|_{R_*}=0\}\).
The ground singlet has exactly the slow angular degree \(\ell=2\). Choose its unique normalized invariant angular contraction \(\Xi(e)\) in \(\mathcal F_{16}\), so \(\|\Xi\|_{L^2(S^8)}=1\) and
\(-\Delta_{S^8}\Xi=18\Xi\). Any external center factor remains as a finite spectator.

Put \(h=j-V(0)f=K_Df\). Equation (VR9) gives \(h\in Y_t^{\rm s}\) for every \(t<7\). The growing Dirichlet harmonic

\[
\phi_*(r)=r^2-R_*^{11}r^{-9}
\tag{VR10}
\]

satisfies \(\phi_*\Xi\in X_{-t}^{\rm s}\) whenever \(t>13/2\). The following pairing therefore defines an actual amplitude:

\[
\boxed{
\mathsf A\psi=\frac2{11}\langle\phi_*\Xi,h\rangle.
}
\tag{VR11}
\]

The pairing is the form-dual pairing, antilinear in its test argument, and is taken componentwise on the finite spectator. It does not require \(h\) to be an ordinary function. Changing the fixed exterior collar leaves the resulting asymptotic amplitude unchanged.

To see this, the radial zero Green kernel for \(\ell=2\), in measure \(s^8ds\), is
\((2/11)\phi_*(\min(r,s))\max(r,s)^{-9}\).
Subtracting (VR11) times \(r^{-9}\) gives a tail test kernel

\[
k_r(s)=\frac2{11}\mathbf1_{\{s\ge r\}}
\bigl(r^2s^{-9}-r^{-9}s^2\bigr)\Xi.
\tag{VR12}
\]

It vanishes at \(s=r\), so it belongs to \(H^1\) despite the cutoff and may be paired with the distributional source. For \(t>13/2\),
\(\|k_r\|_{X_{-t}}\le C_t r^{-t-5/2}\).
Writing \(h=h_0+\operatorname{div}h_1\) with weighted \(L^2\) coefficients shows that its paired tail is little \(o\) of this bound. This proves

\[
\boxed{
f(r,e)=(\mathsf A\psi)r^{-9}\Xi(e)
+o(r^{-19/2+\varepsilon})
\quad\text{for every }\varepsilon>0.
}
\tag{VR13}
\]

The remainder is also in \(Z_q\) for every \(q<5\), after multiplying the leading term by a smooth fixed exterior cutoff \(\kappa\) vanishing near \(R_*\). Indeed the pointwise estimate gives its weighted \(L^2\) norm for \(q<t-2\); weighted Caccioppoli applied to its actual equation gives the derivative-shifted norm. This derivative estimate does not differentiate (VR12) against an \(H^{-1}\) source.

If \(\mathsf A\psi=0\), the same moment-zero tail argument iterates. From \(f\in X_q\), the source \(j-Vf\) belongs to \(Y_t\) for \(t<q+5/2\), and the zero-moment Green estimate gives every \(Z_{q'}\) with \(q'<t-2\). Repeating gains arbitrarily many finite half weights. Full complementary reconstruction then proves

\[
\boxed{
\mathsf A\psi=0
\quad\Longrightarrow\quad
\rho^a\psi\in L^2\quad\text{for every finite }a.
}
\tag{VR14}
\]

The argument fixes only finitely many weights at each stage and may enlarge the exterior radius once for that stage. It assumes no uniform constant over an unbounded weight range.

Neither (VR11) nor (VR14) proves that \(\mathsf A\) is nonzero or injective on the ground space. Rapidly decreasing ground vectors have not been excluded by a uniqueness theorem at infinity.

## Full multiplier source

The compact interior piece of \(\psi\) contributes every slow weight. Equations (VR6)–(VR9) imply

\[
\|r^tJ^*\mathcal M g\|
\le C\|\rho^{t+3}g\|<\infty
\qquad(t<3).
\tag{VR15}
\]

This estimate transfers the entire multiplier to the known Gaussian bra, using (VR7); it does not impose a sixth position moment on \(g\). The ground remainder after (VR13), multiplied by \(r^3\), is in \(L^2_t\) for every \(t<2\). Therefore the actual extracted source is

\[
\boxed{
J^*\mathcal M\psi
=4\sqrt2\,(\mathsf A\psi)\kappa(r)r^{-6}\Xi
+e_\psi,\qquad e_\psi\in L^2_t\quad(t<2),
}
\tag{VR16}
\]

The cutoff changes only a compact term. This is a weighted asymptotic statement about the full source, including \(g\); no pointwise bound on \(J^*\mathcal M g\) is needed.

For the reduced source set

\[
S_\psi=(1-G)\mathcal M\psi.
\tag{VR17}
\]

The force-domain theorem gives \(S_\psi\in L^2_s\) for every \(s<3/2\). The subtracted term \(G\mathcal M\psi\) belongs to the finite ground space and has weights \(s<9/2\); it cannot change the \(r^{-6}\) coefficient.

The actual complementary elimination also preserves that coefficient. Indeed the accepted bound
\(\|r^{q+3/2}R_Q\mathcal C v\|\le C_q\|v\|_{X_q}\)
and duality show

\[
\mathcal C^*R_Q: L^2_s(Q)\longrightarrow Y_{s+3/2}.
\tag{VR18}
\]

Thus \(\mathcal C^*R_QQS_\psi\in Y_t\) for every \(t<3\). After adding the actual compact collar source, the complete effective slow forcing is

\[
j_\psi^{\rm eff}
=4\sqrt2\,(\mathsf A\psi)\kappa r^{-6}\Xi
+\widetilde e_\psi,\qquad
\widetilde e_\psi\in Y_t\quad(t<2).
\tag{VR19}
\]

The full complementary source \(QS_\psi\) remains in the reconstruction. Its feedback is controlled in (VR18), not set to zero.

## Regularized zero response

The existing zero-resolvent theorem, together with the positive point-energy gap above zero, gives

\[
u_\eta=(H-i\eta)^{-1}S_\psi
\longrightarrow u_0
\quad\text{in }L^2_{-s},\qquad
1<s<3/2,\quad \eta\downarrow0.
\tag{VR20}
\]

Its continuous part has the weighted zero limit; the remaining positive point part converges in ordinary \(L^2\) by its spectral gap. The finite ground pole is absent by (VR17). The limit solves \(Hu_0=S_\psi\), is orthogonal to the ground space in the convergent weighted pairing, and has the corresponding local and weighted charge regularity.

Write the exterior response as \(Jv+w\), retaining its compact collar. Its actual Schur equation is
\((K_D+V(0))v=j_\psi^{\rm eff}\).
Starting from \(v\in X_{-s}\), the source weights \(t<3/2\) and the \(5/2\)-gain of \(V\) bootstrap to \(v\in Z_q\) for every \(q<-1/2\). Consequently \(Vv\in Y_t\) for every \(t<2\).

The elementary indicial identity is

\[
K(r^{-4}\Xi)=15r^{-6}\Xi.
\tag{VR21}
\]

Subtract the corresponding particular solution from the actual equation. Equations (VR19) and (VR21), the free singlet zero map and its uniqueness at the initial weight give

\[
\boxed{
v=\frac{4\sqrt2}{15}(\mathsf A\psi)\kappa r^{-4}\Xi+v_1,
\qquad
v_1\in Z_q\quad\text{for every }q<0.
}
\tag{VR22}
\]

The full complementary response is square-integrable. Its direct term \(R_QQS_\psi\) has the complementary gap gain, while
\(R_Q\mathcal C v\in L^2\) follows from \(v\in X_q\) for any \(-1<q<-1/2\) and the \(3/2\) reconstruction gain. Compact collar terms are included. Hence

\[
\boxed{
\mathsf A\psi\ne0
\quad\Longrightarrow\quad
\|\,\mathbf1_{\{r_{\rm ext}<L\}}u_0\,\|^2
=\frac{32}{225}\|\mathsf A\psi\|^2L+o(L).
}
\tag{VR23}
\]

Here the proper radius \(r_{\rm ext}\) equals \(r\) on the section support, and the exterior projection commutes with its cutoffs. The angular normalization is the one fixed before (VR11). To control the remainder in (VR23), take any \(0<\delta<1/2\): \(v_1\in L^2_{-\delta}\) gives a truncated squared norm \(o(L^{2\delta})\), and Cauchy–Schwarz makes the cross term \(o(L)\).

If \(\mathsf A\psi=0\), (VR14) makes the polynomial multiplier \(\mathcal M\psi\) have every finite position weight. The subtraction \(G\mathcal M\psi\) may contain other ground vectors with nonzero amplitude, so only \(S_\psi\in L^2_s\) for \(s<9/2\) follows without another condition. In particular \(S_\psi\in L^2_2\), and the established sourced zero bootstrap makes \(u_0\in L^2\).

Combining both directions gives the exact criterion

\[
\boxed{
u_0\in L^2
\quad\Longleftrightarrow\quad
S_\psi\in\operatorname{Ran}\bigl(H|_{G^\perp}\bigr)
\quad\Longleftrightarrow\quad
\mathsf A\psi=0.
}
\tag{VR24}
\]

When the condition holds, \(u_\eta\to H_{\rm red}^{-1}S_\psi\) strongly in \(L^2\). Otherwise \(\|u_\eta\|\to\infty\): the squared norm is the increasing spectral integral
\(\int_{(0,\infty)}(E^2+\eta^2)^{-1}\,d\mu_{S_\psi}(E)\), and a bounded subsequence would have an \(L^2\) weak limit equal to the weighted limit, contradicting (VR23).

No universal power law in \(\eta\) is asserted. Such a rate needs an estimate uniform on the expanding resolvent scale. Likewise (VR6) and (VR24) do not establish a global frozen spectral approximation or the original higher-rank positive-point-spectrum assertion.
