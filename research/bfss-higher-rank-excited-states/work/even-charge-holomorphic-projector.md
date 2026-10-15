# Even-charge holomorphic projector

Date: 2026-10-16. Batch: 045. Status: a finite ordinary-envelope gap gives an exact bounded holomorphic continuation of the physical superspin projector, including its common-form-domain action. This is a forward deduction from the established charge family and high-angular core, awaiting independent review. The unit [ENTRY](../ENTRY.md) was reread in full. No global nonself-adjoint inverse square root is assumed.

## Result

Let $H(s)$ be the actual SU(3) balanced distortion, with its sixteen closed charges $Q_\alpha(s)$ from [holomorphic physical supercharge](holomorphic-physical-supercharge.md). Their common domain is $\mathcal Q=D(H(0)^{1/2})$, their squares are the same associated operator, and

$$
Q_\alpha(s)^2=H(s),\qquad
\{Q_\alpha(s),Q_\beta(s)\}=2\delta_{\alpha\beta}H(s)
\quad\hbox{on }D(H(s)).
\tag{1}
$$

Fix a superspin $\kappa$, put $F=44\oplus84\oplus128$, and let $S_\kappa$ be the finite set of ordinary Spin(9) types in $F\otimes V_\kappa$. Write $\Pi_S$ for the corresponding ordinary isotypic sum on the full physical Hilbert space $\mathcal H$. Suppose

$$
H(0)|_{\Pi_S\mathcal H}\ge g_S I,\qquad g_S>0.
\tag{2}
$$

For sufficiently small complex $s$, there is an exact projector $P_\kappa(s)$, holomorphic in both $\mathcal B(\mathcal H)$ and $\mathcal B(\mathcal Q)$, such that

$$
\begin{gathered}
P_\kappa(s)^2=P_\kappa(s),\qquad
P_\kappa(s)^*=P_\kappa(\bar s),\qquad
P_\kappa(s)=\Pi_SP_\kappa(s)\Pi_S,\\
P_\kappa(s)D(H(s))\subset D(H(s)),\qquad
H(s)P_\kappa(s)=P_\kappa(s)H(s),\\
Q_\alpha(s)P_\kappa(s)=P_\kappa(s)Q_\alpha(s)
\quad\hbox{on }\mathcal Q.
\tag{3}
\end{gathered}
$$

For real $s$, it is the exact unitary transport of the physical positive-energy superspin projector. Its range for complex $s$ is therefore an actual closed reducing block of the full associated Hamiltonian; the projection need not be orthogonal there. The same construction retains either canonical color-conjugation sign.

The gap hypothesis applies to every superspin selected by the [new high-angular compact core](high-angular-compact-core.md). Its source ordinary type is $(10,10,10,0)$, so $\kappa_3\ge8$ and every type in $S_\kappa$ has third row at least six. The existing ordinary threshold theorem and zero-mode singlet theorem give (2). The permitted distortion radius can depend on this fixed finite envelope and its gap; no uniformity over all angular labels is claimed.

## Bounded even pair

The charge construction supplies holomorphy $Q_\alpha(s):\mathcal Q\to\mathcal H$ and uniformly equivalent charge graph norms for small $s$. Choose $L>0$ so that $\pm iL$ are in the resolvent of every charge throughout a small complex disk, and put $a=L^2$. The charge resolvents

$$
R_{\beta,\pm}(s)=(Q_\beta(s)\pm iL)^{-1}
\tag{4}
$$

are holomorphic maps $\mathcal H\to\mathcal Q$. This follows directly by applying a Neumann inverse to $Q_\beta(s)-Q_\beta(0)$ composed with the undeformed resolvent, with the charge graph norm on the target.

Since $Q_\beta(s)^2=H(s)$ with equality of square domains,

$$
\frac12\bigl(R_{\beta,-}(s)+R_{\beta,+}(s)\bigr)
=Q_\beta(s)(H(s)+a)^{-1}.
\tag{5}
$$

Consequently the operators

$$
\boxed{
C_{\alpha\beta}(s)
:={1\over2}Q_\alpha(s)
\bigl(R_{\beta,-}(s)+R_{\beta,+}(s)\bigr)
=Q_\alpha(s)Q_\beta(s)(H(s)+a)^{-1}
}
\tag{6}
$$

are bounded holomorphic families on $\mathcal H$. In particular, (6) does not infer two-charge boundedness from a scalar form estimate, nor does it assume a common operator domain for the Hamiltonians. The first expression is a composition of established bounded maps between fixed spaces.

Each charge commutes with the Hamiltonian resolvent on its charge domain, by the identity $H(s)=Q_\alpha(s)^2$. Hence every $C_{\alpha\beta}(s)$ commutes with $(H(s)+a)^{-1}$. For an ordered even word $I=(\alpha_1,\ldots,\alpha_{2m})$, set

$$
C_I(s)=C_{\alpha_1\alpha_2}(s)\cdots
C_{\alpha_{2m-1}\alpha_{2m}}(s),\qquad C_\varnothing=I.
\tag{7}
$$

It is bounded and holomorphic, and is the bounded extension of

$$
Q_{\alpha_1}(s)\cdots Q_{\alpha_{2m}}(s)(H(s)+a)^{-m}.
\tag{8}
$$

For domain bookkeeping, prove the finite word identity first on $D(H(s)^M)$ with $M$ larger than the number of charge factors. A charge commutes with a Hamiltonian power whenever both sides are defined and maps $D(H(s)^{n+1})$ into $D(H(s)^n)$. Resolvent regularizers $[t(H(s)+t)^{-1}]^M$, $t\to\infty$, provide density in both $\mathcal H$ and $\mathcal Q$; charge-resolvent commutation gives convergence in the latter graph norm. This suffices for every finite word used below.

## Common form domain

The pair operators also preserve $\mathcal Q$. On the preceding regularized domain, (1) gives

$$
[Q_\gamma(s),C_{\alpha\beta}(s)]
=2\bigl(\delta_{\gamma\alpha}Q_\beta(s)
-\delta_{\gamma\beta}Q_\alpha(s)\bigr)
H(s)(H(s)+a)^{-1}.
\tag{9}
$$

The right side maps $\mathcal Q$ boundedly to $\mathcal H$. Indeed $H(s)(H(s)+a)^{-1}=I-a(H(s)+a)^{-1}$ preserves $\mathcal Q$, while the charge resolvent factorization makes $(H(s)+a)^{-1}$ holomorphic $\mathcal H\to\mathcal Q$. Equation (9), boundedness of $C_{\alpha\beta}$ on $\mathcal H$, and closedness of $Q_\gamma(s)$ therefore give

$$
\|C_{\alpha\beta}(s)u\|_{\mathcal Q}
\le C\|u\|_{\mathcal Q}.
\tag{10}
$$

There is norm holomorphy in this stronger operator space as well. With the right side of (9) denoted $K_{\gamma,\alpha\beta}(s)$, the identity

$$
C_{\alpha\beta}(s)|_{\mathcal Q}
=(Q_\gamma(s)+iL)^{-1}
\bigl(C_{\alpha\beta}(s)Q_\gamma(s)
+K_{\gamma,\alpha\beta}(s)+iL C_{\alpha\beta}(s)\bigr)
\tag{11}
$$

expresses it as a product of holomorphic maps $\mathcal Q\to\mathcal H\to\mathcal Q$. Thus every finite product (7) belongs holomorphically to $\mathcal B(\mathcal Q)$ too.

## Finite ordinary gap

The physical rotation action commutes with the actual distortion, so $\Pi_S$ reduces $H(s)$ and preserves the fixed form domain. Let $H_S(s)$ denote its associated restriction. The anchored form estimate and (2) give on $\Pi_S\mathcal Q$

$$
|q_s[u]-q_0[u]|
\le C|s|\bigl(q_0[u]+c_0\|u\|^2\bigr)
\le C|s|(1+c_0/g_S)q_0[u].
\tag{12}
$$

Shrinking the disk makes this less than $q_0[u]/2$. The restricted form is coercive, and its form inverse gives a bounded holomorphic inverse $H_S(s)^{-1}$ on $\Pi_S\mathcal H$. Extend it by zero as

$$
G_S(s)=H_S(s)^{-1}\Pi_S.
\tag{13}
$$

It also maps $\mathcal H$ holomorphically to $\mathcal Q$, since

$$
G_S(s)=(H(s)+a)^{-1}\bigl(\Pi_S+aG_S(s)\bigr).
\tag{14}
$$

Put $J_S(s)=\Pi_S+aG_S(s)$. For the even word $I$ of length $2m$, define

$$
\boxed{D_{I,S}(s)=C_I(s)J_S(s)^m\Pi_S.}
\tag{15}
$$

This is holomorphic in both $\mathcal B(\mathcal H)$ and $\mathcal B(\mathcal Q)$. It agrees with the bounded extension of $Q_I(s)H_S(s)^{-m}\Pi_S$, with $D_{\varnothing,S}=\Pi_S$. In particular, for real $s$, if $c_\alpha(s)$ are the bounded normalized physical charges, then

$$
D_{I,S}(s)=c_{\alpha_1}(s)\cdots c_{\alpha_{2m}}(s)\Pi_S.
\tag{16}
$$

No intermediate ordinary envelope has been enlarged. The globally defined factors $C_{\alpha\beta}$ handle all intermediate charge images, and only the final input factor uses $G_S$. Individual $D_{I,S}$ need not have range inside $\Pi_S\mathcal H$.

For the new core, the gap deduction is qualitative but sufficient. Every ordinary type $\rho$ in $S_\kappa$ has $\rho_3\ge6>4$. The [ordinary exterior threshold](su3-exterior-threshold.md) places the essential spectrum in each such type above a strictly positive threshold. The accepted rotational-singlet conclusion for zero modes excludes a zero eigenvector in these types; see [subthreshold angular finiteness](su3-subthreshold-angular-finiteness.md). If the nonnegative restriction had spectral infimum zero, then zero would be either an eigenvalue or an accumulation point of spectrum below that positive essential threshold. The latter would itself be essential. Both alternatives are excluded. Taking the minimum over the finite set $S_\kappa$ proves (2), without requiring absence of positive subthreshold eigenvalues.

## Exact Haar projection

Let $U(g)$ be physical Spin(9) and let $V_c(g)$ be the even Clifford implementation used in [superspin route](superspin-route.md). In the fixed finite Clifford algebra, write

$$
V_c(g)^{-1}=\sum_{I\ {\rm even}}v_I(g)c_I,
\qquad |I|\le16.
\tag{17}
$$

The coefficients are fixed continuous functions on the compact group. Define the bounded physical rotation operators

$$
A_I^\kappa
=d_\kappa\int_{\operatorname{Spin}(9)}
\overline{\chi_\kappa(g)}v_I(g)U(g)\,dg.
\tag{18}
$$

These are strong Haar integrals. They are bounded on both $\mathcal H$ and $\mathcal Q$, because physical rotations preserve $q_0$. Defining the integral this way avoids assuming operator-norm continuity of $U(g)$.

Set

$$
\boxed{
P_\kappa(s)=\Pi_S\sum_{I\ {\rm even}}
D_{I,S}(s)A_I^\kappa\Pi_S.
}
\tag{19}
$$

The sum is finite, so (19) is holomorphic on both fixed spaces. For real $s$, equations (16)--(18) identify it with the physical superspin Haar projection, compressed on both sides by $\Pi_S$. The physical factorization $\mathcal H^+\simeq F\otimes\mathcal M$ shows that the entire superspin-$\kappa$ range already lies in this ordinary envelope. Thus the compression does nothing:

$$
P_\kappa(s)=U_sP_\kappa(0)U_s^{-1}\qquad(s\in\mathbb R),
\tag{20}
$$

where $U_s$ is the actual unitary coordinate pullback. Equality (20) is used only on the real axis; an unbounded complex coordinate pullback is never applied.

The bounded identities $P_\kappa^2=P_\kappa$ and

$$
[P_\kappa(s),(H(s)+a)^{-1}]=0
\tag{21}
$$

extend from real $s$ by holomorphic uniqueness. Equation (21) gives the operator-domain and reducing claims in (3). The charge commutator is a holomorphic map $\mathcal Q\to\mathcal H$, so its real-axis vanishing also extends and gives the last line of (3). Reflection of the real orthogonal projector gives $P_\kappa(s)^*=P_\kappa(\bar s)$. Hence the adjoint projection preserves $\mathcal Q$ as well.

Canonical color conjugation commutes with all factors. Multiplying (19) by its fixed sign projector gives $P_{\kappa,\chi}(s)$ with every stated property.

## Actual form restriction

The construction gives more than a formal energy-shell representation. Because $P_\kappa(s)$ commutes with the associated operator resolvent and preserves the common form domain, it also reduces the form in the dual sense:

$$
q_s[P_\kappa(\bar s)u,v]
=q_s[u,P_\kappa(s)v],\qquad u,v\in\mathcal Q.
\tag{22}
$$

One may obtain (22) from the real-axis identity and holomorphic continuation, or first on the operator domain using (21) and then by form density. Let $T_s(z):\mathcal Q\to\mathcal Q^*$ be the full form map, and define the extension $\widetilde P_\kappa(s)$ on the antidual by
$\langle u,\widetilde P_\kappa(s)f\rangle=\langle P_\kappa(s)^*u,f\rangle$. Then

$$
T_s(z)P_\kappa(s)=\widetilde P_\kappa(s)T_s(z).
\tag{23}
$$

Thus an actual form singular sequence can be projected with a controlled residual whenever its projected norm remains bounded below. The norm condition is a separate asymptotic channel transfer statement; it is not supplied by the mere existence of (19).

For a fixed-space realization, let $P_0=P_\kappa(0)$ and set

$$
K(s)=P_\kappa(s)P_0+(I-P_\kappa(s))(I-P_0).
\tag{24}
$$

It is near the identity and invertible on both $\mathcal H$ and $\mathcal Q$ after shrinking the parameter disk. Since $K(s)P_0=P_\kappa(s)K(s)$, it identifies the moving closed block with the fixed space $P_0\mathcal H$ and its form domain $P_0\mathcal Q$. The associated Hamiltonian restriction has the original full-operator domain intersected with the range of the actual bounded projection.

## Why the gap matters

The common-domain analytic charge assumptions alone do not guarantee bounded global even normalization through zero. Here is an explicit abstract example. Let $\gamma_\alpha$ be Hermitian $256$-dimensional Clifford matrices, let $A=i\gamma_1\gamma_2$, and on $\bigoplus_{n\ge1}\mathbb C^{256}$ set

$$
H=\bigoplus_{n\ge1}e^{-n^2}I,
\qquad
Q_\alpha(s)|_n
=e^{-n^2/2}e^{isnA}\gamma_\alpha e^{-isnA}.
\tag{25}
$$

These are bounded entire charge families with common domain, $Q_\alpha(s)^*=Q_\alpha(\bar s)$, exact algebra (1), and the local anchored estimate

$$
\|Q_\alpha(s)-Q_\alpha(0)\|
\le |s|\sup_{n\ge1}2n\exp(-n^2/2+2n\delta)
\qquad(|s|\le\delta).
\tag{26}
$$

But $A^2=I$ and $\{A,\gamma_1\gamma_3\}=0$ give on the finite-support core

$$
\left\|Q_1(s)Q_3(s)H^{-1}|_n\right\|
=\left\|e^{2isnA}\gamma_1\gamma_3\right\|
=e^{2n|\operatorname{Im}s|}.
\tag{27}
$$

Thus this even normalized product is unbounded for every nonreal $s$. This example concerns the analytic charge hypotheses alone; it does not assert covariance under a fixed physical Spin(9) action. It explains why the finite positive-gap input in (2) is a substantive part of the BFSS argument. The new high-angular core supplies that input without claiming a global normalized Clifford action on all low-energy distorted states.

## Compact modification fixing the core

The construction also applies to an actual distortion $\widehat\Phi_s$ that is the identity on a prescribed compact core region and agrees with the established balanced map outside a larger compact region. The radii may depend on the semiclassical parameter. Assume the interpolation remains gauge- and Spin(9)-equivariant, holomorphic in $s$, and uniformly near the identity in differential norm on one fixed parameter disk. The full physical inverse gap for the modified operator can be established on that disk even when direct coercivity on the finite envelope would require a smaller radius.

First construct its full physical charge family. On a fixed compact region, the negative fermion multiplier is bounded, so localization gives

$$
\|\nabla(\eta_Ru)\|^2+\|V_4^{1/2}\eta_Ru\|^2
\le Cq_0[u]+C_R\|u\|^2.
\tag{28}
$$

The near-identity differential controls the changed derivative coefficients by $C|s|$, with the relative constant independent of the compact radius. The remaining changed polynomial and density coefficients have bounds depending on that radius. Combining (28) with the already established exterior charge estimate gives

$$
\|(\widehat Q_\alpha(s)-Q_\alpha(0))u\|
\le C|s|\|Q_\alpha(0)u\|+C_R|s|\|u\|.
\tag{29}
$$

Thus the relative charge coefficient can be made small on a parameter disk independent of $R$, even though the additive bound grows. The same common-domain, adjoint, and square argument as in the charge note gives $\widehat Q_\alpha(s)^2=\widehat H(s)$ with the actual associated domain. The auxiliary charge resolvent points $\pm iL_R$ can depend on $R$. A corresponding localized form estimate has uniform small relative coefficient and an $R$-dependent scalar shift.

Choose the disk so the original balanced operator satisfies

$$
\operatorname{Re}q_s[u]\ge {g_S\over2}\|u\|^2
\quad(u\in\Pi_S\mathcal Q).
\tag{30}
$$

For fixed $R$ and $s$, the two actual Hamiltonians differ only in compactly supported smooth coefficients. Their resolvent difference is compact. This last conclusion needs a local regularity argument: compact support of a second-order form coefficient alone does not make its map $\mathcal Q\to\mathcal Q^*$ compact. The actual elliptic operator equations give local $H^2$ bounds for both Hamiltonian resolvents and their adjoints. Therefore $\eta_R\nabla(H(s)+c)^{-1}$ and $\eta_R\nabla(\widehat H(s)^*+c)^{-1}$ are compact from $\mathcal H$ to $L^2$, by local $H^2\to H^1$ compactness. Sandwiching the compactly supported metric-form difference between these maps proves compactness; the lower-order terms are easier. Gauge invariance causes no loss of ambient elliptic regularity, since averaging arbitrary test vectors gives the full weak equation for a physical vector.

It follows that

$$
\widehat H_S(s)-z\text{ is Fredholm of index zero for }
\operatorname{Re}z<g_S/2.
\tag{31}
$$

An $R$-dependent sufficiently negative real $z$ is in its resolvent by the shifted sectorial estimate. The analytic Fredholm alternative consequently gives a meromorphic inverse throughout this connected half-plane.

Use now the exact Gaussian resolvent identity of the actual coordinate distortion. For physical analytic Gaussian test vectors $f,g$ projected by $\Pi_S$, it has the form

$$
\left\langle \widehat U_{\bar s}f,
(\widehat H_S(s)-z)^{-1}\widehat U_sg\right\rangle
=\langle f,(H_S(0)-z)^{-1}g\rangle.
\tag{32}
$$

It holds first in a sufficiently negative common resolvent region by real-parameter unitary conjugacy and parameter holomorphy. The near-identity Gaussian-totality argument in [real distorted pole](su2-real-distorted-pole.md#complex-gaussian-totality) applies to the modified map as well. Because the map commutes with $\Pi_S$, both projected Gaussian families are total in $\Pi_S\mathcal H$. At fixed complex $s$, continue (32) meromorphically in $z$ through the half-plane in (31). The right side is holomorphic there by (2). Every Laurent coefficient of a possible left-side operator pole therefore pairs to zero against two total families and must vanish. Hence

$$
\boxed{0\in\rho(\widehat H_S(s))}
\tag{33}
$$

on the same parameter disk, although its inverse norm need not be uniform in $R$. Apply the preceding rational construction with hats and the auxiliary $a=L_R^2$. This yields the actual bounded holomorphic superspin projector for the compact-modified distortion.

Finally let $J$ be a finite compact smooth physical frame in the exact superspin-$\kappa$ space, with its support strictly inside the identity region. Its Hamiltonian image has the same support. For real $s$, unitary transport gives $\widehat P_\kappa(s)J=J$; holomorphy extends the identity, and conjugate reflection gives $\widehat P_\kappa(s)^*J=J$. Thus

$$
\widehat P_\kappa(s)JJ^*=JJ^*\widehat P_\kappa(s)=JJ^*,
\qquad
\widehat H(s)J=H(0)J.
\tag{34}
$$

The compact Hamiltonian coupling $(I-JJ^*)H(0)J$ also lies in the exact distorted block and is fixed by both $\widehat P_\kappa(s)$ and its adjoint. This conclusion uses the identity-region margin and exact real-axis transport; it does not assert that arbitrary compact vectors are fixed by a nonlocal superspin projection.

## Scope

The note closes the bounded holomorphic projector and actual reducing-domain issue for each fixed superspin selected from the new $(10,10,10,0)$ core, including compact modifications of the distortion fixing the core. It does not by itself identify the essential spectrum of that restriction or prove that a particular complex channel sequence has nonzero exact projected norm. Those require the separate channel transfer and the already constructed full distortion. No finite compact core is made invariant under the physical charges, and no eigenvalue or resonance is produced here.
