# Spectator annular current balance

Date: 2026-10-20. Batch: 069. Status: a new bounded current balance for the full normal phase annulus, including glancing, every incoming port, and the actual minimal-domain source budget; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the full operator and domain construction in [quantum section](spectator-tetrahedral-quantum-section.md), the [complete incoming flux](spectator-incoming-flux-gain.md), and the [exterior source identity](spectator-exterior-flux-scattering.md). No earlier coefficient certificate is rerun.

## Result

On a compact occupied region, let \(\rho\) be the Euclidean radius in **all** thirty-seven normal canonical pairs. For a finite annulus \(r<\rho<R\), bounded positive inward and outward current observables satisfy

$$
\boxed{
\begin{aligned}
|J_{\mathrm{out}}^\delta(u)-J_{\mathrm{in}}^\delta(u)|
&\le
\frac2h\|P_{\min}u\|\,\|A_hu\|
+\mathcal C_{\mathrm{occ}}(u)\\
&\quad+
2\delta\,\mathcal M_{\mathrm{gl}}^\delta(u)
+C\frac h{r^2}\|u\|^2.
\end{aligned}
}
\tag{1}
$$

An optional selected cutoff adds its explicit collar current. The current observables retain the full Clifford and physical-sector fiber. The incoming side includes the independent outer rest input. No return map, nontrapping assertion, or absence of this input is used.

The glancing estimate has no inverse power of \(\delta\). This follows by converting the **unsplit** current to anti-Wick quantization, then splitting it by positivity and linearity. It is a bounded-current statement; it does not identify arbitrarily narrow glancing pieces with uniformly normalized geometric section traces.

## Actual phase annulus

Write the real symmetric full operator as

$$
P_h=\operatorname{Op}_h^w(p)+hF(q)-\lambda,
\qquad F(q)=F(q)^*,\quad \lambda\in\mathbb R,
\tag{2}
$$

where \(p\) has constant quadratic kinetic part and the actual quartic potential, and \(F\) is the actual linear Clifford matrix potential. Use the canonical splitting

$$
z=(s,p_s,a,p_a)\in\mathbb R^{16},\qquad
y=(c,p_c,b,p_b)\in\mathbb R^{74},\qquad
\rho=|y|.
\tag{3}
$$

No complementary spin-three or perpendicular direction is removed. The normal zero section is invariant, so on a compact occupied set and \(\rho\le2R_0\),

$$
|H_py|\le C_{R_0}\rho,\qquad
v:=H_p\log\rho
=\frac{y\cdot H_py}{\rho^2},
\qquad |v|\le C_{R_0}.
\tag{4}
$$

This uses the actual vector field, including nonlinear normal feedback. Only finite \(R_0\) is needed. Constants may depend on \(R_0\); no uniform passage to an infinite outer radius is inferred.

Choose \(0\le\eta(z)\le1\), compactly supported in the occupied phase variables and invariant under the physical compact group. Let \(\chi\) be smooth and nondecreasing, with \(\chi=0\) on \((-\infty,1]\) and \(\chi=1\) on \([2,\infty)\). Suppose

$$
4r\le R\le R_0,\qquad h/r^2\ll1.
$$

Set

$$
\chi_{r,R}(\rho)=\chi(\rho/r)-\chi(\rho/R),\qquad
a(z,y)=\eta(z)\chi_{r,R}(\rho),\qquad
A_h=\operatorname{Op}_h^w(a).
\tag{5}
$$

Thus \(a=1\) on the intended annular interior where \(\eta=1\), with finite transition layers at both radial boundaries. Put

$$
k_b(\rho)=\frac{\rho}{b}\chi'(\rho/b)\ge0,\qquad b=r,R.
$$

The outward annular speeds are

$$
v_r=-v,\qquad v_R=v.
\tag{6}
$$

The first is positive for motion from the annulus into the inner tube; the second is positive for motion toward the outer exterior. Define the signed radial currents

$$
j_b=\eta k_bv_b,\qquad
c_{\mathrm{occ}}=\chi_{r,R}H_p\eta.
$$

There is an exact scalar identity

$$
H_pa=-(j_r+j_R)+c_{\mathrm{occ}}.
\tag{7}
$$

The term \(c_{\mathrm{occ}}\) is retained. If \(\eta\) is invariant for the uncoupled occupied Hamiltonian, the actual normal coupling gives \(H_p\eta=O(\rho^2)\), but this does not make its entire collar contribution negligible without an observation of that collar.

## Uniform bounded commutator

The scalar Weyl commutator truncates because \(p\) is polynomial of degree four. Its leading term is \(\operatorname{Op}_h^w(H_pa)\), and the remaining scalar term has norm at most \(Ch^2/r^3\) on these compact annular charts. The constant kinetic part has no higher remainder. The linear Clifford potential contributes at most \(Ch/r\) after division by \(h\).

The exact matrix potential is retained in this remainder estimate; no scalar Clifford polarization is imposed. The coarse \(h^2/r^3\) bound suffices, so no additional normal-parity refinement is required.

Let \(\operatorname{AW}_h\) denote standard coherent-state anti-Wick quantization on the full forty-five configuration variables, tensored with the identity on the full fiber. Its two properties used below are

$$
b\ge0\Longrightarrow\operatorname{AW}_h(b)\ge0,\qquad
\|\operatorname{AW}_h(b)\|\le\|b\|_\infty.
\tag{8}
$$

The **unsplit** symbol \(H_pa\) has uniform derivatives after scaling the inner normal collar by \(r\), the outer collar by \(R\), and keeping the occupied chart fixed. Hence

$$
\left\|
\operatorname{Op}_h^w(H_pa)-\operatorname{AW}_h(H_pa)
\right\|
\le C h/r^2.
$$

Consequently, for a bounded self-adjoint remainder \(\mathcal E_h\),

$$
\boxed{
\frac ih[P_h,A_h]
=-\operatorname{AW}_h(j_r+j_R)
+\operatorname{AW}_h(c_{\mathrm{occ}})
+\mathcal E_h,
\qquad
\|\mathcal E_h\|\le C\theta,\quad \theta=h/r^2.
}
\tag{9}
$$

Here \(h/r\) and \(h^2/r^3\) are dominated by \(h/r^2\) in the stated mesoscopic regime, after a fixed choice of units and \(R_0\). The estimate is uniform for \(R\le R_0\), even when \(R/r\) grows.

All scalar cutoffs and the coherent-state metric can be chosen equivariantly. Thus these operators preserve the actual physical sector; positivity restricts to its inherited trace image without selecting a Clifford seed.

## Positive port and glancing

Choose a smooth even function \(\tau_\delta(t)\), equal to zero for \(|t|\le\delta\) and to one for \(|t|\ge2\delta\), with \(0\le\tau_\delta\le1\). At each boundary define

$$
\begin{aligned}
w_{b,\mathrm{out}}^\delta
&=\eta k_b\,\tau_\delta(v_b)\,(v_b)_+,\\
w_{b,\mathrm{in}}^\delta
&=\eta k_b\,\tau_\delta(v_b)\,(-v_b)_+,\\
g_b^\delta
&=\eta k_b\bigl(1-\tau_\delta(v_b)\bigr)v_b.
\end{aligned}
\tag{10}
$$

Then, exactly as bounded scalar symbols,

$$
j_b=w_{b,\mathrm{out}}^\delta
-w_{b,\mathrm{in}}^\delta+g_b^\delta,
\qquad
|g_b^\delta|
\le2\delta\,\eta k_b\,1_{\{|v_b|\le2\delta\}}.
\tag{11}
$$

The four transverse currents are

$$
J_{b,\mathrm{out/in}}^\delta(u)
=
\left\langle u,
\operatorname{AW}_h(w_{b,\mathrm{out/in}}^\delta)u
\right\rangle
\ge0.
\tag{12}
$$

Let \(J_{\mathrm{out/in}}^\delta\) be their sums over \(b=r,R\), and define

$$
\mathcal M_{\mathrm{gl}}^\delta(u)
=
\left\langle u,
\operatorname{AW}_h\left(
\sum_{b=r,R}\eta k_b\,1_{\{|v_b|\le2\delta\}}
\right)u
\right\rangle.
\tag{13}
$$

Anti-Wick quantization is defined for these bounded measurable symbols, so smoothness of the indicator is unnecessary. Positivity and (11) give

$$
\left|
\sum_{b=r,R}
\langle u,\operatorname{AW}_h(g_b^\delta)u\rangle
\right|
\le2\delta\,\mathcal M_{\mathrm{gl}}^\delta(u).
\tag{14}
$$

There is no \(\delta^{-1}\) loss in (14) or (9). No symbolic expansion is applied separately to the sharply varying factors in (10). Linearity reconstructs the unsplit current before the only Weyl-to-anti-Wick estimate.

For a fixed transverse speed margin, these observables can be related to the usual integrated section flux by a local flow-box construction. Such an identification at an \(h\)-dependent shrinking speed margin requires its own uniform flow-box estimate. Equations (9)–(14) do not assume one.

## Minimal-domain Green identity

The symbol \(a\) is compact in the full phase space. At fixed \(h\), \(A_h\) maps \(L^2\) into Schwartz functions and \(P_hA_h\) is bounded. Equivariant Schwartz functions belong to the actual minimal domain by radial graph approximation with the polynomial coefficients. On the physical core, and then on \(D(P_{\min})\),

$$
\begin{aligned}
\mathfrak C_A(u,v)
&:=
\frac ih\bigl(
\langle P_{\min}u,A_hv\rangle
-\langle A_hu,P_{\min}v\rangle
\bigr)\\
&=
\left\langle u,\frac ih[P_h,A_h]v\right\rangle.
\end{aligned}
\tag{15}
$$

In particular,

$$
|\mathfrak C_A(u,u)|
\le\frac2h\|P_{\min}u\|\,\|A_hu\|.
\tag{16}
$$

This is an identity for every actual minimal-domain vector. It does not prescribe a raw boundary trace or a condition at the outer radius.

Set

$$
\mathcal C_{\mathrm{occ}}(u)
=
\langle u,\operatorname{AW}_h(|c_{\mathrm{occ}}|)u\rangle.
$$

Combining (9), (11), and (15) gives the signed equality

$$
\begin{aligned}
J_{\mathrm{out}}^\delta(u)-J_{\mathrm{in}}^\delta(u)
&=
-\mathfrak C_A(u,u)
+\langle u,\operatorname{AW}_h(c_{\mathrm{occ}})u\rangle\\
&\quad
-\sum_b\langle u,\operatorname{AW}_h(g_b^\delta)u\rangle
+\langle u,\mathcal E_hu\rangle.
\end{aligned}
\tag{17}
$$

Taking absolute values proves (1).

If an additional selected cutoff \(\sigma\) is introduced, replace \(\eta\) by \(\eta\sigma\). Its contribution

$$
c_{\mathrm{sel}}=\chi_{r,R}\eta\,H_p\sigma
\tag{18}
$$

remains an explicit signed collar current, with positive observation \(\mathcal C_{\mathrm{sel}}(u)=\langle u,\operatorname{AW}_h(|c_{\mathrm{sel}}|)u\rangle\). The \(O(\theta)\) remainder continues to hold when this cutoff has the same uniform mesoscopic symbol bounds. For a finer cutoff without those bounds, keep its operator commutator exactly as an additional source; do not apply the \(O(\theta)\) assertion to it.

## Boundary relation without a return map

The bounded-current identity can be polarized and made exactly conservative by retaining its displayed error ports. Take square roots of the positive operators in (12), of
\(\operatorname{AW}_h((g_b^\delta)_\pm)\),
of \(\operatorname{AW}_h((c_{\mathrm{occ}})_\pm)\),
and of the spectral positive and negative parts of \(\mathcal E_h\).

Place outward radial current, positive glancing current, negative occupied current, and the negative error part in a direct-sum operator \(\mathcal T_{\mathrm{out}}\). Place the opposite signs in \(\mathcal T_{\mathrm{in}}\). Equation (9) then gives the exact polarized identity

$$
\boxed{
\langle\mathcal T_{\mathrm{out}}u,\mathcal T_{\mathrm{out}}v\rangle
-
\langle\mathcal T_{\mathrm{in}}u,\mathcal T_{\mathrm{in}}v\rangle
=-\mathfrak C_A(u,v).
}
\tag{19}
$$

The artificial error ports have norm at most \(C\sqrt\theta\,\|u\|\). They are identified as quantization errors, not physical absorption.

Thus the graph data

$$
\bigl(
\mathcal T_{\mathrm{in}}u,\,
\mathcal T_{\mathrm{out}}u,\,
P_{\min}u,\,
A_hu
\bigr),
\qquad u\in D(P_{\min}),
\tag{20}
$$

form a linear current relation satisfying an exact Green balance. Homogeneous data are isotropic for its incoming-minus-outgoing form. This statement allows trapped interior solutions and does not require a finite flight time. It neither proves solvability for arbitrary proposed incoming data nor identifies the relation with a global Poisson or scattering map.

## Budget and retained input

At \(r=\epsilon h^{1/6}\), choosing \(\delta=\theta=h/r^2\) in the **bounded-current** identity gives

$$
\theta=\epsilon^{-2}h^{2/3},
\qquad
\text{glancing plus quantum current error}\le C\theta\|u\|^2.
\tag{21}
$$

Its amplitude scale is \(\sqrt\theta=\epsilon^{-1}h^{1/3}\). This choice does not claim that a geometric trace chart remains uniform at speed margin \(\delta=\theta\).

For example, inner outward annular flux, which feeds the inner tube, obeys

$$
\begin{aligned}
J_{r,\mathrm{out}}^\delta(u)
&\le
J_{r,\mathrm{in}}^\delta(u)
+J_{R,\mathrm{in}}^\delta(u)
+\frac2h\|P_{\min}u\|\,\|A_hu\|\\
&\quad+
\mathcal C_{\mathrm{occ}}(u)
+\mathcal C_{\mathrm{sel}}(u)
+C\theta\|u\|^2.
\end{aligned}
\tag{22}
$$

The outer incoming term is the actual independent rest input. Dropping the nonnegative outer outgoing term does not remove it.

Put \(L=\log(K_0^2r^2/h)\), with \(K_0\) fixed. To obtain an \(o(h^{1/3}L)\) bound on the square root of the left side, a sufficient **additional** observation budget is

$$
\boxed{
J_{r,\mathrm{in}}^\delta
+J_{R,\mathrm{in}}^\delta
+\mathcal C_{\mathrm{occ}}
+\mathcal C_{\mathrm{sel}}
+h^{-1}\|P_{\min}u\|\,\|A_hu\|
=o(h^{2/3}L^2),
}
\tag{23}
$$

for bounded \(\|u\|\). The \(O(\theta)\) term then fits because \(L\to\infty\).

The residual hypothesis \(\|P_{\min}u\|=o(h^{4/3})\), with only \(\|A_hu\|=O(1)\), gives merely \(o(h^{1/3})\) for its contribution to the current. It does **not** imply (23). The source in this global annular Green identity is bilinear; it cannot be replaced by \(h^{-2}\|P_{\min}u\|^2\) without a separate propagation or residence-time estimate.

The finite covered-flight Poisson estimate supplies such stronger source control on its own covered region. It does not automatically extend across a trapped annulus. Equation (17) is the complete weak balance that remains valid there, with glancing, occupied and selected collars, and independent rest input all explicit.
