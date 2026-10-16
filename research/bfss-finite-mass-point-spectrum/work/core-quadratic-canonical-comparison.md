# Canonical domain and physical spectral-tail capture

This batch closes two concrete parts of the quadratic comparison. First, the complete nonlocal harmonic metric has an exact representation through positive forms on the original complementary domain. Its slow tails are exponentially small on an original buffered source. An explicit interior output cutoff then puts the normalized coefficient in the domain of the complete ordinary charge, with a controlled additional original Gram loss. The ordinary energy comparison remains open.

Second, a gap-free scalar spectral-tail observation identifies a part of the small-gap fallback that has a fixed positive native energy gap. Its proof uses a static cover of an actual low-rank configuration set and the full original Dirichlet heat operator. It retains all ordinary variables and fermions. The resulting physical row preserves the original mass form and captures a fixed positive amount of quadratic-radius trace below the critical spectral threshold. The distributed-trace complement remains present.

This is a batch-71 derivation, pending independent review. The [preceding physical source and harmonic norm theorem](core-quadratic-harmonic-return.md) and the [native complementary-domain theorem](core-quadratic-covariant-return.md) are accepted inputs at their stated scopes. No frozen inverse, independent child-singlet restriction, or critical canonical return is assumed. A final exact threshold-flow identity and an actual two-matrix family describe why a large-gap curvature argument alone cannot dispose of the retained small-gap branch.

## Actual positive family

Use the original physical charge $D$, cut-vacuum isometry $J$, $P=JJ^*$, $Q_c=I-P$, and original minimal complementary domain $\mathcal V$. Write

$$
C=Q_cD|_{\mathcal V},\qquad
R=J^*D|_{\mathcal V},\qquad
K=C^\dagger,\qquad
\|Cv\|\ge\gamma\|v\|.
\tag{1}
$$

Thus $R$ includes the entire actual return row. Let

$$
H_\perp=C^*C,\qquad G=H_\perp^{-1},\qquad
Z=RK,\qquad M=I+ZZ^*,\qquad
\varkappa_R=\|Z\|.
\tag{2}
$$

The constant $\varkappa_R$ is finite at fixed parameters by the accepted native graph equivalence. It need not be small. For $f$ in the original projected domain, symmetry of $D$ gives

$$
R^*f=Bf,\qquad B=Q_cDJ.
\tag{3}
$$

Equation (3) uses the complete $B=B_0+b$, including its differential metric column, density, Spin, Gauss, shear and potential terms.

For $0\le t\le1$, define $H_t$ by the closed form

$$
\mathfrak h_t[v]=\|Cv\|^2+t\|Rv\|^2,
\qquad
\operatorname{Dom}\mathfrak h_t=\mathcal V.
\tag{4}
$$

In particular, $H_t=C^*C+tR^*R$ is form notation. No boundary condition on $Dv$ is added and no self-adjoint extension of $C$ is introduced. All members of this family have $H_t\ge\gamma^2$.

The polar decomposition of $C$ gives $KK^*=G$. Set $W=RG^{1/2}$, which is bounded and satisfies

$$
WW^*=ZZ^*=M-I,\qquad
\|W\|=\varkappa_R,\qquad
\|Rv\|\le\varkappa_R\|Cv\|.
\tag{5}
$$

Since

$$
H_t^{-1}
=G^{1/2}(I+tW^*W)^{-1}G^{1/2},
\tag{6}
$$

the form-composed operator $RH_t^{-1}R^*$ is bounded. If $A=M-I$, then

$$
RH_t^{-1}R^*=A(I+tA)^{-1}.
\tag{7}
$$

For an original-domain coefficient $f$, its value is the actual vector $RH_t^{-1}Bf$. This factorization treats the nonlocal metric exactly.

## Exact native square root

Functional calculus in the bounded nonnegative operator $A$ gives

$$
\boxed{\begin{aligned}
M^{1/2}-I
&=\frac1\pi\int_0^1
 \sqrt{\frac{1-t}{t}}\,
 RH_t^{-1}R^*\,dt,\\
M^{-1/2}-I
&=-\frac1\pi\int_0^1
 \sqrt{\frac{t}{1-t}}\,
 RH_t^{-1}R^*\,dt.
\end{aligned}}
\tag{8}
$$

Both integrals converge in operator norm at fixed parameters. One derivation starts from

$$
(\lambda+M)^{-1}
=\frac{I}{1+\lambda}
-\frac{1}{(1+\lambda)^2}
 RH_{1/(1+\lambda)}^{-1}R^*
\tag{9}
$$

and substitutes $t=(1+\lambda)^{-1}$ in the standard square-root resolvent integrals. Equivalently, insert (7) and evaluate the scalar integrals for every $A=a\ge0$. Each weight in (8) has total integral $\pi/2$.

The endpoint $t=0$ is the original operator $C^*C$. Regularity at that endpoint will use its accepted graph estimate. The weaker inequality $H_t\ge tD^*D|_{\mathcal V}$ is not used, since its deteriorating constants would not justify integrating a graph bound in (8).

## Exponential slow localization

Let $f=J^*\psi$ be an original buffered physical coefficient. Its full source $F=Bf$ has slow support $K_0$ and fast support inside the original cut-vacuum collar. Let $\rho(b)$ be a nonnegative invariant Lipschitz slow distance from $K_0$, with $|\nabla\rho|\le1$ in the chosen coordinate metric. A bounded truncation can be used before taking a limit. Scalar functions of $b$ commute with $P$.

Let $v_t=H_t^{-1}F$ and $w=e^{\tau\rho}$. A bounded slow weight preserves $\mathcal V$, including both native boundaries. On that same domain,

$$
[C,w]v=Q_c[D,w]v,\qquad
[R,w]v=J^*[D,w]v.
\tag{10}
$$

If $v_D$ is the actual principal-symbol bound, the exact weighted form identity gives

$$
\begin{aligned}
\mathfrak h_t[wv_t]
-\operatorname{Re}\mathfrak h_t(v_t,w^2v_t)
&=\|[C,w]v_t\|^2+t\|[R,w]v_t\|^2\\
&\le (hv_D\tau)^2\|wv_t\|^2.
\end{aligned}
\tag{11}
$$

The last inequality uses $Q_c+tP\le I$, so its constant is uniform for $0\le t\le1$. Since $wF=F$, the weak equation for $v_t$ and the gap imply, with $\tau=\gamma/(2hv_D)$,

$$
\|wv_t\|\le\frac{4}{3\gamma^2}\|F\|,
\qquad
\mathfrak h_t[wv_t]^{1/2}
\le\frac{4}{3\gamma}\|F\|.
\tag{12}
$$

Combining (5), (10) and (12) yields

$$
\|wRv_t\|
\le\frac{C(\varkappa_R+1)}{\gamma}\|F\|,
\qquad
\|\mathbf1_{\{\rho\ge b\}}Rv_t\|
\le\frac{C(\varkappa_R+1)}{\gamma}
 e^{-\gamma b/(2hv_D)}\|F\|.
\tag{13}
$$

These are estimates for the complete actual inverse family, not for a frozen normal inverse. Integrating (13) in (8) proves

$$
\boxed{\quad
\|\mathbf1_{\{\rho\ge b\}}(M^{\pm1/2}-I)f\|
\le L_b\|Bf\|,
\qquad
L_b=\frac{C(\varkappa_R+1)}{\gamma}
 e^{-\gamma b/(2hv_D)}.
\quad}
\tag{14}
$$

The full product buffer from the accepted native deficiency argument remains in force. Equation (11) can use a purely slow weight because $v_t$ already belongs to $\mathcal V$: multiplying it preserves the existing fast and slow traces. This does not make the same step valid for an arbitrary vector in $\ker C^*$.

## Fixed-parameter interior regularity

Here the parameters, including $N$, are fixed. The original compact-radius physical kinetic estimate, together with the accepted graph equivalence of $C$ and $D$ on $\mathcal V$, gives

$$
\|v\|_{H^1}^2
\le C_N\bigl(\|Cv\|^2+\|v\|^2\bigr)
\le C_N\bigl(\mathfrak h_t[v]+\|v\|^2\bigr),
\qquad v\in\mathcal V.
\tag{15}
$$

The coefficient in (15) is independent of $t\in[0,1]$. It is allowed to depend on the actual gap, graph-equivalence constant, coordinate bounds, vacuum jets and $N$. This is a domain estimate; no mass-scale energy coefficient is inferred from it.

For compact interior slow sets $K_1\Subset K_2$, choose a fast cutoff equal to one on the support of $J$, with compact support in the larger original fast collar. The actual coefficients, moving projection and required jets are smooth on this fixed neighborhood. Interior regularity for (4) then gives

$$
\|\nabla_b v_t\|_{H^1(K_1\times\operatorname{supp}J)}
\le C_{N,K_1,K_2}
 \bigl(\|F\|+\|v_t\|_{H^1}\bigr),
\qquad 0\le t\le1.
\tag{16}
$$

Only second derivatives with at least one slow derivative are needed in (16). No regularity across the artificial boundary is asserted.

For completeness, (16) can be obtained within the physical complementary space. Use invariant slow order-one regularizers with symbol $\langle\xi_b\rangle/(1+\epsilon\langle\xi_b\rangle)$, sandwich them between compact product cutoffs and $Q_c$, and use the corresponding regularizer on the ordinary output. They preserve the residual Gauss constraint; local frame constructions can be averaged over the compact residual group. The commutators with $C$ and the intertwining commutator with $R$ are uniformly bounded from $H^1$ to $L^2$: derivatives of the actual coefficients contribute first-order terms, and derivatives of $P$ have its smooth compact-fast kernel. The constants depend on the fixed jets but not on $\epsilon$ or $t$.

Writing such a complementary regularizer as $T_\epsilon$, test the weak equation with $T_\epsilon^2v_t$. The commutator terms and the source term are bounded by

$$
C_N\bigl(\|F\|+\|v_t\|_{H^1}\bigr)
\bigl(\|T_\epsilon v_t\|_{H^1}+\|v_t\|_{H^1}\bigr).
\tag{17}
$$

Coercivity (15) absorbs the first factor involving $T_\epsilon v_t$. Also $\|T_\epsilon v_t\|\le C_N\|v_t\|_{H^1}$ uniformly in $\epsilon$. Passing to a weak limit gives (16). The terms from the $R$ part carry $t$ or $\sqrt t$, which are at most one; the coercivity always comes from $C$. Thus no endpoint divergence is hidden in this argument.

From (12), (15), and $t$-uniform smooth-coefficient differentiation of $R=J^*D$, equation (16) implies, for any interior ordinary slow cutoff $\eta$,

$$
\|\eta RH_t^{-1}F\|_{H^1_b}
\le C_{N,\eta}\|F\|,
\qquad 0\le t\le1.
\tag{18}
$$

For instance, differentiating $Rv_t$ differentiates the actual coefficients and $J$, or produces a derivative of $v_t$ with at least one slow derivative. The fast integration is supported where (16) applies. This retains every metric and connection coefficient.

The weights in (8) are integrable, so (18) permits the integrals to be taken in the local ordinary $H^1$ space. Since $f=J^*\psi$ already belongs to $H^1_b$ on this original source class,

$$
\boxed{\qquad
\eta M^{1/2}f,\ \eta M^{-1/2}f
\in\operatorname{Dom}S.
\qquad}
\tag{19}
$$

Here $S$ is the complete ordinary physical charge, with all child factors, centers and spectator Clifford modules. Indeed these coefficients have compact slow support, satisfy the residual Gauss constraint, and have one square-integrable derivative. On their fixed compact support the ordinary polynomial potential is bounded. Extension by zero and approximation by equivariant compact smooth vectors therefore place them in the original global ordinary domain. No child factor is replaced by a zero mode.

Equation (19) is deliberately stated with $\eta$. It does not impose a new boundary condition on the uncut metric coefficient or claim that $M^{1/2}$ preserves the original slow Dirichlet trace.

## Original Gram after the domain cutoff

Choose $0\le\eta\le1$, equal to one on a $b$-neighborhood of the slow support of $f$, and compactly supported in the original larger slow patch. Put

$$
g=M^{1/2}f,\qquad g_\eta=\eta g.
\tag{20}
$$

Because $\eta=1$ on the source support, (14) gives

$$
\|\sqrt{1-\eta^2}\,g\|
\le L_b\|Bf\|
\le L_b\left(C_1q[\psi]^{1/2}+C_0\|\psi\|\right),
\tag{21}
$$

where the last inequality is precisely the accepted complete physical-source estimate. Consequently

$$
0\le\|g\|^2-\|g_\eta\|^2
\le L_b^2
\left(C_1q[\psi]^{1/2}+C_0\|\psi\|\right)^2.
\tag{22}
$$

Apply this to the complete original buffered row $\mathcal R$ from the accepted harmonic construction. Write $m=hN^{-4/3}$, with $h=(N^2-1)^{-1}$, and let $\Pi_E$ be its original physical mass projection, $A_{\mathcal R}=\mathcal R^*\mathcal R\le I$, and suppose its true total localized form satisfies

$$
\int q_\ell[\mathcal R_\ell v]\,d\ell
\le E'm\|v\|^2,\qquad v\in\operatorname{Ran}\Pi_E.
\tag{23}
$$

Use the original normalization constants $\epsilon_+,\epsilon_-$ and contraction

$$
\mathcal O=(1+\epsilon_+)^{-1}
\mathcal G_{\rm coef}\mathcal R\Pi_E
\tag{24}
$$

from the accepted batch-70 construction. Multiply every harmonic output by its $\eta_\ell$, and keep its ordinary fallback outputs unchanged. Denote this new row by $\mathcal O_\eta$. Multiplication by $\eta_\ell$ is a contraction. With uniform valid bounds for the active labels, set

$$
\delta_{\rm tail}
=L_b(C_0+C_1\sqrt{E'm}).
\tag{25}
$$

Minkowski's inequality in the actual row integral, followed by (22), gives

$$
\boxed{\begin{aligned}
\|\mathcal O_\eta\|&\le1,\\
0\le\Pi_E-\mathcal O_\eta^*\mathcal O_\eta
&\le \Pi_E(I-A_{\mathcal R})\Pi_E\\
&\quad+
\left[
2(\epsilon_++\epsilon_-)
+\frac{\delta_{\rm tail}^2}{(1+\epsilon_+)^2}
\right]\Pi_E.
\end{aligned}}
\tag{26}
$$

Each harmonic output of $\mathcal O_\eta$ belongs to the complete ordinary charge domain by (19). The same holds for the direct-integral domain if the fixed-$N$ constants in (18) are uniform over the active buffered label set; the resulting graph bound is finite by (23). This only requires a fixed-$N$ bound for domain membership. The small norm loss in (26) instead uses the explicit uniform estimate (14).

In particular, if the actual $\varkappa_R$, $\gamma^{-1}$ and source constants grow polynomially, and the boundary action $\gamma b/(hv_D)$ dominates their logarithms, the additional Gram loss tends to zero. No ordinary spectral window has been inserted, and no individual row output has been assigned a separate Rayleigh ceiling.

## What remains in the energy comparison

The extra cutoff has a controlled charge commutator. If $v_S$ bounds the ordinary principal symbol and $|\nabla\eta|\le C/b$, then

$$
\|[S,\eta]M^{1/2}f\|
\le \frac{Chv_S}{b}L_b\|Bf\|.
\tag{27}
$$

This follows because the derivative of $\eta$ is supported at slow distance at least $b$ from the original source. Thus the act of enforcing the ordinary domain adds only the same exponentially small tail term. It does not bound the interior term $\eta S M^{1/2}f$ by the physical harmonic energy.

The remaining problem is now an energy estimate on an explicitly admissible ordinary domain. With the actual returned form $\mathfrak t_{\rm sym}$, it still requires control of

$$
M^{-1/2}
\left(\mathfrak t_{\rm sym}-\tfrac12\{M,S\}\right)
M^{-1/2}
\quad\hbox{and}\quad
\tfrac12M^{-1/2}
[M^{1/2},[M^{1/2},S]]
M^{-1/2}
\tag{28}
$$

on the appropriate buffered input, or a direct estimate giving the same normalized ordinary comparison. The fixed-$N$ regularity constants in (15)--(19) cannot supply a leading-one or mass-order estimate for (28). Neither the finite pair metric nor a frozen inverse has been substituted for $M$.

The new closed component is the exact actual family (4)--(8), the non-small-slope tail bound (14), the domain construction (19), and its original projected Gram control (26). The native gap and accepted graph equivalence are retained at their original scope. The canonical ordinary energy comparison remains open.

## Physical normalization

Use the original physical space, its Gauss constraint, all ordinary factors, and the full Clifford module. Write

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\mathfrak m=hN^{-4/3},\qquad
\Pi_E=\mathbf1_{[0,E\mathfrak m]}(H),\qquad H\ge0.
\tag{29}
$$

The ambient real matrix space is $V_N=(\mathfrak{su}(N)_{\rm Herm})^9$, of dimension $D=9d$. The native form has expression

$$
H=-\frac{h^2}{2}\Delta+U(y)+\Phi(y),\qquad
U\ge0,\qquad
\|\Phi(y)\|\le C_Y|y|,
\qquad \dim\mathcal F_N=2^{8d}.
\tag{30}
$$

One may take $C_Y=4\sqrt2$. These are the accepted normalizations in [the full quantum heat comparison](core-quantum-transverse-heat.md), equations (1)--(3), where the displayed doubled Hamiltonian is $2H$. Every subsequent trace below is over that full Clifford module, before any physical projection.

Fix constants $0<R_1<R_0$. The original annulus of interest is inside $\{|y|\le R_1\}$. Put

$$
x=|y|,\qquad Q=x^{-2}\sum_i y_i^2,\qquad
\operatorname{Tr}Q=1
\tag{31}
$$

when $x>0$. Let $k_N$ be any integer sequence satisfying

$$
k_N\log(2+N)=o(N),\qquad K_N=\min(10k_N,N).
\tag{32}
$$

At the critical scale $a\asymp N^{-1/3}$, every choice $k_N\le Ca^{-2}$ satisfies (32). All constants below may depend on $R_0,R_1,C_Y$, but not on N or on a true eigenvalue gap.

## Static finite-rank approximation

Let P be a spectral projection of Q with $\operatorname{rank}P\le k_N$. Write $P^\perp=I-P$, and define actual Hermitian tuples

$$
B_i=P^\perp y_iP^\perp,\qquad A_i=y_i-B_i.
\tag{33}
$$

Then

$$
\begin{aligned}
|B|^2
&=\sum_i\|P^\perp y_iP^\perp\|_{\rm HS}^2\\
&\le\sum_i\|y_iP^\perp\|_{\rm HS}^2
=x^2\operatorname{Tr}(P^\perp Q).
\end{aligned}
\tag{34}
$$

The tuple A has one common color support contained in

$$
\mathcal S=\operatorname{Ran}P+
\sum_{i=1}^9\operatorname{Ran}(y_iP),\qquad
\dim\mathcal S\le10k_N.
\tag{35}
$$

Indeed, the range of each summand $Py_iP+Py_iP^\perp+P^\perp y_iP$ lies in this space. Since A is Hermitian, range inclusion implies $A_i=P_{\mathcal S}A_iP_{\mathcal S}$. Moreover A and B are Hilbert--Schmidt orthogonal componentwise, so $|A|\le|y|$.

A need not be traceless. Let $\pi_0$ be orthogonal projection from Hermitian tuples to $V_N$, and put $A^0=\pi_0A$. Since $y\in V_N$,

$$
|y-A^0|\le|y-A|=|B|.
\tag{36}
$$

No rank claim is made for $A^0$. Its unprojected representative A has the common support (35), which is all the covering argument requires.

Define the compact, color- and Spin(9)-invariant set

$$
\mathcal V_{N}:=
\left\{\pi_0 A:
A_i=P_SA_iP_S\text{ for some }S\subset\mathbb C^N,
\ \dim S\le K_N,\ |A|\le R_0\right\}\subset V_N.
\tag{37}
$$

Its distance $D_N(y)=\operatorname{dist}(y,\mathcal V_N)$ is invariant and 1-Lipschitz. For the ordered eigenvalues of Q, let

$$
\mathsf T_{k_N}(Q)=\sum_{j>k_N}\lambda_j(Q).
\tag{38}
$$

Choosing P on the first $k_N$ eigenvectors, including any choice at an internal multiplicity, gives the exact implication

$$
|y|\le R_0,\qquad \mathsf T_{k_N}(Q)\le\epsilon^2
\quad\Longrightarrow\quad D_N(y)\le\epsilon|y|.
\tag{39}
$$

No regularity of P is used or asserted. The actual localization below uses only the scalar distance $D_N$.

## Entropy of the projected low-rank set

For any fixed $0<\delta<1$, $\mathcal V_N$ has a Hilbert--Schmidt $\delta$-net whose size $M_N(\delta)$ satisfies

$$
\log M_N(\delta)
\le C(NK_N+K_N^2)
 \log\frac{C(1+R_0)\sqrt{K_N+1}}{\delta}
=o(d).
\tag{40}
$$

For completeness, represent every supported tuple as $A_i=U B_iU^*$, with U an N-by-$K_N$ isometry and B a tuple of nine Hermitian $K_N\times K_N$ matrices of total norm at most $R_0$; smaller supports can be enlarged. The Stiefel set lies in a real Euclidean ball of radius $\sqrt{K_N}$ in dimension $2NK_N$. A maximal separated net at a fixed accuracy $c\delta/(1+R_0)$ therefore has size at most $(C(1+R_0)\sqrt{K_N+1}/\delta)^{2NK_N}$. The B ball has a $c\delta$-net of size $(C(1+R_0)/\delta)^{9K_N^2}$. Net points for U can be chosen on the Stiefel set. For two isometries U,V,

$$
\left|(UB_iU^*-VB_iV^*)_{i=1}^9\right|
\le2|B|\,\|U-V\|_{\rm op}
\le2R_0\|U-V\|_{\rm HS}.
\tag{41}
$$

The two nets give the stated tuple net. Applying $\pi_0$ does not increase distances. Formula (32) then proves the last equality in (40). The possible gauge orbit is already included in this count; there is no separate orbit-cover cost.

## Native Dirichlet gap from the full-Fock heat trace

Choose a fixed $\varrho>0$, sufficiently small that

$$
8\log2+C_YR_0+
\frac92\log\frac{e(2\varrho)^2}{9}\le-4.
\tag{42}
$$

Define the bounded invariant open set

$$
\Omega_N=\{y\in V_N:\ |y|<R_0,\ D_N(y)<\varrho\}.
\tag{43}
$$

Let $H_{\Omega_N}^{\rm full}$ be the full-Fock Friedrichs Dirichlet realization of the actual expression (30). No smoothness of the distance boundary is required. On this domain,

$$
H_{\Omega_N}^{\rm full}\ge
-\frac{h^2}{2}\Delta_{\Omega_N}^{D}-C_YR_0.
\tag{44}
$$

Min--max eigenvalue comparison, followed by domination of the scalar Dirichlet heat kernel by the Euclidean heat kernel, gives, for $\beta=d$,

$$
\operatorname{Tr}_{\rm full}e^{-dH_{\Omega_N}^{\rm full}}
\le2^{8d}e^{dC_YR_0}(2\pi d h^2)^{-D/2}|\Omega_N|.
\tag{45}
$$

This is a trace estimate, not an operator-monotonicity claim for the exponential. The net in (40), at accuracy $\delta=\varrho$, covers $\Omega_N$ by $M_N(\varrho)$ ambient balls of radius $2\varrho$. The elementary bound

$$
|B_D(r)|\le\left(\frac{2\pi e r^2}{D}\right)^{D/2}
\tag{46}
$$

and $Ddh^2=9$ yield

$$
\begin{aligned}
\log\operatorname{Tr}_{\rm full}e^{-dH_{\Omega_N}^{\rm full}}
\le\log M_N(\varrho)
+d\left[8\log2+C_YR_0+
\frac92\log\frac{e(2\varrho)^2}{9}\right]
\le-3d
\end{aligned}
\tag{47}
$$

for all sufficiently large N. In particular its lowest eigenvalue satisfies

$$
\boxed{\quad H_{\Omega_N}^{\rm full}\ge3I.\quad}
\tag{48}
$$

Indeed, $e^{-d\lambda_0}$ is one term of the full heat trace. The same lower bound holds on the invariant physical subspace. All fermionic multiplicities, including the complete $2^{8d}$ factor, have been retained. The net centers are used only for volume; no local physical module is attached to an individual center.

## Actual scalar row and original-spectral deletion

Choose a fixed radial sine--cosine partition $(\zeta,\zeta_c)$, with $\zeta^2+\zeta_c^2=1$, such that $\zeta=1$ on $|y|\le R_1$, and $\zeta$ is supported a fixed positive distance inside $|y|<R_0$. Let $\theta$ be a smooth angle equal to zero for $s\le1/4$, equal to $\pi/2$ for $s\ge1/2$. Put

$$
c_N(y)=\cos\theta(D_N(y)/\varrho),\qquad
s_N(y)=\sin\theta(D_N(y)/\varrho),
\tag{49}
$$

$$
F_N=\zeta c_N,\qquad
G_N=\zeta s_N,\qquad
J_N=\zeta_c.
\tag{50}
$$

These are actual invariant bounded Lipschitz multipliers on the original physical form domain. The first output is supported a positive distance inside $\Omega_N$. Thus $F_Nu$ belongs to its native Dirichlet form domain; this follows first on the compact physical core and then by the standard closed-form multiplier rule. Neither the net nor a spectral eigenbasis is differentiated.

The complete row satisfies

$$
F_N^2+G_N^2+J_N^2=1,\qquad
|\nabla F_N|^2+|\nabla G_N|^2+|\nabla J_N|^2\le C,
\tag{51}
$$

with a constant depending only on the fixed radii and $\varrho$. The scalar IMS identity for the complete physical expression gives

$$
q[F_Nu]+q[G_Nu]+q[J_Nu]
\le q[u]+Ch^2\|u\|^2.
\tag{52}
$$

For $u\in\operatorname{Ran}\Pi_E$, use the original spectral bound $q[u]\le E\mathfrak m\|u\|^2$, the original nonnegativity of the last two physical outputs, and (48). This proves

$$
\boxed{\qquad
0\le\Pi_EF_N^2\Pi_E
\le\frac{E\mathfrak m+Ch^2}{3}\,\Pi_E.
\qquad}
\tag{53}
$$

No individual localized packet has been assigned a Rayleigh bound. The entire argument uses the original spectral space and the whole input norm in (52).

Delete the output $F_N$ and retain $(G_N,J_N)$. Its exact original Gram deficiency is $F_N^2$, controlled by (53), and its total form still obeys (52). Since

$$
\frac{h^2}{\mathfrak m}=hN^{4/3}\longrightarrow0,
\tag{54}
$$

the form error is a vanishing multiple of the mass scale. This is a genuine mass-order deletion, with all retained outputs still in the ordinary original physical module.

Take $\epsilon_0=\varrho/(4R_1)$. By (39), $F_N=1$ on the actual set

$$
\mathcal C_N=
\left\{0<|y|\le R_1:\
\mathsf T_{k_N}(Q(y))\le\epsilon_0^2\right\}.
\tag{55}
$$

Consequently (53) also gives

$$
\Pi_E\mathbf1_{\mathcal C_N}\Pi_E
\le\frac{E\mathfrak m+Ch^2}{3}\Pi_E.
\tag{56}
$$

Intersecting this set with any actual small-gap fallback can only decrease its Gram. It includes every tuple of common color support rank at most $k_N$, hence the finite-rank SU(2) small-gap family constructed in batch 71. Its inclusion does not depend on where the smallest nonzero eigenvalue of Q lies relative to the original threshold interval. The remaining fallback has substantial actual trace beyond $k_N$; no occupation estimate for that remainder is asserted here.

## Smooth low-tail scalar branch

There is also a direct smooth spectral scalar for a chosen threshold. Let $\ell=\chi^2$, where $\chi$ is smooth, equals one for $u\le1$, and zero for $u\ge2$. For $t\asymp a^2$, take $k_N\ge\lceil1/t\rceil$ and set

$$
T_t(y)=\operatorname{Tr}[Q\ell(Q/t)],\qquad
g_t(\lambda)=\lambda\ell(\lambda/t).
\tag{57}
$$

The profile identity $g_t'=\chi^2+2(\lambda/t)\chi\chi'$ gives $\lambda|g_t'(\lambda)|^2\le Cg_t(\lambda)$, independently of t. The exact normalized-Q differentiation used in (64) below therefore gives, on the fixed annulus,

$$
|\nabla T_t|^2\le\frac C{x^2}T_t,\qquad
\operatorname{Tr}[Q\mathbf1_{[0,t]}(Q)]\le T_t.
\tag{58}
$$

Use a fixed annular sine--cosine row $(\zeta_A,\zeta_{A,c})$, with $\zeta_A$ compactly supported in $x_-<x<R_0$ and equal to one on the original annulus. For a fixed $\epsilon>0$, choose a smooth angle $\Theta$ equal to zero below one and $\pi/2$ above two. The complete actual row

$$
L_t=\zeta_A\cos\Theta(T_t/\epsilon^2),\qquad
M_t=\zeta_A\sin\Theta(T_t/\epsilon^2),\qquad
J_t=\zeta_{A,c}
\tag{59}
$$

has exact Gram and derivative column at most $C(1+\epsilon^{-2})$. Indeed, on the angle transition $T_t\asymp\epsilon^2$, so (58) cancels two powers of $\epsilon$ in its squared denominator.

On the support of $L_t$, take $P=\mathbf1_{(t,\infty)}(Q)$. Then $\operatorname{rank}P\le1/t\le k_N$, and (34)--(39) give $D_N\le\sqrt2\epsilon R_0$. Choose the fixed epsilon so that this is at most $\varrho/4$. The complete low-tail output is then in the native domain (43), with a fixed boundary margin. Equations (48), (58), and full scalar IMS give directly

$$
\Pi_E L_t^*L_t\Pi_E
\le C(E\mathfrak m+h^2\epsilon^{-2})\Pi_E,
\tag{60}
$$

$$
q[M_tu]+q[J_tu]
\le q[u]+Ch^2(1+\epsilon^{-2})\|u\|^2.
\tag{61}
$$

Thus this entirely smooth actual low-tail branch can also be deleted at vanishing relative mass cost. No distance cutoff is required for its formula; the distance estimate is used only to place its support inside the proved Dirichlet domain. Its retained high output has the actual support condition

$$
\operatorname{Tr}[Q\mathbf1_{[0,2t]}(Q)]
\ge T_t>\epsilon^2
\quad\text{where }M_t\ne0.
\tag{62}
$$

Thus a fixed positive amount of normalized color trace remains at quadratic frequencies at most $2t$. The general distance row remains stronger for tuples with common support rank $k_N$ whose positive eigenvalues extend far below the chosen t.

## Gap-free count row on the retained fallback

The following source partition complements the deletion above. Let $a\asymp N^{-1/3}$, take a fixed smooth $0\le f\le1$ supported inside a compact positive interval, and assume $|f'|^2\le C f$. It may equal one on a smaller interval. For a fixed threshold label t and width $w=ca^2$, with the enlarged window contained in $[c_1a^2,c_2a^2]$, define the actual smooth count

$$
n_t(y)=\operatorname{Tr}f((Q(y)-t)/w).
\tag{63}
$$

Work on the fixed annulus $x\ge x_->0$. For any smooth scalar F, the exact normalized-Q differentiation and the radial orthogonal projection in $y\mapsto y/|y|$ give

$$
|\nabla_y\operatorname{Tr}F(Q)|^2
\le\frac4{x^2}\operatorname{Tr}\bigl(QF'(Q)^2\bigr).
\tag{64}
$$

To see this directly, before radial projection the gradient components are $x^{-1}\{F'(Q),\omega_i\}$. Their squared norms sum to at most $4x^{-2}\operatorname{Tr}(QF'(Q)^2)$, by $\|AB+BA\|_{\rm HS}^2\le4\operatorname{Tr}(A^2B^2)$ for Hermitian A,B. Projection to the normalized sphere and to the traceless coordinate space cannot increase this norm. Internal eigenvalue multiplicities require no special choice of frame.

For (63), $\lambda=O(a^2)$ wherever its derivative is nonzero, so

$$
\boxed{\qquad |\nabla n_t|^2\le\frac C{a^2}n_t.\qquad}
\tag{65}
$$

Choose a smooth square partition $(\chi_j)_{j\ge0}$ of $[0,\infty)$, with $\chi_0$ supported in $[0,2]$, and the other functions supported where $n\asymp2^j$, such that

$$
\sum_j\chi_j(n)^2=1,\qquad
\sum_j|\chi_j'(n)|^2\le\frac C{(1+n)^2}.
\tag{66}
$$

A fixed smooth dyadic cover with bounded overlap, normalized by its square sum, gives (66). Only finitely many rows are nonzero for fixed N. The actual multipliers $\chi_j(n_t(y))$ have exact Gram one, and

$$
\sum_j|\nabla\chi_j(n_t)|^2
\le\frac C{a^2}\frac{n_t}{(1+n_t)^2}
\le\frac C{a^2(1+n_t)}.
\tag{67}
$$

Thus the complete physical row, on any already observed ordinary input v supported in the fixed annulus, satisfies

$$
\sum_j q[\chi_j(n_t)v]
\le q[v]+Ch^2a^{-2}\|v\|^2
\le q[v]+C\mathfrak m\|v\|^2.
\tag{68}
$$

This is a native form statement for v itself. If v is a preceding actual observation of $\Pi_Eu$, its existing whole-row form budget is retained; no per-output spectral cutoff is assumed. A fixed finite collection of threshold windows has the same bound with its explicit finite factor. A probability average in a threshold label does not add a counting factor.

The elementary support sandwich is exact: the number of actual Q eigenvalues in the plateau of f is at most $n_t$, and $n_t$ is at most the number in its support. On a dyadic output, this gives a true spectral count class, without implying any fine gap or deleting any ordinary child factor. A binary recursive version with transition count levels $r_j=2^j$ costs at most $C h^2a^{-2}\sum_jr_j^{-1}$: on each angle transition, $n_t\asymp r_j$, and (65) gives the displayed bound. The complete tree Gram is exact, and previous row weights sum to one at each depth. This remains a mass-order source recursion for arbitrarily many dyadic levels.

The main closed result of this note is (53)--(56). It removes an actual trace-concentrated part of the small-gap fallback, including the finite-rank small-gap example, with a vanishing mass-form cost. The count row (63)--(68) is a further actual decomposition of the remaining source. A canonical ordinary-child decomposition and capture of every remaining broad-trace class are not claimed.

## Exact threshold flow without a gap

Let $y=x\omega$ be an actual tuple of nine traceless Hermitian matrices, with $|\omega|_{\mathrm{HS}}=1$, and retain

$$
Q=\sum_i\omega_i^2,\qquad \operatorname{Tr}Q=1,\qquad
\rho=\|Q\|^{1/2},\qquad
\kappa^2=\sum_{i<j}\|[\omega_i,\omega_j]\|_{\mathrm{HS}}^2.
\tag{69}
$$

For every threshold outside the finite spectrum put $P_t=\mathbf1_{(t,\infty)}(Q)$ and let $r_t$ be the full Hermitian off-block norm of $y$ relative to $P_t$. These are the original physical matrix variables. The following identities do not differentiate a spectral projection and require no positive spectral gap.

Choose an eigenbasis of $Q$ only to evaluate the finite sums, and write

$$
e_{pq}=\sum_i|\omega_{i,pq}|^2,\qquad
\sum_q e_{pq}=\lambda_p,\qquad
\sum_{p,q}e_{pq}=1.
\tag{70}
$$

The nonnegative symmetric weights $e_{pq}$ retain all nine matrices. Layer cake gives the exact identity

$$
\boxed{\quad
x^{-2}\int_0^\infty r_t^2\,dt
=\sum_{p,q}|\lambda_p-\lambda_q|e_{pq}.
\quad}
\tag{71}
$$

There is no ambiguity at a repeated eigenvalue: that pair contributes zero on both sides. For an arbitrary interval $I$ the left integral restricted to $I$ is no larger. Cauchy--Schwarz with the probability weights in (70) and the commutator identity give

$$
\begin{aligned}
x^{-2}\int_I r_t^2\,dt
&\le\left(\sum_{p,q}(\lambda_p-\lambda_q)^2e_{pq}\right)^{1/2}\\
&=\left(\sum_i\|[Q,\omega_i]\|_{\mathrm{HS}}^2\right)^{1/2}
\le2\sqrt2\,\rho\kappa.
\end{aligned}
\tag{72}
$$

For the last inequality use $[Q,\omega_i]=\sum_j(\omega_j[\omega_j,\omega_i]+[\omega_j,\omega_i]\omega_j)$. The left and right multiplication rows both have norm $\rho$, since their squared row norm is $Q$. Summing the resulting squared estimate over $i$ gives $8\rho^2\kappa^2$.

In particular, if $\Delta=|I|\asymp a^2$, $\rho\asymp a$, $x$ lies in a fixed annulus, and a measurable threshold subset $E\subset I$ has $|E|\ge\theta\Delta$ and $r_t\ge c_ra$ on $E$, then

$$
\kappa\ge c\theta c_r^2a^3.
\tag{73}
$$

This is a pointwise geometric implication. The accepted small original Gram of narrow tubes does not by itself supply the hypothesis on $E$, nor a lower bound on the rank-restricted threshold occupation. No physical state or spectral capture is inferred from (73).

## An actual small-gap family attaining the cubic scale

The power in (73) cannot generally be replaced by $a^2$. Let $k\ge3$, $j=(k-1)/2$, and take the spin-$j$ Hermitian generators $J_1,J_2,J_3$ with $[J_1,J_2]=iJ_3$. Embed their $k\times k$ block in the actual $N\times N$ matrices, with zero on its complement, and set

$$
\omega_1=c_kJ_1,\qquad \omega_2=c_kJ_2,\qquad
\omega_i=0\ (i\ge3),\qquad
c_k^2=\frac{3}{2kj(j+1)}=\frac6{k(k^2-1)}.
\tag{74}
$$

All matrices are traceless, $|\omega|_{\mathrm{HS}}=1$, and the exact nonzero-block eigenvalues of $Q$ are

$$
\lambda_m=c_k^2\bigl(j(j+1)-m^2\bigr),
\qquad m=-j,-j+1,\ldots,j.
\tag{75}
$$

Hence $\rho\asymp k^{-1/2}$. Consecutive distinct eigenvalues have spacing at most $6/k^2$. On

$$
I_k=\left[\frac1{4k},\frac1{2k}\right],\qquad
 a=k^{-1/2},
\tag{76}
$$

there are $\asymp k$ high eigenvalues, and every threshold lies at distance $O(k^{-2})=O(a^4)$ from the actual spectrum. Thus, for any fixed $c_L>0$, the large-gap weight with $\delta_L=c_La^2$ vanishes throughout $I_k$ for sufficiently large $k$. This is an exact realization of its retained small-gap fallback, including a rank of order $a^{-2}$.

For a threshold not in the spectrum, let $m_0$ be the largest nonnegative selected magnetic index. The selected set is the central interval $|m|\le m_0$. Only the two nearest-neighbor edges at its ends cross the split. The matrix elements of $J_1,J_2$ give

$$
r_t^2
=2c_k^2\bigl(j(j+1)-m_0(m_0+1)\bigr)
=2t+O(k^{-2}),
\tag{77}
$$

uniformly for $t\in I_k$; here $x=1$. The error follows directly from $\lambda_{m_0+1}\le t<\lambda_{m_0}$ and is bounded by $6/[k(k-1)]$. Consequently $r_t\asymp a$ on the entire interval, even though no large gap exists.

The exact curvature is

$$
\boxed{\qquad
\kappa^2=c_k^4\operatorname{Tr}J_3^2
=\frac3{k(k^2-1)},\qquad \kappa\asymp a^3.
\qquad}
\tag{78}
$$

For completeness the intermediate weighted commutator in (72) is also explicit:

$$
\sum_i\|[Q,\omega_i]\|_{\mathrm{HS}}^2
=\frac{36(k^2-4)}{5k^2(k^2-1)^2}\asymp a^8.
\tag{79}
$$

To obtain (79), sum the nearest-neighbor expression $c_k^6\sum_{m=-j}^{j-1}(j(j+1)-m(m+1))(2m+1)^2$ and use $\sum_m(j(j+1)-m(m+1))(2m+1)^2=k(k^2-1)(k^2-4)/30$.

At $k\asymp N^{2/3}$ this is a genuine BFSS configuration family with $\rho\asymp N^{-1/3}$, $r_t\asymp N^{-1/3}$, and $\kappa\asymp N^{-1}$. It has no fermion truncation or commuting replacement. It is a configuration example, not a physical low-energy state, and it does not disprove mass capture by additional quantum information. It does show that the small-gap fallback cannot be deleted by the large-gap curvature implication $r_t\gtrsim a\Rightarrow\kappa\gtrsim a^2$. The cubic lower scale in the gap-free integrated implication is attained by actual matrices.

## Scope

The normalized harmonic coefficient now has an explicit ordinary-domain realization with an exponentially small additional original Gram loss. Its interior ordinary energy comparison remains open. Separately, the actual low-rank neighborhood and smooth spectral-tail rows delete a proved-small part of the original physical mass spectrum with form error below the mass scale. Their retained annular outputs keep the complete physical module and a definite amount of trace in the low quadratic-radius spectrum; no canonical child map is inferred from that support.

The spectral-count row can refine the remaining source at mass-order cost. The threshold-flow identity and actual spin family identify the cubic curvature scale available without a gap. In particular, the spin family is geometrically outside the large-gap observation but is included in the independently proved low-rank-neighborhood deletion whenever its common color rank is at most $k_N$. It therefore illustrates the value of the new physical heat argument, rather than an obstruction to all forms of capture.

Only this new note was edited in the research unit. The exact own-unit entry was read in full, and two existing helpers were reused without further spawning. Their complete new derivations were read before synthesis. Accepted earlier results were used at their stated interfaces; no unchanged proof was independently re-audited. No external source, other research unit, partner-local or partner-linked material, excluded material, or forum exchange was used in this batch.
