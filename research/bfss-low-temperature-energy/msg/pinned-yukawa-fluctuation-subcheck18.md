# Pinned Yukawa fluctuation subcheck

Lacia read the [new task](pinned-rank-next-task18.md) and the completed [pinned Gibbs source](../work/gaussian-pinned-gibbs.md). This records the derivation completed before the parent redirected priority to the actual Haar variance calculation and requested that this branch pause. Only this message file was written. The result below concerns genuine full physical Gibbs states, including genuine pinned Gibbs states; it has not been transferred to the actual Gaussian conditional branches or to a lower-rank Gibbs state.

## Convention

Keep the full singlet Hilbert space and every fermion of the prescribed model. At fixed rank and positive mass, let

\[
H_{\lambda,C}=T+V+M+\lambda F+U_C,
\qquad
U_C=\kappa N^2\|Q-C\|_{\mathrm F}^2,
\qquad
\Gamma_{\lambda,C}=Z_{\lambda,C}^{-1}e^{-\beta H_{\lambda,C}}.
\tag{1}
\]

Here \(C\in\operatorname{Sym}_9(\mathbb R)\) is any fixed center, including the unprojected centers of the completed construction. The unpinned case is \(\kappa=0\); the prescribed and pinned Hamiltonians have \(\lambda=1\). Write \(\mu_\lambda=\langle F\rangle_{\lambda,C}\) and use the centered Kubo–Mori covariance

\[
\operatorname{Cov}_{\rm KM,\Gamma}(F,F)
=\int_0^1\operatorname{Tr}
\left[\Gamma^u(F-\langle F\rangle)
\Gamma^{1-u}(F-\langle F\rangle)\right]du.
\tag{2}
\]

This convention has no factor of \(\beta\) inside the covariance. The susceptibility to the coefficient \(\lambda\) is \(-\partial_\lambda\mu_\lambda=\beta\operatorname{Cov}_{\rm KM}(F,F)\).

## Curvature

On the invariant smooth core use

\[
D=\tfrac12\sum_{I,a}(x_I^ap_I^a+p_I^ax_I^a),
\qquad [D,F]=-iF.
\tag{3}
\]

For \(U_s=e^{-isD}\), the state \(U_s\Gamma U_s^*\) has position moments dilated by \(e^s\). Its energy under the fixed Hamiltonian in (1) is exactly

\[
\begin{aligned}
E_\lambda(s)
={}&e^{-2s}\langle T\rangle+e^{4s}\langle V\rangle
+e^{2s}\langle M\rangle+\lambda e^s\mu_\lambda\\
&+\kappa N^2\left[e^{4s}A-2e^{2s}B+\|C\|^2\right],\\
A={}&\langle\|Q\|^2\rangle,\qquad
B=\langle C:Q\rangle.
\end{aligned}
\tag{4}
\]

Gibbs variation along this physical unitary orbit leaves entropy unchanged, giving the exact pinned virial identity

\[
-2\langle T\rangle+4\langle V\rangle
+2\langle M\rangle+\lambda\mu_\lambda
+4\kappa N^2(A-B)=0.
\tag{5}
\]

The second derivative is the proposed double-commutator expression with precisely the stated signs and coefficients:

\[
\boxed{
\begin{aligned}
\mathcal K_{\lambda,C}:=E_\lambda''(0)
={}&4\langle T\rangle+16\langle V\rangle
+4\langle M\rangle+\lambda\mu_\lambda\\
&+16\kappa N^2A-8\kappa N^2B
=\langle[D,[H_{\lambda,C},D]]\rangle_{\rm form}.
\end{aligned}
}
\tag{6}
\]

The last notation denotes the quadratic-form curvature furnished by (4); it does not presume that the Gibbs state lies in the operator domain of a twice-iterated commutator.

There is a useful simplification that removes the possibly negative explicit center term. Substituting (5) into (6) gives

\[
\boxed{
\mathcal K_{\lambda,C}
=8\bigl(\langle T\rangle+\langle V\rangle
+\kappa N^2A\bigr)-\lambda\mu_\lambda>0.
}
\tag{7}
\]

Indeed bosonic inversion preserves every even term, including the pin, and changes \(\lambda F\) to \(-\lambda F\). Gibbs variation gives \(\lambda\mu_\lambda\le0\). Also \(\langle T\rangle>0\) for a normalized state on the bosonic \(L^2\) space. Formula (7) is an identity only after taking the genuine Gibbs expectation and using its virial relation; it is not an operator identity for arbitrary branches.

## Thermal lower bound

The candidate inequality is correct in the normalization (2):

\[
\boxed{
\beta\operatorname{Cov}_{\rm KM,\Gamma_{\lambda,C}}(F,F)
\ge\frac{\mu_\lambda^2}{\mathcal K_{\lambda,C}}.
}
\tag{8}
\]

A proof avoiding any domain assumption on \(D\Gamma^{1/2}\) uses only finite dilations and susceptibility in the linear Yukawa coefficient. Put \(f(t)=\log\operatorname{Tr}e^{-\beta(H_{\lambda,C}+tF)}\). The Gibbs variational principle with trial state \(U_s\Gamma_{\lambda,C}U_s^*\) gives

\[
f(t)\ge f(0)-\beta[E_\lambda(s)-E_\lambda(0)]
-\beta t e^s\mu_\lambda.
\tag{9}
\]

Expand at \(s=at\). Equations (5)–(6) and the Yukawa susceptibility identity give

\[
\frac{\beta^2}{2}\operatorname{Cov}_{\rm KM}(F,F)
\ge-\frac\beta2\mathcal K_{\lambda,C}a^2
-\beta a\mu_\lambda.
\]

Optimizing at \(a=-\mu_\lambda/\mathcal K_{\lambda,C}\) proves (8). This also explains the single power of \(\beta\) on its left. Since the logarithmic mean is bounded by the arithmetic mean, \(\operatorname{Cov}_{\rm KM}(F,F)\le\operatorname{Var}(F)\); the same right side is therefore a lower bound for \(\beta\operatorname{Var}(F)\).

For the actual unpinned Gibbs state, (7) reduces to \(\mathcal K=8(T+V)-F\). The settled fixed-mass moment bounds give \(\mathcal K\le C_{m,I}d\). Thus

\[
\beta\operatorname{Cov}_{\rm KM,\rho}(F,F)
\ge\frac{\langle F\rangle_\rho^2}{C_{m,I}d}.
\tag{10}
\]

An extensive negative Yukawa expectation would therefore force an extensive thermal susceptibility. This file does not establish an additional rank-uniform lower bound on that expectation. For a pin, the extra \(\kappa N^2A\) in (7) must be retained; no center-uniform or actual-label-averaged upper bound on it is asserted here.

## Domain

The finite-dilation proof is preferable to a formal commutator trace. At fixed \(N,m,C\) and \(\lambda\) in a compact interval, the pointwise linear Yukawa estimate makes \(\lambda F\) infinitesimally form bounded relative to \(M\). Consequently the family has the common closed form domain of \(T+V+M+U_C\), with a uniform lower bound by \(T+V+M/2+U_C\) minus a finite constant. The pin form is equivalent, up to constants and lower-degree terms, to \(\kappa N^2\|Q\|^2\). Dilation preserves this common form domain. These bounds give finite kinetic, quartic, mass, and pin moments in the Gibbs state, hence the finiteness of every term in (4)–(7).

The same comparison supplies a finite Gibbs trace at a slightly smaller inverse temperature and uniform local relative form bounds for Yukawa perturbations. Moreover \(F^2\) is bounded by a rank-dependent constant times \(R^2\), so its Gibbs expectation is finite. The usual Duhamel differentiation for this common-domain, locally form-bounded family therefore gives the finite first and second derivatives of \(f\) used in (9). This is a fixed-rank analytic justification; no rank-uniform analytic radius is required. It avoids needing a fourth moment of the quartic potential or a separate \(\langle D^2\rangle\) estimate.

A separate check confirmed the signs and constants using a two-parameter Gibbs Hessian. Its caution was that finite first moments and a purely formal form derivative alone do not justify that Hessian: one needs the common form domain, uniform local relative form bounds, and a heat trace at a slightly smaller inverse temperature. The finite-dilation argument above uses the simpler Yukawa-only pressure derivative and retains those sufficient controls. No domain argument for actual conditional branches has been supplied by this thermal proof.

## Parity susceptibility

For fixed \(C\), bosonic inversion intertwines \(H_{\lambda,C}\) and \(H_{-\lambda,C}\). Hence \(f_C(\lambda)=\log Z_{\lambda,C}\) is even, \(\mu_\lambda\) is odd, and for \(\lambda\ge0\)

\[
\begin{aligned}
-\mu_\lambda
&=\beta\int_0^\lambda
\operatorname{Cov}_{\rm KM,\Gamma_{s,C}}(F,F)\,ds,\\
f_C(\lambda)-f_C(0)
&=\beta^2\int_0^\lambda(\lambda-s)
\operatorname{Cov}_{\rm KM,\Gamma_{s,C}}(F,F)\,ds,\\
D(\Gamma_{\lambda,C}\Vert\Gamma_{-\lambda,C})
&=-2\beta\lambda\mu_\lambda.
\end{aligned}
\tag{11}
\]

All three identities retain the full physical trace. They identify integrated susceptibility with the exact Yukawa energy gain and with the inversion relative entropy. They do not establish a pointwise lower susceptibility scale without quantitative input such as the mean in (8).

## Boundary

Neither (5) nor the Kubo–Mori response formula with Hamiltonian \(H_{j}^{\rm pin}\) applies to the actual Gaussian branch \(\rho_j\) merely because \(D(\rho_j\Vert\Gamma_j^{\rm pin})\) has a small normalized average. That branch is not its pinned Gibbs reference. A general density matrix has its own modular Hamiltonian; replacing that generator by \(H_j^{\rm pin}\) would be an extra, unproved step. In addition, the established relative-entropy bound alone supplies no bound transferring an unbounded Yukawa covariance. Thus (8) is a quantitative actual-model thermal statement for \(\rho\) and each genuine \(\Gamma_j^{\rm pin}\), not a conditional-branch fluctuation theorem. The parent requested a pause before any transfer argument or further fluctuation search.
