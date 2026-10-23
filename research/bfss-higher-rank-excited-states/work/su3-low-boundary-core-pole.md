# SU(3) low boundary core pole

Date: 2026-10-23. Batch: 093. Every unit-ball physical Dirichlet pole below \(M\) has a quantitatively nonzero residue in the direct boundary block of degree below \(L\), once \(L\ge256\sqrt{1+M}\). The total multiplicity of these poles is at least \(M/(256\pi)\) for \(M\ge2^{18}\), already from one fixed ordinary type. An exterior Dirichlet atom adds a residue of the same sign. At each such energy the scaled real-energy derivative of the actual low matching block has a positive limit as the height tends to zero. This rules out a monotone-decrease argument at finite height through these actual poles; it gives no physical eigenvalue or inverse bound.

The research [entry](../ENTRY.md) was read fully. Inputs used here are the accepted [core residue](su3-retained-core-residue.md), [invariant boundary frequency](su3-invariant-boundary-frequency.md), [collar lift](su3-evanescent-collar-lift.md), and exact full physical Poisson representation from [high boundary inverse](su3-high-boundary-inverse.md). The [exponential boundary return](su3-exponential-boundary-return.md) controls the high-mediated correction. The present note concerns the direct low block that remains. These new deductions await independent review.

## Every core level is high enough

Let \(H_{\Omega,D}\) be the full physical Dirichlet operator on \(\Omega=\{\rho<1\}\), with \(72\) bosonic coordinates, and write \(H=-\Delta/2+V+F\). For a physical Dirichlet form vector \(u\), integration of \(\operatorname{div}(X|u|^2)\) gives

\[
72\|u\|^2=-2\operatorname{Re}\langle u,X\cdot\nabla u\rangle
\le2\|u\|\,\|\nabla u\|.
\tag{1}
\]

Since \(V\ge0\) and \(F\ge-28\) on the unit ball, the actual operator obeys

\[
\boxed{H_{\Omega,D}\ge648-28=620.}
\tag{2}
\]

Thus every core Dirichlet level lies in the range of the accepted Rellich estimate. With
\(\mathcal E_\lambda=\ker(H_{\Omega,D}-\lambda)\) and
\(B_\lambda a=\frac12\partial_n a|_\Sigma\), it says

\[
\frac{\lambda}{2}\|a\|^2
\le\|B_\lambda a\|^2
\le\frac{3\lambda}{2}\|a\|^2,
\qquad a\in\mathcal E_\lambda.
\tag{3}
\]

The inequalities hold on the whole eigenspace, including its degeneracy.

## Actual conormal capture in the low block

Fix \(p=1+M\), an integer \(L\ge256\sqrt p\), and a core level \(\lambda\le M\). Write \(P_L\) for full spherical degrees \(\ell<L\), \(Q_L=1-P_L\). The finite collar construction extends to real \(z=\lambda\): only its free high-degree inverse is used before global completion, and that inverse remains coercive at a real energy. No inverse of \(H_{\Omega,D}-\lambda\) is taken.

For smooth physical \(h=Q_Lh\), its compact inner lift \(U_-(\lambda)h\) has trace \(h\) and actual source

\[
r_-(\lambda)h=(H-\lambda)U_-(\lambda)h,
\qquad
\|r_-(\lambda)h\|
\le2^{12}e^{-L/512}\|h\|.
\tag{4}
\]

Green's identity against \(a\in\mathcal E_\lambda\) now gives
\(\langle a,r_-(\lambda)h\rangle=\langle B_\lambda a,h\rangle\).
The \(L^2\) source bound, followed by density, proves the new actual conormal tail estimate

\[
\boxed{\|Q_LB_\lambda a\|
\le2^{12}e^{-L/512}\|a\|.}
\tag{5}
\]

For every level under consideration, (2) implies
\(L/256\ge\sqrt{1+M}\ge\sqrt{621}>24\). Hence
\(2^{24}e^{-L/256}<1\), and (3)--(5) yield

\[
\boxed{
\|P_LB_\lambda a\|^2
\ge\left(\frac{\lambda}{2}-2^{24}e^{-L/256}\right)\|a\|^2
\ge\frac{\lambda}{4}\|a\|^2.
}
\tag{6}
\]

Thus compression to the direct low boundary block loses neither the rank nor the leading size of any core residue below \(M\). The estimate is for actual core eigenvectors, not an arbitrary high-frequency boundary function.

## A physical pole count

Use the established normalized invariant harmonics \(Y_k\) of degree \(4k\), including constant \(Y_0\), and a unit coordinate-independent gauge-singlet fermion vector \(w\) in the ordinary type \((16,0,0,0)\). On the shell \(1/2<r<1\), define

\[
u_{n,k}(r\omega)
=2r^{-71/2}\sin\!\bigl(2\pi n(r-\tfrac12)\bigr)
Y_k(\omega)w,
\qquad n\ge1,\quad k\ge0,
\tag{7}
\]

and extend by zero. They are orthonormal actual physical Dirichlet form vectors. The extension need only be in the form domain; its derivative jump at \(r=1/2\) does not affect the variational argument.

After the unitary radial transformation, the angular centrifugal coefficient for degree \(\ell\) is
\(\bigl[(\ell+35)^2-\frac14\bigr]/(2r^2)\).
On the entire span of \(n\le n_0\), \(k\le K\), the literal bound \(\|V+F\|\le29\) therefore gives

\[
q_H[u]\le
\left[2\pi^2n_0^2+2(4K+35)^2+\frac{57}{2}\right]\|u\|^2.
\tag{8}
\]

The radial derivative form is diagonal in \(n\), the angular form separates the \(k\) sectors, and the remaining multiplier \(r^{-2}\) is bounded by four. The bounded physical matrix potential can mix all of these trial vectors. No invariant trial subspace under \(H\) is asserted or required.

For \(M\ge2^{18}\), choose

\[
n_0=\left\lfloor\frac{\sqrt M}{4\pi}\right\rfloor,
\qquad
K=\left\lfloor\frac{\sqrt M}{32}\right\rfloor.
\tag{9}
\]

The bracket in (8) is at most \(M/4+57/2\le M\). Also
\(n_0\ge\sqrt M/(8\pi)\) and \(K+1>\sqrt M/32\).
The physical min--max principle proves

\[
\boxed{
N_{\Omega,D}(M)
:=\dim\mathbf1_{(-\infty,M]}(H_{\Omega,D})
\ge n_0(K+1)\ge\frac{M}{256\pi}.
}
\tag{10}
\]

All these trial vectors lie in the same ordinary isotypic component. One may apply min--max within that reducing component. Thus (10) does not depend on adding higher ordinary labels; including the entire fermion carrier would only strengthen the multiplicity bound. The count in (10) is with multiplicity, not a claimed linear lower count of distinct energies.

## Residue in the fixed trace norm

Let \(\mathcal F_L=P_LL^2(\Sigma)_{\rm phys}\), which is finite dimensional, and let

\[
J_L=A_\Sigma^{-1/2}\big|_{\mathcal F_L},
\qquad A_\Sigma=(1-\Delta_\Sigma)^{1/2},
\qquad
D_L(z)=J_L^*\mathcal M(z)J_L,
\quad
\mathcal M=\Lambda_\Omega+\Lambda_{\rm ext}.
\tag{11}
\]

Here \(J_L\) is the isometric inclusion of \(\mathcal F_L\) into the fixed \(H^{1/2}\) trace space. Equation (11) is the normalized direct low block, before subtracting the already controlled high-mediated return.

The compact core contributes the exact residue

\[
C_\lambda C_\lambda^*,
\qquad C_\lambda=J_L^*B_\lambda,
\qquad
J_L^*\Lambda_\Omega(z)J_L
=\frac{C_\lambda C_\lambda^*}{z-\lambda}
+\text{a function holomorphic near }\lambda.
\tag{12}
\]

On degrees below \(L\), \(A_\Sigma\le L+35\le2L\). Consequently (6) gives

\[
\boxed{
C_\lambda^*C_\lambda
\ge\frac{\lambda}{8L}I_{\mathcal E_\lambda}.
}
\tag{13}
\]

The residue rank is exactly \(\dim\mathcal E_\lambda\). Summing these core residue ranks over \(\lambda\le M\) gives the lower count (10). Residue ranges at different energies need not be mutually orthogonal.

## Full exterior atom and finite-height slope

The same-sign statement can be made without assuming a real-axis exterior Poisson operator or a meromorphic continuation through its continuum. Put

\[
H_D=H_{\Omega,D}\oplus H_{{\rm ext},D},
\qquad
F_L=\mathcal P_D(-1)J_L,
\qquad
\mu_L(B)=F_L^*\mathbf1_B(H_D)F_L.
\tag{14}
\]

This is the actual two-sided Dirichlet operator and the actual negative-energy Poisson map. The matrix measure \(\mu_L\) is positive and finite, since \(F_L\) maps a finite-dimensional boundary space boundedly into the full physical bulk. Every exterior point branch and its continuum remain in it.

The established physical Poisson resolvent identity, with the two outward conormals, becomes

\[
D_L(z)=D_L(-1)-(z+1)F_L^*F_L
+(z+1)^2\int_{[0,\infty)}\frac{d\mu_L(t)}{z-t}.
\tag{15}
\]

At a core level \(\lambda\), the corresponding total Dirichlet atom is

\[
\boxed{
R_{L,\lambda}:=(\lambda+1)^2\mu_L(\{\lambda\})
=C_\lambda C_\lambda^*+R_{{\rm ext},L,\lambda}
\ge C_\lambda C_\lambda^*,
\qquad R_{{\rm ext},L,\lambda}\ge0.
}
\tag{16}
\]

The exterior term is zero if its Dirichlet operator has no atom at \(\lambda\). If it has an atom, its sign in \(\Lambda_\Omega+\Lambda_{\rm ext}\) is the same positive residue sign. It cannot cancel (12).

Because \(\mu_L\) is finite, differentiating (15) in the upper half-plane and using dominated convergence gives, in the finite matrix operator norm,

\[
\boxed{\begin{aligned}
\zeta[-\operatorname{Im}D_L(\lambda+i\zeta)]
&\longrightarrow R_{L,\lambda},\\
\zeta^2
\left.\partial_E\operatorname{Re}D_L(E+i\zeta)\right|_{E=\lambda}
&\longrightarrow R_{L,\lambda},
\qquad \zeta\downarrow0.
\end{aligned}}
\tag{17}
\]

For the derivative, the first two differentiated terms in (15), after multiplication by \(\zeta^2\), vanish. In the last term, the factor
\(-\zeta^2(\lambda+i\zeta+1)^2/(\lambda+i\zeta-t)^2\)
tends to \((\lambda+1)^2\) at \(t=\lambda\) and to zero elsewhere, and is bounded by a fixed \(\lambda\)-dependent constant. The atom formula in (16) follows directly from the negative-energy Poisson coefficient of an actual Dirichlet eigenvector. No density or gap assumption on the exterior spectral measure is used.

For any fixed \(v\in\mathcal F_L\) with \(C_\lambda^*v\ne0\), the second limit in (17) is strictly positive on \(v\). Thus the real part of the actual direct low block increases in that direction at \(E=\lambda\) for sufficiently small positive height. A monotone-decrease premise through all physical core poles is false. This is a fixed-\(M,L,\lambda\) limit: no convergence rate, uniform active-height statement, or control between the poles is claimed.

## Limit of the spectral-flow route

The direct low block contains at least the full core atom multiplicity in (10), with the quantitative normalized residue (13). These core atoms remain visible in the direct low block used by the high-frequency elimination. The full exterior adds a positive atom when one is present, and may also add arbitrary continuous spectral variation. For the full matching map, the assertion is the atom limit (17), not a meromorphic continuation or an isolated-pole assertion through the exterior continuum.

A pole of the matching map is not a pole of the matched physical inverse. The inverse can instead vanish on its pole range; the previously established [matched conormal response](su3-matched-conormal-response.md) already realizes that distinction with actual physical sources. No physical eigenstate follows from (10), (13), or (17).

On a real interval avoiding core poles, the core alone has the usual decreasing Hermitian Dirichlet-to-Neumann family. The full exterior has no established real-axis Hermitian family across its continuum, and its upper-half-plane compression has the actual positive slopes in (17). Therefore core pole counting and the negative-imaginary identity do not supply the missing smallest-singular-value bound for \(D_L(E+i\zeta)\), nor for its high-frequency Schur correction. A quantitative estimate for the coupled exterior response remains necessary.
