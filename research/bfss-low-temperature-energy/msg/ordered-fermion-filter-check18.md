# Ordered fermion filter check

Lacia independently checked the positive-polarization, principal-direct-rotation, derivative-equation, and enlarged periodic-Fourier-filter claims in [the ordered derivation](ordered-fermion-derivation18.md). The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [continuation instruction](continuation18.md) were read. The established sign-derivative formula and its total-variation bound in [block fermion dressing](../work/block-fermion-dressing.md) are reused as instructed. This review does not audit the new relative-center Clifford bound or coherent child-form consequence.

**Verdict:** the scoped claims pass. The displayed Fourier upper bound is approximately \(10.793210392980685\), so the asserted constant \(<12\) is valid. No correction is required in the checked argument.

## Positive polarization

Write \(E=I\otimes e\). The tensor Clifford relation gives \(\{S_0,\mathsf h\}=2E\), without any commutation hypothesis between the color differences. For a normalized eigenvector of \(\mathsf h\) with eigenvalue \(\lambda\),

\[
\lambda\langle S_0\rangle=\langle E\rangle\ge r.
\]

Since \(|\langle S_0\rangle|\le1\), every eigenvalue has \(|\lambda|\ge r\). Scaling only the transverse differences to zero preserves this conclusion. At the zero-transverse endpoint, \(\mathsf h=S_0E\), and its negative rank is \(8h\); the same rank therefore holds along the entire path.

On \(\operatorname{ran}P\), let \(A=-\mathsf h|_{\operatorname{ran}P}\ge rI\) and \(B=PS_0P|_{\operatorname{ran}P}\). Since \(P\) commutes with \(\mathsf h\), compression gives

\[
AB+BA=-2PEP,
\qquad
B=-2\int_0^\infty e^{-tA}PEP e^{-tA}\,dt.
\]

The integral converges and is the unique solution of the Sylvester equation because \(A>0\). More quantitatively,

\[
-B\ge2r\int_0^\infty e^{-2tA}\,dt
=rA^{-1}>0.
\]

Thus, for every nonzero \(u\in\operatorname{ran}P\),

\[
\langle u,P_0u\rangle
=\frac12\bigl(\|u\|^2-\langle u,S_0u\rangle\bigr)
>\frac12\|u\|^2.
\]

The eigenvalues of \(PP_0P|_{\operatorname{ran}P}\) are the squared cosines of the principal angles. The two projections have equal finite rank, so every principal angle is strictly below \(\pi/4\), and

\[
\|P-P_0\|<\frac1{\sqrt2}
\]

at every point. The draft's non-strict uniform inequality is consequently valid. There is no uniform strict margin independent of transverse amplitude: the elementary family \(r\Gamma^1+t\Gamma^2\) approaches angle \(\pi/4\) as \(|t|\to\infty\).

## Direct rotation

The two-projection decomposition gives eigenangles of \(SS_0\) in \((-\pi/2,\pi/2)\), equal to twice the signed principal angles, together with possible zero angles. Its principal square root

\[
U=(SS_0)^{1/2}
\]

has eigenangles in \((-\pi/4,\pi/4)\). It is smooth throughout the open set \(e>0\): the gap makes \(P\) smooth locally, while the spectrum of \(SS_0\) stays away from the square-root branch cut. Degeneracy within a positive or negative band causes no difficulty.

The relation \(S_0(SS_0)S_0=(SS_0)^*\) passes through principal functional calculus to \(S_0US_0=U^*\). It follows that

\[
US_0U^*=U^2S_0=S,
\qquad UP_0U^*=P.
\]

At zero transverse difference, \(S=S_0\), so \(U=I\), even when \(e\) has nonconstant positive spectrum. All statements depend only on positivity of \(e\), not on a transverse norm bound.

## Derivative identity

Let \(a_i=(\partial_iU)U^*\). The reference involution \(S_0=\Gamma^1\otimes I\) is constant in every block coordinate in this construction. Differentiating \(U^2=SS_0\) and taking the right logarithmic derivative gives exactly

\[
a_i+Ua_iU^*=(\partial_iS)S.
\]

Since differentiation of \(P^2=P\) gives \((\partial_iP)P+P(\partial_iP)=\partial_iP\),

\[
(\partial_iS)S
=-2\partial_iP+4(\partial_iP)P
=2[\partial_iP,P]
=2G_i.
\]

Thus the claimed equation \((1+\operatorname{Ad}_U)a_i=2G_i\) has the correct factor, sign, and adjoint-action orientation. It applies to the relative-center directions as well because they do not change this fixed \(S_0\).

## Periodic filter

The differences between the eigenangles of \(U\) lie in \((-\pi/2,\pi/2)\), so the claimed closed interval is a valid uniform enclosure of the spectrum of \(\operatorname{Ad}_U\). On this interval,

\[
\frac2{1+e^{i\theta}}=1-i\tan(\theta/2).
\]

The proposed even cutoff \(\chi\) is periodic and Lipschitz, with support of length \(3\pi/2\), \(0\le\chi\le1\), and \(|\chi'|\le4/\pi\) almost everywhere. Consequently \(m=1-i\chi\tan(\theta/2)\) belongs to periodic \(H^1\). Outside the support, \(m=1\) and \(m'=0\); the cutoff corners do not produce distributional delta functions because \(m\) is continuous. On the support,

\[
|\tan(\theta/2)|\le1+\sqrt2,
\qquad
\left|\frac{d}{d\theta}\tan(\theta/2)\right|
\le2+\sqrt2.
\]

Hence, with \(D=\frac4\pi(1+\sqrt2)+2+\sqrt2\),

\[
\frac1{2\pi}\int_{-\pi}^{\pi}(|m|^2+|m'|^2)\,d\theta
\le1+\frac34(1+\sqrt2)^2+\frac34D^2.
\]

For the normalization \(m_k=(2\pi)^{-1}\int m(\theta)e^{-ik\theta}\,d\theta\), Parseval and weighted Cauchy–Schwarz give

\[
\begin{aligned}
\sum_k|m_k|
&\le\left(\sum_k\frac1{1+k^2}\right)^{1/2}
\left(\sum_k(1+k^2)|m_k|^2\right)^{1/2}\\
&=\left[\pi\coth\pi\,
\frac1{2\pi}\int_{-\pi}^{\pi}(|m|^2+|m'|^2)\,d\theta\right]^{1/2}.
\end{aligned}
\]

This is precisely the draft's bound. Its squared value is approximately \(116.493390587146266\). An entirely rational upper estimate also proves the strict comparison with \(144\): using \(3<\pi<22/7\), \(\sqrt2<3/2\), and \(\coth\pi<101/100\),

\[
\begin{aligned}
\pi\coth\pi\left[1+\frac34(1+\sqrt2)^2+\frac34D^2\right]
&<\frac{22}{7}\frac{101}{100}
\left[1+\frac34\left(\frac52\right)^2
+\frac34\left(\frac{41}{6}\right)^2\right]\\
&=\frac{1085447}{8400}<144.
\end{aligned}
\]

Here \(\coth\pi<101/100\) follows from \(\pi>3\) and \(e^6>201\), the latter already implied by the Taylor sum through degree six. Numerical arithmetic was checked with `uv run python`; it is supplementary to this exact inequality.

Absolute summability gives the valid operator identity

\[
a_i=\sum_{k\in\mathbb Z}m_kU^kG_iU^{-k}.
\]

Combining this with the established common sign-derivative filter for \(G_i\) gives total coefficient variation less than \(12\sqrt{2/3}/r\), common to every derivative index. The additional conjugation \(U^*a_iU=U^*\partial_iU\) preserves this variation. Exterior second quantization preserves each conjugation identity, and all resulting fast unitaries commute with the slow Clifford coefficients. The draft's transfer of a bare contracted bound to the complete finite exterior Fock space is therefore valid, with no particle-number factor added by the filter argument itself.
