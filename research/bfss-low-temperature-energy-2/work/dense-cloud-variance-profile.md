# Dense cloud variance profile

A dense nine-dimensional commuting grid has a vanishing minimum root gap as rank grows, yet its frozen normal heat and matrix width have uniform rank bounds. The relevant quantities are sums of inverse root lengths and their row profiles. In this example the completed frozen normal heat has logarithm \(O(N^2y^{-9})\), a suitably selected charged single-square heat has logarithm \(O(N^2y^{-4})\), and the completed normal Gaussian has operator-norm width \(O(y^{-1/2})\) at fixed positive temperature.

These results concern the exact frozen quadratic model on this specified cloud. They do not control the interacting Gibbs distribution. An explicit perturbation inside the weak Hilbert–Schmidt tube shows why that transfer cannot be inferred from the tube and a small quartic ratio alone.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The scalar frozen oscillator conventions are those of [single-spinor normal mass](single-spinor-normal-mass.md) and [spinor-averaged charged heat](spinor-averaged-charged-heat.md). The grid is the same geometric family used in the [thin-cover obstruction](commuting-cloud-cover.md); no proof of that obstruction is repeated. The new inverse-profile and heat estimates below are derived directly. The one external matrix norm input is identified where used. These deductions have not undergone independent review.

## Grid and inverse profile

Let \(m\ge2\), \(N=m^9\), and let the color labels be the midpoint grid of side \(D>0\) in \(\mathbb R^9\), with mesh \(h=D/m\). Write its centered vectors as \(c_a\), and put

\[
r_{ab}=|c_a-c_b|,\qquad a\ne b.
\tag{1}
\]

The commuting matrices \(C_I=\operatorname{diag}(c_a^I)\) are traceless. Their normalized radius is

\[
y_C^2=\frac1{2N}\sum_a|c_a|^2
=\frac38(D^2-h^2).
\tag{2}
\]

Thus \(D\) and \(y_C\) differ by fixed factors, uniformly in \(m\ge2\). The minimum root length is \(h=D N^{-1/9}\), which tends to zero at each fixed \(D\).

For every fixed \(0<p<9\), there is a constant \(C_p\), independent of \(D,m,a\), such that

\[
\boxed{
\max_a\frac1N\sum_{b\ne a}r_{ab}^{-p}
\le C_pD^{-p}.
}
\tag{3}
\]

To prove this, write \(c_b-c_a=h k\) with \(k\in\mathbb Z^9\), and group the nonzero offsets by \(l=|k|_\infty\). The number of offsets in the \(l\)-th shell is at most

\[
(2l+1)^9-(2l-1)^9\le C l^8.
\]

Since \(|k|\ge l\) and \(l\le m-1\),

\[
\sum_{b\ne a}r_{ab}^{-p}
\le C h^{-p}\sum_{l=1}^{m-1}l^{8-p}
\le C_p h^{-p}m^{9-p}
=C_pND^{-p}.
\tag{4}
\]

Boundary colors only remove offsets. In particular,

\[
\sum_{a<b}r_{ab}^{-p}\le C_pN^2D^{-p}.
\tag{5}
\]

For the off-diagonal orbit inertia, whose real root space has dimension two, (5) gives

\[
\operatorname{tr}\mathcal I_C^{-1}
=2\sum_{a<b}r_{ab}^{-2}
\le C N^2D^{-2}.
\tag{6}
\]

This is compatible with a small aggregate inverse-inertia cost despite the diverging norm \(\|\mathcal I_C^{-1}\|=h^{-2}\). No lower bound on the smallest gap is extracted from (6).

## Completed normal heat

Let \(\Phi(t)=\log\coth(t/2)\) for \(t>0\). It is positive and decreasing, grows only logarithmically at zero, and decays exponentially at infinity. The full completed scalar-center normal oscillator has ordinary trace

\[
Z_{\mathrm{comp}}(\beta,C)
=\prod_{a<b}\coth(\beta r_{ab}/2)^{16}.
\tag{7}
\]

The fermionic and bosonic zero-point terms cancel exactly. The trace in (7) includes all normal charge sectors. The separate diagonal fermion factor, if retained, contributes \(2^{8(N-1)}\).

For every \(u>0\),

\[
\sum_{l\ge1}l^8\Phi(ul)\le C u^{-9}.
\tag{8}
\]

Indeed, for \(x\in[l-1/2,l+1/2]\), \(l^8\le Cx^8\) and \(\Phi(ul)\le\Phi(2ux/3)\). The sum is bounded by a fixed multiple of
\(\int_0^\infty x^8\Phi(2ux/3)\,dx\).
After scaling, this is \(C u^{-9}\); the remaining integral is finite by the stated endpoint behavior.

The same lattice-shell count as in (4), followed by (8), proves

\[
\sum_{b\ne a}\Phi(\beta r_{ab})
\le C(\beta h)^{-9}.
\]

Consequently

\[
\boxed{
\log Z_{\mathrm{comp}}(\beta,C)
\le C N^2(\beta D)^{-9}.
}
\tag{9}
\]

This bound is uniform even when \(\beta h\) tends to zero. In particular the presence of arbitrarily soft individual oscillators does not force an extensive logarithm of the rank in the total frozen heat trace.

## Charged spinor selection without a minimum gap

For a unit spatial vector \(n\in S^8\), let
\(a_{ab}(n)=1-|n\cdot(c_a-c_b)/r_{ab}|\).
Choose any real unit spinor in the positive eigenspace of \(\Gamma(n)\). The two scalar-center charged frequencies are
\(r_{ab}(1\pm n\cdot(c_a-c_b)/r_{ab})\), each with multiplicity eight. The corresponding full trace is finite for almost every \(n\), and

\[
\log Z_n(\beta,C)
\le16\sum_{a<b}\Phi(\beta r_{ab}a_{ab}(n)).
\tag{10}
\]

For uniform \(n\), every \(a_{ab}\) has density
\(f(a)=35a^3(2-a)^3/16\) on \((0,1)\), as derived in [robust spinor selection](robust-spinor-selection.md). Thus

\[
\begin{aligned}
\int_{S^8}\Phi(z a_{ab}(n))\,dn
&\le\frac{35}{2}\int_0^1a^3\Phi(za)\,da\\
&\le C z^{-4}\int_0^\infty t^3\Phi(t)\,dt\\
&\le C z^{-4}.
\end{aligned}
\tag{11}
\]

The integral is finite at both endpoints. Averaging (10) and applying (5) at \(p=4\) gives

\[
\boxed{
\int_{S^8}\log Z_n(\beta,C)\,dn
\le C N^2(\beta D)^{-4}.
}
\tag{12}
\]

Hence for every \(\beta_0>0\), a single direction \(n_*\) can be chosen with

\[
\boxed{
Z_{n_*}(\beta,C)
\le\exp\!\left[C N^2(\beta_0D)^{-4}\right],
\qquad \beta\ge\beta_0.
}
\tag{13}
\]

The same choice works for all these inverse temperatures because each nonnegative frozen square has a decreasing heat trace. The estimate is for an average of logarithms and one favorable spinor; it is not an upper bound for the average of the traces.

Unlike a uniform-\(\beta r_{\min}\) estimate, (12) uses the actual distribution of root lengths. Its exponent four comes from the small-detuning density on \(S^8\), while the inverse-length sum remains integrable because the grid has dimension nine.

## Frozen Gaussian width

In the completed oscillator Gibbs state, the position law is centered Gaussian. For a root \(a<b\), its perpendicular normal coordinates have variance

\[
v_{ab}=\frac1{2Nr_{ab}}\coth(\beta r_{ab}/2)
\le \frac1{2Nr_{ab}}+\frac1{N\beta r_{ab}^2}.
\tag{14}
\]

For each original spatial matrix \(Y_I\), its upper-triangular entries are independent centered complex Gaussians; projection onto the perpendicular spatial plane can only reduce their individual variances. Different spatial matrices may be correlated, which is immaterial for the following finite sum over nine coordinates.

Let \(\sigma^2\) be the maximal sum of entry variances in one row, and \(\sigma_*^2\) the maximal entry variance. Equations (3), (14) imply

\[
\begin{aligned}
\sigma^2&\le C(D^{-1}+\beta^{-1}D^{-2}),\\
\sigma_*^2&\le C\left(D^{-1}N^{-8/9}
+\beta^{-1}D^{-2}N^{-7/9}\right).
\end{aligned}
\tag{15}
\]

The independent-entry Gaussian norm bound in [Bandeira–van Handel, arXiv:1408.6185v4, Theorem 3.1](https://arxiv.org/pdf/1408.6185v4) gives \(\mathbb E\|Y_I\|\le C(\sigma+\sigma_*\sqrt{\log N})\). To apply its real rectangular form, write the upper triangle as its real and imaginary parts and use \(Y_I=A_I+A_I^*\); both triangular parts have row and column variance bounded by (15). Therefore

\[
\boxed{
\mathbb E\max_{1\le I\le9}\|Y_I\|_{\mathrm{op}}
\le C\left(D^{-1/2}+\beta^{-1/2}D^{-1}\right),
}
\tag{16}
\]

uniformly in \(N=m^9\). The two finite-rank correction factors are
\(N^{-4/9}\sqrt{\log N}\) and \(N^{-7/18}\sqrt{\log N}\); both vanish as rank grows. This application uses only the stated Gaussian norm theorem, not an independence assumption between the nine matrices.

On every compact positive interval of \(\beta\), and for \(D\ge1\), the width in (16) is \(O(D^{-1/2})\). Thus a rank-independent normal matrix width can coexist with \(r_{\min}=D N^{-1/9}\to0\). Replacing the row profile by its largest variance would miss this effect.

## Hilbert–Schmidt spike inside the geometric tube

The preceding Gaussian conclusion is not deterministic. Choose adjacent grid colors \(a,b\) differing only in coordinate one, and put

\[
T=\frac{E_{ab}+E_{ba}}{\sqrt2},
\qquad
Y_2=tT,\quad Y_I=0\ (I\ne2),
\qquad t=\sqrt N\,D\delta.
\tag{17}
\]

Then \(\|T\|_{\mathrm{HS}}=1\), \(\|T\|_{\mathrm{op}}=1/\sqrt2\), and \(Y\) is perpendicular to the root direction. The tuple \(X=C+Y\) is traceless and lies at distance at most \(t\) from the commuting cone. In particular,

\[
\frac{|X-C|^2}{N D^2}=\delta^2,
\qquad
\|Y_2\|_{\mathrm{op}}=\sqrt{\frac N2}\,D\delta.
\tag{18}
\]

Only \([C_1,Y_2]\) contributes to the quartic potential. With the original BFSS normalization,

\[
\boxed{
\frac{V_N(C+Y)}{N^2}
=\frac{D^4\delta^2}{2}N^{-2/9}.
}
\tag{19}
\]

At fixed \(D,\delta>0\), the normalized quartic tends to zero while the normal operator norm in the fixed grid chart diverges. The normalized radius remains bounded by a constant times \(D^2(1+\delta^2)\).

This example lies inside the weak commuting Hilbert–Schmidt neighborhood but is not a typical frozen Gaussian configuration. It does not exclude an adaptive chart centered at a different nearest commuting tuple: diagonalizing the active two-color block can move the large excursion into new commuting centers. It shows only that the whole fixed-center Hilbert–Schmidt tube, even with a small actual quartic ratio, does not inherit (16).

## Consequence for a cover

The grid is already known to obstruct a pointwise cover by blocks with small internal diameter compared with every separating gap. Equations (3), (9), (12), (16) show that this geometric obstruction does not imply a large frozen thermal cost. A cover or operator argument that retains weighted root data can remain viable when a minimum-gap argument fails.

The missing step is to carry such weighted inverse-length and variance information through actual noncommuting normal dynamics, moving gauge coordinates and collision strata. Neither the grid estimates nor its Gaussian reference supplies that transfer. The spike (17) identifies why the existing Hilbert–Schmidt compression cannot be substituted for it. The result supports an all-root or variance-profile route; it is not a proof of the global angular heat bound or the ordered thermal proposition.

## Local density criterion

The grid computation extends to any finite cloud satisfying a uniform normalized ball-count bound. Let \(c_1,\ldots,c_N\in\mathbb R^9\) be distinct points, and suppose that there are \(D>0\), \(A\ge1\), and \(\nu>0\), independent of rank in the intended family, such that

\[
F_a(R):=\frac1N\#\{b\ne a:|c_b-c_a|\le R\}
\le A(R/D)^\nu,
\qquad 0<R\le D,\quad 1\le a\le N.
\tag{20}
\]

The same upper bound is automatic for \(R>D\), because \(F_a(R)\le1\) and \(A\ge1\). No upper bound on the cloud diameter is needed below. This is a local density hypothesis, stronger than a bound on its global second moment.

For \(0<p<\nu\), layer cake gives

\[
\begin{aligned}
\frac1N\sum_{b\ne a}r_{ab}^{-p}
&=p\int_0^\infty R^{-p-1}F_a(R)\,dR\\
&\le
\left(1+\frac{Ap}{\nu-p}\right)D^{-p}.
\end{aligned}
\tag{21}
\]

The first part of the integral uses (20) on \((0,D]\); the second uses \(F_a\le1\). Thus every inverse row moment strictly below the local density exponent is controlled. The grid satisfies (20) with \(\nu=9\) and a numerical \(A\): below its mesh the count is zero, and above it the lattice ball count is at most \(C(R/h)^9\).

The exact derivative of the thermal kernel is \(-\Phi'(t)=1/\sinh t\). Applying layer cake once more gives

\[
\begin{aligned}
\frac1N\sum_{b\ne a}\Phi(\beta r_{ab})
&=\int_0^\infty
\frac{\beta F_a(R)}{\sinh(\beta R)}\,dR\\
&\le A(\beta D)^{-\nu}
\int_0^\infty\frac{t^\nu}{\sinh t}\,dt.
\end{aligned}
\tag{22}
\]

The last integral is finite for every \(\nu>0\), because its integrand is \(O(t^{\nu-1})\) at zero and decays exponentially at infinity. Therefore the full completed frozen normal trace obeys

\[
\boxed{
\log Z_{\mathrm{comp}}(\beta,C)
\le C_{\nu,A}N^2(\beta D)^{-\nu}.
}
\tag{23}
\]

For \(\nu>4\), (11) and the \(p=4\) case of (21) additionally prove

\[
\boxed{
\int_{S^8}\log Z_n(\beta,C)\,dn
\le C_{\nu,A}N^2(\beta D)^{-4}.
}
\tag{24}
\]

As before, one spinor selected at \(\beta_0\) gives this upper bound with \(\beta_0\) in the right side for all \(\beta\ge\beta_0\). The criterion does not assume \(\beta r_{\min}\) is bounded below. For \(0<\nu\le4\), one can still obtain inverse-power bounds by using an exponent \(p<\min\{\nu,4\}\); equation (24) specifically uses \(\nu>4\).

There is also a general matrix-width consequence when \(\nu>2\). At the first nonzero jump of \(F_a\), condition (20) forces

\[
r_{ab}\ge D(AN)^{-1/\nu}\qquad(a\ne b).
\tag{25}
\]

If a pair has distance greater than \(D\), this inequality is automatic; otherwise it follows from \(F_a(r_{ab})\ge1/N\). Combining (14), (21) for \(p=1,2\), and (25) gives

\[
\begin{aligned}
\sigma^2
&\le C_{\nu,A}(D^{-1}+\beta^{-1}D^{-2}),\\
\sigma_*^2
&\le C_A\left[
D^{-1}N^{-1+1/\nu}
+\beta^{-1}D^{-2}N^{-1+2/\nu}
\right].
\end{aligned}
\tag{26}
\]

The same Gaussian matrix norm input used in (16) consequently yields

\[
\begin{aligned}
\mathbb E\max_I\|Y_I\|_{\mathrm{op}}
\le C_{\nu,A}\bigg[
&D^{-1/2}+\beta^{-1/2}D^{-1}\\
&+\sqrt{\log N}\left(
D^{-1/2}N^{-1/2+1/(2\nu)}
+\beta^{-1/2}D^{-1}N^{-1/2+1/\nu}
\right)\bigg].
\end{aligned}
\tag{27}
\]

Both finite-rank correction powers are negative when \(\nu>2\). Their products with \(\sqrt{\log N}\) are uniformly bounded and tend to zero. Hence

\[
\boxed{
\mathbb E\max_I\|Y_I\|_{\mathrm{op}}
\le C_{\nu,A}(D^{-1/2}+\beta^{-1/2}D^{-1}),
\qquad \nu>2.
}
\tag{28}
\]

Equations (21)–(28) isolate sufficient frozen geometric data: local density controls the heat cost, inverse inertia and normal variance profile without requiring a rank-independent smallest gap.

Exact collisions are excluded from (20). If several colors coincide, their nonzero atomic mass makes its right side tend to zero while its left side stays positive as \(R\downarrow0\). Such a group must instead be retained as an internal block. A weighted version of (20) can be imposed on the distinct block centers, with other-block ranks in the numerator, and gives the corresponding weighted pair estimates; it does not bound the unresolved internal block Hamiltonians.

Finally, neither a global radius bound nor exact commutativity guarantees a uniform constant \(A\). A dense cluster can contain almost all colors at arbitrarily small radius while distant colors carry the prescribed second moment. The criterion is therefore a candidate input for an actual thermal or multiscale argument, not a consequence of the available Hilbert–Schmidt commuting approximation. The operator and collision transfer remains open.
