# SU(4) double-spectator regularity

Date: 2026-10-20. Status: a generator comparison for the actual cut Gaussian embedding on the complete channel form graph; its composition gives the previously missing double-spectator intertwiner. A direct weak-commutator argument then proves Dini regularity of the corrected localized SU(4) current. Together with the existing nonthreshold positivity and domain results, this gives the physical weighted LAP on compact nonthreshold intervals avoiding parent point energies, and excludes positive singular-continuous spectral measure. No estimate at a cluster threshold or across a parent atom is asserted. These deductions await independent review. The unit [ENTRY](../ENTRY.md) and [input guide](../input/README.md) were read in full. The forum is closed and there is no partner unit.

## Result and input

Use exactly the geometric fields, compact fast sections, physical cutoffs, and bounded corrections of [balanced flow regularity](su4-balanced-flow-regularity.md), [resolvent current compression](su4-resolvent-current-compression.md), and [nonthreshold product current](su4-nonthreshold-product-current.md). Write

$$
G_m=-i\left(V_m\cdot\partial+\tfrac12\operatorname{div}V_m\right),
\qquad
A_{4,U}=A_{4,0}+D_4,
\qquad
A_{4,0}=\overline{F_4(H_4)G_4F_4(H_4)}.
\tag{1}
$$

The divergence in (1) uses the physical measure, or the ordinary divergence after the exact half-density transformation. The actual self-adjoint realizations and the relation between these two representations are the ones already fixed in the cited notes. In particular,

$$
V_m(X)=X+b_m(X),\qquad
\|b_m\|_\infty+\|Db_m\|_\infty<\infty,
\qquad H_m\in C^2(G_m),\quad m=2,3,4.
\tag{2}
$$

The last assertion is resolvent regularity of the unfiltered geometric field. It is not regularity of the corrected current by assumption.

Let $I_{31}=L_{31}^*$ be an actual cut $31$ embedding, and let $I_{32}=L_{2}^*$ be the actual cut $2+1$ embedding in its SU(3) child. Keep their original output cutoffs. In fixed mass-normalized Jacobi coordinates put

$$
K_{211}=H_2+T_y+T_z,\qquad
g_{211}=G_2+a_y+a_z,\qquad y,z\in\mathbb R^9.
\tag{3}
$$

The two dilations act on distinct center factors. Choose compact smooth $f$, the original fixed child factor $F_3$, and compact smooth $\eta_4$ supported strictly inside $\{F_4=1\}$. For a smooth scalar cutoff $\kappa_L=\kappa(\langle B\rangle/L)$ define

$$
T_L=\eta_4(H_4)I_{31}
\bigl(F_3(H_3)\otimes1_z\bigr)
\bigl(I_{32}\otimes1_z\bigr)\kappa_L f(K_{211}).
\tag{4}
$$

Then the following stronger version of the requested polynomial estimate holds:

$$
\boxed{
T_LD(g_{211})\subset D(A_{4,U}),\qquad
\sup_{L\ge1}
\|A_{4,U}T_L-T_Lg_{211}\|<\infty.
}
\tag{5}
$$

The extension in (5) starts on a model core. Neither spectator is truncated. The comparison generator on its right is the complete unfiltered geometric product generator. The actual parent generator on its left includes the bounded correction.

For $B_{4,U}=i[H_4,A_{4,U}]$, already known to be bounded, the other conclusion is

$$
\boxed{
\int_0^1
\left\|
e^{itA_{4,U}}\eta_4(H_4)B_{4,U}\eta_4(H_4)e^{-itA_{4,U}}
-\eta_4(H_4)B_{4,U}\eta_4(H_4)
\right\|\frac{dt}{t}<\infty.
}
\tag{6}
$$

The proof uses the recorded power-tail approximants with polynomial local graph bounds for the compact child corrections. Those quantitative properties are working inputs from the nonthreshold-product and current-compression notes. Internal compactness without those properties would not suffice. The new ingredient is the actual geometric embedding estimate below, which allows those compact approximations to be lifted twice without introducing a spectator cutoff.

## One-step geometric defect

For a channel $a$ let

$$
K_a=\sum_jH_{m_j}+T_C,\qquad
g_a=\sum_jG_{m_j}+a_C,\qquad
\mathcal V_a=D((K_a+1)^{1/2}),\qquad
\mathcal V_m=D((H_m+1)^{1/2}).
\tag{7}
$$

Use the complete physical child spaces and the prescribed center Clifford factors. The actual form comparison gives bounded maps

$$
I_a:\mathcal V_a\longrightarrow\mathcal V_m,\qquad
I_a^*:\mathcal V_m\longrightarrow\mathcal V_a.
\tag{8}
$$

These are the cut versions of the form-preserving maps in equation (4) of the current-compression note. Smooth cutoffs contribute their usual bounded charge commutators. The finite hierarchy and fixed support margins make the constants uniform over its annuli.

The additional estimate proved here is

$$
\boxed{
E_a:=G_mI_a-I_ag_a
\in\mathcal B(\mathcal V_a,\mathcal H_m).
}
\tag{9}
$$

It holds for $m=3$ and its $2+1$ chart, and for all four SU(4) chart types. Equation (9) is a form-graph-to-Hilbert estimate. Its first-order overlap term need not be bounded on the unfiltered model Hilbert space.

### Product plateau

Flatten the exact orbit density before writing the calculation. In scalar-normal coordinates let $b=(C,B)$, let $Y$ have real dimension $n_f$, and write the normalized section as $\omega_b(Y)$. On a direct product plateau,

$$
v_b=(C,V_{\rm ch}(B)),\qquad
G_{\rm prod}
=-i\left(
v_b\cdot\partial_b-\tfrac12Y\cdot\partial_Y
+\tfrac12\operatorname{div}_bv_b-\tfrac{n_f}{4}
\right).
\tag{10}
$$

The density term has not been discarded: conjugation by the exact density square root removes the term $\tfrac12V\log j$ in the generator written in the measure $j\,db\,dY$. The scalar-normal identification is part of the coordinate prescription, so (10) includes its moving normal bundle.

Before the fixed fast cutoff, simultaneous slow scaling gives

$$
\omega_{\lambda b}(Y)
=\lambda^{n_f/4}\omega_b(\sqrt\lambda\,Y),
\qquad
\left(\mathsf E_b-\tfrac12\mathsf E_Y-\tfrac{n_f}{4}\right)
\omega_b=0.
\tag{11}
$$

The positive frequency matrix is homogeneous of degree one. The finite fermion line and the normal polar identification have degree zero; their chosen covariant reference normalization respects this scaling. For the $211$ section this also follows directly from equations (21), (35), and (38) of [double-singleton form](su4-double-singleton-form.md). The same construction and real section transport are recorded for $31$ in [three-plus-one reduction](su4-three-plus-one-reduction.md#covariant-vacuum-and-retained-charge).

For the uncut multiplication embedding $J_af=\omega_bf$, the exact product rule and (11) give

$$
(G_{\rm prod}J_a-J_ag_a)f
=-i\left(\sum_j b_{m_j}(B_j)\cdot\partial_{B_j}\omega_b\right)f.
\tag{12}
$$

There is no $|C|\,|\partial_C\omega_b|$ estimate in this step: the common Euler derivative cancels exactly. The Gaussian parameter bound is

$$
\|\partial_b\omega_b\|_{\rm fiber}\le C/R,\qquad
\|b_{m_j}\|_\infty\le C,
\tag{13}
$$

on the fixed-gap cone with external radius $R$. Thus (12) is an $O(R^{-1})$ multiplication map, uniformly in the complete child cone.

For $211$, $n_f=80$, and the full center variable has dimension $18$. Formula (12) becomes precisely $-i\,b_2(B)\cdot\partial_B\omega_b$. Both independent centers have already been included in (11); no estimate depends on their individual sizes beyond the fixed channel gap condition.

Multiplying the Gaussian by its fixed interior fast cutoff and normalizing produces an additional term smaller than every prescribed inverse power of $R$. Its support lies where the Gaussian has fixed nonzero fast distance from zero. The same holds for the required finite section derivatives. The physical slow and angular cutoffs in $I_a$ add $-i(V_m\chi_a)J_a$. A homogeneous slow-ratio or frame cutoff has zero Euler derivative, and the bounded correction in (2) gives a bounded remaining derivative. An inner radial cutoff has a compact transition. These are bounded additions to (9).

Homogeneous normal frames can be used on each fixed angular patch. Common radial dilation fixes their angular coordinates. The bounded child correction changes the frame by $O(R^{-1})$, already included in (13). The argument therefore does not impose a bound on an angular generator or on the child's residual gauge representation.

### Actual overlap

The parent field in (1) is the actual blended field. On each padded low-potential refinement overlap, the aligned comparison in [cluster-compatible deformation](su4-cluster-compatible-deformation.md#gauge-alignment), strengthened in the flow note, gives

$$
e=V_m-V_{\rm prod},\qquad
|e|\le \frac C R(|Y_{\rm ref}|+|Y_{\rm ref}|^2),
\qquad |De|\le C/R.
\tag{14}
$$

Here $Y_{\rm ref}$ is the direct finest normal coordinate, not necessarily only the coarse fast variable. Its width is fixed on this overlap. Hence the differential part of $G_m-G_{\rm prod}$ has coefficients $O(R^{-1})$, and its half-density coefficient has the same bound. Applying it to $I_af$ and using the actual weighted kinetic estimate gives

$$
\begin{aligned}
\|(G_m-G_{\rm prod})I_af\|
&\le C\bigl(\|R^{-1}\nabla I_af\|+\|R^{-1}I_af\|\bigr)\\
&\le CR^{-1/2}\|I_af\|_{\mathcal V_m}
\le C'\|f\|_{\mathcal V_a}.
\end{aligned}
\tag{15}
$$

This is the universal weighted charge-graph estimate on the fixed-width tube, followed by (8). In particular it does not require a separate unweighted child kinetic bound. Equivalently, in the model variables one can use

$$
T_B\le H_{\rm ch}+C\langle B\rangle,\qquad |B|\le cR,
\tag{16}
$$

after a local charge IMS partition: the factor $R^{-1}$ in (15) controls its linear Yukawa loss, and the center kinetic energy is already a positive summand of $K_a$.

The gauge alignment is handled in the physical representation by the finite full-fermion multiplier of the deformation construction. Its derivative at parameter zero is bounded, of size $O(|Y_{\rm ref}|/R)$ on the low-potential overlap. It contributes a bounded zeroth-order term to (15). The full physical Gauss identity is used; a residual child orbital generator is not replaced by a finite spin.

On a compact activation region the coefficients and local elliptic constants are bounded. On a coercive activation collar, both vector fields differ from ordinary dilation by bounded fields, while the separate bosonic graph estimate controls $\nabla$. Their bounded first derivatives control the divergence term. The corresponding part of (15) follows from that coercive graph estimate rather than from extending (14) outside its stated support. The fixed fast cutoff remains present in these statements.

These cases cover the actual cut embedding support. A fixed partition and the bounded charge commutators of its cutoffs combine them into (9). In a $31\to211$ collar the complete SU(3) child field is retained. In a direct binary-to-regular collar its actual child partition transition is the one treated in the existing overlap construction; it is not replaced by an exact regular plateau.

## Composition with two spectators

For the nested pair, set

$$
\mathcal I=I_{31}
\bigl(F_3(H_3)\otimes1_z\bigr)
\bigl(I_{32}\otimes1_z\bigr),
\qquad g_{31}=G_3+a_z.
\tag{17}
$$

On the product core, the exact telescoping identity is

$$
\begin{aligned}
G_4\mathcal I-\mathcal Ig_{211}
={}&E_{31}(F_3\otimes1)(I_{32}\otimes1)\\
&+I_{31}([G_3,F_3(H_3)]\otimes1)(I_{32}\otimes1)\\
&+I_{31}(F_3\otimes1)(E_{32}\otimes1).
\end{aligned}
\tag{18}
$$

The first and third terms are bounded from $\mathcal V_{211}$ to $\mathcal H_4$ by (8)–(9). Tensoring (9) at rank three with $1_z$ is legitimate because the enlarged positive form graph contains the old one. The middle term is bounded on the Hilbert space: (2) gives $[G_3,F_3(H_3)]\in\mathcal B$. Thus

$$
G_4\mathcal I-\mathcal Ig_{211}
\in\mathcal B(\mathcal V_{211},\mathcal H_4).
\tag{19}
$$

In particular a large SU(3) child radius, caused by its free center $y$, never multiplies a derivative of a truncated SU(2) variable.

The internal cutoff satisfies

$$
\sup_{L\ge1}\|\kappa_L\|_{\mathcal B(\mathcal V_{211})}<\infty,
\qquad
\sup_{L\ge1}\|[g_{211},\kappa_L]\|<\infty.
\tag{20}
$$

For the first estimate, commute the child charge through $\kappa_L$; the commutator is a bounded Clifford multiplier of size $O(L^{-1})$. For the second,
$[G_2,\kappa_L]=-iV_2\cdot\nabla\kappa_L$ is bounded by (2). The two center generators commute with $\kappa_L$.

The product $K_{211}$ has the geometric $C^1(g_{211})$ form calculus inherited from (2) and the free center dilation. Consequently $[g_{211},f(K_{211})]$ is bounded. Apply (19)–(20), and then $[G_4,\eta_4(H_4)]\in\mathcal B$, to (4). This proves

$$
\sup_{L\ge1}\|G_4T_L-T_Lg_{211}\|<\infty.
\tag{21}
$$

The plateau identity

$$
A_{4,0}\eta_4(H_4)-\eta_4(H_4)G_4
=F_4(H_4)[G_4,\eta_4(H_4)]
\tag{22}
$$

replaces $G_4$ by $A_{4,0}$ in the same calculation before the outer factor is applied. Adding $D_4T_L$ is bounded uniformly in $L$, since $D_4$ and $T_L$ are bounded. This proves the norm assertion in (5).

For the domain assertion begin with compact smooth model vectors, followed by the displayed smooth spectral factors. The charge spatial functional calculus preserves their finite moments, and local ellipticity and the actual section derivatives put their images in the geometric generator domain. The weak differential identities above therefore hold on this core. Approximate in the $g_{211}$ graph norm and use the bounded right side of (5) and closedness of $A_{4,U}$. This gives the claimed inclusion and the bounded extension. The same argument supplies the corresponding one-step core extensions needed below.

No energy factor has been commuted through a physical cone. In particular $F_3(H_3)$ stays between the two cut embeddings in (17). The output cutoff in $I_{31}$ is still applied after that nonlocal factor.

## Direct regularity of a cut lift

For the corrected-current conclusion, it is useful to avoid introducing any further model-energy insertion error. The form-graph estimate (9), together with the actual parent energy factors, already suffices.

Let $d=d^*$ be a bounded child operator whose left and right child energies have fixed compact support, and regard $D=d\otimes1_C$ as a model operator. Suppose initially that $d\in C^1(G_{\rm ch})$. Then

$$
D\in\mathcal B(\mathcal V_a),\qquad
[g_a,D]=[G_{\rm ch},d]\otimes1_C\in\mathcal B.
\tag{23}
$$

Indeed the child energy part of $Du$ is bounded by the compact output-energy support of $d$, while $D$ commutes with the spectator kinetic energy. More directly,

$$
\|(K_a+1)^{1/2}Du\|
\le C_{\Lambda}\|d\|\,\|(K_a+1)^{1/2}u\|,
\tag{24}
$$

if $d=\mathbf1_{[0,\Lambda]}(H_{\rm ch})d\mathbf1_{[0,\Lambda]}(H_{\rm ch})$. The same estimate holds for a sum of corrections in two children.

For compact smooth parent energy functions $u,v$ put

$$
\mathcal L_{u,v}(d)=u(H_m)I_aDI_a^*v(H_m).
\tag{25}
$$

On the physical core its weak commutator with $G_m$ is exactly

$$
\begin{aligned}
[G_m,\mathcal L_{u,v}(d)]
={}&[G_m,u(H_m)]I_aDI_a^*v(H_m)\\
&+u(H_m)E_aDI_a^*v(H_m)\\
&+u(H_m)I_a[g_a,D]I_a^*v(H_m)\\
&-u(H_m)I_aDE_a^*v(H_m)\\
&+u(H_m)I_aDI_a^*[G_m,v(H_m)].
\end{aligned}
\tag{26}
$$

Every line is bounded. For the second line use

$$
I_a^*v(H_m):\mathcal H_m\longrightarrow\mathcal V_a,
\quad D:\mathcal V_a\longrightarrow\mathcal V_a,
\quad E_a:\mathcal V_a\longrightarrow\mathcal H_m.
\tag{27}
$$

The fourth line is the adjoint version of the same bound, with the two spectral factors exchanged. It is interpreted through that bounded pairing, not through an unsupported assertion that $E_a^*$ is Hilbert-space bounded. The other lines use (2), (8), and (23).

A bounded weak commutator on a $G_m$ core implies that the bounded operator in (25) belongs to $C^1(G_m)$: regularize the two test vectors by the geometric flow, integrate the bounded weak derivative, and pass to the limit. Thus

$$
\|[G_m,\mathcal L_{u,v}(d)]\|
\le C_{u,v,\Lambda}
\bigl(\|d\|+\|[G_{\rm ch},d]\|\bigr).
\tag{28}
$$

This is an actual cut-lift estimate. There is no truncation of the spectator and no total product-energy projection in (25)–(28).

## Recursive approximation

The compact pieces of $d_2$ and of $d_3-D_{32}$ have the two-sided power-tail approximants with polynomial local graph bounds recorded in the nonthreshold-product note. These give self-adjoint approximants $c_{m,L}$, supported in one fixed child energy band, with

$$
\|c_m-c_{m,L}\|\le CL^{-\epsilon},
\qquad
\|c_{m,L}\|+\|[G_m,c_{m,L}]\|\le C(1+L)^M,
\qquad \epsilon>0.
\tag{29}
$$

Here is the passage from the recorded local bounds to the second estimate, so that regularity is not being assumed in (29). Before the smooth endpoint energy factors, the truncated kernels have both physical slots inside $\rho\le CL$ and polynomial local Sobolev bounds. Applying the first-order field $G_m$, whose coefficients are $O(\rho)$, costs a further polynomial factor. Move $G_m$ through the smooth endpoint functions using (2). This bounds both $G_mc_{m,L}$ and $c_{m,L}G_m$ on the core whenever the compact kernel representation applies, and bounds their difference in the equivalent local form representation. Local elliptic regularity of the smooth energy factors supplies any finite derivatives used by that representation. No global estimate for $G_mF(H_m)\rho^{-1}$ is used.

Finite-time conjugation also preserves this construction. For $|t|\le T$ and a fixed compact-energy factor $\eta$, the function $e^{itH_m}\eta(H_m)$ belongs to $C^1(G_m)$ with a finite constant uniform on this bounded time interval. Apply the product rule to the approximants of the compact source and then integrate over the triangular time weight. The norm tail and the polynomial commutator bound survive. This treats the time-average corrections at the actual finite times used to obtain positivity.

The finite-rank point corrections use the recorded child moments and local graph approximants from the same construction. Their truncations concern the child variables before lifting. The argument does not infer their regularity from finite rank alone.

Start with such approximants $d_{2,L}$ for the complete compact SU(2) correction. The actual persistent SU(3) correction is

$$
D_{32}=F_3(H_3)\sum_aI_{32,a}d_2I_{32,a}^*F_3(H_3).
\tag{30}
$$

Replace only $d_2$ by $d_{2,L}$ and call the result $D_{32,L}$. Equations (28)–(29) give a norm error $O(L^{-\epsilon})$ and a polynomial $G_3$ commutator bound. Its SU(3) center remains unrestricted. Add the compact approximants for $d_{3,\pi}+d_{3,T}$. After taking the smaller exponent and larger polynomial degree,

$$
\|d_3-d_{3,L}\|\le CL^{-\epsilon},
\qquad
d_{3,L}\in C^1(G_3),
\qquad
\|d_{3,L}\|+\|[G_3,d_{3,L}]\|\le C(1+L)^M.
\tag{31}
$$

Every $d_{3,L}$ has the same fixed compact SU(3) energy support as the correction, enlarged once if necessary. Hence (24) applies when it is tensored with the second spectator.

Now replace the corrections in the actual SU(4) formula

$$
D_4=F_4(H_4)\sum_aI_ad_aI_a^*F_4(H_4)
\tag{32}
$$

by $d_{3,L}$ in $31$, by $d_{2,L}^{(1)}+d_{2,L}^{(2)}$ in $22$, and by $d_{2,L}$ in $211$. The regular channel has no correction. This produces actual bounded self-adjoint $D_{4,L}$ with

$$
\|D_4-D_{4,L}\|\le CL^{-\epsilon},
\qquad
\|[G_4,D_{4,L}]\|\le C(1+L)^M.
\tag{33}
$$

The symmetric sum in $22$ respects its graded equal-child exchange. All estimates restrict to the physical invariant subspace. The nested term in $31$ is exactly the twice-lifted compact SU(2) approximation; neither center was cut off in obtaining (31)–(33).

## Added current and Dini modulus

The full added Hamiltonian current needs its own estimate. It does not follow just from boundedness of $D_4$ or regularity of the base field. For the present energy-sandwiched correction, however, it has the exact bounded expression

$$
B_D=i[H_4,D_4]
=i\sum_a\left[
(H_4F_4)I_ad_aI_a^*F_4
-F_4I_ad_aI_a^*(H_4F_4)
\right].
\tag{34}
$$

The same formula defines $B_{D,L}$ with the approximants. Both $F_4(\lambda)$ and $\lambda F_4(\lambda)$ are smooth compact functions. Therefore (25)–(28) apply separately to the two terms in (34), and give

$$
\|B_D-B_{D,L}\|\le CL^{-\epsilon},
\qquad
\|[G_4,B_{D,L}]\|\le C(1+L)^M.
\tag{35}
$$

In particular, boundedness of the full Hamiltonian in (34) is never assumed. Its finite-energy factors are the reason the displayed products are bounded.

For either $C=D_4$ or $C=B_D$, equations (33)–(35) imply

$$
\|e^{itG_4}Ce^{-itG_4}-C\|
\le C_0\bigl(L^{-\epsilon}+|t|(1+L)^M\bigr).
\tag{36}
$$

Choose $L=|t|^{-1/(M+\epsilon)}$ for $0<|t|\le1$. The orbit is Hölder with some exponent $\alpha>0$, and hence Dini. This is a quantitative conclusion about the persistent actual lift, not a compactness assertion about it.

The base localized current $\eta_4(H_4)i[H_4,A_{4,0}]\eta_4(H_4)$ has a Lipschitz orbit under $G_4$ by the geometric $C^2$ calculation. The spectral factor $\eta_4(H_4)$ is $C^1(G_4)$. Thus

$$
M=\eta_4(H_4)\bigl(i[H_4,A_{4,0}]+B_D\bigr)\eta_4(H_4)
\tag{37}
$$

has a Dini orbit under $G_4$.

To transfer this conclusion to the actual corrected generator, choose $\chi$ equal to one near $\operatorname{supp}\eta_4$ and supported strictly inside $\{F_4=1\}$. The established local filter identity gives

$$
\|e^{itA_{4,0}}\chi(H_4)-\chi(H_4)e^{itG_4}\|\le C|t|.
\tag{38}
$$

Since $M=\chi(H_4)M\chi(H_4)$, insertion of (38) at both endpoints transfers its Dini modulus to $A_{4,0}$. Finally the bounded perturbation formula gives

$$
\|e^{it(A_{4,0}+D_4)}-e^{itA_{4,0}}\|
\le |t|\,\|D_4\|.
\tag{39}
$$

It transfers the already proved modulus of $M$ once more, and establishes (6). Formula (39) is used only after the additional current has been treated in (34)–(36). No global $C^2(A_{4,U})$ assertion is made.

## Spectral consequence and boundary

Fix the same finite energy ceiling as in the nonthreshold-product construction. With its actual lower-rank point lists, let

$$
\Theta_2=\{0\}\cup\mathcal P_2,\qquad
\Theta_4=\{0\}\cup\mathcal P_3\cup(\Theta_2+\Theta_2).
\tag{40}
$$

Let $U\Subset(0,\infty)$ avoid $\Theta_4$. The existing compact-error Mourre inequality for $A_{4,U}$, its self-adjoint domain and bounded first commutator, and the newly proved (6) now supply all inputs of the [local Mourre criterion](local-mourre-dini-criterion.md) on a compact interval

$$
I\Subset U,\qquad I\cap\sigma_{\rm p}(H_4)=\varnothing.
\tag{41}
$$

The compact error is absorbed on sufficiently small intervals around points of $I$, using the strong convergence of their spectral projections to zero; a finite covering handles the compact interval. The physical conversion from the current weight is the already proved
$\langle A_{4,U}\rangle^q\rho^{-q}\in\mathcal B$ for $0\le q\le1$. Consequently

$$
\boxed{
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\|\rho^{-s}(H_4-\lambda-i\mu)^{-1}\rho^{-s}\|<\infty,
\qquad s>\tfrac12.
}
\tag{42}
$$

The two boundary values exist and are norm continuous on $I$. The constants concern this fixed window and these fixed averaging times. No growing-energy rate follows.

There is also a consequence that does not require a threshold LAP. The union of the finite-ceiling cluster threshold lists is countable, and the parent point-energy set is countable because the physical Hilbert space is separable. For every positive energy outside their union, first choose a cluster-nonthreshold neighborhood; shrinking its spectral projections around that energy makes the compact error small. This produces a strict neighborhood and the local LAP there. It does not presuppose an open interval avoiding an unexamined accumulation of parent point energies: the strict estimate and resulting LAP supply that neighborhood.

These neighborhoods cover the complement of a countable set. Their local LAP makes the spectral measure absolutely continuous there. Any remaining singular-continuous measure would be supported on the countable exceptional set, which is impossible for a continuous measure. Repeating the fixed-window construction over increasing finite ceilings gives

$$
\boxed{\mathbf1_{(0,\infty)}(H_4)P_{\rm sc}(H_4)=0.}
\tag{43}
$$

This does not determine the parent point energies, their multiplicities at thresholds, or their growth.

An interval containing a parent eigenvalue is excluded in (41). The established first physical moment alone is not promoted to membership in $D(A_{4,U})$, and no parent point-removal correction is appended here. At an actual cluster threshold the vanishing outer-kinetic mechanism in the nonthreshold-product note still prevents the strict current estimate. The double-spectator calculation resolves the regularity obligation for the existing nonthreshold current; it does not resolve those separate threshold and parent-atom questions, construct a positive eigenvalue, or decide the original all-rank unbounded-point-spectrum assertion.
