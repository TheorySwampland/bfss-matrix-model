# Global exterior Feshbach reduction

Date: 2026-10-12. Status: new global construction using the established physical extraction, local Schur comparison, internal compactness, and positive internal eigenfunction decay. Not independently reviewed. The result is for a fixed finite ordinary Spin(9) reducing sum with third coordinate greater than four; it therefore applies to the ordinary support of a fixed high-superspin sector with $\kappa_3>6$. Constants are not asserted to be uniform over all angular labels. The outgoing exterior consequence uses the explicit finite-channel inversion in [distorted exterior matching](distorted-exterior-matching.md). The complete physical interface is reduced in the companion [finite core radiation matrix](finite-core-radiation-matrix.md); absence of embedded eigenvalues is not claimed.

## Result

Fix a compact energy ceiling $0<E\le E_{\max}$ and a finite ordinary reducing sum $\mathscr M$ whose labels obey $\lambda_3>4$. Let $A=H_2|_{\Pi_{>2}}$ be the compact-resolvent internal operator supplied by the existing channel theorem. Choose a fixed finite internal spectral projection $\Pi_\Lambda$ and a number $\delta>0$ so that

$$
A(1-\Pi_\Lambda)\ge e_* (1-\Pi_\Lambda),
\qquad e_*>E_{\max}+4\delta.
\tag{1}
$$

For a sufficiently distant exterior with a minimal Dirichlet charge realization, there is one physical orthogonal projection $P_\Lambda^{\mathrm{ext}}$, independent of $E$, onto a finite internal channel bundle. Its complement $Q_\Lambda^{\mathrm{ext}}$ has the actual uniform gap

$$
\boxed{L_{\mathrm c}-E\ge\delta I,
\qquad 0<E\le E_{\max},}
\tag{2}
$$

where $L_{\mathrm c}$ is the closed form compression of the full exterior BFSS Hamiltonian. The projection has a smooth compact kernel in the internal and fast coordinates and commutes with the exterior radial weights. It is not obtained by extending a rank-one fast projection discontinuously through a conic boundary.

Let $\mathcal I$ denote its isometric embedding, and let $\mathfrak f_E$ be its exact energy Feshbach form. In the finite channel identification,

$$
\boxed{\mathfrak f_E=K_\Lambda-E+V_E,}
\qquad K_\Lambda=\Pi_\Lambda H_2\Pi_\Lambda-\Delta_y/2.
\tag{3}
$$

The notation includes restriction to $\mathscr M$ and the relative Clifford factor. Consequently only finitely many internal energies and relative harmonic degrees occur. The correction $V_E$ is a Hermitian, generally nonlocal form; it is not assumed to be a multiplication potential.

Put $\mathcal X_q=\{f:r^qf\in H^1_{0,y}\}$ and $\mathcal Y_q=(\mathcal X_{-q})^*$, with zero trace at the inner boundary and the finite internal fiber understood. For every prescribed finite interval of weights, the construction can be made on one sufficiently far exterior so that

$$
\boxed{V_E:\mathcal X_q\longrightarrow\mathcal Y_{q+5/2}}
\tag{4}
$$

is bounded, uniformly for $E$ below the chosen ceiling. In particular, for $1<s<5/4$ and exterior radius $R_0$,

$$
\boxed{
\|V_E\|_{\mathcal X_{-s}\to\mathcal Y_s}
\le C_{E_{\max},s,\Lambda}R_0^{2s-5/2}.}
\tag{5}
$$

Separated radial pieces of the eliminated resolvent, its reconstruction map, and the nonlocal part of $V_E$ have exponential bounds in the radial separation. Thus (4) is a global weighted map for one operator, not a statement about unrelated annular minimizers. The same form has a bounded extension to unrestricted exterior $H^1$ data. After subtracting a compact collar extension of its trace, (4) applies to the zero-trace part; the collar term has an exponentially decaying nonlocal tail. No uniform small estimate for arbitrary nonzero-trace collar data is needed.

At each fixed $E$, equations (4)--(5) supply the actual interaction hypothesis of the finite-channel outgoing construction. For sufficiently large $R_0$, its free outgoing inverse times $V_E$ has norm $O(R_0^{-1/2})<1$. Exceptional energies of the core are not thereby removed. An actual full eigenfunction supplies a rapidly decaying core-forcing vector whose amplitudes in every open **distorted** channel vanish, as detailed below.

## One finite-window projection

Use the intrinsic $2+1$ tube, its covariant isometric fast embedding $J$, and one invariant conic cutoff $\tau$. Choose the compact fast support of $J$ strictly inside the region where the fast factor of $\tau$ is one. Its internal factor is a smooth radial cutoff $\theta(B/r)$ supported inside the prescribed tube. Take the finite internal eigenspaces in (1), including all their ordinary multiplicities; their functions are Schwartz by [positive SU(2) eigenfunction decay](su2-positive-eigenfunction-decay.md).

Before normalization, the columns of the global low-channel embedding are

$$
\mathcal I_0(y)v=\tau J(\Pi_\Lambda v),
\qquad
G(y)=\mathcal I_0(y)^*\mathcal I_0(y),
\qquad
\mathcal I(y)=\mathcal I_0(y)G(y)^{-1/2}.
\tag{6}
$$

The relative Clifford factor is an identity factor. Since $J$ is fiberwise isometric,

$$
G(y)=\Pi_\Lambda\theta(B/r)^2\Pi_\Lambda
\tag{7}
$$

on the finite internal window. The internal Schwartz bounds give, with any prescribed finite derivatives,

$$
G(y)=I+O_M(r^{-M})
\tag{8}
$$

for every prescribed $M$, after fixing the finite orders needed. Thus $G$ is uniformly invertible sufficiently far out. This is the cutoff Gram normalization of [internal window graph bound](internal-window-graph-bound.md), now on a fixed finite window; no growing-label estimate is needed.

Choose a smooth positive invariant exterior radius $\widetilde r(X)\asymp\rho(X)$ that equals the intrinsic $r=|y|$ on a neighborhood of the columns' support, with bounded gradient. Such an extension is obtained by a fixed invariant conic partition between the intrinsic radius and the ambient radius. Work on

$$
\Omega_{R_0}=\{\widetilde r>R_0\}
\tag{9}
$$

with the minimal physical charge and its nonnegative Hamiltonian form. The columns in (6) are zero smoothly before leaving the intrinsic chart. They define a physical projection

$$
P=\mathcal I\mathcal I^*,\qquad Q_{\mathrm c}=1-P,
\tag{10}
$$

on the whole exterior, including its regular and noncommuting pieces. It is exactly gauge, ordinary-rotation, and color equivariant. Multiplication by any scalar function of $\widetilde r$ commutes with $P$, since it is the same scalar on every input and output fiber of (6).

The projection preserves the minimal charge form domain. On a compact annulus its kernel is smooth and compact in the internal and fast variables, and differentiating in the center differentiates that kernel plus the input's center dependence. The existing global extraction bound controls $J^*\tau$ from the physical charge graph into the slow graph. Its finite spectral projection and the Gram factors are bounded in that graph, while the retained upper form bound controls the reconstruction. Hence $P$ is bounded in the physical form norm. Applied to a smooth compact exterior test, it is again a smooth compact exterior test; its radial support is unchanged. Core approximation therefore proves preservation of the minimal domain, including the inner Dirichlet condition. No operator domain is assigned solely from a formal fiber compression.

## Exact internal exclusion in the complement

The same $\tau$ in (6) must be used for localization. If $Pv=0$, set

$$
f=J^*\tau v.
\tag{11}
$$

Equation (6), with the invertible Gram factor, gives the exact equality

$$
\boxed{\Pi_\Lambda f(y)=0\quad\text{for almost every }y.}
\tag{12}
$$

Indeed, $\mathcal I_0^*v=\Pi_\Lambda J^*\tau v=0$. This remains true after radial localization because those cutoffs commute with $P$. There is no internal spectral-tail approximation in (12). Multiplying an arbitrary complementary vector by a different internal cutoff would lose the identity; that unnecessary change is avoided.

The cutoff $\tau$ is one member of the existing invariant conic partition. On its support, split the actual localized vector as $\tau v=Jf+g_f$. The [local Schur comparison](threshold-local-schur-comparison.md), or its weaker one-sided bound, applies on a larger compatible annulus. By (12), $q_K[f]\ge e_*\|f\|^2$. For any $E_1$ strictly between $E_{\max}+2\delta$ and $e_*$, the Schur lower bound is nonnegative at energy $E_1$ once $r$ is large:

$$
\mathfrak f_{E_1,R}[f]
\ge(1-o(1))q_K[f]-E_1\|f\|^2-o(1)\|f\|^2\ge0.
\tag{13}
$$

Completing the complementary square then gives $q_H[\tau v]\ge E_1\|\tau v\|^2$ without assuming that the actual $g_f$ is the minimizer.

The remaining regular singleton piece has zero scalar channel in $\mathscr M$ because every label has third coordinate greater than four; its physical complementary form has a growing $cr$ gap. The noncommuting piece has the existing growing potential gap. The invariant conic and radial IMS costs are $O(r^{-2})\|v\|^2$. They can be absorbed into the fixed margin between $E_1$ and $E_{\max}+\delta$ by enlarging $R_0$. This proves

$$
q_H[v]\ge(E_{\max}+\delta)\|v\|^2,
\qquad Pv=0,
\tag{14}
$$

on the closed exterior complementary domain, hence (2). The proof uses the full internal next-energy gap and the actual fast/regular estimates. It makes no claim that the full SU(2) Hamiltonian has a gap above an embedded positive eigenvalue.

## Weighted inverse and separated annulus

Let

$$
\mathcal R_E=(L_{\mathrm c}-E)^{-1},
\qquad
\mathfrak a_E[z]=q_H[z]-E\|z\|^2
\quad(z\in Q_{\mathrm c}D(q_H)).
\tag{15}
$$

By (2), $\mathfrak a_E$ is a Hilbert form norm equivalent to the physical charge graph norm, uniformly below the fixed energy ceiling. For a bounded real radial weight $e^\varphi$ with bounded inverse, conjugate the form:

$$
\mathfrak a_{E,\varphi}(u,v)
=\mathfrak a_E(e^{-\varphi}u,e^{\varphi}v).
\tag{16}
$$

The weights commute with $Q_{\mathrm c}$ and preserve its domain. The exact physical kinetic commutator gives

$$
\operatorname{Re}\mathfrak a_{E,\varphi}[u]
=\mathfrak a_E[u]-\frac12\|\nabla\varphi\,u\|^2.
\tag{17}
$$

Thus $\|\nabla\varphi\|_\infty$ sufficiently small compared with $\sqrt\delta$ makes (16) uniformly coercive. The remaining terms are bounded in the same graph norm. The form inverse therefore gives

$$
e^\varphi\mathcal R_Ee^{-\varphi}:
\mathcal D_{\mathrm c}^*\longrightarrow\mathcal D_{\mathrm c}
\tag{18}
$$

with uniform norm, where $\mathcal D_{\mathrm c}$ is the complementary form domain equipped with $\mathfrak a_E^{1/2}$. This also specifies the inverse on form-dual sources; no extra Hamiltonian-product domain is required.

The same proof applies to any Lipschitz scalar weight that commutes with $P$. In particular, let $\mathscr S$ be the closed support of all finite-window columns, over every center fiber. A smoothed distance weight that is zero on a fixed neighborhood of $\mathscr S$ and increases outside it commutes with $P$ exactly: multiplication is the identity on both variables of the projection kernel. Such a weight gives exponential suppression between a source supported in $\mathscr S$ and a larger tube boundary a distance comparable with $R$ away. Gauge and rotation averaging preserve the distance and commutation properties. This variant supplies the transverse collar estimate needed below; radial weights alone would not compare a full annulus with an annular product tube.

Taking truncated $\varphi=b\log r$ proves every prescribed finite polynomial weight after increasing $R_0$ so that $C|b|/R_0$ is small. Taking a truncated smooth radial distance weight proves

$$
\boxed{
\|\mathbf1_{I_2}\mathcal R_E\mathbf1_{I_1}\|_{\mathcal D_{\mathrm c}^*\to\mathcal D_{\mathrm c}}
\le C_E e^{-c_E\operatorname{dist}(I_1,I_2)}.}
\tag{19}
$$

The localization norms in (19) use compatible smooth cutoffs and the corresponding local form-dual norms. Their derivative terms have bounded coefficients and do not change the exponential conclusion. Limits of the bounded weights follow by the coercive estimates and local weak compactness. This is an estimate for one exterior inverse with the inner Dirichlet condition fixed throughout.

## Exact exterior form and reconstruction

Use inner products conjugate-linear in the first argument and form antiduals, so sources are conjugate-linear in the test vector. For a retained slow form vector $f$, define the complementary form-dual source

$$
b_f(z)=q_H(z,\mathcal I f),
\qquad z\in\mathcal D_{\mathrm c}.
\tag{20}
$$

The absent energy term is zero by orthogonality. The retained upper bound gives $\|b_f\|_{\mathcal D_{\mathrm c}^*}\le C\|f\|_{H^1_y}$, and $b_f$ has the same radial support as $f$. Define

$$
\mathcal T_Ef=\mathcal I f-\mathcal R_Eb_f.
\tag{21}
$$

It is an actual physical exterior form vector. Exact completion of the square gives

$$
\begin{aligned}
\mathfrak f_E[f]
&=q_H[\mathcal I f]-E\|f\|^2
-\langle b_f,\mathcal R_Eb_f\rangle,\\
q_H[\mathcal I f+g]-E\|\mathcal I f+g\|^2
&=\mathfrak f_E[f]
+\mathfrak a_E[g+\mathcal R_Eb_f].
\end{aligned}
\tag{22}
$$

The inverse and reconstruction in (21)--(22) have the weighted and separated-annulus bounds of (18)--(19). The projection and its embedding are fixed in $E$. Differentiation of the bounded form resolvent therefore also gives the useful exact identity

$$
\boxed{
\partial_E\mathfrak f_E[f]
=-\|f\|^2-\|\mathcal R_Eb_f\|^2
=-\|\mathcal T_Ef\|^2.}
\tag{23}
$$

This is a strict norm identity, not a sign assumption about the interaction. In particular an energy-dependent effective zero cannot be interpreted using only the retained norm.

## From local comparison to one weighted interaction

Three steps are needed to obtain (4); a local diagonal estimate alone would not suffice.

First consider the same finite-window projection on a larger Dirichlet annular product tube and a retained input supported in a smaller annulus. Choose this larger tube so that the complete column support, including the internal cutoff and the fast cutoff, is separated from its transverse boundary by a collar of width comparable with $R$. Inside this product tube the isometric fast projection $P_f=JJ^*$ is a valid domain-preserving projection, and the range of the cut finite-window projection is a subspace of its range. The Feshbach minimization can therefore be performed in two steps: eliminate the fast complement, then eliminate the slow internal complement of the cut finite window. The first step is exactly [threshold local Schur comparison](threshold-local-schur-comparison.md). The cut finite-window embedding differs from the uncut internal spectral embedding in every required graph norm by $O_M(R^{-M})$, by the internal Schwartz bounds and Gram normalization. On its slow orthogonal complement, the internal energy is at least $e_*-o(1)$; this also follows directly by comparing its orthogonality to the uncut finite spectral projection.

The one-sided fast Schur estimate retains a fixed gap above $E$ on that internal complement. The unperturbed slow off-diagonal block is $O_M(R^{-M})$ because it consists of internal and center derivatives of the cutoff finite-window columns. For an interior low input the remaining mixed block is $O(R^{-5/2})$ in the slow form graph. Only the retained low input has to be supported in the interior: in the exact Schur identity the possible boundary-cokernel term is paired with $\Pi_{\ker C^*}Bf$, which is rapidly small for that input by the collar estimate. The other slow test may lie anywhere in the larger annular form domain. Thus for such an input the second minimization changes the low form by $O(R^{-5})\|f\|_{H^1}^2$, in addition to arbitrary-order cutoff errors.

The first radial block needs a separate estimate because its retained Dirichlet input can meet $r=R_0$. Here write $R=R_0$, set $d=R^{-1/4}$, and split $f=f_{\mathrm n}+f_{\mathrm a}$ by a smooth cutoff in $0<r-R<2d$. The zero trace gives

$$
\|f_{\mathrm n}\|\le Cd\|\partial_rf\|_{\{r-R<2d\}},
\qquad
\|f_{\mathrm n}\|_{H^1}+\|f_{\mathrm a}\|_{H^1}
\le C\|f\|_{H^1}.
\tag{B1}
$$

The fixed finite internal window makes its internal form graph equivalent to the displayed slow graph. The raw fast coupling bound then gives $\|Bf_{\mathrm n}\|\le CR^{-5/4}\|f\|_{H^1}$. The away part is separated from the inner boundary by a collar of width comparable with $d$; each nested-collar step gives $CR^{-1/2}d^{-1}=CR^{-1/4}$. Using any sufficiently large fixed number of steps, while retaining the macroscopic collars at the other boundaries, therefore proves

$$
\|\Pi_{\ker C^*}Bf\|
\le CR^{-5/4}\|f\|_{H^1}.
\tag{B2}
$$

Its squared contribution to the low diagonal Schur form is $O(R^{-5/2})\|f\|_{H^1}^2$, which is the required order. In the mixed block its pairing with an arbitrary high internal test is only $O(R^{-9/4})$ in the slow graphs, since the latter's $B$-norm is $O(R^{-1})$ there. The second internal minimization squares this mixed bound, producing $O(R^{-9/2})$, still smaller than the required diagonal order. Thus the same finite-window estimate holds on the first Dirichlet block as on the interior blocks:

$$
\left|\mathfrak f^{\mathrm{ann}}_E[f]
-\langle f,(K_\Lambda-E)f\rangle\right|
\le C_E R^{-5/2}\|f\|_{H^1}^2.
\tag{24}
$$

Second compare the annular-product-tube complementary inverse with (15). Their projections are restrictions of the same $P$. Radial collar cutoffs commute with $P$; transverse collar cutoffs are chosen identically one on the complete column support and therefore commute with $P$ as well. If $z=\mathcal R_Eb_f$ and the product collar cutoff equals one around the source, the localized $z$ solves the annular complementary equation with one extra commutator source in the collar. Equation (19) and the transverse distance-weight variant after (18) make the form norm of $z$ there $O(e^{-cR})\|f\|_{H^1}$. The commutator has size $O(R^{-1})$ from the charge Leibniz rule, with the smaller zeroth-order term included. The annular gap controls its solution. The geometric resolvent identity consequently gives

$$
|\mathfrak f_E[f]-\mathfrak f_E^{\mathrm{ann}}[f]|
\le C_E e^{-c_E R}\|f\|_{H^1}^2.
\tag{25}
$$

Both sides use actual complementary domain problems. The comparison does not identify independent annular minimizers with the actual global complement.

Third polarize (24)--(25) for overlapping radial pieces. For separated pieces, the direct retained differential form is zero, and the resolvent term in (22) is exponentially bounded by (19) and the radial support of $b_f$. A dyadic partition therefore gives an interaction matrix with near-diagonal bound $C R^{-5/2}$ in the local $H^1$ graphs and exponentially bounded distant entries. Weighted Schur summation proves

$$
|V_E(g,f)|
\le C_{E,q}\|r^qf\|_{H^1}
\|r^{-q-5/2}g\|_{H^1}.
\tag{26}
$$

Derivatives of the radial weights contribute $O(r^{-1})$ and are included in these graph norms. Exponential distant entries are summable after every prescribed finite polynomial reweighting. Equations (26) and (5) follow. The same construction proves closedness of the effective form after adding a fixed multiple of the retained $L^2$ norm; for large $R_0$ its perturbation is small relative to the free retained graph.

## Full physical exterior inverse

Once the finite-channel inverse $G_E^+$ of (30) is constructed, the exact inverse for the full physical Dirichlet exterior problem is

$$
\boxed{
\mathbb G_E^+s
=\mathcal R_EQ_{\mathrm c}s
+\mathcal T_EG_E^+
\bigl(\mathcal I^*s-b^*\mathcal R_EQ_{\mathrm c}s\bigr).}
\tag{F1}
$$

The formula first holds for compactly supported physical form-dual sources and extends to the weighted source spaces controlled above. Block substitution proves $(H_{\mathrm{ext}}-E)\mathbb G_E^+s=s$ with zero trace. Its outgoing condition is the one on the retained channel factor; its complementary part is fixed by the coercive inverse. If an outgoing homogeneous solution existed, its complementary equation would reduce it to $\mathcal T_Ef$ with $f$ in the kernel of the outgoing finite-channel problem, which is zero. Thus (F1) is the full physical exterior outgoing inverse, including arbitrary compact-boundary excitations of the eliminated degrees of freedom.

For every allowed weight $q$, the coupling estimate and (18) give

$$
\|\widetilde r^q\mathcal R_Eb_f\|_{\mathcal D_{\mathrm c}}
\le C_q\|r^qf\|_{H^1},
\tag{F2}
$$

with the standard commutator terms absorbed into the weighted graph norm. In particular $\mathcal T_E$ sends the unweighted retained $H^1$ space into the physical $L^2$ and form spaces. A radiation-free retained solution becomes $H^1\cap L^2$ by the bootstrap in the matching note; (F2) then makes its complete complementary reconstruction square-integrable. For a compact source, the independent term $\mathcal R_EQ_{\mathrm c}s$ decays exponentially in radial form norm.

The exterior radius can be chosen smooth, positive, and homogeneous of degree one outside the origin. Euler's identity gives $X\cdot\nabla\widetilde r=\widetilde r>0$, so $\Sigma=\{\widetilde r=R_0\}$ is a smooth compact hypersurface. Given arbitrary physical trace data $a\in H^{1/2}(\Sigma)$, choose a compact collar extension $e_a\in H^1$ and define

$$
\mathbb P_E^+a
=e_a-\mathbb G_E^+(H-E)e_a.
\tag{F3}
$$

The source in (F3) is the interior distribution obtained by testing against zero-trace exterior functions. It is compactly supported in the collar in that form-dual sense. Formula (F1) proves that (F3) is the unique outgoing homogeneous solution with trace $a$, independent of the extension. Its conormal derivative is defined by the full physical Green form. This supplies the exterior Poisson and Dirichlet-to-Neumann maps for the complete physical boundary space. The finite number of scattering channels is not identified with the dimension of that boundary space.

## Actual exterior eigenfunction constraint

Fix $E$ and let $\psi$ be an actual eigenfunction in $\mathscr M$. Choose a smooth radial cutoff $\zeta$ equal to zero near the inner exterior boundary and equal to one beyond a larger fixed radius. Then $u=\zeta\psi$ belongs to the exterior form domain and

$$
(H_{\mathrm{ext}}-E)u=s,
\qquad s=[H,\zeta]\psi.
\tag{27}
$$

The source has compact ambient support. Local elliptic regularity makes the displayed expression an ordinary local source; its form-dual interpretation alone would suffice. Exact Feshbach elimination gives, with $f=\mathcal I^*u$,

$$
(K_\Lambda-E+V_E)f=j_E,
\qquad
j_E=\mathcal I^*s-b^*\mathcal R_EQ_{\mathrm c}s.
\tag{28}
$$

By (19), $j_E$ has every polynomial radial form-dual weight. It is not claimed to be compactly supported after the complementary elimination.

At this fixed $E$, the finite channel energies split into open, threshold, and closed energies. For $1<s<5/4$, the explicit Dirichlet radial Green estimate in [distorted exterior matching](distorted-exterior-matching.md) has norm $O(R_0^{2-2s})$ in $\mathcal Y_s\to\mathcal X_{-s}$, with the open channel bound no worse. Combining this with (5) gives

$$
\|G_{0,E}^+V_E\|_{\mathcal X_{-s}\to\mathcal X_{-s}}
\le C_ER_0^{-1/2}<1.
\tag{29}
$$

Thus the **actual** exterior distorted outgoing inverse exists on a sufficiently distant exterior,

$$
G_E^+=(I+G_{0,E}^+V_E)^{-1}G_{0,E}^+.
\tag{30}
$$

An actual square-integrable solution of (28) has this outgoing representation. In each free open channel, the unwanted homogeneous solution is excluded by square integrability; in each zero or closed channel the decaying homogeneous Dirichlet solution is zero. These facts first apply to $f=G_{0,E}^+(j_E-V_Ef)$ and then (29) gives uniqueness. Consequently

$$
\boxed{f=G_E^+j_E,\qquad \mathcal A_Ej_E=0,}
\tag{31}
$$

where $\mathcal A_E$ is the outgoing amplitude map of the **distorted** finite-channel exterior problem. It is a finite collection of linear constraints for the fixed ordinary sum. Equivalently, with the amplitude normalization of the cited note,

$$
\operatorname{Im}\langle j_E,G_E^+j_E\rangle
=\sum_{a\text{ open}}\frac{k_a}{2}|(\mathcal A_Ej_E)_a|^2=0.
\tag{32}
$$

The zero-energy channels carry no positive outgoing flux in this identity. Their decaying multipole coefficients are still permitted and are obtained from the corresponding threshold coefficient functionals of $G_E^+j_E$. Thus (31)--(32) do not turn a threshold Green coefficient into zero.

This is a constraint on the core data of an actual BFSS eigenfunction after the full massive and high internal components have been eliminated. It is stronger than the bare free-channel residual's zero on a momentum sphere: the interaction, its virtual complementary response, and the specified exterior boundary condition are already included in $\mathcal A_E$.

## Remaining spectral issue

The exterior inverse in (30) has no exceptional energy at the fixed $E$ once its interface is sufficiently far out. That fact does not solve the global eigenvalue problem. One must match this exterior solution to a regular core solution across the artificial interface. The core can have eigenvalues and its real matching operator can have a kernel. The optical identity says that an eigenvector in that kernel must also lie in the kernel of the open distorted radiation map.

The [matching note](distorted-exterior-matching.md) formulates this as $\ker M_E^+=\ker A_E^{\mathrm{core}}\cap\ker T_E^{\mathrm{rad}}$. This note supplies the global exterior projection, massive inverse, interaction map, full physical outgoing inverse, and actual-source reduction needed there. The companion [finite core radiation matrix](finite-core-radiation-matrix.md) uses the full physical Poisson map (F3), local ellipticity at the compact interface, and high-boundary-mode coercivity to reduce the complete matching operator to a finite matrix, including its interior-eigenvalue augmentation. It does not replace the infinite physical boundary by the finite scattering-channel space.

The remaining spectral issue is injectivity of the distorted radiation map on the Hermitian finite matching kernel. Neither small exterior error nor the finite number of open channels implies that injectivity. No entry, rank, or positivity of the core radiation matrix is determined by the construction above.

An exact globally homogeneous growing threshold test has the same core-matching obstruction. The finite fast dressing already controls its exterior differential source, but completing it globally cannot be justified by silently inverting $H_3-E$ at a possible eigenvalue. The new exterior reduction isolates this obstruction in a concrete finite-channel boundary problem without claiming that it vanishes.
