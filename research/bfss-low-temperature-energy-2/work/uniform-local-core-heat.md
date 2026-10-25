# Uniform local core heat

Every fixed operator-width tube has an ordinary nonlinear BFSS heat bound of order \(\exp(Cn^2)\), uniformly in its center and in an arbitrary fixed curvature shift. The center need not solve a shifted commutator equation and its curvature need not have small rank. The proof scales the complete affine supercharge square and bounds the soft oscillator coordinates in one Euclidean ball.

Consequently an equivariant heat assembly may use arbitrary tube centers. Curvature rank, exact-fiber structure, and spectral gaps are needed only when they improve the number of centers in a geometric cover.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The exact complete-supercharge comparison is from [nonlinear shifted core tube](nonlinear-shifted-core-tube.md). The proof below replaces its refined frequency count by a uniform bound over the soft dimension. The orbit transfer uses [shifted fiber neighborhood heat](shifted-fiber-neighborhood-heat.md). These new deductions have not undergone independent review.

## Arbitrary local center

Let \(2\le n\le N\le\Lambda n\), with \(\Lambda\) fixed. Take any traceless Hermitian tuple \(B\in\mathfrak{su}(n)^9\) and any constant Hermitian two-form \(K\). Define

\[
\begin{aligned}
K^0_{IJ}&=K_{IJ}-\frac{\operatorname{Tr}K_{IJ}}nI,
&c_K&=\frac N{2n}\sum_{I<J}(\operatorname{Tr}K_{IJ})^2,\\
E_{0,IJ}&=[B_I,B_J]_R+K^0_{IJ},
&(\mathcal L_BY)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R.
\end{aligned}
\tag{1}
\]

Here \([X,Y]_R=-i[X,Y]\), and two-form norms sum over \(I<J\). On an arbitrary open set
\(\Omega\subset\{Y:\max_I\|Y_I\|_{\rm op}<L\}\), retain the actual translated nonlinear operator

\[
H_{B,K}^{\Omega,D}
=-\frac1{2N}\Delta_\Omega^D
+\frac N2\sum_{I<J}
\|[B_I+Y_I,B_J+Y_J]_R+K_{IJ}\|_{\rm HS}^2
+F_n(B+Y).
\tag{2}
\]

Its fermion space is the complete \(\mathscr F_n\), of dimension \(2^{8(n^2-1)}\). No Gauss constraint or coordinate elimination is used in the local theorem.

For every \(b>0\),

\[
\boxed{
\log\operatorname{Tr}e^{-bH_{B,K}^{\Omega,D}}
\le
C(n^2-1)+72bNnL^4+\frac{9NnL^2}{\mathrm e\,b}
-bc_K-\frac{bN}{4}\|E_\perp\|^2,
}
\tag{3}
\]

where \(E_\perp\) is the component of \(E_0\) orthogonal to
\(\operatorname{ran}\mathcal L_B\). The constant \(C\) is universal. In particular, for fixed \(L,b\) and \(N\le\Lambda n\), the upper bound apart from the displayed nonpositive terms is \(C_{\Lambda,b,L}n^2\), independently of \(B,K\).

## Complete affine comparison

Retain the affine charge with multiplier \(E_0+\mathcal L_BY\), and the quadratic charge with multiplier \([Y,Y]_R\). Their exact spin-averaged squares give

\[
\begin{aligned}
H_{B,K}^{\Omega,D}-c_K
&=\frac1{16}\sum_\alpha
(Q_\alpha^{\rm aff}+S_{2,\alpha})^2,\\
H_{\rm aff}^{\Omega,D}
&=\frac1{16}\sum_\alpha(Q_\alpha^{\rm aff})^2
=-\frac1{2N}\Delta_\Omega^D
+\frac N2\|E_0+\mathcal L_BY\|^2+F_n(B)\succeq0,\\
\frac1{16}\sum_\alpha S_{2,\alpha}^2
&=V_4(Y)I,
\qquad
V_4(Y)=\frac N2\sum_{I<J}\|[Y_I,Y_J]_R\|_{\rm HS}^2.
\end{aligned}
\tag{4}
\]

Every square is a quadratic form on a compact smooth core and then on its Dirichlet closure. The derivative of the constant affine residual is zero; the linearized term supplies precisely \(F_n(B)\), while the complete square retains \(F_n(B+Y)\).

On the stated tube, \(V_4(Y)\le72NnL^4\). Apply the two-term Hilbert-space square inequality with loss parameter \(1/2\), to the complete sixteen-charge column. This gives

\[
\boxed{
H_{B,K}^{\Omega,D}
\succeq\frac12H_{\rm aff}^{\Omega,D}
+c_K-72NnL^4.
}
\tag{5}
\]

Both bosonic and fermionic affine terms have the same coefficient \(1/2\). A separate large negative Yukawa floor is not introduced.

## Translation and vacuum floor

Write \(E_0=E_\parallel+E_\perp\), with
\(E_\parallel\in\operatorname{ran}\mathcal L_B\), and choose \(Y_0\) such that
\(\mathcal L_BY_0=-E_\parallel\). Translation \(Z=Y-Y_0\) turns the affine operator into

\[
H_{\rm lin,B}(Z)+\frac N2\|E_\perp\|^2,
\qquad
H_{\rm lin,B}
=-\frac1{2N}\Delta_Z
+\frac N2\|\mathcal L_BZ\|^2+F_n(B).
\tag{6}
\]

For every \(B\), \(H_{\rm lin,B}\) is itself the average of the homogeneous linearized supercharge squares, so it is nonnegative on the full ordinary space. This statement needs neither a zero equation nor a curvature-rank hypothesis.

Let \(\omega_1,\ldots,\omega_m\ge0\), \(m=9(n^2-1)\), be the bosonic frequencies, including zero modes. They are the singular values of \(\mathcal L_B\). Let

\[
E_{\rm B}=\frac12\sum_{j=1}^m\omega_j,
\qquad
E_{\rm F}=\min\operatorname{spec}F_n(B).
\]

The bosonic and fermionic parts of (6) commute, and their joint spectral infimum is approached by oscillator ground states and broad packets in free directions. Hence

\[
\boxed{
E_{\rm B}+E_{\rm F}\ge0,
\qquad
\operatorname{Tr}_{\mathscr F_n}e^{-\tau F_n(B)}
\le2^{8(n^2-1)}e^{-\tau E_{\rm F}}.
}
\tag{7}
\]

This retains the complete vacuum cancellation without comparing individual bosonic and fermionic frequencies.

## Uniform translated-ball trace

The original tube lies in the fluctuation Hilbert–Schmidt ball of radius
\(\ell=3\sqrt n\,L\). After translation in (6), its center may be arbitrarily far from zero, but its radius is still \(\ell\). Diagonalize the bosonic quadratic form orthogonally.

At inverse temperature \(\tau>0\), call a mode soft when
\(\tau\omega_j\le1\), and let \(k\) be the number of soft modes. Thus \(0\le k\le m\). Enlarge the translated ball to the product of its projected soft ball of radius \(\ell\) and the unrestricted hard-coordinate space. This is a Dirichlet form-domain enlargement.

For a soft mode, the full-line Mehler diagonal satisfies
\[
e^{\tau\omega/2}K_{\tau,\omega}(z,z)
\le C\sqrt{N/\tau},
\]
uniformly in \(z\), including \(\omega=0\). The Dirichlet soft-ball kernel is no larger than the full-space scalar kernel. Its ground-removed heat factor therefore has logarithm at most

\[
Ck+\Phi_{\mathcal A}(k),
\qquad
\mathcal A=\frac{N\ell^2}{\tau},
\qquad
\Phi_{\mathcal A}(k)=\frac k2\log_+\frac{\mathcal A}{k},
\quad
\Phi_{\mathcal A}(0)=0.
\tag{8}
\]

The volume of one \(k\)-dimensional ball supplies the denominator \(k\). This estimate is uniform in the translated center. For every hard mode, the ground-removed full oscillator trace is at most \((1-e^{-1})^{-1}\).

The elementary maximization

\[
\boxed{
\sup_{k\ge0}\Phi_{\mathcal A}(k)=\frac{\mathcal A}{2\mathrm e}
}
\tag{9}
\]

now removes any need to estimate the soft dimension more precisely. Combining the soft and hard bounds with (7) yields, for every center \(z_0\),

\[
\boxed{
\log\operatorname{Tr}
e^{-\tau H_{\rm lin,B}^{B_\ell(z_0),D}}
\le C(n^2-1)+\frac{N\ell^2}{2\mathrm e\,\tau}.
}
\tag{10}
\]

All zero-frequency coordinates and all original fermions have been counted.

Apply min–max to (5), put \(\tau=b/2\), translate as in (6), and use (10). Since \(\ell^2=9nL^2\), this proves (3). Every domain enlargement and scalar replacement occurs after the complete quadratic-form comparison.

## Original unshifted center

For the original operator \(K=0\), the affine residual is not zero in general. It is exactly

\[
E_0=[B,B]_R=\frac12\mathcal L_BB.
\tag{11}
\]

Thus \(E_\perp=0\), and one may take \(Y_0=-B/2\). The original affine operator becomes the homogeneous oscillator after \(Z=Y+B/2\). Its domain becomes a translated ball; (10) has no dependence on that translation. No scalar constant from an artificial shifted source is added to the original Hamiltonian.

It follows that every original BFSS tube of fixed operator width \(L\), about any traceless Hermitian center \(B\), has ordinary full-fermion heat at most \(e^{C_{\Lambda,b,L}n^2}\). The actual curvature of \(B\) was retained inside the affine square throughout.

## Arbitrary-center orbit transfer

Let \(G\subset SU(n)\) be any compact subgroup fixing a constant source \(K\). Let an invariant target have a finite orbit cover

\[
\mathcal T\subset
\bigcup_{j=1}^J
G\{X:\max_I\|X_I-B_{j,I}\|_{\rm op}\le a\}.
\tag{12}
\]

The centers \(B_j\) are arbitrary. For an invariant open Dirichlet
\(\Omega\subset\mathcal T\), any unitary auxiliary \(G\)-module \(\mathscr V\), and any invariant positive auxiliary \(A\) with finite thermal trace, the ambient orbit-partition argument gives

\[
\boxed{
\operatorname{Tr}_{G}
e^{-\beta(H_K^{\Omega,D}\otimes I+I\otimes A)}
\le
\exp\!\left[
C_{\Lambda,\beta_0,a}n^2+\log J-\beta c_K
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A},
\qquad \beta\ge\beta_0.
}
\tag{13}
\]

Indeed, the same seeds of width \(2a\), outer tubes of width \(3a\), and compact convolution scale \(a/4\) give IMS cost \(Cn^3/(Na^2)\). Use (3) for the local traces, after warming the original nonnegative \(H_K-c_K\) to \(\beta_0\). The auxiliary weight and central floor stay at the original \(\beta\). The proof of the partition itself never required that a center solve an exact shifted equation.

Equation (13) is an actual isometric form and heat comparison. It supplies no covering number by itself. Geometry must still produce the finite family with a useful \(J\). It also does not extend the fixed-width conclusion uniformly to widths growing with the large-radius parameter: the explicit \(L^4\) and \(L^2\) terms in (3) remain.
