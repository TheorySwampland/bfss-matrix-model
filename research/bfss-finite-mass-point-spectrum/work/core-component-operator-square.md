# Operator square and induced component current

**Batch 86 continuation.** The [singlet depletion](core-component-singlet-depletion.md) supplies sharp full and half-color-singlet columns and an energy-preserving Schur reduction on the physical Dirichlet space. The [nested-current bound](core-component-nested-current-bound.md) gives explicit rank-independent constants while retaining the derivative and zero-point tradeoff. Neither result proves a complementary well gap.

## Result

The original component oscillator admits an exact operator-valued square completion. Its induced current counterterm remains a positive full-Fock matrix, and the remainder retains all current noncommutativity. The identity holds on the actual joint Dirichlet form without changing the retained kinetic energy, source Gram or covariance. It does not require a momentum translation.

Three precise limitations accompany this interface. Soft color modes cannot be deleted: the regularized current counterterm has a rank-uniform inverse-mass divergence on commuting retained backgrounds. The positive square has an exact whole-fiber kernel in the simultaneous half-color singlet sector. Pair curvature misses a different sector where the counterterm is maximal, while nested curvature detects that counterterm at scale $h^2$. Turning the nested identity into coercivity requires additional derivative control.

A variable Gaussian reference is also quantified. Its retained-coordinate derivative cost has an exact formula and a rank-independent bound. With an actual supported cutoff, the diagonal, full off-diagonal current and retained derivative couplings define a conditional Schur form. No reference-projection capture or useful uniform complementary gap is asserted. This is a new exact operator interface, not a resolution of the capped scalar well or the finite-mass point-spectrum problem.

These batch-85 results are pending independent review. The accepted [component current algebra](core-component-wick-influence.md) and [complete native conditioning](core-component-chronological-heat.md) are used unchanged. The companion [killed chronological response](core-killed-chronological-response.md) retains the current and boundary response by a different route.

## Original form and exact square

Write $y=x_9$, $\xi=(x_1,\ldots,x_8)$, and keep the original normalization and complete Fock module:

$$
\begin{gathered}
h=d^{-1},\qquad d=N^2-1,\qquad \delta=(Nd)^{-1/2},\\
\mathscr H_D=-h^2\Delta_\xi-h^2\Delta_y
+2U_8(\xi)+y^TB_\xi y+2\Phi(0,\xi)+J\cdot y,
\qquad B_\xi=\frac dN\sum_{j=1}^8\operatorname{ad}_{\xi_j}^2\ge0,\\
J_a=2\delta(K_a^+-K_a^-),\qquad K_a=K_a^++K_a^-,\qquad
[J_a,J_b]=4i\delta^2f_{ab}^{\ \ c}K_c,
\quad [K_a,J_b]=if_{ab}^{\ \ c}J_c.
\end{gathered}
\tag{1}
$$

Let $\kappa>0$ be fixed. Define the positive color matrices and full-Fock counterterm

$$
\begin{gathered}
C_\kappa=B_\xi+\kappa I,\qquad \Omega_\kappa=C_\kappa^{1/2},\\
A_{\kappa,a}=h\partial_{y_a}+(\Omega_\kappa y)_a
+\frac12(\Omega_\kappa^{-1})_{ab}J_b,\qquad
T_\kappa(\xi)=\frac14\sum_{a,b}J_a(C_\kappa^{-1})_{ab}J_b\ge0.
\end{gathered}
\tag{2}
$$

The positivity of $T_\kappa$ follows by writing it as one quarter of the sum of squares of the Hermitian current family $\Omega_\kappa^{-1}J$. Its coefficient matrix is real symmetric, so the expression is self-adjoint despite noncommuting currents. Direct expansion gives, on the original compact Dirichlet core,

$$
\boxed{
-h^2\Delta_y+y^TB_\xi y+J\cdot y
=\sum_aA_{\kappa,a}^*A_{\kappa,a}
+h\operatorname{Tr}\Omega_\kappa-T_\kappa-\kappa|y|^2.}
\tag{3}
$$

Only the derivative in $y$ is integrated by parts. Consequently the full native form is exactly

$$
\boxed{
\begin{aligned}
q_D[u]={}&h^2\|\nabla_\xi u\|^2+\sum_a\|A_{\kappa,a}u\|^2\\
&+\int_D\left\langle u,
\left[2U_8+2\Phi(0,\xi)+h\operatorname{Tr}\Omega_\kappa
-T_\kappa-\kappa|y|^2\right]u\right\rangle d\xi\,dy.
\end{aligned}}
\tag{4}
$$

The identity extends by form closure. The original joint domain, its complete Fock states and all retained derivatives remain. There is no derivative of $C_\kappa$ in this identity because no variable change or projection has been made. In particular it applies to the actual source before any observation, with its Gram and complete covariance unchanged. The mass term $-\kappa|y|^2$ is essential and has not been dropped.

There is also no assumed common operator translation of $y$. Current noncommutativity remains explicitly in

$$
[A_{\kappa,a},A_{\kappa,b}]
=\frac14(\Omega_\kappa^{-1})_{ac}
(\Omega_\kappa^{-1})_{be}[J_c,J_e].
\tag{5}
$$

Discarding the positive square in (4) is a valid lower comparison, but replacing its matrix counterterm by a scalar norm is a further loss not made here.

## Soft color mode obstruction

Let $P_0$ project onto $\ker B_\xi$. Spectral decomposition in the color index gives the positive operator contribution

$$
T_\kappa\ge\frac1{4\kappa}
\sum_{a\text{ in an orthonormal basis of }\ker B_\xi}J_a^2.
\tag{6}
$$

For mutually commuting retained matrices, the kernel contains a Cartan subalgebra. The accepted half-color modules contain their highest-weight $8\rho$ representations. On a tensor of a highest-weight vector in one half and a lowest-weight vector in the other, the Cartan current eigenvalue vector is $32\delta\rho$. Thus

$$
\sum_{a\in\mathfrak h}J_a^2v
=\frac{256}{3}v,
\qquad \|\rho\|^2=\frac{Nd}{12},
\qquad
\langle v,T_\kappa v\rangle\ge\frac{64}{3\kappa}\|v\|^2.
\tag{7}
$$

This is a witness to the actual matrix singularity, not a replacement of $T_\kappa$ by its norm. A pseudoinverse that deletes the kernel would omit a nonzero original current coupling.

The same issue is visible before square completion. Fix such a commuting retained tuple and choose a nonzero Cartan direction $H\in\ker B_\xi$. The Hermitian current $J(H)$ has a negative eigenvalue. Translating a fixed compact bosonic test function along $y=sH$ in that spin state yields

$$
q_{\rm fiber}[u_s]
=s\,\langle v,J(H)v\rangle+O(1)\longrightarrow-\infty.
\tag{8}
$$

Here the conditional whole-fiber operator freezes $\xi$ and omits its kinetic energy. Its quadratic bosonic action is unchanged by the translation because $B_\xi H=0$. The negative current eigenvalue exists since $J(H)$ is nonzero and traceless; equivalently its normalized full-Fock second moment is $16|H|^2/d$. Equation (8) does not apply to a bounded Dirichlet fiber and does not contradict positivity of the full physical operator. It identifies why the original finite boundary and retained kinetic energy cannot be removed in a global component argument.

## Exact kernel and actual boundary cost

For a fixed positive reference matrix $C$ write $\Omega=C^{1/2}$, $A_a=h\partial_{y_a}+(\Omega y)_a+(\Omega^{-1}J)_a/2$, and $R_C=\sum_aA_a^*A_a$. Put

$$
\mathcal F_{\rm triv}
=\bigcap_a\ker K_a^+\cap\bigcap_a\ker K_a^-.
\qquad
g_C(y)=\frac{(\det\Omega)^{1/4}}{(\pi h)^{d/4}}
\exp\left[-\frac{y^T\Omega y}{2h}\right].
\tag{9}
$$

This Fock subspace is nonzero: each half module $\Lambda(\mathbb C^4\otimes\mathfrak{sl}_N)$ contains its exterior vacuum. On the whole component space the kernel is exactly

$$
\boxed{\ker R_C=g_C\otimes\mathcal F_{\rm triv}.}
\tag{10}
$$

For the converse, zero form energy implies $A_a u=0$ for every $a$. Local regularity permits their commutators to be taken. Inverting $\Omega^{-1}$ in (5) gives $[J_a,J_b]u=0$. The contraction $\sum_{a,b}f_{ab}^{\ c}f_{ab}^{\ e}=2N\delta_{ce}$ then gives $K_cu=0$. Commuting $K_c$ through $A_a$ gives $[K_c,J_b]u=0$, and the same contraction implies $J_bu=0$. Hence both $K^+$ and $K^-$ annihilate $u$. The remaining first-order equations are the centered scalar Gaussian equations, proving (10).

For the actual Dirichlet fiber $D_\xi$, every scalar supported cutoff and $v\in\mathcal F_{\rm triv}$ instead give the exact boundary cost

$$
\boxed{
\frac{q_{R_C}[\chi g_Cv]}{\|\chi g_Cv\|^2}
=h^2\frac{\int_{D_\xi}|\nabla_y\chi|^2g_C^2dy}
{\int_{D_\xi}\chi^2g_C^2dy}.}
\tag{11}
$$

A bounded Dirichlet fiber may have no zero vector, but this alone provides no rank-uniform gap. For example, suppose it contains $|y|<R_f$, $\|y\|_{\rm op}<M_f/\sqrt N$, and $C\ge\kappa I$. A cutoff equal to one on the half-radius region has $|\nabla\chi|^2\le C_0(R_f^{-2}+NM_f^{-2})$. If $R_f^2\sqrt\kappa\ge8$ and $M_f^2\sqrt\kappa\ge64\log9$, then its Gaussian normalization is at least $1/2$, and (11) is at most $2C_0h^2(R_f^{-2}+NM_f^{-2})\to0$. The normalization bound follows from $\mathbb E_{g_C^2}|y|^2\le1/(2\sqrt\kappa)$ and a $1/4$ complex-sphere net: the inner operator-cap failure probability is at most $2\exp[2N\log9-M_f^2\sqrt\kappa\,d/(16N)]\le2\cdot9^{-N}$. Lipschitz cutoffs can be approximated in the form domain. These are explicit margin conditions for this fiber example, not an assumption on every original fiber.

The counterterm also vanishes on the kernel in (10), so that kernel does not rule out a relative bound involving $T_C$. Further, $2\Phi(0,\xi)$ can couple these half-color sectors, and the retained derivatives are still present. No zero vector of the physical Hamiltonian is constructed.

## Pair and nested current curvature

For the isotropic positive reference $C=bI$, retain the full current counterterm $T_b=V_J/(4b)$, where $V_J=\sum_aJ_a^2$. The pair curvature is

$$
F_{ab}:=[A_a,A_b]
=\frac{i\delta^2}{b}f_{ab}^{\ \ c}K_c,
\qquad
\boxed{\sum_{a,b}F_{ab}^*F_{ab}
=\frac{2}{Nd^2b^2}C_{\rm tot},
\quad C_{\rm tot}=\sum_cK_c^2.}
\tag{12}
$$

The accepted diagonal singlet in $V_{8\rho}\otimes V_{8\rho}$ obeys

$$
K_av=0\ \text{for every }a,
\qquad V_Jv=\frac{320}{3}v,
\qquad T_bv=\frac{80}{3b}v.
\tag{13}
$$

Thus pair curvature vanishes on scalar bosonic multiples of this vector while the current counterterm is maximal. The positive remainder itself need not vanish there. The next exact commutator detects what the pair curvature misses:

$$
\begin{gathered}
[A_c,F_{ab}]
=-\frac{\delta^2}{2b^{3/2}}
f_{ab}^{\ \ e}f_{ce}^{\ \ g}J_g,\\
\boxed{
\sum_{a,b,c}[A_c,F_{ab}]^*[A_c,F_{ab}]
=\frac{V_J}{d^2b^3}
=\frac{4T_b}{d^2b^2}.}
\end{gathered}
\tag{14}
$$

The two structure-constant contractions each contribute $2N$. Equation (14) is an exact interaction identity at scale $h^2T_b$. Converting a norm of $[A_c,[A_a,A_b]]u$ into the first-order energy $\sum_a\|A_au\|^2$ requires additional derivative or oscillator-number control, including its constants and actual boundaries. No such conversion, uniform gap or positive correction to (4) is claimed here.

## Retained derivative of a Gaussian reference

The form identity (4) has no hidden retained derivative. Such derivatives do arise if its scalar reference is used as a varying projection. For fixed $\kappa>0$, let $g_\xi=g_{C_\kappa(\xi)}$ be the uncut normalized scalar Gaussian. For a retained coordinate $\xi^\nu$, put $D_\nu=\partial_\nu\Omega_\kappa$. Then

$$
\begin{gathered}
\Omega_\kappa D_\nu+D_\nu\Omega_\kappa=\partial_\nu B_\xi,\\
\partial_\nu\log g_\xi
=\frac14\operatorname{Tr}(\Omega_\kappa^{-1}D_\nu)
-\frac1{2h}y^TD_\nu y,\\
\boxed{
h^2\sum_\nu\|\partial_\nu g_\xi\|^2
=\frac{h^2}{8}\sum_\nu
\operatorname{Tr}(\Omega_\kappa^{-1}D_\nu
\Omega_\kappa^{-1}D_\nu).}
\end{gathered}
\tag{15}
$$

The last identity follows from the variance of a quadratic Gaussian form with covariance $h\Omega_\kappa^{-1}/2$. It remains valid when $B_\xi$ and its derivative do not commute. There is an exact color derivative sum:

$$
\boxed{
\sum_\nu\|\partial_\nu B_\xi\|_{\rm HS(color)}^2
=12d^2|\xi|^2,
\qquad
h^2\sum_\nu\|\partial_\nu g_\xi\|^2
\le\frac{3|\xi|^2}{8\kappa^2}.}
\tag{16}
$$

Indeed, for $D_a=\operatorname{ad}_{t_a}$ and $D_x=\operatorname{ad}_x$, $\sum_aD_a^2=2NI$ and $\sum_aD_aD_xD_a=ND_x$. Hence $\sum_a\operatorname{Tr}\{D_a,D_x\}^2=12N^2|x|^2$. Multiplication by $(d/N)^2$ and summation over retained components proves the first identity. The Sylvester equation in (15) gives $\|D_\nu\|_{\rm HS}\le\|\partial_\nu B\|_{\rm HS}/(2\sqrt\kappa)$; using $\Omega_\kappa\ge\sqrt\kappa I$ proves the bound. It is rank independent but singular as $\kappa\downarrow0$, so it is not a free transport term.

The uncut Gaussian does not satisfy a general native Dirichlet boundary. On a retained patch where a smooth supported family can be chosen, use instead

$$
\varphi_\xi(y)=\frac{\chi(\xi,y)g_\xi(y)}{Z(\xi)^{1/2}},
\qquad Z(\xi)=\int_{D_\xi}\chi(\xi,y)^2g_\xi(y)^2dy>0,
\qquad \operatorname{supp}\chi\subset D.
\tag{17}
$$

Every derivative of this cutoff and normalization must be included. In particular its exact derivative cost is

$$
\|\partial_\nu\varphi_\xi\|^2
=\operatorname{Var}_{\varphi_\xi^2dy}
\left(\partial_\nu\log\chi-\frac{y^TD_\nu y}{2h}\right).
\tag{18}
$$

The formula is interpreted where $\chi>0$ and by the corresponding $L^2$ derivative at its zeros. The constant trace term in (15) disappears in the variance, while normalization is exactly accounted for. Formula (16) cannot simply be substituted for (18) on a moving native fiber.

## Actual projected and complementary form

The supported real normalized reference defines an isometry $Vf(\xi,y)=\varphi_\xi(y)f(\xi)$ and projections $P=VV^*$, $Q=I-P$. Let $H_y^{\rm bos}=-h^2\Delta_y+y^TB_\xi y$, and define

$$
e_\varphi=\langle\varphi,H_y^{\rm bos}\varphi\rangle_y,
\qquad \eta_a=\int y_a\varphi^2dy,
\qquad b_\varphi=\sum_\nu\|\partial_\nu\varphi\|_y^2.
\tag{19}
$$

The diagonal form is exactly

$$
\boxed{
V^*\mathscr H_DV
=-h^2\Delta_\xi+2U_8+2\Phi(0,\xi)
+e_\varphi I+\sum_a\eta_aJ_a+h^2b_\varphi I.}
\tag{20}
$$

The real normalization gives $\langle\varphi,\partial_\nu\varphi\rangle_y=0$, but does not remove $b_\varphi$. An asymmetric native cutoff can have $\eta\ne0$. The exact off-diagonal map on the common core is

$$
\boxed{
\begin{aligned}
Kf:=Q\mathscr H_DVf
=Q\Bigl[&-2h^2\sum_\nu(\partial_\nu\varphi)\partial_\nu f\\
&+\left(-h^2\Delta_\xi\varphi
+H_y^{\rm bos}\varphi+\sum_a y_a\varphi J_a\right)f\Bigr].
\end{aligned}}
\tag{21}
$$

Thus the induced coupling contains both the original current and the complete retained-coordinate transport. Neither may be replaced by its frozen first-excited oscillator contribution without a new bound.

If a real spectral parameter $z$ makes the complementary form $H_Q-z:=Q\mathscr H_DQ-z$ strictly positive with a bounded inverse on the relevant complement, then its actual Schur form is

$$
\boxed{
\begin{gathered}
F(z)=V^*\mathscr H_DV-z-K^*(H_Q-z)^{-1}K,\\
q_{\mathscr H_D-z}[Vf+w]
=\langle f,F(z)f\rangle
+\left\|(H_Q-z)^{1/2}
\left[w+(H_Q-z)^{-1}Kf\right]\right\|^2,
\qquad w\in\operatorname{ran}Q.
\end{gathered}}
\tag{22}
$$

This is the exact completion in the complementary form, first on a common domain and then by its usual form closure wherever the displayed maps are defined. No useful uniform complementary gap near the spectral range of interest has been established. For a physical-space application the supported reference must also respect the physical projection, for example through an equivariant construction. An actual lower Gram bound for $V^*X$, and the covariance and energy of its discarded component, remain separate source requirements. The identity (4) needs none of these projection assumptions because it precedes any projection.

## Scope and provenance

The original problem now has an exact operator square with its full induced current interaction, an explicit soft-mode obstruction, the complete annihilator kernel, and a nested-current identity that identifies a possible further coercivity mechanism. Its reference transport and actual Schur coupling are written with their derivative and boundary costs. None of these statements supplies the unresolved conversion from nested curvature to a useful uniform form gain, or the complementary gap and source capture needed for projected elimination.

The own-unit entry was reread in full. The kernel, boundary and nested-current derivations were developed with a focused helper and read in full; the new retained derivative constants were checked in that same calculation. No other research unit, forum, partner material, AGENTS2.md, numerical spectrum or unchanged certificate rerun was used. No old file, metadata or commit was changed.
