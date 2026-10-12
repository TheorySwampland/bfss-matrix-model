# Spectral tree localization

## Result

A complete family of hierarchical spectral cuts can localize an actual BFSS eigenvector while retaining every color. The construction controls the sum of the localized full-operator form energies, rather than assuming that a commuting point cloud describes the state.

The eighth-batch [moving-block estimate](moving-block.md) uses this partition and the [relative frame geometry](tree-frame.md) to transfer the total canonical internal form energy at a stronger exterior radius. It retains the norm already present there; neither a positive exterior mass nor separately gauge-invariant internal fibers is assumed.

Write

$$
r^2=\sum_{i=1}^9\|X_i\|_{\mathrm{HS}}^2,
\qquad
\delta(X)^2=\sum_{i<j}\|[X_i,X_j]\|_{\mathrm{HS}}^2.
\tag{1}
$$

Fix $0<\tau<1/6$, put

$$
s(X)=\frac{\tau r}{N^{3/2}},
\tag{2}
$$

and consider the region

$$
\delta(X)\le \frac{s(X)^2}{256}.
\tag{3}
$$

There is a countable, locally finite quadratic partition $\{\chi_\alpha\}$ of this region, by gauge-invariant Lipschitz functions, with the following properties. The label $\alpha$ specifies fixed ranks and a binary tree of nested color subspaces. Every color belongs to exactly one final leaf.

* Each tree edge $v$ has a direction $i(v)\in\{1,\ldots,9\}$ and a genuine directional spectral gap $g_v\ge s$. If its children are $P_L,P_R$, then

    $$
    P_LX_{i(v)}P_R=0,
    \qquad
    \operatorname{dist}\!\left(
    \operatorname{spec}(P_LX_{i(v)}P_L),
    \operatorname{spec}(P_RX_{i(v)}P_R)
    \right)=g_v\ge s.
    \tag{4}
    $$

    Here spectra are taken on the indicated subspaces. The two spectral intervals are ordered. Descendant leaves across this edge inherit a directional spectral separation of at least $g_v$.

* For final leaves $a$ of ranks $n_a$, write

    $$
    B_i=\sum_aP_aX_iP_a,
    \qquad
    c_{ai}=\frac{\operatorname{Tr}(P_aX_i)}{n_a},
    \qquad
    Y_{ai}=P_aX_iP_a-c_{ai}P_a.
    $$

    Then

    $$
    \begin{aligned}
    &\sum_a\sum_i\|Y_{ai}\|_{\mathrm{HS}}^2
       \le 9N^3s^2=9\tau^2r^2,\\
    &\sum_i\|X_i-B_i\|_{\mathrm{HS}}^2
       \le\frac{36\delta^2}{s^2},\\
    &|c_a-c_b|\ge s\quad(a\ne b).
    \end{aligned}
    \tag{5}
    $$

    The partition is proper: it has at least two leaves. In particular, the centers retain at least

    $$
    \sum_an_a|c_a|^2
    \ge r^2\left(1-9\tau^2-\frac{36\tau^2}{256^2N^3}\right).
    \tag{6}
    $$

* The scalar partition has the pointwise IMS bound

    $$
    \boxed{\quad
    \sum_\alpha|\nabla_X\chi_\alpha|^2
    \le\frac{CN}{s^2}
    =\frac{C\tau^{-2}N^4}{r^2}.
    \quad}
    \tag{7}
    $$

All these cutoffs are homogeneous of degree zero. Their gradients are weak gradients, which suffice for the Hamiltonian form identity. The statement does not assert a bound for second derivatives or for an $L^2$ commutator source.

To turn (7) into an actual eigenstate statement, include a near-commutation gate and a radial exterior gate. Let $H_N\Psi=\varepsilon\Psi$, $\|\Psi\|=1$, and let $q_N$ be the physical Hamiltonian form. There are physical multipliers $\eta_\alpha$, supported in the charts above and in $r>R$, such that, with

$$
M=\sum_\alpha\|\eta_\alpha\Psi\|^2,
$$

one has

$$
\boxed{\quad
\sum_\alpha q_N(\eta_\alpha\Psi)
\le\varepsilon M+\frac{C\tau^{-4}N^6}{R^2}.
\quad}
\tag{8}
$$

The retained norm obeys

$$
\boxed{\quad
M\ge\Pr_\Psi\{r\ge2R\}
-C\tau^{-4}N^5\mathcal B_N(R/2),
\quad}
\tag{9}
$$

where, with $d_N=N^2-1$,

$$
\mathcal B_N(t)
=\frac{2N\varepsilon}{t^4}
 +\frac{48N\sqrt{Nd_N}}{t^3}
 +\frac{16N}{t^6}.
\tag{10}
$$

Consequently, throughout $0\le\varepsilon\le b/(2N)$, the sufficient scale

$$
\boxed{\quad R\gg\tau^{-2}N^{7/2}\quad}
\tag{11}
$$

makes the total localization error $o(N^{-1})$ and the loss in (9) $o(1)$. This statement also permits $\tau=\tau_N\downarrow0$. It preserves any norm already present beyond $2R$; it does not prove that the eigenstate has such exterior norm.

The final leaves are internal matrix blocks. Equation (5) bounds their *combined* internal radius relative to the ambient radius; it gives neither small internal diameter relative to a tree gap nor a common separating spatial direction. Thus these charts are not automatically charts of the scalar local-mass theorem in [local-mass-exclusion.md](local-mass-exclusion.md).

## Scalar spectral partition

Choose a smooth function $a:[0,1]\to[0,\pi/2]$, constant to all orders at its endpoints, with $a(0)=0$ and $a(1)=\pi/2$. Define nonnegative functions $u_k$, $k\ge0$, on $[0,\infty)$ as follows. Set $u_0(t)=1$ for $t\le1$. On $2^k\le t\le2^{k+1}$, let

$$
u_k(t)=\cos a(\log_2t-k),
\qquad
u_{k+1}(t)=\sin a(\log_2t-k),
\tag{12}
$$

and set the other functions to zero. Then

$$
\sum_{k\ge0}u_k(t)^2=1,
\qquad
\sum_{k\ge0}|u_k'(t)|^2
\le\frac{C\mathbf1_{\{t>1\}}}{t^2}.
\tag{13}
$$

The bin $k=0$ is the collision bin, supported on $t\le2$. Each bin $k\ge1$ is supported on $2^{k-1}\le t\le2^{k+1}$, and its multiplier vanishes for $t\le1$.

For a Hermitian matrix $S$ of rank $n$, order its eigenvalues and set

$$
g_j=\lambda_{j+1}(S)-\lambda_j(S),\qquad 1\le j<n.
$$

For a multi-index $\boldsymbol k=(k_1,\ldots,k_{n-1})$, define

$$
U_{\boldsymbol k}(S)=\prod_{j=1}^{n-1}u_{k_j}(g_j/s).
\tag{14}
$$

For fixed $s>0$, these functions form a quadratic partition. The tensor-product identity gives

$$
\sum_{\boldsymbol k}|\nabla U_{\boldsymbol k}|^2
=\sum_{j=1}^{n-1}\sum_k
  |\nabla u_k(g_j/s)|^2.
\tag{15}
$$

Every cross term vanishes because $\sum_ku_k\,du_k=0$. No factor equal to the number of multi-indices appears.

Each ordered eigenvalue gap is $\sqrt2$-Lipschitz in the Hilbert–Schmidt metric. Where the spectrum is simple, its gradient has squared norm exactly $2$. Thus, for fixed $s$,

$$
\sum_{\boldsymbol k}|\nabla U_{\boldsymbol k}|^2
\le C\sum_{j:g_j>s}g_j^{-2}
\le\frac{C(n-1)}{s^2}.
\tag{16}
$$

For the variable scale (2), the corresponding estimate is

$$
\sum_k|d u_k(g/s)|^2
\le C\mathbf1_{\{g>s\}}
\left(\frac{|dg|^2}{g^2}+\frac{|ds|^2}{s^2}\right).
\tag{17}
$$

Since $|\nabla s|/s=1/r$ and $s<r$, this retains the last bound in (16), up to a constant, whenever the derivative of $S$ with respect to the original variables is bounded.

The nonzero entries $k_j\ge1$ specify the cuts. The remaining collision gaps connect consecutive eigenvalues into interval blocks. A collision interval of rank $m$ has spectral diameter at most $2(m-1)s$. Across every selected boundary there is an actual gap of at least $s$. The selected boundaries can be organized into a binary tree, for example by splitting first at a boundary with the largest bin label, with a fixed rule for ties. A bin $k_j\ge1$ also records the individual scale $g_j\asymp 2^{k_j}s$; the construction does not force all gaps to be comparable.

## Pinching estimate

Let $T=(T_1,\ldots,T_9)$ be a tuple acting on a direct sum of current blocks. Select one coordinate $S=T_i$ and apply the preceding gap partition within each current block. On one branch, let $\mathcal P$ denote pinching onto the resulting spectral intervals, and set

$$
B_j=\mathcal P T_j,
\qquad
U_j=T_j-B_j,
\qquad
\delta_T^2=\sum_{j<k}\|[T_j,T_k]\|_{\mathrm{HS}}^2.
$$

Because every omitted matrix element crosses a selected gap of at least $s$,

$$
u^2:=\sum_j\|U_j\|_{\mathrm{HS}}^2
\le\frac{\sum_j\|[S,T_j]\|_{\mathrm{HS}}^2}{s^2}
\le\frac{\delta_T^2}{s^2}.
\tag{18}
$$

The compressed commutator identity is

$$
[B_j,B_k]
=\mathcal P[T_j,T_k]-\mathcal P[U_j,U_k].
$$

Using $\|[U_j,U_k]\|_{\mathrm{HS}}\le2\|U_j\|_{\mathrm{HS}}\|U_k\|_{\mathrm{HS}}$ gives

$$
\boxed{\quad
\delta_B\le\delta_T+\sqrt2\,\frac{\delta_T^2}{s^2}.
\quad}
\tag{19}
$$

This estimate uses the total Hilbert–Schmidt norm over all current blocks and does not acquire a factor equal to their number.

There is also a derivative estimate that avoids a factor $r/s$. Work in the intrinsic spectral connection of the current interval decomposition. In an eigenbasis of $S$, its off-block infinitesimal generator has entries

$$
K_{ab}=\frac{(dS)_{ab}}{\lambda_b-\lambda_a}
\quad\text{between different selected intervals},
\qquad K_{ab}=0\quad\text{within each interval}.
\tag{20}
$$

Signs depend on the choice of moving frame and do not affect any estimate. The generator is anti-Hermitian and satisfies

$$
\|K\|_{\mathrm{HS}}\le s^{-1}\|dS\|_{\mathrm{HS}}.
$$

The covariant differential of the pinched tuple is $\mathcal P(dT+[T,K])$. Its block-diagonal correction only uses the off-block tuple $U$; hence

$$
\begin{aligned}
\|\nabla B\|_{\mathrm{HS}}
&\le\|dT\|_{\mathrm{HS}}+2u\|K\|_{\mathrm{HS}}\\
&\le\left(1+\frac{2\delta_T}{s^2}\right)
\|dT\|_{\mathrm{HS}}.
\end{aligned}
\tag{21}
$$

In the last line $S$ is one component of $T$. The norm on tuple differentials is the Euclidean sum of the component Hilbert–Schmidt norms. Eigenvalue differentials are insensitive to the choice of connection, so (21) is exactly the bound needed when pulling back the next scalar spectral partition.

This is where approximate commutation is used in controlling derivatives: the changing spectral subspace couples to $U$, whose size is $\delta_T/s$, rather than to the full size $r$ of $T$.

## Nine-stage hierarchy

Start with the whole color space. At stage $i=1,\ldots,9$, apply the scalar gap partition to the compression of $X_i$ in every current block, then pinch all nine coordinates onto the refined blocks. Keep every interval, including collision intervals. A branch records the bin labels and all intervening ranks. After stage nine it determines the final leaf decomposition.

At a fixed configuration, $s(X)$ is the same scale at all nine stages. If (3) holds, induction in (19) gives

$$
\delta_i\le2\delta\qquad(0\le i\le9).
\tag{22}
$$

For example, the bootstrap bound $\delta_i\le2\delta$ yields total growth at most $36\sqrt2\,\delta^2/s^2<\delta$. Equation (21) then bounds the differential distortion of the entire sequence by

$$
\prod_{i=0}^8\left(1+\frac{2\delta_i}{s^2}\right)
\le\exp(36\delta/s^2)<2.
\tag{23}
$$

There are only nine stages, even if the binary color tree is very unbalanced. At a given stage the number of consecutive gaps in all current blocks is at most $N-1$. Combining (15), (17), and (23) gives a stage cost at most $CN/s^2$.

If $\xi_\beta$ is an ancestor multiplier and $\{U_{\beta\gamma}\}_\gamma$ is its next quadratic partition, then

$$
\sum_\gamma|\nabla(\xi_\beta U_{\beta\gamma})|^2
=|\nabla\xi_\beta|^2
+\xi_\beta^2\sum_\gamma|\nabla U_{\beta\gamma}|^2.
\tag{24}
$$

Summing over the ancestor branches and the nine stages proves (7). This argument also proves the more informative shell budget obtained by retaining the factors $g_j^{-2}\mathbf1_{\{g_j>s\}}$ in (16)–(17), instead of replacing them by $s^{-2}$. The budget weights the state only on actual transition shells of the selected gap scales.

The rank of a projection does not change inside a branch. A selected boundary has a gap at least $s$, so its spectral projection is smooth on an open neighborhood of the support of that branch. Degeneracies within an uncut collision interval do not affect that projection. Ordered eigenvalues themselves remain Lipschitz, which is sufficient for (15)–(24). At a place where a branch ceases to apply, the ancestor multiplier vanishes before the relevant gap can close. Extending the multiplied descendant functions by zero therefore introduces no jump. Overlapping branches, with different fixed ranks, are combined by the quadratic partition; no differentiation of a rank-changing projection is being asserted.

At stage $i$, a new collision interval of rank $m$ has $X_i$-spectral width at most $2(m-1)s\le2Ns$. Every later leaf is a subspace of this interval. Compression preserves the upper and lower bounds of a Hermitian operator, so each final $P_aX_iP_a$ still has width at most $2Ns$. The variance bound for numbers in an interval then gives

$$
\sum_i\|Y_{ai}\|_{\mathrm{HS}}^2
\le9n_aN^2s^2.
\tag{25}
$$

Summing proves the first part of (5). Successive pinchings are orthogonal projections onto nested subspaces in Hilbert–Schmidt space. The removed tuples are therefore orthogonal between stages. Equations (18) and (22) yield

$$
\sum_i\|X_i-B_i\|_{\mathrm{HS}}^2
\le\sum_{j=0}^8\frac{\delta_j^2}{s^2}
\le\frac{36\delta^2}{s^2}.
\tag{26}
$$

At the first edge separating two final leaves, both later compressed spectra remain inside the two original ordered spectral intervals. This proves (4) and the last line of (5). Orthogonality also gives the exact variance identity

$$
r^2=\sum_an_a|c_a|^2
+\sum_{a,i}\|Y_{ai}\|_{\mathrm{HS}}^2
+\sum_i\|X_i-B_i\|_{\mathrm{HS}}^2,
\tag{27}
$$

which proves (6). If there were only one leaf, (25) would say $r^2\le9\tau^2r^2$, impossible for $r>0$ and $\tau<1/6$. Thus every branch is proper.

## Rank telescope for the spectral connection

The tree also gives an explicit budget for the relative spectral-projector derivatives. This is separate from the scalar IMS density.

At a node $v$ with child ranks $n_L,n_R$, use the relative connection inside the parent subspace. In the current coordinate eigenbasis, its infinitesimal generator only contains the entries joining the two children. The squared Hilbert–Schmidt norm of its derivative map, traced over an orthonormal Hermitian basis for the splitting coordinate, is

$$
\|K_v\|_{\mathrm{HS\,map}}^2
=2\sum_{a\in L,\,b\in R}
\frac1{(\lambda_a-\lambda_b)^2}
\le\frac{2n_Ln_R}{g_v^2}.
\tag{28}
$$

The pullback to the original physical coordinates costs at most the square of (23). Each off-diagonal color-matrix component belongs to the first tree edge separating its two final leaf subspaces. Equivalently,

$$
\sum_{v\,\mathrm{internal}}n_L(v)n_R(v)
=\frac12\left(N^2-\sum_an_a^2\right).
\tag{29}
$$

It follows that the assembled relative connection has the bound

$$
\boxed{\quad
\sum_v\|K_v\|_{\mathrm{HS\,map},X}^2
\le C\sum_v\frac{n_L(v)n_R(v)}{g_v^2}
\le\frac{C\left(N^2-\sum_an_a^2\right)}{s^2}.
\quad}
\tag{30}
$$

Keeping $g_v$ rather than $s$ gives a genuinely multiscale estimate. There is no factor proportional to the depth of an unbalanced binary tree. The connection is relative to each parent: separately summing derivatives of every full ancestor and descendant projector would count some motions repeatedly. No estimate for an arbitrary choice of bases inside the final leaves is claimed.

Equation (29) is a rank telescope for the geometry and its derivative cost. It does not identify the localized full BFSS energy with a sum of internal block energies.

## Eigenstate identity and near-commutation gate

Let $\zeta_R(r)$ be a smooth radial function equal to zero for $r\le R$, equal to one for $r\ge2R$, with $|\zeta_R'|\le C/R$. Choose smooth nonnegative functions $A,B$ on $[0,\infty)$ satisfying

$$
A^2+B^2=1,
\qquad
A(t)=1\quad(t\le1/512),
\qquad
A(t)=0\quad(t\ge1/256).
\tag{31}
$$

They can be obtained as the cosine and sine of a fixed smooth transition angle. Put

$$
G(X)=A\!\left(\frac{\delta(X)}{s(X)^2}\right),
\qquad
\eta_\alpha=\zeta_RG\chi_\alpha,
\qquad
\eta_{\mathrm{bad}}=\zeta_RB\!\left(\frac\delta{s^2}\right).
\tag{32}
$$

The support of $G$ is contained in the region where the nine-stage estimates hold. The product $G\chi_\alpha$ is extended by zero beyond that region. A radial complementary multiplier completes these to a partition of the whole configuration space. All multipliers except the radial factors are homogeneous of degree zero and gauge invariant.

The polynomial commutator map has the rank-independent derivative bound

$$
|\nabla_X\delta|\le Cr.
\tag{33}
$$

One can obtain this by differentiating each commutator and using $\|[U,V]\|_{\mathrm{HS}}\le2\|U\|_{\mathrm{HS}}\|V\|_{\mathrm{HS}}$. Thus, on the transition support in (31),

$$
|\nabla G|^2+
\left|\nabla B\!\left(\frac\delta{s^2}\right)\right|^2
\le\frac{C\tau^{-4}N^6}{r^2}.
\tag{34}
$$

In particular, no global radius moment is needed. Multiplication by $\zeta_R$ places this entire budget below $C\tau^{-4}N^6/R^2$.

For every real physical Lipschitz multiplier $f$ with bounded gradient, the exact eigenstate identity is

$$
q_N(f\Psi)=\varepsilon\|f\Psi\|^2
+\frac12\int|\nabla f|^2|\Psi|^2.
\tag{35}
$$

The identity follows from the physical charge product rule, or by testing the eigenvalue equation with $f^2\Psi$ and exhausting by compact radial cutoffs. It does not require separate global kinetic, quartic-potential, or radius moments.

For the good charts, the exact summed gradient expression is

$$
\sum_\alpha|\nabla\eta_\alpha|^2
=|\nabla(\zeta_RG)|^2
+\zeta_R^2G^2\sum_\alpha|\nabla\chi_\alpha|^2.
\tag{36}
$$

Combining (7), (34), and (35) proves (8). More explicitly,

$$
\sum_\alpha q_N(\eta_\alpha\Psi)
=\varepsilon M+
\frac12\int\left[
|\nabla(\zeta_RG)|^2
+\zeta_R^2G^2\sum_\alpha|\nabla\chi_\alpha|^2
\right]|\Psi|^2.
\tag{37}
$$

Retaining (16)–(17) and (24) inside this formula yields a summed, state-weighted shell budget at every selected gap scale. Replacing all transition-shell masses by one is only the conservative bound (8).

For any subset $\mathcal I$ of the good chart labels, nonnegativity gives

$$
\sum_{\alpha\in\mathcal I}q_N(\eta_\alpha\Psi)
\le\varepsilon M+\frac{C\tau^{-4}N^6}{R^2}.
\tag{38}
$$

Hence a subset retaining squared norm $m>0$ contains a nonzero chart vector with Rayleigh quotient at most

$$
\frac{\varepsilon M+C\tau^{-4}N^6/R^2}{m}.
\tag{39}
$$

This selection concerns form energy. It does not provide the small $L^2$ residual required by the scalar Schur localization theorem.

To obtain (9), use the exterior commutator estimate from [cluster-geometry.md](cluster-geometry.md). For $A_i=\sqrt N X_i/r$, it states

$$
\int_{r\ge2t}\eta(A)^2|\Psi|^2\le\mathcal B_N(t),
\qquad
\eta(A)^2=\frac{N\delta(X)^2}{r^4}.
\tag{40}
$$

If $G\ne1$, then

$$
\frac\delta{s^2}>\frac1{512}
\quad\Longrightarrow\quad
\eta(A)^2>\frac{\tau^4}{512^2N^5}.
\tag{41}
$$

Markov's inequality on $r\ge R$ therefore bounds the removed squared norm by $512^2\tau^{-4}N^5\mathcal B_N(R/2)$, proving (9). For $\varepsilon\le b/(2N)$, its leading term is $C\tau^{-4}N^{15/2}/R^3$. Condition (11) makes this and the IMS error tend to zero at the stated scales.

The bad component also has a controlled actual form energy:

$$
q_N(\eta_{\mathrm{bad}}\Psi)
\le\varepsilon\|\eta_{\mathrm{bad}}\Psi\|^2
+\frac{C\tau^{-4}N^6}{R^2}.
\tag{42}
$$

Thus at (11), its norm is $o(1)$ and its form energy is $o(N^{-1})$. This is stronger than merely knowing that a pointwise geometric bad set has small probability.

Because the complete angular partition is homogeneous of degree zero, it is also compatible with the exact cancellation of the common total-dilation angular source in [annulus-exhaustion.md](annulus-exhaustion.md). This observation does not remove chart-dependent dilation corrections or replace the Schur source by a charge-form source.

## Natural-scale tradeoff

For a final rank-$n$ leaf, the directly proved bound is

$$
r_n\le3Ns\sqrt n.
\tag{43}
$$

To force this below a fixed fraction of the internal natural radius $n^{5/6}$ using (43), one would need

$$
s\lesssim\frac{n^{1/3}}N.
\tag{44}
$$

At that choice, the universal scalar IMS bound $CN/s^2$ is of order at least $N^3/n^{2/3}$ as a *budget*, which is $N^{7/3}$ for macroscopic leaves. It is far from the desired mass-window scale $N^{-1}$. The near-commutation gate can be still more expensive.

This is a precise failure of the state-independent IMS estimate to push every retained block below its natural scale. It is not a lower bound on the actual state-weighted IMS cost: the transition shells might have very small eigenstate probability. Establishing that exceptional smallness, or replacing the crude budget by an internal-energy argument, would require new dynamical information.

Finally, (35) controls full localized BFSS forms. It does not prove

$$
\sum_a q_{n_a}^{\mathrm{internal}}(\eta_\alpha\Psi)
\le q_N(\eta_\alpha\Psi)+o(N^{-1}).
\tag{45}
$$

The off-block fermions, their fast-mode cancellation, and the moving-subspace connection enter such an inequality. The rank telescope (29)–(30) bounds one geometric input, but cannot supply the missing operator comparison. All-color exterior localization with small total IMS cost is therefore established; positive internal-channel energy accounting and retention of exterior eigenstate norm remain the substantive open steps.
