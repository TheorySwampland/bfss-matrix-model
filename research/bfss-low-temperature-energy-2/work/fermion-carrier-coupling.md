# Fermion–carrier current coupling

The complete BFSS fermion gauge current has a rank-linear coupling bound against a fundamental or antifundamental carrier. Tensoring the carrier gives a cost linear in its number of fundamental factors. For an adjoint carrier the two spectral endpoints are exactly \(-18(n-1)\) and \(16(n-1)\).

This is a positive operator estimate for the isotropic current contraction. It improves the \(O(n^2)\) adjoint estimate obtained by multiplying separate quadratic-Casimir norms. It also bounds the vertical part of a charged-to-singlet kinetic transfer when its inverse-inertia coefficient is scalar. The complete transfer still retains its horizontal derivative term and its actual, generally anisotropic inertia.

The [entry](../ENTRY.md) was reread in full. The normalization and fermion weight support agree with [the effective charge bound](effective-charge-edge.md); the exact charged kinetic decomposition is [charged inertia form, (4)](../../bfss-low-temperature-energy/msg/charged-inertia-form28.md). The argument below is independent of a thermal expansion or an effective Hamiltonian.

## Current and weight support

Put \(d=n^2-1\), \(n\ge2\), and retain the full fermion module

\[
\mathcal F_n=\Lambda(\mathbb C^8\otimes\mathfrak{sl}_n\mathbb C).
\]

Let \(F_a\) be its Hermitian gauge generators. Use the trace-orthonormal convention

\[
\sum_{b,c}f_{abc}f_{ebc}=2n\delta_{ae},
\qquad
C_2(\mathrm{ad})=2n,
\qquad
C_2(\mathbf n)=\frac{n^2-1}{n}.
\tag{1}
\]

Represent a dominant highest weight by \(\mu=(\mu_1,\ldots,\mu_n)\), with \(\sum_i\mu_i=0\) and \(\mu_1\ge\cdots\ge\mu_n\). Then

\[
\rho_i=\frac{n+1-2i}{2},
\qquad
C_2(\mu)=(\mu,\mu+2\rho).
\tag{2}
\]

Every irreducible constituent \(V_\mu\subset\mathcal F_n\) obeys

\[
\mu\le16\rho,
\qquad
-8(n-1)\le\mu_i\le8(n-1).
\tag{3}
\]

Here the first inequality is dominance order. For one real adjoint Majorana species the spin weights are half-sums of signed positive roots, together with gauge-neutral zero-weight multiplicity; every highest weight is therefore bounded by \(\rho\). Sixteen species give \(16\rho\). Equivalently, in the displayed exterior realization the coefficient of each positive root in any weight is an integer between \(-8\) and \(8\). Since \(16\rho=8\sum_{\alpha>0}\alpha\), subtracting any weight leaves a nonnegative combination of positive roots. The first and last partial-sum inequalities in dominance order give the coordinate bounds in (3).

The highest weight \(16\rho\) actually occurs. In each of the eight complex adjoint flavors, occupy every positive-root mode and no negative-root mode. Their exterior product is a nonzero highest-weight vector of weight \(16\rho\).

## Fundamental carrier

Let \(t_a\) be the fundamental generators and define

\[
K_{\mathbf n}=\sum_aF_a\otimes t_a
\quad\hbox{on }\mathcal F_n\otimes\mathbb C^n.
\tag{4}
\]

On a fixed \(V_\mu\), the one-box tensor rule decomposes \(V_\mu\otimes\mathbb C^n\) into the allowed dominant weights \(\mu+\varepsilon_i\), where

\[
\varepsilon_i=e_i-\frac1n(1,\ldots,1).
\]

The quadratic Casimir of the total current gives the eigenvalue

\[
\begin{aligned}
k_i
&=\frac12\left[
C_2(\mu+\varepsilon_i)-C_2(\mu)-C_2(\mathbf n)
\right]\\
&=\mu_i+\rho_i+\frac{1-n}{2}
=\mu_i-i+1.
\end{aligned}
\tag{5}
\]

Equations (3) and (5) prove

\[
\boxed{
-9(n-1)I\le K_{\mathbf n}\le8(n-1)I.
}
\tag{6}
\]

For the antifundamental, conjugate the tensor-product decomposition. The conjugate highest weight has coordinates \(\mu_i^*=-\mu_{n+1-i}\), obeying the same bounds. Thus (6) holds with \(t_a\) replaced by the antifundamental generators.

Both constants are attained already in the constituent \(V_{16\rho}\). For a fundamental carrier, \(i=1\) and \(i=n\) are allowed because adjacent coordinates of \(16\rho\) differ by sixteen. They give \(8(n-1)\) and \(-9(n-1)\).

## Tensor carrier and adjoint endpoint

Suppose \(E\) is any irreducible subrepresentation of a tensor product of \(r\) fundamental or antifundamental factors. Let \(R_a\) denote its generators. On the full tensor product, the carrier current is the sum of its \(r\) factor currents. Applying (6) separately to each factor, keeping the same full fermion factor, and then restricting to \(E\), gives

\[
\boxed{
-9(n-1)r\,I
\le
K_E:=\sum_aF_a\otimes R_a
\le
8(n-1)r\,I.
}
\tag{7}
\]

The factor currents need not commute with \(K_E\); only the addition of their valid operator bounds is used.

Since \(\mathbf n\otimes\overline{\mathbf n}=\mathbf1\oplus\mathrm{ad}\), the adjoint case has \(r=2\):

\[
\boxed{
-18(n-1)I\le K_{\mathrm{ad}}\le16(n-1)I.
}
\tag{8}
\]

These two endpoints are exact. Put \(\mu=16\rho\) and let \(\theta=e_1-e_n\) be the highest root. The constituent \(V_{\mu+\theta}\) occurs as the tensor product of highest-weight vectors. For the lower endpoint, first add the last fundamental box and then remove the first box with an antifundamental factor. Both steps are allowed, and yield the dominant weight \(\mu-\theta\). This constituent occurs in \(V_\mu\otimes\mathbf n\otimes\overline{\mathbf n}\); because it differs from \(\mu\), it lies in the adjoint summand.

Since \((\mu+\rho,\theta)=17(n-1)\) and \(\|\theta\|^2=2\),

\[
\frac{
C_2(\mu+\theta)-C_2(\mu)-2n
}{2}
=16(n-1),
\qquad
\frac{
C_2(\mu-\theta)-C_2(\mu)-2n
}{2}
=-18(n-1).
\tag{9}
\]

In particular these estimates involve the complete BFSS fermion module, with no restriction to a chosen vacuum or to a small fermion-occupation subspace.

## Isotropic orbital contribution

Keep the original kinetic coefficient \(1/(2N)\), allowing an internal color rank \(n\le N\). For a charged section, the vertical gauge derivative carries total current \(F+R\). After a pointwise covariant external-carrier isometry into singlet labels, it carries \(F\). The exact vertical kinetic difference at inverse inertia \(\mathcal I_X^{-1}\) is

\[
\Delta T_{\mathrm{vert}}
=-\frac1{2N}
(\mathcal I_X^{-1})_{ab}
\left(R_aR_b+F_aR_b+R_bF_a\right).
\tag{10}
\]

Equation (10) denotes the quadratic form on the charged fiber; for nonconstant coefficients it is integrated against the actual coordinate density. The two current families act on separate factors.

If the coefficient in this contraction is scalar, \(\mathcal I_X^{-1}=a(X)I\), \(a(X)\ge0\), and \(c_E=C_2(E)\), equation (7) gives

\[
\boxed{
\Delta T_{\mathrm{vert}}
=-\frac{a(X)}{2N}\bigl(c_E+2K_E\bigr)
\le
\frac{a(X)}N
\left[9(n-1)r-\frac{c_E}{2}\right]I
\le
9a(X)r\,I.
}
\tag{11}
\]

For one adjoint carrier, the sharp fiber bound is

\[
\boxed{
\Delta T_{\mathrm{vert}}
\le
\frac{a(X)}N(17n-18)I.
}
\tag{12}
\]

Thus a bounded scalar inverse-inertia coefficient gives a vertical charge-removal cost of order one per adjoint, or order \(r\) for a carrier built from \(r\) fundamental factors, uniformly for \(n\le N\). At the two endpoints of a bifundamental link, (11) applies separately with the corresponding internal ranks and fundamental or antifundamental factors.

This application is conditional on the stated scalar contraction. Gauge invariance of an actual Gibbs density does not replace its inertia by a scalar matrix, because the inertia and both currents rotate together. For a general covariant isometry the horizontal connection and normal-derivative terms in the exact kinetic identity must also be retained. Consequently (11)–(12) supply a sharper controlled piece of a charged trace comparison, rather than an upper bound for the full charged heat trace by themselves.
