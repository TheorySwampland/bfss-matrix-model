# Stopped-child current and internal energy

## Result and scope

The signed stopped-child current of the actual forest can be replaced by its nonnegative retained internal energy, a quantitatively controlled forced-current error, and one explicit partial-dilation current of the complete retained correction. The corrected five-halves source is sufficient for this replacement. Moving the retained correction into the canonical source before applying stopped-child dilation would lose a necessary half power.

For an actual massive eigenmultiplet, the resulting alternative, with an arbitrarily small relative error after the stated polynomial enlargement of the floor, is

$$
E_{\rm free}
=\mathcal J_{B}^{\rm stop}
+O(\epsilon_N\varepsilon\|\Psi\|^2).
$$

Here $\epsilon_N$ is the explicit error in (25), $E_{\rm free}$ is the actual canonical free-center kinetic energy of the analyzed coefficient, and $\mathcal J_B^{\rm stop}$ is the regularized partial stopped-dilation current of the **complete** retained correction. The error tends to zero if the corresponding floor ratios diverge. In particular, if this correction current is small, essentially the entire eigenstate energy must remain in stopped interacting children. If a fixed energy fraction reaches free centers, the correction must supply a positive current of that size.

The correction current admits an exact expansion into the original local diagonal/connection insertions. The error in replacing the contracted backward coefficient by the actual prefix coefficient is controlled by the proved three-halves reconstruction defect and decays with the floor. The primitive local partial-dilation current remains unresolved; total homogeneity does not determine it.

This is a thirtieth-batch derivation, pending independent review. The inputs are [Physical current of the full stopping forest](forest-physical-current.md), [Physical weak curvature and virial domain](physical-virial-domain.md), [Recursive eigenstate source](recursive-eigenstate-source.md), and [Adaptive physical forest frame](adaptive-forest-frame.md). The entry was reread in full. No child eigenstate premise or external spectral result is used.

## Actual corrected coefficient

Fix an actual physical eigenmultiplet

$$
Q_{N,\alpha}\Psi=q\Psi\Gamma_\alpha,\qquad
q=\sqrt\varepsilon,\qquad
\frac{a_*}{2N}\le\varepsilon\le\frac{b_*}{2N},
\qquad 0<a_*<b_*.
\tag{1}
$$

All inner products include the finite right-Clifford multiplet index and are linear in the second argument. Let $\eta=\mathfrak F\Psi$ be the actual final forest coefficient, and set $M=\|\Psi\|$. On each terminal canonical product write

$$
T_\alpha=S_\alpha+D_{\rm free,\alpha},\qquad
S_\alpha=\sum_{v\ {m stopped}}\text{graded }Q_{v,\alpha}.
\tag{2}
$$

All stopped physical cores remain present. Rank-one leaves have zero internal charge. The exact graded identities give

$$
\{S_\alpha,D_{\rm free,\alpha}\}=0,\qquad
E_{\rm stop}:=\|S_\alpha\eta\|^2
=\sum_v q_v[\eta],\qquad
E_{\rm free}:=\|D_{\rm free,\alpha}\eta\|^2,
\qquad E_{\rm can}=E_{\rm stop}+E_{\rm free}.
\tag{3}
$$

These energy quantities are independent of $\alpha$. Products and sums in (2)--(3) include the actual terminal-label direct sum, so there is no label-count loss.

Keep the recursive retained correction and source in their proved convention:

$$
\boxed{
(T_\alpha+B_\alpha)\eta=q\eta\Gamma_\alpha+s_\alpha.
}
\tag{4}
$$

Let $\Omega=(R^2+\rho^2)^{1/2}$ be the actual total canonical radius, including every stopped child and free center. Above the radius thresholds of the source theorem, there are polynomial rank constants $L_N,S_N$ such that

$$
\|\Omega B_\alpha\|\le L_N,\qquad
\|\Omega^{5/2}s_\alpha\|_{\rm rms}\le S_NM.
\tag{5}
$$

The sixteen-charge root-mean-square norm is used in estimates. The full current floor and its all-form recurrence also give

$$
\|\eta\|\le M,\qquad
E_{\rm can}^{1/2}\le C_{b_*}qM
\tag{6}
$$

whenever $R\ge C_0N^{235/14}$. Increasing this floor preserves (6).

## Weighted stopped dilation

Let

$$
A_{\rm stop}=\sum_{v\ {m stopped}}
-i\left(x_v\cdot\partial_{x_v}+\frac{d_v}{2}\right),
\qquad d_v=9(n_v^2-1).
\tag{7}
$$

This is self-adjoint on its ordinary product dilation domain, with the actual direct sum over terminal labels. It dilates stopped internal coordinates and leaves the free centers fixed. Its canonical charge current is

$$
i[T_\alpha,A_{\rm stop}]=S_\alpha-3M_{{\rm stop},\alpha}.
\tag{8}
$$

At fixed rank, the signed weak multiplier theorem extends to the canonical product with spectators. Its finite-propagation resolvent proof also applies to this partial dilation: the current in (8) is charge-graph continuous, the canonical charge has a constant principal symbol and a polynomial multiplier, and its nonreal resolvent on compact tests has exponential total-radius decay. Thus $T_\alpha\in C^1(A_{\rm stop})$. This assertion concerns $T_\alpha$; no $C^1$ property of the nonlocal $B_\alpha$ is assumed.

A quantitative weighted generator bound is available without an outer moment. The canonical Yukawa estimate is

$$
|Y|\le CN^{3/2}\rho.
\tag{9}
$$

Apply the canonical form to $\Omega^{-1/2}\eta$. The scalar charge commutator is bounded by $C\Omega^{-3/2}$, and $\rho/\Omega\le1$. Consequently

$$
\|\Omega^{-1/2}\nabla\eta\|
\le C\left(R^{-1/2}E_{\rm can}^{1/2}
+N^{3/4}\|\eta\|+R^{-3/2}\|\eta\|\right).
\tag{10}
$$

Since the stopped radius is at most $\rho$ and $\sum_vd_v\le9N^2$, this proves

$$
\boxed{
K_A:=\|\Omega^{-3/2}A_{\rm stop}\eta\|
\le C\left(R^{-1/2}E_{\rm can}^{1/2}
+N^{3/4}M+N^2R^{-3/2}M\right).
}
\tag{11}
$$

The expression on the left is initially the distributional derivative and belongs to the indicated weighted Hilbert space by (10). It does not assert $A_{\rm stop}\eta\in L^2$.

For a precise regularization put

$$
A_\epsilon=A_{\rm stop}(1+\epsilon^2A_{\rm stop}^2)^{-1},
\qquad 0<\epsilon<1/3.
\tag{12}
$$

The partial dilation group has norm at most $e^{3|t|/2}$ on $L^2(\Omega^{-3}dx)$. The integral formula

$$
(1+\epsilon^2A_{\rm stop}^2)^{-1}
=\frac1{2\epsilon}\int_{\mathbb R}e^{-|t|/\epsilon}
e^{itA_{\rm stop}}\,dt
\tag{13}
$$

therefore proves

$$
\|\Omega^{-3/2}A_\epsilon\eta\|\le2K_A,
\qquad
\Omega^{-3/2}A_\epsilon\eta
\longrightarrow\Omega^{-3/2}A_{\rm stop}\eta.
\tag{14}
$$

In particular the pairing with $s_\alpha$ converges, since (5) gives $\|\Omega^{3/2}s\|_{\rm rms}\le R^{-1}S_NM$. The canonical $C^1$ statement gives convergence of the weak $T_\alpha$ commutator between actual charge-form vectors. This can be seen by sandwiching the bounded-resolvent commutator with $T_\alpha-z$; it does not require $A_\epsilon$ to preserve the charge domain.

## Exact corrected stopped current

Define the signed target and the actual regularized correction current by

$$
\begin{aligned}
\mathcal J_M
&=\frac{3q}{16}\sum_\alpha
\operatorname{Re}M_{{\rm stop},\alpha}
[\eta\Gamma_\alpha,\eta],\\
\mathcal J_B^{\rm stop}
&=\frac q{16}\sum_\alpha\lim_{\epsilon\downarrow0}
\operatorname{Re}\langle\eta\Gamma_\alpha,
i[B_\alpha,A_\epsilon]\eta\rangle.
\end{aligned}
\tag{15}
$$

The limit on the second line exists on these actual coefficients. It is a state-dependent current limit, not an assertion of a bounded operator limit or of $B_\alpha\in C^1(A_{\rm stop})$.

To prove this and identify the result, use (4) with the bounded $A_\epsilon$, which commutes with the right Clifford matrices. The $q$ terms cancel exactly and give

$$
\operatorname{Re}\mathfrak c_{T_\alpha+B_\alpha}(A_\epsilon)
[\eta\Gamma_\alpha,\eta]
=-2\operatorname{Im}\langle s_\alpha\Gamma_\alpha,A_\epsilon\eta\rangle.
\tag{16}
$$

All terms other than the $B$ current converge by (8), (14), and the canonical weak form theorem, proving the limit claim. Furthermore,

$$
q\operatorname{Re}\langle\eta\Gamma_\alpha,S_\alpha\eta\rangle
=E_{\rm stop}
+\operatorname{Re}\langle B_\alpha\eta,S_\alpha\eta\rangle
-\operatorname{Re}\langle s_\alpha,S_\alpha\eta\rangle.
\tag{17}
$$

The free cross term has zero real part by (3). Combining (8), (16), and (17) yields

$$
\boxed{
\mathcal J_M=E_{\rm stop}+\mathcal J_B^{\rm stop}+\mathcal R_s,
}
\tag{18}
$$

where the entire remaining forcing is

$$
\mathcal R_s=\frac1{16}\sum_\alpha\left[
\operatorname{Re}\langle B_\alpha\eta,S_\alpha\eta\rangle
-\operatorname{Re}\langle s_\alpha,S_\alpha\eta\rangle
+2q\operatorname{Im}\langle s_\alpha\Gamma_\alpha,A_{\rm stop}\eta\rangle
\right].
\tag{19}
$$

The last term means its convergent weighted pairing. There is no $M_{\rm stop}s$ term, no derivative of $s$, and no individual child eigenstate equation.

The canonical source $g_\alpha=s_\alpha-B_\alpha\eta$ would instead produce the formal last pairing $\langle g_\alpha\Gamma_\alpha,A_{\rm stop}\eta\rangle$. Its proved weight is only $\Omega g\in L^2$. Estimate (11) requires a three-halves source weight, not one. This is why retaining $B$ in (18) is essential.

## Quantitative forcing bound

Equations (5), (6), and (11) give

$$
\begin{aligned}
|\mathcal R_s|
\le{}&\left(L_NR^{-1}+S_NR^{-5/2}\right)M E_{\rm stop}^{1/2}
+2qS_NR^{-1}M K_A\\
\le{}&\beta_N\,\varepsilon M^2,
\end{aligned}
\tag{20}
$$

where at the already required floor one may take

$$
\boxed{
\beta_N=C_{a_*,b_*}\frac{\sqrt N\,L_N+N^{5/4}S_N}{R}.
}
\tag{21}
$$

For example, the dominant weighted-source term before division by $\varepsilon=q^2$ is $CqS_NN^{3/4}R^{-1}M^2$. The other terms in (20) are bounded by (21) because $R\ge N^{235/14}$.

Thus, for any prescribed small $\beta>0$, it suffices to impose

$$
R\ge R_{\rm source}(N),\qquad
R\ge C_0N^{235/14},\qquad
R\ge C_{a_*,b_*}\beta^{-1}
(\sqrt N\,L_N+N^{5/4}S_N).
\tag{22}
$$

Here $R_{\rm source}(N)$ is the explicit polynomial combination in the existing five-halves source theorem. No new uniform rank estimate for $L_N,S_N$ is presumed. Enlarging the floor in (22) controls the genuine forcing; it does not control $\mathcal J_B^{\rm stop}$.

## Internal and free energy alternative

The physical forest current and virial theorem give

$$
|\mathcal J_M-\varepsilon M^2|
\le\delta_N\varepsilon M^2,
\tag{23}
$$

where $\delta_N$ can be made small by first choosing the fixed floor constant $C_0$ large and then $N$ large. This remains valid after increasing the radius in (22).

For precision, write $e_NM=\|g_\alpha\|_{\rm rms}$ and let $d_NM^2=M^2-\|\eta\|^2$. The actual canonical equation and norm capture imply

$$
|E_{\rm can}-\varepsilon M^2|
\le\zeta_N\varepsilon M^2,
\qquad
\zeta_N=d_N+2e_N/q+(e_N/q)^2.
\tag{24}
$$

At $R\ge C_0N^{235/14}$, the all-form source estimate in the full current note gives $e_N/q=O_{a_*,b_*}(N^{-2})$, and the capture defect is smaller. Therefore $\zeta_N=O_{a_*,b_*}(N^{-2})$. This is a consequence of the actual forcing, not an assumption that $\eta$ belongs to a canonical spectral band.

Combining (3), (18), and (20)--(24) proves

$$
\boxed{
\begin{aligned}
|E_{\rm stop}+\mathcal J_B^{\rm stop}-\varepsilon M^2|
&\le(\delta_N+\beta_N)\varepsilon M^2,\\
|E_{\rm free}-\mathcal J_B^{\rm stop}|
&\le(\delta_N+\beta_N+\zeta_N)\varepsilon M^2.
\end{aligned}
}
\tag{25}
$$

This is the announced alternative. For instance, if $E_{\rm free}\ge\theta\varepsilon M^2$, then $\mathcal J_B^{\rm stop}\ge(\theta-\delta_N-\beta_N-\zeta_N)\varepsilon M^2$. Conversely, a small absolute bound on $\mathcal J_B^{\rm stop}$ forces almost all energy into the actual stopped internal factors. No such bound or sign for this partial correction current has yet been proved.

## Original local insertion and compatibility defect

The remaining correction current is tied to the actual construction. The exact recursive correction has the finite expansion

$$
B_{m,\alpha}=\sum_{k=0}^{m-1}H_kU_{k,\alpha}H_k^*,
\qquad
H_k=G_{m-1}\cdots G_{k+1},
\qquad
U_{k,\alpha}=W^{\rm loc}_{k,\alpha}-K^{\rm loc}_{k,\alpha}.
\tag{26}
$$

An empty suffix is the identity. Let $\eta_{k+1}=F_{k+1}\Psi$, so $\eta=H_k\eta_{k+1}$, and put

$$
\Delta_{H_k}=I-H_k^*H_k,\qquad
A_{k,\epsilon}=H_k^*A_\epsilon H_k.
\tag{27}
$$

These $A_{k,\epsilon}$ are bounded self-adjoint operators for each $\epsilon>0$. Substitution into (15), with no inverse Gram operator, gives

$$
\boxed{
\begin{aligned}
\mathcal J_B^{\rm stop}
={}&-\frac{2q}{16}\lim_{\epsilon\downarrow0}\sum_{k,\alpha}
\operatorname{Im}\langle
U_{k,\alpha}\eta_{k+1}\Gamma_\alpha,
A_{k,\epsilon}\eta_{k+1}\rangle\\
&+\frac{2q}{16}\sum_{k,\alpha}\lim_{\epsilon\downarrow0}
\operatorname{Im}\langle
U_{k,\alpha}\Delta_{H_k}\eta_{k+1}\Gamma_\alpha,
A_{k,\epsilon}\eta_{k+1}\rangle.
\end{aligned}
}
\tag{28}
$$

The limit of the finite sum in the first line is intended; individual primitive limits are not needed. The second line converges termwise and is controlled, as follows.

The actual source/reconstruction recurrence and weighted radius transport give polynomial constants $a_N,D_N$ such that

$$
\|\Omega_{k+1}^{5/2}U_{k,\alpha}\Omega_{k+1}^{-3/2}\|
\le a_N,\qquad
\|\Omega_{k+1}^{3/2}\Delta_{H_k}\eta_{k+1}\|
\le D_NM.
\tag{29}
$$

The second estimate is the suffix version of the proved reconstruction telescoping sum: it uses the same actual local discards and omits the earlier stages. The adjoint of weighted analysis contractivity gives

$$
\|\Omega_{k+1}^{-3/2}H_k^*\Omega_m^{3/2}\|\le1.
\tag{30}
$$

Consequently (14), (29), and (30) imply that the second line of (28), denoted $\mathcal R_{\rm comp}$, satisfies

$$
\begin{aligned}
|\mathcal R_{\rm comp}|
&\le CqN a_ND_NR^{-1}M K_A\\
&\le C_{a_*,b_*}\frac{N^{9/4}a_ND_N}{R}
\,\varepsilon M^2.
\end{aligned}
\tag{31}
$$

Thus the nonisometric compatibility error in the partial current is perturbative after another explicit polynomial enlargement of the floor. Every discarded-vector feedback remains accounted for. The unestimated part is the first line of (28), involving the original local diagonal/connection and the actual suffix-compressed partial dilation.

If $B$ has an off-diagonal kernel between terminal labels, its partial-dilation derivative differentiates that kernel in the stopped coordinates of **both** labels. Those stopped coordinate sets need not agree under a common ancestor chart. Derivatives can therefore hit coordinate-identifying delta kernels and produce first-order mismatch terms. The degree-minus-one identity for a local common diagonal under total dilation does not remove these terms. Equation (28) specifies exactly the actual-range quantity that would need cancellation or a new bound.

## Scalar isometric case

There is an exact cancellation for a multiplication insertion in a scalar isometric frame. It also identifies why the geometric connection needs separate treatment. In common physical coordinates let $Vu=(a_ju)_j$, $\sum_ja_j^2=1$, and let the copied observables be

$$
A=\operatorname{diag}(A_j),\qquad
A_j=-i(f_j\cdot\nabla+\tfrac12\operatorname{div}f_j).
$$

Then $A_{\rm eff}=V^*AV$ has scalar vector field $f_{\rm eff}=\sum_ja_j^2f_j$. For a self-adjoint multiplication operator $W$, exact insertion on the actual range gives

$$
V^*i[VWV^*,A]V=i[W,A_{\rm eff}]
=-f_{\rm eff}\cdot\nabla W.
\tag{31a}
$$

No derivative of the input remains. In particular $|f_{\rm eff}|\le C\Omega$ and $\|\nabla W\|\le C_N\Omega^{-2}$ would make this actual-range current $O(C_N/R)$.

For the scalar geometric connection, instead put $L_j=[Q,a_j]$, $\mathcal C=LV^*+VL^*$ and $X=AV-VA_{\rm eff}$. The exact normal-row identity is

$$
V^*i[\mathcal C,A]V=i(L^*X-X^*L),\qquad
\langle Vu\Gamma,i[\mathcal C,A]Vu\rangle
=-2\operatorname{Im}\langle Lu\Gamma,Xu\rangle.
\tag{31b}
$$

The first-order part of $X_j$ is $-ia_j(f_j-f_{\rm eff})\cdot\nabla$. If $Q=-ic^\mu\partial_\mu+Q_0$, the coefficient of $\partial_\nu$ in $L^*X$ is

$$
K_\nu=\sum_ja_jc(\nabla a_j)(f_j^\nu-f_{\rm eff}^\nu)
=\sum_ja_jc(\nabla a_j)f_j^\nu.
\tag{31c}
$$

Normalization removes the $f_{\rm eff}$ summand but does not make $K_\nu$ zero. For a two-label scalar partition $(a_0,a_1)=(\cos\theta(x/R),\sin\theta(x/R))$ and partial vector fields $(f_0,f_1)=(x,0)$, it is $K=x a_0\partial_xa_0$, generally of order one in the transition region. The connection itself is of order $R^{-1}$. This calculation is a scalar part of the frame algebra, not a BFSS eigenstate counterexample: it shows precisely why small connection norm and actual-range compatibility alone do not bound the remaining partial geometric current. The fast contractions and their already controlled defect in (28) do not justify suppressing this term.

## Fixed-radius child localization

There is a complementary identity avoiding the partial $B$ commutator. Let $\chi_v=\chi(r_v/L)=h_v^2$ be a smooth cutoff equal to one below $L$ and zero above $2L$. Use the graded child charges and set

$$
\begin{aligned}
A_L&=\sum_v\tfrac12\{\chi_v,A_v\},\qquad
S_L=\sum_v\tfrac12\{\chi_v,Q_{v,\alpha}\},\qquad
M_L=\sum_v\chi_vM_{v,\alpha},\\
J_L&=\tfrac12\sum_v\{i[Q_{v,\alpha},\chi_v],A_v\}.
\end{aligned}
\tag{32}
$$

Then $i[T_\alpha,A_L]=S_L-3M_L+J_L$. The canonical forced equation with $g=s-B\eta$ gives the exact identity

$$
\begin{aligned}
3q\operatorname{Re}M_{{\rm stop},\alpha}[\eta\Gamma_\alpha,\eta]
={}&P_L-I_L-\operatorname{Re}\langle g_\alpha,S_L\eta\rangle
+2q\operatorname{Im}\langle g_\alpha\Gamma_\alpha,A_L\eta\rangle\\
&+q\operatorname{Re}\langle\eta\Gamma_\alpha,J_L\eta\rangle
+3q\operatorname{Re}(M_{{\rm stop},\alpha}-M_L)
[\eta\Gamma_\alpha,\eta],
\end{aligned}
\tag{33}
$$

where

$$
P_L=\sum_v\|\tfrac12\{h_v,Q_{v,\alpha}\}\eta\|^2\ge0,
\qquad
I_L=\tfrac14\sum_v\|[Q_{v,\alpha},h_v]\eta\|^2
\le CN L^{-2}\|\eta\|^2.
\tag{34}
$$

The free and other-child cross terms vanish by the graded product identities. For fixed $L$ the localized source pairing is controlled even with only $\Omega g\in L^2$: the vector coefficient of $A_L$ is bounded by $C\sqrt N L$, and (10) gives a bound of the form

$$
|\langle g_\alpha\Gamma_\alpha,A_L\eta\rangle|
\le C\sqrt N L R^{-1/2}\|\Omega g_\alpha\|
\|\Omega^{-1/2}\nabla\eta\|
+CN^2R^{-1}\|\Omega g_\alpha\|\|\eta\|.
\tag{35}
$$

Thus the forcing vanishes as the floor grows at fixed $L$. But $J_L$ is an annular first-order current, not an IMS error of order $L^{-2}$. The radial kinetic coefficient of a compactly supported dilation is $\chi+r\chi'$, which must become negative somewhere. The signed quadratic tail in (33) is also retained exactly. Accordingly this localization supplies a precise alternative involving internal energy, annular current, and interaction tail; it does not prove that a large noncommuting child exists at the natural radius.

## Remaining mechanism

Equations (18), (25), and (28) advance the stopped-current step beyond its earlier saturation statement. The genuine forcing and the suffix compatibility defect are quantitatively controlled, and the required retained internal energy is explicit. The unresolved term is a primitive partial-dilation current of the actual local correction under its actual future extraction, or equivalently the annular/tail alternative in (33).

There is no theorem here that makes that primitive current small, rules out concentration in stopped interacting energy, or forces a child of macroscopic rank. Positive point-spectrum exclusion or construction and the finite-mass accumulation question remain unresolved.
