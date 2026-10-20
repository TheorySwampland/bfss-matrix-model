# Binary coherent response Ward identity

Date: 2026-10-20. Batch: 068. Status: an exact resolvent rearrangement for the unchanged completed source, with a uniform \(O(h^{9/2})\) annular remainder, and a bounded on-shell flux row. The remaining principal-value response is retained. No prescribed-energy smallness or uniform clock budget is proved. The unit [ENTRY](../ENTRY.md) was reread in full; no old coefficient calculation or independent review was run.

## Result

Keep the original preparation, four source histories, outgoing coefficient \(a_{{\rm out},h}\), and exact wave operator \(W_h\). Use the same global physical energy cutoff as [static terminal position](binary-static-terminal-position.md), and set

$$
\begin{aligned}
e_{0,h}
&=\chi(H_h)\bigl(W_ha_{{\rm out},h}-J_0(0)f_h\bigr),\\
F_{0,h}(t)&=\chi(H_h)\mathcal F_h^\sharp(t),\\
\widehat F_{0,h}(E)
&=\int_0^\infty e^{itE/h}F_{0,h}(t)\,dt .
\end{aligned}
\tag{1}
$$

The Fourier transform in (1) has no additional normalization factor. In particular \(F_{0,h}\) retains the entire terminal contribution \(-\chi(H_h)W_hb_4(t)\), every earlier source, and the original early time interval.

Let \(C_h(E)\) be precisely the compact physical source column from [compact response factor](binary-compact-response-factor.md), including the original output cutoff \(\Pi(E)\). Thus

$$
\begin{aligned}
\Gamma_W^\Pi(E)e_{0,h}
&=\Gamma_{\rm ext}^\Pi(E)(\eta_\infty e_{0,h})
-C_h(E)^*R_H^+(E)e_{0,h},\\
\|C_h(E)\|&\le Ch^{1/2}.
\end{aligned}
\tag{2}
$$

Here and below a regular nonthreshold patch is disjoint from the **full physical child threshold set**, as well as any unresolved singular energy. Strict openness of the admitted output cutoff alone does not provide this regularity. At each energy on such a patch,

$$
\boxed{
C_h(E)^*R_H^+(E)e_{0,h}
=\frac{i}{h}C_h(E)^*R_H^+(E)\widehat F_{0,h}(E)
+\mathcal E_h(E),
\qquad
\|\mathcal E_h(E)\|\le Ch^{9/2}.
}
\tag{3}
$$

The estimate for \(\mathcal E_h\) contains no physical LAP constant or core matching inverse. It is a bound for the complete coherent source, before any separation of \(W_ha_{{\rm out},h}\) and \(J_0(0)f_h\).

The same annular column also has a uniformly bounded on-shell row. Write \(\Phi_{H,h}^-(E)\) for the generalized-wave column adjoint to the original wave-operator transform. With the coarea normalization specified below,

$$
\boxed{
C_h(E)^*\Phi_{H,h}^-(E)
=\frac{i}{2\pi}\Pi(E)
\bigl(I-A_{{\rm ext},h}^-(E)^*A_{H,h}^-(E)\bigr),
\qquad
\|C_h(E)^*\Phi_{H,h}^-(E)\|\le\frac1\pi .
}
\tag{4}
$$

The maps \(A_{{\rm ext},h}^-\) and \(A_{H,h}^-\) take the original channel column space into the **complete** incoming open-channel space. All incoming channels participate in their product. Equation (4) controls the diagonal spectral coupling; it does not bound the full response in (3).

## Coherent source rearrangement

The accepted completed-source identity and its physical position estimate give

$$
\begin{aligned}
e_{0,h}
&=\frac{i}{h}\int_0^\infty U_H(-t)F_{0,h}(t)\,dt,\\
\|F_{0,h}(t)\|&\le Ch^6R_t^{-3},\\
\|\rho F_{0,h}(t)\|&\le Ch^6R_t^{-2},
\qquad R_t\asymp1+t .
\end{aligned}
\tag{5}
$$

Here \(U_H(t)=e^{-itH_h/h}\), and the fixed constants may depend on the original preparation and speed. The first integral converges in the physical Hilbert space and in \(D(\rho)\). In particular,

$$
\int_0^\infty t\|F_{0,h}(t)\|\,dt\le Ch^6,
\qquad
\sup_E\|\rho\widehat F_{0,h}(E)\|\le Ch^6 .
\tag{6}
$$

For \(z\) in the upper half-plane, the spectral theorem gives the exact operator identity

$$
R_H(z)U_H(-t)
=e^{itz/h}R_H(z)
+\frac{i}{h}\int_0^t
e^{i(t-s)z/h}U_H(-s)\,ds .
\tag{7}
$$

Indeed, the scalar identity at spectral value \(\lambda\) is obtained by integrating \(e^{i(t-s)z/h}e^{is\lambda/h}\). Since \(|e^{i(t-s)z/h}|\le1\), (6) justifies the following Bochner integrals and their order:

$$
\begin{aligned}
R_H(z)e_{0,h}
&=\frac{i}{h}R_H(z)\widehat F_{0,h}(z)
-\frac1{h^2}D_h(z),\\
D_h(z)
&=\int_0^\infty\int_0^t
e^{i(t-s)z/h}U_H(-s)F_{0,h}(t)\,ds\,dt .
\end{aligned}
\tag{8}
$$

Multiplication by the actual \(C_h(E)^*\) and the regular boundary limit prove (3), with

$$
\mathcal E_h(E)=-h^{-2}C_h(E)^*D_h(E),
\qquad
\|D_h(E)\|
\le\int_0^\infty t\|F_{0,h}(t)\|\,dt
\le Ch^6.
\tag{9}
$$

Thus the exponent is \(h^{-2}h^{1/2}h^6=h^{9/2}\). The boundary limit in the first term uses only the fixed-\(h\) regular weighted resolvent and the convergence of \(\widehat F_{0,h}(z)\) in \(D(\rho)\). No bound on that resolvent enters (9).

Dominated convergence also makes \(D_h(E)\) continuous in the physical Hilbert space. On each fixed-\(h\) regular patch, \(C_h(E)\) is continuous, so \(\mathcal E_h\) is continuous there. This argument gives no first energy derivative of \(\mathcal E_h\): directly differentiating (8) would require the second source time moment, which is not integrable under the displayed \(R_t^{-3}\) estimate. Similarly (6) gives a continuous one-position source transform, not a one-position differentiable transform.

At a nonradiating point-state pole the full radiation products must be retained, as in (2); a norm estimate for a separate singular resolvent factor is not substituted into (3).

## Flux normalization

Fix a regular nonthreshold energy and identify the original channel fiber with an isometric subspace of the complete physical open-channel fiber. Denote that inclusion by \(\iota_h(E)\). Both generalized-wave columns are chosen with outgoing coefficient \(\iota_h(E)\). Their complete incoming coefficients are \(A_{{\rm ext},h}^-(E)\) and \(A_{H,h}^-(E)\), respectively.

After the radial unitary transformation, the coarea-normalized radial part of either column has the asymptotic form

$$
(2\pi h k)^{-1/2}
\left(
e^{ikr/h}\iota_h+e^{-ikr/h}A^-
\right).
\tag{10}
$$

The factor is channelwise, with \(k>0\). The common fixed free angular phase is absorbed into the incoming and outgoing coordinate convention. For example, the free half-line sine wave has this normalization after a common unit phase. Thus (10) is the \(dE\) spectral normalization used by \(\Gamma_{\rm ext}\) and \(\Gamma_W\), rather than a new unit-current normalization.

The exterior and full columns solve the same full physical homogeneous equation on the support of \(d\eta_\infty\) and beyond. The actual scalar commutator is

$$
[H_h,\eta_\infty]
=-h^2\nabla\eta_\infty\cdot\nabla
-\frac{h^2}{2}\Delta\eta_\infty .
\tag{11}
$$

For two such columns \(u,v\), integration by parts gives

$$
\left\langle[H_h,\eta_\infty]u,v\right\rangle
=\frac{h^2}{2}
\lim_{R\to\infty}
\int_{\Sigma_R}
\left(u^*\partial_n v-(\partial_nu)^*v\right).
\tag{12}
$$

There is no inner-boundary term because \(\eta_\infty\) vanishes there. The inner product is conjugate-linear in its first slot. The identity is a full physical Green identity; it includes the complementary reconstruction and every retained child component.

For the open radial components in (10), outgoing-outgoing pairing contributes \(i/(\pi h^2)\) times the outgoing coefficient product. Incoming-incoming pairing contributes its negative. The two mixed radial pairings cancel. Closed and complementary components have zero limiting flux; they have not been removed from either solution before (12). Consequently the limiting Wronskian is

$$
\frac{i}{\pi h^2}
\left(\iota_h^*\iota_h
-A_{{\rm ext},h}^{-*}A_{H,h}^-\right).
\tag{13}
$$

Since \(\iota_h^*\iota_h=I\), equations (12)–(13), followed by the original \(\Pi(E)\), prove (4). Conservation of the complete physical current gives
\(\|A_{{\rm ext},h}^-a\|=\|a\|\) and
\(\|A_{H,h}^-a\|=\|a\|\) on these column spaces. Contractivity would already suffice for the bound in (4). No factor counting open channels and no asymptotic completeness assumption is used.

The sign in (4) is consistent with the minus sign in (2): \([H_h,\eta_\infty]^*=-[H_h,\eta_\infty]\), so the extracted commutator source \(\Phi_{\rm ext}^{-*}[H_h,\eta_\infty]u\) is \(-C_h(E)^*u\).

## Remaining principal-value response

The exact intertwining relation is

$$
R_H(z)W_h=W_hR_K(z).
\tag{14}
$$

For channel coefficients supported in a fixed nonthreshold energy patch, put

$$
c_h(E,\lambda)=C_h(E)^*\Phi_{H,h}^-(\lambda).
\tag{15}
$$

With a fixed smooth identification of the channel fibers on that patch, the boundary version of (14) is

$$
\begin{aligned}
C_h(E)^*R_H^+(E)W_ha
&=\operatorname{PV}\int
\frac{c_h(E,\lambda)a(\lambda)}{\lambda-E}\,d\lambda\\
&\quad+i\pi c_h(E,E)a(E).
\end{aligned}
\tag{16}
$$

This initially holds for smooth compactly supported coefficients and then in its stationary distribution sense. An energy cutoff used to isolate the patch leaves the complementary spectral integral in the identity. It is not set to zero for the original coefficient.

Equation (4) bounds the diagonal factor \(c_h(E,E)\). It does not estimate the principal-value integral or the difference quotient

$$
\frac{c_h(E,\lambda)-c_h(E,E)}{\lambda-E}.
\tag{17}
$$

In particular the full source \(\widehat F_{0,h}(E)\) in (3) has not been shown to lie in \(\operatorname{Ran}W_h\). If one uses its exact orthogonal decomposition
\(\widehat F_{0,h}(E)=W_hg_E+q_E\), then (16) applies to \(g_E\), while the complete additional term
\(C_h(E)^*R_H^+(E)q_E\) remains. Neither that term nor an unselected open-channel contribution may be discarded.

There is also no new cancellation obtained by applying (2) separately to \(W_ha_{{\rm out},h}\) and \(J_0(0)f_h\): recombining the two identities gives (2) again and can lose the \(O(h^5)\) coherent size if the terms are estimated separately. The new controlled term is (9), while (4) identifies the bounded on-shell part of the actual annular response. A uniform bound for the remaining coherent principal-value response, sufficient for the prescribed-energy observation or the semiclassical clock budget, is still required.
