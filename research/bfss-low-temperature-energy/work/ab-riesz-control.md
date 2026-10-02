# AB Riesz control

The rectangular \(A\)-\(B\) orbit derivative has a Schatten \(4\) and \(4/3\) Riesz bound controlled by the spectator size and the Hilbert–Schmidt spectral gap. Consequently its normal projection is bounded on the column Schatten \(4\) space, without a bound on the corner amplitude \(A\). This is a pointwise linear estimate; it does not give a Schatten estimate for Kato transport or a derivative estimate for an adaptive physical state.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The rectangular derivative is the one in [Normal screen frame](normal-screen-frame.md) and [Spectator volume control](spectator-volume-control.md). The proof below is finite-dimensional and uses no fermion heat positivity. Every numbered equation and the normal-projection consequence passed the [independent review](ab-riesz-review.md).

## Statement

Let \(A_I\in M_n(\mathbb C)\) and \(B_I\in M_q(\mathbb C)\), \(1\le I\le9\), be Hermitian. On \(W=M_{n,q}(\mathbb C)\), define

\[
\delta_I X=A_IX-XB_I,\qquad
\delta X=(\delta_IX)_{I=1}^9,\qquad
G=\delta^*\delta=\sum_I\delta_I^2\ge c\,1_W,\qquad c>0,
\qquad
b^2=\sum_I\|B_I\|_{\rm op}^2.
\tag{1}
\]

The adjoint and spectral calculus in (1) use the complex Hilbert–Schmidt inner product. No commutation assumption is imposed on either tuple. Write \(S_p(W)\) for the unnormalized Schatten norm, and identify a tuple \(Y=(Y_I)\) with its vertical \(9n\)-by-\(q\) matrix. Its column norm is

\[
\|Y\|_{S_p^{\rm col}}
=\left\|\left(\sum_IY_I^*Y_I\right)^{1/2}\right\|_{S_p}.
\tag{2}
\]

For \(p=4\) and \(p=4/3\),

\[
\boxed{\quad
\|\delta G^{-1/2}\|_{S_p(W)\to S_p^{\rm col}(W)}
\le 2\sqrt{1+\frac{128b^2}{c}}.
\quad}
\tag{3}
\]

In particular the Hilbert–Schmidt orthogonal projection onto the actual cross normal space \(\ker\delta^*\) obeys

\[
\boxed{\quad
P_{\rm nor}=1-\delta G^{-1}\delta^*,\qquad
\|P_{\rm nor}\|_{S_4^{\rm col}\to S_4^{\rm col}}
\le 1+4\left(1+\frac{128b^2}{c}\right).
\quad}
\tag{4}
\]

All constants are independent of \(n,q\) and of the norms of the \(A_I\). The bound is unchanged when fewer than nine directions are used, with the omitted entries set to zero.

## Contractive heat semigroup

Put \(D_I=A_I\oplus B_I\) on \(\mathbb C^{n+q}\). On the full matrix algebra the map

\[
\mathcal G(Z)=\sum_I[D_I,[D_I,Z]]
\tag{5}
\]

generates a Schatten contraction semigroup. Indeed, for a single Hermitian \(D\) and \(t>0\),

\[
e^{-t\,{\rm ad}_D^2}(Z)
=\frac1{\sqrt{4\pi t}}\int_{\mathbb R}
e^{-s^2/(4t)}e^{isD}Ze^{-isD}\,ds.
\tag{6}
\]

Every integrand is a Schatten isometry. The finite-dimensional Lie product formula expresses \(e^{-t\mathcal G}\) as a limit of products of these contractions. Thus it is contractive for every \(1\le p\le\infty\). It is also completely positive, unital, and trace preserving, although contractivity alone will be used.

The upper-right corner is invariant under (5), its induced operator is \(G\), and the embedding \(X\mapsto\left(\begin{smallmatrix}0&X\\0&0\end{smallmatrix}\right)\) is a Schatten isometry. Consequently

\[
\|e^{-tG}\|_{S_p(W)\to S_p(W)}\le1
\quad(1\le p\le\infty),\qquad
\|e^{-tG}\|_{S_2(W)\to S_2(W)}\le e^{-ct}.
\tag{7}
\]

Complex interpolation of the finite-dimensional Schatten spaces between \(p=2,\infty\), and respectively \(p=1,2\), gives

\[
\|e^{-tG}\|_{S_p(W)\to S_p(W)}
\le e^{-ct/2},\qquad p\in\{4,4/3\}.
\tag{8}
\]

In each interpolation the two endpoint weights are \(1/2\). This proves, by the convergent Laplace representation, that

\[
\|(G+s)^{-1}\|_{S_p(W)\to S_p(W)}
\le\frac1{s+c/2},
\qquad s\ge0,\quad p\in\{4,4/3\}.
\tag{9}
\]

Before using the gap, (7) likewise gives \(\|(G+s)^{-1/2}\|_{S_p\to S_p}\le s^{-1/2}\) for \(s>0\) and every \(1\le p\le\infty\).

## Shifted resolvent comparison

Assume first that \(b>0\). Introduce the column maps and positive left multiplier

\[
aX=(A_IX)_I,\qquad
\mathfrak bX=(XB_I)_I,\qquad
C=\sum_IA_I^2,\qquad
\mathcal C X=CX,\qquad
E=G-\mathcal C.
\tag{10}
\]

For any \(1\le p\le\infty\), the column identity \((aX)^*(aX)=X^*CX\) gives

\[
\|aX\|_{S_p^{\rm col}}=\|C^{1/2}X\|_{S_p},\qquad
\|\mathfrak bX\|_{S_p^{\rm col}}
\le\sum_I\|XB_I\|_{S_p}
\le3b\|X\|_{S_p}.
\tag{11}
\]

The first inequality for \(\mathfrak b\) is the ordinary triangle inequality after embedding each component as a separate vertical block. It is valid also for \(p<2\). In particular the proof does not incorrectly assume that this column norm is always at most \(b\|X\|_{S_p}\).

For \(s>0\), let \(R_0(s)=(\mathcal C+s)^{-1}\), so \(R_0(s)X=(C+s)^{-1}X\). The following estimates hold in the displayed Schatten spaces:

\[
\begin{aligned}
\|R_0(s)\|_{S_p\to S_p}&\le s^{-1},\\
\|aR_0(s)\|_{S_p\to S_p^{\rm col}}
&\le\frac1{2\sqrt s},\\
\|A_I(C+s)^{-1}\|_{\rm op}
&\le\frac1{2\sqrt s}.
\end{aligned}
\tag{12}
\]

The middle estimate follows from (11) and \(\sup_{x\ge0}\sqrt{x}/(x+s)=1/(2\sqrt s)\). For the last one, \(A_I^2\le C\) implies \((C+s)^{-1}A_I^2(C+s)^{-1}\le(C+s)^{-1}C(C+s)^{-1}\). This order argument does not require \(A_I\) to commute with \(C\).

Expanding the squared derivative in (1) gives

\[
EX=X\sum_IB_I^2-2\sum_IA_IXB_I,\qquad
\|ER_0(s)\|_{S_p\to S_p}
\le\frac{b^2}{s}+\frac{3b}{\sqrt s}
=:\kappa(s).
\tag{13}
\]

Here \(\|\sum_IB_I^2\|_{\rm op}\le b^2\), and the second term uses the last estimate of (12) and \(\sum_I\|B_I\|_{\rm op}\le3b\). Put

\[
\mu=64b^2,\qquad
\kappa(s)\le\frac{25}{64}=:\kappa_0
\quad(s\ge\mu).
\tag{14}
\]

In particular \(1+ER_0(s)\) is invertible by its Neumann series in the operator norm on every \(S_p(W)\), and

\[
\begin{aligned}
R_G(s):=(G+s)^{-1}
&=R_0(s)(1+ER_0(s))^{-1},\\
a(R_G(s)-R_0(s))
&=-aR_0(s)(1+ER_0(s))^{-1}ER_0(s),\\
\|a(R_G(s)-R_0(s))\|_{S_p\to S_p^{\rm col}}
&\le\frac1{2\sqrt s}\,
\frac{\kappa(s)}{1-\kappa_0}
\qquad(s\ge\mu).
\end{aligned}
\tag{15}
\]

The order of the factors in (15) follows from \(G+s=(1+ER_0(s))(\mathcal C+s)\). No commuting of \(E\) with a resolvent is used.

Apply the inverse square-root formula to the difference of the two resolvents in (15). The resulting integral converges in the norm of maps \(S_p\to S_p^{\rm col}\), since its bound behaves as \(O(t^{-1/2})\) near \(t=0\) and as \(O(t^{-3/2})\) at infinity:

\[
\begin{aligned}
&\left\|a\bigl((G+\mu)^{-1/2}
-(\mathcal C+\mu)^{-1/2}\bigr)\right\|_{S_p\to S_p^{\rm col}}\\
&\qquad\le\frac1{2\pi(1-\kappa_0)}
\int_0^\infty t^{-1/2}
\left(\frac{b^2}{(\mu+t)^{3/2}}
+\frac{3b}{\mu+t}\right)dt\\
&\qquad=\frac1{1-\kappa_0}
\left(\frac{b^2}{\pi\mu}
+\frac{3b}{2\sqrt\mu}\right)
=\frac{12+1/\pi}{39}.
\end{aligned}
\tag{16}
\]

The scalar integrals used here are \(\int_0^\infty t^{-1/2}(\mu+t)^{-3/2}dt=2/\mu\) and \(\int_0^\infty t^{-1/2}(\mu+t)^{-1}dt=\pi/\sqrt\mu\). Also (11) and (7) imply

\[
\|a(\mathcal C+\mu)^{-1/2}\|_{S_p\to S_p^{\rm col}}\le1,\qquad
\|\mathfrak b(G+\mu)^{-1/2}\|_{S_p\to S_p^{\rm col}}
\le\frac{3b}{\sqrt\mu}=\frac38.
\tag{17}
\]

As \(\delta=a-\mathfrak b\), (16)–(17) prove the slightly stronger shifted bound

\[
\boxed{\quad
\|\delta(G+64b^2)^{-1/2}\|_{S_p\to S_p^{\rm col}}
\le\frac{11}{8}+\frac{12+1/\pi}{39}<2,
\qquad1\le p\le\infty.
\quad}
\tag{18}
\]

Only the removal of the shift will specialize the exponent \(p\).

## Removing the shift

For \(z>0\) and \(\mu>0\), the positive Stieltjes representation is

\[
\sqrt{1+\frac\mu z}
=1+\frac1\pi\int_0^\mu
\sqrt{\frac{\mu-s}{s}}\,\frac{ds}{z+s}.
\tag{19}
\]

For completeness, substitute \(s=\mu\sin^2\theta\). The integral after division by \(\pi\) becomes \((2\mu/\pi)\int_0^{\pi/2}\cos^2\theta\,(z+\mu\sin^2\theta)^{-1}d\theta\). Using \(\int_0^{\pi/2}(z+\mu\sin^2\theta)^{-1}d\theta=\pi/(2\sqrt{z(z+\mu)})\), which follows by \(u=\tan\theta\), this equals \(\sqrt{1+\mu/z}-1\).

Apply (19) by the Hilbert–Schmidt spectral calculus to \(G\), and use the Schatten resolvent bound (9) under this norm-convergent positive-weight integral. For \(p=4,4/3\),

\[
\begin{aligned}
\|(G+\mu)^{1/2}G^{-1/2}\|_{S_p\to S_p}
&\le1+\frac1\pi\int_0^\mu
\sqrt{\frac{\mu-s}{s}}\,\frac{ds}{s+c/2}\\
&=\sqrt{1+\frac{2\mu}{c}}
=\sqrt{1+\frac{128b^2}{c}}.
\end{aligned}
\tag{20}
\]

Combining (18) and (20) in \(\delta G^{-1/2}=\delta(G+\mu)^{-1/2}(G+\mu)^{1/2}G^{-1/2}\) proves (3) when \(b>0\).

When \(b=0\), all \(B_I\) vanish, \(G=\mathcal C\), and the gap implies \(C>0\). In this case

\[
\|\delta G^{-1/2}X\|_{S_p^{\rm col}}
=\|C^{1/2}C^{-1/2}X\|_{S_p}=\|X\|_{S_p},
\qquad1\le p\le\infty.
\tag{21}
\]

Thus (3) also holds in this case without any division by \(b\).

## Normal projection and scope

Let \(\mathcal R=\delta G^{-1/2}\). The dual of the vertical column Schatten space \(S_4^{\rm col}\) is the same vertical matrix space equipped with its \(S_{4/3}^{\rm col}\) norm, using the pairing \(\sum_I\operatorname{Tr}(Y_I^*Z_I)\). Hence the bound for \(p=4/3\) in (3), by Schatten duality, gives

\[
\|\mathcal R^*\|_{S_4^{\rm col}\to S_4(W)}
=\|\mathcal R\|_{S_{4/3}(W)\to S_{4/3}^{\rm col}}
\le2\sqrt{1+\frac{128b^2}{c}}.
\tag{22}
\]

The adjoint here is exactly the Hilbert–Schmidt adjoint \(G^{-1/2}\delta^*\). The gap gives \(\mathcal R^*\mathcal R=1\), so \(\mathcal R\mathcal R^*=\delta G^{-1}\delta^*\) is the Hilbert–Schmidt range projection onto \(\operatorname{Ran}\delta\). Combining (3), (22), and the triangle inequality proves (4). The same proof also gives (4) on \(S_{4/3}^{\rm col}\).

This estimate concerns the actual pointwise normal projection. It is not a bound on the path-ordered Kato unitary constructed in [Normal screen frame](normal-screen-frame.md): uniform boundedness of projections alone does not bound a transport in a different Banach norm. It likewise does not control the derivative of an \(A\)-dependent Gaussian covariance, a second-quantized charged carrier, the normal-support cutoff, or the complete physical kinetic form. In the translated-expander scale \(b^2=O(\Lambda^2)\), \(c\gtrsim\Lambda^2q/n\), the constants here grow as \(O(\sqrt{n/q})\) for the Riesz map and \(O(n/q)\) for the normal projection. No bound uniform in \(q/n\downarrow0\), no complete rank comparison, and no thermal limit is asserted.
