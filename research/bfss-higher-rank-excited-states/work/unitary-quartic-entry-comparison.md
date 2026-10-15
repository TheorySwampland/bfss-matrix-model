# Unitary quartic entry comparison

Date: 2026-10-16. Batch: 049. Status: the first periodic correction can be replaced by an exact unitary quantization of the compact physical weighted-quartic generator. On the actual growing entry probes, the difference tends to zero after applying the original-energy operator. A differentiated normal estimate and the transported complete radial current are also controlled. The full noncommuting linear Clifford primitive is included. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the common linear transfer and finite-seminorm estimate in [growing tube profile transfer](growing-tube-profile-transfer.md), the actual [compact graph FIO](squeezed-quantum-core.md#finite-order-quantum-transfer), and the entry requirement in [nonlinear transverse flux transport](nonlinear-transverse-flux-transport.md#periodic-transport-step-and-remaining-gap). This note addresses the entry comparison. It does not construct the outer stationary tube or its longitudinal residual.

## Result

Keep

$$
\epsilon=h^{1/3},\qquad T_h=\epsilon^{-4}(P_h-1),
\qquad L=h^{-1/30}.
\tag{1}
$$

Let $J_h$ be the common leading transfer and

$$
I_h\psi=J_h(1+\epsilon B_4(\theta))\psi,
\qquad
D_\theta B_4=-(K_4(\theta)-K).
\tag{2}
$$

Here $\theta$ denotes the normalized fast coordinate used by the accepted $hD_\theta$ transfer; a fixed nonunit fast frequency is absorbed into its periodic primitive. As in the existing periodic construction, $B_4$ is skew on the compact normal domain and has weighted normal degree at most four. Define below an exact compact physical generator unitary $U_{4,h}$, and put

$$
\widehat I_h\psi=J_hU_{4,h}\psi,
\qquad \Delta_h\psi=(\widehat I_h-I_h)\psi.
\tag{3}
$$

The notation for $U_{4,h}$ in (3) includes squeezing it back to the normal coefficient space. No self-adjoint realization of the uncut polynomial $iB_4$ is used.

For the actual profiles $p_L,q_L,j_L$ of the growing detector,

$$
\boxed{
\begin{aligned}
\|\Delta_hp_L\|+\|\Delta_hq_L\|&=O(h^{5/12}),\\
\|\Delta_hj_L\|&=O(h^{23/60}),\\
\|T_h\Delta_hp_L\|+\|T_h\Delta_hq_L\|&=O(h^{1/12}),\\
\|T_h\Delta_hj_L\|&=O(h^{1/20}).
\end{aligned}
}
\tag{4}
$$

The same bounds hold for fixed-ratio annular cutoffs of the outgoing packet, with the $p_L$ exponents. In particular, for fixed nonreal $z$ the complete source row satisfies

$$
\boxed{
\begin{aligned}
&(T_h-\overline z)\widehat I_hp_L-\widehat I_hq_L\\
&\qquad=(T_h-\overline z)I_hp_L-I_hq_L+O_{L^2}(h^{1/12})\\
&\qquad=\widehat I_hj_L+O_{L^2}(h^{1/12}).
\end{aligned}
}
\tag{5}
$$

Thus the resummed periodic chart carries the accepted entry detector with a differentiated error $o(1)$. The statement concerns the complete source row, rather than a replacement by its leading scalar radial velocity.

## Compact physical generator

Set $b_4=iB_4$, a Hermitian polynomial differential expression. It is the primitive of the oscillatory weight-four coefficient. Its scalar Weyl symbol has physical weighted degree four, with $Q$ of weight one and $P$ of weight two. Its matrix part is the complete primitive of the linear normal Clifford coefficient. Before squeezing, write the corresponding Hermitian generator as

$$
G_{4,h}(\theta)
=\operatorname{Op}_h^{\rm W}(g_4(\theta,Q,P))
+h\operatorname{Op}_h^{\rm W}(f_1^{\rm prim}(\theta,Q)),
\tag{6}
$$

including the inherited finite connection coefficients when present. The scalar $g_4$ is real; $f_1^{\rm prim}$ is Hermitian on the entire fermion fiber. The quartic designation here is the established weighted degree. It can include a quadratic momentum term.

Choose one real invariant compact phase cutoff that equals one on a fixed neighborhood of the entry wavefront and its generator flow. Sandwich (6) between its self-adjoint quantizations. The resulting $G_{4,h}^{\rm c}(\theta)$ is a bounded self-adjoint operator for each $h$, smooth in $\theta$, with the prescribed periodic and half-return gluing. Define

$$
\boxed{U_{4,h}(\theta)=\exp[-iG_{4,h}^{\rm c}(\theta)/h].}
\tag{7}
$$

This is an exact unitary. Its scalar canonical transformation is the time-one flow of the smooth compact generator $g_4^{\rm c}$. The matrix transport is the transport of the full matrix symbol in (6). No fermion eigenprojection is inserted.

On the entry wavefront, squeezing $Q=\epsilon y$, $P=\epsilon^2D_y$ gives

$$
-iG_{4,h}^{\rm c}/h=\epsilon B_{4,h},
\qquad
B_{4,h}\psi=B_4\psi+O(h^N)
\tag{8}
$$

in every fixed graph norm used here, with any prescribed $N$. The same is true for a fixed number of products and $\theta$ derivatives. The first equality defines the bounded cutoff generator in squeezed coordinates; the second is its local polynomial identification. Fixed negative powers from (8) are absorbed by choosing the cutoff-tail estimate to sufficiently high order.

The primitive includes the leading Clifford micromotion. In physical tube coordinates its matrix contribution to (7) is

$$
I+rP_1(\theta)+O(r^2).
\tag{9}
$$

It cannot be omitted when taking a time-independent leading coefficient in this chart. The mean linear Clifford term remains in $K$ and in its subsequent transport. Its mean and holonomy have not been set to zero. Noncommutation between the scalar differential generator and the matrix primitive is retained by using the single exponential (7).

Conjugating the complete physical model by (7) cancels the oscillatory weight-four coefficient. Indeed $U^*hD_\theta U$ contributes $-\partial_\theta G_{4,h}$ at that weight, while commutation of the scalar weight-four generator with another weight-four normal term has weight at least five. Matrix commutators are retained and have the same lower-bound filtration. The transformed Hamiltonian is therefore the actual smooth averaged chart with a complete smooth higher-weight remainder. Only this finite jet identification is used; the transformed Hamiltonian is not replaced by an infinite Taylor series.

## Finite weighted propagation

Here is the graph control needed when a derivative hits the exponential. It is useful precisely because its global cutoff-generator norm is not small in $h$.

For $0\le s\le1$ write $U_s=e^{s\epsilon B_{4,h}}$. The scalar generator vector field satisfies, near the zero section,

$$
\dot Q=O_w(2),\qquad \dot P=O_w(3).
\tag{10}
$$

Base positions are fixed by this generator; their momenta acquire terms of weight at least four. Thus its flow preserves every ideal of smooth symbols of prescribed weighted vanishing order. This follows on each finite jet space from the triangular differential equation for the jet: the Hamilton vector field raises weight by at least one. It requires smoothness, not analyticity.

The same filtration holds for the finite quantum Egorov calculation. A scalar commutator divided by $h$ raises weighted order by at least one. The noncommuting matrix term in (6), divided by $h$, is linear in $Q$ and also raises matrix-symbol weight by at least one. Quantization corrections respect $w(h)=3$. Consequently the conjugate of a compactly localized normal monomial of weight $m$ has weighted vanishing order at least $m$.

Apply the finite-order compact Egorov construction to whatever fixed order is needed for the displayed graph norm. Its smooth coefficient symbols are uniformly bounded for $0\le s\le1$. Weighted Hadamard factorization, as in the growing-transfer proof, then gives terms of weights $m,m+1,m+2$ on the right, with the corresponding powers of $\epsilon$. A remaining $O(h^N)$ operator may be made negligible after division by $\epsilon^m$ by choosing a sufficiently large fixed $N$. This auxiliary finite Egorov calculation does not change the existing $O(h^2)$ graph-FIO error for the BFSS transfer.

In particular, the established probe bounds are preserved uniformly under $U_s$:

$$
\begin{aligned}
\mathsf S_m(U_s p_L)+\mathsf S_m(U_s q_L)
&\le C_m L^{m-1/2},&&m\ge1,\\
\|U_sp_L\|+\|U_sq_L\|&\le C,\\
\mathsf S_m(U_sj_L)&\le C_mL^{m+1/2},&&m\ge0.
\end{aligned}
\tag{11}
$$

The same argument applies after any fixed product of $B_4$ and its coefficient derivatives. For example, acting on $B_4^2p_L$ adds eight to the seminorm index. Factors such as $\epsilon\mathsf S_{m+1}$ and $\epsilon^2\mathsf S_{m+2}$ are bounded by the stated power because $\epsilon L\to0$.

All fixed phase cutoffs remain admissible under this exact flow. On the entry family $Q=O(\epsilon L)$ and $P=O((\epsilon L)^2)$, while (10) moves these by only relative $O(\epsilon L)$. The prior arbitrary-power momentum-tail estimates and the finite-time compact graph calculus therefore control the complementary cutoffs in every fixed graph used below. This keeps the exact unitary construction in a single fixed compact physical phase neighborhood.

## Differentiated unitary remainder

In this section write $B=B_{4,h}$ and

$$
R_h=U_{4,h}-I-\epsilon B.
$$

The exact unitary Taylor identity is

$$
R_h\psi
=\epsilon^2\int_0^1(1-s)U_sB^2\psi\,ds.
\tag{12}
$$

Equations (11)–(12) give, for every fixed $m\ge0$,

$$
\boxed{
\begin{aligned}
\mathsf S_m(R_hp_L)+\mathsf S_m(R_hq_L)
&\le C_m\epsilon^2L^{m+15/2},\\
\mathsf S_m(R_hj_L)&\le C_m\epsilon^2L^{m+17/2}.
\end{aligned}
}
\tag{13}
$$

For a general compact input the normal derivative version can be written, up to negligible cutoffs, as a bound by

$$
C\epsilon^2\bigl[
\mathsf S_{10}(\psi)
+\epsilon\mathsf S_{11}(\psi)
+\epsilon^2\mathsf S_{12}(\psi)
\bigr].
\tag{14}
$$

On the actual entry families, the last two terms are absorbed into the first scale. Thus (13) with $m=2$ controls $D_yR_h\psi$, and is not an inference from the undifferentiated norm estimate.

The fast derivative requires a separate calculation because it is multiplied by $\epsilon^{-1}$ in original-energy units. With $B'=\partial_\theta B$, the exact differentiated Duhamel identity is

$$
\begin{aligned}
\partial_\theta R_h\psi
={}&\epsilon^2\int_0^1(1-s)U_s(B'B+BB')\psi\,ds\\
&+\epsilon^3\int_0^1\int_0^s
(1-s)U_{s-t}B'U_tB^2\psi\,dt\,ds.
\end{aligned}
\tag{15}
$$

The inputs $p_L,q_L,j_L$ are independent of the fast variable before the displayed transfer. Formula (15) keeps the matrix order and requires no commutation between $B$ and $B'$. The first integrand has weighted degree at most eight; the second is controlled by the degree-twelve graph norm using (11). Therefore

$$
\begin{aligned}
\|D_\theta R_hp_L\|+\|D_\theta R_hq_L\|
&\le C\bigl(\epsilon^2L^{15/2}
+\epsilon^3L^{23/2}\bigr),\\
\|D_\theta R_hj_L\|
&\le C\bigl(\epsilon^2L^{17/2}
+\epsilon^3L^{25/2}\bigr).
\end{aligned}
\tag{16}
$$

For the lower-order remainder, joint base/normal seminorms assign weight three to a base derivative. Each additional derivative of $U_s$ inserts $\epsilon B'$ of degree four. Its excess over weight three costs $\epsilon L$, which is bounded. Derivatives of the polynomial coefficients themselves raise no normal degree. Thus the joint finite seminorm bounds required by the weight-five and weight-six remainder hold with the same weighted powers as (13).

## Original-energy graph estimate

After the leading squeeze and orbit phases, the actual scaled model is

$$
\mathcal P_\epsilon
=\epsilon^{-1}D_\theta+K_4(\theta)+\mathcal R_\epsilon,
\tag{17}
$$

with the compact FIO error $O(\epsilon^2)$ retained separately. The preceding joint bounds and the established weighted remainder estimate give

$$
\begin{aligned}
\|\mathcal P_\epsilon R_hp_L\|
+\|\mathcal P_\epsilon R_hq_L\|
\le C\bigl[
&\epsilon L^{15/2}
+\epsilon^2L^{23/2}\\
&+\epsilon^3L^{25/2}
+\epsilon^4L^{27/2}\bigr]+O(h^N).
\end{aligned}
\tag{18}
$$

For $j_L$ each exponent of $L$ on the right increases by one. The terms have distinct origins: the differentiated fast factor gives the first two, $K_4R_h$ has the second scale, and the weight-five and weight-six remainders give the last two. The compact $O(h^2)$ FIO error contributes $O(\epsilon^2\|R_h\psi\|)$ and is smaller. It is not multiplied by a growing normal derivative norm.

At the prescribed radius, $\epsilon L^4=h^{1/5}\to0$ and $\epsilon L\to0$. Hence the first term in (18) dominates the others. Transferring through the common compact graph FIO proves (4). The normal cutoff, physical configuration cutoff, and local identification (8) have arbitrary-power errors in the finitely many graphs just used.

The estimates also apply to $K\psi$ when only the norm of $R_hK\psi$ is needed, since $K$ has weighted degree at most four. Thus the new transfer has the same conservative intertwining scale as the old one. Equation (5) follows directly from (4), linearity, and $(K-\overline z)p_L=q_L+j_L$.

## Complete radial current

The cutoff must be transported with the exact chart. On the normal model put

$$
C_{h,L}=U_{4,h}\zeta_LU_{4,h}^*,
\qquad \widehat{\mathcal P}_\epsilon
=U_{4,h}^*\mathcal P_\epsilon U_{4,h}.
\tag{19}
$$

The exact operator identity is

$$
\boxed{
[\mathcal P_\epsilon,C_{h,L}]U_{4,h}\psi
=U_{4,h}[\widehat{\mathcal P}_\epsilon,\zeta_L]\psi.
}
\tag{20}
$$

It includes all mixed derivatives, matrix coefficients, and derivatives of the transformed cutoff. In particular it is not obtained by retaining only the leading radial momentum term.

To use (20) with the maximal-domain outgoing packet, choose an auxiliary compact cutoff $u_L^\sharp$ equal to $u$ on the support of $d\zeta_L$ and throughout the support of $\zeta_L$, and supported at radius at most a fixed multiple of $L$. It has the $p_L$ seminorm bounds. The new differentiated intertwining estimate implies

$$
\|[\widehat{\mathcal P}_\epsilon-K,\zeta_L]u_L^\sharp\|
\le C\epsilon L^{15/2}+O(h^N)=O(h^{1/12}).
\tag{21}
$$

Indeed expand the commutator as the difference of the two full transfer errors on $\zeta_Lu_L^\sharp$ and on $u_L^\sharp$, followed by the bounded multiplication $\zeta_L$. The leading $\epsilon^{-1}D_\theta$ commutes with this radial cutoff. Since $[K,\zeta_L]u_L^\sharp=j_L$, (20) becomes

$$
[\mathcal P_\epsilon,C_{h,L}]U_{4,h}u_L^\sharp
=U_{4,h}j_L+O_{L^2}(h^{1/12}).
\tag{22}
$$

Conjugate this identity by the leading physical graph map. One may use its microlocal inverse, or its adjoint and the accepted $J_h^*J_h-I=O(h^2)$ correction. The latter contributes only $O(\epsilon^2)$ in original-energy units on the fixed phase neighborhood. Multiplication by $\zeta_L$ remains bounded in the required physical semiclassical graph: its differentiated factors have size $h/(\epsilon L)=\epsilon^2/L$. Thus the physical operator built from the transported cutoff has the same complete current comparison (22), up to the already controlled $O(\epsilon^2)$ and cutoff errors.

There is also a useful direct collar estimate. For a fixed-ratio collar profile $\kappa_Lu$, the quadratic normal radial commutator obeys

$$
\|[K,\zeta_L]R_h(\kappa_Lu)\|
\le C\left[L^{-1}\|D_yR_h(\kappa_Lu)\|
+L^{-2}\|R_h(\kappa_Lu)\|\right]
\le C\epsilon^2L^{17/2}.
\tag{23}
$$

At $L=h^{-1/30}$ this is $O(h^{23/60})$. The derivative estimate (14) is essential here. Formula (22), rather than (23) alone, supplies the complete transformed physical current, including the smooth higher-weight terms.

## Selection and scope

All norm and graph comparisons remain valid after applying the same actual denominator-cleared $A_h$ to both transfers. Its exact commutation with $P_h$ and its uniform boundedness on the fixed compact phase neighborhood are the ones used in the growing-transfer proof. The unitary flow stays in such a neighborhood, so the finite graph tail argument is unchanged. For a selected quotient, the source-row formulation (5) avoids assigning an unproved local radial differential realization to the quotient.

This proves the differentiated entry comparison needed to glue the accepted forced profile to a construction in the exact periodic chart. It retains the matrix micromotion before imposing fast-independent boundary data. It does not establish the outer stationary realization, the subsequent longitudinal residual, a physical transmission coefficient, or a real-axis radiation width.
