# Singleton lift through a joint charge inverse

The thirty-third-batch [moving-background extension](binary-joint-background.md) supplies a selected joint inverse on a fixed noncommuting tube, its complete-space realization, and an exponential physical slow-cutoff bound. The full moving-band output retains an additional normal-connection adjoint and the unresolved physical remainder. The constant-reference calculation below remains useful for its exact derivative-source contraction.

## Result

The reconstructed child-momentum source admits a nonlocal correction that keeps the complete selected child charge in its denominator. For the split $1+(N-1)$, at a scalar reference separation $d$, this correction satisfies the exact response formula

$$
\boxed{
\|\eta_v\|^2
=\frac1{2d^3}\sum_{r\ne e,a}
 \left\langle p_r^a u,(2d+s_v^2)^{-1}p_r^a u\right\rangle
\le\frac{K_\perp[u]}{2d^4}.
}
\tag{1}
$$

Here $s_v$ is the complete selected child charge on the unreduced child space, and $K_\perp=\frac12\sum_{r\ne e,a}\|p_r^a u\|^2$. In particular its Gauss term is retained on intermediate vectors. A compact natural-radius child state with $K_\perp=O(N^{7/3})$ gives $\|\eta_v\|^2=O(N^{-1})$ at $d\asymp N^{5/6}$. The corresponding reconstructed charge source has squared norm $K_\perp/d^3=O(N^{-1/6})$; that source is canceled exactly by the joint reference charge acting on $\eta_v$.

This is a controlled correction to an actual term in the physical charge. It is not a bound on the complete corrected charge output: noncommuting fast-background variation, the quadratic normal multiplier, orbit spin, slow differentiation, and localization still contribute the explicit residual below. An exact charge-Schur identity identifies how a joint cancellation could occur without estimating child kinetic and potential energies separately. Its application with a rank-uniform physical remainder is not completed.

This thirty-second-batch continuation reread [ENTRY.md](../ENTRY.md) in full. The singleton-charge-cancellation helper supplied the abstract Schur factorization and the primary-source comparison. The reconstructed-source contraction and its gauge qualification are developed here. This is new work, pending independent review; it proves neither a full singleton lift at energy $O(N^{-1})$ nor an exact spectral atom.

## Selected scalar reference

Use real Hermitian brackets, trace-orthonormal color generators, and $\{\theta_A,\theta_B\}=\delta_{AB}$. Choose a unit real spinor $v$ with

$$
v^{\mathsf T}\Gamma^e v=0.
\tag{2}
$$

Such a choice exists: for any $a\ne e$, take $\Gamma^a v=v$. Anticommutation then gives (2). No claim that all nine bilinears vanish is needed.

At a scalar binary reference, the selected fast charge has the complete-space form from [Nonlinear selected binary oscillator](binary-selected-oscillator.md#exact-nonlinear-square),

$$
E_v=\alpha\cdot p_z+d\,\beta\cdot z,
\qquad
\{\alpha_i,\alpha_j\}=\{\beta_i,\beta_j\}=\delta_{ij},
\quad \{\alpha_i,\beta_j\}=0,
\qquad
E_v^2=H_f=d(\mathcal N_B+\mathcal N_F).
\tag{3}
$$

The kinetic/potential mixed Gram is zero because its spin contractions reduce to (2) or to the expectation of a real skew three-gamma product. The color complex structure supplies an orthogonal rotation and changes no Gram. Thus (3) holds on the entire fast Hilbert space, including gauge-entangled intermediate states. It is not obtained by incorrectly discarding a fast Gauss term for an arbitrary selected spinor. In particular, selecting a $\Gamma^e$ eigenvector would not justify (3).

Let $P_0$ be the fast vacuum projection, tensored with the identity on the complete slow Clifford module, and $Q_0=1-P_0$. Let $s_v$ be the canonical selected child charge before restricting to child singlets. With the graded tensor convention, its odd Clifford generators anticommute with the fast ones. At this constant scalar reference,

$$
\{E_v,s_v\}=0,
\qquad
D_{0,v}=E_v+s_v,
\qquad
D_{0,v}^2=H_f+s_v^2.
\tag{4}
$$

Both charges have their usual self-adjoint polynomial Dirac realizations; the tensor anticommutation gives the closed product realization in (4). Equivalently one may decompose the fast oscillator into its finite-dimensional energy eigenspaces and apply the spectral theorem for $s_v$ on each one. On $Q_0$ this gives the bounded inverse

$$
\boxed{
B_v^{-1}:=(D_{0,v}|_{Q_0})^{-1}
=(E_v+s_v)(H_f+s_v^2)^{-1}Q_0,
\qquad \|B_v^{-1}\|\le d^{-1/2}.
}
\tag{5}
$$

A free relative-center charge can also be included in $s_v$; its square adds the center kinetic energy. For (1) only the child charge is included, so the displayed inverse acts in the child variables with $d$ a fixed parameter.

The denominator must remain $s_v^2$ in this statement. The accepted [charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex), in its massless-square proof, gives before imposing the child Gauss law

$$
s_v^2=H_{\rm child}+\sum_j(v^{\mathsf T}\Gamma^jv)G(u_j),
\tag{6}
$$

where $G(w)=p\cdot\operatorname{ad}(w)u+\frac i2\theta_s^{\mathsf T}\operatorname{ad}(w)\theta_s$ uses that proof's convention. Equation (6) reduces to $H_{\rm child}$ on child singlets. The reconstructed source couples child adjoint indices to fast indices and generally leaves that separate singlet sector. Consequently replacing $s_v^2$ by $H_{\rm child}$ in (1), (4), or (5) would change the proposed inverse. The positivity used in (5) is the unconditional positivity of the selected square.

## Reconstructed derivative correction

The exact binary charge contains

$$
R_{\partial,v}
=-\theta_f(\Gamma^e v)\cdot K_e^{-1}
       \sum_{r\ne e}[z_r,p_{b_r}].
\tag{7}
$$

This is the slow-derivative term in the accepted [slice formula](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), equation `fast:R-coordinate`, at coupling one. The separate $z p_z$ remainder vanishes for a binary split because $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$. Its absence does not remove the orbit-spin or density terms.

For the following exact coefficient calculation evaluate $K_e=dJ_{\rm col}$ at the scalar reference and keep only the large-child momentum in (7). This retains the entire child wavefunction and Clifford state; it does not freeze its derivatives. Write

$$
r_v=R_{\partial,v}P_0u,
\qquad \eta_v=-B_v^{-1}r_v.
\tag{8}
$$

Assume first that the indicated child derivatives are square integrable. The scalar Gaussian has covariance $(2d)^{-1}I$. In the fermionic vacuum the contraction of two copies of $\theta_f(\Gamma^e v)$ has real part $\frac12I$. Its imaginary part is proportional to $v^{\mathsf T}\Gamma^e v$ and hence vanishes. For trace-orthonormal child colors $t_a,t_b$, the singleton cross representation obeys

$$
\operatorname{Tr}_{\mathbb R}(T_{t_a}^*T_{t_b})
=2\operatorname{Tr}_{\mathbb C^{N-1}}(t_at_b)=2\delta_{ab}.
\tag{9}
$$

Combining the two covariances, (9), and the two factors $d^{-1}$ in (7) gives

$$
\boxed{
\|r_v\|^2=\frac1{2d^3}\sum_{r\ne e,a}\|p_r^a u\|^2
=\frac{K_\perp[u]}{d^3}.
}
\tag{10}
$$

There is one created fast boson and one created fast fermion. Therefore $r_v$ lies exactly in the $H_f=2d$ sector. The same contraction with an arbitrary bounded slow operator inserted between the two momentum vectors remains diagonal in $(r,a)$. Applying it with $(2d+s_v^2)^{-1}$ proves (1), since

$$
\|\eta_v\|^2
=\langle r_v,(H_f+s_v^2)^{-1}r_v\rangle.
\tag{11}
$$

This correction is nonlocal in child coordinates. It retains the slow curvature and fermionic contributions inside $s_v^2$, and it cancels the displayed source exactly:

$$
D_{0,v}\eta_v=-r_v.
\tag{12}
$$

For a child zero mode $\Omega$, $s_v\Omega=0$. For an actual compact cutoff $u=\zeta\Omega$, the product rule instead gives $s_vu=[s_v,\zeta]\Omega$. The latter term is retained; no cutoff child vector is declared to be an exact zero mode.

The existing [compact child estimate](core-trial.md#internal-zero-state-cutoff-for-a-proper-block) gives $K[u]+V[u]\le q[u]+CN^{7/3}$ on its natural-radius support. If its additional probability condition yields $q[u]=O(N^{-1})$, (1) gives the stated $O(N^{-1})$ correction norm squared at $d\asymp N^{5/6}$. This concerns the norm of a correction, not its final physical energy.

## Exact residual with the physical charge

The preceding inverse can be used as an algebraic preconditioner for the actual selected charge. On the physical binary chart write, exactly,

$$
\mathcal Q_v=D_{0,v}+R_v.
\tag{13}
$$

Here the remainder includes every term not present in the constant scalar product reference: noncommuting background dependence of the fast charge, variation of the center, the reconstructed derivative, the quadratic normal multiplier, orbit spin, and the density term. They are not independently set to zero. For a regular compact slow coefficient $u$, put

$$
r_v^{\rm all}=Q_0R_vP_0u,
\qquad
\eta_v^{\rm all}=-B_v^{-1}r_v^{\rm all}.
\tag{14}
$$

Whenever these expressions lie in the required graph domains, direct substitution gives

$$
\boxed{
\mathcal Q_v(P_0u+\eta_v^{\rm all})
=P_0s_vu+P_0R_vP_0u+R_v\eta_v^{\rm all}.
}
\tag{15}
$$

The separate bound (1) applies to the contribution of (7), not automatically to (14). In particular it supplies no estimate for the noncommuting-background part of $r_v^{\rm all}$ or for $R_v\eta_v^{\rm all}$.

The inverse in (14) need not preserve compact support. If a smooth gauge-invariant cutoff $\rho$ supported within the actual chart equals one on the initial source and coefficient supports, the compactly localized candidate has the exact additional term

$$
\mathcal Q_v(P_0u+\rho\eta_v^{\rm all})
=P_0s_vu+P_0R_vP_0u
 +\rho R_v\eta_v^{\rm all}
 +[\mathcal Q_v,\rho]\eta_v^{\rm all}.
\tag{16}
$$

The physical commutator in (16) contains the reconstructed orbit metric of the cutoff. This note proves no sufficient bound on that term or on the other residuals. The formula specifies the actual remaining task rather than discarding it after the first cancellation.

There is a useful exact reason to retain a moving fast charge with the slow charge. If $E_v(b)$ is its selected odd fast operator and $s_v=\sum_h a_hp_h+V_s$ has odd slow coefficients, then on the common core

$$
\{E_v(b),s_v\}=-i\sum_h a_h\partial_hE_v(b).
\tag{17}
$$

The raw slow momenta and slow curvature cancel from this anticommutator. Estimating (17) and the reconstructed remainder together is a possible route to a joint inverse on the full background tube. Equation (17) alone is not a gap theorem for that inverse.

## Charge-Schur cancellation

The mechanism sought in (15) has an exact algebraic form. Let $qP=0$, $q^2=H_0\ge g(1-P)$, and consider a common-core expansion $\mathcal Q(t)=q+tR+O(t^2)$. The second-order Hamiltonian Schur coefficient is

$$
\begin{aligned}
&PR^2P-P\{q,R\}(H_0|_{1-P})^{-1}\{q,R\}P\\
&\hspace{2cm}=PR^2P-PR(1-P)RP=(PRP)^2.
\end{aligned}
\tag{18}
$$

The identity uses $q(H_0|_{1-P})^{-1}q=1-P$. A second-order term in the charge adds $P\{q,R_2\}P=0$. Thus, if the complete compressed first charge is a child charge, the complete second-order energy coefficient vanishes on its actual ground state. All differential, curvature, and Clifford contributions in $R$ must be retained for this conclusion. Equation (18) does not identify a partial static calculation with the full coefficient, and the interpolation parameter $t$ is not automatically the physical separation parameter.

For an exact block charge, suppose additionally that its compressed normal charge $D$ has a self-adjoint invertible realization and that the following products and forms have the stated closed realizations. Write

$$
\mathcal Q=\begin{pmatrix}A&B^*\\B&D\end{pmatrix},
\qquad C=D^{-1}B,\qquad S=A-B^*D^{-1}B.
\tag{19}
$$

The charge graph $(u,-Cu)$ has energy $\|Su\|^2$. Minimizing over the full normal component gives the zero-energy Hamiltonian Schur form

$$
\boxed{F_{\mathcal Q^2}(0)=S^*(I+C^*C)^{-1}S.}
\tag{20}
$$

Indeed write the normal component as $-Cu+z$ and set $w=Dz$. The charge norm becomes $\|Su+C^*w\|^2+\|w\|^2$, whose minimum is (20). The known actual complement gap for $\mathcal Q^2$ does not itself establish the premise that $D$ is invertible: $D^2=(1-P)\mathcal Q^2(1-P)-BB^*$.

These are selected-charge identities. A correction common to all sixteen charges would need a separate compatibility proof. A physical singlet vector with one selected charge output bounded by $O(N^{-1/2})$ would already have energy $O(N^{-1})$; the unresolved issue here is obtaining that output bound for the full corrected vector.

## Comparison and remaining estimate

Taylor and Van Raamsdonk's one-loop calculation includes arbitrary non-Abelian bosonic and fermionic backgrounds. Their §2.3 finds cancellation of bosonic terms below $d^{-7}$ without equations of motion; fermionic terms begin at $d^{-3}$ and disappear below $d^{-7}$ only after the equations of motion and four-fermion contributions are included. Their displayed leading term is proportional to $\operatorname{Tr}(\bar L\!\not\!D L)$. This is a useful guide to the required joint cancellation, but a classical equation of motion cannot simply be replaced by a charge equation for a quantum wavefunction. Operator ordering, the corrected norm, and a uniform remainder still require proof. [Taylor--Van Raamsdonk, hep-th/9812239v3, §2.3, equations (15)--(18)](https://arxiv.org/pdf/hep-th/9812239v3).

The cross-color trace of a quadratic child coefficient has weights $m,n,N$ on the two children and relative center, as in the exact velocity Gram. Hence its singleton child weight is one. This algebraic match helps locate the problematic $d^{-3}$ contribution, but it does not prove that the physical charge $S$ in (19) factors through the actual child charges.

The most precise remaining target is an estimate for the complete retained selected charge or for the complete right side of (16), not separate control of $K/d^3$ and $V/d^3$. At $d\asymp N^{5/6}$ the known static Schur scale $N^2(N-1)/d^5=O(N^{-7/6})$ is favorable. The derivative correction (1) is also small in norm. The rank-uniform bound for their combined physical output, with background variation and localization included, remains open.
