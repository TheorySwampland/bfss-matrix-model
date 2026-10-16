# Actual source entropy and coherent heat capacity

The complete ambient analysis map has an operator covariance that retains correlations between all actual source labels. Its logarithm supplies a nonlocal positive potential whose cost on the original space is exactly controlled by the analysis Gram defect. The same covariance gives a direct heat rank criterion at every positive time. Both statements use the unchanged actual output and keep every ordinary child and its full physical Clifford module.

A second, conditional covariance isolates the loss incurred after a previously selected source row. This distinction matters: the full covariance can have an order-one entropy cost when the initial branch has only a fixed positive Gram fraction, whereas the later filtering loss can tend to zero. The latter cost can increase the power of an actual fractional output profile in the weighted capacity bound without applying another scalar cutoff.

These are batch-68 derivations, pending independent review. They identify exact quantitative conditions on the actual canonical image. They do not establish the needed coherent heat bound or prove that the thick source is suppressed.

## Ambient actual map

Let $\mathscr H_{\rm in}$ be the original physical Hilbert space and let

$$
\mathscr K=\int_{\mathcal L}^{\oplus}\mathscr K_\ell\,d\mu(\ell),\qquad
H=\int_{\mathcal L}^{\oplus}H_\ell\,d\mu(\ell)\ge0
\tag{1}
$$

contain every actual terminal ordinary space, all its retained centers and its full Clifford module. The native domain and residual Gauss condition are part of each $H_\ell$. Labels may be continuous.

Write the complete ambient analysis map as $T:\mathscr H_{\rm in}\to\mathscr K$. The quadratic branch supplies the ambient contraction, independently of a low-energy spectral projection:

$$
G=T^*T\le I,\qquad C=TT^*\le I.
\tag{2}
$$

For example an outer factor has the actual order

$$
T_\alpha=\chi_\alpha F_\alpha J_\alpha^*\mathcal U_\alpha R^{\rm src}_\alpha,
\qquad
F_\alpha=f(S_\alpha/\sigma_\alpha).
\tag{3}
$$

Here $R^{\rm src}$ is the established normalized scalar observation row; $\mathcal U$ contains the exact coarea and graph transformation; $J$ is the normalized actual cutoff vacuum; $F$ is the actual ordinary slow spectral filter; and $\chi$ is the actual postfilter cutoff. The [parameter-transfer construction](core-quadratic-parameter-transfer.md) gives the ambient inequality before restriction to the original subspace, and the [uniform native return](core-quadratic-uniform-native-return.md), equation (3), specifies the actual last factors. Subsequent ordinary-only composition, the established scalar source multipliers, the constant Casimir projection and an exact Casimir frame preserve (2). No internal reduction or kernel projection is included.

For a closed original subspace $\mathscr V\subset\mathscr H_{\rm in}$ let $i:\mathscr V\hookrightarrow\mathscr H_{\rm in}$ be inclusion and $X=Ti$. The accepted original-space interface is

$$
X^*X\ge aI_{\mathscr V},\qquad
X^*HX\le E mI_{\mathscr V},\qquad 0<a\le1,
\tag{4}
$$

in the quadratic-form sense. Here $m=hN^{-4/3}$, $h=(N^2-1)^{-1}$, with the exact parent-to-own dilation included in the actual operators. Statements below apply to every finite-dimensional original subspace and hence also give an upper dimension bound when the right side is finite.

The reference covariance $C$ is known from the complete ambient map. The actual density for an original projection $\Pi$ is different:

$$
\rho=T\Pi T^*\le C.
\tag{5}
$$

In particular the full pair kernel is

$$
C_{\alpha\beta}=T_\alpha T_\beta^*
=\chi_\alpha F_\alpha J_\alpha^*\mathcal U_\alpha
 R^{\rm src}_\alpha(R^{\rm src}_\beta)^*
 \mathcal U_\beta^*J_\beta F_\beta\chi_\beta,
\tag{6}
$$

with all subsequent actual factors inserted in their true order. Equation (6) includes label correlations and the actual vacuum overlaps. It does not contain an unknown original low-energy projection.

## Full covariance logarithm

Define $L_C=-\log C$ on $\overline{\operatorname{ran}C}$, with infinite form value on a nonzero component in $\ker C$. Then

$$
\boxed{T^*L_CT=-G\log G\le I-G.}
\tag{7}
$$

Here $-t\log t$ is set to zero at $t=0$. This is an equality of bounded quadratic forms even if $L_C$ itself is unbounded.

To prove it, take the polar decomposition $T=VG^{1/2}$. On the supports, $C=VGV^*$ and spectral calculus gives
$L_C^{1/2}T=V(-\log G)^{1/2}G^{1/2}$. Its squared norm is $-G\log G$, bounded by $1/e$. The scalar inequality $-t\log t\le1-t$ on $[0,1]$ gives the final bound. In particular every actual vector $Tu$ belongs to the logarithmic form domain.

There is also a useful relative bound on the original subspace:

$$
X^*L_CX\le\log(1/a)\,X^*X.
\tag{8}
$$

Indeed, for an original unit vector put $g=\langle u,Gu\rangle=\|Xu\|^2\ge a$. Scalar concavity of $f(t)=-t\log t$ and the spectral probability measure of $G$ give
$\langle u,f(G)u\rangle\le-g\log g\le g\log(1/a)$. This argument does not apply operator Jensen to two noncommuting Hamiltonians.

Thus the unchanged $X$ has finite form energy for the nonlocal comparison potential:

$$
\begin{aligned}
X^*(H+\tau L_C)X
&\le EmI+\tau\,i^*(I-G)i,\\
\frac{q_{H+\tau L_C}[Xu]}{\|Xu\|^2}
&\le\frac{Em}{a}+\tau\log(1/a),\qquad \tau\ge0.
\end{aligned}
\tag{9}
$$

The Gram in (4) is unchanged. No commutator with $H$, no derivative of a scalar mask and no IMS partition occurs.

For complete domain precision, use
$C_\epsilon=(C+\epsilon I)/(1+\epsilon)$ and $L_{C,\epsilon}=-\log C_\epsilon$. These bounded nonnegative potentials increase to $L_C$ as $\epsilon\downarrow0$. The increasing closed forms $H+\tau L_{C,\epsilon}$ define the limit on the closure of their finite limiting form domain. The limiting semigroup is extended by zero on its orthogonal complement. This convention also covers a coherent image constraint that is not a dense form domain in all of $\mathscr K$.

The min--max principle therefore gives the nonlocal comparison

$$
\dim\mathscr V
\le N_{[0,\,Em/a+\tau\log(1/a)]}(H+\tau L_C).
\tag{10}
$$

For $\beta>0$, $\kappa=\beta\tau$, a corresponding heat estimate is

$$
\dim\mathscr V
\le e^{\beta Em/a}a^{-\kappa}
\operatorname{Tr}_{\mathscr K}\exp[-\beta H+\kappa\log C],
\tag{11}
$$

whenever the displayed trace is finite. Unlike a decomposable scalar profile, $C$ is a coherent operator on the whole label space.

## Conditional stage entropy

Suppose the actual chain is factored at a known intermediate row:

$$
T=KS_0,\qquad S_0^*S_0=A_0\le I,\qquad K^*K\le I.
\tag{12}
$$

The conditional stage covariance is $C_{\rm st}=KK^*$. Applying the proof of (7) to $K$ and then to $S_0u$ gives

$$
\boxed{T^*(-\log C_{\rm st})T
\le A_0-T^*T.}
\tag{13}
$$

If the accepted filtering estimate is
$i^*(A_0-G)i\le\delta_{\rm st}I$, its logarithmic cost is at most $\delta_{\rm st}$ on the original space. This can tend to zero even when $A_0\ge\eta I$ only gives a fixed $\eta<1$ and $1-a$ does not tend to zero. Also $C\le C_{\rm st}$, so the full covariance logarithm is generally larger. The two costs must not be identified.

For a chain $S_j=K_jS_{j-1}$ of contractions, the nonnegative stage norm losses telescope:

$$
\sum_{j=1}^r(S_{j-1}^*S_{j-1}-S_j^*S_j)
=A_0-S_r^*S_r.
\tag{14}
$$

Each intermediate output has the logarithmic estimate of (13) at that stage. An earlier logarithmic potential is not automatically a final-output multiplication operator. Its transportation would need the actual later maps.

There is a direct final-output case. If the actual last scalar profile $0\le V\le1$ factors as

$$
T=V S,\qquad S^*S\le A_0,
\tag{15}
$$

then multiplication functional calculus gives

$$
T^*(-\log V^2)T
=S^*[-V^2\log V^2]S
\le S^*S-T^*T
\le A_0-G.
\tag{16}
$$

The actual $V$ may contain the postfilter $\chi$ and the later scalar $G_U$; a constant fermion projection commutes with both, and an exact Casimir frame also commutes with scalar coordinate profiles. Their actual order and the ambient factorization must be retained. The original norm loss paid for these stages, rather than an arbitrary replacement profile, controls (16).

For the concrete terminal chain write $T=G_U R\chi S$, with $R$ the actual constant Casimir projection. Its positive losses are

$$
\begin{aligned}
D_\chi&=S^*(I-\chi^2)S,\\
D_R&=S^*\chi(I-R)\chi S,\\
D_U&=S^*\chi R(I-G_U^2)R\chi S,\\
S^*S-T^*T&=D_\chi+D_R+D_U.
\end{aligned}
\tag{16a}
$$

The separate logarithmic costs of $\chi$ and $G_U$ are bounded by $D_\chi$ and $D_U$, respectively, using $-t\log t\le1-t$. In particular, for $V=\chi G_U$ the finer quantity $i^*(D_\chi+D_U)i$ suffices in (18). If the chosen initial row $S_0$ precedes these stages, the accepted canonical loss $\delta_{\rm can}$ and later localization loss $\delta_{\rm loc}=O(m)$ give $\delta_{\rm st}\le\delta_{\rm can}+\delta_{\rm loc}$. If that row begins after a mask, its earlier loss must instead be supplied separately. The possibly fixed branch loss $I-A_0$ is not added to this stage estimate.

## Adjustable actual profile capacity

Retain the fiberwise density interface from [actual source capacity](core-source-weight-capacity.md): for every finite original projection $\Pi$,

$$
\rho_\ell=X_\ell\Pi X_\ell^*\le b_\ell W_\ell^2,
\qquad 0\le W_\ell\le1.
\tag{17}
$$

Let $V_\ell$ be the actual final scalar factor in (15), or any actual scalar profile for which a proven final-output bound gives

$$
\int X_\ell^*(-\log V_\ell^2)X_\ell\,d\mu(\ell)
\le\delta_{\rm st}I_{\mathscr V}.
\tag{18}
$$

Apply the established density-to-log-potential inequality fiberwise to the positive comparison form $H_\ell+(\kappa/\beta)(-\log V_\ell^2)$. Summing its Riesz estimate yields, for $d=\operatorname{rank}\Pi$,

$$
\boxed{
[\beta s a-\beta Em-\kappa\delta_{\rm st}]d
\le e^{\beta s-1}
\int b_\ell\operatorname{Tr}_{\mathscr K_\ell}
\exp[-\beta H_\ell+\log W_\ell^2+\kappa\log V_\ell^2]
\,d\mu(\ell).}
\tag{19}
$$

Here $\kappa\ge0$ and the bracket is positive. The logarithms add because $V_\ell,W_\ell$ are scalar multipliers; neither commutes with the kinetic energy. Bounded increasing potential regularizations give the same convention at their zeros.

Choosing $\beta s=1+(\beta Em+\kappa\delta_{\rm st})/a$ gives

$$
\boxed{
d\le\frac1a\exp\!\left(\frac{\beta Em+\kappa\delta_{\rm st}}a\right)
\int b_\ell\operatorname{Tr}_{\mathscr K_\ell}
\exp[-\beta H_\ell+\log W_\ell^2+\kappa\log V_\ell^2]\,d\mu(\ell).}
\tag{20}
$$

In the exact factorization case $W_\ell=V_\ell$, the actual profile becomes $W_\ell^{2(\kappa+1)}$ inside the logarithmic potential. If $\delta_{\rm st}=o(1)$, taking $\kappa$ of order $\delta_{\rm st}^{-1}$ has only a fixed exponential cost in (20). This is a variational capacity bound for the unchanged output. It does not apply the multiplier $V^\kappa$ to the actual vector.

The conditional-center argument in [actual source capacity](core-source-weight-capacity.md) applies to this genuine potential. For a true center fiber $D_{\ell,w}$ and $p=\kappa+1$, its scalar trace obeys

$$
\begin{aligned}
\Theta_{\beta,p}(\ell,w)
&=\operatorname{Tr}\exp[-\beta T_{D_{\ell,w}}+p\log W_\ell(w,z)^2]\\
&\le\int_{D_{\ell,w}}W_\ell(w,z)^{2p}
 k_{D_{\ell,w}}(\beta;z,z)\,dz.
\end{aligned}
\tag{20a}
$$

This is ordinary scalar Golden--Thompson. All other ordinary children and all Clifford factors remain in the rest trace. For the positive measure $d\nu=k_{D_{\ell,w}}(\beta;z,z)dz$, the exact layer-cake identity is

$$
\int W^{2p}\,d\nu
=p\int_0^1 t^{p-1}\nu\{W^2>t\}\,dt
\ \downarrow\ \nu\{W=1\}\quad(p\to\infty).
\tag{20b}
$$

The final limit follows by dominated convergence when the center heat trace is finite. Thus even arbitrarily large powers retain the actual plateau. This identity concerns the postfilter output profile; it does not reuse a prefilter threshold-frame identity after canonical contraction.

For instance, on a measurable actual region where $V_\ell^2\le e^{-t}$, (18) gives the conditional original-space mass bound

$$
\int X_\ell^*\mathbf1_{\{V_\ell^2\le e^{-t}\}}X_\ell\,d\mu(\ell)
\le\frac{\delta_{\rm st}}t I,
\qquad t>0.
\tag{21}
$$

This suppresses a region only if the actual profile is quantitatively below one there. The existing hard source geometry does not supply that premise on the whole thick region.

All traces in (19)--(20) are fiber traces followed by the label integral. A decomposable positive heat operator on a nonatomic label space is generally not trace class on $\mathscr K$, even when this fiber integral is finite. These expressions must not be rewritten as the global trace of that decomposable operator.

## Coherent heat rank

Define, for $\beta>0$,

$$
E_\beta=e^{-\beta H/2},\qquad
B_\beta=C^{1/2}e^{-\beta H}C^{1/2},\qquad
\widehat B_\beta=E_\beta C E_\beta.
\tag{22}
$$

The two positive operators have the same nonzero spectrum, with multiplicity. The precise all-time rank criterion is

$$
\boxed{
\dim\mathscr V
\le N_{[r_\beta,\infty)}(B_\beta)
=N_{[r_\beta,\infty)}(\widehat B_\beta),
\qquad
r_\beta=a\exp(-\beta Em/a).}
\tag{23}
$$

For an original unit vector $u$, let $g=\|Xu\|^2$. Scalar Jensen for the spectral probability measure of $H$ in $Xu/\sqrt g$ gives

$$
\langle Xu,e^{-\beta H}Xu\rangle
\ge g\exp[-\beta q_H[Xu]/g]
\ge a\exp(-\beta Em/a).
\tag{24}
$$

The last inequality follows because $g\mapsto g\exp(-\beta Em/g)$ is increasing. Thus the compression of $T^*e^{-\beta H}T$ to $\mathscr V$ is at least $r_\beta I$. Min--max gives (23), since $T^*e^{-\beta H}T$, $E_\beta C E_\beta$ and $C^{1/2}e^{-\beta H}C^{1/2}$ have the same nonzero spectra. No commutation of $C$, $H$, $G$ or the original projection is assumed.

Consequently, for every $p>0$ for which the right side is finite,

$$
\dim\mathscr V\le r_\beta^{-p}\operatorname{Tr}B_\beta^p.
\tag{25}
$$

At $\beta\asymp m^{-1}$, $r_\beta$ stays a fixed positive number when $a$ and $E$ do. This avoids the failure of the weaker linear threshold $a-\beta Em$ at long times.

## Actual coherent trace

If the ambient rows, rather than only their restriction to $\mathscr V$, obey

$$
T_\ell T_\ell^*\le\widetilde b_\ell\widetilde W_\ell^2,
\tag{26}
$$

then Tonelli applied to an original orthonormal basis gives

$$
\begin{aligned}
\operatorname{Tr}\widehat B_\beta
&=\|E_\beta T\|_{\rm HS}^2\\
&=\int\operatorname{Tr}
 e^{-\beta H_\ell/2}T_\ell T_\ell^*e^{-\beta H_\ell/2}
 \,d\mu(\ell)\\
&\le\int\widetilde b_\ell\operatorname{Tr}
 \widetilde W_\ell e^{-\beta H_\ell}\widetilde W_\ell
 \,d\mu(\ell).
\end{aligned}
\tag{27}
$$

Finiteness proves that the coherent operator is trace class. The ambient bound (26) is stronger in scope than (17); it can be supplied by the actual ambient row norms, but must not be inferred by dropping the unknown original projection from (17).

Higher powers retain source coherence. In particular, whenever the kernel representation and the Hilbert--Schmidt integral are valid,

$$
\operatorname{Tr}\widehat B_\beta^2
=\iint
\left\|e^{-\beta H_\ell/2}T_\ell T_{\ell'}^*
 e^{-\beta H_{\ell'}/2}\right\|_{\rm HS}^2
\,d\mu(\ell)\,d\mu(\ell').
\tag{28}
$$

The formula follows first for finite label partitions or simple kernels and then by Hilbert--Schmidt approximation. Integer higher powers are cyclic integrals of the same actual pair kernel when the products are trace integrable. Their order cannot be replaced by products of scalar source probabilities or by independent vacuum overlaps.

There is an exact positive second-moment deficit:

$$
\widehat B_\beta-\widehat B_\beta^2
=E_\beta C(I-C)E_\beta
 +E_\beta C(I-e^{-\beta H})CE_\beta\ge0.
\tag{28a}
$$

The first term measures the actual covariance defect. The second measures energy leakage from its coherent range, and can remain positive even if $C$ is a projection. When the first moment is finite, subtracting these two positive traces gives its exact reduction to the second moment. A numerical amount requires estimating the true kernel; positivity by itself does not establish a strict uniform gain.

## Conditional heat certificate

Let $0\le Q\le I$ be any fixed actual condition operator on $\mathscr K$. It may be a labelwise geometric indicator, a fractional scalar profile, a constant fermion condition or a specified nonlocal operator. Define

$$
\gamma_\beta=
\|Q^{1/2}E_\beta C E_\beta Q^{1/2}\|,
\qquad
B_{\beta,\rm good}=(I-Q)^{1/2}E_\beta C E_\beta(I-Q)^{1/2}.
\tag{29}
$$

The direct conditional rank estimate is

$$
\boxed{
\dim\mathscr V
\le N_{[r_\beta-\gamma_\beta,\infty)}(B_{\beta,\rm good})
\le(r_\beta-\gamma_\beta)^{-p}\operatorname{Tr}B_{\beta,\rm good}^{p},
\quad \gamma_\beta<r_\beta.}
\tag{30}
$$

Indeed, $\|Q^{1/2}E_\beta T\|^2=\gamma_\beta$, while (24) gives $i^*T^*E_\beta^2Ti\ge r_\beta I$. Subtraction proves
$i^*T^*E_\beta(I-Q)E_\beta Ti\ge(r_\beta-\gamma_\beta)I$, and min--max proves (30). This works at inverse-mass time and makes no form claim for a sharply localized output.

There is a separate certificate for the actual original Gram in the complementary condition:

$$
\boxed{
X^*(I-Q)X\ge
\left[a-\left(\sqrt{\gamma_\beta}+
 \sqrt{\beta Em/4}\right)^2\right]I.}
\tag{31}
$$

The scalar inequality $(1-e^{-t/2})^2\le t/4$ gives
$\|(I-E_\beta)Xu\|^2\le\beta q_H[Xu]/4$. One proof is to set $x=t/2$ and observe that the derivative of $x/2-(1-e^{-x})^2$ equals $2(e^{-x}-1/2)^2\ge0$. Then
$\|Q^{1/2}Xu\|\le\sqrt{\gamma_\beta}\|u\|+\sqrt{\beta Em/4}\|u\|$, proving (31). This estimate is useful at times for which its displayed coefficient is positive; (30) need not satisfy that extra short-time requirement.

For a labelwise $Q$, the actual kernel in $\gamma_\beta$ is

$$
K_{\ell\ell'}=
Q_\ell^{1/2}e^{-\beta H_\ell/2}
T_\ell T_{\ell'}^*
 e^{-\beta H_{\ell'}/2}Q_{\ell'}^{1/2}.
\tag{32}
$$

For example a positive weight $p(\ell)$ and an estimate
$\int\|K_{\ell\ell'}\|p(\ell')\,d\mu(\ell')\le\Gamma p(\ell)$, together with the corresponding adjoint estimate, give $\gamma_\beta\le\Gamma$ by the operator-kernel Schur argument. This is a concrete condition on the actual canonical analysis row. No geometric support statement alone gives it.

There is also a direct conditional-energy capacity. Suppose the genuine conditional gap gives the form inequality $H\ge v m(I-Q)$, with $v>0$, and put $e_\beta=\beta Em/4$. For $p\ge1$,

$$
\boxed{
\dim\mathscr V
\le
\frac{\operatorname{Tr}(Q^{1/2}E_\beta C E_\beta Q^{1/2})^p}
{[\sqrt{a-E/v}-\sqrt{e_\beta}]^{2p}},
\qquad a-E/v>e_\beta.}
\tag{32a}
$$

To prove it on a $d$-dimensional original subspace, the actual energy and total Gram imply
$\operatorname{Tr}X^*QX\ge(a-E/v)d$. The Hilbert--Schmidt triangle inequality and the proof of (31) give

$$
\sqrt{(a-E/v)d}
\le\|Q^{1/2}E_\beta X\|_{\rm HS}+\sqrt{e_\beta d}
\le d^{(1-1/p)/2}
 [\operatorname{Tr}(Q^{1/2}E_\beta C E_\beta Q^{1/2})^p]^{1/(2p)}
 +\sqrt{e_\beta d}.
\tag{32b}
$$

The last inequality is the variational bound on the top $d$ singular values followed by scalar Hölder. Rearranging proves (32a). For the conditional-center example, $Q$ observes the actual region where the auxiliary gap is small. This argument uses the necessary small-gap occupation of a low-energy row and bounds that region's coherent capacity. It does not infer high-gap occupation from support geometry and does not claim an energy estimate for $QX$.

## Heat approximation interface

Suppose a bounded self-adjoint approximation $A_\beta$ to the genuine heat operator has a proved norm bound

$$
\|e^{-\beta H}-A_\beta\|\le\varepsilon_\beta.
\tag{33}
$$

Then $\widetilde B_\beta=C^{1/2}A_\beta C^{1/2}$ obeys

$$
\|B_\beta-\widetilde B_\beta\|
\le\|C\|\varepsilon_\beta\le\varepsilon_\beta,
\qquad
\dim\mathscr V\le
N_{[r_\beta-\varepsilon_\beta,\infty)}(\widetilde B_\beta)
\tag{34}
$$

provided $\varepsilon_\beta<r_\beta$. The last count is understood via min--max; if the approximation is positive, its positive Schatten moments also give the corresponding rank bound. There is no dimension multiplier in the error. In particular an actual coherent Casimir-band heat approximation can be inserted here while keeping $C$ exact.

The new [quantum Casimir transport](core-casimir-quantum-transport.md), equations (20)--(22), supplies exactly such a positive approximation on its stated uniformly bounded native domains. With $A=C_F/N^3$, $F_{s,w}=w^{-1/2}g((A-s)/w)$, and the genuine form restriction $H_{J_s}$ to $J_s=[s-2w,s+2w]$, it is

$$
A_{\beta,w}=\int F_{s,w}e^{-\beta H_{J_s}}F_{s,w}\,ds,
\qquad 0\le A_{\beta,w}\le I.
\tag{34a}
$$

At $\beta\asymp m^{-1}$ and $w=N^{-\alpha}$, $0<\alpha<1/3$, that source gives

$$
\varepsilon_{\beta,w}
\le C N^{-2/3+2\alpha}
 +C N^{10/3+\alpha}e^{-cN^{2/3-2\alpha}}=o(1).
\tag{34b}
$$

Its hypotheses are a nonnegative native Hamiltonian whose scalar kinetic and quartic parts commute with $A$, a uniformly bounded Yukawa perturbation of $A$-bandwidth $34N^{-2}$, and the accepted double-commutator bound. All physical Clifford factors remain. The ordinary/doubled normalization and comparable-rank parent dilations must be transferred exactly before using the time in (34b). The same uniform estimate applies fiberwise before forming the full coherent product. Combining (23), (25) and (34) gives, for any finite positive Schatten numerator,

$$
\dim\mathscr V
\le(r_\beta-\varepsilon_{\beta,w})^{-p}
\operatorname{Tr}\bigl(C^{1/2}A_{\beta,w}C^{1/2}\bigr)^p.
\tag{34c}
$$

This imports an operator-norm approximation, not a trace-norm assertion. The full $C$ is retained between the genuine compressed quantum heat factors; it is not replaced by the stage covariance or a Casimir diagonal.

## Limitation and next quantity

The actual $J^*$ in (3) is a coisometry on its normalized vacuum range. Removing the earlier observation row and chart restrictions gives the output covariance $\chi F^2\chi$, with defect

$$
I-\chi F^2\chi=(I-\chi^2)+\chi(I-F^2)\chi.
\tag{35}
$$

The actual filter equals one on a central spectral interval, and $\chi$ can equal one on a thick source set. Thus these last factors do not give a uniform positive covariance defect on that set. The small target energy is also far below the width squared of the established slow filter. The vacuum contraction alone does not force a small output density.

Equations (19)--(21) are the valid consequence when the actual scalar fractional profile is quantitatively below one. Equations (23), (28) and (30) are the stronger coherent alternatives when suppression arises through the true source-row correlations. The remaining analytic target is an upper bound on the actual $B_\beta$ spectrum, or on $\gamma_\beta$ and $B_{\beta,\rm good}$, at a useful time. All ordinary children, the physical Fock trace and the complete source kernel remain in that target.

## Provenance

The ambient canonical contraction and actual factor order are the accepted quadratic-return interfaces. The original Gram, native energy and fiber density are the accepted localization and source-capacity interfaces. Equations (7)--(34) are new analytic consequences derived above; the explicit terminal-loss, profile-power, second-moment-deficit and conditional-energy arguments incorporate the new helper derivation read in full. Equations (34a)--(34b) use the new quantum-transport source, also read in full. No external source, numerical computation, partner-local material or assumption about an ordinary-child kernel is used.

## Forward interface

The sixty-ninth batch inserts proved original tube occupation into the full reference covariance without cutting the actual output. It evaluates normalized-vacuum conditional and common-branch threshold-pair kernels, retaining the actual filter order and the remaining cross-splitting capacity problem. See the [new derivation](core-coherent-source-capacity.md).
