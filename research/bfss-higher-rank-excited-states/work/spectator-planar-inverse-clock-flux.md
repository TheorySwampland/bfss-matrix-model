# Spectator planar inverse-clock flux

Date: 2026-10-22. Batch: 076. Status: a uniform regularized inverse-clock identity, its extension on the actual graph-plus-weighted-outgoing core completion, and a source budget for the covered side moment. New deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [one-way factorization](spectator-planar-one-way-flux.md), [oriented side quantization](spectator-planar-oriented-side-flux.md), and [localized physical source bound](spectator-planar-signed-side-flux.md#local-physical-source). No earlier coefficient, flight, or source certificate is rerun.

All forty-four tangential variables and the complete Clifford and physical coefficient fiber remain. The new clock weight reverses which port is favorable: it controls the weighted incoming current by the weighted outgoing current and the residual. It does not estimate both currents from the residual alone.

## Actual observation

Use the accepted remaining radial time \(t\in(0,T]\), wide-cone coordinate \(w=\mathcal W_h\psi\), and inner tested aperture

$$
A_t=C_a(t)^*C_a(t),\qquad
m(t)=\|C_a(t)w(t)\|^2.
\tag{1}
$$

The actual map satisfies \(\|\mathcal W_h\psi\|_{L^2(dt)}\le C\|\psi\|\). Its positive face operators define

$$
q_{\rm out}(t)=\frac{\|J_{\rm out}(t)w(t)\|^2}{t},
\qquad
q_{\rm in}(t)=\frac{\|J_{\rm in}(t)w(t)\|^2}{t}.
\tag{2}
$$

Every face of the tested aperture is included. Any additional uncovered face remains a separate port or source.

On the physical compact core, the accepted exact balance is

$$
m'=q_{\rm out}-q_{\rm in}+s+e,
\tag{3}
$$

with

$$
|e(t)|\le Cht^2\|w(t)\|^2,
\qquad
|s(t)|\le\frac2h
\bigl|\langle C_aw,C_af_{\rm wide}\rangle\bigr|.
\tag{4}
$$

The localized physical source, rather than the norm of the wider angular commutator, has the bound

$$
F_h(\psi):=\|C_af_{\rm wide}\|_{L^2(dt)}
\le C\left(\|P_{h,\zeta}\psi\|+h^2T^2\|\psi\|\right).
\tag{5}
$$

The \(h^2T^2\) term is the actual factorization remainder, with the sufficiently high-order proper separated errors included. This form of the bound retains the shell factors; \(T\asymp R_0^{-1}\). It uses the same strict angular padding, elliptic radial-momentum transitions, and radial-onset placement as the source theorem. No finite value of the old absolute \(\mathcal Y_h\) norm occurs on the right of (5).

The real shift \(\zeta h^{4/3}\) and the complete matrix correction are already included in (3)–(5). In particular the accepted \(O(ht^2)\) error contains the controlled difference between the zero-energy face symbols and the actual shifted root.

## Regularized clock

For \(\delta>0\), put

$$
b_\delta(t)=\frac1{t+\delta},
$$

$$
M_\delta=\int_0^T\frac{m(t)}{(t+\delta)^2}\,dt,
\qquad
J_{\pm,\delta}
=\int_0^T\frac{q_{\rm out/in}(t)}{t+\delta}\,dt.
\tag{6}
$$

The physical core coordinate vanishes for all sufficiently small \(t\), by properness. Differentiating \(b_\delta m\) and integrating therefore gives the exact identity

$$
\boxed{
M_\delta+J_{-,\delta}
+\frac{m(T)}{T+\delta}
=J_{+,\delta}
+\int_0^T b_\delta(t)\bigl(s(t)+e(t)\bigr)\,dt.
}
\tag{7}
$$

The signs in (7) are essential. The outgoing moment is on the right, while the incoming moment and Hardy bulk are on the left.

For any fixed \(0<\eta<1\), the source pairing has the uniform estimate

$$
\begin{aligned}
\left|\int_0^T b_\delta s\,dt\right|
&\le\frac{2F_h(\psi)}h\sqrt{M_\delta}\\
&\le\eta M_\delta+\frac{F_h(\psi)^2}{\eta h^2}.
\end{aligned}
\tag{8}
$$

The quantum error also remains uniform as \(\delta\downarrow0\):

$$
\begin{aligned}
\left|\int_0^T b_\delta e\,dt\right|
&\le Ch\int_0^T\frac{t^2}{t+\delta}\|w(t)\|^2\,dt\\
&\le ChT\|\psi\|^2.
\end{aligned}
\tag{9}
$$

Thus

$$
\boxed{
(1-\eta)M_\delta+J_{-,\delta}
+\frac{m(T)}{T+\delta}
\le J_{+,\delta}
+\frac{F_h(\psi)^2}{\eta h^2}
+ChT\|\psi\|^2.
}
\tag{10}
$$

No inverse power of \(\delta\) appears in the source budget. The inverse clock is paired with \(C_aw\), then absorbed into the Hardy bulk. It is not applied to an uncontrolled wider source norm.

Letting \(\delta\downarrow0\) on core vectors, define

$$
M_{-1}=\int_0^T\frac{m(t)}{t^2}\,dt,
\qquad
J_{\rm out}^{(-1)}=\int_0^T\frac{q_{\rm out}(t)}t\,dt,
\qquad
J_{\rm in}^{(-1)}=\int_0^T\frac{q_{\rm in}(t)}t\,dt.
\tag{11}
$$

With \(\eta=1/2\), (5) and (10) yield, for sufficiently small \(hT^3\),

$$
\boxed{
h^2\left(
M_{-1}+J_{\rm in}^{(-1)}+\frac{m(T)}T
\right)
\le C\left(
h^2J_{\rm out}^{(-1)}
+\|P_{h,\zeta}\psi\|^2
+h^3T\|\psi\|^2
\right).
}
\tag{12}
$$

Indeed \(h^{-2}(h^2T^2)^2=h^2T^4\), which is bounded by a constant times \(hT\) when \(hT^3\) is small. The last term in (12) is the quantum contribution after restoring the source scale.

## Weighted outgoing completion

Let \(\mathcal C_{\rm phys}\) be the inherited physical compact smooth core. For fixed \(h\), define the outgoing observation on that core by

$$
(\mathcal O_+\psi)(t)
=t^{-1}J_{\rm out}(t)\mathcal W_h\psi(t).
\tag{13}
$$

Thus \(\|\mathcal O_+\psi\|^2=J_{\rm out}^{(-1)}\). Define

$$
\mathcal D_{+,{\rm min}}^{(-1)}
=\overline{\mathcal C_{\rm phys}}^{\,
\|\psi\|+\|P_{h,\zeta}\psi\|+h\|\mathcal O_+\psi\|}.
\tag{14}
$$

This is an actual operator-graph completion, not an assumption that the old weighted side norm is finite.

The observation is closable in the minimal graph space. To verify the point directly, suppose core vectors tend to zero in the minimal graph norm and \(\mathcal O_+\psi_n\) tends to \(g\) in \(L^2(dt)\). The bounded map \(\mathcal W_h\) and the uniformly bounded \(J_{\rm out}(t)\) imply

$$
J_{\rm out}\mathcal W_h\psi_n\longrightarrow0
\quad\text{in }L^2(dt).
$$

On every interval \(t\ge t_*>0\), multiplication by \(t^{-1}\) is bounded, so \(g=0\) there. Exhausting \((0,T]\) proves \(g=0\). Consequently (14) embeds injectively in \(D(P_{\min})\), and the closed observation agrees with the displayed distributional expression wherever it is finite.

Apply (12) to differences of core vectors in a Cauchy sequence for (14). It follows that the actual maps

$$
\mathcal B_{-1}\psi=t^{-1}C_a\mathcal W_h\psi,\qquad
\mathcal O_-\psi=t^{-1}J_{\rm in}\mathcal W_h\psi,
$$

$$
\mathcal E_T\psi=T^{-1/2}C_a(T)w(T)
\tag{15}
$$

extend continuously to \(\mathcal D_{+,{\rm min}}^{(-1)}\). Local identification at \(t>0\) follows from the same bounded-map argument; the finite-section trace is the local actual one-way trace. Inequality (12) holds on this completed domain.

No identification is made with the potentially larger intersection

$$
D(P_{\min})\cap
\{\psi:t^{-1}J_{\rm out}\mathcal W_h\psi\in L^2(dt)\}.
\tag{16}
$$

Equality would require a separate one-sided density statement. Ordinary minimal-graph approximation alone does not provide it. The theorem uses (14) explicitly, so neither that density claim nor finite \(\mathcal Y_h\) is hidden in its hypotheses.

## Observed endpoint

The completed estimate gives more than the unweighted observed endpoint. On \(\mathcal D_{+,{\rm min}}^{(-1)}\),

$$
\boxed{
\lim_{t\downarrow0}\frac{\|C_a(t)w(t)\|^2}{t}=0.
}
\tag{17}
$$

Here is a closure argument which does not assume that the full wider-cutoff source is in \(L^2\). The accepted localized source \(C_af_{\rm wide}\) is continuous in the ordinary minimal graph norm by (5). The maps in (15) and the outgoing map in (13) give convergence of

$$
\frac{q_{\rm out}}t,\qquad
\frac{q_{\rm in}}t,\qquad
\frac m{t^2}
\quad\text{in }L^1(dt)
\tag{18}
$$

along core approximation. The mixed term \(s/t\) converges in \(L^1\) by Cauchy–Schwarz using \(C_af_{\rm wide}\) and \(C_aw/t\). The error \(e/t\) is bounded by \(Cht\|w\|^2\) and converges as well.

Equation (3) therefore shows that \(m/t\) has an integrable derivative, obtained as the limit of the corresponding core derivatives. Its finite endpoint limit is zero: if that nonnegative limit were positive, \(\int m/t^2\) would diverge logarithmically. This proves (17). Equivalently, the observed amplitude is \(o(\sqrt t)\).

This is an observed current statement. It is not a claim that the entire transverse unitary evolution has a strong endpoint limit, or that all components of the wider unlocalized trace have acquired a boundary condition.

## Covered side-source budget

Suppose a face observation is covered by the actual signed faces in the sense used in the oriented-current note:

$$
\gamma_{\rm face}^2
\le C(j_{\rm out}+j_{\rm in}).
\tag{19}
$$

The positive quantum comparison, including its \(O(\varepsilon)\) error, gives

$$
\mathcal Y_{\rm face}^2
\le C\left(J_{\rm out}^{(-1)}+J_{\rm in}^{(-1)}\right)
+ChT\|\psi\|^2.
\tag{20}
$$

The physical one-way normalization and its controlled source corrections remain part of this correspondence. Applying (12) yields the new source-scale estimate

$$
\boxed{
h\mathcal Y_{\rm face}(\psi)
\le C\left(
h\|\mathcal O_+\psi\|
+\|P_{h,\zeta}\psi\|
+h^{3/2}\sqrt T\,\|\psi\|
\right)
}
\tag{21}
$$

on \(\mathcal D_{+,{\rm min}}^{(-1)}\). The covered incoming side moment and Hardy bulk are therefore finite and controlled without assuming their finiteness in advance.

Only faces satisfying (19) are covered. The original wider side observation may contain padding or other ports outside these transitions. Their contribution is not removed by (21). Every additional physical cutoff must retain its own boundary column or source.

## Remaining outgoing moment

The estimate does not close the stronger side norm from the residual alone. The weighted outgoing observation in (13) remains. An unweighted outgoing flux bound does not control it near \(t=0\), because the extra factor \(t^{-1}\) in (11) is unbounded.

This obstruction is already visible in the exact clock identity. For any positive clock weight \(b\), multiplication of (3) leaves the two face currents with opposite signs. A decreasing weight produces a positive Hardy bulk and places the incoming moment with that bulk, as in (7). It does not simultaneously move the outgoing moment to the favorable side.

Closing both directions consequently requires another estimate for the weighted outgoing port, a return or transfer relation with a quantitative gain, or a broader escape observable covering the destination of that port. None is assumed here. The completed result is the actual inverse-clock estimate (12), its explicit closed-graph domain (14), the observed endpoint gain (17), and the covered side-source budget (21).
