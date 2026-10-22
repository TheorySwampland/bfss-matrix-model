# Thermal source transfer with an occupation remainder

This continuation gives an estimate for the **actual interacting thermal Liouvillian**. It replaces a false spectral-gap premise by a physical partial homological inverse, a fast occupation term, and an explicit commutator remainder. For a separated oscillator coupled to arbitrary charged slow degrees of freedom, both the interaction and the moving-radius terms can be written and bounded. No assumption that the actual fast marginal is canonical is made.

The [entry](../ENTRY.md) was reread in full. The accompanying [charge-preserving reset](charge-preserving-gibbs-reset.md) bounds occupation above its mandatory charge floor. The [charged Gibbs example](charged-gibbs-resonance.md) proves that relative form-smallness alone cannot eliminate that floor, even in an actual Gibbs state. The forum is closed and no partner unit is used.

## Actual Liouvillian identity

Let \(\rho=Z^{-1}e^{-\beta H}\) be a Gibbs density on the physical Hilbert space. Use

\[
(A,B)_+=\frac12\operatorname{Tr}\rho(A^\dagger B+BA^\dagger),
\qquad \mathcal L=[H,\cdot],\qquad
g_\beta(\omega)=\frac{\tanh(\beta\omega/2)}{\omega}.
\tag{1}
\]

The continuous value at zero is \(g_\beta(0)=\beta/2\). The Liouvillian is self-adjoint on this thermal operator Hilbert space.

Suppose the physical source has a decomposition \(S=S_{\rm res}+S_{\rm ctr}\), and a physical operator \(D\) satisfies

\[
[H,D]=S_{\rm ctr}+E.
\tag{2}
\]

Assume the displayed operators are thermally square integrable and \(D\) is in the thermal domain of \(\mathcal L\). They need not be bounded. Functional calculus gives the exact identity

\[
\boxed{
g_\beta(\mathcal L)S
=\tanh(\beta\mathcal L/2)D
+g_\beta(\mathcal L)(S_{\rm res}-E).}
\tag{3}
\]

In particular,

\[
\boxed{
\|g_\beta(\mathcal L)S\|_+
\le\|D\|_++\frac\beta2
\bigl(\|S_{\rm res}\|_++\|E\|_+\bigr).}
\tag{4}
\]

For the actual low-frequency spectral projector \(\Pi_\Lambda=1_{[-\Lambda,\Lambda]}(\mathcal L)\), the same decomposition also gives

\[
\boxed{
\|\Pi_\Lambda S\|_+
\le\Lambda\|D\|_++\|S_{\rm res}\|_++\|E\|_+.}
\tag{5}
\]

Thus (4) is accompanied by a genuine estimate of low-frequency spectral weight, rather than an assumption about its absence. No orthogonality of \(S_{\rm res}\) and \(S_{\rm ctr}\) in the interacting state is used. Such orthogonality held for the frozen canonical density and need not survive here.

Combined with the ordinary KMS identity, (4) implies, for a Hermitian physical test field \(A\),

\[
|\langle[A,S]\rangle|
\le2\|[H,A]\|_+
\left[\|D\|_++\frac\beta2
\bigl(\|S_{\rm res}\|_++\|E\|_+\bigr)\right].
\tag{6}
\]

This applies directly to the actual Gibbs state once the right-hand side is controlled. It avoids comparing two different thermal operator norms.

## Frozen pair coupled to a slow sector

Use the neutral pair operators of [the fast singlet note](fast-singlet-resonance.md#physical-pair):

\[
\begin{gathered}
\Omega=\sqrt{r^2+s},\quad \Sigma=\Omega+r,\quad r>0,\quad s\ge0,\\
H_f=\Omega(N_b+1)+r(N_f-1)=K+\Omega-r,
\qquad K=\Omega N_b+rN_f,\\
S_{\rm res}=\frac{R_++R_-}{2\sqrt\Omega},\qquad
S_{\rm ctr}=\frac{C_++C_-}{2\sqrt\Omega},\qquad
D=\frac{C_+-C_-}{2\sqrt\Omega\,\Sigma}.
\end{gathered}
\tag{7}
\]

Here \(R_+=a_+^\dagger f_++a_-^\dagger f_-\), \(C_+=a_+^\dagger f_-^\dagger+a_-^\dagger f_+^\dagger\), and minus subscripts denote adjoints. Each operator commutes with the pair charge \(G=N_{a+}-N_{a-}+N_{f+}-N_{f-}\). Consequently they remain physical under a joint constraint \(G+Q_{\rm slow}=0\); the slow sector can be charged.

Let the full Hamiltonian be \(H=H_f+H_{\rm slow}+V\), where the uncoupled slow Hamiltonian commutes with these pair operators. In the actual Gibbs state, (2) holds with \(E=[V,D]\). The exact operator squares give, without any factorization assumption,

\[
\|S_{\rm res}\|_+^2
=\left\langle\frac{N_b+N_f}{4\Omega}\right\rangle
\le\frac{\langle K\rangle}{4r^2},
\qquad
\|D\|_+^2
\le\frac{\langle K\rangle}{16r^4}+\frac1{8r^3}.
\tag{8}
\]

Therefore the following is an actual interacting estimate:

\[
\boxed{
\|g_\beta(\mathcal L)S\|_+
\le
\left(\frac{\langle K\rangle}{16r^4}+\frac1{8r^3}\right)^{1/2}
+\frac\beta{4r}\langle K\rangle^{1/2}
+\frac\beta2\|[V,D]\|_+.}
\tag{9}
\]

The positive scalar energy \(\Omega-r\) remains in \(H_f\). It commutes with the source; this does not authorize deleting it from the Gibbs weight or the free energy.

The middle term of (9) is weaker than the canonical multiplier estimate when only a rough excitation-energy bound is available. Its virtue is that it remains valid for an arbitrary interacting and charged marginal. Equation (5), together with (8), gives the corresponding low-frequency weight bound with the same occupation and commutator remainder.

## Charge floor and entropy surplus

At fixed \(r\), the [charge-preserving reset theorem](charge-preserving-gibbs-reset.md) gives a more informative version of the resonant term. Let \(\mathcal R_\beta\rho\) replace the pair state, separately in each charge sector, by its conditional Gibbs state at inverse temperature \(\beta\), preserving the unnormalized slow marginal in that sector. It also pinches coherence between distinct fast charges. Set

\[
\mathfrak d=D(\rho\|\mathcal R_\beta\rho).
\]

The exact charge-sector partition function implies

\[
\langle N_b+N_f-|G|\rangle
\le\frac2{\beta r}\left(\mathfrak d+4e^{-\beta r}\right).
\tag{10}
\]

Thus (8) can be sharpened to

\[
\boxed{
\|S_{\rm res}\|_+^2
\le\frac{\langle|G|\rangle}{4r}
+\frac{\mathfrak d+4e^{-\beta r}}{2\beta r^2}.}
\tag{11}
\]

The entropy cost controls surplus occupation. The first term is the mandatory occupation needed to balance the retained slow charge. A charge-compatible reset cannot remove it. In a joint many-root system, one pair can have nonzero charge balanced by other roots even when the total fast Cartan charge vanishes; (11) does not replace individual \(|G|\) by the absolute value of that total.

The companion reset note obtains \(\mathfrak d\) or a warmer-reset occupation estimate from actual Gibbs minimality and a relative form bound on \(V\). For a general density it retains an explicit excess-free-energy term. The subsequent [local reset construction](local-thermal-reset.md#conditional-thermal-reset) handles \(f\rho f\) directly by a global trial state, replacing that general defect with the IMS cost and at most one binary entropy. The physical reset and its complete energy comparison remain hypotheses; no localized conditional density is silently treated as a Gibbs state.

## Explicit interaction remainder

Consider a neutral center Majorana \(\eta\), with \(\eta^2=1/2\), and the actual interaction

\[
V=i\kappa\eta S.
\tag{12}
\]

The slow sector may contain other charged degrees of freedom and an arbitrary even slow Hamiltonian. The Majorana \(\eta\) anticommutes with fast fermions. This interaction admits a useful actual-state improvement before estimating its Liouvillian defect.

Set \(F_+=f_++f_-^\dagger\), \(F_-=F_+^\dagger\), and \(B_\pm=i\kappa\eta F_\pm/(2\sqrt\Omega)\). Then

\[
V=\sum_{\sigma=\pm}(a_\sigma^\dagger B_\sigma+B_\sigma^\dagger a_\sigma),
\qquad
\sum_\sigma B_\sigma^\dagger B_\sigma=\frac{\kappa^2}{4\Omega}I.
\]

Completing each annihilation square proves, for every \(\varepsilon>0\),

\[
\boxed{
\mathord\pm V\le\varepsilon K+\frac{\kappa^2}{4\varepsilon r^2}I.}
\tag{12a}
\]

The charge-conditioned fast Gibbs state is fermion-parity even, so the physical reset used in (10) kills the expectation of \(V\). Actual Gibbs minimality therefore gives

\[
\mathfrak d\le-\beta\langle V\rangle
\le\beta\varepsilon\langle K\rangle
+\frac{\beta\kappa^2}{4\varepsilon r^2}.
\]

Optimizing the scalar \(\varepsilon\), including the limiting zero-energy case, yields

\[
\boxed{
\mathfrak d\le\frac{\beta|\kappa|}{r}\langle K\rangle^{1/2},\qquad
\|S_{\rm res}\|_+^2
\le\frac{\langle|G|\rangle}{4r}
+\frac{|\kappa|\langle K\rangle^{1/2}}{2r^3}
+\frac{2e^{-\beta r}}{\beta r^2}.}
\tag{12b}
\]

This controls the resonant spectral source using actual interacting energy and the explicit charge floor. If the physical model requires this pair's own charge to be zero, \(\langle|G|\rangle=0\), and a bounded actual fast energy gives the same \(r^{-3/2}\) norm scale as the canonical high-frequency inverse, up to the displayed thermal term. A global joint charge constraint alone does not set that individual charge term to zero.

The exact calculation in [the dressing note](fast-liouvillian-dressing.md#frozen-physical-homological-dressing) also gives

\[
E=[V,D]
=\frac{i\kappa\eta}{2\Omega\Sigma}
\left(a_+^\dagger a_-^\dagger-a_+a_-\right).
\tag{13}
\]

Let \(B=a_+a_-\). The quadratic-form estimate

\[
(B^\dagger-B)^\dagger(B^\dagger-B)
\le2(BB^\dagger+B^\dagger B)
\le N_b^2+2N_b+2
\]

therefore yields

\[
\boxed{
\|E\|_+^2
\le\frac{\kappa^2}{32r^4}
\left(\frac{\langle K^2\rangle}{r^2}
+\frac{2\langle K\rangle}{r}+2\right).}
\tag{14}
\]

Equations (9) and (14) prove an explicit multiplier estimate in the actual interacting Gibbs state of this model, including arbitrary charged slow degrees of freedom. Only first and second fast excitation moments enter. No operator norm of the extensive interaction is used. A general relative form bound on \(V\) does not by itself prove (14); the estimate uses the source's specific Majorana and oscillator algebra.

## Moving radius

The homological inverse includes both fast coordinates and fast momenta. Its moving-radius defect can therefore be smaller than the derivative of a purely pointwise Schur Majorana.

Keep a fixed real-coordinate oscillator frame and let the separation \(r\) become a slow quantum coordinate, with kinetic energy \(P_r^2/(2M)\). Here \(M\) denotes its kinetic mass. Work on a separated region \(r\ge R>0\), with a boundary realization or a cutoff for which the displayed operators preserve the relevant domains. In this frame the circular oscillator annihilation operators satisfy

\[
\partial_r a_+=\frac{r}{2\Omega^2}a_-^\dagger,
\qquad
\partial_r a_-=\frac{r}{2\Omega^2}a_+^\dagger.
\tag{15}
\]

Put

\[
D_0=\frac{R_+-R_-}{2\sqrt\Omega\,\Sigma},\qquad
b=\frac{r}{2\Omega^2},\qquad a=\frac1\Omega+b.
\]

Direct differentiation, including the oscillator dependence in (15), gives

\[
D'=-aD-bD_0,\qquad D_0'=-aD_0-bD.
\tag{16}
\]

The elementary bounds

\[
a\le\frac3{2r},\quad b\le\frac1{2r},\quad
|a'|\le\frac3{2r^2},\quad |b'|\le\frac1{2r^2},
\qquad D_0^\dagger D_0\le\frac{K}{16r^4}
\]

and (8) imply the operator-form estimates

\[
\boxed{
D'^\dagger D'
\le\frac5{16}\frac{K}{r^6}+\frac9{16r^5},\qquad
D''^\dagger D''
\le\frac52\frac{K}{r^8}+\frac4{r^7}.}
\tag{17}
\]

For the second estimate, (16) gives \(D''=(a^2+b^2-a')D+(2ab-b')D_0\); the two scalar coefficients have magnitude at most \(4/r^2\) and \(2/r^2\), respectively.

The exact slow kinetic defect is

\[
E_{\rm kin}=\left[\frac{P_r^2}{2M},D\right]
=-\frac iM D'P_r-\frac1{2M}D''.
\]

Consequently, in the actual Gibbs density of this moving-radius model,

\[
\boxed{
\begin{aligned}
\|E_{\rm kin}\|_+^2\le{}&
\frac5{8M^2}\left\langle P_r\frac{K}{r^6}P_r\right\rangle
+\frac9{8M^2}\langle P_r r^{-5}P_r\rangle\\
&+\frac5{4M^2}\left\langle\frac{K}{r^8}\right\rangle
+\frac2{M^2}\langle r^{-7}\rangle.
\end{aligned}}
\tag{18}
\]

The weighted momentum insertions are positive quadratic forms. They are retained explicitly; their control does not follow from a first unweighted energy moment. Additional smooth scalar cutoffs contribute the corresponding first and second cutoff derivatives to (16)–(18).

For

\[
H=\frac{P_r^2}{2M}+H_{\rm slow}(r)+H_f(r)+i\kappa(r)\eta S(r),
\]

where the even slow Hamiltonian contains no additional slow momenta, equation (2) holds with \(E=E_{\rm kin}+E_{\rm int}\). Equations (4), (8), (14), and (18) then give a genuine moving-coordinate actual-Gibbs transfer bound, with all quantities averaged in that same density. For variable \(r\), keep the inverse powers inside the expectations in (8) and (14), or bound them by the lower separation \(R\). The fixed-radius entropy formula (11) requires a separate controlled reset when the slow coordinate is quantum; it is not inserted fiber by fiber without that step.

## Moving frame and BFSS scope

In a general block chart, write the slow covariant momenta as \(\Pi_\mu=-i\partial_\mu+\mathcal A_\mu\), and define \(\nabla_\mu D\) by \([\Pi_\mu,D]=-i\nabla_\mu D\). The exact kinetic contribution is

\[
\left[\frac1{2N}\sum_\mu\Pi_\mu^2,D\right]
=-\frac i{2N}\sum_\mu\{\Pi_\mu,\nabla_\mu D\}
=-\frac iN\sum_\mu(\nabla_\mu D)\Pi_\mu
-\frac1{2N}\sum_\mu\nabla_\mu^2D.
\tag{19}
\]

This formula retains the moving-frame connection, rather than replacing covariant derivatives by ordinary frequency derivatives. Geometric potentials and other interactions contribute their own commutators with \(D\). Equation (18) controls the explicit moving-radius part; it is not an estimate of all those additional BFSS terms.

There is an important BFSS region where the charged-slow obstruction is absent. On a fully abelian spectral chart, with every block of rank one, the retained Cartan bosons and fermions are neutral under the residual Cartan gauge group. The entire fast sector consequently has joint Cartan charge zero, and its neutral vacuum reset is gauge compatible. An individual root pair can still have nonzero charge balanced by other roots; applying (12b) separately and deleting each \(|G|\) would be incorrect. The reset should act on the whole fast collection.

A simple occupation bound makes this distinction quantitative. Suppose the frozen fast collection consists of \(M\) balanced pairs with \(r_j\ge R>0\), and let \(\gamma_{\rm joint}\) be its Gibbs density projected onto total Cartan charge zero. Put \(\mathcal N=\sum_j(N_{b,j}+N_{f,j})\). Its vacuum has \(\mathcal N=0\). With \(\lambda=\beta R/2\), the projected denominator contains that vacuum, while the tilted numerator is at most the unprojected product trace. Hence

\[
\log\operatorname{Tr}\gamma_{\rm joint}e^{\lambda\mathcal N}
\le2M\log\left(\frac{1+e^{-\beta R/2}}{1-e^{-\beta R/2}}\right).
\tag{20}
\]

The positive scalar vacuum energy cancels only in this normalized moment. For a whole-sector reset \(\mathcal R\rho=\gamma_{\rm joint}\otimes\rho_{\rm slow}\), where the slow sector is neutral and the tensor description is valid, the entropy inequality therefore gives

\[
\boxed{
\langle\mathcal N\rangle_\rho
\le\frac2{\beta R}\left[
D(\rho\|\mathcal R\rho)
+2M\log\left(\frac{1+e^{-\beta R/2}}{1-e^{-\beta R/2}}\right)\right].}
\tag{21}
\]

There is no mandatory charge term in (21). For \(\beta R\) large its thermal term is \(O(M e^{-\beta R/2})\). Thus a physical reset estimate can feed the source-square occupation bound on this genuine part of the infrared geometry. The [localized thermal reset](local-thermal-reset.md) treats the actual Gibbs localization cost. A coordinate-dependent implementation must still pay its moving-vacuum, orbit, and compression terms; equation (21) alone does not estimate those costs.

The progress is therefore an unconditional actual-state transfer identity with explicit occupation, interaction, and moving-radius estimates. In a fully abelian chart the remaining issue is the moving and interaction remainder together with the physical reset compression. In nonabelian block charts, the charged slow representation can add a mandatory charge floor. Relative form-smallness alone cannot remove it: [the actual interacting counterexample](charged-gibbs-resonance.md) satisfies \(|V|\le\varepsilon K\) with no additive allowance, yet its multiplier ratio stays of order \(\beta\) at fixed temperature as the fast frequency tends to infinity. These are distinct remaining physical estimates, rather than a literal fast Liouvillian gap.
