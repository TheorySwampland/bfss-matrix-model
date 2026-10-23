# SU(2) Moreau potential contraction

The normalized Moreau regularization of the nearest commuting projection has an explicit formula at \(N=2\). It gives a sharp global finite-transport bound for the quartic potential. The original nearest-flow estimate survives outside a specified singular-value transition region; its additional error inside that region is bounded by the fourth power of the distance to the commuting set.

This is a rank-two geometric result, before any further smooth convolution. The Moreau gradient is \(C^{0,1}\), and its scalar primitive is \(C^{1,1}\); no smooth half-density transport or Gibbs kinetic estimate is inferred from these potential bounds alone. The [entry](../ENTRY.md) was read in full. The underlying nearest projection and unregularized quantum transport are described in [nearest commuting projection](nearest-commuting-projection.md) and [nearest-flow quantum transport](nearest-flow-quantum-transport.md).

## Singular-value formula

In the orthonormal Pauli basis, identify an \(\mathrm{SU}(2)\) tuple with its real \(9\times3\) coefficient matrix \(M\). Let its singular values be

\[
\sigma_1\ge\sigma_2\ge\sigma_3\ge0.
\]

The commuting set consists of matrices of rank at most one, and its convex projection scalar is

\[
\Phi(M)=\frac12\sigma_1^2.
\tag{1}
\]

For \(\lambda>0\), use the normalized Moreau scalar and its gradient

\[
\widetilde\Phi_\lambda(M)
=(1+\lambda)\inf_Y\left\{
\Phi(Y)+\frac{|M-Y|^2}{2\lambda}\right\},
\qquad
\widetilde C_\lambda=\nabla\widetilde\Phi_\lambda.
\tag{2}
\]

The normalization makes \(\widetilde C_\lambda(C)=C\) for every commuting tuple \(C\).

The proximal matrix has the same singular frames as \(M\), with singular values \(\min(\sigma_i,\tau)\), where \(\tau\ge0\) is the unique solution of

\[
\boxed{\sum_{i=1}^3(\sigma_i-\tau)_+=\lambda\tau.}
\tag{3}
\]

Indeed, alignment of the singular frames minimizes the Frobenius distance at fixed singular values. For a prescribed upper singular-value bound \(\tau\), each minimizing singular value is \(\min(\sigma_i,\tau)\). The remaining scalar objective is \(\tau^2/2+(2\lambda)^{-1}\sum_i(\sigma_i-\tau)_+^2\); its derivative gives (3). The zero matrix has \(\tau=0\).

Consequently \(\widetilde C_\lambda(M)\) has the same singular frames, with singular values

\[
\boxed{
c_i=\frac{1+\lambda}{\lambda}(\sigma_i-\tau)_+.
}
\tag{4}
\]

If exactly \(k\) modes are active, then

\[
\tau=\frac{\sigma_1+\cdots+\sigma_k}{\lambda+k},
\qquad \sigma_k>\tau\ge\sigma_{k+1}.
\tag{5}
\]

The three regions, with continuous matching at their boundaries, are:

* One active mode: \(\sigma_1\ge(1+\lambda)\sigma_2\). Here \(c_1=\sigma_1\), \(c_2=c_3=0\), so the field equals the original nearest commuting projection exactly.
* Two active modes: \(\sigma_1<(1+\lambda)\sigma_2\) and \((\lambda+2)\sigma_3\le\sigma_1+\sigma_2\).
* Three active modes: \((\lambda+2)\sigma_3>\sigma_1+\sigma_2\).

An equality at an active-set boundary may be assigned to either adjacent formula. The resulting field is the same.

## Pair contraction

Put

\[
\rho_\lambda=\frac{1+\lambda}{2+\lambda}.
\tag{6}
\]

First, \(0\le c_i\le\sigma_i\). To see the upper bound, (5) and the fact that every active singular value is at least \(\tau\) give \((1+\lambda)\tau\ge\sigma_1\ge\sigma_i\). Substitution in (4) proves the claim.

More strongly, for any two active modes \(i,j\), the other \(k-2\) active modes in (5) contribute at least \((k-2)\tau\), so

\[
\tau\ge\frac{\sigma_i+\sigma_j}{\lambda+2}.
\tag{7}
\]

Let \(a_i=c_i/\sigma_i\) for positive \(\sigma_i\). Equation (7), together with \(\sigma_i/\sigma_j+\sigma_j/\sigma_i\ge2\), gives

\[
\boxed{a_i+a_j\le2\rho_\lambda,
\qquad a_ia_j\le\rho_\lambda^2.}
\tag{8}
\]

For the product, \((\sigma_i-\tau)(\sigma_j-\tau)\) decreases as \(\tau\) increases up to the smaller active singular value. Inserting the lower bound (7) reduces its upper bound to

\[
\frac{(1+\lambda)^2}{\lambda^2(\lambda+2)^2}
\left[(\lambda+1)^2+1
-(\lambda+1)\left(\frac{\sigma_i}{\sigma_j}
+\frac{\sigma_j}{\sigma_i}\right)\right]
\le\rho_\lambda^2.
\]

Both bounds in (8) are attained when precisely two singular values are equal and nonzero.

## Quartic potential

The BFSS normalization gives, at \(N=2\),

\[
V(M)=N\sum_{i<j}\sigma_i^2\sigma_j^2.
\tag{9}
\]

Here the displayed \(N\) equals two. Formula (9) follows from \(\|[X_I,X_J]\|_{\rm HS}^2=2|x_I\times x_J|^2\) and the second elementary symmetric function of \(M^{\mathsf T}M\).

Equation (8) immediately proves the sharp global bound

\[
\boxed{V(\widetilde C_\lambda(M))\le\rho_\lambda^4V(M).}
\tag{10}
\]

Now take \(t\ge u>0\), \(\alpha=t-u\), and the finite map

\[
S_\lambda(M)=uM+\alpha\widetilde C_\lambda(M).
\tag{11}
\]

Its singular values are \(u\sigma_i+\alpha c_i\), in the original singular frames. If both modes of a pair are active, (8) gives

\[
\frac{(u\sigma_i+\alpha c_i)(u\sigma_j+\alpha c_j)}
{\sigma_i\sigma_j}
\le u^2+2u\alpha\rho_\lambda+\alpha^2\rho_\lambda^2.
\]

If at most one mode is active, the same ratio is at most \(ut\). Since

\[
(u+\alpha\rho_\lambda)^2-ut
=u\alpha(2\rho_\lambda-1)+\alpha^2\rho_\lambda^2\ge0,
\]

all pairs are controlled by the first bound. Thus

\[
\boxed{
V(S_\lambda(M))
\le\left(\frac{u+(1+\lambda)t}{2+\lambda}\right)^4V(M).
}
\tag{12}
\]

Equality in (10) and (12) is attained at \(\sigma_1=\sigma_2>0\), \(\sigma_3=0\). For \(\lambda=1\), the factor in (12) is \(((u+2t)/3)^4\). In particular, \(u+2t<3\) gives a strict quartic contraction. This is a finite-map estimate, not only an infinitesimal force inequality.

## Transition defect

The exact nearest flow satisfies the sharper estimate \(V(tC+uE)\le t^2u^2V(M)\) in this rank-two model. To locate the additional cost of (11), define

\[
V_{\rm tr}(M)
=N\sum_{i<j:\,\sigma_j>\tau}\sigma_i^2\sigma_j^2,
\qquad
\Delta_\lambda
=(u+\alpha\rho_\lambda)^4-t^2u^2\ge0.
\tag{13}
\]

Only pairs with two active modes contribute to \(V_{\rm tr}\). The preceding pair estimates prove

\[
\boxed{
V(S_\lambda(M))
\le t^2u^2V(M)+\Delta_\lambda V_{\rm tr}(M).
}
\tag{14}
\]

This transition potential is supported where \(\sigma_1<(1+\lambda)\sigma_2\). The squared distance to the commuting set is \(e^2=\sigma_2^2+\sigma_3^2\). On that region,

\[
V_{\rm tr}\le V
=N(\sigma_1^2e^2+\sigma_2^2\sigma_3^2)
\le N\left[(1+\lambda)^2+\frac14\right]e^4.
\tag{15}
\]

Hence the additional cost relative to the original nearest-flow bound is explicitly controlled by the fourth power of the nearest-commuting distance, and is absent outside the transition region. Equations (12) and (14) offer different uses: (12) needs no distance moment, while (14) preserves the original nearest-flow factor and isolates a distance-dependent remainder.

The calculation does not establish an analogue of (12) for general rank. Any further positive smooth convolution also changes the coefficient field and must have its own potential-error estimate before these formulas are used in a quantum Gibbs transport argument.
