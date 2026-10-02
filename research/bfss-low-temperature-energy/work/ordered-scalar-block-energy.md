# Ordered scalar block energy

An ordered gap in one matrix gives a global quadratic estimate for the scalar fermion minimum under a two-block cross perturbation. The exact nonlinear quartic has a separate signed curvature term. On an aggregate Hilbert--Schmidt cap, that term has an explicit envelope in the square root of the internal potential. The resulting estimate applies to the actual scalar form in the ordered oblique coordinates, with its complete kinetic form retained. It is not a fast heat theorem or a comparison with unchanged canonical child Hamiltonians.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) fix the normalization. The scalar fermion identity is from the [scalar heat reduction](scalar-fermion-heat-reduction.md#instantaneous-fermion-trace), the trace-norm argument extends the [rank-two scalar source](su2-scalar-heat.md#trace-norm-block-lemma), and the actual coordinate and kinetic form are from [ordered oblique block kinetic form](ordered-oblique-block-kinetic.md). The cap considered here is the one supplied by the [spectral coarea split](spectral-coarea-split.md#ambient-scale).

All thirty-three equations, the sharp cross-quartic constant, and the compact-core scope passed the [independent review](ordered-scalar-block-energy-review.md).

## Ordered decomposition

Let \(N=p+q\), with \(p,q\ge1\), and write

\[
B_I=B_I^+\oplus B_I^-,
\qquad
Y_I=\begin{pmatrix}0&Z_I\\Z_I^*&0\end{pmatrix},
\qquad X_I=B_I+Y_I,
\tag{1}
\]
\[
Y_1=0,\qquad
B_1^+\ge(a+r/2)I_p,\quad
B_1^-\le(a-r/2)I_q,\qquad r>0.
\tag{2}
\]

Each full matrix is Hermitian and the \(B_I\) have total trace zero. Internal block collisions and arbitrary internal amplitudes are allowed. The algebra below uses the non-strict inequalities; the exact coordinate statement uses the corresponding open ordered region. All norms of the full matrices are physical Hilbert--Schmidt norms. In particular,

\[
y^2:=\sum_I\|Y_I\|_{\rm HS}^2
=2\sum_I\|Z_I\|_{\rm HS}^2.
\tag{3}
\]

On \(\mathcal H=\operatorname{Hom}(\mathbb C^q,\mathbb C^p)\), put

\[
D_I Z=B_I^+Z-ZB_I^-,
\qquad e=D_1\ge rI,\qquad
h=\sum_{I=1}^9\Gamma^I\otimes D_I.
\tag{4}
\]

The anticommutator gives a fermion gap without a commutator or amplitude assumption:

\[
\{\Gamma^1\otimes I,h\}=2I_{16}\otimes e,
\qquad |h|\ge rI.
\tag{5}
\]

Indeed, for a normalized eigenvector \(h v=\lambda v\), the first identity gives
\(\lambda\langle v,(\Gamma^1\otimes I)v\rangle=\langle v,(I\otimes e)v\rangle\ge r\). Since \(\|\Gamma^1\|=1\), this implies \(|\lambda|\ge r\). The antiunitary matrix-adjoint map identifies the opposite oriented cross operator with \(-h\), using the real gamma convention, so both orientations have the same absolute spectrum.

## Scalar fermion splitting

For any Hermitian \(A,B\), with \(A\) invertible, and any rectangular \(C\), the following trace-norm inequality holds:

\[
\|A\|_1+\|B\|_1
\le
\left\|\begin{pmatrix}A&C\\C^*&B\end{pmatrix}\right\|_1
\le
\|A\|_1+\|B\|_1+
2\operatorname{Tr}(C^*|A|^{-1}C).
\tag{6}
\]

Pinching proves the first inequality. For the second, first set \(B=0\) and suppose \(A>0\). The block matrix is the difference of the positive matrix
\[
\begin{pmatrix}A&C\\C^*&C^*A^{-1}C\end{pmatrix}
=
\begin{pmatrix}A^{1/2}\\C^*A^{-1/2}\end{pmatrix}
\begin{pmatrix}A^{1/2}&A^{-1/2}C\end{pmatrix}
\tag{7}
\]
and \(\operatorname{diag}(0,C^*A^{-1}C)\). Its trace norm is at most \(\operatorname{Tr}A+2\operatorname{Tr}(C^*A^{-1}C)\). Split a general invertible \(A\) into its positive and negative spectral subspaces, apply this argument separately, and use the triangle inequality. Finally add \(\operatorname{diag}(0,B)\). No spectral condition is imposed on \(B\).

Let \(\mathfrak b_{\mathbb C}\) be the traceless block-diagonal color space and \(\mathfrak m_{\mathbb C}\) the complete two-orientation cross color space. On the full complexified adjoint space, the one-particle Yukawa matrix and the exact fermion minimum are

\[
\mathscr D(X)=\sum_I\Gamma^I\otimes\operatorname{ad}_{X_I},
\qquad
\epsilon_F(X)=-\frac14\operatorname{Tr}|\mathscr D(X)|.
\tag{8}
\]

Block parity gives an exact two-by-two decomposition, ordered as fast and slow:

\[
\mathscr D(B+Y)
=
\begin{pmatrix}
\mathscr A(B)&\mathscr C(Y)\\
\mathscr C(Y)^*&\mathscr B(B)
\end{pmatrix},
\qquad |\mathscr A(B)|\ge rI.
\tag{9}
\]

Here \(\operatorname{ad}_B\) preserves each color summand, whereas \(\operatorname{ad}_Y\) interchanges them. The slow space includes the relative scalar color direction; its one-particle Yukawa operator vanishes on that direction. Thus

\[
\epsilon_{\rm f}(B)=-\frac14\operatorname{Tr}|\mathscr A(B)|
=-\frac12\operatorname{Tr}_{\mathbb C^{16}\otimes\mathcal H}|h|,
\tag{10}
\]
\[
\epsilon_{\rm s}(B)=-\frac14\operatorname{Tr}|\mathscr B(B)|
=\epsilon_{F,p}(B^+)+\epsilon_{F,q}(B^-).
\tag{11}
\]

Each block mean may be subtracted in the last expression; it does not enter a block commutator. Rank-one terms are zero. The traces in (10)–(11) are over the specified complex one-particle spaces, not over fermion Fock space.

The exact adjoint and Clifford trace identities give

\[
2\|\mathscr C(Y)\|_{\rm HS}^2
=\operatorname{Tr}\mathscr D(Y)^2
=16\operatorname{Tr}_{\rm ad}\sum_I\operatorname{ad}_{Y_I}^2
=32N y^2.
\tag{12}
\]

Applying (6) to (9) therefore proves

\[
\boxed{
0\le
\epsilon_{\rm f}(B)+\epsilon_{\rm s}(B)-\epsilon_F(B+Y)
\le\frac12\operatorname{Tr}\bigl(\mathscr C(Y)^*|\mathscr A(B)|^{-1}\mathscr C(Y)\bigr)
\le\frac{8N}{r}y^2.
}
\tag{13}
\]

This is a pointwise estimate for the exact scalar minimum over the complete fermion space. It has no small-cross-coordinate assumption and does not choose a fast vacuum.

## Exact quartic

Use the unordered pair index \(I<J\), and define the commutator tuples

\[
\mathcal F_{IJ}=[B_I,B_J],\qquad
\mathcal Q_{IJ}=[Y_I,Y_J],\qquad
\mathcal L_{IJ}=[B_I,Y_J]-[B_J,Y_I].
\tag{14}
\]

The first two are block diagonal and the last is cross block. Consequently the cubic pairing vanishes and the full quartic is exactly

\[
\boxed{
V(B+Y)
=V_{\rm lin}(B,Y)+\frac N2\|\mathcal F+\mathcal Q\|^2
=V_{\rm int}(B)+V_{\rm lin}(B,Y)
+\mathcal R_{\rm curv}(B,Y)+V_Y(Y),
}
\tag{15}
\]
\[
V_{\rm int}=\frac N2\|\mathcal F\|^2,\quad
V_{\rm lin}=\frac N2\|\mathcal L\|^2,\quad
V_Y=\frac N2\|\mathcal Q\|^2,\quad
\mathcal R_{\rm curv}=N\operatorname{Re}\langle\mathcal F,\mathcal Q\rangle.
\tag{16}
\]

All tuple norms and inner products sum over \(I<J\). The gap in the first coordinate gives

\[
V_{\rm lin}\ge\frac N2r^2y^2,\qquad
|\mathcal R_{\rm curv}|
\le2\sqrt{V_{\rm int}V_Y}.
\tag{17}
\]

The term \(V_{\rm lin}\) is the square of the linear commutator map. The complete quadratic Hessian also contains \(\mathcal R_{\rm curv}\), which has either sign.

There is a sharper quartic bound for cross matrices than for general Hermitian matrices:

\[
\boxed{\quad
\sum_{I<J}\|[Y_I,Y_J]\|_{\rm HS}^2
\le\frac12 y^4,
\qquad
V_Y\le\frac N4y^4.
\quad}
\tag{18}
\]

Here is an elementary proof, including the constant. For rectangular \(Z,W\), set \(a=\|Z\|_{\rm HS}^2\), \(b=\|W\|_{\rm HS}^2\), and \(c=\operatorname{Tr}Z^*W\). Then

\[
\|ZW^*-WZ^*\|_{\rm HS}^2
+\|Z^*W-W^*Z\|_{\rm HS}^2
\le4\bigl(ab-\operatorname{Re}(c^2)\bigr).
\tag{19}
\]

To verify it, pad both matrices by zero into square matrices and use a common left and right unitary change to make \(Z=\operatorname{diag}(\sigma_i)\), with \(\sigma_i\ge0\). For each off-diagonal entry pair \(i<j\), its contribution to the left side is bounded by
\(2(\sigma_i+\sigma_j)^2(|w_{ij}|^2+|w_{ji}|^2)\le4a(|w_{ij}|^2+|w_{ji}|^2)\).
Write \(w_{ii}=u_i+iv_i\). Its total diagonal contribution is \(8\sum_i\sigma_i^2v_i^2\). The required remaining real part is nonnegative by
\(a\|u\|^2-(\sigma\cdot u)^2\ge0\); the remaining imaginary part is nonnegative because
\[
a\|v\|^2+(\sigma\cdot v)^2-2\sum_i\sigma_i^2v_i^2
=\sum_{i<j}(\sigma_jv_i+\sigma_iv_j)^2\ge0.
\tag{20}
\]
This proves (19).

Now let \(H_{IJ}=\operatorname{Tr}Z_I^*Z_J\), so \(H\ge0\), and put \(T=\operatorname{Tr}H=y^2/2\). Summing (19) gives

\[
\sum_{I<J}\|[Y_I,Y_J]\|_{\rm HS}^2
\le2\bigl(T^2-\operatorname{Tr}(H\overline H)\bigr)
\le2T^2=\frac12y^4.
\tag{21}
\]

The matrix \(\overline H\) is positive semidefinite, so \(\operatorname{Tr}(H\overline H)\ge0\). The bar in this formula is entrywise conjugation; in particular \(\operatorname{Tr}(H\overline H)=\sum_{I,J}H_{IJ}^2\), which is real and nonnegative. Equality in (18) is obtained by choosing a unit Hilbert--Schmidt rank-one rectangular matrix \(Z\), setting \(Z_2=sZ\), \(Z_3=isZ\), and taking all other \(Z_I=0\). Thus its coefficient \(1/2\) is sharp for every \(p,q\ge1\).

## Aggregate cap

Assume only

\[
y^2\le\rho^2:=C\frac{pq}{Nr},
\qquad C>0,\qquad
b:=\frac{\sqrt N}{2}\rho^2
=\frac{C pq}{2\sqrt N\,r}.
\tag{22}
\]

Then \(0\le\sqrt{V_Y}\le b\). Equations (15)–(18) give the exact signed-curvature envelope

\[
\boxed{
V(B+Y)
\ge V_{\rm lin}(B,Y)
+\bigl(\sqrt{V_{\rm int}(B)}-\sqrt{V_Y(Y)}\bigr)^2
\ge V_{\rm lin}(B,Y)+\bigl(\sqrt{V_{\rm int}(B)}-b\bigr)_+^2.
}
\tag{23}
\]

The final positive part appears because \(\min_{0\le x\le b}(a-x)^2=(a-b)_+^2\) for \(a\ge0\). It cannot be replaced by \((a-b)^2\) when \(a<b\). Useful weaker versions, for \(0<\delta<1\), are

\[
V(B+Y)\ge V_{\rm int}+V_{\rm lin}-2b\sqrt{V_{\rm int}},
\tag{24}
\]
\[
V(B+Y)\ge(1-\delta)V_{\rm int}+V_{\rm lin}
-\frac{1-\delta}{\delta}b^2,\qquad
b^2=\frac{C^2(pq)^2}{4Nr^2}.
\tag{25}
\]

The second inequality follows from
\(\delta a^2-2ax+x^2=\delta(a-x/\delta)^2-(1-\delta)x^2/\delta\), with \(a=\sqrt{V_{\rm int}}\) and \(x=\sqrt{V_Y}\). It is only an inequality for multiplication operators. It supplies no stable comparison after a fractional loss of the canonical child quartic coefficient.

If \(p\) and \(q\) are both proportional to \(N\), then \(b^2\) scales as \(C^2N^3/r^2\). For fixed \(C,\delta,r\), the scalar allowance in (25) is therefore not of the extensive \(O(N^2)\) size required by the global heat problem. The exact \(Y\)-dependent first inequality in (23) remains preferable to this weaker scalar envelope.

Combining the stronger estimate (23) with the exact scalar fermion comparison gives

\[
\boxed{
V(B+Y)+\epsilon_F(B+Y)
\ge
V_{\rm lin}(B,Y)+\epsilon_{\rm f}(B)+\epsilon_{\rm s}(B)
+\bigl(\sqrt{V_{\rm int}(B)}-b\bigr)_+^2
-\frac{8C pq}{r^2}.
}
\tag{26}
\]

Without the cap, the first expression in (23) and the final term \(8Ny^2/r\) in (13) still give a global pointwise inequality. The cap reduces the exact scalar fermion loss to \(O(pq/r^2)\); it does not remove the signed internal-curvature cost.

## Actual scalar form

In the notation of the [exact oblique kinetic identity](ordered-oblique-block-kinetic.md#physical-kinetic-form), use
\[
L_IK=[K,B_I],\quad D=(L_2,\ldots,L_9),\quad
A=L_1^*L_1,\quad
(C_YK)_1=0,\quad (C_YK)_j=[K,Y_j].
\tag{27}
\]
After the exact multiplication by the square root of the slice density, the scalar singlet kinetic form is

\[
q_{T,\rm obl}[f]
=\frac1{2N}\int
\left(
|P_Bf|^2+|P_Yf|^2+
\left|A^{-1/2}(C_Y^*P_Bf+D^*P_Yf)\right|^2
\right)\,dB\,dY.
\tag{28}
\]

The remaining residual \(S(U(p)\times U(q))\) invariance is retained. The sign of the last square is immaterial for scalar singlets because their external and fermion orbital charges are zero. There is no fermion bundle in the scalar operator. The harmonic density identity proves that (28) has no omitted scalar Jacobian potential.

The scalar regulator splits exactly as
\[
M_m(B+Y)=\frac{Nm^2}{2}\bigl(|B|^2+y^2\bigr).
\tag{29}
\]
Write \(\widetilde{\mathcal H}^{\min}_{N,m}\) for the exact coordinate and density transform of the scalar operator. On every compactly supported smooth invariant scalar core in the ordered region satisfying (22), its form consequently obeys

\[
\boxed{
\begin{aligned}
q_{\widetilde{\mathcal H}^{\min}_{N,m}}[f]\ge{}&
q_{T,\rm obl}[f]\\
&+\int\left[
M_m(B+Y)+V_{\rm lin}(B,Y)+\epsilon_{\rm f}(B)+\epsilon_{\rm s}(B)
+\bigl(\sqrt{V_{\rm int}(B)}-b\bigr)_+^2
-\frac{8C pq}{r^2}
\right]|f|^2\,dB\,dY.
\end{aligned}
}
\tag{30}
\]

On relatively compact block-coordinate subdomains, the displayed signed multiplication operators are bounded below and the comparison extends to the corresponding Dirichlet form closures. On an unbounded block domain, (30) is the stated compact-core inequality; a separate semibounded realization of a comparison obtained by discarding additional terms is not asserted.

The complete mixed kinetic square in (28) is still present in (30). In particular, neither freezing \(C_Y^*P_B\) nor replacing \(V_{\rm lin}\) by the full quadratic Hessian is part of the conclusion. Establishing critical fast zero-point cancellation and a coherent child heat bound from these exact terms remains a further problem.

## Curvature example

For an explicit comparison with the internal potential, take \(p=2,q=1,N=3\), and let \(\sigma_x,\sigma_y,\sigma_z\) be the usual Pauli matrices. Choose

\[
B_1^+=\frac r3I_2,\qquad B_1^-=-\frac{2r}3,\qquad
B_2^+=t\sigma_x,\qquad B_3^+=t\sigma_y,
\qquad Z_2=s e_1,\quad Z_3=is e_1,
\tag{31}
\]

with all unlisted blocks and cross coordinates zero, and \(r,t,s>0\). The total trace condition and ordered gap \(r\) hold. Direct commutator calculation gives

\[
\begin{aligned}
y^2&=4s^2,&V_{\rm int}&=4Nt^4,\\
V_{\rm lin}&=2Nr^2s^2=\frac N2r^2y^2,
&\mathcal R_{\rm curv}&=-4Nt^2s^2=-Nt^2y^2,\\
V_Y&=4Ns^4=\frac N4y^4,
&V(B+Y)&=4Nt^4+2N(r^2-2t^2)s^2+4Ns^4.
\end{aligned}
\tag{32}
\]

Thus the sharp quartic constant is attained, and the full quadratic Hessian is negative in this cross direction if \(t>r/\sqrt2\). This direction obeys \(D_2Z_2+D_3Z_3=0\). Consequently the frozen oblique kinetic metric \(G_{\rm f}=I+D e^{-2}D^*\) acts as the identity on it; the sign is not caused by dropping an oblique kinetic coefficient.

At the edge \(y^2=\rho^2\), the signed curvature plus quartic is precisely

\[
\mathcal R_{\rm curv}+V_Y
=-b\sqrt{V_{\rm int}}+b^2,
\qquad b=\frac{\sqrt N}{2}\rho^2.
\tag{33}
\]

This verifies the square-root internal-potential scale in the envelope. The example distinguishes the linear-commutator square from the full Hessian. It is not a negative-energy or heat-trace conclusion: the other fast modes still have kinetic and zero-point costs. For \(t\gg r\), the first coordinate is not of maximal Hilbert--Schmidt norm and the background also need not satisfy the coarea source's low-quartic valley hypothesis.
