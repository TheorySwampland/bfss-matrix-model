# Covariant native obstruction

Joint color covariance and an exact simultaneous Ward identity do not by themselves repair the unaveraged native-weight kinetic obstruction. The bad fixed coordinate frame can be extended smoothly over a genuine open set of corner configurations, with an exactly normalized singlet-paired corner input. After pointwise Gram normalization, the bad vertical Rayleigh quotient survives integration over the corner exactly.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. This result uses the explicit carrier in [Native normal frame obstruction](native-normal-frame-obstruction.md), the Gram convention in [Native screen energy](native-screen-energy.md), and the singlet-pair convention in [Adaptive partial screen](radial-screen-control.md). It is a counterexample to a covariance-only implication for generic unaveraged frames. It makes no claim about the actual Sylvester/Kato frame, a flavor-averaged Gram or channel, or the actual thermal input.

All eighteen numbered equations, the principal-tube construction, the orbital Casimir estimate, and the uniform-in-radius quantifiers passed the complete [independent review](covariant-native-review.md).

## Fixed native seed

For an integer \(u\ge3\), use the parameters

\[
n=u^{10},\qquad q=u^8,\qquad M=n+q,\qquad
d=u^4,\qquad k=u^{11},\qquad
h=k+8q.
\tag{1}
\]

Let \(E\) be the irreducible neutral Cartan carrier with highest weight
\(\lambda=(h^d,0,\ldots,0,-h^d)\), equipped with its original invariant Hilbert norm and unitary representation \(\rho\). Its bosonic homogeneous degree is \(L_{\rm pol}=2dk\); the fermionic highest vector has balanced fundamental and antifundamental occupation. Let \(P_x(Y)\), \(x\in E\), be its fermion-valued evaluation map on \(M_{n,8q}(\mathbb C)\). The source supplies a vector \(v\in E\) whose polynomial factor is

\[
P_v(Y)=
\det(Y_+[1:d,1:d])^k\,
\overline{\det(Y_-[n-d+1:n,1:d])^k}
\otimes f_{\rm high}.
\tag{2}
\]

The notation \(h\) in (1) is the highest-weight width and is distinct from the polynomial degree \(L_{\rm pol}\). Choose the fixed coordinate Hilbert–Schmidt isometry
\(V_0:M_{n,8q}\to M_{n,9q}\)
from that source: the positive determinant coordinates occupy distinct entries of output row one, and the negative ones occupy row two.

On \(\mathcal N_0=\operatorname{Ran}V_0\), define the physical-coordinate seed map

\[
\begin{gathered}
\mathcal A_{0,a}x(Z)=w_a(Z)P_x(V_0^*Z),\qquad
w_a(Z)=\det(1-ZZ^*/a^2)^{p/2}
\mathbf1_{\{\|Z\|_{\rm op}<a\}},\qquad p=18q,\\
\mathsf G_{0,a}=\mathcal A_{0,a}^*\mathcal A_{0,a}>0,\qquad
\mathcal J_{0,a}=\mathcal A_{0,a}\mathsf G_{0,a}^{-1/2}.
\end{gathered}
\tag{3}
\]

The determinant may equivalently be taken on the \(9q\)-dimensional column space. The measure on \(\mathcal N_0\) is induced complex Euclidean measure, and the cross kinetic coefficient is \(1/(4M)\). The strict Gram positivity follows because a nonzero polynomial cannot vanish on the open fiber domain. All resulting functions have zero Sobolev boundary trace, as proved in the fixed-frame source.

The complex coordinate dimension is \(D=8nq\). Ordinary positive rescaling and the common homogeneous degree give the exact Gram identity

\[
\mathsf G_{0,a}=a^{2D+2L_{\rm pol}}\mathsf G_{0,1}.
\tag{4}
\]

Define the unit vector

\[
x_0=
\frac{\mathsf G_{0,1}^{1/2}v}
{\|\mathsf G_{0,1}^{1/2}v\|}.
\tag{5}
\]

It is independent of \(a\). Equations (3)–(5) imply

\[
\mathcal J_{0,a}x_0
=\frac{\mathcal A_{0,a}v}{\|\mathcal A_{0,a}v\|},
\qquad
\frac1{4M}\|\nabla_Z\mathcal J_{0,a}x_0\|_2^2
\ge\frac{d^2k^2}{2Ma^2}
\ge\frac{u^{20}}{4a^2}.
\tag{6}
\]

Thus exact Gram normalization selects precisely the normalized bad polynomial for this fixed unit input. No small-Gram eigenvalue estimate is used.

The same source proves

\[
C_\lambda=2dh(h+n-d)\le12nq^2<32nq^2,\qquad
B_u:=nq+\frac{C_\lambda}{q}\le13u^{18}.
\tag{7}
\]

The selected label lies in the established hard charge range, and \(q/n=u^{-2}\to0\).

## Principal corner tube

Let \(\mathcal X_n=(\operatorname{Herm}_0(n))^9\), with its real Hilbert–Schmidt metric and conjugation action. Choose a tuple \(A_0\) whose unitary commutant is scalar. Such tuples exist: a traceless diagonal matrix with distinct eigenvalues together with a traceless Hermitian matrix having every off-diagonal entry nonzero is an explicit example. Scaling places this tuple strictly inside any prescribed radial set
\(\sum_I\operatorname{Tr}A_I^2<K_0n\).

The orbit of \(A_0\) is a compact embedded copy of \(PU(n)=SU(n)/Z_n\). Let \(S\) be a sufficiently small open ball about zero in the Euclidean normal space to this orbit at \(A_0\). The map

\[
\Phi:PU(n)\times S\longrightarrow\mathcal X_n,\qquad
\Phi(g,s)=g(A_0+s)g^*
\tag{8}
\]

is a diffeomorphism onto an invariant tubular neighborhood \(\mathcal O\). For completeness, its derivative at \(s=0\) is the orthogonal direct sum of the injective orbit map \(K\mapsto[K,A_0]\) and the normal inclusion. The inverse function theorem gives local invertibility. If arbitrarily small normal balls admitted a global collision, compactness of the group would give a limiting group element stabilizing \(A_0\); in \(PU(n)\) it is the identity, where the local inverse excludes that collision. This proves injectivity after reducing the radius. The center acts trivially on the whole normal space, so no twisting remains in the product (8).

Reduce \(S\) again if needed so that \(\mathcal O\) lies in the chosen radial core. The invariant Euclidean volume pulls back to

\[
dA=j(s)\,dg\,ds,\qquad j(s)>0,
\qquad \int_{PU(n)}dg=1.
\tag{9}
\]

Choose a real \(\chi\in C_c^\infty(S)\) with
\(\int_S|\chi(s)|^2j(s)\,ds=1\).
The normalizing density need not be constant; its exact value is retained throughout.

## Covariant frame and Gram

Let \(L_g\) denote left color multiplication on both input and output rectangular coordinate spaces. Set the frame equal to \(V_0\) on the entire slice, not merely at its center, and extend it by

\[
V_{\Phi(g,s)}=L_gV_0L_g^*,
\qquad
\mathcal N_{\Phi(g,s)}=L_g\mathcal N_0.
\tag{10}
\]

It is a smooth Hilbert–Schmidt isometry and satisfies the required color covariance. Scalar center phases cancel in (10), so the definition is independent of the lift of \(g\) to \(SU(n)\). A common residual scalar phase on the rectangular variables also commutes with this complex-linear construction.

Let \(\mathcal U_g\) act on physical fiber functions by left coordinate pullback together with the actual cross-fermion representation:
\((\mathcal U_gf)(Z)=U_{\rm F}(g)f(g^*Z)\).
Choose the carrier convention so that
\(P_x(gY)=U_{\rm F}(g)P_{\rho(g)^*x}(Y)\).
Left color invariance of the determinant gives

\[
\begin{gathered}
\mathcal A_{\Phi(g,s),a}
=\mathcal U_g\mathcal A_{0,a}\rho(g)^*,\\
\mathsf G_{\Phi(g,s),a}
=\rho(g)\mathsf G_{0,a}\rho(g)^*,\qquad
\mathcal J_{\Phi(g,s),a}
=\mathcal U_g\mathcal J_{0,a}\rho(g)^*.
\end{gathered}
\tag{11}
\]

Here \(\mathcal A_{A,a}x(Z)=w_a(Z)P_x(V_A^*Z)\) is exactly the native seed on \(\mathcal N_A\); (11) is not a separately imposed normalization rule. Functional calculus of the positive Gram matrix proves the final equality.

The center descent for the output also holds. The bosonic positive and negative degrees are both \(dk\), and the fermionic fundamental and antifundamental occupations are both \(8qd\). Hence the seed has zero common phase charge. The determinant weight and a complex-linear coordinate isometry preserve that neutrality. Thus \(\mathcal U_z\mathcal A_{0,a}=\mathcal A_{0,a}\) for \(z\in Z_n\), even though the full ambient fermion space also contains charged sectors.

## Exact coupled singlet

Consider the abstract-screen-valued corner function

\[
\Psi_{\rm in}(\Phi(g,s))
=\chi(s)\rho(g)x_0.
\tag{12}
\]

It is globally well defined because \(E\) is center neutral, smooth, compactly supported in \(\mathcal O\), and normalized by (9). Under the combined action
\((\mathscr U_h\Psi)(A)=\rho(h)\Psi(h^*Ah)\),
it is invariant. Thus it obeys the simultaneous color Ward identity exactly, both pointwise and after integration.

This is also the precise singlet-pair construction, not merely an invariant scalar norm. For an orthonormal basis \(e_i\) of \(E\), define

\[
f_i(\Phi(g,s))
=\sqrt{\dim E}\,\chi(s)
\langle e_i,\rho(g)x_0\rangle.
\tag{13}
\]

Schur orthogonality with normalized Haar measure and (9) gives
\(\langle f_i,f_j\rangle=\delta_{ij}\).
The span of these corner functions is the contragredient irreducible representation \(E^*\), and
\(\Psi_{\rm in}=(\dim E)^{-1/2}\sum_i f_i\otimes e_i\).
Its corner marginal is exactly the invariant density
\((\dim E)^{-1}\sum_i|f_i\rangle\langle f_i|\).
One may tensor the corner with an invariant vacuum in its full adjoint fermion Fock space. The Casimir of this corner copy is exactly \(C_\lambda\).

In the enlarged-rank kinetic convention define

\[
K_u=\frac1{2M}\int_{\mathcal X_n}
\|\nabla_A\Psi_{\rm in}(A)\|^2\,dA<\infty.
\tag{14}
\]

Smooth compact support proves finiteness, and (5) proves that \(K_u\) is independent of \(a\). No bound \(K_u=O(n^2)\) uniform in \(u\) is required or asserted.

The angular cost itself has an ordinary Casimir bound. If
\(\sum_I\|[K,A_{0,I}]\|_2^2\ge g_A\|K\|_2^2\)
on traceless anti-Hermitian \(K\), then on the orbit with its induced metric,
\(\int|\nabla_{\rm orb}(\rho(g)x_0)|^2\,dg\le C_\lambda/g_A\).
The constant is independent of the Gram-selected direction \(x_0\). This follows by contracting the positive matrix of generator inner products with the inverse orbit inertia and using the Casimir identity. It does not bound the transverse cutoff cost in (14).

## Surviving vertical cost

Apply the pointwise isometry \(\mathcal J_{A,a}\) to (12). Equation (11) cancels the two opposite carrier rotations exactly:

\[
\Psi_{\rm out}(\Phi(g,s),Z)
=\chi(s)\mathcal U_g\mathcal J_{0,a}x_0(Z).
\tag{15}
\]

The pointwise Gram is one, so this is a normalized isometric transformation on the coupled Hilbert space. Tensoring with an arbitrary external system would preserve every inner product as well. In particular no decoupling of corner and carrier correlations is used.

Left unitary multiplication is a Euclidean isometry of the physical matrix coordinates, and the fermion factor is unitary. Therefore the vertical kinetic energy is independent of \(g\) and \(s\) after division by \(|\chi(s)|^2\). Integrating with the exact measure (9) yields

\[
K_{\rm vert}(\Psi_{\rm out})
=\frac1{4M}\|\nabla_Z\mathcal J_{0,a}x_0\|_2^2
\ge\frac{u^{20}}{4a^2}.
\tag{16}
\]

The corner integral cannot average away this large value: it is the same rotated normalized fiber state at every point of its support.

Consider a proposed comparison whose constant is uniform in both rank and every admissible radius \(a>0\). For any finite such constant \(C\ge0\) and fixed \(\eta>0\), choose \(u\) so large that
\(\delta_u:=u^{20}/4-CB_u>0\), which follows from \(u^2>52C\). Then choose a positive radius satisfying

\[
a^2<\frac{\delta_u}{(1+\eta)K_u+1}.
\tag{17}
\]

It may simultaneously be smaller than any prescribed positive upper radius. Equations (7), (14), (16), and (17) give

\[
\boxed{\quad
K_{\rm vert}(\Psi_{\rm out})
>
(1+\eta)K_u+
\frac{C}{a^2}
\left(nq+\frac{C_\lambda}{q}\right).
\quad}
\tag{18}
\]

Thus covariance, the simultaneous Ward identity, the exact Gram, radial compact support, the charge cutoff, and genuine singlet pairing do not imply this uniform kinetic comparison. Adding any nonnegative corner derivative energy to the left cannot repair (18). The same argument defeats the smaller \(a^{-2}(nq+C_\lambda/n)\) allowance.

## Scope

The input is a genuine compactly supported corner representation and singlet pair, but it has not been identified with the radial and charge-conditioned actual Gibbs input. In particular its transverse corner kinetic cost may depend badly on rank. The last step takes \(a\) sufficiently small after fixing this finite input; it does not prove a failure at a prescribed radius independent of that cost.

The frame is an equivariant extension of a generic coordinate isometry. Its range has not been realized as an actual BFSS Sylvester normal space, and no full physical normal-tube metric or Jacobian is supplied. The conclusion is a covariance-only obstruction in the coupled direct-integral model, with the actual native weight and physical vertical kinetic normalization.

The construction uses the fixed unaveraged carrier. It does not exclude a flavor-averaged operator Gram or channel, a special estimate for the actual Kato frame, or an estimate using additional information about the actual Gibbs measure. It neither proves nor disproves any of the full BFSS limits or the \(14/5\) coefficient.
