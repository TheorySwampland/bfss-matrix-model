# Projected Majorana completion

The complementary Majorana commutator has an exact positive Duhamel completion. Its projected sum rule contains a scalar Hessian-square contact, a momentum–fermion stress, and a Yukawa double commutator. Comparing this expression with the ordinary horizontal current retains the signed \(H-H^2\) contact and its accompanying angular and potential terms.

The resulting sufficient input is precise: an upper bound on the actual expectation of the coupled projected Clifford stress. A small scalar contact does not imply this bound. The completion uses the full supercharge norm \(Q_\alpha^2=H_0\), and does not replace a momentum stress by a coefficient trace.

The [entry](../ENTRY.md) was reread in full. This uses [full-inertia fermionic current](full-inertia-fermionic-current.md), [regular branch horizontal contact](regular-branch-horizontal-contact.md), and [gauge current and supercharge bridge](gauge-current-supercharge-bridge.md). All operator identities first hold on the physical compact smooth core; the displayed actual-Gibbs formulas apply when their indicated moments are finite. Smooth fixed-width Gaussian probe fields have the required finite-rank, positive-mass moment justification. The AI forum is closed and no partner unit is used.

## Projected Hamiltonian commutator

Let \(B\) be a smooth invariant gradient field, \(H=DB\), and \(0\le H\le\Lambda I\). Write

\[
A=A_X,\qquad A_B=HA,\qquad \mathcal I=A^*A,
\qquad P_a=A(\mathcal I+a)^{-1}A^*,\qquad Q_a=I-P_a,
\tag{1}
\]

where \(a>0\). Here \(Q_a\) is a configuration-space filter, while \(Q_\alpha\) below is the physical supercharge. Define

\[
\widetilde J_a=(\mathcal I+a)^{-1}A_B^*
=(\mathcal I+a)^{-1}A^*H,
\qquad \|\widetilde J_a\|\le\frac{\Lambda}{2\sqrt a}.
\tag{2}
\]

For \(\sigma_{\alpha,Ic}=\Gamma^I_{\alpha\beta}\psi_\beta^c\), put

\[
\zeta_\alpha=B\cdot\sigma_\alpha,\qquad
\mathcal L_{\alpha,\mu}=-\frac i2[\sigma_{\alpha,\mu},\zeta_\alpha],
\qquad
\mathscr K_{\alpha,a}=\frac i{16}\sum_c
\{(\widetilde J_a\sigma_\alpha)_c,G_c^{\rm F}\}.
\tag{3}
\]

This cubic differs from the one with \(J_a=(\mathcal I+a)^{-1}A^*\): the Hessian is inserted in (2). The full-inertia cubic estimate gives

\[
\|\mathscr K_{\alpha,a}\|
\le\frac9{4\sqrt2}\frac{\Lambda\sqrt{N(N^2-1)}}{\sqrt a}.
\tag{4}
\]

Splitting \(H\sigma_\alpha=A\widetilde J_a\sigma_\alpha+Q_aH\sigma_\alpha\), and applying the exact Hermitian total-Gauss reduction to the first term, proves

\[
\boxed{
[H_s,\zeta_\alpha]= -\frac8N\mathscr K_{\alpha,a}+\mathscr R_{\alpha,a},
\qquad
\mathscr R_{\alpha,a}= -\frac i{2N}\sum_\mu\{P_\mu,(Q_aH\sigma_\alpha)_\mu\}+[\mathcal F,\zeta_\alpha].
}
\tag{5}
\]

The Yukawa commutator is added with the displayed plus sign. Both \(\mathscr R\) and \(\mathscr K\) are anti-Hermitian and odd. Every derivative of the filter and Hessian is retained inside the anticommutator. This is a global smooth-field identity and needs no frozen-orbit premise.

## Projected double commutator

For the actual physical Gibbs density define the positive Duhamel inner product

\[
(U,V)_\beta=\frac1\beta\int_0^\beta
\operatorname{Tr}\bigl(\rho\,e^{tH_s}U^*e^{-tH_s}V\bigr)\,dt,
\qquad \|U\|_\beta^2=(U,U)_\beta.
\tag{6}
\]

Ordinary KMS gives, for \(A_\alpha=[H_s,\zeta_\alpha]\),

\[
\beta(A_\alpha,\mathscr R_{\alpha,a})_\beta
=\langle[\zeta_\alpha,\mathscr R_{\alpha,a}]\rangle.
\tag{7}
\]

The ordinary double commutator is not a scalar Dirichlet contact. From (5), the CAR, and \(\nabla\zeta_\alpha=H\sigma_\alpha\), its spin average is exactly

\[
\boxed{
\begin{aligned}
\mathscr F_a
&:=\frac N{16}\sum_\alpha[\zeta_\alpha,\mathscr R_{\alpha,a}]\\
&=\frac12\operatorname{Tr}(Q_aH^2)
-\frac1{16}\sum_{\alpha,\mu}\{P_\mu,(Q_aH\mathcal L_\alpha)_\mu\}
+\frac N{16}\sum_\alpha[\zeta_\alpha,[\mathcal F,\zeta_\alpha]].
\end{aligned}
}
\tag{8}
\]

To check the derivative term without commuting Clifford factors, use

\[
[\zeta,\{P_\mu,\eta_\mu\}]
=\{[\zeta,P_\mu],\eta_\mu\}+\{P_\mu,[\zeta,\eta_\mu]\},
\quad \eta_\mu=(Q_aH\sigma)_\mu.
\]

The first term gives \(\operatorname{Tr}(Q_aH^2)/(2N)\) after multiplication by \(-i/(2N)\). The second uses \([\zeta,\eta_\mu]=-2i(Q_aH\mathcal L)_\mu\). The last term of (8) is a genuine quadratic Clifford operator. It need not have either sign.

## Exact positive completion

Put

\[
\xi_a^2=\frac1{16N}\sum_\alpha\|\mathscr R_{\alpha,a}\|_\beta^2,
\qquad
\kappa_a^2=\frac1{16N^3}\sum_\alpha\|\mathscr K_{\alpha,a}\|_\beta^2
\le\frac{81\Lambda^2}{32a}.
\tag{9}
\]

Since \(\mathscr R=A+8\mathscr K/N\), equation (7) proves

\[
\beta\xi_a^2
=\frac{\langle\mathscr F_a\rangle}{N^2}
+\frac{8\beta}{16N^2}\sum_\alpha
\operatorname{Re}(\mathscr K_{\alpha,a},\mathscr R_{\alpha,a})_\beta.
\tag{10}
\]

Completing the square in this actual thermal Hilbert space gives

\[
\boxed{
\frac{\langle\mathscr F_a\rangle}{N^2}+16\beta\kappa_a^2
=\frac\beta{16N}\sum_\alpha
\left\|\mathscr R_{\alpha,a}-\frac4N\mathscr K_{\alpha,a}\right\|_\beta^2
\ge0.
}
\tag{11}
\]

This is a positive completion with the ordinary physical Gibbs state. It contains no conditional fast-state or occupation assumption. In particular, it only gives a lower bound for the projected sum rule unless an upper bound for its signed stress is also supplied.

## Signed comparison with the horizontal current

The ordinary complementary current from the full-inertia decomposition is

\[
\mathscr J_h=\frac12\operatorname{Tr}(Q_aH)
-\frac1{16}\sum_{\alpha,\mu}\{P_\mu,(Q_a\mathcal L_\alpha)_\mu\}
+J_{L,B}.
\tag{12}
\]

Subtracting (8) gives the exact completion defect

\[
\boxed{
\begin{aligned}
\Delta_a:=\mathscr J_h-\mathscr F_a
={}&\frac12\operatorname{Tr}[Q_a(H-H^2)]\\
&-\frac1{16}\sum_{\alpha,\mu}
\{P_\mu,(Q_a(I-H)\mathcal L_\alpha)_\mu\}\\
&+J_{L,B}-\frac N{16}\sum_\alpha
[\zeta_\alpha,[\mathcal F,\zeta_\alpha]].
\end{aligned}
}
\tag{13}
\]

Thus the signed \(H-H^2\) trace belongs with an angular term and a potential difference. It is not replaced by its positive part. In particular (11) equivalently represents \(\langle\mathscr J_h\rangle/N^2\) as its positive square, minus \(16\beta\kappa_a^2\), plus \(\langle\Delta_a\rangle/N^2\). Controlling the first scalar term in (13) does not control either of its other two terms.

The bridge to balanced transport is exact as well. If \(C_{B,\alpha}=\sqrt N\zeta_\alpha\), then

\[
i\sqrt N[H_s,\zeta_\alpha]
=Q_{{\rm s},\alpha}-L_\alpha
=\{Q_\alpha,J_{B,\alpha}\}.
\tag{14}
\]

The cubic in (5) therefore enters this bridge with its own supercharge insertions. An ordinary expectation bound for the earlier gauge current is not substituted for those inserted quantities.

## Complete equal-time square

An exact square also identifies the equal-time positive form associated with \(\xi_a\). For a real matrix field \(M\), use the fully symmetric first-order operator

\[
K_{M,\alpha}=\frac1{2\sqrt N}\sum_{A,B}
\sigma_{\alpha,A}\{M_{AB},p_B\}.
\]

Then, with \(M=HQ_a\),

\[
\mathscr D_{\alpha,a}:=i\sqrt N\mathscr R_{\alpha,a}
=K_{HQ_a,\alpha}-dL_{X,\alpha}[B],
\qquad
\xi_a^2=\frac1{16N^2}\sum_\alpha\|\mathscr D_{\alpha,a}\|_\beta^2.
\tag{15}
\]

The square is, using the notation \(\mathcal Y_Z(M)\) of [balanced supercharge split](balanced-supercharge-split.md),

\[
\boxed{
\begin{aligned}
\frac1{16}\sum_\alpha\mathscr D_{\alpha,a}^2
={}&\frac1{2N}p^{\mathsf T}Q_aH^2Q_ap+w_M+\mathcal A_M\\
&+\frac N2\|\ell_XB\|^2
-\mathcal Y_B(Q_aH)-\mathcal Y_X(HQ_aH)
\ge0.
\end{aligned}
}
\tag{16}
\]

All connection terms in this formula are explicit. For the row vector fields \(V_A=M_{AB}\partial_B\), put \(d_A=\operatorname{div}V_A\). Then

\[
w_M=-\frac1{4N}\sum_A V_A(d_A)-\frac1{8N}\sum_A d_A^2,
\qquad
\mathcal A_M=-\frac i{4N}\sum_{A,B}\mathfrak C_{AB}\pi_{[V_A,V_B]},
\tag{17}
\]

where \(\mathfrak C_{AB}=16^{-1}\sum_\alpha[\sigma_{\alpha,A},\sigma_{\alpha,B}]\) and \(\pi_V=-i(V\cdot\nabla+\operatorname{div}V/2)\). The spin-averaged kinetic–potential cross term in (16) is obtained by differentiating \(dL_X[B]\) along the rows of \(M\): its derivative is \(dL_B+dL_XH\). No derivative of \(M\) survives that cross term, because the spin trace of \(\{\sigma_A,dL_X[B]\}\) is zero; its derivatives remain in (17).

The signed defect can also be kept directly inside this positive square:

\[
Q_aH^2Q_a=Q_aHQ_a-Q_a(H-H^2)Q_a,
\qquad
HQ_aH=Q_aH-Q_a(H-H^2)+[H,Q_a]H.
\tag{18}
\]

These are matrix identities, with no assumption that \(H\) commutes with the filter. Although \(0\le H\le\Lambda I\) implies the coefficient-trace bound
\(\operatorname{Tr}(Q_a^2H^2)\le\Lambda\operatorname{Tr}(Q_aH)\), that fact does not bound the actual momentum stress \(p^{\mathsf T}Q_aH^2Q_ap\). Equation (16) retains the stress, both signed Yukawa terms, and the first-order Clifford curvature together.

## Sufficient actual Gibbs input

Define the non-scalar projected Clifford stress

\[
\mathscr S_a=-\frac1{16}\sum_{\alpha,\mu}
\{P_\mu,(Q_aH\mathcal L_\alpha)_\mu\}
+\frac N{16}\sum_\alpha[\zeta_\alpha,[\mathcal F,\zeta_\alpha]],
\qquad
h_a=\frac{\langle\operatorname{Tr}(Q_aH)\rangle}{N^2}.
\tag{19}
\]

A concrete additional sufficient estimate is the following one-sided bound in the original Gibbs state:

\[
\boxed{
\frac{\langle\mathscr S_a\rangle}{N^2}
\le C h_a+\delta_a(\beta,s),
\qquad \delta_a\ge0,
}
\tag{20}
\]

with a rank-independent constant and the decay specified below. This is a bound on the coupled momentum–fermion and Yukawa stress, not on either absolute term separately. It is not established by the scalar contact theorem.

Since \(\operatorname{Tr}(Q_aH^2)\le\Lambda\operatorname{Tr}(Q_aH)\), equations (8)–(10) and Young's inequality \(8\kappa_a\xi_a\le\xi_a^2/2+32\kappa_a^2\) give the proved implication

\[
\boxed{
\xi_a^2
\le\frac{\Lambda+2C}{\beta}h_a
+\frac2\beta\delta_a
+\frac{162\Lambda^2}{a}.
}
\tag{21}
\]

For the complete normalized ordinary current

\[
k_N(B)=\frac1{16N^2}\sum_\alpha
\langle i[Q_\alpha,C_{B,\alpha}]\rangle,
\qquad u_{0,N}=\frac{\langle H_0\rangle}{N^2},
\]

ordinary KMS, (5), and \(\|Q_\alpha\|_\beta\le N\sqrt{u_{0,N}}\) prove

\[
\boxed{
|k_N(B)|\le\beta\sqrt{u_{0,N}}\,(\xi_a+8\kappa_a)
\le\beta\sqrt{u_{0,N}}\left(\xi_a+\frac{9\sqrt2\Lambda}{\sqrt a}\right).
}
\tag{22}
\]

Thus, on a compact positive temperature interval, a sufficient remainder condition is

\[
\int_0^{s_0}\frac{\sqrt{\log(e/s)}}s
\left(\sqrt{h_{a(s)}}+\sqrt{\delta_{a(s)}}+a(s)^{-1/2}\right)ds<\infty,
\tag{23}
\]

uniformly in rank. Any uniform positive-power envelopes for \(h_{a(s)}\) and \(\delta_{a(s)}\), with fixed logarithmic powers, satisfy their respective terms. Taking \(a(s)=s^{-2\alpha}\), \(\alpha>0\), handles the last term. The geometric work addresses \(h_a\), conditionally across transitions; (20) isolates the additional actual thermal input required for the full current. Neither (20) nor its mass-integrable decay is proved here.

## Low-frequency refinement

Smallness of the entire \(\xi_a\) is sufficient, but it is stronger than needed. Let \(\mathcal L_s U=[H_s,U]\) be the self-adjoint Liouvillian on the physical Duhamel Hilbert space (6). At positive mass its spectral representation multiplies an energy matrix element by the real energy difference; the positive Duhamel weights give the corresponding self-adjoint realization. For a fixed \(\omega>0\), let \(\Pi_\omega=\mathbf1_{[-\omega,\omega]}(\mathcal L_s)\), and define

\[
\xi_{a,\le\omega}^2=\frac1{16N}\sum_\alpha
\|\Pi_\omega\mathscr R_{\alpha,a}\|_\beta^2.
\tag{24}
\]

This projection acts on operators and leaves the Gibbs state unchanged. The exact regulated supercharge relation and its positive norm consequence are

\[
[H_s,Q_\alpha]=isC_{X,\alpha},\qquad C_{X,\alpha}^2=W,
\qquad
\frac{\|(I-\Pi_\omega)Q_\alpha\|_\beta}{N}
\le\frac{s}{\omega}\frac{\|C_{X,\alpha}\|_\beta}{N}
\le\frac{s\sqrt w}{\omega},
\quad w=\frac{\langle W\rangle}{N^2}.
\tag{25}
\]

Orthogonality of the two frequency ranges in the Duhamel pairing improves (22) to

\[
\boxed{
|k_N(B)|\le\beta\sqrt{u_{0,N}}\,(\xi_{a,\le\omega}+8\kappa_a)
+\frac{\beta s\sqrt w}{\omega}\xi_a.
}
\tag{26}
\]

For the fixed-width Gaussian probe used in the contact-transfer construction, the [equivariant Majorana estimate](equivariant-majorana-current.md) and (4) already give the coarse bound \(\xi_a\le C\Lambda[1+\sqrt{t_N}+\sqrt{v_N}+a^{-1/2}]\). For \(a(s)\to\infty\), the established actual moments therefore imply

\[
\boxed{
\frac1s\frac{\beta s\sqrt w}{\omega}\xi_a
\le\frac{C_I\Lambda}{\omega}\,s^{-3/4}\log(e/s)^{3/4}.
}
\tag{27}
\]

The right side is mass integrable for fixed \(\omega>0\), uniformly in rank. Thus only the fixed low-frequency remainder in (24) needs a new contact-and-decay budget for this route; the high-frequency contribution is already controlled. A bound such as (21) with \(\xi_a\) replaced by \(\xi_{a,\le\omega}\) would suffice, but has not been proved. The local differential expression (8) must not be used as a formula for a frequency-projected contact without an additional argument.
