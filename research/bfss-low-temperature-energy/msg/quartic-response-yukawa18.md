# Quartic response and Yukawa contraction

The exact Hessian stress admits a physical Gauss reduction: its positive part is the antisymmetric spatial array of color brackets, while the symmetric traceless array has a favorable sign. The Yukawa derivative contraction can be absorbed with an \(O(N^4)\) remainder in the weighted force identity. The additional radial kinetic cross term can be bounded by the same antisymmetric stress plus another \(O(N^4)\) term. These statements isolate the remaining stress more precisely, but do not prove the requested \(O(N^4)\) response moment.

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [response task](quartic-response-task18.md), [corner variance derivation](quartic-corner-variance-derivation18.md), and [mixed moment proof](quartic-corner-moment18.md). The earlier [cubic current calculation](single-trace-current-response18.md), [physical stress calculation](single-trace-stress-response18.md), [current Casimir check](pinned-yukawa-current-casimir-check18.md), and [force check](quartic-force-check18.md) supply conventions and distinguish the present calculation from the earlier single-trace probe. This note concerns the original complete singlet Gibbs state at fixed positive mass and inverse temperature in a compact positive interval.

## Hessian

Put \(d=N^2-1\), \(L=9d\), \(p_I^a=-i\partial_{x_I^a}\), and

\[
\begin{gathered}
H=-\frac{\Delta}{2N}+V+M+F,
\qquad M=\frac{Nm^2}{2}R^2,
\qquad V=\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2,\\
G_I=\nabla_I V=N\sum_J[X_J,[X_J,X_I]],
\qquad F=\sum_{I,a}x_I^aJ_I^a,\\
J_I^a=\frac i2 f^{abc}\Gamma^I_{\alpha\beta}
\psi_\alpha^b\psi_\beta^c,
\qquad R^2=\sum_I\operatorname{Tr}X_I^2.
\end{gathered}
\tag{1}
\]

All spatial pair sums are ordered. The exact Hessian acting on a traceless Hermitian variation \(Z\) is

\[
(\operatorname{Hess}V\,Z)_I
=N\sum_J\bigl([Z_J,[X_J,X_I]]+[X_J,[Z_J,X_I]]+[X_J,[X_J,Z_I]]\bigr).
\tag{2}
\]

Equivalently, differentiating each commutator square twice gives

\[
\begin{aligned}
\langle Z,\operatorname{Hess}V\,Z\rangle
={}&\frac N2\sum_{I,J}\|[Z_I,X_J]+[X_I,Z_J]\|_{\rm HS}^2\\
&+N\sum_{I,J}\operatorname{Re}\operatorname{Tr}
\bigl([X_I,X_J]^*[Z_I,Z_J]\bigr).
\end{aligned}
\tag{3}
\]

The second term has no fixed sign. For instance, embed trace-orthonormal Pauli generators \(t_1,t_2\) and take \(X_1=s t_1\), \(X_2=s t_2\). Along \(Z_1=t_1\), \(Z_2=-t_2\), the potential is \(N(s^2-t^2)^2\), whose second derivative at zero is negative.

The trace of \(\operatorname{ad}_X^2\) on traceless Hermitian matrices is \(2N\operatorname{Tr}X^2\). The \(J=I\) term in the derivative of \(G_I\) vanishes as a whole, leaving eight spatial directions. Consequently

\[
\Delta V=16N^2R^2,
\qquad \Delta^2V=288N^2d.
\tag{4}
\]

These identities include the trace projection and the original factor \(N\) in the potential.

## Contracted color bracket

Define Hermitian first-order operators and the bosonic color charge by

\[
U_{IJ}^a=f^{abc}x_I^b p_J^c,
\qquad Q_B^a=\sum_I U_{II}^a,
\qquad C_B=\sum_a(Q_B^a)^2.
\tag{5}
\]

The coefficients have zero coordinate divergence, so each \(U_{IJ}^a\) is symmetric on the compact smooth core. A matrix commutator must retain its central term:

\[
[X_I,P_J]=i\sum_a U_{IJ}^a t^a
+i\delta_{IJ}\frac dN\mathbf1,
\qquad
\sum_{I,J}\operatorname{Tr}[X_I,P_J]^*[X_I,P_J]
=\sum_{I,J,a}(U_{IJ}^a)^2+\frac{9d^2}{N}.
\tag{6}
\]

Thus the raw matrix commutator cannot silently replace the normally ordered color bracket. Put

\[
\mathscr A=\sum_{I,J,a}(U_{IJ}^a)^2,
\qquad
\mathscr C=\sum_{I,J,a}U_{IJ}^aU_{JI}^a.
\]

The full contraction is the exact quadratic-form identity

\[
\boxed{\quad
\frac1N p\cdot\operatorname{Hess}V\cdot p
=\mathscr A+C_B-2\mathscr C.
\quad}
\tag{7}
\]

Here and below left and right scalar-coordinate momenta define the quadratic form, so the formula also applies to complex fermion-valued wavefunctions by polarization. To derive its principal symbol, use the real Lie bracket \((u\times v)^a=f^{abc}u^bv^c\). The first term of (3), divided by \(N\), is \(\mathscr A-\mathscr C\). Invariance of the color inner product and Jacobi give

\[
\sum_{I,J}(x_I\times x_J)\cdot(z_I\times z_J)
=\left|\sum_I x_I\times z_I\right|^2
-\sum_{I,J}(x_I\times z_J)\cdot(x_J\times z_I).
\tag{8}
\]

This supplies \(C_B-\mathscr C\). The same identity applied directly to the momentum vectors in the quadratic form proves (7), without an operator-ordering assumption.

There is also a useful independent ordering check. Let \(D_0=x\cdot p\), and use colons for placing all scalar coordinates to the left of all scalar momenta. The Casimir contraction \(f^{abc}f^{ace}=-2N\delta_{be}\) gives

\[
\begin{gathered}
\mathscr A=:\mathscr A:+2iND_0,
\qquad C_B=:C_B:+2iND_0,
\qquad \mathscr C=:\mathscr C:+18iND_0,\\
\frac1N p\cdot\operatorname{Hess}V\cdot p
=\frac1N:(p\cdot\operatorname{Hess}V\cdot p):-32iND_0.
\end{gathered}
\tag{9}
\]

The last drift is precisely \(-i\nabla\Delta V\cdot p/N\). No additional scalar occurs in (7).

For comparison with a symmetrized matrix cross term, define

\[
\begin{gathered}
\mathscr D_0=-\sum_{I,J}\operatorname{Tr}[X_I,X_J][P_I,P_J],
\qquad \mathscr D_s=\frac12(\mathscr D_0+\mathscr D_0^*),\\
C_B-\mathscr C=\mathscr D_0-16iND_0
=\mathscr D_s+72Nd,\\
\frac1N p\cdot\operatorname{Hess}V\cdot p
=\mathscr A+2\mathscr D_s-C_B+144Nd.
\end{gathered}
\tag{10}
\]

In \(\mathscr D_0\) all coordinate factors precede the scalar derivatives. The scalar in (10) is necessary: it follows from \(D_0^*=D_0-iL\). This is why the symmetric matrix cross convention has a different apparent constant from the scalar-coordinate quadratic-form convention.

## Physical Gauss reduction

Let

\[
Q_F^a=-\frac i2f^{abc}\sum_\alpha\psi_\alpha^b\psi_\alpha^c,
\qquad C_F=\sum_a(Q_F^a)^2.
\]

The full Gauss equation is \((Q_B^a+Q_F^a)\psi=0\). It yields the norm identity \(\sum_a\|Q_B^a\psi\|^2=\langle C_F\rangle_\psi\), not separate vanishing of either charge. Split the bracket array into its antisymmetric part and symmetric traceless part:

\[
\begin{gathered}
a_{IJ}^b=\frac{U_{IJ}^b-U_{JI}^b}{2},
\qquad s_{IJ}^b=\frac{U_{IJ}^b+U_{JI}^b}{2},
\qquad s_{0,IJ}^b=s_{IJ}^b-\frac{\delta_{IJ}}9 Q_B^b,\\
\boxed{\quad
\frac1N\langle p\cdot\operatorname{Hess}V\cdot p\rangle_\psi
=3\sum_{I,J,b}\|a_{IJ}^b\psi\|^2
-\sum_{I,J,b}\|s_{0,IJ}^b\psi\|^2
+\frac89\langle C_F\rangle_\psi.
\quad}
\end{gathered}
\tag{11}
\]

The finite fermion factor consists, as a color representation, of eight complex adjoint exterior factors. The weight argument from the current Casimir check gives highest weights \(\lambda\le16\rho\). Since \(\|\rho\|^2=Nd/12\),

\[
C_F\le C(16\rho)\mathbf1
=288\|\rho\|^2\mathbf1=24Nd\,\mathbf1.
\tag{12}
\]

Thus the Gauss contribution in (11) is \(O(N^3)\). It does not control the remaining antisymmetric array. Already at the principal-symbol level, the momentum choice \(z_I=t x_I\) has \(\sum_I x_I\times z_I=0\), while its Hessian contraction is \(12t^2V\). This example refutes a purely algebraic bound of the full Hessian stress by the Gauss Casimir; it is not a statement about the actual Gibbs law.

## Physical Ward identity

For a real equivariant coordinate field \(Y\), the symmetrized generator is \(A_Y=(Y\cdot p+p\cdot Y)/2\). On the smooth physical core,

\[
i[H,A_Y]
=\frac1N p\cdot\operatorname{sym}(DY)\cdot p
-\frac1{4N}\Delta\operatorname{div}Y
-Y\cdot\nabla(V+M+F).
\tag{13}
\]

The two fields used here are \(Y=G\) and \(Y=R^2G\). Their complete differential operators are gauge invariant. In particular no scalar-coordinate momentum is separately inserted into a physical heat trace.

Here is a cutoff justification on the actual physical space. Choose a smooth radial cutoff \(\chi(R/L_0)\), equal to one near zero, and replace \(Y\) by \(Y_{L_0}=\chi(R/L_0)Y\). Its flow is a compactly supported smooth change of coordinates with the genuine Jacobian half-density; equivariance makes it commute with the full gauge action. A physical energy eigenvector is locally smooth by elliptic regularity for the finite matrix polynomial potential. Its image under \(A_{Y_{L_0}}\) is therefore a compactly supported smooth physical vector. The weak eigenvalue equation and integration by parts prove the zero expectation of (13) at every fixed cutoff.

The cutoff can be removed in these identities. For an energy eigenvector \(H\psi=E\psi\), write \(\mu_p=\langle R^{2p}\rangle_\psi\) and \(C_N=32d/m^2\). The radial multiplier proof and the kinetic product rule give

\[
\begin{aligned}
K_p(\psi)&:=\frac1{2N}\int R^{2p}|\nabla\psi|^2\\
&=T[R^p\psi]+\frac{p(L+p-2)}{2N}\mu_{p-1}\\
&\le(E+C_N)\mu_p
+\frac{p(L+2p-2)}{2N}\mu_{p-1}.
\end{aligned}
\tag{14}
\]

The required integration by parts is first performed with radial cutoffs; the already established neighboring radial moments justify its limit. In particular the Gibbs means of \(K_1,K_2\) are \(O(N^3),O(N^4)\). The derivatives of \(Y\) have growth at most \(c_N R^2\) or \(c_N R^4\), respectively, for a finite rank-dependent constant \(c_N\), and all cutoff errors in the kinetic term are dominated by these weighted gradient integrals. The multiplication terms are bounded by the established radial and mixed moments. The third derivatives of the cutoff field in \(\Delta\operatorname{div}Y_{L_0}\) are bounded by a fixed-rank constant times \(1+R^2\). Their tail terms vanish by dominated convergence. This proves the cutoff-free identities eigenvector by eigenvector and then under the full physical Gibbs average.

Put \(B=G\cdot\nabla F=\sum_{I,a}G_I^aJ_I^a\). Equations (4) and (13) yield

\[
\begin{gathered}
\langle |G|^2+4Nm^2V+B\rangle_\rho
=\frac1N\langle p\cdot\operatorname{Hess}V\cdot p\rangle_\rho-72Nd,\\
\operatorname{sym}D(R^2G)
=R^2\operatorname{Hess}V+x\otimes G+G\otimes x,\\
\operatorname{div}(R^2G)=16N^2R^4+8V,
\qquad
\Delta\operatorname{div}(R^2G)=64N^2(L+4)R^2,\\
\boxed{\quad
\langle R^2|G|^2+4Nm^2R^2V+R^2B\rangle_\rho
=\mathcal T_2-16N(L+4)\langle R^2\rangle_\rho,
\quad}\\
\mathcal T_2=\frac1N\langle p\cdot
\operatorname{sym}D(R^2G)\cdot p\rangle_\rho.
\end{gathered}
\tag{15}
\]

The quantum correction and the mass term in the weighted identity are both \(O(N^4)\). They have the displayed opposite sides and cannot be replaced by a classical equipartition formula.

Define weighted stresses as quadratic forms, rather than products of noncommuting operators:

\[
\begin{gathered}
\mathcal A_2(\psi)=\int R^2\sum_{I,J,b}|a_{IJ}^b\psi|^2,
\qquad
\mathcal S_2(\psi)=\int R^2\sum_{I,J,b}|s_{0,IJ}^b\psi|^2,\\
\mathcal J_2(\psi)=\frac2N
\operatorname{Re}\langle x\cdot p\,\psi,G\cdot p\,\psi\rangle,\\
\boxed{\quad
\mathcal T_2
=3\overline{\mathcal A}_2-\overline{\mathcal S}_2
+\frac89\langle R^2C_F\rangle_\rho
+\overline{\mathcal J}_2.
\quad}
\end{gathered}
\tag{16}
\]

Bars denote the Gibbs eigenstate average. To obtain (16), apply the polarized algebra (8) to the coordinate momentum vectors at each point, multiply its quadratic form by \(R^2\), and use the full Gauss equation. There is no extra ordering constant. The fermion Casimir contribution is now \(O(N^4)\).

## Yukawa contraction

For an arbitrary traceless Hermitian nine-tuple \(Z\), let \(F(Z)=\sum z_I^aJ_I^a\). In the quadratic CAR representation its antisymmetric one-particle matrix \(\mathsf M_Z\) satisfies

\[
\|\mathsf M_Z\|_{\rm HS}^2=32N|Z|^2,
\qquad
\|F(Z)\|=\frac14\|\mathsf M_Z\|_1,
\qquad
\|F(Z)\|^2\le32Nd\,|Z|^2.
\tag{17}
\]

The final inequality uses the complete \(16d\)-dimensional Majorana one-particle space. Applying it to \(Z=G(X)\) proves, for every \(\epsilon>0\), the two-sided multiplication-operator bounds

\[
\begin{gathered}
\pm B\le\epsilon|G|^2+\frac{8Nd}{\epsilon}\mathbf1,\\
\boxed{\quad
\pm R^2B\le\epsilon R^2|G|^2
+\frac{8Nd}{\epsilon}R^2\mathbf1.
\quad}
\end{gathered}
\tag{18}
\]

The weighted remainder has actual Gibbs mean \(O(N^4)\). The older bound \(\sum_{I,a}(J_I^a)^2\le240Nd\) also permits absorption but has a larger constant. No fixed sign of \(B\) follows from CAR: at any configuration with \(G\ne0\), this nonzero quadratic fermion operator has zero fermionic trace and both signs. This statement concerns its pointwise spectrum, not a substitute for a physical Gibbs expectation.

There is a further physical one-sided bound. Set \(A_J=x_J^aQ_F^a\). Each \(A_J\) is invariant under the full gauge action. Equivariance of the Yukawa linear map gives the exact identity

\[
\begin{gathered}
B=N\sum_J[A_J,[A_J,F]],\\
\sum_J[hA_J,[T,hA_J]]
=\frac1N\left(8h^2C_F+
\left((h')^2+\frac{2hh'}R\right)\sum_JA_J^2\right)
\quad\text{on physical vectors}.
\end{gathered}
\tag{19}
\]

Here \(h=h(R)\) is a real smooth radial function. Before imposing Gauss, the term \(8h^2C_F\) is \(h^2(9C_F+Q_B\cdot Q_F)\); this explains the coefficient eight and prevents a spurious separate fermionic-singlet assumption.

For compactly supported smooth \(h\), each \(hA_J\) is bounded and preserves the physical form domain. The physical spectral sum of \([hA_J,[H,hA_J]]\) is nonnegative: paired energy eigenvalues have coefficient \((p_n-p_m)(E_m-E_n)\ge0\). Its absolute convergence follows from form boundedness of this multiplier and the finite thermal energy. Scalar \(V,M\) commute with it. Take radial cutoffs tending to \(h=1\), or regularized \(h=\sqrt{R^2+\delta^2}\) followed by cutoff removal and \(\delta\downarrow0\). The radial sixth moment dominates \(B\) and \(R^2B\); the right-hand side is dominated by a fixed-rank constant times \(1+R^2\). Thus

\[
\begin{gathered}
\langle B\rangle_\rho\le8\langle C_F\rangle_\rho\le192Nd,\\
\langle R^2B\rangle_\rho
\le8\langle R^2C_F\rangle_\rho+3\sum_J\langle A_J^2\rangle_\rho
\le264Nd\langle R^2\rangle_\rho.
\end{gathered}
\tag{20}
\]

The last step uses \(\sum_JA_J^2\le R^2C_F\). These are upper bounds on \(B\); the force identity requires control of the adverse \(-B\), so (20) alone does not close it. The two-sided absorption in (18) remains the useful estimate for that purpose.

## Radial cross term

The radial cross term in (16) introduces no separate uncontrolled stress. Define

\[
K_V(\psi)=\frac1{2N}\int V|\nabla\psi|^2.
\]

The established \(\sqrt V\,\psi\) form-domain argument first makes this integral finite by the kinetic product rule. Pairing the eigenvalue equation with \(V\psi\), or using regularized square-root multipliers, gives

\[
\begin{gathered}
K_V(\psi)+\langle V(V+M+F)\rangle_\psi
=E\langle V\rangle_\psi+\frac1{4N}\langle\Delta V\rangle_\psi,\\
\boxed{\quad
K_V(\psi)\le(E+C_N)\langle V\rangle_\psi
+4N\langle R^2\rangle_\psi,
\qquad \overline K_V=O(N^4).
\quad}
\end{gathered}
\tag{21}
\]

The first identity is justified by the mixed hierarchy: \(V\psi\) lies in the physical form domain, and every multiplication term is integrable. Its real kinetic pairing is \(K_V-\langle\Delta V\rangle/(4N)\). For the inequality use the pointwise bound \(V+M+F\ge-C_N\). The Gibbs estimate follows from \(\langle V\rangle_\psi\le E+C_N\), the spectral second moment, and the radial second moment. No product of noncommuting operator inequalities is used.

Put \(c_{IJ}^a=f^{abc}x_I^bx_J^c\). The derivative of the quartic gives

\[
\begin{gathered}
G\cdot p=N\sum_{I,J,a}c_{IJ}^a a_{IJ}^a,
\qquad
\sum_{I,J,a}(c_{IJ}^a)^2=\frac{4V}{N},\\
|G\cdot p\,\psi|^2
\le4NV\sum_{I,J,a}|a_{IJ}^a\psi|^2,\\
\boxed{\quad
|\mathcal J_2(\psi)|
\le\eta\,\mathcal A_2(\psi)
+\frac8\eta K_V(\psi)
\qquad(\eta>0).
\quad}
\end{gathered}
\tag{22}
\]

The last line follows from \(|x\cdot p\,\psi|\le R|\nabla\psi|\), Cauchy–Schwarz in the color and spatial array, and scalar Young. Its Gibbs remainder is \(O(N^4)\), while the first term only modifies the coefficient of the already identified antisymmetric stress.

## Remaining estimate

Combining (15), (16), (18), and (22), and discarding only the nonpositive mass and quantum-correction contributions after moving them to the right, gives for \(0<\epsilon<1\) and \(\eta>0\)

\[
\boxed{\quad
(1-\epsilon)\langle R^2|G|^2\rangle_\rho
\le(3+\eta)\overline{\mathcal A}_2
-\overline{\mathcal S}_2
+\frac89\langle R^2C_F\rangle_\rho
+\frac8\eta\overline K_V
+\frac{8Nd}{\epsilon}\langle R^2\rangle_\rho.
\quad}
\tag{23}
\]

Every term on the right other than the signed bracket-stress combination has a proved \(O(N^4)\) upper bound. In particular an \(O(N^4)\) bound on \(\overline{\mathcal A}_2\) would suffice, and one can retain the favorable \(-\overline{\mathcal S}_2\) when seeking a weaker sufficient estimate. The separate weighted kinetic estimate (14) supplies only \(\overline{\mathcal A}_2=O(N^5)\). The Gauss constraint does not improve that estimate by itself.

Finally the corner response obeys

\[
\operatorname{Tr}K_0^2
\le R^2|G|^2,
\qquad
K_0=\frac12\sum_I\{X_I,G_I\}-\frac{4V}{N}\mathbf1.
\tag{24}
\]

Thus (23) identifies a sufficient physical stress estimate for the desired response bound. It is not an equivalence between that stronger force estimate and the response moment, and it does not establish either improved moment. All intermediate states used in the Ward and thermal double-commutator arguments remain in the prescribed physical space. No classical integration-by-parts replacement, charged-sector Gibbs comparison, or omitted normal-ordering constant is used.

## Check

Two existing independent checkers derived the Hessian contraction and its Gauss decomposition, including the central matrix-commutator term and the symmetric cross constant. One checked the identities symbolically in an exact two-color example; these checks supplement the algebraic derivation. The radial cross estimate and the \(K_V\) bound were independently derived by a checker and the synthesis author. The physical current double-commutator and its weighted coefficient three were independently checked twice.

The author, synthesis author, and two independent checkers each read this complete note, all twenty-four equations and all proof paragraphs, and passed it. A notation correction after (14) distinguishes the generic derivative constant \(c_N\) from the fixed Hamiltonian constant \(C_N\). The final source passes the scoped equation-tag, mathematical-delimiter, environment, local-link, control-character, and whitespace checks. This message is frozen after those completed audits; no existing source, status, journal, or commit was changed.
