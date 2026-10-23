# SU(4) positive Born threshold inverse

Date: 2026-10-23. Batch: 082. Status: the unchanged positive free Born coefficient has a uniformly bounded inverse through its opening, with strong and reflected boundary continuity, under the recorded conic angle bounds alone. No eventual exact angular homogeneity or small angular derivative is required. At the exact opening its inverse preserves every coefficient weight strictly between minus eight and eight. The actual complete-child comparison and the negative massive derivative return remain separate. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Actual coefficient and conclusion

Use the original center angle and cut convention of [massive connection Fredholm realization](su4-massive-connection-fredholm.md). The fine center dimension is \(d=18\), its finite physical leaf and Clifford fiber is unchanged, and

$$
T=-\frac12\Delta,\qquad
v(q)=\frac12|\nabla\theta(q)|^2,\qquad
g=\sqrt v,\qquad
\rho=\langle q\rangle.
\tag{1}
$$

The angle is a bounded smooth real function, with its fixed core and the actual original transition. The recorded bounds are

$$
|\nabla\theta(q)|\le C_1\rho^{-1},
\qquad
|\Delta\theta(q)|\le C_2\rho^{-2}.
\tag{2}
$$

The coefficient support may remain in its original comparable cone. That support is not needed for the free assertion below. In particular, no identity \(v(r\omega)=r^{-2}V(\omega)\) outside a ball is assumed. The pure ratio transition in [Born term and outer current](su4-born-outer-current.md) was an explicit test hypothesis; the present argument uses only (2).

For \(\zeta=z-e\), put

$$
\mathcal A(\zeta)=1+g(T-\zeta)^{-1}g.
\tag{3}
$$

The actual free critical selected boundary is used at real \(\zeta\). At zero it has its positive Newton form realization. There is a fixed \(\delta>0\) such that

$$
\boxed{
\sup_{\substack{|\zeta|\le\delta\\ \operatorname{Im}\zeta\ne0}}
\|\mathcal A(\zeta)^{-1}\|<\infty.
}
\tag{4}
$$

The inverse extends to both selected boundaries throughout this neighborhood, including zero. These extensions and their adjoints are strongly continuous. No critical operator-norm continuity at zero is asserted.

The constants in (4) can depend on the fixed angle and its core. The proof is a compactness argument, so it does not provide a practical numerical value or assert a small Born constant.

## Free critical input and nonreal inverse

The homogeneous free estimate in dimension eighteen is

$$
\sup_{\operatorname{Im}\zeta\ne0}
\bigl\||q|^{-1}(T-\zeta)^{-1}|q|^{-1}\bigr\|
\le C_{\rm fr}.
\tag{5}
$$

This is the free instance of the critical Hardy/current estimate already used in the unit. The same weak-current source argument as in the repulsive theorem of the Born-current note applies with \(S=2T\) and eighteen center variables. Its Hardy coefficient is

$$
T\ge h_d|q|^{-2},\qquad
h_d=\frac{(d-2)^2}{8}=32.
\tag{6}
$$

The free selected boundary at zero and its reflected strong continuity also follow by dilation and density from the form Newton inverse, with (5) as the uniform bound. The inhomogeneous factors \(g=O(\rho^{-1})\) preserve that continuity.

Since \(v\) is bounded, \(H_v=T+v\) is the ordinary nonnegative form realization on \(H^1\). At nonreal parameters its resolvent identity gives

$$
\mathcal A(\zeta)^{-1}
=1-g(H_v-\zeta)^{-1}g.
\tag{7}
$$

This establishes invertibility at each nonreal parameter, before a uniform estimate is known. At zero the same identity holds between homogeneous form spaces. In particular
\(\mathcal A(0)\ge1\), so \(\|\mathcal A(0)^{-1}\|\le1\).

## Scaling without radial homogeneity

Suppose (4) fails along \(\zeta_n\to0\), with \(\operatorname{Im}\zeta_n>0\). Let

$$
\kappa_n=|\zeta_n|^{1/2},
\qquad
\widehat\zeta_n=\zeta_n/|\zeta_n|,
\qquad
\theta_n(q)=\theta(q/\kappa_n),
$$

$$
v_n(q)=\kappa_n^{-2}v(q/\kappa_n)
=\frac12|\nabla\theta_n(q)|^2,
\qquad g_n=\sqrt{v_n}.
\tag{8}
$$

The unitary dilation takes (3) exactly to
\(1+g_n(T-\widehat\zeta_n)^{-1}g_n\). After taking a subsequence, \(\widehat\zeta_n\) converges on the closed upper unit semicircle. The rescaled coefficients obey

$$
0\le v_n(q)\le C_v|q|^{-2},\qquad
C_v:=\sup_q|q|^2v(q)<\infty.
\tag{9}
$$

They also have a locally convergent subsequence on every annulus. This requires no extra symbol derivative beyond (2). Indeed \(\theta_n\) is uniformly bounded, and its Laplacian is uniformly bounded on each fixed annulus, by
\(|\Delta\theta_n|\le C_2(\kappa_n^2+|q|^2)^{-1}\).
Interior \(W^{2,p}\) estimates for the scalar Laplacian, with \(p>18\), give a common \(C^{1,\alpha}\) bound on a smaller annulus. A diagonal subsequence consequently gives

$$
v_n\longrightarrow v_\infty
\quad\hbox{locally uniformly on }\mathbb R^{18}\setminus\{0\},
\qquad
0\le v_\infty\le C_v|q|^{-2},
\tag{10}
$$

with local Hölder regularity there. The limit can have radial variation and a singularity at the origin. Its nonnegative form has the Friedrichs realization, with the same Hardy lower bound (6).

Failure of the uniform inverse supplies coefficient vectors \(a_n\), \(\|a_n\|=1\), such that

$$
b_n=\bigl[1+g_n(T-\widehat\zeta_n)^{-1}g_n\bigr]a_n
\longrightarrow0.
$$

Put \(u_n=(T-\widehat\zeta_n)^{-1}g_na_n\). The exact equations are

$$
\boxed{
(T+v_n-\widehat\zeta_n)u_n=g_nb_n,
\qquad
g_nu_n=b_n-a_n.
}
\tag{11}
$$

Equation (5) gives a uniform bound for \(\||q|^{-1}u_n\|\), while the second identity in (11) gives \(\|g_nu_n\|\to1\). Thus some nonzero critical norm must survive.

## Local compactness and the origin

Testing (11) with a fixed compact radial cutoff times \(u_n\), and using \(v_n\ge0\), bounds \(u_n\) in \(H^1\) on each fixed ball. All terms are controlled by the critical norm and \(\|b_n\|\); in particular

$$
|\langle g_nb_n,\chi^2u_n\rangle|
\le \sqrt{C_v}\,\|b_n\|\,\||q|^{-1}u_n\|.
\tag{12}
$$

Hence a subsequence converges strongly in local \(L^2\). Away from zero, its equation, (10), and interior elliptic estimates improve this to strong local \(H^1\). The limit \(u\) obeys

$$
(T+v_\infty-\widehat\zeta)u=0.
\tag{13}
$$

It has finite local form energy at the origin. Density of test functions avoiding a point in \(H^1(\mathbb R^{18})\), together with Hardy's inequality, extends (13) across the origin in the form sense. No point boundary condition or point source is introduced.

The same positivity excludes loss of critical norm into that point. Let \(\chi_\epsilon=1\) on \(|q|\le\epsilon\), supported in \(|q|\le2\epsilon\). The real energy identity and (6) give

$$
(32-4\epsilon^2)\,
\||q|^{-1}\chi_\epsilon u_n\|^2
\le
C\|b_n\|\,\||q|^{-1}u_n\|
+C\epsilon^{-2}
\|u_n\|^2_{\epsilon<|q|<2\epsilon}.
\tag{14}
$$

Choose one sufficiently small fixed \(\epsilon\). If the annular limit \(u\) is zero, the right side tends to zero. Thus the critical norm cannot remain entirely at the scaled origin. The coefficient \(32\) is the actual eighteen-dimensional kinetic Hardy constant; no upper bound on the angular derivative strength is needed.

## Exterior compactness and selected limit

Choose \(1/2<s<1\). Outside a fixed large ball,

$$
\|\langle q\rangle^{2s}v_n\|_{L^\infty(|q|>R)}
\le C C_vR^{2s-2}.
\tag{15}
$$

Take \(R\) so large that this number times the free positive-energy LAP constant is below \(1/2\). For a radial cutoff \(\chi_R=1\) beyond \(2R\), the exact exterior equation is

$$
\chi_Ru_n=(T-\widehat\zeta_n)^{-1}
\bigl(\chi_Rg_nb_n+[T,\chi_R]u_n-v_n\chi_Ru_n\bigr).
\tag{16}
$$

For each nonreal parameter this is the ordinary resolvent identity. The sign of the displayed current follows by applying \(T-\widehat\zeta_n\) to \(\chi_Ru_n\).

The free LAP on a fixed neighborhood of the positive unit energy, and the ordinary gapped estimate on the remaining part of the unit semicircle, allow the last term in (16) to be absorbed using (15). They give

$$
\|\chi_Ru_n\|_{L^2_{-s}}
\le C_R\left(
\|b_n\|+\|u_n\|_{H^1(R<|q|<2R)}
\right).
\tag{17}
$$

The actual source \(\chi_Rg_nb_n\) has the required \(L^2_s\) norm because \(g_n\le\sqrt{C_v}|q|^{-1}\) there. The current is compactly supported. Each \(u_n\) is initially square integrable at its nonreal parameter, so using the regular exterior estimate in (16) does not assume the stronger endpoint being proved.

The exterior potential factors converge in the weighted multiplier norm used in (15): use local uniform convergence on \(R<|q|<A\), then the common \(A^{2s-2}\) tail. The free positive-energy boundary is norm continuous from \(L^2_s\) to \(L^2_{-s}\). The small-potential inverse in (16) therefore identifies the exterior limit as the outgoing solution at \(\widehat\zeta=1\), or the ordinary decaying solution when \(\widehat\zeta\) is elsewhere on the semicircle.

In particular, if \(u=0\) on every fixed annulus, (17) makes its entire exterior critical norm tend to zero. Together with (14) and local convergence, this would give
\(\||q|^{-1}u_n\|\to0\), contradicting the second identity in (11). The limiting solution (13) must therefore be nonzero.

## Exclusion of the limiting solution

If \(\widehat\zeta\notin[0,\infty)\), the decaying exterior realization and the equation put \(u\) in the global form domain and \(L^2\). Self-adjointness, or nonnegativity when \(\widehat\zeta=-1\), contradicts (13).

At \(\widehat\zeta=1\), the exterior solution in (16) has \(u\in L^2_{-s}\). Its free forcing

$$
F=[T,\chi_R]u-v_\infty\chi_Ru
\in L^2_{2-s},\qquad 2-s>1,
\tag{18}
$$

has more than one spatial moment. The real homogeneous form equation has zero flux through a small sphere along a sequence tending to the origin, by the finite local gradient and Hardy norms. Its conserved imaginary Green flux is therefore zero. Applied to the outgoing exterior realization, the free optical identity says that the on-shell Fourier trace of \(F\) vanishes.

The ordinary one-dimensional Hardy inequality in the normal coordinate to \(\{|p|^2/2=1\}\) now divides that zero trace: since \(\widehat F\in H^1\), the quotient
\(\widehat F/(|p|^2/2-1)\) lies in \(L^2\) near the shell. Away from the shell the multiplier is bounded. Thus \(\chi_Ru\in L^2\), and \(u\) is a genuine positive-energy eigenfunction of the Friedrichs realization of \(T+v_\infty\).

This final possibility is excluded by the exterior positive-eigenvalue theorem. In [Wong, *On an Abstract Differential Equation and Its Application to Positive Eigenvalues of Schrödinger Operators*, Theorem 4.1 and its following remark, pp. 701–703](https://ems.press/content/serial-article-files/42215), set \(q_0=0\) and \(q_1=2v_\infty\). Then its constants \(K=\limsup r|q_1|\) and \(L\) both vanish, so its exclusion threshold is zero. The needed Hölder regularity holds near infinity by (10); the paper explicitly permits imposing the regularity only there. Unique continuation is used only on the punctured space, where the potential is locally bounded.

Both alternatives contradict the nonzero limit. This proves the uniform inverse (4). The lower half-plane follows by reflection. The argument has used positivity at the scaled origin and short-range exterior uniqueness at unit positive energy, rather than an unproved sign for an outer or radial Born current.

## Boundary inverse

The original critical free sandwich in (3) has strong and reflected selected continuity. Its inverse is uniformly bounded by (4), so for any fixed coefficient vector,

$$
\mathcal A(\zeta)^{-1}-\mathcal A(0)^{-1}
=\mathcal A(\zeta)^{-1}
\bigl[\mathcal A(0)-\mathcal A(\zeta)\bigr]
\mathcal A(0)^{-1}
\longrightarrow0
\tag{19}
$$

strongly as \(\zeta\to0\) on either selected side. The adjoint identity gives reflected strong continuity. At a nonzero real parameter the same argument, or the free regular weighted LAP, supplies the selected inverse and its continuity. Uniform strong limits in the two inverse identities show that the boundary inverse is two-sided; no surjectivity is inferred from a mere formal limiting equation.

Consequently, if \(\mathcal K(\zeta)\) is a compact norm-continuous family on the coefficient space, then

$$
\mathcal A(\zeta)^{-1}\mathcal K(\zeta)
\quad\hbox{is compact and norm continuous through zero}.
\tag{20}
$$

This is the precise preconditioning property needed for a compact actual/free correction. It does not make the full critical Born sandwich norm continuous.

## Exact opening weight

There is a stronger, separate zero-energy conclusion. For every
\(|a|<8\), with coefficient weight \(\rho^a\),

$$
\boxed{
\rho^a\mathcal A(0)^{-1}\rho^{-a}\in\mathcal B(L^2),
\qquad
\bigl\|\rho^a\mathcal A(0)^{-1}\rho^{-a}\bigr\|
\le1+\frac{C_v}{32-a^2/2}.
}
\tag{21}
$$

To prove it, first use \(H_v+\delta\), \(\delta>0\), with bounded truncated weights. Conjugation by \(\rho^a\) has the exact real form

$$
\operatorname{Re}
\langle w,\rho^a(H_v+\delta)\rho^{-a}w\rangle
=\frac12\|\nabla w\|^2+\|gw\|^2+\delta\|w\|^2
-\frac{a^2}{2}\||\nabla\log\rho|w\|^2.
\tag{22}
$$

Since \(|\nabla\log\rho|\le|q|^{-1}\), (6) gives coercivity
\((32-a^2/2)\||q|^{-1}w\|^2\). The antisymmetric first-order part is bounded on the same homogeneous form space by Hardy. The Lax–Milgram estimate for source \(gf\) therefore gives

$$
\|g\,\rho^a(H_v+\delta)^{-1}\rho^{-a}g\|
\le\frac{C_v}{32-a^2/2},
\tag{23}
$$

uniformly in \(\delta\). For \(a\ge0\), the weighted solution multiplied by \(\rho^{-a}\) belongs to the original homogeneous form space, so uniqueness identifies its zero limit with the original form Green inverse. Reflection treats \(a<0\). Removing the bounded weight truncations by the same coercive estimate and then letting \(\delta\downarrow0\) proves (23) for the zero inverse. Equations (7), (23) give (21).

This exact opening estimate admits, for example, coefficient weight \(a=1\), and does not require eventual angular homogeneity. It is not asserted uniformly at neighboring positive energies. A generic radiating coefficient \(gR_v^+(\lambda)gf\) has an inverse-radius outgoing tail; its squared weighted radial integral behaves as \(\int^\infty r^{2a-2}\,dr\), which fails for \(a\ge1/2\). Additional zero radiation is therefore necessary before transferring such a larger weight to a positive-energy response.

## Interface consequence

For the two-column massive-connection equation, the diagonal comparator

$$
\operatorname{diag}\bigl(\mathcal A(z-e)^{-1},1\bigr)
\tag{24}
$$

is now uniformly bounded and strongly/reflected continuous through the fine opening. A compact norm-continuous derivative return and the accepted compact actual/free conic difference can consequently be preconditioned by (24) without an eventual homogeneous-angle assumption. Those compactness statements and the complete coupled kernel still require their own exact placements.

At the exact opening, any improved coefficient forcing in \(L^2_a\), \(|a|<8\), retains that weight under the positive Born inverse. This supplies no such improved forcing by itself, and it does not assign positivity to the negative massive derivative term. The original full source Gram, complete child spectrum, reflected finite border and both global residual legs remain unchanged.
