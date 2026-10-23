# Angular force and current

At each fixed radius, the complete BFSS current has an exact representation by the radial derivative of the actual physical angular Hamiltonian. The identity uses the BFSS homogeneities and retains an ordinary, gauge-singlet heat trace. It includes the kinetic, commutator-potential, and Yukawa contributions. A second exact identity expresses the same averaged current through the radial derivative of a nonnegative reflection relative entropy and a signed Duhamel covariance.

These identities convert the current into an actual angular heat-source problem. They do not yet bound the signed temperature difference of that source. The [entry](../ENTRY.md) was read in full. Inputs are the [physical polar supercharge algebra](polar-supercharge-form.md), [angular heat trace reduction](angular-heat-trace-reduction.md), and the original [Hamiltonian normalization](normalization.md). The Markdown style skill is applied. This deduction has not undergone independent review.

## Actual angular family

Use

\[
d=N^2-1,\qquad n=9d,\qquad c=(2N)^{-1/2},
\qquad r=\sqrt{2N}\,y.
\]

The fixed physical angular Hilbert space is

\[
\mathcal H_{\rm ang,N}
=\left[L^2(S^{n-1})\otimes\mathcal F_N\right]^{SU(N)}.
\]

After the radial half-density transformation, write

\[
H_0=-c^2\partial_r^2+B(r),\qquad
B(r)=K(r)+V(r)+\mathcal F(r),
\tag{1}
\]

where

\[
K(r)=\frac{c^2}{r^2}
\left[-\Delta_{S^{n-1}}+\frac{(n-1)(n-3)}4\right].
\]

Thus \(K\) includes the centrifugal term. The original scalar mass term is \(sN^2y^2\); it is separate from \(B(r)\).

For one spinor index, suppress \(\alpha\) and use

\[
Q=cUp_r+A(r),\qquad U^2=1,\qquad
\{U,A\}=0,\qquad \partial_rU=0.
\]

The BFSS potential supercharge has degree two, while its angular kinetic part has degree minus one:

\[
A=A_{\rm kin}+L,\qquad
A'=\frac{-A+3L}{r},\qquad
\boxed{A''=\frac{2A}{r^2}.}
\tag{2}
\]

Gauss' law removes the gauge-generator term in the supercharge square. On the physical angular fiber, for every spinor index separately,

\[
\boxed{B=A^2-icUA'.}
\tag{3}
\]

The complete source current is

\[
J=\frac12+\frac{ir}{c}AU.
\tag{4}
\]

The ordinary angular Gibbs trace and pressure are

\[
Z_{\rm ang}(\beta,r)=\operatorname{Tr}_{\rm ang}e^{-\beta B(r)},
\qquad P(\beta,r)=\log Z_{\rm ang}(\beta,r),
\]

\[
\rho_{\rm ang}=Z_{\rm ang}^{-1}e^{-\beta B(r)},
\qquad \langle O\rangle_{\rm ang}=\operatorname{Tr}\rho_{\rm ang}O.
\tag{5}
\]

These are traces of the actual angular operator. This definition does not identify the angular Gibbs state with the conditional angular density of the full radial Gibbs state.

## Curvature-shifted force identity

Differentiating (3) and using (2) gives

\[
\begin{aligned}
[B,A]
&=-icU\{A',A\}\\
&=-icUB'+c^2A''.
\end{aligned}
\]

Therefore

\[
\boxed{
[B,A]=\lambda_r A-icUB',\qquad
\lambda_r=\frac{2c^2}{r^2}
=\frac1{Nr^2}=\frac1{2N^2y^2}.}
\tag{6}
\]

The term \(\lambda_r A\) follows from the actual BFSS homogeneities. Dropping the radial partner term in (3) would lose (6).

Integrate the derivative of

\[
e^{-t\lambda_r}e^{-(\beta-t)B}Ae^{-tB}
\]

from \(0\) to \(\beta\). Equation (6) yields the exact heat intertwining identity

\[
\boxed{
e^{-\beta B}A-e^{-\beta\lambda_r}Ae^{-\beta B}
=ic\int_0^\beta e^{-t\lambda_r}
e^{-(\beta-t)B}UB'e^{-tB}\,dt.}
\tag{7}
\]

Multiply on the right by \(U\) and trace. Since \(UA=-AU\), the left side becomes

\[
(1+e^{-\beta\lambda_r})
\operatorname{Tr}(e^{-\beta B}AU).
\]

Define the real signed heat insertion

\[
f_t(\beta,r)
=\frac{\operatorname{Re}\operatorname{Tr}
\left[e^{-(\beta-t)B}UB'e^{-tB}U\right]}{Z_{\rm ang}(\beta,r)}.
\tag{8}
\]

Then the current is exactly

\[
\boxed{
\langle J-\tfrac12\rangle_{\rm ang}
=-\frac{r}{1+e^{-\beta\lambda_r}}
\int_0^\beta e^{-t\lambda_r}f_t(\beta,r)\,dt.}
\tag{9}
\]

The force in (8) is the derivative of the complete angular BFSS Hamiltonian:

\[
\boxed{rB'=-2K+4V+\mathcal F.}
\tag{10}
\]

Thus (9) replaces the growing first-order insertion \(rA\) by the actual angular heat-force insertion. It preserves the relative signs of all three terms in (10).

There is an equivalent partner-heat interpretation. Put \(B^U=UBU\). Then

\[
B^U=2A^2-B,
\qquad
UB'e^{-tB}U=(UB'U)e^{-tB^U}.
\]

The trace in (8) therefore contains both actual angular partners. It is not replaced by a product of their separate traces, and its sign is not assumed positive.

## Angular pressure form

Differentiation of the ordinary angular trace gives

\[
\partial_rP=-\beta\langle B'\rangle_{\rm ang}.
\tag{11}
\]

Let

\[
h(x)=\frac{\tanh(x/2)}x,\qquad h(0)=\frac12,
\]

and retain the signed difference

\[
\mathcal R_{\rm force}
=-\frac r{1+e^{-\beta\lambda_r}}
\int_0^\beta e^{-t\lambda_r}
\left[f_t-\langle B'\rangle_{\rm ang}\right]dt.
\tag{12}
\]

Since

\[
\frac1{1+e^{-\beta\lambda_r}}
\int_0^\beta e^{-t\lambda_r}dt
=\frac{\tanh(\beta\lambda_r/2)}{\lambda_r},
\]

equation (9) becomes

\[
\boxed{
\langle J\rangle_{\rm ang}
=\frac12+r h(\beta\lambda_r)\partial_rP
+\mathcal R_{\rm force}.}
\tag{13}
\]

With \(p_N=N^{-2}P\), the rank-normalized form is

\[
\boxed{
\frac{\langle J\rangle_{\rm ang}}{N^2}
=\frac1{2N^2}
+y h\!\left(\frac\beta{2N^2y^2}\right)\partial_y p_N
+\frac{\mathcal R_{\rm force}}{N^2}.}
\tag{14}
\]

At fixed positive radius \(y\), the scalar coefficient tends to \(1/2\) as rank grows. This observation alone does not bound the pressure derivative or the signed remainder. In particular, the small scalar \(\lambda_r\) is not a justification for replacing \(f_t\) by \(\langle B'\rangle\).

## Common BFSS generator

The sixteen current identities share a generator that retains the Yukawa interaction. Define

\[
D_{\rm ang}=K-\frac12\mathcal F,
\qquad
\mathscr R(O)=\frac1{16}\sum_{\alpha=1}^{16}U_\alpha O U_\alpha,
\qquad
M_{\rm ang}=\frac1{16}\sum_\alpha A_\alpha^2.
\tag{15}
\]

The kinetic polar square gives

\[
[K,U_\alpha]=-\frac{2ic}{r}A_{{\rm kin},\alpha}.
\]

Equation (3) gives \([B,U_\alpha]=2icA_\alpha'\). Since \(V\) is scalar multiplication and commutes with \(U_\alpha\), subtraction yields

\[
[\mathcal F,U_\alpha]=\frac{4ic}{r}L_\alpha.
\]

Consequently,

\[
\boxed{[D_{\rm ang},U_\alpha]=-\frac{2ic}{r}A_\alpha.}
\tag{16}
\]

Let \(\bar J=16^{-1}\sum_\alpha J_\alpha\). Multiplication of (16) by \(U_\alpha\), followed by averaging, gives

\[
\boxed{
\bar J-\frac12
=\frac{r^2}{2c^2}
\left[\mathscr R(D_{\rm ang})-D_{\rm ang}\right].}
\tag{17}
\]

The exact force relation (10) is equivalently \(rB'=4V-2D_{\rm ang}\). Since \(\mathscr R(V)=V\), equation (17) becomes

\[
\boxed{
\bar J-\frac12
=-\frac{r^3}{4c^2}
\left[\mathscr R(B')-B'\right].}
\tag{18}
\]

Thus the entire averaged current is the radial-force defect under the physical Majorana reflection channel. Equation (18) is an operator identity; it is not inferred from a free-coordinate normalization.

## Reflection relative entropy

For the actual angular Gibbs state in (5), define

\[
\mathfrak E(\beta,r)
=\frac1{16}\sum_\alpha
D\left(U_\alpha\rho_{\rm ang}U_\alpha\,\Vert\,\rho_{\rm ang}\right).
\]

The logarithms of the two density operators are related by unitary conjugation. Hence

\[
\boxed{
\mathfrak E
=\beta\langle\mathscr R(B)-B\rangle_{\rm ang}
=2\beta\left(\langle M_{\rm ang}\rangle_{\rm ang}
-\langle B\rangle_{\rm ang}\right)\ge0.}
\tag{19}
\]

Use the centered Duhamel covariance

\[
\operatorname{Cov}^{\rm D}_\rho(X,Y)
=\int_0^1\operatorname{Tr}
\left[\rho^{1-\theta}(X-\langle X\rangle)
\rho^\theta(Y-\langle Y\rangle)\right]d\theta.
\]

The channel is independent of \(r\) in polar coordinates. Differentiating (19) therefore gives

\[
\partial_r\mathfrak E
=\beta\langle\mathscr R(B')-B'\rangle
-\beta^2\operatorname{Cov}^{\rm D}_\rho
\left(B',\mathscr R(B)-B\right).
\tag{20}
\]

Together with (18), this proves

\[
\boxed{
\langle\bar J-\tfrac12\rangle
=-\frac{r^3}{4\beta c^2}\partial_r\mathfrak E
-\frac{\beta r^3}{4c^2}
\operatorname{Cov}^{\rm D}_\rho
\left(B',\mathscr R(B)-B\right).}
\tag{21}
\]

In the normalized radius coordinate this has no residual rank prefactor:

\[
\boxed{
\frac{\langle\bar J-\tfrac12\rangle}{N^2}
=-\frac{y^3}{\beta}\partial_y\mathfrak E
-\beta y^3\operatorname{Cov}^{\rm D}_\rho
\left(\partial_yB,\mathscr R(B)-B\right).}
\tag{22}
\]

Positivity of \(\mathfrak E\) does not fix the sign of its radial derivative or of the covariance. Both terms in (21)–(22) must be kept in a signed temperature comparison.

## Domain and use

At each fixed \(r>0\), \(B(r)\) is a smooth elliptic second-order angular family on a compact sphere, restricted to its fixed physical singlet subspace. The Yukawa term and the commutator potential are bounded multiplication operators at that radius. The angular supercharge has order one, and \(B'\) has order two. Heat regularization and finite-energy spectral compression therefore justify the intertwining trace in (7)–(9), the source derivative in (11), and the Duhamel covariance in (20). Each \(U_\alpha\) is gauge invariant and preserves the physical angular space.

The exact radial localization and radius-moment transfer permit work with actual interval Gibbs states. Passing from those interval states to the fixed-radius angular family remains a separate approximation issue; no such passage is implicit in this note. Once that passage is available in the required observable norm, (14) identifies the angular pressure contribution and (21) gives a BFSS-specific reflection-entropy formulation of the remaining signed force correlation.

No mass-integrable temperature-difference bound follows here from compactness, reflection entropy positivity, or the small curvature shift alone. The new result is the exact conversion to the actual angular force and its physical entropy covariance, with all radial partner terms and the Gauss restriction retained.
