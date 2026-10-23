# Quantum covariance calibration

An actual free regulated Gibbs model separates scalar contact, ordinary positive kinetic energy, Duhamel covariance, and the signed supercharge stress. Contact alone does not control arbitrary momentum-weighted Hessians. Even a uniformly bounded convex Moreau Hessian with a small source error can have a large positive slow square because of its quantum connection.

For the specific fixed-width Gaussian smoothing, there is a positive result: in the free isotropic harmonic Gibbs state, the relative Gaussian derivative estimate repairs the kinetic bound with a rank-uniform coefficient. The corresponding interacting physical-Gibbs comparison remains an additional input; it does not follow from the contact estimate in [regular branch horizontal contact](regular-branch-horizontal-contact.md).

## Free regulated model

Consider \(m\) real coordinates with

\[
\mathsf H_s=\frac{|p|^2}{2M}
+\frac{M\omega^2|x|^2}{2},
\qquad \omega=\sqrt s>0,\qquad M>0.
\tag{1}
\]

For a free supersymmetric particle, take constant Clifford generators \(\{c_i,c_j\}=\delta_{ij}\), \(Q=M^{-1/2}c\cdot p\), and \(Q^2=|p|^2/(2M)\). The bosonic mass regulator in (1) leaves a tracial fermion Gibbs factor. This is an exact regulated free model, not the interacting BFSS singlet measure.

Put

\[
t=\tanh(\beta\omega/2),\qquad
\kappa=M\omega t,\qquad
b=M\omega\,\operatorname{csch}(\beta\omega),\qquad
\chi=b+\frac\kappa2
=\frac{M\omega}{2}\coth(\beta\omega/2).
\tag{2}
\]

The normalized diagonal Gibbs density is
\(\rho(x)=(\kappa/\pi)^{m/2}e^{-\kappa|x|^2}\).
Differentiating the harmonic Gibbs kernel in its two variables gives its local kinetic matrix

\[
\left.\partial_{x_i}\partial_{y_j}\rho_\beta(x,y)\right|_{y=x}
=\rho(x)\bigl(b\delta_{ij}+\kappa^2x_ix_j\bigr).
\tag{3}
\]

In particular \(\langle p_i^2\rangle=\chi\). By contrast, normalized Duhamel covariance satisfies

\[
\boxed{
\frac{\langle p_i^2\rangle}{M}
=\frac\omega2\coth(\beta\omega/2),
\qquad
\frac{(p_i;p_i)_\beta}{M}=\frac1\beta.}
\tag{4}
\]

Indeed the imaginary-time correlation is
\(M\omega\cosh[\omega(\beta/2-u)]/[2\sinh(\beta\omega/2)]\);
integrating \(u\) from zero to \(\beta\) gives \(M\).
A constant rank-\(k\) orthogonal projection multiplies both expressions by \(k\). The coefficient \(1/\beta\) in the second formula must not be substituted into an ordinary positive kinetic expectation.

## Weighted principal kinetic form

In one dimension, let \(h=B'\) be a smooth bounded nonnegative Hessian. Equation (3) gives

\[
\boxed{\langle p h^2p\rangle
=\left\langle h^2(b+\kappa^2x^2)\right\rangle.}
\tag{5}
\]

This is not bounded by a fixed multiple of \(\langle h\rangle\) for all such Hessians, even at fixed positive \(\beta,\omega,M\). To see this, take a nonzero even smooth bump \(0\le\phi\le1\), supported in \([-1,1]\), and, for large \(R\), set

\[
h_R(x)=\phi(R(x-R))+\phi(R(x+R)),
\qquad B_R(x)=\int_0^x h_R(u)\,du.
\tag{6}
\]

The field is odd, smooth and uniformly \(1\)-Lipschitz, and it is the gradient of an even convex scalar. On the two bump supports \(x^2=R^2+O(1)\), whence

\[
\frac{\langle p h_R^2p\rangle}{\langle h_R^2\rangle}
=b+\kappa^2R^2+O(1).
\tag{7}
\]

Also \(\langle h_R^2\rangle/\langle h_R\rangle\) tends to a positive constant depending on the bump and \(\kappa\). Thus the same divergence holds relative to scalar contact.

Adding the scalar mass force or the scalar projection defect does not repair this comparison. Gaussian integration by parts gives exactly

\[
M\omega^2\langle xB_R\rangle
=\frac{\omega}{2t}\langle h_R\rangle,\qquad
0\le\langle h_R-h_R^2\rangle\le\langle h_R\rangle.
\tag{8}
\]

The exact hypervirial identity instead retains a quantum derivative and a momentum-weighted signed defect:

\[
\boxed{
\frac{\langle p h^2p\rangle}{M}
=M\omega^2\langle xB\rangle
+\frac{\langle h''\rangle}{4M}
-\frac{\langle p(h-h^2)p\rangle}{M}.}
\tag{9}
\]

A scalar trace estimate for \(h-h^2\) does not replace the final term. Neither (7) nor (9) is a counterexample to the particular commuting-cone probe or to a bound with an explicit derivative budget.

## Symmetric frame covariance

For a real smooth vector field \(v\), let
\(\pi_v=-i(v\cdot\nabla+\tfrac12\operatorname{div}v)\).
The same kernel calculation gives

\[
\langle\pi_v^2\rangle
=b\langle|v|^2\rangle
+\frac14\left\langle
(\operatorname{div}v-2\kappa x\cdot v)^2
\right\rangle.
\tag{10}
\]

Gaussian integration by parts yields

\[
\left\langle
(\operatorname{div}v-2\kappa x\cdot v)^2
\right\rangle
=2\kappa\langle|v|^2\rangle
+\left\langle\sum_{i,j}
(\partial_i v_j)(\partial_j v_i)\right\rangle.
\tag{11}
\]

Let \(H=DB\) be a Hessian and let \(\pi_{H,A}\) denote the symmetric operator of its \(A\)-th row. The derivative matrix of each row is symmetric by third-derivative symmetry. Summing (10)–(11) proves the exact positive identity

\[
\boxed{
\sum_A\langle\pi_{H,A}^2\rangle
=\chi\langle\operatorname{Tr}H^2\rangle
+\frac14\langle|\nabla H|_{\mathrm{HS}}^2\rangle.}
\tag{12}
\]

For an arbitrary real frame \(F\), the corresponding derivative term is
\(\frac14\langle\sum_{A,i,j}\partial_iF_{Aj}\partial_jF_{Ai}\rangle\);
its absolute value is at most \(\frac14\langle|DF|_{\mathrm{HS}}^2\rangle\).
Thus row symmetrization has not removed the derivative cost.

## Current versus positive slow square

In the one-dimensional free supersymmetric model, put
\(C_B=\sqrt M\,Bc\), \(h=B'\), and
\(\pi_h=\frac12\{h,p\}\). Direct algebra gives

\[
J_B=i[Q,C_B]=\frac h2,\qquad
Q_{\mathrm s}=i[Q^2,C_B]=\frac c{\sqrt M}\pi_h.
\tag{13}
\]

Equations (9) and (12) give three distinct thermal quantities:

\[
\boxed{
\begin{aligned}
\langle J_B\rangle&=\frac12\langle h\rangle,\\
\operatorname{Re}\langle Q Q_{\mathrm s}\rangle
&=\frac{\chi}{2M}\langle h\rangle,\\
\langle Q_{\mathrm s}^2\rangle
&=\frac{\chi}{2M}\langle h^2\rangle
+\frac1{8M}\langle(h')^2\rangle.
\end{aligned}}
\tag{14}
\]

The second formula uses
\(\operatorname{Re}(p\pi_h)=p h p-h''/4\).
It is a signed cancellation, not a consequence of bounding the last line.

A sharp example with small source error is

\[
B_k(x)=x+\frac{\eta}{k}\sin(kx),\qquad
h_k=1+\eta\cos(kx),\qquad
0<\eta<\min(1,\lambda^{-1}).
\tag{15}
\]

Here \(\|B_k-x\|_\infty\le\eta/k\) and the Hessian bound is independent of \(k\). This is itself a normalized Moreau gradient of a convex scalar: the map
\(Z(x)=x-\lambda B_k(x)/(1+\lambda)\)
has derivative \((1-\lambda\eta\cos(kx))/(1+\lambda)>0\); define
\(\Phi'(Z(x))=B_k(x)/(1+\lambda)\).
The derivative of this function is nonnegative, and the proximal equation holds by construction.

Writing \(u_k=e^{-k^2/(4\kappa)}\), the Gaussian expectations are

\[
\begin{aligned}
\langle h_k\rangle&=1+\eta u_k,\\
\langle h_k^2\rangle&=1+2\eta u_k+\frac{\eta^2}{2}(1+u_k^4),\\
\langle h_k-h_k^2\rangle&=-\eta u_k-\frac{\eta^2}{2}(1+u_k^4)<0,\\
\langle(h_k')^2\rangle&=\frac{\eta^2k^2}{2}(1-u_k^4).
\end{aligned}
\tag{16}
\]

Thus both the ordinary current and signed stress in (14) stay bounded, while the positive slow square grows as \(\eta^2k^2/(16M)\). Positivity, bounded Hessian, source closeness, and a favorable scalar signed defect do not alone imply a positive slow-square estimate. The scalar generating this example is not the particular commuting-cone scalar; the example does not settle estimates that use that additional structure.

## Gaussian repair

The specific smoothing used in the research problem supplies additional information. Suppose

\[
H(x)=\mathbb E_GH_0(x+\sigma G),\qquad 0\le H_0\le LI.
\]

Gaussian Bessel's inequality, applied to each vector on which this matrix acts, gives the pointwise relative derivative estimate

\[
\boxed{
\sum_i(\partial_iH)^2
\le\sigma^{-2}(\mathbb E H_0^2-H^2)
\le\sigma^{-2}(LH-H^2).}
\tag{17}
\]

Combining its trace with the exact free-Gibbs identity (12) gives

\[
\boxed{
\sum_A\langle\pi_{H,A}^2\rangle
\le L\max\!\left\{\chi,\frac1{4\sigma^2}\right\}
\langle\operatorname{Tr}H\rangle.}
\tag{18}
\]

Indeed, if \(\chi\ge1/(4\sigma^2)\), use
\(\operatorname{Tr}H^2\le L\operatorname{Tr}H\);
otherwise discard its nonpositive coefficient after inserting (17).

Set \(M=N\), normalize kinetic energy by \(N^2\), and use \(\sigma^2=\delta^2/N\). Then (18) is

\[
\boxed{
\frac1{2N^3}\sum_A\langle\pi_{H,A}^2\rangle
\le
L\max\!\left\{
\frac\omega4\coth(\beta\omega/2),\frac1{8\delta^2}
\right\}
\frac{\langle\operatorname{Tr}H\rangle}{N^2}.}
\tag{19}
\]

For fixed positive \(\delta\), compact positive \(\beta\)-intervals and \(0<\omega\le1\), the coefficient is bounded independently of rank and mass. The unsmoothed counterexamples therefore do not refute the desired covariance comparison in this particular free smoothed class.

For a smooth soft complement \(0\le Q\le I\), take the row frame \(F=QH\). Its principal trace satisfies
\(\operatorname{Tr}(F^*F)\le L\operatorname{Tr}(QH)\).
The general-frame version of (12), the product rule, and (17) give the useful free-state sufficient bound

\[
\begin{aligned}
\frac1{2N^3}\sum_A\langle\pi_{QH,A}^2\rangle
\le{}&
L\left(\frac{\chi}{2N}+\frac1{4N\sigma^2}\right)
\frac{\langle\operatorname{Tr}(QH)\rangle}{N^2}\\
&+\frac1{4N^3}
\left\langle\sum_i\|(\partial_iQ)H\|_{\mathrm{HS}}^2\right\rangle.
\end{aligned}
\tag{20}
\]

For the Hessian-derivative part, the exact estimate used is
\(\sum_i\|Q\,\partial_iH\|_{\mathrm{HS}}^2
\le\sigma^{-2}\operatorname{Tr}[Q^2(LH-H^2)]
\le L\sigma^{-2}\operatorname{Tr}(QH)\).
No inverse eigenvalue of \(Q\) occurs.

## Soft filter derivative

The filter term in (20) closes algebraically for the full gauge complement. Let

\[
A=A_X,\qquad
J=(A^*A+a)^{-1}A^*,\qquad
Q=I-AJ,\qquad a>0,
\]

and let \(A_{Ib}=\partial_{X_I^b}A\). The only nonzero spatial block of \(A_{Ib}\) is \(-i[t_b,\cdot]\). With \(\operatorname{Tr}(t_bt_c)=\delta_{bc}\), completeness gives
\(\sum_b[t_b,[t_b,z]]=2Nz\) for traceless \(z\). Summing the nine output blocks, or the single selected input block, respectively, proves the two exact contractions

\[
\boxed{
\sum_{I,b}A_{Ib}^*A_{Ib}=18N I_{\mathfrak g},
\qquad
\sum_{I,b}A_{Ib}A_{Ib}^*=2N I_{\mathcal Q}.}
\tag{21}
\]

Differentiating the resolvent gives

\[
\partial_{Ib}Q=-Q A_{Ib}J-J^*A_{Ib}^*Q,
\qquad \|J\|\le\frac1{2\sqrt a}.
\tag{22}
\]

Since \(Q\) is a contraction, the squared triangle inequality and (21) imply, pointwise,

\[
\begin{aligned}
\sum_{I,b}\|(\partial_{Ib}Q)H\|_{\mathrm{HS}}^2
&\le36N\|JH\|_{\mathrm{HS}}^2
+4N\|J\|^2\|QH\|_{\mathrm{HS}}^2\\
&\le\frac{9NL}{a}\operatorname{Tr}H
+\frac{NL}{a}\operatorname{Tr}(QH).
\end{aligned}
\tag{23}
\]

Here \(H^2\le LH\), \(Q^2\le Q\), and positive trace pairing justify the last line without assuming that \(Q\) and \(H\) commute. Since \(\dim\mathcal Q=9(N^2-1)\), this proves the requested uniform bound

\[
\boxed{
\frac1{4N^3}\sum_{I,b}
\|(\partial_{Ib}Q)H\|_{\mathrm{HS}}^2
\le\frac{45L^2}{2a}.}
\tag{24}
\]

There is also a contact-weighted refinement. Singular-value calculus gives
\(J^*J=a^{-1}Q(I-Q)\le Q/a\).
Use this instead of the scalar norm bound for the first term of (23). It yields

\[
\boxed{
\frac1{4N^3}\sum_{I,b}
\|(\partial_{Ib}Q)H\|_{\mathrm{HS}}^2
\le\frac{37L}{4a}\,
\frac{\operatorname{Tr}(QH)}{N^2}.}
\tag{25}
\]

Both (24) and (25) are pointwise and hold against any positive state. In the free harmonic Gibbs model, (20) and (25), with \(\sigma^2=\delta^2/N\), now give the completed covariance estimate

\[
\boxed{
\frac1{2N^3}\sum_A\langle\pi_{QH,A}^2\rangle
\le
L\left[
\frac\omega4\coth(\beta\omega/2)
+\frac1{4\delta^2}+\frac{37}{4a}
\right]
\frac{\langle\operatorname{Tr}(QH)\rangle}{N^2}.}
\tag{26}
\]

For \(a=s^{-2\alpha}\) with \(\alpha>0\), the uniform remainder (24), even after division by \(s\), is mass integrable. No interaction-dependent covariance has been substituted in deriving (26).

## Required interacting input

Equations (19) and (26) identify a precise positive comparison that would be useful: an interacting physical-Gibbs bound with the same contact terms, plus a controlled interaction remainder. The remainder must retain the fermionic covariance and quantum connection; replacing the actual conditional momentum density by its classical Maxwell value would not prove it.

The contact estimate from the regular branch supplies only the trace on the right of such a statement. The soft-filter derivative budget is now closed by (24)–(25), but the interacting covariance comparison and the separate potential and Clifford terms of the complete complementary current remain. Moreover, even a positive slow-square bound must be connected to the required signed current using the full relation in [gauge current and supercharge bridge](gauge-current-supercharge-bridge.md). Equation (14) illustrates why those thermal quantities cannot be identified.
