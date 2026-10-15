# Fixed-rank cutoff parametrix

Date: 2026-10-16. Batch: 046. Status: a conditional global Fredholm construction from the actual fixed-rank common form, low-potential channel Schur estimates, and unrestricted channel energy-antidual resolvents. The unit [entry](../ENTRY.md) was read in full. The new deduction awaits independent review. The unrestricted channel inverse is an explicit hypothesis; a Dirichlet cone inverse is never assumed.

## Result and input

Fix a finite rank $N$, a sufficiently small fixed angle $\theta$, and the actual physical sectorial operator $H_\theta$ associated with the globally constructed map in [balanced deformation induction](fixed-rank-balanced-deformation-induction.md). Let

$$
\mathcal V=\mathcal Q_N^{\rm phys}\subset\mathscr H_N^{\rm phys}
\subset\mathcal V^*,
\qquad
T_\theta(z)=q_{i\theta}-z:\mathcal V\to\mathcal V^*.
\tag{1}
$$

Use a fixed shifted real form norm on $\mathcal V$. All physical Clifford fibers have finite dimension at this fixed rank. The local bounded estimates retain complete child forms and all their angular and excitation states.

For every partition $\mathcal P$ occurring in the finite adapted channel cover, let

$$
K_{\mathcal P,\theta}
=\sum_{a\in\mathcal P}H_{n_a}^{\rm phys}(i\theta)
+e^{-2i\theta}T_{C_{\mathcal P}}
\tag{2}
$$

be the unrestricted physical child-plus-center model, with the ordinary graded equal-block action retained. Denote its undeformed shifted coefficient form space by $\mathcal W_{\mathcal P}$. Assume, at the selected $z$,

$$
\mathfrak B_{\mathcal P}(z)
=(K_{\mathcal P,\theta}-z)^{-1}:
\mathcal W_{\mathcal P}^*\longrightarrow\mathcal W_{\mathcal P}
\quad\text{is bounded.}
\tag{3}
$$

There are finitely many such models, so their norms have a finite maximum at this fixed $z$. For a locally uniform version, assume these inverses are bounded uniformly on a compact subset of their common resolvent region. No inverse of a Dirichlet relative cone follows from (3) without the construction below.

The concrete local inputs are [fixed-rank complement and Schur form](fixed-rank-complement-schur.md), the [simultaneous support construction](simultaneous-cluster-support.md), and the actual physical cutoff estimate in [fixed-rank cluster cover](fixed-rank-cluster-cover.md#physical-cutoff-estimate-and-scope). They provide the following.

* The actual global form has one common physical domain and uniformly bounded kinetic metric. Its form adjoint is $T_\theta(z)^\dagger=T_{-\theta}(\bar z)$.
* In each padded low-potential true-normal tube, a fixed real covariant vacuum embedding $J$ and $Q=I-JJ^*$ preserve the local form domain. The actual complementary restriction has $\mathcal R_Q(z):\mathcal V_Q^*\to\mathcal V_Q$ bounded uniformly at large radius.
* The actual local Schur form is $K_{\mathcal P,\theta}-z+V_{\mathcal P,R}(z)$ on its slow Dirichlet base, with $\|V_{\mathcal P,R}(z)\|=O(R^{-\beta})$ for some $\beta>0$. This is a low-potential statement for the actual global map.
* Invariant cutoffs have exterior gradients $O(\rho^{-1})$ plus bounded derivatives supported in a coercive region $V_N(X)\ge c\rho^2$, where $\rho=|X|$. Their actual form commutators are $O(R^{-1/2})$ on $\rho>R$; bounded interfaces give compact form maps.

Under these inputs, $T_\theta(z)$ has both a left and a right regularizer modulo compact maps. The associated operator

$$
H_\theta-z:D(H_\theta)_{\rm graph}\longrightarrow\mathscr H_N^{\rm phys}
\tag{4}
$$

also has both regularizers, and is Fredholm with the same index as (1). Index zero and meromorphic invertibility require, additionally, connection to an invertible point through the Fredholm region. No opposite essential-spectrum inclusion or eigenvalue exclusion is proved here.

## Low-potential cover and padded base

Use the finest adapted reference charts supplied by the post-construction support argument, not an arbitrary coarse map branch on every point of its relative cone. Each reference has a true normal coordinate

$$
X=b+Y,\qquad b=C+\bigoplus_aB_a,
\qquad Y\in N_b,
\qquad r=|C|\asymp\rho.
\tag{5}
$$

Choose inner and outer shape, child-ratio, fast-width and low-potential margins. Its larger local slow base $\mathcal D_{\mathcal P,R}$ satisfies $r>cR$ and

$$
\sum_a|B_a|<\epsilon r,
\qquad \min_{a\ne d}|c_a-c_d|>gr,
\qquad V_N(b)<\nu r^2,
\tag{6}
$$

with the required shape restrictions. Choose the tube width $K$ and threshold $\nu$ so that the entire product tube over this base, together with its comparison segments, lies in the padded low-potential collar of the actual global map. This uses

$$
V_N(b+Y)\le C_g\bigl(V_N(b)+r^2|Y|^2+|Y|^4\bigr).
\tag{7}
$$

The potential condition is on the slow base. It therefore does not spoil the fiberwise projection $P=JJ^*$ or its form-domain statement.

Refine the exterior physical partition so that every final channel cutoff has support in this low-potential part. For example, start with the geometric squared partition and take smooth invariant functions $\ell,\kappa$ satisfying $\ell^2+\kappa^2=1$, with $\ell=1$ below one small value of $V_N/\rho^2$ and $\ell=0$ above a slightly larger value. Replace each exterior channel cutoff $\chi_j$ by $\ell\chi_j$ and add the pieces $\kappa\chi_j$ to the coercive family. Their supports satisfy $V_N\ge c\rho^2$. The original coercive piece remains. A smooth angle construction makes both factors smooth at their plateaux.

The threshold is chosen below the finitely many adapted margins. The external curvature estimate makes the final fast coordinate smaller than the inner tube width. The exact block-curvature comparison

$$
V_N(b)\le C\bigl(V_N(X)+|Y|^4\bigr)
\tag{8}
$$

then places the slow projection of each final channel support strictly inside (6), after increasing the exterior radius. Thus a slow cutoff $\alpha_{\mathcal P,R}$ can equal one on an open neighborhood of that projection and vanish before every boundary of the larger slow base.

This refinement is an analysis partition; it changes no previously constructed coordinate map. It is necessary because [the global product obstruction](global-product-schur-obstruction.md) prevents extending the actual-global product comparison to a whole high-potential cone.

Write the resulting finite squared partition as

$$
\chi_0^2+\sum_{j\in\mathcal J}\chi_j^2
+\sum_{a\in\mathcal A}\chi_a^2=1.
\tag{9}
$$

Here $\chi_0$ has bounded physical configuration support, $\mathcal J$ is the channel family, and $\mathcal A$ is the coercive family. The channel supports have the preceding slow and fast margins. All multiplication maps on the actual form space are uniformly bounded as the exterior radius grows. The extra low-potential gates preserve the gradient decomposition and commutator estimates because their bounded derivatives lie in a coercive band.

## Exterior Schur remainder from annular blocks

The local comparison may first be proved on dyadic slow annuli. Extend it to the exterior base before constructing the cutoff parametrix. This step is performed on the local differential blocks, not by localizing the nonlocal Schur remainder.

Let $\zeta_m(r)$ be a smooth dyadic squared partition of the exterior center radius. It commutes with $J$, $P$ and $Q$. On every annulus write the actual differential form blocks as

$$
E=J^*q_{i\theta}J-K_{\mathcal P,\theta},
\qquad
M=Q^*q_{i\theta}J,
\qquad
N=J^*q_{i\theta}Q.
\tag{10}
$$

Their annular energy-space norms are $O((2^mR)^{-\beta})$. The actual form and the model form are local second-order differential forms with bounded principal coefficients. Their bilinear IMS identities give the sum of these annular pairings plus a remainder bounded by

$$
C\sum_m\|d\zeta_m\|_\infty^2\|u\|\|v\|
\le CR^{-2}\|u\|\|v\|.
\tag{11}
$$

For a mixed pairing the IMS multiplier need not preserve the vacuum line, but its absolute bound (11) suffices. The localized positive reference energies have a uniformly bounded sum. Cauchy--Schwarz in $m$ therefore gives exterior form bounds

$$
\|E\|+\|M\|+\|N\|\le CR^{-\beta'},
\qquad \beta'=\min(\beta,2)>0.
\tag{12}
$$

Use the single actual complementary inverse on this exterior Dirichlet tube, whose coercivity was proved directly. Now define

$$
V_{\mathcal P,R}(z)=E-N\mathcal R_Q(z)M,
\qquad
\|V_{\mathcal P,R}(z)\|\le C_zR^{-\beta'}.
\tag{13}
$$

No dyadic cutoff has been commuted through $\mathcal R_Q$ or through (13). The full children remain unexhausted throughout.

## Slow cutoff extension

Fix one channel and suppress its label. Let $\mathcal W_D$ be the slow coefficient form domain with Dirichlet boundary in its padded base $D=\mathcal D_{\mathcal P,R}$. It is the closure of the compact coefficient core in the restriction of the full undeformed child-plus-center form norm. Extension by zero gives a bounded embedding into $\mathcal W=\mathcal W_{\mathcal P}$.

Let $\alpha$ be the slow cutoff constructed above, and denote multiplication and restriction by

$$
A_\alpha:\mathcal W\longrightarrow\mathcal W_D,
\qquad A_\alpha f=\alpha f.
\tag{14}
$$

This map is bounded uniformly in $R$. Its derivative is $O(r^{-1})$ for shape and ratio cutoffs and bounded on the slow potential transition. The averaged child charge product rule bounds multiplication by such a scalar cutoff on the cancelling child form; no unweighted child kinetic bound is required. Its dual $A_\alpha^*$ extends local antidual data to the full coefficient antidual.

Extend the actual local Schur remainder only by this pair of multiplications:

$$
\widehat V=A_\alpha^*V_{\mathcal P,R}(z)A_\alpha:
\mathcal W\to\mathcal W^*.
\tag{15}
$$

Its norm is $O(R^{-\beta'})$. By hypothesis (3), for large $R$ the full operator

$$
\widehat B(z)
=\bigl(K_{\mathcal P,\theta}-z+\widehat V\bigr)^{-1}:
\mathcal W^*\to\mathcal W
\tag{16}
$$

exists by a Neumann series and has norm at most twice the full-model inverse norm. This is a full-space inversion of a bounded form perturbation. It is not an inversion of $K-z$ on $D$.

## Exact local reconstruction

Let $h$ be a local form-antidual source on the actual channel tube. Its fixed-projection components are

$$
h_P(f)=h(Jf),\qquad h_Q(w)=h(w).
$$

With the actual local blocks (10), set

$$
\begin{aligned}
\widehat h&=h_P-N\mathcal R_Q(z)h_Q,\\
f&=\widehat B(z)A_\alpha^*\widehat h,
\qquad f_D=A_\alpha f,\\
w&=\mathcal R_Q(z)\bigl(h_Q-Mf_D\bigr),\\
\mathcal L(z)h&=Jf_D+w.
\end{aligned}
\tag{17}
$$

Every composition is between the displayed form spaces and their antiduals. The bounds on $J,J^*,M,N,\mathcal R_Q,\widehat B,A_\alpha$ imply

$$
\|\mathcal L(z)h\|_{\mathcal V_D}\le C_z\|h\|_{\mathcal V_D^*},
\tag{18}
$$

uniformly in the large exterior radius. Here $\mathcal V_D$ is the actual local physical Dirichlet form domain, identified with its reference graph. Zero extension embeds it boundedly into the global physical form domain.

The complementary equation is exact on all of $\mathcal V_Q$. The retained equation is exact against every $v\in\mathcal W_D$ supported in the open plateau where $\alpha=1$. Indeed, test the full equation in (16) against the zero extension of $v$. Since $A_\alpha v=v$,

$$
(K_{\mathcal P,\theta}-z)[v,f]
+V_{\mathcal P,R}(z)[v,f_D]
=\widehat h(v).
\tag{19}
$$

The model form is differential and local. Because $\alpha=1$ on a neighborhood of the support of $v$, its first term equals $(K_{\mathcal P,\theta}-z)[v,f_D]$. Thus (19) is precisely the local Schur equation tested against $v$. The nonlocal term in (19) has not been commuted with any multiplier.

If a physical test vector is supported where the final channel cutoff $\chi$ is supported, its retained coefficient $J^*v$ has slow support in this plateau. Its $Q$ component has the same slow support and belongs to the actual local domain. Combining its retained and complementary tests therefore gives

$$
T_\theta(z)[v,\mathcal L(z)h]=h(v)
\quad\text{for every physical }v\text{ supported in the final cutoff region.}
\tag{20}
$$

This argument does not require $\chi$ to commute with $P$. The final physical cutoff can depend on the fast coordinate or the full potential. Only its slow support projection must lie in the plateau of $\alpha$.

## Coercive and interior reconstruction

On a coercive piece choose a larger invariant open domain with $\rho>cR$ and $V_N\ge c'\rho^2$. The actual real form satisfies

$$
q_0=T+V_N+V_F,\qquad \|V_F\|\le C\rho.
$$

For large $R$, the quartic absorbs this linear term. The actual anchored complex form estimate then gives, for $z$ in the fixed parameter set,

$$
\operatorname{Re}\bigl(q_{i\theta}[u]-z\|u\|^2\bigr)
\ge c\bigl(T[u]+V_N[u]+\|u\|^2\bigr)
\tag{21}
$$

on that Dirichlet domain. Lax--Milgram supplies a bounded actual local form inverse. Its equation is exact everywhere in the larger domain. No channel model or vacuum projection is used on this piece.

For the compact interior choose a larger bounded invariant configuration domain containing $\operatorname{supp}\chi_0$. Let $c>0$ be sufficiently large that $T_\theta(-c)$ is coercive globally, and use the actual interior Dirichlet inverse of $q_{i\theta}+c$. Its local equation for $q_{i\theta}-z$ has the extra term

$$
-(z+c)u_0.
\tag{22}
$$

This contributes a compact global form error after the bounded-support cutoffs. On bounded full configuration sets the actual form norm controls local $H^1$, and Rellich makes the localized embedding into $L^2$ compact. The finite physical Clifford fiber and gauge-invariant restriction preserve that compactness. No arbitrary independent infinite-dimensional spectator is appended in this compactness step.

## Right form regularizer

For each final cutoff, restrict the source $\chi_jh$ to its local domain, apply its reconstruction map, extend the resulting form vector by zero, and multiply the output by the same $\chi_j$. More formally, let $\iota_j:\mathcal V_j\to\mathcal V$ be zero extension, put $B_j=\chi_j\iota_j$, and let $\mathcal L_j$ denote the channel, coercive, or interior reconstruction just defined. Sum all final pieces:

$$
\mathcal G_R^{\rm raw}(z)
=\sum_jB_j\mathcal L_j(z)B_j^*:
\mathcal V^*\to\mathcal V.
\tag{23}
$$

All local maps have bounds uniform in large $R$, so $\|\mathcal G_R^{\rm raw}\|\le C_z$. To compute its error, test against a global $v\in\mathcal V$. The local equation (20), or its coercive/interior version, applies to $\chi_jv$. The squared partition (9) supplies the identity term. The remaining terms are the actual differential commutators with $\chi_j$ and the compact interior mass term (22).

For a real invariant multiplier, the exact weak commutator is

$$
c_\chi[v,u]
=q_{i\theta}[v,\chi u]-q_{i\theta}[\chi v,u]
=\frac12\int\bigl[
(\nabla\bar v)^TA_\theta(d\chi)u
-\bar v(d\chi)^TA_\theta\nabla u
\bigr]dX.
\tag{24}
$$

The potential commutes with $\chi$, and the half-density cross terms cancel by symmetry of the inverse metric. The physical weighted gradient and coercive-collar estimates give

$$
\|c_\chi^{\rm exterior}\|_{\mathcal V\to\mathcal V^*}
\le CR^{-1/2}.
\tag{25}
$$

The bounded-gradient coercive part is $O(R^{-1})$. Local outputs may be zero-extended to $\mathcal V$, so these same estimates apply after reconstruction.

A bounded-interface commutator is compact $\mathcal V\to\mathcal V^*$. In its first term the undifferentiated input factors through the compact local $L^2$ embedding; in its second term the undifferentiated test factor gives the compact adjoint embedding. This is a first-order commutator argument. Compact support alone would not make an arbitrary two-derivative principal-form perturbation compact.

Consequently

$$
\boxed{
T_\theta(z)\mathcal G_R^{\rm raw}(z)
=I_{\mathcal V^*}+S_R(z)+C_R(z),
\qquad
\|S_R(z)\|\le C_zR^{-1/2},
\qquad C_R(z)\text{ compact}.
}
\tag{26}
$$

The small Schur remainder has already been absorbed by the full-model Neumann inverse (16), rather than left as an unproved local error. Choose $R$ so that $\|S_R\|<1$ and put

$$
G_R(z)=\mathcal G_R^{\rm raw}(z)(I+S_R(z))^{-1}.
\tag{27}
$$

Then $T_\theta(z)G_R(z)-I$ is compact on $\mathcal V^*$. This is an actual right regularizer of the global physical form.

## Left form regularizer

The actual adjoint identity gives

$$
T_\theta(z)^\dagger=T_{-\theta}(\bar z),
\qquad
(K_{\mathcal P,\theta}-z)^\dagger
=K_{\mathcal P,-\theta}-\bar z.
\tag{28}
$$

The adjoint of the assumed full-model inverse supplies hypothesis (3) at $(-\theta,\bar z)$. The same construction therefore gives an absorbed right form regularizer $G_-(\bar z)$ there. Taking its form adjoint produces

$$
G_L(z)=G_-(\bar z)^\dagger,
\qquad
G_L(z)T_\theta(z)-I_{\mathcal V}\text{ compact}.
\tag{29}
$$

A single two-sided form regularizer is

$$
G(z)=G_L(z)+G_R(z)-G_L(z)T_\theta(z)G_R(z).
\tag{30}
$$

Both $T_\theta(z)G(z)-I_{\mathcal V^*}$ and $G(z)T_\theta(z)-I_{\mathcal V}$ are compact. Thus the form map is Fredholm. A right regularizer alone would not establish this conclusion for a general nonselfadjoint operator.

## Operator-domain regularizer

The form regularizer $G:\mathcal V^*\to\mathcal V$ need not send a Hilbert-space source to $D(H_\theta)$. Its residual is only known in $\mathcal V^*$. An explicit extra step avoids that domain gap.

Let $i:\mathcal V\hookrightarrow\mathscr H$ and $j=i^*:\mathscr H\hookrightarrow\mathcal V^*$, put $T_0=T_\theta(-c)$ with the coercive $c$ above, and set

$$
\lambda=z+c,
\qquad
R_0=(H_\theta+c)^{-1}:\mathscr H\to D(H_\theta)_{\rm graph}.
$$

Define the bounded operator-domain map

$$
\boxed{
\mathcal B(z)=R_0\bigl(I_{\mathscr H}+\lambda\,iG(z)j\bigr):
\mathscr H\longrightarrow D(H_\theta)_{\rm graph}.
}
\tag{31}
$$

Let $e:D(H_\theta)_{\rm graph}\hookrightarrow\mathcal V$ be the bounded inclusion. The exact identities are

$$
\begin{aligned}
(H_\theta-z)\mathcal B(z)-I_{\mathscr H}
&=\lambda\,iT_0^{-1}
\bigl(T_\theta(z)G(z)-I_{\mathcal V^*}\bigr)j,\\
\mathcal B(z)(H_\theta-z)-I_{D(H_\theta)}
&=\lambda R_0i
\bigl(G(z)T_\theta(z)-I_{\mathcal V}\bigr)e.
\end{aligned}
\tag{32}
$$

The first error is compact on $\mathscr H$, and the second is compact on the operator graph domain. The inclusion $e$ is bounded because

$$
eu=T_0^{-1}j(H_\theta+c)u.
$$

Thus (31) is an actual two-sided regularizer for (4), not merely a formal weak solution map.

For completeness, index equality also follows from a literal bounded $I-AB/I-BA$ equivalence. Put $K=T_0^{-1}j:\mathscr H\to\mathcal V$. Then

$$
T_0^{-1}T_\theta(z)=I_{\mathcal V}-\lambda Ki,
\qquad
(H_\theta-z)(H_\theta+c)^{-1}
=I_{\mathscr H}-\lambda iK.
\tag{33}
$$

For $a=\lambda K$, $b=i$ and

$$
U=\begin{pmatrix}I&-a\\0&I\end{pmatrix},
\quad L=\begin{pmatrix}I&0\\-b&I\end{pmatrix},
\quad M=\begin{pmatrix}I&a\\b&I\end{pmatrix},
$$

one has $UML=\operatorname{diag}(I-ab,I)$ and $LMU=\operatorname{diag}(I,I-ba)$. The bounded triangular operators $U,L$ are invertible, so the two diagonal operators are stably equivalent. The form and physical operator Fredholm indices in (1) and (4) are equal. No compactness of the global embedding $\mathcal V\hookrightarrow\mathscr H$ is used.

## Parameter scope

On a compact set where the full model inverses in (3) are uniformly bounded, the exterior radius and all cutoffs can be chosen once. The complementary inverse, extended Schur remainder and full-model Neumann inverse are then holomorphic in $z$, with locally uniform bounds. The right construction and its compact errors have this same local holomorphy.

The result proves Fredholmness outside the selected full channel spectra, conditional on the unrestricted energy-antidual inverses. It does not identify the spectrum of a Dirichlet cone, commute a nonlocal Schur remainder through a cutoff, or extend the actual-global product comparison into a high-potential channel region. Coercive pieces are inverted using the actual form itself.

If the resulting Fredholm region is connected to a point where the actual operator is invertible, its index is zero there and analytic Fredholm theory gives meromorphic inversion on that component. Establishing that connectivity or the opposite channel inclusion is separate from this cutoff construction.
