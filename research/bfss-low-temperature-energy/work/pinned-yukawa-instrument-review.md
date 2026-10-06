# Physical Yukawa instrument review

Status: complete independent review; PASS.

Lacia read the complete actual [source](pinned-yukawa-instrument.md), including all eighteen displayed equations and every supporting paragraph. The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [instrument task](../msg/pinned-yukawa-instrument-task18.md) fix the scope. The complete current, Casimir, physical-connection, kinetic, finite-width, and work-mechanism messages linked in the source were read. The independently derived [thermal consequence](../msg/pinned-yukawa-thermal18.md) supplies a further full countable-label check. The source passes with its stated scope: actual work \(O(\sqrt N)\), separately summable input-record and finite-source allowances, and an unproved corner charge/entropy interface.

This review owns only this file. It does not modify the source, replace the full-singlet trace, or claim the complete thermodynamic result.

## Equation audit

| Source equation | Verdict | Independent verification |
| --- | --- | --- |
| (1) | PASS | The trace sign gives the stated current. Each eight-Majorana sector is the exterior algebra of four complex adjoints. The highest-weight bound gives \((20/3)Nd\), and the exact difference-charge square retains \(-C_F\) for each of nine flavors. |
| (2) | PASS | The spectral diameter of a Hermitian matrix is at most \(\sqrt2\) times its Frobenius norm. The complete current column has one-particle bandwidth \(2\|\mathsf M\|\), giving \(72\Lambda_NR^2=17280NdR^2\). |
| (3) | PASS | The half-integer Fourier coefficient of \(ix\) is exactly \(4(-1)^k/[\pi^2(2k+1)^2]\); the absolute coefficient sum is one. The formula holds at the frequency endpoints. |
| (4) | PASS | The normalized Gaussian Kraus density gives time variance \(1/(4N^2)\) and dephasing parameter \(1/(8N^2)\), for full kernels as well as multipliers. |
| (5) | PASS | The chosen unitary orientation gives a positive momentum shift. Differentiating the channel kernel gives both the connection and derivative-square identities. |
| (6) | PASS | The divided difference is odd, its zero-frequency value is zero, and its factor \(-i\) gives the Hermitian connection. The kinetic anticommutator remains present. The positive term is at most \(30d/N^2\). |
| (7) | PASS | Kadison and integral Jensen apply to the whole current column. Every dephasing map fixes the scalar radius, giving \(270dR^2/N^3\). |
| (8) | PASS | Form Cauchy–Schwarz gives the factor \(540\). It uses separate kinetic and radius expectations. Gibbs passivity gives the nonnegative sign after energy finiteness is established. |
| (9) | PASS | Direct double commutation gives the stated sign and prefactor. It is a finite form expectation, with no second-order operator-domain assertion. |
| (10) | PASS | The conservative remainder estimate uses only the fourth radius moment. The difference of two contributions in \([0,30]\) costs 30. The coefficient \(4976640\) is correct. |
| (11) | PASS | Contractivity and a third-current derivative bound give the two remainder estimates. Their geometric mean gives the displayed squared bound. |
| (12) | PASS | The scalar spectral-pointer law yields the pin, rounding-bias, label-second-moment, and finite-entropy bounds. The displayed second-moment constant is conservative and valid. |
| (13) | PASS | The CAR inequality and physical \(H\ge M\) give \(F^2\le(64d/m^2)H\). Each translated pin is form bounded on \(Q(H)\), with equivalent positive form norm. |
| (14) | PASS | Scalar lattice functional calculus and Golden–Thompson on the physical Hilbert space give the uniformly translated positive-pin heat bound. |
| (15) | PASS | The exact recorded entropy calculation retains the thermal label law and uses \(H(p)+\delta S\ge0\) with the correct sign. It also applies directly to translated centers. |
| (16) | PASS | Completing the square has the stated raw translation and bin-dependent scalar. Both strengths use the same translated centers. |
| (17) | PASS | The two-strength Gibbs variation and weighted log-sum bound give \(P_b\). Kubo–Mori covariance is bounded by each branch variance and then the corresponding centered pin. |
| (18) | PASS | The full linear-source log pressure includes the scalar from (16). Its compact-band countable Hessian is controlled by the explicit dominator below. Both Bregman orientations have the factor \(1/2\). |

## Current and connection

In the specified trace normalization, \(f^{acd}f^{bcd}=2N\delta_{ab}\). Expanding the fermionic color trace yields the positive \(i/2\) in source (1). For a fixed gamma matrix, its eight positive and eight negative eigenvalues give \(J^a=Q_-^a-Q_+^a\) and \(Q_F^a=Q_-^a+Q_+^a\). Pairing the real fermions in either sector gives four complex adjoint species. Every exterior weight is dominated by \(8\rho_{\rm W}\). Since \(\|\rho_{\rm W}\|^2=Nd/12\),
\[
\sum_a(Q_\pm^a)^2\le\frac{20}{3}NdI,
\qquad
\sum_a(J_I^a)^2
=2\sum_a\bigl((Q_+^a)^2+(Q_-^a)^2\bigr)-C_F
\le\frac{80}{3}NdI-C_F.
\tag{1}
\]
This proves the summed \(240Nd\) bound without imposing a separate fermion-singlet constraint. The sector Casimir normalization is checked against the adjoint value \(2N\).

The coefficient calculation for source (3) is elementary:
\[
\frac12\int_{-1}^1ix\,e^{-i(k+1/2)\pi x}\,dx
=\frac{4(-1)^k}{\pi^2(2k+1)^2},
\qquad
\sum_{k\in\mathbb Z}\frac4{\pi^2(2k+1)^2}=1.
\tag{2}
\]
The anti-periodic extension of \(ix\) is continuous, and its coefficient series is absolutely convergent. Applying that identity to each frequency in a finite exponential sum proves source (3) in the operator-column norm. For \(G(t)=(e^{-itF}J_ae^{itF})_a\), the whole column norm is at most \(\sqrt{\Lambda_N}\); its derivative column is \((-i[F,J_a])_a\). Hence the square of its derivative norm gives the entire commutator sum, without a number-of-components loss. This verifies source (2), including its sharp derivative constant one.

At width \(N\), Fourier integration of the full two-sided kernel gives the channel in source (4). With \(A_a(t)=-ie^{-itF}\partial_ae^{itF}\), the kinetic-form expansion and the differentiated Fourier kernel yield
\[
\mathcal E^*(T)-T
=\frac1{2N}\sum_a\bigl(\{P_a,a_a\}+D_a\bigr),
\qquad
a_a=\tau\int_0^1e^{-u\tau\operatorname{ad}_F^2}(-i[F,J_a])\,du,
\qquad
\sum_aD_a\le\frac{\Lambda_N}{4N^2}I.
\tag{3}
\]
The field \(\int g_y\partial_ag_y\,dy\) is anti-Hermitian and generally nonzero. In particular this computation does not apply the scalar IMS identity to matrix-valued Kraus operators. The complete physical connection example in the linked check confirms that singlet support does not force cancellation.

The bound \(\sum_aA_a(t)^2\le t^2\Lambda_NI\) first makes the physical unitaries valid finite-energy trials; they fix all scalar multiplication terms and \(F\). Closed-form extension is then justified. Applying Kadison to (3) and preserving the scalar \(R^2\) gives
\[
\sum_a a_a^2\le\frac{270d}{N^3}R^2I,
\qquad
\left|\frac1{2N}\sum_a\langle\{P_a,a_a\}\rangle_\rho\right|
\le\sqrt{\frac{540d}{N^4}\langle T\rangle_\rho\langle R^2\rangle_\rho}.
\tag{4}
\]
This proves the work estimate in source (8) after including the positive term and Gibbs passivity. No expectation in an intermediate dephased state is replaced by an actual Gibbs expectation except for the exactly fixed scalar radius.

## Finite-width bridge

Because \(F\) is linear in the coordinates and \(J_a\) is constant, \(\partial_a[F,J_a]=0\). Direct computation on the invariant smooth core gives
\[
[H,F]=-\frac iN\sum_aJ_aP_a,
\qquad
[F,[H,F]]
=\frac1N\left(\sum_aJ_a^2-i\sum_a[F,J_a]P_a\right).
\tag{5}
\]
The multiplication terms commute with \(F\). The second expression extends as the finite form expectation in source (9), by the same kinetic-radius Cauchy–Schwarz estimate used in (4).

For the conservative bandwidth \(\omega\le12R\), the derivative estimate with constant four gives the remainder in source (11). Squaring each of its two bounds and taking their geometric mean gives
\[
\sum_a\mathcal R_a^2
\le256\tau^3\Lambda_N\omega^4I,
\qquad
\sum_a\langle\mathcal R_a^2\rangle_\rho
\le\frac{2488320C_4d}{N^3},
\qquad
\left|\frac1{2N}\sum_a\langle\{P_a,\mathcal R_a\}\rangle_\rho\right|
\le\sqrt{\frac{4976640C_4d\langle T\rangle_\rho}{N^4}}.
\tag{6}
\]
Here \(\langle R^4\rangle\le C_4N^2\) is the established input. The leading connection contribution is \(\tau\mathcal K_F-\tau\langle\sum J_a^2\rangle/N\). Both the latter subtracted term and the positive derivative-square term lie in \([0,30]\). Their difference has absolute value at most 30, proving source (10). This is a sufficient-condition reduction only: the missing \(O(N^2)\) upper bound on \(\mathcal K_F\) is not obtained from it.

## Finiteness before entropy algebra

The scalar joint spectral law has \(y=f+NG\), with a standard Gaussian \(G\), and rounding error \(|j-y/N|\le1/2\). It implies the slightly stronger estimate
\[
\sum_jp_j\left\langle\frac{(F-Nj)^2}{N^2}\right\rangle_j\le\frac52,
\qquad
\sum_jp_jj^2\le\frac{2\langle F^2\rangle_\rho}{N^2}+\frac52,
\qquad
H(p)\le\log(1+\sqrt\pi N)+\frac{\sum_jp_jj^2}{N^2}.
\tag{7}
\]
Thus source (12), whose second-moment constant is larger, is valid. The rounding bias follows by averaging the zero-mean Gaussian first, leaving only an error \(\le N/2\) in the raw pointer. Equation (7) also supplies a discrete proof of the claimed finite label entropy.

The full-singlet positivity \(H\ge M\ge0\) and finite nonselective work give finite branch energies by Tonelli. The original coercivity bound gives finite separate positive form moments. Heat traces at smaller inverse temperature then give finite branch and forgotten-state entropies and finite weighted sums. Thus the entropy identities are made only after all their terms are finite. Random-unitary concavity gives \(\Delta S=S(\bar\rho)-S(\rho)\ge0\), and the finite Holevo bound gives
\[
0\le\chi=S(\bar\rho)-\sum_jp_jS(\rho_j)\le H(p),
\qquad
\delta S=\Delta S-\chi,
\qquad
H(p)+\delta S\ge0.
\tag{8}
\]
The conditional entropy increment \(\delta S\) itself need not be nonnegative.

For each fixed rank, label, and raw translation,
\[
0\le W_{j,u}=\frac{(F-Nj-u)^2}{N^2}
\le\frac{128d}{m^2N^2}H
       +2\left(j+\frac uN\right)^2I.
\tag{9}
\]
Together with positivity, this proves equality of the translated-pin and original form domains, with equivalent form norms. It also makes the linear source infinitesimally form bounded. No fourth Yukawa moment or new radial quartic confinement is required. For a positive pinned operator \(K\), the finite heat trace at \(\beta/2\) controls \(\langle K\rangle_{e^{-\beta K}/Z_K}\) before any strength variation is applied.

## Record and strength comparison

Set \(f_{j,a,u}=\log\operatorname{Tr}e^{-\beta(H+aW_{j,u})}\), \(\ell_a=\log(1+\sqrt{\pi/(\beta a)})\), and \(B_u=(\sqrt{5/2}+|u|/N)^2\). The positive lattice heat bound and the original branch trial prove first \(\sum_jp_j|f_{j,a,u}|<\infty\), and then
\[
\log Z+\delta S-\beta(w_N+aB_u)
\le\sum_jp_j f_{j,a,u}
\le\log Z+\ell_a-H(p).
\tag{10}
\]
For the first finiteness assertion it suffices to use \(-\beta(E_j+a\langle W_{j,u}\rangle_j)\le f_{j,a,u}\le\log Z\); the average branch energy and pin are finite. In (10), the lower bound retains branch entropy and the upper bound is the classical log-sum inequality. The lattice sum is that of the positive translated pins on the physical space.

Directly expanding the finite classical and quantum relative entropies gives
\[
D(p\Vert r_{a,u})+\sum_jp_jD(\rho_j\Vert\Gamma_{j,a,u})
=\beta w_N+\beta a\sum_jp_j\langle W_{j,u}\rangle_j
 +\log\frac{\sum_jZ_{j,a,u}}Z-H(p)-\delta S
\le\ell_a+\beta w_N+\beta aB_u.
\tag{11}
\]
This proves source (15), including direct comparison against a shifted center family. The classical heat-law divergence is retained. No entropy triangle inequality is used.

At a fixed translation, Gibbs variation between strengths \(\kappa\) and \(\kappa/2\), followed by (10), gives
\[
\frac{\beta\kappa}{2}\sum_jp_j
 \langle W_{j,u}\rangle_{\Gamma_{j,\kappa,u}}
\le\sum_jp_j(f_{j,\kappa/2,u}-f_{j,\kappa,u})
\le\ell_{\kappa/2}+\beta w_N+\beta\kappa B_u.
\tag{12}
\]
The discarded term is \(-H(p)-\delta S\le0\). Both strengths use the same target translation \(u\). At \(|h|\le b/N\), \(u=-hN^2/(2\kappa)\), so (12) gives the source's \(P_b\). The scalar \(hNj-h^2N^2/(4\kappa)\) from source (16) changes source heat logarithms even though it cancels from normalized states.

## Countable source bound

An explicit per-label dominator fills in the source's compact-band justification. Fix \(b'>b\), put \(E_j=\langle H\rangle_j\), \(v_j=\langle W_{j,0}\rangle_j\), and retain the original probabilities. Inverse-temperature convexity and the branch trial bound give, uniformly for \(|h|\le b'/N\),
\[
\begin{aligned}
\left\langle H+\kappa W_{j,u(h)}\right\rangle_{\Gamma_j(h)}
&\le M_j,
\qquad
M_j=\frac2\beta[\log Z(\beta/2)]_+
 +2E_j+4\kappa v_j+\frac{(b')^2}{\kappa},\\
\langle F^2\rangle_{\Gamma_j(h)}
&\le L_j:=4N^2j^2+\frac{(b')^2N^2}{\kappa^2}
                         +\frac{2N^2M_j}{\kappa},
\qquad \sum_jp_j(M_j+L_j)<\infty.
\end{aligned}
\tag{13}
\]
The factors follow from \(W_{j,u(h)}\le2W_{j,0}+(b')^2/(2\kappa^2)\) and \(F^2\le2(F-Nj-u)^2+2(Nj+u)^2\). No uniform bound on the sum alone is substituted for a summable dominator.

Write \(\widehat f_j(h)=\log\operatorname{Tr}e^{-\beta K_j(h)}\) and \(\Psi(h)=\sum_jp_j\widehat f_j(h)\) for the full linear-source Hamiltonian, including its scalar. The common-form Duhamel formula, smaller-temperature heat trace, and (13) justify differentiating twice. In particular \(|\widehat f_j'|\le\beta\sqrt{L_j}\), \(0\le\widehat f_j''\le\beta^2L_j\), and
\[
\Psi''(h)
=\beta^2\sum_jp_j\operatorname{Cov}_{\rm KM,\Gamma_j(h)}(F,F)
\le\frac{\beta^2N^2P_b}{\kappa},
\qquad |h|\le b/N.
\tag{14}
\]
The enlarged band handles the endpoints. The covariance is centered within each reference and is bounded by its ordinary variance, then by \(N^2\langle W_{j,u(h)}\rangle\). The original fixed-label pressure is used; no source-dependent thermal label law is differentiated.

Writing \(\delta h=h_1-h_0\) yields the exact finite-step identity
\[
\begin{aligned}
\sum_jp_jD(\Gamma_j(h_0)\Vert\Gamma_j(h_1))
&=\Psi(h_1)-\Psi(h_0)-\delta h\,\Psi'(h_0)\\
&=(\delta h)^2\int_0^1(1-t)\Psi''(h_0+t\delta h)\,dt
\le\frac{\beta^2N^2P_b}{2\kappa}(\delta h)^2.
\end{aligned}
\tag{15}
\]
Interchanging the endpoints proves the reverse bound. The fixed \(p\) records in this formula are distinct from the positive-pin thermal-label record in (11).

Finally \(c_N=3(N-2)/(N^2-1)<3/N\) for \(N\ge3\), so \(b=3\) covers both endpoints \(0,-c_N\). Equations (11) and (15) give separate costs bounded by constants times \(1+w_N\), and hence
\[
\frac{D_{\rm rec,0}}{N(N-2)},\quad
\frac{D_{\rm rec,u(-c_N)}}{N(N-2)},\quad
\frac{D(\Pi_0\Vert\Pi_{-c_N})}{N(N-2)},\quad
\frac{D(\Pi_{-c_N}\Vert\Pi_0)}{N(N-2)}
=O_{m,I,\kappa}(N^{-3/2}).
\tag{16}
\]
Each allowance is summable. This verifies both budgets, including a direct translated input-record comparison, without chaining relative entropies.

## Scope check

Every retained physical branch, reference state, and countable label quantity is finite in the sense required by the source. Singlet support and parity preservation are established. They do not imply commutation with individual corner-charge projectors or a product channel across a color cut. The source correctly requires a fresh corner entropy/charge transfer argument, keeps the first-order heat change and remaining quartic terms separate, and does not infer the original unpinned susceptibility, pressure limit, mass removal, or the low-temperature coefficient.

The conditional finite-width bridge is proved, while its sharper initial-Gibbs premise remains open. No additional order-one work claim is needed for the passed summability theorem. All source equations and all proof-scope paragraphs pass the complete independent review.
