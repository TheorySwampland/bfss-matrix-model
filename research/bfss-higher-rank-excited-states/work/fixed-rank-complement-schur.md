# Fixed-rank complement and Schur form

Date: 2026-10-16. Batch: 045. Status: a fixed-real-projection complementary inverse and local Schur implementation for an arbitrary fixed proper partition. The unit [entry](../ENTRY.md) was read in full. The deduction uses the concrete Gaussian and real reduction inputs identified below and awaits independent review. The actual global map has the product Schur comparison only on its padded low-potential collar; the complementary inverse needs no such restriction.

## Result and domain

Fix $N<\infty$ and a proper partition $\mathcal P=(n_1,\ldots,n_k)$. Write

$$
b=C+\bigoplus_aB_a,\qquad
r^2=|C|^2=\sum_an_a|c_a|^2,\qquad
\sum_an_ac_a=0,
\qquad
\min_{a\ne d}|c_a-c_d|\ge gr.
\tag{1}
$$

The center norm $r$ depends only on the center variables. Use the true normal bundle of the full gauge-saturated block manifold, with $Y\in N_b$. The scalar normal bundle is only its fixed fiber trivialization. Work on a fixed-width tube over a slow base, for example

$$
\mathcal B_R=\{R<r<2R,\ \sum_a|B_a|<\epsilon r,
\ \text{the chosen center shape margins hold}\},
\qquad |Y|<K.
\tag{2}
$$

The constants $N,g,\epsilon,K$ are fixed first. Each child is complete within this relative cone; there is no spectral energy cutoff, angular cutoff, oscillator occupation cutoff, or absolute child-position cutoff. Local boundaries are Dirichlet in the source coordinates, with a slow base boundary and a separate fast boundary. Exact density flattening and the full residual Gauss action are imposed before completion.

Let $q_s^d$ be the actual form of the direct normal product map

$$
b_s=e^sC+\bigoplus_a\Phi_s^{(n_a)}(B_a),\qquad
b+Y\longmapsto b_s+e^{-s/2}T_{b_s}T_b^*Y,
\tag{3}
$$

and let $q_s^G$ be the local source-coordinate restriction of the actual globally constructed map $\Phi_s^{(N)}$. Both have the same undeformed form $q_0$. Their parameter disks and constants may depend on the fixed rank and shape margins.

Use the real, normalized, compactly cut covariant fast Gaussian $\chi_b$ from [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), and put

$$
Jf=\chi_b f,\qquad P=JJ^*,\qquad Q=I-P.
\tag{4}
$$

The projection acts as the identity on the entire slow Clifford module and on every spectator factor. It is independent of $s$. It is not a projection onto one chosen vector in the full slow-fast Hilbert space.

For either actual form $q_s^d$ or $q_s^G$, the fixed complementary restriction has an energy-antidual inverse, uniformly for all sufficiently small complex $s$ and $\operatorname{Re}z\le M$:

$$
\mathcal R_Q(s,z):\mathcal V_Q^*\longrightarrow\mathcal V_Q,
\qquad \|\mathcal R_Q(s,z)\|\le C,
\qquad \|(D_s-z)^{-1}\|_{L^2\to L^2}\le C/R.
\tag{5}
$$

The first assertion is a direct complex coercivity statement for the actual form compression. Its proof does not continue a real spectral gap by holomorphy.

For the direct product form on (2), the fixed-$P$ Schur form at $s=i\theta$ is

$$
\boxed{
S_R^d(i\theta,z)
=\left.\left(\sum_aH_{n_a}^{\rm phys}(i\theta)
+e^{-2i\theta}T_C-z\right)\right|_{\mathcal B_R}
+\mathcal E_R^d(i\theta,z),
\qquad
\|\mathcal E_R^d\|_{\mathcal V_K\to\mathcal V_K^*}
\le C_{\theta,M}R^{-\beta_\theta}.
}
\tag{6}
$$

Here $\beta_\theta>0$ for a sufficiently small fixed angle, and the restriction means a restriction of forms to the slow Dirichlet coefficient domain. It is not an assertion about invertibility of that restriction from the spectrum of the unrestricted tensor model.

The same statement holds for $q_s^G$ on a padded **low-potential base tube** chosen inside the strong test collar of the same global map. One may impose

$$
V_N(b)<\nu r^2
\tag{7}
$$

as an additional slow base condition, choose $K$ sufficiently small, and retain strict surrounding margins. Alternatively, use nested slow cutoffs supported in this base collar. No statement identifying the actual global Schur form with the full product model throughout the entire cone (2) follows from this argument.

## Exact input

The [multi-child normal form](multi-child-ungauged-normal-form.md) supplies the positive reference graph

$$
q_*=
\sum_aq_{n_a}^{\rm ung}
+t_C^{\rm hor}+t_{\rm orb}+q_{\rm ext},
\qquad
q_{\rm ext}=\frac1{16}\sum_{\alpha=1}^{16}\|E_\alpha\,\cdot\,\|^2.
\tag{8}
$$

The coarse orbit form retains the complete covector, including its representation contribution. Each child charge form is nonnegative on its full ungauged space, uniformly over all other variables and representations as spectators. No child singlet condition is used in (8).

On the compact local core and then its closure,

$$
|q_0[u]-q_*[u]|\le d\,q_*[u]+C_1\|u\|^2,
\qquad d<1,
\tag{9}
$$

after choosing the relative cone small and the exterior radius large. The completed actual form domain is denoted $\mathcal V$; its norm is equivalent to $(q_*+\|\cdot\|^2)^{1/2}$, with a fixed shift if needed.

For each of the two actual deformations, the common-form theorem gives a fixed disk on which

$$
|q_s[u]-q_0[u]|
\le L|s|\bigl(q_0[u]+C_0\|u\|^2\bigr).
\tag{10}
$$

For $q_s^d$ this is the direct normal theorem. For $q_s^G$ it follows from the actual global [balanced deformation induction](fixed-rank-balanced-deformation-induction.md), restricted to the local source domain. The underlying transformed individual charges are uniformly bounded holomorphic maps $\mathcal V\to L^2$. Polarization gives bounded form maps on $\mathcal V\times\mathcal V$. These are actual differential charge and half-density forms, not independently selected analytic models.

The Gaussian input and [fixed-rank vacuum reduction](fixed-rank-vacuum-reduction.md) give the following real estimates. Let

$$
\kappa_a^2=\sum_{i<j}|[B_{a,i},B_{a,j}]|^2,
\qquad \kappa=\sum_a\kappa_a.
$$

The normalized external section is even, covariant and neutral, has controlled finite oscillator moments and scaled derivatives, and satisfies

$$
\|\partial_b\chi_b\|_{\mathcal W_r^m}\le C_m/r,
\qquad
\|E_\alpha\chi_b\|_f\le C\kappa r^{-3/2}+O(r^{-L}).
\tag{11}
$$

Here $\mathcal W_r^m$ is a fixed finite oscillator graph in the variable $\sqrt r\,Y$, and $L$ may be prescribed by choosing the available moment order first. The fixed even fast cutoff has support strictly inside $|Y|<K$. The comparison with the scalar-center oscillator is

$$
\begin{aligned}
q_{f,0}[v]&\ge\omega_0r\|(1-P_0)v\|_f^2,\\
\|P-P_0\|&\le\eta,\\
|q_{\rm ext}[v]-q_{f,0}[v]|
&\le a\bigl(q_{f,0}[v]+r\|v\|_f^2\bigr),
\end{aligned}
\tag{12}
$$

where $a,\eta$ can be made sufficiently small by choosing the relative cone narrow and then the radius large. The scalar gap acts on the full fast Hilbert space. No improvement from torus neutrality is required. There is no assumed exact common fast kernel at a noncommuting child tuple.

Finally, with $\mathcal V_K$ defined below, the actual undeformed Hamiltonian form has

$$
\begin{aligned}
|q_0[Jf,Jg]-k_0[f,g]|
&\le CR^{-1/2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K},\\
|q_0[w,Jf]|+|q_0[Jf,w]|
&\le CR^{-1}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K}.
\end{aligned}
\tag{13}
$$

These are Hamiltonian form estimates from the real reduction, including the full metric, curvature, triangle, density and Yukawa terms. A mixed charge estimate alone would not be (13). The weaker retained rate $R^{-1/2}$ suffices; no general-rank $R^{-2}$ diagonal cancellation is assumed here.

## Fixed projection and residual Gauss law

The real-domain argument is included to specify the operator compressed in (5). The even external projection commutes with the child Clifford and potential coefficients. Thus on the compact core,

$$
[Q_{a,\alpha},P]
=\sum_jA_{a,\alpha j}\partial_{B_{a,j}}P,
\qquad
\|[Q_{a,\alpha},P]\|\le C/r.
\tag{14}
$$

The averaged child charge identity bounds the full child form of $Pu$ without separating its unweighted kinetic and quartic terms. The same product rule treats the horizontal center derivative. Covariance preserves the complete coarse-orbit graph; this uses its full induced connection rather than a bound on an arbitrary child angular generator.

For the external term, (11) gives

$$
q_{\rm ext}[Pu]
\le C\int r^{-3}\kappa^2|J^*u|^2+O(R^{-L})\|u\|^2.
\tag{15}
$$

There are finitely many children and $\kappa^2\le k\sum_a\kappa_a^2$. Since $r$ is independent of child variables, the actual child Yukawa bound $\|V_{F,a}\|\le C|B_a|\le C\epsilon r$ yields

$$
\int r^{-3}\sum_aV_a|u|^2
\le CR^{-3}\sum_aq_a^{\rm ung}[u]
+C\epsilon R^{-2}\|u\|^2.
\tag{16}
$$

Fiberwise contraction gives $|J^*u|^2\le\int|u|^2\,dY$, so (16) applies to (15). Equations (14)--(16), with the center and orbit estimates, prove

$$
\|Pu\|_{\mathcal V}+\|Qu\|_{\mathcal V}
\le C\|u\|_{\mathcal V}.
\tag{17}
$$

The projection maps the physical compact core into itself, preserves slow Dirichlet traces, and has an interior fast support collar. Hence

$$
\mathcal V_Q=Q\mathcal V
=\mathcal V\cap Q\mathscr H
\tag{18}
$$

is a closed form subspace, dense in $Q\mathscr H$. The associated compression $D_s$ is defined by restricting $q_s$ to this space. An expression $QH_sQ$ with an undeclared operator domain is not the definition.

Before contraction, the residual group is $S(U(n_1)\times\cdots\times U(n_k))$, and its action couples child variables, fast bosons and fast fermions. Neither a child nor a fast spectator is separately declared gauge-singlet. The covariant Gaussian has the scalar block vacuum's trivial continuous and block-permutation character. After contraction, the physical coefficient is therefore

$$
\mathscr H_K=
\left[
\Bigl(\widehat\bigotimes_a\mathscr H_{n_a}^{\rm phys}\Bigr)
\widehat\otimes L^2(\mathbb R^{9(k-1)})
\widehat\otimes\mathscr F_C
\right]^{\Gamma_{\mathcal P}},
\tag{19}
$$

restricted to the slow base. Here $\Gamma_{\mathcal P}$ acts by the ordinary graded exchange of equal children and the corresponding center action. The fast line supplies no extra character. The center metric is the trace-metric Jacobi metric. Singleton child factors are trivial. Put

$$
k_s=\sum_aq_{n_a,s}^{\rm phys}+e^{-2s}t_C,
\qquad
\|f\|_{\mathcal V_K}^2=k_0[f]+\|f\|^2.
\tag{20}
$$

The same real-domain proof gives $J:\mathcal V_K\to\mathcal V$ and $J^*:\mathcal V\to\mathcal V_K$ bounded uniformly in $R$. This statement is part of the retained reduction, not a consequence of the Hilbert-space identity $J^*J=I$ alone.

## Direct complex coercivity

For $w\in\mathcal V_Q$, $Pw=0$ fiberwise. Therefore $\|P_0w\|_f\le\eta\|w\|_f$, and (12) gives

$$
q_{\rm ext}[w]\ge\gamma\|r^{1/2}w\|^2,
\qquad
\gamma=(1-a)\omega_0(1-\eta^2)-a>0.
\tag{21}
$$

All other terms of $q_*$ are nonnegative, so $q_*[w]\ge\gamma\|r^{1/2}w\|^2$. The projection is rank one only in the fast factor; retaining all slow and spectator factors is essential to this implication.

Choose a fixed parameter disk on which $L|s|\le\tau<1$, and put

$$
b_0=(1-\tau)(1-d)>0,
\qquad C_*=C_1+\tau C_0.
$$

The actual anchored estimate (10) and real comparison (9) imply throughout that complex disk

$$
\operatorname{Re}q_s[w]
\ge(1-L|s|)q_0[w]-L|s|C_0\|w\|^2
\ge b_0q_*[w]-C_*\|w\|^2.
\tag{22}
$$

For $\operatorname{Re}z\le M$, choose the exterior radius so that

$$
R\ge\frac{2(C_*+\max(M,0))}{b_0\gamma}.
\tag{23}
$$

Then

$$
\boxed{
\operatorname{Re}\bigl(q_s[w]-z\|w\|^2\bigr)
\ge\frac{b_0}{2}q_*[w]
\ge\frac{b_0}{4}q_*[w]
+\frac{b_0\gamma}{4}\|r^{1/2}w\|^2.
}
\tag{24}
$$

This proves coercivity directly for the actual global form as well as for the direct product form. It is valid on the entire narrow relative cone, on a smaller low-potential slow base, or on an exterior domain $r>R$. No bound on $\operatorname{Im}z$ is needed for this coercivity. The small parameter disk is fixed independently of $R$ and of child exhaustions.

## Energy-antidual inverse

Let $A_Q$ be the positive self-adjoint operator represented by $q_*|_{\mathcal V_Q}$. It satisfies $A_Q\ge\gamma R$. Give $\mathcal V_Q$ the energy norm $\|A_Q^{1/2}w\|$. The actual compressed form $q_s-z$ is bounded and coercive on this fixed space. Complex Lax--Milgram gives

$$
\mathcal R_Q(s,z):\mathcal V_Q^*\to\mathcal V_Q,
\qquad \|\mathcal R_Q(s,z)\|\le 2/b_0.
\tag{25}
$$

The family is holomorphic wherever this coercivity holds. Its Hilbert-space realization is the inverse of the associated sectorial operator $D_s-z$. In particular,

$$
\begin{aligned}
\|(D_s-z)^{-1}\|&\le\frac{2}{b_0\gamma R},\\
\|A_Q^{1/2}(D_s-z)^{-1}\|&\le\frac{2}{b_0\sqrt{\gamma R}},\\
\|A_Q^{1/2}\mathcal R_Q(s,z)A_Q^{1/2}\|&\le2/b_0.
\end{aligned}
\tag{26}
$$

The last line uses the form-extension meaning of its right factor. Since $r^{1/2}$ commutes with $P$ and $Q$ and is bounded from $\mathcal V_Q$ to $Q\mathscr H$ by (21),

$$
\|r^{1/2}\mathcal R_Q(s,z)r^{1/2}\|\le\frac{2}{b_0\gamma},
\qquad
\|A_Q^{1/2}\mathcal R_Q(s,z)r^{1/2}\|
+\|r^{1/2}\mathcal R_Q(s,z)A_Q^{1/2}\|\le C.
\tag{27}
$$

These estimates are uniform over child angular representations and spectator Hilbert spaces whenever the stated reference and projection data are. They use the entire complementary energy graph. The Hilbert bound $O(R^{-1})$ alone would not justify a Schur product whose mixed blocks take values only in $\mathcal V_Q^*$.

## Real transport with the projection fixed

The remainder of this section concerns the direct product form $q_s^d$. For real $t$ in a fixed small interval, let $U_t$ be its actual unitary pullback and $V_t$ the child-plus-center pullback. Define

$$
J_t=U_tJV_t^{-1},\qquad P_t=J_tJ_t^*,\qquad Q_t=I-P_t.
\tag{28}
$$

These real transported embeddings are used only to prove estimates for the original fixed $J$. Moving source supports lie in padded image collars; a Dirichlet boundary is not asserted to be dilation invariant.

Write $\lambda=e^t$, $\mu=e^{-t/2}$ and $\Phi_t^{(n_a)}(B_a)=\lambda B_a+\delta_{a,t}(B_a)$. The already fixed child maps have uniformly bounded $\delta_{a,t}$ and $D\delta_{a,t}$. In scalar normal coordinates, homogeneity of the real fast Gaussian gives, up to the negligible cutoff adjustment,

$$
\mu^{d_f/2}\chi_{\lambda C,\,(\lambda B_a+\delta_{a,t})_a}(\mu y)
=\chi_{C,\,(B_a+\lambda^{-1}\delta_{a,t})_a}(y),
\qquad d_f=8\Bigl(N^2-\sum_an_a^2\Bigr).
\tag{29}
$$

The change in every dimensionless child parameter is $O(R^{-1})$. Uniform section derivatives and the finite real parameter interval therefore give, for $D_t=J_t-J$,

$$
\|D_t(b)\|_{\mathbb C\to\mathcal W_r^m}
+\|\nabla_b^{\rm hor}D_t(b)\|_{\mathbb C\to\mathcal W_r^m}
\le C_mR^{-1}.
\tag{30}
$$

The derivative rate is intentionally only $R^{-1}$: the derivative of a bounded child correction need not gain an extra inverse radius. The fixed fast cutoff moves only in a remote oscillator collar, which contributes an arbitrarily small inverse power.

For a complete child charge, the even external section gives the product rule

$$
Q_{a,\alpha}(D_tf)
=D_tQ_{a,\alpha}f+[Q_{a,\alpha},D_t]f.
\tag{31}
$$

Only first section derivatives occur in its commutator. The corresponding adjoint rule applies to $D_t^*u$. Center and physical orbit terms are handled covariantly. The external energy costs $O(R)$ times the squared normalized oscillator norm. Hence

$$
\boxed{
\|D_t\|_{\mathcal V_K\to\mathcal V}\le CR^{-1/2},
\qquad
\|D_t^*\|_{\mathcal V\to\mathcal V_K}\le CR^{-1}.
}
\tag{32}
$$

This is an estimate on the section difference, not a claim that a coordinate pullback is norm-close to the identity on the full child Hilbert space.

Unitary real transport carries (13) to the same estimates with $J_t,Q_t,k_t$. Uniform real form-graph bounds then allow both occurrences of $J_t$ in the retained form to be replaced by $J$, with cost $O(R^{-1/2})$ by (32).

For $w\in\mathcal V_Q$, write $w=Q_tw+J_ta_t$. Since $J^*w=0$,

$$
a_t=J_t^*w=D_t^*w,
\qquad
\|a_t\|_{\mathcal V_K}\le CR^{-1}\|w\|_{\mathcal V_Q}.
\tag{33}
$$

The $Q_tw$ pairing uses the transported mixed estimate. The $J_ta_t$ pairing uses (33), and replacement of the last $J_t$ by $J$ costs $O(R^{-1/2})$. For every real $|t|\le a$ in a fixed interval, both mixed forms and the retained error therefore obey

$$
\begin{aligned}
|q_t^d[Jf,Jg]-k_t[f,g]|
&\le CR^{-1/2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K},\\
|q_t^d[w,Jf]|+|q_t^d[Jf,w]|
&\le CR^{-1/2}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K}.
\end{aligned}
\tag{34}
$$

All estimates retain the full child form domains. In particular no high-momentum portion of a child coefficient has been removed in this transport argument.

## Holomorphic transfer of the coefficient bounds

Keep $J,Q,\mathcal V_K,\mathcal V_Q$ fixed. Define

$$
\begin{aligned}
E_R^d(s)[f,g]&=q_s^d[Jf,Jg]-k_s[f,g],\\
M_R^d(s)[w,f]&=q_s^d[w,Jf],\\
N_R^d(s)[f,w]&=q_s^d[Jf,w].
\end{aligned}
\tag{35}
$$

Thus $M_R^d:\mathcal V_K\to\mathcal V_Q^*$ and $N_R^d:\mathcal V_Q\to\mathcal V_K^*$. At complex parameter they are kept as separate maps, not identified as adjoints. The actual common form and charge bounds, together with boundedness of $J$ and $Q$, make all three bounded holomorphic families on one fixed disk, uniformly in $R$.

Choose $a>0$ with its closed disk strictly inside that common disk and the real interval in (34). For fixed unit form vectors, a scalar pairing $F_R(s)$ has bound $CR^{-1/2}$ on the real diameter of the upper half disk and bound $C$ on its semicircle. The two-constants principle gives

$$
|F_R(i\theta)|\le C_\theta R^{-\omega_\theta/2},
\qquad
\omega_\theta=1-\frac4\pi\arctan\frac{\theta}{a},
\qquad 0<\theta<a.
\tag{36}
$$

Indeed $(a+s)/(a-s)$ maps this half disk to a quadrant; the displayed quantity is the harmonic measure of the real diameter at $i\theta$. Apply the scalar estimate and then take the supremum over unit vectors. The lower half disk gives the same result with $|\theta|$. Consequently

$$
\|E_R^d(i\theta)\|+\|M_R^d(i\theta)\|+\|N_R^d(i\theta)\|
\le C_\theta R^{-\beta_\theta},
\qquad
\beta_\theta=\frac12\left(1-\frac4\pi\arctan\frac{|\theta|}{a}\right)>0.
\tag{37}
$$

This proves decay of fixed-projection form coefficients, not continuation of a gap or of an orthogonal projection. It uses no normalization of a complex moving vacuum. A compact angle interval $|\theta|\le a'<a$ has a uniform positive exponent; no positive-rate assertion is made at $|\theta|=a$.

## Actual global form on the low-potential collar

Choose the base and fixed width inside the post-construction strong test collar of $\Phi_s^{(N)}$. The estimate

$$
V_N(b+Y)\le C_g\bigl(V_N(b)+r^2|Y|^2+|Y|^4\bigr)
\tag{38}
$$

allows (7), a sufficiently small $K$, and a large radius to put the entire local tube and its normal comparison segments in the padded low-potential region. This condition is imposed on the slow base so that the fiber projection (4) preserves the domain. A sharp condition on the total ambient potential at every fast point would generally fail that domain property.

On this tube the whole-map normal-jet theorem in [recursive deformation jet](recursive-deformation-jet.md#full-ungauged-charge-graph) gives an alignment $g_s$ of the actual global map to (3), with map error

$$
O\bigl(|s|r^{-1}(|Y|+|Y|^2)\bigr)
$$

and differentiated charge coefficients of the stated inverse-radius orders. The physical weighted graph gives

$$
\|r^{-1}\nabla u\|+\|Yu\|+\|Y^2u\|
\le CR^{-1/2}\|u\|_{\mathcal V}.
\tag{39}
$$

Hence the aligned charge difference is $O(|s|R^{-1/2})$ from $\mathcal V$ to $L^2$.

Removing the alignment must be done on the actual parent physical space. There the coordinate gauge pullback is multiplication by the finite full-fermion representation. Its difference from the identity is $O(|s||Y|/r)$ and its derivative is $O(|s|/r)$. The physical gauge chain rule and (39) give the same decaying charge and form comparison for the original unaligned map. On a general ungauged space the full orbit generator produces only an anchored $O(|s|)$ shear bound; substituting a bounded child spin there would be incorrect.

For the actual physical forms, therefore,

$$
\|q_s^G-q_s^d\|_{\mathcal V\to\mathcal V^*}
\le C|s|R^{-1/2}
\tag{40}
$$

on a fixed small complex disk. This is the finite differential coefficient continuation supplied by the charge theorem, not an exponential of a complex unbounded gauge generator. Boundedness of $J$ and $Q$ transfers (40) to all three blocks in (35). Since $\beta_\theta\le1/2$, the actual global blocks obey (37) on this low-potential base tube. Their complementary inverse is the actual one already proved in (24)--(27); it is not replaced by the direct-product complementary inverse.

## Exact Schur form and reconstruction

Use $q_s^d$ on the full relative cone, or $q_s^G$ on the preceding low-potential base tube. In either case write its three blocks as $E_R,M_R,N_R$ and use its own complementary inverse $\mathcal R_Q$. The fixed orthogonal splitting has exact form Schur complement

$$
S_R(s,z)
=k_s-z+E_R(s)-N_R(s)\mathcal R_Q(s,z)M_R(s).
\tag{41}
$$

All products in (41) are between fixed form spaces and their antiduals. Equations (25), (37) and, when needed, (40) give

$$
\|E_R(i\theta)-N_R(i\theta)\mathcal R_Q(i\theta,z)M_R(i\theta)\|
\le C_{\theta,M}\bigl(R^{-\beta_\theta}+R^{-2\beta_\theta}\bigr).
\tag{42}
$$

This proves (6), and its stated actual-global version. No assertion that $M_R$ is a Hilbert-space bounded Hamiltonian block is needed.

For a form-antidual source $h$, let $h_P(f)=h(Jf)$ and $h_Q(w)=h(w)$. The reconstruction is

$$
w=\mathcal R_Q(s,z)\bigl(h_Q-M_R(s)f\bigr),
\qquad
S_R(s,z)f=h_P-N_R(s)\mathcal R_Q(s,z)h_Q,
\qquad u=Jf+w.
\tag{43}
$$

These equations are equivalent to the original local weak equation. If $h$ is an actual Hilbert-space source and the reconstructed vector satisfies that equation against every local form test vector, the representation theorem puts $u$ in the associated sectorial operator domain. No additional formal compression-domain claim is necessary.

## Scope limitation

The complement result is an entire-cone estimate for the actual global map, with complete children and arbitrary admissible residual representations. The product Schur result is entire-cone for the direct product chart and low-potential-localized for the actual global map.

This distinction cannot be removed merely by observing that every coordinate map differs from ordinary dilation by a bounded amount. The explicit rank-five example in [global product Schur obstruction](global-product-schur-obstruction.md) uses a high-potential child to activate a global coercive blend while another fixed noncommuting child has a nonzero derivative of its deformation correction. The second child's derivative in the blended map need not equal the derivative of its full fixed map. Arbitrarily high momentum in that child detects an order-one relative principal-form difference. Thus a whole-cone product comparison requires additional input and is not supplied by the strong low-potential invariant.

The local coefficient model is the full physical child-plus-center form restricted to the displayed source base, with the ordinary finite exchange action. Its unrestricted tensor-model inverse, extension by nested slow cutoffs, global parametrix, channel essential spectrum and any conclusion about positive eigenvalues remain separate tasks. None is inferred from (41) alone.
