# Binary positive physical response graph

Date: 2026-10-25. Batch: 105. The [entry](../ENTRY.md) and current next step 2 were read fully. The complete positive-window response can now be inserted into the actual normalized physical fast graph while its child cutoff remains sublinear in the center radius. The resulting physical source has norm strictly smaller than $R^{-5}$: the former complete $a_RQ\mathcal MP$ source is canceled by the reconstructed response, and its cutoff, full multiplier, center current and physical remainder are paid separately.

There is a fixed $\epsilon>0$ and an isometric physical preparation $\mathbb W_R$ for which

$$
\boxed{
\|(H_{\rm phys}\mathbb W_R-\mathbb W_RH_{W,R})f_R\|
\le C_W R^{-5-\epsilon}\|f_R\|_{H_C^J},
\qquad Pf_R=f_R,
\quad \operatorname{supp}_C f_R\subset R\mathcal A.
}
\tag{1}
$$

Here $P$ is a fixed finite complete positive point window, $\mathcal A$ is a fixed center annulus with a larger collar, $J$ is fixed, and $H_{W,R}=T_C+H|_P+a_RP\mathcal MP$. The dependence of $\epsilon$ and $J$ on the finite physical source construction is made explicit below. Above $24^{4/3}$, a fixed additional window unitary gives the same estimate with the strictly positive averaged reference.

The theorem uses ordinary center Sobolev norms. It does not assume that the response's Schwartz constants are uniform in its regularization parameter. Its time-dependent consequence retains the literal center-cutoff current; no survival in the annulus or global parent propagation is assumed. These deductions await independent review.

## Response and scale

Keep the notation of [positive window propagation](binary-positive-window-propagation.md): $H=H_2$, $P=\sum_eP_e$, $Q=1-P$, $S=Q\mathcal MP$ and

$$
X_\delta=\sum_e(H-e-i\delta)^{-1}Q\mathcal MP_e,
\qquad
B_\delta=i(X_\delta-X_\delta^*),
\qquad
V_{R,\delta}(C)=e^{ia_R(C)B_\delta}.
\tag{2}
$$

The coefficient $a_R$ equals $m(C)^{-5}$ on a neighborhood of $R\mathcal A$, where $m(C)=\sqrt{3/2}|C|$, and has a smooth nonnegative extension with $|\partial_C^\mu a_R|\le C_\mu R^{-5-|\mu|}$. All child and center Clifford components remain. The complete response estimates from [positive response domain](binary-positive-response-domain.md) are

$$
\begin{aligned}
\|X_\delta\|&\le C_W\delta^{-1/2},&
\|\mathcal MX_\delta\|&\le C_W\delta^{-7/2},\\
\|\rho^s\partial_B^\nu X_\delta\|
&\le C_{s,\nu}\delta^{-(s+2|\nu|+1/2)},&
HX_\delta-X_\delta H|_P&=S+i\delta X_\delta.
\end{aligned}
\tag{3}
$$

Use the proper full-child localization

$$
T_R=\chi_{2K}(B)\vartheta(p_B/\Lambda)\chi_K(B),
\qquad
K=R^\alpha,
\quad \Lambda=R^{2\alpha},
\quad \delta=R^{-q},
\qquad 0<q<\alpha\le\frac14.
\tag{4}
$$

The outer spatial cutoff makes $T_R$ properly supported at $|B|\le4K$ and equals one on the support of its inner plateau; all its factors are gauge invariant. The new [response localization theorem](binary-positive-response-localization.md) gives, for every fixed weighted derivative norm and every $L$,

$$
\begin{aligned}
\|(T_R-I)X_\delta\|_{s,k}
&\le C_{s,k,M}\delta^{-(s+2k+1/2)}
\left[(K\delta)^{-M}+(\Lambda\delta^2)^{-M}\right],\\
\|[H,T_R]X_\delta\|_{s,k}
+\|[\mathcal M,T_R]X_\delta\|_{s,k}
&=O(R^{-L}).
\end{aligned}
\tag{5}
$$

Here $M$ can be chosen after $L$, and $\|\cdot\|_{s,k}$ denotes the finite sum of $\rho^s$-weighted child derivatives through order $k$. The second line follows by applying the first to the actual polynomial source words. It includes both spatial cutoff currents and the complete quartic momentum-cap commutator, not merely a vector tail. The same statements hold on $P$ and $\mathcal MP$ by their fixed Schwartz range. Since $K\delta=R^{\alpha-q}\to\infty$ and $\Lambda\delta^2=R^{2(\alpha-q)}\to\infty$, every prescribed loss can be paid inside the sublinear cone.

## Finite physical source norm

Fix the finite graph, Taylor and unitary source construction of the [complete fifth-order normal form](binary-fifth-order-normal-form.md). Enlarge one integer $N\ge4$, once and for all, so that its finite child coefficient/derivative family and its center differential family are controlled by

$$
\mathfrak p_N(g)
=\sum_{|\mu|\le N}\sum_{|\nu|\le N}
\|\rho^N p_C^\mu\partial_B^\nu g\|.
\tag{6}
$$

The finite-source remainder can be bounded before rescaling the center profile: retain its actual $p_C$ words, rather than replacing them by derivatives in $C/R$. On an annular coefficient source this gives

$$
\|\widetilde{\mathcal E}_{6,R}g\|
\le C R^{-6}\mathfrak p_N(g).
\tag{7}
$$

To specify the content of this strengthening, the finite retained source jet is a finite sum of center differential words and child polynomial differential words; after all through-five terms are removed, each coefficient and the finitely many coefficient derivatives used in its kernel estimate have center size at most $R^{-6}$ times a fixed child polynomial. Increasing $N$ absorbs that polynomial and all differentiated words. The integral Taylor remainder has the same finite coefficient bounds. Proper-kernel integration by parts supplies the same estimate for the finite normalized graph terms. Thus (7) uses physical derivatives $p_C$, with no factor $R^{|\mu|}$ on the right. It is a source-Sobolev estimate, not an unrestricted $L^2$ remainder bound.

The necessary bounded realization of that source jet is given explicitly in the next section. Its center momentum cap is internal to the graph and is not an input projection. This distinction is needed both for (7) and for exact physical normalization.

For the finite window, (3) gives the explicit response cost

$$
\sum_{|\nu|\le N}\|\rho^N\partial_B^\nu X_\delta\|
\le C_N\delta^{-\nu_N},
\qquad \nu_N=3N+\frac12.
\tag{8}
$$

On $Pf=f$, the dressed coefficient obeys

$$
\boxed{
\mathfrak p_N(V_{R,\delta}f)
\le C_{W,N}\left(1+R^{-5}\delta^{-\nu_N}\right)
\|f\|_{H_C^N}.
}
\tag{9}
$$

Indeed $(V_{R,\delta}-I)P$ is the integral of $ia_RB_\delta e^{isa_RB_\delta}P$. Its child range lies in the finite span of $P$ and $X_\delta P$, so (8) costs one factor $\delta^{-\nu_N}$ and the remaining powers cost $\|a_RB_\delta\|=O(R^{-5}\delta^{-1/2})$. This quantity tends to zero. Each center derivative differentiates $a_R$ and therefore gains an inverse radius; products with several differentiated exponentials have extra powers of that same small quantity. The product rule proves (9), and the same proof works with any fixed number of center derivatives in place of $N$.

Consequently the physical order-six source on the response-dressed input is

$$
\boxed{
\|\widetilde{\mathcal E}_{6,R}V_{R,\delta}f\|
\le C_{W,N}\left(R^{-6}+R^{-11}\delta^{-\nu_N}\right)
\|f\|_{H_C^N}.
}
\tag{10}
$$

The response seminorm is multiplied by its actual amplitude $a_R$. Applying $R^{-6}\delta^{-\nu_N}$ to the whole input would lose this factor and is not the estimate used here.

## Bounded physical graph and cutoff cost

Realize the graph as in [bounded fast graph](binary-ground-fast-graph-comparison.md#bounded-fast-graph), now with the scales (4). In addition to the child momentum plateaus, insert internal center momentum plateaus of scale $\Lambda_C=R^{2\alpha}$ in its complementary graph kernels. The actual recursion gains are

$$
\frac K m=O(R^{-(1-\alpha)}),
\quad
\frac\Lambda{m^2}=O(R^{-2(1-\alpha)}),
\quad
\frac\Lambda{Km}=O(R^{-(1-\alpha)}),
\quad
\frac{K^3}{m\Lambda}=O(R^{-(1-\alpha)}).
\tag{11}
$$

The center momentum has the same cap and costs no larger ratio; its spatial plateaus vary on the larger scale $R$. The fourth ratio in (11) retains the actual force produced by the common-$U$ commutator. Thus the common small parameter is $O(R^{-(1-\alpha)})$, at most $O(R^{-3/4})$ on the chosen range. No small child energy denominator enters this construction.

For definiteness keep the existing recursion and positive-Gram expansion depth $256$, and take child and chart Taylor order $32$. The crude phase-supported Hamiltonian bound $CR^4$ from the existing construction remains valid. The recursive remainder is at most $CR^4(R^{-3/4})^{256}=O(R^{-188})$, and the indicated Taylor tail is at most $CR^4(R^{-3/4})^{32}=O(R^{-20})$. Larger normal cutoffs and finite oscillator-source enlargements retain their already controlled Gaussian tails. These are new scale bounds for the same actual construction, not evaluations of new physical coefficients.

Let $X_R^{\rm fast}$ be the resulting bounded complementary graph and $I_q$ the exact quadratic fast section. Use its exact positive normalization

$$
J_R=(I_q+X_R^{\rm fast})
(I+(X_R^{\rm fast})^*X_R^{\rm fast})^{-1/2},
\qquad J_R^*J_R=I.
\tag{12}
$$

The internal center cap makes $X_R^{\rm fast}$ bounded; it does not cap the bare input or change (12). On the high-center-momentum source tail, the actual Hamiltonian source loses at most the same crude $R^4$ and finitely many center derivatives. Taking $64$ additional ordinary center derivatives pays $\Lambda_C^{-64}=R^{-32}$ when $\alpha=1/4$. Thus, after increasing $N$ to cover the fixed source words, $J=N+64$ is sufficient for an $O(R^{-20})$ center-cap source bound. Proper center plateau tails are controlled by the same kernel integration by parts. No sharp momentum projection is used.

Use the invariant cutoff-unitary normal-form map $\mathcal U_R$ of the complete source theorem, with plateaus outside those of $T_R$. At $\alpha=1/4$ its actual coordinate and matrix generators and their required derivatives are uniformly small on the enlarged cone. Their finite flows preserve the enlarged plateaus. Combining the finite source jet, all literal cutoff commutators and (12) gives

$$
\begin{aligned}
\mathcal A_R&=J_R\mathcal U_R^*T_R,\\
\|H_{\rm phys}\mathcal A_Rg
-\mathcal A_R(T_C+H+a_R\mathcal M)g\|
&\le CR^{-6}\mathfrak p_N(g)+\mathfrak t_R(g).
\end{aligned}
\tag{13}
$$

For $g=V_{R,\delta}f$ and the choice below, $\mathfrak t_R(g)\le C R^{-20}\|f\|_{H_C^J}$. Its child part follows from (5), including $[H,T_R]$ and $[\mathcal M,T_R]$; its internal center-cap and graph parts are the bounds just given. In particular (13) is an actual physical graph identity on the response-dressed source, with complete child output. It is not obtained by assuming a uniform Schwartz bound on $X_\delta$.

## Physical Gram and source cancellation

The finite response rotation is an isometry on the input window before applying the proper cutoff. Define its finite physical Gram and normalization by

$$
G_{R,\delta}(C)
=P V_{R,\delta}(C)^*T_R^*T_RV_{R,\delta}(C)P,
\qquad
N_{R,\delta}(C)=G_{R,\delta}(C)^{-1/2}|_P.
\tag{14}
$$

For every fixed center derivative order and every $L$, the localization estimate (5) and the fixed $P$ tails imply

$$
\partial_C^\mu(G_{R,\delta}-P)=O(R^{-L}),
\qquad
\partial_C^\mu(N_{R,\delta}-P)=O(R^{-L})
\tag{15}
$$

on the enlarged center annulus. Functional calculus in the finite positive Gram proves the second statement for sufficiently large $R$. All derivative costs of $V_{R,\delta}$ are included as in (9).

The physical preparation is

$$
\boxed{
\mathbb W_{R,\delta}
=\mathcal A_RV_{R,\delta}P N_{R,\delta},
\qquad
\mathbb W_{R,\delta}^*\mathbb W_{R,\delta}=I
\quad\hbox{on the annular point-window coefficient space}.
}
\tag{16}
$$

Its actual coefficient is properly supported at child scale $K=R^{1/4}$ before the finite normal-form flow and at a fixed larger multiple afterward. It therefore remains in the physical binary cone. The continuous response has not been replaced by a point projection: it enters through $T_RV_{R,\delta}P$, with every discarded part paid in (5).

The exact model correction in [positive window propagation](binary-positive-window-propagation.md#corrected-unitary-and-exact-remainder), applied before reconstruction, cancels the complete first-order off-window source. Combining it with (10), (13) and (15) proves

$$
\boxed{
\begin{aligned}
&\|(H_{\rm phys}\mathbb W_{R,\delta}
-\mathbb W_{R,\delta}H_{W,R})f\|\\
&\quad\le C_W\Bigl[
R^{-5}\delta^{1/2}
+R^{-10}\delta^{-7/2}
+R^{-6}\delta^{-1/2}
+R^{-7}\delta^{-1/2}
+R^{-12}\delta^{-1}\\
&\hspace{36mm}
+R^{-6}+R^{-11}\delta^{-\nu_N}
+R^{-20}\Bigr]\|f\|_{H_C^J}.
\end{aligned}}
\tag{17}
$$

The first five terms are respectively the response equation residual, its full force conjugation remainder, the center-gradient current, its Laplacian, and the center connection square. The next two are the actual physical order-six source on the bare and response parts. The final term includes the child, momentum, physical-graph and finite-Gram tails. No term in (17) is an omitted continuous-child output.

For example, normalization contributes $\mathcal A_RV_{R,\delta}[H_{W,R},N_{R,\delta}]f$; (15) pays both center derivatives in this commutator, as well as its finite child matrix commutator. The same cutoff map is used before and after the reference Hamiltonian. Thus no order-one center kinetic term is multiplied by an unpaid discarded response vector.

## Explicit admissible rate

The fixed source index $N$ in (6) is chosen from the finite physical construction before choosing the response parameter. It is not allowed to grow with $R$. Set

$$
\boxed{
\alpha=\frac14,
\qquad
q=\frac1{2(3N+1)},
\qquad
\epsilon=\frac q2,
\qquad
J=N+64.
}
\tag{18}
$$

Then $0<q<\alpha$, $q\nu_N<1/2$, and every term in (17) is bounded by $CR^{-5-q/2}$. In particular the response physical remainder is at most $CR^{-21/2}$, while the regularization residual is $CR^{-5-q/2}$. This proves (1) with $\mathbb W_R=\mathbb W_{R,R^{-q}}$.

The numerical source index of the earlier finite jet was not tabulated, so (18) is an explicit rate in that fixed source order, not a claim of a particular numerical $\epsilon$ or an optimal exponent. What is proved is a strictly positive fixed exponent and a complete budget for every $\delta$-dependent source norm.

If $E_->24^{4/3}$, compose (16) with the fixed finite-window averaging unitary from [outer average](binary-positive-window-outer-average.md). Its additional center source is $O(R^{-6})$ and its child remainder is $O(R^{-10})$. The same estimate (1) holds with

$$
H_{+,R}=T_C+H|_P+a_RA_\tau,
\qquad A_\tau\ge\beta_\tau P>0,
\tag{19}
$$

and the correspondingly composed physical isometry. In that frame the actual normalized physical energy shift is at least $\beta_\tau\langle f,a_Rf\rangle-O(R^{-5-\epsilon})\|f\|_{H_C^J}\|f\|$. This remains a source and expectation theorem, not a point-spectrum construction.

## Exact center integral for parent evolution

Here is the time-dependent consequence without an annular-survival assumption. Choose a smooth center cutoff $\chi_R$ supported inside the source annulus and let

$$
u(t)=e^{-itH_{W,R}}f_0,
\qquad v_R(t)=\chi_Ru(t).
\tag{20}
$$

The same statements hold with the positive reference (19). Suppose $f_0\in H_C^J(P)$. The literal cutoff forcing is

$$
(i\partial_t-H_{W,R})v_R
=-[T_C,\chi_R]u,
\qquad
[T_C,\chi_R]u
=-\nabla\chi_R\cdot\nabla_Cu
-\frac12(\Delta_C\chi_R)u.
\tag{21}
$$

Both current terms are retained. Applying Duhamel to the actual physical Hamiltonian and the fixed map (16) gives

$$
\boxed{
\begin{aligned}
&\|e^{-itH_{\rm phys}}\mathbb W_Rv_R(0)
-\mathbb W_Rv_R(t)\|\\
&\quad\le CR^{-5-\epsilon}
\int_0^{|t|}\|v_R(s)\|_{H_C^J}\,ds
+\int_0^{|t|}\|[T_C,\chi_R]u(s)\|\,ds.
\end{aligned}}
\tag{22}
$$

For negative times the integrals use the corresponding reversed path. This is an actual parent evolution inequality: its left propagator includes all physical returns. Its two right-hand integrals are explicit requirements on the selected center coefficient, not terms set to zero by the model propagation theorem.

The same batch's [center smoothing comparison](binary-center-smoothing-comparison.md), equations (CS17)–(CS19), supplies ordinary derivative smoothing for the full finite reference. On the annulus it gives

$$
\int_0^T\|\chi_Ru(t)\|_{H_C^J}\,dt
\le C_{W,J}R\sqrt T\,\|f_0\|_{H_C^J}.
\tag{23}
$$

Consequently the physical graph contribution in (22) is at most

$$
CR^{-4-\epsilon}\sqrt T\,\|f_0\|_{H_C^J},
\tag{24}
$$

which is $O(R^{-3/2-\epsilon})$ when $T=R^5$. The separate collar integral in (22) remains. It need not be small when the reference crosses that collar; smoothing of the graph source does not discard it. A global parent propagation statement still requires control or a coherent cancellation of that literal current, or a justified assembly of moving source charts.
