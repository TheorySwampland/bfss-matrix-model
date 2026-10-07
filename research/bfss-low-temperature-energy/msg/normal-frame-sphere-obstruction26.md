# Normal frame sphere obstruction

A balanced two-block tuple gives a concrete obstruction to replacing the word frame's normal derivative cost by a strong-gap term of order \(N\) plus a weak-gap term without that rank factor. The true normal fiber has order \(N^2\) real directions, and its complex coordinates carry the same residual circle charge. Sphere Poincaré forces that many derivatives in any covariant pointwise isometry into scalar labels.

The total-derivative lower bound applies to every such isometry. A normal-component lower bound additionally requires an upper bound for its Berry connection. The established population and sampled word frames have precisely that upper bound, so their normal derivative retains order \(N/\lambda_1\) on this family. An arbitrary isometry is not covered by this last inference: its Berry part may carry more of the variation.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The root requested a bounded test of a refined weak-inertia normal estimate. Lacia derived the explicit tuple, normal sphere, inertia comparison, and Poincaré obstruction below; the root requested this record. The [normal word derivative](unitary-word-normal-derivative25.md) and [polynomial word frame](polynomial-word-charge-heat25.md) supply the established Berry inputs. The [one weak inertia proof](one-weak-inertia-heat25.md) supplies the surrounding physical two-block geometry and Hardy context, although the normal space and spectral estimates used here are calculated explicitly. The same existing focused reviewer checked the complete source, all 19 numbered displays, and their scope; the [sole review](normal-frame-sphere-obstruction-review26.md) records that audit.

## Actual base

Let \(N=2n+1\ge3\), \(p=n\), and \(q=n+1\). For an integer \(r\ge1\), write \(J_i^{(r)}\) for the Hermitian spin-\((r-1)/2\) matrices with

\[
[J_i^{(r)},J_j^{(r)}]=i\epsilon_{ijk}J_k^{(r)},
\qquad
\sum_{i=1}^3(J_i^{(r)})^2
=\frac{r^2-1}{4}I_r.
\tag{1}
\]

These conventions can be fixed directly on the basis indexed by \(m=-j,-j+1,\ldots,j\), where \(j=(r-1)/2\): \(J_3|m\rangle=m|m\rangle\), \(J_+|m\rangle=\sqrt{(j-m)(j+m+1)}|m+1\rangle\), \(J_-=J_+^*\), and \(J_1=(J_++J_-)/2\), \(J_2=(J_+-J_-)/(2i)\). Each matrix is traceless and has operator norm \(j\).

Use the original nine BFSS spatial matrices and set

\[
B_i=\operatorname{diag}(J_i^{(p)},J_i^{(q)})
\quad(i=1,2,3),
\qquad
B_4=\cdots=B_9=0,
\qquad
\max_I\|B_I\|_{\mathrm{op}}=\frac{N-1}{4}.
\tag{2}
\]

This is an actual center-of-mass-removed bosonic configuration, with no modification of the Hamiltonian. Its squared radius is exactly \(\sum_I\operatorname{Tr}B_I^2=[p(p^2-1)+q(q^2-1)]/4=N(N^2-1)/16\).

The inertia \(\mathcal I_B=\sum_I\operatorname{ad}_{B_I}^2\) is the SU(2) Casimir on each matrix block. On \(\operatorname{End}\mathbb C^r\), the spins are \(0,1,\ldots,r-1\). On \(\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), the spins are \(1/2,3/2,\ldots,n-1/2\), and the opposite cross block is its dual. For completeness, these decompositions follow from the elementary character identity \(\chi_j\chi_k=\sum_{\ell=|j-k|}^{j+k}\chi_\ell\), in steps of one, where \(\chi_j(z)=\sum_{m=-j}^jz^m\). Comparing the highest remaining weight successively gives the stated irreducible summands, whose Casimir is \(\ell(\ell+1)\). Therefore, on traceless matrices,

\[
\ker\mathcal I_B=\mathbb C t,
\qquad
\lambda_2(B)=G:=\frac34,
\qquad
t=
\begin{pmatrix}
\sqrt{\frac q{pN}}I_p&0\\
0&-\sqrt{\frac p{qN}}I_q
\end{pmatrix},
\qquad
\|t\|_{\mathrm{HS}}=1.
\tag{3}
\]

The gap between the two eigenvalues of \(t\) is
\(\kappa=\sqrt{N/(pq)}\). The two SU(2) blocks are irreducible and inequivalent, so the full commutant is exactly the two block scalars.

## Full physical normal fiber

Let \(\mathcal E_B\) be the space of nine-tuples of Hermitian cross-block matrices satisfying

\[
Y_I=
\begin{pmatrix}0&Z_I\\ Z_I^*&0\end{pmatrix},
\qquad
\sum_{I=1}^9[B_I,Y_I]=0,
\qquad
\rho^2=\sum_I\|Y_I\|_{\mathrm{HS}}^2
=2\sum_I\|Z_I\|_{\mathrm{HS}}^2.
\tag{4}
\]

This is the actual normal space to the regular two-block locus at \(B\). Block-diagonal variations are tangent and orthogonal to these cross variations. The remaining tangent space consists of the cross gauge orbit \((i[K,B_I])_I\); orthogonality to it is exactly the constraint in (4). The cross orbit map is injective because the cross inertia has gap \(G\). Its adjoint is surjective, also as a complex map on upper cross blocks. Thus

\[
\dim_{\mathbb C}\mathcal E_B=9pq-pq=8pq,
\qquad
\dim_{\mathbb R}\mathcal E_B=16pq.
\tag{5}
\]

Here the complex structure acts on the upper blocks \(Z_I\), with the lower blocks determined by Hermiticity. The factor \(\sqrt2\) in those complex coordinates gives the original Euclidean norm \(\rho\). All nine spatial directions are retained; the six vanishing base matrices still contribute their full cross normal coordinates.

For every \(Y\in\mathcal E_B\) with \(0<\rho\le\sqrt G/8\), put \(X=B+Y\) and \(a_\rho=\kappa^2\rho^2\). Then

\[
\boxed{
\frac{a_\rho}{2}\le\lambda_1(X)\le a_\rho,
\qquad
\lambda_2(X)\ge\frac{9G}{16}.
}
\tag{6}
\]

These estimates hold on the entire normal sphere, not merely on selected normal directions.

To prove them, write \(L_Xu=([X_I,u])_I\), so \(L_X^*L_X=\mathcal I_X\) and \(\|L_Y\|\le2\rho\). The constraint in (4), together with \([B_I,t]=0\), gives
\(\sum_I[B_I,[Y_I,t]]=[\sum_I[B_I,Y_I],t]=0\). Hence

\[
\mathcal I_Xt=\mathcal I_Yt,
\qquad
\|L_Yt\|^2=\kappa^2\rho^2=a_\rho,
\qquad
\|P_{t^\perp}\mathcal I_Xt\|\le2\kappa\rho^2.
\tag{7}
\]

On \(t^\perp\), \(\|L_Bu\|\ge\sqrt G\|u\|\), so the compression of \(\mathcal I_X\) is at least
\(d_\rho=(\sqrt G-2\rho)^2\ge G/4\). For \(z=\alpha t+u\), \(u\perp t\), Young's inequality therefore gives

\[
\begin{aligned}
\langle z,\mathcal I_Xz\rangle
&\ge
\left(a_\rho-\frac{8\kappa^2\rho^4}{d_\rho}\right)|\alpha|^2
+\frac{d_\rho}{2}\|u\|^2\\
&\ge\frac{a_\rho}{2}\bigl(|\alpha|^2+\|u\|^2\bigr).
\end{aligned}
\tag{8}
\]

Indeed \(\rho^2\le G/64\) makes \(8\kappa^2\rho^4/d_\rho\le a_\rho/2\). Also \(\kappa^2\le2\), so \(a_\rho\le G/32\le d_\rho\). Testing \(t\) proves the upper bound in (6). Finally, singular-value perturbation gives \(\sqrt{\lambda_2(X)}\ge\sqrt G-2\rho\ge3\sqrt G/4\), proving its remaining assertion.

In particular every point on this nonzero normal sphere is irreducible. Also \(\max_I\|X_I\|_{\mathrm{op}}\le(N-1)/4+\rho<N\). No singular point of a word frame occurs on the sphere.

## Universal total derivative

The stabilizer circle of the base is

\[
h_\phi=\exp(i\phi t/\kappa)
=\operatorname{diag}(e^{iq\phi/N}I_p,e^{-ip\phi/N}I_q).
\qquad
h_\phi B h_\phi^*=B,
\quad
Z_I\longmapsto e^{i\phi}Z_I.
\tag{9}
\]

It lies in \(SU(N)\); \(h_{2\pi}\) is central, so its conjugation action has period \(2\pi\). Choose a fixed Hilbert–Schmidt unit vector
\(\zeta\in\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), viewed as a traceless complex matrix. It has the same circle weight \(e^{i\phi}\).

Let \(W(X)\) be any smooth pointwise isometry from the external adjoint matrix fiber, or from all of \(\mathcal M_N\), into a Hilbert space of scalar labels. Assume its physical covariance is

\[
W(hXh^*)\operatorname{Ad}_h=W(X),
\qquad
W(X)^*W(X)=I.
\tag{10}
\]

The target labels have trivial gauge action, as required when each output coefficient is an ordinary singlet. Suppose the frame is defined on a neighborhood of the entire sphere
\(\mathbb S_\rho(\mathcal E_B)\). This holds for the word frames used below by (6).

The Hilbert-valued function \(f(Y)=W(B+Y)\zeta\) has norm one and obeys
\(f(e^{i\phi}Y)=e^{-i\phi}f(Y)\). Its sphere mean is zero. Sphere Poincaré, whose first positive eigenvalue on a radius-\(\rho\) sphere in an \(m\)-dimensional real Euclidean space is \((m-1)/\rho^2\), consequently gives, with normalized surface measure,

\[
\boxed{
\int_{\mathbb S_\rho(\mathcal E_B)}
\sum_{\alpha=1}^{9(N^2-1)}
\|(\partial_{x_\alpha}W)(B+Y)\zeta\|^2\,d\sigma(Y)
\ge\frac{16pq-1}{\rho^2}.
}
\tag{11}
\]

The intrinsic sphere derivative is bounded by the derivative in the fixed normal space, which is bounded by the full physical Cartesian derivative on the left. The Hilbert-valued version follows by applying scalar Poincaré to components and summing; it also applies to countably many labels when the displayed energy is finite.

Equation (11) alone is a total-derivative statement. For

\[
A_\alpha=W^*\partial_\alpha W,
\qquad
D_\alpha=(I-WW^*)\partial_\alpha W,
\qquad
\partial_\alpha W=WA_\alpha+D_\alpha,
\]

\[
\sum_\alpha\|(\partial_\alpha W)\zeta\|^2
=\sum_\alpha\|A_\alpha\zeta\|^2
+\sum_\alpha\|D_\alpha\zeta\|^2,
\tag{12}
\]

the two terms are orthogonal. A lower bound for the second term therefore requires an upper bound for the first. No such upper bound is asserted for an arbitrary covariant isometry.

## Word Berry allowance

For the population or sampled word frame, choose fixed parameters on this sphere:

\[
R=N,\qquad
g_{\mathrm w}=\frac{a_\rho}{4}
=\frac{N\rho^2}{N^2-1},
\qquad
s=1,\qquad
P=100(2+N+s+R+R^{-1}+g_{\mathrm w}+g_{\mathrm w}^{-1}).
\tag{13}
\]

Equation (6) puts the entire sphere strictly inside \(\Omega_{R,g_{\mathrm w}}\). Thus the fixed word family and a single successful sampled list from the polynomial-word theorem are smooth and isometric on a neighborhood of the sphere. The words and sample are not reselected as \(Y\) varies.

Use the established even length \(L=2\lceil20\delta^{-1}\log P\rceil\), where \(\delta=\sin^2(1)g_{\mathrm w}/(36R^2)\), and set \(M=L/2\). For the finite Lie coefficient \(C_M=\sum_{j=0}^{M-1}\Phi^j\mu\), the normal-word estimate and the cap commutator comparison imply

\[
C_MC_M^*
\le\frac{(I-\Phi)^{-1}}{36R^2}
\le\frac1{\sin^2(1)}\mathcal I_X^{-1}
\quad\text{on the traceless color space}.
\tag{14}
\]

The inverse in the last expression exists everywhere on the sphere. The first inequality follows from \(\mu\mu^*\le(I-\Phi)/(36R^2)\) and positivity of the lazy channel; the second uses
\(I-\Phi\ge\sin^2(1)\mathcal I_X/(36R^2)\) and inverse order. The Lie algebra is identified with traceless Hermitian matrices by multiplication by \(i\).

Let \(t_a\) be an orthonormal Hermitian inertia eigenbasis at \(X\). For any unit traceless \(\zeta\), the coefficient inequality (14), the elementary bound \(\|\operatorname{ad}_{t_1}\|^2\le2\), and the exact adjoint Casimir identity \(\sum_a\|[t_a,\zeta]\|^2=2N\) give

\[
\begin{aligned}
\sum_\alpha\|[C_{M,\alpha},\zeta]\|^2
&\le\frac1{\sin^2(1)}
\sum_a\frac{\|[t_a,\zeta]\|^2}{\lambda_a(X)}\\
&\le\frac1{\sin^2(1)}
\left(\frac2{\lambda_1(X)}+\frac{2N}{\lambda_2(X)}\right)
\le\frac{38}{25}\frac N{\rho^2}.
\end{aligned}
\tag{15}
\]

For the last bound, (6) gives \(2/\lambda_1\le4pq/(N\rho^2)\le N/\rho^2\), while \(\lambda_2\ge9G/16\) and \(\rho^2\le G/64\) give \(2N/\lambda_2\le N/(18\rho^2)\). Finally \(\sin1\ge5/6\). This is the desired spectral refinement of the Lie term; it is fully compatible with the obstruction below.

The established population connection is
\(A_\alpha=-\operatorname{ad}_{C_{M,\alpha}}+E_\alpha\), with derivative-row error at most \(e\le2P^{-6}\). The sampled connection has the same Lie part with row error at most \(e+P^{-80}\). Both are at most one. Therefore (15) and the two-term squared-norm estimate imply, for either frame,

\[
\boxed{
\sum_\alpha\|A_\alpha\zeta\|^2
\le\frac{76}{25}\frac N{\rho^2}+2
\le4\frac N{\rho^2}.
}
\tag{16}
\]

The last inequality uses \(N\ge3\) and \(\rho^2<1\). The sampled estimate uses the single uniform sample on \(\Omega_{R,g_{\mathrm w}}\), so it holds at every point of the sphere with the same label space. These word formulas use the full matrix analysis frame; restricting it to the adjoint compresses its Berry connection and can only increase its normal component, so the conclusion below also holds for that restriction.

## Normal obstruction

Combining (11), (12), and (16) yields the genuine normal-component lower bound for these population and sampled word frames:

\[
\boxed{
\int_{\mathbb S_\rho(\mathcal E_B)}
\sum_\alpha\|D_\alpha(B+Y)\zeta\|^2\,d\sigma(Y)
\ge\frac{16pq-1-4N}{\rho^2}
=\frac{4N^2-4N-5}{\rho^2}
\ge\frac{2N^2}{\rho^2}.
}
\tag{17}
\]

This holds for every fixed unit cross vector \(\zeta\). In particular some point of the sphere has normal derivative at least the last quantity. Since \(\lambda_1\) lies between \(\kappa^2\rho^2/2\) and \(\kappa^2\rho^2\), this is order \(N/\lambda_1\), rather than order \(1/\lambda_1\).

The failure of a proposed polynomial-logarithmic replacement is quantitative. Fix any \(\rho\in(0,\sqrt G/8]\) independently of odd \(N\), and let \(u,v\ge0\) be any fixed exponents. Suppose a finite constant \(C\), independent of \(N\) and \(Y\), gave the uniform word-normal row bound

\[
\sum_\alpha D_\alpha(X)^*D_\alpha(X)
\le C\left[
\frac N G(\log P)^u
+\frac1{\lambda_1(X)}(\log P)^v
\right]I
\quad
\text{on every sphere in this family}.
\tag{18}
\]

The explicit parameters (13) satisfy
\(200N\le P\le100(4+\rho^{-2})N\).
Averaging (18), using (6), and comparing with (17) would force

\[
2N
\le C\left[
\frac{\rho^2}{G}(\log P)^u
+\frac12(\log P)^v
\right].
\tag{19}
\]

This is false for all sufficiently large odd \(N\), because \(\log P=\log N+O_\rho(1)\). Thus no fixed powers of the logarithm repair the missing rank factor. In particular, a strong-gap term \(N\log P/G\) plus a weak-gap term \(\operatorname{polylog}(P)/\lambda_1\) cannot hold uniformly for these frames. There is only one weak direction here; an estimate asserted uniformly for one or two weak directions would already fail on this subfamily.

## Scope

The tuple and normal sphere use the original BFSS bosonic coordinates. The operator-row obstruction survives tensoring with the entire physical fermion fiber; testing an allowed fiber vector introduces no fermion truncation. Equation (11) is universal for smooth covariant pointwise isometries into scalar labels on this sphere. Equation (17) is restricted to frames with the established Berry upper bound, including the population and sampled word frames. The total-derivative lower bound cannot by itself establish (17) for an arbitrary isometry with an uncontrolled connection.

This is a pointwise frame obstruction, not a Gibbs heat lower bound or a failure of a charged-to-singlet comparison. The explicit SU(2) base has radius of order \(N^{3/2}\); no assertion of thermal prevalence is made. Radial mass allowances, localization, different physical constructions, and weighted Hardy absorption remain available.

In particular the normal codimension is \(16pq\), precisely the large dimension used by the two-block Hardy form estimate. That form estimate can absorb a singular pointwise cost which fails the proposed normal-row bound. The present result neither obstructs the root's alternative seed-factorization construction nor ends the higher-block heat route. It proves no unrestricted heat comparison, thermal limit, regulator-removal limit, or low-temperature coefficient.
