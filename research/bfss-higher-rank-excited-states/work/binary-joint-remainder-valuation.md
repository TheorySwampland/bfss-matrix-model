# Binary joint remainder valuation

Date: 2026-10-25. Batch: 108. The [entry](../ENTRY.md) was reread fully, together with current next-step item 2. The actual finite retained canonical remainder admits a joint center and child differential count. After charging one half power of the center separation for each center derivative, its complete ground-column coefficient sum is still of order five. The physical parent derivative estimate and its transfer through the extraction kernels are separate inputs; neither is inferred here.

The accepted inputs are the [retained ground ledger](binary-ground-retained-remainder.md), the complete ordered [fifth-order normal form](binary-fifth-order-normal-form.md), the [ground derivative envelope](binary-ground-derivative-envelope.md), and the bounded construction and two exact normalizations in the [global ground column](binary-global-ground-column.md). No physical coefficient is recomputed.

## Statement

Put \(m=\sqrt{3/2}|C|\), \(\rho=\langle B\rangle\), and \(K=m^\alpha\), with fixed \(0<\alpha<1\). Let \(\mathcal E_{\rm ret}\) be the finite retained remainder after the exact through-five normal form, including its finite coefficient Taylor and commutator remainders. Fix its depth before taking \(m\to\infty\). Left-order its center derivatives after applying the proper child ground column:

\[
\mathcal E_{\rm ret}(\chi_KGu)
=\sum_{|\zeta|\le J} A_\zeta(C)p_C^\zeta u.
\tag{JRV1}
\]

The complete physical child space is the output of every \(A_\zeta\); it is not recompressed to the ground space. For every fixed center derivative order \(\ell\),

\[
\boxed{
\sum_{|\zeta|\le J}m^{|\zeta|/2}
\|\partial_C^\ell A_\zeta(C)\|
\le C_{\alpha,J,\ell}m^{-5-\ell}.
}
\tag{JRV2}
\]

For a multi-index derivative of order \(\ell\), the notation in (JRV2) means the sum over its finitely many components. Smooth invariant cutoffs on larger child plateaus obey the same statement. Momentum and proper-kernel tails belong to the bounded construction and are discussed below. The allowed order-five size in (JRV2) does not assert that either of its borderline physical coefficients is nonzero.

## Joint count

Consider an actual homogeneous coefficient

\[
m^{-n}a_d(e,B)p_B^\eta p_C^\zeta,
\qquad b=|\eta|,\quad c=|\zeta|,
\qquad D=d+2(b+c),
\tag{JRV3}
\]

where \(a_d\) has child degree \(d\). The center covariable has the same formal degree two as the child covariable. This is a bookkeeping degree, separate from the eventual cost \(m^{c/2}\). The scalar quadratic-fast and kinetic sector satisfies

\[
\boxed{D\le n+1.}
\tag{JRV4}
\]

The common exact operator \(L=H_2+T_C\) is excluded from this count. Its leading slow symbol cancels in the massive graph equation; it must not be estimated as a fast perturbation.

Here is the joint extension of the actual recursion. The derivative source is \(m^{-1}p\), its graph is \(m^{-2}p\), and its first retained return is \(m^{-3}p^2\), for either slow covariable. The off-diagonal metric source and graph are respectively \(m^{-3}p^2\) and \(m^{-4}p^2\). They have exactly the degrees in (JRV4). A graph coefficient has the corresponding bound \(D\le n\), because the positive fast inverse supplies one inverse mass.

In a child kinetic commutator, differentiating a coefficient lowers its child degree by one and introduces a momentum of degree two; the next fast inverse pays the resulting increase by one. In a center kinetic commutator, differentiation adds one inverse mass and introduces a momentum of degree two; the next fast inverse supplies the second inverse mass. Both operations preserve (JRV4). Angular derivatives of \(e\), derivatives of the normal frame and derivatives of the analytic functions of \(B/m\) have these same bounds or improve them.

The principal common-potential commutator replaces one child momentum by \(F=\nabla U\), raising \(D\) by one, which the next fast inverse pays. Higher derivatives of \(U\) improve the count by at least three degrees relative to that principal replacement. The common neutral Yukawa matrix commutator adds one child degree and is paid by the same inverse. Its differentiated terms improve the count. The scalar \(U\) cancels exactly on multiplication columns before inversion.

These rules close under the actual Riccati products and normalization folds. More explicitly, define the Hamiltonian defect \(v=n+1-D\) and the graph defect \(v_f=n-D\). Fast inversion preserves the defect. A retained product of two Hamiltonian source factors with one fast inverse has defect equal to the sum of the two defects; the graph product rules have the identical property. This also explains why a common slow kinetic factor must be combined into its commutator before counting.

There is a preserved strict deficit for the nonlinear family:

\[
\boxed{D\le n-2.}
\tag{JRV5}
\]

Its static retained seed begins at \(m^{-2}\) with degree zero, its linear connection at \(m^{-4}p\), and its quadratic momentum seed at \(m^{-6}p^2\). Each has defect at least three. The odd fast parity removes the cross of a single nonlinear static graph with the bare quadratic derivative graph. The gauge, density and quartic seeds have the same or larger deficit. The preceding recursion rules cannot reduce that deficit. Thus (JRV5) applies to their higher differential descendants as well as to their static coefficients. In particular a nonlinear cubic-momentum term cannot occur before order eight.

## Ordering and completed cancellation

The complete scalar Hermitian Weyl symbol has even total slow momentum by the accepted physical antiunitary argument, including both center and child momenta. This excludes a scalar cubic-momentum term at order six. It is essential: (JRV4) alone would allow such a term and would not prove (JRV2).

A lower left-ordering term is also harmless. A child ordering contraction lowers \(D\) by three. A center contraction lowers \(D\) by two and raises \(n\) by one. Consequently any odd-total-momentum term obtained by ordering a scalar even symbol has the strict deficit (JRV5). This statement concerns the resulting ordered terms; they are retained rather than set to zero.

The complete through-five identity is an ordered operator identity before any estimate on center derivatives. After the stated unitary normal form it leaves exactly

\[
L+m^{-5}\mathcal M,
\qquad
\mathcal M=\tfrac14\bigl(|F|^2+F\cdot\nabla V_F\bigr).
\tag{JRV6}
\]

It therefore remains valid under the new derivative cost. The known center quadrupole and all its ordered partners are included in this cancellation. The additional order-six and order-seven partners fixed by writing the coordinate commutator as an exact operator remain in the defined remainder; their ordering improves the joint count as just shown. The multiplier in (JRV6) is part of the reference and its response equation, not a discarded ground-output compression.

## Exceptional static family

Two static classes require their actual structure, not just (JRV4). The exact quadratic-vacuum Taylor remainder is

\[
|\mathcal V_q|\le C m^{-7}\rho^4U.
\tag{JRV7}
\]

The scalar high-degree common-force words have the retained envelope

\[
C_n m^{-n}\rho^{n-5}|F|^2,
\qquad n\ge6.
\tag{JRV8}
\]

Both are the established full multipliers in the retained ledger. Their proofs are unaffected by counting center momentum: the center commutator cannot replace a momentum by a child force, and a static word still requires the two surviving force factors identified there. The regular static family has \(d\le n-2\). There is no center derivative cost in these static rows.

The ground weights needed below are

\[
\sigma_b=\left(\tfrac92,4,\tfrac52,2,\tfrac12\right)
\quad (b=0,\ldots,4),
\qquad \sigma_b=\tfrac{17}2-2b\quad(b>4).
\tag{JRV9}
\]

For every strict weight below \(\sigma_b\), the corresponding weighted ordinary derivative of \(G\) is square integrable. In addition \(\rho^s|F|^2G\in L^2\) for \(s<3/2\), and \(\rho^4U\chi_KG\) costs at most \(K^{3/2+\epsilon}\). Literal child cutoff derivatives lower their annular degree and obey these same envelopes.

## Low-order bound

The following table lists the possible classes that matter at orders six and seven. Bounds include the factor \(m^{c/2}\) for every displayed center derivative.

| Retained class | Bound on the proper ground column |
|---|---|
| Order-six regular static and \(\rho|F|^2\) | \(O(m^{-6})\) |
| Scalar order-six third mixed jet \(m^{-6}\rho^3p_Cp_B\) | \(O(m^{-11/2})\) |
| Order-six nonlinear linear term \(m^{-6}\rho^2p\) | \(O(m^{-11/2})\) or better |
| Order-six nonlinear quadratic term \(m^{-6}p^2\) | \(O(m^{-5})\), attained by the allowed \(p_C^2\) class |
| Order-seven vacuum tail and scalar child quadratic \(m^{-7}\rho^4p_B^2\) | \(O(m^{-7}K^{3/2+\epsilon})\) |
| Scalar order-seven center quadratic \(m^{-7}\rho^4p_C^2\) | \(O(m^{-6})\) |
| Order-seven quartic momentum \(m^{-7}p^4\) | \(O(m^{-5})\), attained by the allowed \(p_C^4\) class |

The diagonal scalar quadratic blocks have no cubic child jet; only the odd mixed center/child block can have the displayed order-six cubic jet. Scalar odd total momentum vanishes before ordering. The nonlinear deficit excludes any remaining order-six momentum degree at least three. These are the actual source classifications, not additional assumptions about unknown numerical coefficients.

For the quartic row, all unweighted child derivatives through order four are bounded by (JRV9). Replacing a center derivative by a child derivative only lowers its half-power cost. Since \(\alpha<1\), the static and child-quadratic order-seven row is strictly better than \(m^{-5}\) after choosing \(\epsilon\) sufficiently small.

## Higher finite order

For a word (JRV3), the direct ground estimate is

\[
C m^{-n+c/2}
\left(1+K^{(d-\sigma_b+\epsilon)_+}\right).
\tag{JRV10}
\]

If its growing cutoff power is positive, (JRV4), evaluated first at the limiting value \(\alpha=1\), gives decay exponent at least

\[
2b+\tfrac32c+\sigma_b-1-\epsilon.
\tag{JRV11}
\]

For a scalar even momentum word of degree at least two, this is at least \(11/2-\epsilon\). Indeed the three quadratic choices give respectively \(13/2,13/2,11/2\); higher momentum increases the bound, and for \(b\ge4\) it is \(15/2+3c/2\). A strict-deficit word improves (JRV11) by three. This also controls every odd ordered scalar word and every nonlinear word of positive momentum degree.

If the cutoff power does not grow, use \(m^{-n+c/2}\) directly. Scalar momentum degree \(j=b+c\ge4\) has \(n\ge2j-1\), so its exponent is at least \(2b+3c/2-1\ge5\). Equality can occur only at \(j=c=4,n=7\). The scalar quadratic case has \(n\ge6\) in the remainder and is already covered by the low-order table. For the strict family, \(n\ge2j+2\), together with \(n\ge6\), gives exponent at least five; equality can occur at \(j=c=2,n=6\).

The regular static and force rows cost at most

\[
m^{-n}\left(1+K^{(n-13/2+\epsilon)_+}\right),
\tag{JRV12}
\]

and the exact vacuum row is (JRV7). Their higher Taylor terms gain powers of \(K/m\). Thus every positive cutoff-power row has a strict margin over order five, while the two borderline rows use bounded, unweighted ground norms and incur no endpoint loss. Choosing the finitely many strict weights once proves (JRV2). A center derivative of any coefficient, including a moving \(K\)-cutoff, supplies \(m^{-1}\); it does not increase the child degree. This proves its differentiated assertion as well.

## Normal form and normalization

The scalar joint generator has the three principal types

\[
m^{-2}p_C,\qquad m^{-3}Bp_B,
\qquad m^{-4}B^2p_C.
\tag{JRV13}
\]

Each obeys the graph bound \(D\le n\). The order-five cubic child vector generator has \(D=5,n=5\), while its neutral first-order and quadratic multiplication partners have larger deficits. A child Poisson contraction in their scalar commutators lowers total degree by three; a center contraction lowers it by two and adds one inverse mass. A matrix commutator adds degrees but is already covered by \(D\le n\) for the generator. Thus the finite ordered commutator remainders preserve (JRV4), with the stated strict deficits wherever needed. New static terms from the scalar generators have extra inverse powers and lie in the regular envelope; they do not require replacing (JRV7) by a generic eighth-degree multiplier.

The cutoff flows used in the accepted normal form remain bounded in the finite graphs used here. Their child velocities have sizes \(O(m^{-3}\rho+m^{-5}\rho^3+m^{-5})\), their center velocities have sizes \(O(m^{-2}+m^{-4}\rho^2)\), and their derivatives have the corresponding smaller degrees. On \(\rho\lesssim K\ll m\) these preserve comparable center radius and child weight. A child derivative falling on the center transport produces the factor \(O(m^{-4}\rho)p_C\), which after the new cost is \(O(m^{-7/2}\rho)\); it is smaller than the already admitted finite graph terms. Higher fixed derivatives follow by the same product rule. The integral remainder of a finite commutator expansion is consequently bounded by the same finite word estimates, with constants depending on its fixed depth.

For the fast graph, the finite positive-Gram expansion consists of the graph products counted above; its exact bounded functional-calculus remainder is a separate source. The global construction uses internal caps \(\Lambda=m^{(3\alpha+1)/2}\), common small parameter \(q_m=O(m^{-(1-\alpha)/2})\), and fixed depth at least \(\lceil32/(1-\alpha)\rceil\). Its exact graph/Gram remainder has the operator bound \(O(m^4q_m^N)=O(m^{-12})\). No factor \(m^{J/2}\) is charged to that operator bound. A differentiated source term has already been included in its fixed finite construction.

For cap tails which are instead estimated by additional center derivatives, each extra derivative gives the net gain

\[
\Lambda^{-1}m^{1/2}=m^{-3\alpha/2}.
\tag{JRV14}
\]

Hence finitely many more such derivatives pay any prescribed fixed source power. This is the appropriate use of the parent derivative estimate; it is not multiplication of an undifferentiated tail bound by a maximum derivative cost. Child cap tails retain their accepted gain \(K^2/\Lambda\), and proper kernel tails retain their fixed integration-by-parts bounds.

Finally the separate finite ground normalization \(N(C)\) has, in the notation of the global column, derivatives bounded by \(m^{-\ell}q_G\), where

\[
q_G=K^{-b_0}+m^{-5}\kappa^{-r_\nu}K^{-s}
+m^{-10}\kappa^{-2r_\nu},
\quad b_0<9,\ s<9/2,\ r_\nu=(1-\nu)/2,
\quad \kappa=m^{-1}.
\tag{JRV15}
\]

Its literal center current therefore costs at most \(m^{-1/2}q_G\), with its Laplacian smaller. For the actual ground choice \(\alpha>8/9\), this is strictly better than order five. The matrix commutator with the finite potential carries another \(m^{-5}\). Thus neither exact normalization introduces a new borderline row.

## Source consequence and scope

The same joint count on the response correction \(m^{-5}Y\), using the [actual response derivative table](binary-response-fast-graph-comparison.md) and its [moving parameter bounds](binary-moving-response-symbol.md), is smaller. Its child thresholds are \(3/2,1,9/2-2b\) for orders \(b=0,1,b\ge2\); every bound carries \(\kappa^{-1}=m\). In (JRV11) this gives, after the response amplitude, exponent \(3+2b+3c/2+\sigma_b^{\rm resp}\), at least \(15/2\) for scalar even positive momentum. The strict family improves it by three, and the actual static force and vacuum rows have the same \(15/2\) limiting bound. The non-growing rows are bounded directly as above. Hence this retained correction is \(O(m^{-15/2+\epsilon})\), and derivatives falling on \(Y\) or its amplitude improve the center count.

All other literal source terms remain as in the global column. After one half-power charge for its first center derivative, the moving proper ground cutoff current has coefficient

\[
m^{-1/2}K^{-s},\qquad s<9/2.
\tag{JRV16}
\]

It is therefore slower than the retained source (JRV2) whenever \(\alpha<1\). The response center current is better than order five, its remaining scalar rows have no new center derivative cost, and (JRV15) controls the finite Gram current. This identifies the source exponent available to the separate physical adjoint transfer: every strict \(\gamma_{\rm eff}<1/2+(9/2)\alpha\).

This note proves the joint retained valuation and its source budgets. It does not prove the parent derivative ladder, transfer derivatives through physical extraction, divide a stationary equation, remove a complementary physical channel, or exclude point spectrum. These deductions await independent review.
