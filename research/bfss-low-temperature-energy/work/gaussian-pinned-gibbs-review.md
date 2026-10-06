# Gaussian pinned Gibbs review

**Verdict:** all twelve equations and the unnumbered pressure sandwich in [Gaussian pinned Gibbs comparison](gaussian-pinned-gibbs.md) pass. The comparison uses the actual continuum-integrated Gaussian branches, has a valid physical closed-form Golden–Thompson passage, and retains the complete classical–quantum divergence. The backward Hamiltonians are stable, and the upper-secant sign and uniform normalized error are correct. The weighted backward heat differences remain to be estimated; this review does not close the original thermal limit.

The complete assembled source was read once for this durable review, together with the previously read [entry](../ENTRY.md) and [problem](../input/problem.md). The completed [Gaussian construction](gaussian-gram-conditioning.md) is used only for its stated actual-state, moment, entropy, and IMS inputs. Its instrument proof and the completed overlap theorem are not repeated. The detailed domain, countable-sum, and backward-reference checks are preserved below.

## Equation audit

| Source equation | Verdict | Check |
| --- | --- | --- |
| (1) | Pass | The positive pin defines a densely defined closed form sum on the original physical space; its heat trace is finite and positive. |
| (2) | Pass | The unprojected center obeys the same \(5b\epsilon^2/2\) bound, with \(b=45\), under the actual joint outcome law. |
| (3) | Pass | The shifted lattice estimate has constant \(1+\sqrt\pi/a\); bounded potential truncation and trace Fatou justify Golden–Thompson. |
| (4) | Pass | The full pinned sum is finite and nonzero, so \(r,\Omega,\Xi\) are normalized countable states. |
| (5) | Pass | All cross entropies and signed sums are finite; both the label divergence and averaged branch divergence are retained. |
| (6) | Pass | The two subtracted terms are \(\Delta_N\ge0\) and \(H_J-\chi_N\ge0\); the logarithmic partition ratio itself need not be nonnegative. |
| (7) | Pass | The record entropy disappears from this upper bound without being omitted from the exact divergence. |
| (8) | Pass | Each normalized term is uniformly \(O(n^{-2})\), with no lower bound on \(n/N\). |
| Unnumbered pressure sandwich | Pass | Nonnegativity in source (6) gives its lower bound; source (3) gives its upper bound, both with uniform normalized error. |
| (9) | Pass | The pinned backward form is stable under the stated coefficient condition. |
| (10) | Pass | The quartic, Yukawa, center, and oscillator constants have the correct signs and rank factors. |
| (11) | Pass | The relative-entropy subtraction has \(-\beta h k_j+f_j(-h)-f_j(0)\). |
| (12) | Pass | The exact equality retains the negative averaged backward divergence; nonnegativity then gives the upper secant with the original averaged branch divergence as its allowance. |

## Actual outcome law

Distinguish the bins \(B_j=\epsilon(j+[-1/2,1/2)^{45})\) from the centers \(C_j=\epsilon j\). Let \(\mu_\rho\) be the joint spectral law of the commuting Gram coordinates \(Q_a\) in the actual state. For any nonnegative measurable family \(v_j(Q)\), positivity, commutation with \(K_y\), and Tonelli give

\[
\sum_jp_j\operatorname{Tr}(\rho_jv_j(Q))
=\int \mu_\rho(dq)\sum_j\int_{B_j}
(2\pi\epsilon^2)^{-45/2}
e^{-\|y-q\|^2/(2\epsilon^2)}v_j(q)\,dy.
\tag{1}
\]

This does not commute \(\rho\) with \(Q\) or replace an integrated bin by a single Kraus multiplier. Equivalently, \(Y=q+\epsilon G_{45}\) and \(J\) is its bin label. Since \(\|Y-\epsilon J\|^2\le45\epsilon^2/4\),

\[
\mathbb E\|Q-C_J\|^2
\le2\mathbb E\|Q-Y\|^2+2\mathbb E\|Y-C_J\|^2
\le\frac{225}{2}\epsilon^2.
\tag{2}
\]

This proves the source's pin-energy bound with the original probabilities. The unprojected centers are essential to the subsequent lattice estimate: infinitely many centers could collapse onto a positive-cone boundary if they were projected first.

## Physical form and trace

Write \(\mathfrak q_H\) for the original nonnegative physical form. The multiplication form of \(U_j\) is nonnegative, closed, and gauge invariant. Their intersection contains the invariant compact smooth core, so \(\mathfrak q_H+\langle U_j\rangle\) is densely defined and closed. Its domain is the intersection of the two form domains; the pin need not be a bounded perturbation and need not preserve the entire original form domain. It imposes no hard spatial boundary.

Min–max gives \(Z_j^{\rm pin}\le Z_N^s\). A heat exponential of a self-adjoint lower-bounded operator is a positive injective operator, so its trace is strictly positive on this nonzero physical Hilbert space. No entrywise positive fermionic heat kernel or positivity-preserving scalar semigroup is required.

Here is a concrete justification of the unbounded Golden–Thompson step. Set \(U_{j,L}=\min(U_j,L)\). For fixed \(L\), compress \(H\) to its increasing finite spectral subspaces, which form a core for \(\mathfrak q_H\). Apply finite-dimensional Golden–Thompson to the compressed \(H\) and \(U_{j,L}\). The bounded perturbation makes the Galerkin eigenvalues converge, and min–max bounds the compressed heat eigenvalues by those of \(H\), providing a summable majorant. On the right, bounded strong convergence of the compressed exponential and trace-norm convergence of the heat cutoff give

\[
\operatorname{Tr}e^{-\beta(H+U_{j,L})}
\le
\operatorname{Tr}\!\left(
e^{-\beta H/2}e^{-\beta U_{j,L}}e^{-\beta H/2}
\right).
\tag{3}
\]

The finite trace inequality is the original [Golden inequality](https://journals.aps.org/pr/abstract/10.1103/PhysRev.137.B1127). The domain and convergence argument here supplies its extension needed for this particular pin.

The nonnegative forms with \(U_{j,L}\) increase to the stipulated pinned form. Monotone form convergence gives strong resolvent and heat convergence. Trace Fatou on the left of (3), and dominated convergence against the positive trace-class heat sandwich on the right, yield the same inequality for \(U_j\). This does not assume an operator-order inequality between \(e^{-\beta(H+U_j)}\) and \(e^{-\beta H}\).

For the shifted lattice estimate, a layer-cake proof avoids any assumption on the shift. The number of integers in an interval of length \(\ell\) is at most \(\ell+1\), so

\[
\begin{aligned}
\sum_{k\in\mathbb Z}e^{-a^2(z-k)^2}
&=\int_0^1
\#\{k:|z-k|<a^{-1}\sqrt{-\log t}\}\,dt\\
&\le1+\frac2a\int_0^1\sqrt{-\log t}\,dt
=1+\frac{\sqrt\pi}{a}.
\end{aligned}
\tag{4}
\]

Using the Frobenius orthonormal coordinates and \(a=\epsilon N\sqrt{\beta\kappa}\), the forty-five coordinate factors give the source's \(C_{\rm lat}\). The operator sum of the nonnegative multipliers \(e^{-\beta U_j}\) is bounded by \(C_{\rm lat}I\). Finite sums inside the positive heat sandwich, followed by monotone convergence of their traces, prove the full countable estimate (3) in the source.

## Finiteness and exact divergence

Let \(E_j^{\rm pin}=\langle H+U_j\rangle_j\). These energies are nonnegative and satisfy \(\sum_jp_jE_j^{\rm pin}=E+e_\epsilon+\overline U<\infty\). The original branch entropies and their weighted sum are finite. The Gibbs variational inequality therefore gives

\[
-\beta E_j^{\rm pin}
\le\log Z_j^{\rm pin}\le\log Z_N^s,
\qquad
\sum_jp_j|\log Z_j^{\rm pin}|<\infty.
\tag{5}
\]

For example, the negative part of \(\log Z_j^{\rm pin}\) is bounded by \(\beta E_j^{\rm pin}\), and its positive part by \((\log Z_N^s)_+\). Since \(0<\mathcal Z_{\rm pin}<\infty\), this also proves \(-\sum_jp_j\log r_j<\infty\). Together with finite \(H_J\), both the classical divergence and every branch Gibbs identity are finite and summable.

There is also a direct combined proof. On the countable physical direct sum, \(\Xi=\mathcal Z_{\rm pin}^{-1}\bigoplus_j e^{-\beta H_j^{\rm pin}}\). Thus \(\Omega\) has finite entropy \(H_J+\sum_jp_jS(\rho_j)\), and its cross entropy against \(\Xi\) is \(\beta(E+e_\epsilon+\overline U)+\log\mathcal Z_{\rm pin}\), also finite. The reference is faithful on every physical block. Consequently

\[
\begin{aligned}
D(\Omega\Vert\Xi)
&=\beta(E+e_\epsilon+\overline U)
+\log\mathcal Z_{\rm pin}
-H_J-\sum_jp_jS(\rho_j)\\
&=D(p\Vert r)+\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm pin})\\
&=\log\frac{\mathcal Z_{\rm pin}}{Z_N^s}
+\beta(e_\epsilon+\overline U)-\delta S_N-H_J .
\end{aligned}
\tag{6}
\]

No differential entropy of the continuum outcome occurs. If reference entropy itself is desired, the lattice trace bound holds at every positive inverse temperature. The nonnegative direct-sum pinned Hamiltonian therefore has a finite energy trace at \(\beta\), by comparison with its heat trace at \(\beta/2\). Hence \(S(\Xi)<\infty\), \(H(r)<\infty\), and \(\sum_jr_jS(\Gamma_j^{\rm pin})<\infty\) as well.

Substituting \(\delta S_N=\Delta_N-\chi_N\) into (6) proves the source's signs. Dropping the nonnegative quantities \(\Delta_N\) and \(H_J-\chi_N\), then applying the lattice and pin-energy bounds, gives its equation (7). The label divergence remains on the left.

For an explicit uniform normalization, let \(\beta_-\le\beta\le\beta_+\) and \(\langle R^2\rangle_\rho\le C_RN\). At \(\epsilon=1/n\),

\[
\begin{aligned}
\frac{\mathfrak D_{\rm pin}}{N^2}
&\le
\frac{45\log(1+\sqrt\pi/\sqrt{\beta_-\kappa})}{N^2}
+\frac{5\beta_+C_Rn^2}{2N^4}
+\frac{225\beta_+\kappa}{2n^2}\\
&\le\frac{
45\log(1+\sqrt\pi/\sqrt{\beta_-\kappa})
+5\beta_+C_R/2+225\beta_+\kappa/2
}{n^2}.
\end{aligned}
\tag{7}
\]

This proves the all-rank claim. For comparable ranks, the unnormalized pin cost \(N^2/n^2\) is bounded. No normalized entropy bound here implies that each individual branch is close in trace norm, or that a reduced pinned Gibbs reference equals a pinned rank-\(n\) Gibbs state.

## Pressure sandwich

Rearranging source (6), with every term already finite, gives

\[
\log\frac{\mathcal Z_{\rm pin}}{Z_N^s}
=\mathfrak D_{\rm pin}-\beta(e_\epsilon+\overline U)
+\Delta_N+(H_J-\chi_N)
\ge-\beta(e_\epsilon+\overline U).
\]

Combining this with source (3) proves the displayed unnumbered sandwich. At \(\epsilon=1/n\), the lower error divided by \(N^2\) is at most \(5\beta_+C_Rn^2/(2N^4)+225\beta_+\kappa/(2n^2)\), and the upper error divided by \(N^2\) is at most the first term of (7). Thus the absolute difference of the two pressures normalized by \(N^2\) is uniformly \(O_{m,I,\kappa}(n^{-2})\). Normalization by \(d=N^2-1\) instead only changes the bound by \(N^2/d\le9/8\) for the allowed \(N\ge3\).

This compares the original rank-\(N\) partition function with the complete countable sum of its softly pinned rank-\(N\) partition functions. It introduces no estimate relating their pinned physical marginals to genuine rank-\(n\) Gibbs states, and it does not establish a rank limit. The source states this scope correctly.

## Stable backward form

The interaction \(K=(1-x)(W-V)-(1-\sqrt x)F\) is exactly the original corner compression defect. Expanding \(W=a_NN^2w(Q)-b_NV\) gives the backward coefficients \(v_h=1+h(1-x)(1+b_N)>0\) and \(\xi_h=1+h(1-\sqrt x)\le2\). The ambient Yukawa estimate implies \(M+\xi_hF\ge-64d/m^2\). Also \(Q\ge0\) gives \(w(Q)\le4\|Q\|^2\), while \(\|Q-C_j\|^2\ge\|Q\|^2/2-\|C_j\|^2\). Retaining \(v_hV\ge0\) until the last lower bound proves precisely the two lines of the source's (10).

The principal quartic is strictly positive in all coordinate directions. The center cross term is quadratic in the original coordinates, and the Yukawa term is linear; both are infinitesimally form bounded relative to the kinetic-plus-radial-quartic form at each fixed center. The positive commutator quartic can be retained in the domain. This defines a densely defined, closed, lower-bounded gauge-invariant form on the ambient space and its original physical restriction.

For an explicit all-rank margin, \(\kappa>72h/5\) ensures \(c_\kappa\ge c_*=(\kappa/2-36h/5)/9>0\), since \(N\ge3\). The source's choice \(\kappa=16,h=1\) gives \(c_*=4/45\). Thus the phrase “fixed pin coefficient” can be realized with a rank-independent strict margin; no limit with vanishing \(h\) or stability margin is implicit.

The inequality \(R^4\ge NR^2-N^2/4\) yields a harmonic oscillator of frequency \(\omega_\kappa=\sqrt{2c_\kappa}\). Dropping the physical projection only for the upper trace estimate gives

\[
\begin{aligned}
f_j(-h)\le{}&
\beta\kappa N^2\|C_j\|^2
+\beta\left(\frac{c_\kappa N^2}{4}+\frac{64d}{m^2}\right)\\
&+8d\log2-9d\log\!\left(2\sinh\frac{\beta\sqrt{2c_\kappa}}2\right).
\end{aligned}
\tag{8}
\]

This verifies the claimed \(C_{m,I,\kappa,h}N^2+\beta\kappa N^2\|C_j\|^2\) upper bound and includes all fermions. The Gaussian label estimate gives finite \(\sum_jp_j\|C_j\|^2\). Thus its positive part is summable. On the other hand,
\[
f_j(-h)\ge S(\rho_j)-\beta\langle H-hK+U_j\rangle_j
\ge-\beta\langle H-hK+U_j\rangle_j .
\]
The absolute mean of the energy on the right is finite: the original separate moments control \(\sum_jp_j|k_j|\), and the IMS and pin bounds control the other two terms. Therefore the weighted negative parts of \(f_j(-h)\) are also summable. Each individual backward Gibbs reference has finite energy and entropy by the same oscillator comparison at \(\beta/2\).

## Secant and retained boundary

Both reference Gibbs states are faithful on the same full physical space. The actual branch has finite form energy for each reference and finite entropy. Subtracting the two finite Gibbs identities proves

\[
\begin{aligned}
D(\rho_j\Vert\Gamma_{j,-h}^{\rm pin})
&=D(\rho_j\Vert\Gamma_j^{\rm pin})
-\beta h k_j+f_j(-h)-f_j(0),\\
\beta k
&=\frac1h\sum_jp_j[f_j(-h)-f_j(0)]
+\frac{\mathfrak D_{\rm pin}-D(p\Vert r)-\mathfrak D_{-h}}h\\
&\le\frac1h\sum_jp_j[f_j(-h)-f_j(0)]
+\frac1h\sum_jp_jD(\rho_j\Vert\Gamma_j^{\rm pin}).
\end{aligned}
\tag{9}
\]

Here \(\mathfrak D_{-h}=\sum_jp_jD(\rho_j\Vert\Gamma_{j,-h}^{\rm pin})\ge0\). Every sum is finite before subtraction, including this mean backward relative entropy. The final mean divergence equals \(\mathfrak D_{\rm pin}-D(p\Vert r)\), exactly as retained in the source's (12). It is nonnegative and no larger than \(\mathfrak D_{\rm pin}\); hence its normalized upper allowance is at most the bound in (7) divided by fixed \(h\). The full signed correction in the preceding equality also contains \(-\mathfrak D_{-h}/h\); no small absolute bound on that favorable term is asserted.

This is a valid backward upper comparison for the actual original interaction. The exact center probabilities \(p_j\) remain in the heat difference, and no unrestricted sum of the backward heat traces is taken. The estimate supplies a stable family and a controlled reference error, while leaving the leading weighted backward free-energy expression, charged corner matching, and complete rank-defect sign unresolved. No source correction is required for the twelve displayed equations or the unnumbered pressure sandwich.
