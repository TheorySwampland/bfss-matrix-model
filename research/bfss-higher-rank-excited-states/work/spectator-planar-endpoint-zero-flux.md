# Spectator planar zero endpoint flux

Date: 2026-10-22. Batch: 077. Status: zero planar endpoint flux on the actual maximal domain with finite ordinary incoming side observation, and the resulting minimal-domain lateral-flux estimate; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The proof combines the new [fixed-scale concentration](spectator-planar-endpoint-concentration.md), [actual nonlinear coisotropic calculus](spectator-planar-coisotropic-log-calculus.md), [three-leaf logarithm](spectator-coisotropic-leaf-logarithm.md), and [side and source assembly](spectator-planar-logarithmic-flux-assembly.md). No old enclosure, trajectory, or finite-propagation certificate is rerun.

## Result

Keep the actual operator and its physical realizations,

$$
P_{h,\zeta}=P_h-\zeta h^{4/3},\qquad
P_{\min}=\overline{P_{h,\zeta}|_{\mathscr C}},
\qquad P_{\max}=P_{\min}^*,
\tag{1}
$$

where \(\mathscr C\) is the original physical compact smooth core. Fix a sufficiently small complete planar aperture inside the accepted nonlinear block, with all stable and unstable faces, and its proper wider padding. The entry radius is fixed sufficiently large. Constants are uniform for small \(h>0\) and \(\zeta\) in a fixed compact real interval.

For every

$$
u\in D(P_{\max}),\qquad J_{\mathrm{in}}(u)<\infty,
\tag{2}
$$

the actual endpoint defect of the aperture vanishes:

$$
\boxed{
e_\infty(u)=
\lim_{t\downarrow0}\|C_a(t)\mathcal W_hu(t)\|^2=0.
}
\tag{3}
$$

Here \(J_{\mathrm{in}}\) is the ordinary incoming current from the accepted oriented-face construction. It is not the stronger inverse-clock side norm. The complete forty-five-coordinate operator, forty-four tangential pairs, and Clifford coefficient space remain present.

In particular, on the actual minimal-domain intersection
\(D(P_{\min})\cap\{J_{\mathrm{in}}<\infty\}\),
the accepted strong source estimate becomes

$$
\boxed{
\left|
\sqrt{J_{\mathrm{out}}(u)}
-\sqrt{E_{\mathrm{ent}}(u)+J_{\mathrm{in}}(u)}
\right|
\le
C\left(
\frac{\sqrt T}{h}\|P_{\min}u\|
+\sqrt h\,T\|u\|
\right)+O_N(h^N)\|u\|,
\qquad T=\frac c{R_0}.
}
\tag{4}
$$

No finiteness of the old \(\mathcal Y_h\), bounded incoming core approximation, or equality with an auxiliary graph completion is assumed in (2)–(4). Ordinary incoming flux is still an explicit hypothesis and datum.

## What the preceding exhaustion supplies

Write

$$
\tau=\log(T/t),\qquad
\epsilon(\tau)=\epsilon_0e^{-3\tau},
\qquad \epsilon_0=h/r_0^3.
\tag{5}
$$

For (2), the accepted [maximal-domain exhaustion](spectator-planar-incoming-flux-exhaustion.md) supplies finite \(J_{\mathrm{out}}\), bounded aperture energy \(e_{\mathrm o}(\tau)\), and a nonnegative limit \(e_\infty\). It also supplies the actual local equation on every finite clock interval and the globally bounded tested source. Thus the task is to exclude a positive value of this already defined limit.

The new concentration estimate proves

$$
\int_0^\infty
\|\mathcal D_h(\tau)w(\tau)\|^2\,d\tau<\infty,
\qquad
\sigma(\mathcal D_h^*\mathcal D_h)
=a(f_s+f_u).
\tag{6}
$$

Consequently every fixed compact annulus away from the entire planar orientation manifold has integrable logarithmic-time mass. Every nested fixed aperture equal to the original one near that manifold has the same endpoint limit \(e_\infty\). This fact permits a very small uncertainty cap without losing any possible endpoint energy.

The proof of (6) uses the bounded actual scalar current \(a(f_u-f_s)\). It retains the true incoming and outgoing faces and the tested physical source. It does not use a quadratic evolution or a new endpoint-domain assumption.

## Global nonlinear leaf coordinate

The actual normalized radial section has symplectic form \(r^3\omega_0\). Its escape family is coisotropic of codimension three. The new normal-form construction gives a fixed canonical model over the complete orientation orbit \(SO(3)/D_3\), with three leaf pairs \((x,\xi)\) and forty-one remaining pairs.

The leaf bundle is the associated bundle with constant orthogonal \(D_3\) transition matrices. These preserve the axial line, the off-axis plane, and the contraction matrix \(\operatorname{diag}(5,4,4)\). The scalar fiber Fourier logarithm therefore glues exactly; no differentiated partition of the orientation orbit is introduced. The complete Clifford transition matrices commute with that scalar observable.

After the actual unitary section dilation and parametric canonical quantization, the generator on the working neighborhood is

$$
\mathcal H(\tau)
=\epsilon^{-1}\operatorname{Op}_\epsilon^w
\left(g_0(\beta)+\xi\cdot V_1(x,\beta,\xi)\right)
+\operatorname{Op}_\epsilon^w(b_1)
+\epsilon R_\epsilon+D_\zeta(\tau),
\tag{7}
$$

with

$$
\partial_xV_1=-\operatorname{diag}(5,4,4)+O(\eta),
\qquad
\|D_\zeta(\tau)\|\le C_\zeta h^{1/3}/r.
\tag{8}
$$

The fixed neighborhood has width \(\eta\). The full Hermitian \(b_1\) includes the Clifford coefficient and the radial derivative of the canonical quantization. The conformal correction from \(\epsilon'=-3\epsilon\) is included in (7); it is exactly why the leaf contraction rates are \(5,4,4\), rather than the unstable normal rates \(2,1,1\).

Equation (7) is the actual nonlinear generator on a proper neighborhood. It is not an increasing-time comparison with its quadratic part.

## Logarithm and parameter placement

Let \(p_0\) contain the fixed normalized leaf-momentum support of a working aperture \(C\). Choose an upper momentum scale \(a=Mp_0\), with \(M\) a sufficiently large fixed padding factor. For a fixed large \(\delta\), put

$$
\begin{aligned}
\Lambda(\tau)&=a/\epsilon(\tau),\\
L(\tau)&=1+2\log\frac{\Lambda(\tau)}{\delta}
=6\tau+L(0),\\
A_\tau&=
\frac{
\log(1+|D_x|^2/\delta^2)
-\log(1+|D_x|^2/\Lambda(\tau)^2)
}{L(\tau)}.
\end{aligned}
\tag{9}
$$

Choose the onset so that \(\Lambda(0)>\delta\). Then \(L\ge1\) and
\(0\le A_\tau\le I\).
The added \(1\) in \(L\) only improves boundedness; the normalization derivative is still \(L'=6\).

The exact leaf Fourier calculation for (7) gives

$$
\begin{aligned}
\langle v,(\partial_\tau A_\tau+i[\mathcal H,A_\tau])v\rangle
\ge{}&
\frac{2-C\eta-C/\delta}{L}\|v\|^2
-\frac8L\langle v,M_\delta v\rangle
-\frac4L\langle v,N_\Lambda v\rangle\\
&-C_\eta\left(\epsilon+\frac{h^{1/3}}r\right)\|v\|^2,
\end{aligned}
\tag{10}
$$

where

$$
M_\delta=\frac{\delta^2}{\delta^2+|D_x|^2},
\qquad
N_\Lambda=\frac{|D_x|^2}{\Lambda^2+|D_x|^2}.
$$

The nonlinear principal coefficient and the entire matrix subprincipal term are estimated by their operator-valued leaf Fourier kernels. Ordinary semiclassical symbol differentiation is not used at the lower logarithmic scale \(\delta\epsilon\).

The order of fixed choices is

$$
\eta\ \text{small},\qquad
\delta\ \text{large with }\delta\eta\gg1,\qquad
b\ \text{small with }\delta b\ll1.
\tag{11}
$$

The actual canonical neighborhood and coefficient extensions use the wide scale \(\eta\). The smaller \(b\) is used only to decompose an input into an uncertainty cap and an annulus.

For \(v\) supported in the three-dimensional leaf ball \(|x|\le b\), the exact Yukawa kernel proves

$$
\langle v,M_\delta v\rangle
\le2\delta^2b^2\|v\|^2.
\tag{12}
$$

For a general working-aperture vector \(v=Cw\), split it by a smooth leaf multiplication cutoff equal to one on a smaller ball and supported in \(|x|\le b\). Positivity and \(\|M_\delta\|\le1\) give, after decreasing \(b\) if needed,

$$
\langle Cw,M_\delta Cw\rangle
\le \nu\|Cw\|^2
+C_\nu\|\Gamma_{\mathrm{ann}}w\|^2
+O_N(\epsilon^N)\|w\|^2,
\tag{13}
$$

with arbitrarily small fixed \(\nu>0\). The annular term has finite integral by (6). This step does not impose exact compact position and frequency support simultaneously.

For the upper regularizer, the actual smooth momentum cutoff has a padded Fourier cutoff in \(|\epsilon p|\le2p_0\), with
\((1-\vartheta_\epsilon)C=O_N(\epsilon^N)\)
on the original input. Hence

$$
\langle Cw,N_\Lambda Cw\rangle
\le \frac{C}{M^2}\|Cw\|^2
+C_N\epsilon^{2N}\|w\|^2.
\tag{14}
$$

Choose \(M\), \(\eta\), \(\delta\), and \(b\) so that the fixed losses in (10), (13), and (14) are smaller than its positive margin. They then give a positive \(c_0/L\) drift on the working aperture, up to an integrable fixed-annulus term and the displayed actual remainders.

## Actual cutoff and source

Use the physical observable
\(\mathcal A_\tau=C^*A_\tau C\).
Its expectation is nonnegative and bounded by \(\|Cw\|^2\). Differentiation introduces the real side terms

$$
(\nabla_\tau C)^*A_\tau C
+C^*A_\tau(\nabla_\tau C).
$$

These are not discarded. The new assembly note uses the exact three-dimensional off-diagonal logarithm kernel and the fixed-annulus estimate to prove

$$
\left|\text{side pairing}\right|
\le
\frac{\kappa}{L(\tau)}e_{\mathrm o}(\tau)
+C\|\Gamma_{\mathrm{ann}}w\|^2
+C_N\epsilon^N\|w\|^2,
\qquad
\kappa\le Ce^{-\delta g}\left(1+\frac1{\delta g}\right).
\tag{15}
$$

The separation \(g\) is in the actual canonical leaf position, between the tiny inner cap and the wide leaf face. It is comparable to the fixed wide scale \(\eta\). Non-leaf product cutoffs commute with the fiber logarithm; their annular contribution is controlled by (6). An algebraic padded cutoff inside the original aperture ensures that the small term in (15) multiplies \(e_{\mathrm o}\), never the uncontrolled bare wider mass divided by \(L\).

The tested physical source obeys

$$
\int_0^\infty
|\text{source pairing}|\,d\tau
\le
\frac C h\|Cf\|_{L^2(dt)}
\|Cw\|_{L^2(dt)}<\infty.
\tag{16}
$$

The factor \(t\) in the logarithmic-time source cancels \(d\tau=|dt|/t\). Thus no logarithmic side weight, inverse-clock source moment, or \(\mathcal Y_h\) is needed.

Finally,

$$
\int_0^\infty
\left(\epsilon+\frac{h^{1/3}}r\right)\|w(\tau)\|^2\,d\tau
\le C\left(hT^2+h^{1/3}\right)\|u\|^2<\infty.
\tag{17}
$$

Every \(O(\epsilon^N)\) proper remainder is integrable in the same physical mass norm for sufficiently large fixed \(N\). These bounds keep the input of each remainder; they do not divide it by a small aperture mass.

## Endpoint contradiction

Equations (10)–(17), on finite clock intervals, yield

$$
\frac d{d\tau}
\langle Cw,A_\tau Cw\rangle
\ge
\frac{c_0}{L(\tau)}e_C(\tau)
-\frac{\kappa}{L(\tau)}e_{\mathrm o}(\tau)
-r_u(\tau),
\qquad r_u\in L^1(d\tau).
\tag{18}
$$

The fixed parameters can be chosen with \(\kappa<c_0/2\). Both \(e_C\) and \(e_{\mathrm o}\) have the same limit \(e_\infty\), by (6) and the nested-aperture result. If that limit were positive, the positive part on the right of (18) would have a divergent integral, since
\(\int^\infty d\tau/(6\tau+L(0))=\infty\).
But the observable on the left lies between zero and \(e_C(\tau)\), which has a finite limit. This contradiction proves (3).

All differentiations were justified on finite radial intervals for the actual maximal-domain equation. The endpoint was reached by integrable current estimates. No global one-way source norm, strong endpoint limit of a transverse propagator, or joint graph-core density was used.

## Consequence and limit

Insert (3) into the accepted full maximal-domain flux balance. This proves the corresponding estimate (4) with \(P_{\max}\), and hence (4) on the original minimal domain. The complete covered finite launch bridge then gives

$$
\sqrt{J_{\mathrm{out}}(u)}
\ge
c_{\mathrm{launch}}\|a_{\mathrm{launch},h}(u)\|
-\frac Ch\|P_{\min}u\|
-C\sqrt h\,\|u\|
-O_N(h^N)\|u\|.
\tag{19}
$$

For normalized data with residual \(o(h^{4/3})\), its amplitude error remains \(o(h^{1/3}\log(1/h))\). The integrable error in (17) is used only to establish the exact fixed-\(h\) endpoint identity; it is not added to the final source budget from the accepted flux balance.

This removes the endpoint-defect and old finite-\(\mathcal Y_h\) obligations from the finite-incoming planar estimate on the actual minimal domain. It does not prove that the ordinary incoming observation is finite for every vector of \(D(P_{\min})\), and it does not identify that raw finite-observation domain with a particular compact-core observation completion.

The [actual side return](spectator-planar-side-return.md) remains part of the exterior dynamics. Equation (19) forces departure from the planar aperture; it does not make that side absorbing, determine the subsequent return phase, or prove reinjection into the occupied tube. A complete exterior matching bound and the global spectral conclusion remain separate.
