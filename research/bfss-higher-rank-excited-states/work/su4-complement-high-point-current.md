# SU(4) complementary high and point current

Date: 2026-10-25. Batch: 105. Status: the genuine fixed high-child part of each remaining \(QC\), \(CQ\) and \(CC\) source has a regular full-product return when the raw outer source loss is smaller than the target weight. The finite positive-point part of the actual reduced complementary current has arbitrary positive outer source weight and a selected return through every corresponding outer threshold. The bounded-energy continuous moving shell remains. The unit [entry](../ENTRY.md) was read fully; the current status and next step 5 were consulted.

The weighted high-child inverse is already used in [sublinear child interior source](su4-sublinear-child-interior-source.md), in the proof of equation (6). Here its precise full-form domain is recorded and applied to the literal remaining source sectors. The positive-point input is the fixed-ceiling finite-dimensional Schwartz theorem in [positive eigenfunction decay](su2-positive-eigenfunction-decay.md), equations (1)–(4). No previous calculation is repeated.

## Complete current and fixed high sector

Keep the actual two-child row from [ground mixed current](su4-ground-mixed-current.md):

\[
\begin{gathered}
K=h_1+h_2+T_Y,\qquad h_i=D_i^2,\qquad
T_Y=-\tfrac12\Delta_Y,\quad Y\in\mathbb R^9,\quad m=\langle Y\rangle,\\
(K-z)a=S,\qquad
\|a\|_{\mathcal V^{\rm out}_{-1}}+\|S\|_{\mathcal Y_0}\le CN,\\
\theta_i=\chi_i(|X_i|/(\ell_im^{\alpha_i})),\qquad
0<\alpha_i<1,\qquad \Theta=\theta_1\theta_2,\qquad
\mathcal J=[K,\Theta].
\end{gathered}
\tag{1}
\]

The physical form observation is \((1,D_1,D_2,p_Y)\). Write \(\mathcal V_s^{\rm out}=\{v:m^sv\in D((1+K)^{1/2})\}\), and \(\mathcal Y_s^{\rm out}=(\mathcal V_{-s}^{\rm out})^*\), in the original physical pivot. The complete current, including its mixed outer zeroth-order term, has the established source bound

\[
\mathcal J:\mathcal V_{-1}^{\rm out}
\longrightarrow\mathcal Y_{-h}^{\rm out},
\qquad h=1-\min\{\alpha_1,\alpha_2\}.
\tag{2}
\]

This is the supported charge-dual estimate of [shrinking child band gain](su4-shrinking-child-band-gain.md), equation (17) and the following source representation. It includes every derivative of the original cut and outer partition. No positive weight is assigned to (2).

Let \(I\Subset(0,\infty)\) be the fixed parent window and choose one fixed \(M>\sup I\). Put

\[
L_i=\mathbf1_{[0,M]}(h_i),\qquad
H_i=\mathbf1_{(M,\infty)}(h_i),\qquad
E_>=1-L_1L_2=H_1+L_1H_2.
\tag{3}
\]

The notation \(H_i\) in (3) denotes a projection only; the physical child Hamiltonians remain \(h_i\). The two summands in \(E_>\) are orthogonal and avoid double counting. On its actual reducing range, \(h_1+h_2\ge M\), hence \(K\ge M\). This is a fixed spectral gap above the complete parent window. A lower bound by the moving cutoff \(\varepsilon_R\to0\) would not provide this gap.

## Weighted gap domain

More generally let \(A\ge0\) be any independent physical child and let a reducing projection \(E\) satisfy \(AE\ge ME\). The established softened-weight argument gives, for every fixed real \(s\),

\[
\boxed{
(A+T_Y-z)^{-1}E:
\mathcal Y_s^{\rm out}\longrightarrow\mathcal V_s^{\rm out},
\qquad \operatorname{Re}z\in I,
}
\tag{4}
\]

uniformly in a fixed closed strip. It is operator-norm continuous, indeed locally Lipschitz in \(z\), through the real interval. The incoming and outgoing limits in this sector are the same genuine gapped inverse. Both endpoints use the complete child and spectator form.

For clarity, choose a fixed large \(R_0\) and conjugate by
\(w=(R_0^2+|Y|^2)^{s/2}\). This weight is equivalent to \(m^s\). It commutes with \(A,E\), and
\[
wT_Yw^{-1}-T_Y
=s\nabla\ell\cdot\nabla_Y
+\tfrac s2\Delta\ell-\tfrac{s^2}2|\nabla\ell|^2,
\qquad \ell=\tfrac12\log(R_0^2+|Y|^2).
\]
The resulting perturbation has form norm \(O_s(R_0^{-1})\). On \(\operatorname{Ran}E\), the real part of the unconjugated form is bounded below by
\[
q_{A+T_Y}[v]-\sup I\,\|v\|^2
\ge c_{M,I}\bigl(q_{A+T_Y}[v]+\|v\|^2\bigr).
\]
Taking \(R_0\) large absorbs the perturbation on the full form and its dual. This proves (4) with the child-form endpoint included. The same conjugated form resolvent identity gives its norm continuity. In particular it applies to negative \(s\), not only to positively weighted sources. It agrees with the original nonreal resolvent on the common form core and extends that actual operator to the indicated weighted source domain.

Taking \(s=-h\), one obtains

\[
\boxed{
R_K(z)E_>:\mathcal Y_{-h}^{\rm out}
\longrightarrow\mathcal V_{-h}^{\rm out}
\hookrightarrow\mathcal V_{-t}^{\rm out},
\qquad t>h.
}
\tag{5}
\]

For the complete current (2), the strict condition is \(\min_i\alpha_i+t>1\). Equality still gives the bounded map into \(\mathcal V_{-t}^{\rm out}\), but no strict outer-tail margin. No compactness of the full form return is inferred from (5).

## Literal complementary source partition

Use the unchanged constant annular caps of batch 103:
\[
G_i=\mathbf1_{\{0\}}(h_i),\qquad
Q_{i,R}=\chi(h_i/\varepsilon_{i,R})(1-G_i),\qquad
C_{i,R}=(1-G_i)(1-\chi(h_i/\varepsilon_{i,R})),
\]
where \(\varepsilon_{i,R}=\varepsilon_{i,0}R^{-2\nu_i}\), and the original low envelopes lie below both \(M\) and the positive point gap. Let \(\sum_R\pi_R(Y)=1\) be the original bounded-overlap annular source partition. Every factor below acts after \(\pi_R\mathcal J\).

Since the fixed high projection annihilates the ground and low cap,

\[
\boxed{
Q_{i,R}H_i=0,\qquad C_{i,R}H_i=H_i,\qquad
C_{i,R}=H_i+C_{i,R}L_i.
}
\tag{6}
\]

Thus the new high parts of the three previously unclosed source slots are exactly

\[
\begin{aligned}
\mathcal F_{QC}^{>}
&=\sum_RQ_{1,R}H_2\pi_R\mathcal J a,\\
\mathcal F_{CQ}^{>}
&=\sum_RH_1Q_{2,R}\pi_R\mathcal J a,\\
\mathcal F_{CC}^{>}
&=\sum_R\bigl(H_1C_{2,R}+C_{1,R}L_1H_2\bigr)
\pi_R\mathcal J a.
\end{aligned}
\tag{7}
\]

Their respective exact complements are
\[
\sum_RQ_{1,R}C_{2,R}L_2\pi_R\mathcal J a,
\qquad
\sum_RC_{1,R}L_1Q_{2,R}\pi_R\mathcal J a,
\qquad
\sum_RC_{1,R}L_1C_{2,R}L_2\pi_R\mathcal J a.
\]
These formulas only commute reducing spectral factors with each other and with the outer partition. None is moved through \(\theta_i\), \(\mathcal J\), or an original physical transport.

The spectral multipliers in (7) have uniformly bounded norms and commute with both child charges. Their summed outer multipliers have first derivatives \(O(m^{-1})\). They therefore preserve every fixed outer form and dual form. Equivalently, on the original annular graph-dual source representation, each constant spectral factor acts on every coefficient and retains its outer support; the derivatives of \(\pi_R\) remain in that representation. Hence (2) gives
\[
\|\mathcal F_{ab}^{>}\|_{\mathcal Y_{-h}^{\rm out}}\le CN,
\qquad E_>\mathcal F_{ab}^{>}=\mathcal F_{ab}^{>},
\quad ab\in\{QC,CQ,CC\}.
\]
Applying the actual gapped inverse proves

\[
\boxed{
\|R_K(z)\mathcal F_{ab}^{>}\|_{\mathcal V_{-t}^{\rm out}}
\le CN,
\qquad \tfrac12<t<1,\quad \min_i\alpha_i+t>1,
}
\tag{8}
\]

with norm-continuous source-to-output operators across \(I\). This controls the entire fixed high-child continuum and point spectrum in each displayed slot. It does not replace any of the three exact complementary sources by zero.

## Reduced complementary current

The actual remaining source of batch 104 has the form
\[
K_{m r}=h+T_Y,\qquad
v=G_{m other}a,\qquad
\mathcal J_{m r}v=[K_{m r},\theta]v,
\qquad \theta=\chi_0(|X|/(L m^\alpha)),\quad 0<\alpha<1.
\]
The vector \(v\) is the same-field ground extraction, with its complete remaining-child critical norm and its original equation. It is not independently chosen forcing. The ground transport error already has the response proved in batch 104 and is not reestimated here.

The raw reduced current has source weight \(\alpha-1\). Its fixed high piece is
\[
\sum_RH\,C_R\pi_R\mathcal J_{m r}v
=H\mathcal J_{m r}v,
\qquad H=\mathbf1_{(M,\infty)}(h),
\]
because \(HC_R=H\). Equation (4) gives its regular return whenever \(\alpha+t>1\). This is the reduced analogue of (8).

Let
\[
P_M=\mathbf1_{(0,M]}^{\rm pp}(h)
\]
be the entire original positive-point subspace below the fixed ceiling. It is finite-dimensional and Schwartz by the accepted theorem. There is no weighted estimate on the infinite positive-point sum in this definition.

For every fixed \(N>0\), proper physical cutoff differentiation and the uniform Schwartz seminorms on \(P_M\) give

\[
\begin{aligned}
\|[h,\theta]P_M\|&\le C_Nm^{-N},\\
\|(\partial_Y^j\theta)P_M\|&\le C_Nm^{-N-j},
\qquad j=1,2.
\end{aligned}
\tag{9}
\]

The cut derivatives are supported where \(|X|\asymp m^\alpha\). Arbitrary child decay powers give arbitrary outer powers because \(\alpha>0\). The physical Hamiltonian commutator differentiates only its kinetic term; its multiplication potentials commute with the scalar cutoff. Every derivative of a vector in this fixed finite positive-point range is available. This argument uses full physical position and derivatives, rather than an ordinary-gradient assertion about the unknown critical field.

Reflect the entire Hamiltonian current:
\[
P_M[h,\theta]=-([h,\theta]P_M)^*.
\]
The remaining outer current is exactly
\[
P_M[T_Y,\theta]v
=-P_M\nabla_Y\theta\cdot\nabla_Yv
-\tfrac12P_M\Delta_Y\theta\,v.
\]
Using (9) against the critical Hilbert component and outer derivative of \(v\) proves

\[
\boxed{
P_M\mathcal J_{m r}:
\mathcal V_{-1}^{\rm out}\longrightarrow L^2_\sigma({\rm out})
\hookrightarrow\mathcal Y_\sigma^{\rm out}
\quad\text{for every fixed real }\sigma.
}
\tag{10}
\]

The output is in the fixed finite point module, where the child charge is bounded by \(\sqrt M\). No derivative of the unknown field was used for the reflected child Hamiltonian term.

The original low caps vanish on \(P_M\), so \(P_MC_R=P_M\) for every annulus. The literal point part of the reduced complementary source is consequently
\[
\sum_RP_MC_R\pi_R\mathcal J_{m r}v
=P_M\mathcal J_{m r}v.
\]
Choose \(\sigma>2-t\) in (10) and apply [ground and unrestricted child return](su4-ground-unrestricted-child-return.md), equation (4), to the actual finite energy matrix \(h|_{P_M}\). It follows that

\[
\boxed{
R_{K_{m r}}^\pm(z)P_M\mathcal J_{m r}:
\mathcal V_{-1}^{\rm out}\longrightarrow\mathcal V_{-t}^{\rm out},
\qquad \tfrac12<t<1,
}
\tag{11}
\]

is bounded and operator-norm continuous on each closed selected side. The case \(\operatorname{Re}z=\lambda\), for any original point energy \(\lambda\le M\), is included: its outer free kinetic energy is zero and is paid by the asymmetric source weight. No positive outer-energy separation is assumed here.

## Exact remaining shell

Define the bounded-energy continuous projection
\[
E_{{\rm c},M}=\mathbf1_{[0,M]}(h)(1-G-P_M).
\]
The exact source decomposition of the remaining child complement is

\[
\boxed{
C_R=H+P_M+C_RE_{{\rm c},M}.
}
\tag{12}
\]

Thus, under \(\alpha+t>1\), the high part and every positive-point part of the actual reduced complementary current have regular selected responses. What remains from this source is exactly
\[
R_{K_{m r}}(z)
\sum_RC_RE_{{\rm c},M}\pi_R[K_{m r},\theta]v.
\]
It contains continuous child energies between the moving low band and the fixed ceiling, with the actual intermediate spatial current. Neither (4) nor (10) gives it the missing positive source gain. The full two-child complements after (7) likewise remain unless a separate actual source estimate applies.

## Paired source and original metric

The two opposite sources in the original interior/exterior equations are \(\mathcal Ja\) and \(-\mathcal Ja\). Use the same annular partition, fixed high projection, and moving spectral factors on both. Their high and remaining parts then retain their exact paired source cancellation. The same convention applies to the reduced current after the already proved ground transport. No current companion is discarded when invoking (8) or (11).

The complete parent forcing remains
\[
(H_4-z)u=Ar_a+I_{\rm phys}r_s,
\quad r_a=M_d^{-1}(\xi-j^\sharp f),
\quad r_s=\mathcal S_Af-jM_d^{-1}\xi.
\]
Every original row cap, proper/probe column, cut Gram, old residual, physical transport and source metric retains its original order. The new estimates apply to the displayed current pieces only. Strong source or critical-input convergence gives the corresponding strong output convergence; weak convergence gives weak output convergence. Neither a full-form compactness statement nor a strong limit from a merely weak input is asserted.

The new closure is therefore the genuine fixed high-child part of \(QC/CQ/CC\), and the fixed finite positive-point part of the actual reduced \(C\) current. The four full \(GG/GQ/QG/QQ\) slots and the positive ground-transport remainder were already controlled in batches 103–104. The low-to-moderate continuous moving shell, the other original collision sources and the complete \(31\) equation remain separate obligations.
