# Coupled channel propagation

The twentieth-batch [point-decay renewal](rank-three-point-decay.md) extends this actual first-moment argument to every physical norm weight below $5/2$ on compact positive SU(3) point windows. It renews the complete source and both physical channel currents, including the continuous-child neck, and treats the positive child threshold with an explicit bounded weighted Hardy multiplier. It does not turn the eigenstate theorem into a reduced LAP.

Nineteenth-batch continuation: [Partition Graf geometry](partition-graf-geometry.md) extends the convex center construction to the full partition lattice at fixed rank. Its locally active partitions form a chain, and both cubic truncation and a degree-two version preserve the exact internal flatness. [Shared child current](shared-child-current.md) proves local actual SU(4) current matching with one interacting SU(2) child, while retaining the genuine child face and deep-region gap. [Rank-three continuum](rank-three-continuum.md) constructs weighted forced inputs and a threshold point-row improvement, without inferring a physical LAP from the eigenstate theorem below. None of these continuations gives rank-uniform constants or a full higher-rank moment.

## Result

For a fixed positive energy, the actual rank-three near-channel coefficient and the simultaneous three-center coefficient have a coupled first-moment estimate. The positive differential form is built first, with a convex Graf function that depends only on the relative center throughout the region where the physical child representation changes into a free pair representation. Its two descriptions of the differential boundary current agree up to a finite error on the actual eigenstate. Complementary scalar cutoffs then cancel that current. The resulting weighted center kinetic estimate and weighted regular-region kinetic estimate pay the two quantities left open in [Coupled channel escape, equation (29)](coupled-channel-escape.md#absorption-coefficient).

The low child spectrum is controlled by the positive gap between the parent energy and a sufficiently small child energy. A compact positive continuous child interval is controlled by the already constructed localized child escape observable. The finite point part and high child part use their established estimates. This gives the first moment for the complete physical $SU(3)$ eigenstate. Constants concern fixed rank three and a parent energy interval $0<\varepsilon_0\le\varepsilon\le E<\infty$; no uniformity as $\varepsilon\downarrow0$ or in rank is asserted. A first moment is not an absence theorem for positive point spectrum.

This is a new derivation in the eighteenth exploration batch, using the preceding seventeen batches as input, and remains pending independent review. The additional local current calculation is [Child escape transport, equations (40)--(55)](child-escape-transport.md#normalized-local-graf-current), and the scalar compatibility graph estimate is [Scalar frame graph](scalar-frame-graph.md). Neither the full forest synthesis nor its physical Gram operator is replaced by an isometry.

## Actual input

Work with an actual physical charge multiplet $\Psi$ satisfying $H_3\Psi=\varepsilon\Psi$. Diagonalize one constant right involution and write $q=\pm\sqrt\varepsilon$. Every argument below applies to both signs and then to the finite multiplet. For each close-pair grouping, the actual full scalar synthesis $u=\mathsf V^*\eta$ obeys

$$
D u=q u+f,\qquad D=M+D_c,\qquad M^2=h=H_2,
\qquad D^2=h-\tfrac12\Delta_c,
\tag{1}
$$

on the ordinary canonical product-charge domain. Here $x$ is the physical child coordinate, $r_x=|x|$, and $\rho=\langle c\rangle$. In particular $Mu$ and $\nabla_cu$ are square integrable. The complete forcing is

$$
f=\mathsf V^*s_f+
\mathsf V^*(K_{ff}-C_{\mathsf V}-\widetilde W_f)\eta
+\mathsf V^*K_{f0}\eta_0.
\tag{2}
$$

The exact diagonal, geometric connection, contraction defect, and core row in (2) are retained. The accepted near-tube estimate and global critical estimate give, for a fixed sufficiently small $a>0$,

$$
\|\Omega f\|+
\|\mathbf1_{r_x\le a\rho}\rho^{5/2}f\|
+\|u\|+\|Mu\|+\|\nabla_cu\|
\le C_{E,R_0}\|\Psi\|,
\qquad
\Omega=(R_0^2+r_x^2+|c|^2)^{1/2}.
\tag{3}
$$

The total-radius version of the first term follows from [Recursive eigenstate source, equation (4)](recursive-eigenstate-source.md#result) at the first root, the corresponding bound $\|\Omega C_{\mathsf V}\|<\infty$, and the weighted contraction of scalar synthesis. The core row has bounded physical-radius input and output. Thus (3) is stronger than merely $\rho f\in L^2$, and is precisely the hypothesis needed to apply [Forced child fast source](forced-child-fast-source.md) to $u$. The forcing is not promoted to a global five-halves source.

On every fixed regular Cartan cone, let $v$ denote the glued simultaneous coefficient of [Three-center channel, equation (29)](three-center-channel.md#angular-gluing). It is a local free germ, defined on a larger regular cone than any cutoff used below, and satisfies

$$
(D_C-q)v=s,\qquad D_C^2=-\tfrac12\Delta_b,
\qquad \mathcal R^{5/2}s\in L^2,
\tag{4}
$$

where $b\in\mathbb R^{18}$ is the Cartan coordinate and $\mathcal R=|b|$. Its ordinary $H^1$ norm on the smaller cone is finite. An auxiliary extension outside the larger cone is harmless because every observable below vanishes there. In particular, (4) is used before imposing the genuine near/far cutoff. That cutoff is kept in the commutator, with its complete boundary current.

All angular cutoffs have fixed enlarged collars. Inner radial cutoffs are placed outside a sufficiently large fixed radius; their errors are bounded by ordinary local form norms and are included in constants. All subsequent estimates concern this exterior. There $|c|$, $\langle c\rangle$, and the corresponding regular Cartan radius are comparable whenever the selected pair ratio is bounded.

## Convex Graf function

Use the three orthogonal Jacobi splittings $b=(x_i,c_i)$, one for each pair. Fix $0<\delta<a/100$ for the child escape radius and set $\gamma=\delta/4$. Put

$$
d_0=\gamma/4,\qquad d_1=\gamma/2,\qquad
d_2=3\gamma/4,\qquad
\beta=(1+d_1^2)^{-3/2},
\tag{5}
$$

$$
F_0(b)=\beta\mathcal R^3/3,
\qquad F_i(b)=|c_i|^3/3\quad(1\le i\le3).
\tag{6}
$$

The cones $|x_i|\le d_2|c_i|$ are disjoint. In such a cone the other Jacobi centers satisfy

$$
|c_j|\le\tfrac12|c_i|+\tfrac{\sqrt3}{2}|x_i|,
\qquad j\ne i.
\tag{7}
$$

Choose $\epsilon>0$ small enough that, with $Q=(1+\epsilon)/(1-\epsilon)$ and $B(t)=(1+t^2)^{-3/2}$,

$$
Q<\min\left\{
\frac{B(d_0)}\beta,\frac\beta{B(d_2)},
\frac\beta{(1/2+\sqrt3d_2/2)^3}
\right\}.
\tag{8}
$$

Take independent identically distributed smooth positive random variables $A_j\in(1-\epsilon,1+\epsilon)$ with mean one, and define

$$
F(b)=\mathbb E\max_{0\le j\le3} A_jF_j(b).
\tag{9}
$$

This averaged maximum is smooth away from the origin, convex, homogeneous of degree three, and Weyl invariant. Smoothness follows by integrating the switching hypersurfaces against the smooth independent densities; where one branch vanishes, it cannot maximize because $F_0>0$. The strict comparisons in (8) give

$$
\begin{aligned}
F&=F_i &&\text{if }|x_i|\le d_0|c_i|,\\
F&=F_0 &&\text{outside all }|x_i|<d_2|c_i|.
\end{aligned}
\tag{10}
$$

Only $F_0$ and $F_i$ can be active in the $i$th $d_2$ cone. Their Hessians both dominate $c\mathcal R P_{c_i}$ there. Convex switching contributes a positive measure, so

$$
\nabla^2F\ge c_\delta\mathcal R P_{c_i}
\quad\text{in the }i\text{th }d_2\text{ cone}.
\tag{11}
$$

Outside all $d_1$ cones, $F_0\ge F_i$. The event that $A_0$ is largest has probability $1/4$, and on it $A_0F_0$ maximizes. Therefore

$$
\nabla^2F\ge c_\delta\mathcal R I
\quad\text{outside all }|x_i|<d_1|c_i|,
\qquad
|\partial^kF|\le C_{k,\delta}\mathcal R^{3-k} (k\le4).
\tag{12}
$$

The truncation must preserve the flat child direction in (10). Define

$$
F_R=\Psi_R(F),\qquad
\Psi_R'(t)=(1+t^{1/3}/R)^{-2},\qquad
a_R=\nabla F_R.
\tag{13}
$$

For a convex degree-three $F$, convexity of $F^{1/3}$ gives

$$
\nabla F\otimes\nabla F\le\tfrac32F\nabla^2F.
\tag{14}
$$

Substitution into the Hessian of (13) yields

$$
\boxed{
\nabla^2F_R\ge(1+F^{1/3}/R)^{-3}\nabla^2F,
\quad
a_R\otimes a_R\le C_\delta\mathcal R^3\nabla^2F_R.
}
\tag{15}
$$

Also $|a_R|\le C R^2$, $|\partial^ja_R|\le C_{j,\delta}\mathcal R^{2-j}$ for $j\le3$, and $|\Delta\operatorname{div}a_R|\le C_\delta/\mathcal R$, uniformly in $R$. In the center plateau (10), $a_R$ is exactly a function of $c_i$ with zero child component. The positive lower weight in (15) is comparable to

$$
w_R(t)=\frac{t}{(1+t/R)^3},
\tag{16}
$$

with constants independent of $R$. A truncation by the total radius applied directly to the center vector field would not have the required flat-direction property; (13) avoids that problem.

## Differential current

Choose a scalar profile $\theta_i$ equal to one for $|x_i|/|c_i|\le\delta/64$ and zero for $|x_i|/|c_i|\ge\delta/32$. Its entire support is inside the center plateau $d_0=\delta/16$. Set

$$
\chi^2=1-\sum_i\theta_i^2.
\tag{17}
$$

Choose the profile so that $\chi$ is smooth. On its support the Cartan configuration is regular with a fixed, possibly small, separation ratio. On the physical product use the corresponding radial profile $\theta_i^p(r_x/|c_i|)$; on free Cartan space use $\theta_i^f(|x_i|/|c_i|)$. These two multipliers are compared through the actual child Gaussian lift below, rather than equated.

For a free vector $v$, put $A_R=\tfrac12(a_R\cdot p+p\cdot a_R)$. The localized commutator has the exact first-derivative form

$$
\begin{aligned}
\langle v,i[-\Delta/2,\vartheta A_R\vartheta]v\rangle
={}&\mathcal E_{\vartheta,R}[v]
-\tfrac14\int\vartheta^2\Delta\operatorname{div}a_R\,|v|^2
+\mathcal J^f_{\vartheta,R}[v],\\
\mathcal E_{\vartheta,R}[v]
={}&\int\vartheta^2
\langle\nabla v,(\nabla^2F_R)\nabla v\rangle,\\
\mathcal J^f_{\vartheta,R}[v]
={}&2\operatorname{Re}\int
\vartheta(a_R\cdot\nabla v)^*(\nabla\vartheta\cdot\nabla v)\\
&-\tfrac14\int
\left[\Delta\operatorname{div}(\vartheta^2a_R)
-\vartheta^2\Delta\operatorname{div}a_R\right]|v|^2.
\end{aligned}
\tag{18}
$$

For the physical near product, replace the free child charge by $M$ and use the center-only $A_R^{c_i}$ on the support of $\theta_i$. Its positive term is

$$
\mathcal E^p_{i,R}[u_i]
=\int(\theta_i^p)^2
\langle\nabla_{c_i}u_i,
\nabla_{c_i}a_R^{c_i}\nabla_{c_i}u_i\rangle.
\tag{19}
$$

The remainder is precisely $\mathcal J^p_{\theta_i,R}$ of [Child escape transport, equations (43)--(45)](child-escape-transport.md#normalized-local-graf-current). Its child part is $2\operatorname{Re}\langle Mu,C_pu\rangle$, with

$$
B_p=i[M,\theta_i^p],\qquad
C_p=B_pA_R^{c_i}\theta_i^p+\theta_i^pA_R^{c_i}B_p.
\tag{20}
$$

Its center part includes the full scalar term in (18), with center derivatives. The child potential and Yukawa multiplier commute with $\theta_i^p$ and the center generator; their effect in the charge current is retained through $Mu$. No child derivative of $u$ beyond its charge graph is required.

For the same free germ and the same vector field, (17) gives the exact identity

$$
\boxed{\quad
\mathcal J^f_{\chi,R}[v]+
\sum_i\mathcal J^f_{\theta_i,R}[v]=0.
\quad}
\tag{21}
$$

This includes every lower scalar cutoff term. Indeed $\chi A_R\chi+\sum_i\theta_iA_R\theta_i=A_R$, and the coefficient-weighted positive and lower terms also sum to their unlocalized values. The estimate will use (21) after matching the actual physical near current to its free description.

## Actual overlap in the charge graph

Fix a regular child chart on a slightly enlarged support of $d\theta_i$. Choose the adaptive child exterior scale much smaller than $\delta\rho/64$. At sufficiently large fixed radius its radial cutoff is identically one throughout this collar, so the remaining scalar chart factors $a_e$ depend only on the physical child. They obey $\sum_ea_e^2=1$ there. The child Gaussian lift $S_e$ is the normalized local lift, including the exact slice map, density, fermions, and phase. Its analysis $T_e=S_e^*$, with the actual gates understood, satisfies the normalized identities of the transport note:

$$
S_e^*S_e=1,\qquad S_e^*MS_e=D_{x,e},\qquad
[S_e,p_c]=0.
\tag{22}
$$

The actual coefficient $u_i$ is not itself a direct physical extraction of $\Psi$, so its overlap with $v$ needs a separate argument. Write $\eta=\mathsf Vu_i+z$ in the full root scalar frame. The new [Scalar frame graph, equation (7)](scalar-frame-graph.md#result) gives, on this collar,

$$
\rho^{3/2}z,\qquad
\rho^{3/2}M^{\oplus}z,\qquad
\rho^{3/2}\nabla_cz\in L^2.
\tag{23}
$$

Here the complete source (2), including the core row, was used to obtain the graph weight. A norm estimate for $z$ alone would not suffice.

There is also a scalar-extraction comparison. Let $\mathsf V^C$ be the same complete scalar root column restricted to the commuting Cartan tuple. At a commuting tuple, gauge invariance of each scalar factor forces its first derivative in a child off-diagonal direction to vanish: the stabilizing Cartan torus has no invariant vector in a nonzero root space. The actual second derivative budget on the enlarged collar is $C_\delta/\rho^2$. Hence, on a child fast fiber with coordinate $t$,

$$
|a_\beta(x,c)-a_\beta^C(b,c)|
\le C_\delta|t|^2/\rho^2,
\qquad
T_e\mathsf V-\mathsf V^CT_e=O_\delta(\rho^{-3})
\tag{24}
$$

in the Gaussian fiber norm. The last power uses $|t|\sim\rho^{-1/2}$ on this linear neck. A slow derivative of the kernel costs an additional inverse radius; when it instead acts on the input, the factor $\rho^{-3}$ remains. The canonical physical weighted-gradient estimate

$$
\|\Omega^{-1/2}\nabla_{x,c}u_i\|
\le C\bigl(\|Du_i\|+\|u_i\|\bigr)
\tag{25}
$$

therefore pays the three-halves free graph norm of the error in (24). The same assertion holds for the physical input $\Psi$, and for the scalar child factor $a_e$. Squaring and summing the scalar derivative budgets proves the statement for the entire root column, including its continuous labels, without a label-count factor.

Apply $T_e$ to $\eta=\mathsf Vu_i+z$. The error $T_ez$ has a three-halves free graph by (23) and the actual child-analysis estimate. More explicitly, for $h=\rho^{3/2}\xi_+z$ with a larger collar cutoff,

$$
\|D_{x,e}T_eh\|
\le\|T_eMh\|+C_\delta\|\rho^{-1}h\|
+C_\delta\|\rho^{-3/2}\nabla_bU_eh\|.
\tag{25a}
$$

The final term is paid by (25) applied to $h$, whose canonical graph is supplied by (23), and $[p_c,T_e]=0$. No three-halves weighted raw physical gradient of $z$ is assumed. Moving the root scalar factors to their commuting restriction costs (24). The remaining nested physical extraction and the direct simultaneous coefficient differ by the accepted actual overlap estimate and its charge-graph upgrade, [Coupled channel escape, equation (48)](coupled-channel-escape.md#weighted-graph-overlap). Consequently

$$
T_e\eta=\mathsf V^CT_eu_i+e_1
=\mathsf V^Cv+e_2,
\qquad
\|\rho^{3/2}e_j\|+
\|\rho^{3/2}\nabla_{b,c}e_j\|<\infty.
\tag{26}
$$

The scalar identity $(\mathsf V^C)^*\mathsf V^C=1$ and its derivative budget $|d\mathsf V^C|\le C_\delta/\rho$ now give the actual local matching

$$
\boxed{
\|\rho^{3/2}(v_e-a_e^Cv)\|
+\|\rho^{3/2}\nabla_{b,c}(v_e-a_e^Cv)\|<\infty,
\qquad v_e=T_e(a_eu_i).
}
\tag{27}
$$

All errors are bounded by a fixed constant times $\|\Psi\|$. Formula (27) uses only scalar Parseval identities and actual local extractions. It does not invert or cancel the physical forest Gram operator.

Equivalently, if $K_e=T_e\mathsf V-\mathsf V^CT_e$ and $e_e=T_e\eta-\mathsf V^Cv$, the exact unlocalized matching identity on the collar is $T_eu_i-v=(\mathsf V^C)^*(e_e-T_ez-K_eu_i)$. Labelwise, $T_e\eta_\beta=a_\beta^Cn_{\beta e}+r_{\beta e}$, where $n_{\beta e}$ is the actual nested physical germ and $r_{\beta e}$ is the joint scalar second-jet error. Thus $e_{e,\beta}=a_\beta^C(n_{\beta e}-v)+r_{\beta e}$. The finite geometric chart family and the square-integrated scalar-label budgets justify every summation in (26)--(27). The $O(\rho^{-4})$ differentiated-kernel estimate in (24) concerns a derivative in the free base; it is not a bound on the whole physical charge commutator, whose fast derivative of the scalar factor has its separate $O(\rho^{-5/2})$ Gaussian scale.

## Matching the physical current

The forced child theorem applies to (1) because of the total-radius forcing in (3). On the enlarged regular child collar it supplies the normalized local decomposition

$$
a_eu_i=S_ev_e+w_e+t_e.
\tag{28}
$$

The hard-tube normal part has

$$
\rho^{3/2}w_e,\qquad \rho Mw_e,
\qquad\rho\nabla_cw_e\in L^2.
\tag{29}
$$

For the separate fast tail it supplies

$$
\rho^{3/2}t_e,\qquad \rho^{1/2}Mt_e,
\qquad\rho^{1/2}\nabla_ct_e\in L^2.
\tag{30}
$$

The graph terms in (29) follow from the weighted compact-complement form, [Forced child fast source, equation (28)](forced-child-fast-source.md#forced-compact-complement-test), and the canonical product sum of squares. For (30), retain the charge-form part of the tail multiplier estimate (14)--(18) before taking its scalar consequence. The normal line and its current columns have arbitrarily small Gaussian tails on the support of $t_e$. No order-one graph weight is asserted for the whole tail.

The normalized current comparison in [Child escape transport, equation (48)](child-escape-transport.md#normalized-local-graf-current), applied with (29)--(30), gives uniformly in $R$

$$
|\mathcal J^p_{\theta_i,R}[a_eu_i]
-\mathcal J^f_{\theta_i,R}[v_e]|
\le C_{E,\delta,R_0}\|\Psi\|^2.
\tag{31}
$$

Its crucial exact cancellation is $S_e^*(MS_e-S_eD_{x,e})=0$. The retained normal column is $O(\rho^{-1})+O(\rho^{-3/2})\nabla_b$, and the radial Clifford cutoff mismatch is $O(\rho^{-5/2})$. Their remaining product is integrable using the ordinary free graph. This is why the normalized local lift is used in (31).

The scalar child factors sum the currents exactly. They commute with $\theta_i^p$, $B_p$, and $A_R^{c_i}$; also $\partial_ca_e=0$. Therefore $C_p(a_eu)=a_eC_pu$, and

$$
\sum_e a_e[M,a_e]=\tfrac12[M,\sum_ea_e^2]=0
\tag{32}
$$

implies $\sum_e\mathcal J^p_{\theta_i,R}[a_eu_i]=\mathcal J^p_{\theta_i,R}[u_i]$. The center-current terms, including their scalar lower term, sum by the same quadratic partition. The free factors $a_e^C$ have the identical property.

Finally, every first-derivative coefficient of the current is $O_\delta(\rho)$ and its lower coefficient is $O_\delta(\rho^{-1})$. The graph difference (27) and ordinary $H^1$ control therefore imply

$$
|\mathcal J^f_{\theta_i,R}[v_e]
-\mathcal J^f_{\theta_i,R}[a_e^Cv]|
\le C_{E,\delta,R_0}\|\Psi\|^2.
\tag{33}
$$

Combining (31)--(33), with the quadratic chart budget, proves the actual current matching

$$
\boxed{
\left|\sum_i\mathcal J^p_{\theta_i,R}[u_i]
-\sum_i\mathcal J^f_{\theta_i,R}[v]\right|
\le C_{E,\delta,R_0}\|\Psi\|^2.
}
\tag{34}
$$

The compatibility of actual coefficients in (27) is essential. Independent solutions with only the source norms in (3)--(4) do not satisfy (34).

## Coupled positive form

Set

$$
\mathcal E_R=
\sum_i\mathcal E^p_{i,R}[u_i]
+\mathcal E_{\chi,R}[v].
\tag{35}
$$

For each fixed $R$, the differential observables have bounded coefficients and are bounded from their ordinary charge graph to $L^2$. Their charge commutators have the same property: near the child factor appears only through the bounded Clifford symbol of $d\theta_i$, followed by a center derivative. On a compact smooth graph core one has the exact charge-source identity

$$
\langle u,i[D^2,A]u\rangle
=2\operatorname{Im}\langle(2qA+[D,A])u,f\rangle.
\tag{36}
$$

The term $\langle Af,f\rangle$ cancels as real before any estimate. All terms in the first-derivative form and on the right are continuous in the ordinary product-charge graph at fixed $R$, so graph approximation proves (36) on the actual domain. Neither $Df$ nor a mixed derivative $M\nabla_cu$ is needed. The same argument applies to the free germ in (4), after the auxiliary extension described there.

The matrix bound (15) gives a source estimate for the principal term:

$$
|\langle A u,f\rangle|
\le C\|\mathbf1_{\operatorname{supp}A}\rho^{3/2}f\|
\mathcal E_R^{1/2}+C\|\rho f\|\,\|u\|,
\tag{37}
$$

with the corresponding Cartan weight for the free term. Derivatives of $a_R$ in $[D,A]$ are controlled by the same positive Hessian and a lower source weight. Derivatives of $\theta_i$ or $\chi$ are supported in their fixed linear neck and have coefficient at most $C\rho$ in front of an ordinary derivative; their pairing is bounded by the strong source and the ordinary graph norm. These terms are not declared zero. In particular, all source pairings in the near observable occur in $r_x<a\rho$, where the complete forcing (2) has its proved five-halves weight.

Adding the near and far identities (36), using (18)--(19), gives

$$
\mathcal E_R+
\sum_i\mathcal J^p_{\theta_i,R}[u_i]
+\mathcal J^f_{\chi,R}[v]
\le C\|\Psi\|\mathcal E_R^{1/2}+C\|\Psi\|^2.
\tag{38}
$$

The $\Delta\operatorname{div}a_R$ terms are bounded by ordinary norms, because their coefficient is $O(\rho^{-1})$. The exact current cancellation (21) and actual comparison (34) now imply

$$
\boxed{\quad
\sup_{R\ge1}\mathcal E_R\le C_{E,\delta,R_0}\|\Psi\|^2.
\quad}
\tag{39}
$$

This is a coupled estimate for the actual physical eigenstate. The physical correction in (2) was paid where the observable was supported, and its connection/Gram effect in changing representations was paid in (23)--(34). No commutator with an omitted critical correction is hidden in (38).

## Center kinetic and neck mass

The estimate (39) controls the physical center derivative wherever $\theta_i^p$ is bounded below. It also controls that derivative in the rest of the enlarged near tube. To see this, cover the region

$$
\delta\rho/128\le r_x\le4\delta\rho
\tag{40}
$$

by the same regular child charts, with slightly larger collars still inside $r_x<a\rho$. The matching (27), the decomposition (28), and $[S_e,p_c]=0$ give center-derivative comparison with the free coefficient. The normal graph errors in (29) and the tail graph errors in (30) have at least the half weight needed here. On the retained Gaussian line the scalar physical/free radial cutoffs differ by $O_\delta(\rho^{-3})$, and their first center derivatives by $O_\delta(\rho^{-4})$. Their contribution to a kinetic coefficient of order $\rho$ is finite. Thus the same comparison also applies to the coefficient-weighted positive term across the transition of $\theta_i$.

In the $i$th cone, (11) controls $P_{c_i}$ even where the full Hessian is degenerate. Outside the $d_1$ cones, (12) controls every derivative. Since $(\theta_i^f)^2+\chi^2=1$ throughout this single-pair collar, there is no gap between the near and far positive terms. Using smooth majorants of the sets in (40), one obtains

$$
\boxed{
\sup_R\int w_R(\rho)
\|\mathbf1_{r_x\le4\delta\rho}\nabla_cu_i(c)\|^2\,dc
\le C_{E,\delta,R_0}\|\Psi\|^2.
}
\tag{41}
$$

All cutoffs in this assertion can be enlarged by a fixed small factor while remaining in the original near tube. Such an enlargement is used below when commuting a smooth spectral filter through a shell cutoff.

The free kinetic estimate also gives a mass estimate in the region where the Hessian is strictly positive in every direction. Choose a smooth Weyl-invariant $\tau$ equal to one outside all cones $|x_i|<\delta|c_i|/3$ and supported outside all cones $|x_i|<\delta|c_i|/4$. There $\chi=1$ and the Hessian lower bound is full. Set

$$
b_R(b)=\tau(b)^2w_R(\mathcal R),\qquad
|\nabla b_R|\le C_\delta,\quad
|\Delta b_R|\le C_\delta/\mathcal R.
\tag{42}
$$

The weak square of the local equation (4), tested with $b_Rv$, is the exact identity

$$
\begin{aligned}
q^2\int b_R|v|^2
={}&\tfrac12\int b_R|\nabla v|^2
-\tfrac14\int\Delta b_R|v|^2
-2q\operatorname{Re}\langle b_Rv,s\rangle\\
&-\int b_R|s|^2
-\operatorname{Re}\langle[D_C,b_R]v,s\rangle.
\end{aligned}
\tag{43}
$$

Every term is defined at fixed $R$ on the ordinary free graph. The first term is bounded by (39); the source terms are bounded by $\|\mathcal R s\|\|v\|+\|s\|\|v\|+\|\mathcal R^{1/2}s\|^2$, without a moment of $v$. Consequently

$$
\sup_R\int w_R(\mathcal R)\tau^2|v|^2
\le C_{\varepsilon_0,E,\delta,R_0}\|\Psi\|^2.
\tag{44}
$$

In particular (44) covers each enlarged escape shell $\delta\rho/2\le r_x\le3\delta\rho$ after a harmless enlargement of the free cutoffs. Transfer back using (27)--(30), retaining the Gaussian radial-cutoff error. It follows that

$$
\boxed{
\sup_R\int w_R(\rho)
\|\mathbf1_{\delta\rho/2\le r_x\le3\delta\rho}u_i(c)\|^2\,dc
\le C_{\varepsilon_0,E,\delta,R_0}\|\Psi\|^2.
}
\tag{45}
$$

Profiles can be chosen to cover a slightly enlarged shell, for example from $0.49\delta\rho$ to $3.1\delta\rho$. Its lower edge still lies strictly outside the full-Hessian boundary $\delta\rho/8$. Equations (41) and (45) are the center kinetic and enlarged neck-mass bounds needed for the localized child escape identity.

## Low child energy

The low child part can be treated without a threshold limiting absorption principle. Choose fixed real profiles $0\le g_*,g_{1,*}\le1$ such that

$$
\begin{gathered}
G_-=g_*(h/q^2),\qquad G_{-,1}=g_{1,*}(h/q^2),\\
g_*=1\ \text{on }[0,1/4],\qquad
\operatorname{supp}g_*\cap[0,\infty)\subset[0,1/2],\\
g_{1,*}=1\ \text{near }\operatorname{supp}g_*\cap[0,\infty),
\qquad
\operatorname{supp}g_{1,*}\cap[0,\infty)\subset[0,3/4].
\end{gathered}
\tag{46}
$$

Let $v_-=G_-u$, $L=\delta\rho$, and let $\kappa_L$ equal one for $r_x\le L$ and vanish for $r_x\ge2L$. Define

$$
M_{-,R}=\int w_R\|\kappa_Lv_-\|^2dc,
\qquad
T_R=\int w_R\|\kappa_L\nabla_cu\|^2dc.
\tag{47}
$$

Charge functional calculus, with the bounded physical principal symbol, gives

$$
\|[\kappa_L,G_-]\|\le C/(|q|L),
\qquad
\|M[\kappa_L,G_{-,1}]\|\le C/L.
\tag{48}
$$

For the second inequality keep the exact decomposition

$$
M[\kappa_L,G_{-,1}]
=[M,\kappa_L]G_{-,1}+[\kappa_L,MG_{-,1}].
\tag{49}
$$

Both spectral functions on the right are smooth compact functions of $M$. Since $G_{-,1}v_-=v_-$, the spectral bound below $3q^2/4$ and Young's inequality yield

$$
\|M\kappa_Lv_-\|^2
\le\tfrac78q^2\|\kappa_Lv_-\|^2+C L^{-2}\|v_-\|^2.
\tag{50}
$$

For fixed $R$, the scalar multiplier $m_R=\sqrt{w_R}\kappa_L$ preserves the ordinary charge domain. Its equation is

$$
D(m_Rv_-)=qm_Rv_-+m_RG_-f+[D,m_R]v_-.
\tag{51}
$$

The real part of $\langle m_Rv_-,[D,m_R]v_-\rangle$ vanishes because $m_R[D,m_R]$ is skew-adjoint. Expanding the squared norm and dropping the nonnegative source/commutator square gives

$$
q^2\|m_Rv_-\|^2
\le\tfrac12\|\nabla_c(m_Rv_-)\|^2
+\|M(m_Rv_-)\|^2
+2|q|\|m_Rv_-\|\,\|m_RG_-f\|.
\tag{52}
$$

Every center derivative of $m_R$, including the derivative of $L(c)$, is bounded by $C\sqrt{w_R}/\rho$. Also

$$
\kappa_L\nabla_cv_-
=G_-\kappa_L\nabla_cu+[\kappa_L,G_-]\nabla_cu,
\tag{53}
$$

so (48), $w_R/\rho^2\le1$, and (50)--(52) give the quantitative gap estimate

$$
\boxed{
\frac{q^2}{16}M_{-,R}
\le2T_R+C(1+\delta^{-2})\|u\|^2
+C(q\delta)^{-2}\|\nabla_cu\|^2
+16\|\rho^{1/2}f\|^2.
}
\tag{54}
$$

Thus (41) controls the low-child near mass uniformly in $R$. This includes any zero modes and continuous child spectrum near zero. No spatial cutoff is assumed to preserve the low-energy spectral range: its two commutators were retained in (48)--(53). The inverse powers of $q$ explain the restriction to a compact positive parent-energy interval.

## Positive child interval

Choose $\Lambda>4E+1$ and a fixed smooth function $g_0$ equal to one on $[0,\Lambda]$ and zero above $2\Lambda$. Decompose the identity into

$$
1=G_-+g_m(h)+(1-g_0(h)),\qquad
g_m(h)=g_0(h)-G_-.
\tag{55}
$$

For $q^2\in[\varepsilon_0,E]$, $g_m$ is supported in a fixed compact interval away from zero. Let $P_*$ be the finite point projection on a slightly larger such interval and put $v_m=g_m(h)(1-P_*)u$. The actual positive-energy child smoothing theorem applies to this reduced interval. Its enlarged smooth filter $G_1$ can be chosen equal to one on the support of $g_m$, with the same point subtraction.

Use precisely the bounded observable $Z_R=w_R\kappa_LA_{CL}\kappa_L$ from [Coupled channel escape, equations (8)--(19)](coupled-channel-escape.md#local-escape-observable). Its complete identity is

$$
\int w_R\|\chi_{CL}G_1\kappa_Lv_m\|^2dc
+\mathcal E_{x,R}+\mathcal E_{c,R}=\mathcal S_R,
\tag{56}
$$

where all $L(c)$, $\kappa_L$, and $w_R$ derivatives are included. The accepted finite-propagation localization of the smooth energy filter upgrades the actual source to $\rho^{5/2}g_m(h)(1-P_*)f$ on $r_x\le4L$, using (3) and the fixed separation $4\delta<a$. It follows that $|\mathcal S_R|\le C\|\Psi\|^2$.

In the notation of that note, its exact observation and current estimates give

$$
\begin{aligned}
\tfrac12M_{\kappa,R}-C\|\Psi\|^2
&\le\int w_R\|\chi_{CL}G_1\kappa_Lv_m\|^2dc,\\
|\mathcal E_{x,R}|
&\le C(M_{S,R}+Q_{S,R})^{1/2}M_{\kappa,R}^{1/2},\\
|\mathcal E_{c,R}|
&\le C\delta(T_{\kappa,R}+T_{S,R})^{1/2}
(M_{\kappa,R}+M_{S,R})^{1/2},\\
Q_{S,R}&\le C M_{\tau,R}+C\|\Psi\|^2.
\end{aligned}
\tag{57}
$$

The physical estimates (41) and (45) control all quantities on the right except the desired $M_{\kappa,R}$. For clarity, passing them through the spectral filter uses the actual identities

$$
\tau_LG_m u=G_m\tau_Lu+[\tau_L,G_m]u,
\qquad
\kappa_L\nabla_cG_m u
=G_m\kappa_L\nabla_cu+[\kappa_L,G_m]\nabla_cu,
\tag{58}
$$

where $G_m=g_m(h)(1-P_*)$. Each commutator has norm $C/L$. The finite positive point projection has the same separated-region and cutoff estimates because its vectors have all polynomial child moments. The weighted errors are bounded by $w_R/L^2\le C_\delta/\rho$. The enlarged shell in (45) and the local center region in (41) provide the required buffers. Therefore

$$
M_{S,R}+M_{\tau,R}+Q_{S,R}
+T_{\kappa,R}+T_{S,R}
\le C_{\varepsilon_0,E,\delta,R_0}\|\Psi\|^2.
\tag{59}
$$

Substitute (59) into (56)--(57) and apply Young's inequality. This proves

$$
\sup_R M_{\kappa,R}[v_m]
\le C_{\varepsilon_0,E,\delta,R_0}\|\Psi\|^2.
\tag{60}
$$

The nonlocal child escape current was bounded only after the differential Graf estimate supplied its neck mass and center kinetic terms. It was not equated with the differential current in (20).

## Complete near moment

The finite point component $g_m(h)P_*u$ has its center half-moment by the established finite-child-point propagation estimate, including equality between a child eigenvalue and the parent energy. If a half-weighted charge graph is needed, multiply its exact projected equation by bounded truncations of $\rho^{1/2}$; the known half-moment and global $\rho f$ give it by charge closedness and the product sum of squares. No derivative of the source is taken.

The high component $(1-g_0(h))u$ has a full center power by [Local continuous-child propagation, equation (51)](continuous-child-channel.md#high-child-energy). Its strict child-energy gap is uniform for $\varepsilon\le E$. Thus (54), (60), and the finite-point/high estimates applied to (55) give, by monotone convergence in $R$,

$$
\boxed{
\sum_i\|\rho^{1/2}\mathbf1_{r_x\le\delta\rho}u_i\|^2
\le C_{\varepsilon_0,E,\delta,R_0}\|\Psi\|^2.
}
\tag{61}
$$

The fixed child spectral filters can be taken from compact families as $q^2$ ranges in $[\varepsilon_0,E]$. Their supports, derivative bounds, finite point projection, reduced smoothing constants, and high-energy gap are then uniform. The low-energy estimate has explicit inverse powers of $q$, bounded by powers of $\varepsilon_0^{-1}$. Hence the constant in (61) is uniform on this compact positive parent interval, including its intersections with child thresholds.

## Physical reconstruction

The final step uses the actual physical analysis maps. On each close-pair tube the root coefficient is $\eta_i=\mathsf V_i u_i+z_i$. Scalar synthesis and analysis commute with the center weight, and $\rho^{3/2}z_i$ is already finite there. The root normal discard and the full reconstruction discard have their established physical-radius three-halves weight. On the complementary regular region the direct simultaneous analysis has the three-halves normal discard of [Three-center channel](three-center-channel.md#physical-complement), and its retained coefficient is the actual free germ $v$.

Choose a physical scalar partition subordinate to slightly enlarged versions of these two regions. On the retained fixed fast tubes, physical and slow radii differ by bounded squared fast radius. Their ratio cutoffs differ from the commuting restriction by the Gaussian second-jet error in (24). Off those tubes the complete fast discard already has its three-halves weight. Weighted contraction of each actual analysis/synthesis and the quadratic physical partition therefore give

$$
\|\langle r\rangle^{1/2}\Psi\|^2
\le C_\delta\left[
\sum_i\|\rho^{1/2}\mathbf1_{r_x\le\delta\rho}u_i\|^2
+\|\mathcal R^{1/2}\tau v\|^2
+\|\Psi\|^2\right].
\tag{62}
$$

The cutoffs may be chosen with near support strictly inside $r_x<\delta\rho$ and far support where $\tau=1$, because the available regions overlap between ratios $\delta/2$ and $\delta$. Bounded-radius pieces contribute only the last term. This reconstruction uses actual common-input coefficient comparisons, the known normal discards, and a scalar partition. It uses no inverse of the physical Gram operator and no identification of the entire forest with one free Hilbert space.

Equations (44), (61), and (62) prove

$$
\boxed{
H_3\psi=\varepsilon\psi,\quad
\varepsilon\in[\varepsilon_0,E],\quad\varepsilon_0>0
\quad\Longrightarrow\quad
\|\langle r\rangle^{1/2}\psi\|
\le C_{\varepsilon_0,E}\|\psi\|.
}
\tag{63}
$$

All constants may depend on the fixed admissible geometry and the chosen large exterior radius; these choices depend only on $\varepsilon_0,E$ and fixed rank three.

There is a compactness consequence. The tail estimate from (63) is uniform on normalized eigenvectors in this energy interval. Their Hamiltonian form norms are bounded by $E$, and the physical form is locally compact on bounded coordinate balls. A bounded-energy orthonormal sequence of such eigenvectors would therefore have a strongly convergent subsequence, a contradiction. Thus the total point-spectrum multiplicity of $H_3$ in every compact subinterval of $(0,\infty)$ is finite, including at a child threshold. This does not exclude a positive eigenvalue, control accumulation at zero or infinity, or give Schwartz decay at a resonant child threshold.
