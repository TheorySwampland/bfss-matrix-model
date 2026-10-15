# SU(4) nonthreshold product current

Date: 2026-10-16. Batch: 053. Status: a matching-preserving bounded correction of the balanced geometric current, a strict estimate for every complete nonthreshold product, and the resulting actual compact-error SU(4) Mourre inequality with bounded first commutator. The corrected persistent current's Dini estimate remains unproved, so no new SU(4) LAP is asserted. The child continua are retained. The unit [ENTRY](../ENTRY.md) was read in full. These deductions await independent review.

## Statement and actual input

Fix a finite energy ceiling. Let $\mathcal P_2$ and $\mathcal P_3$ be the actual point energies of $H_2$ and $H_3$ below a slightly larger ceiling. Adjoin zero and put

$$
\Theta_2=\{0\}\cup\mathcal P_2,\qquad
\Theta_4=\{0\}\cup\mathcal P_3\cup(\Theta_2+\Theta_2).
\tag{1}
$$

Only sums below the ceiling matter. These lists are finite by the established lower-rank results. Let $U\Subset(0,\infty)$ be a compact energy neighborhood disjoint from $\Theta_4$.

There is a self-adjoint current $A_{4,U}$ with the same unbounded balanced geometric principal part throughout the actual hierarchy, such that

$$
\boxed{
f(H_4)i[H_4,A_{4,U}]f(H_4)
\ge c_Uf(H_4)^2+K_U,\qquad
c_U>0,\quad K_U=K_U^*\text{ compact}
}
\tag{2}
$$

for real smooth $f$ supported in the chosen neighborhood. The constants depend on this fixed neighborhood; no growing-energy bound is asserted.

The actual operator inputs are [resolvent current compression](su4-resolvent-current-compression.md), [complete current domain](su4-complete-current-domain.md), and [balanced flow regularity](su4-balanced-flow-regularity.md). The first gives a compact comparison with the complete $31$, $22$, $211$, and regular product currents, together with smooth model-energy insertion. Its proof also applies at ranks two and three. The second realizes the filtered geometric current and bounded child corrections, with the physical weight comparison up to exponent one. The third supplies the actual flow regularity; its persistent bounded lifts require an internal cutoff intertwiner, not a claim that child compactness implies global compactness.

This note supplies the positivity and bounded corrections needed by those modules. The base geometric current has the proved regularity. The new nested bounded correction still needs the two-spectator intertwiner described below before a corrected-current Dini estimate or LAP follows. The additional issue for parent atom removal is stated at the end.

## Fixed energy insertion

Use one common hierarchy of smooth energy factors, equal to one below a fixed $M>\sup U$, with larger supports below $\Lambda>M$. On an exact product spectral subspace below $M$, every child and center kinetic energy is at most $M$.

For an actual extraction $L_a$, the compression note proves

$$
f_a(K_a)L_aF(H_4)-L_af_a(H_4)F(H_4)\in\mathcal K,
\tag{3}
$$

with an exterior power tail and polynomial graph bounds for compact truncations. Here $f_a=1$ near $\operatorname{supp}F$ and is supported below $M$. Thus the high model-energy part is a compact error in the charge graph. No child LAP constant at an unbounded energy is used. The physical cutoff remains in its original slot; the nonlocal spectral factor is not claimed to preserve its support.

The corresponding charge mechanism is the separated-spectrum equation

$$
S_aL_a-L_aQ_4=\mathcal F_a.
\tag{4}
$$

On $|Q_4|\le\sqrt{M_0}$ and $|S_a|\ge\sqrt{M_1}>\sqrt{M_0}$, the two signs of $S_a$ give Sylvester equations with a fixed spectral gap. A decaying bound for $\mathcal F_a$ gives the same bound for the high part of $L_a$, including one factor of $S_a$. The actual form-resolvent proof of (3) retains the fixed fast-boundary source and all angular cutoffs.

## Bounded SU(2) correction

Let $A_{2,0}$ be the balanced geometric generator with its fixed smooth energy factor. The rank-two current-compression theorem gives, between factors supported on its plateau,

$$
i[H_2,A_{2,0}]=2H_2+K_2,\qquad K_2=K_2^*\text{ compact}.
\tag{5}
$$

The remainder has two-sided power-tail approximants with polynomial first-position and local graph bounds. Equation (5) is an energy-sandwiched identity, not an unfiltered equality.

Let $\pi_2$ contain every point state in the larger child energy support and put $q_2=1-\pi_2$. The known child moments and graph bounds put its finite-dimensional range in $D(A_{2,0})$. Hence

$$
A_{2,\pi}=q_2A_{2,0}q_2=A_{2,0}+d_{2,\pi}
\tag{6}
$$

is a bounded finite-rank change. It annihilates $\pi_2$ and has no point--continuous cross terms. With $\eta_2=1$ on the admitted model band, define

$$
C_2=q_2\eta_2(H_2)K_2\eta_2(H_2)q_2,\qquad
d_{2,T}=\int_0^T\left(1-\frac tT\right)
e^{itH_2}C_2e^{-itH_2}\,dt.
\tag{7}
$$

All point energies on this spectral support have been removed from $C_2$. Therefore

$$
\overline C_{2,T}=\frac1T\int_0^T e^{itH_2}C_2e^{-itH_2}\,dt
\longrightarrow0\text{ in norm},\qquad
i[H_2,d_{2,T}]=\overline C_{2,T}-C_2.
\tag{8}
$$

Finite-rank approximation proves the norm convergence: the rank-one average tends to zero in Hilbert--Schmidt norm because a product of continuous spectral measures gives zero mass to the diagonal. Only a finite time for a prescribed error is needed.

Choose $\|\overline C_{2,T}\|\le\epsilon_2$ and set $A_{2,*}=A_{2,0}+d_2$, where $d_2=d_{2,\pi}+d_{2,T}$. On the entire admitted band,

$$
\boxed{
i[H_2,A_{2,*}]=2H_2q_2+\overline C_{2,T}
\ge2H_2q_2-\epsilon_2,\qquad A_{2,*}\pi_2=0.
}
\tag{9}
$$

No continuous child energy is removed. The correction and its charge commutators are bounded because of the fixed compact energy support. Its compact pieces and their Hamiltonian currents retain power-tail approximants. Finite-time conjugation preserves their polynomial first-position bounds by charge functional calculus for $e^{itH_2}\eta_2(H_2)$.

## SU(3) speed function

Choose a smooth $g_3\ge0$ on the admitted band with

$$
g_3(e)=0\iff e\in\Theta_2,\qquad
g_3(e)\le2\min_{\substack{\tau\in\Theta_2\\\tau\le e}}(e-\tau).
\tag{10}
$$

A sufficiently small positive multiple of

$$
\eta(e)^2\prod_{\tau\in\Theta_2}(e-\tau)^2
\tag{11}
$$

works, with $\eta=1$ on $[0,M]$. After taking out any factor $(e-\tau)^2$, the remaining product is bounded, and $(e-\tau)^2\le M(e-\tau)$ for $\tau\le e$.

In an exact proper SU(3) model $K_3=H_2+T_9$, the nonnegative principal part of its corrected current is

$$
N_3=2H_2q_2+2T_9.
\tag{12}
$$

On a continuous child fiber this is $2K_3$; on a point fiber $H_2=\tau$ it is $2(K_3-\tau)$. Thus full joint spectral calculus gives

$$
\boxed{N_3\ge g_3(K_3).}
\tag{13}
$$

The regular model has the same inequality because its current is $2K_3$. This includes arbitrary child/outer energy correlations.

Keep the same geometric SU(3) base and add only the bounded lift

$$
A_{3,\mathrm{pre}}=A_{3,0}+D_{32},\qquad
D_{32}=F_3(H_3)\sum_{a\ {\rm proper}}
L_{2,a}^*d_2L_{2,a}F_3(H_3).
\tag{14}
$$

Every output cutoff in $L_{2,a}^*$ remains present. Actual current compression, energy insertion, and (13) give

$$
\boxed{
i[H_3,A_{3,\mathrm{pre}}]
\ge g_3(H_3)+K_3-C\epsilon_2
}
\tag{15}
$$

on the plateau. Here $K_3$ is the explicit compact sum of current-comparison and energy-insertion remainders, with power-tail and polynomial-truncation bounds. The persistent operator $D_{32}$ is not declared compact.

This is the crucial alternative to unbounded child energy switching. The same principal current remains active near its child thresholds. Its nonnegative speed may vanish there; the SU(4) outer kinetic current will compensate.

## Complete SU(3) correction

Let $\pi_3$ contain every actual SU(3) point state in the larger child energy support and $q_3=1-\pi_3$. Its physical moments below $5/2$ justify the finite-rank domain correction

$$
A_{3,\pi}=q_3A_{3,\mathrm{pre}}q_3
=A_{3,\mathrm{pre}}+d_{3,\pi}.
\tag{16}
$$

Compress $K_3$ by $q_3\eta_3(H_3)$ on both sides, call the result $C_3$, and use the triangular time integral (7) to define $d_{3,T}$. Then

$$
i[H_3,d_{3,T}]=\overline C_{3,T}-C_3,\qquad
\|\overline C_{3,T}\|\longrightarrow0.
\tag{17}
$$

The bounded correction

$$
A_{3,*}=A_{3,0}+d_3,\qquad
d_3=D_{32}+d_{3,\pi}+d_{3,T}
\tag{18}
$$

satisfies, after first choosing $\epsilon_2$ and then a finite averaging time,

$$
\boxed{
i[H_3,A_{3,*}]
\ge g_3(H_3)q_3-\epsilon_3,\qquad A_{3,*}\pi_3=0,
}
\tag{19}
$$

with any prescribed sufficiently small fixed $\epsilon_3$.

The last two pieces of $d_3$ are compact with power-tail approximants. The first piece and its current retain a free spectator. Their regularity uses an intertwiner truncated only in the SU(2) coordinate, retaining both that spectator and the eventual SU(4) outer spectator. This distinction is kept in the regularity companion.

All changes from the common geometric base are bounded. A $31\to211$ refinement therefore has no new unbounded mismatch from an energy-dependent principal generator. The broad energy factors are the original fixed factors equal to one on the inserted model band.

## Complete product positivity

For $31$ put $K_{31}=H_3+T_9$ and $a_{31}=A_{3,*}+a_9$. On its continuous-child space the lower speed is

$$
g_3(\lambda)+2(e-\lambda)-\epsilon_3,\qquad
e\in U,\quad0\le\lambda\le e.
\tag{20}
$$

The compact minimum

$$
\gamma_{31,c}:=
\min_{\substack{e\in U\\0\le\lambda\le e}}
\bigl[g_3(\lambda)+2(e-\lambda)\bigr]>0
\tag{21}
$$

is positive because a zero would require $\lambda=e\in\Theta_2$. Explicitly, take $a=\frac12\min\{\inf U,\operatorname{dist}(U,\Theta_2)\}$. If $e-\lambda\ge a$, the outer speed is at least $2a$; otherwise $g_3(\lambda)$ has a positive minimum on the remaining compact set.

On a point child $H_3=\tau$, the internal current is exactly zero and

$$
2T_9\ge\gamma_{31,p}:=
2\inf_{\substack{e\in U,\ \tau\in\mathcal P_3\\\tau\le e}}
(e-\tau)>0.
\tag{22}
$$

An empty infimum is omitted. There are no point--continuous cross terms. These estimates retain all of $H_3$, including its own continuous thresholds. The critical SU(3) LAP is not interpreted as a uniformly positive dilation speed.

For $22$ use $K_{22}=H_2^{(1)}+H_2^{(2)}+T_9$ and $a_{22}=A_{2,*}^{(1)}+A_{2,*}^{(2)}+a_9$. Resolve only the complete point projection or complete continuous complement of each child. For a point child let $\tau_j$ be its energy; for a continuous child assign $\tau_j=0$ in this lower bound. Equation (9) gives

$$
i[K_{22},a_{22}]
\ge2(K_{22}-\tau_1-\tau_2)-2\epsilon_2.
\tag{23}
$$

Consequently the uniform lower speed is

$$
\gamma_{22}:=
2\inf_{\substack{e\in U,\ \sigma\in\Theta_2+\Theta_2\\\sigma\le e}}
(e-\sigma)>0.
\tag{24}
$$

There is no multiplicity cost for correlated child energies. The argument applies on the graded tensor product and its equal-block permutation subspace because the two corrected currents are exchanged identically.

For $211$, the current of $H_2+T_{18}$ has lower speed

$$
\gamma_{211}:=
2\inf_{\substack{e\in U,\ \tau\in\Theta_2\\\tau\le e}}
(e-\tau)>0,
\tag{25}
$$

up to $\epsilon_2$. The regular product $T_{27}$ has speed at least $2\inf U$.

Choose the averaging errors smaller than a fixed fraction of the finite positive minimum of these constants. Every model type then satisfies, with one $c_U>0$,

$$
\boxed{
f_a(K_a)i[K_a,a_a]f_a(K_a)\ge c_Uf_a(K_a)^2.
}
\tag{26}
$$

This is a complete-product inequality: no finite angular restriction, discrete approximation to a continuum, or unbounded child-energy tail has been omitted.

## Actual bounded lift

Let $A_{4,0}$ be the common filtered geometric current. Set $d_a=d_3$ in $31$, $d_a=d_2^{(1)}+d_2^{(2)}$ in $22$, $d_a=d_2$ in $211$, and $d_a=0$ in the regular chart. Define

$$
A_{4,U}=A_{4,0}+D_4,\qquad
D_4=F_4(H_4)\sum_aL_a^*d_aL_aF_4(H_4).
\tag{27}
$$

This is a bounded self-adjoint perturbation on the same domain. Its Hamiltonian commutator is bounded: the left and right factors $F_4(H_4)$ put $D_4$ and its adjoint in the required Hamiltonian graph, so both $H_4D_4$ and $D_4H_4$ extend boundedly. The resolvent commutator identity then gives $H_4\in C^1(A_{4,U})$. These first-order statements do not imply Dini regularity of the new current. On the physical charge core the exact comparison identity is

$$
i[Q_4,L_a^*d_aL_a]
=L_a^*i[S_a,d_a]L_a
+i\bigl(L_a^*d_a\mathcal F_a-\mathcal F_a^*d_aL_a\bigr).
\tag{28}
$$

Every $d_a$ and $[S_a,d_a]$ is bounded on the fixed model band. The source terms in (28), and those from squaring the charge, therefore have a decaying exterior norm after parent factors. An angular derivative now pairs with a bounded correction and costs $O(R^{-1})$. The fixed fast-boundary source retains its coercive collar. The actual output cutoff, local ellipticity, and the fast kernel make a finite-radius truncation compact.

Thus the actual current compression gives

$$
f(H_4)i[H_4,A_{4,U}]f(H_4)
\equiv\sum_a
\bigl(f_a(K_a)L_af(H_4)\bigr)^*
i[K_a,a_a]
\bigl(f_a(K_a)L_af(H_4)\bigr)
\pmod{\mathcal K},
\tag{29}
$$

while its mass and smooth-energy comparison give

$$
\sum_a
\bigl(f_a(K_a)L_af(H_4)\bigr)^*
\bigl(f_a(K_a)L_af(H_4)\bigr)
\equiv f(H_4)^2\pmod{\mathcal K}.
\tag{30}
$$

Equations (26), (29), and (30) prove (2). Compact child errors were averaged before tensoring with the spectator; they were never called globally compact. The remainder in (2) is actual physical compactness after those corrections.

## Spectral consequence and threshold boundary

On a compact nonthreshold interval containing no parent eigenvalue, shrinking spectral intervals absorb $K_U$, since their projections converge strongly to zero. Thus the strict first-commutator estimate is established there. If the remaining corrected-current Dini estimate is supplied, the domain theorem and the [local Mourre criterion](local-mourre-dini-criterion.md) will give

$$
\sup_{\lambda\in I,\ 0<|\mu|\le1}
\|\rho^{-s}(H_4-\lambda-i\mu)^{-1}\rho^{-s}\|<\infty,
\qquad s>\tfrac12,
\tag{31}
$$

with norm-continuous boundary values. Equation (31) is conditional, not a result of this batch. The physical conversion would use $\langle A_{4,U}\rangle^q\rho^{-q}$ for $0\le q\le1$ and $1/2<q\le\min\{s,1\}$.

The unresolved regularity term is specific: the SU(3) correction $D_{32}$ and its Hamiltonian current contain the lifted compact SU(2) correction while two independent center spectators remain unbounded. The base geometric $C^2$ theorem does not control this persistent bounded operator automatically. A polynomial bound for the actual parent/product intertwiner with only the SU(2) radius truncated would combine with its internal power tail to prove the required Dini modulus. That bound has not been proved here or in the flow companion. No smoothing or parent atom-removal route is substituted for it.

The threshold exclusion is substantive. At a $31$ point threshold $e=\tau$, a child eigenvector times escaping outer packets with kinetic energy tending to zero has vanishing current. In $22$ the same happens at $\tau_1+\tau_2$. Finite parent point subtraction does not remove these packets. The actual compression and energy-insertion estimates transfer this zero-speed mechanism to the physical channel.

At a zero-outer-energy opening there is also a free weight boundary. Scaling $u_L(y)=L^{-d/2}u(y/L)$ and $z_L=iL^{-2}$ gives

$$
\||y|^{-s}(T-z_L)^{-1}|y|^{-s}\|
=L^{2-2s}\||y|^{-s}(T-i)^{-1}|y|^{-s}\|
\tag{32}
$$

on scaled test subspaces. A full-axis threshold estimate cannot generally use $s<1$. The [SU(3) positive-threshold endpoint](su3-positive-threshold-endpoint.md) gives the critical child bound at $s=1$, but does not turn zero threshold speed into a strict ordinary Mourre estimate. A parent opening-return argument remains necessary for a full-axis SU(4) LAP.

Finally, the established SU(4) first moment is $\rho^{1/2}\psi\in L^2$. It does not imply $\psi\in D(A_{4,U})$ merely from $A_{4,U}\rho^{-1}\in\mathcal B$. A reduced estimate across a parent atom still requires a separate generator-domain argument, or an applicable eigenvector-regularity theorem with sufficient corrected-current regularity. Neither (2) nor (31) uses that extra conclusion.

