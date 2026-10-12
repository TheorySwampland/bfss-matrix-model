# Exact radiation in a polynomial channel model

Date: 2026-10-12. Status: new direct derivation, not independently reviewed. This is a comparison theorem for a specified one-dimensional matrix operator, not an absence theorem for BFSS.

## Result

A finite polynomial supersymmetric channel system can have no positive point spectrum for an elementary structural reason that remains visible through its entire oscillator expansion. The argument uses the first-order supercharge, a partial Fourier transform, and a signed flux outside the free momentum shell. It does not truncate a fast oscillator or assume a Fermi-golden-rule approximation.

Let \(A,C\) be Hermitian \(m\times m\) matrices, assume \(A\) is invertible, and let \(B:\mathbb C^n\to\mathbb C^m\) have full row rank. Define

\[
W(x)=
\begin{pmatrix}
xA+C&B\\
B^*&0
\end{pmatrix},
\qquad
D=\partial_x+W(x),
\qquad
H_-=D^*D,\quad H_+=DD^* .
\tag{1}
\]

Use the closures of these differential operators on their natural smooth cores. Then

\[
\sigma_p(H_-)\cap(0,\infty)
=\sigma_p(H_+)\cap(0,\infty)=\varnothing .
\tag{2}
\]

The scalar instance \(m=n=1\), \(A=1\), \(C=0\), \(B=b\ne0\) is particularly explicit:

\[
H_b=
-\partial_x^2+
\begin{pmatrix}
x^2+b^2-1&bx\\
bx&b^2
\end{pmatrix}.
\tag{3}
\]

It has \(\sigma_{\mathrm{ess}}(H_b)=[0,\infty)\) and no point spectrum, including at zero. At \(b=0\) the same family has every \(2j\), \(j=0,1,\ldots\), as an oscillator eigenvalue, with the positive ones embedded in its free continuum. Thus an arbitrarily small bounded perturbation of the first-order supercharge removes an unbounded sequence of exact embedded eigenvalues in this model.

The full-row-rank hypothesis in (1) is a concrete radiation condition. It is not implied by irreducibility of a matrix potential algebra. The BFSS application is still missing precisely the analogue of this condition and the associated positive flux identity.

## Domain reduction

For \(z=(z_c,z_o)\in C_c^\infty(\mathbb R;\mathbb C^{m+n})\),

\[
\|Dz\|^2
=\|z'\|^2+\|Wz\|^2-\langle z,W'z\rangle,
\qquad
W'=\begin{pmatrix}A&0\\0&0\end{pmatrix}.
\tag{4}
\]

Changing the sign before the last term gives \(\|D^*z\|^2\). Since \(W'\) is bounded, both graph norms control \(z'\) and \(Wz\). Invertibility of \(A\) then gives

\[
\|xz_c\|
\le C_{A,B,C}\bigl(\|Wz\|+\|z\|\bigr).
\tag{5}
\]

Conversely, \(z'\in L^2\) and \(xz_c\in L^2\) imply that \(Dz,D^*z\in L^2\). Cutoff and mollification extend (4) to the common first-order domain. In particular,

\[
D(D)=D(D^*)=
\{z\in H^1(\mathbb R;\mathbb C^{m+n}):xz_c\in L^2\}.
\tag{6}
\]

The same approximation identifies the maximal distributional realization with this closure; for a local maximal-domain vector, apply the cutoff version of (4), with the commutator \([D,\eta]=\eta'\), and let the cutoffs tend to one. Local regularity is immediate from the first-order equation.

Suppose \(H_-u=Eu\), where \(E=\varepsilon^2>0\). Set

\[
v=\varepsilon^{-1}Du.
\]

Then \(u,v\) belong to (6), \(D^*v=\varepsilon u\), and \(Du=\varepsilon v\). An \(H_+\) eigenvector gives the same pair with the roles interchanged. It therefore suffices to exclude

\[
Du=\varepsilon v,\qquad D^*v=\varepsilon u.
\tag{7}
\]

Use a unitary Fourier transform with \(\widehat{\partial_x}=ip\) and \(\widehat{x}=i\partial_p\). By (5), \(\widehat u_c,\widehat v_c\in H^1(\mathbb R_p)\), and hence have continuous representatives. All four Fourier components are in \(L^2\).

## Exact elimination

The open components of (7) are algebraic:

\[
ip\widehat u_o+B^*\widehat u_c=\varepsilon\widehat v_o,
\qquad
-ip\widehat v_o+B^*\widehat v_c=\varepsilon\widehat u_o.
\]

For \(p^2\ne E\) they give

\[
\begin{aligned}
\widehat u_o
&=\frac{B^*(\varepsilon\widehat v_c-ip\widehat u_c)}
{E-p^2},\\
\widehat v_o
&=\frac{B^*(\varepsilon\widehat u_c+ip\widehat v_c)}
{E-p^2}.
\end{aligned}
\tag{8}
\]

There is no homogeneous \(L^2\) term supported on the two exceptional momentum points. Substitute (8) into the confining equations and write

\[
f=\widehat u_c,\qquad g=-i\widehat v_c,
\qquad h=f+g,\qquad j=f-g,
\qquad
K(p)=I+\frac{BB^*}{p^2-E}.
\]

The exact system on each complementary momentum interval is

\[
\begin{aligned}
A h'&=-(p+\varepsilon)K(p)j+iCh,\\
A j'&=-(p-\varepsilon)K(p)h+iCj.
\end{aligned}
\tag{9}
\]

The constant confining matrix \(C\) need not commute with \(A\) or \(BB^*\).

The continuity of \(f,g\), together with square-integrability in (8), forces

\[
B^*j(\varepsilon)=0,\qquad B^*h(-\varepsilon)=0.
\tag{10}
\]

For example, a nonzero numerator at \(p=\varepsilon\) would give a nonintegrable simple pole. Full row rank means that \(B^*:\mathbb C^m\to\mathbb C^n\) is injective, so

\[
j(\varepsilon)=0,\qquad h(-\varepsilon)=0.
\tag{11}
\]

These are the exact shell conditions used below. They concern the full Fourier solution and not a truncated expansion.

## Exterior flux

For \(p>\varepsilon\), \(K(p)\) is positive definite. Define the real flux

\[
\mathcal F(p)=\operatorname{Re}\langle h(p),A j(p)\rangle.
\]

Differentiating with (9) and using Hermiticity gives

\[
\mathcal F'(p)
=-(p+\varepsilon)\langle j,K(p)j\rangle
 -(p-\varepsilon)\langle h,K(p)h\rangle
\le0.
\tag{12}
\]

The two \(C\) terms cancel exactly. No sign assumption on \(A\) is needed. The formula is valid classically away from the shell, since (9) upgrades local regularity there.

Equation (11) and continuity imply \(\mathcal F(\varepsilon+)=0\). On the other hand, \(h,j\in L^2\) give a sequence \(p_\ell\to\infty\) along which \(\mathcal F(p_\ell)\to0\). Monotonicity therefore forces \(\mathcal F=0\) on this entire half-line. The strictly positive coefficients in (12) yield

\[
h=j=0\qquad(p>\varepsilon).
\tag{13}
\]

In particular \(h(\varepsilon)=j(\varepsilon)=0\). This is a flux argument on the whole solution, rather than a lower bound on the radiation of arbitrary closed-channel sources.

## Continuation through the shell

The apparent pole in (9) does not permit a nonzero continuous solution to begin from zero at \(p=\varepsilon\). Indeed,

\[
\begin{aligned}
(p+\varepsilon)K(p)
&=(p+\varepsilon)I+\frac{BB^*}{p-\varepsilon},\\
(p-\varepsilon)K(p)
&=(p-\varepsilon)I+\frac{BB^*}{p+\varepsilon}.
\end{aligned}
\tag{14}
\]

Near \(p=\varepsilon>0\), the second coefficient is bounded. With \(h,j\) vanishing at the endpoint, its equation gives

\[
|j(p)|\le C|p-\varepsilon|
\sup_{|q-\varepsilon|\le |p-\varepsilon|}
\bigl(|h(q)|+|j(q)|\bigr).
\tag{15}
\]

Substitution into the first equation bounds its singular term by the same supremum. Integrating that equation and taking the supremum yields \(M(t)\le CtM(t)\) for all sufficiently small \(t\). Hence \(M(t)=0\). This proves continuation from (13) into \((-\varepsilon,\varepsilon)\); ordinary first-order uniqueness gives zero throughout that interval.

At \(-\varepsilon\) the roles of \(h,j\) in (14) are exchanged. The same argument gives zero on the remaining half-line. Formula (8) then makes the open components zero almost everywhere. Thus (7) has no nonzero \(L^2\) solution, proving (2).

## Scalar spectral statement

For (3), nonnegativity follows from factorization. To produce a Weyl sequence at \(E=k^2\ge0\), choose a fixed smooth compactly supported scalar function \(\eta\) of norm one, let \(L_R=R^{1/2}\), and put

\[
a_R(x)=L_R^{-1/2}\eta((x-R)/L_R)e^{ikx},
\qquad
z_R(x)=a_R(x)\begin{pmatrix}-b/x\\1\end{pmatrix}.
\tag{16}
\]

For large \(R\), its support avoids zero, and its norm tends to one. Direct multiplication by the potential in (3) cancels its second component, while the first potential component is

\[
-\frac{b(b^2-1)}{x}a_R(x).
\]

The derivative of \(-b/x\), and the cutoff and plane-wave derivatives, consequently give

\[
\|(H_b-E)z_R\|=O_{b,k}(R^{-1/2}).
\tag{17}
\]

The normalized packets converge weakly to zero. This proves \([0,\infty)\subset\sigma_{\rm ess}(H_b)\), and nonnegativity gives equality.

To exclude a zero mode of \(H_b\), solve \(Du=0\). Its Fourier equations on either side of \(p=0\) reduce to

\[
\widehat u_o=\frac{ib}{p}\widehat u_c,\qquad
\widehat u_c'+\left(p+\frac{b^2}{p}\right)\widehat u_c=0.
\]

Thus

\[
\widehat u_c=C_\pm e^{-p^2/2}|p|^{-b^2}
\qquad(\pm p>0).
\tag{18}
\]

For \(b\ne0\), the resulting open component is not square-integrable at zero unless \(C_+=C_-=0\). An \(L^2\) function cannot have a remaining contribution supported at \(p=0\). Hence the kernel is zero. For \(H_+\), the zero-mode formula instead grows like \(e^{p^2/2}|p|^{b^2}\), and square-integrability at infinity gives the same conclusion.

At \(b=0\), (3) is the direct sum of the harmonic oscillator minus one and the free Laplacian. Its oscillator energies are \(2j\), with their usual Gaussian-Hermite eigenfunctions. The self-adjoint Dirac operator

\[
\mathcal Q_b=
\begin{pmatrix}0&D_b^*\\D_b&0\end{pmatrix}
\]

satisfies \(\|\mathcal Q_b-\mathcal Q_0\|=|b|\). This verifies the claimed smallness at the first-order level; the difference of the squared Hamiltonians contains the unbounded term \(bx\).

## Every oscillator level radiates

The same flux identity proves strict positivity of the perturbative radiation form at every positive oscillator energy. This is supplementary evidence about the mechanism; the exact theorem (2) does not depend on a perturbative expansion.

Let \(\phi_n\) be the real normalized Hermite function, with

\[
(-\partial_p^2+p^2-1)\phi_n=2n\phi_n,
\qquad
\phi_n'=\sqrt{2n}\phi_{n-1}-p\phi_n.
\]

For \(n\ge1\), set \(\varepsilon=\sqrt{2n}\). The \(b=0\) Dirac eigenpair has, after Fourier transformation and a common unit phase, \(f=\phi_n\), \(g=\phi_{n-1}\). Equation (12), now with \(K=1\), gives

\[
\begin{aligned}
\phi_n(\varepsilon)^2-\phi_{n-1}(\varepsilon)^2
&=\int_\varepsilon^\infty
\bigl[(p+\varepsilon)(\phi_n-\phi_{n-1})^2\\
&\hspace{34mm}+(p-\varepsilon)(\phi_n+\phi_{n-1})^2\bigr]\,dp
>0.
\end{aligned}
\tag{19}
\]

Strictness follows because the Hermite pair is nonzero. In particular,

\[
\phi_n'(\sqrt{2n})\ne0.
\tag{20}
\]

For the first-order Hamiltonian coupling \(x\) from the oscillator to the free component, the on-shell positive form is therefore

\[
\Gamma_n
=\pi\langle x\phi_n,\delta(-\partial_x^2-2n)x\phi_n\rangle
=\frac{\pi}{\sqrt{2n}}\,
|\phi_n'(\sqrt{2n})|^2
>0.
\tag{21}
\]

The physical second-order radiation form has coefficient \(b^2\Gamma_n\). The two roots of \(p^2=2n\) contribute equally by Hermite parity. Equation (21) proves positivity for each \(n\), but no uniform lower bound as \(n\to\infty\) is asserted. In this model the nonperturbative flux proof removes the need for such a uniform bound.

## BFSS boundary

This comparison supplies an exact disappearance mechanism that the earlier [generic radiation discussion](absence-route.md) did not have. Unlike the [analytic embedded-state comparison](analytic-coupled-counterexample.md), the coefficients here are polynomial. Unlike a finite oscillator approximation, the proof includes every oscillator level, by acting directly on the differential equation.

Its success depends on three specific structures:

* The superpotential is linear in one coordinate, so partial Fourier transformation gives a finite first-order system.
* The open block is exactly massless and can be eliminated algebraically at a common momentum shell.
* The constant coupling \(B^*\) is injective on the entire confining fiber, converting the shell condition into \(j(\varepsilon)=0\).

None of these is established for an exact BFSS exterior reduction. BFSS fast spaces are infinite-dimensional, several cluster momenta coexist, and the closed equations contain internal dynamics and moving geometric coefficients. A finite number of open channels cannot supply an injective map on an arbitrary infinite closed fiber merely by dimension counting. More importantly, the shell condition in BFSS must be imposed on actual coupled solutions; no analogue of (12) has been derived for them.

The full-row-rank condition also has a concrete failure example within (1). Take \(m=2\), \(n=1\), \(A=\operatorname{diag}(1,2)\), \(C=0\), and \(B=(b,0)^{\mathsf T}\). The second confining component remains an exact oscillator, retaining an unbounded positive point spectrum, while the first and the open component form (3). Rank deficiency therefore cannot simply be dropped from the theorem. This example does not decide whether a weaker cyclic coupling hypothesis would suffice.

The useful next BFSS target is an actual first-order flux identity with a solution-dependent shell condition strong enough to close it. The present theorem proves such a mechanism in a specified comparison model, but does not infer either existence or absence of BFSS positive eigenvalues.
