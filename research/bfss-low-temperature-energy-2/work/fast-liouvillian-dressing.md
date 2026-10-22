# Physical Majorana dressing and its thermal remainder

This continuation constructs two genuine physical dressed fermion fields. A pointwise Schur dressing removes the first-order fast component of the Yukawa commutator and leaves an explicit kinetic derivative term. A frozen neutral oscillator dressing inverts only the counterrotating channel; its unresolved exchange channel is controlled by excitation energy but has no uniform inverse Liouvillian. The companion [fast singlet calculation](fast-singlet-resonance.md) proves that canonical thermal weights nevertheless recover an averaged multiplier gain of order the inverse fast frequency.

These results identify a usable second-order mechanism and its precise limits. They do not bound the full interacting BFSS center/internal covariance or the exterior cubic current. The [entry](../ENTRY.md) was reread in full. The forum is closed and no partner unit is used.

## Pointwise Schur dressing

Use the convention of [the Yukawa current note](yukawa-curvature-current.md):

\[
F=-O_{\mathsf D},\qquad O_{\mathsf D}=\frac12\psi^{\mathsf T}\mathsf D\psi,
\qquad \mathsf D=\sum_{i=1}^9\Gamma^i\otimes\operatorname{ad}_{X_i}.
\tag{1}
\]

In the real Majorana coefficient basis, \(\mathsf D\) is imaginary antisymmetric and Hermitian. Work on a smooth gauge-equivariant block region, and let \(P(X)\) project onto spinors with block-diagonal color; set \(Q=1-P\). Write \(X_i=B_i+Y_i\), with \(B_i\) block diagonal and \(Y_i\) off block. A real unit coefficient vector \(h(X)\) in a block-center spinor direction satisfies

\[
Ph=h,\qquad P\mathsf D h=0.
\tag{2}
\]

Indeed \(\operatorname{ad}_{B_i}h=0\), while \(\operatorname{ad}_{Y_i}h\) is off block. This is an algebraic property of the center direction, without a claim that the corresponding ordinary cubic current vanishes.

Suppose the fast compression is invertible on the region, with

\[
\mathsf D_F=Q\mathsf DQ\big|_{\operatorname{ran}Q},\qquad
\|\mathsf D_F^{-1}\|\le g^{-1},\qquad
\varepsilon=\|P\mathsf DQ\|.
\tag{3}
\]

The assumed gap in (3) is a pointwise one-particle gap. In a block decomposition it requires a separate comparison with the internal and off-block terms; longitudinal separation alone is not silently substituted for it. Set

\[
\mathsf R=Q\mathsf D_F^{-1}Q,\qquad
q=\mathsf R\mathsf D h,\qquad
\widetilde h=h-q,\qquad
\widehat h=\frac{h-q}{\sqrt{1+\|q\|^2}}.
\tag{4}
\]

The vector \(q\) is real because both \(\mathsf R\) and \(\mathsf D\) are imaginary; it lies in \(\operatorname{ran}Q\), orthogonal to \(h\). Thus \(\widehat h\) is a real unit vector. Direct multiplication gives

\[
\begin{aligned}
Q\mathsf D\widetilde h&=0,\\
P\mathsf D\widetilde h&=-P\mathsf DQ\mathsf D_F^{-1}Q\mathsf D h,
\end{aligned}
\qquad
\|q\|\le\frac{\varepsilon}{g},\qquad
\|\mathsf D\widehat h\|\le\frac{\varepsilon^2}{g}.
\tag{5}
\]

Consequently the dressed field

\[
U_{\widehat h}=\sqrt2\,\widehat h^{\mathsf T}\psi
\tag{6}
\]

is Hermitian, obeys \(U_{\widehat h}^2=1\), and is gauge invariant whenever the input block data and center vector are gauge equivariant. It therefore preserves the physical singlet Hilbert space. The transpose in the exact CAR commutator is important:

\[
[F,U_{\widehat h}]=-\sqrt2\,(\mathsf D\widehat h)^{\mathsf T}\psi,
\qquad
[F,U_{\widehat h}]^\dagger[F,U_{\widehat h}]
=\|\mathsf D\widehat h\|^2I.
\]

In particular,

\[
\boxed{
[F,U_{\widehat h}]^\dagger[F,U_{\widehat h}]
\le\frac{\varepsilon^4}{g^2}I.}
\tag{7}
\]

This is a second-order fast-coupling gain for the multiplication part of the Hamiltonian. It is not a statement about the spectrum of the full thermal Liouvillian.

## Moving kinetic defect

Let \(f\) be a real smooth gauge-invariant cutoff supported in the block region, with \(0\le f\le1\), and assume it vanishes before any boundary where the frame ceases to be smooth. Put

\[
a=f\widehat h,\qquad A=\sqrt2\,a^{\mathsf T}\psi=fU_{\widehat h},
\qquad
\Gamma_a(X)=\sum_\mu\|\partial_\mu a(X)\|^2.
\tag{8}
\]

Here \(\mu\) runs over all real matrix coordinates, and \(P_\mu=-i\partial_\mu\). The exact commutator is

\[
[T,A]=-
\frac iN\sum_\mu(\partial_\mu A)P_\mu
-\frac1{2N}\Delta A.
\tag{9}
\]

For every vector in its form domain, pointwise Cauchy–Schwarz gives

\[
\left\|\sum_\mu(\partial_\mu A)P_\mu\Phi\right\|^2
\le\sum_\mu\langle P_\mu\Phi,\Gamma_a P_\mu\Phi\rangle.
\tag{10}
\]

This uses \(\|\sqrt2\,b^{\mathsf T}\psi\|=\|b\|\) for real coefficient vectors \(b\). It leaves the weighted kinetic insertion intact instead of estimating it by an unweighted moment. Since the scalar potentials commute with \(A\), (7)–(10) imply

\[
\boxed{
\begin{aligned}
\langle[H_s,A]^\dagger[H_s,A]\rangle
\le{}&\frac4{N^2}
\sum_\mu\langle P_\mu\Gamma_a P_\mu\rangle
+\frac1{N^2}\langle\|\Delta a\|^2\rangle\\
&+2\left\langle f^2\frac{\varepsilon^4}{g^2}\right\rangle.
\end{aligned}}
\tag{11}
\]

The statement holds for every state with these finite form expectations. A sharper Clifford contraction may improve the first term for a particular frame, as it does for the radial field in [the covariance estimate](radial-fermion-covariance.md#commutator-estimate); such an improvement is not automatic for a moving spectral block.

All derivative terms in (11) can be differentiated explicitly. With \(\mathsf A_F=Q\mathsf DQ\) acting on the full coefficient space, the reduced inverse satisfies

\[
d\mathsf R=-\mathsf R(d\mathsf A_F)\mathsf R
+(dQ)\mathsf R+\mathsf R(dQ),
\qquad
d\mathsf A_F=(dQ)\mathsf DQ+Q(d\mathsf D)Q+Q\mathsf D(dQ).
\tag{12}
\]

Thus

\[
dq=(d\mathsf R)\mathsf D h
+\mathsf R(d\mathsf D)h+\mathsf R\mathsf D(dh).
\tag{13}
\]

The derivative of \(\widehat h\) follows by differentiating its scalar normalization in (4). Even for a fixed block projection, (13) contains a term of size \(g^{-1}\,d\mathsf D\), with no additional small off-block factor. In the oscillator vacuum its contraction with a fast momentum can therefore be as large as the original undressed Yukawa source. This is why (7) alone does not establish a second-order estimate for \([H_s,U_{\widehat h}]\).

## Actual conditional covariance

Let \(\rho\) now be the actual positive-mass singlet Gibbs state and let

\[
\mathsf M_X=1-2\operatorname{Tr}_{\rm F}(\gamma_X\psi\psi^{\mathsf T})
\]

be its conditional covariance. The bounded physical test-field argument from [the radial covariance note](radial-fermion-covariance.md#actual-conditional-covariance-row) applies to any real smooth unit coefficient field. It gives

\[
\boxed{
\mathbb E_\rho[f^2\|\mathsf M_X\widehat h\|]
\le\frac\beta2
\langle[H_s,A]^\dagger[H_s,A]\rangle_\rho^{1/2}.}
\tag{14}
\]

Equations (11) and (14) are an actual-Gibbs estimate with an explicit second-order Yukawa term and explicit moving kinetic remainders. No Gaussian conditional-state assumption enters them.

Returning to the original center direction has a further cost. Since

\[
\|h-\widehat h\|^2
=2\left(1-\frac1{\sqrt{1+\|q\|^2}}\right)
\le\|q\|^2,
\]

the contraction property \(\|\mathsf M_X\|\le1\) yields only

\[
\mathbb E_\rho[f^2\|\mathsf M_Xh\|]
\le\frac\beta2\langle[H_s,A]^\dagger[H_s,A]\rangle_\rho^{1/2}
+\mathbb E_\rho\left[f^2\frac\varepsilon g\right].
\tag{15}
\]

A second-order statement for the original center/internal current must therefore also control the correlation of the induced fast component \(q\). Merely rotating the frame does not remove it.

## Frozen physical homological dressing

The [fast singlet note](fast-singlet-resonance.md#physical-pair) supplies an explicit physical model of that fast component. Its two charged bosons and two charged fermions have

\[
H_f=\Omega(N_b+1)+r(N_f-1),\qquad
K=\Omega N_b+rN_f,\qquad
\Omega=\sqrt{r^2+s},\qquad \Sigma=\Omega+r,
\tag{16}
\]

and residual charge \(G=N_{a+}-N_{a-}+N_{f+}-N_{f-}\). The source

\[
S=S_{\rm res}+S_{\rm ctr}
=\frac{R_++R_-+C_++C_-}{2\sqrt\Omega}
\tag{17}
\]

is neutral, with \(R_+=a_+^\dagger f_++a_-^\dagger f_-\), \(C_+=a_+^\dagger f_-^\dagger+a_-^\dagger f_+^\dagger\), and minus subscripts denoting adjoints. Its two Liouvillian frequencies are \(\Omega-r\) and \(\Sigma\). They obey the exact square identities

\[
S_{\rm res}^2=\frac{N_b+N_f}{4\Omega}
\le\frac{K}{4r^2},\qquad
S_{\rm ctr}^2=\frac{N_b+2-N_f}{4\Omega}.
\tag{18}
\]

Invert only the second frequency:

\[
D_{\rm ctr}=\frac{C_+-C_-}{2\sqrt\Omega\,\Sigma},\qquad
D_{\rm ctr}^\dagger=-D_{\rm ctr},\qquad
[H_f,D_{\rm ctr}]=S_{\rm ctr}.
\tag{19}
\]

This inverse is uniformly controlled in excitation energy:

\[
\boxed{
D_{\rm ctr}^\dagger D_{\rm ctr}
=\frac{N_b+2-N_f}{4\Omega\Sigma^2}
\le\frac{K}{16r^4}+\frac1{8r^3}.}
\tag{20}
\]

Adjoin a neutral center Majorana \(\eta\), with \(\eta^2=1/2\), anticommuting with the fast fermions, and consider the frozen Hamiltonian

\[
H=H_f+i\kappa\eta S.
\]

The Hermitian physical field

\[
\eta_{\rm dr}=\eta+i\kappa D_{\rm ctr}
\tag{21}
\]

is an approximate zero-frequency eigenoperator. Its exact defect on the finite-particle core is

\[
\boxed{
[H,\eta_{\rm dr}]
=-i\kappa S_{\rm res}
-\frac{\kappa^2\eta}{2\Omega\Sigma}
\left(a_+^\dagger a_-^\dagger-a_+a_-\right).}
\tag{22}
\]

To check the second term, the CAR give

\[
\{S,D_{\rm ctr}\}
=\frac{a_+^\dagger a_-^\dagger-a_+a_-}{2\Omega\Sigma},
\]

while \([i\kappa\eta S,\eta]=-i\kappa S\) and \([i\kappa\eta S,i\kappa D_{\rm ctr}]=-\kappa^2\eta\{S,D_{\rm ctr}\}\). Every term is charge neutral, so (22) is an identity on the physical sector itself. The field (21) is thermally square integrable; it is not asserted to be a bounded canonical Majorana. Indeed \(\eta_{\rm dr}^2=1/2+\kappa^2D_{\rm ctr}^\dagger D_{\rm ctr}\).

The first-order residual in (22) is annihilated by the fast vacuum and otherwise controlled by (18). It cannot be inverted with a uniform \(1/r\) cost: its frequency \(\Omega-r=s/(\Omega+r)\) tends to zero, and its thermal weight at fixed \(\beta r\) remains positive. Thus a full homological inversion would introduce an artificial inverse-mass singularity.

## Thermal gain and remaining transfer

The appropriate thermal function is

\[
g_\beta(\omega)=\frac{\tanh(\beta\omega/2)}{\omega},\qquad g_\beta(0)=\frac\beta2,
\]

which has no inverse-mass singularity. In the Gibbs state of the isolated pair projected to its own \(G=0\) sector, the companion calculation proves

\[
\boxed{
\|g_\beta(\mathcal L_f)S\|_+
\le\frac{\sqrt{3/10}}r\,\|S\|_+,
\qquad \mathcal L_f=[H_f,\cdot].}
\tag{23}
\]

This is an averaged thermal multiplier gain, despite the genuine low-frequency resonance. Its proof retains the positive massive vacuum energy in the partition function. Canonical occupation weights, rather than a spectral gap premise, suppress the low-frequency contribution. The [conditional joint-projection extension](fast-singlet-resonance.md#conditional-joint-cartan-extension) also treats independent balanced root factors under a common Cartan projection when the spectator charge partition coefficients are bounded by their zero-charge coefficient.

An arbitrary stationary marginal need not have these weights: the physical state with no bosons and both fermions occupied has \(S_{\rm ctr}\) norm zero and \(S_{\rm res}\) norm nonzero. Its multiplier ratio tends to \(\beta/2\) as \(s\downarrow0\), so no constant independent of \(\beta r\) can give (23) in that generality. An excitation-energy budget alone gives (18), not the canonical suppression.

For the interacting BFSS application the outstanding work is consequently concrete: control the moving kinetic terms in (11), the induced fast covariance in (15), and the thermal weight of the resonant source after coupling to the charged slow sector. The frozen second-order center/internal cancellation in [the center Yukawa note](center-yukawa-vertex.md#vacuum-contraction) is compatible with this construction, but it supplies none of those dynamical estimates by itself. These three remainders still prevent an integrable bound on the complete exterior current.

The subsequent [actual thermal transfer](thermal-source-transfer.md) turns the partial homological inverse into an exact identity for the interacting Liouvillian, with explicit resonant occupation and commutator remainders. It also bounds the pair model's interaction and moving-radius defects. The full BFSS connection and weighted-current estimates remain beyond those pair calculations.
