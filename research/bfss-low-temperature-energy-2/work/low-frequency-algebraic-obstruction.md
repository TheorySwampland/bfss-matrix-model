# Low-frequency algebraic obstruction

The exact zero-frequency part of the projected Majorana remainder is already bounded by the gauge cubic in the actual Gibbs state. The unresolved part consists of nonzero Liouvillian frequencies approaching zero. The frozen-orbit relative kinetic term survives physical Gauss law when the signed Hessian defect vanishes, and the ordinary-current supercharge bridge has a common kernel for all sixteen supercharges with nonzero exact zero-frequency norm in the actual regulated thermal space. A separate actual-state argument proves that an energy resolvent does not make the coordinate Majorana source bounded.

Neither obstruction is a counterexample to the desired low-frequency estimate for the specified multiplication probe. No estimate for a fixed nonzero frequency window is proved here. The new conclusions are an exact zero-mode bound and explicit limits on cancellation by local quotient algebra or inversion of the supercharge bridge.

The [entry](../ENTRY.md) was reread in full. This uses [projected Majorana completion](projected-majorana-completion.md), [frozen-orbit supercharge current](frozen-orbit-supercharge-current.md), and [gauge current and supercharge bridge](gauge-current-supercharge-bridge.md). The actual Hamiltonian and physical singlet space are retained throughout. The AI forum is closed and no partner unit is used.

## Exact zero mode

Let \(\mathcal L_s U=[H_s,U]\) on the positive Duhamel Hilbert space of the actual regulated physical Gibbs state. Write

\[
E_s=\mathbf1_{\{0\}}(\mathcal L_s),
\qquad
\Pi_\omega=\mathbf1_{[-\omega,\omega]}(\mathcal L_s).
\tag{1}
\]

The exact projected identity is

\[
\mathscr R_{\alpha,a}
=[H_s,\zeta_\alpha]+\frac8N\mathscr K_{\alpha,a}.
\tag{2}
\]

For the smooth probes in the established positive-mass domain, spectral calculus gives

\[
\boxed{
E_s\mathscr R_{\alpha,a}
=\frac8N E_s\mathscr K_{\alpha,a}.}
\tag{3}
\]

In particular, with the normalization of the projected-completion note,

\[
\begin{aligned}
\xi_{a,0}^2
&=\frac1{16N}\sum_\alpha
\|E_s\mathscr R_{\alpha,a}\|_\beta^2,\\
\kappa_a^2
&=\frac1{16N^3}\sum_\alpha
\|\mathscr K_{\alpha,a}\|_\beta^2
\le\frac{81\Lambda^2}{32a},
\end{aligned}
\]

\[
\boxed{
\xi_{a,0}\le8\kappa_a
\le\frac{9\sqrt2\,\Lambda}{\sqrt a}.}
\tag{4}
\]

This is an actual-state estimate, without a radius or displacement factor. If \(a(s)=s^{-2\alpha}\) with \(\alpha>0\), its full-supercharge KMS contribution after division by \(s\) has the integrable envelope \(C_I s^{-1+\alpha}\sqrt{\log(e/s)}\).

The remaining band has the exact expression

\[
\boxed{
(\Pi_\omega-E_s)\mathscr R_{\alpha,a}
=\mathcal L_s\Pi_\omega\zeta_\alpha
+\frac8N(\Pi_\omega-E_s)\mathscr K_{\alpha,a}.}
\tag{5}
\]

At each fixed rank and positive mass, strong spectral continuity implies that its Duhamel norm tends to zero as \(\omega\downarrow0\). This statement supplies no rate uniform in rank or mass and does not authorize choosing a shrinking window in the existing high-frequency estimate. Equation (4) separates the exact zero mode from that unresolved accumulation problem.

## Relative charge on a physical slice

Use the \(SU(2)\) Hilbert–Schmidt orthonormal matrices \(t_a=\mathrm{Pauli}_a/\sqrt2\), so \([t_a,t_b]=i\sqrt2\epsilon_{abc}t_c\). Fix \(b>0\), and let the target orbit have representative

\[
C_1=bt_3,\qquad C_{I>1}=0.
\tag{6}
\]

The nearest projection onto this orbit, for \(X_1\ne0\), is

\[
B_1(X)=b\frac{X_1}{|X_1|_{\rm HS}},
\qquad B_{I>1}=0.
\tag{7}
\]

It is a smooth invariant gradient. Taking the lattice spacing \(L=\sqrt2b\) makes (6) a centered quantized spectrum. Sufficiently small normal displacements are therefore also in the frozen region of the quantized Moreau probe.

At the configurations

\[
X_1=bt_3,\qquad
X_2=\varepsilon t_3+\delta t_1,
\qquad X_{I>2}=0,
\tag{8}
\]

choose \(0<\varepsilon\ll b\) and \(0<\delta\ll b\). For example, \(\sqrt{\varepsilon^2+\delta^2}<b/[2(1+\lambda)]\) is within the normal-displacement condition in the quantized-probe note. The orbit curvature has no component in spatial direction two. Consequently the shape operator and Hessian at (8) satisfy

\[
\boxed{
S_n=0,\qquad
H=DB=P_{\{(I,a)=(1,1),(1,2)\}},
\qquad H-H^2=0.}
\tag{9}
\]

For an arbitrary real momentum scale \(t\), take the cotangent vector

\[
p_1=\frac\varepsilon b\,t\,t_1,
\qquad p_2=-t\,t_1,
\qquad p_{I>2}=0.
\tag{10}
\]

The two nonzero commutators cancel:

\[
\sum_I[X_I,p_I]
=i\sqrt2\varepsilon t\,t_2
-i\sqrt2\varepsilon t\,t_2=0.
\tag{11}
\]

Thus \(A_X^*p=0\), which is precisely the principal-symbol constraint imposed by physical Gauss law. For \(\delta>0\), the common stabilizer is discrete, so these are ordinary physical slice cotangent directions. Nevertheless

\[
Hp=\left(\frac\varepsilon b\,t\,t_1,0,\ldots,0\right)\ne0.
\tag{12}
\]

The bounded gauge cubic and the Yukawa commutator are multiplication operators. Therefore the frozen relative remainder has the nonzero physical first-order symbol

\[
\boxed{
\sigma_1(\mathcal R_{\alpha,n})(X,p)
=-\frac{i\varepsilon t}{Nb}\,
\sigma_{\alpha,1,1}.}
\tag{13}
\]

The same physical symbol appears in the soft-filter remainder: \(Q_ap=p\), and the coefficient contraction is \(p^{\mathsf T}Q_aH\sigma_\alpha=(Hp)\cdot\sigma_\alpha\).

The Yukawa coefficient can simultaneously be made arbitrarily small:

\[
[n_2,B_1]=-i\sqrt2\,b\delta\,t_2
\longrightarrow0\qquad(\delta\downarrow0),
\tag{14}
\]

while (13) remains unchanged. Its positive completed square has the physical principal symbol

\[
\boxed{
\sigma_2\left(
\frac1{16}\sum_\alpha
(i\sqrt N\,\mathcal R_{\alpha,n})^2
\right)(X,p)
=\frac{\varepsilon^2t^2}{2Nb^2}.}
\tag{15}
\]

The signed Hessian defect vanishes exactly at this point. The connection and Clifford curvature terms in the completed square have differential order at most one, while the Yukawa multiplier has order zero. They cannot cancel the nonzero order-two symbol (15). Physical Gauss law has already been imposed in (11).

This excludes an exact local removal of the relative kinetic term by the proposed signed algebra. It does not turn a physical high-momentum symbol into a low-Liouvillian-frequency state. Suppression of (13) in a fixed low-frequency Gibbs band would have to use spectral information beyond this local cancellation claim.

## Common supercharge kernel

There is a separate obstruction directly in the actual regulated thermal operator space. Let \(\Pi=(-1)^F\) be physical fermion parity. It is gauge invariant and satisfies

\[
\Pi^2=I,\qquad
\{\Pi,Q_\alpha\}=0,\qquad
[\Pi,H_0]=[\Pi,H_s]=0.
\tag{16}
\]

Choose a bounded nonnegative function \(f\), supported in a compact subset of \((0,\infty)\), with \(f(H_0)\ne0\). Define a common even current and sixteen odd sources by

\[
\boxed{
J_f=\Pi f(H_0),\qquad
C_{f,\alpha}=\frac i2\Pi Q_\alpha H_0^{-1}f(H_0).}
\tag{17}
\]

These are bounded physical Hermitian operators. On the support of \(f\), the inverse is bounded. Anticommutation with parity and \(Q_\alpha^2=H_0\) give exactly

\[
\boxed{
i[Q_\alpha,C_{f,\alpha}]=J_f,
\qquad
\{Q_\alpha,J_f\}=i[H_0,C_{f,\alpha}]=0
\quad(\alpha=1,\ldots,16).}
\tag{18}
\]

This common kernel survives the actual positive-mass thermal projection. Since \(\Pi\) is a unit vector in the Duhamel space and belongs to \(\ker\mathcal L_s\),

\[
\boxed{\begin{aligned}
(\Pi,E_sJ_f)_\beta
&=(\Pi,J_f)_\beta
=\langle f(H_0)\rangle_{\beta,s}>0,\\
\|E_sJ_f\|_\beta
&\ge\langle f(H_0)\rangle_{\beta,s}>0.
\end{aligned}}
\tag{19}
\]

The positivity is strict because the positive-mass Gibbs density is faithful on the physical space and \(f(H_0)\) is a nonzero positive operator. The same lower bound holds for \(\|\Pi_\omega J_f\|_\beta\) for every \(\omega\ge0\). No commutation of the regulated density with \(Q_\alpha\) was assumed.

Thus the one-supercharge or sixteen-supercharge anticommutator bridge cannot be inverted to control the low-frequency norm of an arbitrary ordinary current. Its common kernel is present in the actual BFSS thermal Hilbert space, rather than only in an auxiliary oscillator.

The restrictions of this statement matter. The sources in (17) are not the prescribed coordinate-linear Majorana multipliers, and they generally do not commute with \(W\). Hence \(i[H_s,C_{f,\alpha}]\) also contains \(is[W,C_{f,\alpha}]\). Equation (19) is a norm lower bound, not a lower bound for \(\langle J_f\rangle\), and no rank-uniform lower bound is claimed. It does not contradict (4): that bound concerns the Hamiltonian-commutator remainder, whereas (19) concerns an ordinary current.

In fact the ordinary mean of a rank-scaled version is integrably small. Set \(J_{f,N}=\Pi f(H_0/N^2)\) and use the corresponding source (17). Its norm is at most \((2N)^{-1}\sup_{e>0}|f(e)|/\sqrt e\). Moving the full supercharge in ordinary KMS, using \([H_s,Q_\alpha]=isC_{X,\alpha}\), and using \(sW\le H_s\) give

\[
\boxed{
|\langle J_{f,N}\rangle|
\le\frac\beta2\sqrt{s u_s}
\sup_{e>0}\frac{|f(e)|}{\sqrt e},
\qquad u_s=\frac{\langle H_s\rangle}{N^2}.}
\tag{20}
\]

The established logarithmic energy bound makes (20) mass integrable after division by \(s\). This further separates the norm obstruction from the signed thermal target.

## Clifford degree boundary

The parity example does not exclude every use of sixteen-supercharge structure. At a frozen Clifford symbol, let \(\gamma_1,\ldots,\gamma_{16}\) be orthonormal Majoranas normalized by \(\{\gamma_\alpha,\gamma_\beta\}=2\delta_{\alpha\beta}\). If an even Clifford monomial \(M\) contains exactly \(r\) of these sixteen generators, conjugation gives

\[
\boxed{
\sum_{\alpha=1}^{16}
\{\gamma_\alpha,\{\gamma_\alpha,M\}\}
=4(16-r)M.}
\tag{21}
\]

For each generator contained in \(M\) the corresponding term is zero; every other generator contributes \(4M\). In particular, on scalar and quadratic local Clifford symbols the eigenvalue is at least \(56\), whereas the full sixteen-generator chirality lies in the kernel.

The unspectrally projected local current of a multiplication Majorana has Clifford degree zero or two. This is additional structure absent from (17). Equation (21) is a symbol-level positive gap, not a coercive estimate in the actual thermal space: the bosonic coefficients do not commute, normalization by the full energy is nonlocal, and Liouvillian projection need not preserve the local Clifford degree. Any extension would have to retain those operator effects. The generic kernel result therefore leaves this more specific direction open.

The ordering obstruction is already explicit in one free Cartan coordinate, without using a thermal calibration. Take \(Q_\alpha=p\psi_\alpha/\sqrt N\), \(\{\psi_\alpha,\psi_\beta\}=\delta_{\alpha\beta}\), and the scalar Clifford-degree-zero current \(J_B=b'(x)/2\). Then

\[
\boxed{
\sum_{\alpha=1}^{16}\{Q_\alpha,\{Q_\alpha,J_B\}\}
=\frac{16}{N}p\,b'\,p-\frac4N b''',
\qquad
\mathcal S(J_B)(p,q)=\frac8N(p+q)^2J_B(p,q).}
\tag{22}
\]

Thus the multiplier vanishes at the opposite-momentum, equal-\(H_0\)-energy pairs \(p=-q\ne0\). For example, \(b'=1+\varepsilon\cos(kx)\), \(0<\varepsilon<1\), has a nonzero Fourier component through \(p=-q=k/2\), while remaining the Hessian of a convex Lipschitz-gradient field. Wave packets near that pair expose the small denominator. Multiplication by a positive \(H_0\) resolvent does not remove it. The third-derivative term is precisely the ordering contribution omitted by the frozen Clifford argument. This is an operator-ordering obstruction, not a conclusion about the actual signed Gibbs expectation.

## Actual resolvent source

At physical rank two, for every fixed \(\mu>0\),

\[
\boxed{
C_{X,\alpha}(H_0+\mu)^{-1}
\quad\text{and}\quad
C_{X,\alpha}(H_0+\mu)^{-1/2}
\quad\text{are unbounded.}}
\tag{23}
\]

This follows from existing actual-state estimates, rather than a free model. The [actual rank-two infrared current](weak-commuting-infrared-current.md) proves

\[
\langle W\rangle_{2,\beta,s}
\sim\frac9{2\beta s}.
\tag{24}
\]

The same actual heat asymptotic gives \(Z_2(\beta/2,s)/Z_2(\beta,s)\to2^9\). The elementary spectral inequality \(E^2e^{-\beta E}\le16(e^2\beta^2)^{-1}e^{-\beta E/2}\) therefore bounds \(\langle H_s^2\rangle\) uniformly as \(s\downarrow0\) at rank two. The strong fourth-radius estimate in [radius moment Gibbs transfer](radius-moment-gibbs-transfer.md#actual-fourth-radius-moment) then gives

\[
\begin{aligned}
\langle H_s^2\rangle+s^2\langle W^2\rangle
&=O(1),\\
\langle H_0^2\rangle
&\le2\langle H_s^2\rangle
+2s^2\langle W^2\rangle
=O(1).
\end{aligned}
\tag{25}
\]

The second inequality is the vector-norm inequality for \(H_0=H_s-sW\); it does not square the form inequality \(H_0\le H_s\). The strong radius note proves \(s\langle W^2\rangle\le\langle H_sW\rangle+1/4\) using the exact radial double commutator. Its weaker predecessor alone would not suffice for (25).

If the first operator in (23) had norm \(K\), then \(C_{X,\alpha}^2=W\) would give the quadratic-form inequality

\[
W\preceq K^2(H_0+\mu)^2.
\tag{26}
\]

Taking its actual Gibbs expectation contradicts (24)–(25). The inverse-square-root claim follows in the same way from \(W\preceq K^2(H_0+\mu)\) and the resulting bounded first-energy moment.

The argument also applies to a fixed multiplication probe \(B\) satisfying
\(\langle W_{X-B}\rangle=o(s^{-1})\) at rank two: the position-space triangle inequality gives \(\langle W_B\rangle/\langle W\rangle\to1\). In particular, the fixed-parameter smooth [regularized commuting probe](regularized-commuting-probe.md) has this property. This extension concerns fixed operators; it does not infer unboundedness of each member of an arbitrary mass-dependent family from a limit in which the member changes.

The exact zero mode and the signed parity mean have positive bounds, but no gain for the specified source in a fixed nonzero low-frequency band is obtained. The local cancellation, generic bridge inversion, and bounded-resolvent-source shortcuts fail under the precise scopes above. No impossibility of the target signed current is asserted.
