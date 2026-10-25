# Normal slow heat transfer

The full frozen nonlinear normal comparison can be coupled to a quantum slow Hamiltonian on a fixed tensor product without differentiating any normal eigenvector. The curvature vacuum cost is paid once, and the nonlinear coefficient loss changes only the current normal factor. It does not change the descendant temperatures. On a genuine separated tree, fixed small relative normal widths therefore suffice for this multiplication comparison; only the smaller curvature coefficients propagate along a path.

This is a conditional transfer theorem. Its fixed tensor product is an explicit hypothesis. The first comparison uses the ordinary slow trace; a stronger common thermal envelope also gives a joint singlet comparison under the stated slow multiplicity premise. The actual moving normal bundle requires a further kinetic comparison. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This deduction uses [intrinsic normal nonlinear completion](intrinsic-normal-nonlinear-completion.md), [physical normal quadratic heat](physical-normal-quadratic-heat.md), and [curvature slow Hamiltonian transfer](curvature-slow-hamiltonian-transfer.md). It has not undergone independent review.

## Quantum slow transfer

Let the slow space be \(\mathscr H_s=L^2(\mathcal B;\mathscr F_s)\), with an arbitrary finite internal fermion space \(\mathscr F_s\), and let \(\mathscr H_f\) be a fixed fast Hilbert space. Let \(A\) be a lower-bounded slow operator. Let \(B(b)\) be a measurable family of positive fast operators, acting trivially on \(\mathscr F_s\). Regard \(B\) as a decomposable operator on \(\mathscr H_s\otimes\mathscr H_f\). Suppose the form sum is defined and

\[
\boxed{\sup_{b\in\mathcal B}\operatorname{Tr}_{f}e^{-\beta B(b)}\le L_\beta.}
\tag{1}
\]

For a lower-bounded \(H\) on this same tensor product, assume

\[
H\succeq A\otimes I+B-E,\qquad E\ge0.
\tag{2}
\]

Then min--max and the Golden--Thompson inequality give

\[
\begin{aligned}
\operatorname{Tr}e^{-\beta H}
&\le e^{\beta E}\operatorname{Tr}e^{-\beta(A\otimes I+B)}\\
&\le e^{\beta E}\operatorname{Tr}
\bigl[e^{-\beta A}\otimes I\bigr]e^{-\beta B}\\
&\le e^{\beta E}L_\beta\operatorname{Tr}_{s}e^{-\beta A}.
\end{aligned}
\tag{3}
\]

The final step follows directly from the positive partial trace
\(\operatorname{Tr}_f e^{-\beta B}\preceq L_\beta I_s\).
One can first apply the trace inequality with finite cutoffs and bounded form approximations, then take the associated monotone limits. The finiteness of its right side is sufficient. No positivity of the matrix entries of the slow heat kernel is assumed. In particular, \(A\) may contain the full internal Yukawa matrix.

Only the frozen trace in (1) is evaluated in a convenient eigenbasis. No change of variables or eigenbasis is applied to the slow derivative operator. This distinction avoids the all-level connection growth in [normal spectral connection growth](normal-spectral-connection-growth.md).

## Complete nonlinear fiber

Use ambient coupling rank \(N\), retained rank \(n\), child ranks \(n_p\), and

\[
\Delta=n^2-\sum_p n_p^2.
\tag{4}
\]

Fix reference center distances \(r_{pq}\ge g_0>0\). Let \(B_p\) be the varying internal child matrices and assume throughout the slow domain

\[
A_p:=\max_I\|B_{p,I}\|_{\rm op},\qquad
A_p+A_q\le\nu r_{pq}.
\tag{5}
\]

Suppose the physical normal quadratic stability holds with uniform constants, and its pair gaps obey \(g_{pq}(b)\ge c_*r_{pq}\), where \(c_*>0\) is fixed. Use constant chart coefficients

\[
a_p=\frac{C_*}{N}\sum_{q\ne p}\frac{n_q}{r_{pq}^3},
\qquad D(b)=\sum_p a_pV_p(b),
\tag{6}
\]

where \(C_*\) includes the curvature stability and \(c_*^{-3}\) factors. The physical vacuum satisfies \(|E_{\rm vac}(b)|\le D(b)\). Increasing a nonnegative vacuum bound preserves all estimates below.

Assume an actual fixed-tensor lower comparison has retained the complete slow Hamiltonian and the frozen nonlinear estimate:

\[
H\succeq H_s+(1-\lambda)H_f(b)-\lambda D(b)-E_{\rm int},
\quad 0\le\lambda\le\lambda_*<1.
\tag{7}
\]

Here \(H_f\) is the complete physical quadratic operator, acting only on the fast space; the full linear normal Yukawa coupling to internal fermions has already been bounded in obtaining (7). The constant \(E_{\rm int}\) is uniform on the slow domain. Rewrite (7) exactly as

\[
\boxed{
H\succeq
\underbrace{H_s-D}_{A}
+\underbrace{(1-\lambda)(H_f+D)}_{B}
-E_{\rm int}.
}
\tag{8}
\]

Since \(H_f=K_B+K_F+E_{\rm vac}\) and \(D\ge|E_{\rm vac}|\), the fiber operator \(B\) is nonnegative. Its complete charged trace obeys

\[
\operatorname{Tr}_f e^{-\beta B(b)}
\le\prod_{p<q}
\coth\left(\frac{\beta(1-\lambda)\sqrt{1-\vartheta}\,g_{pq}(b)}2\right)^{16n_pn_q}.
\tag{9}
\]

In particular, if \(\beta(1-\lambda_*)\sqrt{1-\vartheta}\,c_*g_0\ge b_0>0\), the right side is at most \(e^{C_{b_0}\Delta}\). Equations (3) and (8) prove

\[
\boxed{
\operatorname{Tr}e^{-\beta H}
\le e^{\beta E_{\rm int}+C_{b_0}\Delta}
\operatorname{Tr}_s e^{-\beta(H_s-D)}.
}
\tag{10}
\]

The curvature debt in (10) has coefficient one. It has neither been paid twice nor absorbed into an unrecorded vacuum subtraction.

## Complete child Hamiltonian

Let \(H_s=\sum_pH_p+T_c\), where \(T_c\ge0\) is an independent center kinetic operator and

\[
H_p=T_p+V_p+F_p+sW_p,\qquad s\ge0.
\]

All inherited kinetic and potential coefficients remain \(1/N\) and \(N\). The internal Yukawa estimate gives \(\|F_p\|\le72n_p^2A_p\). Thus, for \(0\le a_p<1\),

\[
H_s-D\succeq
T_c+\sum_p(1-a_p)H_p-E_s,
\qquad E_s=72\sup_{\mathcal B}\sum_p a_pn_p^2A_p.
\tag{11}
\]

The relative-width condition (5), used in each summand before discarding its pair weight, yields

\[
\boxed{
E_s\le\frac{72C_*\nu}{N}
\sum_{p\ne q}\frac{n_p^2n_q}{r_{pq}^2}
\le\frac{72C_*\nu n\Delta}{Ng_0^2}.
}
\tag{12}
\]

Consequently (10) implies

\[
\boxed{
\operatorname{Tr}e^{-\beta H}
\le e^{C_{b_0}\Delta+\beta(E_{\rm int}+E_s)}
\operatorname{Tr}_s
e^{-\beta[T_c+\sum_p(1-a_p)H_p]}.
}
\tag{13}
\]

If the slow domain is a product, the last trace factors in the ordinary way. A Dirichlet domain contained in that product may first be enlarged. Equation (13) by itself does not factor a joint residual singlet projection.

## Fixed relative width and tree budget

In the nonlinear theorem, fixed positive \(\delta,\eta\) and a sufficiently small fixed ratio \(K/g_0\) give

\[
\lambda\le\lambda_*<1,
\qquad E_{\rm int}\le C\frac{n\Delta}{Ng_0^2}.
\tag{14}
\]

There is no need here to make \(\lambda\) proportional to the child-rank loss. In (8), \(1-\lambda\) multiplies the current fast fiber alone. The slow operator entering the next step has only the coefficients \(1-a_p\).

Consider a genuine nested tree. At node \(v\), put \(q_v=n_v-\max_p n_p\) and suppose

\[
g_v^2\ge\kappa N/q_v.
\tag{15}
\]

For a chosen child \(w\) of that node, equations (6) and (15) imply

\[
a_{v\to w}
\le\frac{C_*(n_v-n_w)}{Ng_v^3}
\le\frac{C_*}{\kappa^{3/2}}
\frac{n_v-n_w}{N}.
\tag{16}
\]

Summing the rank drops along a path proves

\[
\boxed{
\sum_{v\to w\text{ on a path}}a_{v\to w}
\le C_*\kappa^{-3/2}.
}
\tag{17}
\]

Choose \(\kappa\) so this is at most \(1/4\). Every inherited slow inverse-temperature factor is then at least \(3/4\). The local normal factor is evaluated at inverse temperature at least \(3\beta(1-\lambda_*)/4\), independently of tree depth.

Equations (12), (14), and (15), together with \(n_vq_v\le N^2\), give

\[
E_{{\rm int},v}+E_{s,v}
\le\frac{C(1+\nu)}{\kappa}\Delta_v.
\]

Using \(\sum_v\Delta_v=N^2-\sum_l n_l^2\le N^2\),

\[
\boxed{
\sum_v(E_{{\rm int},v}+E_{s,v})
\le\frac{C(1+\nu)}\kappa N^2,
\qquad
\sum_v C_{b_0}\Delta_v\le C_{b_0}N^2.
}
\tag{18}
\]

Earlier temperature coefficients are at most one and only decrease additive debts. This accounting does not require a bound on the number of nodes or an accumulated product of the nonlinear \(1-\lambda_v\). The radius-sensitive node budget remains useful for other errors that really do multiply complete descendant Hamiltonians.

## Joint singlet version with a common envelope

Suppose the relative internal widths also satisfy the hypotheses of [normal quadratic heat envelope](normal-quadratic-heat-envelope.md). Use its residual-equivariant orthogonal identification of normal planes with the scalar-center reference plane. This identification is assumed compatible with the fixed-tensor lower comparison (7); it is not silently applied to a moving slow derivative.

Put \(\beta_f=\beta(1-\lambda)\). The envelope theorem supplies one fixed positive residual-invariant trace-class operator \(\mathscr D_{\beta_f}\) such that

\[
e^{-\beta_f[H_f(b)-E_{\rm vac}(b)]}
\preceq\mathscr D_{\beta_f},
\qquad
\log\operatorname{Tr}\mathscr D_{\beta_f}
\le C\Delta\left(\nu^{2/3}+e^{-c\beta_f g_0}\right).
\tag{19}
\]

The constants absorb the fixed comparison between the widths and gaps in this note and those in the envelope theorem. Its small-width and positive-temperature threshold are part of the hypothesis. Since \(D+E_{\rm vac}\ge0\) is scalar, the positive fiber in (8) satisfies the actual operator inequality

\[
\boxed{e^{-\beta B(b)}\preceq\mathscr D_{\beta_f}.}
\tag{20}
\]

Let \(P_K\) be the joint residual singlet projection, and suppose the slow operator \(A=H_s-D\) obeys the auxiliary multiplicity estimate

\[
\operatorname{Tr}\left[P_K(e^{-\beta A}\otimes R)\right]
\le\mathcal A(\beta)\operatorname{Tr}R
\tag{21}
\]

for every fixed positive residual-invariant trace-class \(R\). This is exactly the representation-uniform premise, not a replacement of the fast sector by its neutral part.

Apply min--max and Golden--Thompson on the joint invariant space, then insert (20) between the two factors \(e^{-\beta A/2}\). Positivity retains the projection and gives

\[
\boxed{
\operatorname{Tr}_{K\text{-inv}}e^{-\beta H}
\le e^{\beta E_{\rm int}}\mathcal A(\beta)
\operatorname{Tr}\mathscr D_{\beta_f}.
}
\tag{22}
\]

All operators in this argument act on the same residual representation. The scalar fiber estimate alone does not give (22); its stronger operator envelope is essential.

The envelope in (19) is on the full normal fiber. A nonlinear lower comparison valid only inside a normal Dirichlet tube does not automatically satisfy this common-domain hypothesis. In fact, [Dirichlet oscillator envelope](dirichlet-oscillator-envelope.md) proves that the zero-extended Dirichlet heat cannot obey an exponential-number envelope, even for one oscillator. Its finite-wall construction gives a valid alternative: keep the full-fiber oscillator in the fast term, put the wall in the slow term, and prove the connected weighted estimate uniformly in the wall. The domain enlargements below concern a compatible slow domain and do not extend a tube-only nonlinear lower inequality to all normal coordinates.

The whole-child comparison (11) can be used in every residual representation separately. Min--max in its multiplicity space bounds the multiplicity heat of \(A\) by \(e^{\beta E_s}\) times that of
\(T_c+\sum_p(1-a_p)H_p\).
For a product slow domain and independently bounded child multiplicities, this supplies (21) with the product of the child bounds at inverse temperatures \(\beta(1-a_p)\), the center heat, and the scalar factor \(e^{\beta E_s}\). A compatible invariant Dirichlet domain may first be enlarged. This is a conditional induction step; no child multiplicity theorem is inferred solely from the envelope.

The budgets (17)--(18) apply unchanged. Thus neither the nonlinear fast coefficient nor the shared charge introduces an extra descendant temperature loss in this fixed-product comparison. What remains is to realize its slow operator and multiplicity premise after the actual geometric kinetic transfer.

## Physical boundary

Equation (7) is stronger than a collection of frozen fiber estimates: it requires the stated lower comparison on one common tensor product, with the full slow kinetic operator present. A moving normal trivialization can introduce a covariant derivative. It must be kept or compared before applying this theorem. The intrinsic metric's slow coefficient \((1+36K^2/g^2)^{-1}\), if spent uniformly on the whole child Hamiltonian at every step, has its own path budget and is not erased by (17).

If only the scalar fiber bound (9) is available, a joint singlet projection cannot be replaced by the slow singlet projection. Equations (19)--(22) repair that specific step when their common-envelope and slow-multiplicity premises hold. They do not prove an analogous multiplicity bound for a slow covariant operator with a position-dependent fast connection. Even a connection commuting with the envelope requires an additional comparison, as [connection heat selection](connection-heat-selection.md) demonstrates.

Thus the new conclusion is a complete fixed-tensor quantum transfer, including a conditional joint-charge version, and improved tree accounting for the full frozen nonlinear interaction. It establishes neither actual chart coverage nor the moving covariant slow heat theorem, and does not settle any of the three limits in the original proposition.
