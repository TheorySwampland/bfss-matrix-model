# Thermal reset of a fast sector

A Gibbs variational argument can improve a bounded fast-energy estimate to one that decays with the fast gap. The necessary input is stronger than a one-sided Hamiltonian lower bound: resetting the fast sector to its vacuum must also have a controlled energy cost and must preserve the physical Hilbert space.

This note proves that implication, including a charge-sector version. It does not assert that the required reset comparison is available for full BFSS. In particular, a neutral fast vacuum cannot simply replace a charged fast marginal in the ordinary singlet state.

The [entry](../ENTRY.md) was read in full. The motivation is the actual logarithmic fast-energy budget in [fast current energy](fast-current-energy.md) and its [center-aware extension](center-aware-fast-energy.md). The [current entropy note](current-entropy-transfer.md) fixes the ordinary Gibbs variational convention used below.

## Tensor-sector theorem

Let the Hilbert space be \(\mathcal H_{\rm s}\otimes\mathcal H_{\rm f}\), and let

\[
H=H_{\rm s}\otimes1+1\otimes K+V,
\qquad K\ge0,
\qquad K|0\rangle=0.
\tag{1}
\]

Assume that its ordinary Gibbs density \(\rho=e^{-\beta H}/Z\) exists, that the energies and entropies used below are finite, and that resetting the fast factor to \(|0\rangle\) gives an admissible finite-energy density. Suppose, for \(0\le\varepsilon<1\) and \(\Delta\ge0\),

\[
V\ge-\varepsilon K-\Delta,
\qquad
\langle0|V|0\rangle\le\Delta
\quad\text{as forms on }\mathcal H_{\rm s}.
\tag{2}
\]

The slow Hamiltonian may be interacting and need not be positive. No factorization of \(\rho\) is assumed. Then

\[
\boxed{
\langle K\rangle_\rho
\le\frac{4\Delta}{1-\varepsilon}
+\frac{2}{\beta(1-\varepsilon)}
\log\operatorname{Tr}_{\rm f}
e^{-\beta(1-\varepsilon)K/2}.
}
\tag{3}
\]

The trace on the right must be finite. The normalized fixed vacuum is part of the auxiliary comparison; no energy is subtracted from the BFSS observable.

### Proof

Let \(\rho_{\rm s}\) and \(\rho_{\rm f}\) be the two marginals and use the trial state

\[
\sigma=\rho_{\rm s}\otimes|0\rangle\langle0|.
\]

The slow-energy expectation is preserved. From (2),

\[
\operatorname{Tr}\sigma H-\operatorname{Tr}\rho H
\le-(1-\varepsilon)\langle K\rangle_\rho+2\Delta.
\tag{4}
\]

The Gibbs variational inequality and subadditivity of entropy give

\[
\begin{aligned}
0
&\le\operatorname{Tr}\sigma H-\operatorname{Tr}\rho H
-\beta^{-1}[S(\sigma)-S(\rho)]\\
&\le-(1-\varepsilon)\langle K\rangle_\rho+2\Delta
+\beta^{-1}S(\rho_{\rm f}).
\end{aligned}
\tag{5}
\]

For every \(\theta>0\) for which the fast trace is finite, the relative entropy of \(\rho_{\rm f}\) against \(e^{-\theta K}/Z_K(\theta)\) gives

\[
S(\rho_{\rm f})\le\theta\langle K\rangle_\rho
+\log Z_K(\theta).
\tag{6}
\]

Choosing \(\theta=\beta(1-\varepsilon)/2\) in (5) proves (3). The same proof first applies to finite-dimensional compressions. Infinite-dimensional use requires the stated reset-domain and entropy conditions; a form lower bound alone does not establish those conditions.

The error may also be a positive slow operator \(D_{\rm s}\otimes1\), instead of the scalar \(\Delta\). If both inequalities in (2) use \(D_{\rm s}\), its finite expectation is preserved by the reset, and the required form domains are satisfied, the proof gives (3) with \(\Delta\) replaced by \(\langle D_{\rm s}\rangle_\rho\). This version permits a controlled slow kinetic or position cost; it still requires that cost to be a slow operator whose expectation the replacement preserves.

## Oscillator consequence

For \(M\) independent real fast bosons and \(M\) complex fast fermions, with excitation energies

\[
K=\sum_{j=1}^M(\Omega_j n_{b,j}+r_j n_{f,j}),
\qquad \Omega_j\ge r_j\ge R>0,
\]

the excitation partition function satisfies

\[
Z_K(\theta)
=\prod_j\frac{1+e^{-\theta r_j}}{1-e^{-\theta\Omega_j}}
\le\coth(\theta R/2)^M.
\tag{7}
\]

Thus, when \(M\le cN^2\) and \(\Delta\le N^2d(R)\), (3) gives

\[
\frac{\langle K\rangle_\rho}{N^2}
\le\frac{4d(R)}{1-\varepsilon}
+\frac{2c}{\beta(1-\varepsilon)}
\log\coth\!\left(\frac{\beta(1-\varepsilon)R}{4}\right).
\tag{8}
\]

The second term is exponentially small in \(\beta R\) for large gap. A reset cost \(d(R)=O(R^{-p})\) would therefore give a decaying excitation budget, not merely the previously established \(O(\log(e/s))\) budget. Such a budget would improve both the combined fast-current estimate and estimates of the near-resonant boson–fermion exchange weight.

The vacuum compression in (2) can contain an effective slow potential. If there is an operator \(V_0\) on the slow space with

\[
V-V_0\ge-\varepsilon K-\Delta,
\qquad
\langle0|(V-V_0)|0\rangle\le\Delta,
\]

absorb \(V_0\) into \(H_{\rm s}\) and apply the same theorem. This keeps a genuine vacuum interaction in the reference rather than discarding it.

## Charge-compatible reset

Suppose the physical space instead has an orthogonal charge decomposition

\[
\mathcal H_{\rm phys}
=\bigoplus_q\mathcal H_{{\rm s},q}
\otimes\mathcal H_{{\rm f},-q}.
\tag{9}
\]

The reference slow operator and fast Hamiltonian preserve each charge sector. Let \(E_q\) be the fast ground energy in sector \(-q\), select a normalized ground vector \(|0_q\rangle\), and set

\[
K_{\rm ex}=\bigoplus_q(K_q-E_q),
\qquad
H_{\rm s}'=\bigoplus_q(H_{{\rm s},q}+E_q).
\tag{10}
\]

Write \(p_q\rho_q=P_q\rho P_q\), and let \(\rho_{{\rm s},q}\), \(\rho_{{\rm f},q}\) be its normalized marginals. The physical reset state is

\[
\sigma=\bigoplus_q p_q\,
\rho_{{\rm s},q}\otimes|0_q\rangle\langle0_q|.
\tag{11}
\]

Assume the analogue of (2) relative to \(K_{\rm ex}\), with the same \(\varepsilon,\Delta\), and admissibility of (11). Charge pinching cannot lower entropy. Applying subadditivity in each sector consequently gives

\[
S(\rho)-S(\sigma)
\le\sum_qp_qS(\rho_{{\rm f},q}).
\tag{12}
\]

For a countable decomposition this statement is used when the relevant sector and conditional entropies are finite, or after a justified truncation. The tensor proof now yields

\[
\boxed{
\langle K_{\rm ex}\rangle_\rho
\le\frac{4\Delta}{1-\varepsilon}
+\frac{2}{\beta(1-\varepsilon)}
\sum_qp_q\log\operatorname{Tr}_{\mathcal H_{{\rm f},-q}}
e^{-\beta(1-\varepsilon)(K_q-E_q)/2}.
}
\tag{13}
\]

This controls energy above the charge-dependent floor. It does not control \(\sum_qp_qE_q\). Ground degeneracy also remains in the displayed excitation trace. One may use the maximally mixed ground state instead, retaining its entropy explicitly, but that does not supply a uniform excited-state gap.

Even large single-particle frequencies do not guarantee a large excitation gap above every charged-sector floor: converting a bosonic charge carrier into a fermionic one can cost \(\Omega-r\), which tends to zero with the regulator. The near-resonant weight and the charge distribution therefore remain real inputs to (13).

## BFSS application boundary

The BFSS fast factor in a cluster slice can carry residual gauge charge compensated by the slow factor. Replacing it by a neutral fast vacuum while retaining an arbitrary slow marginal can leave the singlet Hilbert space. Equation (9), or a nonabelian representation analogue with its intertwiner constraints, must be handled before applying the reset theorem.

There are two further analytic requirements. A moving fast vacuum changes slow kinetic energy through its metric and connection, so its reset energy includes those terms. Also, an actual localized density \(f\rho f\) is not itself a Gibbs density of the Dirichlet Hamiltonian. Applying the theorem directly to that density would misuse (5); a global admissible replacement or an additional localized variational identity is required.

The subsequent [local reset theorem](local-thermal-reset.md) supplies that variational identity: it resets only one branch of a smooth binary localization and retains the other branch in a global physical trial state. The additional costs are an explicit IMS term and at most \(\log2\) of entropy. Physical charge compatibility and the moving-vacuum energy comparison remain assumptions of that theorem.

The presently established local lower comparisons supply part of (2). They do not establish a gauge-compatible reset with a matching upper compression cost and controlled entropy for the actual full trace. The theorem identifies that missing comparison precisely and shows why obtaining it could improve the thermal excitation budget enough to address the weighted-current problem. It leaves the original planar limit, regulator removal and exact coefficient unproved.
