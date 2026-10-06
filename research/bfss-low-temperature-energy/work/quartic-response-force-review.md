# Quartic response force review

This canonical source preserves every mathematical expression and proof from the frozen [independent review](../msg/quartic-response-force-review18.md). Only this provenance paragraph and relative links were adjusted. The [completion record](../msg/quartic-response-completion18.md) records the canonical comparison and closeout.

The [force reduction](quartic-response-force.md) passes independent review of all twenty numbered displays and all prose. It proves exact physical Ward and Gauss identities, controls the extra weighted cross term, and transfers an unweighted force estimate to the weighted target using the actual Gibbs radial tail. It does not prove the missing improved stress estimate. The implication from force control to the matrix response is sufficient only; the equivalence between the matrix response and Haar variance is supplied by the existing variance theorem.

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), and [response task](../msg/quartic-response-task18.md). The complete [Ward source](../msg/quartic-response-ward18.md), [color and Yukawa source](../msg/quartic-response-yukawa18.md), [thermal source](../msg/quartic-response-thermal18.md), [mixed moment source](../msg/quartic-corner-moment18.md), [canonical variance source](quartic-corner-variance.md), and [radial core source](radial-core-reduction.md) were also read. The present review independently checks the new force argument and its use of those inputs. The radial source's exact original-state tail and constants were checked against its heat-kernel and singlet-trial derivation; its separate Dirichlet approximation theorem is not needed here.

## Equation audit

Each row refers to the numbering in the force reduction. All rows pass.

| Equation | Independent finding |
| --- | --- |
| (1) | The kinetic coefficient, positive mass, complete Yukawa term, and original full-singlet Gibbs trace agree with the fixed prescription. |
| (2) | Quartic homogeneity gives \(\operatorname{Tr}K=4V\), so the scalar subtraction defining \(K_0\) is correct. |
| (3) | The variance equivalence uses the actual eighth radial moment and fixed nonzero deletion. The response-to-force inequality and both elementary potential bounds retain the original factor \(N\). |
| (4) | The symmetric derivative of \(R^2G\) has exactly the two cross tensors displayed. The forms are signed and finite, rather than pointwise positive. |
| (5) | The compact physical flow and weighted derivative domination justify cutoff removal. The quantum coefficients are \(72Nd\) and \(16N(D+4)\langle R^2\rangle\). |
| (6) | The full quadratic CAR norm gives the Young remainder \(8Nd/\varepsilon\), with the appropriate radial weight. |
| (7) | Taking \(\varepsilon=1/2\) gives \(56,88\) and \(8d+4,10d+4\), proving actual thermal positivity of both signed stresses. |
| (8) | The two equivalences pair each force with its own stress. The mixed moments control the remaining mass and absorption terms at the stated orders. |
| (9) | The color brackets have zero scalar-coordinate divergence. The spatial trace, antisymmetric part, and symmetric traceless part are normalized correctly. |
| (10) | The real coefficient identity gives the complete Hessian contraction. Polarization and divergence-free integration justify its use on spinor gradients; normal ordering adds the same drift on both sides. |
| (11) | Orthogonal spatial decomposition gives the coefficients \(3,-1,8/9\). Complete Gauss replaces only the trace charge norm by \(C_F\); \(C_F\le24Nd\) leaves the antisymmetric array uncontrolled. |
| (12) | Multiplying the pointwise coefficient identity by \(R^2\) produces no extra ordering scalar. The displayed real cross form supplies precisely the missing two tensors. |
| (13) | The exact force contraction against the antisymmetric array gives the Young coefficient \(8/\varepsilon\). The remainder is the actual \(V\)-weighted kinetic energy. |
| (14) | The square-root multiplier IMS and kinetic product identities cancel the gradient-square term. The remaining Laplacian coefficient is \(4N\langle R^2\rangle\). |
| (15) | The tail is the original physical Gibbs probability bound, with exactly the canonical source's \(q_{\beta,m}\) and \(C_0(\beta,m)\). |
| (16) | Compact positive inverse temperature makes \(C_*\) finite and \(a_*\) strictly positive. The positive part of \(C_0\) handles either sign uniformly. |
| (17) | Layer-cake integration gives the coefficients \(1,4,12,24,24\) in the explicit fourth tail moment. |
| (18) | The core costs \(KN U_0\); the exterior pointwise bound is \(8N^6S^4\). The resulting tail remainder is uniform in the inverse-temperature interval. |
| (19) | Each arrow has its justified direction. The force criterion is not asserted necessary for the response or variance target. |
| (20) | The invariant multipliers \(V\) and \(RV\) admit physical form double commutators. The weighted gradient identity contributes exactly \(9\langle V^2\rangle\). |

## Physical domain

The required kinetic domination is derived on physical energy eigenvectors; it is not a product of a radial mean and a kinetic mean. In the Ward notation, let \(\mu_j=\langle R^{2j}\rangle_\psi\) and \(P_j(\psi)=\int R^{2j}|\nabla\psi|^2\). The scalar multiplier lemma first puts \(R^j\psi\) in the form domain and therefore makes \(R^j\nabla\psi\) square integrable. A compact radial test then gives

\[
P_j(\psi)
\le2N(E+C_N)\mu_j
+j(D+2j-2)\mu_{j-1},
\qquad
\sum_b p_bP_j(\psi_b)=O_{j,m,I}(N^{j+3}).
\tag{1}
\]

The last term is omitted at \(j=0\). The eigenvector radial envelope and Gibbs spectral moments justify the last order. Thus the compact approximants to \(G\) and \(R^2G\) have integrable kinetic envelopes proportional to \(R^2|\nabla\psi|^2\) and \(R^4|\nabla\psi|^2\), respectively.

Their flows are gauge equivariant, act with the actual Jacobian half-density, and preserve the complete physical form domain. The compact-field Gibbs variation is legitimate. The scalar quantum terms are also dominated: direct differentiation gives

\[
\begin{gathered}
\Delta V=16N^2R^2,
\qquad \Delta^2V=288N^2d,\\
\operatorname{div}(R^2G)=16N^2R^4+8V,
\qquad
\Delta\operatorname{div}(R^2G)=64N^2(D+4)R^2.
\end{gathered}
\tag{2}
\]

The compact Ward correction is \(-(4N)^{-1}\Delta\operatorname{div}Y\). Moving it to the stress side gives precisely the positive correction terms in force (5). The full radial cutoff derivative formula in the Ward source controls every derivative of the cutoff, including its third derivative; no unbounded commutator trace is substituted for this limiting argument.

## Color contraction

For a real commuting tangent tuple \(z\), define \(u_{IJ}=x_I\times z_J\), \(q=\sum_Iu_{II}\), and let \(a,s_0\) denote its spatially antisymmetric and symmetric traceless parts. The invariant inner product and Jacobi identity give

\[
\begin{aligned}
\frac1N D^2V_X[z,z]
&=\sum_{I,J}|u_{IJ}|^2+|q|^2
-2\sum_{I,J}u_{IJ}\cdot u_{JI}\\
&=3\sum_{I,J}|a_{IJ}|^2
-\sum_{I,J}|s_{0,IJ}|^2+\frac89|q|^2.
\end{aligned}
\tag{3}
\]

For example the second commutator-variation term is
\(\sum_{I,J}(x_I\times x_J)\cdot(z_I\times z_J)=|q|^2-\sum_{I,J}u_{IJ}\cdot u_{JI}\); the first supplies the remaining difference. Equation (3) is an identity of real symmetric coefficient matrices. Complex polarization therefore applies it to each fermion-valued gradient, pointwise before integration. This verifies the physical quadratic form without treating differential operators as commuting variables.

There is an independent ordering check. With \(D_0=X\cdot p\), \(\mathscr A=\sum U_{IJ}^2\), and \(\mathscr C=\sum U_{IJ}U_{JI}\), the source's normal ordering convention gives

\[
\mathscr A=:\mathscr A:+2iND_0,
\qquad Q_B^2=:Q_B^2:+2iND_0,
\qquad \mathscr C=:\mathscr C:+18iND_0.
\tag{4}
\]

Thus their combination has drift \(-32iND_0\), agreeing with \(-i\nabla\Delta V\cdot p/N\). No scalar is missing from the quadratic-form convention. The related matrix commutator does have its central term \(i\delta_{IJ}(d/N)\mathbf1\); its summed square contributes \(9d^2/N\). The separate symmetric matrix cross convention in the Yukawa source correspondingly has the checked constants \(72Nd\) and \(144Nd\). These conventions are not interchanged in the main note.

On physical vectors \(Q_B\psi=-Q_F\psi\). This is a norm relation for the full charge, not separate annihilation by the bosonic and fermionic charges. The complete fermion representation has highest weights bounded by \(16\rho\); the stated normalization yields \(C(16\rho)=288\|\rho\|^2=24Nd\). This proves the order of the trace term in force (11), while leaving the positive antisymmetric array. Dropping the negative symmetric term is valid for an upper bound, but the resulting positive estimate remains unproved at the desired rank order.

## Current and cross estimate

The full Yukawa norm applies pointwise to the equivariant tuple \(G(X)\). For \(a=0,1\), scalar Young gives

\[
R^{2a}\|F(G)\|
\le\varepsilon R^{2a}|G|^2
+\frac{8Nd}{\varepsilon}R^{2a}.
\tag{5}
\]

It is the absorption remainder in (5), rather than an already improved two-sided current expectation, that has the required unconditional rank order. This distinction is correctly stated in the final main prose.

The additional physical matrix-multiplier check in the Yukawa source also passes. For \(A_J=x_J^aQ_F^a\), equivariance gives \(F(G)=N\sum_J[A_J,[A_J,F]]\). The kinetic double commutator contains \(h^2(9C_F+Q_B\cdot Q_F)\) before Gauss and \(8h^2C_F\) after it. The other term is \(((h')^2+2hh'/R)\sum_JA_J^2\), giving coefficient three at \(h=R\). Its physical spectral positivity bounds the current from above; it does not replace the two-sided absorption needed to bound the force.

To check the cross remainder, let \(f=\sqrt V\), initially regularized and radially cut off. The two relevant form identities are

\[
\begin{aligned}
q_H[f\psi]
&=E\langle V\rangle_\psi
+\frac1{2N}\langle|\nabla f|^2\rangle_\psi,\\
K_V(\psi)
&=T[f\psi]+\frac1{4N}\langle\Delta V\rangle_\psi
-\frac1{2N}\langle|\nabla f|^2\rangle_\psi\\
&\le(E+C_N)\langle V\rangle_\psi+4N\langle R^2\rangle_\psi.
\end{aligned}
\tag{6}
\]

The first two lines cancel the potentially troublesome gradient square. The mixed hierarchy justifies the limiting multipliers and all weighted potential terms. In particular \(V\psi\) also belongs to the physical form domain, so the equivalent weak-eigenvalue calculation in the source is legitimate. Gibbs averaging gives \(\mathcal K_V=O(N^4)\) using the spectral second moment, rather than squaring an operator form inequality.

With \(c_{IJ}=x_I\times x_J\), differentiation of the ordered quartic sum gives

\[
G\cdot p=N\sum_{I,J}c_{IJ}\cdot\mathsf A_{IJ},
\qquad
\sum_{I,J}|c_{IJ}|^2=\frac{4V}{N},
\qquad
|G\cdot p\psi|^2
\le4NV\sum_{I,J,a}|\mathsf A_{IJ}^a\psi|^2.
\tag{7}
\]

Combining (7) with \(|X\cdot p\psi|\le R|p\psi|\), the absolute cross integrand is bounded by \(4\sqrt2\,uv\), where \(u=R(\sum|\mathsf A\psi|^2)^{1/2}\) and \(v=\sqrt{V/(2N)}|p\psi|\). Hence

\[
|\mathcal C|
\le\varepsilon\mathfrak a_1+
\frac8\varepsilon\mathcal K_V.
\tag{8}
\]

This verifies the exact constant in force (13). It controls the cross term conditional on the same positive antisymmetric array, rather than assuming that the full signed weighted stress is nonnegative pointwise.

## Uniform radial transfer

The canonical radial source uses the oscillator lower comparison with \(\Omega=m/\sqrt2\) and the physical Gaussian trial energy \(d e_0(m)\). Its constants are

\[
\begin{gathered}
e_0(m)=\frac{27}{4}+\frac{9m^2}{8},
\qquad q_{\beta,m}=\Omega\tanh(\beta\Omega/2),\\
C_0(\beta,m)=8\log2+\frac{32\beta}{m^2}
+\beta e_0(m)+\frac92\log2
-9\log\bigl(2\sinh(\beta\Omega/2)\bigr).
\end{gathered}
\tag{9}
\]

The fermion dimension gives \(8\log2\), the oscillator comparison shift gives \(32\beta/m^2\), and the half-exponent Gaussian tail gives \((9/2)\log2\). Thus force (15) retains the actual physical tail and its normalization. Neither a trial position law nor a Dirichlet exterior trace is substituted for that probability.

With the force note's \(C_*\), \(a_*\), \(K\), \(\theta\), and \(S=R^2/N\), one has \(dC_0\le N^2C_*\). Therefore, uniformly for \(\beta\in I\),

\[
\begin{aligned}
\Pr(S\ge u)&\le e^{-\theta N^2}e^{-a_*N^2(u-K)},\\
\langle S^4\mathbf1_{\{S\ge K\}}\rangle
&\le e^{-\theta N^2}
\left(K^4+\frac{4K^3}{b}+\frac{12K^2}{b^2}
+\frac{24K}{b^3}+\frac{24}{b^4}\right),
\qquad b=a_*N^2,\qquad u\ge K.
\end{aligned}
\tag{10}
\]

The polynomial follows by adding the boundary term \(K^4\Pr(S\ge K)\) to \(4\int_K^\infty u^3\Pr(S\ge u)\,du\). The scalar threshold \(K\) in this section is the radial cutoff constant, not the response matrix from force (2).

On the core \(R^2\le KN\), the weighted force is at most \(KN|G|^2\). On the exterior, the elementary bounds in force (3) give \(R^2|G|^2\le8N^2R^8\). Consequently

\[
U_1\le KN U_0+
8N^6D_4(K,a_*N^2)e^{-\theta N^2}.
\tag{11}
\]

The second term is smaller than every inverse power of \(N\) with constants uniform on the fixed inverse-temperature interval. This proves the exact endpoint transfer \(U_0=O(N^3)\Rightarrow U_1=O(N^4)\). It does not require a strengthened mixed moment or an unjustified Hölder endpoint. All constants still depend on the fixed positive mass.

## Scope

The two valid physical scalar form identities are

\[
\langle[V,[H,V]]\rangle=\frac{U_0}{N},
\qquad
\langle[RV,[H,RV]]\rangle
=\frac{U_1+9\langle V^2\rangle}{N}.
\tag{12}
\]

They follow from the scalar radial multiplier lemma and an absolutely convergent sum over physical eigenstates. No physical operator-domain assertion for \(V\psi\) or \(RV\psi\) is required beyond the proved form-domain statements. The thermal source's Kubo–Mori normalization and inequality directions are correctly retained. Individual color-coordinate operators would require charged intermediate states, whereas the invariant norm arrays in the Gauss calculation are evaluated directly on physical wavefunctions and introduce no such thermal trace.

The unresolved sufficient estimate is the upper bound \(3\mathfrak a_0-\mathfrak s_0=O(N^3)\) in the actual original Gibbs state. The trace Casimir is already of that order, so this would imply the stress target, then the unweighted force target, and then the weighted force and response targets through (11). The reverse arrow from the matrix response to a force estimate is absent. Neither the mixed scalar hierarchy nor Gauss alone bounds the surviving positive array. The main note correctly claims a conditional reduction and exact identities, with no improved Gibbs rank bound, potential-pin transport, or full-sequence limit conclusion.

## Check status

The author and an existing independent reviewer each completed full reads of the main force note, all twenty Ward equations, all twenty-four Yukawa equations, and the entire radial source. Both independently passed the equations and domain arguments. The final main clarifications define the projector, eigenweights, and weighted kinetic moments, correctly describe dropping the negative symmetric term, and distinguish the current absorption remainder from the current. The final Yukawa clarifications distinguish a generic derivative-growth constant from the fixed Hamiltonian shift and refer to the full right-hand side of its last bound. All these prose changes were read back and passed. The author, the main source author, and the independent reviewer each read this complete review, all twenty audit rows, all twelve verification displays, and all prose; all passed, including the final TeX repairs. The final main check paragraph was also read back and passed. This review is frozen after those completed checks.
