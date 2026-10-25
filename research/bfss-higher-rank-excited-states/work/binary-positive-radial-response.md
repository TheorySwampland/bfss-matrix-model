# Binary positive radial response

Date: 2026-10-25. Batch: 106. The [entry](../ENTRY.md) was read fully, together with the current exterior-join task. The actual positive response and its proper cutoffs can be chosen as smooth functions of the center radius, with one center derivative costing one inverse radius in every fixed child source norm. The regularization derivatives are retained through analytic resolvent bounds. The resulting unitary has an exact noncommuting center connection, including the changing response, cutoff derivatives and radial measure term. This supplies a single exterior coefficient family without introducing a dyadic center collar. It does not by itself establish the physical exterior reconstruction or its propagator comparison. These deductions await independent review.

## Radial family

Let $P$ be a fixed finite sum of complete positive physical SU(2) point eigenspaces, $Q=1-P$, and $H_P=H|_P$. Retain the entire child and center Clifford carrier. The full source and regularized response are

$$
S=Q\mathcal MP,
\qquad
X_\delta=\sum_{e\in\sigma(H_P)}
(H-e-i\delta)^{-1}Q\mathcal MP_e,
\qquad
HX_\delta-X_\delta H_P=S+i\delta X_\delta.
\tag{1}
$$

Here $H=H_2$ and $\mathcal M=(|\nabla U|^2+V_F(\nabla U))/4$. The [positive response domain](binary-positive-response-domain.md) and [proper response localization](binary-positive-response-localization.md) are the inputs. Every norm below maps the finite input space $P$ into the full physical child space, unless an operator on that full space is explicitly displayed.

For the actual center radius $r=|C|\ge r_0$, choose

$$
\delta(r)=r^{-q},
\qquad K(r)=r^\alpha,
\qquad \Lambda(r)=r^{2\alpha},
\qquad
0<q<\alpha\le\frac14.
\tag{2}
$$

The lower radius $r_0$ is fixed and sufficiently large. The estimates hold throughout this one exterior, with no piecewise constant radius parameter. A smooth extension inside $r_0$ is possible but is not assigned any smallness estimate here.

For integers $s,k\ge0$, write

$$
p_{s,k}(u)=\sum_{|\gamma|\le k}\|\rho^s\partial_B^\gamma u\|,
\qquad \rho=\langle B\rangle.
\tag{3}
$$

The principal derivative bounds to be proved are

$$
\boxed{
\begin{aligned}
p_{s,k}\bigl(\partial_C^\mu X_{\delta(r)}\bigr)
&\le C_{\mu,s,k}\,r^{-|\mu|}
\delta(r)^{-(s+2k+1/2)},\\
\|\rho^s\mathcal M\partial_C^\mu X_{\delta(r)}\|
&\le C_{\mu,s}\,r^{-|\mu|}
\delta(r)^{-(s+7/2)}.
\end{aligned}}
\tag{4}
$$

The constants depend on the fixed window and the indicated finite orders. No uniformity over increasing child energy or over all seminorm orders is claimed.

## Analytic regularization derivative

Fix a real $0<\delta\le\delta_0$. Allow the regularization variable $\zeta$ to be complex in $|\zeta-\delta|\le\delta/4$. Each spectral parameter $e+i\zeta$ then has imaginary part between $3\delta/4$ and $5\delta/4$, and real part within $\delta/4$ of $e$. The proof of the [response estimate](binary-positive-response-domain.md#unweighted-response-and-physical-charge) is uniform on this disk. Its continuous part uses the same compact positive-energy LAP; the other point eigenvalues remain separated after decreasing $\delta_0$ once. The source is orthogonal to $P_e$ throughout, so shifting the real spectral center does not restore its removed pole.

The charge-weight argument and the actual bosonic graph identity therefore give, uniformly on this disk,

$$
p_{s,k}(X_\zeta)\le C_{s,k}\delta^{-(s+2k+1/2)},
\qquad
\|\rho^s\mathcal MX_\zeta\|
\le C_s\delta^{-(s+7/2)}.
\tag{5}
$$

These are holomorphic maps into the indicated weighted graph spaces. To justify that assertion without an unproved domain interchange, test their distributional child derivatives and multipliers against compact smooth vectors. The resulting scalar functions are holomorphic because the ordinary resolvent is holomorphic. Their locally uniform graph bounds (5) then give weak, hence strong, Banach-valued holomorphy. Equivalently one may use the closed weighted differential and multiplication graphs.

Banach-valued Cauchy estimates now prove, for every fixed $j\ge0$,

$$
\boxed{
\begin{aligned}
p_{s,k}(\partial_\delta^jX_\delta)
&\le C_{j,s,k}\delta^{-(j+s+2k+1/2)},\\
\|\rho^s\mathcal M\partial_\delta^jX_\delta\|
&\le C_{j,s}\delta^{-(j+s+7/2)}.
\end{aligned}}
\tag{6}
$$

The stronger first- and second-child-derivative estimates from the response note likewise acquire exactly the additional factor $\delta^{-j}$. In ordinary operator notation the actual derivative is

$$
\partial_\delta^jX_\delta
=i^j j!\sum_e(H-e-i\delta)^{-j-1}Q\mathcal MP_e.
\tag{7}
$$

It is not replaced by a derivative of a frozen eigenspace or by a continuous inverse at $\delta=0$.

Since $\partial_C^\nu\delta(r)=O(\delta(r)r^{-|\nu|})$, every chain-rule term of order $|\mu|$ has $j$ derivatives of $\delta$, a product of size $O(\delta^j r^{-|\mu|})$, and $\partial_\delta^jX_\delta$. Equation (6) proves (4). For example,

$$
\begin{aligned}
\partial_rX_{\delta(r)}&=\delta'\partial_\delta X_\delta,
&\delta'&=-q\delta/r,\\
\partial_r^2X_{\delta(r)}
&=(\delta')^2\partial_\delta^2X_\delta
+\delta''\partial_\delta X_\delta,
&\delta''&=q(q+1)\delta/r^2.
\end{aligned}
\tag{8}
$$

Both regularization terms in the second line have the same inverse-radius order.

## Moving proper cutoff

Use the same radial child cutoffs as in the localization note and define on this exterior

$$
T(C)=\chi_{2K(r)}\,\Theta_{\Lambda(r)}\,\chi_{K(r)},
\qquad
\Theta_\Lambda=\vartheta(p_B/\Lambda),
\qquad
Y(C)=QT(C)X_{\delta(r)}.
\tag{9}
$$

Each $T(C)$ is a proper, bounded phase localization preserving the physical symmetries. Its moving-scale derivatives are actual operators. For $c=1,2$,

$$
\begin{aligned}
\partial_r\chi_{cK(r)}(B)
&=-\frac\alpha r
\left[y\cdot\nabla\chi(y)\right]_{y=B/(cK(r))},\\
\partial_r\Theta_{\Lambda(r)}
&=-\frac{2\alpha}{r}
\left[\xi\cdot\nabla\vartheta(\xi)\right]_{\xi=p_B/\Lambda(r)}.
\end{aligned}
\tag{10}
$$

The product rule retains all three terms in $T_r$, and all nine ordered product-rule terms in $T_{rr}$. Higher center derivatives are finite combinations of the same normalized cutoff symbols, with overall cost $r^{-|\mu|}$. Thus $\|\partial_C^\mu T(C)\|\le C_\mu r^{-|\mu|}$. Whenever $|\mu|>0$, at least one factor is supported in a spatial or momentum transition.

Put

$$
G_N(r)=(K(r)\delta(r))^{-N}
+(\Lambda(r)\delta(r)^2)^{-N}
=r^{-N(\alpha-q)}+r^{-2N(\alpha-q)}.
\tag{11}
$$

The localization proof, now combined with (4), yields the differentiated estimates

$$
\boxed{
\begin{aligned}
p_{s,k}\!\left(\partial_C^\mu
\bigl[(T(C)-I)X_{\delta(r)}\bigr]\right)
&\le C_{\mu,s,k,N}r^{-|\mu|}
\delta(r)^{-(s+2k+1/2)}G_N(r),\\
p_{s,k}\!\left((\partial_C^\mu T(C))
\partial_C^\nu X_{\delta(r)}\right)
&\le C_{\mu,\nu,s,k,N}r^{-|\mu|-|\nu|}
\delta(r)^{-(s+2k+1/2)}G_N(r),
\quad |\mu|>0.
\end{aligned}}
\tag{12}
$$

To see the second assertion, a differentiated inner position factor is supported at child radius comparable to $K$ and has the same arbitrary moment gain as before. A differentiated momentum factor has transition support at $\Lambda$ and gains arbitrary powers of $(\Lambda\delta^2)^{-1}$. If only the outer position factor is differentiated, replace the intervening momentum cap by $I+(\Theta_\Lambda-I)$: the identity term vanishes on the inner cutoff support, while the other term has the same momentum gain. Product rules and any fixed child derivative add only their already displayed source costs. This argument includes derivatives of both $K$ and $\Lambda$ rather than treating their moving plateaus as fixed.

For every fixed set of derivative indices and every $L>0$, the quantities in (12) are $O(r^{-L})$, by taking $N$ sufficiently large. In what follows, “rapid” means precisely this statement in every fixed child source seminorm and finite center derivative order.

## Center current and exact subtraction

The complete first two radial response derivatives are

$$
\begin{aligned}
Y_r&=Q\bigl(T_rX+T\delta'\partial_\delta X\bigr),\\
Y_{rr}&=Q\bigl(T_{rr}X+2T_r\delta'\partial_\delta X
+T[(\delta')^2\partial_\delta^2X
+\delta''\partial_\delta X]\bigr),
\end{aligned}
\tag{13}
$$

where every factor is evaluated at the actual radius. Consequently $Y-X$ is rapid after all finite center derivatives, and

$$
\|\partial_C^\mu Y(C)\|
\le C_\mu r^{-|\mu|+q/2},
\qquad
\|\rho^s\mathcal M\partial_C^\mu Y(C)\|
\le C_{\mu,s}r^{-|\mu|+q(s+7/2)}+O(r^{-L}).
\tag{14}
$$

More generally $p_{s,k}(\partial_C^\mu Y)$ obeys (4), up to a rapid error. The full point subtraction is

$$
Y-TX=-PTX=-P(T-I)X.
\tag{15}
$$

It is rapid with all these derivatives. Thus $TX$ is properly supported at child radius at most $4K(r)$, while the exactly complementary $Y$ also has the explicit small Schwartz point tail (15). It is not declared compactly supported. The complement $Q$ keeps the entire continuous child spectrum.

The child equation retains its radius-dependent regularization source:

$$
\boxed{
HY-YH_P=S+i\delta(r)Y+E(C),
\qquad E(C)=Q(T-I)S+Q[H,T]X.
}
\tag{16}
$$

Here $E(C)$ and every finite center derivative are rapid in all fixed child source norms. This includes the literal spatial currents and the complete polynomial momentum commutators from the localization note, now differentiated by (10). In particular, differentiation of the non-negligible term $i\delta(r)Y$ gives the full product rule; its order-$|\mu|$ norm is $O(r^{-|\mu|-q/2})$.

For a smooth compact exterior coefficient $f(C)\in\operatorname{Ran}P$, the moving-cutoff part of the center current is exactly

$$
\begin{aligned}
[T_C,T](Xf)
={}&-T_rX\,\partial_rf
-T_rX_r f
-\frac12\left(T_{rr}+\frac8rT_r\right)Xf.
\end{aligned}
\tag{17}
$$

Every coefficient in (17) is rapid by (12). In each fixed child source norm it is bounded pointwise by $C_Lr^{-L}(|f|+|\nabla_Cf|)$, for every $L$. The factor $8/r$ is the actual nine-dimensional center radial measure term.

The genuine response current is different and is retained:

$$
\boxed{
[T_C,Y]f
=-Y_r\partial_rf
-\frac12\left(Y_{rr}+\frac8rY_r\right)f,
\qquad
\|[T_C,Y]f\|_{\rm child}
\le C\left(r^{-1+q/2}|\nabla_Cf|
+r^{-2+q/2}|f|\right).
}
\tag{18}
$$

Thus only the moving cutoff tails are rapid. Derivatives of the actual nonreal response still contribute to the physical center current.

## Radius-dependent unitary connection

Define bounded full-child self-adjoint operators

$$
B(C)=i\bigl(Y(C)-Y(C)^*\bigr),
\qquad
a(C)=m(C)^{-5}=(3/2)^{-5/2}r^{-5},
\qquad
G(C)=a(C)B(C),
\qquad U(C)=e^{iG(C)}.
\tag{19}
$$

The full multiplier and Hamiltonian products are legitimate by (14) and (16). In particular

$$
\|\partial_C^\mu B(C)\|\le C_\mu r^{-|\mu|+q/2},
\qquad
\|\partial_C^\mu[\mathcal M,B(C)]\|
\le C_\mu r^{-|\mu|+7q/2},
\tag{20}
$$

and the exact child commutator is

$$
i[H,B]=-(S+S^*)-\delta B-(E+E^*).
\tag{21}
$$

For $|\mu|>0$, the derivative of the first term on the right vanishes. The remaining commutator derivative has norm $O(r^{-|\mu|-q/2})$ plus a rapid error. Thus no $\partial_\delta$ source is discarded in passing to the moving generator.

Equations (14) and (19) imply

$$
\|\partial_C^\mu G(C)\|
\le C_\mu r^{-5-|\mu|+q/2}.
\tag{22}
$$

In particular $G_r=a'B+aB_r$, with $a'=-5a/r$, while $B_r$ contains both terms of the first line of (13). The contribution $aB_r$ has the same inverse-radius order as $a'B$. It cannot be replaced by zero.

The operators $G(C)$ and $\partial_jG(C)$ need not commute. The exact Hermitian connection is

$$
\boxed{
A_j(C)=-iU(C)^*\partial_jU(C)
=\int_0^1 e^{-isG(C)}\bigl(\partial_jG(C)\bigr)e^{isG(C)}\,ds.
}
\tag{23}
$$

Consequently

$$
\begin{aligned}
\|A_j(C)\|&\le C r^{-6+q/2},\\
\|\partial_kA_j(C)\|
&\le\|\partial_k\partial_jG\|
+\|\partial_kG\|\,\|\partial_jG\|
\le C r^{-7+q/2},\\
\left\|\sum_jA_j(C)^2\right\|&\le C r^{-12+q}.
\end{aligned}
\tag{24}
$$

These estimates follow by differentiating the unitary integral: the derivative of $e^{\pm isG}$ has norm at most $s\|\partial_kG\|$. All higher finite center derivatives likewise cost one inverse radius each. A useful quantitative comparison, without commuting the factors, is

$$
\|A_j-\partial_jG\|
\le\|G\|\,\|\partial_jG\|
\le C r^{-11+q}.
\tag{25}
$$

The complete center kinetic transformation is therefore

$$
\boxed{
U^*T_CU
=\frac12\sum_j(p_{C,j}+A_j)^2
=T_C+\sum_jA_jp_{C,j}
-\frac i2\sum_j\partial_jA_j
+\frac12\sum_jA_j^2.
}
\tag{26}
$$

Because $G$ is a radial operator family, $A_j=(C_j/r)A_r$ with

$$
A_r=\int_0^1 e^{-isG}G_re^{isG}\,ds,
\qquad
\sum_j\partial_jA_j=A_r'+\frac8rA_r,
\qquad
\sum_jA_j^2=A_r^2.
\tag{27}
$$

Thus (26) includes the differentiated response connection, its noncommuting correction, the radial measure term and the square. On smooth exterior coefficients its source norm is bounded pointwise by

$$
\|(U^*T_CU-T_C)f\|_{\rm child}
\le C\left[r^{-6+q/2}|\nabla_Cf|
+\left(r^{-7+q/2}+r^{-12+q}\right)|f|\right].
\tag{28}
$$

The identities hold first on compact smooth exterior coefficients with the stated child domains. The bounded connection and its derivatives, together with the actual-domain commutators (20)–(21), permit the corresponding closed-form realization. This is an exact connection formula, not an assumption that the varying finite-rank generators commute.

The small response amplitude also survives every fixed child source norm on the prepared input:

$$
\boxed{
\begin{aligned}
p_{s,k}\bigl(\partial_C^\mu[(U-I)P]\bigr)
&\le C_{\mu,s,k}r^{-5-|\mu|}
\delta(r)^{-(s+2k+1/2)},\\
\|\mathcal M\partial_C^\mu[(U-I)P]\|
&\le C_\mu r^{-5-|\mu|}\delta(r)^{-7/2}.
\end{aligned}}
\tag{29}
$$

Indeed $B=i(Y-Y^*)$ has finite Schwartz range, and its operator norm into each indicated child graph is controlled by (4) and (14), with the adjoint part taking values in the fixed Schwartz space $P$. Use $U-I=i\int_0^1G e^{itG}\,dt$ with $G$ on the left. Its center product rules place the graph norm on a derivative of $G$; all differentiated unitary factors are bounded in ordinary operator norm by the Duhamel formula and (22). Every extra generator factor contains the small norm $O(r^{-5+q/2})$. The multiplier estimate uses the bounded full operator $\mathcal MB$, controlled by $\mathcal MY$ and $\mathcal MP\,Y^*$. Thus (29) does not lose the physical prefactor $a(C)$ by estimating the bare response alone.

The construction gives a smooth exterior response, proper moving child cutoffs and all their differentiated source bounds. Joining that coefficient family to a physical normalized graph, retaining its complete fast output and proving a propagated comparison are separate tasks. No annular center cutoff current or physical reconstruction derivative has been declared absent by the estimates here.
