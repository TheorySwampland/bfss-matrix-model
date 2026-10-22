# Entropy criterion for current transfer

Status: exact auxiliary current cumulant and projection-entropy bounds, followed by sufficient transfer criteria. The criteria retain the full interacting current as an explicit defect. No small conditional entropy, signed interaction estimate, actual BFSS current bound, or regulator-removal theorem is proved here.

The [entry](../ENTRY.md) was read in full. This note builds on the [supercharge mass response](supercharge-mass-response.md), [frozen mass response](frozen-mass-response.md), and [actual eigenvalue crowding estimate](eigenvalue-crowding.md). It examines a different part of the transfer problem from the direct projected-current calculation: whether a Gibbs variational estimate can carry a small auxiliary current mean into the actual state.

Throughout, \(s=m^2>0\), \(\beta\) belongs to a compact interval \(I\subset(0,\infty)\), and

\[
\overline J=\frac1{16}\sum_{\alpha=1}^{16}i[Q_\alpha,C_\alpha],
\qquad j_N=\frac{\langle\overline J\rangle_\rho}{N^2}.
\tag{1}
\]

The ordinary Ward identity already gives \(j_N\ge0\). Its temperature difference divided by \(s\) is the unresolved singular part of the actual mass response.

## Variational inequality

Let \(\sigma\) be a faithful density matrix, let \(A=A^*\) have finite expectation in \(\tau\), and suppose the tilted trace below is finite. Nonnegativity of relative entropy against

\[
\sigma_\theta=
\frac{\exp(\log\sigma+\theta A)}
{\operatorname{Tr}\exp(\log\sigma+\theta A)}
\]

gives

\[
\theta\operatorname{Tr}\tau A
\le D(\tau\Vert\sigma)
+\log\operatorname{Tr}\exp(\log\sigma+\theta A).
\tag{2}
\]

Indeed, the right side minus the left side is \(D(\tau\Vert\sigma_\theta)\ge0\). No commutation of \(A\) and \(\sigma\) is assumed. This is the quantum Gibbs variational inequality; a primary reference for its finite-dimensional form is [Carlen–Lieb, equation (1.8)](https://link.springer.com/article/10.1007/s13373-018-0123-3). The elementary derivation above fixes the precise convention used here.

For unbounded operators, (2) is used only when its expectations and tilted density are defined; otherwise a finite-dimensional compression gives the initial statement and passage to the limit requires the corresponding trace and entropy control. A polynomial moment estimate alone does not imply finiteness of an exponential current source.

## Additive auxiliary current

One real frozen oscillator, after rescaling its coordinate to kinetic mass one, has

\[
H_{r,s}=\frac{p^2+(r^2+s)x^2}{2}-\frac r2\Sigma,
\qquad
J_{r}=\frac12-rx^2\Sigma,
\qquad \Sigma^2=1.
\tag{3}
\]

Here \(\Sigma=2i\eta_1\eta_2\) and \(r\ge0\). Let \(\Omega=\sqrt{r^2+s}\). The exact unprojected source partition function is

\[
Z_{r,s}(\theta)
=e^{\theta/2}
\sum_{\sigma=\pm1}
\frac{e^{\beta r\sigma/2}}
{2\sinh\!\left(\frac\beta2
\sqrt{\Omega^2+2\theta r\sigma/\beta}\right)}.
\tag{4}
\]

It is finite exactly when

\[
|\theta|<\frac{\beta(r^2+s)}{2r}\qquad(r>0).
\tag{5}
\]

At \(r=0\), the current is the constant \(1/2\) and the centered generating function vanishes. For a fixed positive \(r\), the source interval in (5) does not shrink as \(s\downarrow0\). Its infimum over all \(r>0\) is \(\beta\sqrt s\), attained at \(r=\sqrt s\).

The unprojected frozen root Hamiltonian can be written as sixteen copies of (3), with the same \(r\). Define \(J_{\mathrm{add}}(X)\) to be the sum of their currents, plus the constant \(1/2\) for each of the \(8(N-1)\) transverse Cartan coordinates. This is an explicitly auxiliary observable. Equality of its thermal mean with a combined supercharge calculation does not identify their operators: a current formed as \(i[\sum Q_\ell,\sum C_\ell]\) also contains cross terms.

If the chosen oscillator coordinates do not make \(J_{\mathrm{add}}\) invariant under the residual torus, replace it by its torus average \(J_{\mathrm{aux}}\). The unprojected frozen Gibbs state \(\sigma_X\) commutes with that torus, so the mean is unchanged. Convexity of \(A\mapsto\log\operatorname{Tr}\exp(\log\sigma_X+A)\) also gives

\[
\log\operatorname{Tr}e^{\log\sigma_X+\theta J_{\mathrm{aux}}}
\le
\log\operatorname{Tr}e^{\log\sigma_X+\theta J_{\mathrm{add}}}.
\tag{6}
\]

Thus both the mean and the cumulant upper bound below apply to a residual-torus-invariant auxiliary observable. Compatible choices on a Weyl chamber, followed by the finite permutation average if needed, give a measurable gauge-covariant fiber observable away from the collision set. The latter has zero Lebesgue measure and does not affect the positive-mass Gibbs marginal.

The exact one-oscillator mean from the supercharge note yields

\[
0\le b_X:=\operatorname{Tr}\sigma_XJ_{\mathrm{aux}}(X)
\le4(N-1)+8\sum_{i<j}\frac{s}{r_{ij}^2+s},
\qquad r_{ij}=|\lambda_i(X)-\lambda_j(X)|.
\tag{7}
\]

### Cumulant bound

Fix \(0<c<1\), and restrict \(|\theta|\le c\beta\sqrt s\). The two source frequencies in (4) satisfy

\[
(1-c)\Omega^2
\le\omega_\sigma(\theta)^2
\le(1+c)\Omega^2,
\tag{8}
\]

because \(2\sqrt s\,r\le r^2+s\). Write the logarithm of one summand in (4) as \(\ell_\sigma(\theta)\). Direct differentiation gives

\[
\begin{aligned}
\ell_\sigma'
&=\frac12-\frac{\sigma r}{2\omega_\sigma}
\coth\frac{\beta\omega_\sigma}{2},\\
\ell_\sigma''
&=\frac{r^2}{2\beta\omega_\sigma^3}
\coth\frac{\beta\omega_\sigma}{2}
+\frac{r^2}{4\omega_\sigma^2}
\operatorname{csch}^2\frac{\beta\omega_\sigma}{2}.
\end{aligned}
\tag{9}
\]

The second derivative of a logarithmic sum is the weighted mean of \(\ell_\sigma''\) plus the variance of \(\ell_\sigma'\). Using (8), \(\coth x\le1+x^{-1}\), and \(\operatorname{csch}^2x\le x^{-2}\), one obtains

\[
0\le\partial_\theta^2\log Z_{r,s}(\theta)
\le C_{I,c}\left(1+\frac1{r^2+s}\right).
\tag{10}
\]

The additive source factorizes over the oscillators. Its centered logarithm and its first derivative vanish at zero. Equations (6) and (10), integrated twice, prove

\[
\boxed{
\log\operatorname{Tr}\exp\!\left(
\log\sigma_X+\theta[J_{\mathrm{aux}}(X)-b_X]\right)
\le C_{I,c}\theta^2
\left[N^2+\sum_{i<j}\frac1{r_{ij}^2+s}\right].
}
\tag{11}
\]

This is an unprojected-reference cumulant estimate for the explicitly defined auxiliary current. It is not an exponential-moment estimate for the full BFSS current.

### Small mean does not imply small fluctuation

At \(s=0\) and fixed \(r>0\), the one-oscillator mean is zero at every positive temperature. Nevertheless, with \(x=\beta r/2\), differentiation of (4) gives

\[
\left.\partial_\theta^2\log Z_{r,0}(\theta)\right|_{\theta=0}
=\frac12\operatorname{csch}^2x+\frac{\coth x}{4x}>0.
\tag{12}
\]

The ordinary equal-time variance also remains nonzero; at low temperature it tends to \(1/2\). Formula (12) concerns the Duhamel variance relevant to the exponential source. It shows why the cancellation in the mean cannot alone make the entropy transfer error vanish.

## Entropy cost of residual projection

Let \(P_T\) project the frozen fast fiber onto residual-torus singlets and set

\[
p_T(X)=\operatorname{Tr}(P_T\sigma_X),
\qquad
\sigma_{X,T}=P_T\sigma_XP_T/p_T(X).
\tag{13}
\]

The positive torus integrand from the frozen-response note gives

\[
p_T(X)=\int_Td\theta
\prod_{i<j}
\left[
\frac{\cosh(\beta r_{ij})+\cos\theta_{ij}}
{\cosh(\beta r_{ij})+1}
\frac{\cosh(\beta\Omega_{ij})-1}
{\cosh(\beta\Omega_{ij})-\cos\theta_{ij}}
\right]^8.
\tag{14}
\]

Cartan factors cancel in this ratio. One may represent the root-angle torus with \(N-1\) independent angles and set \(\theta_N=0\); the finite center covering does not alter the normalized integral.

For \(|u|\le1\), the numerator ratio in one bracket is at least \(\cos^2(u/2)\ge e^{-u^2}\). The denominator ratio obeys

\[
\frac{\cosh(\beta\Omega)-1}{\cosh(\beta\Omega)-\cos u}
\ge\frac1{1+u^2/(\beta^2s)},
\tag{15}
\]

using \(1-\cos u\le u^2/2\) and \(\cosh(\beta\Omega)-1\ge\beta^2s/2\). Put

\[
a=\min(1,\beta\sqrt s),\qquad \delta=a/\sqrt N,
\]

and restrict the torus integral to \(|\theta_i|\le\delta/2\) for \(i<N\). Every \(|\theta_{ij}|\le\delta\le1\). The logarithm of the product in (14) is at least

\[
-8\sum_{i<j}\theta_{ij}^2\left(1+\frac1{\beta^2s}\right)
\ge-8N.
\]

The cube has normalized measure \((\delta/(2\pi))^{N-1}\). Therefore the uniform bound is

\[
\boxed{
-\log p_T(X)
\le8N+(N-1)
\left[\log(2\pi)+\frac12\log N+
\log\frac1{\min(1,\beta\sqrt s)}\right].
}
\tag{16}
\]

For any density matrix \(\tau_X\) supported on \(P_T\), restriction of \(\log\sigma_X\) to that support gives the exact identity

\[
D(\tau_X\Vert\sigma_X)
=D(\tau_X\Vert\sigma_{X,T})-\log p_T(X).
\tag{17}
\]

Consequently the normalized projection cost is \(O_I((\log N+\log(1/s))/N)\). It vanishes when \(N\to\infty\) at fixed positive \(s\). This permits use of the proved unprojected cumulant bound (11) in a conditional entropy comparison with physical singlet fibers. It does not make the actual conditional entropy small.

## Actual conditional state and full defect

Diagonalize the distinguished matrix \(X_1\). The diagonal kernel of the actual positive-mass Gibbs density defines a probability marginal \(\mu_\rho(dX)\) and a conditional density \(\tau_X\) on the remaining bosons and fermions. A singlet wavefunction evaluated at a regular diagonal \(X\) is invariant under its stabilizer; hence \(\tau_X\) is supported on the residual-torus-singlet fiber. The marginal includes the appropriate eigenvalue measure. This construction can equally be made from the spectral expansion of the Gibbs density before any use of a gauge-slice kinetic formula.

Define

\[
\begin{aligned}
K_N(\beta,s)&=\frac1{N^2}\int\mu_\rho(dX)
\sum_{i<j}\frac1{r_{ij}^2+s},\\
d_N(\beta,s)&=\frac1{N^2}\int\mu_\rho(dX)
D(\tau_X\Vert\sigma_{X,T}),\\
q_N(\beta,s)&=\frac1{N^2}\int\mu_\rho(dX)[-\log p_T(X)],\\
\mathcal R&=\overline J-J_{\mathrm{aux}}(X_1),
\qquad r_N=\frac{\langle\mathcal R\rangle_\rho}{N^2}.
\end{aligned}
\tag{18}
\]

The operator or quadratic-form difference \(\mathcal R\) is retained. It contains every mismatch with the full supercharge current, including slow momentum, cross angular terms, the full cubic fermion term, transverse interaction contributions, and any connection terms introduced by a chosen fiber representation. No cancellation of those terms is assumed. In particular, this definition does not replace the full \(Q_\alpha\) by independent oscillator charges.

Apply (2) with \(A=J_{\mathrm{aux}}-b_X\), integrate over the actual marginal, and use (11), (17). For either sign and \(0<\theta\le c\beta\sqrt s\),

\[
\left|j_N-\frac1{N^2}\int b_X\,d\mu_\rho-r_N\right|
\le\frac{d_N+q_N}{\theta}
+C_{I,c}\theta(1+K_N).
\tag{19}
\]

The estimate is vacuous if its relative entropy is infinite. Finiteness and smallness of \(d_N\) are separate hypotheses; they do not follow from the existence of the physical Gibbs state.

Combining (7), (19), and \(j_N\ge0\) gives the useful one-sided form

\[
\boxed{
0\le j_N\le
\frac{4(N-1)}{N^2}+8sK_N+r_N
+\inf_{0<\theta\le c\beta\sqrt s}
\left[\frac{d_N+q_N}{\theta}
+C_{I,c}\theta(1+K_N)\right].
}
\tag{20}
\]

An upper bound on the signed \(r_N\) suffices here; replacing it by a norm can lose a cancellation.

### Sufficient mass rate

The established actual-state estimate gives

\[
K_N(\beta,s)\le C_I s^{-3/4}[1+\log(1/s)]^{1/4}.
\tag{21}
\]

For illustration, suppose the still-unproved bounds, uniformly for \(\beta\in I\), were

\[
\limsup_{N\to\infty}d_N(\beta,s)\le C_I s^p,
\quad p>\frac34,
\qquad
\limsup_{N\to\infty}r_N(\beta,s)\le s\,h_I(s),
\quad h_I\in L^1(0,S).
\tag{22}
\]

For passage through an integral over mass, these upper bounds are to hold locally uniformly on every fixed \([\varepsilon,S]\), or with another justified finite-cutoff dominated-convergence bound. Pointwise limsup estimates alone do not justify exchanging a rank limsup with a mass integral.

At fixed positive \(s\), (16) removes \(q_N\) after the rank limit. Choosing

\[
\theta\asymp
s^{(p+3/4)/2}[1+\log(1/s)]^{-1/8}
\]

is admissible for small \(s\), since \(p>3/4\). The entropy error in (20) is then at most

\[
C_I s^{(p-3/4)/2}[1+\log(1/s)]^{1/8}.
\tag{23}
\]

After division by \(s\), the current contributions supplied by (21) and (23) are integrable at zero. The rank-linear term in (20) disappears by integrating first on fixed \([\varepsilon,S]\), taking \(N\to\infty\), and only then sending \(\varepsilon\downarrow0\). Nonnegativity bounds a signed temperature difference by the sum of the two current upper bounds. Thus (22) would close this current part of the ordered mass-removal criterion, with the existing equal-time correction already integrable.

This is a sufficient criterion, not a necessary exponent theorem. There is no established reason for the strongly interacting conditional entropy density to vanish as in (22). Different signed-covariance mechanisms may transfer the current without any such small entropy.


### Exterior variant

The global entropy rate in (22) can be replaced by an appropriate exterior hypothesis if an independent localization identity has already reduced the physical response to that region. Let \(0\le\chi=\chi(W)\le1\) be a scalar cutoff and \(p_\chi=\langle\chi\rangle_\rho\). Both the full current and the additive auxiliary current commute with \(W\), and the torus average preserves this property. Thus their exterior expectations are \(p_\chi\) times their expectations in the postselected state
\[
\rho_\chi=\chi^{1/2}\rho\chi^{1/2}/p_\chi.
\]
At fixed \(X\), set \(p_X=\operatorname{Tr}\tau_X\chi_X\) and
\(\tau_X^\chi=\chi_X^{1/2}\tau_X\chi_X^{1/2}/p_X\) when \(p_X>0\). Define the unnormalized exterior quantities
\[
\begin{aligned}
d_N^{\mathrm{ext}}
&=\frac1{N^2}\int p_XD(\tau_X^\chi\Vert\sigma_{X,T})\,d\mu_\rho,\\
q_N^{\mathrm{ext}}
&=\frac1{N^2}\int p_X[-\log p_T(X)]\,d\mu_\rho,\\
K_N^{\mathrm{ext}}
&=\frac1{N^2}\int p_X\sum_{i<j}(r_{ij}^2+s)^{-1}\,d\mu_\rho,\\
j_N^{\mathrm{ext}}&=N^{-2}\langle\chi\overline J\rangle_\rho,
\qquad
r_N^{\mathrm{ext}}=N^{-2}\langle\chi\mathcal R\rangle_\rho,
\qquad
b_N^{\mathrm{ext}}=N^{-2}\int p_Xb_X\,d\mu_\rho.
\end{aligned}
\]
The same argument gives
\[
\left|j_N^{\mathrm{ext}}-b_N^{\mathrm{ext}}-r_N^{\mathrm{ext}}\right|
\le\frac{d_N^{\mathrm{ext}}+q_N^{\mathrm{ext}}}{\theta}
+C_{I,c}\theta(p_\chi+K_N^{\mathrm{ext}}),
\]
with \(q_N^{\mathrm{ext}}\le q_N\), \(K_N^{\mathrm{ext}}\le K_N\), and
\(0\le b_N^{\mathrm{ext}}\le4(N-1)p_\chi/N^2+8sK_N^{\mathrm{ext}}\).
No sign for the localized full current is asserted solely from this entropy calculation. The scalar cutoff need not commute with the frozen Gibbs density, so its postselection entropy is not bounded here by the unconditioned entropy without an additional reference-state cost. This formulation permits a small exterior entropy premise while leaving the interacting core to a separately justified localization identity.

## Tilted interaction defect on one Hilbert space

A different formulation avoids demanding a small absolute entropy. Let \(H_{\mathrm{ref}}\) and \(H\) act on the same physical singlet Hilbert space, and set

\[
H_\lambda=H_{\mathrm{ref}}+\lambda\Delta,
\qquad \Delta=H-H_{\mathrm{ref}},
\qquad
J_\lambda=J_{\mathrm{ref}}+\lambda R,
\qquad R=\overline J-J_{\mathrm{ref}}.
\tag{24}
\]

Define

\[
\Phi_\lambda(\theta)=\frac1{N^2}
\log\operatorname{Tr}_{\mathrm{singlet}}
e^{-\beta H_\lambda+\theta J_\lambda}.
\tag{25}
\]

The following identities are exact in a common finite-dimensional compression. For continuum use, assume a common source interval with trace-class exponentials and sufficient differentiated-trace control to remove that compression. No source interval uniform in \(\lambda,N,s\) is asserted here.

With the centered Duhamel covariance

\[
\operatorname{Cov}^D_\lambda(A,B)
=\int_0^1\operatorname{Tr}
\bigl(\rho_\lambda^u(A-\langle A\rangle_\lambda)
\rho_\lambda^{1-u}(B-\langle B\rangle_\lambda)\bigr)\,du,
\]

differentiation gives

\[
\boxed{
\frac{\langle\overline J\rangle_H-
\langle J_{\mathrm{ref}}\rangle_{H_{\mathrm{ref}}}}{N^2}
=\frac1{N^2}\int_0^1
\left[\langle R\rangle_\lambda
-\beta\operatorname{Cov}^D_\lambda(J_\lambda,\Delta)\right]\,d\lambda.
}
\tag{26}
\]

For a finite source, define the centered pressure defect

\[
\delta\Phi(\theta)=
[\Phi_1(\theta)-\Phi_1(0)]
-[\Phi_0(\theta)-\Phi_0(0)].
\]

It has the exact representation

\[
\boxed{
\delta\Phi(\theta)
=\frac1{N^2}\int_0^1
\left\{-\beta\left[
\langle\Delta\rangle_{\lambda,\theta}
-\langle\Delta\rangle_{\lambda,0}\right]
+\theta\langle R\rangle_{\lambda,\theta}\right\}\,d\lambda.
}
\tag{27}
\]

Equation (26) is its derivative at zero. The transfer target is a mass-integrable bound on this complete signed combination divided by \(s\), or on its temperature difference. A bound on an untilted free-energy error does not control that derivative. A justified bound \(|\delta\Phi(\theta)|\le |\theta|s h_I(s)\) in a neighborhood of zero would suffice for the derivative when \(h_I\in L^1\); it is not established here.

### Physical reference and remaining interaction

A legitimate reference on the full singlet Hilbert space is

\[
H_{\mathrm{ref}}=T_{\mathrm{all}}+V_1+F_1+sW,
\qquad
\Delta=V_\perp+F_\perp,
\tag{28}
\]

where \(V_1\) consists of commutator terms involving \(X_1\), \(F_1\) is the Yukawa term linear in \(X_1\), and the transverse terms contain the remaining interactions. At fixed \(X_1\), the transverse quadratic operator has nonnegative bottom: its bosonic zero-point energy cancels the most negative fermionic energy. Together with the slow kinetic term and positive scalar mass, the reference has a confining lower comparison at each fixed \(N,s>0\). One can see this by retaining a small positive fraction of the transverse kinetic term, bounding the remaining fermionic term by \(C_N|X_1|\), and absorbing that linear term into the scalar mass. Thus it defines a finite-rank positive-mass trace.

Its trace is not the frozen fiber trace. The \(X_1\) kinetic operator and the full gauge constraint remain. Even a successful estimate of (26) would need a controlled reference-current estimate; it cannot insert the pointwise frozen formula into \(\langle J_{\mathrm{ref}}\rangle_{H_{\mathrm{ref}}}\) without that bridge.

For the actual full supercharge current of one spinor component there is the core identity

\[
H_s+aJ=(Q+iaC)^*(Q+iaC)+(s-a^2)W.
\tag{29}
\]

It gives a useful form-level source control for \(|a|<\sqrt s\). In fact, Cauchy–Schwarz gives \(|\langle J\rangle_\psi|\le\langle H_s\rangle_\psi/\sqrt s\), so \(H_s+aJ\ge(1-|a|/\sqrt s)H_s\) and a strict interior source has a confining comparison. The linear interpolation (24), however, generally is not \(Q_\lambda^2+sW\). Equation (29) must not be silently extended to that interpolation; it supplies no missing uniform justification for (25)–(27).

Finally, the same-space Gibbs relative entropy has the exact susceptibility representation

\[
\boxed{
D(\rho_1\Vert\rho_0)
=\beta^2\int_0^1
\lambda\operatorname{Var}^D_\lambda(\Delta)\,d\lambda.
}
\tag{30}
\]

To prove it, use \(D(\rho_1\Vert\rho_0)=-\beta\langle\Delta\rangle_1+\log Z_0-\log Z_1\), integrate \(\partial_\lambda\log Z_\lambda=-\beta\langle\Delta\rangle_\lambda\), and then use \(\partial_\lambda\langle\Delta\rangle_\lambda=-\beta\operatorname{Var}^D_\lambda(\Delta)\). Its continuum use has the same differentiated-trace qualification.

A vanishing global entropy density would therefore require small integrated interaction susceptibility. The signed combination in (26) is a more targeted quantity: its current defect and interaction covariance can cancel even if the separate interaction variance is large. Replacing \(F_\perp\) or the covariance by absolute norms would discard exactly that possibility.

### Endpoint source obstruction

At the endpoint \(a=m=\sqrt s\), the exact partners

\[
A_m=Q+imC=e^{mW}Qe^{-mW},\qquad
A_m^*A_m=H_s+mJ,\qquad A_mA_m^*=H_s-mJ
\]

have the same nonzero spectrum with multiplicity whenever their closed-operator realizations permit the usual polar-decomposition statement. This does not establish finite ordinary heat traces or a finite Fredholm index. The similarity by \(e^{mW}\) is unbounded and does not preserve the relevant Hilbert-space domains.

The failure is explicit already for a free Dirac supercharge in \(d\ge2\) dimensions:

\[
Q=-i\sum_{j=1}^d\psi_j\partial_j,\qquad
W=|x|^2/2,\qquad C=\sum_jx_j\psi_j.
\]

Choose a nonzero spinor \(v\) with \((\psi_1+i\psi_2)v=0\). For every integer \(k\ge0\), the polynomial \(p_k=(x_1+ix_2)^kv\) satisfies \(Qp_k=0\). Consequently the mutually orthogonal square-integrable functions

\[
e^{-m|x|^2/2}p_k
\in\ker A_m^*
\]

are zero modes of \(H_s-mJ\). Thus this endpoint partner has infinite-dimensional kernel and infinite ordinary heat trace, although \(H_s\) itself is a confining harmonic oscillator. The supersymmetric partner identity and positive scalar mass alone therefore do not justify an endpoint-index argument for the ordinary thermal current. This example is not a proof about the BFSS endpoint spectrum; a BFSS-specific Fredholm or trace claim would require an additional argument.

## Research consequence

The entropy route now has explicit auxiliary inputs: a source cumulant controlled by the actual inverse-gap kernel and a residual-projection entropy cost that is subleading in \(N^2\). Its remaining premises are an actual conditional entropy rate and the full signed current defect, potentially restricted to the exterior region. The alternative tilted-pressure formulation identifies one joint current–interaction covariance to control on a common physical Hilbert space. None of these remaining estimates is supplied by a frozen mean bound, an untilted pressure comparison, or finite-rank polynomial Gibbs moments alone.
