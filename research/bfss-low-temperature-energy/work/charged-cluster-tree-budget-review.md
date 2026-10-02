# Charged cluster tree budget review

The complete twenty-eight-equation [source](charged-cluster-tree-budget.md) passes this independent audit. The full [entry](../ENTRY.md), [problem](../input/problem.md), and thirty-three-equation [near-unit two-block theorem](near-unit-two-block-heat.md) were read. The [external representation normalization](two-block-external-charge-heat.md#representation-uniform-consequence) and the [projected heat lemma](two-block-gauss-heat.md#residual-projected-heat-lemma) were also checked at the recursive interface.

The final retained-domain paragraph immediately before (24) in the near-unit theorem was reread and passes the interface check below. Its fixed product contains the entire parent internal projection, and ambient dilation uses \(\gamma^{-1}\mathcal D_i\), returning the same physical domains \(\mathcal D_i\) after undoing the dilation.

The proven statement is an algebraic budget for the specified local recursive comparisons, together with a conditional physical consequence. It does not establish a cover of configuration space. In particular, an internal domain retained by one comparison must be the actual domain controlled at the next step.

## Local recursive interface

For a rank-\(n\) node with ambient coefficient \(N\), let \(\gamma=(n/N)^{1/3}\). The coordinate dilation \(X=\gamma Z\) gives

\[
H_{n\mid N,m}\simeq\gamma H_{n\mid n,m/\gamma}.
\tag{1}
\]

The kinetic, quartic, Yukawa, and mass terms scale separately as \(\gamma\) times their displayed rank-\(n\) counterparts. Applying the local theorem at inverse temperature \(u\gamma\) gives scalar exponent \(222000u\gamma^3(n^2-1)/(\delta r^2)\), fast argument \(ur/32\), and center argument \(um\sqrt{1-36\gamma^3/r^3}/2\). Undoing the same dilation in each child restores ambient coefficient \(N\), with physical inverse temperature \(u(1-3\delta)\). Thus source (3)–(4) use the correct coupling, temperature, and gap scale.

In particular the physical fast cone scales as \(a_Y<\gamma^{3/2}/\sqrt r\). Dividing by \(\gamma\) converts this to the unit-ambient cone \(a_{Y,Z}<1/\sqrt{r/\gamma}\). Retaining an unscaled cone at a lower-rank node would not justify the local input.

The representation normalization in the recursive factor is also correct. For a finite residual representation \(W\),

\[
\sum_{\lambda\in\widehat H_0}
(\dim V_\lambda)
\dim\operatorname{Inv}_H(V_\lambda\otimes W)
\le\dim W.
\tag{2}
\]

This is the irreducible dimension decomposition of \(W\), restricted to the occurring internal types. A bound uniform for every normalized child multiplicity trace therefore removes the internal representation sums and leaves one factor \(\dim R\) at the parent. That factor is divided out in source (3). No child highest weight, external Casimir, or unaccounted representation dimension remains in the recursive product. The full fast factor includes all degrees and every fermion state; external central charge is not incorrectly restricted to even degrees.

The physical use requires the fixed product domain specified in the source. Let \(\mathcal D_1\times\mathcal D_2\) be invariant, contained in the internal cap, independent of the relative-center and fast coordinates, and containing the actual parent tube's internal-base projection. On the compact Dirichlet core, all normal-frame and fast dressing transformations preserve the internal base coordinate \(A\). Their sections may therefore be extended by zero into the comparison bundle over that fixed product and the complete fast fiber.

The local form inequality is established on the physical tube before this extension; derivative estimates are not reapplied outside its physical cone. The canonical internal operator on the comparison product is the sum of the two Dirichlet block operators on \(\mathcal D_i\), so its multiplicity heat trace factors into those two actual domain traces. The center operator is a direct integral over \(A\), and the reference Hermite projection is independent of \(A\). Consequently the projected heat argument and its form-core passage retain the child domains. Gauge invariance is required, but no additional spatial-rotation invariance or smooth boundary assumption is needed for Dirichlet core closure. Nor must the domains be star-shaped: the normal frame and dressing are defined on the full amplitude cap before restriction to the chosen domains.

This extension does not permit replacing a retained child trace by a subsequent estimate on an unrelated smaller tube. The next comparison must control the same \(\mathcal D_i\), by an actual cover or a valid larger comparison domain. The source states this compatibility requirement both before its parameter choice and in its final conditional hypothesis.

## Tree identity

For a full binary rank tree, every internal split satisfies \(n_v=k_v+l_v\), with \(k_v,l_v\ge1\). Summing the rank and square-rank differences gives

\[
\sum_{\ell}n_\ell=N,\qquad
|\mathcal I|=|\mathcal L|-1\le N-1,\qquad
2\sum_{v\in\mathcal I}k_vl_v
=N^2-\sum_\ell n_\ell^2.
\tag{3}
\]

These identities hold without a depth or balance restriction. They also give the useful fermion-dimension check

\[
N^2-1
=\sum_\ell(n_\ell^2-1)
+2\sum_{v\in\mathcal I}h_v+|\mathcal I|.
\tag{4}
\]

Each cross sector has \(16h_v\) complex fermions and each relative center has eight complex fermions. Thus the terminal fermion factors, the complete cross factors, and the \(256\) center factors account for the full original fermion dimension. No missing fermion multiplicity is concealed by the tree telescoping.

## Temperature profile

Use the source's constants \(0<\delta_0\le1/6\), \(b=1-3\delta_0\), and \(\gamma_v=(n_v/N)^{1/3}\). For \(a_v=n_v/k_v\ge2\), concavity of \(x^{1/3}\) gives

\[
\delta_v
=\delta_0\gamma_v\bigl[1-(1-a_v^{-1})^{1/3}\bigr],
\qquad
\frac{\delta_0\gamma_v}{3a_v}\le\delta_v\le\delta_0.
\tag{5}
\]

For either child \(w\), \(n_w\le l_v\), so \(\delta_v\le\delta_0(\gamma_v-\gamma_w)\). The sum on any root-to-vertex path is therefore at most \(\delta_0\). It follows that

\[
\beta_v
=\beta\prod_{u\text{ preceding }v}(1-3\delta_u)
\ge\beta\left(1-3\sum_{u\text{ preceding }v}\delta_u\right)
\ge b\beta.
\tag{6}
\]

The product inequality holds because every \(3\delta_u\) is nonnegative and their sum is at most \(1/2\). Also \(\beta_v\le\beta\). This proves source (7)–(8), including a chain of depth \(N-1\); no hidden logarithmic-depth assumption is used.

With \(r_v\ge L\max\{1,\gamma_va_v\}\) and \(L^3\ge3\cdot2^{24}/\delta_0\), put \(z=\gamma_va_v\). Since \(\max\{1,z^3\}\ge z\),

\[
\delta_vr_v^3
\ge\frac{\delta_0L^3}{3}
\frac{\gamma_v}{a_v}\max\{1,z^3\}
\ge\frac{\delta_0L^3}{3}\gamma_v^2
\ge2^{24}\gamma_v^3.
\tag{7}
\]

Here \(0<\gamma_v\le1\). Hence \(r_v>256\gamma_v\), and

\[
c_v=1-\frac{36\gamma_v^3}{r_v^3}
\ge1-\frac{36\delta_v}{2^{24}}
\ge1-\frac6{2^{24}}=c_0>0.
\tag{8}
\]

This checks source (5)–(9). Larger gaps improve the local scalar, fast, and center factors, but may increase the separate localization or chart cost.

## Interface cost

The scalar numerator is \(e_v=\gamma_v^3(n_v^2-1)\le\gamma_v^3n_v^2\). Using (5),

\[
\begin{aligned}
\frac{e_v}{\delta_vr_v^2}
&\le
\frac{3\gamma_v^2a_vn_v^2}
{\delta_0L^2\max\{1,\gamma_v^2a_v^2\}}\\
&\le\frac{3n_v^2}{\delta_0L^2a_v}
=\frac{3n_vk_v}{\delta_0L^2}
\le\frac{6h_v}{\delta_0L^2}.
\end{aligned}
\tag{9}
\]

The last step uses \(n_v=k_v+l_v\le2l_v\). Summing (9), using (3) and \(\beta_v\le\beta\), proves the exact stated constant

\[
\sum_{v\in\mathcal I}
\frac{222000\beta_ve_v}{\delta_vr_v^2}
\le\frac{666000\beta}{\delta_0L^2}N^2.
\tag{10}
\]

Since \(\coth x\) decreases, \(\beta_v\ge b\beta\), and \(r_v\ge L\), the fast factors obey

\[
\sum_v16h_v\log\coth(\beta_vr_v/32)
\le8N^2\log\coth(b\beta L/32).
\tag{11}
\]

For a center factor, \(2\sinh(x/2)=e^{x/2}(1-e^{-x})\). Therefore its inverse is at most \((1-e^{-x})^{-1}\), and \(x=\beta_vm\sqrt{c_v}\ge b\beta m\sqrt{c_0}\). Including the exact relative-center multiplicity \(256\), every node contributes at most \(\mathsf C_{\beta,m}\) from source (13). That number is strictly greater than one, so replacing \(|\mathcal I|\) by \(N-1\) is legitimate even when some original oscillator heat traces are below one.

Equations (10)–(11) and this center estimate prove source (10)–(14). They apply to arbitrary nonnegative terminal envelopes; no monotonicity of those envelopes in inverse temperature is assumed.

## Terminal ambient normalization

On the terminal cap, \(|A|^2\le9nM^2\). The Yukawa coefficient depends on the color rank \(n\), not on the ambient kinetic coefficient \(N\). Thus

\[
\|F_n(A)\|
\le\sqrt{32n(n^2-1)}\,|A|
\le12\sqrt2\,Mn\sqrt{n^2-1}
\le18Mn^2.
\tag{12}
\]

The first inequality is the original complete-fermion norm bound with rank \(n\). Dropping the nonnegative quartic and regulator leaves the scalar Dirichlet kinetic operator \(-\Delta/(2N)\), not \(-\Delta/(2n)\).

For a bounded domain \(E\subset\{|A|^2\le R^2\}\) of real dimension \(D\), positivity of the free Dirichlet kernel and the Gaussian majorant of its indicator give

\[
\begin{aligned}
\operatorname{Tr}e^{u\Delta_E/(2N)}
&\le\left(\frac{N}{2\pi u}\right)^{D/2}
\int_EdA\\
&\le e^{NR^2/u}\,2^{-D/2}
\le e^{NR^2/u}.
\end{aligned}
\tag{13}
\]

Take \(D=9(n^2-1)\) and \(R^2=9nM^2\). Min–max on the externally invariant subspace, followed by enlargement to the complete tensor product, contributes \((\dim R)2^{8(n^2-1)}\). Division by \(\dim R\) cancels the external factor. This proves source (18), uniformly for every nonzero finite-dimensional external representation and every \(m\ge0\).

Summing the logarithms of the terminal estimates gives

\[
\begin{aligned}
\sum_\ell\log B_{n_\ell}^{(N),M}(\beta_\ell)
&\le8\log2\sum_\ell(n_\ell^2-1)
+18\beta M\sum_\ell n_\ell^2
+\frac{9NM^2}{b\beta}\sum_\ell n_\ell\\
&\le
\left(8\log2+18\beta M+\frac{9M^2}{b\beta}\right)N^2.
\end{aligned}
\tag{14}
\]

Rank-one terminals have exact envelope one; applying the displayed larger numerical bound to them is harmless. The identity \(\sum_\ell n_\ell=N\) is essential for the ambient-\(N\) Gaussian term. This independently verifies source (15)–(20), without substituting an unrestricted terminal heat trace or a mass-dependent terminal cap.

## Label count

With \(q\) leaves, an ordered full binary tree has at most \(4^{q-1}\) shapes. Its ordered positive leaf ranks form a composition of \(N\), with \(\binom{N-1}{q-1}\) choices. Every internal rank is then determined. Hence the sum over \(q\) is exactly bounded by \(5^{N-1}\).

For prescribed ordered leaf ranks, assigning underlying distinct color labels has \(N!/\prod_\ell n_\ell!\le N!\) possibilities. At most \(KN^p\) additional choices per internal vertex therefore lead to source (22). Their logarithm is \(O_{K,p}(N\log N)\), which is subplanar.

For the minimum gaps, the parameter bounds used to absorb polynomial chart labels are

\[
r_v\le LN,\qquad
\delta_v^{-1}\le\frac{3a_v}{\delta_0\gamma_v}
=\frac{3N^{1/3}n_v^{2/3}}{\delta_0k_v}
\le\frac{3N}{\delta_0}.
\tag{15}
\]

These are counting bounds on parameters, not bounds on the number of actual coordinate charts or continuous branch choices. The source explicitly leaves the latter to a physical construction.

## Localization allowance

The source's generic sufficient allowance is the weighted sum \(\sum_v\beta_v\kappa_v\le\beta DN^2\). That is the correct exponent when localization is applied at the inherited inverse temperature. It does not replace a derivation of the localization inequality.

For the conditional cutoff bound in source (24), the coordinates at a rank-\(n_v\) node retain kinetic coefficient \(1/(2N)\). Since \(\gamma_v^3=n_v/N\),

\[
\frac1{2N}\frac{K_{\rm cut}}{w_v^2}
=\frac{K_{\rm cut}r_v}{2N\theta^2\gamma_v^3}
=\frac{K_{\rm cut}r_v}{2\theta^2n_v}.
\tag{16}
\]

This checks source (25), including the cancellation of the ambient \(N\). For minimum gaps,

\[
\frac{r_v}{n_v}
=L\max\{n_v^{-1},\gamma_v/k_v\}\le L,
\]
\[
\sum_v\beta_v\kappa_v
\le\frac{\beta K_{\rm cut}L}{2\theta^2}|\mathcal I|
\le\frac{\beta K_{\rm cut}L}{2\theta^2}(N-1).
\tag{17}
\]

The gradient hypothesis must concern the actual physical gradient in the node's input coordinates, including derivatives of branch selection and coordinate changes. It is not supplied by the numerical normal-cone width alone. With larger gaps, (17) is replaced by an explicit bound on \(\sum_v r_v/n_v\) or by the source's general allowance. These distinctions in source (23)–(26) are necessary and correctly retained.

## Conditional conclusion

If the actual localization produces at most \(e^{AN^2}\) assignments, if every contribution satisfies the stated compatible recurrence or its explicitly permitted alternative, and if every accumulated localization error satisfies the specified allowance, the recursive product and terminal estimates imply

\[
\frac{Z_{N,m,R}(\beta)}{\dim R}
\le
e^{[C_{\rm tree}(\beta)+A+\beta D]N^2}
\mathsf C_{\beta,m}^{N-1}.
\tag{18}
\]

This is source (27). For fixed positive \(m,\beta\), \((N-1)\log\mathsf C_{\beta,m}/N^2\to0\). Taking the rank upper limit therefore proves source (28) under exactly those cover hypotheses. The resulting right side is independent of \(m\), but no simultaneous estimate with \(m=m_N\to0\) is inferred.

The source uses a multiplicity trace on \((V_R^*\otimes\mathcal H_N)^{SU(N)}\), with \(\mathcal H_N\) explicitly the ambient space. The normalization is consistent with the local theorem; for an irreducible representation the full isotypic trace has one further factor \(\dim R\). Taking the trivial external representation yields the original physical singlet trace.

## Equation audit

| Source equation | Verdict and decisive check |
| --- | --- |
| (1)–(2) | Pass: positive integer rank decomposition, exact square-rank telescoping, and \(N-1\) bound on internal nodes. |
| (3)–(4) | Pass as the stated local recursive input: inherited ambient \(N\), scalar factor \(\gamma_v^3\), scaled fast cone, complete fast trace, and representation normalization. |
| (5)–(9) | Pass: cube-root concavity, telescoping along either child, and the stronger intermediate lower bound proportional to \(\gamma_v^2\). |
| (10)–(14) | Pass: interface weight \(6h_v/(\delta_0L^2)\), scalar constant \(666000\), complete fast cost, and center-factor enlargement using \(\mathsf C_{\beta,m}>1\). |
| (15)–(20) | Pass: bounded actual terminal domains, color-rank Yukawa norm, ambient-\(N\) heat kernel, normalized external trace, and total leaf cost. |
| (21)–(22) | Pass: ordered shapes, positive rank compositions, color-label overcount, and explicitly conditional polynomial chart choices. |
| (23)–(26) | Pass under the displayed physical localization hypothesis; no estimate of chart derivatives is inferred from tree combinatorics. |
| (27)–(28) | Pass under all listed physical-cover and domain-compatibility hypotheses; the mass factor disappears only after the fixed-mass rank upper limit. |

The audit found no mathematical correction to the tree budget. Arbitrary imbalance is allowed in every algebraic bound. The open work is the actual recursive cover: its injective branches, nested caps and retained child domains, complementary regions, assignment count, and complete physical localization gradients. This review supplies no global heat bound or conclusion about the prescribed full-sequence BFSS limits.
