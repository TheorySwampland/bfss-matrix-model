# Creation polar screen

A nonlocal same-rank polar map removes an external representation without a source kernel. If the representation occurs in the \(q\)-fold adjoint tensor power, the map raises the original kinetic-plus-mass energy by at most \(mq(2\lfloor\log_2N\rfloor+1)\). Its number of trivial output labels is exactly the carrier dimension. Consequently its entropy allowance cancels the carrier normalization in the charged heat comparison when the actual sector relative entropy is retained.

The original quartic and signed Yukawa transport remains an explicit interaction cost. No estimate on that cost is asserted. A physical rank-two calculation also shows why the scalar creation-polynomial derivative identity cannot simply be applied to this carrier-valued construction.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [charged pointwise obstruction](charged-inertia-form28.md), and [earlier nonlocal projection](../work/nonlocal-singlet-projection.md) were read. Unlike that earlier tensor-rank map, the present map keeps rank fixed and has no projection kernel. Lacia and the existing heat-insertion collaborator reached the creation-row construction independently; the collaborator and its existing focused checker supplied and verified the explicit tree witness. Lacia derived the signed thermal accounting and checked the matrix-valued CCR test. The same existing collaborator performed the [sole complete source review](creation-polar-screen-review29.md), and the root investigator separately read the entire source. This is shared development followed by complete verification, not blind independent discovery.

## Oscillator and carrier

Fix \(N\ge2\), the original scalar mass \(m>0\), and a finite-dimensional irreducible unitary representation \(E\) for which \(E^*\) occurs in \((\mathfrak{sl}_N)^{\otimes q}\), with \(q\ge1\). Put \(d=N^2-1\) and \(J=\dim E\). The prescribed mass-\(N\), frequency-\(m\) annihilators and the original quadratic Hamiltonian are

\[
\begin{gathered}
a_{Ia}=\sqrt{\frac{Nm}{2}}\,x_I^a
       +\frac1{\sqrt{2Nm}}\partial_{x_I^a},
\qquad
a_{Ia}^\dagger=\sqrt{\frac{Nm}{2}}\,x_I^a
       -\frac1{\sqrt{2Nm}}\partial_{x_I^a},\\
Q=\sum_{I,a}a_{Ia}^\dagger a_{Ia},
\qquad H^0=T_N+M_{N,m}=m\left(Q+\frac{9d}{2}\right),\\
\mathcal H_E=
\left[\mathcal F_B(\mathbb C^{9d})\otimes\mathcal F_N\otimes E\right]^{SU(N)},
\qquad
\mathcal H_s=
\left[\mathcal F_B(\mathbb C^{9d})\otimes\mathcal F_N\right]^{SU(N)}.
\end{gathered}
\tag{1}
\]

The oscillator realization is unitary to the original Schrödinger realization. All nine matrices and all original fermions are retained. Gauge conjugation acts by a real orthogonal matrix on the color coordinates, so it acts on these creation operators by the same complexified adjoint representation. In Bargmann coordinates \(z\), creation is multiplication by \(z\). All pairings with \(E^*\) below are complex-bilinear evaluations, with no conjugation of the holomorphic variables.

## Short polynomial frame

There is an explicit tuple of five traceless complex matrices at which words of logarithmic length span \(\mathfrak{sl}_N\). Use the rooted binary tree with vertices \(1,\ldots,N\) and edges \(r\to2r\), \(r\to2r+1\) whenever the endpoint exists. Let \(L_0,L_1\) be its two downward shift matrices, \(U_0=L_0^{\mathsf T}\), \(U_1=L_1^{\mathsf T}\), and \(T_0=E_{11}-I/N\). All are traceless. For a vertex \(u\), let \(w_u\) be the downward word carrying \(e_1\) to \(e_u\); let \(v_v\) be the reverse upward word for vertex \(v\). With \(h=\lfloor\log_2N\rfloor\),

\[
w_u(T_0+I/N)v_v=E_{uv},
\qquad
\deg(w_uT_0v_v)\le2h+1,
\qquad
\deg(w_uv_v)\le2h.
\tag{2}
\]

The two terms of the left side are pure words, each homogeneous separately. The empty word is allowed; its traceless projection is zero and may be discarded. Applying \(P_0B=B-\operatorname{Tr}(B)I/N\), the values of at most \(2N^2\) such homogeneous word covariants span \(\mathfrak{sl}_N\). A complex witness is sufficient because Bargmann variables range over the full complexification of the original real color space. This is not a choice of a non-Hermitian physical configuration.

Tensor \(q\) of these covariants and apply a fixed equivariant surjection \((\mathfrak{sl}_N)^{\otimes q}\to E^*\). Their values span \(E^*\) at the witness. Select exactly \(J\) independent values there, and denote the resulting homogeneous covariants by \(P_j(z)\), \(1\le j\le J\). They satisfy

\[
\begin{gathered}
P_j(gzg^{-1})=P_j(z)\rho_E(g)^{-1},
\qquad d_j:=\deg P_j\le q(2h+1),\\
\det\begin{pmatrix}P_1(z)\\ \vdots\\ P_J(z)\end{pmatrix}
\not\equiv0,
\qquad
D:=\max_jd_j\le q(2\lfloor\log_2N\rfloor+1).
\end{gathered}
\tag{3}
\]

The determinant is taken in any fixed basis of \(E\). No bound on its condition number is asserted or needed for the quadratic result. Since each selected row was already homogeneous, there is no extra row count from homogenization. The unused four spatial matrix variables remain present in the source and target Hilbert spaces.

## Number-block polar map

On finite oscillator vectors define the creation row

\[
\mathsf T_E:\mathcal H_E\longrightarrow\mathcal H_s\otimes\mathbb C^J,
\qquad
(\mathsf T_Ef)_j=P_j(a^\dagger)f,
\qquad
A_{\rm anc}e_j=m(D-d_j)e_j\ge0.
\tag{4}
\]

The full fermion factor is unchanged. Covariance in (3) shows that every output component is an actual singlet. If the row vanishes, its Bargmann representative obeys \(P(z)f(z)=0\). The matrix \(P(z)\) is invertible on a nonempty open set, so every entire coefficient of \(f\) vanishes there and hence everywhere. This proves injectivity on every finite oscillator block, without an assumption on typical configurations.

Let \(\mathcal H_{E,\ell}\) be the finite-dimensional eigenspace of \(Q\) with eigenvalue \(\ell\). Write \(\mathsf T_\ell\) for the restriction of (4). Each output component has number \(\ell+d_j\), so

\[
\left(H_s^0\otimes I+I\otimes A_{\rm anc}\right)\mathsf T_\ell
=m\left(\ell+D+\frac{9d}{2}\right)\mathsf T_\ell,
\qquad
G_\ell:=\mathsf T_\ell^*\mathsf T_\ell>0.
\tag{5}
\]

Different source number blocks have orthogonal target ranges, both by their rowwise numbers and by (5). Define

\[
U_\ell=\mathsf T_\ell G_\ell^{-1/2},
\qquad
U=\bigoplus_{\ell\ge0}U_\ell,
\qquad
U^*U=I_{\mathcal H_E}.
\tag{6}
\]

This direct sum defines a bounded full isometry, even if the inverses \(G_\ell^{-1/2}\) are not uniformly bounded. It avoids assigning an unproved global domain to an unbounded polar factor. Equation (5) gives the exact quadratic-form identity

\[
\boxed{
\left(H_s^0\otimes I+I\otimes A_{\rm anc}\right)U
=U(H_E^0+mD).
}
\tag{7}
\]

The identity first holds on each number block and extends by the spectral theorem to the full quadratic form domain. In particular the map is nonlocal in Schrödinger coordinates. It is outside the external-carrier pointwise isometry class of the charged obstruction.

## Energy and entropy

For a density matrix \(\rho\) on \(\mathcal H_E\), put \(\tau=U\rho U^*\) and \(\sigma=\operatorname{Tr}_{\mathbb C^J}\tau\). Finite original quadratic energy implies finite source and target entropies through the oscillator trace and the finite fermion dimension. Araki–Lieb for the finite label factor and (7) give

\[
\boxed{\begin{aligned}
S(\tau)&=S(\rho),\qquad
S(\sigma)\ge S(\rho)-\log J,\\
\operatorname{Tr}\sigma H_s^0
&=\operatorname{Tr}\rho H_E^0
+mD-\operatorname{Tr}\tau A_{\rm anc}
\le\operatorname{Tr}\rho H_E^0+mD.
\end{aligned}}
\tag{8}
\]

Thus \(q=O(N)\) and \(\log\dim E=O(N)\) give allowances \(O_m(N\log N)\) and \(O(N)\). This is an unconditional statement about quadratic energy and entropy. It does not assert preservation of kinetic and mass energy separately.

For the original interaction \(\mathcal V=V_N+F_N\), initially restrict \(\rho\) to a finite oscillator range. Then the output also has finite oscillator range, so all interaction forms and cross terms below are finite. Define the signed transported interaction by

\[
\Delta\mathcal V
=U^*(\mathcal V_s\otimes I)U-\mathcal V_E
=G^{-1/2}\mathsf T_E^*(\mathcal V_s\otimes I)
 \mathsf T_EG^{-1/2}-\mathcal V_E .
\tag{9}
\]

Here \(G=\bigoplus_\ell G_\ell\), and the right side is evaluated only between the finitely many number blocks required for the displayed matrix elements. The quartic and linear multiplication operators change oscillator number by at most four and one, respectively. Formula (9) includes every normalization term; commuting \(\mathcal V\) through \(G^{-1/2}\) is not justified. An extension to other inputs is permitted whenever the original and transported interaction forms are separately finite. Finite quadratic mean alone is not such a justification.

Let \(\Gamma_E=e^{-\beta H_E}/Z_E\) be the actual multiplicity Gibbs state at the original mass and temperature. The ambient oscillator lower bound makes \(Z_E\) finite. For the finite-range \(\rho\), write \(S(\mathrm{label}\mid\mathrm{system})_\tau=S(\tau)-S(\sigma)\). The Gibbs relative-entropy identity and (8) give

\[
\boxed{\begin{aligned}
\log Z_E-\left[S(\sigma)-\beta\operatorname{Tr}\sigma H_s\right]
={}&D(\rho\Vert\Gamma_E)+\beta mD
-\beta\operatorname{Tr}\tau A_{\rm anc}\\
&+\beta\operatorname{Tr}\rho\Delta\mathcal V
+S(\mathrm{label}\mid\mathrm{system})_\tau .
\end{aligned}}
\tag{10}
\]

Both the actual quartic and the complete signed Yukawa term occur in \(\Delta\mathcal V\). There is no source-kernel selection term. The actual source may be a conditional corner state; no charged-Gibbs assumption is used in (10).

Since \(J=\dim E=:d_E\), the singlet variational principle yields the combined inequality

\[
\boxed{\begin{aligned}
\log\frac{Z_E}{d_E Z_s}-D(\rho\Vert\Gamma_E)
\le{}&\beta mD+\beta\operatorname{Tr}\rho\Delta\mathcal V
-\beta\operatorname{Tr}\tau A_{\rm anc}\\
&+S(\mathrm{label}\mid\mathrm{system})_\tau-\log d_E\\
\le{}&\beta mD+\beta\operatorname{Tr}\rho\Delta\mathcal V .
\end{aligned}}
\tag{11}
\]

Thus the row entropy cancels exactly against the carrier normalization already present in the charged term of the [complete rank comparison, (23)](../work/complete-defect-rank-comparison.md). Averaging (11) over actual sectors is legitimate when its displayed absolute interaction costs and the other terms are integrable; no such new interaction bound is proved here. For an actual Gibbs source one may first use its finite oscillator compressions, retaining the explicit \(D(\rho\Vert\Gamma_E)\). Passing to an unrestricted interacting input still requires the corresponding interaction-form control.

## Carrier-valued CCR test

Scalar creation-polynomial estimates have a positive normal-order expansion. That expansion reverses external indices for a carrier row, and its scalar derivative bound does not survive automatically. The following test belongs to the actual construction class.

Set \(N=2\), \(E=\mathrm{ad}\), and use the three linear covariant rows \(P_j(z)=Z_j\), \(1\le j\le3\), leaving all other spatial oscillators unchanged. They are generically independent and have \(D=1\). With a trace-orthonormal real adjoint basis and external indices \(a,b=1,2,3\), the exact CCR formulas are

\[
(\mathsf T_Ef)_j=\sum_a a_{ja}^\dagger f_a,
\qquad
G_{ab}=3\delta_{ab}+\sum_{j=1}^3 a_{jb}^\dagger a_{ja},
\qquad
\sum_i(\partial_i\mathsf T_E)^*(\partial_i\mathsf T_E)=3I_E .
\tag{12}
\]

The derivative is the formal polynomial derivative with respect to all creation variables; unused variables contribute zero. The operator \(G\) is positive and invertible on every finite number block by the generic-injectivity argument above. The normal-ordered second term in (12), considered as a matrix on the external carrier, is not positive.

For an explicit physical even test, let \(c_a^\dagger\) be the three adjoint fermion creators of one original complex species, let \(\Omega_F\) be the complete invariant exterior vacuum, and put \(\eta_c=\frac12\epsilon_{cab}c_a^\dagger c_b^\dagger\Omega_F\). These three normalized vectors form the even adjoint \(\Lambda^2(\mathrm{ad})\) of \(SU(2)\). With the complete bosonic vacuum \(\Omega_B\), set

\[
\Psi=\frac1{\sqrt6}\sum_{a,b,c}\epsilon_{abc}
\,a_{1a}^\dagger\Omega_B\otimes\eta_c\otimes e_b,
\qquad
\|\Psi\|=1,\qquad \Psi\in\mathcal H_E.
\tag{13}
\]

Invariance of \(\epsilon_{abc}\) proves exact gauge equivariance. The one-boson color and external adjoint are in their antisymmetric channel. On that channel, the second term in \(G\) is the color/external swap and has eigenvalue \(-1\). Hence

\[
\boxed{
G\Psi=2\Psi,\qquad
\sum_i\|(\partial_i\mathsf T_E)\Psi\|^2=3
>2=D\,\|\mathsf T_E\Psi\|^2 .
}
\tag{14}
\]

This disproves the direct scalar inequality with its scalar coefficient for an actual covariant injective frame and an even physical source, not for an unrelated matrix polynomial. It does not disprove a larger bound with useful dependence on \(q,N\), nor does a fixed-rank example establish an extensive large-rank transport cost.

The constructive output is the full isometry (6), the exact quadratic transport (7), and the actual-state combined free-entropy bound (11). They bypass the pointwise frame obstruction and the earlier projection-kernel issue. Their remaining decisive quantity is the signed original interaction in (9), together with its actual-state integrability. Neither oscillator-number transport nor the scalar CCR argument bounds it. No unrestricted high-charge heat estimate, combined leading rank-defect bound, rank amplification, or prescribed thermal limit is claimed.
