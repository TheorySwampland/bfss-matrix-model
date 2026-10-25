# SU(3) admitted radiation response

Date: 2026-10-25. Batch: 108. On the actual admitted isometry from the preceding batch, replacing the central weak column by its compact physical input changes the full normalized response by less than \(\kappa_*/256\). The complete Cartan radiation of the corresponding coefficient space also has a uniform response estimate on all envelope mixtures. The remaining physical comparison operator is explicit. Its response and the complementary input space remain uncontrolled; the strong wave-operator construction is not promoted to a quantitative comparison at the active height.

The research [entry](../ENTRY.md) was read fully, together with the current first next step in [status](../STATUS.md). The physical isometry is from [central weak admission](su3-central-weak-admission.md). The accepted response inputs are [coercive observation reduction](su3-coercive-observation-return.md), [transmission spectral window](su3-transmission-spectral-window.md), [narrow-band offset response](su3-narrow-band-offset-response.md), and [weak source localization](su3-weak-source-localization.md). The complete Cartan wave operator is that of [complete singleton radiation](su3-complete-singleton-radiation.md). These deductions await independent review.

## Original physical response

Keep

\[
\begin{gathered}
p=1+M,\quad M\ge1,\quad E\in[M/2,M],\qquad
z=E+i\zeta,\quad \zeta=2^{-19500}\sqrt M\,p^{-5},\\
L=2^{4835}p,\qquad \kappa_*=2^{-14672}p^{-4},\qquad
s=2^{40}+8\log(2p),\qquad
N=\left\lfloor\sqrt s/2^{18}\right\rfloor,\\
R=2^{800}p,\qquad a_M=2^{-388}\sqrt{\log(2p)/p},\\
\mathscr B_z=\zeta(H_3^{\rm phys}-z)^{-1}.
\end{gathered}
\tag{1}
\]

Let \(U=U_{M,E}:\mathscr K_{M,E}\to\mathcal H_{\rm phys}\) be the actual isometry already constructed, and \(T=T_{M,E}\) its complete Weyl coefficient isometry. Its dimension is \(2^{15}N^{18}\), and every mixture of those coefficients is retained. Keep the original \(A\), \(\mathcal C\), \(\mathcal C_{\rm weak}\), and central column \(\mathcal C_0\).

The source norm \(\|(1-A)U\|\) is not used to pay its response. Since \(U\) is supported in \(B_L\), its removed source is exactly in the already controlled coercive region:

\[
(1-A)U
=\mathbf1_{\{\rho<L,\ \rho\ge R,\ q\ge a_M\}}U.
\tag{2}
\]

The complete coercive response bound, including its physical reinjection, therefore gives

\[
\|\mathscr B_z(1-A)U\|
\le2^{-16393}p^{-11/2}.
\tag{3}
\]

This is an estimate for the full physical resolvent on that source. It includes every point and continuous branch and is much smaller than the available source-norm bound.

The accepted spectral-window and visible-column estimates retain their original order:

\[
\|\mathscr B_z(\mathcal C-A)\|
\le\frac{\kappa_*}{2048},\qquad
\|\mathscr B_z(\mathcal C-\mathcal C_{\rm weak})\|
\le\frac{27\kappa_*}{16384}.
\tag{4}
\]

Consequently the exact source-column identity and its bound are

\[
\boxed{
\begin{aligned}
\mathscr B_z\mathcal C_{\rm weak}U
&=\mathscr B_zU+\mathcal E_{\rm w},\\
\mathcal E_{\rm w}
&=\mathscr B_z(\mathcal C_{\rm weak}-\mathcal C)U
+\mathscr B_z(\mathcal C-A)U
-\mathscr B_z(1-A)U,\\
\|\mathcal E_{\rm w}\|
&\le\frac{35\kappa_*}{16384}
+2^{-16393}p^{-11/2}
<\frac{\kappa_*}{256}.
\end{aligned}
}
\tag{5}
\]

The same strict upper bound holds with \(\mathcal C_0\) replacing \(\mathcal C_{\rm weak}\): the accepted additional error is at most \(2^{-23628}p^{-4}\), and the numerical margin in (5) pays it. Neither the weak projection nor the central projector has been commuted through the source Gram. Equation (5) estimates the actual response difference; it is not another assertion that the two source columns are close in norm.

## Uniform free response

Choose the admissible cube orientation in the preceding construction so that its first axis is parallel to the outward carrier \(\xi_E\), which is also parallel to its regular center. Its side is \(b_\square=L/64\), and \(|\xi_E|=\sqrt{2E}=:v_E\). This specifies a permissible instance of the preceding isometry; it does not rotate a previously fixed source without declaring the choice.

First consider one labeled cube, before Weyl reconstruction, with coefficient isometry \(T_\square\). Use the unitary Fourier transform and write \(\eta=\xi-\xi_E\). For each fixed transverse Fourier coordinate, Cauchy--Schwarz in the first position coordinate gives

\[
|\widehat f(\xi_1,\xi')|^2
\le\frac{b_\square}{2\pi}
\int_{\text{first interval}}|\mathcal F' f(x_1,\xi')|^2\,dx_1.
\tag{6}
\]

This holds for arbitrary Clifford-valued mixtures, without summing over a basis of the coefficient space. On \(|\eta_1|\le v_E/2\), the change of variable
\(u=(\xi_1^2+|\xi'|^2)/2-E\) has derivative \(\xi_1\ge v_E/2\). The integral of \(\zeta^2/(u^2+\zeta^2)\) over the real line is \(\pi\zeta\). Equations (6) and Plancherel therefore bound this part of the squared response by \(\zeta b_\square/v_E\).

The zero extension of a sine envelope is in \(H^1\), so an \(H^2\) tail estimate is unavailable. Its actual Fourier tail can nevertheless be evaluated. For the span of the first \(N\) normalized sine functions on an interval of length \(b_\square\), direct integration gives, uniformly over all coefficient mixtures,

\[
\left\|\mathbf1_{\{|\eta_1|>Q\}}T_\square\right\|^2
\le\frac{128\pi}{27}
\left(\frac{N}{b_\square Q}\right)^3
<16\left(\frac{N}{b_\square Q}\right)^3,
\qquad Q\ge\frac{2\pi N}{b_\square}.
\tag{7}
\]

For clarity, writing \(k_n=n\pi/b_\square\), the exact transform of the normalized sine is

\[
\widehat\phi_n(\eta)
=\frac{k_n[1-(-1)^n e^{-ib_\square\eta}]}
{\sqrt{\pi b_\square}(k_n^2-\eta^2)}.
\]

On this tail the denominator in absolute value is at least \(3\eta^2/4\). Cauchy--Schwarz over the sine index uses \(\sum_{n\le N}n^2\le N^3\); integration of \(\eta^{-4}\) over both tails gives (7). Tensoring with the transverse space and the full Clifford carrier does not change the operator norm. This is the cubic squared-norm tail of the true zero extension, not a smooth-envelope replacement.

The parameters satisfy \(v_E/2\ge2\pi N/b_\square\). Applying (7) with \(Q=v_E/2\), and using the contraction bound for the resolvent on the discarded Fourier region, proves

\[
\left\|\zeta(K-z)^{-1}T_\square\right\|^2
\le\frac{\zeta b_\square}{v_E}
+128\left(\frac{N}{b_\square v_E}\right)^3,
\qquad K=-\tfrac12\Delta_{\mathbb R^{18}}.
\tag{8}
\]

The six exact Weyl copies have disjoint initial spatial supports. Their normalized sum is \(T\). The free resolvent commutes with the actual Weyl action, including the Clifford factor. Applying Cauchy--Schwarz to this finite sum retains all cross terms and gives the conservative complete-space estimate

\[
\boxed{
\begin{aligned}
q_{\rm C}
&:=\left\|\zeta(K-z)^{-1}T\right\|^2\\
&\le\frac{6\zeta b_\square}{v_E}
+768\left(\frac{N}{b_\square v_E}\right)^3\\
&\le12\kappa_*
+2^{-14475}N^3p^{-9/2}\\
&=\left(12+2^{197}N^3p^{-1/2}\right)\kappa_*.
\end{aligned}
}
\tag{9}
\]

Here \(v_E\ge\sqrt M\), \(M\ge p/2\), and \(b_\square=2^{4829}p\). No angular, envelope or Clifford multiplicity factor occurs except the explicitly paid finite Weyl sum. The estimate is uniform on the entire admitted coefficient space, not just on a selected packet.

## Actual radiation component and remaining source

The accepted complete Cartan wave operator \(W_{\rm C}\) is an isometry and intertwines the physical Hamiltonian with \(K\). Thus (9) is an actual physical response estimate:

\[
\boxed{
\mathscr B_zW_{\rm C}T
=W_{\rm C}\zeta(K-z)^{-1}T,\qquad
\|\mathscr B_zW_{\rm C}T\|^2\le q_{\rm C}.
}
\tag{10}
\]

It uses the full physical resolvent; no independent free resolvent is substituted for the physical source. It does not yet estimate \(\mathscr B_zU\).

Define the actual comparison column

\[
\mathfrak D_{M,E}=U-W_{\rm C}T.
\tag{11}
\]

Combining (5) and (10), with all source factors in their original order, yields

\[
\boxed{
\mathscr B_z\mathcal C_{\rm weak}U
=W_{\rm C}\zeta(K-z)^{-1}T
+\mathscr B_z\mathfrak D_{M,E}
+\mathcal E_{\rm w}.
}
\tag{12}
\]

The central source has the same identity with its already paid error. In particular the remaining comparison is the response of (11), rather than the much larger source-norm difference between the weak column and its admitted input.

Let \(P_U=UU^*\). On the full original input space the exact unresolved decomposition is

\[
\begin{aligned}
\mathscr B_z\mathcal C_{\rm weak}
={}&W_{\rm C}\zeta(K-z)^{-1}TU^*
+\mathscr B_z\mathfrak D_{M,E}U^*
+\mathcal E_{\rm w}U^*\\
&+\mathscr B_z\mathcal C_{\rm weak}(1-P_U).
\end{aligned}
\tag{13}
\]

Thus the physical comparison column and the complementary admitted source remain separate, literal operators. No assertion is made that the large finite space exhausts the original source.

The current bound (9) itself does not meet the sufficient target \(\kappa_*/2\): even its leading conservative term is \(12\kappa_*\). This failure of an upper bound is not a lower bound or proof that the target is false. More importantly, no bound at the required scale has been proved for \(\mathscr B_z\mathfrak D_{M,E}\). The existing wave-operator limit is strong convergence on each coefficient; it supplies no quantitative comparison with the particular compact correction at the unchanged radius. Its smooth compact-momentum Cook argument also cannot be applied directly to the zero-extended sine space as if it had a second derivative. The charge-width estimate from the preceding batch remains much larger than \(\zeta\) and does not resolve either issue.

For the joined valley problem, (12)--(13) are applied to the full source \(b\mathcal C+\mathcal N(z)\mathcal C\) through the original coherent transmission identity. The temporary-wall inverse and boundary reinjection are not separated. Exact central local levels, full band multiplicity, all child branches and the complementary physical source remain. The next missing estimate is quantitative physical propagation of (11), together with control of the last term of (13); neither is replaced by a presumed small admission or a presumed radiation-completeness statement.
