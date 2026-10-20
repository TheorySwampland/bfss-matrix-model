# Binary coherent principal-value regularity

Date: 2026-10-20. Batch: 069. Status: a uniform Hölder estimate for the actual compact physical column, a complete optical diagonal identity, a fractional bound for its off-diagonal principal-value remainder, a complete-source difference quotient estimate, and a uniform complex-height response bound. The remaining real-axis diagonal Hilbert transform is retained. No prescribed-energy bound or uniform clock budget is proved. The unit [ENTRY](../ENTRY.md) was reread in full; no old coefficient calculation or independent review was run.

## Result

Keep the original preparation, completed source, wave operator, output cutoff, fixed exterior, and compact physical annulus of [compact response factor](binary-compact-response-factor.md). In particular,

$$
\begin{aligned}
e_{0,h}
&=\chi(H_h)\bigl(W_ha_{{\rm out},h}-J_0(0)f_h\bigr),\\
F_{0,h}(t)&=\chi(H_h)\mathcal F_h^\sharp(t),\\
e_{0,h}
&=\frac{i}{h}\int_0^\infty e^{itH_h/h}F_{0,h}(t)\,dt,\\
C_h(E)&=[H_h,\eta_\infty]\Phi_{{\rm ext},h}^-(E).
\end{aligned}
\tag{1}
$$

The column in (1) includes the original output cutoff \(\Pi(E)\). The complete terminal term \(-\chi(H_h)W_hb_4(t)\) and the original early time interval remain in \(F_{0,h}\). The accepted bounds are

$$
\|e_{0,h}\|+\|\rho e_{0,h}\|\le Ch^5,
\qquad
\|F_{0,h}(t)\|\le Ch^6(1+t)^{-3},
\qquad
\|\rho F_{0,h}(t)\|\le Ch^6(1+t)^{-2}.
\tag{2}
$$

Use a smooth identification of the original admitted channel fibers with one fixed Hilbert space \(\mathcal C_h\), and assume the original cutoff has norm at most one. If its energy dependence is not already uniformly controlled in this identification, retain its seminorm explicitly:

$$
L_{\Pi,\alpha}(h)
=\sup_{0<|E-F|\le1}
\frac{\|\Pi(E)-\Pi(F)\|}{|E-F|^\alpha}.
\tag{3}
$$

For every \(1/2<\alpha<1\), the actual compact column satisfies

$$
\boxed{
\|C_h(E)\|\le Ch^{1/2},
\qquad
\|C_h(E)-C_h(F)\|
\le H_{\alpha,h}|E-F|^\alpha,
}
\qquad
H_{\alpha,h}
=C_\alpha\bigl(h^{1/2-2\alpha}
+h^{1/2}L_{\Pi,\alpha}(h)\bigr).
\tag{4}
$$

These constants are uniform over the retained child thresholds, angular degrees, and multiplicities. They use the already fixed exterior and collar. No full physical limiting absorption constant enters (4).

For the full physical spectral measure \(P_H\), the optical identity on a regular nonthreshold patch is

$$
\boxed{
C_h(E)^*P_H'(E)C_h(E)
=\frac{1}{4\pi^2}
\bigl(A_{{\rm ext},h}^-(E)-A_{H,h}^-(E)\bigr)^*
\bigl(A_{{\rm ext},h}^-(E)-A_{H,h}^-(E)\bigr)
\le\frac1{\pi^2}I.
}
\tag{5}
$$

Both amplitude maps in (5) include the original cutoff and take values in the complete incoming open-channel space. This is an identity for the full physical measure, not just the spectral measure carried by the selected wave operator. It requires no asymptotic completeness assumption.

Here a regular patch avoids the **full physical child threshold set** and every unresolved singular energy. Strict openness of the selected output channel alone is insufficient. The exterior estimate (4) itself remains uniform through unselected retained thresholds. At a nonradiating point-state pole, its complete radiation product has zero residue, as specified below.

If \(J\) is an interval in such a patch, then the right spectral integral exists in operator norm and obeys

$$
\boxed{
S_J=\int_J P_H(d\lambda)C_h(\lambda),
\qquad
\|S_J\|\le\pi^{-1}|J|^{1/2}.
}
\tag{6}
$$

For \(E\in\overline J\), \(|J|\le1\), it also gives

$$
\boxed{
\|P_H(J)C_h(E)\|
\le \pi^{-1}|J|^{1/2}
+K_\alpha H_{\alpha,h}|J|^\alpha,
}
\tag{7}
$$

where \(K_\alpha\) is finite for \(\alpha>1/2\).

Finally, for a fixed physical vector \(q\), define the off-diagonal part on an energy interval \(J\) by

$$
(T_Jq)(E)
=\int_J
\frac{(C_h(E)-C_h(\lambda))^*}{\lambda-E}
P_H(d\lambda)q .
\tag{8}
$$

The integral is the convergent sum of spectral annuli. If \(E\) ranges in an interval \(I\subset J\), and \(L\le1\) bounds all distances \(|E-\lambda|\) under consideration, then

$$
\boxed{
\|T_Jq\|_{L^2(I;\mathcal C_h)}
\le
\frac{K_\alpha H_{\alpha,h}L^{\alpha-1/2}}
{1-2^{-(\alpha-1/2)}}\,
\|P_H(J)q\|.
}
\tag{9}
$$

In particular, its contribution for the unchanged \(q=e_{0,h}\) is
\(O(h^{11/2-2\alpha}+h^{11/2}L_{\Pi,\alpha}(h))\) in \(L^2\) on a bounded patch. Equation (9) is not a pointwise energy estimate.

## Threshold-uniform free increment

Retain the complete scaled child window and natural weighted form spaces \(X_{h,q}\), \(Y_{h,q}=(X_{h,-q})^*\) of [scaled exterior interaction](binary-scaled-exterior-interaction.md). Write \(g_h^\pm(E)\) for the free Dirichlet retained resolvent, \(V_h(E)\) for the complete Schur interaction, and \(G_h^\pm(E)\) for the corresponding exact retained inverse. The complementary high child and fast terms remain in \(V_h\).

In every physical radial channel, \(n=\ell+3\ge3\). The exact Dirichlet kernel bounds of [uniform free radial derivative](uniform-free-radial-derivative.md), equations (16)–(22), after semiclassical scaling, are

$$
\begin{aligned}
|g_{h,n}(E;r,t)|&\le2h^{-2}r_<,\\
|\partial_Eg_{h,n}(E;r,t)|
&\le\frac4{\sqrt{n(n+1)/2}}h^{-4}r_<^2r_>
\le\frac4{\sqrt6}h^{-4}r_<^2r_>.
\end{aligned}
\tag{10}
$$

A child eigenvalue simply translates \(E\). Both bounds hold on either physical side, including passage through zero relative energy. In particular the derivative at the opening exists for the actual \(n\ge3\); no inverse channel gap is introduced.

Set \(\delta=|E-F|\le1\). Interpolating the direct difference bound \(4h^{-2}r_<\) with the integrated second bound of (10) gives

$$
|g_{h,n}(E;r,t)-g_{h,n}(F;r,t)|
\le k_\alpha h^{-2-2\alpha}\delta^\alpha
r_<^{1+\alpha}r_>^\alpha,
\qquad k_\alpha=4\,6^{-\alpha/2}.
\tag{11}
$$

For weights \(p,q>\alpha+1/2\) and \(p+q>2+2\alpha\), direct integration on \(r<t\) and \(t<r\) yields

$$
\begin{aligned}
\|g_h(E)-g_h(F)\|_{L^2_q\to L^2_{-p}}
&\le B_{\alpha,p,q}
h^{-2-2\alpha}\delta^\alpha
R_0^{\,2+2\alpha-p-q},\\
B_{\alpha,p,q}^2
&=
\frac{k_\alpha^2}{2(p+q)-4-4\alpha}
\left(
\frac1{2q-2\alpha-1}
+\frac1{2p-2\alpha-1}
\right).
\end{aligned}
\tag{12}
$$

This is a Hilbert–Schmidt majorant for each radial channel and hence an operator norm on their orthogonal direct sum. It contains no channel count.

The same \(h\) power and radial gain hold from \(Y_{h,q}\) to \(X_{h,-p}\). To see this without differentiating a boundary trace, choose the fixed massive operator \(B=K_h+\kappa\), with \(\kappa\ge1+\max(p^2,q^2)/2\), and use

$$
g_h(E)
=B^{-1}+(E+\kappa)B^{-2}
+(E+\kappa)^2B^{-1}g_h(E)B^{-1}.
\tag{13}
$$

The two weighted massive inverses map form dual to \(L^2\), and \(L^2\) to form, with constants independent of \(h\), child multiplicity, and angular degree. Subtract (13) at \(E,F\), insert (12) between them, and bound the two additional terms by \(\delta\) times the zeroth free bound. Since \(h,\delta\le1\), those terms are bounded by the right side of (12), up to a constant depending polynomially on the fixed energy ceiling and on \(\kappa\). This proves

$$
\|g_h(E)-g_h(F)\|_{Y_{h,q}\to X_{h,-p}}
\le C_{\alpha,p,q}
h^{-2-2\alpha}\delta^\alpha
R_0^{\,2+2\alpha-p-q}.
\tag{14}
$$

All form derivatives here are semiclassical; no unscaled normal derivative is commuted through the Dirichlet boundary.

## Localization of the physical column

Choose

$$
\frac12<s<\min\{1,\tfrac32-\alpha\},
\qquad q=\frac52-s.
\tag{15}
$$

Thus \(q>3/2\), \(q>\alpha+1/2\), and \(2q>2+2\alpha\). In particular (14) applies with its two weights both equal to \(q\).

The existing exterior construction already supplies the inverse on \(X_{h,-1}\):

$$
N_h(E)=\bigl(I+g_h(E)V_h(E)\bigr)^{-1},
\qquad
G_h(E)=N_h(E)g_h(E),
\qquad
\|N_h(E)\|_{X_{h,-1}\to X_{h,-1}}\le2 .
\tag{16}
$$

There is no need to move the original collar or enlarge its radius to obtain another Neumann inverse. If
\(f_E=\Phi_{{\rm ret},h}^-(E)\), the accepted construction gives
\(\|f_E\|_{X_{h,-1}}\le Ch^{-1/2}\), and its exact equation is

$$
f_E=\Phi_{0,h}^-(E)-g_h^-(E)V_h(E)f_E.
\tag{17}
$$

The complete interaction maps \(X_{h,-1}\) to \(Y_{h,3/2}\) with norm \(Ch^2\). The asymmetric free estimate
\(g_h:Y_{h,3/2}\to X_{h,-s}\), valid for every \(s>1/2\), has norm \(C_sh^{-2}R_0^{1/2-s}\). Consequently (17) bootstraps the actual column to

$$
\|f_E\|_{X_{h,-s}}\le C_sh^{-1/2},
\qquad
\|V_h(E)f_E\|_{Y_{h,q}}\le C_sh^{3/2}.
\tag{18}
$$

The same argument applies to the dual exact solution of a compact retained form-dual source \(\zeta\). Starting with \(G_h(E)^*\zeta\in X_{h,-1}\) and using its exact resolvent equation gives

$$
\|G_h(E)^*\zeta\|_{X_{h,-s}}\le C_sh^{-2}\|\zeta\|,
\qquad
\|V_h(E)^*G_h(E)^*\zeta\|_{Y_{h,q}}\le C_s\|\zeta\|.
\tag{19}
$$

The norm on \(\zeta\) can be any fixed compact form-dual norm containing its support. Equations (18)–(19) also hold for the exponentially localized effective sources used in physical reconstruction, with their actual weighted source norms.

For the free admitted column, the original outer momentum lower bound \(k\ge a>0\) and \(h\ell\le C\) give

$$
\|\Phi_{0,h}^-(E)\|_{X_{h,-s}}\le C_sh^{-1/2},
\qquad
\|\partial_E\Phi_{0,h}^-(E)\|_{X_{h,-q}}
\le C_qh^{-3/2}.
\tag{20}
$$

The second estimate is a weighted incident-wave estimate. One energy derivative costs at most \(C(1+r)/h\), including the exact Dirichlet reflection coefficient. The integral of \(r^{2-2q}\) converges because \(q>3/2\). The same positive Hankel-polynomial and recurrence bounds used for the original selected column make these constants uniform in the allowed angular degrees. The derivative of \(\Pi\) is handled separately by (3).

Temporarily write the selected column without that last cutoff, and use \(\Delta f=f_E-f_F\), \(\Delta g=g_h(E)-g_h(F)\), and \(\Delta V=V_h(E)-V_h(F)\). Its exact difference equation is

$$
\Delta f
=N_h(E)\bigl[
\Delta\Phi_0-\Delta g\,V_h(F)f_F
-g_h(E)\Delta V f_F
\bigr].
\tag{21}
$$

For a compact dual test \(\zeta\), use

$$
N_h(E)^*\zeta
=\zeta-V_h(E)^*G_h(E)^*\zeta.
\tag{22}
$$

The right side of (22) is uniformly bounded in \(Y_{h,q}\) by (19). Pairing (21) against \(\zeta\), the three terms are therefore bounded by

$$
C\|\zeta\|
\left(
h^{-3/2}\delta
+h^{-1/2-2\alpha}\delta^\alpha
+h^{-1/2}\delta
\right).
\tag{23}
$$

For the middle term, use (14) with both weights \(q\) and the \(h^{3/2}\) source bound in (18). For the last, use (19) and the actual analytic Schur estimate
\(\|\Delta V\|_{X_{h,-s}\to Y_{h,q}}\le Ch^2\delta\).
Since \(\alpha>1/2\), \(h,\delta\le1\), (23) is bounded by
\(C_\alpha h^{-1/2-2\alpha}\delta^\alpha\|\zeta\|\).
This proves the localized retained form estimate without asking for a globally differentiable outgoing tail.

The actual physical reconstruction is

$$
\Phi_{{\rm ext},h}^-(E)
=T_h(E)f_E,
\qquad
T_h(E)=\mathcal I_h-R_{Q,h}(E)b_h .
\tag{24}
$$

For a compact physical form-dual test \(\zeta_{\rm phys}\), its retained effective source is

$$
T_h(E)^*\zeta_{\rm phys}
=\mathcal I_h^*\zeta_{\rm phys}
-b_h^*R_{Q,h}(E)^*Q_h\zeta_{\rm phys}.
\tag{25}
$$

The complementary gap, its weighted inverse, and the actual \(O(h/r)\) mixed charge estimate give every fixed weighted norm required in (19) for (25), uniformly in \(h\). The second term has the complementary inverse's noncompact exponential tail; that tail is kept in the estimate. Differentiating \(R_Q\) gives \(R_Q^2\) with the same fixed gap, so the energy change of this effective source is \(O(h\delta)\) in these norms. Equivalently, the local physical form norm of
\((T_h(E)-T_h(F))f_F\) is \(O(h^{1/2}\delta)\).
Thus the dual argument (21)–(23) transfers to the full physical column:

$$
\|\zeta_{\mathcal A}
(\Phi_{{\rm ext},h}^-(E)-\Phi_{{\rm ext},h}^-(F))\|_{\mathcal D_H}
\le C_\alpha h^{-1/2-2\alpha}\delta^\alpha .
\tag{26}
$$

Here \(\zeta_{\mathcal A}\) is a fixed cutoff containing the actual commutator annulus. The physical form on this fixed annulus controls the local kinetic graph: the quartic potential is nonnegative and the fermionic potential has a fixed bound there. Finally,

$$
[H_h,\eta_\infty]
=-h^2\nabla\eta_\infty\cdot\nabla
-\frac{h^2}{2}\Delta\eta_\infty
\tag{27}
$$

maps this local graph into \(L^2\) with norm \(Ch\). Equations (26)–(27) prove the first term in (4). Restoring the original cutoff adds exactly
\(Ch^{1/2}\|\Pi(E)-\Pi(F)\|\), which proves the stated \(H_{\alpha,h}\).

## Complete optical diagonal

On a regular full physical nonthreshold patch, let \(\Phi_{H,h}^-(E)\) be the original full physical generalized column and let \(\Phi_{{\rm ext},h}^-(E)\) be its exterior counterpart. Both have the same outgoing coefficient \(\iota_h(E)\Pi(E)^*\). Their incoming coefficients lie in the complete physical open-channel space and are denoted by \(A_H^-(E)\) and \(A_{\rm ext}^-(E)\).

The difference

$$
u_E^-=\eta_\infty\Phi_{{\rm ext},h}^-(E)-\Phi_{H,h}^-(E)
\tag{28}
$$

has source \(C_h(E)\) and zero outgoing coefficient in every channel. Incoming uniqueness on the regular patch therefore gives

$$
u_E^-=R_H^-(E)C_h(E).
\tag{29}
$$

Its complete incoming coefficient is \(A_{\rm ext}^-(E)-A_H^-(E)\). Use the same \(dE\) coarea normalization as [coherent response Ward identity](binary-coherent-response-ward.md):

$$
(2\pi hk)^{-1/2}e^{-ikr/h}A .
\tag{30}
$$

The full physical Green identity applied to (29) gives

$$
-\operatorname{Im}\bigl(C_h(E)^*R_H^-(E)C_h(E)\bigr)
=\frac1{4\pi}
(A_{\rm ext}^--A_H^-)^*(A_{\rm ext}^--A_H^-).
\tag{31}
$$

The imaginary part of an operator is \((B-B^*)/(2i)\); (31) follows for all cross terms by polarization. Closed and complementary components have zero limiting flux, while remaining in the physical solution and the Green identity. Stone's identity
\(P_H'(E)=-\pi^{-1}\operatorname{Im}R_H^-(E)\)
proves (5).

Conservation of the complete current gives
\(\|A_{\rm ext}^-a\|,\|A_H^-a\|\le\|a\|\), including the contraction \(\Pi\). Their difference consequently has norm at most two. This proves the last inequality in (5). No identification of the entire physical absolutely continuous subspace with the selected channel range has been used.

At a genuine nonradiating eigenvalue \(\lambda\), the same compact Green pairing against its eigenprojection gives

$$
P_H(\{\lambda\})C_h(\lambda)=0,
\qquad
C_h(\lambda)^*P_H(\{\lambda\})=0.
\tag{32}
$$

One obtains (32) by retaining the complete physical radiation product and taking the exterior boundary limit; the eigenfield has zero open flux. Thus an atomic pole is annihilated in this product. This statement does not estimate a separate singular resolvent factor. On regular intervals the qualitative physical limiting absorption statement excludes a singular continuous contribution to these compact-source pairings; its numerical constant is not used in (5).

## Right spectral integral

For an interval \(J\), let \(\mathcal P_m\) be its dyadic subdivision and choose a tag \(\lambda_{m,j}\) in each cell \(J_{m,j}\). Define

$$
S_m=\sum_{J_{m,j}\in\mathcal P_m}
P_H(J_{m,j})C_h(\lambda_{m,j}).
\tag{33}
$$

Orthogonality of disjoint spectral projections and (4) give

$$
\|S_{m+1}-S_m\|
\le c_\alpha H_{\alpha,h}|J|^\alpha
2^{-m(\alpha-1/2)} .
\tag{34}
$$

Indeed each changed column is \(O(H_{\alpha,h}(|J|2^{-m})^\alpha)\), and the norm square of their sum is bounded by the sum of their squared norms. This is an operator-norm estimate, independent of the dimension of \(\mathcal C_h\). Since \(\alpha>1/2\), it proves convergence and independence of the tags.

For fixed \(h\), the qualitative regular boundary calculus permits evaluation of the squared norm of this limit:

$$
S_J^*S_J
=\int_J C_h(\lambda)^*P_H'(\lambda)C_h(\lambda)\,d\lambda .
\tag{35}
$$

It can equivalently be obtained by taking the limit in
\(S_m^*S_m=\sum_j C_h(\lambda_{m,j})^*P_H(J_{m,j})C_h(\lambda_{m,j})\).
Equation (32) removes the diagonal atomic contribution. Equation (5) bounds (35) by \(|J|/\pi^2\), proving (6).

Starting the same refinement at \(P_H(J)C_h(E)\), with \(E\in\overline J\), proves

$$
\|S_J-P_H(J)C_h(E)\|
\le
\frac{c_\alpha H_{\alpha,h}|J|^\alpha}
{1-2^{-(\alpha-1/2)}}.
\tag{36}
$$

Thus \(K_\alpha\) in (7) can be chosen as
\(c_\alpha/(1-2^{-(\alpha-1/2)})\).
The factor \(2^{m/2}\) in this refinement is why a Hölder exponent strictly above \(1/2\) is useful.

For step functions \(a:J\to\mathcal C_h\), disjoint spectral supports and (6) define

$$
\mathcal S_Ja=\int_J P_H(d\lambda)C_h(\lambda)a(\lambda),
\qquad
\|\mathcal S_Ja\|\le\pi^{-1}\|a\|_{L^2(J)} .
\tag{37}
$$

Extend by density. Its adjoint produces a genuine full physical diagonal row

$$
g_q=\mathcal S_J^*q\in L^2(J;\mathcal C_h),
\qquad
\|g_q\|_{L^2(J)}\le\pi^{-1}\|P_H(J)q\|.
\tag{38}
$$

In weak spectral notation, \(g_q(\lambda)\,d\lambda=C_h(\lambda)^*P_H(d\lambda)q\). This definition uses the full physical measure; it is valid without decomposing \(q\) into a selected wave-operator component and an unaccounted complement.

## Off-diagonal spectral annulus

For a dyadic distance \(\delta\), restrict (8) to
\(\delta/2<|\lambda-E|\le\delta\), and call the resulting operator \(T_\delta\). On either side of this annulus the column-valued function

$$
B_{E,\delta}(\lambda)
=\frac{C_h(E)-C_h(\lambda)}{\lambda-E}
\tag{39}
$$

has supremum norm at most \(C H_{\alpha,h}\delta^{\alpha-1}\) and Hölder seminorm at most \(C H_{\alpha,h}\delta^{-1}\). For the latter, the difference of the numerator costs
\(H_{\alpha,h}|\lambda-\mu|^\alpha/\delta\); the difference of the denominator costs
\(H_{\alpha,h}\delta^{\alpha-2}|\lambda-\mu|\), which is bounded by the same Hölder expression when \(|\lambda-\mu|\le C\delta\).

Apply the right spectral refinement (33)–(34) to \(B_{E,\delta}\), on intervals of length at most \(\delta\). Its initial term and its convergent refinement have norm at most
\(K_\alpha H_{\alpha,h}\delta^{\alpha-1}\). The integral has range in the actual annular spectral projection. Taking its adjoint gives

$$
\|T_\delta q(E)\|
\le K_\alpha H_{\alpha,h}\delta^{\alpha-1}
\bigl\|\mathbf 1_{\{\delta/2<|H_h-E|\le\delta\}}P_H(J)q\bigr\|.
\tag{40}
$$

This construction does not assume a differentiable physical generalized-wave field.

Spectral Fubini now supplies the extra square root of the annulus width:

$$
\begin{aligned}
\int_I
\bigl\|\mathbf 1_{\{\delta/2<|H_h-E|\le\delta\}}P_H(J)q\bigr\|^2\,dE
&\le2\delta\,\|P_H(J)q\|^2,\\
\|T_\delta q\|_{L^2(I)}
&\le K_\alpha H_{\alpha,h}
\delta^{\alpha-1/2}\|P_H(J)q\|.
\end{aligned}
\tag{41}
$$

Sum (41) over \(\delta=L2^{-j}\), \(j\ge0\). The series converges because \(\alpha>1/2\), proving (9) and defining the off-diagonal integral (8) in \(L^2\). Equations (39)–(41) retain any off-diagonal atomic contribution. The diagonal identity (32) is not used to delete \(C_h(E)^*P_H(\{\lambda\})q\) when \(E\ne\lambda\).

## Remaining diagonal term

For a fixed physical \(q\), the full boundary response on the patch decomposes, initially on sources for which the regular boundary formula is defined and then in \(L^2\), as

$$
\begin{aligned}
C_h(E)^*R_H^+(E)P_H(J)q
&=\operatorname{PV}\int_J\frac{g_q(\lambda)}{\lambda-E}\,d\lambda\\
&\quad+i\pi g_q(E)+(T_Jq)(E).
\end{aligned}
\tag{42}
$$

The first term is the ordinary vector-valued Hilbert transform of the full physical diagonal row (38). Its unnormalized \(L^2\) operator norm on the real line is \(\pi\), so (38) controls its \(L^2\) size. Equations (9) and (38) therefore control the \(L^2\) response of the frozen actual vector \(q=e_{0,h}\), with the explicit semiclassical factors already displayed.

If a smooth spectral cutoff \(\vartheta\) supported in \(J\) and equal to one near the observation interval is used, apply (42) to \(\vartheta(H_h)q\) and retain

$$
C_h(E)^*R_H^+(E)(1-\vartheta(H_h))q .
\tag{43}
$$

When the spectral distance of its support from the observation interval is \(d>0\), (43) has pointwise norm at most \(Ch^{1/2}d^{-1}\|q\|\). If \(d\) depends on \(h\), that dependence must remain explicit. No complementary spectral interval or early source has been discarded.

The bound (38) alone does not supply positive energy regularity for \(g_{e_{0,h}}\). In particular neither (42) nor the integrated \(L^2\) bound proves a small response at the prescribed energy. The coherent identity from [coherent response Ward identity](binary-coherent-response-ward.md),

$$
C_h(E)^*R_H^+(E)e_{0,h}
=\frac{i}{h}C_h(E)^*R_H^+(E)\widehat F_{0,h}(E)
+O(h^{9/2}),
\tag{44}
$$

still concerns the unchanged completed source. The new result isolates its off-diagonal spectral response with a quantitative \(L^2\) estimate; its surviving diagonal Hilbert transform remains a separate part of the original problem.

## Complete source quotient

The source-parameter difference quotient can be controlled exactly, including its diagonal in the full physical spectral measure. Set

$$
\begin{aligned}
\widehat F_{0,h}(E)
&=\int_0^\infty e^{itE/h}F_{0,h}(t)\,dt,\\
Z_h&=\int_0^\infty e^{itH_h/h}F_{0,h}(t)\,dt=-ih\,e_{0,h},\\
\mathcal Q_h(E)
&=\int_0^\infty
\frac{e^{itE/h}-e^{itH_h/h}}{E-H_h}F_{0,h}(t)\,dt .
\end{aligned}
\tag{45}
$$

The quotient in (45) is defined by its continuous scalar extension at \(E=H_h\); it is not a resolvent boundary value. The compact global energy factor in \(F_{0,h}\) also makes the following identity valid in \(D(H_h)\):

$$
\widehat F_{0,h}(E)-Z_h=(E-H_h)\mathcal Q_h(E).
\tag{46}
$$

There is a useful causal form of the double-time vector from the previous note:

$$
\begin{aligned}
D_h(E)&=\int_0^\infty e^{iuE/h}\mathcal G_h(u)\,du,
&\mathcal Q_h(E)&=\frac{i}{h}D_h(E),\\
\mathcal G_h(u)&=\int_0^\infty e^{isH_h/h}F_{0,h}(u+s)\,ds,
&\|\mathcal G_h(u)\|&\le\frac A2h^6(1+u)^{-2}.
\end{aligned}
\tag{47}
$$

Here \(A\) is a fixed constant in (2). The substitution \(u=t-s\) proves (47) by absolutely convergent Bochner integrals. In particular,

$$
\sup_E\|D_h(E)\|\le\frac A2h^6,
\qquad
\sup_E\|\mathcal Q_h(E)\|\le\frac A2h^5.
\tag{48}
$$

Plancherel in the displayed, unnormalized Fourier convention proves more than a pointwise first-difference estimate. If \(|D_E|^s\) is the Fourier multiplier with symbol \(|\xi|^s\), then

$$
\bigl\||D_E|^sD_h\bigr\|_{L^2_E}
\le\frac{A\sqrt{2\pi}}2
h^{13/2-s}
B(2s+1,3-2s)^{1/2},
\qquad 0\le s<\frac32 .
\tag{49}
$$

For example,
\(\|D_h\|_2\le A\sqrt{\pi/6}\,h^{13/2}\) and
\(\|\partial_ED_h\|_2\le A\sqrt{\pi/6}\,h^{11/2}\).
This is a genuine weak \(L^2_E\) derivative of the exact complete-source vector. It does not require the nonintegrable second pointwise source time moment.

The same Plancherel calculation applied directly to (2) gives

$$
\begin{aligned}
\bigl\||D_E|^s\widehat F_{0,h}\bigr\|_2
&\le A\sqrt{2\pi}\,
h^{13/2-s}B(2s+1,5-2s)^{1/2},
&&0\le s<\frac52,\\
\bigl\||D_E|^s\rho\widehat F_{0,h}\bigr\|_2
&\le A\sqrt{2\pi}\,
h^{13/2-s}B(2s+1,3-2s)^{1/2},
&&0\le s<\frac32 .
\end{aligned}
\tag{50}
$$

The endpoint statements use the usual homogeneous Besov seminorms:

$$
\begin{aligned}
[\widehat F_{0,h}]_{\dot B^{5/2}_{2,\infty}}
&\le Ch^4,\\
[\rho\widehat F_{0,h}]_{\dot B^{3/2}_{2,\infty}}
+[D_h]_{\dot B^{3/2}_{2,\infty}}
&\le Ch^5 .
\end{aligned}
\tag{51}
$$

For completeness, a frequency block \(|\xi|\asymp N\) in energy corresponds to \(u\asymp hN\) in (47). Its \(L^2_E\) norm is bounded by
\(Ch^{13/2}(hN)^{1/2}(1+hN)^{-2}\).
Multiplication by \(N^{3/2}\) gives \(Ch^5\), uniformly in the block. Replacing the power \(2\) by \(3\) gives the first line of (51). Thus (51) follows directly from the actual causal tails, without a resolvent estimate.

On a regular boundary patch, (46) isolates the source-parameter contribution to the actual response:

$$
\begin{aligned}
\frac{i}{h}C_h(E)^*R_H^+(E)\widehat F_{0,h}(E)
&=\frac{i}{h}C_h(E)^*R_H^+(E)Z_h+\mathcal S_h(E),\\
\mathcal S_h(E)&=-\frac{i}{h}C_h(E)^*\mathcal Q_h(E),\\
\|\mathcal S_h\|_{L^\infty_E}&\le Ch^{9/2},
&\|\mathcal S_h\|_{L^2_E}&\le Ch^5 .
\end{aligned}
\tag{52}
$$

The \(L^2\) norm is taken on the admitted bounded energy patch, or after a fixed smooth energy cutoff. The first bound uses (48); the second uses (49) at \(s=0\). With (4), the same contribution has the explicit local Besov estimate

$$
[\mathcal S_h]_{B^\alpha_{2,\infty}}
\le C_\alpha
\bigl(h^{5-2\alpha}+h^5L_{\Pi,\alpha}(h)\bigr).
\tag{53}
$$

To verify (53), put the energy increment on \(C_h\) and on \(D_h\) separately, using
\(\|\Delta_\varepsilon D_h\|_2
\le Ch^{13/2}\min\{1,|\varepsilon|/h\}\).
This retains the whole \(F_{0,h}\), including \(-\chi(H_h)W_hb_4\) and the early time interval.

The distinction between the two spectral variables is exact. In any full physical spectral representation, the numerator in (45) is
\(\widehat F_{0,h}(E;\lambda)-\widehat F_{0,h}(\lambda;\lambda)\);
the second term is precisely the spectral coefficient of \(Z_h=-ih e_{0,h}\).
Equations (46) and (52) therefore control the entire source-parameter difference quotient. They leave the diagonal physical vector \(Z_h\), rather than assigning extra \(\lambda\)-regularity to it.

## Fractional off-diagonal response

The annular proof also gives a positive, but subcritical, amount of energy regularity for \(T_J\). Use smooth dyadic annular cutoffs in (39), and a fixed smooth cutoff in \(E\) supported inside the regular patch. These choices change none of the estimates or retained spectral components.

Write \(\varepsilon=|E-F|\). For annuli with \(\delta\ge2\varepsilon\), the difference of the two column quotients has two contributions: the energy change of \(C_h(E)\), and the change of the denominator and annular cutoff. The right spectral refinement and the same spectral Fubini calculation as (41) give

$$
\|\Delta_\varepsilon T_\delta q\|_{L^2_E}
\le C_\alpha H_{\alpha,h}
\left(
\varepsilon^\alpha\delta^{-1/2}
+\varepsilon\delta^{\alpha-3/2}
\right)\|P_H(J)q\|.
\tag{54}
$$

For \(\delta<2\varepsilon\), apply (41) to each translated term separately. Summing the two ranges yields

$$
\boxed{
\|\Delta_\varepsilon T_Jq\|_{L^2_E}
\le C_{\alpha,J}H_{\alpha,h}
\varepsilon^{\alpha-1/2}\|P_H(J)q\|,
\qquad
T_J:L^2_{\rm phys}\longrightarrow
B^{\alpha-1/2}_{2,\infty}.
}
\tag{55}
$$

In the first range, the sum is dominated by its annulus \(\delta\asymp\varepsilon\); in the second, the geometric series has ratio \(2^{-(\alpha-1/2)}\). Thus the gain in (55) is
\(0<\alpha-1/2<1/2\).
It does not meet the one-dimensional point-evaluation threshold. The complete-source term in (52) is already pointwise small, while (55) is the regularity presently obtained for the actual off-diagonal physical PV operator.

## Cutoff spectral estimate

There is a second small-band estimate which does not use energy regularity of \(C_h\). It applies to the same column and unchanged collar. Fix
\(s=1/2+\epsilon\), \(0<\epsilon<1/2\).
Let \(g_E=\eta_\infty\Phi_{{\rm ext},h}^-(E)\), extended by zero through the inner collar. The bootstrap in (18), followed by full physical reconstruction and this fixed cutoff, gives

$$
\|\rho^{-s}g_E\|_{\mathcal D_H}
\le C_sh^{-1/2}.
\tag{56}
$$

This uses the accepted \(X_{h,-1}\) inverse once; it requires no new radius or inverse on another weighted space. The extension obeys the exact full physical equation
\((H_h-E)g_E=C_h(E)\).
Let \(\kappa_L\) equal one on the ball containing the compact source, vanish beyond radius \(2L\), and vary only where \(\rho\asymp L\). For every sufficiently large \(L\),

$$
u_{E,L}=\kappa_Lg_E,
\qquad
C_h(E)=(H_h-E)u_{E,L}-[H_h,\kappa_L]g_E,
\qquad
\|u_{E,L}\|\le C_sh^{-1/2}L^s .
\tag{57}
$$

All complementary and child tails remain in (56)–(57). In particular \(u_{E,L}\) is a cutoff of the actual full exterior column.

Let \(P_\delta(E)=\mathbf1_{\{|H_h-E|\le\delta\}}\), with the energies in the fixed bounded physical window. The global physical supercharge identities \(Q_h^2=H_h\) and \([Q_h,\kappa_L]=O(h/L)\) imply

$$
\begin{aligned}
\|P_\delta(E)[H_h,\kappa_L]g_E\|
&\le C_s h^{1/2}L^{s-1},\\
\|P_\delta(E)C_h(E)\|
&\le C_s\left(
\delta h^{-1/2}L^s+h^{1/2}L^{s-1}
\right).
\end{aligned}
\tag{58}
$$

To justify the first line in the form domain, write
\([H_h,\kappa_L]=Q_h[Q_h,\kappa_L]+[Q_h,\kappa_L]Q_h\).
The factor \(P_\delta(E)Q_h\) is uniformly bounded on the fixed energy window. On the annulus supporting \(d\kappa_L\), the exact homogeneous equation and the scalar IMS identity give
\(\|\zeta_LQ_hg_E\|\le C\|\zeta_{1,L}g_E\|\).
Equation (56) bounds the last norm by \(C_sh^{-1/2}L^s\).
This proves the displayed bound without claiming that the full physical kinetic energy is bounded by \(H_h\).

Take \(L=h/\delta\), for \(0<\delta\le c h\), with \(c>0\) small enough that this radius contains the original collar. Equation (58) becomes

$$
\boxed{
\|P_\delta(E)C_h(E)\|
\le C_\epsilon h^\epsilon\delta^{1/2-\epsilon}.
}
\tag{59}
$$

Every physical spectral component, including an off-diagonal point-state projection, participates in (59). The estimate uses no physical resolvent boundary constant.

## Complex-height response

Dyadic spectral integration of (59), together with
\(\|C_h(E)\|\le Ch^{1/2}\) outside the \(\delta\le ch\) band, gives

$$
\boxed{
\|R_H(E\pm i\eta)C_h(E)\|
\le C_\epsilon h^\epsilon\eta^{-1/2-\epsilon},
\qquad 0<\eta\le c h .
}
\tag{60}
$$

Indeed the squared contribution from a band of radius \(\delta\ge\eta\) is at most
\(C_\epsilon h^{2\epsilon}\delta^{-1-2\epsilon}\).
Its dyadic sum is controlled by \(\delta\asymp\eta\); the farther spectrum contributes at most \(Ch^{-1}\), which is smaller than the same right side squared.

Applying the adjoint estimate to the unchanged \(e_{0,h}\) in (2) proves

$$
\boxed{
\|C_h(E)^*R_H(E+i\eta)e_{0,h}\|
\le C_\epsilon h^{5+\epsilon}\eta^{-1/2-\epsilon}.
}
\tag{61}
$$

For example, fix \(0<\kappa<1/3\), take
\(\eta=h^{4/3-\kappa}\), and choose
\(0<\epsilon\le3\kappa/4\).
Then

$$
\|C_h(E)^*R_H(E+i h^{4/3-\kappa})e_{0,h}\|
\le C_{\epsilon,\kappa}h^{13/3+\kappa/4}
=o(h^{13/3}).
\tag{62}
$$

The complex-height estimate keeps every physical return and requires neither continued capture nor a physical LAP budget. It does not permit passage to \(\eta=0\) with the same bound.

## Scope

The new estimates control the complete source-parameter quotient, the full optical diagonal, the off-diagonal PV operator, and the response at a quantitative complex height. The real-axis term
\(\operatorname{PV}\int g_{e_{0,h}}(\lambda)/(\lambda-E)\,d\lambda\)
in (42) remains. None of the positive regularity statements above changes that spectral diagonal into the already controlled source-parameter variable. This note therefore freezes at these actual estimates and does not infer a prescribed-energy observation from them.
