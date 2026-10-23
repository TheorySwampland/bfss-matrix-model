# SU(4) nonhomogeneous interface border

Date: 2026-10-23. Batch: 082. Status: the exact complete-child two-slot principal has a locally uniform selected finite border through its fine opening under the original conic derivative bounds. No eventual angular homogeneity of the incidence angle is required. The proof supplies the previously missing uniform free comparison for that scope, using the positive Born estimate and an energy bound for the massive derivative return. The finite obstruction is retained with a fixed reflected physical border. Its identification with square-integrable physical eigenvectors and the global SU(4) source pullback remain open. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Exact retained principal

Use precisely the complete coarse product, finite positive fine leaf and original angle in [massive connection Fredholm realization](su4-massive-connection-fredholm.md):

\[
L=H_3+T_y,\qquad l=e+T_{18},\qquad
T_{18}=-\tfrac12\Delta_{x,y},\qquad e>0,
\tag{1}
\]

\[
\mathbb P_\theta=
\begin{pmatrix}
L+UvU^*&UD\\
-DU^*&l+v+\gamma
\end{pmatrix},\qquad
v=\tfrac12|\nabla\theta|^2,\qquad
D=\nabla\theta\cdot\nabla+\tfrac12\Delta\theta.
\tag{2}
\]

The physical finite-leaf column \(U\) is globally cut before zero extension, and its cutoff equals one on the entire support of the coefficients in (2). The full original \(H_3\) remains in \(L\). The finite child and center Clifford fibers are complete. The positive mass \(\gamma\) belongs only to this already selected positive copy; the untouched fine child continuum and ground sector remain outside this elimination.

The actual assumptions on the angle are

\[
\theta\text{ bounded and smooth},\qquad
|\nabla\theta|\le C\rho^{-1},\qquad
|\Delta\theta|\le C\rho^{-2},\qquad
\rho=\langle x,y\rangle,
\tag{3}
\]

with derivative support in the admitted comparable cone and its fixed core. The constants can be large. These bounds are exactly those used in the preceding conic construction. No identity \(\theta=\theta(\omega)\) outside a sphere is imposed.

The older [coupled interface family](su4-coupled-interface-fredholm.md) supplies a reflected border once a uniformly selected free comparator is available. Its separated exterior angular construction is one such comparator under its angular-profile premise. The result below supplies a comparator for (3) itself, including the original fixed core. It therefore closes a concrete premise rather than repeating pointwise Fredholmness.

## Positive Born input

Write \(\zeta=z-e\), \(g=\sqrt v\), and let \(R_T^\pm(\zeta)=(T_{18}-\zeta\mp i0)^{-1}\) denote the ordinary selected free family. The new [positive Born threshold inverse](su4-positive-born-threshold-inverse.md) proves, for the actual \(v\) in (3),

\[
\boxed{
A_g^\pm(\zeta)=1+gR_T^\pm(\zeta)g
\quad\text{has a uniformly bounded inverse for }|\zeta|<\delta_0,
}
\tag{4}
\]

on each closed physical half-neighborhood. The inverse and its reflected adjoint are strongly continuous at zero. At zero the inverse is the positive form-selected one. The result uses nonnegativity, inverse-square decay, annular compactness of rescaled actual coefficients, and the stated exterior absence theorem in that note. It neither assumes a small \(C\) nor approximates the actual angle by a fixed angular function.

The external input is [Wong, Theorem 4.1 and the following exterior-regularity remark](https://ems.press/content/serial-article-files/42215): for the rescaled scalar potential, \(q_0=0\) and \(q_1=2v_\infty=O(|q|^{-2})\), so both constants in its positive-eigenvalue threshold vanish. The required local Hölder regularity near infinity follows from (3) by annular elliptic compactness of the rescaled angle. The possible singularity at the scaled origin is treated by the nonnegative Friedrichs form and Hardy's inequality before applying that exterior theorem. These are the precise hypotheses used by the Born input.

Only the unweighted coefficient result (4) is used below. The stronger exact-zero coefficient-weight estimate in the same note is not assigned to a positive-energy outgoing family.

## Massive derivative return

Set

\[
B_m(\zeta)=T_{18}+v+\gamma-\zeta,
\qquad
G(\zeta)=\bigl(g,D^*B_m(\zeta)^{-1/2}\bigr),
\qquad
J=\operatorname{diag}(1,-1).
\tag{5}
\]

Shrink \(\delta_0\) so that \(\operatorname{Re}\zeta<\gamma/2\). The second column is bounded from the fine Hilbert space into itself, and its coefficient depends holomorphically in norm on \(\zeta\). The massive inverse square root has its bounded \(L^2\to H^1\) realization, as in the preceding note.

Choose the same padded conic envelope \(w=\rho^{-1}\beta\), with \(\beta=1\) on the coefficient supports. Then

\[
G(\zeta)=wM(\zeta),\qquad
M(\zeta)=\bigl(\rho g,\rho D^*B_m(\zeta)^{-1/2}\bigr)
\tag{6}
\]

is an exact right factorization. The bounded row \(M\) is norm-holomorphic. Neither the derivative nor the square root is commuted through \(w\).

The needed new continuity is

\[
\boxed{
D R_T^\pm(\zeta)w
\longrightarrow D R_T(0)w
\quad\text{in operator norm as }\zeta\to0.
}
\tag{7}
\]

Here the zero operator is compact, as proved in the preceding note. To establish (7), take \(u_\zeta=R_T(\zeta)wf\). The accepted critical free estimate gives

\[
\|\rho^{-1}u_\zeta\|_2\le C\|f\|_2.
\tag{8}
\]

Let \(\chi_R\) vanish for \(\rho<R\), equal one for \(\rho>2R\), and obey its usual scaled derivative bounds. Put \(a_R=\rho^{-1}\chi_R\). The exact scalar energy identity gives

\[
\frac12\|\nabla(a_Ru_\zeta)\|_2^2
=\operatorname{Re}\zeta\,\|a_Ru_\zeta\|_2^2
+\operatorname{Re}\langle a_Ru_\zeta,a_Rwf\rangle
+\frac12\|(\nabla a_R)u_\zeta\|_2^2.
\tag{9}
\]

Bounded outer truncations justify the identity first for the nonreal response and then in the selected limit. The forcing obeys \(\|a_Rwf\|\le CR^{-2}\|f\|\). Also \(|\nabla a_R|\le C R^{-1}\rho^{-1}\) on its support. Equations (8)–(9), followed by the scalar product rule, therefore yield

\[
\|\rho^{-1}\mathbf1_{\rho>2R}\nabla u_\zeta\|_2
\le C\bigl(|\operatorname{Re}\zeta|^{1/2}+R^{-1}\bigr)\|f\|_2.
\tag{10}
\]

The actual bounds (3) give the derivative-return tail

\[
\boxed{
\|\mathbf1_{\rho>2R}D R_T^\pm(\zeta)w\|
\le C\bigl(|\operatorname{Re}\zeta|^{1/2}+R^{-1}\bigr).
}
\tag{11}
\]

No sign is required for a radial derivative of \(v\). In particular the proof does not insert the angular identity \(D=r^{-2}D_{\mathbb S}\).

On a fixed ball the free responses have a uniform local \(H^2\) bound, by their equation and (8). The selected free critical inverse and its reflected adjoint converge strongly. Local Rellich compactness therefore makes a scalar-localized response converge in operator norm into \(L^2\). Interpolation with the uniform local \(H^2\) bound gives local \(H^1\) operator-norm convergence. This handles the first derivative in \(D\). First fixing \(R\), then sending \(\zeta\to0\), and finally sending \(R\to\infty\) in (11) proves (7).

## Uniform free two-slot inverse

Define the complete free coefficient return

\[
\mathcal B_f(\zeta)=G^\sharp(\zeta)R_T(\zeta)G(\zeta),
\qquad
\mathcal F_f(\zeta)=1+\mathcal B_f(\zeta)J.
\tag{12}
\]

The lower row of \(\mathcal B_f\) is

\[
B_m(\zeta)^{-1/2}D R_T(\zeta)wM(\zeta).
\tag{13}
\]

It is compact at zero and norm continuous there by (7). Reflection gives the same conclusion for the upper-right entry. The sole potentially non-norm-continuous block is \(gR_Tg\), retained in (4).

Precondition (12) by the actual bounded diagonal

\[
P_g(\zeta)=\operatorname{diag}(A_g(\zeta)^{-1},1).
\tag{14}
\]

Then \(P_g\mathcal F_f=1+K_f\), where \(K_f(0)\) is compact and \(K_f(\zeta)\to K_f(0)\) in norm. For the upper-right term this uses strong convergence of \(A_g^{-1}\), uniform on the compact image of its adjacent norm-continuous derivative block. It does not require norm continuity of \(A_g^{-1}\) on the whole coefficient space.

There is no zero kernel. The complete free physical matrix is exactly

\[
\mathbb P_f-e=
\begin{pmatrix}T_{18}+v&D\\-D&T_{18}+v+\gamma\end{pmatrix}
=O_\theta^*(T_{18}\oplus T_{18})O_\theta+\gamma P_2,
\tag{15}
\]

where \(O_\theta\) is the actual pointwise real rotation. This identity is valid for a spatially varying \(\theta\), not only an angular one. Scalar radial weights commute with \(O_\theta\). The eighteen-dimensional Hardy inequality consequently gives

\[
\mathbb P_f-e\ge32|q|^{-2},\qquad q=(x,y).
\tag{16}
\]

A coefficient kernel reconstructs a selected pair \((u,w_m)\), with \(\rho^{-1}u\in H^1\) in the weighted form sense and \(w_m\in H^1\). Apply its homogeneous equation to a scalar cutoff supported in \(\rho<2R\), equal one in \(\rho<R\). The positive form of the cut field is exactly its localization error, bounded by

\[
C R^{-2}\|(u,w_m)\|^2_{R<\rho<2R}
\le C\|\rho^{-1}(u,w_m)\|^2_{R<\rho<2R}
\longrightarrow0.
\tag{17}
\]

The charge and ordinary kinetic forms of the smooth finite matrix (15) agree locally. Monotone compact localization, (16), and (17) imply \(u=w_m=0\). The coefficient reconstruction is injective, so the coefficient kernel is zero as well.

The index-zero result at zero and (14) now prove bounded invertibility of \(\mathcal F_f(0)\). Norm stability of \(1+K_f\), together with (4), gives

\[
\boxed{
\sup_{|z-e|<\delta_1}\|\mathcal F_f(z)^{-1}\|<\infty,
\qquad \delta_1>0,
}
\tag{18}
\]

on both closed physical half-neighborhoods. The selected inverse and its reflected adjoint are strongly continuous. The parent real interval is reduced only to this fixed neighborhood of the specified opening; no high-energy claim is made.

## One-envelope comparison with the full child

For a fixed reflected border it is useful to retain the single-envelope source coordinates, with their full bounded coefficient. Put

\[
C(z)=M(z-e)J M^\sharp(z-e),\qquad J_c=Uw,
\tag{19}
\]

\[
B_A(z)=J_c^*R_L(z)J_c,\qquad
B_0(z)=wR_T(z-e)w,
\qquad F_A=1+B_AC,\quad F_0=1+B_0C.
\tag{20}
\]

The coefficient \(C\) is bounded, norm-holomorphic, and reflected. It contains the entire massive derivative feedback, including the differentiated adjoint coefficients. The massive Schur operator of (2) is exactly

\[
S_A(z)=L-z+J_c C(z)J_c^*.
\tag{21}
\]

The two source coordinate choices have the bounded inverse identity

\[
\boxed{
F_0^{-1}=1-B_0M J\mathcal F_f^{-1}M^\sharp.
}
\tag{22}
\]

Thus (18), the uniform free critical sandwich, and the bounded row \(M\) supply a uniformly bounded, strongly and reflected-continuous \(F_0^{-1}\) near the opening. This step changes only the coefficient representation of the same exact Schur form. It does not normalize an original physical source Gram.

The existing complete-child conic comparison gives

\[
\Delta B(z)=B_A(z)-B_0(z)
\tag{23}
\]

compact and norm continuous on each selected side, retaining the original \(H_3\) ground state, every actual point channel and its full continuum. Therefore

\[
\boxed{
F_0^{-1}F_A
=1+F_0^{-1}\Delta B\,C
}
\tag{24}
\]

is identity plus a norm-continuous compact operator near the opening. The strong topology of \(F_0^{-1}\) suffices because \(\Delta B\) is compact. This is the actual local uniform Fredholm realization for (3), rather than a claim inferred from separate pointwise Fredholm tests.

## Fixed reflected physical border

At a real energy the full coefficient \(C(E)\) is self-adjoint. The common-kernel and symmetric-linearization argument of the coupled-interface note applies verbatim to

\[
\Lambda_A(z)=
\begin{pmatrix}-C(z)&1\\1&B_A(z)\end{pmatrix}.
\tag{25}
\]

For completeness, its kernel vectors are \((a,Ca)\). The kernel equation gives

\[
\operatorname{Im}\langle Ca,B_A^\pm Ca\rangle=0.
\]

The positive imaginary part of the complete coarse resolvent implies that the two selected kernels coincide. Reflection then identifies this kernel with the adjoint kernel of (25). This argument keeps every open coarse spectral fiber; no point branch is dropped.

At the opening choose smooth compactly supported fine tests \(Z_1\) that pair nondegenerately with the first coordinates of this finite kernel. They are actual test columns, not unproved eigenvectors. With \(Z=(Z_1,0)^{\mathsf T}\), the bordered operator

\[
\boxed{
\begin{pmatrix}\Lambda_A(z)&Z\\Z^*&0\end{pmatrix}
}
\tag{26}
\]

is invertible and locally uniformly bounded on both selected sides near \(z=e\). To obtain the local bound, precondition by the solved free linearization and the identity on the finite border. Equations (22)–(24) make the infinite correction norm continuous and compact. Strong convergence on the finite-dimensional test image makes the remaining columns norm continuous. The inverse of the resulting bounded matrix is norm continuous. Undoing the uniformly bounded preconditioner gives strong and reflected continuity of (26).

The physical border is fixed and reflected:

\[
G_c=J_c Z_1=UwZ_1,\qquad
\begin{pmatrix}
\mathbb P_\theta-z&-(G_c,0)^{\mathsf T}\\
-(G_c^*,0)&0
\end{pmatrix}.
\tag{27}
\]

The tests are compact in both center variables, and the physical section is cut before extension, so \(G_c\) has the required physical form regularity and spatial moments. Its finite diagonal is exactly zero. The source metric and every finite cross term are retained. Equation (27) is not identified with an orthogonal physical eigenprojection.

## Both physical forcing rows

Use outer-weighted complete coarse form spaces \(X_{c,-1}\), \(Y_{c,1}\), and the unweighted fine form \(H^1_{x,y}\), with its dual \(H^{-1}_{x,y}\). For actual sources \((f,g_m)\), the exact elimination is

\[
f_0=f-UD B_m(z-e)^{-1}g_m,
\qquad
u=R_L(z)(f_0-J_cCa+G_c c),
\tag{28}
\]

\[
w_m=B_m(z-e)^{-1}(g_m+DU^*u).
\tag{29}
\]

The original conic support gives \(UD B_m^{-1}:H^{-1}\to Y_{c,1}\), while \(DU^*:X_{c,-1}\to L^2\). These are the actual mixed maps of the coupled-interface construction, and no source is removed in (28)–(29). Combining them with (26) and the complete-product critical bound gives the locally uniform selected bordered map

\[
\boxed{
Y_{c,1}\oplus H^{-1}_{x,y}\oplus\mathbb C^m
\longrightarrow
X_{c,-1}\oplus H^1_{x,y}\oplus\mathbb C^m.
}
\tag{30}
\]

The inverse has selected strong and reflected continuity through the fine opening. Positive total-radius sources embed into the coarse source space used here. The output remains a critical coarse graph; no unweighted coarse bound is inferred.

The untouched fine sector is carried by its original complete product inverse. Once the whole matching positive band is extracted, its remaining ground and continuous component has the regular total-weight bound in [unpenalized fine product](su4-unpenalized-fine-product.md). No positive-source mass or invertible positive-source Gram is assigned to that component.

## Remaining physical kernel

Equations (18), (24), and (30) close uniform selected bordering of the exact complete-child two-slot principal for the documented nonhomogeneous conic angle. The decisive new input is a uniform positive Born inverse for that actual coefficient class, followed by the derivative-return estimate (11). Every full-child spectral channel, source cross term, massive feedback and reflected finite coordinate remains present.

The border preserves an unknown finite selected obstruction. It does not yet prove that its coarse component belongs to \(L^2\), replace the border by an orthogonal eigenspace projection, or identify this principal with the complete original \(H_4\) source network. The existing small positive kernel moment and the exact-zero weighted Born estimate are useful inputs, but neither supplies the missing full coupled regular source by itself. The original global source Gram, unpenalized kinetic incidence, both global residual legs and complete \(\Phi=-\Omega f\) convergence remain required for that identification.
