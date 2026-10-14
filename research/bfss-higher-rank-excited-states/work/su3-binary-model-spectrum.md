# SU(3) binary model spectrum

Date: 2026-10-14. Batch: 040. Status: a complete tensor-sum resolvent and spectrum calculation for the actual distorted SU(2) child. This is an input to, rather than an assertion of, the global SU(3) Fredholm theorem. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Model and result

Fix $0<|\theta|<\theta_*$ sufficiently small and put

$$
H_\theta=H_2(i\theta),\qquad a=e^{-2i\theta},\qquad
K=-\frac12\Delta_c,\quad c\in\mathbb R^9.
\tag{1}
$$

The child is the full physical operator from [SU(2) distorted essential spectrum](su2-distorted-essential-spectrum.md), including every angular mode and every discrete nonreal pole. Tensor with the finite outer-center Clifford space when required; it changes none of the estimates. The binary channel form is

$$
A_\theta=H_\theta\otimes1+a\,1\otimes K,
\qquad
\mathcal V
=L^2_c(\mathcal Q_2)\cap H^1_c(\mathcal H_2).
\tag{2}
$$

Here $\mathcal Q_2$ is the actual cancelling child form domain. The operator in (2) is defined by this closed sectorial form, without a child cutoff or restriction to a finite collection of child eigenstates.

Then

$$
\boxed{
\sigma(A_\theta)=\sigma_{\mathrm{ess,F}}(A_\theta)
=\Sigma_\theta
:=
\sigma(H_\theta)+a[0,\infty).
}
\tag{3}
$$

The set on the right is already closed. For $z\notin\Sigma_\theta$ there is a genuine form inverse

$$
\boxed{
(A_\theta-z)^{-1}:\mathcal V^*\longrightarrow\mathcal V,
\qquad
\|(A_\theta-z)^{-1}\|_{\mathcal V^*\to\mathcal V}
\le C_{\theta,z}.
}
\tag{4}
$$

The bound is locally uniform off $\Sigma_\theta$. It is not obtained by replacing a nonnormal resolvent norm with inverse distance to its spectrum.

## Uniform fiber inverse

Fourier transformation in the full center variable gives the operator fibers

$$
H_\theta+a\lambda,\qquad \lambda=\frac{|\xi|^2}{2}\ge0.
\tag{5}
$$

Choose a positive child form norm such that the global common-form estimate implies

$$
\operatorname{Re}q_{i\theta}[u]
\ge c\|u\|_{\mathcal Q_2}^2-C\|u\|^2.
\tag{6}
$$

Since $\alpha=\operatorname{Re}a>0$,

$$
\operatorname{Re}
\left(q_{i\theta}[u]+(a\lambda-z)\|u\|^2\right)
\ge c\|u\|_{\mathcal Q_2}^2+
(\alpha\lambda-C-\operatorname{Re}z)\|u\|^2.
\tag{7}
$$

For $\lambda\ge L_{\theta,z}$ this is uniformly coercive in

$$
\|u\|_{\mathcal Q_\lambda}^2
=\|u\|_{\mathcal Q_2}^2+\lambda\|u\|^2.
\tag{8}
$$

Complex Lax–Milgram therefore gives

$$
\begin{aligned}
\|(H_\theta+a\lambda-z)^{-1}\|_{\mathcal Q_\lambda^*\to\mathcal Q_\lambda}
&\le C_{\theta,z},\\
\|(H_\theta+a\lambda-z)^{-1}\|_{L^2\to L^2}
&\le \frac{C_{\theta,z}}{1+\lambda}.
\end{aligned}
\tag{9}
$$

This controls the entire large-fiber region directly by a form estimate.

If $z\notin\Sigma_\theta$, every fiber with $0\le\lambda\le L_{\theta,z}$ is also invertible. Its Hilbert-space resolvent is bounded uniformly on that compact parameter interval by norm continuity. The following argument gives the needed form inverse without any square-root-property assumption.

Let $B_w:\mathcal Q_2\to\mathcal Q_2^*$ denote the form $q_{i\theta}-w$, and choose $\beta>0$ so that $B_{-\beta}$ is coercive. For $F\in\mathcal Q_2^*$ set

$$
u_0=B_{-\beta}^{-1}F,\qquad
u=u_0+(w+\beta)(H_\theta-w)^{-1}u_0.
\tag{10}
$$

The Hilbert resolvent maps $L^2$ boundedly into $\mathcal Q_2$ by the energy estimate (6). Thus (10) lies in $\mathcal Q_2$, and direct substitution gives $B_wu=F$. The same identity and uniqueness prove bounded form invertibility. Since $B_w$ depends affinely on $w$, its inverse is continuous where it exists. Norms (8) are uniformly equivalent to the child form norm on the compact interval, proving the first bound in (9) there as well.

Direct integration of these fiber inverses proves (4), as well as a bounded Hilbert-space inverse of $A_\theta-z$. In particular, nonnormal fiber resolvent growth produces no additional channel spectrum.

Equivalently, if

$$
S=H_2+C_0+K\ge1,
$$

then

$$
\|S^{1/2}(A_\theta-z)^{-1}S^{1/2}\|\le C_{\theta,z},
\tag{11}
$$

with the sandwiched expression defined through the form dual. Hence any actual Schur correction $E:\mathcal V\to\mathcal V^*$ satisfying $C_{\theta,z}\|E\|<1$ can be included by a convergent Neumann series.

## Closed channel set and reverse inclusion

Equation (6) gives $\operatorname{Re}\sigma(H_\theta)\ge-C$. If $\mu_n+a\lambda_n$ converges with $\mu_n\in\sigma(H_\theta)$ and $\lambda_n\ge0$, then

$$
\alpha\lambda_n
\le\operatorname{Re}(\mu_n+a\lambda_n)+C.
\tag{12}
$$

Thus $\lambda_n$ remains bounded. After a subsequence, $\lambda_n\to\lambda\ge0$ and $\mu_n$ converges to a point of the closed child spectrum. This proves that $\Sigma_\theta$ is closed.

Every point of the child spectrum has actual approximate eigenvectors. Away from $a[0,\infty)$ it is a finite-rank Fredholm pole and has a nonzero eigenvector. On that ray the SU(2) theorem supplies operator-domain singular sequences. Tensor such vectors with normalized free center packets satisfying

$$
\|(K-\lambda)f_n\|\to0.
$$

The center packets can be translated to infinity. For any fixed $\mu\in\sigma(H_\theta)$ this gives normalized weakly null vectors $u_n\in D(A_\theta)$ with

$$
\|(A_\theta-(\mu+a\lambda))u_n\|\to0.
\tag{13}
$$

For a child ray point, use its approximate eigenvectors as the other tensor factor and a diagonal choice of center packets. Equation (13) excludes Fredholmness at every point of $\Sigma_\theta$. Combined with the inverse already constructed, this proves (3).

The breakup ray requires no extra closure operation:

$$
a[0,\infty)\subset\Sigma_\theta
$$

because $0$ already belongs to the child essential ray. Listing the breakup channel separately in a physical partition is still necessary; this set inclusion does not construct that partition.

## Physical-sheet pole exclusion

The totality theorem in [real SU(2) distorted pole](su2-real-distorted-pole.md) supplies dense forward test families at both $i\theta$ and $-i\theta$. The initial resolvent matrix-element identity extends to the component of

$$
\mathbb C\setminus\bigl([0,\infty)\cup a[0,\infty)\bigr)
\tag{14}
$$

containing the negative real axis. The physical resolvent is holomorphic there. At any putative child pole in that component, every tested Laurent coefficient vanishes. The two total families make each operator coefficient vanish, excluding the pole itself. Negative real points are excluded in the same way.

Together with the actual child Fredholm theorem, this proves

$$
\sigma(H_\theta)
\subset \mathcal W_\theta,
\tag{15}
$$

where $\mathcal W_\theta$ is the closed sector between the positive real ray and $a[0,\infty)$. It follows in particular that there are no child poles in $\operatorname{sgn}(\theta)\operatorname{Im}z>0$.

For $\theta>0$, both $\operatorname{Im}\mu$ and $\operatorname{Im}(a\lambda)$ are nonpositive. Their sum is zero only if $\lambda=0$ and $\mu$ is real. The signs reverse when $\theta<0$. The proven real-pole correspondence therefore gives the exact positive-real channel intersection

$$
\boxed{
\Sigma_\theta\cap(0,\infty)
=\sigma(H_\theta)\cap(0,\infty)
=\sigma_{\mathrm p}(H_2)\cap(0,\infty).
}
\tag{16}
$$

This set is locally finite away from zero, with finite multiplicity at each point. Possible accumulation at zero is retained.

All nonreal child poles remain essential inputs to the complex channel set:

$$
\Sigma_\theta
=a[0,\infty)
\,\cup\,
\bigcup_{\mu\in\sigma(H_\theta)\setminus a[0,\infty)}
\bigl(\mu+a[0,\infty)\bigr).
\tag{17}
$$

They cannot be dropped merely because they do not meet the positive real axis.

## Actual SU(3) interface

Equations (3)–(4) resolve the spectral and form-inverse issue for the full binary tensor model. They do not by themselves prove that the actual global SU(3) operator has this essential spectrum. That step needs the actual vacuum Schur correction small in the norm of (4), the regular breakup channel, and physical gluing across the noncompact binary-to-regular transition.

In particular, a Dirichlet restriction to $|B|<\epsilon|c|$ is not this tensor model, and its inverse is not supplied by (4). A global construction must localize and extend its actual Schur error into the full model, retaining the resulting cutoff sources. Decaying second-order principal errors must be controlled by small form norm; their compactness between $H^1$ and $H^{-1}$ is not asserted.
