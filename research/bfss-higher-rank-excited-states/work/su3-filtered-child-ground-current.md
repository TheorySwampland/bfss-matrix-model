# SU(3) filtered child-ground current

Date: 2026-10-22. Batch: 076. Status: a local second-current estimate for a fixed filtered geometric conjugate after lifting the actual SU(2) ground correction through the original proper rows. The estimate retains the differential kernel caused by nonmatching center velocities. It is a form estimate between fixed physical energy factors, not a claim that the lifted correction is norm \(C^2\) for the unfiltered geometric group. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Fixed lift and statement

Write \(H=H_3\), \(Q=Q_{3,\alpha}\), \(\rho=\langle X_3\rangle\), \(\Pi=\Pi_0(H)\), and \(P=1-\Pi\). Keep the actual complete geometric generator \(G=G_3\). Use the original finite proper extraction rows
\[
L_a=J_a^*\tau_a
\]
of [homogeneous extraction](fixed-rank-homogeneous-extraction.md), with their physical scalar cuts, compact fast profiles, density and frame transitions.

In row \(a\), let \(K_{2,a}=P_2G_2P_2-G_2\) be the actual child correction, transported by that row's physical child frame. The [ground-smooth correction](su2-ground-smooth-geometric-correction.md) supplies this same fixed operator, including its complete finite ground space. Define

$$
D=\sum_{a\ {\rm proper}}L_a^*K_{2,a}L_a,\qquad
W=G+D,\qquad W^0=PWP.
\tag{1}
$$

The sum is the full original row sum. In particular it is not a diagonal approximation to products of that sum.

Choose real \(F,\chi\in C_c^\infty(\mathbb R)\), with \(F=1\) on a neighborhood of \([0,\delta_0]\) and \(\operatorname{supp}\chi\cap[0,\infty)\) compactly contained in that plateau. Set

$$
A=\overline{F(H)W^0F(H)} .
\tag{2}
$$

The boundedness of \(D\), the actual \(G\Pi\) bound, and the existing filtered geometric realization make (2) self-adjoint on the domain of the original \(\overline{F(H)GF(H)}\). It annihilates the parent ground space. No Hamiltonian or source penalty is changed.

The result is

$$
\boxed{
\begin{aligned}
|i[H,A][u,v]|
&\le C\|H^{1/2}u\|\,\|H^{1/2}v\|,\\
\left|i[i[H,A],A][\chi(H)u,\chi(H)v]\right|
&\le C_{F,\chi}\|H^{1/2}u\|\,\|H^{1/2}v\|,
\end{aligned}
\qquad u,v\in PD(H^{1/2}).
}
\tag{3}
$$

The commutators are first computed on the physical smooth core and then extended in the indicated form placements. The group of \(A\) is locally bounded on the homogeneous energy space. The localized first current has a locally Lipschitz orbit in that form norm. This is the local relative \(C^2\) input; no third relative current is asserted.

## Child column and original cutoff

Let \(\Phi_2\) be an orthonormal basis of the complete child ground space. The child correction is a finite sum of kernels formed from

$$
\Phi_2,\quad G_2\Phi_2,\qquad
K_2=-G_2\Phi_2\Phi_2^*
-\Phi_2(G_2\Phi_2)^*
+\Phi_2(\Phi_2^*G_2\Phi_2)\Phi_2^* .
\tag{4}
$$

The first two columns in (4), and their charge images, have every moment below \(5/2\). One geometric derivative introduces \(G_2^2\Phi_2\), whose Hilbert moments are below \(3/2\), while its charge image still has every moment below \(5/2\). These are the distinct placements proved by the exact identity
\[
Q_2G_2^2\Phi_2
=2[Q_2,G_2]G_2\Phi_2-[[Q_2,G_2],G_2]\Phi_2.
\]
Only one geometric derivative of the lifted \(K_2\) occurs in the second Hamiltonian current.

On a deep proper face the original same-face rows have one common intrinsic fast section, up to the actual unitary frame transition. The child \(K_2\) is covariant under that transition. Their scalar squared partition is one. Its leading sum therefore inserts the same complete child \(G_2+K_2=G_2^0\).

When a scalar row depends on the child-to-center ratio, its nonconstant part is supported where \(\rho_2\asymp r\). A factor of the child column on that support has norm \(O(r^{-s})\) for every allowed moment \(s\). Before taking norms, the same-face identity is

$$
\sum_a\theta_aK_2\theta_a-K_2
=-\frac12\sum_a[\theta_a,[\theta_a,K_2]],
\qquad \sum_a\theta_a^2=1.
\tag{5}
$$

The original columns permit two cutoff differences in (5), since they have moments greater than two. After one geometric derivative, a term containing \(G_2^2\Phi_2\) still permits one inverse exterior power in Hilbert space; whenever a child charge lands on that column it again permits two. A child Hamiltonian acting on a column is retained as a charge form. An operator-domain claim \(H_2K_2\in\mathcal B(L^2)\) is neither needed nor made.

The physical cut after \(J_a\) need not be a fiber scalar. Its difference from its restriction to the actual block base vanishes in the external normal variable. The established physical-cut and section estimates retain this difference as a fast-bra error; derivatives of the fixed fast profile lie on the coercive collar. Thus (5) is used only for the common scalar principal, while every actual cut discrepancy remains in the errors below.

Distinct proper child faces can overlap only in the comparable regular region. The corresponding child ground column then has \(\rho_2\asymp r\). Products of distinct rows retain both tail factors. All same-face frame cross terms and all different-face products from \([[H,D],D]\) are kept; the finite sum in (1) is not replaced by separate pairwise inverses.

## Annular norm

For \(r\asymp R\), let \(\eta_R\) denote a fixed padded physical annulus and put

$$
a_R(u)=\|\eta_RQu\|+R^{-1}\|\eta_Ru\|.
\tag{6}
$$

The original pre-Hardy extraction bounds give, for every actual row,

$$
\|Sf\|+\|Qg\|+R^{1/2}\|g\|\le C a_R(u),
\qquad \tau u=Jf+g,\quad S^2=H_2+T_x.
\tag{7}
$$

The original scalar cutoff sources, including their bounded-gradient coercive collars, are included in (7). In particular retained center derivatives are controlled by \(Sf\), and an undifferentiated retained coefficient costs at most \(R a_R(u)\).

For the physical differential errors one may also use

$$
\|\nabla u\|_{\operatorname{supp}\eta_R}
\le C R^{3/2}a_{R,+}(u).
\tag{8}
$$

Here and below the subscript \(+\) denotes one further fixed enlargement. Equation (8) follows from the actual kinetic inequality
\(\|\nabla u\|\le C(\|Qu\|+R^{1/2}\|u\|)\).
It is used only after separating the retained extraction terms in (7).

Let \(u_F=F(H)Pu\). Use the actual weighted derivative theorem in [physical filtered third-order form](physical-filtered-third-order-form.md), equations (4), (11)–(13), and put

$$
\begin{aligned}
b_R(u)={}&a_R(u_F)
+R^{-3/2}\|\nabla(\eta_Ru_F)\|\\
&+R^{-2}\|\nabla^2(\eta_Ru_F)\|.
\end{aligned}
\tag{9}
$$

The cited theorem proves these placements for the actual physical filtered vector, including their domains and the annular cutoff derivatives. In particular the local first and second derivatives cost \(R^{3/2}b_{R,+}(u)\) and \(R^2b_{R,+}(u)\), respectively. Its proof retains the exact positive bosonic identity and the linear Yukawa loss.

Ground-shift Hardy, the bounded overlap, and the fixed spectral support imply

$$
\sum_R b_R(u)^2\le C_F\|H^{1/2}u\|^2.
\tag{10}
$$

Equivalently,
\[
\|\rho^{-3/2}\nabla F(H)Pu\|
+\|\rho^{-2}\nabla^2F(H)Pu\|
\le C_F\|H^{1/2}u\|.
\]
No ordinary unweighted kinetic coercivity is being substituted for the supersymmetric graph.

## Literal differential kernel

In a proper coordinate chart, write \(\xi\) for the complete child and external fast variables and let \(K_x(\xi,\xi')\) be one literal kernel of \(D\), including both physical cutoffs. The part of \(G\) differentiating the outer center has coefficient \(v_x(x,\xi)\). Thus

$$
[G,D]_{\rm top}
=\bigl(v_x(x,\xi)-v_x(x,\xi')\bigr)
K_x(\xi,\xi')\cdot p_x .
\tag{11}
$$

This generally prevents an assertion \(D\in C^1(G)\) in Hilbert operator norm. Decay of the coefficient alone does not make the differential term bounded.

The actual outer principal metric is \(a^{ij}(x,\xi)\). The highest outer order in \([[H,D],G]\) is three, with coefficient, up to the fixed commutator sign and symmetrization,

$$
\bigl(a^{ij}(x,\xi)K_x-K_xa^{ij}(x,\xi')\bigr)
\bigl(v_x^k(x,\xi')-v_x^k(x,\xi)\bigr).
\tag{12}
$$

It must be retained before estimating the complete second current.

The actual normal geometry supplies two different gains. The slow-slow metric is the product metric at the block base and its first external-normal variation vanishes: the inverse orbit-slice differential changes that block quadratically in \(Y/r\). Thus its fast-bra difference has order \(r^{-3}\). The actual global/product velocity difference vanishes on the same complete base and is \(O((|Y|+|Y|^2)/r)\); its fast-bra order is at least \(r^{-3/2}\). The finite covariant section moments and their required derivatives are uniform in the complete retained relative cone. Hence

$$
\|\text{coefficient in (12)}\|_{\rm fast\ bra}
\le C r^{-9/2}.
\tag{13}
$$

These are the same actual inverse-differential and aligned-field estimates used in the [geometric bridge](su3-geometric-recursive-generator-bridge.md) and the [unfiltered charge bound](su3-unfiltered-geometric-charge-bound.md). The slow metric estimate concerns its slow-slow block; it does not assert that the complete external fast metric is a small perturbation of a scalar oscillator.

Combining the Hamiltonian principal symbol first is essential. Estimating a differentiated first-order charge coefficient separately would discard the Clifford anticommutator that produces the quadratic slow metric, and would give an inadequate estimate for this term.

After moving one outer derivative to the first slot, (8)–(9) bound the contribution of (12) by

$$
C R^{-9/2}\bigl(R^2b_{R,+}(u)\bigr)
\bigl(R^{3/2}b_{R,+}(v)\bigr)
\le C R^{-1}b_{R,+}(u)b_{R,+}(v).
\tag{14}
$$

Derivatives falling on the coefficient are lower-order terms with the same or better annular bound. Fixed-fast transitions carry the available Gaussian tail, and compact transitions are handled by local ellipticity between the fixed energy factors.

## Remaining second-current term

Expand the actual expression

$$
\begin{aligned}
\operatorname{ad}_{i(G+D)}^2H
={}&\operatorname{ad}_{iG}^2H
+i[i[H,G],D]+i[i[H,D],G]+i[i[H,D],D].
\end{aligned}
\tag{15}
$$

The complete row sum is used in each factor of (15). The following classification gives its form bound; it concerns the displayed expansion, not a replacement Hamiltonian.

On the matching proper principal, the child terms in (15) are exactly the first and second currents of \(H_2\) for \(G_2^0\), while the center current is the free dilation current. The [rank-two relative estimate](su2-ground-smooth-geometric-correction.md), equation (23), bounds this entire child contribution by the complete product charge. On a regular principal the same statement is free. On the full fast complement the actual gap and (7) bound the uncancelled fixed child graph and fast current terms. Thus no child-ground current of order one is left in the proper principal.

Every remaining term comes from a physical cutoff, a section or frame derivative, a nonproduct differential coefficient, or a product of two different row kernels. They have the following placements after the exact charge-form factors are retained.

| Placement | Actual coefficient or column bound | Annular estimate |
| --- | --- | --- |
| One physical or child charge endpoint and an undifferentiated opposite endpoint | At least one inverse exterior power; (4)–(5) retain the stronger charge image when it is needed | \(C a_{R,+}(u)a_{R,+}(v)\) |
| Retained center derivative, including the scalar-cut terms | The unchanged extraction (7); an undifferentiated coefficient has \(R^{-1}\) when needed | \(C a_{R,+}(u)a_{R,+}(v)\) |
| Unmatched outer order zero | At least \(R^{-2}\), after charge-endpoint terms have been removed | \(C b_{R,+}(u)b_{R,+}(v)\) |
| Unmatched outer order one | At least \(R^{-5/2}\), or one \(R^{-3/2}\) changed fast bra paired with a retained derivative from (7) | \(C b_{R,+}(u)b_{R,+}(v)\) |
| Unmatched outer order two | \(R^{-3}\), or the product of a changed fast bra and an original scalar-cut derivative, kept in the extraction placement | \(C b_{R,+}(u)b_{R,+}(v)\) |
| Unmatched outer order three | The exact coefficient (12), bounded by (13) | The stronger bound (14) |

Here is the origin of the coefficient orders, including the cases with a charge endpoint. A slow coefficient of the physical charge agrees with the product coefficient at \(Y=0\), so its changed fast bra is \(O(R^{-3/2})\). Differentiating the original scalar cut contributes \(R^{-1}\); a bounded-gradient fast derivative is instead retained on its coercive collar. Their combination gives the \(R^{-5/2}\) first-order entry. The slow-slow principal metric and its first geometric derivative have the quadratic normal order \(R^{-3}\), giving the second-order entry. The only way to raise that order to three is the nonmatching velocity in (12).

A derivative in a child variable is transferred only to a known child column, or retained as the exact child charge form. The column bounds in (4)–(5) then give at least the one inverse power in the first entry. Derivatives in an external fast variable act on the known section or its actual cutoff; their oscillator cost is already included in the displayed fast-bra orders. No derivative of an unknown fast complement is moved into a child column without its charge-form pairing.

The common scalar principal cancels by (5). A nonconstant shape row or an overlap between distinct proper children puts the relevant child column at \(\rho_2\asymp R\). Its stated moment supplies the remaining inverse power. When a geometric derivative reaches the weaker \(G_2^2\Phi_2\) column, its charge image or its first spatial moment is used according to the first two entries. Products of different rows in the last term of (15) retain both endpoint kernels, so the same placements apply to their full cross sum.

This accounts for all terms of (15): differentiating an order-zero row kernel can either differentiate its known factors or leave an outer derivative; the latter is counted by its explicit outer order. The unbounded child Hamiltonian factor is covered by the first entry, rather than assigned an unjustified Hilbert norm.

Summing the table with (10) proves, between fixed physical energy factors,

$$
\left|
\operatorname{ad}_{iW}^{\,2}H
[F(H)Pu,F(H)Pv]
\right|
\le C_F\|H^{1/2}u\|\,\|H^{1/2}v\|.
\tag{16}
$$

The first-current expansion is the same calculation before its geometric derivative. It uses only (7), the first two rows of the table, and the second-order metric entry, and gives the relative first-current bound.

## Parent ground and fixed energy factor

The parent compression in (1) retains its exact finite-rank correction. The new [unfiltered estimate](su3-unfiltered-geometric-charge-bound.md) gives \(G\Pi\) with a first spatial moment and charge-graph placement. The bounded row lift preserves a fixed parent spatial weight on its support because \(\rho\asymp r\) in both kernel slots and the center is unchanged. The first-current kernel calculation above gives the corresponding charge image. Thus \(W\Pi\) has the same first-moment and charge placements needed for the finite correction \(PWP-W\).

Its first-current form is the compression of the original first current. Its second-current form includes the exact finite term
\[
Hvv^*+vv^*H,\qquad v=PW\Phi,\quad \Phi\mathbb C^m=\ker H.
\]
The first moment of \(v\), its physical charge graph, and parent Hardy bound these terms in the homogeneous energy norm. They are included in (16) after parent compression.

The fixed energy factors in (2) also have to be retained. Their first current is exactly \(F(H)i[H,W^0]F(H)\). In the second current, terms involving the complement of the plateau can be estimated using the exact off-energy identity

$$
(1-F(H)^2)W^0\chi(H)
=\mathcal S^{-1}\!\left((1-F(H)^2)[H,W^0]\chi(H)\right),
\tag{17}
$$

where \(\mathcal S(T)=HT-TH\) on this pair of separated spectral supports. The supports are separated by a fixed positive distance, so the inverse in (17) is bounded in the homogeneous energy form scale. It may be written by the corresponding double spectral integral. Its constant is fixed before shrinking a low-energy interval.

Equation (17) replaces each apparently unbounded off-energy \(W^0\) factor in the expansion by the already bounded relative first current. Together with (16), this proves both estimates in (3). The first estimate gives the homogeneous group bound by Gronwall. Applying the core Duhamel identity to the localized first current, and using the second estimate and the bounded commutators of the fixed \(\chi(H)\), gives its locally Lipschitz orbit.

Consequently, for a fixed relative interval \(I_\lambda=[a\lambda,b\lambda]\) inside the plateau, the first and localized second current satisfy

$$
\boxed{
\|E_{I_\lambda}(H)\operatorname{ad}_{iA}^{\,j}H
E_{I_\lambda}(H)\|
\le C_{a,b,F}\lambda,\qquad j=1,2.
}
\tag{18}
$$

The same fixed conjugate is used for every \(\lambda\). Strict first-current positivity on sufficiently narrow relative intervals follows from the established bounded comparison with the homogeneous conjugate: all additions in (1)–(2) are bounded after the fixed energy factors, and the current of a bounded difference on such an interval is bounded by its width times its norm.

The result supplies a normalized local relative second-current input for the original \(H_3\). Converting it into a particular physical weighted boundary Hölder estimate still uses the corresponding source-domain and resolvent theorem. No conclusion for the unchanged penalty reference \(h_3=H_3+C_3C_3^*\) is obtained by replacing \(H_3\) with \(h_3\) in these formulas.
