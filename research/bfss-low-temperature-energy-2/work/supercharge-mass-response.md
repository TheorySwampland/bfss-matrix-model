# Supercharge current and actual mass response

Status: exact finite-mass identities and a new integrable-error reduction for the actual ordinary singlet Gibbs state. The equal-time radius response differs from a supercharge-current response by a rank-uniform error integrable at zero mass. The remaining current estimate is not proved for BFSS. No supertrace, vacuum-energy subtraction, or change of the prescribed limit order is used.

The [entry](../ENTRY.md) was reread in full, together with the current status and the [actual-Gibbs crowding estimate](eigenvalue-crowding.md). The accepted threshold-state manuscript's supercharge normalization is used as in [normalization](normalization.md); its theorem is not audited here.

## Algebra at positive mass

Write \(s=m^2>0\), \(H_s=H_0+sW\), and

\[
W=\frac N2|X|^2,
\qquad H_0=T+V+F.
\]

For a fixed spinor index \(\alpha\), suppress that index and split the massless supercharge as

\[
\begin{aligned}
Q&=K+L,\\
K&=\frac1{\sqrt N}p_i^a\Gamma^i_{\alpha\beta}\psi_\beta^a,\\
L&=\frac{\sqrt N}{2}f_{abc}x_i^bx_j^c
\Gamma^{ij}_{\alpha\beta}\psi_\beta^a,\\
C&=\sqrt N x_i^a\Gamma^i_{\alpha\beta}\psi_\beta^a,
\qquad B=K-2L.
\end{aligned}
\tag{1}
\]

On the invariant compactly supported smooth core,

\[
\boxed{
Q^2=H_0,\quad C^2=W,\quad
\{Q,C\}=D,\quad
[Q,H_s]=-isC,\quad
[H_s,C]=-iB,
}
\tag{2}
\]

where \(D=(X\cdot P+P\cdot X)/2\) is the scalar dilation generator. In particular,

\[
B^2=T+4V-2F.
\tag{3}
\]

For the elementary identities, define \(\chi_{ia}=\Gamma^i_{\alpha\beta}\psi_\beta^a\). The symmetry of the gamma matrices and the vanishing diagonal of \(\Gamma^{ij}\) give \(\{\chi_{ia},\chi_{jb}\}=\delta_{ij}\delta_{ab}\). Hence \(C^2=W\) and \(\{K,C\}=D\). Also \(\{L,C\}=0\): its three-gamma term is antisymmetric in spinor indices, while the one-gamma contractions vanish by color antisymmetry against two equal spatial coordinates. Thus \(\{Q,C\}=D\). The two commutators follow from \([Q,W]=-iC\) and

\[
[Q^2,C]=[Q,D]=-iK+2iL.
\]

The massless square identity gives \(K^2=T\), \(L^2=V\), and \(\{K,L\}=F\) on singlets, proving (3). The gauge terms in the last identity vanish on the specified physical space.

For the thermal spectral use below, the [fixed-rank weighted eigenfunction estimate](gibbs-inertia-transport.md#fixed-rank-weighted-estimate) controls every polynomial position moment and polynomially weighted first derivative at positive mass. Thus \(Q\Psi_n,C\Psi_n,B\Psi_n\) are square integrable. The formal commutator equations, applied distributionally to a smooth eigenvector, place \(H_sQ\Psi_n\) and \(H_sC\Psi_n\) in \(L^2\) as well. Essential self-adjointness of the stipulated realization identifies these vectors with its operator domain. Equivalently, the same matrix-element identities follow by radial cutoff and the weighted tail estimates. This justifies using (2) between energy eigenvectors, beyond its initial compact-core statement.

## Ordinary thermal Ward identity

Let \(\rho=Z^{-1}e^{-\beta H_s}\), and define the Duhamel two-point norm

\[
\mathscr D_\beta(C)
=\frac1\beta\int_0^\beta
\operatorname{Tr}\bigl(\rho\,e^{\tau H_s}Ce^{-\tau H_s}C\bigr)\,d\tau.
\tag{4}
\]

Set \(J=i[Q,C]\), interpreted as a quadratic form when needed. Then

\[
\boxed{\langle J\rangle=\beta s\,\mathscr D_\beta(C)\ge0.}
\tag{5}
\]

This is an ordinary-trace commutator identity. It does not say that an odd anticommutator has zero thermal expectation.

One direct justification uses the discrete spectral basis of the positive-mass operator. If \(H_s|n\rangle=E_n|n\rangle\), then (2) gives

\[
(E_n-E_m)Q_{nm}=isC_{nm}.
\tag{6}
\]

In particular, \(C_{nm}=0\) inside every equal-energy subspace. Pairing the \((n,m)\) and \((m,n)\) terms in the ordinary trace gives (5), with nonnegative factors \((e^{-\beta E_n}-e^{-\beta E_m})(E_m-E_n)\). Finite expectations of \(Q^2\), \(C^2\), and \(B^2\) justify the paired sums by Cauchy–Schwarz and monotone spectral truncation. These expectations are finite at positive mass by the form bounds already used in the crowding note. Thus no cyclic manipulation of a nonexistent massless thermal trace is required.

The related spectral second-moment identity gives

\[
s\langle W\rangle
=\langle T-2V-F/2\rangle.
\tag{7}
\]

This is exactly the thermal virial identity. The supercharge algebra alone therefore does not provide an additional independent radius estimate at this level.

## Integrable equal-time correction

The Duhamel norm in (4) is smaller than the equal-time norm, but their difference admits a useful estimate:

\[
\boxed{
0\le\langle W\rangle-\mathscr D_\beta(C)
\le\frac{\beta^2}{12}\langle B^2\rangle.
}
\tag{8}
\]

For completeness, pair two spectral indices and put \(x=\beta|E_n-E_m|/2\). The ratio of the paired Duhamel weight to its equal-time weight is \(\tanh x/x\). The scalar inequality

\[
0\le1-\frac{\tanh x}{x}\le\frac{x^2}{3}
\]

follows from \(\tanh x\le x\) and \(\tanh x\ge x-x^3/3\). For the latter, the derivative of \(\tanh x-x+x^3/3\) is \(x^2-\tanh^2x\ge0\). Multiplication by the equal-time spectral weight and summation proves (8), because \([H_s,C]=-iB\).

Let \(U=\langle H_s\rangle\) and \(\mu=s\langle W\rangle\). Combining (3) with the thermal virial identity gives

\[
\langle B^2\rangle
=2U-\frac92\langle F\rangle-3\mu.
\]

The existing fermion norm bound and \(0\le\mu\le U\) imply

\[
\boxed{
\frac{\langle B^2\rangle}{N^2}
\le2u_N(\beta,s)+36\sqrt{\frac{u_N(\beta,s)}s},
\qquad u_N=U/N^2.
}
\tag{9}
\]

Indeed, \(|\langle F\rangle|\le8\sqrt{(N^2-1)U/s}\). The logarithmic bound in the [crowding note](eigenvalue-crowding.md#integrable-actual-gibbs-estimate), uniform for \(\beta\) in any compact positive interval \(I\), now makes the right side of (9) at most

\[
C_I\left[1+\log(1/s)+s^{-1/2}\sqrt{1+\log(1/s)}\right].
\tag{10}
\]

This is integrable at \(s=0\), uniformly in rank. In particular, (8) is a bound on the actual BFSS thermal radius, not on the frozen surrogate.

Define the averaged normalized current

\[
j_N(\beta,s)=\frac1{16N^2}\sum_{\alpha=1}^{16}
\langle i[Q_\alpha,C_\alpha]\rangle.
\]

Equations (5), (8), and (9) prove

\[
\boxed{
\frac\beta{N^2}\langle W\rangle
=\frac{j_N(\beta,s)}s+\epsilon_N(\beta,s),
\quad
0\le\epsilon_N(\beta,s)
\le\frac{\beta^3}{12}
\left[2u_N+36\sqrt{u_N/s}\right].
}
\tag{11}
\]

Consequently the signed mass response in the [temperature-ratio criterion](temperature-ratio.md#signed-mass-response) is

\[
\frac{j_N(\beta,s)-j_N(\beta_*,s)}s
+\epsilon_N(\beta,s)-\epsilon_N(\beta_*,s),
\tag{12}
\]

and the error difference is already controlled by a rank-uniform integrable function. The remaining singular estimate can therefore be targeted at the ordinary supercharge current rather than at the full equal-time radius.

## Current structure

Let \(n=9(N^2-1)\). For each fixed spinor index, the exact compact-core decomposition is

\[
\boxed{
J=\frac n2
+i\sum_{ia,jb}x_j^bp_i^a[\chi_{ia},\chi_{jb}]
+2iLC.
}
\tag{13}
\]

The first term is the canonical contact term. The second is an angular momentum coupled to the original fermions. The third is a cubic matrix-coordinate fermion bilinear. Neither of the last two terms is deleted by using an ordinary thermal trace. The cubic term is Hermitian because \(\{L,C\}=0\).

There are also exact algebraic symmetries,

\[
\{J,C\}=C,\qquad[J,W]=0.
\tag{14}
\]

Away from the measure-zero origin, \(S=C/\sqrt W\) is a gauge-invariant Hermitian unitary. Equivalently,

\[
SJS=1-J.
\tag{15}
\]

These identities pair the angular-current spectrum about \(1/2\), but \(S\) does not commute with \(H_s\). They do not pair the ordinary Gibbs weights and do not force \(\langle J\rangle=1/2\). A bound on the fraction of weak inertia directions likewise does not by itself control the angular and cubic expectations in (13).

## Exact oscillator mechanism

The current target has a particularly simple realization in one supersymmetric oscillator. Take \(\{\eta_a,\eta_b\}=\delta_{ab}\), and set

\[
Q=p\eta_1+r x\eta_2,\qquad C=x\eta_1,\qquad
H_s=\frac{p^2+(r^2+s)x^2}{2}-ir\eta_1\eta_2.
\]

Here \(r\ge0\), \(\Omega=\sqrt{r^2+s}\), and

\[
J=\frac12-2irx^2\eta_1\eta_2.
\]

The ordinary bosonic and fermionic traces factor. They give exactly

\[
\langle J\rangle
=\frac12\left[1-\frac r\Omega
\coth\frac{\beta\Omega}{2}\tanh\frac{\beta r}{2}\right].
\tag{16}
\]

Writing \(q=r/\Omega\in[0,1]\) and \(x=\beta\Omega/2\), concavity and monotonicity of \(\tanh\) give \(q\tanh x\le\tanh(qx)\le\tanh x\). Therefore

\[
\boxed{
0\le\langle J\rangle\le\frac{s}{2(r^2+s)}.
}
\tag{17}
\]

For sixteen independent such oscillators, corresponding to the unprojected frozen root trace, the upper bound is \(8s/(r^2+s)\). Thus \(j/s\), rather than the full equal-time radius, is already the inverse-gap object after the supersymmetric cancellation. At \(r=0\), the single oscillator has \(\langle J\rangle=1/2\), independent of temperature, so its singular contribution cancels in (12). A free relative Cartan sector with \(9(N-1)\) coordinates similarly has current \(9(N-1)/2\).

Equation (17) is a thermal identity for the explicitly quadratic auxiliary model. It is not an operator inequality for the full BFSS current. The full interacting \(L\) is quadratic in all matrix coordinates; its cubic contribution in (13), and its coupling to angular motion, are precisely absent from this frozen calculation. The [crowding estimate](eigenvalue-crowding.md) would make an actual current bound of the form suggested by (17) integrable, but no transfer theorem proving that bound has been obtained here.

The concrete remaining task from this route is to bound \([j_N(\beta,s)-j_N(\beta_*,s)]/s\), or to control the complete ordinary expectation in (13) by the established inertia inverse moment and a temperature-independent soft contribution. The equal-time correction in (11) is no longer an obstacle. The planar-limit and exact low-temperature coefficient questions remain separate and unresolved.
