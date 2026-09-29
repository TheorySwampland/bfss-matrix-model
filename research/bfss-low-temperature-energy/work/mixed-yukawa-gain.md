# Mixed Yukawa gain

This note computes the exact initial susceptibility of the full fermion-singlet mixture and proves an extensive finite-tilt Yukawa gain for its single-matrix specialization. The resulting single-matrix mixed state has both extensive entropy and a rank-uniform strict energy improvement. A corresponding lower bound for the original full nine-matrix exponential tilt is not established here.

The [review](mixed-yukawa-review.md) checks the orbital normalization directly from Weyl and HCIZ formulas, verifies the finite-tilt and energy arithmetic, and gives explicit spectral-count and Gibbs bounds.

The [entry](../ENTRY.md), [complete problem](../input/problem.md), [Gram entropy](gram-entropy.md), and [normalized quartic control](normalized-quartic-control.md) were read. Set \(d=N^2-1\), \(M_N=\dim\mathcal F_s\), and

\[
\rho_* =P_s/M_N,
\qquad \langle A\rangle_s=\operatorname{Tr}(\rho_*A),
\qquad F(x)=\sum_{I,a}x_I^aB_{Ia}.
\]

For the full tilt, define \(L_N(\tau)=\log\mathbb E_\omega\langle e^{-\tau F}\rangle_s\). The Gaussian coordinates have variance \(1/(2N\omega)\). For the single-matrix tilt \(F_1(X)=\sum_ax^aB_{1a}\), use the corresponding logarithm \(L_{1,N}\). These definitions agree with those in Gram entropy after dividing its unnormalized traces by \(M_N\).

## Exact susceptibility

For each of the sixteen real fermion flavors, define its color generator

\[
Q_r^a=-\frac i2 f^{abc}\psi_r^b\psi_r^c.
\]

The Clifford algebra and the Jacobi identity imply the operator identity

\[
\boxed{\quad \sum_a(Q_r^a)^2=\frac{Nd}{4}I.\quad}
\tag{1}
\]

Indeed, the degree-four part of the product is proportional to \(f^{a[bc}f^{de]a}\), which vanishes by Jacobi. The degree-two part vanishes by the symmetric structure-constant contraction. The scalar part is

\[
\frac18\sum_{a,b,c}(f^{abc})^2=\frac{Nd}{4},
\]

using \(\sum_{b,c}f^{abc}f^{a'bc}=2N\delta_{aa'}\). This identity is in the even Clifford algebra of all \(16d\) Majoranas. It does not require a separate one-flavor Hilbert-space factorization, so odd \(d\) causes no exception.

Flavor \(SO(16)\) commutes with the gauge action. Its Clifford lift therefore commutes with \(P_s\), making \(\rho_*\) invariant. Signed flavor permutations in \(SO(16)\) show that

\[
\sum_a\langle Q_r^aQ_s^a\rangle_s=c_N
\quad\text{for every }r\ne s.
\]

The full gauge generator is \(G^a=\sum_rQ_r^a\), and \(G^aP_s=0\). Equation (1) consequently gives

\[
0=16\frac{Nd}{4}+16\cdot15c_N,
\qquad c_N=-\frac{Nd}{60}.
\tag{2}
\]

For any fixed \(I\), diagonalize \(\Gamma^I\) by a real flavor rotation. It has eight positive and eight negative eigenvalues \(\epsilon_r\), and \(B_{Ia}=\pm\sum_r\epsilon_rQ_r^a\). The overall sign is immaterial here. Equations (1)–(2) give

\[
\sum_a\langle B_{Ia}^2\rangle_s
=16\left(\frac{Nd}{4}+\frac{Nd}{60}\right)
=\frac{64}{15}Nd.
\tag{3}
\]

Gauge and \(\operatorname{Spin}(9)\) invariance then determine the entire two-point tensor:

\[
\boxed{\begin{aligned}
\langle B_{Ia}B_{Jb}\rangle_s
&=\frac{64}{15}N\delta_{IJ}\delta_{ab},\\
\langle F(x)^2\rangle_s
&=\frac{64}{15}N|x|^2,\\
L_N''(0)&=\frac{96d}{5\omega},\\
L_{1,N}''(0)&=\frac{32d}{15\omega}.
\end{aligned}}
\tag{4}
\]

The pointwise first moment is zero because \(P_sB_{Ia}P_s=0\). Thus (4) is the susceptibility for the ordinary normalized full singlet mixture, without a subtraction or a restricted fermion sector.

## Single-matrix representation

Split the sixteen real fermion flavors according to the signs of \(\Gamma^1\). Each eight-real-flavor sector is the gauge representation

\[
\mathcal R_4=\bigwedge(\mathbb C^4\otimes\mathfrak{sl}_N\mathbb C).
\]

Write \(\mathcal R_4=\bigoplus_\lambda \mathbb C^{m_\lambda}\otimes V_\lambda\). The invariant subspace of the two sectors is a sum of invariant pairs \(V_\lambda\otimes V_{\lambda^*}\), with multiplicity \(m_\lambda m_{\lambda^*}\). Consequently

\[
M_N=\sum_\lambda m_\lambda m_{\lambda^*},
\qquad p_\lambda=\frac{m_\lambda m_{\lambda^*}}{M_N}.
\]

On a normalized invariant pair \(\Omega_\lambda\), the fixed generator in the second factor is the negative transpose of that in the first. Since the two factors commute, the single-matrix overlap is

\[
\langle\Omega_\lambda,e^{-\tau F_1(X)}\Omega_\lambda\rangle
=\frac{\chi_\lambda(e^{-2\tau X})}{\dim V_\lambda},
\tag{5}
\]

up to replacing \(\tau\) by \(-\tau\), which leaves its Gaussian average unchanged. Here the character is evaluated in the analytic continuation to the positive-definite Hermitian group element.

Put

\[
g_\lambda(\tau)
=\mathbb E_\omega\frac{\chi_\lambda(e^{-2\tau X})}{\dim V_\lambda}.
\]

Then \(e^{L_{1,N}(\tau)}=\sum_\lambda p_\lambda g_\lambda(\tau)\). Moreover, \(\sum_aB_{1a}^2\) has expectation \(4C_2(\lambda)\) on each invariant pair. Equation (3) proves the exact mean-Casimir identity

\[
\boxed{\quad
\sum_\lambda p_\lambda C_2(\lambda)=\frac{16}{15}Nd.
\quad}
\tag{6}
\]

## Orbital lower bound

Use roots of squared length two, \(\rho_i=(N+1-2i)/2\), and \(C_2(\lambda)=(\lambda,\lambda+2\rho)\). In these conventions \(\|\rho\|^2=Nd/12\). The normalized orbital character formula reads, for a traceless Hermitian matrix \(Y\),

\[
\frac{\chi_\lambda(e^Y)}{\dim V_\lambda}
=\prod_{\alpha>0}
\frac{\alpha(Y)/2}{\sinh(\alpha(Y)/2)}
\int_{\mathcal O_{\lambda+\rho}}
e^{\langle\xi,Y\rangle}\,d\nu_\lambda(\xi),
\tag{7}
\]

where \(\nu_\lambda\) is the invariant probability measure on the orbit. The compact-group formula and its orbit mass \(\dim V_\lambda\) are stated in [Cowling–Martini–Müller–Parcet, §4, equation (4.1)](https://link.springer.com/article/10.1007/s00208-018-01799-9). Analytic continuation gives (7); its normalization can also be checked directly from the Weyl character formula and the orbital integral of \(\lambda+\rho\). The root-length and pairing conventions in (7) include no residual \(2\pi\) factor.

For real \(z\),

\[
\log\frac{\sinh z}{z}\le\frac{z^2}{6},
\qquad
\sum_{\alpha>0}\alpha(Y)^2=N\operatorname{Tr}Y^2.
\]

The first inequality follows coefficientwise from \((2k+1)!\ge6^k k!\) in the series for \(\sinh z/z\) and \(e^{z^2/6}\). Therefore (7) gives the pointwise positive lower bound

\[
\frac{\chi_\lambda(e^Y)}{\dim V_\lambda}
\ge e^{-N\operatorname{Tr}Y^2/24}
\int_{\mathcal O_{\lambda+\rho}}e^{\langle\xi,Y\rangle}\,d\nu_\lambda(\xi).
\tag{8}
\]

Set \(Y=-2\tau X\) and integrate the centered Gaussian in all \(d\) color directions. With \(s=\tau^2/(6\omega)\), this yields

\[
g_\lambda(\tau)
\ge(1+s)^{-d/2}
\exp\left[
\frac{\tau^2\|\lambda+\rho\|^2}
{N(\omega+\tau^2/6)}\right].
\]

Since \(\|\lambda+\rho\|^2=C_2(\lambda)+Nd/12\),

\[
\log g_\lambda(\tau)
\ge\frac{\tau^2C_2(\lambda)}{N(\omega+\tau^2/6)}
-\frac d2\left[\log(1+s)-\frac{s}{1+s}\right].
\tag{9}
\]

Jensen over the probability weights \(p_\lambda\), followed by (6), proves

\[
\boxed{\quad
L_{1,N}(\tau)
\ge\frac{16d\tau^2}{15(\omega+\tau^2/6)}
-\frac d2\left[\log(1+s)-\frac{s}{1+s}\right],
\qquad s=\frac{\tau^2}{6\omega}.
\quad}
\tag{10}
\]

This lower bound is valid for every real \(\tau\), although it is useful here near zero. It is a bound on the actual normalized singlet mixture and has no dimension-dependent prefactor.

## Finite-tilt gain

For \(u=\tau^2/\omega\le1/4\), use

\[
\log(1+s)-\frac{s}{1+s}\le\frac{s^2}{2},
\qquad s=u/6.
\]

The right side of (10), divided by \(d\), is at least

\[
\frac{16u}{15(1+u/6)}-\frac{u^2}{144}
\ge\left(\frac{128}{125}-\frac1{576}\right)u
\ge u.
\]

The scalar function \(L_{1,N}\) is an even convex logarithmic moment-generating function and vanishes at zero. Therefore \(L_{1,N}'(\tau)\ge L_{1,N}(\tau)/\tau\) for \(\tau>0\). We obtain the extensive finite-parameter lower bound

\[
\boxed{\qquad
L_{1,N}(\tau)\ge\frac{d\tau^2}{\omega},
\qquad
L_{1,N}'(\tau)\ge\frac{d\tau}{\omega},
\qquad
0<\tau\le\frac{\sqrt\omega}{2}.
\qquad}
\tag{11}
\]

## Mixed energy improvement

The single-matrix estimate in [Gram entropy](gram-entropy.md#single-matrix-corollary), at \(\omega=2\), is

\[
\langle H_{N,m}\rangle_{\rho_{1,\tau}}
\le d\left(\frac{27}{4}+\frac{9m^2}{8}
+\frac{10}{3}(1+e)\tau^2\right)
-\left(1-\frac{\tau m^2}{8}\right)L_{1,N}'(\tau).
\]

Combining this with (11), choose the fixed tilt \(\tau=1/64\). For every \(N\ge2\) and \(0\le m\le1\), using \(e<3\) gives

\[
\boxed{\begin{aligned}
\langle H_{N,m}\rangle_{\rho_{1,1/64}}
&\le d\left(\frac{27}{4}+\frac{9m^2}{8}-\frac1{256}\right),\\
S(\rho_{1,1/64})
&\ge\log M_N-\frac5{6144}d.
\end{aligned}}
\tag{12}
\]

For the energy arithmetic, the negative term is at least \(511d/65536\), while the positive quadratic term is at most \(5d/1536\); their difference exceeds \(d/256\). The entropy follows from the exact single-matrix Gram estimate, with no use of a fermion Gaussian approximation for the mixture.

Thus an exponentially large effective singlet dimension survives a strict, fixed-tilt decrease of the mixed-state energy. As in the spectral-count argument in [normalized quartic control](normalized-quartic-control.md#full-mixed-state-estimate), its Gram eigenvalue bound also converts (12) into an actual spectral count at any energy density strictly above the displayed threshold. That threshold remains positive.

## Full-tilt limitation

The exact full susceptibility in (4), even combined with Gaussian linearity and quadratic fermion structure, does not alone prove \(L_N'(\tau)\ge c d\tau/\omega\) at a fixed nonzero tilt. To see this, choose \(9d+1\) Majoranas \(c_0,c_1,\ldots,c_{9d}\) from the available \(16d\), normalized by \(\{c_i,c_j\}=2\delta_{ij}\). The quadratic operators \(A_i=ic_0c_i\) obey a Clifford algebra. For independent standard real Gaussians \(g_i\), put

\[
\widetilde F=\kappa\sum_{i=1}^{9d}g_iA_i,
\qquad \kappa^2=\frac{32}{15\omega}.
\]

Then \(\widetilde F^2=\kappa^2|g|^2I\), and the normalized full fermion trace gives

\[
\widetilde L_N(\tau)
=\log\mathbb E\cosh(\kappa\tau|g|),
\qquad \widetilde L_N''(0)=\frac{96d}{5\omega}.
\]

Write \(D=9d\) and \(t=\kappa\tau>0\). Concavity of the square root gives \(|g|\le\sqrt D/2+|g|^2/(2\sqrt D)\), so for \(t/\sqrt D\le1/2\),

\[
\widetilde L_N(\tau)
\le\log\mathbb Ee^{t|g|}
\le\frac{t\sqrt D}{2}-\frac D2\log(1-t/\sqrt D)
\le t\sqrt D+\frac{t^2}{2}.
\]

Convexity and nonnegativity therefore imply \(\widetilde L_N'(\tau)\le2\kappa\sqrt D+2\kappa^2\tau\) whenever \(2\kappa\tau/\sqrt D\le1/2\). At fixed positive \(\tau\), this derivative is \(O(\sqrt d)\). This is not a BFSS counterexample: it lacks the color algebra and singlet constraint, and its one-particle matrix has norm \(2\kappa|g|=O(\sqrt d)\). The actual Gaussian BFSS one-particle norm has a rank-uniform distributional bound. That additional structure remains available to a positive full-tilt argument.

The orbital proof applies to \(F_1(X)\), whose two flavor sectors reduce exactly to paired color representations. It does not establish a comparison between the full nine-matrix normalization and its single-matrix specialization. Exponential compression is not operator convex, so adding eight independent Gaussian matrices cannot be treated by an unproved Jensen monotonicity. The full-tilt lower bound remains a separate problem, while (11)–(12) give a genuine mixed-state finite-tilt gain for the existing single-matrix family.
