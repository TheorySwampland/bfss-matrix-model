# Binary ground retained remainder

Date: 2026-10-25. Batch: 102. The [entry](../ENTRY.md), current batch-101 result and next-step item 2 were read, together with the [fifth-order normal form](binary-fifth-order-normal-form.md) and [ground force domain](binary-ground-force-domain.md). This note replaces the unspecified child-Schwartz seminorm in the retained remainder by an explicit ground-source envelope. It does not construct the separate bounded physical reconstruction or normalize an unbounded differential Gram.

Put $\rho=\langle B\rangle$, $F=\nabla U$ and let $G$ denote the complete finite SU(2) ground projection with center Clifford spectators. For a fixed smooth invariant cutoff $\chi_K(B)=\chi(\rho/K)$, the retained finite-source remainder after the displayed fifth-order normal form satisfies

$$
\boxed{
\|\mathcal R^{\mathrm{ret}}_{R,J}\,a_{R,k}\chi_KG\|
\le C_{J,P,\epsilon}\,\mathfrak C_{J}(a)
\left[R^{-6}+R^{-7}(1+K^{3/2+\epsilon})\right],
\qquad K\le cR.
}
\tag{1}
$$

Here $J$ is any prescribed finite depth, taken beyond order seven; $a_{R,k}(C)=e^{ik\cdot C}R^{-9/2}a(C/R)$ has a fixed annular support and $|k|\le P$. The finite center graph $\mathfrak C_J$ contains ordinary derivatives of $a$ only. The input can be entangled with the finite ground and center Clifford spaces. Every child output is retained.

The operator $\mathcal R^{\mathrm{ret}}_{R,J}$ consists of the actual retained finite jet through depth $J$, the Taylor remainders of its coefficient functions on the small child cone, and the ordered finite commutator remainder from the stated normal-form generators. The exact quadratic vacuum tail is included. The still deeper complementary graph error is a different source. In particular (1) is not obtained by substituting $\chi_KG$ into an unspecified Schwartz bound, or by taking an infinite differential-operator expansion.

For $K=R^\alpha$, any fixed $0<\alpha<1$ permits $\epsilon>0$ with $\alpha(3/2+\epsilon)<2$, and (1) is $o(R^{-5})$. At $\alpha=7/8$ one may take, for example, $0<\epsilon<1/14$, giving a bound $O(R^{-6}+R^{-91/16+7\epsilon/8})$. The Hamiltonian cutoff source and normalization of the physical reconstruction are separate; (1) does not estimate either by itself.

## Uniform coefficient region

Work on a fixed center annulus with $m=\sqrt{3/2}|C|\asymp R$ and $|B|\le c m$, where $c>0$ is fixed and sufficiently small. Keep the actual quadratic fast section and its complementary inverse exact in $\beta=B/m$. The normal projection, Kato isometry, magnetic Hessian square root and separated Dirac projections are analytic matrix functions on this cone. Their fixed derivatives and the fixed normal oscillator moments needed at depth $J$ have uniform bounds.

The scalar child potential cancels before the massive inverse is used:

$$
(H_{f,Q}+U+V_F)X-X(U+V_F)
=H_{f,Q}X+[V_F,X]
\tag{2}
$$

for a multiplication column $X$. For a differential column, the remaining $[U,X]$ is its actual differential commutator, discussed below. Thus the size $U=O(K^4)$ is never compared with the fast gap as a diagonal perturbation. The common neutral $V_F$ has size $O(K)$, so the complementary matrix Sylvester inverse retains its uniform $C/m$ bound on the cone. No child spectral inverse is taken.

The finite fast-coordinate expansion of the exact metric and density is controlled in the same fixed Gaussian moment norms. A fixed normal cutoff gives a Gaussian-small source after taking finitely many moments. None of these statements requires constants uniform in $J$; $J$ is fixed before $R$ tends to infinity.

## Quadratic vacuum tail

Let $E_q(C,B)$ be the actual quadratic boson/fermion vacuum-energy difference. It is analytic in $B/m$, homogeneous as $m$ times a function of $B/m$, and even under child sign reversal. Let $E_q^{\le6}$ denote its Taylor polynomial through child degree six. The exact remainder $\mathcal V_q=E_q-E_q^{\le6}$ has the uniform Hessian bound

$$
\|\partial_B^2\mathcal V_q(C,B)\|
\le C m^{-7}|B|^6.
\tag{3}
$$

The missing degree-seven term is zero by the actual child-sign symmetry. The estimate in (3) follows from the analytic matrix functions with the degree-eight Taylor remainder; it is uniform on a smaller fixed cone.

Every commuting SU(2) tuple has rank at most one as a $3\times9$ real matrix. On such a tuple the two separated fast root sectors have equal boson and fermion frequencies, hence $E_q=0$ exactly. Each homogeneous Taylor coefficient also vanishes there. Moreover the full first derivative vanishes on the rank-one set. Tangent derivatives differentiate the identically zero function, while the stabilizer rotating the two orthogonal child-color directions has no invariant linear normal covector. This argument also applies to $\mathcal V_q$; at the origin it follows from its Taylor order.

Let $B_0$ be the best rank-one approximation to $B$. If $\lambda_1\ge\lambda_2\ge\lambda_3\ge0$ are the eigenvalues of $BB^{\mathsf T}$, then

$$
\operatorname{dist}(B,\operatorname{rank}\le1)^2=\lambda_2+\lambda_3,
\qquad
U=\lambda_1\lambda_2+\lambda_1\lambda_3+\lambda_2\lambda_3
\ge\frac{|B|^2}{3}(\lambda_2+\lambda_3).
\tag{4}
$$

The segment joining $B_0$ to $B$ stays in the same cone and has norm at most $|B|$. Taylor's formula about $B_0$, using both zero value and zero first derivative there, therefore proves the actual multiplier estimate

$$
\boxed{|\mathcal V_q(C,B)|\le C m^{-7}\rho^4U(B).}
\tag{5}
$$

This factor is essential. A generic $m^{-7}\rho^8$ estimate would give a substantially worse ground cutoff restriction. No eighth-order coefficient is computed or inferred from the known sixth-order coefficient.

## Finite differential filtration

For a coefficient multiplying a child derivative of order $j$, give $B$ degree one and $p_B$ degree two. Center momenta are bounded by the fixed carrier graph. At inverse-mass order $m^{-n}$, the scalar quadratic-fast and kinetic sector has

$$
d+2j\le n+1,
\tag{6}
$$

where $d$ is its polynomial child degree. Analytic coefficients in $B/m$ are expanded only to the finite degree needed for this estimate; their remainders have the same bounds on the cone. Lower ordering terms decrease the degree in (6).

Here is the source proof of this filtration. The bare derivative source is $m^{-1}p$, its graph begins with $m^{-2}p$, and its retained return begins with $m^{-3}p^2$. The off-diagonal metric source begins with $m^{-3}p^2$, with graph $m^{-4}p^2$. A principal kinetic commutator replaces one coordinate derivative of a coefficient by one momentum, raising the weighted degree by one. The following positive fast inverse contributes $m^{-1}$. A derivative of an analytic coefficient instead supplies an extra $m^{-1}$ and is better.

In the actual common-potential commutator,

$$
[U,a(B)p_B^\gamma]
=\sum_{1\le|\nu|\le\min(4,|\gamma|)}
c_{\gamma,\nu}\,a(B)(\partial^\nu U)p_B^{\gamma-\nu},
\tag{7}
$$

the highest degree is the $|\nu|=1$ term: one momentum of degree two is replaced by $F$ of degree three. Its degree likewise rises by one and is paid by the next fast inverse. Terms with $|\nu|\ge2$ lose at least three degrees relative to that principal term. The common-$V_F$ matrix commutator has degree one, and its differential commutators are smaller. Finite Riccati products and the positive-Gram polynomial preserve these inequalities. The true gauge and density vertices begin later and do not worsen (6).

There are useful strict deficits beyond (6). The first nonlinear retained static source, including the Yukawa/gauge/scalar-geometric and ordinary derivative sources, begins at $m^{-2}$ with child degree zero. Its force-free static coefficients consequently have

$$
d\le n-2.
\tag{8}
$$

The neutral-bilinear linear-momentum connection begins at $m^{-4}$, so its coefficient has $d\le n-4$. A neutral-quartic connection begins still later. The first nonlinear quadratic-momentum coefficient begins at order six. These are source valuations, independent of the numerical values of the completed fifth-order coefficients.

## Static common-force family

The common-$U$ terms require more than the coarse degree inequality (6). Their static high-degree part carries at least two undifferentiated force factors. The reason is visible before any estimate: a scalar momentum-return word starts with at least two momentum factors. At principal differential degree, a $U$ commutator removes one momentum and supplies one $F$. A kinetic differentiation that differentiates an existing $F$ removes at most one undifferentiated force but creates a new momentum. To finish with no momentum, that newly created momentum requires another $U$ commutator and another force. If there are $t$ principal kinetic steps, a word starting with two momenta needs $t+2$ force replacements; at most $t$ force factors can have been differentiated away. At least two remain.

Words starting with more momenta retain at least as many force factors. Derivatives of the other coefficient factors do not weaken the count. Nonprincipal commutator and ordering terms lose at least three weighted degrees and enter the regular class (8). A nonlinear or neutral-bilinear seed already has that deficit. This separates the potentially dangerous static family from the regular sources without treating $U$ as a bounded perturbation of the fast gap.

Using $|\partial^\nu F|\le C_\nu\rho^{3-|\nu|}$, the high-degree static force family at order $n$ is bounded by

$$
\boxed{C_n m^{-n}\rho^{n-5}|F|^2,\qquad n\ge6.}
\tag{9}
$$

This is an upper envelope, not a claim that every displayed order has a nonzero coefficient. At order six the multiplier $\rho|F|^2$ already acts on the ground space without a growing cutoff norm.

## Remaining momentum class

At order six, the scalar diagonal quadratic coefficients have no cubic child jet: their quadratic-fast source is even in $B$. The scalar mixed center/child block is odd, so its possible third jet is

$$
O(m^{-6}\rho^3p_Cp_B).
\tag{10}
$$

Only one child derivative remains in (10). Its lower ordered terms have smaller child weight. The other possible order-six classes are regular static multipliers of degree at most four, neutral-bilinear coefficients of size $m^{-6}\rho^2p$, the nonlinear $m^{-6}p^2$ coefficient, and the force family (9). Scalar odd total momentum is excluded by the actual fixed-frame antiunitary parity, not by ignoring one of its sources.

Beginning at order seven, the largest scalar quadratic child coefficient has the envelope $m^{-7}\rho^4p_B^2$. Higher Taylor terms add powers of $\rho/m$. Momentum degree four can first occur at order seven. For every still higher finite derivative order, (6) supplies the needed maximum child weight. The scalar odd-momentum cancellation and the strict nonlinear deficits prevent an order-six coefficient with an uncontrolled high derivative.

The explicit normal-form generators do not worsen these classes. The leading scalar generator has child degree three and prefactor $m^{-3}$; its commutator adds zero weighted child degree while adding three inverse powers. The cubic vector generator has degree five and prefactor $m^{-5}$; its principal commutator adds only two degrees. The neutral quadratic generators add at most two degrees with the same five inverse powers. Center derivatives add an inverse radius. Their finite commutator remainders therefore remain within (6), (8) and (9), with the larger deficits just stated. Smooth invariant generator cutoffs may be placed on larger fixed multiples of $K$; their derivatives lower the corresponding child degree.

## Ground estimate

Use the actual [derivative envelope](binary-ground-derivative-envelope.md). Its ordinary derivative thresholds are

$$
\sigma_j=\left(\frac92,4,\frac52,2,\frac12\right)
\quad(j=0,\ldots,4),
\qquad
\rho^{s-2(j-4)}\partial^jG\in L^2
\quad(j>4,\ s<1/2).
\tag{11}
$$

Together with $\rho^s|F|^2G\in L^2$ for $s<3/2$, these make every order-six class above uniformly bounded on $\chi_KG$. A convenient dominating finite order-six graph is

$$
\|\rho^4\chi_KG\|+
\|\rho^3\nabla(\chi_KG)\|+
\|\nabla^2(\chi_KG)\|+
\|\rho|F|^2\chi_KG\|.
\tag{12}
$$

The largest order-seven costs are

$$
\|\rho^4U\chi_KG\|+
\|\rho^4\nabla^2(\chi_KG)\|
\le C_\epsilon(1+K^{3/2+\epsilon}).
\tag{13}
$$

The other displayed costs are smaller: $\rho^2|F|^2$ and a regular degree-five multiplier cost at most $K^{1/2+\epsilon}$, while unweighted fourth derivatives are bounded.

For higher orders, the quadratic-momentum bound $d\le n-3$ and (11) give at most $K^{n-11/2+\epsilon}$. After multiplying by $m^{-n}$ this is the order-seven bound in (13) times $(K/m)^{n-7}$. The regular static and force families have the smaller cost $K^{n-13/2+\epsilon}$. For $j\ge4$, the tame derivative bound and (6) give at most $K^{n-15/2+\epsilon}$. The $j=3$ and linear-momentum classes are smaller as well. These statements apply at each prescribed finite order; the uniform analytic coefficient remainders supply the corresponding geometric factor on the cone. They prove (1), with constants depending on the fixed depth and the finite center graph.

## Physical reconstruction boundary

The estimate proved here is the retained coefficient estimate. It does not by itself control $H_3J-JH_{\rm can}$, a child cutoff commutator, or the exact positive normalization of a differential reconstruction. The formal cone count can guide a deep graph, but it is not a substitute for a bounded normalization argument. A supplemental momentum cutoff and bounded positive Gram must retain all cap commutators and their high-derivative tails; the common-$U$ cancellation (2) must occur before any fast inverse is bounded.

The [separate ground fast-graph comparison](binary-ground-fast-graph-comparison.md) supplies that physical realization and the proper radial cutoff source. Equation (1) is its retained-source input, with explicit full-output child weights and no ground-output reprojection. No child continuous inverse, invariant propagated ground window, long-time estimate or point-spectrum conclusion follows here. The new finite source classification and force-factor tail estimate await independent review.
