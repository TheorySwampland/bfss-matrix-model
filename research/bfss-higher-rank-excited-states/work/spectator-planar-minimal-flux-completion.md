# Spectator planar minimal flux completion

Date: 2026-10-22. Batch: 076. Status: a closed incoming-flux completion of the actual minimal graph domain, with zero endpoint defect and the original strong source budget; new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the accepted [signed side estimate](spectator-planar-signed-side-flux.md), [oriented quantum current](spectator-planar-oriented-side-flux.md), and [connection-fed observation](spectator-planar-forced-lateral-flux.md), together with the new [incoming-flux exhaustion](spectator-planar-incoming-flux-exhaustion.md). No old coefficient, trajectory, or propagation calculation is repeated.

## Result

Fix the full planar block, its proper padding, a sufficiently large entry radius \(R_0\), and

$$
T=\frac c{R_0},\qquad c=\sqrt{\frac2{3\mu}},\qquad
P_{\min}=(P_h-\zeta h^{4/3})_{\min},
\qquad \zeta\in\mathbb R.
\tag{1}
$$

All forty-five configuration variables, all forty-four tangential variables of the one-way description, and the full inherited Clifford coefficient space remain present. Constants may depend on the fixed geometry and on a fixed bound for \(\zeta\).

There is a canonical closed incoming observation on the actual minimal graph Hilbert space. Denote its domain by \(\mathcal D_{\mathrm{in},\min}\). For

$$
u\in\mathcal D_{\mathrm{in},\min},
\tag{2}
$$

the actual incoming and outgoing side currents are finite, the planar endpoint defect is zero, and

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
\right)
+O_N(h^N)\|u\|.
}
\tag{3}
$$

Equivalently, the left side is
\(\bigl|\|\mathcal C_{\mathrm{out}}u\|-\|(\mathcal A_{\mathrm{ent}}u,\mathcal C_{\mathrm{in}}u)\|\bigr|\).
No finiteness assumption on the older inverse-clock side norm \(\mathcal Y_h\) occurs in (2).

The new domain has a precise exhaustion criterion:

$$
\boxed{
\begin{aligned}
u\in\mathcal D_{\mathrm{in},\min}
\quad\Longleftrightarrow\quad&
u_n\in\mathscr C,\qquad
u_n\longrightarrow u\ \text{in }D(P_{\min}),\\
&\sup_nJ_{\mathrm{in}}(u_n)<\infty
\quad\text{for some sequence }u_n.
\end{aligned}
}
\tag{4}
$$

The convergence in (4) is the actual operator graph convergence. The core \(\mathscr C\) is the physical compact smooth core defining \(P_{\min}\).

This is a new domain criterion, not a proof that every minimal-domain vector satisfies it. In particular, the equality

$$
\mathcal D_{\mathrm{in},\min}
\stackrel{?}{=}
D(P_{\min})\cap\{J_{\mathrm{in}}<\infty\}
\tag{5}
$$

is not established. The right side uses the raw maximal incoming observation. The distinction in (5) is the remaining graph-density question, stated without a hidden weighted-core assumption.

## Actual observation map

For fixed \(h>0\), equip the genuine minimal domain with the Hilbert norm

$$
\|u\|_{\mathcal G_h}^2
=\|u\|^2+h^{-2}\|P_{\min}u\|^2.
\tag{6}
$$

This is an equivalent norm on the usual operator graph domain; it does not change the operator or its domain.

The wider one-way normalization supplies a bounded map

$$
\mathcal W_h:L^2_{\mathrm{phys}}\longrightarrow
L^2((0,T),dt;\mathscr H_\perp),\qquad
w=\mathcal W_hu,\qquad
\|\mathcal W_hu\|\le C\|u\|.
\tag{7}
$$

It is the proper full-operator map \(E_hB_{\mathrm{wide}}\mathcal U_{\mathrm{pol}}\), with its actual inherited flux metric. The space \(\mathscr H_\perp\) contains the complete transverse coefficient space. Equation (7) is an ordinary bounded-operator statement and does not require \(\mathcal Y_h(u)<\infty\). A global \(L^2\) equation for the entire wider source is not asserted here.

Using the genuine positive face operators of the oriented-side construction, define on the compact core

$$
\begin{aligned}
\mathcal C_{\mathrm{in}}u(t)
&=t^{-1/2}J_{\mathrm{in}}(t)\mathcal W_hu(t),\\
\mathcal C_{\mathrm{out}}u(t)
&=t^{-1/2}J_{\mathrm{out}}(t)\mathcal W_hu(t).
\end{aligned}
\tag{8}
$$

Their target spaces are the actual finite-column \(L^2(dt)\) face spaces. They include all stable and unstable faces of the fixed block. Extra genuine faces must still be added as their own columns.

For every \(\delta>0\), their restrictions to \(\delta<t<T\) are bounded maps from ordinary physical \(L^2\). This follows from (7), boundedness of the dimensionless \(J_i(t)\), and \(t^{-1/2}\le\delta^{-1/2}\). Consequently the raw maximal incoming realization has the unambiguous domain

$$
\mathcal D_{\mathrm{in},\max}^{\,\mathcal G}
=\left\{
u\in D(P_{\min}):
t^{-1/2}J_{\mathrm{in}}(t)\mathcal W_hu
\in L^2(dt)
\right\}.
\tag{9}
$$

The finite entry trace \(\mathcal A_{\mathrm{ent}}u\) is bounded in \(\mathcal G_h\). At this fixed finite section, the properly localized first-order equation has an \(L^2\) physical source and gives the usual local \(H^1\) trace estimate. Its proof uses a finite radial neighborhood, not an endpoint trace at \(t=0\).

The tested source is likewise a bounded graph map:

$$
\mathcal S_hu=C_a f_{\mathrm{wide}},\qquad
\|\mathcal S_hu\|_{L^2(dt)}
\le
C\bigl(\|P_{\min}u\|+h^2R_0^{-2}\|u\|\bigr)
+O_N(h^N)\|u\|.
\tag{10}
$$

The nested angular support, elliptic treatment of radial-momentum transitions, and onset below the entry section are exactly those of the accepted source estimate. In particular, (10) is a bound for the tested source and does not insert the norm of the full wide-cutoff commutator.

## Closed incoming domain

Regard \(\mathcal C_{\mathrm{in}}\), initially defined on \(\mathscr C\), as an operator from \(\mathcal G_h\) to its face Hilbert space. It is closable. Indeed, if

$$
u_n\longrightarrow0\quad\text{in }\mathcal G_h,\qquad
\mathcal C_{\mathrm{in}}u_n\longrightarrow g
\quad\text{in the face space},
$$

then restriction to every interval \((\delta,T)\), where (8) is \(L^2\)-bounded, gives \(g=0\). Let

$$
\overline{\mathcal C_{\mathrm{in}}}^{\,\mathcal G_h}
\quad\text{have domain}\quad
\mathcal D_{\mathrm{in},\min}.
\tag{11}
$$

The closed operator in (11) agrees with the raw expression (8) wherever it is defined. Thus

$$
\mathcal D_{\mathrm{in},\min}
\subset\mathcal D_{\mathrm{in},\max}^{\,\mathcal G},
\qquad
\left\|
\overline{\mathcal C_{\mathrm{in}}}^{\,\mathcal G_h}u
\right\|^2
=J_{\mathrm{in}}(u).
\tag{12}
$$

There is no added boundary value or altered definition of \(P_{\min}\) in this construction. It is the closure of an additional observation operator on an already fixed graph Hilbert space.

To prove the nontrivial direction of (4), suppose a core sequence converges in \(\mathcal G_h\) and its incoming norms stay bounded. A subsequence of \(\mathcal C_{\mathrm{in}}u_n\) converges weakly in the face space. Its weak limit must be the raw incoming observation of \(u\), because all finite-\(\delta\) restrictions converge strongly. Mazur's lemma gives finite convex combinations of sequence tails whose incoming observations converge strongly to that limit. The same convex combinations still converge to \(u\) in \(\mathcal G_h\), and remain in the linear physical core. They are therefore a graph-closure sequence for (11). The reverse implication is immediate from the definition of an operator closure.

Equivalently, the lower semicontinuous relaxation

$$
\mathfrak j_{\mathrm{in}}^{\,\min}(u)
=
\inf_{\substack{
u_n\in\mathscr C\\
u_n\to u\ {\rm in}\ \mathcal G_h
}}
\liminf_{n\to\infty}
\|\mathcal C_{\mathrm{in}}u_n\|^2
\tag{13}
$$

has finite domain exactly \(\mathcal D_{\mathrm{in},\min}\), and there it equals the raw \(J_{\mathrm{in}}(u)\). Outside that domain it is \(+\infty\). Thus (4) may be checked by a bounded exhaustion; strong convergence of the incoming currents need not be supplied in advance.

## Outgoing completion and endpoint

For a compact core vector the endpoint trace vanishes, and the accepted finite-clock estimate gives

$$
\|\mathcal C_{\mathrm{out}}v\|
\le
C\left(
\|v\|_{\mathcal G_h}
+\|\mathcal C_{\mathrm{in}}v\|
\right),
\qquad v\in\mathscr C.
\tag{14}
$$

Apply (14) to differences of core vectors. It follows that the outgoing observation extends continuously to \(\mathcal D_{\mathrm{in},\min}\), equipped with the norm

$$
\|u\|_{\mathcal G_h,\mathrm{in}}^2
=\|u\|_{\mathcal G_h}^2+
\|\mathcal C_{\mathrm{in}}u\|^2.
\tag{15}
$$

The extension agrees with the raw outgoing expression by the same finite-\(\delta\) argument used above. In particular, a core approximation in (15) gives strong convergence of both full incoming and full outgoing currents. Neither current can lose an unobserved norm into \(t=0\) in this completion.

The new exhaustion theorem applies more broadly to actual maximal-domain vectors with finite raw incoming current. It gives

$$
\begin{aligned}
e_\infty(u)&=\lim_{\delta\downarrow0}
\|C_a(\delta)\mathcal W_hu(\delta)\|^2\ge0,\\
E_{\mathrm{ent}}+J_{\mathrm{in}}
&=e_\infty+J_{\mathrm{out}}
+\int_0^T(s+\epsilon)\,dt.
\end{aligned}
\tag{16}
$$

This is a positive endpoint energy form. An unrenormalized strong transverse vector limit is not part of (16).

For \(u\in\mathcal D_{\mathrm{in},\min}\), take the core approximation in (15). The finite entry trace, both currents, the tested source, and the bounded wider mass all converge in the norms needed by the identity. The error integral is a bounded quadratic form by
\(\|\mathcal E_t\|\le Cht^2\).
Passing the compact-core identity to the limit therefore yields

$$
\boxed{e_\infty(u)=0,\qquad
u\in\mathcal D_{\mathrm{in},\min}.}
\tag{17}
$$

This argument retains the endpoint. It does not silently discard a boundary term from a merely weak limit of outgoing currents.

The same strong passage proves the unweighted and time-weighted balances and (3). The factorization term in (10) contributes \(O(h\sqrt T\,R_0^{-2}\|u\|)\), which is absorbed into the displayed \(O(\sqrt h\,T\|u\|)\) term for fixed geometry and small \(h\).

## Source consequence

For normalized data in this closed incoming class with the original residual budget,

$$
\|u_h\|=1,\qquad
\|P_{\min}u_h\|=o(h^{4/3}),
\qquad u_h\in\mathcal D_{\mathrm{in},\min},
\tag{18}
$$

the amplitude error in (3) is

$$
o(h^{1/3})+O(h^{1/2})
=o(h^{1/3}L),\qquad L\asymp\log(1/h).
\tag{19}
$$

The complete finite connection from the accepted exterior launch cap can therefore be composed with (3), exactly as in the connection-fed estimate:

$$
\boxed{
\sqrt{J_{\mathrm{out}}(u)}
\ge
c_{\mathrm{launch}}
\|a_{\mathrm{launch},h}(u)\|
-\frac Ch\|P_{\min}u\|
-C\sqrt h\,\|u\|
-O_N(h^N)\|u\|.
}
\tag{20}
$$

Independent incoming side data remain present in (3); their nonnegative contribution can be discarded only when taking the lower bound (20). The finite bridge must be completely covered. An additional nontransported interface still contributes its real source or boundary trace.

Equation (20) now has an explicit sufficient domain condition expressed entirely through the actual graph core and the ordinary incoming flux. No numerical value or finiteness of the old weighted side norm is used in its proof.

## Inverse-clock completion

The new [inverse-clock estimate](spectator-planar-inverse-clock-flux.md) supplies a second sufficient exhaustion. Let \(\mathcal D_{+,\min}^{(-1)}\) be the compact-core completion in the actual graph norm together with the weighted outgoing observation \(t^{-1}J_{\mathrm{out}}\mathcal W_hu\). Its estimate controls \(t^{-1}J_{\mathrm{in}}\mathcal W_hu\) on differences of core vectors. Since

$$
\|t^{-1/2}J_{\mathrm{in}}\mathcal W_hv\|^2
\le T\|t^{-1}J_{\mathrm{in}}\mathcal W_hv\|^2,
$$

the same approximating sequence is Cauchy in (15). Consequently

$$
\boxed{
\mathcal D_{+,\min}^{(-1)}
\subset\mathcal D_{\mathrm{in},\min}.
}
\tag{21}
$$

Thus (3) and (20) also hold on that weighted outgoing completion. It gives the stronger observed endpoint
\(\|C_a(t)\mathcal W_hu(t)\|^2=o(t)\)
and controls the covered inverse-clock incoming moment. The outgoing inverse-clock moment remains an input; an ordinary outgoing flux bound does not supply it.

## Remaining domain question

For a vector in the larger raw class (9), the exhaustion theorem gives the strong comparison with
\(\sqrt{J_{\mathrm{out}}+e_\infty}\).
An ordinary graph approximation to that vector need not have bounded incoming observations. The definition of the actual minimal operator alone therefore does not justify inserting that vector into (17).

To extend (20) to every actual minimal-domain vector with finite raw incoming current, it would suffice to prove the one-sided approximation property in (4), or another actual argument forcing \(e_\infty=0\) on the raw class. A radial-point estimate or a fully patched exterior geometry could provide such an argument; neither is imported here.

The older finite-\(\mathcal Y_h\) theorem is another sufficient route to a zero endpoint. No strict inclusion between that hypothesis and the new closed incoming class is asserted without a compatible core approximation.

Finally, the outgoing current in (20) records departure from this planar block. The new [actual side-return geometry](spectator-planar-side-return.md) proves that a family of outgoing side points returns through the same radial level with inward velocity, with persistence on a relatively open regular full constrained side. Thus this outgoing observation cannot be assigned an absorbing exterior meaning. The complete post-exit motion is not classified, and quantum reinjection into the occupied tube is not established.

The closed flux completion supplies neither a complete exterior return map nor a lower singular-value bound for the global matching operator. It isolates a legitimate, source-preserving zero-endpoint class while leaving the precise full-domain and exterior-return obligations visible.
