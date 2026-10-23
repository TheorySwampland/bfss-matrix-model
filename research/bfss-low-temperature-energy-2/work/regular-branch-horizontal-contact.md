# Regular branch horizontal contact

On every smooth branch where the normalized Moreau field is a regular commuting nearest point, both the normal-image term and the signed horizontal projection defect have quadratic distance bounds. The estimates use no minimum positive root gap. The signed defect is essential: its positive part can already be linear in distance on a unique projection branch.

This note does not extend these derivative estimates across the positive-volume Moreau transition region. The [active-face analysis](moreau-active-face.md) describes that remaining region. The [entry](../ENTRY.md) was read in full.

## Branch and tangent geometry

Use the notation of [gauge horizontal contact](gauge-horizontal-contact.md). Thus \(A_Xh=(-i[X_I,h])_I\), \(\mathcal I_X=A_X^*A_X\), and \(\ell_X\) is the linearized commutator map. Put

\[
B=B_\lambda(X),\qquad H=DB_\lambda(X),\qquad r=X-B,
\qquad L=\frac{1+\lambda}{\lambda}.
\tag{1}
\]

The branch assumption is that \(B\) is commuting, lies on the regular commuting manifold, and the nearest-point map is smooth in a neighborhood of \(X\). Regularity means that its simultaneous eigenvalue vectors \(b_i\in\mathbb R^9\) are distinct. They may be arbitrarily close. On this branch \(B\) is the nearest commuting point to \(X\), \(r\) is normal at \(B\), and

\[
|r|=d_{\mathcal M}(X),\qquad 0\le H\le LI.
\tag{2}
\]

For completeness, a commuting Moreau value indeed equals a nearest point. At the proximal point \(Z\), write \(q=B/(1+\lambda)\in\partial\Phi(Z)\). If \(q\) commutes, the supporting inequality with the competitor \(q\), together with \(Z\cdot q=2\Phi(Z)\), forces \(|q|^2=2\Phi(Z)\). Thus \(q\) itself is a nearest point to \(Z\); other nearest points at \(Z\) are not excluded. Set \(n=Z-q\). For every commuting \(C\),

\[
\begin{aligned}
|X-(1+\lambda)C|^2-|n|^2
={}&(1+\lambda)\bigl(|Z-C|^2-|n|^2\bigr)
+\lambda(1+\lambda)|q-C|^2\ge0.
\end{aligned}
\tag{3}
\]

The final positive term also gives uniqueness at \(X\). Smoothness and regularity are retained as explicit hypotheses; they are not inferred solely from uniqueness.

Let \(T=T_B\mathcal M\), and let \(P_T\) be its orthogonal projection. The tangent space splits orthogonally into the diagonal tuple directions and the off-diagonal gauge-orbit directions. There are \(9(N-1)\) diagonal directions and two real orbit directions for each root pair.

The regular commuting manifold is minimal in the ambient tuple space. To verify the precise fact needed here, choose an orthonormal basis of these tangent directions. Each diagonal direction is realized by a straight line of diagonal commuting tuples, whose acceleration vanishes. Each normalized real-root orbit direction is realized by conjugation with its single root generator. Its second derivative is diagonal, hence tangent to \(\mathcal M\). Every diagonal entry of the second fundamental form in this basis is consequently zero. If \(S_r\) denotes its shape operator paired with the normal \(r\), then

\[
\operatorname{Tr}_{T}S_r=0.
\tag{4}
\]

No inverse-gap estimate is used to take this trace. The individual normalized tangent vectors exist at every regular point.

The usual differentiation of the normal equation \(X=B+r\) gives

\[
H=(I_T-S_r)^{-1}P_T.
\tag{5}
\]

The inverse is positive on a smooth minimizing branch. Let \(s_j<1\) be the eigenvalues of \(S_r\), with corresponding \(h_j=(1-s_j)^{-1}\). The zero eigenvalues of \(H\) on \(T^\perp\) contribute nothing. Using (4),

\[
\begin{aligned}
\operatorname{Tr}(H-H^2)
&=-\sum_j\frac{s_j}{(1-s_j)^2}\\
&=-\sum_j\frac{s_j^2(2-s_j)}{(1-s_j)^2}
\le0.
\end{aligned}
\tag{6}
\]

In fact the right side is at most \(-\|H-P_T\|_{\rm HS}^2\), since \(2-s_j>1\).

## Soft gauge subtraction

Fix any \(a>0\), and set

\[
Q_a=I-A_X(\mathcal I_X+a)^{-1}A_X^*,
\qquad J_a=\operatorname{Tr}\frac{a}{\mathcal I_X+a}.
\tag{7}
\]

Abbreviate \(A=A_X\), \(C=A_B\), \(E=A_r=A-C\), and \(R=(A^*A+a)^{-1}\). Gauge equivariance gives \(HA=C\), and hence

\[
\begin{aligned}
A^*(H-H^2)A&=A^*C-C^*C=E^*C,\\
\operatorname{Tr}[Q_a(H-H^2)]
&=\operatorname{Tr}(H-H^2)-\operatorname{Tr}(R E^*C).
\end{aligned}
\tag{8}
\]

The matrix \(E^*C\) is self-adjoint by the same equivariance identity.

There is an exact vanishing at the commuting reference:

\[
\operatorname{Tr}\bigl[f(C^*C)E^*C\bigr]=0
\tag{9}
\]

for every scalar function \(f\) on its spectrum. Indeed, in a simultaneous eigenbasis for \(B\), \(C^*C\) is diagonal on Cartan and real-root color spaces. Its Cartan contribution is zero. For either real generator of a fixed root pair, \(Ch\) has support on that pair, whereas \(Eh\) has no component along it: the diagonal entries of the normal tuple \(r\) vanish, and commutators of its off-diagonal entries with that generator are diagonal or belong to other root pairs. Their inner product is zero. This proves (9), including degenerate positive inertia eigenvalues.

The rectangular resolvent map

\[
F_a(A)=A(A^*A+a)^{-1}
\]

is globally Lipschitz in Hilbert–Schmidt norm:

\[
\|F_a(A)-F_a(C)\|_{\rm HS}
\le\frac1a\|A-C\|_{\rm HS}.
\tag{10}
\]

One direct proof uses the self-adjoint dilation
\(\mathbb A=\left(\begin{smallmatrix}0&A^*\\A&0\end{smallmatrix}\right)\).
The off-diagonal block of \(\mathbb A(\mathbb A^2+a)^{-1}\) is \(F_a(A)\). Express this function as the average of the two resolvents at \(\pm i\sqrt a\). Their resolvent identities give the Hilbert–Schmidt Lipschitz constant \(a^{-1}\); the identical factor \(\sqrt2\) on the two dilated off-diagonal blocks cancels.

By (9), \(\langle E,F_a(C)\rangle_{\rm HS}=0\). Therefore

\[
\begin{aligned}
\operatorname{Tr}(R E^*C)
&=\langle E,F_a(A)-F_a(C)\rangle_{\rm HS}
-\operatorname{Tr}(R E^*E)\\
&\ge-\frac2a\|E\|_{\rm HS}^2.
\end{aligned}
\tag{11}
\]

The adjoint Casimir gives \(\|E\|_{\rm HS}^2=2N|r|^2\). Equations (6), (8), and (11) prove the signed estimate

\[
\boxed{
\operatorname{Tr}[Q_a(H-H^2)]
\le\frac{4N}{a}|r|^2.
}
\tag{12}
\]

This estimate is uniform in all positive root gaps. It is not an estimate of \(\operatorname{Tr}(H-H^2)_+\).

## Normal image and contact

Since the branch is commuting valued, differentiation of its commutator two-form yields \(\ell_B H=0\). Consequently

\[
\ell_XH=\ell_rH,
\qquad
\|\ell_XH\|_{\rm HS}^2
\le L^2\|\ell_r\|_{\rm HS}^2
=16L^2N|r|^2.
\tag{13}
\]

The final equality follows by summing the eight appearances of each \(D_{r_I}\) in the two-form derivative and using \(\|D_{r_I}\|_{\rm HS}^2=2N|r_I|^2\).

The positive-resolvent proof in [gauge horizontal contact](gauge-horizontal-contact.md) gives, before replacing its signed defect by a positive part,

\[
\begin{aligned}
\operatorname{Tr}(Q_aH)
\le{}&18L^2J_a+\frac2a\|\ell_XH\|_{\rm HS}^2
+(12+8\sqrt2)\frac{L^2V(X)}{a^2}\\
&+\operatorname{Tr}[Q_a(H-H^2)].
\end{aligned}
\tag{14}
\]

Thus on the present branch,

\[
\boxed{
\operatorname{Tr}(Q_aH)
\le18L^2J_a
+(32L^2+4)\frac{N d_{\mathcal M}(X)^2}{a}
+(12+8\sqrt2)\frac{L^2V(X)}{a^2}.
}
\tag{15}
\]

In the normalized variables \(e=d_{\mathcal M}(X)^2/(2N)\), \(v=V/N^2\), the final two terms divided by \(N^2\) are bounded by \(C_\lambda(e/a+v/a^2)\). This is the desired rank scaling on the regular branch. The bound can be multiplied by any nonnegative weight supported in this branch and integrated against the actual state. It does not justify omitting the complementary Moreau transition region or averaging through it under Gaussian smoothing.

## Gaussian transfer of the contact

For a Gaussian average \(\overline H=\mathbb E H(X+Z)\), its defect satisfies the exact identity

\[
\overline H-\overline H^2
=\mathbb E(H-H^2)
+\mathbb E\bigl[(H-\overline H)^2\bigr].
\tag{16}
\]

The last term is positive. Thus neither (6) nor (12) can simply be averaged as a statement about the smoothed defect. There is, however, a direct transfer estimate for the entire positive contact.

For a rectangular map \(A\), the soft complement has the variational formula

\[
\langle v,Q_a(A)v\rangle
=\min_h\left\{|v-Ah|^2+a|h|^2\right\},
\qquad Q_a(A)=I-A(A^*A+a)^{-1}A^*.
\tag{17}
\]

Use the optimizer \(h=(C^*C+a)^{-1}C^*v\) for a second map \(C\) as a competitor for \(A\), and apply \(|u+z|^2\le2|u|^2+2|z|^2\). Since
\(\|(C^*C+a)^{-1}C^*\|\le(2\sqrt a)^{-1}\), every \(0\le M\le LI\) obeys

\[
\boxed{
\operatorname{Tr}[Q_a(A)M]
\le2\operatorname{Tr}[Q_a(C)M]
+\frac{L}{2a}\|A-C\|_{\rm HS}^2.
}
\tag{18}
\]

This bound does not require \(M\) to commute with either filter. Applying it with \(A=A_X\), \(C=A_Y\), and \(M=H(Y)\), then averaging, gives

\[
\boxed{
\operatorname{Tr}[Q_a(X)\overline H(X)]
\le2\mathbb E\operatorname{Tr}[Q_a(Y)H(Y)]
+\frac{LN}{a}\mathbb E|Z|^2,
\qquad Y=X+Z.
}
\tag{19}
\]

The analogous formula applied to the adjoint rectangular maps, with \(M=I_{\mathfrak g}\), also proves

\[
\mathbb E J_a(Y)
\le2J_a(X)+\frac{N}{a}\mathbb E|Z|^2.
\tag{20}
\]

In particular, take the coherent-state smoothing convention
\(\operatorname{Cov}(Z)=a_0I/(2N)\), with \(a_0>0\). The remainders in (19) and (20), divided by \(N^2\), are at most \(9La_0/(2a)\) and \(9a_0/(2a)\), respectively. There is no extra rank factor.

The remaining scalar terms also transfer explicitly. Writing \(d=N^2-1\), independent Gaussian contraction and the adjoint Casimir yield

\[
\begin{aligned}
\mathbb E e(Y)&\le e(X)+\frac{9a_0}{4},\\
\mathbb E v(Y)&=v(X)+8a_0w(X)
+9\frac{d}{N^2}a_0^2.
\end{aligned}
\tag{21}
\]

For the second identity, covariance \(\nu^2I\) gives
\(\mathbb E V(X+Z)=V(X)+8N^2\nu^2|X|^2+36N^2d\nu^4\); set \(\nu^2=a_0/(2N)\). The distance inequality follows by using a nearest point to the unshifted \(X\) as a competitor.

Consequently, if the unsmoothed estimate (15) were available globally, (19)–(21) would give

\[
\frac{\operatorname{Tr}[Q_a(X)\overline H(X)]}{N^2}
\le C_\lambda\left[
\frac{J_a(X)}{N^2}+\frac{e(X)}a+\frac{v(X)}{a^2}
+\frac{a_0}a+\frac{a_0w(X)}{a^2}+\frac{a_0^2}{a^2}
\right].
\tag{22}
\]

Equation (22) is a conditional implication, since (15) has only been proved on the regular branch. An unconditional version retains the actual nonnegative integral
\(2N^{-2}\mathbb E[\mathbf1_{\rm tr}(Y)\operatorname{Tr}(Q_a(Y)H(Y))]\)
on the right, where the exceptional set contains every point outside those branches; the other displayed terms still bound the regular-branch contribution. No assertion that this exceptional integral is small is made.

For fixed \(a_0\), \(a=s^{-2\alpha}\), and \(1/4<\alpha<1/2\), the new smoothing terms have positive powers of \(s\) under the existing actual bounds \(\langle w\rangle\le C\log(e/s)/s\). They are therefore mass integrable after division by \(s\). The established distance estimate is \(\langle e\rangle\le C s^{-1+1/8748}\log(e/s)^{1-1/8748}\), so the same conclusion for \(\langle e\rangle/a\) holds whenever \(1/2-1/17496<\alpha<1/2\). This leaves the unsmoothed Moreau transition contact as the geometric obstacle in this argument. The complete horizontal angular and potential current from the preceding Hodge note remains unestimated.
