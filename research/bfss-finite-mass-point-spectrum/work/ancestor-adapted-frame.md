# Ancestor-adapted child frame

## Result

An ancestor-dependent child cutoff repairs the failure of weighted capture under tensoring with a free spectator. For a child of rank $n$, take

$$
R(z)=\sqrt{R_0^2+\delta^2|z|^2},
\qquad
0<\delta\le1,\qquad
R_0\ge C_0n^{19/2}.
\tag{1}
$$

Apply the common-fast child frame only outside this moving child radius. Use the full product charge, including spectator derivatives, in its scalar partition connection. Then:

* The corrected coefficient charges are self-adjoint on the ordinary direct sum of product form domains. Analysis and synthesis preserve those actual domains, with the same conservative polynomial graph bounds as the fixed-radius child construction.
* The complete discarded frame vector and the physical reconstruction defect have a first moment in the total child-and-spectator radius. Their squared bounds cost at most $C\delta^{-1}$ times the established child bound.
* The complete intertwining error has a three-halves moment in that total radius, with cost at most $C\delta^{-3/2}$ times the established child source budget. This holds for every product form vector, before imposing an eigenstate equation.

The scalar connection cancels the spectator derivative of the moving cutoff exactly. The fast band, its phase, and the original fast gate do not depend on $z$. Only the auxiliary collar depends on $R(z)$, and its derivative vanishes after multiplication by the actual branch weights.

This is a single-child theorem with a measured spectator radius. A coordinate omitted from $|z|$ is not controlled. The adaptive core remains in the coefficient space; the theorem does not remove it or prove a propagation or eigenvalue-exclusion statement. It supplies the weighted operation needed for a subsequent recursive construction.

The fixed-child input is [Common frame connection](common-frame-connection.md), with the local band estimates in [Smooth common fast band](common-fast-band.md). The earlier tensor obstruction is recorded in [Propagation in an actual child sector](recursive-channel-propagation.md). Written 2026-10-12, fourteenth batch.

## Canonical product

Let $n\ge2$ and let $\mathcal H_n^{\rm phys}$ be the actual child physical space, with charges $Q_{n,\alpha}$, parity $\Pi_n$, and common nonnegative form $q_n$. A rank-one leaf is simply left unchanged. Let $z\in\mathbb R^m$ be a free spectator coordinate with charges $D_{z,\alpha}$ and form $q_z$. Use the graded product

$$
\mathcal H_{\rm prod}
=\mathcal H_n^{\rm phys}\widehat\otimes L^2(\mathbb R^m_z;\mathcal F_z),
\qquad
Q_{{\rm prod},\alpha}
=Q_{n,\alpha}\otimes I+\Pi_n\otimes D_{z,\alpha}.
\tag{2}
$$

Its canonical square is $H_n+H_z$, and

$$
q_{\rm prod}[u]=q_n[u]+q_z[u]
=\|Q_{{\rm prod},\alpha}u\|^2,
\qquad
D(Q_{{\rm prod},\alpha})=D(q_{\rm prod})
\tag{3}
$$

for every $\alpha$. Tensor-factor forms in this note are understood after integration in the other variable. Write $x$ for the child matrix coordinate and $r=|x|$. Define the physical total weight

$$
\Omega(x,z)=\sqrt{R_0^2+r^2+|z|^2}.
\tag{4}
$$

This positive weight is equivalent, up to a harmless additive core scale, to the actual total radius.

The same theorem holds for a canonical physical spectator product when $z$ includes all of its measured bosonic coordinates. The required facts are the graded square identity (3), a canonical first-order Clifford symbol, and commutation of its multiplication potential with scalar functions of $|z|$. Its gauge-invariant radius preserves the spectator physical space. The proof below then uses the bounded charge commutator with the frame in place of a separate unweighted spectator-gradient estimate. An arbitrary interacting comparison operator with a nonlocal retained connection is not included in this extension.

## Moving scalar partition

Choose real smooth radial functions $\rho_0,\rho_1$ with $\rho_0^2+\rho_1^2=1$, $\rho_1=0$ on $[0,1]$, and $\rho_1=1$ on $[2,\infty)$. Let $\chi_j(x)$ be the complete homogeneous child root partition. Put

$$
a_0(x,z)=\rho_0(r/R(z)),
\qquad
a_j(x,z)=\rho_1(r/R(z))\chi_j(x),
\qquad
Vu=(a_ju)_{j\ge0}.
\tag{5}
$$

Thus $V^*V=I$. The exterior factors are smoothly zero near $r=0$. Since $|\nabla_zR|\le\delta$, direct differentiation gives

$$
\begin{aligned}
\sum_j|\nabla_z a_j|^2
&=\frac{r^2|\nabla_zR|^2}{R(z)^4}
\left(\rho_0'(r/R(z))^2+\rho_1'(r/R(z))^2\right)\\
&\le\frac{C\delta^2}{(R(z)+r)^2}.
\end{aligned}
\tag{6}
$$

These derivatives are supported in $R(z)\le r\le2R(z)$. The established child-root derivative budget is unchanged at each $z$. Consequently

$$
\boxed{
\sum_j|\nabla_{x,z}a_j|^2
\le\frac{C(n^4+\delta^2)}{(R(z)+r)^2}.
}
\tag{7}
$$

There is no root-chart count or spectator-dimension factor in this estimate.

For the scalar frame on physical product copies, let

$$
\mathcal Q_\alpha=\operatorname{diag}(Q_{{\rm prod},\alpha}),
\qquad
L_\alpha=\mathcal Q_\alpha V-VQ_{{\rm prod},\alpha}
=([Q_{{\rm prod},\alpha},a_j])_j.
\tag{8}
$$

The full canonical symbol and (7) imply

$$
\|L_\alpha\|\le\frac{C(n^2+\delta)}{R_0},
\qquad
V^*L_\alpha=0=L_\alpha^*V.
\tag{9}
$$

The vanishing identity uses the complete derivatives of $\sum_j a_j^2=1$, including $z$ derivatives. Set

$$
\mathcal C_\alpha=L_\alpha V^*+VL_\alpha^*.
\tag{10}
$$

It is bounded and self-adjoint, and
$(\mathcal Q_\alpha-\mathcal C_\alpha)V=VQ_{{\rm prod},\alpha}$.

## Fast extraction and collar

Use the same child slice maps $U_j$, fixed fast gates $\zeta_j$, common even ground sections $J_j$, and common spectral cutoffs $\sigma_j$ as in the fixed-radius construction. They act on the child factor and are independent of $z$. The fast gate has $|t_j|\le2$ on its support.

Choose the auxiliary slow collar $\vartheta_j(b,z)$ with plateau

$$
B_j\ge R(z)/2,\qquad
g_j\ge B_j/(16n^{3/2}),
\tag{11}
$$

and support
$B_j>R(z)/4$, $g_j>B_j/(32n^{3/2})$.
For instance, use fixed scalar cutoffs of $B_j/R(z)$ and $n^{3/2}g_j/B_j$, with slightly enlarged plateaus. It satisfies

$$
|\nabla_b\vartheta_j|\le Cn^{3/2}/B_j,
\qquad
|\nabla_z\vartheta_j|\le C\delta/B_j.
\tag{12}
$$

Define the bounded even contraction

$$
\mathcal A
=\operatorname{diag}\left(
I,\ \vartheta_j\sigma_jJ_j^*U_j\zeta_j
\right),
\qquad
F=\mathcal A V,\qquad S=F^*=V^*\mathcal A^*.
\tag{13}
$$

Every analyzed exterior vector has the slow support (11): its original child radius is at least $R(z)$, and the fixed fast gate gives $r^2=B_j^2+|t_j|^2$. The ordered-root support supplies the gap condition. Thus the collar equals one on the analyzed support, as in the fixed-radius theorem. It does not change $F$ or $S$.

In particular, the collar derivative identities are exact:

$$
(\partial_z\mathcal A)V=0,
\qquad
V^*(\partial_z\mathcal A^*)=0.
\tag{14}
$$

They are identities of the indicated composed operators, not a statement that $\partial_z\mathcal A=0$ on arbitrary inputs. They also follow by inserting the plateau into the fiber integral defining $J_j^*$. The same support argument eliminates the collar derivative in child directions after the actual branch factor is inserted.

The common fast section is even. Therefore analysis and synthesis intertwine child parity, and their spectator charge terms have the appropriate graded signs. In particular, after (14), the only spectator derivative of $F$ or $S$ acts on the scalar factors in (5).

## Ordinary coefficient domain

The coefficient space retains the full child core product and all full canonical slow product spaces:

$$
\mathcal K
=\mathcal H_{\rm prod}
\oplus\bigoplus_j
\left(\mathcal H_{{\rm slow},j}^{\rm phys}
\widehat\otimes L^2_z(\mathcal F_z)\right).
\tag{15}
$$

Let $D_{s,j,\alpha}$ and $\Pi_{s,j}$ be the canonical child slow charge and parity. Define

$$
\begin{aligned}
D^0_\alpha
&=\operatorname{diag}\left(
Q_{{\rm prod},\alpha},
D_{s,j,\alpha}+\Pi_{s,j}D_{z,\alpha}\right),\\
K_\alpha&=\mathcal A\mathcal C_\alpha\mathcal A^*,\\
D_\alpha&=D^0_\alpha-K_\alpha.
\end{aligned}
\tag{16}
$$

Each $D^0_\alpha$ is self-adjoint on the ordinary direct-sum product form domain $V_\oplus$, with canonical form

$$
q_\oplus[\eta]
=q_{\rm prod}[\eta_0]
+\sum_j(q_{s,j}+q_z)[\eta_j].
\tag{17}
$$

Also $K_\alpha=K_\alpha^*$ is bounded,
$\|K_\alpha\|\le C(n^2+\delta)/R_0$.
Thus every $D_\alpha$ is self-adjoint on the same $V_\oplus$. The average-square form

$$
q_L[\eta]=\frac1{16}\sum_\alpha\|D_\alpha\eta\|^2
\tag{18}
$$

is closed there and satisfies

$$
\left|q_L[\eta]^{1/2}-q_\oplus[\eta]^{1/2}\right|
\le C(n^2+\delta)R_0^{-1}\|\eta\|.
\tag{19}
$$

The maps $F,S$ are even; the connections and corrected charges are odd. Exact supersymmetry of the corrected $D_\alpha$ is not asserted.

For full-domain analysis and synthesis, start on compact physical child and spectator cores. Integrate the established fixed-radius child graph estimates at $R=R(z)\ge R_0$. The spectator product rule contributes only the bounded commutators in (6) and (14), of norm at most $C\delta/R_0$. Closedness then gives

$$
F:D(q_{\rm prod})\longrightarrow V_\oplus,
\qquad
S:V_\oplus\longrightarrow D(q_{\rm prod}).
\tag{20}
$$

For a canonical physical spectator, the same argument uses its bounded commutator with $F,S$ on a core; it does not assume that its energy form controls an unweighted full gradient. The auxiliary $\mathcal A$ alone is not claimed to preserve global charge domains.

The adaptive core coefficient has support $r\le2R(z)$ when produced by $F$. This support is not compact in the total radius. Its comparison charge in (16) is nevertheless the full uncut product charge on the full product space. No boundary condition is imposed at the moving cutoff.

## Exact intertwining identity

For $u\in D(q_{\rm prod})$ put

$$
v=Vu,\qquad
\eta=Fu,\qquad
d=(I-\mathcal A^*\mathcal A)v .
\tag{21}
$$

On a localized core define
$\mathcal R_\alpha=D^0_\alpha\mathcal A-\mathcal A\mathcal Q_\alpha$.
Parity and (14) show that $\mathcal R_\alpha Vu$ is exactly the fixed-child intrinsic row evaluated at the moving cutoff; there is no remaining spectator derivative of the extraction. Algebra using (8)--(10) gives

$$
\boxed{
(D_\alpha F-FQ_{{\rm prod},\alpha})u
=\mathcal R_\alpha Vu+\mathcal A\mathcal C_\alpha d
=:E_\alpha u.
}
\tag{22}
$$

In particular, the derivative of $R(z)$ in the scalar partition acts on the discarded frame vector after this cancellation, with no derivative of $d$.

There is a corresponding exact synthesis identity,

$$
Q_{{\rm prod},\alpha}S-SD_\alpha
=V^*\mathcal B_\alpha
-V^*(I-\mathcal A^*\mathcal A)
\mathcal C_\alpha\mathcal A^*,
\qquad
\mathcal B_\alpha=\mathcal Q_\alpha\mathcal A^*
-\mathcal A^*D^0_\alpha.
\tag{23}
$$

The spectator part of $V^*\mathcal B_\alpha$ vanishes by (14). Equations (22)--(23) extend through the graph estimates (20).

For $0<\delta\le1$, conservative constants from the fixed-child theorem remain valid:

$$
\boxed{
\begin{aligned}
\|E_\alpha u\|_{\rm rms}
&\le\kappa\,q_{\rm prod}[u]^{1/2}
+\alpha_0\|u\|,\\
\|(Q_{{\rm prod},\alpha}S-SD_\alpha)\eta\|_{\rm rms}
&\le\kappa\,q_L[\eta]^{1/2}
+\alpha_0\|\eta\|,\\
\kappa&=Cn^{77/4}R_0^{-3/2},
\qquad \alpha_0=Cn^{17}R_0^{-1}.
\end{aligned}
}
\tag{24}
$$

The root-mean-square norm averages the sixteen charge directions. These estimates and the following ones are independent of root-chart count. The unweighted capture estimate also survives unchanged:

$$
\boxed{
\|u\|^2-\|Fu\|^2
\le a\,q_{\rm prod}[u]+b\|u\|^2,
\quad
a=\frac{Cn^{9/2}}{R_0},\quad
b=C\left(\frac{n^{9/2}}{R_0}
+\frac{n^{10}}{R_0^2}
+\frac{n^{57/2}}{R_0^3}\right).
}
\tag{25}
$$

One may use $q_n[u]$ in the fiberwise capture bound; (25) follows from $q_n\le q_{\rm prod}$.

## Total-radius discarded moment

The fixed-child estimate can be applied to almost every $z$ with its own parameter $R(z)$. Its proof uses no spectator derivative. Set

$$
A_0=\frac{n^{24}}{R_0^2}+\frac{n^{15/2}}{R_0}.
\tag{26}
$$

Since $R(z)\ge R_0$, integration of that estimate gives

$$
\|(R(z)+r)^{1/2}d\|^2
\le Cn^{9/2}
\left[q_{\rm prod}[u]+(1+A_0)\|u\|^2\right].
\tag{27}
$$

For clarity, its core component is zero. On an exterior component, if $\phi_j=a_ju$ and $v_j=U_j\zeta_j\phi_j$, the same exact decomposition used at fixed radius is

$$
d_j=(1-\zeta_j^2)\phi_j+
\zeta_jU_j^*(I-\sigma_j^2P_j)v_j.
\tag{28}
$$

The collar has disappeared because it equals one on $v_j$. The first term uses the removed-fast-tail estimate; the second uses the weighted fast gap and transition estimate. Their constants are uniform in $R(z)\ge R_0$.

The total radius satisfies, everywhere,

$$
\Omega(x,z)\le C\delta^{-1}(R(z)+r).
\tag{29}
$$

Hence

$$
\boxed{
\|\Omega^{1/2}d\|^2
\le C\delta^{-1}n^{9/2}
\left[q_{\rm prod}[u]+(1+A_0)\|u\|^2\right].
}
\tag{30}
$$

The same bound holds for the physical reconstruction defect. Indeed,

$$
(I-F^*F)u=V^*d,
\qquad
[\Omega,V]=0,
\qquad
\|\Omega^{1/2}(I-F^*F)u\|
\le\|\Omega^{1/2}d\|.
\tag{31}
$$

No radius moment of $u$ or of its retained coefficient was used.

## Complete weighted source

Give the core coefficient the weight $\Omega$ from (4), and an exterior coefficient the weight

$$
\Omega_j(b,z)=\sqrt{R_0^2+B_j^2+|z|^2}.
\tag{32}
$$

Write $\Omega_\oplus$ for this diagonal coefficient weight. The auxiliary extraction has $B_j\ge R(z)/4$ on its exterior support. Therefore

$$
\Omega_j\le C\delta^{-1}B_j
\quad\hbox{on every exterior source support}.
\tag{33}
$$

On the core, (29) supplies the analogous comparison with the fixed-child core weight $R(z)+r$. The original physical and slow support relation also shows explicitly that every nonzero discarded or exterior source component lies where the child radius is at least a constant times $R(z)$. The core geometric source lies in the moving transition region.

Define finite budgets

$$
\begin{aligned}
\mathfrak F_0(u)
&=C\left[q_{\rm prod}[u]+A_0\|u\|^2\right],\\
\mathfrak V_0(u)
&=C\left[
\frac{q_{\rm prod}[u]}{R_0}
+\left(n^{3/2}+R_0^{-1}+n^4R_0^{-3}\right)\|u\|^2
\right].
\end{aligned}
\tag{34}
$$

The child curvature budget before fast projection is bounded by $\mathfrak V_0$. The same fixed-child estimates, integrated in $z$, give the weighted intrinsic, transition, fast-gate, and common-diagonal row bounds. They use only child derivatives and the complete product form bounds in (34).

For the geometric row, (7) gives the same weighted multiplication estimate as at fixed radius:

$$
\|w_\oplus^{3/2}\mathcal A\mathcal C_\alpha d\|
\le C(n^2+\delta)\|(R(z)+r)^{1/2}d\|,
\tag{35}
$$

where $w_\oplus=R(z)+r$ on the core and $w_{\oplus,j}=B_j$ on exterior components. The spectator part of $\mathcal C_\alpha$ obeys this estimate because its derivative budget is (6). Thus it too is controlled by (27).

Combining all terms of the exact error (22), and then using (29), (33), proves

$$
\boxed{
\begin{aligned}
\|\Omega_\oplus^{3/2}E_\alpha u\|_{\rm rms}
\le C\delta^{-3/2}\bigl[
&n^{77/4}\mathfrak F_0(u)^{1/2}
+n^{65/4}\|u\|\\
&+n^{51/2}R_0^{-1/4}
\mathfrak V_0(u)^{1/4}\|u\|^{1/2}
\bigr]<\infty .
\end{aligned}
}
\tag{36}
$$

This is an all-form weighted intertwining estimate. Its proof does not presuppose a first moment of the retained coefficient, an eigenstate equation, or a weighted spectator gradient.

## Existing source and weighted synthesis

The physical and coefficient radii are compatible with analysis and synthesis. For $p\ge0$,

$$
\|\Omega_\oplus^pFf\|\le\|\Omega^pf\|,
\qquad
\|\Omega^pS\eta\|\le C_p\|\Omega_\oplus^p\eta\|.
\tag{37}
$$

For analysis, $B_j^2\le r^2=B_j^2+|t_j|^2$ and fiber contraction give the first bound. For synthesis, retain the outer fast gate. Then $|t_j|\le2$ and $\Omega_j\ge R_0$, so the weights are uniformly comparable; the scalar partition gives the required summed Cauchy--Schwarz bound without a chart count. These statements concern the composed $F,S$, whose gates remain present.

Suppose a product multiplet already obeys a sourced equation

$$
Q_{{\rm prod},\alpha}u=q\,u\Gamma_\alpha+f_\alpha,
\qquad
\Omega^{3/2}f_\alpha\in L^2.
\tag{38}
$$

Then its adapted coefficients satisfy the actual ordinary equation

$$
D_\alpha Fu=q\,(Fu)\Gamma_\alpha
+Ff_\alpha+E_\alpha u,
\tag{39}
$$

with a complete total-radius weighted source by (36)--(37). The construction therefore transports a previously controlled source and adds a new controlled source, while (31) controls the new physical reconstruction defect in the same total radius.

## Recursive scope

For a fixed-radius child frame, a discarded child vector can be tensored with an arbitrarily distant spectator, producing an infinite ancestor-weighted defect at finite product energy. The moving scale (1) changes that geometry: when the spectator is large and the child is small, the child is retained in the core; when the child is extracted or discarded, its radius is large enough to pay the total weight. Equations (30)--(36) quantify this statement for the actual map.

The factor $\delta^{-1}$ or $\delta^{-3/2}$ is essential to this comparison and diverges when the cutoff ceases to follow the spectator. The ordinary graph and capture estimates (24)--(25) do not incur these inverse factors for $0<\delta\le1$.

This theorem applies to a chosen child and the entire radius measured in $z$. If a sibling physical coordinate is left out of $z$, its size is unrestricted and the corresponding global-weight conclusion does not follow. The subsequent [Adaptive physical forest frame](adaptive-forest-frame.md) proves the remaining forest steps: a sequential refinement rule measuring every spectator radius, composition of retained connections with a critical weighted bound, finite weighted source and reconstruction estimates, and a stopping-core support argument. It establishes equivalence of the physical first-moment question with the final free-center moment question while retaining the physical cores.
