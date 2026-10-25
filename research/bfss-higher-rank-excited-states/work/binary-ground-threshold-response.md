# Binary ground threshold response

Date: 2026-10-25. Batch: 102. The [entry](../ENTRY.md) was reread fully. The actual fifth-order ground-to-complement source has a finite zero-energy susceptibility and a vanishing spectral density at threshold. This gives a regularized full-output solution of its linear channel equation and quantitative bounds on its first time insertion, retaining the positive ground energy shift. It does not produce an unregularized Hilbert-space child inverse or an exact long-time approximation.

The inputs are the [full ground force domain](binary-ground-force-domain.md), the [strict ground compression](binary-ground-cubic-ward.md), the actual [zero resolvent](su2-zero-resolvent.md) and [ground-reduced resolvent square](su2-zero-core-resolvent-square.md). No preceding coefficient, decay theorem or resolvent calculation is repeated.

## Actual source

Put

\[
H=H_2\ge0,\quad G=\mathbf1_{\{0\}}(H),\quad P=1-G,
\quad \rho=\langle B\rangle,
\quad \mathcal M=\frac14\bigl(|\nabla U|^2+\nabla U\cdot\nabla V_F\bigr).
\tag{GTR1}
\]

All operators retain the complete physical child space and any finite center Clifford spectator. Define the finite-rank source and its ground compression by

\[
S=P\mathcal M G,\qquad A_0=G\mathcal M G.
\tag{GTR2}
\]

The source is not projected onto a selected continuous angular channel. In particular, its entire positive point component remains. The established positive point-energy gap separates that component from the small threshold interval used below.

The full-output ground domain gives

\[
\rho^s S\in\mathcal B(\operatorname{Ran}G,L^2),
\qquad 0\le s<\frac32.
\tag{GTR3}
\]

Indeed \(\rho^s\mathcal M G\) has this placement, and the subtracted vector \(G\mathcal M G\) has the stronger spatial ground moments. The finite-dimensional ground space makes each bound uniform over its unit sphere. Independently,

\[
A_0\ge\delta_0G,\qquad
\delta_0=\frac{659}{8}-19\sqrt{13}>0.
\tag{GTR4}
\]

The diagonal term in (GTR4) will therefore be retained as a positive frequency in the time calculation. Omitting that frequency would change the long-time estimate.

## Lighter-source modulus

Write \(R_P(z)=(H-z)^{-1}P\). The accepted first reduced resolvent is uniformly bounded and norm continuous at zero from \(L^2_a\) to \(L^2_{-a}\) for every \(a>1\). The same statement holds with only the ground removed: the positive point part has a genuine spectral gap and is uniformly analytic as an unweighted operator near zero. Denote the common zero limit by \(R_P(0)\).

For \(b=2-\delta\), \(0<\delta<1/2\), the accepted squared-resolvent estimate gives the stronger modulus

\[
\|R_P(z)-R_P(0)\|_{L^2_b\to L^2_{-b}}
\le C_b|z|^{b-1}.
\tag{GTR5}
\]

Fix \(1<a<s<b<2\), with \(b>3/2\), and let \(\theta=(s-a)/(b-a)\). Interpolation of the two weighted Hilbert-space bounds gives

\[
\|R_P(z)-R_P(0)\|_{L^2_s\to L^2_{-s}}
\le C_{a,b,s}|z|^{\theta(b-1)}.
\tag{GTR6}
\]

For completeness, apply the three-lines argument to the scalar pairings of
\(\rho^{-a-w(b-a)}[R_P(z)-R_P(0)]\rho^{-a-w(b-a)}\), \(0\le\Re w\le1\). The imaginary powers of \(\rho\) are unitary. The first boundary has a uniform bound, the second has (GTR5), and evaluation at \(w=\theta\) gives (GTR6). Bounded spatial truncations justify the analytic pairings before the weighted limits are taken.

As \(a\downarrow1\), its exponent tends to \(s-1\). Hence, for every

\[
0<\nu<s-1,\qquad 1<s<\frac32,
\tag{GTR7}
\]

there is a sufficiently small common disk such that the norm in (GTR6) is at most \(C_{s,\nu}|z|^\nu\). This includes each selected positive boundary and the negative real axis, the latter by the ordinary resolvent limit from nonreal parameters. The two zero limits coincide and are self-adjoint in the weighted dual pairing.

Combining (GTR3) with (GTR6) proves the actual finite-dimensional estimate

\[
\boxed{
\|S^*R_P(z)S-S^*R_P(0)S\|
\le C_\nu |z|^\nu,
\qquad 0<\nu<\frac12.
}
\tag{GTR8}
\]

The constant and energy disk depend on the strict exponent. No endpoint \(\nu=1/2\) is asserted.

## Spectral density and susceptibility

Let \(\boldsymbol\mu(J)=S^*\mathbf1_J(H)S\) be the positive matrix-valued spectral measure on \(\operatorname{Ran}G\). Choose \(d>0\) inside the common zero disk and below the positive point gap. The scalar spectral theorem, applied to every ground vector and then polarized, gives on \((0,d)\)

\[
d\boldsymbol\mu(E)=\Gamma(E)\,dE,
\qquad
\Gamma(E)=\frac1\pi\operatorname{Im}S^*R_P(E+i0)S,
\qquad
0\le\Gamma(E)\le C_\nu E^\nu G.
\tag{GTR9}
\]

One can also obtain absolute continuity directly from the bounded Poisson transforms on each compact positive interval. Their interval integral bounds exclude a singular measure; the selected norm limits identify the displayed density. Equation (GTR8) and the self-adjoint zero limit then give the last inequality. Thus no separate radiation completeness hypothesis is being inserted here.

In particular,

\[
\|\mathbf1_{(0,\epsilon)}(H)S\|^2
\le C_\nu\epsilon^{1+\nu},
\qquad 0<\epsilon<d.
\tag{GTR10}
\]

The entire spectral measure above \(d\), including all positive point atoms, is finite because \(S\) is bounded into \(L^2\). Equations (GTR9)--(GTR10) therefore imply

\[
\boxed{
H^{-a}S\in\mathcal B(\operatorname{Ran}G,L^2)
\quad\text{for every }0\le a<\frac34.
}
\tag{GTR11}
\]

Here the inverse power is defined only on \(P\mathcal H\), and the assertion means its actual spectral domain: the integral of \(E^{-2a}\,d\boldsymbol\mu(E)\) is finite. Given \(a<3/4\), choose \(\nu<1/2\) with \(2a<1+\nu\). No claim follows at \(a=3/4\), or at \(a=1\).

In particular, the susceptibility

\[
\boxed{
\mathcal A=S^*R_P(0)S=(H^{-1/2}S)^*(H^{-1/2}S)\ge0
}
\tag{GTR12}
\]

is a finite matrix. To identify the weighted zero expression with this spectral form, take \(z=-\kappa\), \(\kappa\downarrow0\). Positivity and monotone convergence identify the limit of \(S^*(H+\kappa)^{-1}S\); (GTR8) identifies the same norm limit. This is a finite form susceptibility, not a bounded \(H^{-1}\) on the child complement.

If the ground space is nonzero, this total susceptibility is nonzero. Here is an algebraic reason that does not require ground-state uniqueness. The multiplication operator \(\mathcal M\) has no \(L^2\) eigenvector at any real scalar \(a\). Its finite Clifford determinant \(\det(\mathcal M(B)-aI)\) is a real polynomial in \(B\) and is not identically zero: choose a noncommuting tuple \(B_0\) with \(F(B_0)\ne0\) and scale it by \(t\). The scalar part of \(\mathcal M(tB_0)\) grows as \(t^6|F(B_0)|^2/4\), while its entire Clifford part grows only as \(t^3\), so the matrix is invertible for sufficiently large \(t\). Its zero set therefore has Lebesgue measure zero, forcing any proposed multiplication eigenvector to vanish.

If \(S=0\), then the nonzero finite-dimensional ground space would be invariant under \(\mathcal M\). The self-adjoint matrix \(A_0\) would have an eigenvector there, contradicting the preceding fact. Thus \(S\ne0\); injectivity of \(H^{-1/2}\) on its domain in \(P\mathcal H\) gives

\[
\mathcal A\ne0,\qquad \operatorname{Tr}_{G}\mathcal A>0
\quad\text{if }G\ne0.
\tag{GTR12a}
\]

This is a statement about the total spectral susceptibility. It does not imply a positive lower bound for every ground vector, a nonzero low-energy continuous density, or a decay rate: the source has not been separated from its positive point components in (GTR12a).

## Regularized linear response

Define

\[
X_\kappa=(H+\kappa)^{-1}S,
\qquad 0<\kappa<d/2.
\tag{GTR13}
\]

It is a bounded finite-rank map into \(D(H)\), with \(GX_\kappa=0\), and obeys the exact full-output equation

\[
HX_\kappa=S-\kappa X_\kappa.
\tag{GTR14}
\]

The density bound gives, for each \(0<\nu<1/2\),

\[
\boxed{
\begin{aligned}
\|X_\kappa\|&\le C_\nu\kappa^{-(1-\nu)/2},\\
\|HX_\kappa-S\|&\le C_\nu\kappa^{(1+\nu)/2},\\
\|S^*X_\kappa-\mathcal A\|&\le C_\nu\kappa^\nu,\\
X_\kappa^*HX_\kappa&\longrightarrow\mathcal A.
\end{aligned}
}
\tag{GTR15}
\]

For the first line, integrate \(E^\nu/(E+\kappa)^2\) below \(d\) and use the fixed gap above it. The second is (GTR14). The third follows either from (GTR8) or by integrating \(\kappa E^{\nu-1}/(E+\kappa)\). For the last line use
\(X_\kappa^*HX_\kappa=S^*X_\kappa-\kappa X_\kappa^*X_\kappa\), whose final term is \(O(\kappa^\nu)\).

With \(S\) viewed as a bounded operator on the full space having right support \(G\), the skew-adjoint finite-rank operator \(K_\kappa=X_\kappa-X_\kappa^*\) satisfies

\[
[K_\kappa,H]=-(S+S^*)+\kappa(X_\kappa+X_\kappa^*).
\tag{GTR16}
\]

This equality first holds on \(D(H)\) and extends to a bounded operator. The finite-rank unitary \(e^{\lambda K_\kappa}\) is consequently legitimate for this linear homological equation. At \(\kappa=\lambda\), its generator has norm \(O(\lambda^{(1+\nu)/2})\), and the uncancelled linear source has norm \(O(\lambda^{(3+\nu)/2})\).

This is not a normal-form theorem for \(H+\lambda\mathcal M\). Such a theorem would also need the action of \(\mathcal M\) on \(X_\kappa\) and control of all nonlinear commutators. Neither (GTR11) nor the weighted zero inverse provides that domain. In particular, the finite susceptibility cannot be substituted for an \(L^2\) limit of \(X_\kappa\).

## First shifted time insertion

Freeze the outer separation and put \(\lambda=m^{-5}>0\). The block reference for the ground term keeps \(\lambda A_0\), while the complement reference is the complete \(H|_{P\mathcal H}\). Its first off-diagonal insertion is the well-defined finite-source operator

\[
\mathcal B_\lambda(T)
=\lambda\int_0^T e^{-iH(T-t)}S e^{-i\lambda A_0t}\,dt,
\qquad T\ge0.
\tag{GTR17}
\]

Diagonalize only the finite matrix \(A_0=\sum_j a_jE_j\), where \(a_j\ge\delta_0\). This does not decompose the child output. On each right component the spectral multiplier has absolute value at most

\[
\min\left\{T,\frac2{|E-\lambda a_j|}\right\}.
\tag{GTR18}
\]

Take \(\lambda\|A_0\|<d/2\). The part \(E\ge d\) is bounded uniformly by the gap. On \(0<E<d\), (GTR9) and \(E^\nu\le(\lambda a_j)^\nu+|E-\lambda a_j|^\nu\) give

\[
\int_0^d\min\{T^2,4/|E-\lambda a_j|^2\}E^\nu\,dE
\le C_\nu\left(T\lambda^\nu+T^{1-\nu}\right).
\tag{GTR19}
\]

The two integrals follow by splitting at \(|E-\lambda a_j|=1/T\), or by rescaling that variable. Summing the finite right components proves

\[
\boxed{
\|\mathcal B_\lambda(T)\|
\le C_\nu\lambda\left(
T^{1/2}\lambda^{\nu/2}+T^{(1-\nu)/2}+1
\right),
\qquad 0<\nu<\frac12.
}
\tag{GTR20}
\]

At the natural phase time \(T=\lambda^{-1}\), this is \(O(\lambda^{(1+\nu)/2})\). More generally, for \(m=R\) and any fixed \(k<25/2\), choosing a strict \(\nu<1/2\) sufficiently close to \(1/2\) makes

\[
\sup_{0\le T\le R^k}\|\mathcal B_{R^{-5}}(T)\|\longrightarrow0.
\tag{GTR21}
\]

Indeed the leading condition is \(k<10+5\nu\); it also implies \(k<10/(1-\nu)\), which controls the second term. This is a bound on exactly one insertion. The diagonal complement term \(\lambda P\mathcal M P\), repeated transitions, the physical fast reconstruction, outer dispersion and a varying separation are not included in (GTR17).

If one artificially omits the positive phase \(\lambda A_0\), only the second term in (GTR20) is needed, and it would permit powers approaching twenty. That estimate belongs to a different reference evolution. The actual positive shift places the first source at positive continuum energies \(\lambda a_j\); retaining it gives (GTR20). The density bound is only an upper bound, so it proves neither a nonzero decay rate nor the disappearance or existence of an exact positive eigenstate.

## Scope

The finite susceptibility, fractional inverse domains, regularized linear response and first shifted insertion are for the actual source \((1-G)\mathcal M G\). They exploit the new ground domain and existing complete physical threshold resolvent. They do not assume an isolated child ground eigenvalue, suppress the continuous child output, or replace the physical graph by a finite-dimensional ground Hamiltonian.

The unresolved application is quantitative control of the next operator on the regularized response and of the complete propagated physical graph. A first-insertion bound over polynomial times does not establish preservation of a prepared window, an exponentially long return, or any higher-rank point-spectrum conclusion. These new deductions await independent review.
