# Adaptive physical forest frame

Seventeenth-batch continuation: [Recursive eigenstate source](recursive-eigenstate-source.md) upgrades the complete actual eigenstate source to radius weight $5/2$ and the final physical reconstruction error to weight $3/2$. Its forced-child recurrence keeps every inherited correction and discarded-vector feedback. This stronger source does not identify different terminal products or prove their global moment propagation.

Sixteenth-batch continuation: [Ground overlap between forest trees](forest-ground-overlap.md) derives terminal-center separation from the stopping rule and proves the actual fully broken cross-tree comparison, including nested fast dependence and phase. Its free reference retains virtual stopped labels; the fully broken part alone is not a complete Parseval frame, and coupling between different terminal groupings remains.

## Result

The ancestor-adapted child map can be iterated through a finite stopping forest while preserving the complete weighted source and the physical first-moment reconstruction estimate. Process one active child in each coefficient component at a time, and include every other canonical bosonic coordinate in its spectator radius.

For initial rank $N\ge2$, fix

$$
\delta=\frac1{8\sqrt N},\qquad
R_0\ge C_0N^{27/2}.
\tag{1}
$$

The resulting contraction $\mathfrak F$ and its adjoint have the following properties.

* The coefficient space has the ordinary canonical domain of stopped physical cores and all free relative centers. Its charges are self-adjoint bounded perturbations of those canonical charges.
* The strong analysis and synthesis errors, norm capture, and mass-scale resolvent comparison have the same conservative rank powers as the unweighted stopping forest.
* The full retained connection satisfies a critical weighted operator bound. Together with the adapted child reconstruction estimate, this controls the complete recursive source in the total-radius three-halves weight.
* The total physical reconstruction defect has a first radius moment for every physical form vector. On the actual final image, the total stopped-core radius is bounded by a fixed core scale plus a small multiple of the free-center radius.

Consequently, for an actual physical form vector, finiteness of its first physical-radius moment is equivalent to finiteness of the summed free-center moment of its final coefficients. No moment premise is used to prove the recursive source or reconstruction bounds.

The local input is [Ancestor-adapted child frame](ancestor-adapted-frame.md). The ordinary connection-compression identities and graph-norm recurrence are those of [Recursive physical common frame](recursive-common-frame.md). The new argument below composes the adaptive operations, proves their weighted connection bound, and closes the weighted recurrence. It does not remove the stopped cores from the charge or prove a propagation or point-spectrum theorem. Written 2026-10-12, fourteenth batch.

## Sequential stopping rule

A component at an intermediate stage is a canonical graded product of active physical children, stopped physical cores, and free relative centers. Choose the first active child of rank at least two in a fixed deterministic order. A graded permutation may place that child first when applying the single-child theorem; it preserves total parity, the canonical form, and all radius weights.

Let $r$ be the chosen child's physical radius and let $z$ consist of **all** other canonical bosonic coordinates of the component. In particular, $z$ includes active siblings and previously stopped cores, as well as every existing free center. Use the local cutoff

$$
R_{\rm child}(z)=\sqrt{R_0^2+\delta^2|z|^2}.
\tag{2}
$$

The other coordinates are unchanged by this operation. Thus $R_{\rm child}(z)$ is a genuine spectator parameter for the selected child, even when some spectator factors are physical interacting blocks. The canonical physical-spectator extension of the ancestor theorem applies.

The local core output is marked stopped. A local exterior output introduces two active children and its free relative center. Rank-one children are terminal. Components with no active nontrivial child are subsequently acted on by the identity. Taking the direct sum of these one-child maps over all current labels defines a contraction

$$
G_j:\mathcal K_j\longrightarrow\mathcal K_{j+1}.
\tag{3}
$$

No simultaneous tensor replacement depending on mutually varying parameters is used.

There are at most $N-1$ nonidentity stages on any complete branch, counting both split and stop operations. Indeed, let $s$ be its number of splits, $c$ its number of stopped nontrivial leaves, and $l$ its number of rank-one leaves. Binary-tree counting and conservation of rank give

$$
s=c+l-1,\qquad
N=l+\sum_{\text{stopped }v}n_v\ge l+2c,
\qquad
s+c\le N-1.
\tag{4}
$$

Identity padding therefore gives a common length $m\le N-1$. Put

$$
F^{(0)}=I,\qquad
F^{(j+1)}=G_jF^{(j)},\qquad
\mathfrak F=F^{(m)},\qquad
\mathfrak S=\mathfrak F^* .
\tag{5}
$$

All these maps are even contractions. Direct sums use operator norms or summed Hilbert norms, so the number of charts or forest labels does not enter the estimates.

## Canonical domain and retained connection

Let $T^{(j)}_\alpha$ be the canonical graded sum of all charges on $\mathcal K_j$. Its square is the nonnegative canonical tensor-sum Hamiltonian on each component. The common domain is the ordinary canonical forest form domain.

The local adapted map gives charges

$$
\widehat D^{(j+1)}_\alpha
=T^{(j+1)}_\alpha-K^{\rm loc}_{j,\alpha},
\qquad
\|K^{\rm loc}_{j,\alpha}\|\le CN^2/R_0.
\tag{6}
$$

They are self-adjoint on that ordinary domain. Let the complete charge at stage $j$ be

$$
D^{(j)}_\alpha=T^{(j)}_\alpha-B_{j,\alpha},
\qquad B_{0,\alpha}=0.
\tag{7}
$$

Retain each earlier connection by symmetric compression:

$$
\boxed{
B_{j+1,\alpha}
=K^{\rm loc}_{j,\alpha}+G_jB_{j,\alpha}G_j^*,
\qquad
D^{(j+1)}_\alpha
=\widehat D^{(j+1)}_\alpha-G_jB_{j,\alpha}G_j^*.
}
\tag{8}
$$

Thus every $B_{j,\alpha}$ is bounded, self-adjoint, and odd, with

$$
\|B_{j,\alpha}\|\le CjN^2/R_0.
\tag{9}
$$

Every $D^{(j)}_\alpha$ is self-adjoint on the unchanged ordinary canonical domain. Its average-square form
$q_j=16^{-1}\sum_\alpha\|D^{(j)}_\alpha\cdot\|^2$
is closed there. No inverse Gram operator, moving-boundary condition, or supersymmetry claim for the corrected charges is needed.

Define the local strong errors

$$
\mathcal R_{j,\alpha}
=\widehat D^{(j+1)}_\alpha G_j-G_jT^{(j)}_\alpha,
\qquad
\mathcal S_{j,\alpha}
=T^{(j)}_\alpha G_j^*-G_j^*\widehat D^{(j+1)}_\alpha.
\tag{10}
$$

The exact composition identities are

$$
\boxed{
\begin{aligned}
D^{(j+1)}_\alpha G_j-G_jD^{(j)}_\alpha
&=\mathcal R_{j,\alpha}
+G_jB_{j,\alpha}(I-G_j^*G_j),\\
D^{(j)}_\alpha G_j^*-G_j^*D^{(j+1)}_\alpha
&=\mathcal S_{j,\alpha}
-(I-G_j^*G_j)B_{j,\alpha}G_j^*.
\end{aligned}
}
\tag{11}
$$

These identities retain the contraction defect exactly. The ancestor theorem supplies strong analysis and synthesis on the canonical product domains. The bounded extra terms in (11) then supply those statements for the corrected domains at every stage.

## Ordinary graph estimate

For reference, write

$$
\kappa=CN^{77/4}R_0^{-3/2},\qquad
\alpha_0=CN^{17}R_0^{-1}.
\tag{12}
$$

At each stage the ancestor theorem gives these coefficients uniformly over the chosen child rank and its spectators. Passing between canonical and corrected forms costs (9), and the additional bounded term in either line of (11) costs at most the same connection norm. Since $jN^2/R_0\le C\alpha_0$ for $j\le N$, the one-step mass coefficient remains $C\alpha_0$.

Condition (1), with $C_0$ large enough, gives $N\kappa\le1$. The graph recurrence
$A_{j+1}\le(1+\kappa)A_j+\kappa$
and its mass counterpart therefore yield

$$
\boxed{
\begin{aligned}
\|(\mathfrak D_\alpha\mathfrak F-\mathfrak FQ_{N,\alpha})u\|_{\rm rms}
&\le\bar\kappa\,q_N[u]^{1/2}+\bar\alpha\|u\|,\\
\|(Q_{N,\alpha}\mathfrak S-\mathfrak S\mathfrak D_\alpha)\eta\|_{\rm rms}
&\le\bar\kappa\,\mathfrak q[\eta]^{1/2}+\bar\alpha\|\eta\|,\\
\bar\kappa&=CN^{81/4}R_0^{-3/2},
\qquad
\bar\alpha=CN^{18}R_0^{-1}.
\end{aligned}
}
\tag{13}
$$

Here $\mathfrak D=D^{(m)}$, $\mathfrak q=q_m$, and the root-mean-square norm averages the sixteen charge directions.

In particular, for $v_j=F^{(j)}u$,

$$
\|v_j\|\le\|u\|,
\qquad
q_{T^{(j)}}[v_j]^{1/2}
\le Cq_N[u]^{1/2}+Cj\alpha_0\|u\|.
\tag{14}
$$

Norm capture follows by telescoping the local capture losses and using (14):

$$
\boxed{
\|u\|^2-\|\mathfrak Fu\|^2
\le\bar a\,q_N[u]+\bar b\|u\|^2,
\quad
\begin{aligned}
\bar a&=CN^{11/2}/R_0,\\
\bar b&=C\left(
N^{11/2}/R_0+N^{11}/R_0^2+N^{83/2}/R_0^3
\right).
\end{aligned}
}
\tag{15}
$$

These are the same exponents as the fixed-radius forest. The tensor estimate from that construction is replaced here by the single-child product estimate, because every stage processes one active factor per component.

## Total radius under a split

On $\mathcal K_j$, let $\rho_j^2$ be the sum of the squared radii of every current canonical bosonic factor, and set

$$
\Omega_j=(R_0^2+\rho_j^2)^{1/2}.
\tag{16}
$$

These are diagonal multiplication weights over the coefficient labels. On a local core branch, $\rho_{j+1}=\rho_j$. On an exterior branch, orthogonal block coordinates and the original fast gate give the exact kernel-support identity

$$
\rho_j^2=\rho_{j+1}^2+|t_j|^2,
\qquad |t_j|^2\le4.
\tag{17}
$$

The scalar cutoff and its spectator dependence do not change this identity. Gauge transformations preserve the trace-metric radius.

For $p\ge0$, the gated fiber contraction and scalar-frame Cauchy--Schwarz bound therefore give

$$
\boxed{
\|\Omega_{j+1}^pG_j\Omega_j^{-p}\|\le1,
\qquad
\|\Omega_j^pG_j^*\Omega_{j+1}^{-p}\|
\le(1+4/R_0^2)^{p/2}.
}
\tag{18}
$$

There is no assertion that a frame map commutes with a radius. The same proof applies to every shifted weight $(\Omega_j^2+s)^{p/2}$ with $s\ge0$. More precisely,

$$
\|(\Omega_j^2+s)^{p/2}G_j^*\eta\|
\le\|(\Omega_{j+1}^2+s+4)^{p/2}\eta\|.
\tag{19}
$$

Iterating (19) for a consecutive composition $T=G_{b-1}\cdots G_a$ of length $k=b-a$ gives

$$
\boxed{
\|\Omega_b^pT\Omega_a^{-p}\|\le1,
\qquad
\|\Omega_a^pT^*\Omega_b^{-p}\|
\le c_k(p):=(1+4k/R_0^2)^{p/2}.
}
\tag{20}
$$

Adjoints give the corresponding negative-weight bounds when needed. Thus even the synthesis constants accumulate through an additive squared-radius loss, rather than a fixed factor raised to the forest depth.

## Critical connection estimate

The weighted bound for the retained connection is essential. Define

$$
\beta_j=\max_\alpha
\|\Omega_j^{3/2}B_{j,\alpha}\Omega_j^{-1/2}\|.
\tag{21}
$$

First consider a local connection $K^{\rm loc}=\mathcal A\mathcal C\mathcal A^*$ for a selected child of rank $n$. Before fast extraction, the copied physical product space has one common total radius $\Omega_{\rm copy}$ for every scalar-frame index, including the core.

The full scalar connection $\mathcal C=LV^*+VL^*$ is multiplication in those common physical coordinates and hence commutes with $\Omega_{\rm copy}$. Its derivative budget, including the spectator derivative of $R_{\rm child}$, gives

$$
\|\Omega_{\rm copy}L\|
\le C\delta^{-1}n^2,
\qquad
\|\Omega_{\rm copy}\mathcal C\|
\le C\delta^{-1}n^2.
\tag{22}
$$

Indeed, $\Omega_{\rm copy}/(R_{\rm child}(z)+r)\le C\delta^{-1}$ because $z$ includes every other coordinate. The exact orthogonality $V^*L=0$ even gives equality of the two operator norms in (22); only the displayed bound is needed.

Factor the weighted local connection through this common physical space:

$$
\begin{aligned}
\Omega_{\rm new}^{3/2}K^{\rm loc}\Omega_{\rm new}^{-1/2}
={}&
(\Omega_{\rm new}^{3/2}\mathcal A\Omega_{\rm copy}^{-3/2})
(\Omega_{\rm copy}\mathcal C)\\
&\qquad\cdot
(\Omega_{\rm copy}^{1/2}\mathcal A^*\Omega_{\rm new}^{-1/2}).
\end{aligned}
\tag{23}
$$

The first factor has norm at most one. The last has norm at most $(1+4/R_0^2)^{1/4}$, by the same fixed-fast-gate proof used in (18). This includes core-to-exterior and exterior-to-core kernels: the middle connection uses one common pre-extraction radius. Hence

$$
\boxed{
\|\Omega_{\rm new}^{3/2}K^{\rm loc}_\alpha
\Omega_{\rm new}^{-1/2}\|
\le C(1+4/R_0^2)^{1/4}\delta^{-1}n^2.
}
\tag{24}
$$

For an inherited connection, exact insertion of weights gives

$$
\|\Omega_{j+1}^{3/2}G_jB_{j,\alpha}G_j^*
\Omega_{j+1}^{-1/2}\|
\le(1+4/R_0^2)^{1/4}\beta_j.
\tag{25}
$$

Only the synthesis factor at exponent $1/2$ costs a radius constant; the analysis factor at exponent $3/2$ is a contraction.

Expand (8) as a sum of local connections compressed by the subsequent maps and apply (20). Folding the local $\mathcal A$ into its subsequent compression gives the bound

$$
\boxed{
\beta_j\le Cc_j(1/2)\delta^{-1}jN^2
\le C\delta^{-1}jN^2,
\qquad
\beta_m\le CN^3\delta^{-1}.
}
\tag{26}
$$

The final inequality uses (1), so $c_j(1/2)$ is uniformly bounded. With the chosen $\delta$, the last bound is $CN^{7/2}$. The ordinary bound remains $\|\mathfrak K_\alpha\|\le CN^3/R_0$.

The use of every spectator coordinate is decisive in (22). Neither the ordinary small norm of a connection nor its radial commutator alone would prove (26).

## Weighted reconstruction

For concise estimates define the physical graph quantity

$$
\mathcal E_{N,R_0}(u)
=q_N[u]^{1/2}
+\left(1+\frac{N^{18}}{R_0}\right)\|u\|.
\tag{27}
$$

It is finite for every physical form vector. By (14),
$q_{T^{(j)}}[v_j]^{1/2}+\|v_j\|\le C\mathcal E_{N,R_0}(u)$.
The local child term
$N^{24}/R_0^2+N^{15/2}/R_0$
is bounded under (1).

The ancestor reconstruction theorem therefore gives, uniformly at each stage,

$$
\boxed{
\|\Omega_j^{1/2}(I-G_j^*G_j)v_j\|
\le C\delta^{-1/2}N^{9/4}
\mathcal E_{N,R_0}(u).
}
\tag{28}
$$

This is a bound on the actual contraction defect applied to the current form vector. It is not inferred from its small unweighted norm.

The reconstruction defect telescopes exactly:

$$
I-\mathfrak F^*\mathfrak F
=\sum_{j=0}^{m-1}
(F^{(j)})^*(I-G_j^*G_j)F^{(j)}.
\tag{29}
$$

Apply the synthesis bound (20), then (28), to each term. Since $m\le N$,

$$
\boxed{
\begin{aligned}
\|\Omega_0^{1/2}(I-\mathfrak F^*\mathfrak F)u\|
&\le C\delta^{-1/2}N^{13/4}\mathcal E_{N,R_0}(u)\\
&\le CN^{7/2}\mathcal E_{N,R_0}(u).
\end{aligned}
}
\tag{30}
$$

This proves the total physical first-moment reconstruction estimate on the full form domain, without a moment of $u$ or its final coefficients.

## Complete weighted intertwiner

Set

$$
\mathfrak E_\alpha u
=(\mathfrak D_\alpha\mathfrak F-\mathfrak FQ_{N,\alpha})u.
\tag{31}
$$

The extra term in (11), beyond the new local source, is now controlled at the desired weight. Equations (18), (21), and (28) give

$$
\begin{aligned}
&\|\Omega_{j+1}^{3/2}
G_jB_{j,\alpha}(I-G_j^*G_j)v_j\|_{\rm rms}\\
&\qquad\le
\beta_j\|\Omega_j^{1/2}(I-G_j^*G_j)v_j\|\\
&\qquad\le
C\delta^{-3/2}jN^{17/4}\mathcal E_{N,R_0}(u).
\end{aligned}
\tag{32}
$$

No derivative of the reconstruction defect or form-domain property of its image under $B_j$ is needed. The critical weighted mapping property of $B_j$ is exactly what is used.

For the local source, the ancestor theorem and (14) provide

$$
\|\Omega_{j+1}^{3/2}\mathcal R_{j,\alpha}v_j\|_{\rm rms}
\le C\delta^{-3/2}
\left(N^{77/4}+N^{207/8}R_0^{-1/4}\right)
\mathcal E_{N,R_0}(u).
\tag{33}
$$

To see the stated powers, its intrinsic budget is bounded by
$C\mathcal E_{N,R_0}(u)^2$, and its weighted curvature budget by
$CN^{3/2}\mathcal E_{N,R_0}(u)^2$.
The diagonal source coefficient
$N^{51/2}R_0^{-1/4}$
then contributes $N^{51/2+3/8}R_0^{-1/4}=N^{207/8}R_0^{-1/4}$.
The smaller ordinary source terms are absorbed in (33).

Compose the first line of (11). Every later analysis map is a contraction in the three-halves weighted norm by (20). Summing (32)--(33), using $\sum_{j<N}j\le N^2/2$, proves

$$
\boxed{
\begin{aligned}
\|\Omega_m^{3/2}\mathfrak E_\alpha u\|_{\rm rms}
\le C\delta^{-3/2}\bigl(
&N^{81/4}+N^{215/8}R_0^{-1/4}\\
&+N^{25/4}
\bigr)\mathcal E_{N,R_0}(u).
\end{aligned}
}
\tag{34}
$$

These explicit powers are conservative. Under (1), $R_0^{-1/4}\le CN^{-27/8}$ and $\delta^{-3/2}=C N^{3/4}$. In particular the simpler bound

$$
\boxed{
\|\Omega_m^{3/2}\mathfrak E_\alpha u\|_{\rm rms}
\le CN^{97/4}\mathcal E_{N,R_0}(u)<\infty
}
\tag{35}
$$

holds on the entire physical form domain.

This is the complete recursive charge error. It includes the intrinsic common-band and diagonal terms, every spectator-dependent scalar cutoff, and every earlier retained connection. It does not use an a priori first moment of the retained coefficient.

## Actual sourced multiplet

If the physical input obeys

$$
Q_{N,\alpha}u=q\,u\Gamma_\alpha+f_\alpha,
\qquad
\Omega_0^{3/2}f_\alpha\in L^2,
\tag{36}
$$

then $\eta=\mathfrak Fu$ satisfies the exact ordinary coefficient equation

$$
\boxed{
\mathfrak D_\alpha\eta
=q\,\eta\Gamma_\alpha
+\mathfrak Ff_\alpha+\mathfrak E_\alpha u,
\qquad
\Omega_m^{3/2}
(\mathfrak Ff_\alpha+\mathfrak E_\alpha u)\in L^2.
}
\tag{37}
$$

The same right Clifford matrices pass through every map. Weighted analysis in (20) transports the existing source; (34) supplies the entire new source. In particular (37) applies with $f_\alpha=0$ to an actual physical eigenmultiplet. No Hamiltonian derivative of a source is taken.

The strong synthesis estimate in (13) remains an ordinary graph estimate. No additional three-halves weighted synthesis-error theorem is claimed or needed for (30), (34), or (37).

## Stopped-core support

For a final forest label, let

$$
Z^2=\sum_{\text{free center }v}|c_v|^2,
\qquad
S=\sum_{\text{stopped core }v}r_v^2,
\qquad
\rho_m^2=Z^2+S.
\tag{38}
$$

At the time a nontrivial leaf $v$ stops, its multiplier has support

$$
r_v^2\le4R_0^2+4\delta^2|z_{\rm stop}|^2.
\tag{39}
$$

Later operations multiply in $r_v$ but never integrate or change that stopped coordinate. They only remove their own fast variables. By (17), the total later squared-radius loss is at most $4N$. Thus on the composed analysis-kernel support,

$$
|z_{\rm stop}|^2\le\rho_m^2-r_v^2+4N.
\tag{40}
$$

Summing (39)--(40) over the stopped leaves, using at most $N$ such leaves and then $\delta^2=1/(64N)$, gives

$$
S\le4NR_0^2+\frac{\rho_m^2}{16}+\frac N4.
\tag{41}
$$

Since $\rho_m^2=Z^2+S$,

$$
\boxed{
S\le\frac{64}{15}NR_0^2+\frac{Z^2}{15}+\frac4{15}N
\le5NR_0^2+\frac{Z^2}{15}.
}
\tag{42}
$$

The last inequality uses $R_0\ge1$. These are support statements for the actual analyzed coefficient, obtained first by the gated kernel formula and then by bounded closure. They are not restrictions on arbitrary vectors in the ambient canonical coefficient domain.

Consequently, on $\eta=\mathfrak Fu$,

$$
R_0^2+Z^2\le\Omega_m^2
\le6NR_0^2+\frac{16}{15}Z^2.
\tag{43}
$$

The upper bound is the needed control of stopped cores by the free centers and a finite core scale. It does not assert a uniform two-sided comparison with $\sqrt{NR_0^2+Z^2}$ near the origin.

## First-moment equivalence

Let $u\in D(q_N)$ and $\eta=\mathfrak Fu$. Define the summed free-center first moment by

$$
\|Z^{1/2}\eta\|^2
=\sum_{\text{forest label}}\int Z\,|\eta|^2.
\tag{44}
$$

For each fixed $N,R_0$ it is also equivalent to finiteness of the sum of the individual center moments, since $Z\le\sum_v|c_v|\le\sqrt{N-1}\,Z$.

Weighted analysis shows that a finite physical first moment implies (44). Conversely, if (44) is finite, then (43) gives

$$
\|\Omega_m^{1/2}\eta\|
\le C\left(N^{1/4}R_0^{1/2}\|\eta\|
+\|Z^{1/2}\eta\|\right).
\tag{45}
$$

Reconstruct
$u=\mathfrak S\eta+(I-\mathfrak S\mathfrak F)u$.
The synthesis bound (20) and the finite defect (30) imply

$$
\boxed{
\begin{aligned}
\|\Omega_0^{1/2}u\|
\le C\bigl[
&\|Z^{1/2}\eta\|
+N^{1/4}R_0^{1/2}\|u\|\\
&+N^{7/2}\mathcal E_{N,R_0}(u)
\bigr].
\end{aligned}
}
\tag{46}
$$

Since $\Omega_0=(R_0^2+r_{\rm phys}^2)^{1/2}$ differs from the physical radius only by a bounded core scale, this proves

$$
\boxed{
r_{\rm phys}^{1/2}u\in L^2
\quad\Longleftrightarrow\quad
Z^{1/2}\mathfrak Fu\in L^2,
\qquad u\in D(q_N).
}
\tag{47}
$$

The result is an exact reduction of the moment question for the actual coefficients. It does not say that the free-center moment on the right is already finite.

## Mass-scale comparison and remaining propagation

The ordinary-domain comparison applies to (13) and (15), with

$$
\mathfrak G=\mathfrak F\mathfrak F^*,\qquad
\mathfrak q_t[\eta]
=\mathfrak q[\eta]+t\langle\eta,(I-\mathfrak G)\eta\rangle.
\tag{48}
$$

At $\lambda=N^{-1}$, set
$\Delta=\bar a\lambda+\bar b$,
$\beta_*=2\bar\kappa+2\bar\alpha/\sqrt\lambda$,
and $t=\lambda/\sqrt\Delta$ when $0<\Delta\le1$.
The bounded-penalty theorem gives the same normalized resolvent errors as in [Global comparison with a compatibility penalty](compatible-form-comparison.md), bounded by $\beta_*+2\Delta^{1/4}$ and $\beta_*+3\Delta^{1/4}/2$ in the two directions. In particular they tend to zero when

$$
R_0/N^{37/2}\longrightarrow\infty .
\tag{49}
$$

The adaptive construction adds the complete weighted equation (37) and the moment equivalence (47) to that ordinary comparison. All stopped physical Hamiltonians, the full bounded forest connection, and the compatibility kernel remain present. Their coupled propagation, including possible resonances at descendant point levels, is still required to prove the free-center moment in (47). Neither norm-resolvent control nor the weighted source alone determines the existence of positive point spectrum.

The fifteenth batch proves the actual rank-two propagation step in [Rank-two channel propagation](forest-channel-propagation.md), using explicit fast overlaps and the Gram range defect. For higher rank, [Ground-row geometry](ground-row-geometry.md) distinguishes short-range local stopping rows from the critical inherited dyadic row. Replacing the scalar weights by the [smooth spectral-cut frame](spectral-cut-frame.md) preserves this forest theorem and gives an inverse-square ground-row remainder on every fixed canonical product, including hierarchical centers. The actual cross-tree fast-fiber comparison and resonant child dynamics remain additional steps.
