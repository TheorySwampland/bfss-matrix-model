# Rank-truncated commuting source

Truncating the nearest-commuting residual produces a joint good color subspace whose omitted rank is controlled by the normalized Hilbert–Schmidt error. A parity tag separates good and bad colors without deleting their block centers. This gives an actual Gibbs bound on the bad rank fraction and a mass-integrable replacement by a tagged commuting source.

There is also an exact modified-input witness on which the quantized Moreau field equals that tagged source. The witness does not remove selector derivatives from the complete current; this remains the essential limitation.

## Finite construction

Let \(D\) be a nearest commuting tuple to \(X\), and set

\[
E=X-D,\qquad e=|E|=d_{\mathcal M}(X).
\tag{1}
\]

Round the joint eigenvalues of \(D\) to the centered cubic lattice of spacing \(L\), as in [quantized commuting probe](quantized-commuting-probe.md). Write the resulting tuple and its rounding residual as

\[
C=\sum_p c_pP_p\in\Lambda_L,\qquad
F=D-C,\qquad |F|\le\frac32\sqrt N\,L.
\tag{2}
\]

The projections \(P_p\) are the joint eigenspaces of \(C\), and \(F\) is block diagonal for them. Pinch only the original approximation residual:

\[
E_{0,I}=\sum_pP_pE_IP_p.
\tag{3}
\]

Fix \(a>0\). Inside each block \(P_p\), let \(P_p^{\mathrm{good}}\) be the intersection of the nine spectral subspaces on which \(|E_{0,I}|\le a\). Put

\[
P=\sum_pP_p^{\mathrm{good}},\qquad Q=I-P,\qquad
q=\operatorname{rank}Q.
\]

Codimension subadditivity and the spectral second-moment bound give

\[
\boxed{
q\le\frac1{a^2}\sum_I\|E_{0,I}\|_{\mathrm{HS}}^2
\le\frac{e^2}{a^2}.}
\tag{4}
\]

This construction does not require the nine residual matrices to commute. It uses invariant spectral subspaces and intersections, rather than a choice of their eigenvectors.

For \(p=\operatorname{rank}P>0\), define

\[
G_I=PE_{0,I}P-\frac{\operatorname{Tr}(PE_{0,I}P)}pP;
\qquad G=0\quad(p=0).
\tag{5}
\]

The trace correction is supported on the good subspace. Therefore \(G\) is traceless, vanishes on \(Q\), and is block diagonal for the original \(P_p\). Since \(\|PE_{0,I}P\|_{\mathrm{op}}\le a\),

\[
\max_I\|G_I\|_{\mathrm{op}}\le2a.
\tag{6}
\]

Moreover, \(H\mapsto PHP-\operatorname{Tr}(PHP)P/p\) is the Hilbert–Schmidt orthogonal projection onto traceless matrices supported on \(P\). It commutes with pinching by the \(P_p\). Thus their composition is an orthogonal projection and

\[
\boxed{|E-G|\le e.}
\tag{7}
\]

There is no inverse good-rank factor in this estimate, including when almost every color is bad.

## Parity tag

Put \(t=L/2\). Shift only the bad centers in the first spatial direction, followed by the required common trace subtraction:

\[
\boxed{
C'_I=C_I+\delta_{I1}\,t\left(Q-\frac qN I_N\right).}
\tag{8}
\]

No original center \(c_p\) is deleted. The good and bad centers arising from block \(p\) are respectively

\[
c_p-t\frac qN e_1,\qquad
c_p+t\left(1-\frac qN\right)e_1.
\]

In units of \(t\), their first-coordinate integer labels have opposite parity. Original distinct centers differ by multiples of \(2t\). Hence the new tuple belongs to \(\Lambda_t\), its distinct centers have gap at least \(t\), and the good and bad centers cannot merge. The trace subtraction is common to all colors and does not affect these differences.

Its source cost is exactly

\[
\boxed{
|C'-C|^2=t^2q\left(1-\frac qN\right)
\le t^2q\le\frac{t^2}{a^2}e^2.}
\tag{9}
\]

The bound contains the tag size and residual, but no weight from the possibly very large original \(c_p\). Merely relabeling two same-center subspaces would cost zero and would leave their gauge-orbit gap zero; the tag supplies that missing separation.

## Exact plateau witness

Define the modified input

\[
Y=C'+G.
\tag{10}
\]

The residual \(G\) is block diagonal for \(C'\), including its good/bad splitting. Let \(B_{t,\lambda}\) denote the quantized Moreau field with target \(\Lambda_t\) and source set \(\Lambda_t/(1+\lambda)\). The internal block-freezing theorem and (6) prove

\[
\boxed{
16(1+\lambda)a<L
\quad\Longrightarrow\quad B_{t,\lambda}(Y)=C'.}
\tag{11}
\]

On bad colors, the modified input retains exactly their tagged centers. All nine remaining internal matrices on the good subspace have operator norm at most \(2a\).

Equations (2), (7), and (9) also give

\[
|X-Y|
\le\left(1+\frac ta\right)e+\frac32\sqrt N\,L,
\qquad
|X-C'|
\le\left(1+\frac ta\right)e+\frac32\sqrt N\,L.
\tag{12}
\]

The first is an input-modification bound; the second is the source bound used below. Equation (11) by itself is not an identity between their complete currents.

## Actual Gibbs estimate

Use the original physical Gibbs state, \(s=m^2\), \(w=|X|^2/(2N)\), and \(\ell(s)=\log(e/s)\). The existing commuting approximation and thermal moments imply

\[
\left\langle\frac{e^2}{2N}\right\rangle
\le C_I s^{-1+2\varepsilon}\ell(s)^{1-2\varepsilon},
\qquad
\varepsilon=\frac1{17496},
\tag{13}
\]

uniformly in rank on compact positive inverse-temperature intervals \(I\). This is the squared residual estimate behind the source Ward bound, not a new distributional assumption.

Choose fixed \(\lambda>0\) and fixed
\(0<\theta<[16(1+\lambda)]^{-1}\), and take

\[
L=s^{-\alpha},\qquad a=\theta L,\qquad t=L/2.
\]

Then \(t/a=(2\theta)^{-1}\) is fixed, and (4) gives the actual-state rank estimate

\[
\boxed{
\left\langle\frac qN\right\rangle
\le C_{I,\theta}
s^{-1+2\varepsilon+2\alpha}\ell(s)^{1-2\varepsilon}.}
\tag{14}
\]

In particular the simultaneous conditions

\[
\frac12-\varepsilon<\alpha<\frac12
\tag{15}
\]

make the right side tend to zero while retaining mass integrability of the rounding source error. For example, \(\alpha=\frac12-\frac\varepsilon2\) gives
\(\langle q/N\rangle\le C_{I,\theta}s^\varepsilon\ell(s)^{1-2\varepsilon}\).
No probability that every color is good is asserted.

For clarity about the current, use the weak complete Ward functional from [commuting probe reduction](commuting-probe-reduction.md):

\[
\mathcal K(b)
=\frac{\beta s}{16N^2}
\sum_{\gamma=1}^{16}(C_\gamma,C_{b,\gamma})_{\beta,s}.
\tag{16}
\]

It is defined for measurable equivariant sources of finite Gibbs second moment and obeys

\[
\frac{|\mathcal K(b)-\mathcal K(c)|}{s}
\le\beta\sqrt{\langle w\rangle}
\left\langle\frac{|b-c|^2}{2N}\right\rangle^{1/2}.
\tag{17}
\]

Nearest projection is unique almost everywhere; the exceptional invariant null set can be assigned zero without changing these expectations. Quantization, pinching, spectral intersection, and the tag give measurable equivariant sources. Their bounds above ensure the required moments.

Applying (17) first to the tag itself gives

\[
\frac{|\mathcal K(C')-\mathcal K(C)|}{s}
\le \beta\,\frac ta\sqrt{\langle w\rangle}
\left\langle\frac{e^2}{2N}\right\rangle^{1/2}.
\tag{18}
\]

Applying it to the second inequality in (12), using \(\mathcal K(X)=j_N\), proves

\[
\boxed{
\frac{|j_N-\mathcal K(C')|}{s}
\le C_{I,\theta}s^{-1+\varepsilon}\ell(s)^{1-\varepsilon}
+C_I s^{-1/2-\alpha}\ell(s)^{1/2}.}
\tag{19}
\]

Both terms are integrable for (15). This is a complete actual-Gibbs source replacement. It neither drops the bad centers nor claims that their current is proportional to their rank.

If an ordinary smooth current is required, convolve \(C'\) at coordinate width \(\delta/\sqrt N\). The pointwise bound (12), Jensen's inequality, and
\(\mathbb E_Gd_{\mathcal M}(X+\sigma G)^2\le e(X)^2+D\sigma^2\)
give the same bound (19) with an additional
\(C_{I,\theta}\delta s^{-1/2}\ell(s)^{1/2}\).
The resulting field is smooth and equivariant. It need not remain commuting or a gradient; its complete ordinary current includes every term generated by this smoothing.

## Transition limitation

The nearest-commuting error alone cannot put the original input into a lattice plateau. If \(E=0\), a correction bounded by a constant times \(e\) must vanish, while the commuting offset \(F=D-C\) can still lie in a scalar transition region. The term \(\sqrt N L\) in (12) pays for removing that offset. It is integrable in the Ward norm, but it does not make the selector constant.

More generally, \(\Lambda_t\) has a positive separation between distinct gauge orbits. A continuous map from the connected full tuple space into \(\Lambda_t\) must remain in one such orbit; if it takes value zero at the origin, it must be identically zero. Hence a nontrivial exact tagged source \(C'(X)\), and any exact witness \(Y(X)\) with \(B_{t,\lambda}(Y(X))=C'(X)\), cannot be globally continuous across orbit changes.

Accordingly, \(DB_{t,\lambda}(Y)\) is not the derivative of the composed source as a function of \(X\). Where a chain rule applies it also contains \(DY\), and across selector changes the corresponding boundary contributions remain in the weak complete current. The rank estimate (14), exact freezing (11), and current replacement (19) do not erase them. The unresolved statement is control of that tagged source's complete signed current, including its transitions, in the actual Gibbs state.
