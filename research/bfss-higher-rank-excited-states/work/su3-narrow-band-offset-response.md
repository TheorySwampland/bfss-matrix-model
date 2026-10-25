# SU(3) narrow-band offset response

Date: 2026-10-25. Batch: 105. A complete energy-offset source inside the actual narrow Dirichlet band has a small full physical response at the unchanged height. Its well-conditioned source image then gives a controlled component of the original narrow-band observation: removing that component changes the complete positive observation by less than \(\kappa_*/256\). The image and its remaining complement are determined by the actual local source Gram, with every band multiplicity retained. No exterior inverse bound or independent estimate of temporary-wall terms is used.

The research [entry](../ENTRY.md) was read fully, together with the latest first next step in [status](../STATUS.md). The physical band and its literal source are those of [transmission spectral window](su3-transmission-spectral-window.md). The new source-tested conormal estimate stated below is supplied by the companion [window conormal source](su3-window-conormal-source.md). Its Gaussian-locality derivation is not repeated here. This note uses that small boundary source to bound an actual full response, then transfers the bound to a component of the original \(\mathcal C_E\) through a finite local Gram. These deductions await independent review.

## Actual band and source

Keep the unchanged parameters and full physical operator

\[
\begin{gathered}
H=H_3^{\rm phys}\ge0,\qquad p=1+M,\quad M\ge1,
\quad E\in[M/2,M],\\
z=E+i\zeta,\qquad \zeta=2^{-19500}\sqrt M\,p^{-5},
\qquad L=2^{4835}p,\qquad \kappa_*=2^{-14672}p^{-4},\\
s=2^{40}+8\log(2p),\qquad t=L^2/(2s),\qquad
\omega=\sqrt2s/L,\qquad w_M=4s\sqrt M/L.
\end{gathered}
\tag{1}
\]

Let \(\Omega=B_{2L}\), \(H_\Omega=H_{B_{2L}}^D\), and

\[
\begin{gathered}
I_E=[(\sqrt E-\omega)^2,(\sqrt E+\omega)^2],
\qquad \Pi_E=\mathbf1_{I_E}(H_\Omega),\\
\mathcal E_E=\operatorname{Ran}\Pi_E,\qquad
\Lambda_E=H_\Omega|_{\mathcal E_E},\qquad
J=e_\Omega|_{\mathcal E_E},\qquad
F_E=f_{E,t}(\Lambda_E),\qquad
K_E=(\Lambda_E-E)/w_M.
\end{gathered}
\tag{2}
\]

Here \(f_{E,t}\) is the already fixed Gaussian wave-frequency filter. The maps satisfy \(\|F_E\|\le9/8\), \(\|K_E\|\le1\), and \(J\) is an \(L^2\) isometry into the global physical form domain. The whole physical local eigenspace, including degeneracies, ordinary labels and all Clifford components, is used in (2).

Let \(A=X_LP_{\rm v}\) be precisely the accepted retained compact observation. It is an orthogonal physical multiplication projection. Set

\[
\mathcal R_E=\Pi_Er_\Omega A,\qquad
\mathcal C_E=JF_E\mathcal R_E,\qquad
\mathcal D_E=JK_EF_E\mathcal R_E.
\tag{3}
\]

Thus \(\mathcal C_E\) is the unchanged narrow-band source map, and \(\mathcal D_E\) is its normalized local energy-offset column. Both have norm at most \(9/8\). The latter is not obtained by commuting a local energy multiplier through \(A\).

## Source-tested conormal input

Let \(\Sigma=\partial B_{2L}\), let \(B_\Omega=\partial_n/2\) use the outward physical normal, and let \(\tau_\Sigma\) be the global trace. The companion calculation proves the complete normalized boundary-source response bound

\[
\boxed{
\left\|\zeta(H-z)^{-1}\tau_\Sigma^*
B_\Omega F_E\mathcal R_E\right\|
\le\eta_B,
\qquad
\eta_B=2^{-26999}p^{-39/8}
<\frac{\zeta}{16}.
}
\tag{4}
\]

The first estimate is an operator norm on all original physical source inputs. The conormal source is interpreted in the actual global physical form dual; it is not promoted to \(L^2\). Its proof uses the source placement \(F_E\mathcal R_E\), the actual large-ball Rellich upper estimate, and a physical trace bound. It requires no outgoing exterior estimate. The displayed comparison with the active height follows from
\(\eta_B/\zeta=2^{-7499}p^{1/8}/\sqrt M<1/16\), using \(p\le2M\).

The bound (4) concerns the filtered, spatially admitted source. It supplies no lower conormal Gram on the whole band and no small estimate for \(B_\Omega\Pi_E\) on arbitrary band vectors.

## Complete response of the energy-offset column

The exact global form identity for zero extension of a physical Dirichlet vector gives

\[
\boxed{
(H-E)\mathcal C_E
=w_M\mathcal D_E
+\tau_\Sigma^*B_\Omega F_E\mathcal R_E.
}
\tag{5}
\]

The boundary sign is positive: integration by parts in \(\Omega\) produces \(\frac12\partial_n\) against the boundary value of the global test. Every vector in the band is smooth up to \(\Sigma\), while its zero extension belongs to the global form domain. Consequently (5) is an actual form-dual identity and does not require a global operator-domain assertion for \(J\).

Apply the full physical resolvent to (5). The exact relation \((H-E)=(H-z)+i\zeta\) yields

\[
w_M\zeta(H-z)^{-1}\mathcal D_E
=\zeta\mathcal C_E
+i\zeta^2(H-z)^{-1}\mathcal C_E
-\zeta(H-z)^{-1}\tau_\Sigma^*
B_\Omega F_E\mathcal R_E.
\tag{6}
\]

All three terms are kept. In particular, the last one is the complete physical reinjection of the boundary source; it includes the full core and every child branch. Equations (3), (4), and \(\|\zeta(H-z)^{-1}\|\le1\) prove the new full-response estimate

\[
\boxed{
\|\zeta(H-z)^{-1}\mathcal D_E\|
\le\frac{3\zeta}{w_M}
=\frac{96\kappa_*}{s}.
}
\tag{7}
\]

The two volume terms in (6) cost at most \(9\zeta/4\), and the boundary term costs less than \(\zeta/16\), so the numerator 3 is conservative. The equality on the right is exact for (1). This is a response bound for a complete source column built from the actual local band. It contains no factor equal to the band dimension and no inverse-height loss.

Equation (7) alone cannot be divided by \(K_E\) to control \(\mathcal C_E\). The band may contain \(\lambda=E\), and its source Gram need not commute with \(K_E\). The next step uses the actual source image instead.

## Component selected by local source data

The full local source Gram is

\[
G_A=\mathcal R_E\mathcal R_E^*
=\Pi_Er_\Omega A e_\Omega\Pi_E\big|_{\mathcal E_E},
\qquad 0\le G_A\le I.
\tag{8}
\]

Every entry in this finite operator uses the actual physical Dirichlet band and the original spatial observation. Define

\[
\begin{gathered}
W_E=K_EF_EG_AF_EK_E\ge0,
\qquad d_s=\frac1{16\sqrt s},\\
\pi_{\rm vis}=\mathbf1_{[d_s^2,\infty)}(W_E),\qquad
P_{\rm vis}=J\pi_{\rm vis}J^*,\qquad
\mathcal C_E^{\rm vis}=P_{\rm vis}\mathcal C_E,\qquad
\mathcal C_E^{\rm weak}=(I-P_{\rm vis})\mathcal C_E.
\end{gathered}
\tag{9}
\]

The label \({\rm vis}\) means visible to the energy-offset source column (3); it makes no radiation claim. The definition retains the full source Gram and its cross terms. In particular, \(G_A\) is not replaced by the identity or by its diagonal in a Dirichlet eigenbasis. These objects require only local physical spectral data, rather than information about the global resolvent or its unknown point spectrum.

Since \(\mathcal D_E\mathcal D_E^*=JW_EJ^*\), the threshold in (9) gives a bounded right inverse on this source image. More explicitly,

\[
Z_s=\mathcal D_E^*
(\mathcal D_E\mathcal D_E^*)^{-1}P_{\rm vis},
\qquad
\mathcal D_E Z_s=P_{\rm vis},
\qquad \|Z_s\|\le d_s^{-1}.
\tag{10}
\]

The inverse is taken only on \(P_{\rm vis}\), where it exists by the displayed threshold. Its norm follows directly from the singular values of \(\mathcal D_E\). It is a finite local source inverse, not an inverse of the exterior or transmission operator.

Combining (7) and (10), and then using \(\|\mathcal C_E\|\le9/8\), proves an actual bound for the selected part of the original source:

\[
\boxed{
\begin{aligned}
\|\zeta(H-z)^{-1}P_{\rm vis}\|
&\le\frac{1536\kappa_*}{\sqrt s}
\le\frac{3\kappa_*}{2048},\\
\|\zeta(H-z)^{-1}\mathcal C_E^{\rm vis}\|
&\le\frac{27\kappa_*}{16384}.
\end{aligned}
}
\tag{11}
\]

No lower bound on the dimension of this source image is asserted. The estimate holds for every direction it contains, with full multiplicity. A component on which the offset column is weak remains in \(\mathcal C_E^{\rm weak}\).

## Positive observation and unchanged transmission

Write \(B_\zeta(E)=\zeta\operatorname{Im}(H-z)^{-1}\). The two response maps for \(\mathcal C_E\) and \(\mathcal C_E^{\rm weak}\) have norms at most \(9/8\). Their difference is the map bounded in (11). Taking the full Gram difference therefore gives

\[
\boxed{
\|\mathcal C_E^*B_\zeta\mathcal C_E
-(\mathcal C_E^{\rm weak})^*B_\zeta\mathcal C_E^{\rm weak}\|
\le\frac{243}{65536}\kappa_*
<\frac{\kappa_*}{256}.
}
\tag{12}
\]

Both mixed terms between the selected and remaining source are included. Equation (12) is a quantitative component estimate for the original narrow-band positive observation, rather than merely a conormal norm bound.

For either source column \(\mathcal C=\mathcal C_E^{\rm vis}\) or \(\mathcal C_E^{\rm weak}\), its actual valley source and response retain the literal placement

\[
\mathcal F_z(\mathcal C)=r_{\rm v}(b\mathcal C+N(z)\mathcal C),
\qquad
\mathcal U_z(\mathcal C)
=R_D\mathcal F_z(\mathcal C)
+P\Lambda_p^{-1}P(\bar z)^*\mathcal F_z(\mathcal C),
\qquad
e_{\rm v}\mathcal U_z(\mathcal C)=b(H-z)^{-1}\mathcal C.
\tag{13}
\]

These are the already established transmission maps. In particular, the cutoff \(b\) is kept on the new source, whose support need not lie on \(b=1\). Multiplication by \(b\) transfers (11) to the corresponding complete coherent valley response. The temporary-wall term and the boundary correction are not separately bounded in this transfer, so their pole cancellation is preserved.

The remaining local data obey a precise weak-source condition. For every \(v\in(1-\pi_{\rm vis})\mathcal E_E\),

\[
\boxed{
\|A J F_EK_Ev\|^2
=\langle v,W_Ev\rangle
\le\frac1{256s}\|v\|^2.
}
\tag{14}
\]

This condition includes exact central local levels through \(K_Ev=0\), but can also reflect correlations with the original observation. It is not replaced by a narrow energy cutoff or an assumed lower source Gram. The response of \(\mathcal C_E^{\rm weak}\) has not been bounded.

Combining (12) with the accepted spectral-window error and coercive deletion gives

\[
\|X_LB_\zeta(E)X_L\|
\le
\|(\mathcal C_E^{\rm weak})^*B_\zeta(E)\mathcal C_E^{\rm weak}\|
+\frac{131}{512}\kappa_*.
\tag{15}
\]

Thus a bound of \(\kappa_*/2\) for the remaining weak-source observation would suffice. That final bound remains open. The new conclusion is the small complete response of the energy-offset column and the controlled contribution (12) of its quantitatively invertible local source image. No physical point branch has been deleted without its response estimate, and no excited state has been constructed or excluded.
