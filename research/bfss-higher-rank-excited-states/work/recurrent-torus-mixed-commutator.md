# Recurrent torus mixed commutator

Date: 2026-10-16. Batch: 052. Status: a finite polynomial commutator estimate and a weighted minimal-domain consequence; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. Inputs are the [finite-order normal form](recurrent-torus-finite-order-normal-form.md), the [hyperbolic metric and wider-tube construction](recurrent-torus-wider-tube.md), and the [bounded logarithmic observable](recurrent-torus-quantum-gap.md). No previous coefficient certificate or Floquet calculation is rerun.

## Result

Fix the normal-form order $N$. A mixed Weyl polynomial of degree $j$, $3\le j\le N$, means one containing at least one unstable and at least one stable factor. On a genuine $(a,b)$ phase-space tube of radius $\rho$, its commutator with the normalized radial logarithm has the bound

$$
\left|\langle v,i[P_{j,\mathrm{mix}}^w,A_h]v\rangle\right|
\le C_N\frac{h\rho^{j-2}}{L}
\langle v,(D_h(U)+D_h(S_h))v\rangle
+C_N\frac{h^{3/2}\rho^{j-3}}{L}\|v\|^2,
\qquad L=\log(1/h).
\tag{1}
$$

Negligible localization errors against the source norm are understood as specified below. Thus the entire retained mixed polynomial contributes a relative $C_N\rho$ error to the positive hyperbolic commutator and an absolute $C_Nh^{3/2}/L$ error. This is an exact finite polynomial calculation, including the quantum contractions that can remove the last unstable or stable factor.

Write $Y=(s,c)$ for the twelve spectator configuration variables. For the actual observable localized only in the $(a,b)$ factor, the complete unnormalized coupling obeys

$$
\left|\left\langle u,
i\left[\sum_{r,s}Y_rY_s V_{rs},A_{\mathrm{actual}}\right]u
\right\rangle\right|
\le C_N\left(\frac{\sqrt h\rho}{L}+\frac h\rho+h^2\right)
\||Y|^2u\|\,\|u\|.
\tag{2}
$$

For $\rho=\varepsilon_N h^{1/(2N)}$, $N\ge4$ fixed, the first coefficient absorbs the other two for sufficiently small $h$. No restriction on spectator momentum is imposed. The estimate keeps every Clifford component.

The commutator identity extends to the actual minimal operator domain intersected with $\operatorname{Dom}(|Y|^2)$. Its proof uses the minimal–maximal adjoint pairing, rather than assuming a joint graph core for the operator and the weight.

## Logarithm and localization

In a local dual hyperbolic frame set $U=X$, $S_h=hD_X$, and

$$
F_h(t)=\log\frac{|t|^2+h}{|t|^2+1},\qquad
A_h=\frac{F_h(U)-F_h(S_h)}L,
\qquad
D_h(t)=\frac{|t|^2}{|t|^2+h}-\frac{|t|^2}{|t|^2+1}.
\tag{3}
$$

Both logarithms are defined by their separate functional calculi. Since $-L\le F_h\le0$, $\|A_h\|\le1$. The observable is scalar on the complete finite Clifford fiber. Orthogonal hyperbolic frame changes preserve it; the accepted adapted metric makes this definition compatible with the invariant connection and inherited holonomy.

All remaining $(a,b)$ normal variables, including longitudinal actions, are denoted by $Z$. They commute with $U,S_h$ in a local canonical frame. Smooth coefficients in the torus variables have degree zero. A polynomial word of degree $q$ in $(U,S_h,Z)$, sandwiched between phase cutoffs supported in $|w|\le C\rho$, has norm at most $C_q\rho^q$ when $h\le c\rho^2$.

The localization hypothesis in (1) is a nested phase cutoff, not a bound on a finite number of moments. Concretely, one may take $v=\chi_\rho^w v_0$, use larger cutoffs equal to one on its support, and keep an additional $O(h^M)\|v_0\|^2$ for every prescribed $M$. Here $\rho=\varepsilon h^\alpha$, $0<\alpha<1/2$, is fixed before $h\to0$. Constants and thresholds can depend on $\alpha,\varepsilon,N,M$.

The functions introduced below vary on the scale $\sqrt h$. Their action on a vector localized at the larger scale $\rho$ has leakage bounded by arbitrary powers of

$$
\delta=\frac{\sqrt h}{\rho}.
\tag{4}
$$

This follows by separated-support integration by parts, including polynomial weights. In particular the weighted vectors used in the proof are localized with a larger cutoff up to such errors. They are not asserted to have exact compact phase support.

## Finite polynomial proof

It suffices to consider a monomial

$$
m=U^\alpha S_h^\beta c(Z,\vartheta),
\qquad a=|\alpha|\ge1,\quad b=|\beta|\ge1,\quad
a+b+\deg c=j.
\tag{5}
$$

The Weyl commutator with a function of $U$ has an exact finite expansion containing only odd orders:

$$
i[m^w,F_h(U)]
=h\left(\partial_{S_h}m\cdot\partial_UF_h\right)^w
+\sum_{\substack{3\le k\le b\\ k\ \mathrm{odd}}}
h^k\sum_{|\nu|=k}c_\nu
\left((\partial_{S_h}^{\nu}m)(\partial_U^{\nu}F_h)\right)^w.
\tag{6}
$$

The real constants in the higher-order terms are irrelevant to the bounds. There is no infinite symbolic remainder in (6).

Define

$$
T_i(U)=U_i
\sqrt{\frac{1-h}{(|U|^2+h)(|U|^2+1)}}.
\tag{7}
$$

Then

$$
\sum_iT_i(U)^2=D_h(U),\qquad
U_j\partial_{U_i}F_h(U)=2T_j(U)T_i(U),\qquad
\|\partial^\ell T_i\|_\infty\le C_\ell h^{-\ell/2}.
\tag{8}
$$

Every monomial in the first term of (6) still contains an original unstable factor $U_j$. Removing this factor and the differentiated stable factor leaves a polynomial $p$ of degree $j-2$. Its symbol is therefore $2T_jpT_i$. Finite Weyl multiplication compares its operator with $2T_jp^wT_i$. The latter has the quadratic-form bound

$$
\left|\langle T_jv,p^wT_iv\rangle\right|
\le C_N\rho^{j-2}\|T_jv\|\,\|T_iv\|,
\tag{9}
$$

up to the stated nested-cutoff errors. Summing over indices gives the first term in (1) with $D_h(U)$.

In the comparison with $T_jp^wT_i$, a term with $\ell\ge1$ further quantum contractions has $\ell$ derivatives on the $T$ factors and loses $\ell$ stable factors from $p$. Including the initial factor $h$, it is bounded by

$$
C_N h^{1+\ell/2}\rho^{j-2-\ell}
=C_N h^{3/2}\rho^{j-3}\delta^{\ell-1}.
\tag{10}
$$

The finite polynomial has enough remaining stable factors whenever such a term occurs. Formula (10) includes contractions that remove the last original unstable factor after differentiating the logarithmic coefficient. Larger-cutoff leakage in (9), estimated to any desired power of $\delta$, gives the same allowed error or an arbitrarily small source-norm error.

For an odd order $k\ge3$ in (6), retain one distinguished original $U_j$ and write

$$
\partial_{S_h}^{\nu}m=U_jp_{j-k-1}.
$$

The elementary derivative estimate

$$
\left\|\partial^\ell\left(U_j\partial_U^\nu F_h(U)\right)\right\|_\infty
\le C_{k,\ell}h^{(1-k-\ell)/2}
\tag{11}
$$

also includes derivatives that kill this distinguished factor. Converting the operator of this product into the logarithmic coefficient followed by a polynomial operator is again finite. A term with $\ell$ additional contractions is bounded by

$$
C_Nh^{(k+\ell+1)/2}\rho^{j-k-\ell-1}
=C_Nh^{3/2}\rho^{j-3}\delta^{k+\ell-2}.
\tag{12}
$$

All exponents of the remaining polynomial degree are nonnegative. Since $\delta\le1$, (12) is within the second term of (1). Applying the same argument after exchanging $U$ and $S_h$ treats the other logarithm. Division by $L$ proves (1). Finite sums, smooth base coefficients, and finite matrix-valued center coefficients that commute with the hyperbolic variables cause only changes in $C_N$.

In particular, neither a critical semiclassical symbol class nor a claim that a retained mixed monomial stays mixed after every quantum contraction is needed.

## Exact spectator coupling

The finite-order normal form acts exclusively in the $(a,b)$ factor. The exact full operator has the product structure

$$
P_h=P_{ab,h}\otimes I+I\otimes P_{Y,h}
+\sum_{r,s}Y_rY_s V_{rs,h}+hF_{ab,h}+hF_Y
-\lambda R^{-4},\qquad h=R^{-3}.
\tag{13}
$$

The scalar coupling coefficients are operators in the $(a,b)$ factor. The Clifford summands are retained as full matrices; the observable acts as their scalar identity. Equation (13) is used to construct and commute the actual $(a,b)$ observable directly. It is not obtained by multiplying the unbounded spectator kinetic energy by an approximate Fourier-integral unitarity identity.

The stabilizer acts trivially on $Y$ and by nontrivial vector representations on every hyperbolic factor. Equivariance and the fixed first jet of the finite canonical map imply

$$
\partial_{U,S_h}V_{rs,N}(\vartheta,0)=0,
\qquad
|\partial_{U,S_h}V_{rs,N}(\vartheta,w)|\le C_N\rho
\quad (|w|\le C\rho).
\tag{14}
$$

The accepted heat representation of the logarithm gives, for an operator $B$ with localized commutators,

$$
\|[B,A_h]\|
\le\frac{C}{L\sqrt h}
\sum_i\left(\|[B,U_i]\|+\|[B,S_{h,i}]\|\right).
\tag{15}
$$

For a smooth fixed-order Weyl coefficient, its commutator with a linear coordinate is exactly $h$ times the corresponding derivative operator. Equations (14)–(15), with a cutoff equal to one on a larger tube, yield the interior bound

$$
\|[V_{rs,h},A_h]\|\le C_N\frac{\sqrt h\rho}{L}.
\tag{16}
$$

Here and below localized norms are meant. Smooth finite transfer errors of order $h^2$ contribute at most $C_Nh^2$ if estimated directly. Arbitrarily high-order localized errors can instead be retained before choosing $h$.

Let $\chi_{ab}$ be a properly supported scalar phase cutoff at scale $\rho$. Define the physical observable by pushing forward

$$
A_{\mathrm{actual}}=\chi_{ab}A_h\chi_{ab}
\tag{17}
$$

in the $(a,b)$ factor only, with the identity on the spectator factor and on the Clifford fiber. The physical pushforward is understood in (17). Its exact coupling commutator includes

$$
[V_{rs,h},\chi_{ab}]A_h\chi_{ab}
+\chi_{ab}[V_{rs,h},A_h]\chi_{ab}
+\chi_{ab}A_h[V_{rs,h},\chi_{ab}].
\tag{18}
$$

The first and last terms have norm at most $C_Nh/\rho$. There is no general tangency assertion for the Hamilton vector field of an individual coupling coefficient. Since every $Y_rY_s$ commutes with the entire observable, Cauchy–Schwarz applied to (18) proves (2).

For fixed $\rho=\varepsilon_Nh^{1/(2N)}$, $N\ge4$,

$$
\frac{h/\rho}{\sqrt h\rho/L}
=\frac{\sqrt h L}{\rho^2}\longrightarrow0,
\qquad
\frac{h^2}{\sqrt h\rho/L}\longrightarrow0.
\tag{19}
$$

Thus the shorter coefficient $C_N\sqrt h\rho/L$ is valid at the proposed broader scale, but omitting the cutoff term before specializing the scale would be incorrect.

Every spectator-only term in (13), including its indefinite kinetic energy and $hF_Y$, commutes exactly with (17). No bound on $D_Yu$ or cutoff in spectator momentum enters. The complete $hF_{ab,h}$ contributes at most

$$
C_N\left(\frac{h^{3/2}}L+\frac{h^2}\rho+h^2\right)\|u\|^2.
\tag{20}
$$

## Minimal-domain identity

Let $P_{\min}$ be the closure of the actual operator on inherited compact smooth covariant test vectors, and let $P_{\max}=P_{\min}^*$ in that sector. The bounded self-adjoint operator $A=A_{\mathrm{actual}}$ preserves the sector. Its distributional commutator has the form

$$
[P,A]=B_0+\sum_{r,s}Y_rY_sB_{rs},
\tag{21}
$$

where all $B$ are bounded operators acting only in the $(a,b)$ factor and on the finite fiber. Their bounds may depend on $h,\rho,N$. Proper support and the compact $(a,b)$ phase cutoff justify the distributional product identity.

Take

$$
u\in\operatorname{Dom}(P_{\min})\cap\operatorname{Dom}(|Y|^2).
\tag{22}
$$

Since $A$ commutes with the weight, $Au$ has finite weighted norm. More directly, (21) implies

$$
P(Au)=A(Pu)+[P,A]u\in L^2
\tag{23}
$$

as a distribution in the sector. Hence $Au\in\operatorname{Dom}(P_{\max})$. The adjoint pairing gives

$$
\langle Pu,Au\rangle=\langle u,P_{\max}Au\rangle,
\qquad
\left|\langle u,i[P,A]u\rangle\right|
\le2\|Pu\|\,\|Au\|.
\tag{24}
$$

Only the usual minimal-domain approximation of the first argument is needed. No approximation simultaneously convergent in the $P$ graph norm and the $|Y|^2$ norm is assumed. It is also unnecessary to prove $Au\in\operatorname{Dom}(P_{\min})$.

If the fourth configuration moment is infinite, the weighted estimate is interpreted with infinite right side and makes no assertion of exclusion. This does not alter the unweighted bounded-observable identity when its commutator is otherwise well defined.

## Weighted consequence

This section records how the new estimates enter the bounded-observable argument; the geometric normal form and the ordinary $(a,b)$ collar construction remain the accepted inputs. Let $\Gamma_{ab}$ cover the enlarged derivative support of $\chi_{ab}$. Its principal $(a,b)$ Hamiltonian is tangent to the torus, so the pure $(a,b)$ boundary form is bounded by

$$
C_Nh\|\Gamma_{ab}u\|^2+O(h^M)\|u\|^2.
\tag{25}
$$

Both factors in the boundary pairing can be localized to the enlarged collar because $\rho\gg\sqrt h$. Equation (2), rather than (25), handles the spectator-dependent boundary term.

The finite normal form leaves a scalar remainder of order $N+1$. Its hyperbolic derivative is $O_N(\rho^N)$, so (15) gives a commutator error $C_N\sqrt h\rho^N/L$. The mixed-polynomial estimate (1) absorbs into the positive quadratic form for sufficiently small $\rho$. The uncertainty estimate in the accepted logarithmic argument bounds that quadratic form below by a fixed multiple of $\|\chi_{ab}u\|^2$, once the upper fractions in (3) are bounded by $C\rho^2$.

Choose $\rho=\varepsilon_Nh^{1/(2N)}$, $N\ge4$, and then choose $\varepsilon_N>0$ sufficiently small. The remainder coefficient satisfies $\sqrt h\rho^N=\varepsilon_N^Nh$, and is absorbed. Equations (1)–(25) give

$$
\boxed{\quad
\|\chi_{ab}u\|^2
\le C_N\frac Lh\|P_hu\|\,\|u\|
+C_NL\|\Gamma_{ab}u\|^2
+C_N\frac{\rho}{\sqrt h}\||Y|^2u\|\,\|u\|
+o_N(1)\|u\|^2.
\quad}
\tag{26}
$$

The error tends to zero for fixed $N,\varepsilon_N$. The estimate is valid on (22) and retains the actual spectator kinetic energy, all spectator momenta, the exact biquadratic coupling, inherited covariance, and the full Clifford matrix.

For normalized candidates with $\|P_hu\|=o(h/L)$ and $\|\Gamma_{ab}u\|=o(L^{-1/2})$, positive inner $(a,b)$ mass therefore requires

$$
\||Y|^2u\|\ge c_N\frac{\sqrt h}{\rho}
=c_N\varepsilon_N^{-1}h^{1/2-1/(2N)}.
\tag{27}
$$

Equivalently, a uniformly small fourth-moment radius at the configuration scale $h^{1/4-1/(4N)}$ is incompatible with such mass and such a small collar. This is a weighted alternative, not a claim that a moment bound automatically follows from the minimal operator graph norm. It does not exclude candidates carrying the required spectator moment or collar mass, and it is not a global spectral gap.

All constants, tube radii, and small-$h$ thresholds in this note are quantified for each fixed $N$. A slow diagonal choice requires separately satisfying those thresholds; no uniform symbolic estimate as $N\to\infty$ is asserted here.
