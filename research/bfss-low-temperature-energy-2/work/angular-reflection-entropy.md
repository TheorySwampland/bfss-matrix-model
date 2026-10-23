# Angular reflection entropy

For the actual fixed-radius physical angular Gibbs state, reflection by any one normalized radial supercharge has relative entropy \(O(y^{-1})\), uniformly in rank. The same bound compares that state with the Gibbs state of the corresponding positive angular square. The key estimate is an operator graph bound on the curvature perturbation; it controls its ordinary thermal second moment, not just its mean.

Fix one supercharge index and write

\[
M=A_\alpha(y)^2,\qquad
V=-\frac{i}{2N}U_\alpha A_\alpha'(y),\qquad
H_t=M+tV,\qquad
\rho_t=\frac{e^{-\beta H_t}}{Z_t},
\qquad
\phi(t)=\log Z_t.
\tag{1}
\]

The prime in this note means \(y\)-differentiation. Thus \(H_1=B_N(y)\) is the full physical angular operator, and \(U_\alpha H_tU_\alpha=H_{-t}\). For \(y\ge1\), \(\beta\) in a compact positive interval \(I\), and \(|t|\le1\), the conclusions are

\[
\boxed{
\begin{aligned}
0\le\phi(t)-\phi(0)&\le C_I\,t^2/y,\\
D(\rho_t\Vert U_\alpha\rho_tU_\alpha)
&\le C_I\,t^2/y,\\
D(\rho_0\Vert\rho_t)+D(\rho_t\Vert\rho_0)
&\le C_I\,t^2/y.
\end{aligned}}
\tag{2}
\]

Consequently both \(\|\rho_t-U_\alpha\rho_tU_\alpha\|_1\) and \(\|\rho_t-\rho_0\|_1\) are at most \(C_I|t|/\sqrt y\). All traces are over the complete physical angular Hilbert space. There is no normal-mode projection.

The [entry](../ENTRY.md) was read in full. The inputs are the [exact angular square identity and quantitative form comparison](angular-square-counting-transfer.md), the [uniform angular ground trial and heat bound](uniform-angular-ground-trial.md), and the [polar supercharge algebra](polar-supercharge-form.md). The deduction below has not undergone independent review.

## Graph estimate

Put

\[
d=N^2-1,\qquad
\gamma_N(y)=\frac2{Ny},
\qquad
\delta_N(y)=
3\sqrt2\left(\frac d{N^2}\right)^{1/4}y^{-1/2}
+\frac3{2N^2y^2}.
\tag{3}
\]

The form comparison from the preceding note improves to the graph-norm inequality

\[
\boxed{
\|V\psi\|
\le\gamma_N(y)\|A_\alpha\psi\|
+\delta_N(y)\|\psi\|,
\qquad \psi\in\operatorname{Dom}A_\alpha.
}
\tag{4}
\]

Here is the direct derivation, including the unaveraged input. Temporarily let \(r=\sqrt{2N}\,y\), \(c=(2N)^{-1/2}\), and \(f_N=\sqrt{32Nd}\). Write \(A_\alpha=A_{\mathrm{kin},\alpha}+L_\alpha\). The exact physical identities are

\[
L_\alpha^2=V_{\mathrm{bos}},\qquad
A_\alpha^2
=A_{\mathrm{kin},\alpha}^2+V_{\mathrm{bos}}+F
+\frac{2ic}{r}U_\alpha L_\alpha,
\qquad
\|F\|\le f_Nr.
\tag{5}
\]

For a unit vector, set \(m=\|A_\alpha\psi\|^2\) and \(v=\|L_\alpha\psi\|^2\). Dropping the nonnegative kinetic square in (5) gives

\[
v\le m+f_Nr+\frac{2c}{r}\sqrt v,
\qquad
\sqrt v\le\sqrt m+\sqrt{f_Nr}+\frac{2c}{r}.
\tag{6}
\]

Homogeneity supplies \(\partial_rA_\alpha=(-A_\alpha+3L_\alpha)/r\). Since \(U_\alpha\) is unitary,

\[
\begin{aligned}
\|V\psi\|
&\le\frac c r
\bigl(\|A_\alpha\psi\|+3\|L_\alpha\psi\|\bigr)\\
&\le\frac{4c}{r}\sqrt m
+\frac{3c\sqrt{f_N}}{\sqrt r}
+\frac{6c^2}{r^2}.
\end{aligned}
\tag{7}
\]

Substitution of \(r=\sqrt{2N}\,y\), followed by homogeneity in \(\psi\), proves (4). In particular,

\[
\boxed{
V^2\preceq2\gamma_N(y)^2M+2\delta_N(y)^2
}
\tag{8}
\]

as quadratic forms on \(\operatorname{Dom}A_\alpha\). No operator monotonicity of a higher power is used.

At a fixed positive radius, \(A_\alpha\) and \(V\) are first-order angular operators with smooth coefficients. The polar identities preserve the physical singlet subspace. Their graph estimates extend from smooth invariant spinors to the common first-order domain. The perturbation \(tV\) is infinitesimally \(M\)-bounded; hence \(H_t\) is self-adjoint on \(\operatorname{Dom}M\), has the same form domain as \(M\), and has compact resolvent. The angular involution \(U=U_\alpha\) preserves these domains and satisfies

\[
UMU=M,\qquad UVU=-V.
\tag{9}
\]

## Uniform tilted thermal estimate

The ground trial from the preceding note also controls each individual square \(M=A_\alpha^2\). Indeed, its trial vector has \(\langle B_N(y)\rangle\le CN^2\), while the individual version of the form bound gives

\[
\langle M\rangle-\gamma_N(y)\sqrt{\langle M\rangle}
-\delta_N(y)
\le\langle B_N(y)\rangle.
\tag{10}
\]

Solving this scalar quadratic gives \(\langle M\rangle\le CN^2\) on that same trial. Averaging over spinor indices is unnecessary. Convexity of the heat trace gives \(Z_M\le Z_{B_N}\), so the uniform polynomial heat upper bound and the trial lower bound apply to this individual \(M\).

Write \(\ell(y)=\log(e+y)\). For any fixed \(T<\infty\), the form consequence of (4) is

\[
H_t\succeq\frac12M-C_T,
\qquad |t|\le T,\quad y\ge1,
\tag{11}
\]

where \(C_T\) is independent of rank and radius. The same trial has \(\langle H_t\rangle\le C_TN^2\). Thus

\[
e^{-C_T\beta N^2}
\le Z_t(\beta,y)
\le e^{C_T\beta}Z_M(\beta/2,y)
\le e^{C_{I,T}N^2}(1+y)^{(27/2)d}.
\tag{12}
\]

Using a fixed enlarged temperature interval when needed, convex temperature secants give

\[
\langle H_t\rangle_{\rho_t}\le C_{I,T}N^2\ell(y).
\]

Equation (11) then implies

\[
\boxed{
\langle M\rangle_{\rho_t}
\le C_{I,T}N^2\ell(y),
\qquad
\langle V^2\rangle_{\rho_t}
\le C_{I,T}
\left(\frac{\ell(y)}{y^2}+\frac1y\right)
\le\frac{C_{I,T}}y.
}
\tag{13}
\]

The second estimate is (8) in the actual tilted Gibbs state. It is an ordinary second moment and does not require a commutation relation between \(M\) and \(H_t\).

## Pressure curvature

For self-adjoint \(X,Y\) with the indicated thermal moments, use the normalized Duhamel pairing

\[
\mathscr D_t(X,Y)
=\int_0^1
\operatorname{Tr}\bigl(\rho_t^{1-u}X\rho_t^uY\bigr)\,du.
\tag{14}
\]

The standard spectral logarithmic-mean inequality gives

\[
0\le\mathscr D_t(X,X)\le\langle X^2\rangle_{\rho_t}.
\tag{15}
\]

Differentiation with respect to the real coupling \(t\) gives

\[
\phi'(t)=-\beta\langle V\rangle_{\rho_t},
\qquad
\phi''(t)
=\beta^2\mathscr D_t
\bigl(V-\langle V\rangle_{\rho_t},
V-\langle V\rangle_{\rho_t}\bigr).
\tag{16}
\]

Therefore (13) proves the stronger pointwise curvature bound

\[
\boxed{
0\le\phi''(t)\le C_{I,T}/y,
\qquad |t|\le T.
}
\tag{17}
\]

These derivative identities may be justified first in finite spectral subspaces of \(M\). Such subspaces commute with \(U\); compression preserves (4), (8), and the heat estimates. Their common form cores, compact resolvents, and the uniform second-moment bound permit the trace and Duhamel limits. Equivalently, \(tV\) is a first-order relatively bounded perturbation of the compact elliptic square, so its heat semigroup is differentiable in trace norm at positive time. The bound in (13) controls the insertions at the limit.

The symmetry (9) makes \(\phi\) even. Hence \(\phi'(0)=0\), and integration of (17) gives

\[
0\le\phi(t)-\phi(0)\le C_{I,T}t^2/y,
\qquad
0\le t\phi'(t)\le C_{I,T}t^2/y.
\tag{18}
\]

In particular, the actual curvature mean has the improved signed bound

\[
-t\langle V\rangle_{\rho_t}\ge0,
\qquad
|\langle V\rangle_{\rho_t}|
\le C_{I,T}|t|/y.
\tag{19}
\]

## Exact relative entropy

Since \(Z_t=Z_{-t}\), one has

\[
\begin{aligned}
D(\rho_t\Vert U\rho_tU)
&=\beta\langle UH_tU-H_t\rangle_{\rho_t}\\
&=-2\beta t\langle V\rangle_{\rho_t}
=2t\phi'(t).
\end{aligned}
\tag{20}
\]

This relative entropy is unchanged when its two arguments are interchanged. The comparisons with the positive-square Gibbs state are

\[
\begin{aligned}
D(\rho_0\Vert\rho_t)&=\phi(t)-\phi(0),\\
D(\rho_t\Vert\rho_0)
&=t\phi'(t)-\phi(t)+\phi(0).
\end{aligned}
\tag{21}
\]

In the first identity, \(\langle V\rangle_{\rho_0}=0\) by (9). All energy insertions are finite by (13). Equations (18), (20), and (21) prove (2), and Pinsker's inequality gives the stated trace-norm bounds.

There is also an exact force-covariance version. Put

\[
K=iVU,\qquad K^*=K,\qquad K^2=V^2.
\]

The angular commutator is \([H_t,U]=-2itK\). The ordinary KMS identity gives

\[
\boxed{
D(\rho_t\Vert U\rho_tU)
=2\beta^2t^2\mathscr D_t(K,K)
\le2\beta^2t^2\langle V^2\rangle_{\rho_t}
\le C_{I,T}t^2/y.
}
\tag{22}
\]

Thus the reflection force is controlled as an actual angular Duhamel covariance. At \(t=1\), this concerns the full angular operator \(B_N(y)\), with the original gauge constraint, curvature, and Yukawa interaction. It does not by itself control an unbounded angular current from trace distance; the separate [angular current Dyson remainder](angular-current-dyson-remainder.md) supplies that estimate using graph norms and Schatten bounds.
