# Homogeneous model-energy insertion

Date: 2026-10-13. Status: a separated model-energy insertion estimate for the actual cut extraction, obtained from its Hamiltonian defect in the dual charge graph space, and relative Dini regularity of the resulting insertion error. The argument retains the angular source and the actual scalar-neck mismatch; it never bounds a radius times that charge source by the parent charge norm. The charge-pair conversion uses the newly proved relative spatial tail for the doubly energy-localized child charge remainder. The resulting [zero-uniform application](su3-zero-uniform-lap.md) is stated separately. These deductions await independent review.

The unit entry was read in full. The starting obstruction is [homogeneous zero current](su3-homogeneous-zero-current.md). The actual extraction, enlarged extraction, and neck control used below are those of [homogeneous extraction](su3-homogeneous-extraction.md); the fixed-energy ordinary argument is in [localized child intertwiner](su3-local-child-intertwiner.md). The compact ground-annihilating child cutoff from [ground-preserving homogeneous cutoff](ground-preserving-homogeneous-cutoff.md) is not inserted into the extraction argument.

## Source space and statement

Write

$$
H=Q^2,\qquad P=1-\Pi_0(H),\qquad
K=S^2=H_2+T_y,\qquad L=I^*.
\tag{1}
$$

Here $L$ is the actual cut physical extraction, with the normalized compact fast section, exact density, angular cutoff, and inner radial cutoff. The child space in $K$ is the complete physical child Hilbert space. No child point projection is removed. Let $\mathcal G=D(S)$ with norm $\|u\|_{\mathcal G}^2=\|u\|^2+\|Su\|^2$, and let $\mathcal G^*$ be its anti-dual with the central model Hilbert space as pivot.

Choose a smooth compact parent factor $g$ supported in $[0,a]$, and a smooth compact model factor $f_0$ satisfying

$$
f_0=1\quad\hbox{on }[0,b],\qquad 0\le a<b.
\tag{2}
$$

Values below zero have no significance. For a smooth outer cutoff $\chi_R$ equal to zero on $r<R$ and one on $r>2R$, the estimate is

$$
\boxed{
\|(1-f_0(K))Lg(H)PQ^{-1}\|_{\mathcal H\to\mathcal G}\le C,
\qquad
\|\chi_R(1-f_0(K))Lg(H)PQ^{-1}\|_{\mathcal H\to\mathcal G}
\le CR^{-1}.
}
\tag{3}
$$

Changing the fixed constants in the two radii does not change the conclusion. The inverse charge in (3) means the bounded extension obtained by spectral regularization on $P\mathcal H$. An unweighted $Q^{-1}u$ is not assumed to exist for every source $u$.

The same conclusion holds with $Q^{-1}$ omitted, or with an additional bounded parent spectral multiplier. Constants in (3) depend on the fixed separation $b-a$. This is not a small-energy resolvent gluing estimate with a separation tending to zero.

## Hamiltonian defect

On the physical smooth core, put

$$
F=SL-LQ,
\qquad
\mathcal E=KL-LH=SF+FQ.
\tag{4}
$$

The last equality is initially a form identity. Its useful extension is

$$
\mathcal E:
\bigl(D(Q^2)\cap P\mathcal H,\ \|Qv\|+\|Q^2v\|\bigr)
\longrightarrow\mathcal G^*.
\tag{5}
$$

For every exterior cutoff as above, it has the quantitative tail

$$
\boxed{
\|\chi_R\mathcal E v\|_{\mathcal G^*}
\le CR^{-1}\bigl(\|Qv\|+\|Q^2v\|\bigr).
}
\tag{6}
$$

Multiplication in (6) is multiplication of a distribution. The source before the outer cutoff retains the extraction cone, so its part with $r<CR$ has bounded total model support. The proof of (6), including its angular part, follows next.

For the bulk term the actual estimate is

$$
\|r^{3/2}F^{\rm bulk}v\|\le C\|Qv\|.
\tag{7}
$$

Pair $SF^{\rm bulk}v$ against a model form vector and move $S$ to that vector. Multiplication by an exterior cutoff adds only $[S,\chi_R]F^{\rm bulk}v$, whose coefficient is $O(R^{-1})$. Applying (7) to $v$ and $Qv$ bounds this part of (6), with the stronger exterior rate $R^{-3/2}$.

For one retained angular term, let

$$
M=[S,\theta],\qquad F_+=SL_+-L_+Q,
\tag{8}
$$

where $L_+$ is the corresponding enlarged extraction. The exact identity is

$$
\boxed{
SM L_+ +M L_+Q=[K,\theta]L_+-MF_+.
}
\tag{9}
$$

This identity uses the anticommutator $SM+MS=[K,\theta]$; it is not an estimate for the ordinary commutator $[S,M]$. Since $M=O(r^{-1})$ and $F_+$ obeys the homogeneous unweighted extraction bound, the last term in (9) has an $O(R^{-1})$ exterior Hilbert-space norm, bounded by $\|Qv\|$.

It remains to treat $[K,\theta]L_+v$ in $\mathcal G^*$. This is precisely where the actual angular geometry enters.

## Regular-neck estimate

On a dyadic regular neck of radius $R$, the homogeneous extraction calculation supplies

$$
L_+v=T f_{0,R}+d_R,
\qquad
\|d_R\|\le CR^{-1/2}\mathfrak a_R(v),
\qquad
\|\nabla f_{0,R}\|+R^{-1}\|f_{0,R}\|
\le C\mathfrak a_R(v),
\tag{10}
$$

with $\sum_R\mathfrak a_R(v)^2\le C\|Qv\|^2$. All factors in (10) have compatible enlarged annular support. The map $T$ is the known internal scalar embedding into the full physical child space. The error $d_R$ includes the complete internal complement and the actual nested/scalar coordinate discrepancy. It has no asserted small derivative norm.

The intrinsic slow extension of the scalar cutoff obeys the known-section identity from [full Hamiltonian neck](su3-coupled-escape.md#full-hamiltonian-neck), equation (24):

$$
\|([K,\theta]T-T[K_0,\theta])f\|
\le C\bigl(R^{-2}\|f\|+R^{-5/2}\|\nabla f\|\bigr),
\qquad K_0=-\Delta_{x,y}/2.
\tag{11}
$$

This uses derivatives of the known section and the exact density. The normal component of $d\theta$ has size $O(|Y|/R^2)$; multiplying a fast Gaussian derivative costs $O(R^{1/2})$, leaving an $O(R^{-2})$ fast norm. Thus (11) does not assume that a physical Clifford multiplier preserves the fast vacuum. Other compatible extensions have the same retained section remainder. Since the free scalar commutator is first order with coefficients $O(R^{-1})$ and $O(R^{-2})$, (10)--(11) give

$$
\|[K,\theta]T f_{0,R}\|\le CR^{-1}\mathfrak a_R(v).
\tag{12}
$$

For the mismatch, use the actual Cartesian product expression

$$
[K,\theta]=-\nabla\theta\cdot\nabla-\tfrac12\Delta\theta.
\tag{13}
$$

Its adjoint acts on the test vector. On the annular support, the child Yukawa potential has norm at most $CR$, while the quartic potential is nonnegative. If $\zeta_R$ is an enlarged annular cutoff and $w\in\mathcal G$, local charge IMS therefore gives

$$
\|\nabla(\zeta_Rw)\|
\le C\bigl(\|\widetilde\zeta_RSw\|+R^{1/2}\|\widetilde\zeta_Rw\|\bigr).
\tag{14}
$$

The $O(R^{-1})$ cutoff contribution is absorbed into the second term. Equations (10), (13), and (14) imply

$$
\begin{aligned}
|\langle w,[K,\theta]d_R\rangle|
&\le C\bigl(R^{-1}\|\nabla(\zeta_Rw)\|+R^{-2}\|\zeta_Rw\|\bigr)\|d_R\|\\
&\le CR^{-1}\mathfrak a_R(v)
\bigl(\|\widetilde\zeta_RSw\|+\|\widetilde\zeta_Rw\|\bigr).
\end{aligned}
\tag{15}
$$

In particular, no derivative is placed on $d_R$. Bounded annular overlap and Cauchy--Schwarz sum (12) and (15), proving (6) for every proper/scalar angular transition. Angular factors depending only on the outer coordinate have the simpler bound directly from $\|\nabla_yL_+v\|\le C\|Qv\|$ and $\|r^{-1}L_+v\|\le C\|Qv\|$; they need no internal scalar comparison. The fixed compact radial and frame patch terms are bounded by local Hardy and charge regularity and contribute no exterior tail.

The cutoffs and estimates are first applied on smooth physical and model cores. Equations (7), (10), and (14)--(15) give continuous form extensions to the spaces in (5). This proves (5)--(6) as a source-space statement, not merely as a formal use of (4).

## Separated functional calculus

There is an elementary divided-difference expansion that avoids a singular inverse-charge source norm. Define

$$
b_n(k)=(1-f_0(k))k^{-n-1},\qquad n\ge0.
\tag{16}
$$

Since $1-f_0$ vanishes on $[0,b]$, these are smooth model multipliers. With an initially regularized inverse charge, the exact identity is

$$
\boxed{
(1-f_0(K))Lg(H)PQ^{-1}
=\sum_{n=0}^{\infty}b_n(K)\mathcal E H^n g(H)PQ^{-1}.
}
\tag{17}
$$

Indeed the finite sum telescopes to the left side minus

$$
(1-f_0(K))K^{-N-1}L H^{N+1}g(H)PQ^{-1}.
\tag{18}
$$

For each fixed spectral regularization, (18) tends to zero in ordinary norm because $a/b<1$. On the other hand,

$$
\|b_n(K)\|_{\mathcal G^*\to\mathcal G}
=\sup_{k\ge0}(1+k)|b_n(k)|\le Cb^{-n},
\tag{19}
$$

and (5)--(6), applied to $H^ng(H)PQ^{-1}u$, have right side at most

$$
Ca^n(1+\sqrt a)\|g\|_\infty\|u\|.
\tag{20}
$$

The series in (17) consequently converges absolutely in the indicated graph operator norm, uniformly in the inverse-charge regularization. The known homogeneous extraction bound $\|SLPQ^{-1}\|<\infty$, and the gap below the support of $1-f_0$, identify its limit with the bounded extension on the left. This proves the first assertion in (3).

Equation (17) is the operator version of

$$
\frac{1-f_0(k)}{k-h}
=\sum_{n\ge0}(1-f_0(k))k^{-n-1}h^n,
\qquad h\in[0,a],\quad k\in\operatorname{supp}(1-f_0).
\tag{21}
$$

No claim is made that a bounded scalar divided difference is automatically a bounded double-operator-integral multiplier. Here the absolutely convergent separated series proves the required operator statement directly.

## Exterior output

The model charge has finite propagation speed, including on the full physical child space. This follows from the first-order energy identity with a moving scalar cutoff; its Hermitian multiplication potential cancels. It extends to $\mathcal G^*$ by duality on the smooth model core.

For separated supports at distance $d\ge1$, the charge functional calculus gives

$$
\|\eta_E b_n(K)\eta_G\|_{\mathcal G^*\to\mathcal G}
\le C_N(1+n)^{N'}b^{-n}(1+d)^{-N}.
\tag{22}
$$

Here $\eta_E,\eta_G$ are smooth support cutoffs with uniformly bounded first derivatives. To see the two graph derivatives in (22), set $\beta_n(s)=b_n(s^2)$, a smooth symbol of order $-2n-2$ that vanishes near zero. Its Fourier transform and its first two time derivatives have arbitrarily decaying tails away from time zero, with constants bounded by $C_N(1+n)^{N'}b^{-n}$. For $n=0$, the constant limiting part of $s^2\beta_0(s)$ contributes only a distribution supported at time zero. Finite propagation deletes all times $|t|<d/v$. Smoothly cutting to the remaining times leaves a multiplier whose $(1+s^2)$-weighted supremum is bounded by the tail integrals of those Fourier derivatives. This proves (22) on the graph scale, including distributional sources. It does not require an unweighted norm for such a source.

Split $\mathcal E$ with a smooth outer cutoff at $R/2$. Its exterior part has the norm (6). The interior part has bounded norm (5), is supported at $r<3R/4$, and is separated from the output $r>R$. Apply (19) to the exterior source and (22) to the interior source. After (20), the sum over $n$ is bounded by a constant times $R^{-1}$ because $\sum_n(1+n)^{N'}(a/b)^n<\infty$. This proves the second assertion of (3). A commutator $[S,\chi_R]=O(R^{-1})$ accounts for the smooth output graph cutoff.

## Charge-pair conversion

The estimate (3) closes the off-diagonal insertion part of the gap. It does not assert that

$$
f_0(K)F g(H)PQ^{-1}
\tag{23}
$$

has a decaying graph tail. Its angular part remains critical before it is paired with the child remainder. A fixed high-model-energy insertion and the charge-pair conversion are different operations.

Write $\mathfrak r_2=i[q,a_2]-q$ for the ground-compressed child charge remainder, extended to the product. It annihilates the complete child ground space on both sides. In the current comparison the extra angular pairing has the form

$$
\mathfrak r_2\bigl[f_0(K)F_{\rm ang}v,\ f_0(K)Lw\bigr]
\tag{24}
$$

and its adjoint, with $v,w$ in the parent filtered homogeneous space. The first slot is a bounded model graph vector because $F_{\rm ang}v$ is bounded in ordinary model norm and $f_0$ is a fixed upper-energy filter. Before that filter it is supported on the neck $\beta\asymp r$. The second slot has bounded model charge norm by homogeneous extraction.

Choose $f_1=1$ on the support of $f_0$, and put $\Sigma=K^{1/2}$. The [relative child-current tail](relative-child-current-tail.md#charge-current-consequence), equations (41)--(45), now gives

$$
\mathcal R_0=f_1(K)\mathfrak r_2 f_1(K),\qquad
\|\Sigma^{-1}(\mathcal R_0-D_L\mathcal R_0D_L)\Sigma^{-1}\|
\le CL^{-\varepsilon_1}.
\tag{25}
$$

The cutoff $D_L$ annihilates the complete child ground space, has compact child input and output support in $\beta\le2L$, and is uniformly bounded in the homogeneous model norm. The child ground projection stays inside $\mathcal R_0$ and $D_L$ throughout this argument. The angular source in (24) need not be child-ground-orthogonal.

For an exterior regular-neck source, write $u_R=\chi_{R/2}F_{\rm ang}v$. It has $\|u_R\|\le C\|Qv\|$ and support $\beta\ge cR$. Take $L=cR/8$, decreasing the fixed constant if necessary. Let $\xi_L$ equal one on the child input support of $D_L$, with support in $\beta<3L$. Then $D_L=D_L\xi_L$. The homogeneous cutoff bound, the charge product rule, and finite propagation for the smooth compact model filter give

$$
\begin{aligned}
\|\Sigma D_Lf_0(K)u_R\|
&\le C\|\Sigma\xi_Lf_0(K)u_R\|\\
&\le C_N R^{-N}\|Qv\|.
\end{aligned}
\tag{26}
$$

For the last inequality apply the off-support estimate to both $f_0(K)$ and $Sf_0(K)$; the extra multiplier $[S,\xi_L]$ has norm $O(L^{-1})$. The two supports have distance at least $c'R$. Thus no factor $\|Q^{-1}u\|$ appears. The other slot obeys $\|\Sigma f_0(K)Lw\|\le C\|Qw\|$. Combining (25)--(26), and the corresponding homogeneous bound for $D_L$ on that second slot, yields

$$
|\mathfrak r_2[f_0(K)u_R,f_0(K)Lw]|
\le C R^{-\varepsilon_1}\|Qv\|\,\|Qw\|.
\tag{27}
$$

To localize the output of (24) to $r>R$, first replace $\chi_Rf_0(K)F_{\rm ang}v$ by $\chi_Rf_0(K)\chi_{R/2}F_{\rm ang}v$. The difference has arbitrarily small inverse-power graph norm by finite propagation; $F_{\rm ang}v$ is an ordinary bounded model source. This proves the same tail (27) after the spectral filter. The bulk part of (23) has an $O(R^{-3/2})$ graph tail by (7) and the same off-support argument.

### Outer subdivision

Auxiliary angular subdivisions depending only on $y$ must be grouped before this step. They are not regular-neck sources and need not have $\beta\asymp r$. If $\sum_j\theta_j(y)^2=1$ in one proper chart, the internal form commutes with each scalar $\theta_j$, and exactly

$$
\sum_j\mathfrak r_2[\theta_jx,\theta_jy]
=\mathfrak r_2[x,y].
\tag{28}
$$

Apply (28) to both actual charge pairs $(L_+Qv,L_+w)$ and $(L_+v,L_+Qw)$ before inserting $f_0(K)$. The equivalent signed transport cancellation is $\sum_j\theta_j[S,\theta_j]=0$. Compatible frame transitions identify the same child form by the prescribed Clifford and Jacobi covariance; any already retained geometric mismatch remains a bulk or regular-neck error. This is the same raw squared-partition identity used in [homogeneous extraction](su3-homogeneous-extraction.md#weak-current-interface) and [principal angular cancellation](su3-homogeneous-positive-current.md#principal-angular-cancellation). No spectral function is commuted through an angular cutoff in (28). After grouping, the genuine proper/scalar boundaries are exactly the neck sources treated in (25)--(27).

The initial high-model-energy insertion error is controlled by (3) and the homogeneous bound on $\mathfrak r_2$. Indeed one inserts the filter in the actual pair $\mathfrak r_2[LQv,Lw]+\mathfrak r_2[Lv,LQw]$, where $LQv$ has bounded graph norm on the parent filtered homogeneous space and $Lw$ has bounded charge norm. Every difference has a high-model-energy slot covered by (3), also with $v$ replaced by $Qv$. The child form preserves the outer coordinate, so outer cutoff factors can be placed on these slots before taking the tail norm. Multiplication by such an outer cutoff is uniformly bounded in the product homogeneous norm, by the free outer Hardy inequality and $[S,\chi_R]=O(R^{-1})$.

Finally the exact charge-square identity converts the remaining pair with $Sf_0(K)L$ into the doubly model-energy-localized child Hamiltonian remainder. Combining this identity, (3), and (27) gives an actual parent insertion-error form $E_{\rm ins}$ with

$$
\boxed{
\|E_{\rm ins}-E_{{\rm ins},R}^{\rm out}\|_{\rm rel}
\le CR^{-\alpha},\qquad \alpha>0,
}
\tag{29}
$$

where $E_{{\rm ins},R}^{\rm out}$ truncates the original pairings at outer radius $CR$. Relative norm here means $\|Q^{-1}P(\cdot)PQ^{-1}\|$. It is not truncation of an already formed bounded Riesz representative. All finite child-ground terms are retained.

## Relative regularity of the insertion error

The exterior tail (29) can be strengthened to the approximation needed for the relative Dini criterion:

$$
\|E_{\rm ins}-E_{{\rm ins},R}\|_{\rm rel}\le CR^{-\alpha'},
\qquad
\|\rho E_{{\rm ins},R}PQ^{-1}\|
+\|\rho E_{{\rm ins},R}^*PQ^{-1}\|
\le CR^M
\tag{30}
$$

for some $\alpha'>0$ and finite $M$. The construction is the compact-kernel construction of the ordinary insertion calculation, with the following source-space replacements.

First, every inverse-charge coefficient is kept in the form $\psi(Q)PQ^{-1}$ with $\psi$ smooth and compact. On a physical ball of radius $R$, ground-shift Hardy bounds its local $L^2$ norm polynomially in $R$. For every fixed integer $k\ge1$,

$$
H^k\psi(Q)PQ^{-1}=Q^{2k-1}\psi(Q)P
\tag{31}
$$

is bounded. Nested local ellipticity therefore supplies every fixed finite Sobolev order, with polynomial constants in $R$ because the BFSS coefficients and their finite derivatives have polynomial bounds. Choose an even Sobolev order above the differential order of the particular compact kernel. The assembled charge pair has only a fixed finite differential order; this argument does not require its possible third-order terms to cancel or an order-two bound for that pair. It replaces the unavailable ordinary global norm of $\psi(Q)PQ^{-1}$.

Second, before a model spectral factor the cut extraction has cone support $\beta\le Cr$, and its inverse-charge input has the weighted bound

$$
\|r^{-1}L\psi(Q)PQ^{-1}\|\le C.
\tag{32}
$$

After truncation to $r<CR$, the region $\beta>C'R$ is separated from that incoming cone. Finite propagation for the smooth model factor, including one model charge on the output, permits an additional internal cutoff with an arbitrarily small inverse-power error. To apply the off-support estimate to the weighted source (32), decompose the incoming cone and target into dyadic radial shells. The separation is comparable to the larger shell radius; the missing one input radius in (32) costs one power of that separation. The Schwartz tail has arbitrarily many powers, and the shell sum converges. Thus this step never uses an ordinary norm of the full extracted inverse-charge vector.

For the critical angular pair, use (25) at child scale $L\asymp R$ in its outer-truncated region before compactifying. Its error is $O(R^{-\varepsilon_1})$ in relative norm. The retained $D_L\mathcal R_0D_L$ has actual compact child endpoints. Its finite-rank subtraction retains the exact child ground compression; no cone or support property is assigned to the ground projection alone.

Third, on the resulting compact model slots, transfer the first-slot derivatives to form the actual kernel of fixed finite differential order. Its needed finite coefficient derivatives and the localized ground factors have polynomial bounds. Ground projections remain as their actual finite-rank kernels between these compact slots; no compact support is assigned to an uncut ground vector. Equation (31), with $k$ sufficiently large, and its model counterpart give polynomial norms for the action on the second coefficient map. For an identity model factor the differentiated known extraction kernel transfers the required finite local physical Sobolev bound; for a smooth model factor its charge functional calculus supplies the corresponding bound. Smooth spectral factors preserve a first spatial moment by the charge Fourier formula. The remaining adjoint endpoint has the form $\psi(Q)PI\varphi(S)$, with no inverse charge on that endpoint, so its first physical moment is polynomially bounded. These statements prove the second estimate of (30), and the same construction with the two slots exchanged proves the adjoint estimate. The inverse charge occurs only on the controlled input in (30).

The compact kernels can be symmetrized. Fixed small radii are harmless, and a fixed enlargement or a power change of the truncation scale changes only $\alpha'$ and $M$. This establishes (30) with the same actual cut embedding and with all parent and child ground factors retained.

The mixed estimate from [homogeneous zero current](su3-homogeneous-zero-current.md),

$$
Q^{-1}PA\rho^{-1}\in\mathcal B,
\tag{33}
$$

now bounds $\|[A,E_{{\rm ins},R}]\|_{\rm rel}$ by $CR^M$, using both range estimates in (30). The parent group is locally bounded in the homogeneous space. Duhamel on core approximants, followed by (30), gives

$$
\begin{aligned}
\|e^{itA}E_{\rm ins}e^{-itA}-E_{\rm ins}\|_{\rm rel}
&\le C\bigl(R^{-\alpha'}+|t|R^M\bigr)\\
&\le C|t|^{\alpha'/(M+\alpha')}.
\end{aligned}
\tag{34}
$$

Thus the actual insertion error is relatively Hölder, and hence relatively Dini. Together with the persistent-child comparison from the relative-tail note and the previously controlled decaying current, this supplies the missing regularity input for the zero criterion. The final application, including its reduced ground projection and its physical weight, is kept separate from the insertion statement (3).
