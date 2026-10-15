# Resummed entry source with a bounded centered graph

Date: 2026-10-16. Batch: 051. Status: a direct inner-transfer estimate after one additional periodic resummation, its sharper form for the actual terminally corrected normal packet, and a complete current estimate under the stated covariant collar matching bounds. The latter separates the required transport input from the current calculation. The deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

The starting chart is the exact unitary chart of [the quartic entry comparison](unitary-quartic-entry-comparison.md). The entry packet, norm convention, and scalar phase are those of [the nonlinear stationary detector](nonlinear-stationary-physical-detector.md). This note concerns a newly prepared compact source: an entry discrepancy may be included in that source, provided both its norm and its centered energy graph are controlled. It does not identify this new source with the original completed-core column.

## Result

Keep

$$
\varepsilon=h^{1/3},\qquad
T_h=\varepsilon^{-4}(P_h-1),\qquad L=h^{-1/24}.
\tag{1}
$$

There is an additional exact compact periodic unitary $U_{5,h}$, including the complete matrix coefficient, such that the resummed transfer $\mathcal I_h^{(5)}=J_hU_{4,h}U_{5,h}$ has the following property. Here $J_h$ is the common leading physical graph map, with the finite symbol remainder treated below. For the $\theta$-independent compact growing packet $p_L$, put

$$
E_{{\rm in},h}
=T_h\mathcal I_h^{(5)}p_L-\mathcal I_h^{(5)}Kp_L.
\tag{2}
$$

For the actual terminally corrected normal packet, with its finite weighted source moments as specified in (13a),

$$
\boxed{
\|E_{{\rm in},h}\|\le C\varepsilon L^{9/2}
=O(h^{7/48}),
\qquad
\|T_hE_{{\rm in},h}\|
\le C\left(\varepsilon L^{11/2}+\varepsilon^2L^{19/2}\right)
=O(h^{5/48}).
}
\tag{3}
$$

The same estimates apply to a fixed finite family of these profiles and to fixed-ratio annular versions. For a general compact profile satisfying only the previously established seminorm growth, the weaker graph bound is $C\varepsilon L^{17/2}$; it tends to zero at the earlier radius $L=h^{-1/30}$. The improvement in (3) uses the actual normal equation and its commutator, not a better generic bound for a weighted polynomial. The exact resummed operator has a weight-five remainder, whereas a comparison of its exponential with the linear Taylor polynomial gave a conservative degree-eight norm.

There is a separate current conclusion. Suppose the old and new outgoing collar profiles have their common quartic phase, density, full leading matrix micromotion, and shared cubic interactions retained. If their amplitude mismatch and differentiated versions satisfy (17) below with $\beta\ge3/2$, then the complete transported entry-current discrepancy obeys

$$
\boxed{
\begin{aligned}
\|E_{{\rm cur},h}\|
&\le C\left(\varepsilon L^{9/2}
+\varepsilon^2L^{7/2}+L^{1/2-\beta}\right),\\
\|T_hE_{{\rm cur},h}\|
&\le C\left(\varepsilon L^{11/2}
+\varepsilon^2L^{9/2}+L^{3/2-\beta}\right).
\end{aligned}
}
\tag{4}
$$

At the radius in (1), the current norm tends to zero and its centered graph is bounded. If $\beta>3/2$, the centered graph tends to zero as well. Its physical coefficient contribution and the leading inner graph bound are both $O(h^{5/48})$. Here $\varepsilon L^4=h^{1/6}\to0$.

All these added source terms are microlocally supported in the shrinking entry region $r\le C\varepsilon L$. A fixed outgoing section at $r\asymp\delta>0$ sees them only to arbitrary order in $h$. A compact source assembled using these additions has a bounded centered graph if its remaining compact interior part has one. No bounded graph for that interior part is inferred solely from its norm.

## Complete weight-five resummation

After the exact $U_{4,h}$ of the previous entry note, the local original-energy expression has a finite weighted expansion

$$
\mathcal P_4
=\varepsilon^{-1}D_\theta+K
+\varepsilon R_5(\theta)
+\mathcal R_{\ge6,\varepsilon}.
\tag{5}
$$

Here $R_5$ is the complete homogeneous physical weight-five coefficient. The notation includes scalar terms in all canonical pairs and matrix terms of the form $h$ times a weight-two normal expression. In particular a matrix term linear in normal momentum is retained. Fast and group momenta have weight three; terms involving them are not discarded. On $\theta$-independent inputs, the joint weighted seminorm reduces to the normal seminorm used below.

The remainder in (5) is the actual smooth remainder. A finite weighted Hadamard decomposition on a fixed compact chart expresses it using right factors of weights six, seven, and eight, with their corresponding powers of $\varepsilon$. Its coefficients and a fixed number of coefficient derivatives are uniformly bounded. This uses the weights $1,2,3$ of configuration, normal momentum, and fast/group momentum or $h$; it does not assume an analytic canonical chart.

Let $\overline R_5$ be the period mean, and choose the skew periodic primitive $B_5$ with zero mean satisfying the operator homological equation

$$
[D_\theta,B_5]
=-(R_5-\overline R_5).
\tag{6}
$$

Equivalently, this is the coefficient-wise periodic primitive, with the factors of $i$ fixed by the convention $D_\theta=-i\partial_\theta$. The finite operator is symmetrically ordered before taking the primitive. Thus its physical generator is Hermitian. Sandwich that generator between fixed real invariant compact phase cutoffs, as for $U_{4,h}$, and set

$$
U_{5,h}=\exp[-iG_{5,h}^{\rm c}/h]
=\exp(\varepsilon^2B_{5,h})
\tag{7}
$$

in squeezed coordinates. The equality defines the cutoff generator on the right. On the entry wavefront it agrees with $B_5$ in every fixed graph needed here, to arbitrary order. Its scalar physical part has weight five and its matrix part includes the complete weight-two order-$h$ primitive. It is an exact bounded-generator unitary for each $h$; no self-adjoint realization of an uncut polynomial is required.

The first commutator of (7) with $\varepsilon^{-1}D_\theta$ cancels the oscillatory part of $\varepsilon R_5$. A scalar commutator lowers the sum of weighted degrees by three; the complete matrix commutator has the corresponding physical filtration. Therefore the commutator with $K$ starts at weight six, and the second homological commutator starts at weight seven. The exact conjugated model is

$$
\boxed{
\mathcal P_5
=\varepsilon^{-1}D_\theta+K
+\varepsilon\overline R_5
+\mathcal R^{(5)}_{\ge6,\varepsilon}.
}
\tag{8}
$$

This retains the mean weight-five term. It does not assume that it vanishes. The same finite weighted Egorov and Hadamard argument as for $U_{4,h}$ proves (8) with the required coefficient derivatives. The new scalar flow changes normal configuration by weight at least three and normal momentum by weight at least four; its relative motion on the entry family is $O((\varepsilon L)^2)$. Terms involving fast momentum may also move the fast base coordinate. Their complete canonical flow is retained in (7).

Both unitaries preserve the actual equivariance and inherited gluing. The full noncommuting matrix primitives are included before choosing the boundary coefficient. In particular, the unshifted periodic micromotion is used; one does not subtract its value at the entry radius and thereby introduce a free fast sideband.

## Centered graph of the inner error

For a normal profile define

$$
\mathsf S_m(\psi)
=\sum_{|\alpha|+2|\gamma|\le m}
\|y^\alpha D_y^\gamma\psi\|.
$$

The actual growing packet has

$$
\|p_L\|\le C,\qquad
\mathsf S_m(p_L)\le C_mL^{m-1/2}\quad(m\ge1).
\tag{9}
$$

Write $\mathcal E_\varepsilon=\mathcal P_5-\varepsilon^{-1}D_\theta-K$. Applied to a $\theta$-independent profile, the finite decomposition of the smooth remainder gives

$$
\|\mathcal E_\varepsilon\psi\|
\le C\left[
\varepsilon\mathsf S_5(\psi)
+\varepsilon^2\mathsf S_6(\psi)
+\varepsilon^3\mathsf S_7(\psi)
+\varepsilon^4\mathsf S_8(\psi)
\right]
\tag{10}
$$

up to the bounded order-$h^2$ symbol and negligible cutoffs treated below. All smooth coefficients remain inside this estimate; no higher Taylor series is applied to the packet.

The decisive point for a centered graph is

$$
\varepsilon^{-1}D_\theta
(\varepsilon\overline R_5\psi)=0.
\tag{11}
$$

The remaining fast derivative begins with $\varepsilon\mathsf S_6(\psi)$. Applying $K$ to the first error costs at most $\varepsilon\mathsf S_9(\psi)$. Products with the further remainder have one extra factor $\varepsilon$ for each extra weighted degree. A convenient bound is consequently

$$
\begin{aligned}
\|\mathcal P_5\mathcal E_\varepsilon\psi\|
\le C\bigl[&\varepsilon\mathsf S_6(\psi)
+\varepsilon\mathsf S_9(\psi)
+\varepsilon^2\mathsf S_{10}(\psi)\\
&+\varepsilon^3\mathsf S_{11}(\psi)
+\cdots+\varepsilon^8\mathsf S_{16}(\psi)\bigr].
\end{aligned}
\tag{12}
$$

Only finitely many seminorms occur; the last index may be increased by a fixed amount in a different ordering convention, without changing the leading bound on (9). Coefficient differentiation respects the same estimate. Since $\varepsilon L\to0$, (9)--(12) give

$$
\|\mathcal E_\varepsilon p_L\|
\le C\varepsilon L^{9/2},\qquad
\|\mathcal P_5\mathcal E_\varepsilon p_L\|
\le C\varepsilon L^{17/2}.
\tag{13}
$$

For the sharper source-specific bound, use a normal outgoing packet $u_N$ corrected sufficiently far that

$$
f_N=(K-x)u_N,\qquad
\mathsf S_m(f_N)\le C_m
\tag{13a}
$$

for the finitely many moments in the calculation. Taking these bounds through at least $m=8$, and through any additional fixed index used by a chosen finite remainder factorization, suffices. The real $x$ stays in a fixed bounded set. This is an explicit condition on the normal terminal correction; membership of $u_N$ in the maximal domain alone would not imply (13a). For $p_L=\chi_Lu_N$,

$$
Kp_L=xp_L+\chi_Lf_N+j_L,
\qquad j_L=[K,\chi_L]u_N,
\qquad \mathsf S_m(j_L)\le C_mL^{m+1/2}.
\tag{13b}
$$

Retain this equation before estimating the centered graph:

$$
K\overline R_5p_L
=\overline R_5Kp_L+[K,\overline R_5]p_L.
\tag{13c}
$$

The scalar commutator in (13c) has weighted degree at most $4+5-3=6$. The full matrix terms satisfy the same bound: the order-$h$ parts have normal degrees one and two, their matrix commutator has degree at most three, and the mixed scalar-matrix differential commutators also have degree at most three. The complete fast and group momentum terms obey the same physical weighted filtration. Thus no degree-nine product remains in (13c). Equations (9) and (13a)--(13c) give

$$
\|K\overline R_5p_L\|
\le C\left[
\mathsf S_5(p_L)+\mathsf S_5(\chi_Lf_N)
+\mathsf S_5(j_L)+\mathsf S_6(p_L)
\right]
\le CL^{11/2}.
\tag{13d}
$$

The leading fast derivative of the weight-six remainder also has size $\varepsilon\mathsf S_6(p_L)$. Its $K$ action can be commuted in the same way; the successive bounds acquire factors $\varepsilon L$. The uncommuted product of the two leading error operators costs $\varepsilon^2\mathsf S_{10}(p_L)$, which must still be retained. Consequently the actual packet satisfies

$$
\boxed{
\|\mathcal P_5\mathcal E_\varepsilon p_L\|
\le C\left[
\varepsilon L^{11/2}+\varepsilon^2L^{19/2}
\right]
\le C\varepsilon L^{11/2}
}
\tag{13e}
$$

when $\varepsilon L^4\le c$. This proves the sharpened centered estimate in (3) at $L=h^{-1/24}$. The first bound in (13) still supplies its norm estimate.

The need for (7) is concrete. In the weight-four chart alone, the centered derivative of its leading error contains

$$
\varepsilon^{-1}D_\theta
(\varepsilon R_5(\theta)\psi)
=[D_\theta,R_5(\theta)]\psi.
\tag{14}
$$

There is no small prefactor in (14). An $O(\varepsilon\mathsf S_5)$ norm estimate for the error therefore does not itself imply a small, or even bounded, centered graph.

## Physical realization remainder

An $O(h^2)$ operator-norm error in a graph FIO cannot simply be differentiated and declared harmless. For the centered assertion use one more finite step of the same compact symbol calculus: retain its actual smooth bounded $h^2$ symbol in the model, and leave a remainder $O(h^3)$ in one physical energy graph. This is a finite smooth calculation, not an additional normal asymptotic assumption.

The retained symbol contributes $\varepsilon^2A_{2,h}\psi$ in original-energy units. Its smooth coefficient derivative in the fast variable contributes $O(\varepsilon\|\psi\|)$ to the centered graph. Its normal contribution is bounded by $O(\varepsilon^2\mathsf S_4(\psi))$, with smaller smooth-coefficient corrections. These are smaller than (13) on (9).

For the remaining operator error, the one-graph estimate gives directly

$$
\varepsilon^{-8}h^3=\varepsilon
\tag{15}
$$

after the two original-energy scalings required for its centered graph. Fixed compact phase localization makes the underlying physical energy graph bounded. All fixed phase cutoffs and their commutators have arbitrary-power errors in the finitely many graphs just used. This proves the physical form (3), rather than only a coefficient-space assertion.

## Complete collar current

Let $\rho=r/\varepsilon$, with $L\le\rho\le2L$, and let $\zeta_L=\zeta(\rho/L)$. Work after both exact periodic unitaries and the common graph map. Write the difference of the two collar waves after their common outgoing quartic phase and density have been stripped as $\delta a$. The tube density gives collar mass of order $L^{-1}$; thus a coefficient of size $A$ has wave norm $O(L^{-1/2}A)$.

Here are the specific differentiated matching hypotheses used in (4). Use the covariant logarithmic radial derivative $\mathfrak D_\rho$ of the common quadratic and full matrix transport, after the common massive dilation; use its compatible fast derivative $\mathfrak D_\theta$. Equivalently, take derivatives in that common transport frame while retaining its connections when converting the current back. These are not bare $\rho\partial_\rho$ derivatives before removing the quadratic micromotion. In all the fixed transverse Schwartz, angular, and full matrix-fiber norms needed for the operator, assume

$$
\begin{aligned}
\|\mathfrak D_\rho^j\delta a\|
&\le C_j A_L,\qquad 0\le j\le3,\\
\|\varepsilon^{-1}\mathfrak D_\theta
\mathfrak D_\rho^j\delta a\|
&\le C_j B_L,\qquad 0\le j\le1,
\end{aligned}
\tag{16}
$$

where

$$
\begin{aligned}
A_L&=\varepsilon L^4+\varepsilon^2L^5
+\varepsilon^2L^3+L^{-\beta},\\
B_L&=\varepsilon L^5+\varepsilon L^3+L^{1-\beta},
\qquad \beta\ge3/2.
\end{aligned}
\tag{17}
$$

These bounds distinguish the fast derivative from a radial derivative. The leading scalar phase difference $O(\varepsilon L^4)$ is independent of the fast angle: the weight-four central eikonal equation forces this. Its first fast-dependent correction, including the full scalar $U_{5,h}$ micromotion, is at most $O(\varepsilon^2L^5)$, producing the first term in $B_L$. This periodic amplitude is explicitly retained even though it is smaller than $\varepsilon L^4$ in the undifferentiated bound. The complete order-$r$ matrix micromotion is common in $U_{4,h}$. The remaining order-$r^2$ matrix correction has size $O(\varepsilon^2L^2)$; the full flat quadratic correction may be $O(\varepsilon^2L^3)$. Their fast derivatives are included in $B_L$, rather than estimated by differentiating their norms.

The last term in (17) is the interaction matching requirement. Both profiles must retain the same first normal terminal correction $v_{1,x}=O(\rho^{-1})$, as well as the first two ordered mixed-cubic interaction integrals. In particular its energy-offset component is

$$
v_{1,x}-v_{1,0}
=-i\sqrt{21}\,x\rho^{-1}v_0.
\tag{17a}
$$

Omitting this term leaves a current discrepancy of norm $O(L^{-1/2})$ whose centered graph is generally of order $\sqrt L$. Small current norm alone therefore cannot replace this matching requirement.

On a fixed logarithmic collar the leading mixed cubic integral is $O(L^{-1/2})$. Keeping the same first two ordered interaction integrals in both profiles leaves a third-integral difference $O(L^{-3/2})$. The same conclusion holds through three covariant logarithmic derivatives by differentiating the finite ordered integrals in the common transport frame. The actual physical coefficient changes there are small because $\varepsilon L^4\to0$. This supplies the threshold $\beta=3/2$, once the terminal coefficient and all other larger collar terms have also been matched. Keeping only the first integral leaves $\beta=1$ and does not give a bounded centered current graph by this argument. Equations (16)--(17) are conditions on the complete profiles, not just on one cubic summand. No global bound of the form $\partial_rv=O(r^{-1}+\varepsilon^{-1})$ is substituted for these local covariant estimates.

Let $\delta\Phi$ denote the wave with coefficient $\delta a$, and define

$$
\mathcal J_L=[\mathcal P_5,\zeta_L]\delta\Phi.
\tag{18}
$$

This is the complete current of the actual smooth model. A single cutoff commutator differentiates a normal momentum factor and supplies a factor $L^{-1}$. On the outgoing phase, normal momentum is $O(L^2)$. Thus

$$
\|\mathcal J_L\|\le C\sqrt L\,A_L.
\tag{19}
$$

In the common transport frame, the terms where a derivative acts on the coefficient instead of the phase are smaller. The quadratic radial term without its connection is bounded by $L^{-5/2}(\|\mathfrak D_\rho\delta a\|+A_L)$; its complete connection is retained in the first-order transport and has the same allowed current bound. Mixed fluctuation and higher smooth-symbol terms obey (19) by the actual tube moments and $\varepsilon L\ll1$. Matrix multipliers commute with the scalar cutoff, while the retained momentum-dependent matrix terms satisfy the same or better commutator count.

For the centered graph, use the exact identity

$$
\boxed{
\mathcal P_5[\mathcal P_5,\zeta_L]\delta\Phi
=[\mathcal P_5,[\mathcal P_5,\zeta_L]]\delta\Phi
+[\mathcal P_5,\zeta_L]\mathcal P_5\delta\Phi.
}
\tag{20}
$$

After removing the common outgoing phase and using the common transport frame, the leading longitudinal operator is its covariant first-order radial transport, with coefficient $O(L)$ on $\mathfrak D_\rho$. Its action on (16) costs $O(LA_L)$. The complete transverse quadratic and central matrix connections are retained in this conjugation; their known finite moment terms have the same allowed size. The covariant fast derivative contributes $B_L$. The central higher-weight mismatch is bounded by $\varepsilon L^5 A_L$, which is at most $CL A_L$ because $\varepsilon L^4\to0$. Consequently

$$
\|\mathcal P_5\delta\Phi\|_{\rm collar}
\le CL^{-1/2}(LA_L+B_L),
\tag{21}
$$

with the differentiated versions required by the last commutator in (20).

The leading double-commutator factor is $O(L^2)$: each Hamiltonian differentiation of the cutoff along radial velocity $O(L^2)$ costs one $L$. The fast derivative of a higher-weight coefficient has this bound as well; it does not differentiate a leading free sideband in (16). Finite symbol ordering and full matrix terms preserve this estimate. Hence (20) gives

$$
\|\mathcal P_5\mathcal J_L\|
\le C\sqrt L\,(LA_L+B_L).
\tag{22}
$$

Substituting (17) proves (4). The additional undifferentiated $U_{5,h}$ current term $\varepsilon^2L^{11/2}$ is absorbed by $\varepsilon L^{9/2}$ because $\varepsilon L\to0$. Its radial graph term $\varepsilon^2L^{13/2}$ is likewise absorbed by $\varepsilon L^{11/2}$, while its fast derivative has exactly that latter allowed size. The loss for the slowly varying mismatch is one additional power of $L$ compared with the current norm, not four. This reduction uses the shared outgoing phase and the complete double commutator; it does not follow from multiplying an undifferentiated discrepancy by a scalar radial velocity.

## Transported cutoff and source use

If $\mathcal U_h$ is the product of the two exact periodic unitaries, the cutoff in the preceding chart is

$$
C_{h,L}=\mathcal U_h\zeta_L\mathcal U_h^*.
$$

The exact relation

$$
[\mathcal P,C_{h,L}]\mathcal U_h\psi
=\mathcal U_h[\mathcal P_5,\zeta_L]\psi
\tag{23}
$$

and its twice-commuted version transport (19)--(22). The physical graph FIO is handled by the retained-symbol and one-graph remainder calculation (15). Thus neither the cutoff nor its conormal is replaced by a bare scalar approximation.

The source algebra may now include both $E_{{\rm in},h}$ and $E_{{\rm cur},h}$ in a newly prepared compact seed. They have norm $o(1)$, and their centered graph is bounded under (17). Their addition therefore preserves a positive source norm when the reference seed already has a positive norm floor. It also preserves a uniform centered graph when that reference seed has one. Any separate tail of the reference source must be treated separately; these conclusions do not assert a graph bound for an arbitrary maximal-domain quartic source.

In particular (13a) gives a concrete such interior part. Its cutoff satisfies

$$
\sup_L\left(\|\chi_L f_N\|+\|K(\chi_L f_N)\|\right)<\infty,
\qquad \chi_L f_N\longrightarrow f_N\quad\hbox{in }L^2.
\tag{23a}
$$

The first assertion follows from $\mathsf S_4(f_N)<\infty$ and the elementary cutoff commutator; the transfer error on $\chi_Lf_N$ is bounded by its finite higher moments. Hence a seed of the form

$$
G_h=\mathcal I_h^{(5)}(\chi_Lf_N)
+E_{{\rm in},h}\mathbin{\pm}E_{{\rm cur},h},
\tag{23b}
$$

with the sign fixed by the exact source-row convention, satisfies

$$
\sup_h\bigl(\|G_h\|+\|(T_h-x)G_h\|\bigr)<\infty,
\qquad
\|G_h-\mathcal I_h^{(5)}(\chi_Lf_N)\|=o(1).
\tag{23c}
$$

If $\|f_N\|>0$, the source norm has a positive lower bound. To see this without a growing-profile isometry assertion, first approximate $f_N$ in norm by one fixed compact profile, use the established leading-transfer isometry on that profile, and then use boundedness of the compact graph map and exact unitarity of both resummations on the remaining tail. The finite local collar construction described after (17a) is enough for this source theorem; an error estimate for the subsequent outer tube is a separate issue.

The exact compact flows, fixed graph map, and source cutoffs leave these errors inside a phase-space neighborhood of size $C\varepsilon L$ about the core orbit. Smooth microlocal cutoffs at the fixed section $r\asymp\delta$ are separated from that wavefront. Arbitrarily high fixed tube moments and the finite graph calculus yield

$$
D_{\delta,h}E_{{\rm in},h}
=D_{\delta,h}E_{{\rm cur},h}=O(h^N)
\tag{24}
$$

for every prescribed $N$, in each fixed graph needed here. The same reasoning applies after any of the actual finite denominator-cleared maps $A_h$: they commute with $T_h$, are uniformly bounded on the fixed saturated phase neighborhood in their required graphs, and preserve the stipulated finite symmetry sectors.

Equations (3)--(4) remove the entry-current error from the small-imaginary-part resolvent remainder by realizing it in a controlled source. They do not estimate the remaining bulk stationary defect, prove its $o(h^{1/3})$ norm, establish a real-axis radiation condition, or infer a physical resonance width.
