# Schur comparison on a localized eigenstate

## Result

The two-derivative premise in the earlier [Schur-column estimate](schur-column.md) can now be supplied by the equation of a localized state. A sharp energy-scale Hessian bound is unnecessary for this purpose: the coarser, genuine elliptic estimate gives a mass-scale Schur error at a sufficiently large polynomial separation.

The result remains local. It neither puts an eigenvector into the indicated scalar chart nor removes the forcing caused by localization. It does not establish a positive eigenvalue or a global massive-window exclusion.

Use the notation of [channel-coercivity.md](channel-coercivity.md) and [projected-regularity.md](projected-regularity.md). Let $H_\Omega$ be the exact Hamiltonian on a bounded separated scalar chart, with slow Dirichlet boundary and the whole fast fiber. Assume

$$
C=QH_\Omega Q\ge\Delta Q,\qquad
\Delta\ge c\rho,\qquad
\rho(c)\ge\rho,\qquad
\max_{a<b}|c_a-c_b|\le\kappa\rho.
\tag{1}
$$

The common upper scale in the last inequality is needed for the ambient graph estimate, not merely a pointwise bound on $\kappa(c)$. The chart satisfies the separation conditions of the cited coercivity and regularity results. Write $J_0a=\chi a$, $P=J_0J_0^*$, and $Q=1-P$.

Consider an actual forced state

$$
\psi\in D(H_\Omega),\qquad
(H_\Omega-\varepsilon)\psi=f,\qquad a=J_0^*\psi,
\tag{2}
$$

with slow support in the interior of the chart. An interior cutoff equal to one on this support is taken with uniformly bounded gradient. No fast occupation cutoff is imposed. Suppose, uniformly in rank,

$$
\|\psi\|\le1,\qquad
0\le\varepsilon\le\frac b{2N},\qquad
q_\Omega(\psi)\le\frac B N,\qquad
\|f\|\le C_f\kappa N^2\rho.
\tag{3}
$$

For fixed $k\ge1$, put

$$
\kappa\le C_\kappa N^k,\qquad
\rho=N^p,\qquad
\boxed{p>2k+\frac{15}{2}.}
\tag{4}
$$

Then the exact projected amplitude satisfies

$$
\|\nabla_ca\|=O(N^{-1/2}),\qquad
\|\nabla_c^2a\|=O(\kappa N^2\rho),\qquad
\|Q\psi\|^2=O((N\rho)^{-1}),
\tag{5}
$$

and its actual Schur form obeys

$$
\boxed{
s_\varepsilon[a,a]
=\frac12\|\nabla_ca\|^2-\varepsilon\|a\|^2+o(N^{-1}).
}
\tag{6}
$$

The constants may depend on the fixed constants in (1)–(4). The error in (6) is absolute under $\|\psi\|\le1$; a lower bound on $\|\psi\|$ is needed to interpret it as a relative error for a normalized localized component. For $\kappa=O(N)$, one sufficient separation is $\rho=N^{19/2+\delta}$ for fixed $\delta>0$. These coarse exponents are not physical transition scales.

## Regularity supplied by the equation

The form estimate in [projected-regularity.md](projected-regularity.md), followed by the vacuum derivative bound, gives

$$
\|\nabla_ca\|^2
\le C\left[q_\Omega(\psi)+
\frac{L_{N,\kappa}(\rho)+\kappa^2N^2}{\rho^2}\|\psi\|^2\right].
\tag{7}
$$

The explicit $L_{N,\kappa}$ is $O(\kappa^2N^6+\kappa^3N^4+\kappa^2N^4\log(2+\rho))$. The conditions (4) make the second term $o(N^{-1})$. The graph estimate for the actual equation (2) gives, on the specified interior support,

$$
\|\nabla_c^2a\|
\le C\left[
\|f\|+
\left(\varepsilon+\kappa N^2\rho+\frac{N^4}{\rho^2}+1\right)\|\psi\|
\right].
\tag{8}
$$

The harmless $1$ accommodates a fixed interior cutoff. Thus (3)–(4) give the first two estimates in (5). This uses the ambient equation and $\Delta V=16N|X|^2$ in the graph calculation. It does not infer a Hessian bound from the form energy alone. The Hessian in (8) can be much larger than $N^{-1}$.

## Fast norm

The last assertion of (5) follows from the fast-complement gap and the controlled first derivative. It does not require a new global lower bound by the oscillator number operator.

The strengthened full-form estimate in [projected-regularity.md](projected-regularity.md) supplies it directly:

$$
\|Q\psi\|^2\le\frac{32}{3\rho}
\left(q_\Omega(\psi)+\frac{L_{N,\kappa}(\rho)}{\rho^2}\|\psi\|^2\right).
$$

The following independent deduction from the previously established complement gap is also useful when only (1) and the projected first derivative are available.

The exact charge decomposition and finite-level vacuum estimates of [channel-remainder.md](channel-remainder.md) give

$$
\|D J_0a\|
\le C\left(1+\kappa^{1/2}N^3\rho^{-3/2}\right)\|\nabla_ca\|
+C\left(\kappa N^4\rho^{-1}
+\kappa^{1/2}N^4\rho^{-5/2}\right)\|a\|.
\tag{9}
$$

Indeed, $D J_0=J_0D_s+V+\mathcal C J_0$, with $\|V\|\le24\kappa N^4/\rho$. The row of the mixed derivative $\mathcal C$ is bounded by $C\kappa^{1/2}N^3\rho^{-3/2}$ on the vacuum and its first derivatives, while $\|\nabla_c\chi\|\le CN/\rho$. This proves (9).

Since $P$ preserves the form domain,

$$
\begin{aligned}
\Delta\|Q\psi\|^2
&\le q_\Omega(Q\psi)
=\|D\psi-DJ_0a\|^2\\
&\le2q_\Omega(\psi)+2\|DJ_0a\|^2.
\end{aligned}
\tag{10}
$$

The right side is $O(N^{-1})$ under (3)–(4), proving the remaining bound in (5). Hence

$$
\|a\|^2=\|\psi\|^2-O((N\rho)^{-1}).
\tag{11}
$$

This retains the norm of a state already localized into the controlled chart. It is not finite-rank retention of a spectral atom.

## Exact Schur substitution

Let $J=J_0-W$, $R_\varepsilon=(C-\varepsilon)^{-1}$, $\gamma=\Delta-\varepsilon$, and $r_\varepsilon=Q(H_\Omega-\varepsilon)J$. The exact identity is

$$
s_\varepsilon[a,a]
=q_\Omega(Ja)-\varepsilon\|Ja\|^2
-\langle r_\varepsilon a,R_\varepsilon r_\varepsilon a\rangle.
\tag{12}
$$

The explicit residual coefficients in [schur-column.md](schur-column.md), combined with (5), give

$$
\begin{aligned}
\|r_\varepsilon a\|
\le C\bigl[&
\kappa^2N^7\rho^{-1/2}
+\kappa^{3/2}N^{11/2}\rho^{-1}
+\kappa^{5/2}N^{17/2}\rho^{-5/2}\\
&+\kappa^3N^9\rho^{-2}
+\kappa^4N^{12}\rho^{-7/2}
+N^{-1}\kappa N^4\rho^{-3/2}\bigr].
\end{aligned}
\tag{13}
$$

Under (4), all terms are bounded by the first. Therefore

$$
\gamma^{-1}\|r_\varepsilon a\|^2
\le C\kappa^4N^{14}\rho^{-2}
=O(N^{4k+14-2p})=o(N^{-1}).
\tag{14}
$$

The remaining graph-form error is bounded by

$$
w^2\left(\|D_sa\|^2+\varepsilon\|a\|^2\right)
+2\sqrt{1+w^2}\|D_sa\|\,k(a)+k(a)^2,
\tag{15}
$$

where

$$
w\le C\kappa N^4\rho^{-3/2},\qquad
k(a)\le C\kappa N^5\rho^{-3/2}\|D_sa\|
+C\kappa^{5/2}N^8\rho^{-5/2}\|a\|.
$$

Every term in (15) is $o(N^{-1})$ under (4)–(5). Equations (12)–(15) prove (6). The exponent in (4) comes from the true coarse Hessian estimate, rather than the previous additional assumption that the Hessian has the free energy scale.

## Physical forcing

Let $\Psi$ be an exact global eigenvector chosen also as an eigenvector of one self-adjoint supercharge, and let $\psi=\eta\Psi$ have the chart support and regularity above. For a real physical cutoff put

$$
\alpha_\eta^2=\frac12\int|\nabla_X\eta|^2|\Psi|^2.
$$

Then

$$
q_\Omega(\psi)=\varepsilon\|\psi\|^2+\alpha_\eta^2,\qquad
|f(v)|\le\alpha_\eta\left(\|Dv\|+\sqrt\varepsilon\|v\|\right).
\tag{16}
$$

A suitable cutoff must be checked in the ambient metric. A cutoff that varies slowly in slice coordinates need not have a uniformly bounded ambient gradient on the whole fast fiber. The [channel-localization calculation](channel-localization.md) addresses this separate issue.

The exact reduced equation and source bound give

$$
s_\varepsilon[a,a]=f(Z_\varepsilon a),\qquad
Z_\varepsilon=J-R_\varepsilon r_\varepsilon,
$$

$$
|f(Z_\varepsilon a)|
\le\alpha_\eta\left[
\sqrt{1+w^2}\bigl(\|D_sa\|+\sqrt\varepsilon\|a\|\bigr)
+k(a)+\frac{\sqrt\Delta+\sqrt\varepsilon}{\gamma}\|r_\varepsilon a\|
\right].
\tag{17}
$$

The bracket is $O(N^{-1/2})$: its last term is bounded by $C\kappa^2N^7\rho^{-1}=o(N^{-1/2})$. Thus $\alpha_\eta=o(N^{-1/2})$ implies the actual localized-state energy balance

$$
\boxed{
\frac12\|\nabla_ca\|^2
=\varepsilon\|\psi\|^2+o(N^{-1}).
}
\tag{18}
$$

The exact eliminated reconstruction also retains the physical norm even when the $L^2$ source is large. The form-dual estimate (16) and the spectral theorem give

$$
\|\psi-Z_\varepsilon a\|
=\|R_\varepsilon Qf\|
\le\alpha_\eta\frac{\sqrt\Delta+\sqrt\varepsilon}{\gamma}
=O(\alpha_\eta\rho^{-1/2}).
\tag{19}
$$

The $L^2$ hypothesis on $f$ in (3) is used for the coarse Hessian estimate; it is not substituted for the sharper physical source estimate (16).

Free kinetic energy at a positive value is compatible with outgoing waves and localized forced solutions. The later [covariant regularity estimate](covariant-regularity.md) improves the actual Hessian to the energy scale when the entire source is $O(N^{-1})$. The [combined local theorem](local-mass-exclusion.md) then controls the exact dilation defect, boundary functional, and source under an explicit stronger localization condition. Its global use still needs a norm-retaining physical localization and control of the natural-scale core, collision regions, and proper-block channels. The argument uses a Hamiltonian inverse throughout; it does not substitute one into a charge criterion.
