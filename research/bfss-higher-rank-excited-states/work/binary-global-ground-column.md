# Binary global ground column

Date: 2026-10-25. Batch: 106. The [entry](../ENTRY.md) and current next-step item 2 were read fully. The corrected physical ground column now has one exterior realization, with changing response and cutoff scales, exact overlap, and no angular or artificial annular current. The actual derivative of the proper child cutoff lowers the available source exponent. Choosing that cutoff sufficiently close to a linear scale still gives every strict exponent below $11/2$.

The inputs are the accepted [quantum ground column](binary-quantum-ground-column.md), its [response graph](binary-response-fast-graph-comparison.md), the new [moving response symbol](binary-moving-response-symbol.md), and the actual [binary normal foot](su3-numerical-binary-normal-foot.md). Their fixed coefficients and fixed-scale source proofs are not repeated. The final dynamical application uses the separate [outgoing center collar theorem](binary-outgoing-center-collar.md).

## Exterior result

Let $G$ be the complete finite child ground projection, including the center Clifford spectator. Keep

$$
H=H_2\ge0,\qquad P=1-G,\qquad A=G\mathcal MG,
\qquad S=P\mathcal MG,\qquad
m=\sqrt{3/2}|C|,
\tag{GGC1}
$$

where $\mathcal M$ is the actual complete fifth-order multiplier. For every fixed $5<\gamma<11/2$, there is a fixed finite integer $J$ and, for sufficiently large $R$, an isometry

$$
\boxed{
\mathcal I_R:L^2(\{|C|>R\};\operatorname{Ran}G)
\longrightarrow\mathscr H_{\rm phys}
}
\tag{GGC2}
$$

with the following actual parent Hamiltonian source estimate:

$$
\boxed{
\|(H_{\rm phys}\mathcal I_R-\mathcal I_Rh_R)u\|
\le C_\gamma\sum_{|\eta|\le J}
\||C|^{-\gamma}p_C^\eta u\|,
\qquad u\in C_c^\infty(\{|C|>R\};\operatorname{Ran}G).
}
\tag{GGC3}
$$

Here $h_R=T_C+a_RA$, $T_C=-\Delta_C/2$, and $a_R$ is smoothly modified inside $|C|<R$ while equaling $m^{-5}$ for $|C|\ge R$. Constants in (GGC3) are independent of $R$ once the finite construction and strict exponents are fixed. The output includes every physical child and fast component. In particular, (GGC3) is not a ground-output compression.

The vector $\mathcal I_Ru$ belongs to $D(H_{\rm phys})$. The map has one fixed inner buffer, needed to realize the physical chart and its operator domain. Its definition has no outer radial cutoff and no angular cutoff. Arbitrarily many radial shells therefore require no new column choices.

## Scale choice and the new current

Fix

$$
\frac89<\alpha<1,\qquad
\beta=\frac{3\alpha+1}{2},\qquad
\kappa(C)=m^{-1},\quad K(C)=m^\alpha,\quad\Lambda(C)=m^\beta.
\tag{GGC4}
$$

Thus $2\alpha<\beta<1+\alpha$. Take the actual moving response and proper child localization

$$
Y(C)=P\chi_{K(C)/4}(H+\kappa(C))^{-1}S,
\qquad
T(C)=\chi_{2K(C)}\vartheta(p_B/\Lambda(C))\chi_{K(C)}.
\tag{GGC5}
$$

The same cutoff functions and plateau constants are used at every center point. The leading ground state is not constant under $T(C)$. The moving-symbol theorem gives, for every $s<9/2$ and $j\ge1$,

$$
\|\partial_C^j(T(C)G)\|
\le C_{j,s}m^{-j}K^{-s}+O(m^{-L}),
\tag{GGC6}
$$

where the last power can be prescribed by a fixed finite derivative choice. In particular the exact current is

$$
[T_C,T](Gu)
=-\nabla_CT\cdot G\nabla_Cu-\tfrac12(\Delta_CT)Gu,
\tag{GGC7}
$$

with leading coefficient $m^{-1}K^{-s}$. At the old exponent $\alpha=7/8$, the available decay only approaches $m^{-79/16}$ and is insufficient to beat order five. Equation (GGC4) repairs this actual source, because one can choose $s<9/2$ with $1+\alpha s>5$.

For a fixed $\alpha$ the theorem holds for every

$$
\boxed{5<\gamma<1+\frac92\alpha.}
\tag{GGC8}
$$

Taking $\alpha$ closer to one proves the range in (GGC2)--(GGC3). A concrete choice is $\alpha=17/18$, $\beta=23/12$, which gives every $5<\gamma<21/4$. No estimate is uniform as $\alpha\uparrow1$, and no linear child cutoff or endpoint exponent is asserted.

## Intrinsic physical frame

The global normal-foot theorem supplies an actual injective bundle chart on

$$
|C|>2^{20},\qquad |B|<2^{-12}|C|,\qquad |Y_f|<1.
\tag{GGC9}
$$

Here $Y_f$ denotes the physical fast normal coordinate, distinct from the response column in (GGC5). The foot is unique on overlap and is equivariant under gauge and spatial rotation. Since $K/m\to0$, every fixed finite enlargement of the child support in (GGC5) lies in (GGC9) for sufficiently large $R$. Use the same fixed fast normal cutoff supported strictly inside $|Y_f|<1$ as in the accepted physical construction.

There is no angular frame obstruction for the fast vacuum line. At scalar child background, the exact fast quadratic vacuum is unique. The stabilizer $\operatorname{Spin}(8)$ of a unit center direction preserves this line. Its action on that line is a continuous unitary character, which is trivial because $\operatorname{Spin}(8)$ is connected and semisimple. The positive bosonic Gaussian is likewise invariant. Thus, with a fixed normalized reference vacuum $\Omega(e_9)$,

$$
\Omega(e)=U_f(g)\Omega(e_9),\qquad g e_9=e,
\tag{GGC10}
$$

is independent of the choice of $g\in\operatorname{Spin}(9)$. It is a global smooth equivariant section on $S^8$. This concerns the full fast vacuum, including its filled fermion factor; no individual fermionic polarization frame is chosen. The scalar vacuum Berry one-form is also zero: it is a rotation-invariant one-form on $S^8$, and there is no nonzero such form.

For nonzero child background, use the same canonical positive Kato normal identification and separated quadratic-band projection as in the annular construction. Their defining projections, positive square roots and positive overlaps are smooth on the fixed small cone and covariant under the exact chart transitions. The positive overlap with the scalar section fixes the same phase in every angular representation. All actual neutral matrices remain in one fixed Cartesian Clifford frame.

The finite graph recursion uses the complete physical metric, normal connection, density and Gauss action. Its operations are covariant tensor contractions, differentiation of sections, positive fast inversion and operator composition. The normal-form generators use the Cartesian tensors $C/m$, $B$, the actual Clifford matrices and radial cutoffs. Consequently their expressions in two angular trivializations are representations of the same operator. The exact physical pullback, including its density and fermionic gauge rotation, has the same property by the unique normal foot. This supplies exact agreement of the full physical reconstruction on angular overlap, rather than agreement only of its compressed Hamiltonian.

## Global bounded graph

Work first on the coefficient region $\mathcal O_R=\{|C|>R/4\}$ and the intrinsic child chart $|B|<c m$, with fixed $c$ small enough for (GGC9). The fast coefficient Hilbert space is the $L^2$ space of this chart, with its physical child equivariance; it is not the full unrestricted child space. The map $T$ takes unrestricted child coefficients into this chart because its support is $|B|\lesssim K\ll m$. Choose a fixed smooth radial buffer $b_R$ that vanishes for $|C|\le R/3$ and equals one for $|C|\ge R/2$. Put this same buffer on both center sides of every nontrivial fast correction kernel. Also use common left and right child buffers supported strictly inside $|B|<c m$, outside every fixed enlarged $K$-plateau. The cutoff normal-form generators vanish near both chart boundaries and agree with their actual exterior expressions on the source plateaus.

The moving cutoffs are inserted directly into one global finite graph construction. They are not selected independently on dyadic annuli. In the coefficient variables, one may define its kernels by output quantization of the global matrix-valued symbols, with the finite fast source sections at the output base point. Use proper kernel cutoffs at fixed small fractions of the local center scale $m$ and child scale $K$. Because the coefficient input has a fixed neutral frame, this definition does not require transport of a fast polarization frame between two different centers.

Use internal momentum plateaus at scale $\Lambda$ in both the child and center covariables. The four actual recursion gains are

$$
\frac Km=m^{-(1-\alpha)},\qquad
\frac\Lambda{m^2}=m^{-3(1-\alpha)/2},\qquad
\frac\Lambda{Km}=m^{-(1-\alpha)/2},\qquad
\frac{K^3}{m\Lambda}=m^{-3(1-\alpha)/2}.
\tag{GGC11}
$$

Center derivatives of a moving spatial or momentum cutoff cost $m^{-1}$ with the same bounded transition symbol. A center kinetic commutator therefore has gain at least $\Lambda/m^2$, already in (GGC11). Child potential commutators retain the last ratio; the common scalar child potential is canceled before taking the massive inverse. Further cutoff derivatives improve these counts. The change from fixed to moving scales introduces no new positive child degree in the finite coefficient filtration.

Put $\delta=1-\alpha$. Choose the finite graph depth and positive-Gram expansion depth at least

$$
N=\left\lceil\frac{32}{\delta}\right\rceil.
\tag{GGC12}
$$

The common small parameter is $q_m=Cm^{-\delta/2}$. The crude Hamiltonian source norm on the capped finite fast source family is $O(m^4)$, so a depth-$N$ remainder is $O(m^4q_m^N)=O(m^{-12})$. In the explicit example $\alpha=17/18$, one can take $N=576$. The old depth 256 is not sufficient for this new scale choice. The finite chart Taylor order and fast source enlargement are increased once to the same requested accuracy; no depth grows with $m$.

The child cap tail gain is $K^2/\Lambda=m^{-\delta/2}$. The accepted ground derivatives and the new moving response derivatives supply every fixed number of derivatives required to make these tails, their center derivatives and their literal polynomial commutators smaller than any prescribed power. Internal center-cap tails are controlled by the explicit finite center Sobolev norm below. Proper kernel tails are controlled by integration by parts at the corresponding scaled frequencies. The actual fixed fast normal collar is exponentially small after any fixed polynomial source weight.

The resulting complementary graph $X_R^f$ is a bounded operator on the exterior coefficient space, with $I_q^*X_R^f=0$ and $\|X_R^f\|\to0$ as $R\to\infty$. These bounds are global. Indeed the properly supported rescaled kernels have uniform Schur bounds; on each kernel support the two center radii and the two child scales are comparable. The same argument applies after conjugation by any fixed power of $m$. It therefore controls the weighted exact remainder as well as a local operator norm.

Define

$$
J_R=(I_q+X_R^f)(I+(X_R^f)^*X_R^f)^{-1/2},
\qquad J_R^*J_R=I,
\qquad \mathcal F_R=J_R\mathcal U_R^*.
\tag{GGC13}
$$

The cutoff first-order normal-form generators have globally bounded coefficients and derivatives on their enlarged child supports. Their center and child velocities are bounded and vanish near the inner boundary, so their complete finite-time evolutions define the unitary $\mathcal U_R$ on $\mathcal O_R$. Thus $\mathcal F_R^*\mathcal F_R=I$ exactly. The positive inverse in (GGC13) is a bounded operator functional calculus, even though its kernel can be nonlocal in the center coordinate.

The inner buffer is essential to the domain statement. The nonidentity part of $(I+(X_R^f)^*X_R^f)^{-1/2}$ has an exact left and right factor $b_R$, by its convergent power series. Hence it is identically zero in a neighborhood of the inner chart boundary. The same is true of the complementary output $X_R^f$. The bare input, after extension from $|C|>R$, vanishes near that boundary, and the normal-form evolution is the identity there. The common child buffers give the identical assertion near $|B|=c m$. Consequently the physical vector has zero trace in full boundary neighborhoods, rather than merely a small tail that has been cut across a chart boundary.

For source estimates, choose the proper kernel widths smaller than the inverse of the maximum number of kernel compositions in the fixed finite source family. Its finite products then cannot carry input supported in $|C|>R$ into the buffer-derivative region $|C|<R/2$. The exact positive-Gram remainder is estimated in the weighted kernel norm just described and contributes $O(m^{-12})$ on the input side. Its buffer derivatives obey the same symbol bounds because $|C|\asymp R$ on their support. Thus the buffer creates no uncontrolled source in (GGC3), and its flat vanishing is retained even for the exact remainder.

## Moving finite normalization

On $\mathcal O_R$, put $a=m^{-5}$ and

$$
D(C)=G-a(C)Y(C),\qquad
B(C)=D(C)^*T(C)^*T(C)D(C),\qquad
N(C)=B(C)^{-1/2}.
\tag{GGC14}
$$

For a coefficient supported in $|C|>R$, extend it by zero into $\mathcal O_R$ and define

$$
\boxed{\mathcal I_Ru=\mathcal F_R\,T D N u.}
\tag{GGC15}
$$

The matrix $B(C)$ is pointwise in the finite ground space: the full fast operator normalization has already been completed in (GGC13), so it cancels exactly in $\mathcal I_R^*\mathcal I_R$. In particular

$$
\mathcal I_R^*\mathcal I_R=I
\tag{GGC16}
$$

on the exterior coefficient space, even though $\mathcal F_R$ is not pointwise in $C$.

Write $r_\nu=(1-\nu)/2$ with $0<\nu<1/2$. For every $b<9$, $s<9/2$ and fixed $j\ge0$, the actual tail estimates and moving-symbol theorem give

$$
\|\partial_C^j(B-I)\|
\le C_{j,b,s}m^{-j}
\left(K^{-b}+a\kappa^{-r_\nu}K^{-s}+a^2\kappa^{-2r_\nu}\right).
\tag{GGC17}
$$

For the first term, both factors in the finite ground Gram lie on the differentiated proper cutoff collar, which gives the squared spatial tail. For the cross term, use $GY=0$ and $GT^*TY=G(T^*T-I)Y$. Its center derivatives include the now justified parameter derivatives of $Y$. The last term is the square of the response column. Momentum-cap terms have the already prescribed smaller powers. The same estimates hold for derivatives of $N-I$, by finite positive matrix functional calculus, once $B\ge I/2$.

This pays the actual center derivative of the finite Gram. In particular $[h_R,N]=[T_C,N]+a[A,N]$ is retained; it is smaller than the leading moving-cutoff current in (GGC7). No pointwise Gram is substituted for the operator Gram in (GGC13).

## Complete source identity

With $K_{\rm eff}=T_C+H+a\mathcal M$, the moving retained column obeys the exact full-output identity

$$
\boxed{
K_{\rm eff}D-D(T_C+aA)
=a(S-HY)-[T_C,aY]+a^2(YA-\mathcal MY).
}
\tag{GGC18}
$$

Here $[T_C,aY]$ is the commutator with the entire operator-valued multiplication column. Its derivatives act on $a$, $\kappa$, the response, and the proper response cutoff. All of those terms are controlled in the moving-symbol theorem; no scalar center path is used.

The next exact product rule is

$$
\begin{split}
K_{\rm eff}TDN-TDN(T_C+aA)
={}&T\bigl(K_{\rm eff}D-D(T_C+aA)\bigr)N\\
&+\bigl([T_C,T]+[H,T]+a[\mathcal M,T]\bigr)DN
+TD[T_C+aA,N].
\end{split}
\tag{GGC19}
$$

The leading term of $[T_C,T]G$ is (GGC7). On the response, the compact part $\chi_{K/4}X_\kappa$ and all of its center derivatives stay inside the reconstruction plateau. Positive-order derivatives of $T$ therefore hit only cap tails and the subtracted ground term. The latter has the bound
$\|\partial_C^j(G\chi_{K/4}X_\kappa)\|\le C m^{-j}\kappa^{-1}K^{-6+\epsilon}$ from the actual paired tails. Similarly $[H,T]Y$ differentiates only that subtracted ground term, apart from the estimated caps; its distinct inner response cutoff is already in $HY$ in (GGC18).

For clarity, the following table records the actual new scale budget. A row with a derivative of $u$ is bounded by the corresponding finite weighted center norm. Strict weights may be chosen sufficiently near the indicated endpoints for a given $\gamma$ in (GGC8).

| Full source | Available coefficient bound |
|---|---|
| Ground center cutoff current | $m^{-1}K^{-s}$, $s<9/2$ |
| Ground child Hamiltonian cutoff | $K^{-b_1}$, $b_1<13/2$ |
| Retained ground remainder | $m^{-6}+m^{-7}K^{3/2+\epsilon}$ |
| Response homological residual | $m^{-5}\bigl(\kappa^{(1+\nu)/2}+K^{-3/2+\epsilon}+\kappa^{-1}K^{-2+\epsilon}\bigr)$ |
| Complete response center current | $m^{-6}\kappa^{-r_\nu}$ |
| Nonlinear response multiplier | $m^{-10}\kappa^{-1}K^{3/2+\epsilon}$ |
| Retained response remainder | $\kappa^{-1}\bigl(m^{-11}K^{5/2+\epsilon}+m^{-12}K^{7/2+\epsilon}\bigr)$ |
| Finite Gram center derivative | $m^{-1}\bigl(K^{-b}+a\kappa^{-r_\nu}K^{-s}+a^2\kappa^{-2r_\nu}\bigr)$ |
| Deep graph, chart and selected cap remainder | $O(m^{-12})$ |

All less differentiated scalar terms in these rows have an additional inverse center radius, or the smaller factor $a$ for a finite matrix commutator. Every term of the complete child multiplier and the actual complementary response is retained.

Moving internal cutoffs in the normal-form and fast-graph construction do not alter the accepted child source filtration: differentiating $\chi(\rho/K(C))$ or $\vartheta(p/\Lambda(C))$ in $C$ gives $m^{-1}$ times a bounded cutoff-transition symbol. Its child degree does not increase. The preceding finite ground and response envelopes therefore apply to each literal differentiated word. This is also why the new order-zero external cutoff current (GGC7) must be kept separately; it has no preceding inverse-mass coefficient to improve it.

For $8/9<\alpha<1$, each row except the first is strictly better than $m^{-1-(9/2)\alpha}$ after choosing the strict exponents. In particular

$$
\frac{13}{2}\alpha>1+\frac92\alpha,
\qquad
7-\frac32\alpha>1+\frac92\alpha,
\qquad
4+2\alpha>1+\frac92\alpha,
\qquad
\frac{23}{4}>1+\frac92\alpha.
\tag{GGC20}
$$

The first inequality uses $\alpha>1/2$ and the third $\alpha<6/5$; all hold in (GGC4). Equations (GGC18)--(GGC20), followed by the actual global fast graph identity, prove (GGC3).

## Center norm and domain

Fix the graph, positive-Gram, Taylor and normal-form depths above. Let $d_C$ be the maximum center differential order in their finite left-ordered source family, including final Hamiltonian derivatives, and take

$$
J=d_C+32.
\tag{GGC21}
$$

This is a fixed finite ordinary Sobolev order. The extra derivatives control the internal center momentum tails at scale $\Lambda=m^\beta$ beyond each displayed source order. The factor $m^{-32\beta}$ dominates the crude $m^4$ source and the desired $m^{-12}$ remainder. The normal-form coordinate changes shift the center momentum by at most
$O(m^{-4}K^3\Lambda+m^{-6}K^5\Lambda)$, which is $o(\Lambda)$ for $\alpha<1$; larger nested center plateaus therefore include their action. The construction does not require compact center momentum support.

For compact smooth exterior $u$, the proper child and normal cutoffs, smooth kernels and exact inner buffer put $\mathcal I_Ru$ in the physical Hamiltonian domain. Formula (GGC19) has only legitimate multiplier and differential terms by the moving response graph domains. The complete physical source then has the bound (GGC3). For noncompact exterior $H_C^J$ coefficients with a smooth inner cutoff, use outer compact center cutoffs. Their first two derivative terms tend to zero in the stated norm; boundedness of $\mathcal I_R$, the weighted source estimate and closedness of $H_{\rm phys}$ give the same domain identity in the limit. No evolving state is assumed to keep compact center support.

## Exact radial overlap

There is one global column in (GGC15). Let $\{\eta_j\}$ be any smooth locally finite radial family with $\sum_j\eta_j^2=1$ on the exterior. Its shell restrictions have the complete physical overlaps

$$
(\mathcal I_R\eta_j)^*(\mathcal I_R\eta_k)=\eta_j\eta_k,
\qquad
\sum_j\mathcal I_R\eta_j^2u=\mathcal I_Ru.
\tag{GGC22}
$$

These equations include the full response, fast complement, normal-form transformation and both positive normalizations. They are not overlaps of bare fast vacua or projected ground coefficients. In the Hamiltonian source their artificial shell currents cancel exactly:

$$
\sum_j[h_R,\eta_j^2]=[h_R,1]=0.
\tag{GGC23}
$$

The sum is first used on compactly supported inputs, where it is finite, and then extended by the weighted bound. No independent constant-scale column is silently substituted on a shell. The current caused by the actual smooth scale variation has already been counted in (GGC6)--(GGC7), so (GGC23) does not discard it.

## Physical outgoing consequence

The map (GGC2)--(GGC3) supplies the global hypothesis in the outgoing center collar theorem, with the same inner smoothing for $h_R$. Let $\chi_R(C)$ vanish for $|C|\le R$ and equal one for $|C|\ge2R$. Its derivative is the only remaining center cutoff current. The theorem gives the actual isometric channel wave operator

$$
\boxed{
\Omega_R^+=\operatorname*{s-lim}_{t\to+\infty}
e^{itH_{\rm phys}}\mathcal I_R\chi_Re^{-ith_R},
\qquad (\Omega_R^+)^*\Omega_R^+=I.
}
\tag{GGC24}
$$

Its range is absolutely continuous for the complete parent Hamiltonian. Existence uses the time-integrable global source and the literal inner current; it does not use a finite-dimensional parent projection or omit repeated transitions.

For the explicit outgoing packets

$$
f_R(C)=R^{-9/2}e^{ik\cdot C}F(C/R),\qquad
\operatorname{supp}F\Subset\{x_1>4\},\qquad k_1\ge k_0>0,
\tag{GGC25}
$$

with fixed bounded $k$ and sufficiently many bounded fixed profile derivatives, the same theorem gives

$$
\begin{aligned}
\sup_{t\ge0}\|e^{-itH_{\rm phys}}\mathcal I_Rf_R
-\mathcal I_R\chi_Re^{-ith_R}f_R\|
&\le C_F(R^{-2}+R^{2-\gamma}),\\
\|\Omega_R^+f_R-\mathcal I_Rf_R\|
&\le C_F(R^{-2}+R^{2-\gamma}),\\
\|P_{\rm pp}(H_{\rm phys})\mathcal I_Rf_R\|
&\le C_FR^{-2}.
\end{aligned}
\tag{GGC26}
$$

The first term is the proved inner current; the second is the complete physical source. The last line bounds the entire parent point projection of these actual normalized preparations. It is not an exclusion theorem for all parent eigenstates.

## Scope

The new construction replaces the arbitrary annular collar by one intrinsic exterior column. It pays the changing resolvent, proper cutoff, momentum caps, exact Grams and physical overlap. The global source exponent is limited here by the actual moving proper child cutoff, and remains strictly above five.

Combined with the separate quantum-center estimate, it yields an actual outgoing physical ground channel and the stated small point overlap. It proves neither asymptotic completeness of the parent nor a positive eigenvalue, and it does not settle the higher-rank point-spectrum assertion. Constants depend on the fixed ground space, strict weights and chosen finite graph depth. These new deductions await independent review.
