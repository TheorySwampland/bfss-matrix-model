# Spectator planar endpoint concentration

Date: 2026-10-22. Batch: 077. Status: a full-operator logarithmic-time concentration estimate on the actual maximal domain with finite incoming flux; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [nonlinear block and face geometry](spectator-planar-nonlinear-side.md), [oriented quantum current](spectator-planar-oriented-side-flux.md), and [maximal-domain incoming-flux exhaustion](spectator-planar-incoming-flux-exhaustion.md). No previous coefficient, trajectory, or certificate is rerun.

## Result

Use the actual wider one-way map \(w=\mathcal W_hu\), the inverse-radius time \(t\in(0,T]\), and

$$
\tau=\log(T/t),\qquad
\varepsilon(\tau)=h/r^3,\qquad r=c/t,
\qquad
P_{\max}=(P_h-\zeta h^{4/3})_{\min}^*.
\tag{1}
$$

Fix the original complete planar aperture \(C_a\), with all its faces and its actual proper padding. Assume

$$
u\in D(P_{\max}),\qquad J_{\mathrm{in}}(u)<\infty.
\tag{2}
$$

The accepted exhaustion theorem already gives finite outgoing flux and a finite limit
\(e_\infty=\lim_{\tau\to\infty}\|C_aw\|^2\).
The new conclusion is that every fixed phase annulus separated from the compact planar orientation manifold has integrable mass in logarithmic time.

More precisely, let \(f_s,f_u\) be the actual smooth squared stable and unstable bundle norms, and put

$$
d^2=f_s+f_u.
$$

There is a full-fiber positive observation \(\mathcal D_h(\tau)\), with principal squared symbol \(d^2a\), where \(a\) is the aperture symbol, such that

$$
\boxed{
\int_0^\infty
\|\mathcal D_h(\tau)w(\tau)\|^2\,d\tau
\le
C\left(
E_{\mathrm{ent}}+J_{\mathrm{in}}
+\frac{T}{h^2}\|P_{\max}u\|^2
+hT^2\|u\|^2
\right)
+O_N(h^N)\|u\|^2.
}
\tag{3}
$$

All forty-four tangential pairs and the full Clifford coefficient space remain. Equation (3) uses the actual nonlinear stable and unstable variables; no quadratic ray evolution is substituted.

## Bounded scalar current

Write \(V=V_{\log r}\) for the exact normalized outgoing characteristic field. The accepted nonlinear inequalities give

$$
Vf_s\le-\delta_*f_s,\qquad Vf_u\ge f_u,
\qquad \delta_*=\frac{15-\sqrt{105}}{10}>0.
$$

Consequently the smooth bounded symbol

$$
\phi=f_u-f_s
$$

satisfies

$$
V\phi\ge c_0d^2,\qquad c_0=\min(1,\delta_*).
\tag{4}
$$

The original aperture obeys \(Va=j_{\mathrm{in}}-j_{\mathrm{out}}\). On its fixed compact normalized support, \(|\phi|\le C\), and hence

$$
V(a\phi)
\ge c_0a d^2-C(j_{\mathrm{in}}+j_{\mathrm{out}}).
\tag{5}
$$

Choose a proper selfadjoint bounded quantization \(\Phi_h(\tau)\) of \(\phi\), extended smoothly outside the working block, and use the exact sandwich

$$
\mathcal A_h(\tau)=C_a(\tau)^*\Phi_h(\tau)C_a(\tau).
\tag{6}
$$

Its expectation obeys
\(\bigl|\langle w,\mathcal A_hw\rangle\bigr|
\le C\|C_aw\|^2\).
Thus its two endpoint values are bounded by the already established aperture energy; no bound on the pointwise norm of the entire wider vector is needed.

The fixed-width normalized calculus applied to (5) gives the quadratic-form inequality

$$
\boxed{
\nabla_\tau\mathcal A_h
\ge c\,\mathcal D_h^*\mathcal D_h
-C(J_{\mathrm{in}}^*J_{\mathrm{in}}
+J_{\mathrm{out}}^*J_{\mathrm{out}})
-C\varepsilon(\tau)I.
}
\tag{7}
$$

Here \(\nabla_\tau\) is the actual one-way Heisenberg derivative after the unitary section dilation. Since \(d\tau=-dt/t\), the two face terms integrate to the ordinary currents \(J_{\mathrm{in/out}}(u)\).

To construct \(\mathcal D_h\), one may use the finitely many smooth stable and unstable coordinate components in invariant positive bundle metrics, with the aperture factor. The sum of their exact squared quantizations has principal symbol \(ad^2\). The difference from a positive anti-Wick quantization is \(O(\varepsilon)\). This avoids differentiating a nonsmooth square root of \(f_s+f_u\) at the orientation manifold.

All coefficients in this step have fixed normalized widths. The full Hermitian matrix term commutes with the scalar principal symbol at matrix order; its remaining commutator is \(O(\varepsilon)\). The real spectral shift changes the fixed-width scalar transport by \(O(h^{4/3}t^4)\), which is included in the displayed error for fixed \(T\) and small \(h\). Compact-group invariant quantization and the same finite chart realization as in the accepted oriented current retain the complete physical coefficient space.

## Actual source and exhaustion

The source pairing in the differentiated expectation (6) uses only the tested source
\(g=C_af_{\mathrm{wide}}\). Its total size is bounded by

$$
\left|\int_0^\infty s_{\mathcal A}(\tau)\,d\tau\right|
\le
\frac C h\|g\|_{L^2(dt)}
\|C_aw\|_{L^2(dt)}.
\tag{8}
$$

This follows directly from \(d\tau=-dt/t\): the transformed first-order source has its factor \(t/h\), which cancels the time-change denominator. The original two-cutoff source estimate gives

$$
\|g\|_{L^2(dt)}
\le C\left(
\|P_{\max}u\|+h^2R_0^{-2}\|u\|
\right)+O_N(h^N)\|u\|.
\tag{9}
$$

In particular no absolute \(h\mathcal Y_h\) source has reappeared.

The wider mass is used only for an integrable error:

$$
\int_0^\infty
\varepsilon(\tau)\|w(\tau)\|^2\,d\tau
=\frac h{c^3}\int_0^T t^2\|w(t)\|^2\,dt
\le ChT^2\|u\|^2.
\tag{10}
$$

Integrate (7) first on a finite logarithmic interval. The initial and final expectations are bounded by (6). The incoming and outgoing currents are finite by (2) and the accepted exhaustion theorem. Passing to the endpoint therefore proves a bound for the left side of (3) in terms of

$$
E_{\mathrm{ent}}+e_\infty+J_{\mathrm{in}}+J_{\mathrm{out}}
+h^{-1}\|g\|\sqrt{M_C}
+hT^2\|u\|^2.
$$

The strong finite-clock estimate bounds \(M_C/T\), \(e_\infty\), and \(J_{\mathrm{out}}\) by the incoming data and \(T\|g\|^2/h^2\). One final Young inequality and (9) give (3). All identities used here hold on finite-radius intervals directly for the maximal domain, so this argument requires no incoming graph-core density.

## Fixed inner aperture

Let \(\Gamma_b(\tau)\) be any fixed normalized order-zero observation whose support lies inside the observed block, is covered by its aperture, and satisfies
\(d\ge b>0\).
Positive-symbol comparison gives

$$
\|\Gamma_bw\|^2
\le C_b\|\mathcal D_hw\|^2
+C_b\varepsilon(\tau)\|w\|^2.
\tag{11}
$$

Its logarithmic-time mass is therefore finite. The constants may depend on the fixed separation \(b\); no uniform assertion for a shrinking \(b(h,t)\) is made.

Choose a smaller complete fixed aperture \(C_b\), equal to the original aperture near the entire compact orientation manifold and supported inside its plateau. Its additional faces lie in a fixed annulus \(d\ge b\). Equation (11) makes all their ordinary currents finite. The accepted finite-incoming exhaustion applies to this smaller aperture as well.

Furthermore, \(C_a-C_b\) is supported away from the orientation manifold. The same comparison, with the original aperture retained where needed, gives

$$
\int_0^\infty
\|(C_a-C_b)w\|^2\,d\tau<\infty.
\tag{12}
$$

Both aperture energies have limits. Along a sequence on which the integrand in (12) tends to zero, their square-root norms agree in the limit. Hence

$$
\boxed{
\lim_{\tau\to\infty}\|C_bw(\tau)\|^2
=e_\infty(u).
}
\tag{13}
$$

Thus a possible endpoint defect is concentrated in every fixed neighborhood of the full planar orientation manifold. Fixed intermediate annuli carry only a finite total logarithmic-time observation. This conclusion retains the entire orientation manifold and every incoming face.

The estimate does not by itself set \(e_\infty\) to zero: it is a fixed-width concentration theorem. Its purpose is to supply actual annular integrability for a subsequent uncertainty current. Nor does it alter the [actual side-return geometry](spectator-planar-side-return.md); an outgoing side remains a physical interface with possible later return.
