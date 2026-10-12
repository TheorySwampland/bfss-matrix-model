# Rank-three commutator regularity

## Status

This twenty-first-batch derivation proves commutator regularity for the repaired actual candidate $A_\kappa$ below. It is a new calculation, not an independent review of the accepted frame bounds. The physical filter, complete Gram operator, nonconstant Graf Hessian, and fixed bounded child escape are retained. The conclusion is $H_3\in C^{1,1}(A_\kappa)$ together with the position-domain inclusion $L^2_2\subset D(A_\kappa^2)$. The localized positive estimate is proved separately in [Rank-three positive commutator](rank-three-positive-commutator.md); the abstract limiting-absorption step is not part of this note. The unmodified candidate is not assigned the repaired candidate's regularity.

## Filtered graph comparison

Let $Q$ be the physical charge and $D$ the actual coefficient charge under consideration. Use the complete corrected frame for the $3/2$ row, or the canonical close-pair extraction for its global one-weight row. Write

$$
E=DT-TQ,\qquad
E:\mathcal X_s\longrightarrow\mathcal K_{s+\gamma},
\qquad \gamma=\tfrac32\ \text{or}\ 1,
\tag{1}
$$

where $\mathcal X_s$ is the physical weighted charge graph and $\mathcal K_s$ is the coefficient weighted space. Put $\Phi=h(Q)$ with real $h\in C_c^\infty(\mathbb R)$; for the candidate observable, $h(q)=\phi(q^2)$. All weights below are fixed in the ranges supplied by the actual annular estimates.

The exact resolvent identity is

$$
(D-z)^{-1}T-T(Q-z)^{-1}
=-(D-z)^{-1}E(Q-z)^{-1}.
\tag{2}
$$

The physical resolvent on the right regularizes into the ordinary charge graph. The actual weighted row in (1), weighted resolvent bounds with polynomial losses in $|\operatorname{Im}z|^{-1}$, and an almost-analytic extension of sufficiently high order therefore give

$$
\Delta_h=h(D)T-Th(Q):
\mathcal H_s\longrightarrow\mathcal K_{s+\gamma}.
\tag{3}
$$

There is a stronger graph identity than an estimate which puts $Q$ on an arbitrary input:

$$
\boxed{\quad
D\Delta_h=\Delta_{\lambda h}-Eh(Q),
\qquad (\lambda h)(q)=qh(q).
\quad}
\tag{4}
$$

Indeed $Dh(D)T=(\lambda h)(D)T$ and $DTh(Q)=TQh(Q)+Eh(Q)$. Both terms on the right of (4) have the gain in (3) on every $L^2$ input: $\lambda h$ remains smooth and compactly supported, while $h(Q)$ maps into the physical charge graph. Consequently

$$
\boxed{\quad
\Delta_h:\mathcal H_s\longrightarrow\mathcal Y_{s+\gamma},
\qquad
\mathcal Y_t=\{v:v,Dv\in\mathcal K_t\}.
\quad}
\tag{5}
$$

Commuting the scalar weight through $D$ gives the equivalent graph norm of the weighted vector. This conclusion does not require a derivative of $E$ or a second physical derivative of the input.

## Complete filtered Gram

Set

$$
a=T\Phi,\qquad G=TT^*,\qquad S=aa^*,\qquad d=\Delta_h.
\tag{6}
$$

Since $a=h(D)T-d$, expansion gives the exact identity

$$
\begin{aligned}
S&=h(D)G h(D)+R,\\
R&=-dT^*h(D)-h(D)Td^*+dd^*.
\end{aligned}
\tag{7}
$$

The weighted graph dual $\mathcal Y_s^*$ is defined using the unweighted coefficient pairing, so that the dual of $\mathcal Y_s$ is $\mathcal Y_{-s}^*$. Smooth coefficient filters map this graph dual into $\mathcal K_s$ and map $\mathcal K_s$ into $\mathcal Y_s$. Weighted boundedness of $T$, equation (5), and duality therefore prove

$$
\boxed{\quad
R:\mathcal Y_s^*\longrightarrow\mathcal Y_{s+\gamma}.
\quad}
\tag{8}
$$

For example, $d^*:\mathcal Y_s^*\to\mathcal H_{s+\gamma}$, so the second term in (7) has exactly the asserted gain. The first term uses smoothing by $h(D)$ before applying $T^*$, and the last term has an additional gain. Only the finite range of shifts used in the subsequent pairings is required.

Let $B$ be the coefficient generator of degree two and let $C_0$ be a principal kinetic commutator interpreted as a continuous form on the ordinary coefficient graph. In particular,

$$
Ba:\mathcal H_0\longrightarrow\mathcal K_{-1},
\qquad
C_0a:\mathcal H_0\longrightarrow\mathcal Y_0^*.
\tag{9}
$$

For $\gamma\ge1$, (8) sends $Ba$ into the unweighted coefficient graph, and sends $C_0a$ into a coefficient graph of weight at least one. Hence both orientations of

$$
a^*\bigl(C_0RB-BRC_0\bigr)a
\tag{10}
$$

are bounded forms on the physical Hilbert space. Thus the physical filter part of the filtered Gram costs only a bounded commutator error. The nondecaying part remains $h(D)G h(D)$ with the actual $G$; neither an identity Gram nor a Parseval replacement has been introduced.

## Geometric commutator reduction

On a common smooth core, with $A=a^*Ba$ and $C=a^*C_0a$, the exact algebra is

$$
[C,A]=a^*\bigl(C_0SB-BSC_0\bigr)a.
\tag{11}
$$

Equivalently the middle expression is $C_0[S,B]+[C_0,B]S+B[C_0,S]$. The two filtered-Gram commutators are present even when the coefficient commutator $[C_0,B]$ is easy to estimate. Equations (7)--(10) remove only their filter-comparison error.

The reconstruction defect $W=1-T^*T$ gives $G^2-G=-TWT^*$; it does not bound $[G,C_0]$. The remaining new estimate must control

$$
a^*\bigl[C_0h(D)G h(D)B-Bh(D)G h(D)C_0\bigr]a
\tag{12}
$$

using the actual near, regular and cross-channel kernels, including the child generator and its fixed bounded escape term. Angular coefficient differentiation has the expected size $O(\rho^{-1})$, which can pay the linear size of $B$, but that observation alone does not prove (12): the transported principal symbols and all normal contributions must be kept.

## Actual Gram comparison

The reference kernel $G_0$ used here is a finite local comparison kernel. Its same-product entries are the full scalar angular Gram, its common Cartan entries use the actual constant Jacobi identifications, and its near/free entries are scalar cutoffs times the normalized local child lift $S$ or $S^*$. The identity $S^*S=1$ is local; $SS^*$ is not replaced by one. Neither $G_0$ nor the physical forest is asserted to be a global isometry.

The actual near scalar Gram comparison can be read directly from the Gaussian kernel calculation of [Quadratic two-core comparison](two-core-second-jet.md#unprojected-near-tube-row), without its connection insertion. Removing that insertion's one inverse radius leaves an amplitude bounded by $\delta_x/\rho^2+C\rho^{-3/2}$ and a coordinate-translation coefficient $C\rho^{-2}$. Consequently, on an output annulus and its fixed input enlargement,

$$
\begin{aligned}
\|\rho^{s+3/2}(G-G_0)v\|
\le C_s\bigl(&\|\rho^sv\|
+\|\rho^{s-1/2}\delta_xv\|\\
&+\|\rho^{s-1/2}\nabla_{x,c}v\|\bigr)
\le C_s\|v\|_{\mathcal Y_s}.
\end{aligned}
\tag{13}
$$

The last inequality is the ordinary canonical weighted form estimate, not an eigenstate estimate. Scalar synthesis by the complete $\mathsf V$ preserves it. On a regular free collar the same estimate uses the actual $O(\rho^{-3/2})$ amplitude difference and $O(\rho^{-2})$ coordinate displacement, now with an ordinary free derivative. The actual nested/direct overlap supplies precisely these two terms for the mixed entries. All comparisons use a common smaller collar inside their enlarged ungated germ; bounded-radius contributions are harmless. Distinct deep cluster cones have separated physical supports. Fixed Gaussian tails and separated smooth-filter leakage have arbitrary inverse powers there.

Thus (13) holds for the full finite patch matrix needed by the observable, with the appropriate product or free graph in each entry. The two smooth coefficient filters now give

$$
\boxed{\quad
h(D)(G-G_0)h(D):
\mathcal Y_s^*\longrightarrow\mathcal Y_{s+3/2}.
\quad}
\tag{14}
$$

The right filter supplies the input graph in (13), and the left filter supplies the output graph. No derivative of the Gaussian error kernel is needed. Equations (8)--(10) therefore also control the error made in replacing $h(D)G h(D)$ by $h(D)G_0h(D)$ in one principal commutator. The dyadic weight argument applies to every fixed finite set of shifts used here; in particular the shifts up to absolute value two suffice.

## Pure Graf principal

In the pure Graf part, write $B=\operatorname{diag}(B_j)$ for the uncut local differential fields and fold their real scalar partition weights into the extraction. The actual summed cutoff currents have already been matched in the preceding batch. The principal form is consequently the diagonal bulk Hessian form $C_0=\operatorname{diag}(C_{0,j})$, where

$$
C_{0,j}=p\cdot m_j p+v_j,
\qquad |\partial^\alpha m_j|\le C_\alpha\rho^{-|\alpha|},
\qquad |\partial^\alpha v_j|\le C_\alpha\rho^{-2-|\alpha|}.
\tag{15}
$$

On a close-pair plateau only center derivatives occur. On a common free chart all derivatives are Cartan derivatives. The complete angular dependence of the nonconstant Hessian is retained in $m_j$.

The near/free overlap lies inside the center-only buffer. There $B_iS=SB_j$ and $C_{0,i}S=SC_{0,j}$ exactly, because $S$ depends on the child coordinate and the two fields act only in $c$. Hence $[G_0,B]$ contains bounded scalar transport coefficients, while $[C_0,G_0]$ has a derivative coefficient $O(\rho^{-1})$ and a scalar coefficient $O(\rho^{-2})$. The common free entries have the same bounds after their constant coordinate identification. These assertions do not use $SS^*=1$.

For completeness, the coefficient filter estimates follow from an explicit kernel argument. On a center plateau spectrally resolve $H_2=\lambda$. The filter becomes $\phi(\lambda+|p_c|^2/2)$; its center kernel and all needed derivatives are uniformly Schwartz for $\lambda$ in its compact allowed interval and vanish above that interval. In a commutator with $m_j(c)$ the factor $m_j(c)-m_j(c')$ gains $\rho^{-1}|c-c'|$ when $|c-c'|\le\rho/2$; the complementary kernel tail gives arbitrary decay. The field difference $a(c)-a(c')$ is $O(|c-c'|)$ because $\nabla a$ is bounded. Thus, with all indicated products energy-smoothed,

$$
\begin{gathered}
[h(D),B]\text{ is bounded},\qquad
[C_0,h(D)]:\mathcal K_0\to\mathcal Y_1,\\
[C_0,B]h(D),\quad C_0[h(D),B]\text{ are bounded}.
\end{gathered}
\tag{16}
$$

The free-chart proof is the same Fourier-kernel calculation without the ancillary child spectral parameter. On the buffer one keeps the two actual diagonal filters on their respective sides of $S$; no identification of the interacting and free child filters is required for this center-only argument.

Put $M=C_0h(D)G_0h(D)$ and $N=h(D)G_0h(D)C_0$. The preceding estimates give $[M,B]$ bounded and

$$
M-N=[C_0,h]G_0h+h[C_0,G_0]h+hG_0[C_0,h]:
\mathcal K_0\longrightarrow\mathcal Y_1.
\tag{17}
$$

Since $B:\mathcal Y_1\to\mathcal K_0$, the exact identity $MB-BN=[M,B]+B(M-N)$ is bounded. Combining this with (10) and (14) bounds the physical commutator of the pure Graf principal with its physical generator. The bounded-form commutator criterion on the Nelson core then yields the corresponding $C^1$ statement. This proves the pure Graf regularity, including its actual Gram and nonconstant Hessian, without identifying the principal form with a function of $H_3$.

## Total-filter obstruction

A separate issue appears when a child observable is added inside a common total-energy filter. It is present even in a two-level product and cannot be resolved by the pure Graf calculation. Take

$$
H=\begin{pmatrix}\lambda_1&0\\0&\lambda_2\end{pmatrix}
+\tfrac12p^2,
\qquad
A=\phi(H)(A_c+\epsilon B)\phi(H),
\qquad A_c=i(p\partial_p+\tfrac12),
\tag{18}
$$

where $B=B^*$ is a nonzero off-diagonal constant matrix. Put $\phi_j(p)=\phi(\lambda_j+p^2/2)$. The diagonal transport generator has velocities $v_j(p)=p\phi_j(p)^2$, while the off-diagonal part of $i[H,A]$ is

$$
c_{12}(p)=i\epsilon(\lambda_1-\lambda_2)
\phi_1(p)\phi_2(p)B_{12}.
\tag{19}
$$

Choose $p_0\ne0$ with $c_{12}(p_0)\ne0$ and $v_1(p_0)\ne v_2(p_0)$, possible in a common smooth filter's taper. Its plateau can still contain any prescribed smaller test interval. Under diagonal transport the off-diagonal multiplier becomes a weighted composition by the relative flow $p\mapsto p+t(v_2-v_1)(p)+O(t^2)$. A packet of width $\sqrt{|t|}$ about $p_0$, with phase $\exp(i\pi(p-p_0)/(t(v_2-v_1)(p_0)))$, makes that composition change sign while its envelope changes by $o(1)$. Therefore the conjugated first commutator is not norm-continuous at zero. The bounded off-diagonal addition to $A$ changes this comparison only by $O(|t|)$.

This example also fails $C^{1,1}$. For a nonreal resolvent the corresponding nonzero off-diagonal first commutator is $f_R=i\epsilon(r_1-r_2)\phi_1\phi_2B_{12}$. Integrating the two opposite relative-flow phases over $0<s<t$ gives a symmetric second difference whose norm divided by $|t|$ has lower limit at least $4|f_R(p_0)|/\pi$. Its defining $dt/t^2$ integral diverges. The model does not assert failure for the actual unmodified BFSS candidate; it shows why its regularity does not follow merely from the separate child theorem.

A two-sided sandwich of the first commutator by a narrow energy cutoff inside the plateau removes this model's velocity difference. However, the unsandwiched commutator of that cutoff can still connect one plateau leg to a taper leg. The repair below makes the required common velocity an exact spectral-support property.

## Repaired observable

Use the notation of [the repaired positivity construction, (41)--(46)](rank-three-positive-commutator.md#center-momentum-cutoff-repair). The broad construction filter is $\Phi_0=\phi_0(H_3)$; the narrow nonthreshold test filter is $\Phi_1=\phi_1(H_3)$, with $\Phi_0\Phi_1=\Phi_1$. Let $J_2\Subset(0,\infty)$ contain the actual spectral bands on both sides of the fixed child dilation and bounded escape. Choose real compact $\kappa(K_c)$, equal to one on the target allowed center energies, and require $\phi_0=1$ on a neighborhood of $J_2+\operatorname{supp}\kappa|_{[0,\infty)}$. The child part of the candidate is now

$$
\epsilon\sum_i\Phi_0U_i^*\zeta_i\kappa(K_{c_i})A_2
\kappa(K_{c_i})\zeta_iU_i\Phi_0,
\tag{20}
$$

with the original near and far Graf part unchanged. This defines $A_\kappa$. Its Nelson construction and position bound are recorded with the positivity repair. The broad construction support may cross child thresholds; the narrow test filter retains the original nonthreshold restriction.

On a deep product plateau, $\zeta_i=1$ and the added term is exactly $\kappa(K_c)^2A_2$. Every child-mixing leg lies where the total-energy construction filter equals one. The filtered center velocity on those legs is therefore the common unfiltered velocity, independent of child energy. Along a center characteristic the child propagator is $e^{i\tau(t,p_c)A_2}$ with

$$
\tau(t,p_c)=\epsilon\int_0^t
\kappa(K_c(p_c(s)))^2\,ds,
\qquad |\tau(t,p_c)|\le C|t|.
\tag{21}
$$

The spectral buffer makes this description uniform for small time on the support of the child commutator. Thus the already proved child norm-Hölder estimate transfers to this product plateau. All derivatives of $\zeta_i$ lie in the regular free collar. Their treatment must use the actual free transport and the retained cutoff current; it is not supplied by (21) alone.

## Position mapping

Write $\mathcal H_s=L^2_s(\mathcal R)$ for the physical parent weight. In a canonical near product put $R=\langle(|x|^2+|c|^2)^{1/2}\rangle$ and $w=\langle c\rangle$. On the support of either outer near cutoff $\zeta$, one has $R\asymp w$. The bounded child escape $B_{\mathrm{esc}}$ acts only on $x$, so it commutes with $w$. For every fixed real $s$,

$$
\begin{aligned}
R^s\zeta\kappa B_{\mathrm{esc}}\kappa\zeta R^{-s}
={}&(R^s\zeta w^{-s})
\bigl(w^s\kappa B_{\mathrm{esc}}\kappa w^{-s}\bigr)
(w^s\zeta R^{-s}),\\
\|R^s\zeta\kappa B_{\mathrm{esc}}\kappa\zeta R^{-s}\|&\le C_s.
\end{aligned}
\tag{22}
$$

The two outer multipliers are bounded. The middle operator is bounded because $\kappa(K_c)$ has a Schwartz center kernel and preserves every fixed center weight. The cutoffs in (22) are in their actual order; no assertion that $\kappa$ preserves a cone is needed. No child-position moment of $B_{\mathrm{esc}}$ is used.

For the unbounded child dilation the accepted position bound is $\|A_{2,d}v\|\le C\|\langle x\rangle v\|$. Since it also commutes with $w$, the same placement of cutoffs gives

$$
\begin{aligned}
\|w^{s-1}A_{2,d}\kappa\zeta v\|
&\le C\|w^{s-1}\kappa\langle x\rangle\zeta v\|\\
&\le C_s\|R^sv\|.
\end{aligned}
\tag{23}
$$

The left $\kappa\zeta$ restores the output weight $R^{s-1}$. The pure Graf part has the same one-power loss: its coefficient is linear in position, and its first derivative acts on the ordinary weighted extracted graph. Actual analysis and synthesis preserve these fixed weights. On a fixed fast gate $\mathcal R^2=R^2+|t|^2$ gives that assertion directly; the remaining Gaussian tails have all fixed polynomial moments. The physical smooth filter $\Phi_0$ preserves the weights by finite propagation for the charge. Thus, initially on the multiplication core and then by closedness,

$$
\boxed{\quad
A_\kappa:\mathcal H_s\longrightarrow\mathcal H_{s-1},
\qquad s=1,2.
\quad}
\tag{24}
$$

In particular $\mathcal H_1\subset D(A_\kappa)$ and $\mathcal H_2\subset D(A_\kappa^2)$, with

$$
\|A_\kappa^2u\|\le C\|\mathcal R^2u\|.
\tag{25}
$$

This is stronger than the first position bound alone. A finite parent point projection whose range has the established moment of order two therefore has range in $D(A_\kappa^2)$. The conclusion does not assume that the child escape preserves child position weights.

For the domain passage, approximate $u\in\mathcal H_2$ by the physical Nelson core in the norm $\|\mathcal R^2u\|$. Equation (24) makes the images Cauchy in $\mathcal H_1$, and closedness identifies their limit with $A_\kappa u$. Since $\mathcal H_1\subset D(A_\kappa)$, a second application proves (25). In particular the finite point projection $P$ has bounded $A_\kappa^2P$ and belongs to $C^2(A_\kappa)$.

## Uniform child mollification

Let $A_d=A_{2,d}$ and write the actual child first commutator as

$$
C_2=i[H_2,A_2]=m(H_2)+K,
\qquad
i[H_2,A_d]=m_d(H_2)+K_d,
\qquad
\|\langle x\rangle^{1/2}K\|+
\|\langle x\rangle^{1/2}K_d\|<\infty.
\tag{26}
$$

Here $m,m_d$ are smooth compact functions. The finite Schwartz point subtraction can be included in $K,K_d$, so it does not make these scalar functions discontinuous. The fixed observation $B_{L_0}$ is included in $K$. The child construction proves that $C_2$ is norm Hölder under $e^{itA_d}$ for every $0<\delta\le1/2$.

The dilation's Nelson estimate against $\langle x\rangle^2$ also gives

$$
\|\langle x\rangle^{1/2}e^{itA_d}
\langle x\rangle^{-1/2}\|\le C,
\qquad |t|\le t_0.
\tag{27}
$$

Indeed apply its commutator-form inequality to bounded radial truncations, use Gronwall for the square weight, pass by closedness, and interpolate. Equation (27) is used for $A_d$; no analogous assertion for the full $A_2$ flow is required.

For smooth compact $f$, almost-analytic functional calculus gives the exact decomposition

$$
i[A_d,f(H_2)]
=-m_d(H_2)f'(H_2)-\mathfrak T_f(K_d),
\qquad
\|\langle x\rangle^{1/2}\mathfrak T_f(K_d)\|
\le C_f\|\langle x\rangle^{1/2}K_d\|.
\tag{28}
$$

The last bound follows by putting the half weight through the left resolvent in the almost-analytic integral; weighted resolvent losses are polynomial in the inverse imaginary part, and the extension order is chosen larger than that loss. Only finitely many seminorms of $f$ enter $C_f$.

Put $\alpha_t(B)=e^{itA_d}Be^{-itA_d}$ and let $f_t$ solve $\partial_tf_t=-m_df_t'$ with $f_0=m$. Differentiating $\alpha_s(f_{t-s}(H_2))$ proves

$$
\alpha_t(C_2)
=f_t(H_2)+\alpha_t(K)
-\int_0^t\alpha_s
\bigl(\mathfrak T_{f_{t-s}}(K_d)\bigr)\,ds.
\tag{29}
$$

Equations (27)--(29) show that the non-scalar remainder has a uniform half moment for $|t|\le t_0$. The smooth seminorms of $f_t$ are uniformly bounded. Choose the fixed interval $J_2$ with a buffer around the original spectral supports. The child dilation reduces that interval, and the scalar flow does not leave it for these small times.

For a real even smooth mollifier $j$ of integral one, define

$$
C_{2,\varepsilon}
=\int j_\varepsilon(t)\alpha_t(C_2)\,dt
=m_\varepsilon(H_2)+K_\varepsilon.
\tag{30}
$$

For $0<\varepsilon<\varepsilon_0$ the following estimates are simultaneous:

$$
\begin{gathered}
\|C_{2,\varepsilon}-C_2\|\le C_\delta\varepsilon^\delta,
\qquad
\|[A_d,C_{2,\varepsilon}]\|
\le C_\delta\varepsilon^{\delta-1},\\
K_\varepsilon=K_\varepsilon^*,\qquad
\|\langle x\rangle^{1/2}K_\varepsilon\|\le C,
\qquad
\sup_\varepsilon\|m_\varepsilon\|_{C^k}<\infty
\quad\text{for every fixed }k.
\end{gathered}
\tag{31}
$$

For the commutator bound, differentiate the mollifier and subtract $C_2$ inside the integral. All terms remain inside the fixed child band $J_2$. A smooth child filter equal to one on that band shows also that $Q_2K_\varepsilon$ has a uniform half weight. By adjointness and interpolation, the needed shifted graph estimates for $K_\varepsilon$ hold uniformly. These facts provide more information than abstract norm mollification alone: the regular-neck comparison below needs both the fixed band and the uniform spatial moment.

## Regular-neck transport

Write $A_{\kappa,d}$ for $A_\kappa$ with the fixed bounded escape omitted. The difference $A_\kappa-A_{\kappa,d}$ is bounded by (22). Let $C=i[H_3,A_\kappa]$ be the bounded first-commutator form supplied by the actual current calculation. That calculation retains the Graf bulk form, the child term with $C_2$, and the dilation cutoff current; all its other terms form a self-adjoint remainder with a full one-sided parent half moment.

Replace $C_2$ by $C_{2,\varepsilon}$ only in this bounded first-commutator formula. On a deep product plateau retain the full $C_{2,\varepsilon}$. In the regular collar replace its scalar part by the actual free scalar functional calculus and move its $K_\varepsilon$ part into the remainder. This yields

$$
C=C_\varepsilon^{\mathrm{reg}}
 +L_\varepsilon+E_\varepsilon,
\qquad
\|E_\varepsilon\|\le C_\delta\varepsilon^\delta,
\qquad
\|\mathcal R^{1/2}L_\varepsilon\|\le C,
\tag{32}
$$

with $L_\varepsilon=L_\varepsilon^*$ and uniformly bounded $C_\varepsilon^{\mathrm{reg}}$. All constants in (32) are independent of $\varepsilon$.

Here is the spatial point needed for both orientations of this decomposition. The regular collar has $\langle x\rangle\asymp\rho$. A collar factor on the output of $K_\varepsilon$ converts its child half moment into a parent half moment. If the collar is on the input instead, commute $\rho^{1/2}$ through $K_\varepsilon$ and use the adjoint bound $K_\varepsilon\langle x\rangle^{1/2}\in\mathcal B$. The remaining output child weight is controlled by the original one-sided bound. Thus the argument also covers mixed inner and outer blocks. Center filters preserve all center weights. Smooth child filters are treated with an enlarged collar first; their separated-support terms have arbitrary inverse powers of $\rho$. The actual current and nested/direct comparison estimates supply the same shifted half-graph bounds before physical synthesis. This proves the full operator moment in (32), not just a quadratic estimate with both vectors on the collar.

The generator's child dilation on a regular collar may likewise be replaced by its actual free filtered dilation up to a bounded operator. Indeed the child filter and extraction differences have a $3/2$ graph gain; the linear dilation loses one power and leaves a half-power gain. Scalar cutoff and normal Clifford discrepancies have stronger gains. The fixed bounded escape need not be so replaced. A bounded change of generator changes conjugation of any uniformly bounded operator by $O(|t|)$.

The retained dilation current after this comparison has a free Weyl symbol of order zero in position, with compact momentum support after the energy filters. Including the repair gives the principal symbol $\kappa(|\eta|^2/2)^2j_\zeta$ from the positivity calculation. Terms differentiating $\kappa$ have the same symbol order; the terms discarded there have a positive parent moment. The scalar $m_\varepsilon$ has uniform seminorms by (31). Consequently the free regular-collar commutator with the sum of the Graf generator and the filtered child dilation is bounded uniformly in $\varepsilon$: each derivative in position of an order-zero symbol gains $\rho^{-1}$, paying the linear coefficient of the generator, while momentum derivatives remain bounded. The Schwartz-kernel proof is the same difference-quotient estimate as (16). It keeps the complete angular Hessian and the cutoff current.

On the deep product part the common spectral plateau in (20) is decisive. Both legs of every child-mixing operator lie inside $J_2$ and beside $\kappa$, so the total-energy construction filter is exactly one there. The center Graf generator has a child-independent velocity and acts only in $c$. Its commutator with the child term therefore differentiates only the smooth center factors. The child commutator is bounded by (31). Cutoffs separating the plateau from the collar have derivatives supported in the collar. There $[A_d,\eta(|x|/\rho)]$ is uniformly bounded: commute the actual filtered dilation through the cutoff, use the free derivative $|x|\nabla_x\eta=O(1)$, and use the $3/2$ graph comparison for the remaining actual rows. Any occurrence of $K_\varepsilon$ on those cutoff supports belongs to $L_\varepsilon$ by the preceding weight argument.

Finally, the passage from these coefficient commutators to the physical commutator uses (11). Equations (8) and (14) bound every actual filtered-Gram error because one radial power pays the generator. In the reference Gram, deep same-product entries give exactly the preceding child and center commutators. All nontrivial near/free entries lie in the regular collar and use the retained normalized lift and free comparison. The ordinary graph norms of $C_{2,\varepsilon}$ are uniform because its child band is fixed. Thus the only nonuniform bound is the first line of (31), and the complete physical estimate is

$$
\boxed{\quad
\|[C_\varepsilon^{\mathrm{reg}},A_{\kappa,d}]\|
\le C_\delta\bigl(1+\varepsilon^{\delta-1}\bigr).
\quad}
\tag{33}
$$

The identities are first paired on the common smooth multiplication core. Smooth spectral filters preserve its weighted completion. Uniform boundedness of the displayed forms and the Nelson core criterion then give (33) as the bounded commutator of a bounded operator with the self-adjoint closure. No mixed second physical derivative or domain for $E$ under a dilation is introduced.

## Physical regularity

The position bound for $A_\kappa$ gives

$$
\|\langle A_\kappa\rangle^\delta v\|
\le C_\delta\|\mathcal R^\delta v\|,
\qquad 0\le\delta\le1.
\tag{34}
$$

Self-adjointness and (32) therefore imply a uniform bound

$$
\|e^{itA_\kappa}L_\varepsilon e^{-itA_\kappa}
-L_\varepsilon\|\le C_\delta|t|^\delta,
\qquad 0<\delta\le\tfrac12.
\tag{35}
$$

Use (33) for the regular part of (32), and use Duhamel's bound for the bounded difference between $A_\kappa$ and $A_{\kappa,d}$. This gives

$$
\begin{aligned}
\|e^{itA_\kappa}Ce^{-itA_\kappa}-C\|
\le C_\delta\bigl(
\varepsilon^\delta+|t|^\delta
+|t|(1+\varepsilon^{\delta-1})\bigr).
\end{aligned}
\tag{36}
$$

Taking $\varepsilon=|t|$ proves $C\in C^{0,\delta}(A_\kappa)$ for each $0<\delta\le1/2$.

To justify the first resolvent derivative, use a bounded smooth spectral function equal to $H_3$ on a neighborhood of the broad construction support. Its bounded core commutator is $C$ there. The corresponding spectral subspace reduces $A_\kappa$ by its outer factors $\Phi_0$; the generator vanishes on the complementary subspace. The bounded core criterion consequently proves $H_3\in C^1(A_\kappa)$ in the resolvent sense, with first commutator $C$.

For nonreal $z$, the conjugation derivative of $(H_3-z)^{-1}$ is a product of two resolvents and $C$. Equation (36) makes this derivative norm Hölder with a positive exponent. Its symmetric second difference is $O(|t|^{1+\delta})$, whose $dt/t^2$ integral is finite. Hence

$$
\boxed{\qquad H_3\in C^{1,1}(A_\kappa).\qquad}
\tag{37}
$$

All constants depend on the fixed parent and child spectral windows, the chosen cutoffs, and the fixed child observation radius. This proof makes no claim of a uniform rank limit or of a bounded second commutator. Its positive fractional regularity, together with (25), supplies the regularity and finite point-domain inputs for the separate localized spectral argument.

The resulting abstract spectral conclusion is recorded in [Rank-three limiting absorption](rank-three-lap.md).
