# Dynamic normal slice Haar cancellation

## Result and scope

This note addresses the [physical closure task](live-graph-physical-closure-task18.md), after reading the complete [entry](../ENTRY.md) and [problem](../input/problem.md). The completed graph, shift, frozen heat, and physical slice sources remain unchanged. The construction uses the empty slow graph: every off-diagonal root is fast, while all nine traceless diagonal matrices remain slow variables. It does not assert that a general sparse graph defines a subgroup.

On an explicit small Hilbert–Schmidt neighborhood of a strongly ordered collinear reference, the moving diagonal-normal slice has no orbit return except by the genuine diagonal torus. Consequently the full associated bundle is an actual global parametrization of one bounded invariant open set. A concrete compact smooth localizer then has exactly cancelling angle and cutoff factors in its numerator and full-group Haar denominator. Its restriction weight is a constant times the ordinary zero-angle Jacobian. Thus the previously proved contracted derivatives of that Jacobian control the actual density on this family, rather than merely a surrogate factor.

The construction permits a small Hilbert–Schmidt fast tube contained in the required Gram cap. It does not cover the entire frozen Gram cap or establish a global physical heat estimate. The coherent supercharge comparison remains a separate interface.

## Explicit tube

Use the physical Hilbert–Schmidt metric on traceless Hermitian colors and on nine-tuples. Let \(G=SU(N)\), let \(T\) be its diagonal torus, and let \(F\) be the off-diagonal Hermitian color space. Fix

\[
D^0_1=\operatorname{diag}(\lambda^0_1,\ldots,\lambda^0_N),
\qquad D^0_I=0\quad(I\ge2),
\qquad \lambda^0_{i+1}-\lambda^0_i\ge r>0,
\qquad \sum_i\lambda^0_i=0.
\tag{1}
\]

There is no upper bound on the reference spread. Let \(\Omega_0\) multiply each real root plane by \(|\lambda^0_i-\lambda^0_j|\). Choose

\[
0<\kappa\le\frac1{40},\qquad s>0,\quad \tau>0,
\qquad \varepsilon:=s+\tau\le\frac{\kappa r}{8}.
\tag{2}
\]

Write \(D=D^0+H\), where \(H\) is a traceless diagonal nine-tuple, and let \(\mathcal Y_D\) be the real fast normal fiber. Define the larger slice

\[
Q=\left\{p=(D,Y):\ |H|<s,\quad
Y\in\mathcal Y_D,\quad |Y|<\tau\right\},
\qquad
\mathcal Y_D=\{Y:\ Y_{ii}=0,\ d_{ij}\cdot Y_{ij}=0\}.
\tag{3}
\]

Both norms in (3) are full Hilbert–Schmidt norms. In particular \(\rho(Y)\le|Y|<\tau\). Every condition is invariant under \(T\), acting trivially on \(D\) and by conjugation on \(Y\). All nine diagonal components of \(D\) vary. The actual gaps satisfy

\[
|d_{ij}|\ge |\lambda^0_i-\lambda^0_j|-\sqrt2s
\ge r-\sqrt2s>0.
\tag{4}
\]

The [weighted chart theorem](live-graph-slice-coordinate18.md) applies with its reference normal cap \(\tau_0=2\tau\), no slow off-diagonal variable, and the same \(\kappa,r\). Indeed \(2\tau<\kappa r\). Every point of (3) has a unique reference normal preimage \(Z\) with \(Y=P_DZ\), and

\[
|Z|\le(1-2\kappa^2)^{-1/2}|Y|<2\tau,
\qquad \rho(Z)\le|Z|.
\tag{5}
\]

Thus \(Q\) embeds in the interior of that chart's slice. The chart is injective whenever \(|q|<\kappa r\), where \(q=\Omega_0K\).

## Orbit return

Suppose \(p,p'\in Q\) and \(h\in G\) satisfy
\(D'+Y'=\operatorname{Ad}_h(D+Y)\). Since \(D^0\) has only its first spatial component,

\[
\left|\operatorname{Ad}_hD^0-D^0\right|
\le |H+Y|+|H'+Y'|<2\varepsilon,
\qquad
\left|[D^0_1,h]\right|<2\varepsilon.
\tag{6}
\]

The second norm is the complex matrix Frobenius norm, which agrees with the physical Hermitian norm after the evident unitary multiplication. By (1),

\[
\delta^2:=\sum_{i\ne j}|h_{ij}|^2
\le r^{-2}|[D^0_1,h]|^2
<\frac{4\varepsilon^2}{r^2}.
\tag{7}
\]

Here \(\delta<1\), so every \(h_{ii}\) is nonzero. The diagonal unitary \(t_0\) with entries \(h_{ii}/|h_{ii}|\) obeys

\[
|h-t_0|^2
=\delta^2+\sum_i(1-|h_{ii}|)^2
\le2\delta^2.
\tag{8}
\]

Work temporarily in \(U(N)\) with its bi-invariant Frobenius Riemannian metric and full diagonal torus \(T_U\). Principal eigenangles give
\(\operatorname{dist}_{U(N)}(u,v)\le(\pi/2)|u-v|\).
Choose a nearest \(t\in T_U\) to \(h\). Equations (7)–(8) give

\[
h=e^{iK}t,\qquad
|K|=\operatorname{dist}_{U(N)}(h,T_U)
\le\frac\pi{\sqrt2}\delta
<\frac{\sqrt2\pi\varepsilon}{r}<\frac13.
\tag{9}
\]

The distance is below \(\pi\), so the minimizing logarithm is unique and the distance squared is smooth at this pair. First variation with respect to every diagonal Hermitian direction at \(t\) shows that the diagonal of \(K\) vanishes. In particular \(K\in F\), \(\operatorname{Tr}K=0\), and \(\det t=\det h=1\). The minimizing representative therefore belongs to the actual torus \(T\subset SU(N)\); no extra scalar gauge group is being introduced.

The ordinary smallness of \(K\) must still be upgraded to the weighted chart condition without an upper gap. Put \(v=i[K,D^0]\). Duhamel's formula and the commutator norm bound give

\[
\operatorname{Ad}_{e^{iK}}D^0-D^0
=\int_0^1\operatorname{Ad}_{e^{itK}}v\,dt,
\qquad
\left|\int_0^1\operatorname{Ad}_{e^{itK}}v\,dt-v\right|
\le\|K\|_{\rm op}|v|.
\tag{10}
\]

Since \(t\) commutes with \(D^0\), (6), (9), and (10) imply

\[
|q|=|\Omega_0K|=|i[K,D^0]|
<\frac{2\varepsilon}{1-\|K\|_{\rm op}}
<3\varepsilon<\kappa r.
\tag{11}
\]

Conjugation by \(t\) preserves \(Q\), the reference normal space, its Gram cap, and the rootwise projection \(P_D\). Both sides of

\[
\Phi(q,t\cdot p)=\operatorname{Ad}_{e^{iK}}X(t\cdot p)
=\operatorname{Ad}_hX(p)=X(p')=\Phi(0,p')
\tag{12}
\]

therefore lie in the injective weighted chart. Here \(\Phi\) is understood through the unique reference normal preimages from (5). Its injectivity forces \(q=0\), hence \(K=0\), and gives

\[
\boxed{\ h\in T,\qquad p'=t\cdot p.\ }
\tag{13}
\]

This proves the full orbit-return statement, including transformations far from the identity before torus minimization. It is stronger than uniqueness for an assumed small angle. Stabilizers of particular \(p\) may be proper subgroups of \(T\); that causes no difficulty in the associated bundle.

## Global associated bundle

Use the equivalence relation \((g,p)\sim(gt^{-1},t\cdot p)\). The smooth map

\[
\mathcal F:G\times_TQ\longrightarrow\mathcal O:=G\cdot X(Q),
\qquad [g,p]\longmapsto\operatorname{Ad}_g(D+Y)
\tag{14}
\]

is injective by (13). It is a local diffeomorphism: at \([1,p]\), a local \(G/T\) section has differential \(F\), and the weighted chart theorem gives an invertible full differential; left translation treats every \([g,p]\). An injective local diffeomorphism is a diffeomorphism onto its open image. Thus \(\mathcal O\) is open, nonempty, bounded, and invariant. Compactness of \(G\), boundedness of \(Q\), and the finite fixed reference give boundedness; no rank-uniform bound on the total reference norm is claimed.

This is a statement about the genuine torus of the empty graph. It does not extend the conclusion to an arbitrary non-Lie slow graph.

## Exact finite-angle volume

Let \(dp=dD\,dY_D\) be the same fiberwise product measure as in the completed physical slice theorem, and write

\[
j_{\rm sl}(p):=j_{\rm prod}(0,p)
=j_0(D)\det_{\mathbb R}V(p),
\qquad
j_0(D)=\prod_{i<j}|d_{ij}|^2,
\]
\[
V=I+R_D^*O_Y\Omega_D^{-1}-C_Y^*C_Y,
\qquad C_Y=P_{\rm diag}O_Y\Omega_D^{-1}.
\tag{15}
\]

This is the positive ordinary product Jacobian already proved in the [coordinate theorem](live-graph-slice-coordinate18.md). It is \(T\)-invariant.

Equip \(G/T\) with the quotient Riemannian metric induced by the physical color metric, let \(d\operatorname{vol}_{G/T}\) be its Riemannian volume, and let
\(C_N=\operatorname{vol}(G/T)\). Normalize invariant quotient measure by \(d\nu=C_N^{-1}d\operatorname{vol}_{G/T}\). For a local section \(g(K)=e^{iK}\), the Maurer–Cartan form is
\(\vartheta=-ig^{-1}dg\). Its diagonal component contributes \(i[\vartheta_T,D+Y]=i[\vartheta_T,Y]\), a tangent vector to the slice at fixed \(D\). Subtracting this combination of slice columns from the angle columns is a determinant-one shear. The remaining angle columns are exactly the zero-angle orbit columns applied to \(P_F\vartheta\). Hence

\[
\boxed{
j_{\rm prod}(K,p)=J_{\rm flag}(K)j_{\rm sl}(p),
\qquad
J_{\rm flag}(K)=\left|\det_{F}\!\left(P_F\vartheta\big|_F\right)\right|,
\qquad
d\operatorname{vol}_{G/T}=J_{\rm flag}(K)\,dK.
}
\tag{16}
\]

For \(q=\Omega_0K\), both sides acquire the common constant factor \((\det\Omega_0)^{-1}\). Equation (16) is the actual finite-angle formula; it follows from the genuine torus action, rather than replacing the numerator by its value at zero angle.

Using local sections and a partition of unity gives, globally, the integration formula

\[
\int_{\mathcal O}A(X)\,dX
=C_N\int_{G/T}\int_Q
A\bigl(\mathcal F([g,p])\bigr)j_{\rm sl}(p)\,dp\,d\nu(gT).
\tag{17}
\]

The right side is interpreted in local bundle trivializations. Their transitions are torus conjugations preserving \(dp\) and \(j_{\rm sl}\); an arbitrary pointwise integrand need not be a product function in a chosen section. For an invariant density \(A\), the inner integrand is section independent, so (17) reduces to \(C_N\int_Q A(D+Y)j_{\rm sl}(p)\,dp\).

## Concrete localizer and cancellation

Let

\[
\beta(u)=
\begin{cases}
\exp[-(1-u)^{-1}],&u<1,\\
0,&u\ge1,
\end{cases}
\qquad
0<s_*<s,\quad0<\tau_*<\tau,
\qquad
\chi(p)=\beta(|H|^2/s_*^2)\beta(|Y|^2/\tau_*^2).
\tag{18}
\]

Only nonnegative arguments of \(\beta\) occur. This is a nonzero smooth \(T\)-invariant function compactly supported inside \(Q\). Let \(Q_*\) be its positive set, equivalently the strict product tube with radii \(s_*,\tau_*\).

Choose \(0<a_*<\kappa r\). On the quotient chart \(gT=e^{iK}T\) containing the weighted ball \(|\Omega_0K|<\kappa r\), set

\[
h(e^{iK}T)=\beta(|\Omega_0K|^2/a_*^2),
\qquad
c_h=\int_{G/T}h^2\,d\nu>0,
\tag{19}
\]

and extend by zero on the rest of \(G/T\). The quotient chart is injective on this ball: apply the already proved orbit-return/chart argument to \(D^0\). Its differential is nonsingular there; alternatively (16) and the full chart differential imply this. The support of (19) is strictly inside the quotient chart, so the extension is smooth. Define, using (14),

\[
\eta\bigl(\mathcal F([g,p])\bigr)=h(gT)^2\chi(p)^2,
\tag{20}
\]

and extend by zero outside \(\mathcal O\). This is well-defined because \(h\) is a function of \(gT\) and \(\chi\) is \(T\)-invariant. It is the square of a compact smooth function. Its support is contained in the actual injective weighted ambient chart and in the cap \(\rho(Y)<\tau\). Strict support margins in both (18) and (19) justify smooth zero extension.

The full normalized Haar average follows from left invariance on \(G/T\): for every \(p\in Q\),

\[
\boxed{\quad
\bar\eta(X(p))=\int_G\eta(\operatorname{Ad}_gX(p))\,dg
=c_h\chi(p)^2.
\quad}
\tag{21}
\]

In particular \(\{\bar\eta>0\}=\mathcal O_*:=G\cdot X(Q_*)\). The exact finite-angle numerator follows separately from (16):

\[
\boxed{\quad
J_\eta(p)=\int\eta(\Phi(K,p))j_{\rm prod}(K,p)\,dK
=C_Nc_h\chi(p)^2j_{\rm sl}(p).
\quad}
\tag{22}
\]

Consequently the actual physical restriction weight is

\[
\boxed{\quad
W(p)=\frac{J_\eta(p)}{\bar\eta(X(p))}
=C_Nj_0(D)\det_{\mathbb R}V(p),\qquad p\in Q_*.
\quad}
\tag{23}
\]

The cutoff need not have small derivatives. Its complete derivative contribution cancels algebraically, as does the angle mass \(c_h\). No lower estimate of that mass, no estimate of its angular Dirichlet energy, and no rank-dependent small-ball volume bound is required. This cancellation belongs to the exact restriction isometry. Multiplying a physical state by the angular cutoff and then applying a separate IMS formula would be a different construction.

For completeness, the normalized angle Hilbert-space vector in the half-density is

\[
\left(\frac{\eta(\Phi(K,p))j_{\rm prod}(K,p)}{\bar\eta(X(p))}\right)^{1/2}
=\left(\frac{h(e^{iK}T)^2J_{\rm flag}(K)}{c_h}\right)^{1/2}
\sqrt{j_{\rm sl}(p)}.
\tag{24}
\]

The first factor is independent of \(p\); its squared \(L^2(dK)\) norm is \(C_N\). Thus viewing \(\sqrt W\) as the angle Hilbert norm yields exactly the same cancellation, including all first and second slice derivatives.

## Derivative and domain consequence

Relative to the base measure \(j_0(D)dD\), the logarithmic residual density in (23) is \(\phi=\log\det V+\log C_N\). The constant contributes no derivatives. The completed [fast Schur calculation](live-graph-density-schur-check18.md) and [normal-horizontal calculation](live-graph-density-slow-check18.md) therefore apply to the genuine density on \(Q_*\). To display the resulting coercivity explicitly, set

\[
r_{\rm a}=r-\sqrt2s,\qquad d_F=N(N-1),\qquad
a=\frac{2\tau}{r_{\rm a}},\qquad
C=(1-a-a^2)^{-1},\qquad a_0=(1+a^2)^{-1}.
\tag{25}
\]

The denominator defining \(C\) is positive under (2). The relevant contracted estimates, with the absent slow off-diagonal directions omitted, are

\[
\begin{aligned}
|\nabla_Y\phi|^2
&\le \mathcal G:=\frac{2Nd_FC^2}{r_{\rm a}^2}(1+4a^2),\\
\sum_b|\partial_{Y_b}^2\phi|
&\le \mathcal H:=\frac{d_F}{r_{\rm a}^2}
\left[32C+C^2(\sqrt{2N}+8a)^2\right],\\
|\nabla_D^{\rm nor}\phi|^2
&\le \mathcal D:=\frac{2Nd_FC^2}{r_{\rm a}^2}
\left[a\sqrt{1+4a^2}+2(a+a^2)\right]^2 .
\end{aligned}
\tag{26}
\]

Write \(u=(C_N\det V)^{1/2}f\), and use the product bundle measure \(d\mu=j_0(D)\,dD\,dY_D\). For \(0<\delta<1\), the exact fast half-density identity, the physical gradient projection, and Young's inequality only in the horizontal directions give on the physical compact smooth core

\[
\boxed{
q_T[\Psi]\ge
\frac1{2N}\int_{Q_*}
\left(|\nabla_Yu|^2+a_0(1-\delta)|\nabla_D^{\rm nor}u|^2\right)d\mu
-\mathcal E_{\rm den}\|u\|_{L^2(d\mu)}^2,
\qquad
\mathcal E_{\rm den}
=\frac{\mathcal H}{4N}
+\frac{a_0(\delta^{-1}-1)\mathcal D}{8N}.
}
\tag{27}
\]

The fast calculation retains the nonnegative term \(|\nabla_Y\phi|^2/(8N)\); only its Laplacian is bounded below. There is no cutoff log-Laplacian. For bounded \(\tau\) and \(\delta=r^{-1}\), the conservative bound is \(\mathcal E_{\rm den}/N^2=O(r^{-1})\). In the family \(\tau=L/\sqrt r\), the sharper diagonal-only factor in \(\mathcal D\) makes the horizontal cost smaller, and

\[
\frac{\mathcal E_{\rm den}}{N^2}=O(r^{-2}),
\qquad a_0(1-r^{-1})\longrightarrow1 .
\tag{28}
\]

The constants in these statements are independent of \(N\) and the largest reference gap.

There is also an actual core inclusion. If \(\Psi\) is a smooth compactly supported physical state on \(\mathcal O_*\), its equivariant restriction \(f(p)=\Psi(D+Y)\) is smooth and compactly supported in \(Q_*\). To see compactness, any sequence in the bounded closure of \(Q_*\) has a convergent subsequence inside the larger \(Q\); (13) prevents a point of \(\partial Q_*\) from belonging to the orbit saturation of its interior. Such a boundary limit therefore lies outside \(\mathcal O_*\) and cannot meet the compact support of \(\Psi\).

Accordingly \(u\) has compact support in the actual normal tube and its zero extension is in the ordinary fiber Dirichlet form domain. Equation (27) bounds its transformed first-derivative norm by the physical kinetic form plus a multiple of the norm with the stated normalized allowance. Applying this inequality to differences of physical core states proves the inclusion on the physical Dirichlet form closure. At each fixed \(N,r,D^0\), the full multiplication potential is bounded on the bounded invariant tube, so its physical form norm and the kinetic form norm plus a sufficiently large norm term are equivalent. The maximal weighted comparator is not being assigned an artificial boundary condition: this assertion concerns the actual physical image, whose boundary is the invariant domain boundary.

The tube is nonempty for every rank and every sufficiently large \(r\). One may take fixed positive \(s\), \(\tau=L/\sqrt r\), and \(\kappa=r^{-1/2}\) once (2) and \(\kappa\le1/40\) hold. All nine diagonal directions remain, the slow off-diagonal cap is vacuous, and the density allowance divided by \(N^2\) vanishes with \(r\). This completes the selectable-localization density step on this explicit family. It does not by itself transport the coherent supercharge comparison or establish the finite physical heat inequality.

## Rank-first scope

The [root's axial scope observation](live-axial-subfamily-root18.md) is essential for interpreting this family. Tracelessness and the ordered gaps in (1) imply

\[
|D^0_1|^2
=\frac1N\sum_{i<j}(\lambda^0_i-\lambda^0_j)^2
\ge\frac{r^2N(N^2-1)}{12}.
\tag{29}
\]

For every actual point in the dynamic tube, \(X_1=D^0_1+H_1+Y_1\) differs from \(D^0_1\) in operator norm by less than \(\varepsilon=s+\tau\). Weyl's eigenvalue bound gives actual ordered adjacent gaps at least \(r-2\varepsilon\ge r/2\). Applying the same identity to those actual eigenvalues gives the original regulator contribution

\[
\boxed{
\frac{Nm^2}{2}\sum_I\operatorname{Tr}X_I^2
\ge \frac{m^2(r-2\varepsilon)^2N^2(N^2-1)}{24}.
}
\tag{30}
\]

This lower bound is invariant under the full group and so holds throughout \(\mathcal O_*\). For fixed positive mass before the rank limit, this is an energy of order \(m^2r^2N^4\). Thus successful density closure on this nonempty local family does not supply a planar cover or address the mass-removal and low-temperature limits in the problem. The small normalized density allowance must not be confused with small physical regulator energy.

## Independent check

An independent checker passed all 30 numbered displays and the core-to-closure argument. The audit independently verified the nearest-torus first variation without assuming uniqueness of the torus minimizer, the weighted Duhamel estimate without an upper gap, the full orbit-return conclusion, the quotient-volume normalization \(C_N\), the finite-angle torus shear, both localizer support extensions, and cancellation against the full Haar denominator. It also checked the horizontal Young coefficient, the exact physical norm after half-density transport, the \(O(r^{-2})\) normalized density allowance, and the regulator coefficient in (30). A separate parent readback passed the first 24 displays; its requested regulator scope has been incorporated and independently checked. The coherent comparison and global thermal problem remain outside this result.
