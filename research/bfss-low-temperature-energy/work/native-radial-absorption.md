# Native radial absorption

The radial part of the polynomial-gradient remainder in [Native screen energy](native-screen-energy.md) can be absorbed into the full native kinetic form on the actual hard-charge range. This leaves a purely angular weighted derivative estimate. The argument is an exact Hardy inequality with the homogeneous polynomial included in its measure; it does not assume a lower bound for the Gram eigenvalues.

The complete [entry](../ENTRY.md) was read. The native weight, real-gradient convention, and already proved kinetic reduction are those of [Native screen energy](native-screen-energy.md). The degree bound comes from the actual [clipped carrier](radial-screen-control.md).

Equations (1)–(15), the boundary argument, the averaged operator constants, and the weaker universal kinetic estimate passed the [independent review](native-radial-absorption-review.md).

## Scalar identity

Let \(V:M_{n,r}(\mathbb C)\to M_{n,s}(\mathbb C)\) be a complex Hilbert–Schmidt isometry, let \(1\le r\le s\le n\), and set

\[
\begin{aligned}
D_0&=nr,& \rho(Y)&=\|Y\|_{\rm HS},\\
\Omega&=\{Y:\|VY\|_{\rm op}<a\},&
u(Y)&=-\log\det\!\left(I_s-(VY)^*(VY)/a^2\right),\\
p&=2s,&w(Y)&=e^{-pu(Y)/2}\mathbf1_\Omega(Y).
\end{aligned}
\tag{1}
\]

All gradients and divergences use the \(2D_0\) real Euclidean coordinates. Let \(P\) be a nonzero homogeneous harmonic polynomial of total degree \(L\), possibly with values in a fixed finite fermion space. Assume \(D_0+L>1\). Define

\[
I_P=\int_\Omega w^2|P|^2\,dY,\qquad
\langle f\rangle_P=I_P^{-1}\int_\Omega w^2|P|^2f\,dY,
\qquad
\mathcal E_P=I_P^{-1}\int_\Omega|\nabla(wP)|^2\,dY.
\tag{2}
\]

Harmonicity gives the exact identity

\[
\mathcal E_P
=\frac{\int|P|^2|\nabla w|^2}{I_P}
=\frac{p^2}{4}\langle|\nabla u|^2\rangle_P.
\tag{3}
\]

Indeed, the other two terms in the expanded squared gradient are the real part of \(\int\nabla P\cdot\nabla(w^2\overline P)\), which vanishes after integration by parts because \(\Delta P=0\). The same computation holds after summing over fermion components.

For \(Y\ne0\), put \(F(Y)=Y/\rho(Y)^2\). Then

\[
\operatorname{div}F=\frac{2D_0-2}{\rho^2},
\qquad
F\cdot\nabla|P|^2=\frac{2L}{\rho^2}|P|^2.
\]

Integrating the divergence of \(F w^2|P|^2\) gives

\[
2(D_0+L-1)\langle\rho^{-2}\rangle_P
=p\langle F\cdot\nabla u\rangle_P.
\tag{4}
\]

Apply Cauchy–Schwarz to the right side, use \(|F|^2=\rho^{-2}\), and insert (3). With \(x=\langle\rho^{-2}\rangle_P\), the result is
\(2(D_0+L-1)x\le2\sqrt{\mathcal E_Px}\). Therefore

\[
\boxed{\qquad
\langle\rho^{-2}\rangle_P
\le\frac{\mathcal E_P}{(D_0+L-1)^2}.
\qquad}
\tag{5}
\]

The radius \(a\) need not equal one. Both sides of (5) have the same inverse-length-squared scaling.

## Boundary and origin

At the origin, \(P=O(\rho^L)\), \(u=O(\rho^2)\), and \(w\) is bounded and smooth. The inverse-radius integral has local radial exponent \(2D_0+2L-3\), so it is finite precisely under the sufficient condition \(D_0+L>1\) used here. The flux across a sphere of radius \(\epsilon\) is \(O(\epsilon^{2D_0+2L-2})\), which tends to zero. Thus (4) follows by first excluding that sphere and then letting \(\epsilon\downarrow0\).

At the outer boundary, \(\Omega\) is the bounded convex native matrix-ball section. Its determinant polynomial vanishes on the boundary. At \(p=2s\), \(w\) is its integer \(s\)-th power in the interior, and \(w^2\) and its first derivative vanish at the boundary. The native weight times the inverse-square barrier terms is integrable, as checked in the native-energy source. Since \(F\) is bounded away from the excluded origin, smooth interior approximation gives (3)–(4) without an outer boundary term. No extension of \(P\) beyond the native domain or Gaussian comparison is used.

## Radial derivative

Real radial homogeneity gives \(\partial_\rho P=LP/\rho\). Define the tangential derivative on Euclidean spheres by

\[
\nabla_{\rm ang}P
=\nabla P-\frac{LY}{\rho^2}P.
\]

The radial and tangential components are pointwise orthogonal, including for vector-valued \(P\). Hence, with the factor \(1/2\) used in the native charged reduction,

\[
\begin{aligned}
D_P&=\frac1{2I_P}\int w^2|\nabla P|^2
=D_{{\rm rad},P}+D_{{\rm ang},P},\\
D_{{\rm rad},P}
&=\frac{L^2}{2}\langle\rho^{-2}\rangle_P
\le\frac{L^2}{2(D_0+L-1)^2}\mathcal E_P,\\
D_{{\rm ang},P}
&=\frac1{2I_P}\int w^2|\nabla_{\rm ang}P|^2.
\end{aligned}
\tag{6}
\]

This is a derivative on the full \(2D_0-1\) dimensional Euclidean sphere. It is not only the derivative along the compact right flavor orbit.

On the actual charge range, take \(r=8q\), \(s=9q\), \(9q\le n\), and

\[
C_\lambda\le32nq^2,\qquad
L\le\frac{2C_\lambda}{n}\le64q^2,
\qquad
D_0=8nq\ge72q^2.
\tag{7}
\]

For every integer \(q\ge1\), these inequalities imply
\(D_0-L\ge8q^2\ge8\), hence \(L\le D_0-1\). In particular
\(L/(D_0+L-1)\le1/2\), including \(L=0\), and (6) yields

\[
D_{{\rm rad},P}\le\frac18\mathcal E_P.
\tag{8}
\]

The endpoint \(q=1\) is included: \(D_0\ge72\), \(L\le64\), so there is no singular low-dimensional exception.

## Operator form

Fix a finite-dimensional carrier \(E\) consisting of fermion-valued harmonic polynomials of the same total degree \(L\), and let \(P_g(Y):E\to\mathcal F\) denote its right-flavor-rotated evaluation map. Haar rotation preserves homogeneity and harmonicity. Use the averaged Gram \(\mathsf G\), kinetic form \(\mathsf K\), and polynomial-gradient form \(\mathsf D\) of [Native screen energy](native-screen-energy.md), equation (14). Define

\[
\begin{aligned}
\mathsf E&=4M\mathsf K,\\
\mathsf H&=\int_{U(r)}\int_\Omega
w^2\rho^{-2}P_g^*P_g\,dY\,dg,\\
\mathsf D_{\rm rad}&=\frac{L^2}{2}\mathsf H,\\
\mathsf D_{\rm ang}&=\frac12\int_{U(r)}\int_\Omega
w^2(\nabla_{\rm ang}P_g)^*(\nabla_{\rm ang}P_g)\,dY\,dg.
\end{aligned}
\tag{9}
\]

Applying the unnormalized scalar inequality (5) to \(P_gv\), for every \(g\) and every \(v\in E\), then averaging, gives exactly

\[
\mathsf H\le\frac{\mathsf E}{(D_0+L-1)^2},
\qquad
\mathsf D=\mathsf D_{\rm rad}+\mathsf D_{\rm ang},
\qquad
\mathsf D_{\rm rad}\le\frac18\mathsf E
\tag{10}
\]

on the hard-charge range (7). The last inequality does not result from choosing a density matrix. It is an operator quadratic-form inequality and remains valid after tensoring with any external Hilbert space.

For \(p=2s\), the already proved native reduction is

\[
\mathsf E\le2\left(\mathsf D+Q_a\mathsf G\right),
\qquad
Q_a=\frac{pns+(n+s)(nr+L)}{a^2}.
\]

Insert (10) and absorb \(\mathsf E/4\) to obtain

\[
\boxed{\qquad
\mathsf E\le\frac83
\left(\mathsf D_{\rm ang}+Q_a\mathsf G\right),
\qquad
\mathsf K\le\frac{2}{3M}
\left(\mathsf D_{\rm ang}+Q_a\mathsf G\right).
\qquad}
\tag{11}
\]

All coefficients include the real-gradient convention and the physical cross kinetic coefficient \(1/(4M)\).

## Universal kinetic estimate

A second radial integration gives a complete, weaker vertical kinetic bound for arbitrary complex Hilbert–Schmidt frames. This estimate needs no flavor averaging. Keep the same native weight and harmonic polynomial, and put \(Z=VY\), \(R=(I_s-Z^*Z/a^2)^{-1}\), \(T=\operatorname{Tr}(R-I_s)\), \(U=\operatorname{Tr}((R-I_s)R)\), and \(N=D_0+L\).

Euler integration of \(Yw^2|P|^2\) gives \(p\langle T\rangle_P=N\). Also \(Y\cdot\nabla T=2U\). Integrating the divergence of \(YT w^2|P|^2\) consequently gives

\[
\begin{aligned}
p\langle T\rangle_P&=N,\\
\langle U\rangle_P
&=p\langle T^2\rangle_P-N\langle T\rangle_P
=p\operatorname{Var}_P(T).
\end{aligned}
\tag{12}
\]

If \(t_j\ge0\) are the eigenvalues of \(R-I_s\), then \(U=\sum_j(t_j^2+t_j)\le T^2+T\). Insert (12) and absorb \(\langle U\rangle_P/p\). Moreover, isometric projection of the ambient determinant gradient gives \(|\nabla_Yu|^2\le4U/a^2\). Together with (3), these facts prove

\[
\boxed{\qquad
\langle U\rangle_P
\le\frac{N(N+p)}{p(p-1)},
\qquad
\mathcal E_P
\le\frac{pN(N+p)}{(p-1)a^2}.
\qquad}
\tag{13}
\]

The projection inequality follows directly from the ambient gradient \(2ZR/a^2\): its squared real norm is \(4\operatorname{Tr}(RZ^*ZR)/a^4=4U/a^2\), and the input gradient is its orthogonal projection onto the isometric image. Thus (13) does not assume invariance of the native weight under input color or flavor rotations.

These integrations are justified on the actual native section. Write \(g=\det(I_s-Z^*Z/a^2)\). Adjugate formulas show that \(g^pT^2\) and \(g^pU\) have bounded polynomial numerators times \(g^{p-2}\). Here \(p=2s\ge2\), so they are integrable on the bounded domain. The vector density \(YTg^p|P|^2\) has a factor \(g^{p-1}\) and vanishes at the outer boundary. At the origin \(T=O(\rho^2)\), so this integration introduces no singularity. Smooth interior approximation therefore proves (12) without a boundary term.

For a carrier of the same fixed degree \(L\), apply (13) to \(P_gv\) for every vector and every flavor rotation. Multiplying by its norm integral and averaging gives the genuine operator-relative estimate

\[
\boxed{\qquad
\mathsf K
\le\frac{pN(N+p)}{4M(p-1)a^2}\mathsf G.
\qquad}
\tag{14}
\]

It also holds for each unaveraged branch. It survives tensoring with an arbitrary external Hilbert space and congruence by the exact averaged Gram inverse square root. No lower estimate for a Gram eigenvalue enters the proof.

On the physical hard-charge range (7), \(N=8nq+L\le16nq\). Since \(n\ge9q\ge9\) and \(p=18q\), one also has \(N+p\le18nq\) and \(p/(p-1)\le9/8\). Using \(M\ge n\) in (14) yields the explicit bound

\[
\boxed{\qquad
\mathsf K\le\frac{81nq^2}{a^2}\mathsf G.
\qquad}
\tag{15}
\]

This bound is uniform over arbitrary complex Hilbert–Schmidt frames, including the actual Sylvester normal frame at each fixed base, and over the entire prescribed same-degree carrier. It controls the full vertical kinetic form, with an extra factor \(q\) relative to the desired hard-cutoff scale.

## Scope

The radius, determinant weight, and actual carrier are unchanged. No uniform lower bound for \(\mathsf G\) was used, and any subsequent congruence by \(\mathsf G^{-1/2}\) preserves these operator inequalities.

The remaining sufficient estimate is now
\(\mathsf D_{\rm ang}\le Cn^2q\,a^{-2}\mathsf G\) on the hard-charge range. Equation (11) does not establish it. The angular term includes directions changing the input matrix column space; a right flavor Casimir identity alone does not control those directions.

The universal estimate (15) gives a complete weaker vertical bound but does not remove this factor-\(q\) gap when the spectator rank grows.

The fixed homogeneous degree assumption is essential to the displayed Euler identities. No automatic extension to a direct sum of different degrees with off-diagonal Gram terms is asserted. This refinement supplies no corner-derivative, entropy, full interacting-energy, or thermal-limit conclusion.
