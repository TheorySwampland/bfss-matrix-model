# Ordered scalar block energy review

All thirty-three equations in [ordered scalar block energy](ordered-scalar-block-energy.md) pass this independent audit. An ordered projected gap controls the exact scalar fermion minimum under arbitrary two-block cross perturbations. The nonlinear quartic admits the stated cap envelope in the square root of the internal potential. The actual scalar form comparison retains the complete mixed kinetic square. These conclusions do not prove a fast heat estimate or preserve a canonical child Hamiltonian after a quartic-coefficient loss.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), source, [block normal quadratic comparison](block-normal-quadratic.md), [full fast cancellation](full-fast-cancellation.md), and [ordered-gap inertia inverse](ordered-gap-inertia-inverse.md) were read. The [exact oblique metric and kinetic form](ordered-oblique-block-kinetic.md#physical-kinetic-form) and the maximal-coordinate, valley, and cap hypotheses of [spectral coarea split](spectral-coarea-split.md) were also checked directly.

## Fermion gap and scalar splitting

The self-adjoint rectangular difference operator satisfies \(D_1\ge rI\). With \(h=\sum_I\Gamma^I\otimes D_I\), the anticommutator argument gives

\[
r\|v\|^2
\le\operatorname{Re}\langle(\Gamma^1\otimes I)v,hv\rangle
\le\|v\|\,\|hv\|,
\qquad |h|\ge rI.
\tag{1}
\]

This uses neither an internal amplitude bound nor a small commutator. The antiunitary matrix-adjoint map identifies the opposite oriented rectangular space and intertwines its one-particle operator with \(-h\), because the gamma matrices are real. Thus it has the opposite spectrum, the same absolute spectrum, and the same gap.

The full complexified adjoint decomposition has two cross orientations and a block-diagonal slow space. The latter contains the traceless relative scalar direction, on which the background commutator vanishes. The cross minimum is consequently \(-\frac12\operatorname{Tr}|h|\), while the slow minimum is the sum of the two child fermion minima. This is a decomposition of the exact scalar potential, with no additional fermion multiplicity in the scalar Hilbert space.

The trace-norm lemma remains valid with an arbitrary Hermitian slow block. An independent proof for a fast block \(A\) uses \(L=\binom{I}{C^*A^{-1}}\) and the identity

\[
\begin{pmatrix}A&C\\C^*&B\end{pmatrix}
=LAL^*+
\begin{pmatrix}0&0\\0&B-C^*A^{-1}C\end{pmatrix}.
\tag{2}
\]

Decomposition into the positive and negative parts of \(A\) gives \(\|LAL^*\|_1\le\operatorname{Tr}(L|A|L^*)\) and \(\|C^*A^{-1}C\|_1\le\operatorname{Tr}(C^*|A|^{-1}C)\). The triangle inequality proves the source's upper estimate; pinching proves its lower estimate. No invertibility or sign condition on \(B\) is required.

Block parity makes the perturbation matrix purely off diagonal between these fast and slow one-particle spaces. The exact normalization is

\[
2\|\mathscr C(Y)\|_{\rm HS}^2
=\operatorname{Tr}\mathscr D(Y)^2
=16(2N)y^2=32Ny^2.
\tag{3}
\]

Combining the gap, trace-norm lemma, and Majorana factor \(-1/4\) therefore gives

\[
0\le\epsilon_{\rm f}(B)+\epsilon_{\rm s}(B)-\epsilon_F(B+Y)
\le\frac1{2r}\|\mathscr C(Y)\|_{\rm HS}^2
=\frac{8N}{r}y^2.
\tag{4}
\]

Both the full adjoint factor and the two real directions per complex cross entry are accounted for here.

## Sharp cross quartic

The coefficient \(1/2\) in the commutator bound is correct and sharp. The following proof independently verifies its rectangular and complex conventions.

For rectangular matrices \(Z,W\), put \(a=\|Z\|_{\rm HS}^2\), \(b=\|W\|_{\rm HS}^2\), and \(c=\operatorname{Tr}(Z^*W)\). The needed pair inequality is

\[
\|ZW^*-WZ^*\|_{\rm HS}^2+
\|Z^*W-W^*Z\|_{\rm HS}^2
\le4\left(ab-\operatorname{Re}\bigl[(\operatorname{Tr}(Z^*W))^2\bigr]\right).
\tag{5}
\]

The real part applies to the square of the complex trace. Replacing it by the square of the real part would give a different, generally false inequality.

Pad the matrices with zeros to a common square size and apply their left and right unitary transformations so that \(Z=\operatorname{diag}(\sigma_i)\), \(\sigma_i\ge0\), and \(a=\sum_i\sigma_i^2\). For an off-diagonal entry pair \(x=w_{ij}\), \(z=w_{ji}\), \(i<j\), its exact contribution to the left side is

\[
\begin{aligned}
2(\sigma_i^2+\sigma_j^2)(|x|^2+|z|^2)
-8\sigma_i\sigma_j\operatorname{Re}(xz)
&\le2(\sigma_i+\sigma_j)^2(|x|^2+|z|^2)\\
&\le4a(|x|^2+|z|^2).
\end{aligned}
\tag{6}
\]

Write \(w_{ii}=u_i+iv_i\), with real \(u_i,v_i\). The diagonal contribution to the left side is \(8\sum_i\sigma_i^2v_i^2\). After the off-diagonal estimate, the right side of (5) has the remaining quantity

\[
4\left[
a\|u\|^2-(\sigma\cdot u)^2
+a\|v\|^2+(\sigma\cdot v)^2
\right].
\tag{7}
\]

The first two terms are nonnegative by Cauchy. The other terms dominate the required diagonal contribution because

\[
a\|v\|^2+(\sigma\cdot v)^2-2\sum_i\sigma_i^2v_i^2
=\sum_{i<j}(\sigma_jv_i+\sigma_iv_j)^2\ge0.
\tag{8}
\]

This proves (5) for arbitrary rectangular matrices, including singular and zero matrices.

Now set \(H_{IJ}=\operatorname{Tr}(Z_I^*Z_J)\) and \(T=\operatorname{Tr}H=y^2/2\). Summing (5) gives

\[
\sum_{I<J}\|[Y_I,Y_J]\|_{\rm HS}^2
\le2\left(T^2-\operatorname{Tr}(H\overline H)\right)
\le2T^2=\frac12y^4.
\tag{9}
\]

Here \(H\) and its entrywise conjugate \(\overline H\) are positive semidefinite. Hence \(\operatorname{Tr}(H\overline H)\ge0\). Hermitian symmetry gives \(\operatorname{Tr}(H\overline H)=\sum_{I,J}H_{IJ}^2\); this sum is real despite its individual summands being complex. With a unit Hilbert–Schmidt rank-one matrix \(Z\), the choice \(Z_2=sZ\), \(Z_3=isZ\) gives \(y^2=4s^2\) and commutator sum \(8s^4\), attaining equality. Thus the potential bound is exactly \(V_Y\le Ny^4/4\).

## Curvature envelope

The linear commutator tuple is cross block, whereas both the background and quadratic cross commutator tuples are block diagonal. Their cubic pairing therefore vanishes, giving the exact identity

\[
V(B+Y)
=V_{\rm lin}+V_{\rm int}+\mathcal R_{\rm curv}+V_Y,
\qquad
|\mathcal R_{\rm curv}|\le2\sqrt{V_{\rm int}V_Y}.
\tag{10}
\]

Because \(Y_1=0\), the first-coordinate terms of \(V_{\rm lin}\) give \(V_{\rm lin}\ge Nr^2y^2/2\). This is a bound on the positive linear-commutator square, not on the full quadratic Hessian.

On the aggregate cap, the sharp quartic bound gives \(\sqrt{V_Y}\le b=\sqrt N\rho^2/2\). For \(a=\sqrt{V_{\rm int}}\), minimizing \((a-x)^2\) over \(0\le x\le b\) yields exactly \((a-b)_+^2\). The positive part is needed when \(a<b\). The weaker fractional estimate has the correct improved coefficient because

\[
(a-x)^2-(1-\delta)a^2
=\delta\left(a-\frac{x}{\delta}\right)^2
-\frac{1-\delta}{\delta}x^2,
\qquad 0<\delta<1.
\tag{11}
\]

Thus its scalar cost is \((1-\delta)b^2/\delta\), with \(b^2=C^2(pq)^2/(4Nr^2)\). For macroscopic blocks this grows as \(C^2N^3/r^2\), so the source correctly identifies that scalar allowance as larger than the desired extensive scale at fixed \(r\). Combining the stronger positive-part envelope with (4) gives precisely the source's scalar remainder \(8Cpq/r^2\). No internal amplitude has been replaced by a fixed constant.

## Actual scalar form

The source's kinetic identity is the scalar specialization of the exact oblique form: the external and fermion orbital covector is zero, while both derivative terms in the angular square remain. The density is \(J=\mathfrak p(B_1)^2\), with \(\Delta_B\mathfrak p=0\). Its derivative has only a \(B_1\) component, and \((C_YK)_1=0\), so the angular square commutes with the density removal. Integration by parts in the block kinetic term then leaves no scalar density potential.

The reduced scalar function still satisfies residual \(S(U(p)\times U(q))\) invariance. The regulator splits by block-cross Hilbert–Schmidt orthogonality. Consequently the pointwise potential estimate can be integrated against every compact smooth invariant test function in the stated region while retaining the exact kinetic form. Relatively compact block subdomains have bounded signed multiplication coefficients, which justifies the stated Dirichlet closure. The source correctly makes no claim of a semibounded auxiliary operator on an unbounded block domain after discarding further terms.

## Hessian diagnostic

An explicit rank-three example checks why the signed curvature cannot be absorbed into the definition of \(V_{\rm lin}\). Take blocks of size \(2\) and \(1\), with

\[
B_1^+=\frac r3I_2,\quad B_1^-=-\frac{2r}3,\quad
B_2^+=t\sigma_x,\quad B_3^+=t\sigma_y,
\quad B_j^-=0\ (j\ge2),
\tag{12}
\]

and all other background matrices zero. This is traceless and has ordered gap \(r\). For \(Z_2=a e_1\), \(Z_3=ia e_1\), the physical cross norm is \(y^2=4a^2\), and direct multiplication gives

\[
\begin{aligned}
V_{\rm int}&=4Nt^4,&
V_{\rm lin}&=2Nr^2a^2,\\
\mathcal R_{\rm curv}&=-4Nt^2a^2,&
V_Y&=4Na^4,\\
V(B+Y)&=4Nt^4+2N(r^2-2t^2)a^2+4Na^4,
&&N=3.
\end{aligned}
\tag{13}
\]

The complete normal quadratic coefficient is negative for \(t>r/\sqrt2\), although \(V_{\rm lin}\) retains its positive gap bound. This direction is also normal to the cross gauge orbit, since \(D_2Z_2+D_3Z_3=0\). The same identity gives \(G_{\rm f}Y=Y\) for the actual frozen metric \(G_{\rm f}=I+De^{-2}D^*\). At \(y^2=\rho^2\), the curvature magnitude is \(b\sqrt{V_{\rm int}}\), explicitly exhibiting the internal-energy scale retained in the source's envelope.

This example is not a coarea heat obstruction. At fixed rank, taking \(t/r\) large violates the requirement that the first coordinate have maximal Hilbert–Schmidt norm and eventually violates a fixed linear-valley bound. In addition, the actual frozen oblique fast metric contains positive oscillator costs which must be retained in a Dirichlet ground-energy calculation. The example establishes the distinction between the positive linear square and the full Hessian; it does not prove a negative heat comparison on the selected coarea domain.

## Scope

The gap, scalar trace-norm loss, sharp cross quartic, cap envelope, and complete scalar compact-core form comparison are valid without internal amplitude narrowness. They leave a signed curvature cost measured by the internal potential, and they retain mixed block and cross derivatives. Critical fast cancellation and a coherent child heat bound remain separate tasks.
