# Pauli polar selection

This canonical note preserves the complete [frozen derivation](../msg/polar-interaction-cost19.md), including all twenty-two numbered displays and the auxiliary bosonic scope qualification. The [canonical review](pauli-polar-selection-review.md#provenance) records the source hashes and review coverage.

Lacia read the full [entry](../ENTRY.md) and [prescribed problem](../input/problem.md), the canonical [nonlocal polar map](nonlocal-singlet-projection.md), and the complete [extensive image and kernel theorem](polar-image.md). The [oscillator trial](gibbs-trial.md#exact-projection) already records the vanishing of Yukawa expectation under bosonic parity, while [correlated amplification](correlated-color-amplification.md#extensive-gibbs-yukawa-expectation) supplies the actual bosonic heat and Gibbs Yukawa estimates used below. Those statements and the relevant journal entries were checked for overlap and are reused, not claimed anew.

For Pauli doubling, the initial support of the actual global polar map satisfies two discrete target gauge constraints. They force the compressed source Yukawa operators in the three Pauli copies to vanish. This yields an exact change of Gibbs reference and a strictly positive extensive lower bound on the source-selection relative entropy, including for the canonical cutoff at occupation at most \(L\). A corresponding interaction-commutator identity retains three orthogonal, uncancelled Yukawa contributions. These are estimates for the specified map, not for the previously excluded exact-marginal coupling.

The complete cost is still a sum: the transported target interaction may compensate for the selection cost. A short exact-shell diagnostic proves a positive combined cost on actual Gibbs-selected states with bosonic occupation proportional to \(M^2\). It does not rule out the canonical at-most-\(L\) cutoff, which retains adjacent-number coherence.

All twenty-two displayed identities, the auxiliary fermion completion, and their physical domain statements pass the single [focused independent review](pauli-polar-selection-review.md), including its actual-Gibbs coarse-projection addendum. Neither part supplies the missing estimate of the canonical combined cost.

## Discrete target gauge constraint

Fix \(m,\beta>0\), \(n\ge2\), \(M=2n\), and the normalized Pauli color basis \(s_0=I_2/\sqrt2\), \(s_i=\sigma_i/\sqrt2\). Write

\[
\mathscr K=(\mathcal H_n^s)^{\widehat\otimes4},
\qquad T=P_M^sW,
\qquad T=UG^{1/2},
\qquad G=T^*T,
\qquad A=U^*U.
\tag{1}
\]

Here \(W\) includes the mass-frequency auxiliary bosonic vacuum and initially the auxiliary exterior vacuum, exactly as in the canonical map. Let \(Q_\mu\) be the bosonic oscillator number in source copy \(\mu\), and let \(N_\mu^F\) be its full exterior number. Set

\[
R_\mu=(-1)^{Q_\mu+N_\mu^F},
\qquad
S_1=R_2R_3,\quad S_2=R_1R_3,\quad S_3=R_1R_2,
\qquad
\Pi=\frac{I+S_1+S_2+S_3}{4}.
\tag{2}
\]

These are bounded unitaries on the actual physical source spaces. The three \(S_i\) commute and form a group of order four with the identity; \(\Pi\) is its trivial-character projection.

The target element \(g_i=I_n\otimes i\sigma_i\) lies in \(SU(2n)\). Its adjoint action fixes tensor-color channels \(0,i\) and reverses the signs of channels \(j,k\ne i\) among \(1,2,3\). Simultaneous reversal of a copy's bosons and fermions is exactly \(R_\mu\). In the common exterior representation the auxiliary vacuum has phase \(+1\). Thus

\[
\mathcal U_M(g_i)W=WS_i,
\qquad TS_i=T,
\qquad S_iA=A,
\qquad \boxed{A\le\Pi.}
\tag{3}
\]

The central phase in \(i\sigma_i\) ensures membership in the special unitary group and does not change its adjoint action. This argument uses the actual subgroup \(I_n\otimes SU(2)\); it does not identify the independent four source gauge groups with a target subgroup.

Write \(B_n=T_n+V_n+\mathsf M_{n,m}\) for the source Hamiltonian with Yukawa omitted, and \(H_{n,m}=B_n+F_n\). The reversal \(R_\mu\) fixes \(B_n^\mu\) and reverses \(F_n^\mu\). The three Pauli Yukawa operators have distinct nontrivial characters under the \(S_i\), while copy zero has trivial character. Equation (3) gives

\[
\boxed{
AF_n^\mu A=0\quad(\mu=1,2,3),
\qquad
A\Bigl(\sum_{\mu=0}^3H_{n,m}^\mu\Bigr)A
=AKA,
\quad
K=H_{n,m}^{(0)}+\sum_{\mu=1}^3B_n^\mu.
}
\tag{4}
\]

The Hamiltonian equality is a form compression. It does not assert that \(A\) preserves the full quartic form domain. All identities hold on finite oscillator vectors, and in finite expectations whenever the separate energy terms are finite. The latter follows for states of finite source \(H_{n,m}\) energy at positive mass from the established linear Yukawa bound and a scalar square completion.

## Exact Gibbs reference replacement

Use the actual full-singlet partition functions and Gibbs states

\[
Z_H=\operatorname{Tr}_s e^{-\beta H_{n,m}},
\quad Z_B=\operatorname{Tr}_s e^{-\beta B_n},
\quad
\rho_H=Z_H^{-1}e^{-\beta H_{n,m}},
\quad
\gamma_B=Z_B^{-1}e^{-\beta B_n},
\quad
\rho=\rho_H^{\otimes4},
\quad
\tau=\rho_H\otimes\gamma_B^{\otimes3}.
\tag{5}
\]

The comparator \(\tau\) commutes with \(\Pi\). Its \(\Pi\)-weight is exactly \(1/4\). Indeed, the scalar bosonic Hamiltonian in \(B_n\) does not act on fermions, and the complete fermion supercharacter vanishes pointwise:

\[
\begin{aligned}
\operatorname{Tr}_s(e^{-\beta B_n}R)
&=\int_{SU(n)}
\operatorname{Tr}_{B}\!\left(
e^{-\beta B_n}(-1)^{Q_B}\mathcal U_B(g)\right)
\det(1-\operatorname{Ad}_g)^8\,dg=0,\\
R&=(-1)^{Q_B+N_F},
\qquad
\operatorname{Tr}(\tau\Pi)=\frac14,
\qquad
\tau_\Pi=4\Pi\tau\Pi.
\end{aligned}
\tag{6}
\]

Every adjoint action has eigenvalue one on a conjugate Cartan subalgebra, so its determinant factor is zero. The bosonic twisted trace is bounded in absolute value by its finite scalar heat trace, justifying the Haar interchange. This auxiliary identity is not a replacement of the prescribed ordinary thermal trace by a graded trace.

For every normalized density matrix \(\sigma=A\sigma A\) with finite entropy and energy, equation (4) and the exact logarithms in (5) imply

\[
\boxed{
D(\sigma\Vert\rho)
=D(\sigma\Vert\tau_\Pi)
+3(\log Z_H-\log Z_B)+\log4.
}
\tag{7}
\]

First, replacing \(\rho\) by \(\tau\) changes relative entropy by \(3(\log Z_H-\log Z_B)\), because the three omitted Yukawa expectations vanish exactly. Then \(\sigma\) is supported in \(\Pi\), \(\tau\) commutes with \(\Pi\), and normalization of \(\tau_\Pi\) contributes \(+\log4\). All relative entropies are ordinary state relative entropies.

The established bounds are

\[
\log Z_H\ge-\beta\varepsilon(m)n^2,
\qquad
\log Z_B\le8(n^2-1)\log2-\beta c_bn^2,
\qquad
\varepsilon(m)=96m^{2/5}\log(1/m),
\tag{8}
\]

for \(0<m\le e^{-1}\), \(\beta\ge s_0=c_b^{-1}\), with the same positive numerical \(c_b\) as in the cited bosonic heat theorem. Therefore

\[
\boxed{
D(\sigma\Vert\rho)
\ge3n^2\left[\beta(c_b-\varepsilon(m))-8\log2\right]+\log4.
}
\tag{9}
\]

In particular, if \(\varepsilon(m)\le c_b/4\) and \(\beta\ge32c_b^{-1}\log2\), then

\[
\boxed{
D(\sigma\Vert\rho)\ge\frac38\beta c_b M^2+\log4.
}
\tag{10}
\]

This applies to every canonical actual Gibbs selection
\(\sigma=B\rho B/\operatorname{Tr}(B\rho)\), \(B=A\mathbf1_{[0,L]}(Q_\Sigma)\), including large windows. It is not restricted to a single occupation shell.

The necessary discrete projection can nevertheless have a nonvanishing survival probability. For the actual interacting state set \(r=\operatorname{Tr}(\rho_HR)\in[-1,1]\). Independence of the four source copies gives

\[
\boxed{
\operatorname{Tr}(\rho\Pi)=\frac{1+3r^2}{4}\ge\frac14.
}
\tag{11}
\]

No commutation of \(R\) with \(\rho_H\) is assumed. The actual conditioned state \(\Pi\rho\Pi/\operatorname{Tr}(\rho\Pi)\) obeys (7), because that identity only requires support in \(\Pi\). Thus a constant coarse survival probability can coexist with an extensive reverse relative entropy. Equation (11) concerns \(\Pi\), not the finer support \(A\); it gives no lower bound on survival under \(A\).

## Auxiliary fermion completion

Allow the entire auxiliary exterior space \(\mathcal F_{\rm aux}\), of dimension \(d_{\rm aux}=2^{24}\), and retain its zero auxiliary source Hamiltonian. The source reference is \(\rho\otimes I_{\rm aux}/d_{\rm aux}\). The intertwining unitaries are now \(S_i\otimes V_i\), where \(V_i\) is the actual auxiliary exterior implementation of \(\operatorname{Ad}_{i\sigma_i}\). Equations (3)–(4) remain valid for the enlarged \(A\), with this enlarged trivial-character projection.

Both Gibbs comparators acquire the same auxiliary factor. Their logarithmic dimensions cancel in (7), and the comparator projection still has weight \(1/4\). The universal lower bounds (9)–(10) are unchanged. For the actual reference, the auxiliary nonidentity character itself vanishes:

\[
\frac1{d_{\rm aux}}\operatorname{Tr}_{\mathcal F_{\rm aux}}V_i
=\frac{\det(1+\operatorname{diag}(1,-1,-1))^8}{2^{24}}=0,
\qquad
\operatorname{Tr}\!\left[
(\rho\otimes I_{\rm aux}/d_{\rm aux})\Pi\right]=\frac14.
\tag{12}
\]

Thus this allowed completion removes the previously identified exterior-capacity obstruction without removing the present interaction disturbance. It still does not determine the full combined recovery cost.

## Interaction commutator

The discrete characters also give a direct identity for the commutator suggested in the main-line test. For a finite oscillator vector \(\psi=A\psi\), the three vectors \(F_n^\mu\psi\), \(\mu=1,2,3\), lie in mutually orthogonal nontrivial character sectors of the group in (2). The vector \(K\psi\) lies in its trivial sector. Since \(A\le\Pi\),

\[
\boxed{
\begin{aligned}
\left\|\left[A,\sum_{\mu=0}^3H_{n,m}^\mu\right]\psi\right\|^2
&=\|(\Pi-A)K\psi\|^2
+\sum_{\mu=1}^3\|F_n^\mu\psi\|^2,\\
\left[A,\sum_\mu H_{n,m}^\mu\right]
&=\left[A,\sum_\mu(V_n^\mu+F_n^\mu)\right]
\quad\text{on finite oscillator vectors}.
\end{aligned}
}
\tag{13}
\]

The second equality uses the exact quadratic-sum intertwining: \(A\) commutes with total source oscillator number. In the first equality, \([A,H_\Sigma]\psi=-(\Pi-A)K\psi-\sum_{\mu=1}^3F_n^\mu\psi\), and the four summands are orthogonal. Therefore these three Yukawa commutator terms cannot be cancelled algebraically by the quartic term or by one another. No numerical lower bound on their actual selected-state second moments is claimed.

There is also a precise raw-versus-polar distinction in the target Yukawa operator. The established complete local-singlet compression, specialized to the Pauli basis, gives \(W^*F_MW=F_n^0/2\), also with full auxiliary fermions. Every surviving auxiliary-boson expectation is zero; mixed source-boson/source-fermion/auxiliary-fermion terms vanish by \(\operatorname{Tr}(s_\mu[s_\mu,s_r])=0\), and the other mixed terms are killed by a singleton adjoint in a physical source copy. Let \(\mathcal R_F=(I-WW^*)F_MW\). On a common finite oscillator window, with all displayed matrices compressed to that window, gauge invariance of \(F_M\) gives

\[
\begin{aligned}
D_F:=T^*F_MT
&=\frac12GF_n^0+W^*P_M^s\mathcal R_F\\
&=\frac14\{G,F_n^0\}
+\frac12\left(
W^*P_M^s\mathcal R_F+\mathcal R_F^*P_M^sW\right).
\end{aligned}
\tag{14}
\]

The actual polar pullback is \(G^{-1/2}D_FG^{-1/2}\) on the positive support. Equation (14) does not yield a scalar renormalization of \(F_n^0\): the Gram factors need not commute with it, and the residual has no established sign or smallness. The physical cubic repair in the canonical note is consistent with this residual contributing. No fixed-degree refinement is used here to estimate it at extensive occupation.

## Complete cost and extensive shell

Retain the canonical notation

\[
\Delta\mathcal I
=U^*(V_M+F_M)U-\sum_{\mu=0}^3(V_n^\mu+F_n^\mu),
\qquad
\mathcal C(\sigma)=D(\sigma\Vert\rho)+\beta\operatorname{Tr}\sigma\Delta\mathcal I.
\tag{15}
\]

Combining (7) with this definition preserves the complete expression:

\[
\boxed{
\mathcal C(\sigma)
=D(\sigma\Vert\tau_\Pi)
+3(\log Z_H-\log Z_B)+\log4
+\beta\operatorname{Tr}\sigma\Delta\mathcal I.
}
\tag{16}
\]

The last term may be negative and extensive. Consequently (10) does not show that the physical polar map fails as a pressure recovery. It quantifies how much interaction compensation would be required and identifies why a small-survival-penalty argument is invalid.

The constraint permits operators odd in all three Pauli copies simultaneously, such as \(F_n^1F_n^2F_n^3\), whose combined discrete character is trivial. Thus it can retain collective source coherence even though each individual \(F_n^\mu\), \(\mu>0\), has zero compression. The target polar Yukawa pullback could use such collective source couplings; no quantitative formula or estimate for that possibility is asserted.

There is a bounded diagnostic of the complete cost at genuinely extensive bosonic occupation. For \(s\ge0\), put

\[
B_s=A\mathbf1_{\{2s\}}(Q_\Sigma),
\qquad
\sigma_s=\frac{B_s\rho B_s}{\operatorname{Tr}(B_s\rho)}.
\tag{17}
\]

The image theorem guarantees \(\operatorname{rank}B_s\ge h_n\), where \(\log h_n\ge\kappa n^2-O(n\log n)\), even in the source fermion-number sector \(4(n^2-1)\). Thus the denominator is positive. Choosing \(s=\lfloor cM^2/2\rfloor\), \(c>0\), gives actual Gibbs conditioning onto a growing physical subspace with bosonic occupation density tending to \(c\).

Its polar output has exact bosonic number \(2s\). Since \(F_M\) changes that number by one, its expectation is zero. The established scalar bosonic heat bound therefore controls the output's full variational free entropy. Inserting this into the exact canonical cost identity gives

\[
\boxed{
\frac{\mathcal C(\sigma_s)}{M^2}
\ge
\beta\left(c_b-\varepsilon(m)-\frac{27m}{8n^2}\right)
-8\left(1-\frac1{M^2}\right)\log2.
}
\tag{18}
\]

Here the auxiliary quadratic energy is exactly \(27m/2\), and \(M^2=4n^2\). For example, impose \(\varepsilon(m)+9m/8\le c_b/4\) and \(\beta\ge32c_b^{-1}\log2\); then the weaker bound \(\mathcal C(\sigma_s)\ge\beta c_bM^2/2\) follows uniformly in \(n,s\). The additional \(9m/8\) is a convenient rank-uniform allowance, larger than the exact \(27m/(8n^2)\) for \(n\ge2\).

This shell failure is consistent with the earlier oscillator-parity obstruction. It is recorded here because it evaluates the actual combined cost after the global polar map on a growing extensive, actual-Gibbs-selected source. It does not apply to \(\mathbf1_{[0,L]}(Q_\Sigma)\), which retains coherences between adjacent bosonic numbers. Those coherences are exactly where the compensating target Yukawa expectation can reside.

## Actual coarse thermal commutator

The preceding commutator identity has a quantitative actual-Gibbs version for the necessary coarse projection \(\Pi\), rather than for the finer support \(A\). On one copy write \(H=B+F\), \(R=(-1)^{Q_B+N_F}\), \(T_{\rm kin}=P^2/(2n)\), and take all expectations below in \(\rho_H\). With \(J_{Ia}=\partial_{x_I^a}F\), define

\[
\begin{aligned}
r&=\langle R\rangle,\qquad v=\langle F^2\rangle,\qquad
w=\langle F^2R\rangle,\\
[H,FR]&=[B,F]R+2F^2R,\qquad
[B,F]=-\frac{i}{n}\sum_{I,a}J_{Ia}P_I^a,\qquad
w=-\frac12\langle[B,F]R\rangle.
\end{aligned}
\tag{19}
\]

Here \(v,w\) are finite: the established pointwise bound \(F^2\le32n(n^2-1)R_{\rm rad}^2\), with \(R_{\rm rad}\) denoting the bosonic radius, reduces this to the actual finite Gibbs radius moment. The symbol \(R\) in (19) continues to denote parity, not that radius.

For completeness, the thermal commutator in (19) can be justified at each fixed rank without assuming a trace cyclicity rule for the unbounded operator \(FR\). Choose a smooth radial scalar cutoff \(\chi_L\), equal to one up to radius \(L\) and zero beyond radius \(2L\), and apply the eigenstate identity to the bounded physical operator \(\chi_LFR\). Its commutator is \(\chi_L[B,F]R+2\chi_LF^2R+[T_{\rm kin},\chi_L]FR\). The first two terms converge by Cauchy–Schwarz using finite kinetic and radius means. After moving a momentum past \(F\), the derivative error has coefficient \((\nabla\chi_L)F\), uniformly bounded at fixed rank and supported on the escaping shell. Its thermal expectation tends to zero by Cauchy–Schwarz, the finite kinetic mean, and the shell probability tending to zero. The remaining second-derivative and \((\nabla\chi_L)\cdot\nabla F\) coefficients are \(O_{n,m}(L^{-1})\). Smooth compact multiplication times parity preserves the fixed-rank operator domain; parity conjugates \(H\) to \(B-F\), which has the same domain by the linear relative bound on \(F\). Thus the bounded-cutoff eigenstate identity is valid before the limit. No rank-uniform cutoff rate or higher radial Gibbs moment is required.

The complete-current estimate in [physical supercharge transfer, equation (12)](physical-supercharge-transfer.md#thermal-sign) gives \(\sum_{I,a}J_{Ia}^2\le576n(n^2-1)I\). Since \(\sum_{I,a}(P_I^a)^2=2nT_{\rm kin}\) and parity preserves that square, (19) implies

\[
\boxed{
|w|
\le\frac1{2n}
\sqrt{\left\langle\sum_{I,a}J_{Ia}^2\right\rangle
\left\langle\sum_{I,a}(P_I^a)^2\right\rangle}
\le12\sqrt{2(n^2-1)\langle T_{\rm kin}\rangle}
=O_{m,\beta}(n^2).
}
\tag{20}
\]

The final order uses the established fixed-mass actual Gibbs kinetic bound. In the small-mass, low-temperature region of the inherited Yukawa theorem, \(v\ge\langle F\rangle^2\ge c_b^2n^4/4\).

Let \(\rho=\rho_H^{\otimes4}\), \(H_\Sigma=\sum_\mu H_{n,m}^\mu\), \(a=\operatorname{Tr}(\rho\Pi)=(1+3r^2)/4\), and \(\sigma_\Pi=\Pi\rho\Pi/a\). Since \(F_\mu^2\) commutes with \(\Pi\), direct product factorization and the orthogonal character sectors give

\[
\boxed{
\begin{aligned}
\operatorname{Tr}(\sigma_\Pi F_\mu^2)
&=\frac{(1+r^2)v+2rw}{1+3r^2}
\ge\frac v2-\frac{|w|}{\sqrt3},
\qquad \mu=1,2,3,\\
\operatorname{Tr}\!\left(
\sigma_\Pi[\Pi,H_\Sigma]^*[\Pi,H_\Sigma]\right)
&=3\,\frac{(1+r^2)v+2rw}{1+3r^2}\\
&\ge\frac32v-\sqrt3|w|
\ge\frac{3c_b^2}{8}n^4-O_{m,\beta}(n^2).
\end{aligned}
}
\tag{21}
\]

The scalar inequalities use \((1+r^2)/(1+3r^2)\ge1/2\) and \(2|r|/(1+3r^2)\le1/\sqrt3\). The squared commutator is its quadratic form on the selected state; its expression through the three \(F_\mu^2\) terms and the radius bound justify its finite expectation beyond finite oscillator vectors. Thus it is of order at least \(n^4\) for sufficiently large \(n\) at each fixed allowed \(m,\beta\).

For the full auxiliary maximally mixed reference, denote the corresponding coarse projection and conditioned actual state by \(\widetilde\Pi,\widetilde\sigma_\Pi\). Equation (12) kills every nonidentity auxiliary character in the conditional moments, so the simpler exact result is

\[
\boxed{
\begin{aligned}
\operatorname{Tr}\!\left[
(\rho\otimes I_{\rm aux}/d_{\rm aux})\widetilde\Pi\right]
&=\frac14,\qquad
\operatorname{Tr}(\widetilde\sigma_\Pi(F_\mu^2\otimes I_{\rm aux}))=v,\\
\operatorname{Tr}\!\left(
\widetilde\sigma_\Pi
[\widetilde\Pi,H_\Sigma\otimes I_{\rm aux}]^*
[\widetilde\Pi,H_\Sigma\otimes I_{\rm aux}]\right)
&=3v\ge\frac{3c_b^2}{4}n^4.
\end{aligned}
}
\tag{22}
\]

The obstruction is specific to the auxiliary bosonic vacuum, even when all auxiliary fermions are allowed. A cheap bosonic symmetry reference lies outside that hypothesis: in one auxiliary spatial species the four orthonormal number-two states \((a_1^\dagger)^2\Omega/\sqrt2\), \(a_2^\dagger a_3^\dagger\Omega\), \(a_1^\dagger a_3^\dagger\Omega\), and \(a_1^\dagger a_2^\dagger\Omega\) carry the four discrete characters. Their equal superposition has zero overlap with each of its three nonidentity gauge rotations. Consequently the discrete subgroup projection alone has Gram operator \(I/4\) on the full source, and its fixed polar normalization loses no source state. This choice shifts total oscillator number by two and adds only \(2m\) to the quadratic energy. It removes the present discrete obstruction without establishing any estimate for the full \(SU(M)\) Gram operator or interaction; that different auxiliary choice is outside the theorem proved here.

Equations (21)–(22) concern the actual state conditioned only on \(\Pi\). They give no bound on the finer \(A\)-selected moments and no sign for the complete polar cost. The global at-most-\(L\) combined cost, its target quartic/Yukawa compensation, and all pressure and energy limits remain open.
