# Growing tube profile transfer

Date: 2026-10-16. Batch: 047. Status: the actual compact BFSS transfer has a uniform finite-seminorm remainder on the growing outgoing tube probes. All three probes admit an intertwining error tending to zero for $L=h^{-\alpha}$, $0<\alpha<2/51$. The concrete choice $L=h^{-1/30}$ gives errors $O(h^{1/12})$ for the two bounded probes and $O(h^{1/20})$ for the shell probe. The same estimates hold after the actual fixed finite charge/Haar selection. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the actual [graph FIO and cubic phase](squeezed-quantum-core.md#finite-order-quantum-transfer), the [weighted quartic transfer](weighted-quartic-core-operator.md#finite-profile-transfer), the [full outgoing tube packet](quartic-escape-maximal-domain.md), and the [compact physical detector](quartic-forced-physical-response.md#compact-physical-measurement). The calculation exposes the constants hidden in the fixed-profile remainder; it does not change the normal operator or choose a boundary condition at infinity.

## Result

Put

$$
\epsilon=h^{1/3},\qquad E=\epsilon^{-4},\qquad
T_h=E(P_h-1),\qquad
\mathsf S_m(\psi)=
\sum_{|a|+2|b|\le m}\|y^aD_y^b\psi\|.
\tag{1}
$$

The norms include the inherited finite fiber and compact base normalization. Use finitely many fixed normal frames when writing the monomials. Their transition maps are orthogonal and have bounded coefficients on the compact base, so the resulting seminorms are equivalent. The fixed ordinary representation and full fermion module are retained.

There are common linear maps $J_h$ and $I_h$ on the compact normal domain. The map $J_h$ is the leading squeeze, exact cubic and orbit transport, graph FIO, and fixed physical cutoff. The map $I_h$ additionally contains the first periodic correction. Before negligible cutoff errors,

$$
I_h\psi=J_h\bigl[\psi+\epsilon B(t)\psi\bigr],
\qquad D_tB(t)=-(K_4(t)-K),
\tag{2}
$$

where the notation $J_h$ in the right side includes its action on time-dependent coefficients. The operator $B(t)$ has normal weighted degree at most four. No separate normalization is made for each probe, so these maps remain linear.

The finite-seminorm estimate is

$$
\boxed{
\|T_hI_h\psi-I_hK\psi\|
\le C\bigl[
\epsilon\mathsf S_8(\psi)
+\epsilon^2\mathsf S_9(\psi)
+\epsilon^3\mathsf S_{10}(\psi)
\bigr]+\mathcal E_h(\psi).
}
\tag{3}
$$

Here $C$ is independent of the support radius and of $h$. The term $\mathcal E_h$ consists only of the fixed microlocal and physical cutoff tails. For the growing families below, and every fixed $\alpha<1/3$,

$$
L\le h^{-\alpha}
\quad\Longrightarrow\quad
\mathcal E_h(\psi_L)=O(h^N)
\quad\text{for every prescribed }N,
\tag{4}
$$

with the finitely many seminorms used to prove a chosen $N$ fixed beforehand. The compact graph-FIO error is already included in (3), not hidden in (4).

Let $u$ be the fixed outgoing maximal-domain packet, let $z$ be a fixed nonreal number, and put

$$
g=(K-\overline z)u,\qquad
p_L=\zeta(r/L)u,\qquad
q_L=\zeta(r/L)g,\qquad
j_L=[K,\zeta(r/L)]u.
\tag{5}
$$

Thus $(K-\overline z)p_L=q_L+j_L$. The cutoff $\zeta$ is the fixed smooth radial cutoff used in the detector. All three profiles are compact and satisfy the inherited covariance and half-return conditions. For $1\ll L\le h^{-\alpha}$ and $\epsilon L\le c<1$, (3) gives

$$
\boxed{
\begin{aligned}
\|T_hI_hp_L-I_hKp_L\|
+\|T_hI_hq_L-I_hKq_L\|
&\le C\epsilon L^{15/2}+O(h^N),\\
\|T_hI_hj_L-I_hKj_L\|
&\le C\epsilon L^{17/2}+O(h^N).
\end{aligned}
}
\tag{6}
$$

Consequently $0<\alpha<2/51$ suffices for all three errors to tend to zero. If only the bounded-probe intertwining is needed, its range is $0<\alpha<2/45$. In particular,

$$
\boxed{
L=h^{-1/30}:
\qquad \text{bounded-probe error }O(h^{1/12}),
\quad \text{shell-probe error }O(h^{1/20}).
}
\tag{7}
$$

These are original-energy errors for $T_h$, rather than errors for the normalized Hamiltonian $P_h$.

## Uniform weighted remainder

The accepted fixed graph construction gives, after fixed compact microlocal cutoffs,

$$
P_h\mathcal F_h=\mathcal F_h\widetilde P_h+O_{L^2\to L^2}(h^2),
\qquad
\mathcal F_h^*\mathcal F_h=I+O_{L^2\to L^2}(h^2).
\tag{8}
$$

The estimate is before squeezing. Its constants depend on the fixed compact graph charts and their smooth symbols. A state with growing rescaled support incurs no extra inverse power in (8) as long as its physical support and momentum remain in those charts.

Use the established weights

$$
w(Q)=1,\qquad w(P)=2,\qquad
w(\tau)=w(\eta_{\rm base})=w(h)=3.
\tag{9}
$$

Here $\eta_{\rm base}$ denotes a group momentum, not the fixed imaginary part of $z$. After the exact cubic phase and scalar/fermion orbit transport, the accepted weight-four coefficient is $K_4(t)$. The remaining principal and subprincipal symbols have weighted vanishing order at least five, while the compact $O(h^2)$ symbol remainder remains uniformly bounded.

Only smooth finite-order Taylor expansion is needed. Analyticity of the canonical chart is not assumed. On each fixed chart, weighted Hadamard factorization writes the weight-five remainder as a finite sum of smooth bounded coefficient symbols times minimal monomial generators. These generators have weight five or six:

* Principal generators of weight five include $Q^5$, $Q^3P$, $QP^2$, $Q^2\tau$, and $P\tau$, with group momenta allowed in place of $\tau$.
* The additional minimal weight-six generators are cubic normal momenta and products of two base momenta.
* Subprincipal generators are $hQ^2$ and $hP$ of weight five, and $h\tau,h\eta_{\rm base}$ of weight six.

Multi-index variants and mixed base components are understood. A higher-weight monomial is divisible by one of these generators, with its remaining factors absorbed into the smooth coefficient. This is a finite smooth factorization: take an ordinary Taylor expansion of sufficiently high fixed order and apply the same factorization to its integral remainder.

Place the generator operators on the right. Commuting a normal momentum through a smooth coefficient replaces one weight-two factor by a factor $h$ of weight three; commuting a normal coordinate similarly adds rather than removes weighted order. Base commutators replace weight three by weight-three $h$. Internal $Q,P$ commutators replace total weight three by $h$. Terms with two powers of $h$ are absorbed into the bounded compact $O(h^2)$ operator. Thus reordering does not produce a term below the stated weight. All coefficient operators are uniformly $L^2$ bounded after the fixed cutoffs.

Under the actual squeeze and cubic phase,

$$
Q=\epsilon y,\qquad
hD_Q=\epsilon^2(D_y+\text{a quadratic polynomial in }y).
\tag{10}
$$

Each base or time derivative of the cubic phase can insert a cubic polynomial. A change of bundle connection contributes a normal rotation field $yD_y$, of the same weight three. Smooth matrix transport and fixed finite representation derivatives have bounded coefficients. Consequently a right generator of weight $m$ is bounded by $C\epsilon^m\mathsf S_m(\psi)$ on a time-independent profile. On $B(t)\psi$, time derivatives differentiate only smooth coefficients of $B$ before these same phase and connection rules are applied.

It follows that the scaled remainder, acting on the uncorrected coefficient, satisfies

$$
\|\mathcal R_\epsilon\psi\|
\le C\bigl[
\epsilon\mathsf S_5(\psi)
+\epsilon^2\mathsf S_6(\psi)
+\epsilon^2\|\psi\|
\bigr].
\tag{11}
$$

The last term is the actual $h^2$ compact symbol/FIO error multiplied by $E=\epsilon^{-4}$: $h^2E=\epsilon^2$. It carries no derivative seminorm from the normal squeeze.

## Periodic correction

The normal operator $K_4(t)$ is a polynomial differential operator of order at most two and weighted degree at most four. Solving its finite-period equation gives

$$
\sup_t\mathsf S_m(\partial_t^k B(t)\psi)
\le C_{m,k}\mathsf S_{m+4}(\psi)
\tag{12}
$$

for every fixed $m,k$. The finite period and the inherited half-return inverse are fixed; they introduce no radius-dependent denominator. The full Clifford coefficient remains present.

The scaled model is

$$
\epsilon^{-1}D_t+K_4(t)+\mathcal R_\epsilon.
$$

Applying it to $\psi+\epsilon B\psi$ and subtracting the corrected transfer of $K\psi$ leaves

$$
\epsilon(K_4B-BK)\psi
+\mathcal R_\epsilon\psi
+\epsilon\mathcal R_\epsilon B\psi.
\tag{13}
$$

The first term has weighted degree at most eight. Equations (11)–(12) bound the last term by

$$
C\bigl[
\epsilon^2\mathsf S_9(\psi)
+\epsilon^3\mathsf S_{10}(\psi)
+\epsilon^3\mathsf S_4(\psi)
\bigr].
\tag{14}
$$

Combining (11), (13), and (14), and absorbing the lower seminorms into $\epsilon\mathsf S_8$, proves (3). This retains the product of the two degree-four operators. No unproved cancellation or infinite normal-form series is used.

## Tube seminorm

The exact outgoing construction has

$$
\mathcal T^{-1}u
=e^{i\varphi(r)}r^{-1}v(\log r,\omega,w,c)
\quad\text{outside a fixed lower cutoff},
\qquad \varphi'(r)=\frac{2r^2}{\sqrt{21}}.
\tag{15}
$$

The transverse section has uniformly bounded fixed Schwartz seminorms in $w$, compact $c$ support, and bounded fixed derivatives in $c$, the intrinsic angular variables, and $\log r$. All normal coordinates remain present.

Crucially, the exact forced transport cancellation also gives

$$
\mathcal T^{-1}g
=e^{i\varphi(r)}r^{-1}a(r,\omega,w,c),
\tag{16}
$$

where $a$ obeys the same seminorm bounds. Indeed, after the order-$r$ and order-$r^{1/2}$ terms cancel, every remaining coefficient has order at most zero in the tube scaling. Differentiating a fixed number of times by $r\partial_r$, angular derivatives, or the transverse variables preserves those bounds. Applying a crude degree-four polynomial estimate to $Ku$ would discard this cancellation and lose four unnecessary powers of $L$.

A Cartesian coordinate multiplier costs at most $r$. A Cartesian derivative costs at most $r^2$: the radial phase is the largest contribution; massive normal derivatives cost only $r^{1/2}$, flat derivatives cost order one, and angular derivatives carry inverse powers of $r$. Differentiating the exact Jacobian half-density gives lower powers. The transformed squared radial density is $r^{-2}dr$. Hence, for every fixed integer $m\ge1$,

$$
\boxed{
\begin{aligned}
\mathsf S_0(p_L)+\mathsf S_0(q_L)&\le C,\\
\mathsf S_m(p_L)+\mathsf S_m(q_L)&\le C_m L^{m-1/2}.
\end{aligned}
}
\tag{17}
$$

For example the square of a term of total weighted degree $m$ is bounded by a constant times $\int^{2L}r^{2m-2}\,dr$. Derivatives of the upper cutoff cost $L^{-1}$ and are smaller. The fixed lower cutoff contributes a bounded term. The tube-cutoff transition has arbitrarily rapid transverse decay and satisfies the same estimates.

The radial commutator has a different leading amplitude. On $L<r<2L$,

$$
\mathcal T^{-1}j_L
=e^{i\varphi(r)}r^{-1}
\left[
-\frac{i r^2}{\sqrt{21}L}\zeta'(r/L)v
+O_{\mathscr S}(L^{-2})
\right].
\tag{18}
$$

The error notation includes the required fixed transverse and logarithmic radial seminorms. In particular,

$$
\boxed{\mathsf S_m(j_L)\le C_m L^{m+1/2},\qquad m\ge0.}
\tag{19}
$$

Its leading norm is

$$
\|j_L\|^2
=\frac{L\|v(\tau_0)\|^2}{21}
\int_1^2s^2|\zeta'(s)|^2\,ds+o(L).
\tag{20}
$$

The exponents for $p_L$ and $j_L$ are attained by the radial coordinate moments of a nonzero packet. Equations (17) and (19), rather than a support radius alone, are the needed growing-profile input.

## Fixed cutoff control

For the families (5), physical normal positions satisfy $|Q|\le C\epsilon L$. Their outgoing normal momentum has scale $\epsilon^2L^2=(\epsilon L)^2$. The exact cubic phase has the same momentum scale, by (10). Physical base momenta introduced by that phase have scale $(\epsilon L)^3$. Thus all these scales lie inside one fixed phase neighborhood when $L\le h^{-\alpha}$ with $\alpha<1/3$.

This scale statement also has a norm proof. Outside a fixed normal momentum neighborhood, repeated elliptic division by normal momentum bounds the tail using factors of the form

$$
\epsilon^{2M}\mathsf S_{2M+c}(\psi_L).
\tag{21}
$$

For a fixed base momentum neighborhood the analogous factors are $\epsilon^{3M}\mathsf S_{3M+c}(\psi_L)$. The integer $c$ records any fixed extra graph derivatives or the single periodic correction and is independent of $M$. Normal position tails vanish once $\epsilon L$ is small enough. Using (17) or (19), (21) is bounded by a fixed power of $L$ times $(\epsilon L)^{2M}$; the base estimate has $(\epsilon L)^{3M}$. Because $1/3-\alpha>0$, choosing a sufficiently large fixed $M$ supplies any prescribed power of $h$, including the $\epsilon^{-4}$ factor in the centered operator and every fixed semiclassical graph norm used below.

The graph-FIO wavefront relation then transfers these estimates to the physical side. Fixed cutoffs with disjoint graph supports give arbitrary powers of $h$ in operator norm. The physical configuration cutoff equals one near the compact configuration projection of the breathing orbit, so its commutator with $P_h$ has the same arbitrarily small bound. This proves (4) for $\psi_L$, $K\psi_L$, their periodic corrections, and every fixed graph derivative needed for the finite selection. No cutoff is moved toward the edge of the canonical chart.

Finally, in (3) the terms $\epsilon^2L^{17/2}$ and $\epsilon^3L^{19/2}$ for $p_L,q_L$ are bounded by $\epsilon L^{15/2}$ when $\epsilon L\le c<1$. The corresponding shell terms are bounded by $\epsilon L^{17/2}$. This proves (6)–(7).

## Norm and comparison estimate

The same common leading map obeys

$$
\|J_h\psi\|\le C\|\psi\|,
\qquad
\|I_h\psi-J_h\psi\|
\le C\epsilon\mathsf S_4(\psi)+\text{cutoff tail}.
\tag{22}
$$

On the concentrating families, its Gram error is $O(h^2)$ times the product of the input norms, plus the arbitrarily small tails in (4), by (8). In particular,

$$
\begin{aligned}
|\langle I_h\psi,I_h\xi\rangle-\langle\psi,\xi\rangle|
\le{}&C\epsilon\bigl[
\mathsf S_4(\psi)\|\xi\|+\|\psi\|\mathsf S_4(\xi)\bigr]\\
&+C\epsilon^2\mathsf S_4(\psi)\mathsf S_4(\xi)
+Ch^2\|\psi\|\,\|\xi\|+\text{cutoff tail}.
\end{aligned}
\tag{23}
$$

An $O(h)$ bound in place of the displayed $O(h^2)$ is also sufficient for every conclusion here. For the shell probe,

$$
\boxed{
\|I_hj_L\|\le C\sqrt L\,(1+\epsilon L^4)+O(h^N).
}
\tag{24}
$$

Thus $\|I_hj_L\|\le C\sqrt L$ whenever $\epsilon L^4\to0$, in particular throughout the all-probe range $\alpha<2/51$.

For a fixed large comparison radius $M$ and $L\ge M$, (17) and (22) give

$$
\boxed{
\|I_h(p_L-p_M)\|+\|I_h(q_L-q_M)\|
\le C M^{-1/2}+C\epsilon L^{7/2}+O(h^N).
}
\tag{25}
$$

This is the estimate needed to compare a growing physical detector with a fixed detector. It uses linearity and the common bounded leading map. It does not require a rate of convergence of the physical resolvent to a chosen normal generalized resolvent.

## Actual finite selection

Let $A_h$ be one of the actual denominator-cleared charge, Hamiltonian, and compact Haar operators from the complete-frame construction. Keep its finite indices fixed. On the common physical compact domain,

$$
[P_h,A_h]=0.
\tag{26}
$$

Choose nested fixed compact phase cutoffs around the transferred model neighborhood and saturate them under the compact physical rotation group. The saturation stays compact; the neighborhood of the invariant breathing orbit can be chosen invariant from the start. Every Hamiltonian or charge factor is a finite-order semiclassical differential operator with smooth coefficients on this compact phase set. Its composition with the inner cutoff is uniformly $L^2$ bounded. Finite products and compact Haar integration preserve this property, so for a suitable larger fixed cutoff $\Psi_h$,

$$
\|A_h\Psi_h\|\le C_A.
\tag{27}
$$

The input states, their centered transfer errors, and their fixed graph derivatives are microlocalized inside $\Psi_h$ up to the arbitrary-power bounds just proved. Applying $A_h$ to the complementary tails is harmless after choosing the finite graph order required by its fixed polynomial degree. Therefore (26)–(27) give

$$
\begin{aligned}
\|T_hA_hI_h\psi_L-A_hI_hK\psi_L\|
&\le C_A\|T_hI_h\psi_L-I_hK\psi_L\|+O(h^N),\\
\|A_hI_hj_L\|&\le C_A\sqrt L,\\
\|A_hI_h(p_L-p_M)\|+\|A_hI_h(q_L-q_M)\|
&\le C_A M^{-1/2}+C_A\epsilon L^{7/2}+O(h^N).
\end{aligned}
\tag{28}
$$

These selected estimates use the same actual $A_h$ on both growing and fixed probes. They do not require an additional approximation of $A_h$ by $A_0$ on a growing family. There are only finitely many selections in the accepted compact construction, so taking the maximum of their constants makes (28) uniform over that finite choice. Fixed nonzero source normalizations remain bounded below by their established limiting norm.

## Scope

The fixed-profile normal transfer now applies to the specified power-law growing detector radius, including its full outgoing phase, forced transverse transport, compact-domain realization, and actual finite selection. The estimates do not reach $L\asymp\epsilon^{-1}$, where the physical normal displacement ceases to shrink and the finite normal expansion is insufficient. No assertion of arbitrary growing-profile uniformity, real-energy boundary convergence, unique physical normal boundary condition, eigenvalue, or resonance is made.
