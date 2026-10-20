# SU(4) kernel weight stability

Date: 2026-10-20. Batch: 066. Status: the positive opening-kernel weight survives the exact transformed source discrepancy, including its unmatched order-two amplitude and every finite principal border. The proof supplies an inhomogeneous weighted estimate for the actual coupled principal. Differential source terms are included only in their established filtered and regular off-energy placements. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

The inputs are [coupled interface Fredholm family](su4-coupled-interface-fredholm.md), [conic kernel weight](su4-conic-kernel-weight.md), and [mixed source discrepancy](su4-mixed-source-discrepancy.md). No optical identity or square-integrability claim is used to obtain the improvement below.

## Mixed weight

Work at the fine opening \(E=e>0\), with the complete coarse product \(L=H_3+T_y\), the fine product \(l=e+T_x+T_y\), and the actual coupled principal \(\mathbb P\). Use total radii on both spaces and put

$$
\begin{aligned}
\mathscr X_\alpha
&=\mathcal V_{c,-1+\alpha}\oplus\mathcal V_{f,\alpha},\\
\mathscr Y_\sigma
&=\mathcal Y_{c,1+\sigma}\oplus\mathcal V_{f,-\sigma}^*.
\end{aligned}
\tag{1}
$$

Here \(\mathcal Y_{c,b}=(\mathcal V_{c,-b})^*\). Thus the second component of \(\mathscr Y_\sigma\) is a fine form source with positive weight \(\sigma\). The critical pair is \((\mathscr X_0,\mathscr Y_0)\). The massive output in \(\mathscr X_0\) has an unweighted form norm.

Keep the compact physical finite border \(G=UwZ_1\) from the coupled note, with every finite coordinate present. Its columns are compactly supported smooth physical form vectors and have all the weights used here.

## Inhomogeneous principal improvement

Let \((u,v,c)\) solve the selected bordered principal equation at \(E=e\), with physical forcing \((f,g)\in\mathscr Y_\sigma\), a finite border forcing, and a priori \((u,v)\in\mathscr X_0\). Then, for every

$$
0<\alpha<\min\{\sigma,\tfrac14\},
\tag{2}
$$

one has

$$
\boxed{
(u,v)\in\mathscr X_\alpha,\qquad
\|(u,v)\|_{\mathscr X_\alpha}
\le C_{\alpha,\sigma}\!
\left(
\|(f,g)\|_{\mathscr Y_\sigma}
+\|(u,v)\|_{\mathscr X_0}+|c|
\right).
}
\tag{3}
$$

On a fixed bounded bordered inverse the last two terms are bounded by the original critical forcing and finite data, so (3) is also a bounded inhomogeneous mapping theorem. The estimate is at the opening energy. No uniform asymmetric full-matrix LAP at positive free energy is required.

To prove it, retain the exact massive Schur factors

$$
R_m=(l+v_\theta+\gamma-e)^{-1},\qquad
J=Uw,\qquad
C=w^{-2}v_\theta-(w^{-1}D_\theta)R_m(w^{-1}D_\theta)^*.
\tag{4}
$$

The massive inverse preserves each fixed small polynomial weight by its gapped weighted form estimate. On the conic coefficient support, \(D_\theta\) gains one total spatial weight. The actual section preserves the corresponding form graphs there. Hence

$$
f_0=f-UD_\theta R_mg
\in\mathcal Y_{c,1+\sigma}.
\tag{5}
$$

These assertions do not give a conic support to \(R_mg\); the derivatives in \(D_\theta\) have their own physical conic coefficient support.

The complete product inverse maps a source with outer weight \(1+\sigma\) to a response with outer weight \(-1+\sigma'\), for every \(0<\sigma'<\sigma\) in the small range used here. This is the asymmetric free nine-dimensional theorem applied in the spectral representation of the entire \(H_3\). Both free exponents exceed \(1/2\), and their sum exceeds two. Its charge-graph version follows by weighted energy testing and duality. Total-radius data in (5) embed in those outer-weighted data spaces. Therefore

$$
R_L^\pm(e)f_0
\in\mathcal V_{c,-1+\sigma'}^{(y)}.
\tag{6}
$$

On the extraction support, the fine radius is comparable with \(r_y\). Thus \(J^*=wU^*\) turns (6) into a fine source coordinate of weight \(\sigma'\).

Let \(a=J^*u\), and use the reflected compact-test border with source inclusion \(Z=(Z_1,0)^{\mathsf T}\). Its exact source equation is

$$
(1+BC)a=J^*R_L f_0+B Z_1c,\qquad
B=wU^*R_LUw.
\tag{7}
$$

The second forcing has any fixed small positive weight: \(UwZ_1\) is a compact physical source, so the same product estimate and extraction prove this directly. The conic comparison gives
\[
B-B_f:\mathscr F_0\to\mathscr F_{\epsilon_0}
\quad\text{for every }\epsilon_0<1/4.
\]
The solved exterior coefficient inverse \(F_f(e)^{-1}=(1+B_fC)^{-1}\) preserves every such small weight. This follows from the full-matrix tilted zero Green estimate, not from a scalar Born inverse. Rewrite (7) as

$$
a=F_f(e)^{-1}
\left[J^*R_Lf_0+B Z_1c-(B-B_f)Ca\right].
\tag{8}
$$

Choose \(\alpha<\epsilon<\min\{\sigma',1/4\}\). Equation (8) gives \(a\in\mathscr F_\epsilon\), bounded by the right side of (3). The coefficient \(C\) preserves that weight. The reconstructed coarse source
\[
f_0-JCa+UwZ_1c
\]
then has outer weight \(1+\epsilon\), with the compact border term stronger. A second application of the complete product asymmetric estimate gives \(u\in\mathcal V_{c,-1+\alpha}^{(y)}\), hence the total-radius coarse space in (1).

Finally,

$$
v=R_m\bigl(g-D_\theta^*U^*u\bigr).
\tag{9}
$$

The actual conic first-order coefficient maps the coarse outer graph of weight \(-1+\alpha\) into the fine Hilbert space of weight \(\alpha\). The massive weighted inverse then puts \(v\) in \(\mathcal V_{f,\alpha}\). This proves (3), retaining the original full child and all finite border coordinates.

## Exact discrepancy forcing

Keep exactly the discrepancy column and penalty from the mixed-source note:

$$
\varepsilon_z=\mathcal W_e(\bar z)^*
\binom{-\delta}{0},\qquad
K_0=\binom0{C_e},\qquad
\Delta_\delta
=\varepsilon K_0^*+K_0\varepsilon^*
+\varepsilon\varepsilon^*.
\tag{10}
$$

At the real opening the reflected adjoints in (10) are understood. The geometric discrepancy has gain \(3/2\), while the original unmatched amplitude has gain two. The complete weighted form bounds for \(\mathcal W_e\) preserve these orders.

The useful improvement of the earlier compactness statement is

$$
\boxed{
\Delta_\delta:\mathscr X_0\longrightarrow
\mathscr Y_\beta
\quad\text{bounded for every }0<\beta<\tfrac12.
}
\tag{11}
$$

Here is the exact slot calculation. For \(z\in\mathscr X_0\), put
\[
a_0=K_0^*z\in\mathscr S_0,\qquad
a_1=\varepsilon^*z\in\mathscr S_\beta,
\quad \beta<1/2.
\]
The second bound is the actual extraction gain from the mixed-source note. The weighted reflected adjoint of the same full form estimate gives
\[
\varepsilon:\mathscr S_b\to
\mathcal Y^{\rm full}_{b+3/2}.
\]
For example it follows from the extraction estimate at form weight \(-3/2\) when \(b=0\); it is not inferred merely from compactness at weight zero. The amplitude part has the stronger exponent two. Consequently

$$
\begin{array}{c|c}
\text{term}&\text{actual output}\\ \hline
\varepsilon a_0&
\text{both form-dual slots with weight }3/2\\
K_0a_1&
\text{massive form-dual slot with weight }\beta\\
\varepsilon a_1&
\text{both form-dual slots with weight }\beta+3/2.
\end{array}
\tag{12}
$$

Since \(1+\beta<3/2\), every row in (12) lies in \(\mathscr Y_\beta\). This proves (11). No derivative of \(\delta\), no improved retained amplitude, and no cancellation in its original cross Gram is required.

Suppose a selected critical vector satisfies the exact principal-plus-discrepancy homogeneous equation, with its principal border retained. Regard \(-\Delta_\delta z\) as its forcing and apply (3), choosing \(\alpha<1/4\) and then \(\alpha<\beta<1/2\). It follows that

$$
\boxed{
z\in\mathscr X_0,\qquad
(\mathbb P-e+\Delta_\delta)z=0
\quad\Longrightarrow\quad
z\in\mathscr X_\alpha
\quad(0<\alpha<1/4),
}
\tag{13}
$$

with the exact selected finite-border convention. In particular the order-two amplitude does not destroy the positive kernel weight already proved for the principal. Its linear coupling has an unweighted massive endpoint, which is why the strict source margin in (11) is available.

## Differential placement

The same argument applies to a differential contribution when its exact selected reconstruction supplies a forcing in \(\mathscr Y_\sigma\) for some \(\sigma>0\). The accepted energy-localized asymmetric defect has precisely this property: its gain \(5/2\) acting on a critical graph of weight \(-1\) reaches dual weight \(3/2\). The actual bounded congruence factors preserve the displayed total weights on their admitted support, and the finite source core has all required weights.

Its off-energy part must retain the regular inverse in the proved slot. The precise estimates used in the conic comparison are

$$
R_{f,\mathrm{off}}w:
\mathscr F_0\to\mathcal V_{f,1},
\qquad
F:\mathcal V_{f,b}\to\mathcal Y_{c,b+1}.
\tag{14}
$$

Thus the actual source \(F R_{f,\mathrm{off}}w\) has child dual weight two. The asymmetric child inverse, followed by its conic extraction, supplies the positive source-coordinate gain established in the conic-kernel note. Those regular blocks can therefore be included in the source equation (8), where they preserve the proof of (13).

A raw unfiltered operator \(F\) acting on an arbitrary critical field would only have the weaker one-weight estimate and need not produce the forcing required by (3). Equations (11)–(13) do not convert that weaker estimate into a \(5/2\) estimate, move an energy factor through a congruence, or omit the regular off-energy variables. A complete physical return must use the actual filtered and off-energy decomposition before invoking this stability conclusion.

## Consequence for reconstruction

The improvement is compatible with the exact reflected source enlargement, because every principal border column has all moments and the transformed discrepancy retains every Gram term. The corresponding physical extraction and the whole-support comparison maps preserve the improved negative total graph weight. Thus a critical selected kernel reconstructed by those actual maps starts the physical optical argument in weight \(-1+\alpha\), with \(\alpha>0\), even after the original amplitude has been restored.

This is a weighted regularity result, not a physical eigenvector theorem. It does not identify a Fredholm coordinate with an \(L^2\) state, infer square integrability from optical zero, or erase a remaining source term from the coherent return. The exact global reflected return and its subsequent radiation-free bootstrap remain responsible for that final domain upgrade.
