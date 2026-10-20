# Binary physical filter bridge

Date: 2026-10-20. Batch: 069. Status: a local two-power estimate for the difference between nested fifth- and ninth-order actual reconstructions, after a physical observation filter. The estimate retains the original fifth-order preparation. Its proof uses the exact drift–Kato cancellation and the first matrix functional-calculus coefficients, including their Weyl terms. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was reread in full; no earlier coefficient certificate was rerun.

## Result

Use the nested actual construction of [finite-order source recursion](binary-finite-order-source-recursion.md), with the same original captured seed \(f_5\), the same first five filtered inclusions and reductions, and the same physical localization. At the original fixed regular binary interface put

$$
d_0=J_0^{(5)}(0)f_5,\qquad
d_9=J_0^{(9)}(0)f_5.
\tag{1}
$$

These columns are not normalized separately. One may divide every column and outgoing coefficient below by the same old normalization \(\|d_0\|\). The exact degree consistency gives

$$
d_9-d_0=\sum_{m=6}^{9}Y_{0,m}(0)f_5
+O(h^L)
\tag{2}
$$

for any prescribed finite \(L\), where the last term is the common physical collar realization. Each summand is \(O(h^m)\) on the original fixed interface.

Let \(E_*\) be the physical target energy and choose a fixed real smooth observation function \(\zeta\), equal to one near \(E_*\), with support satisfying the local separation in (10) below. This function can be chosen inside the plateau of the global energy filter already used for the weighted completed error. Then

$$
\boxed{
\|\zeta(H_{\mathrm{phys}})(d_9-d_0)\|
+\|\rho\,\zeta(H_{\mathrm{phys}})(d_9-d_0)\|
\le Ch^8,
\qquad \rho=\langle x\rangle .
}
\tag{3}
$$

The original source, phase, compact envelope, cap and fixed speed are unchanged. The estimate is local in the initial phase neighborhood and uses one fixed physical energy window. It does not identify a moving-box cutoff with a global physical spectral cutoff or assert that their product vanishes exactly.

## Exact drift identity

Work first in the physical moving-box coordinates of [Hamiltonian intertwining](binary-hamiltonian-intertwining.md#transport-the-projection), after the exact scalar boost, translation, half-density and gauge reconstruction, but before Kato conjugation. Write \(w=vn\), \(p=-ih\partial_z\), and let \(I_t\) be the normalized covariant outer-fast inclusion. On the common inner plateau,

$$
\dot I_t=w\cdot\partial_y I_t,\qquad
P_t=I_tI_t^*,\qquad
G_tI_t=\dot I_t,\qquad
[G_t,P_t]=\dot P_t .
\tag{4}
$$

The generator used by the actual filtered/Sylvester construction is

$$
M(t)=H^v(t)-ihG_t .
$$

The static physical Hamiltonian, conjugated by the same boost and translation at the fixed time, is

$$
A(t)=H^v(t)+w\cdot p+\tfrac12|w|^2
=M(t)+B(t)+c,
\qquad B=w\cdot p+ihG_t,\quad c=\tfrac12|w|^2 .
\tag{5}
$$

The differential action of \(p\) on the inclusion is retained:

$$
(w\cdot p)I_t=I_t(w\cdot p)-ih\dot I_t.
$$

Consequently

$$
\boxed{
BI_t=I_t(w\cdot p),\qquad
[B,P_t]=0,\qquad
I_t^*BI_t=w\cdot p .
}
\tag{6}
$$

For example, the middle identity is also the exact cancellation
\([w\cdot p,P_t]=-ih\dot P_t\) and
\([ihG_t,P_t]=ih\dot P_t\). An external cutoff whose derivative does not vanish is in a separated collar; its contribution is retained in the \(O(h^L)\) term of (2), with the same finite graph bounds.

Choose a smooth local fiber unitary \(U_t\) whose retained column is \(I_t\). It acts by multiplication in the slow position variables and by an actual unitary in the fast fiber; it need not be constant in position or in \(h\). Thus \(U_t^*P_tU_t=P_*\) is a constant block projection. The exact conjugation of \(w\cdot p\) contains \(-ihU_t^*(w\cdot\partial_y U_t)\). This connection is included in \(U_t^*BU_t\); (6), rather than an omission of that connection, makes this operator block diagonal. Its retained block is exactly \(w\cdot p\). No momentum derivative of \(U_t\) occurs because this is a position-dependent fiber trivialization. The derivatives of the original band projection are thereby included in the conjugated Hamiltonian coefficients.

In this frame the established block estimate gives

$$
M_{PP}=K+E,\qquad
A_{PP}=K+w\cdot p+c+E,\qquad
E=O(h^2),\qquad
[K,w\cdot p]=0.
\tag{7}
$$

For the last commutator and the joint calculus below, use the full product realization \(K=A_h+p^2/2\) on the captured common interior. The neighboring-box and resolvent locality of [Sylvester locality](binary-sylvester-locality.md#physical-localization) replaces the local Dirichlet realization by this one with \(O(h^L)\) error in every required finite graph. Then the commutator is exact because the exact child operator does not depend on the outer coordinate. No momentum commutator across a Dirichlet boundary is asserted. The mixed blocks of \(A\) and \(M\) are identical before this harmless common-interior replacement.

## Local energy separation

Use the finite-source symbol calculus of [fifth-order interface comparison](binary-fifth-order-comparison.md#local-interface), with its order increased only by a fixed amount. The actual Taylor remainders and finite-source resolvent parametrices are those of [higher-pair local comparison](higher-pair-local-comparison.md#interior-reconstruction). At every fixed order the output lies in a finite oscillator enlargement and the normalized remainder is bounded in the required packet graphs.

In the adapted frame let \(e_a(x,\xi)\) denote retained principal energies of \(M\), and \(e_\mu(x,\xi)\) its outer-excited principal energies. The principal symbol of \(A\) is obtained by adding the same scalar

$$
b(\xi)=w\cdot\xi+c
\tag{8}
$$

to every band. The outer gap on the original low-energy class is fixed. Let \(q_0=1-\ell_0\) be the actual high-output multiplier in the first row of the reduction. The condition needed below, on the fixed packet phase neighborhood and every finite label reached by the required jets, is

$$
\begin{aligned}
\zeta(e_\mu+b)&=0,\\
\zeta(e_a+b)\,q_0(e_a)&=0,
\end{aligned}
\tag{9}
$$

with open margins. High retained child levels are allowed in \(q_0(M)\); the second condition includes them.

Here is a sufficient choice which does not enlarge a child ceiling. Let \(e_*\) be the original moving-frame principal energy and \(b_*\) the value of (8) at the original packet center, so \(E_*=e_*+b_*\). Take a fixed \(\gamma>0\) such that

$$
\begin{gathered}
[e_*-3\gamma,e_*+3\gamma]\subset\{\ell_0=1\},\\
\inf_{\mu,\Gamma}(e_\mu-e_*)>4\gamma,\qquad
|b-b_*|<\gamma\quad\hbox{on }\Gamma,\\
\operatorname{supp}\zeta\subset(E_*-\gamma,E_*+\gamma).
\end{gathered}
\tag{10}
$$

If \(\zeta(e_j+b)\ne0\), then \(|e_j-e_*|<2\gamma\). This proves (9) for every reached label at once. The original strict moving-energy plateau and outer gap supply the first two margins. A sufficiently small fixed phase neighborhood of the same packet supplies the third. For the fixed-profile localized packet, inserting a cutoff equal to one on that neighborhood changes the vector and every prescribed finite jet only by \(O(h^L)\); no envelope or phase is changed. In a compact equivariant cap the statement is made in its translated and rotated local descriptions with common margins.

An arbitrary broad global filter need not satisfy (9). The narrow \(\zeta\) is an additional observation filter inside its plateau. Every spectral observation in a smaller window where \(\zeta=1\) is unchanged.

## First functional-calculus coefficient

For a smooth scalar \(f\), use the almost-analytic resolvent formula and the first Weyl product to expand \(f(T)\) for \(T=A,M\). This keeps both the linear \(T_1\) term and the resolvent-derivative term. In the adapted frame, \(P_*\) is constant and \(T_0\) is block diagonal. Its position and momentum derivatives, its resolvents, and hence the first resolvent-derivative terms are block diagonal. Thus the mixed first coefficient is exactly the divided-difference term

$$
f(T)_{1,a\mu}
=f^{[1]}(t_a,t_\mu)(T_1)_{a\mu},
\qquad
f^{[1]}(u,v)=\frac{f(u)-f(v)}{u-v}.
\tag{11}
$$

All moving-frame and band-projection derivatives have already entered \(T_1\) through exact conjugation. From (6), the principal difference \(A_0-M_0=b\,1\) is scalar and

$$
(A_1)_{a\mu}=(M_1)_{a\mu}=:C_{a\mu}.
\tag{12}
$$

The outer denominator is unchanged:
\((e_a+b)-(e_\mu+b)=e_a-e_\mu\).
Its inverse is bounded by the fixed outer gap wherever the retained factors in (9) are nonzero. There is no division by a retained crossing gap.

Put \(\zeta_a=\zeta(e_a+b)\), \(q_a=q_0(e_a)\), and \(q_\mu=q_0(e_\mu)\). The first mixed coefficient of the product \(\zeta(A)q_0(M)\) is

$$
\begin{aligned}
\bigl(\zeta(A)q_0(M)\bigr)_{1,a\mu}
&=\zeta_a\frac{q_a-q_\mu}{e_a-e_\mu}C_{a\mu}
+\frac{\zeta_a-0}{e_a-e_\mu}C_{a\mu}q_\mu\\
&=\frac{\zeta_aq_a}{e_a-e_\mu}C_{a\mu}
=0.
\end{aligned}
\tag{13}
$$

The reverse mixed coefficient vanishes in the same way. The product's first Poisson term has no mixed block because its two leading factors and all their derivatives are block diagonal. The dependence of \(b\) on momentum therefore contributes only to diagonal blocks at this order, and cannot change the cancellation in (13).

The \(QQ\) zeroth and first coefficients vanish because \(\zeta\) is identically zero on open neighborhoods of the relevant outer principal energies. In the \(PP\) block, (7) reduces the calculation through first order to the commuting exact pair \(K,K+w\cdot p+c\). Their joint spectral product has scalar multiplier

$$
\zeta(\lambda+w\cdot\xi+c)\,q_0(\lambda),
\tag{14}
$$

which vanishes, with all needed derivatives, on the phase and spectral support in (9). Equivalently one may carry out its diagonal Weyl calculation; the separated-support derivatives vanish. The terms \(E\) and the round trip through the mixed block first contribute at order \(h^2\). This argument treats high retained child levels without replacing the exact child by a single scalar band.

It follows that

$$
\boxed{\zeta(A)q_0(M)=O(h^2)}
\tag{15}
$$

on the specified finite-source class and phase neighborhood. The two operators need not have the same second normal coefficient, so (15) is not promoted to arbitrary order.

## Actual Sylvester correction

The left part of the actual clamped contour for \(Y_{0,m}\) is a spectral multiplier of \(M\). Write its scalar function as

$$
q_z(s)=\frac{q_0(s)}{s+\mathcal B(s)-z},
\tag{16}
$$

where \(\mathcal B\) is the fixed clamping function and \(z\) lies on the separated actual-output contour. The contour margin bounds every required derivative of (16). It has the same zero set on the low plateau as \(q_0\). The calculation (11)–(15), with \(q_z\) in place of \(q_0\), is therefore uniform along that contour:

$$
\zeta(A)q_z(M)=O(h^2).
\tag{17}
$$

The remaining factors are the actual degree-\(m\) source and the right exact-child resolvent. The normalized source \(h^{-m}B_{0,m}\), its required derivatives and its finite-source remainders are bounded by the finite recurrence and regular interface calculus. Applying (17) inside the contour gives

$$
\boxed{\zeta(A)Y_{0,m}f_5=O(h^{m+2}),\qquad 6\le m\le9.}
\tag{18}
$$

No physical filter is commuted through a Sylvester inverse. The estimate uses its actual left spectral multiplier directly.

Only a finite oscillator enlargement is needed for this calculation. A higher bare oscillator component in a virtual jet is not a new independent propagated child band. Exact smooth functional calculus evaluates the dressed column using its retained spectral energy. Alternatively, (10) handles every reached principal label without increasing any energy support. The extra four global source plateaux can be placed in the already reserved strict ambient buffer as in the finite recurrence. Neither the virtual calculation nor (18) asks for a larger speed or a different initial source.

## Physical weight and unchanged preparation

All local parametrix sources and cutoff remainders at the initial interface have a fixed compact physical support and a bounded finite fast moment. Thus their \(D(\rho)\) bounds have the same \(h\)-order as their unweighted bounds. The physical almost-analytic remainder also preserves this order. Indeed the physical supersymmetric charge \(Q_h\) satisfies \([Q_h,\rho]=O(h)\), and \(H_{\mathrm{phys}}=Q_h^2\) gives

$$
[\rho,(H_{\mathrm{phys}}-z)^{-1}]
=(H_{\mathrm{phys}}-z)^{-1}
[H_{\mathrm{phys}},\rho]
(H_{\mathrm{phys}}-z)^{-1}.
\tag{19}
$$

The charge-resolvent factors in (19) are bounded by a fixed polynomial in \(|\operatorname{Im}z|^{-1}\) on the compact integration region. Consequently the resolvent maps the weighted finite-source remainder to a weighted remainder of the same \(h\)-order. Choose the almost-analytic extension and collar order larger than the finite polynomial loss. This proves (18) in \(D(\rho)\), and summing \(m=6,\ldots,9\) proves (3).

Let \(\alpha_9\) be the complete eight-history outgoing coefficient for \(d_9\). The weighted ninth-order estimate from the finite recursion, followed by the additional smooth observation filter, gives

$$
\begin{aligned}
\varepsilon_9&=\zeta(H_{\mathrm{phys}})
\bigl(W_h\alpha_9-d_9\bigr),
&\|\varepsilon_9\|+\|\rho\varepsilon_9\|&\le Ch^9,\\
r_8&=\zeta(H_{\mathrm{phys}})(d_9-d_0),
&\|r_8\|+\|\rho r_8\|&\le Ch^8 .
\end{aligned}
\tag{20}
$$

Therefore the same original fifth-order vector obeys the exact identity

$$
\boxed{
\zeta(H_{\mathrm{phys}})
\bigl(W_h\alpha_9-d_0\bigr)=\varepsilon_9+r_8.
}
\tag{21}
$$

The original coefficient \(\alpha_5\), when required, is compared with \(\alpha_9\) by the separate retained-clock estimate of the finite recurrence. Equation (21) itself does not apply a clock graph to the physical remainder, prove a full ninth-order refactorization of \(d_0\), or change its normalization. It supplies precisely the \(D(\rho)\), order-\(h^8\) bridge needed to retain that original preparation.
