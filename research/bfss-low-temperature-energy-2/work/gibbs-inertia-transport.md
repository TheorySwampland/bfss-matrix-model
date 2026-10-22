# Gibbs inertia transport

The full-inertia hypervirial identity now extends to the actual finite-rank, positive-mass Gibbs state: all three previously isolated terms are absolutely summable, and the coordinate cutoff can be removed. A second exact result reorganizes its quantum correction. The density \(J_s^{-1}dX\), where \(J_s=\det(\mathcal I_X+s)^{1/2}\), turns the divergence of \(v_I=(\mathcal I_X+s)^{-1}X_I\) into \(9\operatorname{Tr}_{\rm ad}(\mathcal I_X+s)^{-1}\). The accompanying scalar kinetic potential has a positive part controlled by that same resolvent trace, hence by the existing actual-Gibbs estimate.

These results retain the full Yukawa operator, every quartic interaction, and the physical singlet Hilbert space. They do not yet give an integrable bound for the complete radius response: the momentum stress and the signed current of the geometric kinetic potential remain in the transformed identity. All finite-rank cutoff constants below may depend on \(N\) and \(s>0\); none is represented as a planar bound.

The [entry](../ENTRY.md) was reread in full. The current [interacting-response note](interacting-mass-response.md) supplies the already derived compact-core force identity and its pointwise obstructions. The [crowding theorem](eigenvalue-crowding.md) is used at its stated scope, without a new audit of its proof.

## Fixed-rank weighted estimate

Fix \(N\ge2\) and \(s>0\), write \(r=|X|\) in the full real coordinate space, and put

\[
H=T+U,\qquad T=-\frac{\Delta}{2N},\qquad
U=V+F+sW,\qquad W=\frac N2r^2.
\tag{1}
\]

The fermion space is finite dimensional and \(F\) is linear in \(X\). Thus \(\|F(X)\|\le d_Nr\) for a finite constant \(d_N\). Since \(V\ge0\),

\[
U(X)\ge c_{N,s}r^2-C_{N,s},
\qquad
c_{N,s}=\frac{Ns}{4}>0.
\tag{2}
\]

One can take \(C_{N,s}=d_N^2/(Ns)\). The precise value will not be used. The physical spectrum is discrete and its positive-temperature heat traces are finite by the prescribed positive-mass confinement.

Let \(\Psi\) be a normalized physical eigenvector, \(H\Psi=E\Psi\), and set \(h=1+E+C_{N,s}\ge1\), enlarging the constant if necessary. For every integer \(k\ge0\),

\[
\begin{aligned}
\int\langle r\rangle^{2k}|\Psi|^2\,dX
&\le A_{k,N,s}h^k,\\
\int\langle r\rangle^{2k}|\nabla\Psi|^2\,dX
&\le B_{k,N,s}h^{k+1},
\qquad \langle r\rangle=(1+r^2)^{1/2}.
\end{aligned}
\tag{3}
\]

Here and below the norm sums all fermion components. An elementary weighted IMS argument proves (3). For a real compactly supported multiplier \(f\), the eigenvalue equation gives

\[
\frac1{2N}\|\nabla(f\Psi)\|_2^2
+\langle f\Psi,Uf\Psi\rangle
=E\|f\Psi\|_2^2
+\frac1{2N}\int|\nabla f|^2|\Psi|^2.
\tag{4}
\]

Choose \(f_R=\langle r\rangle^k\chi(r/R)\), where \(\chi=1\) on \([0,1]\), is supported in \([0,2]\), and has fixed smooth derivative bounds. Then \(|\nabla f_R|^2\le C_k\langle r\rangle^{2k-2}\), uniformly for \(R\ge1\); for \(k=0\), use the bound \(C/R^2\). Combining (2) and (4), and assuming the \(k\)-th position moment already controlled, gives the \((k+1)\)-st position moment by Fatou's lemma. This begins with normalization. The gradient estimate follows from (4), dropping the positive quadratic term, and

\[
|f_R\nabla\Psi|^2
\le2|\nabla(f_R\Psi)|^2+2|\nabla f_R|^2|\Psi|^2.
\]

Taking \(R\to\infty\) completes the induction. This proof uses only a lower bound on the full matrix potential; it never replaces the Yukawa term by a positive interaction in the actual Hamiltonian.

For every \(\beta>0\), every polynomial in \(h\) is summable with weights \(e^{-\beta E}\). Indeed \(h^q e^{-\beta E}\le C_{\beta,q,N,s}e^{-\beta E/2}\). Hence all weighted position and gradient moments in (3) are finite in the actual Gibbs state, locally uniformly in \(\beta\in(0,\infty)\).

## Gibbs cutoff removal

Define \(B=(\mathcal I_X+s)^{-1}\), \(v_I=BX_I\), and \(S_v=(Dv+Dv^{\mathsf T})/2\). The inertia is a quadratic polynomial in \(X\), and \(\|B\|\le s^{-1}\). Differentiating the inverse matrix gives, at fixed \(N,s\),

\[
|v|\le C r,\qquad
|Dv|\le C\langle r\rangle^2,\qquad
|D^2v|\le C\langle r\rangle^3,\qquad
|D^3v|\le C\langle r\rangle^4.
\tag{5}
\]

These deliberately coarse polynomial bounds suffice for domains and cutoffs. In particular, \(|\Delta\operatorname{div}v|\le C\langle r\rangle^4\), and \(\|F(v)\|\le Cr\).

Let \(w_R=\chi(r/R)v\) and \(G_{w_R}=(w_R\cdot P+P\cdot w_R)/2\). Local elliptic regularity makes every eigenvector smooth, because the potential is a smooth finite matrix. Consequently \(G_{w_R}\Psi\) is a compactly supported smooth physical vector. The coefficients are gauge equivariant, so singlet support is preserved. Symmetry and \(H\Psi=E\Psi\) imply

\[
\langle\Psi,i[H,G_{w_R}]\Psi\rangle=0.
\tag{6}
\]

Using the compact-core identity gives

\[
2\langle\chi_R W\rangle_\Psi
=\frac1N\int(\nabla\Psi)^*S_{w_R}\nabla\Psi
-\frac1{4N}\langle\Delta\operatorname{div}w_R\rangle_\Psi
-\langle\chi_RF(v)\rangle_\Psi.
\tag{7}
\]

All cutoff errors vanish. In the kinetic term,

\[
S_{w_R}-\chi_RS_v
=\frac12\left[v(\nabla\chi_R)^{\mathsf T}
+(\nabla\chi_R)v^{\mathsf T}\right]
\]

is bounded by \(C\) on the annulus \(R\le r\le2R\), using the linear growth of \(v\). Its expectation is bounded by the ordinary kinetic tail. In the scalar term, the product-rule errors in \(\Delta\operatorname{div}(\chi_Rv)\) contain \(D^j\chi_R\,D^{3-j}v\), \(1\le j\le3\). By (5) their absolute values are at most \(C\langle r\rangle^2\) on that annulus. Position-moment tails control them. The main kinetic and scalar terms are respectively dominated by \(C\langle r\rangle^2|\nabla\Psi|^2\) and \(C\langle r\rangle^4|\Psi|^2\).

Equation (3) bounds the absolute value of every integrated term by \(C h^2\). We may therefore first remove \(R\) eigenstatewise and then sum, or use dominated convergence directly in the thermal sum. This proves the actual Gibbs identity

\[
\boxed{
2\langle W\rangle_{\beta,s}
=\frac1N\left\langle P^{\mathsf T}S_vP\right\rangle_{\beta,s}
-\frac1{4N}\left\langle\Delta\operatorname{div}v\right\rangle_{\beta,s}
-\langle F(v)\rangle_{\beta,s}.
}
\tag{8}
\]

The kinetic quantity is interpreted as its quadratic-form integral. Every term in (8) is separately absolutely finite at each fixed \(N,s,\beta>0\). No limit in rank or mass is used to obtain this statement.

## Exact geometric divergence

Use the real Lie bracket operator \(C_x y=-i[x,y]\) on traceless Hermitian colors, so \(C_x^{\mathsf T}=-C_x\). For an orthonormal basis \(e_a\),

\[
\sum_aC_{e_a}^2=-2N\,1,\qquad
\mathcal I_X=-\sum_I C_{X_I}^2.
\tag{9}
\]

Introduce the positive, self-adjoint linear map on color matrices

\[
\mathcal M(A)=-\sum_a C_{e_a}A C_{e_a},
\qquad
Q=\sum_I X_IX_I^{\mathsf T}.
\tag{10}
\]

Thus \(\mathcal I_X=\mathcal M(Q)\). Set

\[
\ell_s=\frac12\log\det(\mathcal I_X+s),\qquad
J_s=e^{\ell_s},\qquad
Q_{I,a}=C_{e_a}C_{X_I}+C_{X_I}C_{e_a}.
\tag{11}
\]

The determinant and traces here are on the \(N^2-1\) dimensional real color space. Direct differentiation gives

\[
\partial_{I,a}\mathcal I_X=-Q_{I,a},\qquad
\nabla_{X_I}\ell_s=\mathcal M(B)X_I.
\tag{12}
\]

Taking the divergence of \(v_I=BX_I\), one resolvent-derivative contraction vanishes because it is the trace of a symmetric matrix times a skew matrix. The remaining contraction is

\[
\operatorname{div}v
=9\operatorname{Tr}_{\rm ad}B
-\sum_I\operatorname{Tr}_{\rm ad}(B C_{X_I}C_{v_I})
=9\operatorname{Tr}_{\rm ad}B+v\cdot\nabla\ell_s.
\tag{13}
\]

The second equality follows also from (12). Therefore

\[
\boxed{\operatorname{div}(J_s^{-1}v)
=9J_s^{-1}\operatorname{Tr}_{\rm ad}B.}
\tag{14}
\]

This is an algebraic density identity on the full coordinate space. It neither identifies \(J_s\) with an orbit-volume Jacobian at positive \(s\) nor assumes that \(v\) is horizontal to gauge orbits.

The latter distinction is substantive. At \(N=3,s=1\), take

\[
X_1=\operatorname{diag}(1,0,-1),\qquad
X_2=\begin{pmatrix}0&1&0\\1&0&2\\0&2&0\end{pmatrix},
\qquad X_3=\cdots=X_9=0.
\]

Direct multiplication gives

\[
BX_1=
\begin{pmatrix}
71/201&0&-6/67\\
0&-10/67&0\\
-6/67&0&-41/201
\end{pmatrix},
\qquad BX_2=X_2/2.
\]

Therefore

\[
\sum_I-i[X_I,BX_I]
=\frac{12i}{67}(E_{13}-E_{31})\ne0.
\]

This is the gauge-orbit torque of \(v\). Gauge equivariance preserves singlets, but does not make the vector field horizontal. The transformation below is performed on the full physical Hilbert space and does not require horizontality.

## Half-density transform

Let \(d\mu_s=J_s^{-1}dX\), and define the unitary map

\[
(\mathcal U_s\Psi)(X)=J_s^{1/2}(X)\Psi(X):
L^2(dX)\longrightarrow L^2(d\mu_s).
\tag{15}
\]

Gauge invariance of \(J_s\) means that this transformation preserves the physical singlet space, including its original fermion factor. The weighted Laplacian and gradient adjoint are

\[
L_{\mu_s}=\Delta-\nabla\ell_s\cdot\nabla,\qquad
\nabla_{\mu_s}^*=-\nabla+\nabla\ell_s.
\tag{16}
\]

The complete transformed Hamiltonian and generator are

\[
\begin{aligned}
H'&=\mathcal U_sH\mathcal U_s^{-1}
=-\frac1{2N}L_{\mu_s}+U_{\ell_s}+V+F+sW,\\
U_{\ell_s}&=\frac1{4N}\Delta\ell_s
-\frac1{8N}|\nabla\ell_s|^2,\\
G'_v&=-i\left(v\cdot\nabla+\frac92\operatorname{Tr}_{\rm ad}B\right).
\end{aligned}
\tag{17}
\]

The new scalar potential is essential. Neither it nor the full Yukawa term has disappeared. Differentiation of (11) gives the explicit formula

\[
\begin{aligned}
\Delta\ell_s
&=18N\operatorname{Tr}_{\rm ad}B
-\frac12\sum_{I,a}\operatorname{Tr}_{\rm ad}(B Q_{I,a}B Q_{I,a}),\\
|\nabla\ell_s|^2
&=\operatorname{Tr}_{\rm ad}[Q\mathcal M(B)^2],\\
U_{\ell_s}
&=\frac92\operatorname{Tr}_{\rm ad}B
-\frac1{8N}\left[
\sum_{I,a}\operatorname{Tr}_{\rm ad}(B Q_{I,a}B Q_{I,a})
+\operatorname{Tr}_{\rm ad}(Q\mathcal M(B)^2)
\right].
\end{aligned}
\tag{18}
\]

Both terms in the square bracket are nonnegative: the first is a sum of traces of squares of \(B^{1/2}Q_{I,a}B^{1/2}\), and the second equals \(\sum_I|\mathcal M(B)X_I|^2\). Hence

\[
\boxed{(U_{\ell_s})_+\le\frac92\operatorname{Tr}_{\rm ad}B.}
\tag{19}
\]

This is a useful actual-state consequence. The crowding theorem gives

\[
\frac{\langle(U_{\ell_s})_+\rangle_{\beta,s}}{N^2}
\le\frac{9(N-1)}{2N^2s}
+18\sqrt3\,s^{-1/2}
\sqrt{\frac{\langle T_1\rangle_{\beta,s}}{N^2}}.
\tag{20}
\]

Combining with its stated thermal kinetic bound yields a mass-integrable planar envelope \(C_I s^{-3/4}\log(e/s)^{1/4}\) on a compact inverse-temperature interval, with the displayed subplanar \(1/s\) remainder. This controls the positive part of the geometric potential, not its negative part or its derivative along \(v\).

## Transformed joint identity

For any smooth vector field \(w\), let \(f=\operatorname{div}_{\mu_s}w\). Direct integration by parts on the transformed compact core gives

\[
i\left[-\frac1{2N}L_{\mu_s},
-i\left(w\cdot\nabla+\frac f2\right)\right]
=\frac1N\nabla_{\mu_s}^*S_w\nabla
-\frac1{4N}L_{\mu_s}f.
\tag{21}
\]

Apply this with \(w=v\), for which \(f=9\operatorname{Tr}_{\rm ad}B\), and retain all multiplication-potential currents. The compact-core identity becomes

\[
i[H',G'_v]
=\frac1N\nabla_{\mu_s}^*S_v\nabla
-\frac9{4N}L_{\mu_s}\operatorname{Tr}_{\rm ad}B
-v\cdot\nabla U_{\ell_s}
-2W-F(v).
\tag{22}
\]

The cutoff version uses \(w=\chi_Rv\), \(f=\chi_R9\operatorname{Tr}B+v\cdot\nabla\chi_R\), and \(S_w\), with no omitted boundary term. The weighted eigenfunction estimates already established apply after (15): \(\nabla(\mathcal U_s\Psi)=J_s^{1/2}(\nabla\Psi+\frac12\nabla\ell_s\,\Psi)\), and all extra coefficients and their derivatives have polynomial growth at fixed \(N,s\). Thus the same cutoff removal proves

\[
\boxed{
2\langle W\rangle_{\beta,s}
=\frac1N\left\langle\nabla_{\mu_s}^*S_v\nabla\right\rangle'
-\frac9{4N}\left\langle L_{\mu_s}\operatorname{Tr}_{\rm ad}B\right\rangle'
-\left\langle v\cdot\nabla U_{\ell_s}+F(v)\right\rangle'.
}
\tag{23}
\]

Primes mean the actual Gibbs state transformed by \(\mathcal U_s\), with exactly the same spectrum and partition function. Multiplication observables have identical expectations before and after the transform. Formula (23) is an improved joint identity: the complicated unweighted divergence has been replaced by a resolvent trace and an explicitly known scalar-potential current. The unfavorable Jacobian principal symbol is still present.

## Signed temperature response

Denote either complete virial combination on the right of (8) or (23) by \(\mathcal K_s\), interpreted as its thermal quadratic form. The eigenstate proof gives the stronger diagonal identity

\[
\langle\Psi_j,\mathcal K_s\Psi_j\rangle
=2\langle\Psi_j,W\Psi_j\rangle.
\tag{24}
\]

Polynomial heat summability permits arbitrary inverse-temperature differentiation. In particular, with \(\mathcal R_{N,s}(\beta)=N^{-2}\langle W\rangle_{\beta,s}\),

\[
\boxed{
2\,\partial_\beta[\beta\mathcal R_{N,s}(\beta)]
=\frac1{N^2}\left[
\langle\mathcal K_s\rangle_{\beta,s}
-\beta\operatorname{Cov}_{\beta,s}(H,\mathcal K_s)
\right].
}
\tag{25}
\]

The covariance here is the real diagonal thermal expression, justified by (24) and the same summability. Equation (25) preserves cancellations among all geometric, kinetic, and Yukawa terms. It provides no sign or mass-integrable bound for them.

There is a related limitation on using (14) as a source transformation. On the transformed compact core,

\[
\partial_sH'=W+[A_s,H'],
\qquad
A_s=(\partial_s\mathcal U_s)\mathcal U_s^{-1}
=\frac14\operatorname{Tr}_{\rm ad}B.
\tag{26}
\]

This follows by differentiating the complete similarity transform, including its scalar potential and changing Hilbert density. The commutator has zero eigenstate diagonal, after the same fixed-rank domain justification. Thus the physical mass source remains \(W\). The integrable estimate on \(\operatorname{Tr}B\) cannot replace it merely because the density transformation has that logarithmic derivative.

For the domain statement in this particular commutator, \(A_s\) is bounded at fixed rank and mass; its first and second derivatives have polynomial growth. The product rule \(H(A_s\Psi)=A_sH\Psi-N^{-1}\nabla A_s\cdot\nabla\Psi-(2N)^{-1}(\Delta A_s)\Psi\), together with (3) and cutoff approximation, places \(A_s\Psi\) in the operator domain. This justifies its zero diagonal without invoking a cyclic trace of two uncontrolled unbounded operators.

## Remaining estimate

The finite-rank analytic gap is closed: (8), (23), and their temperature derivatives are statements about the actual positive-mass singlet Gibbs state. The weighted-divergence cancellation also gives the integrable positive-potential estimate (20). What remains is a uniform bound on the whole right-hand side of (23), or on the signed expression (25), including the momentum stress and \(v\cdot\nabla U_{\ell_s}+F(v)\).

The existing pointwise Jacobian obstruction survives the density transformation because its principal symbol is unchanged. Dropping the negative squares in (18) before differentiating their current is not justified. A useful next estimate must retain those squares and the Yukawa current jointly, or control their Gibbs weight after localization; the current work has not proved such a bound.
