# Random-label commuting source

Independent phases attached to joint spectral labels give a closed gauge-invariant quantization target. Their differences survive trace centering. The associated Moreau fields can therefore be averaged at the level of the complete supercharge source, with the same mass-integrable replacement error as the deterministic quantized probe.

Two positive statements survive this construction. First, adjoining the zero tuple gives a mean source with zero derivative at the origin, so phase averaging does not return the original field \(X\). Second, an averaged soft inverse-gap sum on any selected target orbit is bounded by \(C(R/L)^2\), uniformly in rank and in the selection of that orbit. Neither statement controls the complete current throughout its interpolation region.

The [entry](../ENTRY.md) was reread in full. The closed-set Moreau construction and its approximation inequality are those of [quantized commuting probe](quantized-commuting-probe.md). The complete-current Ward estimate is from [regularized commuting probe](regularized-commuting-probe.md).

## Random target

Let \(N\ge2\), \(L>0\), and let \(\theta_1,\ldots,\theta_N\) be independent uniform points of \(\mathbb T^9=\mathbb R^9/\mathbb Z^9\). Choose representatives in \([0,1)^9\). For each fixed realization set

\[
\begin{aligned}
c_a(k,\theta)
&=L\left(k_a+\theta_a-\frac1N\sum_b(k_b+\theta_b)\right),
\qquad k_a\in\mathbb Z^9,\\
\Lambda_{L,\theta}
&=\left\{U\operatorname{diag}(c_a(k,\theta))U^*:k\in(\mathbb Z^9)^N\right\},\\
\Lambda^0_{L,\theta}&=\Lambda_{L,\theta}\cup\{0\}.
\end{aligned}
\tag{1}
\]

The same \(U\) acts on all nine components. Thus label permutations are absorbed by the gauge orbit, and the target is gauge invariant for each realization. A common integer translation of every \(k_a\) changes no centered tuple. Fixing \(k_1=0\), a bound on the centered spectrum bounds all remaining integer differences. Only finitely many integer arrays then occur, and compactness of the unitary group proves closedness.

A common phase would cancel from (1) exactly. Independent label phases do not cancel:

\[
c_a-c_b=L(k_a-k_b+\theta_a-\theta_b).
\tag{2}
\]

For almost every realization, all phase differences are nonzero in the torus. Every tuple in \(\Lambda_{L,\theta}\) consequently has \(N\) distinct joint eigenvalues. The extra zero tuple is the only target orbit with joint degeneracy.

For any commuting tuple \(C\), assign its joint eigenvalues to the labels and round each coordinate of \(c_a(C)/L-\theta_a\) to an integer. Trace centering is an orthogonal projection, so

\[
\boxed{
d_{\Lambda^0_{L,\theta}}(X)
\le d_{\Lambda_{L,\theta}}(X)
\le d_{\mathcal M}(X)+\frac32\sqrt N\,L.
}
\tag{3}
\]

This estimate is uniform in the phases. It uses no ordering or separation assumption on the spectrum of \(C\).

## Complete source average

Fix \(\lambda>0\). Apply the closed-set construction to

\[
S_\theta=\frac{\Lambda^0_{L,\theta}}{1+\lambda},
\qquad
B_\theta=(1+\lambda)\nabla(\Phi_{S_\theta})_\lambda,
\qquad L_\lambda=\frac{1+\lambda}{\lambda}.
\tag{4}
\]

Each field is gauge equivariant and is a convex gradient. It satisfies

\[
0\le DB_\theta\le L_\lambda I,
\qquad B_\theta(0)=0,
\qquad |B_\theta(X)|\le L_\lambda|X|,
\qquad
|X-B_\theta(X)|\le d_{\Lambda^0_{L,\theta}}(X).
\tag{5}
\]

Let \(D=9(N^2-1)\), \(\sigma_N=\delta/\sqrt N\) with \(\delta>0\), and let \(G\) be a standard Gaussian in the real tuple space. Define

\[
B_{\theta,\delta}(X)=\mathbb E_G B_\theta(X+\sigma_NG),
\qquad
B_{\mathrm{av},\delta}(X)=\mathbb E_\theta B_{\theta,\delta}(X).
\tag{6}
\]

These are smooth equivariant convex gradients with the same Hessian bound. The phase law is invariant under sign reversal modulo integer translations; hence the phase average is odd. The lattice distribution has cubic spatial symmetry. Full spatial rotation symmetry is not asserted.

For the complete ordinary current, use

\[
C_{b,\alpha}=\sqrt N\,b_I^a\Gamma^I_{\alpha\gamma}\psi_\gamma^a,
\qquad
k_N(b)=\frac1{16N^2}\sum_\alpha
\left\langle i[Q_\alpha,C_{b,\alpha}]\right\rangle_{\beta,s}.
\tag{7}
\]

The source is linear in \(b\), and all fields in (6) have uniform linear-growth and first-derivative bounds. At positive mass the established Gibbs form-domain estimates therefore justify Fubini and give the exact identity

\[
\boxed{
\mathbb E_\theta k_N(B_{\theta,\delta})
=k_N(B_{\mathrm{av},\delta}).
}
\tag{8}
\]

This averages the full current, including its angular and Yukawa terms. There is no separate phase covariance correction and no change of the physical Gibbs density.

To estimate the source error, select a nearest target point to the original \(X\) separately for each phase. Jensen and the zero Gaussian mean give

\[
\boxed{
|X-B_{\mathrm{av},\delta}(X)|^2
\le
\left(d_{\mathcal M}(X)+\frac32\sqrt N\,L\right)^2
+D\sigma_N^2.
}
\tag{9}
\]

Thus the same actual-source Ward estimate as for deterministic quantization holds. With \(s=m^2\), \(\ell(s)=\log(e/s)\), and \(\varepsilon=1/17496\),

\[
\boxed{
\frac{|j_N-k_N(B_{\mathrm{av},\delta})|}{s}
\le C_I s^{-1+\varepsilon}\ell(s)^{1-\varepsilon}
+C_I(L+\delta)s^{-1/2}\ell(s)^{1/2}.
}
\tag{10}
\]

The constants are independent of rank, phase, and \(\lambda\). In particular, \(L=s^{-\alpha}\), \(0<\alpha<1/2\), and fixed \(\delta\) retain integrability. As before, this bounds the replacement error, not the surviving current itself.

## Mean source remains nontrivial

For almost every phase realization,

\[
r_\theta=\min\{|D|:D\in\Lambda_{L,\theta}\}>0.
\tag{11}
\]

The minimum exists by closedness and bounded-set discreteness modulo the compact gauge orbits. It is positive because zero would require every phase difference to be an integer vector.

Since zero was adjoined to the target, its supporting affine function uniquely maximizes the defining supremum whenever

\[
|X|<a_\theta,
\qquad a_\theta=\frac{r_\theta}{2(1+\lambda)}.
\]

The proximal minimizer is then \(X\) itself and

\[
\boxed{B_\theta(X)=0\quad(|X|<a_\theta).}
\tag{12}
\]

Write \(B_{\mathrm{av},0}=\mathbb E_\theta B_\theta\). The uniform Lipschitz bound gives

\[
\frac{|B_{\mathrm{av},0}(h)|}{|h|}
\le L_\lambda\mathbb P(a_\theta\le|h|)\longrightarrow0
\qquad(h\to0).
\]

Consequently

\[
\boxed{DB_{\mathrm{av},0}(0)=0,\qquad
B_{\mathrm{av},0}\ne X.}
\tag{13}
\]

Gaussian smoothing loses the exact zero derivative, but cannot turn this field identically into \(X\). Indeed, \(B_{\mathrm{av},0}-X\) has linear growth and defines a tempered distribution. If its Gaussian convolution vanished, its Fourier transform multiplied by the everywhere nonzero Gaussian would vanish. Testing locally against compactly supported functions then forces that distribution itself to vanish, contradicting (13).

One complete-current positive comparison follows directly from (12). Put \(Y=X+\sigma_NG\) and \(w=|X|^2/(2N)\). Jensen and the full source Ward inequality imply

\[
\boxed{
\frac{|k_N(B_{\mathrm{av},\delta})|}{s}
\le\beta L_\lambda\sqrt{\langle w\rangle}
\left\{
\frac1{2N}\mathbb E_{\theta,G}
\left\langle |Y|^2\mathbf1_{\{|Y|\ge a_\theta\}}\right\rangle
\right\}^{1/2}.
}
\tag{14}
\]

This is a positive position-tail comparison for the complete current. No useful uniform smallness of that actual-state tail is established here.

## Target inverse-gap average

Let \(d_{ab}=\operatorname{dist}_{\mathbb T^9}(\theta_a,\theta_b)\). Equation (2) gives, for every target tuple and every integer choice,

\[
|c_a-c_b|\ge Ld_{ab}.
\tag{15}
\]

The difference of two independent phases is uniform on the torus. Keeping only three of its coordinates bounds the inverse-square moment:

\[
\begin{aligned}
\mathbb E_\theta\frac1{d_{ab}^2}
&\le\int_{[-1/2,1/2]^3}\frac{du}{|u|^2}\\
&\le\int_{|u|\le\sqrt3/2}\frac{du}{|u|^2}
=2\pi\sqrt3.
\end{aligned}
\tag{16}
\]

Hence for every nonzero target tuple \(D_\theta\), including one selected using \(X\) and the phases,

\[
\frac2{N^2}\sum_{a<b}
\frac{R^2}{|c_a-c_b|^2+R^2}
\le
\frac2{N^2}\sum_{a<b}
\frac{R^2}{L^2d_{ab}^2+R^2}.
\tag{17}
\]

The full unordered sum on the right is invariant under relabeling. This is why data-dependent matching causes no loss. One must not replace a single adaptively relabeled pair by an independent pair before taking its expectation. Taking expectation of the full sum proves

\[
\boxed{
\mathbb E_\theta\left[
\frac2{N^2}\sum_{a<b}
\frac{R^2}{|c_a-c_b|^2+R^2}
\right]
\le
\min\left\{1,\,2\pi\sqrt3\frac{R^2}{L^2}\right\}.
}
\tag{18}
\]

At a nonzero target point the derivative of the Moreau field is the tangent projection onto its gauge orbit, as in the local orbit argument of the quantized-probe note. Thus the expression on the left of (17) is its normalized soft gauge-horizontal contact. If the selected target is zero, its orbit has dimension zero and \(DB_\theta(0)=0\); its contact is zero. No zero root pairs are inserted into the sum. With that convention, (18) also applies to selections from the zero-adjoined target.

## Scope of the reduction

Equations (8)–(10) justify randomization at the complete-source level, and (13) shows that this family does not simply average back to \(X\). Equation (18) supplies a rank-uniform target-orbit estimate even for phase-dependent matching. It does not bound the derivative of the Moreau field at arbitrary configurations, the contribution of an interpolation region, or the Gaussian average of those complete current terms.

Almost every nonzero target in this family has singleton joint blocks. Thus the construction does not automatically preserve the internal-block freezing mechanism of a lattice with repeated centers. A further actual-state source decomposition is required to use the target estimate recursively. In particular, combining (10) and (18) alone is not a proof of a small complete current or of the original infrared proposition.
