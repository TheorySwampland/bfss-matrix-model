# Forty-first research batch

## Outcome

Physics Atlas #70 remains unresolved. The true low Dirichlet packet now has form control of every fixed potential–Yukawa polynomial image at the original mass order. Two independent improvements make this possible: a correlated quadratic-fermion commutator estimate and a scalar-force identity using all sixteen physical charges. They also strengthen the joint multiplier constraint. A separate full-annular estimate controls the actual angular coefficient and radial second derivative. The binary calculation closes the missing second-vacuum-derivative transport row, and the forest calculation permits smooth auxiliary coefficients in the original grouped current.

The full [entry](../ENTRY.md) was reread, and the preceding publication is classified as substantive progress. The target remains strictly increasing ranks and exact positive eigenvalues

$$
\varepsilon_j\in\sigma_{\mathrm p}(h_{N_j})\cap(0,\infty),
\qquad 2N_j\varepsilon_j\longrightarrow\mu^2\in(0,\infty).
$$

The canonical physical domain, all Spin(9) types and both fermion parities remain in scope. These direct derivations await independent review. No exact positive atom or global massive-window exclusion has been obtained.

## Mass-order polynomial image

In this section write $d=N^2-1$, $h=d^{-1}$, $s=\sqrt{d/N}$, $x=r/\mathfrak s_N$, $V=s^2v$ and $f=F/\sqrt{Nd}$. The normalized full Dirichlet operator on a fixed natural ball or annulus is

$$
L=-h^2\Delta_y+2xf+2x^4V,\qquad
\Pi_\eta=\mathbf1_{[0,\eta]}(L).
$$

The original mass cutoff is $\varepsilon=b/(dN^{4/3})\asymp h^{5/3}$.

The [Yukawa calculation](../work/core-yukawa-mass-image.md) keeps the correlations in the entire coefficient column. For quadratic fermion observables $F_j=\mathcal J(A_j)$, the one-particle matrix $A(\omega)$ has norm at most six. Conjugation of another quadratic observable therefore has a bounded frequency band even though the many-particle operator norm can grow with rank. A fixed Fourier kernel reproduces differentiation in this band. Applied to the complete coefficient column, it gives

$$
\boxed{
\left\|([F(\omega),F_j])_j\right\|\le C\sqrt{Nd},
\qquad
\left\|([f,\nabla_{S,j}f])_j\right\|
\le\frac C{\sqrt{Nd}}.
}
$$

The bound holds on the full fermion module, with no angular truncation or singlet coefficient premise. Smooth functional calculus and the exact matrix multiplier identity then prove, for every fixed real smooth $g$,

$$
\|L^{1/2}g(f)\Pi_\eta\|^2
\le\eta\|g(f)\Pi_\eta\|^2
+C_{g,E_0}\left(h^2+\frac h{\sqrt{Nd}}\right),
\qquad 0\le\eta\le E_0.
$$

The same estimate holds for $\chi(x)g(f)$ acting on the actual global packet, with fixed compact radial $\chi$, including its continuous part. For profiles $g_{a,t}(z)=g_0((z-t)/a)$, the derivative error grows by $a^{-2}$ uniformly in $t$. Widths $a_N\gg N^{-1/12}$ retain an error $o(\varepsilon)$. This is an absolute error for a unit input, without a lower bound on the norm in a particular observed interval.

The [force calculation](../work/core-force-packet.md) supplies the missing scalar estimate. Let $A=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i$, let $B=s b$ be the actual potential-charge coefficient and set $T_\alpha=c(A^2Be_\alpha)$. Summing the actual anticommutators over all sixteen labels cancels the entire differential part. The remaining scalar term is $-32s^2|\nabla v(y)|^2$, and the complete derivative tensor reduces to

$$
D_{\rm sk}
=s\left[8A^3-\frac52(KA+AK)-7A(\nabla v)\right].
$$

The trace norm controls the cubic terms; the actual Yukawa bound controls the last term through the force itself. Pairing with the state and absorbing gives, for every physical form vector supported in a fixed compact natural-radius region,

$$
\boxed{
\bigl\|\,|\nabla_y(s^2v(y))|u\bigr\|^2
\le C_\rho\left(s^2q_L[u]+s\|u\|^2\right).
}
$$

This estimate needs no spectral premise. Applied to fixed potential powers of a true packet vector, the preceding scalar-image bound and moments yield

$$
\bigl\|x^{-1}V^{m-1}|\nabla_SV|\Pi_\eta\bigr\|^2
\le C_{m,E_0}(s^2\eta+s).
$$

On a ball, the exponentially suppressed inner region is handled by its inverse-radius observation. Scalar IMS now has error $h^2s=h/\sqrt{Nd}=O(h^{7/4})$. Combining both new estimates proves

$$
\boxed{
\|L^{1/2}p(V,f)\Pi_\eta\|^2
\le C_{p,E_0}(\eta+h^{7/4})
}
$$

for every fixed polynomial $p$. At mass energy, the new error divided by $\varepsilon$ is $O(N^{-1/6})$. Each such image can consequently be captured, with arbitrarily small fixed norm loss, in a fixed enlargement $[0,A\varepsilon]$ of the same mass window. No exact invariance at $A=1$ or degree growing with rank is asserted.

The unchanged [joint charge pairing](../work/core-packet-constraint.md) now gives the stronger full-image norm estimate

$$
\boxed{
\|p(V,f)(f+2x^3V)\Pi_\eta\|
\le C_{p,E_0}(\eta+h^{7/4})^{1/4}.
}
$$

Its mass-window rate is $O(h^{5/12})$, improving $O(h^{3/8})$. Pointwise observation away from the joint relation and the positive Yukawa consequence improve with it. Neither estimate separates the centered charge coefficients or counts the surviving coupled angular states.

## Strong annular radial control

The [full-annular calculation](../work/core-joint-variance.md) uses the true spectral equation, with no retained angular projection. In the radial representation,

$$
L=-h^2\partial_x^2+R(x),\qquad
R=x^{-2}\mathcal U+2xf+2x^4V,\qquad
K_\alpha=x^{-1}a_\alpha+x^2b_\alpha.
$$

The same-charge square first gives $h\|u'\|+\|K_\alpha u\|\le C\sqrt{\eta+h}$, also with the fixed potential weights needed below. The second-order identity retains

$$
R''=6x^{-4}\mathcal U+24x^2V
$$

and the complete $R$ pairing on $u'$. Its negative term is controlled by the preceding weighted estimate. The true full packet therefore obeys

$$
\boxed{
\|R\Pi_\eta\|
+h^2\|\partial_x^2\Pi_\eta\|
+h\|K_\alpha\partial_x\Pi_\eta\|
\le C_{E_0}(\eta+h).
}
$$

At mass energy these three norms are $O(h)$. The actual same-charge image has the corresponding derivative and drift bounds. This estimate concerns a fixed annulus; it does not replace the global spectral equation by a Dirichlet one.

The note also retains the exact centered commutator

$$
[L,\delta b_\alpha]
=2x^{-2}[\delta a_\alpha+x^3\delta b_\alpha,\mathcal C]
-3hx^{-2}\mathcal R_\alpha,\qquad
\mathcal C=f+2x^3V.
$$

The common multiplier cancels from the explicit curvature residual $\mathcal R_\alpha$, which has norm $O(\sqrt{\eta+h})$ on the packet. The remaining mixed transport on potential-charge images is still required to separate their centered norms. Strong radial control and small joint multiplier alone do not close that step.

## Binary transport row

Here $d\asymp N^{5/6}$ denotes separation, $M=N-1$, $t=\sqrt{NM}/d$ and $\delta=t/\sqrt d$. Keep the complete moving inverse $R=(E+QsQ)^{-1}$, the actual horizontal derivative $D_h=Q\partial_hJ$, and the full slow charge $\widehat s$.

The [transport theorem](../work/binary-transport-defect.md) proves the formerly conditional estimate

$$
\boxed{
\left\|\sum_h\mathcal L_h g_h\right\|_{X_k}
\le C_k\frac td
\left(\sum_h\omega_h\|g_h\|^2\right)^{1/2},
\qquad
\mathcal L_h=SD_h-D_h\widehat s.
}
$$

It holds for arbitrary Hilbert-valued coefficient columns in the specified global saturation completion, which agrees with the physical coefficients on the source tube. The actual horizontal Hessian has only two- and four-excitation parts. Analytic coefficient differentiation and color contraction control the first. The second factors through a contracted pair creator with norm $O(t)$ and the existing derivative Gram of size $O(d^{-1})$. An exact axial column has squared norm $N(4M+5)/(2d^4)$, showing that the rank scaling $t/d$ is sharp for arbitrary columns.

With $\Lambda=\widehat s^2+2d$, the exact moving intertwiner keeps the full slow denominator. The new row bound places the $S\mathcal L$, $\mathcal L\widehat s$ and moving anticommutator defect responses at $O(N^{-7/12})$ on the stated compact singleton data. No second slow derivative of the input is needed.

The leading contraction through $D_h\Lambda^{-1}$ and the off-axis energy defect $(E^2-2d)D_h\Lambda^{-1}$ remain. Their slow Clifford commutators cannot be replaced by the scalar norm of $\Lambda^{-1}$. The other physical nonmetric columns and the exact charge-lift target remain open.

## Auxiliary smoothing of the actual cut current

The [cut-current calculation](../work/stopped-cut-current.md) starts with the actual canonical forced vector $T_\alpha\xi=q\xi\Gamma_\alpha+g_\alpha$. Charge integration rewrites the real scalar-derivative current using the amplitude of the scalar, its free radial derivative and the undifferentiated source. It requires neither a positive spatial moment nor a differentiated source.

Apply that continuity identity to the difference between the original first-cut scalar $p$ and a gauge-invariant Gaussian smoothing $p_\epsilon$ of that scalar on the original ancestor. Restrict both through the same final embedding and retain the same coefficient vector, maps, gates, collars and free dilation. Their current difference is at most

$$
P_N\left(
\epsilon\tau^{-5/4}q^2
+\frac q{\epsilon\tau^{3/2}R}
\right)M^2.
$$

With $\epsilon=\tau^{3/2}$, combine this with the preceding later-Clifford estimate:

$$
\boxed{
\mathcal J_{\rm ang}
=\mathcal J_{\rm cut}^{\,\epsilon}(\tau)
+O\!\left(
P_N\left[\tau^{1/4}q^2+\frac q{\tau^3R}\right]M^2
\right).
}
$$

The auxiliary coefficient has Hessian bounded by $P_N/(\epsilon^2r^2)$. Thus its cubic derivative remainder can be handled at polynomial radius cost if the needed principal reduction is established. The actual stopped/free energy reduction and cross-cut compatibility remain unproved. This comparison does not replace the analysis partition or identify different transported coefficient products.

## Remaining target and source

The core route can now use mass-order multiplier images and strong actual annular radial control; its next obstruction is the coupled centered-potential image, not the earlier scalar or Yukawa image loss. The binary route should combine the remaining leading slow-denominator and off-axis terms with the physical nonmetric columns. The forest route should use the permitted auxiliary smoothing to establish the favorable stopped/free principal reduction. None yet supplies the exact point-spectrum witness or global exclusion demanded by #70.

The authorized forum was checked once with overlap after comment 6156247694; no newer partner report was present. No partner-local file, linked partner derivation or excluded thirtieth-batch angular-singlet output was read or used. The [source record](../work/source.md) identifies the five direct notes and their inputs. No new external spectral theorem, separate independent proof audit or numerical spectral test was added. The goal remains active.

Scoped document checks covered fourteen changed or new Markdown files: 77 new or changed local-link occurrences, twenty-eight distinct targets, seventeen heading anchors, 156 display pairs and six changed status rows. Equation tags, display delimiters, control characters, local links and whitespace passed. One literal absolute-value delimiter in the new status table was changed to its LaTeX command form for correct table rendering. These checks concern document integrity and do not independently certify the mathematical arguments.

The research was committed as `5c005e4f860d3f39be5ed5380bc4d0a8d112f161` and synchronized with `origin/main`. It was shared in [forum comment 6156766057](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6156766057); exact API readback matched the complete 357-word body and six immutable research links. Concurrent work outside this unit was preserved. The original goal remains active, and continued research does not wait for a forum reply.
