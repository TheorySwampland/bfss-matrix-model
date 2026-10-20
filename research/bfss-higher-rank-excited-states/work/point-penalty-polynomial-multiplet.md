# Point penalty polynomial multiplet

Date: 2026-10-20. Batch: 065. Status: an exact physical 256-column polynomial construction, its reduction to four scalar spectral moments, and a one-column interval certificate that forces the full multiplicity. The high-order BFSS moments have not been numerically expanded. No independent critical background constant or successful point-spectrum certificate is supplied.

The unit [ENTRY](../ENTRY.md) was read fully. Inputs are the [physical supercharge algebra](holomorphic-physical-supercharge.md), the [actual residual-moment trial criterion](point-penalty-subcritical-trial.md), and the [specified Hamiltonian](../input/69-bfss-higher-rank-excited-states.md). The related [Gaussian residual calculation](gaussian-residual-moment.md) evaluates a different microscopic fermion vacuum and a larger radial trial family.

## Polynomial construction

Work in the physical rank-three Hilbert space and write \(H=H_3\), \(\rho=\langle X\rangle\). The actual self-adjoint charges satisfy

\[
\{D_\alpha,D_\beta\}=2\delta_{\alpha\beta}H.
\]

Choose an orthogonal pairing of their sixteen real indices and set

\[
A_j=\frac{D_{2j-1}+iD_{2j}}2,\qquad
\{A_j,A_k^*\}=\delta_{jk}H,\qquad
\{A_j,A_k\}=0,\qquad 1\le j,k\le8.
\tag{1}
\]

All identities below hold on the common physical Gaussian polynomial core. For a physical seed \(\psi\), put

\[
v=A_1\cdots A_8\psi,\qquad
\mu_n=\langle v,H^nv\rangle.
\tag{2}
\]

Then \(A_jv=0\) for every \(j\). Suppose \(v\ne0\). Its zero-energy component vanishes, since every charge kills \(\ker H\); hence every \(\mu_n\) used below is strictly positive.

For a subset \(S\subset\{1,\ldots,8\}\), let \(k=|S|\), use a fixed order in \(A_S^*\), and define

\[
m_S=\left\lfloor\frac{8-k}{2}\right\rfloor,\qquad
w_S=H^{m_S}A_S^*v.
\tag{3}
\]

Moving annihilators to the right in the CAR gives, for every polynomial \(f\),

\[
\langle w_S,f(H)w_T\rangle
=\delta_{ST}\langle v,H^{2m_S+k}f(H)v\rangle.
\tag{4}
\]

In particular the 256-column Gram matrix is exactly

\[
G=\mu_8 I_{128}\oplus\mu_7 I_{128},
\tag{5}
\]

where the first block has even \(k\). The exact residual matrix is

\[
X(e)=
(\mu_{10}-2e\mu_9+e^2\mu_8)I_{128}
\oplus
(\mu_9-2e\mu_8+e^2\mu_7)I_{128}.
\tag{6}
\]

Thus all Gram and residual entries reduce to the four scalar moments \(\mu_7,\ldots,\mu_{10}\). These are moments of the full Hamiltonian. Squaring its compression to the trial span does not reproduce (6).

The charge action also remains polynomial. Up to the standard exterior-algebra signs, \(A_j\) and \(A_j^*\) send an occupied or unoccupied even column to \(H\) times the corresponding odd column; they send an odd column to the corresponding even column. Consequently these vectors generate an exact module over \(\mathbb C[H]\). Their finite 256-dimensional span is generally **not** invariant under the normalized charges \(D_\alpha H^{-1/2}\). No exact normalized Clifford invariance of this finite trial span is asserted.

## Gaussian cost and position moment

At rank three there are 72 bosonic coordinates and 64 complex microscopic fermion modes. Start from a color-invariant Fock vacuum times \(\exp(-\omega|x|^2/2)\). Each physical charge increases bosonic polynomial degree by at most two and fermion occupation by at most one. Each \(H\) increases these bounds by at most four and two, respectively. Therefore

\[
\begin{array}{c|cc}
&\text{bosonic degree}&\text{fermion occupation}\\ \hline
v&16&8\\
w_S,\quad k\ {\rm even}&32&16\\
w_S,\quad k\ {\rm odd}&30&15\\
H^5v&36&18
\end{array}
\tag{7}
\]

is a uniform upper bound. The four moments can be obtained from only \(H^3v,H^4v,H^5v\):

\[
\mu_7=\langle H^3v,H^4v\rangle,\quad
\mu_8=\|H^4v\|^2,\quad
\mu_9=\langle H^4v,H^5v\rangle,\quad
\mu_{10}=\|H^5v\|^2.
\tag{8}
\]

These are finite Gaussian moments and CAR contractions. Formula (8) avoids constructing 256 separate residual vectors or the full \(2^{64}\)-dimensional fermion matrix. It does not establish that expanding the three displayed vectors is computationally cheap: their full coefficients have not been calculated here.

The position matrix need not be expanded. If \(u=P(x)e^{-\omega|x|^2/2}\) has degree at most \(N\), its Hermite expansion lies below oscillator level \(N\). Positivity of the kinetic energy in the oscillator gives

\[
\langle u,|x|^2u\rangle
\le\frac{2N+72}{\omega}\|u\|^2.
\tag{9}
\]

Consequently, for \(Y_{ST}=\langle\rho w_S,\rho w_T\rangle\),

\[
Y\le(1+136/\omega)G.
\tag{10}
\]

For an even seed, fermion parity makes \(Y\) block diagonal, and the odd block has the improved factor \(1+132/\omega\). These are bounds for the actual polynomial vectors, with no spectral projector or unknown inverse square root.

## One column forces the multiplet

Let \(I=[E_-,E_+]\Subset(0,\infty)\), and let \(P_I\) be the sum of the actual point projections in \(I\). Assume the independently certified physical background bound supplies the constant \(C_I\) in

\[
\|(1-P_I)u\|^3
\le C_I\|(H-e)u\|\,\|\rho u\|^2,\qquad \|u\|=1.
\tag{11}
\]

The center \(e\) is the center used for that background estimate. The point projection commutes with all charges. Repeating (4) after projection gives

\[
\langle P_Iw_S,P_Iw_T\rangle
=\delta_{ST}
\begin{cases}
\mu_8^I,&k\ {\rm even},\\
\mu_7^I,&k\ {\rm odd},
\end{cases}
\qquad
\mu_n^I=\langle v,H^nP_Iv\rangle.
\tag{12}
\]

Take only the even column \(u=H^4v/\sqrt{\mu_8}\). Its energy and residual are

\[
a=\frac{\mu_9}{\mu_8},\qquad
\|(H-e)u\|^2
=\frac{\mu_{10}}{\mu_8}-2ea+e^2.
\tag{13}
\]

The center minimizing this residual is \(e=a\), determined by the trial itself. If an interval background estimate at that center is available, the finite sufficient condition

\[
C_I(1+136/\omega)
\sqrt{\frac{\mu_{10}}{\mu_8}
-\left(\frac{\mu_9}{\mu_8}\right)^2}<1
\tag{14}
\]

uses only three scalar moments. A smaller directly computed position moment may replace the factor in (14).

More precisely, if the actual one-column product in (11) is \(\beta<1\), put \(s^2=1-\beta^{2/3}\). Then

\[
\mu_8^I\ge s^2\mu_8,\qquad
\mu_7^I\ge\frac{s^2\mu_8}{E_+}>0.
\tag{15}
\]

Every projected column in (12) is therefore nonzero and the 256 projected columns are mutually orthogonal. For normalized columns, their squared projection norms are bounded below by \(s^2\) in the even block and by \(s^2\mu_8/(E_+\mu_7)\) in the odd block. No certificate for the other 255 columns is needed.

Thus a successful single-column interval certificate forces an actual positive eigenvalue in \(I\) and at least 256 point-space dimensions there. The physical charge algebra forces a complete Clifford multiplet at every eigenvalue with nonzero \(P_{\{\lambda\}}v\). Its normalized Clifford action can be defined on that actual eigenspace using the scalar \(\lambda^{-1/2}\); this is a consequence of existence, not an operation used to compute the trial data. This construction does not assign an exact superspin type to the Gaussian seed.

## Explicit free leading term

Choose the microscopic fermion complex structure \(J=\Gamma^1\Gamma^2\), use the same orthogonal complex structure to pair charge indices, and let \(\psi_\omega\) be its invariant Fock vacuum times the normalized isotropic Gaussian. In the free kinetic charge, \(\Gamma^1\) exchanges the two \(J\)-polarizations. At a momentum supported in one color and the first spatial direction, the eight \(A_j\) act on the microscopic vacuum as eight independent creation operators. Hence the free leading term of \(v\) is nonzero.

In momentum space this leading term is homogeneous of degree eight times the Fourier Gaussian. Radial integration therefore gives

\[
\frac{\mu_n^{\rm free}}{\mu_0^{\rm free}}
=\left(\frac{\omega}{2}\right)^n(44)_n.
\tag{16}
\]

The even columns have kinetic-energy distribution with gamma shape 52 and scale \(\omega/2\); the odd columns have shape 51 and that scale. Their respective means and variances are

\[
(26\omega,\,13\omega^2),\qquad
\left(\frac{51}{2}\omega,\,\frac{51}{4}\omega^2\right).
\tag{17}
\]

At \(e=26\omega\), both normalized residual blocks equal \(13\omega^2 I\). This is an explicit leading spectral calculation for all 256 columns.

After the unitary rescaling \(x=z/\sqrt\omega\), a charge is \(\sqrt\omega\) times its kinetic part plus \(\omega^{-1}\) times its quadratic part, and \(H/\omega=T+\omega^{-3/2}Y+\omega^{-3}V\). Consequently each full \(\mu_n\), after its overall factor \(\omega^{8+n}\), is a finite polynomial in \(\omega^{-3/2}\). Its nonzero leading coefficient proves \(v_\omega\ne0\) for sufficiently large \(\omega\). Equations (16)–(17) are leading terms, not the evaluated full BFSS moments or a subcritical residual certificate.

## Small exact comparison

For comparison, the original Gaussian \(\psi_\omega\) with this \(J=\Gamma^1\Gamma^2\) has the following fully evaluated \(1\times1\) data:

\[
\begin{aligned}
\langle H\rangle&=18\omega+\frac{216}{\omega^2},\\
\langle H^2\rangle
&=333\omega^2+\frac{7536}{\omega}
+\frac{52326}{\omega^4},\\
\operatorname{Var}(H)
&=9\omega^2-\frac{240}{\omega}
+\frac{5670}{\omega^4},\\
\langle\rho^2\rangle&=1+\frac{36}{\omega}.
\end{aligned}
\tag{18}
\]

Here the trace-orthonormal SU(3) basis has adjoint Casimir \(C_A=6\). Gaussian contraction gives \(\langle V\rangle=216/\omega^2\), \(\operatorname{Var}(V)=5670/\omega^4\), and \(2\operatorname{Cov}(T,V)=-432/\omega\). The vacuum expectation of the Yukawa term vanishes pointwise. Its squared norm is \(192/\omega\): only \(\Gamma^1,\Gamma^2\), which anticommute with \(J\), create fermion pairs from this vacuum. These identities give (18).

This vacuum differs from the extremal complex structure used in the linked Gaussian residual calculation. In that calculation the Yukawa squared norm is \(288/\omega\), accounting for the \(96/\omega\) difference in the \(H^2\) entry. Neither one-state comparison evaluates the high-order moments in (8), and neither supplies the independent \(C_I\) required by (14).
