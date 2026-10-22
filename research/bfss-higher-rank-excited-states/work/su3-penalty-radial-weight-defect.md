# SU(3) penalty radial weight defect

Date: 2026-10-22. Batch: 074. Status: the symmetric radial conjugation defect of the unchanged original proper penalty gains four spatial powers. The actual modified Hamiltonian consequently has the same exterior zero-Green weight interval as the original child. Its ground-reduced finite probe inverse has every positive spatial moment below one half, giving every additional inverse-energy exponent below one quarter and a corresponding numerical low-spectral power below \(5/4\). The ground tail is retained. No positive real-boundary Hölder or derivative estimate is inferred. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Literal radial kernel

Keep

$$
H=H_3=Q_3^2,\qquad
h=H+V,\qquad V=CC^*,\qquad
C=(C_{\mathrm{proper}},B_3)
\tag{1}
$$

with the complete original whole-band source and fixed probe. No normalized comparison penalty replaces \(V\). Each original proper column is
\[
C_a=I_{32,a}(\sqrt\gamma\,\iota_{\mathscr E}\otimes1_x).
\]
Its physical scalar cuts, frame transitions and exact density remain present.

In its intrinsic trace coordinates, the source kernel preserves the center \(x\), and

$$
\rho^2=1+|X_3|^2
=r_a^2+|B|^2+|Y|^2,\qquad
r_a^2=1+|C_a^{\mathrm{center}}|^2.
\tag{2}
$$

The center here is mass normalized; it is the usual source radius up to the fixed coordinate convention. The three terms are exactly orthogonal. Equal-label or gauge identifications preserve the center norm. On the original relative cone and fixed fast support, \(\rho\asymp r_a\). The actual source kernel is cut before leaving that cone.

For each fixed real \(t\), define the radial conjugate and its difference by

$$
C_{a,t}=\rho^tC_ar_a^{-t},\qquad
E_{a,t}=C_{a,t}-C_a.
\tag{3}
$$

The multiplier in the kernel of \(E_{a,t}\) is
\[
\left(1+\frac{|B|^2+|Y|^2}{r_a^2}\right)^{t/2}-1.
\]
Its absolute value is at most \(C_t r_a^{-2}(|B|^2+|Y|^2)\) on the fixed relative cone. The complete positive band has every fixed internal moment and the full fast section has its Gaussian moments. The original scalar cuts are bounded and commute with the physical radial weight. It follows, for each fixed admitted \(b\), that

$$
E_{a,t}:L_b^2(\text{source})\longrightarrow\mathcal H_{b+2}.
\tag{4}
$$

This calculation requires no derivative of a physical cutoff. The joint child multiplicities and every original frame row are retained.

There is a stronger exact symmetric cancellation. If \(\ell=\log(\rho/r_a)\), then
\[
e^{t\ell}+e^{-t\ell}-2=2(\cosh(t\ell)-1).
\]
Since \(|\ell|\le C(|B|^2+|Y|^2)/r_a^2\) on the kernel, the corresponding sum has the bound

$$
\boxed{
E_{a,t}+E_{a,-t}:
L_b^2(\text{source})\longrightarrow\mathcal H_{b+4}.
}
\tag{5}
$$

The fourth finite-band moment suffices. This cancellation occurs within each literal proper penalty kernel. It does not require a frame coisometry or a replacement of the source.

## Symmetric penalty defect

Let \(V_{\mathrm p}=C_{\mathrm{proper}}C_{\mathrm{proper}}^*\). Define the real radial conjugation defect

$$
K_t=\frac12\left(\rho^tV_{\mathrm p}\rho^{-t}
+\rho^{-t}V_{\mathrm p}\rho^t\right)-V_{\mathrm p}.
\tag{6}
$$

For one original row, \(\rho^tC_aC_a^*\rho^{-t}=C_{a,t}C_{a,-t}^*\). Therefore the exact expansion is

$$
\begin{aligned}
K_t=\frac12\sum_a\bigl\{&
(E_{a,t}+E_{a,-t})C_a^*
+C_a(E_{a,t}+E_{a,-t})^*\\
&+E_{a,t}E_{a,-t}^*
+E_{a,-t}E_{a,t}^*\bigr\}.
\end{aligned}
\tag{7}
$$

Both mixed terms and both quadratic terms remain in this formula. Equations (4)–(5), and their actual weighted adjoints, give

$$
\boxed{
K_t:\mathcal H_b\longrightarrow\mathcal H_{b+4},
\qquad
\|\rho^2K_t\rho^2\|<\infty.
}
\tag{8}
$$

For an exterior vector supported in \(\rho>R\), it follows that

$$
|\langle u,K_tu\rangle|
\le C_t\|\rho^{-2}u\|^2
\le C_tR^{-2}\|\rho^{-1}u\|^2.
\tag{9}
$$

The prescribed probe \(B_3\) has every fixed physical moment. Its contribution is estimated without a center-preserving assertion. For either sign,
\[
\|B_3^*\rho^{\pm t}u\|
\le\|\mathbf1_{\rho>R}\rho^{1\pm t}B_3\|
\,\|\rho^{-1}u\|.
\]
Its weighted bilinear form, and the unweighted \(B_3B_3^*\) term, are therefore smaller than \(C_{t,N}R^{-N}\|\rho^{-1}u\|^2\) for every fixed \(N\). Combining this with (9) proves for the full actual \(V\)

$$
\boxed{
\left|
\operatorname{Re}\langle\rho^{-t}u,V\rho^tu\rangle
-\langle u,Vu\rangle
\right|
\le\epsilon_t(R)\|\rho^{-1}u\|^2,\qquad
\epsilon_t(R)\longrightarrow0.
}
\tag{10}
$$

The source cross Gram is unchanged. Formula (10) uses the exact physical penalty \(CC^*\); it neither diagonalizes \(C^*C\) nor removes the finite probe.

## Exterior weighted inverse

The original [zero Green theorem](all-rank-zero-green.md), equation (2), gives for every \(\gamma<49/8\) a sufficiently large exterior radius with
\[
q_H[u]\ge\gamma\|\rho^{-1}u\|^2.
\]
Since \(V\ge0\), the same inequality holds for the complete form \(q_h\).

Let \(\mathfrak E_R^h\) be the completion of smooth physical tests supported in \(\{|X_3|>R\}\) for the norm \(q_h^{1/2}\). It has the actual minimal exterior realization, including the compression of the nonlocal penalty. Hardy controls its local distributional realization and its \(\rho^{-1}L^2\) norm.

For \(t\in\mathbb R\), consider on the core
\[
b_t^h(v,w)=q_h(\rho^{-t}v,\rho^tw).
\]
It is bounded on \(\mathfrak E_R^h\times\mathfrak E_R^h\). For the proper penalty, express its factors as \(C_{a,\pm t}=C_a+E_{a,\pm t}\): the \(C_a^*\) term is controlled by \(q_h^{1/2}\), and the \(E_{a,\pm t}^*\) terms by \(\|\rho^{-2}v\|\) and Hardy. The finite weighted probe factors are bounded by \(\|\rho^{-1}v\|\). The charge part uses the scalar Clifford product rule exactly as in the original theorem.

That product rule and (10) give

$$
\begin{aligned}
\operatorname{Re}b_t^h(v,v)
&\ge q_h[v]
-\left(\frac{t^2}{2}+\epsilon_t(R)\right)
\|\rho^{-1}v\|^2.
\end{aligned}
\tag{11}
$$

If \(|t|<7/2\), choose \(t^2/2<\gamma<49/8\), then enlarge \(R\) so that \(\epsilon_t(R)<\gamma-t^2/2\). Equation (11) is coercive on \(\mathfrak E_R^h\). One common radius works on a fixed compact interval of such \(t\).

Put \(t=q+1\) and define
\[
\mathfrak Z_q^h=\{u:\rho^{q+1}u\in\mathfrak E_R^h\},
\qquad
\mathfrak W_{q+2}^h=(\mathfrak Z_{-q-2}^h)^*.
\]
Its norm controls
\[
\|\rho^qu\|+\|\rho^{q+1}Q_3u\|.
\]
The local product rule uses the chosen physical supercharge \(Q_3\). The penalty graph is retained in the definition through \(\mathfrak E_R^h\).

Lax–Milgram now gives the actual exterior isomorphism

$$
\boxed{
h_R^{\mathrm D}:\mathfrak Z_q^h
\longrightarrow\mathfrak W_{q+2}^h,
\qquad -\frac92<q<\frac52.
}
\tag{12}
$$

In particular \(\mathcal H_{q+2}\subset\mathfrak W_{q+2}^h\), so its inverse obeys

$$
\|G_{R,q}^h(0)f\|_{\mathfrak Z_q^h}
\le C_{q,R}\|\rho^{q+2}f\|.
\tag{13}
$$

The inverses agree on common data. For \(q_1>q_2\), multiplication by \(\rho^{-(q_1-q_2)}\) is bounded on \(\mathfrak E_R^h\): the charge part follows from the scalar product rule and Hardy, and the proper and finite-probe parts follow from the same kernel bounds used above. Thus \(\mathfrak Z_{q_1}^h\subset\mathfrak Z_{q_2}^h\), and uniqueness proves compatibility.

## Actual global source qualification

Let \(u\in D(h)\) satisfy \(hu=f\), with \(u\in L^2\) and \(f\in\mathcal H_{q+2}\), where \(0\le q<5/2\). Choose a fixed smooth radial cutoff \(\zeta\), zero near the exterior boundary and one farther out. The exact equation is

$$
h(\zeta u)=\zeta f+[H,\zeta]u+[V,\zeta]u.
\tag{14}
$$

The differential current has bounded physical support and is locally square integrable by physical ellipticity. The proper penalty current also has bounded physical output support. Indeed, its kernel preserves \(x\), and both physical radii in that kernel are comparable to the same \(r_a\). If \(\zeta(X)\ne\zeta(X')\), both radii are bounded by a fixed multiple of the cutoff radius. The finite probe current has every fixed weight, by its actual column moments. Thus the right side of (14) belongs to \(\mathcal H_{q+2}\), with a bound by \(\|f\|_{\mathcal H_{q+2}}+\|u\|_{D(h)}\).

The vector \(\zeta u\) belongs initially to \(\mathfrak E_R^h=\mathfrak Z_{-1}^h\). Uniqueness there, and compatibility with (12), identify it with the inverse in (13). This proves the sourced weight improvement

$$
\boxed{
\|\rho^qu\|+\|\rho^{q+1}Q_3u\|
\le C_q\bigl(\|\rho^{q+2}f\|+\|u\|_{D(h)}\bigr),
\qquad 0\le q<\frac52,
}
\tag{15}
$$

where \(Q_3\) denotes the fixed physical supercharge used above. This is a zero-energy statement for the displayed inhomogeneous equation.

For an arbitrary ground-projected source, its right side must really have the stated moment. Let \(N=\mathbf1_{\{0\}}(h)\) and \(Q_h=1-N\). Positivity gives \(\ker h\subset\ker H\), so the established ground moments give only
\[
\rho^sN\in\mathcal B,\qquad s<5/2.
\]
Thus projection of a rapidly decreasing source can in general be controlled in \(\mathcal H_{q+2}\) only for \(q<1/2\). This limitation is not removed by the bare probe's positive spectral gap.

Combine (15) with the already proved unweighted inverse column in [penalty zero inverse column](su3-penalty-zero-inverse-column.md), equation (10). It follows that

$$
\boxed{
\rho^q h^{-1}Q_h\rho^{-q-2}\in\mathcal B,
\qquad
\rho^{q+1}Q_3h^{-1}Q_h\rho^{-q-2}\in\mathcal B,
\qquad 0\le q<\frac12.
}
\tag{16}
$$

The argument first uses sources in the ordinary inverse domain and then the unique bounded extension. For these sources the \(D(h)\) norm in (15) is controlled by the old inverse-column bound and its exact equation. No positive gap above \(N\) has been assumed.

## Finite dressed probe power

Keep the literal reflected probe and its true ground component:
\[
S(\lambda)=Q_d^\#(\lambda)B_3,\qquad
Z(\lambda)=h^{-1}Q_hS(\lambda),\qquad
Q_hS(\lambda)=hZ(\lambda).
\]
The finite column \(S(\lambda)\) is analytic in every prescribed physical source weight on its fixed fast-parameter disk. Equations (15)–(16) prove, uniformly on a smaller closed disk,

$$
\boxed{
Z(\lambda):\mathbb C^m\longrightarrow\mathcal H_q,
\qquad 0\le q<\frac12.
}
\tag{17}
$$

The corresponding weighted charge bound is the one in (16). Each fixed fast-parameter derivative has the same bounds and analyticity. The actual term \(NS(\lambda)\) remains the principal ground free-center coordinate; it has not been discarded in obtaining (17).

There is a numerical spectral consequence. The critical modified zero bound already gives
\[
h^{-1/2}Q_h\rho^{-1}\in\mathcal B.
\]
Complex interpolation with the bounded order-zero endpoint gives, in the literal order,

$$
h^{-\theta/2}Q_h\rho^{-\theta}\in\mathcal B,
\qquad 0\le\theta\le1.
\tag{18}
$$

For example apply the three-lines argument to \(h^{-z/2}Q_h\rho^{-z}\), initially with harmless spectral cutoffs and then with their uniform bounds. On the vertical boundary lines the imaginary powers are unitary in their respective Hilbert spaces. No spatial weight is commuted through \(Q_h\).

Apply (18) with \(\theta=q<1/2\) to \(\rho^qZ(\lambda)\). Since \(Q_hZ=Z\), one obtains the actual extra inverse-energy factor

$$
\boxed{
h^{-1-\eta}Q_hS(\lambda)\in
\mathcal B(\mathbb C^m,\mathscr H_3),
\qquad 0\le\eta<\frac14.
}
\tag{19}
$$

All constants are for a fixed \(\eta\); the endpoint \(1/4\) is not asserted. The same conclusion holds for each prescribed finite fast-parameter derivative.

For \(E_\delta=\mathbf1_{(0,\delta]}(h)\), (19) gives

$$
\boxed{
\|E_\delta S(\lambda)\|\le C_\eta\delta^{1+\eta},
\qquad 0\le\eta<\frac14.
}
\tag{20}
$$

The finite continuous source family gives \(o(\delta^{1+\eta})\) for every fixed admissible \(\eta\), by the same compact-image argument used in the earlier inverse-column note. In dyadic form, with \(\delta_j=2^{-j}\delta_*\),

$$
\sum_j\delta_j^{-2-2\eta}
\|\mathbf1_{(\delta_j/2,\delta_j]}(h)S(\lambda)\|_{\mathrm{HS}}^2
\le\|h^{-1-\eta}Q_hS(\lambda)\|_{\mathrm{HS}}^2.
\tag{21}
$$

This is a numerical improvement of the previous small-o linear spectral budget. The bare \(B_3\) still has its exact positive spectral gap, so all sufficiently low positive mass in (20)–(21) is the original dressed column. The complete source metric, every positive point coordinate and the ground free-center coordinate remain unchanged.

The result supplies actual extra inverse-energy regularity of this finite source. Spectral mass bounds alone do not control its variation on each small positive real shell. Therefore (19)–(21) are not a positive-boundary Hölder estimate or an estimate for the full real-axis squared resolvent.
