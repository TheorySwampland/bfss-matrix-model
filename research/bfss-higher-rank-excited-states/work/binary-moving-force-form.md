# Binary moving force form

Date: 2026-10-25. Batch: 104. The [entry](../ENTRY.md) was reread fully, together with the current next step. A positive twice continuously differentiable coupling defines the actual nonautonomous force-form evolution on every finite time interval. Its form energy has an exact work identity, including on ground input without an assumed multiplier operator domain for the evolved vector. For a coupling decreasing to zero along an outgoing linear trajectory, this gives a finite force-work budget and explicit first-graph bounds. Those spatial bounds grow with the outgoing radius.

The actual inputs are the [frozen force form and confinement estimate](binary-frozen-force-spectrum.md), the [ground multiplier domain](binary-ground-force-domain.md), and the physical charge form. No frozen spectral calculation or coupled leakage estimate is repeated. All statements retain the complete physical child space and any finite center Clifford spectator.

## Common form domain

Write

\[
H=H_2\ge0,\qquad F=\nabla U,\qquad
\mathcal M=\tfrac14(|F|^2+F\cdot\nabla V_F),
\qquad N=\mathcal M+c,
\quad c=\frac{67}{3}.
\tag{MFF1}
\]

The established actual Clifford bound gives

\[
I+\tfrac18|F|^2\le N\le C(1+|F|^2).
\tag{MFF2}
\]

In particular \(D(N^{1/2})=D(|F|)\). On the common dense form domain

\[
\mathcal V=D(H^{1/2})\cap D(|F|),\qquad
\|u\|_{\mathcal V}^2=q_H[u]+q_N[u],
\tag{MFF3}
\]

define

\[
a_t=q_H+\lambda(t)q_N,\qquad
k_t=a_t-c\lambda(t)\|\cdot\|^2.
\tag{MFF4}
\]

Their self-adjoint form operators are denoted by \(A(t)=H+\lambda(t)N\) and \(K(t)=H+\lambda(t)\mathcal M\), respectively. These symbols denote form sums. They do not assert equality of their operator domains with an intersection of the separate operator domains.

Assume \(\lambda\in C^2(I)\), \(\lambda(t)>0\), on a time interval \(I\). Every compact subinterval \(J\subset I\) has constants \(0<\lambda_J^-\le\lambda(t)\le\lambda_J^+<\infty\). Thus

\[
\min\{1,\lambda_J^-\}\|u\|_{\mathcal V}^2
\le a_t[u]
\le\max\{1,\lambda_J^+\}\|u\|_{\mathcal V}^2,
\tag{MFF5}
\]

and \(a'_t=\lambda'(t)q_N\), \(a''_t=\lambda''(t)q_N\) are bounded forms on \(\mathcal V\), continuously in \(t\). These are the constant-form hypotheses of Kisyński's theorem. The precise form-invariance and higher-domain clauses used here are [Balmaseda--Lonigro--Pérez-Pardo, Theorem 3.10(i)--(v)](https://arxiv.org/pdf/2112.11063#page=13), stating [Kisyński's original Theorem 8.1](https://doi.org/10.4064/sm-23-3-285-328).

It follows that there is a unique strongly continuous unitary propagator \(U_A(t,s)\), preserving \(\mathcal V\) and strongly continuous on \(\mathcal V\). For initial data there, it solves the equation in \(\mathcal V^*\). The physical propagator is

\[
\boxed{
U_K(t,s)=\exp\!\left(ic\int_s^t\lambda(r)\,dr\right)U_A(t,s).
}
\tag{MFF6}
\]

Uniqueness makes the finite-interval constructions agree on overlaps. They therefore give a propagator for all finite \(s,t\in I\), including when \(I=[0,\infty)\) and \(\lambda(t)\downarrow0\) only as \(t\to\infty\). A positive global lower bound on \(\lambda\) is unnecessary. No extension through a finite time at which \(\lambda=0\), or limiting propagator at infinity, is asserted.

## Form energy identity

Let \(\psi(t)=U_K(t,s)\psi_s\) with \(\psi_s\in\mathcal V\), and put

\[
E(t)=a_t[\psi(t)],\qquad
h(t)^2=q_H[\psi(t)],\qquad n(t)=q_N[\psi(t)].
\tag{MFF7}
\]

Then \(E\) is continuously differentiable on every finite interval and

\[
\boxed{
E(t)-E(s)=\int_s^t\lambda'(r)n(r)\,dr,
\qquad E'(t)=\lambda'(t)n(t).
}
\tag{MFF8}
\]

Here is the domain justification. First remove the scalar phase in (MFF6). For initial data in \(D(A(s)^{3/2})\), the higher-domain clause of the cited theorem gives \(u(t)\in D(A(t)^{3/2})\) and \(u\in C^1(J;\mathcal V)\). Differentiating the form is now legitimate, and its state derivative is

\[
2\operatorname{Re}a_t[u,-iA(t)u]
=2\operatorname{Re}\bigl(-i\|A(t)u\|^2\bigr)=0.
\tag{MFF9}
\]

For arbitrary \(\psi_s\in\mathcal V\), take spectral truncations for \(A(s)\) converging to \(\psi_s\) in \(\mathcal V\). They lie in \(D(A(s)^{3/2})\). Strong continuity of \(U_A(t,s)\) on \(\mathcal V\), and uniform boundedness on a compact time interval, give uniform convergence of the evolved truncations in \(\mathcal V\). Both the endpoint energies and \(q_N\) in the integral consequently converge. This proves (MFF8), and continuity of \(\lambda'n\) proves its differentiated version. The scalar phase does not change any form value.

The actual ground space lies in \(\mathcal V\), so this proof applies directly to ground input. It does not require \(\mathcal M\psi(t)\in L^2\). Likewise, the unshifted energy obeys

\[
\frac{d}{dt}k_t[\psi(t)]
=\lambda'(t)\bigl(n(t)-c\|\psi_s\|^2\bigr).
\tag{MFF10}
\]

## Variation and scaled time

For \(s\le t\), define the one-sided logarithmic variations

\[
V_\pm(s,t)=\int_s^t\left(\pm\frac{\lambda'(r)}{\lambda(r)}\right)_+dr,
\qquad e(t)=\frac{E(t)}{\lambda(t)}
=\lambda(t)^{-1}h(t)^2+n(t).
\tag{MFF11}
\]

Since \(0\le n\le E/\lambda\), (MFF8) gives

\[
\boxed{
E(t)\le E(s)e^{V_+(s,t)},\qquad
e'(t)=-\frac{\lambda'(t)}{\lambda(t)^2}h(t)^2,
\qquad e(t)\le e(s)e^{V_-(s,t)}.
}
\tag{MFF12}
\]

In particular, decreasing coupling makes \(E\) decrease and \(e\) increase. Conservation of the scaled frozen energy is therefore not a valid substitution in the moving problem.

The change of time \(\tau(t)=\int_s^t\lambda(r)dr\) is invertible on each finite interval. After the scalar phase is removed, its equation is generated by the form

\[
B(\tau)=\lambda(t(\tau))^{-1}H+N,
\qquad
\frac{de}{d\tau}
=-\frac{\lambda'(t)}{\lambda(t)^3}h(t)^2.
\tag{MFF13}
\]

The total variation of \(\log\lambda\) is unchanged by this reparametrization. These identities keep its sign; replacing them by an absolute-variation bound is possible but weaker.

## Outgoing force work and first graph

Take a normalized ground input \(g_0\), and set

\[
m(t)=m_0+vt,\qquad m_0\ge1,\quad v>0,
\qquad \lambda(t)=m(t)^{-5},\qquad
a_g=q_N[g_0].
\tag{MFF14}
\]

The finite ground space makes \(a_g\) uniformly bounded over its unit sphere. Since \(E(0)=a_gm_0^{-5}\), (MFF8) proves

\[
\boxed{
0\le E(t)\le a_gm_0^{-5},\qquad
e(t)\le a_g\left(\frac{m(t)}{m_0}\right)^5.
}
\tag{MFF15}
\]

The decreasing energy has a finite limit \(E_\infty\ge0\). Its exact work budget is

\[
\boxed{
5v\int_0^\infty m(t)^{-6}q_N[\psi(t)]\,dt
=a_gm_0^{-5}-E_\infty
\le a_gm_0^{-5}.
}
\tag{MFF16}
\]

In particular,

\[
\|H^{1/2}\psi(t)\|\le\sqrt{a_g}\,m_0^{-5/2},\qquad
\|F\psi(t)\|\le\sqrt{8a_g}\left(\frac{m(t)}{m_0}\right)^{5/2},
\]

\[
\int_0^\infty m(t)^{-6}\|F\psi(t)\|^2dt
\le\frac{8a_g}{5v}m_0^{-5}.
\tag{MFF17}
\]

The charge bound here is the direct energy consequence. A sharper charge bound from the separate coupled ground/complement argument may be inserted without changing this domain proof.

The actual confinement estimate at parameter one controls \(\|\rho u\|^2\) by \(q_{H+N}[u]+C\|u\|^2\), where \(\rho=\langle B\rangle\). Since \(\lambda\le1\), \(H+N\le H/\lambda+N\) as forms. Moreover, \(\|V_F(B)\|\le C\rho\). Scalar localization followed by the ordinary form identity \(T+U=H-V_F\) therefore gives, on the exact solution,

\[
\boxed{
\begin{aligned}
\|\rho\psi(t)\|&\le C\sqrt{e(t)},\\
\|\nabla\psi(t)\|+\|\sqrt U\,\psi(t)\|
&\le C\bigl(h(t)+e(t)^{1/4}\bigr).
\end{aligned}
}
\tag{MFF18}
\]

Here normalization and \(N\ge I\) imply \(e(t)\ge1\). Combining with (MFF15) yields explicit outgoing bounds proportional to \((m/m_0)^{5/2}\) for the first spatial norm and to \(m_0^{-5/2}+(m/m_0)^{5/4}\) for the ordinary kinetic/potential norm. These are uniform estimates with their displayed time factors, not uniform localization for all outgoing times.

For later use, any separately proved leakage norm \(\ell(t)=\|P\psi(t)\|\), \(P=1-G\), combines with the same form bounds as follows:

\[
\begin{aligned}
\|\rho^sP\psi(t)\|
&\le C_s e(t)^{s/2}\ell(t)^{1-s},&&0\le s<1,\\
\|\nabla P\psi(t)\|+\|\sqrt U\,P\psi(t)\|
&\le C\bigl(h(t)+e(t)^{1/4}\ell(t)^{1/2}\bigr).
\end{aligned}
\tag{MFF19}
\]

The first line is interpolation with the first spatial norm; the second uses \(q_H[P\psi]=q_H[\psi]\) and the actual linear Yukawa bound. No leakage estimate is proved or presumed in (MFF19).

The accumulated phase time is finite:

\[
\tau(t)=\frac{m_0^{-4}-m(t)^{-4}}{4v},\qquad
\tau_\infty=\frac{m_0^{-4}}{4v}.
\tag{MFF20}
\]

Nevertheless \(V_-(0,t)=5\log(m(t)/m_0)\to\infty\), and the scaled generator in (MFF13) is singular at that finite phase-time endpoint. The finite value of \(\tau_\infty\) does not itself extend the form bounds through the endpoint.

## Cutoff Duhamel identity

Let \(L(t)>1\) be continuously differentiable on a finite time interval and let \(\chi_{L(t)}(B)=\chi(\rho/L(t))\), with a smooth scalar cutoff equal to one below one and zero above two. It preserves the physical space and \(\mathcal V\). Put \(\eta(t)=\chi_{L(t)}\psi(t)\). Because all potential terms commute with the scalar cutoff, its exact residual, as an identity in \(\mathcal V^*\), is the Hilbert-space vector

\[
\begin{split}
r_L(t)&=(i\partial_t-K(t))\eta(t)\\
&=i\dot\chi_{L(t)}\psi(t)
+\nabla\chi_{L(t)}\cdot\nabla\psi(t)
+\tfrac12(\Delta\chi_{L(t)})\psi(t),
\end{split}
\tag{MFF21}
\]

where \(K(t)=H+\lambda(t)\mathcal M\) is the Hamiltonian in (MFF4). Equation (MFF18) makes \(r_L\) integrable in \(L^2\) on every finite interval. Consequently

\[
\boxed{
\eta(t)=U_K(t,s)\eta(s)
-i\int_s^tU_K(t,r)r_L(r)\,dr
}
\tag{MFF22}
\]

holds in \(L^2\). To justify it at form regularity, pair the weak equation with a backward propagated form vector. The \(\mathcal V,\mathcal V^*\) product rule and symmetry cancel both form-generator terms; density and the Hilbert-space integrability of \(r_L\) give (MFF22). No separate vector \(\mathcal M\psi(t)\) is used.

With \(\mathcal A_L=\{L(t)\le\rho\le2L(t)\}\), the actual source bound is

\[
\begin{split}
\|r_L(t)\|\le C\bigl(&|\dot L|L^{-1}\|\mathbf1_{\mathcal A_L}\psi\|
+L^{-1}\|\mathbf1_{\mathcal A_L}\nabla\psi\|\\
&+L^{-2}\|\mathbf1_{\mathcal A_L}\psi\|\bigr)\\
\le C\bigl(&|\dot L|L^{-2}\sqrt e
+L^{-1}(h+e^{1/4})+L^{-3}\sqrt e\bigr).
\end{split}
\tag{MFF23}
\]

For cutoffs \(L(t)=Rk(t)\) with fixed positive \(C^1\) profile \(k\), these sources tend to zero in \(L^1_tL^2\) as \(R\to\infty\) on each fixed finite interval. This supplies cutoff removal for the form energy and Duhamel manipulations. It does not assert an integrable source over all outgoing times for a prescribed sublinear physical radius \(L(t)=m(t)^\alpha\), \(\alpha<1\); the displayed outgoing energy bounds alone do not give that conclusion.

## Scope

The result makes the smooth time-dependent force family and its energy/work identities well defined on actual ground input and subsequent full child output. It provides finite-interval first-graph control and legitimate scalar cutoff Duhamel formulas. Twice continuous differentiability is a sufficient condition used throughout; no endpoint assertion for merely absolutely continuous coefficients is needed here.

The repeated-transition leakage estimate is separate. Even when that estimate is uniform for an outgoing trajectory, (MFF18)--(MFF19) retain their spatial growth factors. The higher weighted derivatives and cone estimates needed to propagate the physical fast reconstruction are not consequences of this form theorem. No parent propagator or higher-rank point-spectrum conclusion follows. These new deductions await independent review.
