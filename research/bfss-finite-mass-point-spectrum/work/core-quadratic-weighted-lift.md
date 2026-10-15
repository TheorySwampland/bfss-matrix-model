# Weighted curvature of the native physical lift

## Result

The actual physical mass lift constructed in the [preceding batch](core-quadratic-curvature-lift.md) has a small untruncated weighted-curvature moment. Its sharp canonical filter, slow correction, native complementary inverse and physical output are unchanged. The proof uses a weighted identity on the original minimal complementary domain and positivity of the ordinary physical canonical block forms.

Retain the parent parameters

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
\lambda=hs,\qquad \beta=\sqrt h,\quad
\alpha=s^{-1/2},\quad\delta=\beta/s.
\tag{1}
$$

For the fixed-rank split $k+\ell=N$, $1\le k\le K_a$, define scalar curvature weights

$$
\begin{gathered}
\kappa_A^2=\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2,
\qquad
\kappa_B^2=\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2,\\
\mathfrak W_A=\ell\kappa_A^2,\quad
\mathfrak W_B=k\kappa_B^2,\quad
\mathfrak W=\mathfrak W_A+\mathfrak W_B,
\qquad a_j=\sqrt{\mathfrak W_j},\quad a=\sqrt{\mathfrak W}.
\end{gathered}
\tag{2}
$$

Let $\mathscr L$ be the complete fixed-window lift of the preceding theorem, before its harmless scalar contraction normalization. It maps the ordinary physical canonical slow space into the actual transformed physical charge domain. The new operator-column estimates are

$$
\boxed{
\mathscr L^*\mathfrak W\mathscr L\le C_a s^{-2}I,
\qquad
\mathscr L^*\mathfrak W_A\mathscr L\le C_a\lambda I,
\qquad
\mathscr L^*\mathfrak W_B\mathscr L\le C_a s^{-2}I.
}
\tag{3}
$$

These are quadratic-form inequalities on the complete physical canonical $L^2$ input space. They require no small input energy: the fixed charge window already belongs to $\mathscr L$. They hold for the normalized lift as well. Multiplication by these scalar weights commutes with the density and graph Spin transforms, so (3) is an actual physical moment estimate after pullback.

For the original refined scalar observation, and also after its accepted selected-spinor synthesis, (3) gives

$$
\boxed{
\sum_\alpha\int\mathfrak W_\alpha(y)
\|\overline\psi^{\rm new}_\alpha(y)\|^2dy
\le C_a s^{-2}M_a,
}
\tag{4}
$$

with the peeled contribution bounded by $C_a\lambda M_a$. The output retains the preceding physical mass-energy estimate, including its leading-one mass-window form. No final cutoff in $\mathfrak W$ is introduced. Smallness of an untruncated moment does not assert pointwise curvature support.

This is a fifty-ninth-batch direct derivation. The unchanged mass-lift construction and the [physical child-potential interface](core-quadratic-covariant-source.md#physical-directional-source) are used at their accepted scopes. The new proof never infers a weighted moment or a charge form from an unweighted reconstruction error.

## Exact lifted vector

Fix one scalar label and selected spinor, with the same fixed radius, gap, Slater-graph and outer curvature buffers as the preceding theorem. The actual normalized cut Gaussian–Slater column is $J$, and

$$
P=JJ^*,\quad Q=I-P,\qquad
C=QD|_{\mathcal V},\quad K=C^\dagger,\qquad
CK=\Pi,\quad KC=I\text{ on }\mathcal V.
\tag{5}
$$

$\mathcal V$ is the original minimal physical complementary domain. The accepted singular gap and source bound are

$$
\|Cw\|\ge\gamma\|w\|,\quad
\gamma\asymp\sqrt{hs},\quad
\|K\|\le\gamma^{-1},\quad
\|B_0\|\le C\beta.
\tag{6}
$$

$B_0$ is the complete actual leading multiplication source on the full slow spinor space. Its phase, Gauss/density, graph and moving-vacuum contributions are retained. For every coefficient $g$ with the fixed safe compact slow support used below,

$$
d_g=(I-\Pi)B_0g,\qquad
\|d_g\|\le Ce^{-cs}\beta\|g\|.
\tag{7}
$$

This is the accepted native buffered-source estimate. It uses the output support of $B_0g$ and does not impose a boundary condition on its charge image.

Let $S$ be the ordinary physical canonical slow charge, $T_0=A_0-B_0^*KB_0$, and $V=T_0-S$. The three invariant slow cutoffs satisfy $\chi_1=1$ near $\operatorname{supp}\chi_0$ and $\chi_2=1$ near $\operatorname{supp}\chi_1$. All their supports are safely inside the original chart. For a physical canonical input $\zeta$, the exact preceding construction is

$$
\begin{gathered}
\tau=c_*\beta,\qquad E=\mathbf1_{[-\tau,\tau]}(S),\qquad
f=\chi_0E\zeta,\\
z=-S^{-1}(1-E)Vf,\qquad
\phi=f+\chi_1z,\qquad
w=KB_0\phi,\qquad
\Psi=J\phi-\chi_2w=\mathscr L\zeta.
\end{gathered}
\tag{8}
$$

The high-frequency inverse in (8) is the original bounded sharp spectral multiplier. Put $m=\|\zeta\|$ and $d=\|Sf\|$. Its accepted bounds include

$$
\begin{gathered}
d\le C\beta m,\quad
\|z\|\le Cm/s,\quad
\|Sz\|\le Cs^{-1}d+C\delta m,\\
\|\phi\|\le Cm,\qquad
\|S\phi\|\le(1+C/s)d+C\delta m\le C\beta m.
\end{gathered}
\tag{9}
$$

Both $f$ and $\phi$ are ordinary physical canonical graph vectors, with fixed safe compact slow support. The coefficient $\chi_1z=\phi-f$ has the same status. This domain fact permits application of the positive canonical block forms below. No such positivity is applied to the fast-valued vector $KB_0\phi$.

## Weighted native identity

Consider first a nonnegative invariant slow weight $b$ on a fixed safe neighborhood, with

$$
\|b\|_\infty\le A_N,\qquad
\|\nabla b\|_\infty\le L_N.
\tag{10}
$$

Let $\chi$ be one of the fixed slow cutoffs, equal to one on the support of $g$, and put $\widehat b=b\chi$. Its zero extension is bounded and Lipschitz, with gradient at most $C(A_N+L_N)$. The actual slow principal symbol is uniformly bounded on this chart and normal collar. Since scalar slow multiplication commutes with $Q$,

$$
\|[C,\widehat b]\|
=\|Q[D,\widehat b]Q\|
\le Ch(A_N+L_N).
\tag{11}
$$

This uses the real Clifford contraction of a single scalar gradient, without a trace over slow spinors or color coordinates.

Multiplication by $\widehat b$ preserves the original $\mathcal V$. Apply the product rule to native physical complementary compact core approximants and use (11) to pass to the $C$ graph closure. For a Lipschitz weight one can use smooth invariant approximations with the same derivative bound. In particular, for a curvature norm at its zero set, the approximations $\sqrt{\mathfrak W+\epsilon^2}-\epsilon$ have the required bounds and converge to $\sqrt{\mathfrak W}$. This domain argument introduces exactly the displayed $A_N,L_N$ factors and does not change the realization of $C$.

Let $w_g=KB_0g$. The identity $KC=I$ on that original domain gives

$$
\boxed{
\widehat b KB_0g
=KB_0(bg)-K(\widehat b d_g)
 +K[C,\widehat b]KB_0g.
}
\tag{12}
$$

Indeed $Cw_g=B_0g-d_g$ and $\widehat bB_0g=B_0(bg)$ because $B_0$ is a multiplication column. The range defect in (12) is retained explicitly. Neither $CK=I$ nor commutation of $\Pi$ with the weight is used.

Taking norms proves the general weighted source estimate

$$
\boxed{
\|b\chi KB_0g\|
\le C\frac\beta\gamma\|bg\|
 +C\frac{h(A_N+L_N)\beta}{\gamma^2}\|g\|
 +Ce^{-cs}\frac{A_N\beta}{\gamma}\|g\|.
}
\tag{13}
$$

The leading term uses the actual weighted source, instead of replacing it by the supremum of the weight times $\|g\|$.

## Rank budget of the weight

On the fixed Hilbert–Schmidt radius set, the commutator map has derivative

$$
d[A_i,A_j]=[dA_i,A_j]+[A_i,dA_j],\qquad
\|[X,Y]\|_{\rm HS}\le2\|X\|_{\rm HS}\|Y\|_{\rm op}.
\tag{14}
$$

There are only nine spatial directions. Therefore the supremum and Lipschitz budgets of $a_A,a_B,a$ are respectively $C\sqrt\ell$, $C\sqrt k$, and $C\sqrt N$. The same bounds apply to their products with the fixed cutoff. Writing $r_A=\ell$, $r_B=k$, equation (13) consequently gives

$$
\boxed{
\|a_j\chi KB_0g\|^2
\le\frac C s\|a_jg\|^2
 +C\frac{h r_j}{s^2}\|g\|^2+\mathrm{exp}\,\|g\|^2.
}
\tag{15}
$$

For the full weight this becomes

$$
\boxed{
\|a\chi KB_0g\|^2
\le\frac C s\|ag\|^2+C h\|g\|^2.
}
\tag{16}
$$

The explicit derivative contribution before simplification is $ChN/s^2$. Since $s^2\asymp N$, it is $O(h)$. The exponentially small term includes the polynomial weight supremum and is absorbed for sufficiently large $N$. This is the cancellation of rank factors needed for the weighted native inverse.

For the actual vector in (8), $J^*\chi_2Q=0$ remains true after scalar weighting. Thus there is also an exact two-sided weighted comparison:

$$
\boxed{
\|a\phi\|^2
\le\|a\Psi\|^2
=\|a\phi\|^2+\|a\chi_2KB_0\phi\|^2
\le(1+C/s)\|a\phi\|^2+Ch\|\phi\|^2.
}
\tag{17}
$$

It is a comparison of weighted norms. It does not compare the charge forms of arbitrary physical and canonical vectors.

## Ordinary physical block potential

For an ordinary physical canonical coefficient $v$ on the same bounded-radius set, the inherited canonical form is

$$
q_s[v]=q_A^{h,s}[v]+q_B^{h,s}[v]+q_0^h[v],
\qquad q_A,q_B,q_0\ge0.
\tag{18}
$$

The physical block Gauss constraints are part of this statement. Both blocks use the parent $h,s$; no child-rank normalization is performed. The accepted physical potential bounds, stated explicitly in equation (33) of the covariant-source note, are

$$
\begin{aligned}
s^2\|\kappa_Av\|^2
&\le C_K\bigl(q_A[v]+\lambda\|v\|^2\bigr),\\
s^2\|\kappa_Bv\|^2
&\le C\bigl(q_B[v]+\lambda\ell^{3/2}\|v\|^2\bigr).
\end{aligned}
\tag{19}
$$

The bulk power in (19) can be displayed without a trace over the many-body spinor module. For a traceless rank-$n$ tuple $X$ of bounded Hilbert–Schmidt radius, its one-particle adjoint Yukawa matrix has

$$
\|\mathsf M(X)\|_{\rm HS}^2\le Cn\sum_i\|X_i\|_{\rm HS}^2,
\qquad
\operatorname{rank}\mathsf M(X)\le Cn^2,
\qquad
\|\mathsf M(X)\|_1\le Cn^{3/2}.
\tag{20}
$$

The first bound uses the fixed spin trace and $\|\operatorname{ad}X\|_{\rm HS}^2=2n\|X\|_{\rm HS}^2$ on traceless color. The last is the Hilbert–Schmidt/trace-norm inequality. The centered fermionic quadratic operator has norm bounded by a fixed multiple of this one-particle trace norm. Its coefficient in the Hamiltonian is $\lambda$. Keeping the nonnegative kinetic term and moving this possible negative Yukawa contribution to the other side gives (19), with $k$ fixed for the first block.

The trace centers produce no curvature or adjoint Yukawa term. Their orthogonal removal decreases the Hilbert–Schmidt radius, while the relative-center form in (18) is free and nonnegative. A rank-one child has zero internal curvature. These observations retain all slow fermion components and the actual Gauss constraint in (19).

Multiplying the two potential bounds by their color weights gives the precise canonical weighted form estimate

$$
\begin{aligned}
\|av\|^2
\le{}&C\frac\ell{s^2}q_A[v]+C\frac k{s^2}q_B[v]\\
&+C\left(\frac{\lambda\ell}{s^2}
 +\frac{\lambda k\ell^{3/2}}{s^2}\right)\|v\|^2.
\end{aligned}
\tag{21}
$$

Here $\ell/s^2=O(1)$, $k/s^2=O_K(s^{-2})$, $\lambda\ell/s^2=O(\lambda)$, and $\lambda k\ell^{3/2}/s^2=O_K(s^{-2})$. Positivity in (18) therefore proves

$$
\boxed{\|av\|^2\le C\bigl(q_s[v]+s^{-2}\|v\|^2\bigr).}
\tag{22}
$$

This is a direct form inequality for the ordinary physical coefficient being estimated. It does not transfer a curvature moment through a spectral filter.

## Complete fixed-window column

Apply (22) to $f$ and $\phi$ in (8). Equations (9) give

$$
\|af\|^2+\|a\phi\|^2
\le C(d^2+s^{-2}m^2)
\le Cs^{-2}m^2.
\tag{23}
$$

The last step uses $d^2\le Chm^2$ and $h\ll s^{-2}$. Applying (17) then proves the full estimate in (3). In particular it holds for every input to the complete fixed-window map, independently of the input's original energy.

The separate block rates are useful. By (19), (9), and nonnegativity of the two block forms,

$$
\begin{aligned}
\|a_A\phi\|^2
&\le C\frac\ell{s^2}(h+\lambda)m^2\le C\lambda m^2,\\
\|a_B\phi\|^2
&\le C\frac k{s^2}(h+\lambda\ell^{3/2})m^2\le Cs^{-2}m^2.
\end{aligned}
\tag{24}
$$

The same statements hold for $f$. The weighted native fast correction is smaller:

$$
\boxed{
\|a_A\chi_2KB_0\phi\|^2\le Chm^2,
\qquad
\|a_B\chi_2KB_0\phi\|^2\le Cs^{-3}m^2.
}
\tag{25}
$$

Indeed (15) gives respectively $C\lambda/s+Ch\ell/s^2=O(h)$ and $Cs^{-3}+Chk/s^2=O(s^{-3})$. Adding the orthogonal vacuum contribution in (17) proves the split estimates in (3). Since $\ell\asymp s^2$ for fixed peeled rank and large $N$, the peeled estimate also says

$$
\|\kappa_A\mathscr L\zeta\|^2
\le C\frac\lambda\ell\|\zeta\|^2
\le C\frac h s\|\zeta\|^2.
\tag{26}
$$

This is an expectation bound on the complete lifted vector, rather than pointwise commutativity of its small block.

## Weighted slow correction

The same physical block estimate controls the actual sharp high-frequency correction itself. Set $v_h=\chi_1z=\phi-f$. Equation (9) and the fixed cutoff commutator give

$$
\|v_h\|\le Cm/s,\qquad
\|Sv_h\|\le C\delta m.
\tag{27}
$$

Its support and ordinary physical domain are the same as those of $\phi$. Apply (22) directly to $v_h$:

$$
\boxed{
\|a(\phi-f)\|^2
\le C(\delta^2+s^{-4})m^2\le Cs^{-4}m^2.
}
\tag{28}
$$

Thus no estimate of a commutator with the discontinuous projection $E$ is needed. The estimate concerns the specific canonical graph vector created by (8), using both its small norm and its small canonical form. It is not obtained by multiplying its unweighted error by the supremum of $\mathfrak W$.

The sharper split from (19) is

$$
\|a_A(\phi-f)\|^2\le C(h/s)m^2,
\qquad
\|a_B(\phi-f)\|^2\le Cs^{-4}m^2.
\tag{29}
$$

For the first line, $\delta^2+\lambda/s^2=O(h/s)$. For the second, the bulk potential allowance is multiplied by $\|v_h\|^2=O(s^{-2})m^2$.

Combining (25), (28), and the exact fast orthogonality gives

$$
\boxed{
\|a(\Psi-Jf)\|^2
=\|a(\phi-f)\|^2+\|a\chi_2KB_0\phi\|^2
\le Cs^{-3}m^2.
}
\tag{30}
$$

The accepted finite trial $Y$ is fiberwise, commutes with scalar slow weights, and has $\|Y\|^2\le C/s$. Hence $\|aYf\|^2\le Cs^{-3}m^2$ by (23), and

$$
\boxed{\|a[\Psi-(J-Y)f]\|^2\le Cs^{-3}m^2.}
\tag{31}
$$

The contraction normalization of the lift changes these weighted differences only by a term of squared size $O(s^{-4})m^2$. Thus (30)–(31) hold for the normalized output as well. They compare the new physical lift with its own canonical vacuum and finite-trial columns; they do not assert a weighted reconstruction error for the original input packet.

## Weighted returned coefficient

One further usable consequence retains the actual source and inverse. Write $R_0=B_0^*KB_0$ and $R_\chi=B_0^*\chi KB_0$. Multiplying (12) by $B_0^*$ gives

$$
\boxed{
aR_\chi g-R_0(ag)
=B_0^*K[C,a\chi]KB_0g-B_0^*K(a\chi d_g).
}
\tag{32}
$$

For the full curvature weight, its norm is at most

$$
C\frac{h\sqrt N\beta^2}{\gamma^2}\|g\|
 +\mathrm{exp}\,\|g\|
\le C(h\sqrt N/s)\|g\|+\mathrm{exp}\,\|g\|
\le Ch\|g\|.
\tag{33}
$$

If the weight is bounded Lipschitz throughout the native chart, the same calculation with $\chi$ omitted gives the buffered-source commutator bound $\|[a,R_0]g\|\le Ch\|g\|$. Otherwise (32) is the asserted compact-support identity. This estimate records a useful weighted inverse calculation even though the positive-form argument already closes the required moment.

## Actual physical row

All previous estimates are uniform in the actual selected scalar frame at fixed observation parameter. For an original refined output $\psi_{\alpha,g}$, take $\zeta=\eta_{\alpha,g}=J_{\alpha,g}^*\mathcal U_{\alpha,g}\psi_{\alpha,g}$, so that $\|\zeta\|\le\|\psi_{\alpha,g}\|$. The density unitary and graph Spin transform commute with $a(b)$ and preserve its weighted norm. Consequently the normalized original physical outputs satisfy

$$
\boxed{
\begin{aligned}
\sum_\alpha\int\|\sqrt{\mathfrak W_\alpha}\,
\psi_{\alpha,g}^{\rm new}\|^2dg&\le C_a s^{-2}M_a,\\
\sum_\alpha\int\|\sqrt{\mathfrak W_{A,\alpha}}\,
\psi_{\alpha,g}^{\rm new}\|^2dg&\le C_a\lambda M_a,\\
\sum_\alpha\int\|\sqrt{\mathfrak W_{B,\alpha}}\,
\psi_{\alpha,g}^{\rm new}\|^2dg&\le C_a s^{-2}M_a.
\end{aligned}
}
\tag{34}
$$

No cardinality factor from the continuous label or the rank partition is introduced. For fixed $\alpha$, the weights depend on its common slow background and are independent of the selected spinor label $g$. The globally contractive scalar synthesis row therefore obeys

$$
\left\|a_\alpha\int f_{\alpha,g}\psi_{\alpha,g}^{\rm new}dg\right\|^2
\le\int\|a_\alpha\psi_{\alpha,g}^{\rm new}\|^2dg.
\tag{35}
$$

This proves (4), and its split version, on the same synthesized physical row as in the preceding theorem. Only scalar multiplication and the contractive frame row are used in (35); no derivative of the weight is taken during synthesis.

The complete physical charge theorem from that construction remains valid on precisely these outputs. In particular, with original row energy $Q_a$, norm $M_a$, and original spectral input scale $e_N\le C_0h^{5/3}$,

$$
Q_{\rm new}\le Q_a+C_a h^{41/24}\|\psi\|^2
\le\left[e_N\|\mathcal R_a\Pi_{e_N}\|^2
+C_a h^{41/24}+e_a(N)\right]\|\psi\|^2.
\tag{36}
$$

The whole-row operator norm in (36) is retained. All sixteen original charges have this form energy on each resulting physical vector. The new weighted estimates require no additional energy payment because the map itself has not changed.

For example, (34) also yields the untruncated-moment tail estimate

$$
\sum_\alpha\int\|\mathbf1_{\{\mathfrak W_\alpha>t\}}
\psi_{\alpha,g}^{\rm new}\|^2dg
\le C_a\frac{s^{-2}}tM_a,\qquad t>0.
\tag{37}
$$

This is a probabilistic concentration statement for the existing output. It is not a new localization operation or a claim that the output vanishes outside that region.

## Scope and source

The closed new mechanism is the native weighted identity (12), with its original-domain product rule and retained range defect, combined with the ordinary physical block-potential estimate (21). It gives an untruncated curvature moment for the exact preceding physical lift. The weighted high correction (28) and weighted comparison (30)–(31) use its actual canonical graph form; none follows from unweighted norm closeness.

The companion [physical charge-graph reconstruction](core-quadratic-graph-reconstruction.md) controls the difference between this same physical lift and the original scalar observation in the mass-scaled charge graph norm. Its proof uses form polarization and the original scalar commutator row. The weighted estimate here is independent of that argument and can be retained on the same output alongside it.

The canonical filtered coefficient itself also satisfies (23). This is a direct positive-form estimate after filtering, independent of the earlier original-packet weighted moment. It provides a further valid input to the [paid curvature-collar construction](core-quadratic-curvature-collar.md), without changing that construction or its published proof.

The bounds are uniform at fixed observation geometry and fixed peeled rank. They give neither pointwise shrinking support, a positive original observation norm, a new exact physical spectral window, an exact commuting block family, nor a point-spectrum atom. They do not improve the unmodified finite-trial charge estimate by assigning a curvature factor to its derivative. A weighted reconstruction estimate for the original physical input, or a charge-graph comparison between arbitrary canonical and physical vectors, remains outside the conclusions proved here.

The exact unit ENTRY was reread in full at the start of this batch. One existing helper was reused for the native weighted-domain identity and its rank budgets, without further delegation. Its complete new temporary derivation, including its final weighted-correction continuation, was read before finalization. The companion new charge-graph reconstruction note was also read. The accepted physical potential, source, native domain and mass-lift results were used only at their displayed interfaces, without independent re-audit of unchanged arguments.

Only this new repository note was written. No external retrieval, numerical research computation, other research unit, partner-local or partner-linked source, excluded batch-30 input, final curvature cutoff, index edit, forum action or git operation was used. The new direct derivation remains subject to independent review.

## Sixtieth-batch continuation

The [sixtieth-batch internal dynamics](core-quadratic-cluster-dynamics.md) retains this ordinary canonical outer interface and derives a local internal chart, finite-rank connection and actual modified frozen selected gap. The full native differential inverse and ordinary terminal-child map remain open. The [physical cluster return](core-quadratic-cluster-return.md) separately uses the weighted physical moment to retain the original observation at critical radius.
