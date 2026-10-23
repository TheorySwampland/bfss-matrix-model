# Polar KMS identity and inverse-energy pairing

The polar-current KMS identity has a minus sign:
\[
\left\langle J_\alpha-\frac12\right\rangle_\beta
=-\beta\,\mathscr D_\beta(A_\alpha',rA_\alpha).
\]
The corresponding positive partner heat bridge reproduces the known Ward current; it does not by itself bound the signed temperature difference.

There is, however, an additional actual-state estimate. For every \(\lambda>0\), the full supercharge filtered by inverse energy is a contraction and obeys
\[
\boxed{
S_{\alpha,\lambda}=Q_\alpha(H_s+\lambda)^{-1/2},
\qquad
\|S_{\alpha,\lambda}\|\le1,\qquad
\|[H_s,S_{\alpha,\lambda}]\|\le\sqrt s.}
\tag{1}
\]
The bound is in operator norm, uniformly in rank and \(\lambda\), and requires no replacement of the Gibbs state. Its exact deficit from an isometry is an inverse-energy-weighted radial fraction. That fraction is retained below; small commutator norm alone does not turn this contraction into a unitary symmetry or control the growing polar-current weight.

The [entry](../ENTRY.md) was reread in full. This note uses the physical square and mass commutator in [supercharge mass response](supercharge-mass-response.md), and the actual polar algebra and positive form estimates in [polar supercharge form](polar-supercharge-form.md) and [polar thermal source](polar-thermal-source.md).

## Signed mixed pairing

Fix one spinor index and abbreviate
\[
Q=cUp_r+A,\qquad
c=(2N)^{-1/2},\qquad
\{U,A\}=0,\qquad [A,r]=0,
\]
\[
A'=\frac{-A+3L}{r},
\qquad [H_s,U]=2icA',
\qquad
J-\frac12=\frac{ir}{c}AU.
\tag{2}
\]
Here \(L\) is the full quadratic multiplication part of the original supercharge. Put
\[
B_{\rm test}:=iU\left(J-\frac12\right)=\frac r c A.
\]
Then
\[
i[U,B_{\rm test}]=-2\left(J-\frac12\right).
\]
The ordinary KMS identity in the convention used throughout the unit is
\[
\langle[F,G]\rangle_\beta
=-\beta\,\mathscr D_\beta([H_s,F],G).
\]
Consequently
\[
\boxed{
\left\langle J-\frac12\right\rangle_\beta
=-\beta\,\mathscr D_\beta(A',rA)
=\beta\,\mathscr D_\beta(A/r,rA)
-3\beta\,\mathscr D_\beta(L/r,rA).}
\tag{3}
\]
This is an actual interacting Duhamel pairing. Replacing the two radial factors by endpoint norms can lose the desired cancellation.

The positive reflection identity instead controls the square pairing:
\[
\boxed{
D_{\rm rel}(\rho_\beta\|U\rho_\beta U)
=D_{\rm rel}(U\rho_\beta U\|\rho_\beta)
=2\beta^2c^2\,\mathscr D_\beta(A',A')\ge0.}
\tag{4}
\]
Indeed \(U H_sU-H_s=U[H_s,U]\), and the double commutator with \(U\) is twice this reflected defect. Applying KMS gives
\(\langle U H_sU-H_s\rangle=2\beta c^2\mathscr D_\beta(A',A')\).
The two relative entropies agree because conjugation by \(U\) interchanges their arguments. The positive-mass weighted domain estimates and the high-dimensional Hardy estimate justify the reflection form; radial cutoff versions follow directly from the thermal source note.

Equation (4) does not replace the mixed pairing in (3).

## Actual parity partner

Let \(P\) be physical fermion parity. Both \(U\) and \(A\) anticommute with \(P\). Identify the two parity angular fibers using \(U\), with a fixed phase convention. In the resulting two-component representation,
\[
U=\sigma_1\otimes1,\qquad
A=\sigma_2\otimes B(r),\qquad
B(r)=r^{-1}B_{\rm kin}+r^2B_{\rm pot}.
\]
The operator \(B(r)\) retains the angular derivatives, gauge constraint and full Yukawa-related multiplication term. After the radial half-density transformation,
\[
\begin{aligned}
\mathcal D&=c\partial_r+B(r),\\
H_-&=\mathcal D^\dagger\mathcal D+sW,\\
H_+&=\mathcal D\mathcal D^\dagger+sW,\\
J_\pm&=\frac12\pm\frac r c B(r).
\end{aligned}
\tag{5}
\]
Thus
\[
\mathcal D H_- - H_+\mathcal D
=scW'=sNc\,r.
\tag{6}
\]
These are parity blocks of the actual physical operators, with domains inherited from the original supercharge. They are not independently chosen radial boundary conditions.

For context, the heat intertwining identity and radial integration by parts give
\[
\boxed{
\langle J\rangle_\beta
=\frac{sN}{Z}
\int_0^\beta
\operatorname{Tr}\!\left[
r e^{-(\beta-t)H_-}r e^{-tH_+}
\right]dt\ge0,\qquad
Z=\operatorname{Tr}e^{-\beta H_-}
+\operatorname{Tr}e^{-\beta H_+}.}
\tag{7}
\]
Each bridge integrand is a squared Hilbert–Schmidt norm. The contact from
\(\operatorname{Re}\operatorname{Tr}(r\partial_r e^{-\beta H_\pm})=-Z_\pm/2\)
cancels the explicit \(1/2\) in \(J\). Formula (7) is exactly
\(\langle J\rangle=\beta s\,\mathscr D_\beta(C_X,C_X)\)
in the parity representation. It supplies positivity but no additional mass gain.

## Bounded intertwining defect

The new estimate follows before taking a thermal trace. Define
\[
K_\lambda=\mathcal D(H_-+\lambda)^{-1/2}.
\]
Since \(\mathcal D^\dagger\mathcal D=H_--sW\ge0\),
\[
K_\lambda^\dagger K_\lambda\le1.
\]
Equation (6) gives
\[
H_+K_\lambda-K_\lambda H_-
=-sNc\,r(H_-+\lambda)^{-1/2}.
\]
The actual positive mass term satisfies
\[
\frac{sN}{2}r^2\le H_-
\]
as quadratic forms. Therefore
\[
\boxed{
\|H_+K_\lambda-K_\lambda H_-\|
\le sNc\sqrt{\frac{2}{Ns}}
=\sqrt s.}
\tag{8}
\]
The commutator on the left has the displayed bounded extension. No unbounded radius norm remains.

The partner heat intertwining defect consequently obeys the uniform bound
\[
\boxed{
\|e^{-tH_+}K_\lambda-K_\lambda e^{-tH_-}\|
\le \min(2,t\sqrt s),\qquad t\ge0.}
\tag{9}
\]
This follows from Duhamel's formula and contraction of both heat semigroups.

The coordinate-free version is (1). Indeed,
\[
[H_s,S_{\alpha,\lambda}]
=is\,C_{X,\alpha}(H_s+\lambda)^{-1/2},
\]
and
\[
s^2(H_s+\lambda)^{-1/2}C_{X,\alpha}^2
(H_s+\lambda)^{-1/2}
=s^2(H_s+\lambda)^{-1/2}W(H_s+\lambda)^{-1/2}
\le s.
\tag{10}
\]
The finite-energy spectral core and the existing supercharge domain identities justify the initial equation; the right side then gives its bounded extension.

## Hermitian filter and retained radial fraction

The contraction \(S_{\alpha,\lambda}\) need not be Hermitian. Its skew part can also be bounded uniformly:
\[
\boxed{
\|S_{\alpha,\lambda}-S_{\alpha,\lambda}^\dagger\|
\le \min\!\left(2,\frac{\sqrt s}{\pi\lambda}\right).}
\tag{11}
\]
To prove this, use
\[
(H_s+\lambda)^{-1/2}
=\frac1\pi\int_0^\infty
t^{-1/2}(H_s+\lambda+t)^{-1}\,dt
\]
and the resolvent commutator with \(Q_\alpha\). For \(a>0\),
\[
\|(H_s+a)^{-1}C_{X,\alpha}(H_s+a)^{-1}\|
\le \frac1{2\sqrt s\,a^{3/2}},
\]
because \(C_{X,\alpha}^2=W\le H_s/s\) and
\(\sup_{E\ge0}\sqrt E/(E+a)=1/(2\sqrt a)\).
The integral
\(\int_0^\infty t^{-1/2}(\lambda+t)^{-3/2}dt=2/\lambda\)
proves (11).

Set
\[
F_{\alpha,\lambda}
=\frac12(S_{\alpha,\lambda}+S_{\alpha,\lambda}^\dagger).
\]
Then \(F_{\alpha,\lambda}\) is a Hermitian contraction, odd under physical fermion parity, and
\[
\boxed{
\|[H_s,F_{\alpha,\lambda}]\|\le\sqrt s,\qquad
|\langle[F_{\alpha,\lambda},B]\rangle_\beta|
\le\beta\sqrt s\,\|B\|
}
\tag{12}
\]
for every bounded physical observable \(B\). The second inequality is the ordinary KMS estimate. It controls bounded correlations in the original Gibbs state.

The exact isometry deficit is
\[
\boxed{
1-S_{\alpha,\lambda}^\dagger S_{\alpha,\lambda}
=(H_s+\lambda)^{-1/2}(sW+\lambda)(H_s+\lambda)^{-1/2}.}
\tag{13}
\]
It is a positive contraction, not an error known to vanish. Since
\(\|F_{\alpha,\lambda}^2-S_{\alpha,\lambda}^\dagger S_{\alpha,\lambda}\|
\le\|S_{\alpha,\lambda}-S_{\alpha,\lambda}^\dagger\|\),
\[
\boxed{
\left|
\langle1-F_{\alpha,\lambda}^2\rangle_\beta
-\operatorname{Tr}\!\left[
\rho_\beta(H_s+\lambda)^{-1/2}
(sW+\lambda)(H_s+\lambda)^{-1/2}
\right]\right|
\le\frac{\sqrt s}{\pi\lambda}.}
\tag{14}
\]
The trace on the right is the precise radial-energy fraction retained by this normalization. Neither the logarithmic energy bound nor the exterior bound on \(A/r\) proves that it tends to zero in the required ordered limit.

The estimate (8) is a uniform bounded intertwining statement for the actual full supercharge, and (12) gives a global bounded-correlation consequence. Equations (13)–(14) identify the additional requirement for an approximate unitary pairing. They do not justify inserting the unbounded \(rA\) from (3) into the bounded-observable estimate or establish signed mass integrability of the original current.
