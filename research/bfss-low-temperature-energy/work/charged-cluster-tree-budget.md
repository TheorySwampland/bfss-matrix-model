# Charged cluster tree budget

The near-unit charged two-block estimate admits a rank-uniform algebraic iteration over every finite binary cluster tree, including arbitrarily unbalanced trees. An ambient-scaled telescoping choice keeps every internal inverse temperature above a fixed fraction of the original one. The scalar and fast costs then sum to \(O(N^2)\), and bounded terminal blocks have an \(O(N^2)\) total cost at the inherited ambient coupling. There are at most \(N-1\) relative-center oscillator factors.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were reread. The complete [near-unit local theorem](near-unit-two-block-heat.md) and [external-charge theorem](two-block-external-charge-heat.md) were read. The argument below budgets their recursive product. It does not construct a physical cover, prove nested tube compatibility, or establish the missing localization estimates. Those requirements are explicit in the conditional consequence at the end.

All twenty-eight equations passed the [complete independent review](charged-cluster-tree-budget-review.md), including the retained child-domain interface, inherited ambient coupling, arbitrary tree imbalance, and explicit separation between the algebraic budget and the conditional physical conclusion.

## Rank tree

Fix an ambient rank and coupling coefficient \(N\ge2\). Let \(\mathcal T\) be a finite rooted full binary tree whose root has rank \(N\), whose vertex ranks are positive integers, and whose two child ranks sum to their parent rank. Write \(\mathcal I\) and \(\mathcal L\) for its internal vertices and leaves. At an internal vertex \(v\), put

\[
n_v=n_{v,1}+n_{v,2},\qquad
k_v=\min(n_{v,1},n_{v,2}),\qquad
l_v=\max(n_{v,1},n_{v,2}),
\]
\[
h_v=k_vl_v,\qquad
\gamma_v=(n_v/N)^{1/3},\qquad
a_v=n_v/k_v\ge2,\qquad
e_v=\gamma_v^3(n_v^2-1).
\tag{1}
\]

The letter \(a_v\) here is a rank ratio, not the fast normal radius. The elementary tree identities are

\[
\sum_{\ell\in\mathcal L}n_\ell=N,\qquad
|\mathcal I|=|\mathcal L|-1\le N-1,\qquad
\sum_{v\in\mathcal I}h_v
=\frac12\left(N^2-\sum_{\ell\in\mathcal L}n_\ell^2\right)
\le\frac{N^2}{2}.
\tag{2}
\]

The last identity telescopes \(n_v^2-n_{v,1}^2-n_{v,2}^2=2h_v\). It does not require comparable child ranks or a logarithmic tree depth.

The local input is the following recursive factor from the near-unit theorem. If the children have representation-normalized multiplicity envelopes \(B_{v,1},B_{v,2}\), then on the stated actual local Dirichlet tube the parent multiplicity trace divided by its external representation dimension is at most

\[
\begin{aligned}
\mathsf F_v(u,m)\,
B_{v,1}((1-3\delta_v)u)
B_{v,2}((1-3\delta_v)u),\qquad
\mathsf F_v(u,m)
=\exp\left(\frac{222000u e_v}{\delta_v r_v^2}\right)
\frac{256\,\coth(ur_v/32)^{16h_v}}
{[2\sinh(um\sqrt{c_v}/2)]^9},
\end{aligned}
\tag{3}
\]
\[
0<\delta_v\le\frac16,\qquad
\delta_v r_v^3\ge2^{24}\gamma_v^3,\qquad
c_v=1-\frac{36\gamma_v^3}{r_v^3}.
\tag{4}
\]

Every internal block keeps ambient coefficient \(N\). The local theorem additionally requires a selected injective branch, its actual normal constraint, an internal amplitude cap \(M_v\le R_{0,v}/64\), \(r_v=R_{0,v}-6M_v\), and fast operator radius smaller than \(\gamma_v^{3/2}/\sqrt{r_v}\). These are geometric hypotheses, not consequences of (1)–(4).

For a genuine recursive application, use the local theorem's [retained-domain version](near-unit-two-block-heat.md#exact-charged-heat-bound) with fixed invariant child domains \(\mathcal D_{v,1}\times\mathcal D_{v,2}\) inside the internal cap and containing the parent tube's internal-base projection. The envelopes in (3) must bound these retained child domains, which must in turn admit the next comparison. The fixed domains are independent of the relative-center and fast coordinates; their recursive constraints must survive the local comparison-domain enlargement.

## Parameter choice

Choose constants

\[
0<\delta_0\le\frac16,\qquad
b=1-3\delta_0\ge\frac12,\qquad
L^3\ge\frac{3\cdot2^{24}}{\delta_0},\qquad
c_0=1-\frac6{2^{24}}>0.
\tag{5}
\]

At each internal vertex prescribe

\[
\boxed{
\delta_v=\delta_0\left[
\left(\frac{n_v}{N}\right)^{1/3}
-\left(\frac{l_v}{N}\right)^{1/3}\right],
\qquad
\underline r_v=L\max\{1,\gamma_v a_v\},
\qquad r_v\ge\underline r_v.
}
\tag{6}
\]

The lower gap can be enlarged at any vertex. This only improves the scalar, fast, and center bounds below; it does not by itself supply the missing geometric hypotheses.

Concavity of the cube root at one gives

\[
\frac{\delta_0\gamma_v}{3a_v}
\le\delta_v
=\delta_0\gamma_v\left[1-(1-a_v^{-1})^{1/3}\right]
\le\delta_0.
\tag{7}
\]

For either child \(w\), its rank is at most \(l_v\), so \(\delta_v\le\delta_0(\gamma_v-\gamma_w)\). Define temperatures by \(\beta_{\rm root}=\beta\) and \(\beta_w=(1-3\delta_v)\beta_v\). Along every root-to-vertex path, (7) telescopes and gives

\[
\sum_{v\ {\rm on\ the\ path}}\delta_v\le\delta_0,
\qquad
\boxed{b\beta\le\beta_v\le\beta.}
\tag{8}
\]

Indeed, the product of numbers \(1-x_j\), with \(x_j\ge0\) and \(\sum_jx_j\le1\), is at least \(1-\sum_jx_j\). Apply this with \(x_j=3\delta_j\). The bound includes paths of length \(N-1\).

Write \(z=\gamma_va_v\). Since \(\max\{1,z^3\}\ge z\), (5)–(7) imply

\[
\delta_vr_v^3
\ge\frac{\delta_0\gamma_v}{3a_v}
L^3\max\{1,(\gamma_va_v)^3\}
\ge\frac{\delta_0L^3}{3}\gamma_v^2
\ge2^{24}\gamma_v^3.
\tag{9}
\]

Thus (4) holds. In particular \(r_v\ge256\gamma_v\), and \(c_v\ge1-36\delta_v/2^{24}\ge c_0\). The two numerical gap conditions of the local theorem are therefore automatic for this algebraic choice.

## Recursive product

The scalar cost has the interface bound

\[
\begin{aligned}
\frac{e_v}{\delta_vr_v^2}
&\le\frac{3\gamma_v^2a_vn_v^2}
{\delta_0L^2\max\{1,(\gamma_va_v)^2\}}\\
&\le\frac{3n_vk_v}{\delta_0L^2}
\le\frac{6h_v}{\delta_0L^2}.
\end{aligned}
\tag{10}
\]

Consequently, using (2) and \(\beta_v\le\beta\),

\[
\sum_{v\in\mathcal I}
\frac{222000\beta_ve_v}{\delta_vr_v^2}
\le\frac{666000\beta}{\delta_0L^2}N^2.
\tag{11}
\]

The function \(\coth x\) decreases for \(x>0\). Since \(r_v\ge L\), its complete fast contribution satisfies

\[
\sum_{v\in\mathcal I}16h_v\log\coth(\beta_vr_v/32)
\le8N^2\log\coth(b\beta L/32).
\tag{12}
\]

For the relative centers use \([2\sinh(x/2)]^{-1}\le(1-e^{-x})^{-1}\). Define

\[
\mathsf C_{\beta,m}
=\frac{256}{(1-e^{-b\beta m\sqrt{c_0}})^9}>1.
\tag{13}
\]

The product of all center factors in (3) is at most \(\mathsf C_{\beta,m}^{|\mathcal I|}\), and hence at most \(\mathsf C_{\beta,m}^{N-1}\). This replacement is valid for every \(m>0\), even when an individual oscillator heat trace is less than one.

For any nonnegative terminal envelopes, the complete recursive product therefore obeys

\[
\boxed{
\begin{aligned}
\mathscr W_{\mathcal T}(\beta,m)
&:=\prod_{v\in\mathcal I}\mathsf F_v(\beta_v,m)
\prod_{\ell\in\mathcal L}B_\ell(\beta_\ell)\\
&\le
\exp\left\{
\left[\frac{666000\beta}{\delta_0L^2}
+8\log\coth(b\beta L/32)\right]N^2\right\}
\mathsf C_{\beta,m}^{N-1}
\prod_{\ell\in\mathcal L}B_\ell(\beta_\ell).
\end{aligned}
}
\tag{14}
\]

This is a theorem about the recursive product supplied by (3). It does not assert that a full-space charged envelope itself satisfies that recurrence.

## Terminal core

There is an unconditional common terminal envelope for any actual bounded internal domain. Fix \(M>0\), independently of \(N,m\). For \(2\le n\le N\), let

\[
\mathcal D_{n,M}
=\{A\in\operatorname{Herm}_0(n)^9:
\max_I\|A_I\|_{\rm op}<M\},\qquad d_n=n^2-1.
\tag{15}
\]

Let \(B_n^{(N),M}(u)\) be the supremum of the canonical Dirichlet multiplicity heat trace divided by its external representation dimension, over all nonzero finite-dimensional external representations of \(SU(n)\). The canonical Hamiltonian has ambient coefficient \(N\). For rank one set \(B_1^{(N),M}=1\). Dirichlet subdomains of (15) have no larger corresponding traces.

On (15), \(|A|^2\le9nM^2\). The complete fermion estimate with color rank \(n\), unchanged by the ambient kinetic coefficient, gives

\[
\|F_n(A)\|
\le\sqrt{32nd_n}\,|A|
\le12\sqrt2\,Mn\sqrt{d_n}
\le18Mn^2.
\tag{16}
\]

Drop the nonnegative quartic and regulator after using this constant bound. Min–max on the externally invariant space, followed by enlargement to the full tensor product, cancels the external representation dimension in the normalization of \(B_n^{(N),M}\). The complete fermion dimension contributes \(2^{8d_n}\).

For any bounded scalar domain \(E\subset\{|A|^2\le R^2\}\), the free Dirichlet kernel with kinetic coefficient \(1/(2N)\) gives

\[
\begin{aligned}
\operatorname{Tr}e^{u\Delta_E/(2N)}
&\le\left(\frac{N}{2\pi u}\right)^{D/2}
\int_EdA\\
&\le e^{NR^2/u}
\left(\frac{N}{2\pi u}\right)^{D/2}
\int_{\mathbb R^D}e^{-N|A|^2/u}\,dA
\le e^{NR^2/u}.
\end{aligned}
\tag{17}
\]

The Gaussian integral actually supplies a further factor \(2^{-D/2}\le1\). With \(D=9d_n\) and \(R^2=9nM^2\), this proves, for every \(u>0\) and \(m\ge0\),

\[
\boxed{
B_n^{(N),M}(u)
\le2^{8d_n}\exp\left(18uMn^2+
\frac{9NnM^2}{u}\right).
}
\tag{18}
\]

In particular, if every terminal domain is contained in (15) with this fixed terminal cap \(M\), then (2) and (8) give

\[
\prod_{\ell\in\mathcal L}B_{n_\ell}^{(N),M}(\beta_\ell)
\le e^{C_{\rm leaf}N^2},\qquad
C_{\rm leaf}=8\log2+18\beta M+\frac{9M^2}{b\beta}.
\tag{19}
\]

The ambient factor \(N\) is retained in (17)–(18), and the identity \(\sum_\ell n_\ell=N\) controls it. There is no hidden \(N^2\log N\) cost and no assumed mass-uniform heat bound for an unrestricted terminal block. The terminal cap \(M\) is distinct from the internal node caps \(M_v\).

Combining (14) and (19) gives

\[
\boxed{
\mathscr W_{\mathcal T}(\beta,m)
\le e^{C_{\rm tree}(\beta)N^2}
\mathsf C_{\beta,m}^{N-1},\qquad
C_{\rm tree}(\beta)=
\frac{666000\beta}{\delta_0L^2}
+8\log\coth(b\beta L/32)+C_{\rm leaf}.
}
\tag{20}
\]

The coefficient \(C_{\rm tree}(\beta)\) is independent of mass, rank, balance, tree depth, and external highest weight. All mass dependence in (20) is explicit in \(\mathsf C_{\beta,m}^{N-1}\).

## Label count

Tree topology and rank labels alone have a subplanar cost. With \(q\) leaves, the number of ordered full binary shapes is at most \(4^{q-1}\). The number of ordered positive leaf-rank lists summing to \(N\) is \(\binom{N-1}{q-1}\), and internal ranks are then fixed. Thus the number of ordered rank trees is at most

\[
\sum_{q=1}^N4^{q-1}\binom{N-1}{q-1}
=5^{N-1}.
\tag{21}
\]

If distinct underlying color labels are also assigned to leaf subsets, an additional factor \(N!\) is a valid upper bound. If each internal vertex has at most \(KN^p\) further choices, with fixed \(K\ge1,p\ge0\), the total number of assignments is at most

\[
N!\,[5KN^p]^{N-1},\qquad
\log\bigl(N!\,[5KN^p]^{N-1}\bigr)
=O_{K,p}(N\log N)=o(N^2).
\tag{22}
\]

For the minimum gaps \(r_v=\underline r_v\), the parameters obey \(r_v\le LN\) and \(\delta_v^{-1}\le3N/\delta_0\), by (7). Therefore a fixed polynomial label bound in \(N,r_v,\delta_v^{-1}\) has the form used in (22). This is an algebraic counting implication; no actual chart family with that label bound is constructed here. If geometric compatibility requires larger gaps or more labels, its cost must be checked separately.

## Localization allowance

Suppose an actual localization introduces additional nonnegative scalar costs \(\kappa_v\) through factors \(e^{\beta_v\kappa_v}\). The exact sufficient budget is

\[
\sum_{v\in\mathcal I}\beta_v\kappa_v
\le\beta D N^2,
\tag{23}
\]

with \(D\) independent of \(N,m\). Under this hypothesis, (20) acquires only \(e^{\beta DN^2}\). A direct global IMS cost bounded by \(DN^2\) has the same effect.

The natural narrow-cone scale is compatible with this budget, provided the required physical gradient estimate is available. To be precise, suppose at vertex \(v\) the actual invariant cutoff family satisfies

\[
\sum_j|\nabla\chi_{v,j}|^2
\le\frac{K_{\rm cut}}{w_v^2},\qquad
w_v=\theta\frac{\gamma_v^{3/2}}{\sqrt{r_v}},
\qquad \theta>0.
\tag{24}
\]

The gradient in (24) is the complete physical gradient in the actual rank-\(n_v\) input coordinates at that node, including any chart dependence. Those coordinates retain kinetic coefficient \(1/(2N)\), so the corresponding cost is

\[
\kappa_v\le\frac{K_{\rm cut}r_v}{2\theta^2n_v}.
\tag{25}
\]

For the minimum rank gaps, \(r_v/n_v=L\max\{1/n_v,\gamma_v/k_v\}\le L\). Hence

\[
\sum_{v\in\mathcal I}\beta_v\kappa_v
\le\frac{\beta K_{\rm cut}L}{2\theta^2}(N-1).
\tag{26}
\]

This conditional cutoff cost is even subplanar. For enlarged gaps, the explicit sufficient requirement is a bound on \(\sum_v r_v/n_v\), or directly (23). Neither (24) nor an invariant partition satisfying it follows merely from the normal radius or from the existence of the rank tree.

## Conditional physical consequence

Suppose a genuine invariant localization of the physical problem supplies a sum of recursive trace comparisons of the following kind, uniformly for every external representation:

* Every assignment has actual recursively compatible node domains. At each internal vertex the near-unit local theorem applies, including the selected branch, injective tube, normal constraint, scaled fast cone, internal cap \(M_v\le R_{0,v}/64\), and inherited ambient coefficient \(N\). Its comparison retains a fixed product of invariant child domains containing the parent's internal-base projection. Each retained child domain is valid for the next comparison.
* The scalar and temperature parameters obey (6), and all terminal domains lie in (15) for one fixed \(M\).
* The total assignment count is at most \(e^{AN^2}\), and the complete IMS contribution to each recursive trace comparison obeys (23), or is bounded by an equivalent direct global error. The constants \(A,D\) are independent of rank and small mass.
* The localization and domain inclusions prove that the original normalized multiplicity trace is bounded by this sum. Every contribution, including every complementary domain, satisfies the preceding recursive bounds or an explicitly proved per-assignment bound no larger than (20), with its localization cost included in (23).

Then the preceding algebra proves

\[
\boxed{
\frac{Z_{N,m,R}(\beta)}{\dim R}
\le\exp\left([C_{\rm tree}(\beta)+A+\beta D]N^2\right)
\left[\frac{256}
{(1-e^{-b\beta m\sqrt{c_0}})^9}\right]^{N-1}.
}
\tag{27}
\]

Here \(Z_{N,m,R}\) is the actual ambient BFSS multiplicity trace on \((V_R^*\otimes\mathcal H_N)^{SU(N)}\), where \(\mathcal H_N=L^2(\mathbb R^{9(N^2-1)})\otimes\mathcal F_N\) is the ambient Hilbert space before gauge projection. Taking \(R=1\) gives the original physical singlet trace. At every fixed positive mass the logarithm of the last factor divided by \(N^2\) tends to zero. Thus these explicit cover hypotheses would imply

\[
\limsup_{N\to\infty}\frac1{N^2}\log Z_{N,m}(\beta)
\le C_{\rm tree}(\beta)+A+\beta D,
\qquad 0<m\le1,
\tag{28}
\]

uniformly in mass after the rank upper limit. The rank-tree identities do not establish those physical cover hypotheses. In particular they do not enforce the nested internal caps, prove injectivity of a recursive collection of charts, bound its complement, or control derivatives of branch selection.

## Scope

Arbitrary imbalance is not an obstruction to the algebraic temperature, scalar-error, fast-entropy, or bounded-leaf budgets. Rank labels and a suitably controlled cutoff family are also compatible with an \(O(N^2)\) total allowance. The source isolates sufficient quantitative requirements for a physical recursive cover rather than asserting that such a cover exists.

No global mass-uniform BFSS heat bound, full-sequence limit, or low-temperature energy coefficient is proved here. Those claims still require the actual recursive localization and coverage described above.
