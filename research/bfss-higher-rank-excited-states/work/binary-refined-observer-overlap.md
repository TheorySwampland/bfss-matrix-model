# Binary refined observer overlap

Date: 2026-10-20. Batch: 069. Status: a quantitative overlap consequence of the actual ninth-order completion and physical filter bridge. The unchanged source has positive radiation, a small original fifth-order comparison error, and a small original compact-return product on one common open energy set in every original mesoscopic window. The error constant is fixed and may exceed one. No assertion is made that the earlier unit-level fifth-order exceptional set is avoided. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

The original source, complete cap, and wave operator remain those of [mesoscopic radiation](binary-mesoscopic-radiation-window.md). The actual [finite-order source recursion](binary-finite-order-source-recursion.md) and [physical filter bridge](binary-physical-filter-bridge.md) supply the new construction inputs. The existing [retained source graph](binary-on-shell-tail-derivative.md#retained-source-graph), [strong channel clock](binary-strong-channel-clock.md), and [quantitative radiation interval](binary-quantitative-radiation-interval.md) supply the spectral tools. The argument uses the refined coefficient error itself, rather than a norm bound for a separate physical resolvent.

## Refined input

Let \(d_{5,h}\), \(\xi_{5,h}=W_h\alpha_{5,h}\), and
\(\|\xi_{5,h}-d_{5,h}\|\le Ch^5\)
be the original fifth-order physical comparison column and its completed channel detector. This comparison column is matched to the original regular detector within \(O(h^5)\); it is not an arbitrary replacement by another vector at that distance. The required actual finite extension is a physical observer \(d_{9,h}\) and a coefficient \(\alpha_{9,h}\), retaining the original finite germ and its earlier histories, such that

$$
\boxed{
\begin{aligned}
\xi_{9,h}&=W_h\alpha_{9,h},
&
e_{9,h}&=\xi_{9,h}-d_{9,h},
\\
\|d_{9,h}-d_{5,h}\|&\le Ch^5,
&
\|e_{9,h}\|&\le Ch^9,
\\
\|\alpha_{9,h}\|+\|T_K\alpha_{9,h}\|&\le C,
&
\xi_{9,h},d_{9,h}&\in D(\rho).
\end{aligned}}
\tag{1}
$$

The channel remains on the original fixed strict outer-momentum plateau. A fixed global energy filter may be included in \(d_{9,h}\) and \(e_{9,h}\), provided it equals one on the admitted comparison rectangle. The weighted membership in (1), rather than a quantitative \(O(h^9)\) weighted norm, is enough for the open-set conclusion below.

Equations (19), (20), (22), (23), and (26) of the finite-order source recursion prove (1), with the original normalization convention specified below. The construction retains the actual higher-order initial reconstruction and all new physical source and collar terms. In particular it does not merely add retained histories to the old initial physical column. This note proves the overlap consequence of those concrete estimates.

## Preserved source observation

Use the original normalized contact source \(s_h\), final time \(t_f\), and window

$$
\begin{aligned}
E_0&=\nu^2/2+4a_0,
&
|E_c-E_0|&\le L_0\nu\sqrt h,
\\
\delta_h&=h^a,\qquad \frac12<a<1,
&
\psi_{c,h}(E)&=\psi((E-E_c)/\delta_h),
\end{aligned}
\tag{2}
$$

with the same \(0\le\psi\le1\), nonzero and supported in \((-1/2,1/2)\). Write \(a_h=\mathscr F_{\rm ch}s_h\). The source and its preparation have not changed.

The two actual completed detector vectors satisfy

$$
\|\xi_{9,h}-\xi_{5,h}\|
\le \|e_{9,h}\|+\|d_{9,h}-d_{5,h}\|
+\|d_{5,h}-\xi_{5,h}\|
\le Ch^5.
\tag{3}
$$

Thus bounded spectral testing changes the original source pairing by at most \(Ch^5\), for every choice of center in (2). In particular, with

$$
F_{9,h}(E)
=e^{-it_fE/h}\langle\alpha_{9,h}(E),a_h(E)\rangle,
\qquad
G_{9,h}(E)=\|\alpha_{9,h}(E)\|^2,
\tag{4}
$$

the original mesoscopic bounds imply

$$
\boxed{
\operatorname{Re}\int\psi_{c,h}F_{9,h}\,dE
\ge c h^2\delta_h,
\qquad
\int\psi_{c,h}G_{9,h}\,dE
\le C h^{-1/2}\delta_h .
}
\tag{5}
$$

For the second inequality, expand the bounded quadratic form
\(\langle\xi_{9,h},\psi_{c,h}(H_h)\xi_{9,h}\rangle\)
around \(\xi_{5,h}\), using their bounded norms and (3). The added \(O(h^5)\) is smaller than \(h^{-1/2}\delta_h\). The first error is likewise smaller than \(h^2\delta_h\).

The retained graph in (1), in the same coarea representation, supplies

$$
\boxed{G_{9,h}(E)\le Ch^{-1}.}
\tag{6}
$$

No physical wave-operator derivative or small physical return constant enters this uniform detector-density bound.

## Refined exceptional set

Let

$$
\varepsilon_{9,h}(E)=\mathscr F_{\rm ch}e_{9,h}(E),
\qquad
\tau_h=h^{9/2}.
\tag{7}
$$

Wave-operator contractivity gives

$$
\|\varepsilon_{9,h}\|_{L^2_E}\le Ch^9.
\tag{8}
$$

In particular,

$$
\left|\{E:\|\varepsilon_{9,h}(E)\|>\tau_h/2\}\right|
\le Ch^9.
\tag{9}
$$

This is a new exceptional set for the refined observer. It is not the earlier set defined by the fifth-order completed error or its compact-return product.

The weighted membership in (1) lets the existing strong clock theorem choose a canonical continuous representative of \(\varepsilon_{9,h}\) on each full physical nonthreshold patch. Choose one continuous function \(0\le\omega\le1\) on \([0,\infty)\), equal to one on \([0,1/2]\) and zero on \([3/4,\infty)\), and put

$$
\omega_h(E)
=\omega\!\left(\frac{\|\varepsilon_{9,h}(E)\|}{\tau_h}\right).
\tag{10}
$$

No derivative of this observation weight is used. By (6), (9), and \(\|a_h\|_2\le1\), its removed source pairing satisfies

$$
\begin{aligned}
\left|\int\psi_{c,h}(1-\omega_h)F_{9,h}\,dE\right|
&\le
\left(\int_{\{\|\varepsilon_{9,h}\|>\tau_h/2\}}
G_{9,h}(E)\,dE\right)^{1/2}\|a_h\|_2\\
&\le Ch^4
=o(h^2\delta_h).
\end{aligned}
\tag{11}
$$

This is the quantitative overlap gain. It uses the increased accuracy of the actual observer completion and the unchanged source pairing. A small measure alone at the old \(O(h)\) scale would not prove (11).

More generally, an actual error \(O(h^N)\) at the same target \(\tau_h=h^{9/2}\) gives exceptional length \(O(h^{2N-9})\) and removed pairing \(O(h^{N-5})\). The sufficient condition is \(N>7+a\). The integer choice \(N=9\) works for every fixed \(1/2<a<1\).

## Full threshold avoidance

Retain the full threshold set used by the physical LAP:

$$
\Sigma_{2,h}^+
=h^{2/3}\bigl(\sigma_{\rm p}(H_2)\cap(0,\infty)\bigr).
\tag{12}
$$

In one fixed positive energy buffer containing all windows in (2), let \(M_h\) count its distinct points. Set

$$
r_h=\varepsilon_0\frac{h^5\delta_h^2}{1+M_h}.
\tag{13}
$$

Choose a continuous scalar cutoff \(\vartheta_h(E)\) which is zero at distance at most \(4r_h\) from this threshold set and one at distance at least \(5r_h\). A piecewise linear function of the distance is sufficient; no source derivative is requested.

The threshold neighborhoods where \(1-\vartheta_h\) can be nonzero have total length at most \(10M_hr_h\). Equations (6) and \(\|a_h\|_2\le1\) therefore give

$$
\left|\int\psi_{c,h}(1-\vartheta_h)F_{9,h}\,dE\right|
\le C\sqrt{\varepsilon_0}\,h^2\delta_h.
\tag{14}
$$

Choose \(\varepsilon_0\) fixed and small, and use (11) for sufficiently small \(h\). With the bounded observation weight

$$
w_{c,h}(E)
=\psi_{c,h}(E)\vartheta_h(E)\omega_h(E),
\tag{15}
$$

equations (5), (11), and (14) imply

$$
\boxed{
\operatorname{Re}\int w_{c,h}F_{9,h}\,dE
\ge c h^2\delta_h,
\qquad
\int w_{c,h}G_{9,h}\,dE
\le C h^{-1/2}\delta_h.
}
\tag{16}
$$

These energy weights test the same source. They are not inserted into a new physical preparation or an unproved source-graph domain.

The count \(M_h\) remains the full count in (12). The separately established \(O(h^{-27})\) count for the admitted \(\Pi_{>2}\) child sector is not substituted for it.

## Common positive open set

Let \(\ell_{9,h}=|F_{9,h}|^2/G_{9,h}\) on \(G_{9,h}>0\), and zero otherwise. The continuous physical Gram realization supplies \(F_{9,h}=0\) when \(G_{9,h}=0\) and

$$
\ell_{9,h}(E)\le k_{s_hs_h}(E)
\quad\text{at every nonthreshold energy},
\qquad
\ell_{9,h}(E)\le\|a_h(E)\|^2.
\tag{17}
$$

In the second inequality, the strong clock's continuous channel representative extends the almost-everywhere spectral identity to each patch.

Cauchy–Schwarz in (16) gives

$$
\int w_{c,h}(E)\ell_{9,h}(E)\,dE
\ge c h^{9/2}\delta_h.
\tag{18}
$$

Choose a fixed sufficiently small \(\kappa>0\). The set

$$
\mathcal O_{c,h}
=\{E:w_{c,h}(E)>0,\ G_{9,h}(E)>0,\
\ell_{9,h}(E)>\kappa h^{9/2}\}
\tag{19}
$$

is open, nonempty, and contained in the original window. At every energy in this same set,

$$
\boxed{
\begin{aligned}
\operatorname{dist}(E,\Sigma_{2,h}^+)&>4r_h,\\
\|a_h(E)\|&\ge\sqrt\kappa\,h^{9/4},\\
k_{s_hs_h}(E)&\ge\kappa h^{9/2},\\
\|\varepsilon_{9,h}(E)\|&<\frac34h^{9/2}.
\end{aligned}}
\tag{20}
$$

The last bound is \(o(h^{13/3})\). Thus a positive original-source observation and a comparison accurate below the older stationary scale occur at common nonthreshold energies. Neither a small physical LAP constant nor a small source-clock constant is assumed.

Removing the low-\(\ell_{9,h}\) portion of (18) loses at most
\(\kappa h^{9/2}\int\psi_{c,h}\).
For sufficiently small fixed \(\kappa\), this proves

$$
\boxed{
\int_{\mathcal O_{c,h}}w_{c,h}(E)\|a_h(E)\|^2\,dE
\ge c h^{9/2}\delta_h,
\qquad
|\mathcal O_{c,h}|\ge c h^5\delta_h^2.
}
\tag{21}
$$

For the measure bound, choose \(\kappa\) smaller if necessary. The removed low-ratio cross pairing is bounded by
\[
\left(\int w_{c,h}G_{9,h}\right)^{1/2}
\left(\kappa h^{9/2}\int w_{c,h}\right)^{1/2}
\le C\sqrt\kappa\,h^2\delta_h.
\]
Hence \(\operatorname{Re}\int_{\mathcal O_{c,h}}w_{c,h}F_{9,h}\ge ch^2\delta_h\). Applying (6) and \(\|a_h\|_2\le1\) on that set bounds this integral in absolute value by
\(C(h^{-1}|\mathcal O_{c,h}|)^{1/2}\), proving the second inequality in (21). This lower bound is for the total measure of the common open set, not the width of one of its components.

Retain the original cap
\(\widehat\beta_h=i\sqrt{h/(2\pi)}\,a_h+\epsilon_h\),
the original incoming difference
\(\gamma_h=\widehat\beta_h+r_h^{\rm cap}\),
and their \(L^2\) bounds
\(\|\epsilon_h\|_2\le Ch^{11/2}\),
\(\|r_h^{\rm cap}\|_2\le Ch^{7/2}\).
Applying the same bounded weight \(\mathbf1_{\mathcal O_{c,h}}\sqrt{w_{c,h}}\) gives

$$
\boxed{
\int_{\mathcal O_{c,h}}w_{c,h}(E)j_h(E)\,dE
\ge c h^{9/2}\delta_h.
}
\tag{22}
$$

The relative current error remains \(O(h^{3/4-a/2})\). In particular, one can choose a Lebesgue point of \(j_h\) with \(j_h\ge ch^{9/2}\) in \(\mathcal O_{c,h}\), and then an open interval \(J\Subset\mathcal O_{c,h}\) with
\(\int_Jj_h\,dE\ge ch^{9/2}|J|\).
All every-energy statements in (20) hold throughout that interval. No width lower bound is asserted here for this simultaneous interval.

## Original comparison

Equations (3), (20), and (21) of the physical filter bridge supply a stronger relation between the actual fifth- and ninth-order columns.

Use the original retained packet \(f_{5,h}\), and divide both initial columns by the same original physical normalization \(n_{5,h}\). Do not normalize the ninth-order column independently. Write \(a_{5,h}\) and \(a_{9,h}\) for the raw complete retained coefficients. If the original coefficient uses its own normalization \(m_{5,h}\), retain it exactly: the original Cook comparison gives \(|m_{5,h}-n_{5,h}|\le Ch^5\), and both normalizations stay bounded away from zero. When the same normalization was already used, take \(m_{5,h}=n_{5,h}\).

Choose the bridge's fixed narrow physical filter \(\chi\), equal to one on a fixed neighborhood of \(E_0\); for sufficiently small \(h\), this neighborhood contains every window in (2). On these windows, applying \(\chi\) leaves the original completed coefficient, comparison error, and source observation unchanged. Set

$$
\begin{aligned}
\alpha_{5,h}&=\chi(K_h)a_{5,h}/m_{5,h},
&
\alpha_{9,h}&=\chi(K_h)a_{9,h}/n_{5,h},
\\
d_{5,h}
&=\chi(H_h)J^{[5]}_{0,h}(0)f_{5,h}/n_{5,h},
\\
d_{9,h}
&=\chi(H_h)J^{[9]}_{0,h}(0)f_{5,h}/n_{5,h},
\\
r_{8,h}
&=d_{9,h}-d_{5,h},
&
\|\rho r_{8,h}\|&\le Ch^8,
\\
\Delta\alpha_h
&=\alpha_{9,h}-\alpha_{5,h},
&
\|\Delta\alpha_h\|+\|T_K\Delta\alpha_h\|&\le Ch^5.
\end{aligned}
\tag{23}
$$

Both completed coefficients include the same filter \(\chi(K_h)\). Their values on the original windows are unchanged. The raw coefficient difference has clock graph \(O(h^5)\) by (26) of the finite recursion; the scalar normalization difference contributes another term of the same order. The \(h^8\) bound is a physical-filter statement about the added initial normal corrections; it is not the \(h^5\) bound obtained by adding retained histories alone.

Let \(\varepsilon_{5,h}=\mathscr F_{\rm ch}(\xi_{5,h}-d_{5,h})\) and \(\sigma_{8,h}=\mathscr F_{\rm ch}r_{8,h}\). The exact identity of physical vectors and wave-operator intertwining give

$$
\boxed{
\varepsilon_{5,h}(E)
=\varepsilon_{9,h}(E)-\Delta\alpha_h(E)+\sigma_{8,h}(E).
}
\tag{24}
$$

The graph bound in (23), on the fixed strict outer-momentum plateau, gives the one-dimensional semiclassical Sobolev estimate

$$
\sup_E\|\Delta\alpha_h(E)\|\le C_\Delta h^{9/2},
\qquad
\|\sigma_{8,h}\|_{L^2_E}\le Ch^8.
\tag{25}
$$

The weighted membership of \(r_{8,h}\), together with the strong channel clock, supplies a continuous representative of \(\sigma_{8,h}\) on every full physical nonthreshold patch. The same continuity is already available for \(\varepsilon_{9,h}\).

Use the original
\[
F_{5,h}=e^{-it_fE/h}\langle\alpha_{5,h},a_h\rangle,
\qquad G_{5,h}=\|\alpha_{5,h}\|^2
\]
throughout this subsection. They satisfy the original positive cross estimate, window-density estimate, and \(G_{5,h}\le Ch^{-1}\). With the function \(\omega\) from (10), put

$$
\widetilde w_{c,h}
=\psi_{c,h}\vartheta_h\,
\omega\!\left(\frac{\|\varepsilon_{9,h}\|}{\tau_h}\right)
\omega\!\left(\frac{\|\sigma_{8,h}\|}{\tau_h}\right),
\qquad \tau_h=h^{9/2}.
\tag{26}
$$

Chebyshev's inequality gives exceptional lengths \(O(h^9)\) for the first error and \(O(h^7)\) for the second. Therefore the removed original source pairing, before threshold removal, is bounded by

$$
C\left(h^{-1}h^9\right)^{1/2}
+C\left(h^{-1}h^7\right)^{1/2}
=O(h^4+h^3)
=o(h^2\delta_h).
\tag{27}
$$

The last equality holds for every fixed \(a<1\), and uses no small source-clock or physical LAP constant. Threshold removal still costs at most \(C\sqrt{\varepsilon_0}h^2\delta_h\). Thus

$$
\operatorname{Re}\int\widetilde w_{c,h}F_{5,h}\,dE
\ge ch^2\delta_h,
\qquad
\int\widetilde w_{c,h}G_{5,h}\,dE
\le Ch^{-1/2}\delta_h.
\tag{28}
$$

Define \(\ell_{5,h}=|F_{5,h}|^2/G_{5,h}\) where \(G_{5,h}>0\), and zero otherwise. For fixed sufficiently small \(\kappa>0\), let

$$
\widetilde{\mathcal O}_{c,h}
=\{E:\widetilde w_{c,h}(E)>0,\ G_{5,h}(E)>0,\
\ell_{5,h}(E)>\kappa h^{9/2}\}.
\tag{29}
$$

The proof of (18)–(21), now using (28), shows that this is a nonempty open subset of the original window and

$$
\begin{aligned}
|\widetilde{\mathcal O}_{c,h}|&\ge ch^5\delta_h^2,
\\
\int_{\widetilde{\mathcal O}_{c,h}}
\widetilde w_{c,h}\|a_h(E)\|^2\,dE
&\ge ch^{9/2}\delta_h.
\end{aligned}
\tag{30}
$$

At every energy in this same set, (24) and the two tapers give

$$
\boxed{
\begin{aligned}
\operatorname{dist}(E,\Sigma_{2,h}^+)&>4r_h,
\\
\|a_h(E)\|&\ge\sqrt\kappa\,h^{9/4},
&
k_{s_hs_h}(E)&\ge\kappa h^{9/2},
\\
\|\varepsilon_{5,h}(E)\|
&\le (C_\Delta+3/2)h^{9/2}
=o(h^{13/3}).
\end{aligned}}
\tag{31}
$$

To retain the exact normalization of the original compact-return product, define
\[
\nu_{5,h}(E)
=\left(\frac1{m_{5,h}}-\frac1{n_{5,h}}\right)
\bigl(\chi(K_h)a_{5,h}\bigr)(E).
\]
Its retained clock graph is \(O(h^5)\), so \(\sup_E\|\nu_{5,h}(E)\|\le Ch^{9/2}\). Let \(e_{0,h}\) and \(q_{5,h}\) be the original raw filtered error and its original compact-return product from [compact response](binary-compact-response-factor.md). On the windows under consideration,
\(\mathscr F_{\rm ch}(e_{0,h}/n_{5,h})=\varepsilon_{5,h}-\nu_{5,h}\).
Let \(\Pi(E)\) be the original smooth output cutoff in that identity. The exact compact-response identity is consequently

$$
\frac{q_{5,h}(E)}{n_{5,h}}
=\mathscr F_{{\rm ext},h}^{\Pi}
\left(\frac{\eta_\infty e_{0,h}}{n_{5,h}}\right)(E)
-\Pi(E)\varepsilon_{5,h}(E)+\Pi(E)\nu_{5,h}(E).
\tag{32}
$$

The original weighted error bound \(\|\rho e_{0,h}\|\le Ch^5\) and the exterior trace estimate give an \(O(h^{9/2})\) first term. The broader original global filter and the narrow bridge filter both equal one on these windows, which is exactly what the displayed coefficient identity requires; equation (32) still acts on the original error and its original compact-return product. Consequently there is a fixed \(C_*>0\), independent of the window center and \(h\), such that

$$
\boxed{
\|q_{5,h}(E)\|+\|\varepsilon_{5,h}(E)\|
\le C_*h^{9/2}
\quad (E\in\widetilde{\mathcal O}_{c,h}).
}
\tag{33}
$$

This proves a common positive observation and small original comparison. It does not imply exclusion from the earlier exceptional set defined with unit threshold \(h^{9/2}\): \(C_*\) may be larger than one.

Finally the unchanged complete cap obeys the same calculation as (22):

$$
\boxed{
\int_{\widetilde{\mathcal O}_{c,h}}
\widetilde w_{c,h}(E)j_h(E)\,dE
\ge ch^{9/2}\delta_h.
}
\tag{34}
$$

There is an open interval \(J\Subset\widetilde{\mathcal O}_{c,h}\) with
\(\int_Jj_h\,dE\ge ch^{9/2}|J|\). All every-energy statements (31) and (33) hold on that interval. This makes no claim of pointwise cap-current positivity or a lower bound on the width of that particular interval.

## Original exceptional set

The same algebra improves the large-level exceptional set of the original compact-return product itself. Its central decomposition and separate prescribed-energy clock budget are recorded in [original error accuracy](binary-original-error-accuracy.md); the formulas here retain the explicit normalization correction and lead to the positive open set. Let \(I_{\rm obs}\) be a fixed interval where the narrow bridge filter equals one and which contains all windows (2) for small \(h\). Combine (24) and (32):

$$
\boxed{
\begin{aligned}
q_{5,h}(E)
&=g_{5,h}(E)-\Gamma_W^\Pi(E)R_{8,h},
\\
R_{8,h}
&=n_{5,h}(e_{9,h}+r_{8,h}),
&
\|R_{8,h}\|+\|\rho R_{8,h}\|&\le Ch^8,
\\
g_{5,h}(E)
&=\mathscr F_{{\rm ext},h}^\Pi(\eta_\infty e_{0,h})(E)
+n_{5,h}\Pi(E)\bigl(\Delta\alpha_h(E)+\nu_{5,h}(E)\bigr),
&
\sup_{I_{\rm obs}}\|g_{5,h}(E)\|&\le C_g h^{9/2}.
\end{aligned}}
\tag{35}
$$

All terms retain the original physical source of the compact-response product. In particular \(g_{5,h}\) is controlled by the original exterior estimate and actual retained clock graphs, while the sole residual \(R_{8,h}\) is an actual physical vector with \(L^2\) norm \(O(h^8)\). The full transform is contractive, and \(\Pi\) is bounded.

Fix \(K>C_g+1\). On the full physical nonthreshold set in \(I_{\rm obs}\),

$$
\boxed{
\begin{aligned}
B_{5,h}^{(K)}
&=\{E\in I_{\rm obs}\setminus\Sigma_{2,h}^+:
\|q_{5,h}(E)\|>Kh^{9/2}\},
\\
B_{5,h}^{(K)}
&\subset
\{E:\|\Gamma_W^\Pi(E)R_{8,h}\|>h^{9/2}\},
&
|B_{5,h}^{(K)}|&\le Ch^7.
\end{aligned}}
\tag{36}
$$

The radiation product is continuous on each nonthreshold patch, including the continuous extension at a nonradiating parent pole. Thus a continuous taper of the original product alone is available:

$$
w^{q}_{c,h}(E)
=\psi_{c,h}(E)\vartheta_h(E)
\omega\!\left(\frac{\|q_{5,h}(E)\|}{2Kh^{9/2}}\right).
\tag{37}
$$

This taper is one when \(\|q_{5,h}\|\le Kh^{9/2}\) and zero when \(\|q_{5,h}\|\ge(3K/2)h^{9/2}\). It is a scalar energy observation; the cross pairing still uses the full original \(\alpha_{5,h}\) and \(a_h\). No identity action of \(\Pi\) on all retained histories is required. Its removed original cross pairing is at most \(C(h^{-1}h^7)^{1/2}=Ch^3=o(h^2\delta_h)\). Replacing \(\widetilde w_{c,h}\) by \(w^q_{c,h}\) in (28)–(30) therefore gives a nonempty open set \(\mathcal O^q_{c,h}\) with
\[
|\mathcal O^q_{c,h}|\ge ch^5\delta_h^2,\qquad
\|a_h(E)\|\ge\sqrt\kappa\,h^{9/4},\qquad
k_{s_hs_h}(E)\ge\kappa h^{9/2}
\quad(E\in\mathcal O^q_{c,h}),
\]
and the same positive weighted original cap current as (34). At every energy in that set,
\[
\|q_{5,h}(E)\|<\tfrac32Kh^{9/2},
\qquad
\|\Pi(E)\varepsilon_{5,h}(E)\|\le Ch^{9/2}
\]
by (32). The last error is explicitly in the same selected transform as the original compact-response product. The earlier set \(\widetilde{\mathcal O}_{c,h}\) also controls the full unprojected comparison error by (31).

Equation (36) strengthens the earlier \(O(h)\) exceptional-length estimate to \(O(h^7)\) at a fixed sufficiently large threshold for the original compact product. It also supplies its positive-source overlap. It does not upgrade the exceptional estimate with the earlier unit threshold \(h^{9/2}\).

## Scope

The actual finite recursion supplies (1), and the physical filter bridge supplies the additional estimate in (23). Together they give a common positive-energy set for the unchanged source and cap while controlling the original fifth-order comparison and compact-return product. The full threshold count in (12) is retained throughout.

The refined result concerns \(d_{9,h}\), \(\alpha_{9,h}\), and \(e_{9,h}\). With the bridge (23), the original fifth-order comparison and compact-return product also satisfy the required smaller-than-stationary-scale bound on a common positive open set. Neither conclusion claims avoidance of the earlier unit-level exceptional set, a prescribed-center value, pointwise cap-current positivity, or full matching-kernel coverage. The higher-order column is an auxiliary observer within the same finite germ; the original physical source and source-exhaustive cap are retained.
