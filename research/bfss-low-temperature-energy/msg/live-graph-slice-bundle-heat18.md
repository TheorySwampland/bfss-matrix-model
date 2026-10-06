# Direct bundle heat comparison

## Result and boundary

A unitary connection does not require a choice of moving oscillator or Clifford eigenvectors to control the heat trace. A direct form theorem bounds the complete bundle heat trace by the scalar base heat diagonal times the original fiber heat trace. The theorem holds for infinite-dimensional fibers and for varying Dirichlet caps, represented by their zero-extended fiber semigroups. Its proof uses finite Trotter products, Schatten Hölder, and the strong product formula for closed forms. It does not assume a positive fermionic path weight.

Applied conditionally to the [complete frozen graph theorem](../work/sparse-root-graph-frozen-heat.md), this gives a local singlet heat inequality once an actual physical isometry and form lower comparison have been supplied. The leading candidate orbit density can be handled without an extensive entropy factor. The unresolved physical input is the actual quotient domain, covariant identification of the retained interaction, and a bound on the derivative of the residual density. Merely bounding the density above and below is insufficient.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [slice task](live-graph-slice-task18.md) were read. Frozen sources are used as inputs and remain unchanged. The geometric interface is developed separately in [moving normal bundle and density condition](live-graph-bundle-geometry18.md). An independent analytical checker verified the infinite-fiber trace proof, including its nondense-form limit; the geometric branch independently checked the density and mass coefficients below.

## Abstract fiber form

Let \(M\) be a sigma-finite base measure space with measure \(\mu\), and let \(\mathcal K\) be a separable Hilbert space. Local measurable trivializations suffice for a Hilbert bundle; write

\[
\mathscr H=L^2(M,\mu;\mathcal K).
\]

Let \(a\) be a densely defined nonnegative closed form, with self-adjoint operator \(A\). Assume its semigroup has an operator kernel \(K_t(x,y)\) satisfying

\[
\|K_t(x,y)\|_{\mathcal K\to\mathcal K}\le k_t(x,y),
\qquad t>0,
\tag{1}
\]

where \(k_t\) is a nonnegative symmetric scalar heat kernel relative to the same measure \(\mu\), with the semigroup composition law. Its diagonal means the canonical semigroup diagonal
\(k_t(x,x)=\int_M k_{t/2}(x,y)^2\,d\mu(y)\), not an arbitrary version on a measure-zero diagonal; continuous geometric heat kernels have this convention automatically. Assume this diagonal is finite almost everywhere and locally integrable along a sigma-finite exhaustion. A covariant base Laplacian with metric-unitary transport is the intended example; this is a domination assumption on its actual closed realization.

For almost every \(x\), let \(\mathcal K_x\subset\mathcal K\) be a closed subspace with inclusion \(\iota_x\), and let \(h_x\) be a measurable family of self-adjoint operators on \(\mathcal K_x\), with a common lower bound \(-C\). Define

\[
Q_t(x)=\iota_x e^{-t h_x}\iota_x^*,
\qquad
Z_x(t)=\operatorname{tr}_{\mathcal K_x}e^{-t h_x}.
\tag{2}
\]

The zero extension in (2) is essential when the fibers contain a Dirichlet cap. The strong limit of \(Q_t(x)\) as \(t\downarrow0\) is the projection onto \(\mathcal K_x\), rather than the identity on the ambient fiber.

Let \(b\) be the closed, possibly nondensely defined, direct-integral form associated with the family \(h_x\). Its domain consists of sections taking values in the fiber form domains, with finite integrated form norm. The sum \(a+b\) is closed and semibounded on its intersection domain. Let \(H\) be its self-adjoint operator on

\[
\mathscr H_0=\overline{D(a)\cap D(b)}^{\,\mathscr H}.
\tag{3}
\]

All traces below are extended nonnegative traces. The main estimate is

\[
\boxed{
\operatorname{Tr}_{\mathscr H_0}e^{-\beta H}
\le
\int_M k_\beta(x,x)Z_x(\beta)\,d\mu(x).
}
\tag{4}
\]

In particular, a finite right side proves that the full bundle heat operator is trace class. No finite-dimensional fiber cutoff appears in (4).

## Finite product proof

Adding \(C\) to every fiber operator reduces the proof to \(h_x\ge0\); the resulting common exponential factor cancels from the final inequality. Put \(S_t=e^{-tA}\), and also write \(Q_t\) for multiplication by the operators in (2). For an integer \(m\ge2\), set \(t=\beta/m\) and

\[
\mathcal T_m=(S_{t/2}Q_tS_{t/2})^m.
\tag{5}
\]

These are positive operators. The trace of (5) equals the extended trace of \((Q_t^{1/2}S_tQ_t^{1/2})^m\), since the two operators inside the powers are \(XX^*\) and \(X^*X\) for \(X=S_{t/2}Q_t^{1/2}\).

First make this cyclic-kernel calculation finite. Choose finite-rank fiber projections \(P_\ell\uparrow I\) and base sets \(E_\ell\uparrow M\) of finite measure on which \(k_t(x,x)\) is bounded. With \(F_\ell=1_{E_\ell}\otimes P_\ell\), put

\[
S_\ell=F_\ell S_tF_\ell,\qquad
Q_\ell=F_\ell Q_tF_\ell,\qquad
R_\ell=Q_\ell^{1/2}S_\ell Q_\ell^{1/2}.
\tag{6}
\]

The local operator \(S_\ell\) is trace class because

\[
\operatorname{Tr}S_\ell
=\|S_{t/2}F_\ell\|_{\mathrm{HS}}^2
\le \operatorname{rank}(P_\ell)
\int_{E_\ell}k_t(x,x)\,d\mu(x)<\infty.
\tag{7}
\]

Here (1), followed by scalar heat-kernel composition, bounds the Hilbert--Schmidt integral. Thus \(R_\ell\) is trace class as well. Scalar Cauchy--Schwarz bounds \(k_t\) on \(E_\ell\times E_\ell\), justifying the finite-rank cyclic kernel formula for \(\operatorname{Tr}R_\ell^m\).

Write \(x_{m+1}=x_1\). Schatten Hölder and (1) bound the absolute value of its cyclic integrand by

\[
\prod_{j=1}^{m}k_t(x_j,x_{j+1})
\prod_{j=1}^{m}
\|P_\ell Q_t(x_j)P_\ell\|_{\mathfrak S_m}
\le
\prod_{j=1}^{m}k_t(x_j,x_{j+1})
\prod_{j=1}^{m}Z_{x_j}(\beta)^{1/m}.
\tag{8}
\]

The last step uses contraction of Schatten norms under compression and \(Q_t(x)^m=Q_\beta(x)\). It does not assert that a power of a compressed operator equals the compression of that power. There is no sign condition on the cyclic internal trace; its absolute value is what is estimated.

Arithmetic--geometric mean gives
\(\prod_j Z_{x_j}(\beta)^{1/m}\le m^{-1}\sum_jZ_{x_j}(\beta)\).
After extending the nonnegative integrals from \(E_\ell\) to \(M\), cyclic symmetry and the scalar semigroup law give

\[
\operatorname{Tr}R_\ell^m
\le
\int_M k_\beta(x,x)Z_x(\beta)\,d\mu(x).
\tag{9}
\]

If the right side is infinite the desired result is immediate. Otherwise \(Z_x(\beta)\) is finite almost everywhere that matters to this integral, and (8) can first be used there and then extended by monotone truncation. In the intended application every fiber heat operator is trace class.

As \(\ell\to\infty\), the positive bounded operators \(R_\ell\) converge strongly to \(Q_t^{1/2}S_tQ_t^{1/2}\). Positive-trace lower semicontinuity therefore proves the same bound for \(\operatorname{Tr}\mathcal T_m\).

The product formula remains valid for nondensely defined closed forms: the limit semigroup is zero on the orthogonal complement of the closure of the sum-form domain. This precise version is stated in [Arendt--Ulm, Theorem 5](https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.020/arendt/downloads/pubbib/short/1997-AreUlm-TrtPrdFrmPrj.pdf). In particular,

\[
(Q_{\beta/m}S_{\beta/m})^m
\longrightarrow e^{-\beta H}P_0
\quad\text{strongly},
\tag{10}
\]

where \(P_0\) projects onto \(\mathscr H_0\). The symmetric products (5) have the same strong limit. Indeed,

\[
\mathcal T_mS_{t/2}
=S_{t/2}(Q_tS_t)^m,
\]

and \(S_{t/2}\to I\) strongly, while all these products are contractions. A final application of positive-trace lower semicontinuity proves (4). This also explains why no raw partial-trace replacement of a covariant kinetic operator is used.

## Unitary connection and moving cap

The normal bundle \(\mathcal Y_D\) has the metric connection \(P_Dd\). A local real orthonormal frame \(R(B)\) yields skew matrices \(\omega_a=R^*\partial_aR\) and horizontal derivatives

\[
\mathcal D_a
=\partial_a-(\omega_a y)\cdot\nabla_y+\mathcal A_a,
\qquad \mathcal A_a^*=-\mathcal A_a,
\tag{11}
\]

where a genuine physical orbital fermion connection, if supplied by the reduction, may be included in \(\mathcal A_a\). The normal-frame transport is orthogonal in finite-dimensional normal space, and its pullback is unitary on the entire \(L^2\) fast fiber. The finite Clifford transport is also unitary on the complete Clifford module. The infinitesimal angular generators on \(L^2\) are unbounded; one must use their geometric transport or their closed differential form, rather than assume bounded operator-valued coefficients.

For a smooth geometric connection of this kind, the identity
\(\partial_a\|u(B)\|_{\mathcal K}^2=2\operatorname{Re}\langle u,\mathcal D_au\rangle\)
on the common compact core gives the vector-valued Kato inequality. Its resolvent proof, using the regularized polar test \(u/\sqrt{\|u\|^2+\epsilon^2}\), and the semigroup limit give

\[
\|(e^{-tA_\nabla}u)(B)\|_{\mathcal K}
\le (e^{-tA_{\mathrm{sc}}}\|u\|_{\mathcal K})(B).
\tag{12}
\]

Equivalently, geometric parallel transport gives the covariant heat kernel as the scalar bridge kernel times an average of unitary transports. This establishes (1) for the corresponding closed covariant form. Only this connection transport is unitary; no positivity of an internal fermionic time-ordered weight is asserted. If a proposed connection is specified only by formal skew coefficients, its closed realization and (12) still need proof.

The affine lift caused by the actual translation \(Y=Z-s(B)\) is likewise divergence-free in the flat fiber and has unitary transport. Which translation connection and which already-budgeted kinetic penalty remain in the physical form must be determined once; the theorem does not authorize paying or deleting that penalty a second time.

Normal parallel transport generally does not preserve the matrix Gram cap. The correct ambient fiber is the full normal \(L^2\) space, and \(h_B\) is the actual Dirichlet operator on the cap in that fiber. Its heat operator is zero-extended as in (2). Equation (10) alternates ambient unitary connection diffusion and the capped fiber semigroup, so no derivative of a cap eigenbasis is introduced.

For an irregular moving boundary, the abstract sum form need not equal a geometrically prescribed Dirichlet form. Equality is unnecessary for an upper trace bound: it suffices that the physical Dirichlet form be a restriction of the sum form, under an isometry. Zero extension of a compact smooth core in an actual open total cap is the relevant starting point; passage to closures must retain that inclusion. A support-only wall can miss a measure-zero slit, and a finite scalar wall on an infinite-dimensional complement can have infinite heat trace. Neither shortcut is used here.

In particular, a maximal weighted weak-Sobolev comparator on a chart does not automatically have the required Dirichlet inclusion: a chart boundary can be artificial, and its sections need not vanish there. Replacing that comparator by the frozen Dirichlet fiber operator would generally increase the lower comparator and is not justified by the heat theorem.

There is a concrete sufficient core mechanism. Let \(x=(B,Y)\), let \(k\) denote an orbit-chart integration variable with a fixed reference measure, and suppose an actual localization produces
\[
W(x)=\int |\chi(x,k)\sqrt{J(x,k)}|^2\,dk
\]
with smooth compactly supported \(\chi\) lying strictly inside the actual total cap and chart. Assume also that \(g(x,k)=\chi(x,k)\sqrt{J(x,k)}\) belongs to \(H^1_x(L^2_k)\) on that support, with finite derivative integral; a smooth positive \(J\) on the compact support suffices. Hilbert-space norm differentiation gives
\[
|\partial\sqrt W(x)|^2
\le\int|\partial(\chi\sqrt J)(x,k)|^2\,dk.
\]
Thus for a smooth physical core pullback \(f\), the section \(u=\sqrt W f\) has an \(H^1\) zero extension with compact support inside that cap. The same inequality holds after contracting the derivatives with the same positive, \(x\)-dependent coefficient matrix on both sides. It supplies the initial form-domain inclusion if the actual isometry has this form. A coercive lower comparison on the core then passes the inclusion to its form closure, by completeness of the closed sum-form norm. The needed cutoff support, pullback regularity, and quantitative contracted derivative budget must be proved for the actual chart; this conditional observation does not establish them.

## Physical form criterion

Let \(\mathscr H_{\mathrm{phys},U}\) be an actual local singlet Dirichlet space, and suppose a constructed slice supplies an isometry
\(V:\mathscr H_{\mathrm{phys},U}\to L^2(U,\mu;\mathcal K)\).
Its image may satisfy residual Gauss constraints. No separate slow gauge algebra is assumed.

Suppose that for constants \(\alpha,\kappa>0\), a scalar allowance \(\mathcal R_N\), and the original scalar regulator mass \(m_{\mathrm{reg}}>0\), its closed form satisfies

\[
\begin{aligned}
q_{\mathrm{phys}}[u]\ge{}&
\alpha\,q_{A_{\nabla,\kappa}}[Vu]
+\alpha\int_U q_{\mathscr K_{B,\lambda}}[(Vu)(B)]\,d\mu(B)\\
&+\int_U\frac{Nm_{\mathrm{reg}}^2}{2}|B|^2
\,\|(Vu)(B)\|^2\,d\mu(B)
-\mathcal R_N\|u\|^2.
\end{aligned}
\tag{13}
\]

Here \(A_{\nabla,\kappa}\) has covariant base kinetic coefficient \(\kappa/(2N)\); \(\mathscr K_{B,\lambda}\) is exactly the complete frozen operator of the frozen heat source, on its actual cap; and the image of the physical form domain lies in the displayed sum-form domain. Fast regulator terms may be discarded only as nonnegative terms. The coefficient of the base regulator in (13) is not multiplied by \(\alpha\).

Min--max first relaxes the isometric image, including any residual Gauss constraint, to the full sum-form space. The bundle theorem then gives

\[
\boxed{
\operatorname{Tr}_{\mathrm{phys},U}e^{-\beta H_{\mathrm{phys}}}
\le e^{\beta\mathcal R_N}
\int_U k^{(\kappa)}_{\alpha\beta}(B,B)
e^{-\beta Nm_{\mathrm{reg}}^2|B|^2/2}
Z_B(\alpha\beta)\,d\mu(B),
}
\tag{14}
\]

where \(Z_B(s)=\operatorname{Tr}e^{-s\mathscr K_{B,\lambda}}\). Constraint relaxation here is an ordinary form-domain inclusion, not a claim that the graph slow colors constitute a subgroup. It cannot be performed before the physical isometry has been established.

For this application, the fiber family in the abstract theorem is the combined operator
\(\alpha\mathscr K_{B,\lambda}+Nm_{\mathrm{reg}}^2|B|^2/2\), and the base operator is \(\alpha A_{\nabla,\kappa}\). This combined fiber family has a common lower bound on an unbounded chart under the frozen uniform hypotheses. Indeed, the frozen occupation estimate gives \(\mathscr K_{B,\lambda}\ge F_{SS}(B)-\mathcal E\), while finite-dimensional linearity gives \(\|F_{SS}(B)\|\le c_N|B|\). Completing the scalar regulator square gives the lower bound
\(-\alpha\mathcal E-\alpha^2c_N^2/(2Nm_{\mathrm{reg}}^2)\).
Without the regulator or the optional slow-edge bound, a common lower bound for \(\mathscr K_{B,\lambda}\) alone is not assumed.

All original fermions remain in \(Z_B\). In particular the frozen source supplies

\[
\begin{aligned}
Z_B(s)\le{}&
e^{s\mathcal E-s(1-\varepsilon_b)V_S(B)}
\operatorname{Tr}_{\mathcal F_S}e^{-sF_{SS}(B)}\\
&\times
\left[
\frac{1+e^{-s(1-\eta)g_F}}
{1-e^{-s\nu_\lambda}}
\right]^{n},
\qquad n=16f.
\end{aligned}
\tag{15}
\]

Equation (14) uses (15) only as a pointwise fiber trace. The \(B\)-dependent modes used to calculate that trace are never promoted to transformations of the total-space wavefunction.

## Leading measure

A useful scalar base measure is

\[
d\mu(B)=j(D)\,dB,
\qquad
j(D)=\prod_{\substack{ij\ \mathrm{fast}\\i<j}}\omega_{ij}^{\,2}.
\tag{16}
\]

It is the leading fast orbit Jacobian at the diagonal configuration. Its use as a reference measure does not assert that it is the full physical quotient density. Let \(d=9d_S\) be the real slow-coordinate dimension.

For the physical traceless Cartan metric, each root difference has gradient-square factor two, and its spatial difference is nine-dimensional. Consequently

\[
\Delta_B\log j
=28\sum_{\substack{ij\ \mathrm{fast}\\i<j}}\omega_{ij}^{-2}\ge0.
\tag{17}
\]

Multiplication by \(j^{1/2}\) conjugates the scalar weighted kinetic form with coefficient \(\kappa/(2N)\) into

\[
-\frac{\kappa}{2N}\Delta_B
+\frac{\kappa}{4N}\Delta_B\log j
+\frac{\kappa}{8N}|\nabla_B\log j|^2.
\tag{18}
\]

Its additional scalar potential is nonnegative. Scalar Dirichlet heat domination therefore gives, on every base chart,

\[
j(B)k^{(\kappa)}_t(B,B)
\le
\left(\frac{N}{2\pi\kappa t}\right)^{d/2}.
\tag{19}
\]

This is a statement about the product of the kernel diagonal and its measure density. The possibly large value of \(j\) does not appear as an additional factor in (14). No upper bound on fast gaps or on the total diagonal spread is used in (17)–(19).

## Residual measure and metric

The induced normal slice itself provides a favorable principal-symbol estimate. Put
\(\mathcal D_a^0=\partial_a-(\omega_a y)\cdot\nabla_y\), the bare geometric horizontal derivative, without an added Clifford connection. For \(X=B+R(B)y\), its second fundamental term satisfies
\(|\mathrm{II}_H(Y)|\le 2\tau|H|/r\) on the actual Gram cap. Thus its inverse metric obeys

\[
g_{\mathrm{slice}}^{-1}[du,du]
\ge c\sum_a|\mathcal D_a^0u|^2+|\nabla_yu|^2,
\qquad
c=\left(1+\frac{4\tau^2}{r^2}\right)^{-1}.
\tag{20}
\]

The vertical coefficient is exactly one. Minimizing a full orbit-chart inverse metric over orbit covectors gives this induced-slice inverse metric, so (20) is a valid pointwise lower bound even when an orbit derivative is prescribed by a fermionic representation. An additional Clifford connection cannot be inserted into its full derivative square from a principal-symbol inequality alone; any such connection must be identified in the actual form comparison (13). Integrating (20) requires the actual chart isometry and multiplication-operator identification. These are not consequences of the matrix inequality.

Suppose that physical density, once constructed, has the form
\(J(B,y)=j(B)e^{\phi(B,y)}\).
The scalar unitary multiplication by \(e^{\phi/2}\) maps its measure to the reference measure in (16). Write
\[
v(B)=I-\lambda\Omega(B)^{-1}>0
\]
for the surviving vertical kinetic coefficient when the frozen weighted penalty is present. This matrix is independent of \(y\). The exact vertical density correction is

\[
W_\phi
=\frac1{4N}\operatorname{div}_y(v\nabla_y\phi)
+\frac1{8N}\langle\nabla_y\phi,v\nabla_y\phi\rangle.
\tag{21}
\]

The second term is nonnegative. Write \(\mathbf D_a\phi\) for the scalar horizontal derivative, characterized by
\([\mathcal D_a,M_\phi]=M_{\mathbf D_a\phi}\); any skew Clifford multiplication term commutes with the scalar \(M_\phi\). The horizontal derivative transforms into
\(\mathcal D_a-\tfrac12\mathbf D_a\phi\).
For \(0<\delta<1\), Young's inequality retains
\(\kappa=c(1-\delta)\) and loses at most
\(c(\delta^{-1}-1)|\mathbf D\phi|^2/(8N)\).
A sufficient residual allowance is therefore

\[
\boxed{
\mathcal E_{\mathrm{geo}}
=\operatorname*{ess\,sup}_{B,y}
\left\{
\frac{[-\operatorname{div}_y(v\nabla_y\phi)]_+}{4N}
+\frac{c(\delta^{-1}-1)}{8N}|\mathbf D\phi|^2
\right\}.
}
\tag{22}
\]

The formulas apply to the rotation or affine-translation lifts, whose vertical fields are divergence-free and whose transport is unitary on flat fiber measure. A genuine skew-adjoint Clifford connection is compatible with the same scalar calculation. General vertical vector fields require their half-divergence correction and its corresponding bookkeeping.

For example, contracted derivative bounds of order \(CN^3/r^2\) for the negative divergence and for \(|\mathbf D\phi|^2\) yield
\(\mathcal E_{\mathrm{geo}}/N^2=O(r^{-2})\) at fixed \(\delta\), or \(O(r^{-1})\) when \(\delta=r^{-1}\). These are sufficient budgets, not established estimates for the actual BFSS density. They concern the contracted derivatives, not the number of coordinates times a bound for one coordinate.

A mere estimate \(J/j=1+O(\epsilon)\) cannot replace (22). The geometric-interface note gives an explicit uniformly small oscillatory density whose half-density correction changes a vacuum-cancelled oscillator energy by order \(-\epsilon\omega\) as its frequency grows. Likewise, a generic constant fractional loss of the vertical kinetic energy is unsuitable when fast gaps have no upper bound. Exact vertical retention, the already covered inverse-frequency penalty, or a compatible complete comparison is needed.

## Scalar local envelope

Assume the optional slow-edge gap bound of the frozen source and uniform graph/amplitude parameters on the base chart, so that
\[
\operatorname{Tr}_{\mathcal F_S}e^{-sF_{SS}(B)}
\le2^{8d_S}e^{s\mathcal S},
\qquad
\mathcal S=8ar|E|+4d_Sa_F.
\]
Use the uniform \(\mathcal E\) and positive rates from that source. Combining (14), (15), and (19), dropping only the nonnegative slow potential in this last scalar specialization, and enlarging the Gaussian base integral to its complete linear space gives

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{\mathrm{phys},U}e^{-\beta H_{\mathrm{phys}}}
\le{}&
e^{\beta\mathcal R_N+\alpha\beta(\mathcal E+\mathcal S)}
2^{8d_S}
(\alpha\kappa\beta^2m_{\mathrm{reg}}^2)^{-d/2}\\
&\times
\left[
\frac{1+e^{-\alpha\beta(1-\eta)g_F}}
{1-e^{-\alpha\beta\nu_\lambda}}
\right]^n.
\end{aligned}
}
\tag{23}
\]

The base factor follows exactly from
\[
\left(\frac{N}{2\pi\alpha\kappa\beta}\right)^{d/2}
\int_{\mathbb R^d}e^{-\beta Nm_{\mathrm{reg}}^2|B|^2/2}\,dB
=(\alpha\kappa\beta^2m_{\mathrm{reg}}^2)^{-d/2}.
\]
In particular no artificial \(N^2\log N\) cost comes from the slow Gaussian base integral.

At bounded degree, \(d_S=O(N)\), \(d=O(N)\), and \(n\le8N(N-1)\). With fixed positive \(\beta,m_{\mathrm{reg}}\), with \(\alpha,\kappa\) in fixed compact subsets of \((0,\infty)\) uniformly in \(N,r\), and with the frozen large-\(r\) parameter choice, all scalar slow and base factors have logarithm \(o(N^2)\) when \(N\to\infty\) first at fixed \(r\). The intended comparison coefficients satisfy \(0<\alpha,\kappa\le1\). The fast occupation logarithm divided by \(N^2\) then tends to zero as \(r\to\infty\). The normalized frozen allowance also vanishes. If in addition
\[
\lim_{r\to\infty}\limsup_{N\to\infty}\frac{\mathcal R_N}{N^2}=0,
\tag{24}
\]
then the remaining normalized scalar loss in this conditional local bound vanishes in that order as well.

Neither (23) nor (24) permits interchange with mass removal, nor do they estimate chart multiplicity or graph-label entropy.

## Exact remaining physical input

The direct heat argument removes the need to differentiate moving oscillator and fast Clifford diagonalizers. It does not remove the following geometric requirements:

* A genuine local singlet isometry, with a nonempty admissible physical domain and its exact norm/measure. The partial fast orbit coordinate is not a quotient by a slow graph subgroup.
* A covariant identification of the retained interaction and the original transported Gauss constraint on that chart. A fixed color graph potential is not automatically invariant under arbitrary orbital conjugation.
* A closed-form lower comparison of the form (13), with the actual translation connection and inverse-frequency penalty included exactly once. The principal-symbol calculation (20) is useful but does not supply its measure terms.
* A derivative allowance such as (22) for the actual residual density and all localization terms, sufficient for (24), together with the form-domain inclusion used in the trace theorem.

Once these hold, the complete frozen fiber theorem plugs directly into (14). No additional squeeze or Clifford derivative estimate is required merely to obtain this heat upper bound. Establishing those actual geometric hypotheses, a global cover, the prescribed thermal limits, and the target low-temperature coefficient remains outside the result proved here.

No frozen source, status file, journal, or commit was changed.
