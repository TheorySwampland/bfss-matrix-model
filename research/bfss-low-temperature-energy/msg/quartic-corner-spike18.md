# Quartic corner spike

The target corner-potential variance bound cannot follow from the established scalar moment scales as a theorem for arbitrary physical singlet states. The explicit configuration below has radius squared of order \(N\), potential of order \(N^2\), and centered adjacent-corner Haar variance asymptotic to \(2N^3\). A Gaussian-smoothed orbit construction turns it into a genuine physical singlet state with \(\langle H^2\rangle=O(N^4)\), \(\langle V^2\rangle=O(N^4)\), and \(\langle R^8\rangle=O(N^4)\), while its averaged corner variance is still of order \(N^3\). This state is not the prescribed Gibbs state. The example does not refute the proposed actual-Gibbs target or any limit in the original problem.

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [corner variance task](quartic-corner-variance-task18.md), and [corner coupling flow](../work/corner-coupling-flow.md). The response expansion and remainder used below are proved separately in the [corner variance derivation](quartic-corner-variance-derivation18.md). The complete [independent spike and physical-state check](quartic-corner-spike-check18.md) passes all twenty numbered equations, including the physical operator domain and the preserved variance after smoothing. Lacia read that review in full.

## Exact configuration

For \(N\ge4\), embed the following fixed matrices in the upper-left three coordinates, with zeros elsewhere:
\[
D_1=\operatorname{diag}(1,0,-1,0,\ldots),\qquad
D_2=\operatorname{diag}(0,1,-1,0,\ldots),\qquad
B=E_{12}+E_{21},\qquad J=E_{12}-E_{21}.
\tag{1}
\]
Set \(L=\sqrt N\), \(\mu_1=LD_1\), \(\mu_2=LD_2+B\), and \(\mu_I=0\) for \(I\ge3\). Every matrix is traceless Hermitian. Direct multiplication gives
\[
[\mu_1,\mu_2]=LJ,\qquad
R^2(\mu)=4N+2,\qquad V(\mu)=N^2,\qquad
G(\mu)=6N^2+8N.
\tag{2}
\]
Here \(G=\sum_{I,J}[\operatorname{Tr}X_I^2\operatorname{Tr}X_J^2-(\operatorname{Tr}X_IX_J)^2]\). The coefficient in \(V\) includes both ordered nonzero pairs.

Use the exact positive gradient \(\nabla_I V=N\sum_J[X_J,[X_J,X_I]]\), and introduce the Hermitian response
\[
K(X)=\frac12\sum_I\{X_I,\nabla_I V\},\qquad
K_0=K-\frac{4V}{N}I_N,\qquad \operatorname{Tr}K=4V.
\tag{3}
\]
For the configuration (2), the only nonzero gradient matrices are
\[
\nabla_1 V=NL^2B+2NL(E_{11}-E_{22}),\qquad
\nabla_2 V=NL^2B.
\]
Therefore
\[
\begin{gathered}
K(\mu)=N^{5/2}B+N^2(3E_{11}+E_{22}),\\
\operatorname{Tr}K(\mu)^2=2N^5+10N^4,\qquad
\operatorname{Tr}K_0(\mu)^2=2N^5+10N^4-16N^3.
\end{gathered}
\tag{4}
\]
The large off-diagonal response has trace zero. Replacing it by its trace would lose the leading variance.

## Adjacent Haar asymptotic

Let \(n=N-1\), \(u\) be a uniform unit vector in \(\mathbb C^N\), and \(P=I-uu^*\). Compression followed by subtraction of the corner trace has the same commutator as \(PX_IP\). The exact four-projector expansion in the companion derivation reads
\[
V_A^P(X)=V(X)-u^*K(X)u+\mathcal R_P(X),\qquad
\|\mathcal R_P(X)\|_{L^2(du)}\le C\frac{R^4(X)}N.
\tag{5}
\]
The constant is independent of rank. This is a remainder estimate for the complete potential, not a trace approximation to its response. The exact Haar quadratic-form variance is
\[
\operatorname{Var}_u(u^*K u)
=\frac{\operatorname{Tr}K_0^2}{N(N+1)}.
\tag{6}
\]
Since \(R^4(\mu)=O(N^2)\), the centered remainder has \(L^2\) norm \(O(N)\). Centering is an orthogonal projection in the Haar \(L^2\) space, so the reverse triangle inequality with (4)–(6) proves
\[
\left|\sqrt{\mathcal V_V(\mu)}-
\sqrt{\frac{2N^5+10N^4-16N^3}{N(N+1)}}\right|\le CN,
\qquad
\boxed{\lim_{N\to\infty}\frac{\mathcal V_V(\mu)}{N^3}=2.}
\tag{7}
\]
In particular \((V(\mu)^2+R^8(\mu))/N^2=O(N^2)\), whereas the variance in (7) is of order \(N^3\). No rank-independent pointwise bound by that scalar expression is possible.

There is also a direct description of the leading noise. Writing \(\eta_i=\sqrt N u_i\), the leading centered potential fluctuation divided by \(N^{3/2}\) is \(-2\operatorname{Re}(\eta_1\overline\eta_2)\); its limiting variance is two. The first three scaled Haar coordinates converge in every fixed moment to independent standard complex Gaussians. The formula (6) and the exact response (4) establish the same conclusion without requiring that distributional statement.

## Physical singlet construction

Let \(D=9(N^2-1)\) be the real bosonic dimension and let \(\eta\) be an isotropic real Gaussian in the complete traceless coordinate space with covariance \(N^{-1}I_D\). Denote its density by
\[
g_N(\eta)=\left(\frac N{2\pi}\right)^{D/2}e^{-N\|\eta\|^2/2}.
\]
Average the translated density over the simultaneous gauge orbit of \(\mu\):
\[
p_N(X)=\int_{SU(N)}g_N(X-U\mu U^*)\,dU,
\qquad
\Psi_N(X)=\sqrt{p_N(X)}\otimes\Omega_{\rm F}.
\tag{8}
\]
Here \(\Omega_{\rm F}\) is the invariant vacuum obtained by pairing all sixteen real adjoint fermion species into eight complex species. No fermion degree of freedom is removed. The density is normalized, strictly positive and gauge invariant, so (8) is a normalized full physical singlet vector. The orbit is compact at each finite rank. Gaussian derivative bounds and the posterior formulas below show that \(\sqrt{p_N}\) is smooth with rapidly decreasing derivatives; hence (8) lies in the prescribed form and operator domains by invariant spatial cutoff approximation.

For every gauge-invariant scalar observable \(A(X)\),
\[
\langle A\rangle_{\Psi_N}=
\mathbb E_\eta A(\mu+\eta).
\tag{9}
\]
Indeed invariance and the isotropic Gaussian law remove the orbit orientation under the integral. Both \(\mathcal V_V\) and every radius or full-potential moment used below are such observables.

The fixed-mass bounds below are uniform in rank. By the Gaussian radial moment formula and \(\|\mu\|^2=4N+2\),
\[
\mathbb E_\eta R^8(\mu+\eta)=O(N^4),\qquad
\mathbb E_\eta R^4(\mu+\eta)=O(N^2),\qquad
\mathbb E_\eta R^2(\mu+\eta)=O(N).
\tag{10}
\]
For example \(\mathbb E\|\eta\|^8=D(D+2)(D+4)(D+6)/N^4\), and \(\|a+b\|^8\le2^7(\|a\|^8+\|b\|^8)\).

The potential second moment also has the required scale. Expand each commutator as
\([\mu_I,\mu_J]+[\mu_I,\eta_J]+[\eta_I,\mu_J]+[\eta_I,\eta_J]\).
The fourth power of the deterministic commutator's Hilbert–Schmidt norm is \(O(N^2)\). For a fixed traceless Hermitian \(A\), the Gaussian identity and its fourth-moment bound give
\[
\mathbb E\|[A,\eta_I]\|_{\rm HS}^2=2\operatorname{Tr}A^2,
\qquad
\mathbb E\|[A,\eta_I]\|_{\rm HS}^4
\le3\left(2\operatorname{Tr}A^2\right)^2.
\tag{11}
\]
For two distinct Gaussian flavors, condition on one and use (11); since \(\mathbb E(\operatorname{Tr}\eta_I^2)^2=d(d+2)/N^2=O(N^2)\), the expected fourth power of their commutator's Hilbert–Schmidt norm is also \(O(N^2)\). There are only nine flavors. The fourth-power triangle inequality and the coefficient \(N/4\) therefore prove
\[
\langle V^2\rangle_{\Psi_N}=O(N^4).
\tag{12}
\]

The kinetic second moment must be checked; coordinate moments alone do not imply it. Interpret (8) as the law of \(X=U\mu U^*+\eta\), and condition on \(X\). Differentiating the Gaussian mixture gives
\[
\nabla\log p_N=-N\mathbb E(\eta\mid X),\qquad
\frac{\Delta\sqrt{p_N}}{\sqrt{p_N}}
=\frac{N^2}{2}\mathbb E(\|\eta\|^2\mid X)-\frac{ND}{2}
-\frac{N^2}{4}\|\mathbb E(\eta\mid X)\|^2.
\tag{13}
\]
Posterior Jensen bounds the magnitude of the second expression by \(ND/2+(N^2/2)\mathbb E(\|\eta\|^2\mid X)\). Another Jensen inequality, \(\mathbb E\|\eta\|^4=D(D+2)/N^2\), and \(T=-\Delta/(2N)\) yield
\[
\langle T^2\rangle_{\Psi_N}
\le\frac{D^2+D}{4}=O(N^4).
\tag{14}
\]
The same score identity gives \(\langle T\rangle\le D/8\). The mass square is bounded by (10), and the full fermion inequality \(F^2\le32NdR^2I\) gives \(\langle F^2\rangle=O(N^4)\). Since the vector is in the operator domain, the Hilbert-space norm inequality for the four summands of \(H\Psi_N\) is legitimate and gives
\[
\langle H^2\rangle_{\Psi_N}
\le4\bigl(\langle T^2\rangle+\langle V^2\rangle+
\langle M^2\rangle+\langle F^2\rangle\bigr)=O_m(N^4).
\tag{15}
\]
This is an operator-vector norm estimate on an explicitly smooth state, not a squaring of a lower form inequality. Also \(\langle\|\nabla V\|^2\rangle\le16N\langle R^2V\rangle=O(N^4)\), by Cauchy–Schwarz and (10),(12). Thus this physical family satisfies all the stated scalar moment and force scales.

## Variance survives the smoothing

For each fixed rank-\(n\) projector \(P\), the traceless compression of \(\eta\) is an isotropic Gaussian on \(\mathfrak{su}(n)\) with covariance \(N^{-1}\) in every orthonormal coordinate. Let \(R_A^2(\mu)=\sum_I\operatorname{Tr}\mu_{A,I}^2\) and \(d_n=n^2-1\). Gaussian averaging of the complete corner potential therefore gives the exact formula
\[
\mathbb E_\eta V_A^P(\mu+\eta)
=V_A^P(\mu)+8nR_A^2(\mu)+\frac{36nd_n}{N}.
\tag{16}
\]
To verify the constants, each ordered pair of distinct flavors has two linear commutator noises; their conditional squared norms are \(2n\operatorname{Tr}\mu_{A,I}^2/N\). Summing both noises over the eight partners per flavor and multiplying by \(N/4\) gives \(8nR_A^2\). For the quadratic noise, each of the 72 ordered pairs has mean commutator norm squared \(2nd_n/N^2\), giving the final constant in (16). All mixed terms have zero Gaussian mean.

For the adjacent projector \(P=I-uu^*\), the exact compressed-radius formula is
\[
R_A^2(\mu)=R^2(\mu)-2u^*\left(\sum_I\mu_I^2\right)u
+\left(1-\frac1n\right)\sum_I(u^*\mu_Iu)^2.
\tag{17}
\]
All \(\mu_I\) have support in the first three coordinates. If \(t=\sum_{a=1}^3|u_a|^2\), then \(\mathbb Et^r=(3)_r/(N)_r\) for each fixed integer \(r\ge1\). The operator norms in the linear term of (17) are \(O(N)\), and those in its quadratic term are \(O(\sqrt N)\). Consequently
\(\|R_A^2-\mathbb E_PR_A^2\|_{L^2(dP)}=O(1)\).
The centered extra term \(8nR_A^2\) in (16) has \(L^2\) norm \(O(N)\), while the constant has no variance. Equation (7) therefore implies
\[
\lim_{N\to\infty}\frac1{N^3}
\operatorname{Var}_P\!\left(\mathbb E_\eta V_A^P(\mu+\eta)\right)=2.
\tag{18}
\]
Centering in \(P\) is a linear operation. Jensen in the Hilbert space \(L^2(dP)\), or the ordinary conditional variance inequality, gives
\[
\mathbb E_\eta\operatorname{Var}_P(V_A^P(\mu+\eta))
\ge\operatorname{Var}_P\!\left(\mathbb E_\eta V_A^P(\mu+\eta)\right).
\tag{19}
\]
Together with (9),(18), this proves
\[
\liminf_{N\to\infty}\frac{\langle\mathcal V_V\rangle_{\Psi_N}}{N^3}\ge2.
\tag{20}
\]
The structural bound from the companion derivation also gives the upper order \(O(N^3)\): \(\operatorname{Tr}K_0^2\le16NR^4V\), and Cauchy–Schwarz with (10),(12) bounds \(\langle R^4V\rangle=O(N^4)\). Hence the corner variance is of order \(N^3\) in this genuine singlet family.

## Genuine Gibbs limitation

The singlet family (8) is an explicit non-Gibbs family with freely chosen Gaussian width. It does not estimate the weight assigned to the spike region by the actual thermal state. In particular kinetic and potential expectations of the correct extensive order do not force the conditional transverse fluctuations near a large commuting spike to have their Gibbs width. No claimed thermal suppression or oscillator factorization is used in this note.

The response theorem reduces the desired actual-Gibbs variance target to the stronger tensor correlation \(\langle\operatorname{Tr}K_0^2\rangle_\rho=O(N^4)\), assuming the safely established \(\langle R^8\rangle_\rho=O(N^4)\). The currently derived scalar-moment estimate gives only \(O(N^5)\) for this correlation. Equations (8)–(20) show why those rank exponents alone cannot improve it for arbitrary physical singlets. A proof of the Gibbs target needs additional information specific to the actual thermal state. No actual potential-pin transport, separation, factorization, or thermodynamic conclusion is supplied by this obstruction.
