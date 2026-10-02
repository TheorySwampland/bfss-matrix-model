# Compact screen source

Two matrix-ball factors replace the positive and negative Gaussian bosonic carriers by an exactly isometric charged carrier with compact matrix operator-norm support. Its flat kinetic energy is linear in the original Casimir. A separate integration-by-parts argument proves the estimate, without dividing by the small Gram eigenvalue of a truncated Gaussian.

The complete [entry](../ENTRY.md) was read. The actual charge clipping, fermion flavors, and Cartan carrier are those of [radial-screen-control.md](radial-screen-control.md). This source is a construction in the eight-direction reference coordinate space. Its transport to the moving physical normal fiber, and the derivative of that transport, remain separate.

The complete equations (1)–(16) passed the [independent review](compact-screen-source-review.md), which also derives the kinetic bound by a separate weighted-gradient and Laplacian identity.

## Holomorphic matrix ball

Let \(1\le r\le n\), \(a>0\), and let \(\alpha\) be a partition with at most \(r\) rows and degree \(\ell=|\alpha|\). In the holomorphic polynomial space on \(M_{n,r}(\mathbb C)\), consider the irreducible \(U(n)\times U(r)\) Schur factor of type \(\alpha\). Its \(U(n)\) quadratic Casimir is

\[
c_n(\alpha)=\sum_i\alpha_i(\alpha_i+n+1-2i).
\tag{1}
\]

For \(p>r\), with also \(p>1\), set

\[
\mathbb B_a=\{Z:Z^*Z<a^2 1_r\},\qquad
w_{p,a}(Z)=
\det(1_r-Z^*Z/a^2)^{p/2}\mathbf1_{\mathbb B_a}(Z).
\tag{2}
\]

The weighted polynomial inner product
\(\int_{\mathbb B_a}\overline{P(Z)}Q(Z)w_{p,a}(Z)^2\,dZ\)
is positive definite and \(U(n)\times U(r)\)-invariant. On this irreducible factor it is a positive scalar multiple of any fixed invariant polynomial inner product. Multiplication by \(w_{p,a}\), followed by that scalar normalization, therefore defines an exact equivariant isometry of the whole Schur factor.

Every resulting function is supported in \(\|Z\|_{\rm op}\le a\), belongs to \(H_0^1(\mathbb B_a)\) after extension by zero, and obeys

\[
\boxed{\quad
\frac1{4M}\frac{\int|\nabla(w_{2r,a}P)|^2\,dZ}
{\int w_{2r,a}^2|P|^2\,dZ}
\le
\frac{
2nr(n+2r)+(2n+6r)\ell+2c_n(\alpha)}
{4Ma^2}.
\quad}
\tag{3}
\]

Here \(\nabla\) is the real gradient on complex matrix entries, so \(1/(4M)\) is the actual cross-boson kinetic coefficient. The estimate holds on the entire factor and hence for any conditional density matrix or entanglement with an external system.

## Matrix identity

It suffices to prove (3) for \(a=1\). Put

\[
C=1_r-Z^*Z,\qquad
K=ZC^{-1}Z^*,\qquad
\mathbb E_P f=
\frac{\int_{\mathbb B_1} f|P|^2\det C^p\,dZ}
{\int_{\mathbb B_1}|P|^2\det C^p\,dZ},
\qquad
G_{ij}=\sum_{f=1}^r z_{if}\partial_{z_{jf}}.
\tag{4}
\]

The nonzero eigenvalues of \(K\) are \(s/(1-s)\), where \(s\) ranges over the eigenvalues of \(Z^*Z\). The holomorphic generators have divergence \(r\delta_{ij}\), and direct differentiation gives

\[
G_{ij}\det C^p=-pK_{ij}\det C^p,\qquad
G_{ij}K=E_{ji}K+KE_{ji}K.
\tag{5}
\]

Because \(P\) is holomorphic, \(G_{ij}\overline P=0\). Integration by parts consequently yields

\[
p\int K_{ij}Q\overline P\,\det C^p\,dZ
=r\delta_{ij}\int Q\overline P\,\det C^p\,dZ
+\int(G_{ij}Q)\overline P\,\det C^p\,dZ
\tag{6}
\]

for every holomorphic polynomial \(Q\). With \(Q=P\), summing \(i=j\) and using homogeneity gives

\[
p\,\mathbb E_P\operatorname{Tr}K=nr+\ell.
\tag{7}
\]

Apply the same integration by parts to \(K_{ji}P\overline P\) and sum over \(i,j\). The derivative term in (5) has the exact contraction

\[
\sum_{i,j}G_{ij}K_{ji}
=n\operatorname{Tr}K+(\operatorname{Tr}K)^2.
\tag{8}
\]

For the remaining polynomial derivative term, use (6) again, now with indices \(j,i\) and \(Q=G_{ij}P\). The polynomial identities

\[
\sum_iG_{ii}P=\ell P,\qquad
\sum_{i,j}G_{ji}G_{ij}P=c_n(\alpha)P
\tag{9}
\]

then give

\[
\boxed{\quad
p^2\mathbb E_P\operatorname{Tr}K^2
=p(n+r)\mathbb E_P\operatorname{Tr}K
+p\mathbb E_P(\operatorname{Tr}K)^2+r\ell+c_n(\alpha).
\quad}
\tag{10}
\]

The second identity in (9) is the usual matrix-unit expression for the trace-normalized \(U(n)\) Casimir; it is an algebraic identity on this polynomial factor. It does not require the separate complex generators \(G_{ij}\) to be individually self-adjoint in a different weighted mixed-polynomial space.

Since \(K\ge0\) has rank at most \(r\), one has \((\operatorname{Tr}K)^2\le r\operatorname{Tr}K^2\). Combining (7) and (10) proves

\[
\mathbb E_P\operatorname{Tr}K^2
\le
\frac{nr(n+r)+(n+2r)\ell+c_n(\alpha)}
{p(p-r)}.
\tag{11}
\]

Holomorphicity also implies \(\Delta P=0\) in the real Euclidean metric. A direct integration by parts gives the useful cancellation

\[
\int|\nabla(w_{p,1}P)|^2\,dZ
=\int|P|^2|\nabla w_{p,1}|^2\,dZ.
\tag{12}
\]

Indeed, the other two terms in the squared gradient are the real part of
\(\int\nabla P\cdot\nabla(w_{p,1}^2\overline P)\), which vanishes because \(\Delta P=0\). The logarithmic gradient of the determinant gives

\[
\frac{|\nabla w_{p,1}|^2}{w_{p,1}^2}
=p^2\operatorname{Tr}\bigl[Z^*Z(1-Z^*Z)^{-2}\bigr]
=p^2\bigl(\operatorname{Tr}K^2+\operatorname{Tr}K\bigr).
\tag{13}
\]

Insert (7) and (11) in (12)–(13), and choose \(p=2r\). This proves (3); rescaling \(Z\) restores the factor \(a^{-2}\).

All integrations first take place away from the boundary and then pass to it. Polynomials are bounded on the closed matrix ball. At a boundary eigenvalue \(s\uparrow1\), the worst displayed squared-gradient or inverse-square insertion has exponent \((1-s)^{p-2}\), which is integrable for \(p>1\); simultaneous boundary eigenvalues cause no worse singularity. Boundary terms with one derivative vanish. Equivalently, smooth cutoffs away from the boundary converge in the displayed form norm. This also proves the claimed \(H_0^1\) regularity at \(p=2r\), including \(r=1\).

## Actual charged carrier

Return to the clipped carrier of the partial-screen source. Put \(r_0=4q\) and \(r=8q=2r_0\), and assume \(r\le n\). Its positive bosonic partition \(\alpha\) and negative bosonic partition \(\beta\) each have at most \(r_0\) rows. The selected positive creation modes occupy the first \(r_0\) coordinate columns, while the negative creation modes occupy the last \(r_0\). In position space their polynomial factor is holomorphic in \(Z_+\in M_{n,r_0}\) and antiholomorphic in the independent \(Z_-\in M_{n,r_0}\), up to interchanging the two orientation conventions.

Use the two matrix-ball weights in (2), both with exponent \(p=2r_0\) and radius \(a/\sqrt2\). Normalize each Schur factor separately. Their tensor product is an exact isometry on the full positive-negative tensor product, hence on its chosen Cartan component. Couple the same unchanged physical cross-fermion carrier and take the same final Cartan component as before. This defines an exact equivariant replacement of the original \(V_{\bar\lambda}\) carrier.

The coordinates have the deterministic support

\[
\|[Z_+,Z_-]\|_{\rm op}^2
=\|Z_+Z_+^*+Z_-Z_-^*\|_{\rm op}
\le a^2.
\tag{14}
\]

Let \(L_{\rm b}=|\alpha|+|\beta|\). Adding the two bounds (3), with radius \(a/\sqrt2\), gives the explicit operator bound

\[
\boxed{\quad
T_{\rm ref}\le
\frac{nr(n+r)+(n+3r/2)L_{\rm b}
+c_n(\alpha)+c_n(\beta)}
{Ma^2}
\le
\frac{nr(n+r)+(n+3r/2)L_{\rm b}+C_\lambda}
{Ma^2}.
\quad}
\tag{15}
\]

The final inequality is the established clipped-carrier Casimir bound. In particular \(L_{\rm b}\le2C_\lambda/n\). With \(n\le M\le2n\) and \(r=8q\le n\), the right side is at most
\[
\frac C{a^2}\left(nq+\frac{C_\lambda}{n}\right).
\tag{16}
\]

The actual fermion flavors and their occupations are unchanged. Each determinant weight is invariant under its factor's common coordinate phase, and indeed under its entire right \(U(r_0)\) action. Thus the relative \(U(1)\) charge and retained \(SU(n)\) type are exactly the original ones, and the singlet pairing with the corner still applies. Different charge types remain orthogonal. Since this is an exact isometry on the selected finite carrier space, it preserves every inner product and the entropy of the input density matrix.

A common coordinate rotation \(g\in U(8q)\) may be applied after the two-factor construction. Although the unrotated product domain is not invariant under all such rotations, the concatenated operator norm and flat kinetic energy are invariant. The resulting family therefore consists of exact isometries with the same support and the same bound (15). Such rotations commute with retained color and total relative charge. Their mixing cannot decrease entropy. The argument does not apply a Gaussian fixed-occupation derivative estimate to the new state.

## Scope and scale

This gives an actual compact source to which the conditional [cutoff Gram theorem](normal-cutoff-gram.md) can be applied. It does not avoid that theorem's transport loss: an arbitrary Hilbert–Schmidt isometry from eight to nine matrix directions need not preserve a matrix operator-norm ball.

Before such transport, using a source radius comparable to the physical tube radius \(a_{\rm tube}=\kappa\sqrt h/24\), \(h\asymp\Lambda^2q/n\), would make the normalized vacuum term of (16) of order \(1/(\kappa^2\Lambda^2)\), compatible with a small spectator classical cost. Its average charge term is \(C\overline C/(n^3 a_{\rm tube}^2)\). Those are source-space calculations only.

If one instead uses the sufficient generic transport condition in the Gram theorem, the source radius must shrink by a factor of order \(\sqrt{q/n}\) at bounded \(\|T_A\|\). The vacuum term then has the incompatible scale \(1/(\kappa^2\Lambda^2(q/n))\). No actual tube recovery follows from substituting this source into that crude sufficient condition.

The compact source also changes the derivative problem: its radial matrix-ball weight is not a finite Gaussian occupation vector. The existing fixed-Gaussian frame theorem and static adaptive derivative estimates cannot be applied to it by substituting its old representation label. Control of the actual moving normal frame, its support, its complete covariant derivative, and the remaining physical interactions is still required.
