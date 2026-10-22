# Spectator planar signed side flux

Date: 2026-10-22. Batch: 075. Status: a new source-preserving signed boundary balance and finite-clock estimate for the actual full planar one-way tail; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [minimal-domain weighted estimate](spectator-planar-regularized-tail-current.md), [localized core approximation](spectator-planar-weighted-cutoff-domain.md), and [full one-way factorization](spectator-planar-one-way-flux.md), together with the new [oriented side quantization](spectator-planar-oriented-side-flux.md). No previous coefficient, trajectory, or packet certificate is rerun.

## Result

Throughout, \(P_{\min}\) denotes the actual minimal realization of \(P_h-\zeta h^{4/3}\) for fixed real \(\zeta\).

Fix an entry radius \(R_0\) inside the radial plateau of a wider outgoing tail localization, and put

$$
T=\frac c{R_0},\qquad c=\sqrt{\frac2{3\mu}}.
$$

The complete one-way tail has a positive entry observation \(E_{\mathrm{ent}}\), positive integrated physical side currents \(J_{\mathrm{in}}\) and \(J_{\mathrm{out}}\), and interior mass \(M_C\). Every side face of the tested aperture is included. For the actual minimal-domain class

$$
\psi\in D(P_{\min}),\qquad \mathcal Y_h(\psi)<\infty,
\tag{1}
$$

the new estimate is

$$
\boxed{
\frac{M_C}{T}+J_{\mathrm{out}}
\le C\bigl(E_{\mathrm{ent}}+J_{\mathrm{in}}\bigr)
+\frac{CT}{h^2}\mathcal F_h(\psi)^2
+ChT^2\|\psi\|^2,
}
\tag{2}
$$

where

$$
\mathcal F_h(\psi)
=\|P_{\min}\psi\|
+h^2R_0^{-2}\|\psi\|
+O_N(h^N)\|\psi\|.
\tag{3}
$$

A stronger flux comparison is

$$
\boxed{
\left|\sqrt{J_{\mathrm{out}}}
-\sqrt{E_{\mathrm{ent}}+J_{\mathrm{in}}}\right|
\le C\left(
\frac{\sqrt T}{h}\mathcal F_h(\psi)
+\sqrt h\,T\|\psi\|
\right).
}
\tag{4}
$$

The absolute weighted side norm from (1) is used to justify the endpoint and integrability. Its size is not placed on the right side of (2). Instead its angular source is resolved into the actual signed side currents before applying Cauchy–Schwarz.

Independent incoming side flux remains in (2)–(4). The entry flux is also an incoming datum for the tail. The statement is a boundary relation and estimate, not solvability of a global exterior scattering problem.

## Wider equation and tested aperture

Use the full polar half-density and one-way construction. With a proper wider cutoff \(B_{\mathrm{wide}}\), write

$$
w(t)=E_hB_{\mathrm{wide}}\mathcal U_{\mathrm{pol}}\psi,
\qquad t=c/r,\qquad 0<t\le T,
$$

$$
(-ih\partial_t+K_t)w=f_{\mathrm{wide}}.
\tag{5}
$$

The transverse Hilbert space contains all forty-four tangential configuration variables, the complete Clifford and physical coefficient fiber, and no oscillator occupation restriction. The generator \(K_t\) is the actual Hermitian one-way generator with its auxiliary extension outside the wider cone. All changes from the original operator remain in the exact source.

The accepted construction and (1) give

$$
\|w\|_{L^2(dt)}\le C\|\psi\|,
\qquad
f_{\mathrm{wide}}\in L^2(dt),
\qquad
t^{-1}w\in L^2(dt).
\tag{6}
$$

The interaction-picture trace at \(t=0\) is zero. In particular \(\|w(t)\|\to0\). The full source norm in (6) may depend on \(h\mathcal Y_h(\psi)\); that fact is used only to establish this domain and endpoint statement.

Choose a smooth proper tangential cutoff \(C_a(t)\), with its symbol and all aperture transitions strictly inside the angular plateau of \(B_{\mathrm{wide}}\), and set

$$
C(t)=C_a(t)^*C_a(t),\qquad
e(t)=\langle w(t),C(t)w(t)\rangle
=\|C_a(t)w(t)\|^2.
\tag{7}
$$

This exact square is useful: the mixed source involves \(C_aw\) and \(C_af_{\mathrm{wide}}\), without requiring pseudolocality of the operator square root of a positive cutoff.

The tested radial entry and interior mass are

$$
E_{\mathrm{ent}}=e(T),\qquad
M_C=\int_0^T e(t)\,dt.
\tag{8}
$$

The finite entry is chosen beyond the onset of the wider radial cutoff. Thus it is a genuine trace in its plateau, rather than a point at which the localization itself forces the trace to vanish.

## Local physical source

The source required in the Green identity is the localized source, not the norm of the complete wider-cutoff commutator:

$$
\boxed{
\|C_af_{\mathrm{wide}}\|_{L^2(dt)}
\le C\mathcal F_h(\psi).
}
\tag{9}
$$

There are three different pieces in its proof.

First, the normalizing map
\(-r^2E_h^{-1}/c\) is bounded from the physical \(L^2(dr)\) source space to \(L^2(dt)\). Thus the localized physical source costs \(C\|P_{\min}\psi\|\). The actual factorization remainder has norm \(Ch^2R_0^{-2}\), giving the second term of (3). The full matrix subprincipal coefficient is already included in that factorization.

Second, angular transitions of \(B_{\mathrm{wide}}\) are separated from the symbol support of \(C_a\). On a shell \(r\asymp R_j\), their commutator has size \(hR_j\), while composition across the separated phase supports gains every prescribed power of \(\varepsilon_j=h/R_j^3\). Therefore

$$
hR_j\varepsilon_j^N
=h^{N+1}R_j^{1-3N}
\tag{10}
$$

is summable for sufficiently large \(N\). The positive elliptic inverse \(E_h^{-1}\) is treated by its proper shell parametrix followed by its bounded weighted remainder. Consequently the separated composition is bounded on ordinary \(L^2\); it does not require an unbounded side norm on its right. This proves the arbitrary-order term in (3).

Third, a tangential test cannot separate radial-momentum transitions by angular support alone. Choose the outgoing radial window around \(\rho=-k\) so that its transitions are separated from both roots. There

$$
|p|=\left|a-\frac\mu2\rho^2\right|\ge cr^4.
\tag{11}
$$

The actual full-matrix elliptic parametrix has leading scale \(r^{-4}\). Composing it with the cutoff commutator \(O(hr)\) gives \(O(h/r^3)P_{\min}\psi\), plus an arbitrarily high-order remainder. This is absorbed in the first term of (3), uniformly for small \(h/R_0^3\). No additional incoming branch is removed by this elliptic step.

The radial onset of \(B_{\mathrm{wide}}\) is placed strictly below the entry radius, with fixed proper padding. It is outside the interval in (5), and its separated residual is included in (3). If an onset or another physical interface is instead placed inside this interval, its source or boundary port must be added explicitly; (9) is not asserted with such a term deleted.

This source argument uses two nested cutoffs before taking norms. Estimating \([P,B_{\mathrm{wide}}]\psi\) first by \(h\mathcal Y_h(\psi)\) would discard the separation in (10) and lose the signed improvement.

## Complete oriented current

Let

$$
\nabla_tC=\partial_tC+\frac ih[K_t,C].
\tag{12}
$$

The scalar principal symbol is the derivative of the actual squared aperture along the complete one-way flow. Since \(t\) increases toward smaller radius, its positive sign corresponds to **physical outgoing side flux**. The negative sign corresponds to physical incoming side flux.

In the normalized tail variables, the transverse semiclassical parameter is

$$
\varepsilon(t)=h/r^3=h t^3/c^3.
$$

The actual side derivative has size \(t^{-1}\). Positive quantization of the complete signed derivative gives

$$
\boxed{
\nabla_tC
=\frac1t\left(J_+(t)^*J_+(t)-J_-(t)^*J_-(t)\right)
+\mathcal E_t,
\qquad
\|\mathcal E_t\|\le Ch t^2.
}
\tag{13}
$$

The operators \(J_+\) and \(J_-\) may be finite columns resolving separate geometric faces. They act on the full section Hilbert space. Equation (13), including the actual stable and unstable faces, is supplied by the oriented-side construction.

There is a positive-current version for any additional smooth aperture face. Decompose the principal signed derivative into its separate face contributions, multiply each by \(t\), and anti-Wick quantize its positive and negative parts in the normalized section charts. Their operator square roots supply extra columns in \(J_+\) and \(J_-\). Convert the **unsplit** smooth derivative before splitting: linearity then gives (13) without differentiating a positive-part function at glancing. This construction includes glancing directions and introduces no inverse glancing-width loss. Invariant averaging preserves positivity and the physical coefficient space.

The error scale is \(\varepsilon(t)/t=O(ht^2)\). It includes the time dependence of the normalized quantization, the full Hermitian Clifford commutator with the scalar aperture, and lower symbol terms. No arbitrary finite-Fock compression or missing cone face is used to make (13) positive.

Define the integrated side currents by

$$
q_\pm(t)=\frac1t\|J_\pm(t)w(t)\|^2,\qquad
J_{\mathrm{out}}=\int_0^Tq_+(t)\,dt,\qquad
J_{\mathrm{in}}=\int_0^Tq_-(t)\,dt.
\tag{14}
$$

Their finiteness follows from (6) and uniform boundedness of the dimensionless face operators. These are positive flux observations, with a coherent-state or equivalent smooth-face interpretation. Identification with a sharply cut geometric section is required only when such a sharper trace is claimed.

## Exact source balance

The full first-order equation gives

$$
e'(t)=q_+(t)-q_-(t)+s(t)+\epsilon(t),
\tag{15}
$$

where, with the inner product linear in its second entry,

$$
s(t)=-\frac2h\operatorname{Im}
\langle C_aw,C_af_{\mathrm{wide}}\rangle,\qquad
\epsilon(t)=\langle w,\mathcal E_tw\rangle.
\tag{16}
$$

Put \(F=\|C_af_{\mathrm{wide}}\|_{L^2(dt)}\). Equations (6), (13), and (16) imply

$$
\left|\int_0^T s\,dt\right|
\le\frac{2F}{h}\sqrt{M_C},
\qquad
\left|\int_0^T t s\,dt\right|
\le\frac{2TF}{h}\sqrt{M_C},
\tag{17}
$$

$$
\left|\int_0^T\epsilon\,dt\right|
\le ChT^2\|\psi\|^2,\qquad
\left|\int_0^Tt\epsilon\,dt\right|
\le ChT^3\|\psi\|^2.
\tag{18}
$$

In (18), the wider mass is bounded by \(\|\psi\|^2\). It need not be absorbed into the smaller observed mass \(M_C\).

The zero endpoint trace gives \(e(0)=0\). Integrating (15) yields the exact unweighted relation

$$
\boxed{
E_{\mathrm{ent}}+J_{\mathrm{in}}
=J_{\mathrm{out}}
+\int_0^T(s+\epsilon)\,dt.
}
\tag{19}
$$

Both incoming terms remain. The source and error in this identity are the displayed actual ones.

Multiplication by the finite-endpoint clock \(t\) gives a second exact relation:

$$
\boxed{
M_C+\int_0^Ttq_+(t)\,dt
=T E_{\mathrm{ent}}+\int_0^Ttq_-(t)\,dt
-\int_0^Tt(s+\epsilon)\,dt.
}
\tag{20}
$$

These identities hold first on compact physical core vectors. The accepted localized weighted-core approximation, the \(H^1\) interaction trace, and (6) pass them to (1). All endpoint and side integrals are integrable before the limit is taken.

## Strong source estimate

Write \(I=E_{\mathrm{ent}}+J_{\mathrm{in}}\). From (17)–(20),

$$
M_C+\int_0^Ttq_+\,dt
\le TI+\frac{2TF}{h}\sqrt{M_C}
+ChT^3\|\psi\|^2.
$$

Young's inequality therefore gives

$$
\frac12M_C+\int_0^Ttq_+\,dt
\le TI+\frac{2T^2}{h^2}F^2
+ChT^3\|\psi\|^2.
\tag{21}
$$

Substitute this mass estimate into (19). A second elementary Young inequality yields

$$
\frac{M_C}{T}+J_{\mathrm{out}}
\le CI+\frac{CT}{h^2}F^2+ChT^2\|\psi\|^2.
\tag{22}
$$

Equation (9) proves (2). In particular, the squared residual term has been derived from the actual clock identity. It is not a replacement of the weak annular bilinear source by assumption.

More precisely, set

$$
\delta_h=\frac{\sqrt T}{h}F+\sqrt h\,T\|\psi\|.
$$

Equations (17), (19), and (21) give

$$
|J_{\mathrm{out}}-I|
\le C\delta_h\sqrt I+C\delta_h^2.
\tag{23}
$$

If \(\sqrt I\le C_0\delta_h\), both square roots in (4) are \(O(\delta_h)\). Otherwise divide their difference by their sum in (23). These two cases prove (4), with (9).

## Source budget and boundary meaning

For fixed \(R_0\), normalized \(\psi_h\), and the original residual budget

$$
\|P_{\min}\psi_h\|=o(h^{4/3}),
$$

the error in (4) is

$$
o(h^{1/3})+O(h^{1/2})
=o(h^{1/3}L),
\qquad L\asymp\log(1/h).
\tag{24}
$$

The factorization term contributes \(O(h\sqrt T\,R_0^{-2})\), which is smaller. Thus the finite-endpoint clock resolves the source-budget loss of the weak annular current on this actual one-way tail.

It does not prove that the incoming flux \(I\) is small. If a preceding finite connection supplies a nonzero entry amplitude, (4) instead forces a nonzero lateral outgoing flux, up to the stated source error. Independent incoming side flux only increases \(I\).

The weighted side domain and the signed flux norm have different weights:

$$
\mathcal Y_h^2\quad\text{corresponds to a quantity of scale}\quad
\int_0^Tt^{-2}\|\Gamma w\|^2\,dt,
$$

whereas the side currents in (14) have scale
\(\int_0^Tt^{-1}\|\Gamma_{\mathrm{face}}w\|^2\,dt\).
They are not identified. The first justifies the domain and the endpoint limit; the second is the oriented observation in the new estimate.

The maps

$$
\psi\longmapsto
\left(
C_a(T)w(T),\,
t^{-1/2}J_-w,\,
t^{-1/2}J_+w,\,
C_af_{\mathrm{wide}}
\right)
$$

therefore give an actual full-fiber boundary relation with the exact balances (19)–(20). The bounded errors in (13) can, if desired, be retained as their positive and negative operator-square-root ports, of total amplitude \(O(\sqrt h\,T\|\psi\|)\). This does not establish surjectivity for arbitrary prescribed incoming data or an exterior return map.

All angular faces, radial-window transitions, entry padding, and actual sources have been accounted for above. Any further cutoff used in an application must add its corresponding boundary column or source. The new conclusion is the strong source budget and signed complete flux estimate, not deletion of lateral input or a global matching lower bound.
