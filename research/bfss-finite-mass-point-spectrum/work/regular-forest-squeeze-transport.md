# Polynomial regular-forest squeeze transport

The later [gated forest budget](gated-forest-squeeze-budget.md) gives an $O(N)$ bound for the unchanged original-gate physical correction through its actual Gram defect. The [complete source-current theorem](forest-suffix-source-current.md) then gives an $N^2$ source-current cost and sufficient floor $R=C_0N^{227/14}$, including all fixed and mixed connections. These gains leave the signed stopped-child current open and do not supply the local capture or higher-rank paired-connection decay missing from the transport theorem below.

## Result

On a fully separated commuting cone, the actual cross-tree vacuum–squeeze comparison admits polynomial rank constants. Normalized Gaussian integration and the partition of pairs among tree vertices avoid a count of binary trees or gauge-chart labels. The theorem retains its gap, original-gate and common-band requirements. Those requirements are substantial and do not supply capture of a finite-mass physical state.

Let $C=\operatorname{diag}(x_1,\ldots,x_N)$, with $\sum_a x_a=0$, and define

$$
r=\left(\sum_a|x_a|^2\right)^{1/2},\quad
p=\binom N2,\quad m=16p=8N(N-1).
\tag{1}
$$

Consider two fully broken tree slices, including their chosen axes, on an enlarged common collar. For each pair use the axis assigned at its least common ancestor. Suppose every assigned directional gap in both slices and in their enlarged collar is at least $\gamma>0$. Put

$$
\rho=1+r/\gamma,\qquad
w=\left(\frac{m\rho}{\gamma}\right)^{1/2},\qquad
b=\frac{m\rho^2}{\gamma^2},\qquad
e=\frac{m^{3/2}\rho^{19/2}}{\gamma^{3/2}}.
\tag{2}
$$

All estimates below are uniform on a shell where $r,\gamma,\rho$ vary by fixed factors. Numerical constants may depend on the fixed Gaussian frequency convention and a fixed number of derivatives of the scalar profiles, but not on $N$, tree shape or number of labels.

The actual nested maps use their exact gauge unitaries, positive half-densities, common sections and fixed fast gates. Assume their entire enlarged fast-coordinate interpolation lies in the original common-band plateau. An explicit sufficient condition for this premise is given below. If $h$ is a lower bound for the radius on which every original gate equals one, retain the tail debit

$$
\tau_k=C_k\min\left\{1,
\left(\frac{m\rho}{\gamma h^2}\right)^{k/2}\right\},
\qquad k\ge1\text{ fixed}.
\tag{3}
$$

Let $J_T$ be an actual nested vacuum synthesis and $S_{T,W}$ its degree-two squeeze synthesis, with pair weights $W_{ab}$ acting on the complete Cartan fermion or an auxiliary coefficient module. The pair weights may be noncommuting. For a constant weight family set

$$
\Lambda^2=\left\|\sum_{a<b}W_{ab}^*W_{ab}\right\|.
\tag{4}
$$

After the exact common Cartan, Weyl and linear normal-coordinate identifications, the leading commuting vacuum is independent of the tree. The actual comparison with that common reference has the bounds

$$
\begin{aligned}
\|(J_T-J_{\rm ref})u\|
&\le C(e+\tau_k)\|u\|+Cb\|\nabla_Cu\|,\\
\|(S_{T,W}-S_{{\rm ref},W})u\|
&\le C\Lambda(e+\tau_k)\|u\|
+Cb\left(\sum_{a<b}\|W_{ab}\nabla_Cu\|^2\right)^{1/2}.
\end{aligned}
\tag{5}
$$

Variable weights are allowed by replacing $W_{ab}\nabla_Cu$ by $\nabla_C(W_{ab}u)$ in the last term. The analogous replacement applies to variable scalar frame entries. Equation (5) concerns local columns with center $H^1$ input and actual physical coordinate transport; it is not an $L^2$ operator-norm identification on arbitrary high center frequencies.

For a physical multiplication insertion $A(X)$ linear in the fermions, suppose on the same collar

$$
\|A\|\le a_0,\qquad \|\nabla_XA\|\le a_1.
\tag{6}
$$

Its central frozen matrix element between the common vacuum and any pair squeeze is zero. Consequently the actual cross-tree block satisfies the paired estimate

$$
\begin{aligned}
|\langle v,J_S^*A S_{T,W}u\rangle|
\le C\Lambda\{a_0(e+\tau_k)+a_1(w+b)\}\|v\|\|u\|\\
+Ca_0b\left[
\|\nabla_Cv\|\left(\sum_{a<b}\|W_{ab}u\|^2\right)^{1/2}
+\|v\|\left(\sum_{a<b}\|\nabla_C(W_{ab}u)\|^2\right)^{1/2}
\right].
\end{aligned}
\tag{7}
$$

For scalar weight families the factor $\Lambda$ in the first line can equivalently be kept inside the corresponding quadratic coefficient norm. The vector-valued form of the estimate, proved below, permits Parseval aggregation without replacing a quadratic row budget by a label count. Formula (7) is a local source interface; it does not assert that the complete actual forest source is supported on this regular cone.

## Normalized pair calculation

The pair vacuum and its exact tree identification are those in [the forest overlap theorem](forest-ground-overlap.md), equations (10)–(16). In orthogonal pair-normal coordinates let

$$
Y_{ab}=\nu r_{ab}|q_{ab}|^2,\qquad Z_{ab}=Y_{ab}-8.
\tag{8}
$$

Under the squared normalized vacuum measure, the $Y_{ab}$ are independent $\operatorname{Gamma}(8,1)$ variables. The pair squeeze is $iZ_{ab}\chi_N$. Thus, for arbitrary coefficient vectors $v_{ab}$,

$$
\left\|\sum_{a<b}iZ_{ab}\chi_N v_{ab}\right\|^2
=8\sum_{a<b}\|v_{ab}\|^2.
\tag{9}
$$

This formula does not require the weights producing the $v_{ab}$ to commute. The [pair covariance and coisometry note](commuting-forest-squeeze-gram.md) gives the associated exact total-squeeze and completion norms. In a tree, the pairs assigned to different vertices are disjoint and exhaust all pairs. The sum of their real fast dimensions is exactly $m$, not $m$ times the tree depth.

For the moment estimates put $K=8p=m/2$ and $Y=\sum_{a<b}Y_{ab}$. For a nonnegative integer $j$ define $(z)_j=z(z+1)\cdots(z+j-1)$ and

$$
A_j=8(K+2)_j,\qquad
B_j=64j(j-1)(K+2)_{j-2},
\tag{10}
$$

where $B_0=B_1=0$. Independence, or conditioning on $Y$ and using the Dirichlet distribution of $(Y_{ab}/Y)$, gives the exact matrix identity

$$
\mathbb E(Y^jZ_{ab}Z_{cd})
=A_j\mathbf1_{ab=cd}+B_j.
\tag{11}
$$

Accordingly the weighted norm is $A_j\sum\|v_{ab}\|^2+B_j\|\sum v_{ab}\|^2$. Since $\|\sum v_{ab}\|^2\le p\sum\|v_{ab}\|^2$, for every fixed $j$ it is bounded by $C_jm^j\sum\|v_{ab}\|^2$. There is no exponential dimension prefactor.

In an assigned axial slice the precision of one pair is bounded below by $c\nu\gamma/\rho$. Indeed its smallest precision is $\nu(\lambda_{ab,e})^2/r_{ab}$, and $r_{ab}\le\sqrt2r$. Therefore the same normalized estimates imply

$$
\begin{aligned}
\||t|^j\chi_N\|&\le C_jw^j,\\
\left\||t|^j\sum_{a<b}iZ_{ab}\chi_N v_{ab}\right\|
&\le C_jw^j\left(\sum_{a<b}\|v_{ab}\|^2\right)^{1/2}.
\end{aligned}
\tag{12}
$$

The second formula uses (11) with the corresponding even radial moment. This also proves (3) by Chebyshev. Failure of any individual original gate implies $|t|>h$ in the total normal variable; hence the bound covers all original gates without a union bound over tree labels. It is a conservative total-radius tail estimate, not a claim that the actual product of vertex gates is one.

## Intrinsic derivative of a squeeze column

The intrinsic connection here is the projected Euclidean connection on each $n_{ab}^{\perp}$ normal bundle, with the fermions in the fixed ambient spinor basis. It is the same convention as [the exact vacuum derivative](forest-ground-overlap.md), equation (16). It is not the untransformed derivative of an axial Gaussian.

For a Cartan variation $h=(h_a)$ set

$$
u_{ab}=D_h\log r_{ab},\qquad
H_h=\sum_{a<b}\frac{|h_a-h_b|^2}{r_{ab}^2}.
\tag{13}
$$

For constant vector weights $v_{ab}$, direct differentiation gives the exact squared derivative norm

$$
\begin{aligned}
\left\|D_h\sum_{a<b}iZ_{ab}\chi_Nv_{ab}\right\|^2
={}&16H_h\sum_{a<b}\|v_{ab}\|^2\\
&+32\left\|\sum_{a<b}u_{ab}v_{ab}\right\|^2
+4\sum_{a<b}u_{ab}^2\|v_{ab}\|^2.
\end{aligned}
\tag{14}
$$

For clarity, the bosonic derivative polynomial is $i[8\sum u_pv_p+\sum u_pZ_pv_p-\tfrac12(\sum u_pZ_p)(\sum Z_pv_p)]$. The centered gamma moments are $\mathbb EZ_p^2=8$, $\mathbb EZ_p^3=16$, and $\mathbb EZ_p^4=240$. Their expansion gives the last two terms of (14) and the radial part of its first term. The fermionic directional derivative at pair $p$ has squared norm $2|D_hn_p|^2$ and zero vacuum component; different pair derivatives are orthogonal. This adds the remaining directional part. The determinant overlap $|\langle f(n),f(n')\rangle|^2=((1+n\cdot n')/2)^8$ verifies that coefficient.

If $g=\min r_{ab}$, then $H_h\le N|h|^2/g^2$. Hence

$$
\|D_hS_W\|
\le2\sqrt{13}\,\Lambda\frac{\sqrt N}{g}|h|.
\tag{15}
$$

Variable weights add $\sqrt8\|\sum (D_hW_{ab})^*(D_hW_{ab})\|^{1/2}$. Equations (14)–(15) control the intrinsic column. The derivative of the exact axial pullback is retained separately in the following physical-coordinate estimate.

## Quantitative slice geometry

At a commuting point the complete tree slice imposes one assigned linear condition $(t_{ab})_{e_{ab}}=0$ on each pair. Descendant block rotations preserve every ancestor off-block zero, so these are the exact final linear slice conditions in the labeled color basis. The derivative of a target gauge constraint in its $ab$ gauge direction is multiplication by $\lambda_{ab,e_{ab}}$. Its inverse on the off-diagonal gauge algebra has HS operator norm at most $\gamma^{-1}$.

For two slices, solve the target constraint by $\exp(h)$. The HS commutator inequality $\|[A,B]\|_{\rm HS}\le2\|A\|_{\rm HS}\|B\|_{\rm HS}$ gives a contraction argument, uniform in matrix dimension, on $|t|\le H$ provided $\rho H/\gamma$ is sufficiently small. Its solution and slow displacement satisfy

$$
\begin{aligned}
|h|&\le C|t|/\gamma,\\
|\Delta C|+|t'-L(C)t|&\le C\rho|t|^2/\gamma,\\
|D_C\Delta C|&\le C\rho|t|^2/\gamma^2.
\end{aligned}
\tag{16}
$$

The absence of a linear Cartan shift follows because the first commutator of a diagonal matrix with an off-diagonal generator is off diagonal. The linear map $L(C)$ is the exact pairwise axial identification from [the common-vacuum calculation](forest-ground-overlap.md); it is applied with its positive unitary half-density before estimating the remainder. Its norm and inverse are bounded by $C\rho$.

For example, the nonlinear constraint remainder is bounded by $C(|h||t|+r|h|^2)$. After applying the inverse derivative it is contractive when $\rho|t|/\gamma$ is small. This proves the first line of (16); inserting it into the diagonal part proves the second. Differentiation of the implicit equation gives $|D_Ch|\le C|t|/\gamma^2$, and therefore the third line. No compactness constant depending on $N$ is hidden in this argument.

The full fermion gauge implementer has the explicit conservative bound

$$
\|G(h)\|\le8\sum_{a<b}|\lambda_a(h)-\lambda_b(h)|
\le4\sqrt2\,N\sqrt{N-1}\,|h|.
\tag{17}
$$

This uses the honest exterior action on eight complex adjoint copies and Cauchy–Schwarz, with $\sum_{a<b}(\lambda_a-\lambda_b)^2=N\operatorname{Tr}h^2$. Its action on the full Cartan fermion module is therefore kept; it is not replaced by a scalar vacuum phase.

The physical half-density is treated by the exact unitary coordinate-flow generator, $V\cdot\nabla+\operatorname{div}V/2$, including the gauge-orbit density. Its logarithmic derivative is a trace on an off-diagonal space of dimension at most $m$; (16) bounds it by $Cm\rho|t|/\gamma$. The nonlinear fast velocity is bounded by $C\rho|t|^2/\gamma$. Acting on the Gaussian it contributes at most $C\rho^2|t|^3$, since its largest precision is at most $Cr$. Equations (12), (16) and (17) show that all these amplitude terms are bounded by

$$
C\frac{m^{3/2}\rho^{7/2}}{\gamma^{3/2}}.
\tag{18}
$$

The use of a unitary flow is useful here: no determinant ratio is bounded by an exponential in $m$. Differentiation and integration are performed in its normalized reference measure. Its slow velocity has norm at most

$$
C\frac{\rho}{\gamma}\||t|^2\chi_N\|
\le Cb,
\tag{19}
$$

which gives the center derivative term in (5). The same calculation for a degree-two squeeze uses (12), and changes only the fixed constants and its quadratic coefficient norm.

## Actual ancestor section and common-band premise

A nested ancestor section depends on the actual descendant fast background. It is not replaced by its commuting value without a debit. At a vertex with real fast dimension $m_v$, the phase-sensitive parameter estimate in [the common-band theorem](common-fast-band.md), equation (13), gives the fixed-degree weighted bound

$$
\|D\chi_v\|\le C m_v\rho^7/\gamma.
\tag{20}
$$

In (20), the common-band theorem's symbol $n$ is exactly the real fast dimension $m_v$, and its ratio $1+B_v/g_v$ is bounded by $C\rho$ while $g_v\ge\gamma/2$ on the enlarged interpolation. Its displayed first-derivative estimate therefore gives (20) directly; no new compactness constant depending on rank is used.

The child fast variables supplying that parameter have total normalized RMS at most $Cw$. Telescoping the actual normalized synthesis maps against their commuting counterparts uses contractions or isometries on the untouched sides. Since each pair occurs at one vertex,

$$
\sum_v m_v=m,
\qquad
\sum_v C m_v\rho^9w/\gamma
\le Ce.
\tag{21}
$$

There is no depth or tree-count factor in (21). The extra $\rho^2$ is a conservative allowance for a squeezed input at a noncentral common Gaussian. Here is the finite-degree justification. Its Gaussian precision and covariance have condition number at most $C\rho^2$ by the same common-band parameter estimate. In normalized oscillator variables, a weighted Euler generator is a quadratic creation/annihilation polynomial with coefficient HS norm bounded by $C\rho\,(\sum_p\|W_pu\|^2)^{1/2}$. On bosonic occupation at most two, its norm to occupation at most four is bounded by a universal constant times that coefficient norm: Cauchy–Schwarz in the creation/annihilation coefficients gives this finite-particle bound without a dimension factor. A first derivative of a Gaussian is a vacuum-plus-degree-two column; its fermionic derivative does not increase bosonic occupation. Applying the Euler generator to that derivative, and differentiating its linear-coordinate identification, costs at most an additional $C\rho^2$ times (20). The intrinsic part is also verified explicitly by (14). Thus (21) covers both vacuum and squeezed columns; the vacuum alone does not need this extra factor. The enlarged fast tube is fixed before this calculation; exact child coordinate sums and unitary block rotations bound every descendant displacement by its total fast norm.

For an explicit sufficient common-band condition, let $H$ bound that total fast norm throughout the enlarged interpolation. The actual ground-energy derivative estimate in [the common-band theorem](common-fast-band.md), equation (14), gives $|D\sqrt{e_{0,v}}|\le C\sqrt{m_v}\rho^{3/2}/\sqrt\gamma$ wherever the ground band is simple. Start at the commuting endpoint, where $e_{0,v}=0$, and integrate up to the first potential exit from that region. This gives

$$
e_{0,v}\le C m_v\rho^3H^2/\gamma.
\tag{22}
$$

The original cutoff threshold is $\delta_{0,v}=cB_v/n_v^{9/2}$, with $B_v\ge\gamma$ and child rank $n_v\le N$. The following sufficient condition makes (22) strictly smaller than $\delta_{0,v}/32$ throughout the path, so the first exit cannot occur:

$$
\boxed{\gamma\ge C N^{13/4}\rho^{3/2}H.}
\tag{23}
$$

This makes $e_{0,v}/\delta_{0,v}$ smaller than the original plateau threshold at every vertex. It also implies the elementary geometric smallness used in (16), after enlarging the fixed constant. Equation (23) is conservative and is a sufficient condition, not a necessary separation scale. Alternatively one may verify the actual plateau directly and retain that as the local hypothesis.

The physical kernel contains the original gates. Their supports give a finite total fast tube, but do not make its omitted normalized Gaussian tail small as $N$ grows. Equation (3) remains in (5) and (7), independently of (23). Combining (18)–(21), the center-flow estimate (19), and that gate tail proves (5).

## Insertion and frame aggregation

At the common commuting reference, a Cartan Clifford multiplier has zero vacuum–squeeze matrix element by $\mathbb EZ_{ab}=0$. An off-diagonal Clifford multiplier has zero matrix element by fast fermion parity. Thus

$$
J_{\rm ref}^*A(C)S_{{\rm ref},W}=0.
\tag{24}
$$

The actual multiplier differs from $A(C)$ by at most its spatial derivative times the fast displacement and the slow displacement. Equations (12) and (19) pay these by $Ca_1(w+b)$. Insert the two actual column comparisons (5) on the two sides of (24), retaining the original bounded physical multiplier. The genuine derivative terms are paired with the opposite $H^1$ input. This gives (7). In particular the estimate remains valid for a complete root scalar Clifford insertion whose actual $a_0,a_1$ bounds have been supplied; those scalar bounds are not inferred from the pair-gap hypothesis alone.

For clarity, the estimates used before taking an operator norm have the form

$$
C(e+\tau_k)\left(\sum_p\|W_pu\|^2\right)^{1/2}
+Cb\left(\sum_p\|\nabla_C(W_pu)\|^2\right)^{1/2}.
\tag{25}
$$

They follow from (11)–(12), so noncommuting weights cause no additional count. If labels $\ell$ have quadratic weight and derivative budgets

$$
\sum_{\ell,p}W_{\ell p}^*W_{\ell p}\le L_0^2I,
\qquad
\sum_{\ell,p}(\nabla W_{\ell p})^*(\nabla W_{\ell p})\le L_1^2I,
\tag{26}
$$

square (25), sum in the labels and use those operator inequalities on the actual input. The resulting bound is

$$
C\bigl[(e+\tau_k)L_0+bL_1\bigr]\|u\|
+CbL_0\|\nabla_Cu\|.
\tag{27}
$$

This is the precise absence of a factorial tree or frame-label loss. It does not replace a non-Parseval fully broken subframe by a Parseval one: its actual $L_0,L_1$ budgets must be retained, including virtual stopped labels or fallback where required.

## Rank scale and limit

The exact identity $\sum_{a<b}r_{ab}^2=Nr^2$ forces $\min r_{ab}\le\sqrt{2/(N-1)}\,r$. Thus a gap-to-total-radius fraction bounded away from zero is impossible at growing rank. Write the explicit local directional condition instead as $\gamma\ge\kappa r/\sqrt N$, with $0<\kappa\le1$. The displayed constants then simplify to

$$
e\le C\kappa^{-11}N^{17/2}r^{-3/2},\qquad
b\le C\kappa^{-4}N^4r^{-2},\qquad
w\le C\kappa^{-1}N^{3/2}r^{-1/2}.
\tag{28}
$$

Fixed normalization factors are absorbed into $C$. This is a conditional local cone scale, not an assertion that configurations with fixed $\kappa$ exist at every rank; spatial packing can impose additional restrictions. A lower bound on physical pair lengths alone does not imply this assigned directional-gap condition. Choosing axes or a continuous angular frame must pay its own explicit directional-gap and derivative budget.

At the formal scale $r\asymp N^{5/6}$ and fixed $\kappa$, the first displayed upper-bound coefficient grows as $N^{29/4}$ and the second as $N^{7/3}$. This certificate therefore supplies no small error on that scale; it is not a lower bound on the actual error. The original-gate tail in (3) is another independent limitation. Neither increasing the exterior floor nor proving a polynomial coefficient supplies actual source capture or useful global exclusion at energy $E\asymp N^{-1}$.

The completed result is an explicit local polynomial transport theorem, including the true ancestor-section and gate debits, exact finite-degree Gaussian control and count-free quadratic aggregation. Interacting stopped cores, transitions to different terminal partitions and rank-uniform capture remain outside its statement.

The exact own-unit entry was reread in full and the Markdown style skill is applied. A focused helper derived the exact derivative and normalized moment identities (11) and (14), coordinated with the separate all-pair squeeze/coisometry work to avoid duplicating its Gram theorem. No numerical experiment, external source, other research unit, forum, AGENTS2.md, metadata change or commit is used here. This new batch-81 derivation awaits independent review; the original finite-mass existence question remains unresolved.
