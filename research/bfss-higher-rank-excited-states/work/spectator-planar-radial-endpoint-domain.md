# Spectator planar radial endpoint domain

Date: 2026-10-22. Batch: 073. Status: an exact endpoint and source theorem for the quantization of the actual planar radial restriction, together with a precise conditional domain criterion for a full transverse tail reduction; new deductions await independent review. The unit [ENTRY](../ENTRY.md), current status, accepted [finite flight](spectator-planar-finite-flight.md), [tail graph](spectator-planar-tail-graph-bound.md), and annular/asinh source notes were read on resuming. No previous coefficient, flight, or graph certificate is rerun.

## Result and scope

The actual planar ray has the radial Hamiltonian and its quantization

$$
p_{\mathrm{rad}}(r,p_r)=-\frac\mu2p_r^2+\frac34r^4,
\qquad
\mathcal P_h=\frac{\mu h^2}{2}\frac{d^2}{dr^2}+\frac34r^4.
\tag{1}
$$

The endpoint \(r=+\infty\) has two square-integrable oscillatory solutions. The closure of functions compactly supported toward this endpoint forces **both** asymptotic flux amplitudes to vanish. It does more than require their signed flux difference to be zero.

Put

$$
c=\sqrt{\frac2{3\mu}},\qquad T_R=\frac cR.
$$

For the resulting radial tail domain on \(r\ge R\), provided \(R^3/h\) is sufficiently large,

$$
\boxed{
\begin{aligned}
\|u\|_{L^2(R,\infty)}
&\le \frac{CT_R}{h}\|\mathcal P_hu\|_{L^2(R,\infty)},\\
|a_{\mathrm{out}}(R)|^2+|a_{\mathrm{in}}(R)|^2
&\le \frac{CT_R}{h^2}\|\mathcal P_hu\|_{L^2(R,\infty)}^2,\\
\|ru\|_{L^2(R,\infty)}
&\le \frac C h\|\mathcal P_hu\|_{L^2(R,\infty)}.
\end{aligned}
}
\tag{2}
$$

The first is an \(h/T_R\) residual lower bound; the second controls the sum of both oriented flux amplitudes; the third is the endpoint Hardy weight relevant to angular cutoff sources. Small shifts \(\mathcal P_h-\lambda\) have the same estimates when \(|\lambda|T_R/h\) is sufficiently small, including the target \(\lambda=\zeta h^{4/3}\) with bounded \(\zeta\) and fixed large \(R\).

These are theorems for the quantization of the exact one-dimensional classical restriction. That restriction is **not** a reducing \(L^2\) sector of the full forty-five-variable operator. The full-model extension below explicitly requires its tail localization and transverse source maps to be bounded in a stronger graph topology. Classical finite-time blowup alone does not supply them.

## Actual restriction and exact basis

In the accepted complete fixed-system potential, set the axial and planar shears, spin-one amplitude, perpendicular amplitude, and orthogonal cubic shape to zero. The remaining potential is \(3r^4/4\), and the radial kinetic energy is \(-\dot r^2/(2\mu)\). Thus \(p_r=-\dot r/\mu\), giving (1). The outgoing zero-energy branch has

$$
p_r=-\alpha r^2,\qquad
\alpha=\sqrt{\frac3{2\mu}},\qquad
\dot r=\mu\alpha r^2=\frac{r^2}{c},\qquad
t_{\mathrm{remaining}}=\frac c r.
\tag{3}
$$

The negative planar ray is obtained by the accepted exact parity. The full Clifford symbol is \(F_1(s)+F_r(b)\), so its value on the pure planar \(c\) ray is zero. One may retain the complete finite Clifford fiber in (1) by tensoring with its identity; this still omits the full transverse differential dynamics.

Set \(z=\alpha r^3/(3h)\). Direct substitution into Bessel's equation gives the exact solutions

$$
\begin{aligned}
\phi_{\mathrm{in}}(r)
&=\sqrt{\frac{\pi}{6\mu h}}\,r^{1/2}H_{1/6}^{(1)}(z),\\
\phi_{\mathrm{out}}(r)
&=\sqrt{\frac{\pi}{6\mu h}}\,r^{1/2}H_{1/6}^{(2)}(z)
=\overline{\phi_{\mathrm{in}}(r)}.
\end{aligned}
\tag{4}
$$

The Hankel Wronskian yields

$$
W(\phi_{\mathrm{out}},\phi_{\mathrm{in}})
=\frac{2i}{\mu h},\qquad W(f,g)=fg'-f'g.
\tag{5}
$$

The identities used here are [Bessel's equation](https://dlmf.nist.gov/10.2.E1) and the [Hankel Wronskian](https://dlmf.nist.gov/10.5.E5). The standard [large positive argument expansion](https://dlmf.nist.gov/10.17.E5) gives

$$
\phi_{\mathrm{in/out}}(r)
=\frac{\sqrt c}{r}
\exp\!\left(\pm i\left[\frac{\alpha r^3}{3h}-\frac\pi3\right]\right)
\left(1+O(h/r^3)\right).
\tag{6}
$$

The sign is consistent with the actual negative radial kinetic energy. The outward current is

$$
\mathcal J(u)=-\mu h\operatorname{Im}(\overline u\,u'),
\qquad
\mathcal J(\phi_{\mathrm{out}})=1,
\quad \mathcal J(\phi_{\mathrm{in}})=-1.
\tag{7}
$$

Both solutions belong to \(L^2(R,\infty)\). This is the explicit limit-circle behavior of this actual radial differential expression; no boundary condition has yet been imposed.

For a fixed large \(z_0\), the quantity

$$
M=\sup_{z\ge z_0}\sqrt{\frac{\pi z}{2}}
\,|H_{1/6}^{(1)}(z)|
$$

is finite. Uniformly when \(\alpha R^3/(3h)\ge z_0\),

$$
|\phi_{\mathrm{in/out}}(r)|\le\frac M{\sqrt{v(r)}},
\qquad v(r)=r^2/c.
\tag{8}
$$

The constants are uniform for \(\mu\) in the accepted compact parameter interval.

## Exact source coefficient

Let \(u,u'\) be locally absolutely continuous, \(u\in L^2(R,\infty)\), and \(f=\mathcal P_hu\in L^2(R,\infty)\). Define exact varying coefficients by

$$
u=\phi_{\mathrm{out}}a_{\mathrm{out}}
+\phi_{\mathrm{in}}a_{\mathrm{in}},\qquad
u'=\phi_{\mathrm{out}}'a_{\mathrm{out}}
+\phi_{\mathrm{in}}'a_{\mathrm{in}}.
\tag{9}
$$

The nonsingular Wronskian makes this definition unambiguous. Variation of parameters gives

$$
a_{\mathrm{out}}'=\frac i h\phi_{\mathrm{in}}f,
\qquad
a_{\mathrm{in}}'=-\frac i h\phi_{\mathrm{out}}f.
\tag{10}
$$

Since the basis and \(f\) are square-integrable, both coefficients have finite limits at infinity. Write their vector as

$$
\gamma_\infty u=
\lim_{r\to\infty}(a_{\mathrm{out}}(r),a_{\mathrm{in}}(r)).
\tag{11}
$$

This is an actual graph-continuous trace. One uniform bound is

$$
\boxed{
|\gamma_\infty u|
\le C T_R^{-1/2}\|u\|
+C\frac{\sqrt{T_R}}h\|f\|.
}
\tag{12}
$$

For completeness, subtract from \(u\) the particular solution obtained from (10) with zero coefficient limits. The estimate for that solution in the next section is \(CT_R\|f\|/h\). The remaining homogeneous solution has coefficient vector \(\gamma_\infty u\). Equations (6) and one integration by parts in its oscillatory cross term show that its tail Gram matrix is

$$
\int_R^\infty
\begin{pmatrix}\overline{\phi_{\mathrm{out}}}\\
\overline{\phi_{\mathrm{in}}}\end{pmatrix}
\begin{pmatrix}\phi_{\mathrm{out}}&\phi_{\mathrm{in}}\end{pmatrix}
\,dr
=T_R\bigl(I_2+O(h/R^3)\bigr).
\tag{13}
$$

The diagonal correction follows directly from (6); the leading cross integral has size \(O(h/R^4)\), compared with \(T_R\asymp R^{-1}\). Thus its smallest eigenvalue is at least \(T_R/2\) after increasing \(z_0\), proving (12).

## Minimal endpoint and self-adjoint coupling

Let \(\mathcal D_{\max}(R,\infty)\) be the preceding maximal graph domain. Define \(\mathcal D_{\min,\infty}\) as the graph closure of smooth functions that are compactly supported toward infinity, with **no** boundary restriction at the finite point \(R\). This isolates the endpoint condition; it is the condition inherited by restrictions of vectors from the full one-dimensional minimal graph closure.

Then

$$
\boxed{
\mathcal D_{\min,\infty}
=\{u\in\mathcal D_{\max}:\gamma_\infty u=0\}.
}
\tag{14}
$$

Necessity follows immediately from (12). For sufficiency, (10), (8), and the zero limit give

$$
|a(r)|
\le \frac C h\sqrt{\frac c r}
\,\|f\|_{L^2(r,\infty)}.
\tag{15}
$$

Cut off \(u\) on \(N<r<2N\). The differentiated Hankel expansion gives \(|u'|\le Cr|a|/h\) there. Therefore the leading cutoff commutator is bounded in norm by

$$
C h\|a\|_{L^2(N,2N)}
\le C\|f\|_{L^2(N,\infty)}\longrightarrow0.
$$

The second-derivative cutoff term also tends to zero. The truncated vector converges in the graph norm, and ordinary local \(H^2\) smoothing completes the approximation. This proves sufficiency without selecting a self-adjoint extension.

The endpoint Green form is

$$
\frac{\mu h^2}{2}
\lim_{r\to\infty}
(\overline u\,v'-\overline{u'}\,v)
=ih\bigl(
\overline{a_{\mathrm{in},\infty}(u)}a_{\mathrm{in},\infty}(v)
-\overline{a_{\mathrm{out},\infty}(u)}a_{\mathrm{out},\infty}(v)
\bigr).
\tag{16}
$$

For comparison, after a self-adjoint condition is fixed at \(R\), an endpoint coupling of the form

$$
a_{\mathrm{out},\infty}=e^{i\vartheta}a_{\mathrm{in},\infty}
\tag{17}
$$

is a maximal zero-Green-form line at infinity. It allows nonzero amplitudes with zero net flux. Equation (14) instead kills both amplitudes. No coupling (17) is introduced into the actual minimal-domain problem.

## Finite-time source and Hardy estimate

Use the **actual radial remaining time** \(t=c/r\in(0,T_R]\), and put

$$
F(t)=\sqrt{v(r)}f(r),\qquad
e_{\mathrm{in/out}}(t)=\sqrt{v(r)}\phi_{\mathrm{in/out}}(r).
$$

This change of variables is unitary for the source: \(\|F\|_{L^2(dt)}=\|f\|_{L^2(dr)}\). Equations (8) and (10) become the exact coefficient system

$$
\partial_t
\binom{a_{\mathrm{out}}}{a_{\mathrm{in}}}
=\frac1h
\binom{-i e_{\mathrm{in}}}{i e_{\mathrm{out}}}F,
\qquad |e_{\mathrm{in/out}}|\le M.
\tag{18}
$$

For the minimal endpoint, \(a(0)=0\). Hence

$$
|a(T_R)|\le\sqrt{T_R}\|a'\|_{L^2},\qquad
\|a\|_{L^2}\le\frac{T_R}{\sqrt2}\|a'\|_{L^2},\qquad
\|a/t\|_{L^2}\le2\|a'\|_{L^2}.
\tag{19}
$$

The first two follow by integration and Cauchy–Schwarz; the last is the elementary Hardy inequality with zero trace at \(0\). Since

$$
\sqrt v\,u=e_{\mathrm{out}}a_{\mathrm{out}}
+e_{\mathrm{in}}a_{\mathrm{in}},\qquad r=c/t,
$$

(18)–(19) prove all three estimates (2). At the finite section \(R\), (5) and (9) give the exact signed current

$$
\mathcal J(u;R)=|a_{\mathrm{out}}(R)|^2-|a_{\mathrm{in}}(R)|^2.
$$

Thus (2) bounds each directional amplitude, not merely their difference.

For \(f_\lambda=(\mathcal P_h-\lambda)u\), apply the first estimate to \(f_\lambda+\lambda u\). If \(C|\lambda|T_R/h\le1/2\), absorption gives

$$
\|u\|\le\frac{2CT_R}{h}\|f_\lambda\|,
$$

and substitution in the other two estimates proves their shifted versions. The graph domain and the endpoint trace are unchanged by this bounded spectral shift.

## Full tail localization cost

The full operator contains every transverse mode and reciprocal coupling. Restricting its symbol to the radial ray does not make (14) a boundary condition for its localized trace. The main additional issue is an actual unbounded localization source.

On a scale-invariant phase cone around the planar ray, configuration coordinates scale like \(r\), momenta like \(r^2\), and the effective semiclassical parameter is \(h/r^3\). For a scalar angular phase cutoff \(B_{\mathrm{tail}}\), the quartic Hamiltonian gives

$$
H_pB_{\mathrm{tail}}=r\,b_{\mathrm{side}},\qquad
[P_h,B_{\mathrm{tail}}]
=\frac h i\operatorname{Op}_h(r b_{\mathrm{side}})
+\text{lower-order terms}.
\tag{20}
$$

The symbol \(b_{\mathrm{side}}\) is supported on the actual angular transition. The corresponding \(L^2\) source requires a weighted side observation of the form

$$
h\|r\Gamma_{\mathrm{side}}u\|.
\tag{21}
$$

The [full planar weighted current](spectator-planar-tail-weighted-current.md) supplies a new core estimate controlling \(h\|r\chi u\|\) by the full residual, this weighted side term, and the inner collar. It retains all forty-five variables and the complete Clifford fiber. It does not remove (21).

A precise domain on which that estimate extends is

$$
\mathcal X_{\mathrm{side},\min}
=\overline{\mathcal C_{\mathrm{phys}}}^{\ \|u\|+\|P_hu\|+h\|r\Gamma_{\mathrm{side}}u\|},
\tag{22}
$$

with the bounded inner-collar terms included when needed. On this closure the core estimate makes \(r\chi u\) Cauchy and supplies its graph-continuous extension. One must not automatically identify (22) with

$$
D(P_{\min})\cap D(r\Gamma_{\mathrm{side}}).
\tag{23}
$$

Ordinary minimal-graph approximation need not converge in the additional unbounded side weight.

## Conditional full endpoint criterion

The following criterion states exactly what an actual full-tail normal form would need. Suppose, on the weighted core and then on (22), there are bounded maps to full forty-four-variable section data \(w(t)\in\mathcal H_\Sigma\) and a source \(f_{\mathrm{tail}}(t)\), satisfying

$$
(-ih\partial_t+K_t)w=f_{\mathrm{tail}},\qquad 0<t<T_R,
\tag{24}
$$

with the complete Hermitian transverse and Clifford generator \(K_t\). Suppose its unitary evolution exists on every compact subinterval of \((0,T_R]\), and the interaction-picture map and source are graph bounded into \(L^2(dt;\mathcal H_\Sigma)\). Finally suppose compact physical core vectors have zero interaction-picture trace at \(t=0\).

In the interaction picture, (24) is an exact derivative equation. Its source is still bounded by

$$
\|f_{\mathrm{tail}}\|
\le C\bigl(
\|B_{\mathrm{tail}}P_hu\|
+h\|r\Gamma_{\mathrm{side}}u\|
+\|f_{\mathrm{inner}}\|
+\|f_{\mathrm{rem}}\|
\bigr),
\tag{25}
$$

with every actual remainder and inner interface displayed. The derivative equation makes the interaction-picture vector \(H^1\) in \(t\); its endpoint trace is continuous in the stipulated topology. Thus it vanishes on the closure (22), and

$$
\boxed{
\|w(T_R)\|\le\frac{\sqrt{T_R}}h\|f_{\mathrm{tail}}\|,
\qquad
\|w\|_{L^2(dt)}\le\frac{CT_R}h\|f_{\mathrm{tail}}\|.
}
\tag{26}
$$

No endpoint limit of the unitary transverse evolution itself is required; the interaction-picture trace is the relevant one. Conversely, neither formal Hermiticity nor classical finite-time escape proves the bounded maps assumed in (24)–(25).

The actual planar transverse spectrum includes expanding shear directions. Their quantum evolution can leave a fixed angular aperture before \(t=0\), and that lost part belongs to (21), not to a vanishing endpoint error. The complete transverse construction and its side observation therefore remain necessary even though the pure radial endpoint is now understood exactly.

The completed new theorem is (2), (12), and (14) for the actual radial restriction, with its small spectral-window extension. Equations (20)–(26) identify the concrete full-model domain and source obligations. They do not assert an unconditional planar endpoint condition for all of \(D(P_{\min})\), a global exterior absorption law, or a positive-eigenvalue conclusion.
