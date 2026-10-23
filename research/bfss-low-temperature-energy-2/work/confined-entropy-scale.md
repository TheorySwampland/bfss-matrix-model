# Confined entropy scale

The actual full effective operator \(C\) is a slow direction for the confined channel, even after restricting to \(\operatorname{Spin}(9)\)-invariant observables. Its free variance is of order \(n^4\), whereas its Dirichlet energy is \(O(n^2)\). Consequently the restricted spectral gap and modified logarithmic Sobolev entropy-decay rate are at most \(O(n^{-2})\). This closes a proposed uniform fast-mixing route; it does not exclude a nonlinear argument specific to finite-source Gibbs capture.

The [entry](../ENTRY.md) was reread in full. The proof combines the exact channel and commutator estimate in [confined charge return](confined-charge-return.md) with the actual sector variance in [adjoint effective variance](adjoint-effective-variance.md). It introduces no reference Hamiltonian or abstract countermodel. The deductions below await independent review.

## Actual Dirichlet quotient

Use

\[
\mathcal K=A_0\oplus A_{\rm ad},\qquad
\kappa=\frac{9n^2-8}{n},\qquad
\Psi(Y)=\frac1\kappa
\left[\sum_{\alpha=1}^{16}Q_\alpha YQ_\alpha+nP_0YP_0\right].
\]

Let \(\tau\) be normalized trace on \(\mathcal K\), and put

\[
\mathscr D=I-\Psi,\qquad
\mathfrak E(Y)=\tau[Y^*\mathscr D(Y)].
\]

The Hermitian Kraus representation gives the exact identity

\[
\mathfrak E(Y)
=\frac1{2\kappa}\sum_\alpha
\tau[Q_\alpha,Y]^*[Q_\alpha,Y]
+\frac n{2\kappa}\tau[P_0,Y]^*[P_0,Y].
\tag{1}
\]

The operator \(C\) commutes with \(P_0\). The established bounds
\(\|[C,Q_\alpha]\|\le684n^{3/2}\) and \(\kappa\ge7n\) imply

\[
\boxed{
\mathfrak E(C)\le\frac{K_0^2}{2}n^2,
\qquad K_0=\frac{2736}{\sqrt7}.
}
\tag{2}
\]

Write \(m_\lambda=\dim A_\lambda\),
\(w_\lambda=m_\lambda/(m_0+m_{\rm ad})\), and let
\(\mu_\lambda,v_\lambda\) denote the actual free sector mean and variance of \(C\). The variance on the confined space is exactly

\[
v_{\mathcal K}:=\operatorname{Var}_\tau C
=w_0v_0+w_{\rm ad}v_{\rm ad}
+w_0w_{\rm ad}(\mu_0-\mu_{\rm ad})^2.
\tag{3}
\]

The proved estimates \(v_0\asymp v_{\rm ad}\asymp n^4\) therefore give
\(v_{\mathcal K}\ge c_*n^4\) for a rank-independent \(c_*>0\), for all sufficiently large \(n\).

Set \(X=C-\tau(C)I\). It is nonzero, Hermitian, trace zero, and \(\operatorname{Spin}(9)\)-invariant. Thus its actual Dirichlet quotient obeys

\[
\boxed{
r_n:=\frac{\mathfrak E(X)}{\tau(X^2)}
\le\frac{K_0^2n^2}{2v_{\mathcal K}}
\le\frac{K_0^2}{2c_*n^2}.
}
\tag{4}
\]

In particular, if \(\lambda_n^{(9)}\) is the spectral gap of \(\mathscr D\) restricted to the trace-zero \(\operatorname{Spin}(9)\)-invariant algebra, then
\(\lambda_n^{(9)}\le r_n=O(n^{-2})\).

## Linear-response relaxation

Let \(T_t=e^{-t\mathscr D}\) be the continuous-time confined semigroup. Self-adjointness and positivity of \(\mathscr D\) give a positive spectral measure for \(X\). Jensen's inequality for the scalar exponential yields

\[
\boxed{
\frac{\|T_tX\|_{2,\tau}^2}{\|X\|_{2,\tau}^2}
\ge e^{-2tr_n}.
}
\tag{5}
\]

Hence this actual \(C\) direction loses only \(o(1)\) of its squared Hilbert–Schmidt norm for \(t=o(n^2)\). This is a statement about the Gibbs linear-response direction itself, not only the existence of an unspecified slow eigenvector.

## Entropy-decay rate

State the modified logarithmic Sobolev convention explicitly. For positive \(f\) with \(\tau(f)=1\), put

\[
\operatorname{Ent}_\tau(f)=\tau(f\log f),\qquad
\operatorname{EP}(f)=\tau[\mathscr D(f)\log f].
\]

Suppose an entropy-decay rate \(\alpha_n^{(9)}\) is valid for every \(\operatorname{Spin}(9)\)-invariant density:

\[
\operatorname{EP}(f)\ge
\alpha_n^{(9)}\operatorname{Ent}_\tau(f).
\tag{6}
\]

This convention corresponds to
\(\operatorname{Ent}_\tau(T_tf)\le e^{-\alpha_n^{(9)}t}
\operatorname{Ent}_\tau(f)\).

Test (6) on the actual full-\(C\) Gibbs family on \(\mathcal K\),

\[
f_a=\frac{e^{aC}}{\tau(e^{aC})}.
\]

At each fixed rank, its expansion at \(a=0\) gives

\[
\operatorname{Ent}_\tau(f_a)
=\frac{a^2}{2}v_{\mathcal K}+O(a^3),
\qquad
\operatorname{EP}(f_a)
=a^2\mathfrak E(C)+O(a^3).
\tag{7}
\]

Consequently

\[
\boxed{
\alpha_n^{(9)}
\le2r_n
\le\frac{K_0^2n^2}{v_{\mathcal K}}
=O(n^{-2}).
}
\tag{8}
\]

The small-\(a\) expansion is used only at each fixed rank to test the proposed uniform inequality; no uniform finite-source expansion is assumed.

## Scope

Equations (4), (5), and (8) prevent obtaining a subquadratic uniform relaxation time merely by restricting the confined channel to \(\operatorname{Spin}(9)\)-invariant densities. A bound on all such densities includes the actual Gibbs tangent \(X\).

This result does not assert that every relevant capture observable couples strongly to that slow direction. It does not bound the capture at \(a=u/n\), the signed Green defect in [Gibbs confined occupation](gibbs-confined-occupation.md), or a nonlinear entropy estimate tailored to the finite-source Gibbs family. It also makes no claim about the smaller algebra of fully \(\operatorname{Spin}(16)\)-invariant densities, because \(C\) is not invariant under that larger group.
