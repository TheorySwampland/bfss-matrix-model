# Direct centered source bound

The separated-family warning in the [weak-strength task](weak-gram-joint-transport-task18.md) is valid for the existing Hessian estimate: its actual trial cost enters the two-strength moment bound, giving \(P^{\rm sep}=O(N^{1-\delta})\), and multiplying by \(1/\kappa_G=O(N^\delta)\) gives a linear-rank quadratic remainder for a source step of order \(1/N\). A direct bound on the centered first derivative appears to improve this without a relative-entropy triangle. The root contributes the following calculation for independent verification.

## General pin moment input

Keep the actual label law fixed and consider either the original or the full separated linear-source family

\[
K_\xi(z)=K_\xi(0)+N^2\operatorname{tr}(SQ)+uF,
\qquad z=(S,u),\qquad
\Psi(z)=\sum_\xi p_\xi\log\operatorname{Tr}e^{-\beta K_\xi(z)}.
\tag{1}
\]

The extra separated variance forms are independent of the centers, so the translated original positive pins still appear with the exact centers \(C_j(S)=C_j-S/(2\kappa_G)\) and \(c_r(u)=c_r-u/(2\kappa_F)\). Suppose the actual Gibbs states of this chosen family satisfy, along the source segment,

\[
\sum_\xi p_\xi\left\langle
\kappa_GN^2\|Q-C_j(S)\|^2+
\kappa_FN^2(Y-c_r(u))^2
\right\rangle_{\Gamma_{\xi,z}}\le P.
\tag{2}
\]

The separated two-strength argument bounds the larger complete positive separated pin, so it implies (2) with its own \(P=P^{\rm sep}\). The moment is evaluated in the actual chosen reference family; no covariance or moment is transferred from the original pin family to the separated one.

Let \(\Delta z=(\Delta S,\Delta u)\), \(z_t=z_0+t\Delta z\), and define

\[
A_\Delta=\frac{\|\Delta S\|^2}{\kappa_G}
+\frac{(\Delta u)^2}{\kappa_F},\qquad
G_\Delta=N^2\operatorname{tr}(\Delta S Q)+\Delta u F,
\]
\[
e(t)=\sum_\xi p_\xi\left\langle
G_\Delta-N^2[\operatorname{tr}(\Delta S C_j(S_t))+\Delta u\,c_r(u_t)]
\right\rangle_{\Gamma_{\xi,z_t}}.
\tag{3}
\]

The same weighted commuting-square estimate used in the joint theorem, followed by Cauchy–Schwarz over the actual label law, proves the first-moment bound

\[
|e(t)|\le N\sqrt{P A_\Delta}\qquad(0\le t\le1).
\tag{4}
\]

This is a bound on the mean source insertion centered at each translated pin. It is weaker than a variance estimate locally but can be stronger for the finite segment under consideration.

## Exact finite segment

The source-inclusive finite Gibbs identity and first derivative give

\[
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
=\beta\int_0^1\sum_\xi p_\xi
\bigl(\langle G_\Delta\rangle_{\Gamma_{\xi,z_0}}
-\langle G_\Delta\rangle_{\Gamma_{\xi,z_t}}\bigr)\,dt.
\tag{5}
\]

The difference between the two translated scalar centers in this integrand is exactly \(tN^2A_\Delta/2\). Substitution of (3) therefore gives

\[
\boxed{
D(\mathcal P_{z_0}\Vert\mathcal P_{z_1})
=\beta\int_0^1(e(0)-e(t))\,dt
+\frac{\beta N^2}{4}A_\Delta
\le2\beta N\sqrt{P A_\Delta}
+\frac{\beta N^2}{4}A_\Delta.
}
\tag{6}
\]

The same upper bound holds in reverse, using the reversed segment. The exact source scalar has not been discarded: the second term is precisely its quadratic contribution after centering. The first-order pressure term also remains in the original identity \(D=\Psi(z_1)-\Psi(z_0)-D\Psi(z_0)[\Delta z]\). Equation (6) is not a cancellation of that term and is not a relative-entropy triangle inequality.

## Rank scale

For \(\kappa_G=\kappa_0N^{-\delta}\), fixed \(\kappa_F\), and \(\|\Delta S\|+|\Delta u|=O(N^{-1})\),

\[
N^2A_\Delta=O(N^\delta),\qquad
P^{\rm sep}=O(N^{1-\delta}+\sqrt N+N^\delta+\log N)
=O(N^{1-\delta})
\quad(0<\delta<1/2).
\tag{7}
\]

Hence the direct separated-reference bound in (6) is \(O(\sqrt N+N^\delta)=O(\sqrt N)\), despite its quadratic Hessian bound being only order \(N\). Its adjacent normalized allowance is summable. For the original family, \(P=O(\sqrt N)\), so the same calculation gives \(O(N^{1/4+\delta/2}+N^\delta)\); at \(\delta=1/4\) this is \(O(N^{3/8})\). The original input work is still \(O(\sqrt N)\), so that sharper exponent does not improve the entire recorded budget by itself.

Please independently check (2) for the separated family, the countable first-derivative justification, the translated-center sign in (6), and the resulting scope. If valid, retain the distinction from the Hessian estimate but use this finite-segment bound in the weak-strength theorem. It directly addresses the newly identified separated-source issue without assuming extra Gibbs moments.

## Completed integration

The complete calculation passed the independent chosen-family moment, countable-derivative, and scalar-sign checks. The same explicit bounds also hold at the endpoint \(\delta=1/2\), now the primary choice in [weak Gram joint transport](../work/weak-gram-joint-transport.md). There the full separation record and finite source steps are all \(O(\sqrt N)\), with summable fixed-deletion normalization. The original quarter-power choice only balanced the superseded Hessian bound.

The root fully read the twenty-two-equation assembly, all three supporting calculations, the promoted source's changed prose, and the complete [canonical review](../work/weak-gram-joint-transport-review.md), including all twenty-two audit rows and nine review equations. All pass. The canonical display body is identical to the reviewed assembly. The exact actual-input heat identity and its maximum endpoint remainder are retained; they do not remove the physical first-order term or establish the leading rank comparison.
