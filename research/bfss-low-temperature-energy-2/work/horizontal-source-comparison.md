# Horizontal source comparison

The full horizontal current has a continuous extension in the actual Gibbs source norm. Its comparison bound needs no operator-norm control of the matrix residual and retains the contact, angular and potential terms together. Subtracting the full gauge current introduces an additional error proportional to the source distance divided by the gauge scale. This is the precise extra cost beyond comparison of complete currents.

The [entry](../ENTRY.md) was reread in full. The inputs are the weak complete-current Ward functional in [commuting probe reduction](commuting-probe-reduction.md), the globally bounded cubic in [full inertia fermionic current](full-inertia-fermionic-current.md), and the quantized field in [quantized commuting probe](quantized-commuting-probe.md).

## Actual source norm

Fix the original physical Gibbs state at rank \(N\), inverse temperature \(\beta\), and squared mass \(s>0\). For measurable gauge-equivariant tuple fields \(b,c\), put

\[
d(b,c)^2=\left\langle\frac{|b-c|^2}{2N}\right\rangle,
\qquad
w=\frac{|X|^2}{2N},
\qquad
\zeta_{b,\alpha}=\sum_{I,a,\gamma}
b_I^a\Gamma^I_{\alpha\gamma}\psi_\gamma^a.
\tag{1}
\]

The row-gamma CAR identity gives

\[
\zeta_{b,\alpha}^2=\frac12|b|^2I,
\qquad
\|\zeta_{b-c,\alpha}(X)\|=\frac{|b(X)-c(X)|}{\sqrt2}.
\tag{2}
\]

For fields with finite source norm, the weak complete current \(\mathcal K\) obeys

\[
\frac{|\mathcal K(b)-\mathcal K(c)|}{s}
\le\beta\sqrt{\langle w\rangle}\,d(b,c).
\tag{3}
\]

For smooth fields in the Ward domain, \(\mathcal K(b)=k_N(b)\) is the expectation of the full ordinary supercharge commutator. For nonsmooth fields, it is defined by the continuous Duhamel pairing. Thus (3) does not discard a transition current.

Keep the same full-configuration gauge filter and cubic for both fields. Write

\[
\mathcal E_{g,R}(b)
=-\frac12\sum_{\alpha=1}^{16}
[\zeta_{b,\alpha},K_{\alpha,R}(X)],
\qquad
\|K_{\alpha,R}(X)\|
\le\kappa\frac{N^{3/2}}R,
\quad \kappa=\frac9{4\sqrt2}.
\tag{4}
\]

The cubic depends on \(X,R\), and not on the probe field. Equations (2) and (4), followed by scalar Cauchy–Schwarz in the positive position marginal, give

\[
\begin{aligned}
\frac{|\langle\mathcal E_{g,R}(b)-\mathcal E_{g,R}(c)\rangle|}{N^2}
&\le \frac{16\kappa}{R}
\left\langle\frac{|b-c|}{\sqrt{2N}}\right\rangle\\
&\le\frac{16\kappa}{R}\,d(b,c).
\end{aligned}
\tag{5}
\]

This step estimates the source multiplication operators directly. It needs neither a derivative of \(b-c\) nor a mixed position-kinetic moment.

## Complete horizontal functional

Define

\[
\mathfrak h_R(b)
=\mathcal K(b)-\frac1{N^2}
\langle\mathcal E_{g,R}(b)\rangle.
\tag{6}
\]

For a smooth gauge-invariant gradient field, the exact full-inertia decomposition identifies (6) with

\[
\mathfrak h_R(b)
=\frac1{N^2}\langle
\mathcal C_{h,R}(b)+T_{h,R}(b)+J_{L,b}
\rangle.
\tag{7}
\]

Every connection derivative in the horizontal angular term and the full supercharge multiplication current remains in (7). For a weak source, (6) supplies its continuous extension; it does not assign the separate terms in (7) an ordinary pointwise meaning.

Combining (3) and (5) proves

\[
\boxed{
\frac{|\mathfrak h_R(b)-\mathfrak h_R(c)|}{s}
\le
\left(\beta\sqrt{\langle w\rangle}
+\frac{16\kappa}{sR}\right)d(b,c),
\qquad 16\kappa=18\sqrt2.
}
\tag{8}
\]

The bound is uniform in rank. It allows arbitrarily large operator-norm outliers whenever their contribution to the normalized Hilbert–Schmidt source distance is controlled. If a sequence of physical smooth fields converges in this norm, both its complete current and its horizontal functional converge by (3), (8). In particular, no separate estimate of contact or boundary distributions is required to make the comparison.

There is also an averaged version. Let \(\theta\) be an auxiliary parameter independent of the Gibbs trace, and set

\[
d_{\rm av}^2
=\mathbb E_\theta
\left\langle\frac{|b_\theta-c_\theta|^2}{2N}\right\rangle.
\]

Linearity of both terms in (6), Tonelli's theorem for the positive squared norm, and Cauchy–Schwarz imply

\[
\boxed{
\frac{|\mathbb E_\theta\mathfrak h_R(b_\theta)
-\mathbb E_\theta\mathfrak h_R(c_\theta)|}{s}
\le
\left(\beta\sqrt{\langle w\rangle}
+\frac{16\kappa}{sR}\right)d_{\rm av}.
}
\tag{9}
\]

The filter in (9) is the same actual-configuration filter for every \(\theta\). Evaluating it instead at a selected commuting reference would introduce another comparison not covered here.

## Mass scale

Put \(\ell(s)=\log(e/s)\) and \(\varepsilon=1/17496\). The established nearest-commuting estimate implies

\[
d_{\mathcal M,N}
:=\left\langle\frac{d_{\mathcal M}(X)^2}{2N}\right\rangle^{1/2}
\le C_I s^{-1/2+\varepsilon}
\ell(s)^{1/2-\varepsilon}.
\tag{10}
\]

For a source comparison with \(d\le C d_{\mathcal M,N}\), (8) and \(\langle w\rangle\le C_I\ell(s)/s\) yield

\[
\frac{|\mathfrak h_R(b)-\mathfrak h_R(c)|}{s}
\le C_I\left[
s^{-1+\varepsilon}\ell(s)^{1-\varepsilon}
+R^{-1}s^{-3/2+\varepsilon}\ell(s)^{1/2-\varepsilon}
\right].
\tag{11}
\]

With \(R=s^{-\alpha}\), both terms are integrable if

\[
\boxed{\frac12-\varepsilon<\alpha<\frac12.}
\tag{12}
\]

Thus a comparison whose residual consists only of the known commuting error is compatible with a gauge scale below the mass length, although the available exponent interval is narrow.

By contrast, if the available estimate is only

\[
d\le C\bigl(d_{\mathcal M,N}+L+\delta\bigr),
\qquad L=s^{-\gamma},
\tag{13}
\]

then its quantization contribution to (8) is

\[
C_I\left[
L s^{-1/2}\ell(s)^{1/2}+\frac{L}{sR}
\right].
\tag{14}
\]

The first term is integrable for \(\gamma<1/2\); the second requires \(\alpha>\gamma\). This sufficient condition conflicts with \(R/L\to0\), which requires \(\alpha<\gamma\). The conclusion concerns the strength of (13), not the existence of another cancellation in the coupled current. Complete-source comparison alone does not remove this extra horizontal cost.

## Conditional transition improvement

A useful quantitative target for a randomized quantization is

\[
\boxed{
d_{\rm av}\le C\left(
d_{\mathcal M,N}+\sqrt\lambda\,L+\delta
\right).
}
\tag{15}
\]

For a scalar periodically translated quantizer, the transition set has fraction \(O(\lambda)\) and the discrepancy has amplitude \(O(L)\), explaining the squared scale \(\lambda L^2\). A common shift disappears from the trace-centered matrix target, so that scalar averaging argument does not prove (15) for the tuple construction. Equation (15) is an additional actual source-norm estimate, not a consequence of a small pointwise contact.

If (15) holds and \(\lambda=s^\eta\), then (9) is mass integrable provided

\[
\alpha>\frac12-\varepsilon,
\qquad \alpha+\frac\eta2>\gamma,
\qquad \gamma<\frac12.
\tag{16}
\]

The separate established gauge-current estimate with Lipschitz constant \(L_\lambda=(1+\lambda)/\lambda\) is compatible when \(\alpha-\eta>1/4\). These conditions and \(\alpha<\gamma\) have a simultaneous solution. For example,

\[
\boxed{
\alpha=\frac12-\frac\varepsilon2,
\qquad
\gamma=\frac12-\frac\varepsilon4,
\qquad
\eta=\varepsilon.
}
\tag{17}
\]

This checks the scale compatibility of the proposed improvement. It does not prove (15), and it does not bound the remaining horizontal current of the comparison source \(c_\theta\).

Independent per-color torus phases provide a nontrivial gauge-invariant target family; unlike a common shift, their differences survive trace centering. The construction and its complete-source averaging identity are recorded in [random label commuting source](random-label-commuting-source.md). At a selected target, its averaged normalized soft gauge-orbit defect is \(O((R/L)^2)\), uniformly over data-dependent lattice choices. That target-level estimate supplies neither (15) nor an actual bound on the horizontal functional at the original configuration. The missing step is a full-current comparison or transition estimate with the quantitative source error in (15).
