# Weighted radial reflection entropy

The actual full Gibbs state has a radius-weighted reflection inequality with an explicit radial kinetic contact. In particular, the expectation of \(y^2\Delta\), where \(\Delta\) is the Majorana reflection energy defect, is bounded below by \(-1/(4N^2)\). This positivity follows from a physical variable-angle unitary or an exact thermal sum rule. It does not assume that an unweighted entropy inequality remains valid after inserting a radius weight.

For the weight \(y^2\), the same identity identifies the weighted defect with the actual BFSS force susceptibility and gives an upper bound integrable in the squared mass. The full radial dilation identity then retains the signed covariance of the physical interaction \(2V+\mathcal F\); that term is not closed by the new positivity statement.

The [entry](../ENTRY.md) was read in full. Inputs are the [angular force and current identity](angular-force-current.md), [ordinary supercharge mass response](supercharge-mass-response.md), and the actual positive-mass physical Gibbs trace. The Markdown style skill is applied. This deduction has not undergone independent review.

## Full radial operator

Use the exact physical radial decomposition and normalized radius

\[
y=\frac r{\sqrt{2N}}=\frac{\sqrt W}{N},
\qquad p=-i\partial_y,\qquad a_N=\frac1{4N^2},
\]

\[
H=H_s=a_Np^2+B(y)+sN^2y^2,
\qquad B=K+V+\mathcal F.
\tag{1}
\]

The radial kinetic operator has its physical half-line form. Each radial Majorana \(U_\alpha(\Omega)\) is Hermitian, unitary, gauge invariant, and independent of \(y\). Define

\[
\Delta_\alpha=U_\alpha H U_\alpha-H
=U_\alpha B U_\alpha-B,
\qquad
\Delta=\frac1{16}\sum_\alpha\Delta_\alpha.
\tag{2}
\]

These are angular operator-valued multiplication forms in \(y\). Their definitions are independent of \(s\) and \(\beta\). In particular, every scalar radial multiplier commutes with \(\Delta_\alpha\).

All expectations below are in the full ordinary Gibbs state

\[
\rho=Z^{-1}e^{-\beta H}.
\tag{3}
\]

No angular freezing or interval-current transfer is used.

## Finite rotation

Let \(g(y)\) be real, initially smooth with support away from the radial endpoints. For one spinor index set

\[
V_{\pm,t}=e^{\pm itgU}
=\cos(tg)\pm i\sin(tg)U.
\tag{4}
\]

These are physical unitaries. Since \(U\) is independent of \(y\),

\[
V_{\pm,t}^\dagger pV_{\pm,t}
=p\pm tg'U.
\]

Averaging the two signs removes the term linear in \(p\). Scalar radial functions commute with \(B\), so the angular average is equally explicit. The resulting form identity is

\[
\boxed{
\frac12\sum_{\pm}
\left(V_{\pm,t}^\dagger HV_{\pm,t}-H\right)
=\sin^2(tg)\Delta_\alpha
+a_Nt^2(g')^2.}
\tag{5}
\]

The scalar mass term cancels exactly. It has not been omitted from the Gibbs state.

For any physical unitary with finite energy cost,

\[
D(V\rho V^\dagger\Vert\rho)
=\beta\operatorname{Tr}\rho(V^\dagger HV-H).
\]

Thus (5) proves the exact finite-angle entropy identity

\[
\boxed{
\frac12\sum_{\pm}
D(V_{\pm,t}\rho V_{\pm,t}^\dagger\Vert\rho)
=\beta\langle\sin^2(tg)\Delta_\alpha\rangle
+\frac{\beta t^2}{4N^2}\langle(g')^2\rangle
\ge0.}
\tag{6}
\]

The last term is the radial derivative cost of the rotation angle. Equation (6) supplies the required correction to a weighted reflection-entropy argument at finite rank.

## Weighted sum rule

There is an equivalent quadratic identity. Put \(G=gU\). Direct expansion gives

\[
\boxed{
\frac12[G,[H,G]]
=g^2\Delta_\alpha+a_N(g')^2.}
\tag{7}
\]

The radial calculation is

\[
g p^2g-\frac12\{g^2,p^2\}=(g')^2.
\]

For a Hermitian observable \(O\), use the ordinary Duhamel norm

\[
\|O\|_{{\rm D},\beta}^2
=\int_0^1\operatorname{Tr}
\left(\rho^{1-\theta}O\rho^\theta O\right)d\theta.
\]

The thermal spectral sum rule is

\[
\langle[G,[H,G]]\rangle
=\beta\|i[H,G]\|_{{\rm D},\beta}^2.
\]

Consequently,

\[
\boxed{
\langle g^2\Delta_\alpha\rangle
+\frac1{4N^2}\langle(g')^2\rangle
=\frac\beta2\|i[H,gU_\alpha]\|_{{\rm D},\beta}^2
\ge0.}
\tag{8}
\]

Averaging over spinor indices gives the identical statement with \(\Delta\) on the left and the average of the sixteen nonnegative susceptibilities on the right.

In particular,

\[
\boxed{
\langle y^2\Delta\rangle\ge-\frac1{4N^2},
\qquad
\langle y^4\Delta\rangle\ge-\frac{\langle y^2\rangle}{N^2}.}
\tag{9}
\]

More generally, for an admissible power \(g=y^k\),

\[
\langle y^{2k}\Delta\rangle
\ge-\frac{k^2}{4N^2}\langle y^{2k-2}\rangle.
\tag{10}
\]

These are lower bounds on weighted actual expectations. They do not assert that \(\Delta\) is a positive operator.

## Actual BFSS force susceptibility

Define the original source and force operators

\[
C_\alpha=NyU_\alpha,
\qquad
\mathcal B_\alpha=Q_\alpha-3L_\alpha
=Q_{{\rm kin},\alpha}-2L_\alpha.
\]

The physical supercharge algebra gives

\[
i[H,C_\alpha]=\mathcal B_\alpha,
\qquad
\mathcal B_\alpha^2=T+4V-2\mathcal F.
\tag{11}
\]

Write

\[
A_{\rm obs}=y^2\Delta,
\qquad a(\beta,s)=\langle A_{\rm obs}\rangle.
\]

Taking \(g=y\) in (8) proves

\[
\boxed{
a+\frac1{4N^2}
=\frac\beta{2N^2}\frac1{16}\sum_\alpha
\|\mathcal B_\alpha\|_{{\rm D},\beta}^2.}
\tag{12}
\]

The Duhamel norm is at most the equal-time norm. With

\[
u=\frac{\langle H\rangle}{N^2},\qquad
b_{\rm force}=\frac1{16N^2}\sum_\alpha
\langle\mathcal B_\alpha^2\rangle,
\]

the established BFSS virial and Yukawa estimate gives

\[
b_{\rm force}\le2u+36\sqrt{u/s}.
\]

Therefore

\[
\boxed{
0\le a+\frac1{4N^2}
\le\frac\beta2b_{\rm force}
\le\beta u+18\beta\sqrt{u/s}.}
\tag{13}
\]

Using \(u\le C_I\ell(s)\), \(\ell(s)=\log(e/s)\), on a compact positive inverse-temperature interval \(I\), this yields

\[
\boxed{
\sup_{\beta\in I}|a(\beta,s)|
\le C_I\left[\ell(s)+s^{-1/2}\ell(s)^{1/2}\right],
\qquad0<s\le1.}
\tag{14}
\]

The right side is integrable in \(ds\) at zero, uniformly in rank. This controls the weighted reflection observable itself. It is not an integrable bound on its derivative or on its quotient by \(s\).

## Full radial dilation identity

The [physical angular current identity](angular-force-current.md#common-bfss-generator) is an operator identity on every radial fiber. Hence it also holds inside the actual full Gibbs state:

\[
\frac{\bar J}{N^2}-\frac1{2N^2}
=-y^3\partial_y\Delta,
\qquad
\bar J=\frac1{16}\sum_\alpha i[Q_\alpha,C_\alpha].
\tag{15}
\]

Use the radial dilation generator \(G_y=\{y,p\}/2\), interpreted first with radial cutoffs. Its full virial force is

\[
\begin{aligned}
F_y=i[H,G_y]
&=2T_{\rm rad}-y\partial_yB-2sN^2y^2\\
&=2H-6V-3\mathcal F-4sN^2y^2,
\qquad \langle F_y\rangle=0.
\end{aligned}
\tag{16}
\]

Differentiating \(A_{\rm obs}=y^2\Delta\) gives

\[
i[A_{\rm obs},G_y]
=-2A_{\rm obs}-y^3\partial_y\Delta.
\]

The ordinary KMS identity consequently implies

\[
\boxed{
j-\frac1{2N^2}
=2a+\beta\operatorname{Cov}^{\rm D}_\rho(F_y,A_{\rm obs}),
\qquad j=\frac{\langle\bar J\rangle}{N^2}.}
\tag{17}
\]

The covariance may be centered because \(\langle F_y\rangle=0\). The observable \(A_{\rm obs}\) is independent of both \(s\) and \(\beta\), so

\[
\partial_\beta a=-\operatorname{Cov}^{\rm D}_\rho(H,A_{\rm obs}),
\qquad
\partial_s a=-\beta\operatorname{Cov}^{\rm D}_\rho(N^2y^2,A_{\rm obs}).
\]

Substituting (16) into (17) yields the exact coupled identity

\[
\boxed{
j-\frac1{2N^2}
=2a-2\beta\partial_\beta a+4s\partial_sa
-3\beta\operatorname{Cov}^{\rm D}_\rho
\left(2V+\mathcal F,A_{\rm obs}\right).}
\tag{18}
\]

The temperature derivative has a minus sign. The final covariance contains the actual BFSS interaction, including its fermionic part, and remains in the formula.

The positivity and envelope in (13)–(14) are available for use with (18). They do not by themselves bound the signed interaction covariance or remove mass-derivative endpoint terms. Equation (18) therefore records a coupled radial and angular problem, rather than a cancellation obtained by freezing the radius.

## Domain

Equations (5) and (7) are first quadratic-form identities for radial cutoffs away from the origin. The rotations preserve the physical singlet space. In the important case \(g=y\), the generator \(yU_\alpha\) is the original linear physical source divided by \(N\), so its origin behavior is regular. The cases \(g=y^2\) and higher admissible powers follow by radial cutoffs and the positive-mass polynomial position and weighted derivative moment estimates.

At fixed positive mass, those estimates give the finite energy costs, force norms, and moments needed to remove the cutoffs in (6)–(14). The spectral pairing proving (8) is positive and uses only the ordinary physical Gibbs operator. The dilation and KMS formulas in (16)–(18) follow with the same cutoff procedure and moment bounds. No massless Gibbs trace or exchange of the rank and zero-mass limits is used.
