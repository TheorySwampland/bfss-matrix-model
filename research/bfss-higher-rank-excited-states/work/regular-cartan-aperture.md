# Regular Cartan aperture

Date: 2026-10-23. Batch: 094. Status: explicit operator-norm outgoing propagation for an entire regular eighteen-dimensional Cartan aperture, with full Clifford multiplicity, Weyl covariance, initial localization and Hilbert–Schmidt bounds. The aperture has infinite rank. Combined with the actual physical comparison in [complete singleton radiation](su3-complete-singleton-radiation.md), it gives a small upper error for a specified component of the unchanged filtered observation. The complementary component remains explicit and uncontrolled.

The unit [ENTRY](../ENTRY.md) was read fully, together with the current [STATUS](../STATUS.md). The calculation below is new free Cartan propagation. It uses no child singlet preparation, radial profile, harmonic cutoff, finite frame or earlier coefficient recalculation. Physical reconstruction constants belong to the companion construction.

## Whole coefficient aperture

Use trace-orthogonal Cartan coordinates

$$
\mathcal A=\{(a_1,a_2,a_3)\in(\mathbb R^9)^3:
a_1+a_2+a_3=0\}\simeq\mathbb R^{18},
\qquad |A|^2=\sum_i|a_i|^2.
\tag{1}
$$

The root maps are $\alpha_{ij}A=a_i-a_j$ and have operator norm $\sqrt2$. Fix a unit $u\in\mathbb R^9$ and set

$$
e=(u/\sqrt2,0,-u/\sqrt2),\qquad
|e|=1,\qquad
\min_{i<j}|\alpha_{ij}e|=1/\sqrt2.
\tag{2}
$$

Let $\mathcal F$ be the complete regular neutral Clifford module, $\dim\mathcal F=2^{16}$. The free Hamiltonian and any fixed physical free charge are

$$
K=-\tfrac12\Delta_A,\qquad S^2=K,
\qquad S(p)^2=\tfrac12|p|^2I.
\tag{3}
$$

Initially work on $L^2(\mathcal A;\mathcal F)$; the exact Weyl restriction is imposed below. Choose

$$
r_0\ge2^{400},\qquad
0<\ell\le r_0/1024,\qquad
A_0=r_0e,\qquad
p_0=\sqrt{3/2}\,e,\qquad
\delta=2^{-12}.
\tag{4}
$$

Let $\mathcal Q$ be an eighteen-dimensional cube of side $\ell$, centered at $A_0$, and let $0\le\chi\le1$ be supported in $\mathcal Q$. The sharp choice $\chi=\mathbf1_{\mathcal Q}$ is allowed: no derivative is taken on this right-hand factor.

For an explicit momentum cutoff, set $\zeta(s)=1$ for $|s|\le1/2$, $\zeta(s)=0$ for $|s|\ge1$, and on the transition put

$$
\zeta(s)=1-c_{24}\int_0^{2|s|-1}v^{24}(1-v)^{24}\,dv,
\qquad c_{24}=\frac{49!}{(24!)^2}<2^{54}.
\tag{5}
$$

This is a compact $C^{24}$ plateau. In fixed orthonormal Cartan coordinates define

$$
m(p)=\prod_{\nu=1}^{18}
\zeta\!\left(\frac{p_\nu-(p_0)_\nu}{\delta}\right),
\qquad B=m(D)\chi.
\tag{6}
$$

The order in (6) gives an exact compact momentum support while retaining every input in the spatial cube. In particular

$$
\|B\|\le1,\qquad
\mathbf1_I(K)B=B,\qquad
I=[3/4-1/128,3/4+1/128],
\qquad \|S^jB\|\le1\quad(0\le j\le3).
\tag{7}
$$

Indeed $|p-p_0|\le\sqrt{18}\,\delta$, so $|p|<5/4$ and the kinetic-energy deviation from $3/4$ is less than $1/128$.

## Escaping regular geometry

Put $R_t=r_0+t$ and define the moving good tube

$$
\mathcal G_t=\left\{
|A-(r_0+\sqrt{3/2}\,t)e|<R_t/8
\right\}.
\tag{8}
$$

Every classical path starting in $\mathcal Q$ with momentum in $\operatorname{supp}m$ lies strictly inside this tube. More explicitly,

$$
|y-A_0|\le\sqrt{18}\,\ell/2<r_0/256,
\qquad |p-p_0|<1/256.
\tag{9}
$$

Their total deviation from the center ray is less than $R_t/256$.

For every $A\in\mathcal G_t$,

$$
\frac78R_t\le |A|\le\frac{11}{8}R_t,\qquad
\min_{i<j}|\alpha_{ij}A|
\ge\frac{3\sqrt2}{8}R_t>\frac14|A|.
\tag{10}
$$

Thus the whole tube stays a fixed distance from every collision wall, while all three root separations and the total radius grow linearly.

## Kernel estimate

For $0\le j\le3$, the kernel of $e^{-itK}S^jB$ is

$$
\mathcal K_{t,j}(x,y)
=\frac{\chi(y)}{(2\pi)^{18}}
\int e^{i[(x-y)\cdot p-t|p|^2/2]}
S(p)^j m(p)\,dp.
\tag{11}
$$

The relevant estimates, on the whole input Hilbert space, are

$$
\boxed{
\begin{aligned}
\|\mathbf1_{\mathcal G_t^c}e^{-itK}S^jB\|
&\le\min\{1,\ 2^{812}\ell^9R_t^{-15}\},\\
\|\mathbf1_{\mathcal G_t^c}e^{-itK}S^jB\|_{\rm HS}
&\le2^{820}\ell^9R_t^{-15},
\qquad 0\le j\le3.
\end{aligned}}
\tag{12}
$$

Here is an explicit constant accounting. The polynomial in (5) has coefficient absolute sum $2^{24}$ before integration. Consequently, for $1\le k\le24$,

$$
\|\zeta^{(k)}\|_\infty
\le2^{k+78}48^{k-1},
\qquad
\max_{\nu,\ 0\le k\le24}
\|\partial_{p_\nu}^k m\|_\infty\le2^{519}.
\tag{13}
$$

The scale $\delta^{-k}=2^{12k}$ is included in the last bound. The first three single-coordinate derivatives of $S(p)^j$, $j\le3$, have norm at most four on $|p|<5/4$, and higher derivatives vanish. The Leibniz sum is bounded by $4(1+24+276+2024)<2^{14}$. Hence every required single-coordinate derivative of $S(p)^jm(p)$ is bounded by $2^{534}$.

If $x\notin\mathcal G_t$ and $y\in\mathcal Q$, let $z=x-y-tp_0$. Then $|z|\ge R_t/16$. Choose a coordinate $\nu$ with $|z_\nu|\ge|z|/\sqrt{18}$. For the phase in (11),

$$
|\partial_{p_\nu}\phi|
\ge\left(\frac29-\frac1{256}\right)|z|
>\frac15|z|,
\qquad
\frac{t}{|\partial_{p_\nu}\phi|}\le80.
\tag{14}
$$

The coordinate can depend on $(x,y,t)$; only a pointwise kernel estimate is being made. For a quadratic phase, twenty-four integrations by parts have coefficient magnitudes

$$
c_{24,k}=\frac{(24+k)!}{2^k k!(24-k)!},
\qquad
\sum_{k=0}^{24}c_{24,k}80^k
\le25(48\cdot80)^{24}<2^{293}.
\tag{15}
$$

The terms multiply $\partial_{p_\nu}^{24-k}(S^jm)\,
t^k/(\partial_{p_\nu}\phi)^{24+k}$. Endpoint terms vanish by the compact $C^{24}$ cutoff. Since $R_t+|z|\le17|z|$, the denominator replacement costs at most $85^{24}<2^{154}$. Finally the momentum support has volume $(2\delta)^{18}=2^{-198}$. Thus

$$
\|\mathcal K_{t,j}(x,y)\|_{\mathcal F\to\mathcal F}
\le2^{800}\mathbf1_{\mathcal Q}(y)
(R_t+|x-y-tp_0|)^{-24},
\qquad x\notin\mathcal G_t.
\tag{16}
$$

No stationary-phase remainder or angular estimate is used.

For $k=24,48$,

$$
\int_{\mathbb R^{18}}(1+|z|)^{-k}\,dz<2^{23}.
\tag{17}
$$

For example split at $|z|=1$, use the radial integrals $1/18$ and $1/(k-18)$, and bound $|S^{17}|\le18\cdot2^{18}<2^{23}$. The Schur bounds for (16) are $2^{823}R_t^{-6}$ and $2^{800}\ell^{18}R_t^{-24}$; their geometric mean proves the operator estimate in (12). Squaring the kernel, integrating in $x,y$, and multiplying by $\dim\mathcal F=2^{16}$ proves the Hilbert–Schmidt estimate. All Clifford and spatial multiplicities are included.

## Weyl aperture

Let $U_w$, $w\in W\simeq S_3$, be the actual unitary Weyl action on the complete free coefficient, including its neutral Clifford action and vacuum convention. Form

$$
\widetilde B=\sum_{w\in W}U_wBU_w^{-1},
\qquad
\mathcal B=\widetilde B|_{\mathscr H_{\rm W}},
\tag{18}
$$

where $\mathscr H_{\rm W}$ is the physical Weyl-equivariant free channel.

The distinct centers $wA_0$ have mutual distance at least $r_0$, and the distinct $wp_0$ have mutual distance at least $\sqrt{3/2}$. The spatial cubes are therefore disjoint, as are the momentum supports. The summands in (18) have orthogonal input supports and orthogonal output momentum supports. It follows that $\widetilde B$ is a contraction, commutes with the Weyl action, and restricts to the physical channel without losing any Clifford component.

Let $\mathcal G_t^{\rm W}=\bigcup_w w\mathcal G_t$. Restriction to its complement is bounded by the estimate for each individual tube. Orthogonal input supports give a factor at most $\sqrt6$ in the Hilbert–Schmidt estimate, and a finite fixed factor also bounds the operator norm. The following convenient common envelope suffices:

$$
\boxed{
\|\mathbf1_{(\mathcal G_t^{\rm W})^c}
e^{-itK}S^j\mathcal B\|,
\quad
\|\mathbf1_{(\mathcal G_t^{\rm W})^c}
e^{-itK}S^j\mathcal B\|_{\rm HS}
\le2^{830}\ell^9R_t^{-15}.
}
\tag{19}
$$

The total operator norm remains at most one. The charge is gauge invariant, so the Weyl action commutes with $S$ in this calculation.

## Actual weight and wall

Set $a_0=r_0/16$, $r=|A|$, and use the exterior weight

$$
w_{a_0}=\mathbf1_{\{r\ge2a_0\}}r^{-3/2}.
\tag{20}
$$

A convenient set containing the static radial collar and every regular-shape collar with root ratio at most $1/4$ is

$$
\mathcal E_{a_0}
=\{2a_0\le r\le3a_0\}
\cup
\{r\ge2a_0,\ \min_{i<j}|\alpha_{ij}A|\le r/4\}.
\tag{21}
$$

By (10), $\mathcal E_{a_0}$ lies in $(\mathcal G_t^{\rm W})^c$ for every $t\ge0$. On the good tube $r^{-3/2}\le2R_t^{-3/2}$; on the remaining exterior region it is at most $2^5r_0^{-3/2}$. Consequently

$$
\|w_{a_0}e^{-itK}S^j\mathcal B\|
\le2R_t^{-3/2}
+2^{835}\ell^9r_0^{-3/2}R_t^{-15}.
\tag{22}
$$

Also $r^{-1}\le8/r_0$ on the entire collar. Integrating the two explicit powers gives

$$
\boxed{
\begin{aligned}
\int_0^\infty
\|w_{a_0}e^{-itK}S^j\mathcal B\|\,dt
&\le2^{10}r_0^{-1/2},\\
\int_0^\infty
\|\mathbf1_{\mathcal E_{a_0}}r^{-1}
e^{-itK}S^j\mathcal B\|\,dt
&\le2^{850}\ell^9r_0^{-15}
\le2^{850}r_0^{-6},
\qquad 0\le j\le3.
\end{aligned}}
\tag{23}
$$

For the first inequality, the bad contribution is at most $2^{835}\ell^9r_0^{-31/2}/14$, which is absorbed using $\ell\le r_0/1024$ and $r_0\ge2^{400}$. These are integrals of operator norms on the whole channel, with no finite-rank or individual-vector qualification.

Replacing the first unit bound in (22) by $\|\mathcal B\|_{\rm HS}$ also gives the useful Hilbert–Schmidt version

$$
\int_0^\infty
\|w_{a_0}e^{-itK}S^j\mathcal B\|_{\rm HS}\,dt
\le4r_0^{-1/2}\|\mathcal B\|_{\rm HS}
+2^{835}\ell^9r_0^{-31/2}.
\tag{24}
$$

The second line of (23) holds in Hilbert–Schmidt norm with the same envelope.

## Initial localization and phase volume

Choose a Weyl-invariant scalar cutoff $\eta$ equal to one on $\mathcal G_0^{\rm W}$ and supported in the union of balls of radius $r_0/4$ centered at the $wA_0$, with $|\nabla\eta|\le2^8/r_0$. These support balls are disjoint. Throughout their union,

$$
3r_0/4\le r\le5r_0/4,\qquad
\min_{i<j}|\alpha_{ij}A|
\ge r_0/(2\sqrt2)>r/4.
\tag{25}
$$

Thus $\eta$ is supported entirely in the actual regular region. Equation (19) at time zero gives, in both operator and Hilbert–Schmidt norms,

$$
\boxed{
\|(1-\eta)S^j\mathcal B\|
\le2^{850}\ell^9r_0^{-15},\qquad
\|[S,\eta]\mathcal B\|
\le2^{858}\ell^9r_0^{-16}.
}
\tag{26}
$$

The commutator estimate uses its actual first-order scalar product rule and the fact that its gradient support lies outside $\mathcal G_0^{\rm W}$.

The exact unsymmetrized phase-volume norm is

$$
\|B\|_{\rm HS}
=(2\pi)^{-9}2^8\|m\|_{L^2(\mathbb R^{18})}
\|\chi\|_{L^2(\mathbb R^{18})}
\le2^{-91}\ell^9.
\tag{27}
$$

The full Weyl aperture therefore obeys

$$
\boxed{
\|\mathcal B\|_{\rm HS}\le2^{-89}\ell^9,
\qquad
\ell=2^{12}\ \Longrightarrow\
\|\mathcal B\|_{\rm HS}<2^{20}.
}
\tag{28}
$$

This is a Hilbert–Schmidt operator with infinite rank. For example, when $\chi=\mathbf1_{\mathcal Q}$ and $m$ is nonzero on its open plateau, the Fourier kernel contains infinitely many linearly independent restrictions of plane waves to $\mathcal Q$. A finite-rank representation would contradict their linear independence on an open cube. The Weyl construction pairs disjoint input cubes and output momentum cones, so the same infinite-rank property holds on the physical channel.

The choice $\ell=2^{12}$ bounds phase volume without choosing a radial, child, angular or Clifford basis. Wide cubes, including $\ell$ proportional to $r_0$, retain the same operator propagation estimate (23), but their Hilbert–Schmidt size grows as $\ell^9$.

## Upper error for an actual component

Keep the unchanged physical operator $\mathcal A=F(H)P$, with $P$ the complete Dirichlet observation at radius $2^{6019}+2^{14}$ and $F(E)=E e^{-(E-3/4)^2}$. Suppose the actual regular reconstruction and wave operator give

$$
C=J\eta\mathcal B,\qquad
\|W_{\rm reg}\mathcal B-C\|\le\varepsilon_{\rm ap},
\qquad \|C\|_{\rm HS}\le\|\mathcal B\|_{\rm HS}.
\tag{29}
$$

The compact physical output lies in $B_{3r_0}$. The [complete singleton construction](su3-complete-singleton-radiation.md) supplies this comparison, with the numerical physical charge lift, its bounded physical spectral cutoff and the propagation estimate (23).

The following is an exact basis-free decomposition of the actual filtered observation:

$$
\mathcal A_{\rm ap}=F(H)CC^*P,\qquad
\mathcal A_{\rm rem}=F(H)(I-CC^*)P,\qquad
\mathcal A=\mathcal A_{\rm ap}+\mathcal A_{\rm rem}.
\tag{30}
$$

The aperture operator $CC^*$ is a positive contraction; it is not asserted to be a projection or an exhaustive observation. Intertwining gives the explicit radiation approximation

$$
\mathcal R_{\rm ap}
=W_{\rm reg}F(K)\mathcal B C^*P.
\tag{31}
$$

Since $\|F(H)\|\le1$, equations (29)–(31) give the actual upper error

$$
\boxed{
\|\mathcal A_{\rm ap}-\mathcal R_{\rm ap}\|_{\rm HS}
\le\varepsilon_{\rm ap}\|\mathcal B\|_{\rm HS},
\qquad
\|(1-P_{\rm rad,reg})\mathcal A_{\rm ap}\|_{\rm HS}
\le\varepsilon_{\rm ap}\|\mathcal B\|_{\rm HS}.
}
\tag{32}
$$

Here $P_{\rm rad,reg}$ is the reducing projection onto the physical regular radiation range. There is no factor $\sqrt{\operatorname{rank}P}$: the Hilbert–Schmidt factor is the explicit aperture phase volume.

At $r_0=2^{6016}$ and $\ell=2^{12}$, the companion comparison $\varepsilon_{\rm ap}\le2^{260}r_0^{-1/2}=2^{-2748}$ and (28) imply

$$
\boxed{
\|(1-P_{\rm rad,reg})\mathcal A_{\rm ap}\|_{\rm HS}
<2^{-2728},
\qquad
\|(1-P_{\rm rad,reg})\mathcal A_{\rm ap}\|_{\rm HS}^2
<2^{-5456}.
}
\tag{33}
$$

This is an absolute upper bound for a specified component selected by an infinite-rank aperture. The component itself has finite rank because its right factor is the unchanged finite-rank $P$. The estimate neither bounds $\mathcal A_{\rm rem}$ nor reaches the full observation's target. The exact omitted term $F(H)(I-CC^*)P$ is the remaining coverage obligation; no global point-spectrum conclusion follows.
