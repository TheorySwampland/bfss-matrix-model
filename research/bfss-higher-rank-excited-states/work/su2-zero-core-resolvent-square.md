# SU(2) zero-energy core resolvent square

Date: 2026-10-22. Batch: 075. Status: a full physical, ground-reduced squared-resolvent estimate near zero, including both physical charge-form endpoints and a common zero limit with a quantitative modulus. The unit [ENTRY](../ENTRY.md) was read in full. This is a new construction from the accepted compact-boundary inverse and the new actual exterior derivative, not an independent review. The deduction awaits independent review.

The inputs are the actual full exterior estimate in [SU(2) low-energy exterior square](su2-low-energy-exterior-square.md), equations (21)–(22), and the precise boundary and finite ground-shift construction in [SU(2) zero-energy core inversion](su2-zero-core-inversion.md), equations (14)–(25). The entire ground space and its noncompact tails remain in that construction. No new Fredholm theorem or angular truncation is introduced.

## Result

Let \(H=H_2\ge0\) be the physical relative SU(2) BFSS Hamiltonian, \(\rho=\langle X\rangle\), and

$$
\Pi_0=\mathbf1_{\{0\}}(H),\qquad
P_0=1-\Pi_0,\qquad
P_{\mathrm c}=1-P_{\mathrm{pp}}.
\tag{1}
$$

Fix

$$
0<\delta<\frac12,\qquad b=2-\delta.
\tag{2}
$$

There are \(\eta_\delta>0\) and finite constants such that, for either \(P=P_0\) or \(P=P_{\mathrm c}\),

$$
\boxed{
\left\|\rho^{-b}(H-z)^{-2}P\rho^{-b}\right\|
\le C_\delta |z|^{-\delta},
\qquad 0<|z|<\eta_\delta,\quad\operatorname{Im}z\ne0.
}
\tag{3}
$$

The estimate is uniform in all physical angular support and in the complex approach direction. It also holds for the selected incoming and outgoing positive boundary derivatives. Their norms are locally continuous on \(0<\lambda<\eta_\delta\).

For the physical form, set

$$
\begin{aligned}
\mathcal Q&=D(H^{1/2}),
&\|v\|_{\mathcal Q}^2&=q_H[v]+\|v\|_2^2,\\
\mathcal D_s&=\{u:\rho^su\in\mathcal Q\},
&\|u\|_{\mathcal D_s}&=\|\rho^su\|_{\mathcal Q},\\
\mathcal Y_s&=(\mathcal D_{-s})^*.
\end{aligned}
\tag{4}
$$

The dual uses the physical \(L^2\) pivot. These are the actual cancelling supersymmetric form spaces, not the sum of separate ambient kinetic and potential norms. Then (3) has the stronger two-sided form placement

$$
\boxed{
\|(H-z)^{-2}P\|_{\mathcal Y_b\to\mathcal D_{-b}}
\le C_\delta |z|^{-\delta}.
}
\tag{5}
$$

Writing \(R_P(z)=(H-z)^{-1}P\), there is a common operator \(R_P(0):\mathcal Y_b\to\mathcal D_{-b}\) for both physical sides, with

$$
\boxed{
\|R_P(z)-R_P(0)\|_{\mathcal Y_b\to\mathcal D_{-b}}
\le \frac{C_\delta}{1-\delta}|z|^{1-\delta}.
}
\tag{6}
$$

The same modulus holds at the selected positive boundary. Constants, the exterior interface, and the admissible energy disk may depend on \(\delta\). No assertion is made at \(\delta=0\).

## Fixed boundary construction

Write \(L^2_s=\{u:\rho^su\in L^2\}\). Choose the compact physical interface supplied by the new exterior estimate, and use the interior and exterior Dirichlet inverses \(E_i(z)\), \(E_e(z)\) from the accepted core construction. Its interior inverse is analytic near zero. The new exterior input implies, in particular,

$$
\|E_e'(z)\|_{L^2_b(\Omega_e)\to L^2_{-b}(\Omega_e)}
\le C_\delta |z|^{-\delta}.
\tag{7}
$$

It includes the full fast complementary response and is the derivative of the actual exterior Dirichlet inverse. The existing first inverse is uniformly bounded from \(L^2_b\) to \(L^2_{-b}\): choose any \(s_0\in(1,5/4)\) in the accepted core construction and use the embeddings \(L^2_b\subset L^2_{s_0}\) and \(L^2_{-s_0}\subset L^2_{-b}\). No construction at a new light weight is needed for this first bound.

Let \(p_z f=(E_i(z)f_i,E_e(z)f_e)\). With the fixed compact collar lifts \(L_j:H^{3/2}(\Sigma)\to H^2(\Omega_j)\), retain exactly

$$
P_j(z)h=L_jh-E_j(z)(H-z)L_jh.
\tag{8}
$$

The piecewise Poisson map is \(P_z h=(P_i(z)h,P_e(z)h)\). Let \(j_z f\) be the sum of the two outward conormal derivatives of \(p_z f\), and \(M_z h\) the corresponding sum for \(P_z h\), with the \(1/2\) kinetic normalization used in the core note.

The ground-space basis \(\Phi:\mathbb C^m\to\ker H\) and projection \(\Pi_0=\Phi\Phi^*\) are exactly those already constructed there. The accepted moments imply

$$
\Phi:\mathbb C^m\to L^2_b,
\qquad \Phi^*:L^2_{-b}\to\mathbb C^m,
\qquad b<2<\frac52.
\tag{9}
$$

These bounded maps include the complete ground-state tails. Neither a cutoff of \(\Phi\) nor uniqueness of the ground state is used.

For a fixed \(\mu>0\), put \(A=H+\mu\Pi_0\). On the same physical boundary Sobolev spaces as before, define

$$
\begin{aligned}
\mathcal B(z)&=
\begin{pmatrix}
M_z&-\mu j_z\Phi\\
-\Phi^*P_z&I+\mu\Phi^*p_z\Phi
\end{pmatrix},\\
\mathcal L(z)&=\bigl(P_z,\,-\mu p_z\Phi\bigr),
\qquad
\mathcal C(z)=
\begin{pmatrix}-j_z\\\Phi^*p_z\end{pmatrix}.
\end{aligned}
\tag{10}
$$

Thus \(\mathcal B:H^{3/2}(\Sigma)\oplus\mathbb C^m\to H^{1/2}(\Sigma)\oplus\mathbb C^m\). The accepted construction already supplies its invertibility at zero and a uniform inverse in a small common neighborhood. Those are properties of this same fixed boundary operator; changing the bulk source weight to \(b\) does not change its boundary domain, range, or inverse.

The exact matched resolvent is

$$
\mathcal R_A(z)=(A-z)^{-1}
=p_z+\mathcal L(z)\mathcal B(z)^{-1}\mathcal C(z).
\tag{11}
$$

Its undifferentiated factors are uniformly bounded in their displayed boundary spaces and from \(L^2_b\) to \(L^2_{-b}\), by the accepted first inverse and (9).

## Boundary derivative

At nonreal parameters, differentiating the fixed-lift formula gives

$$
P_j'(z)h=E_j(z)L_jh-E_j'(z)(H-z)L_jh.
\tag{12}
$$

Both sources on its right are supported in a fixed compact collar. Equations (7) and (12) therefore bound \(P_j'\) from \(H^{3/2}(\Sigma)\) to \(L^2_{-b}\) by \(C|z|^{-\delta}\). The same bound holds for \(p_z':L^2_b\to L^2_{-b}\).

The collar regularity needed for the conormal derivatives follows from the actual differentiated equations

$$
(H-z)E_j'(z)f=E_j(z)f,
\qquad
(H-z)P_j'(z)h=P_j(z)h.
\tag{13}
$$

Both differentiated solutions have zero Dirichlet trace. On a fixed larger compact collar, their \(L^2\) norms have the bound just proved, while the right sides of (13) have uniform local \(L^2\) bounds. Boundary elliptic regularity for the physical scalar-principal matrix equation yields \(H^2\) bounds of order \(1+|z|^{-\delta}\). Hence the trace theorem gives

$$
\begin{aligned}
\|j_z'\|_{L^2_b\to H^{1/2}(\Sigma)}
&\le C|z|^{-\delta},\\
\|M_z'\|_{H^{3/2}(\Sigma)\to H^{1/2}(\Sigma)}
&\le C|z|^{-\delta}.
\end{aligned}
\tag{14}
$$

The harmless constant was absorbed by shrinking the energy disk inside \(|z|<1\). All collars and boundary spaces retain the entire physical invariant sector; these local estimates do not choose a harmonic label.

Every block of \(\mathcal B'(z)\) now has the same bound. In particular, its nonlocal blocks are

$$
-\mu j_z'\Phi,
\qquad -\Phi^*P_z',
\qquad \mu\Phi^*p_z'\Phi.
\tag{15}
$$

The source in the last expression is the full ground vector in \(L^2_b\), and its output is paired against the same full ground vector through \(\Phi^*:L^2_{-b}\to\mathbb C^m\). Thus (9) is sufficient on both sides. The only spatial norm used is \(\|\rho^b\phi_j\|_2\); in the original moment parameter this is \(p=2b<4<5\). No norm \(\|\rho^{2b}\phi_j\|_2\) is required.

Consequently

$$
\|(\mathcal B^{-1})'(z)\|
=\|\mathcal B(z)^{-1}\mathcal B'(z)\mathcal B(z)^{-1}\|
\le C|z|^{-\delta}.
\tag{16}
$$

Here the actual derivative has a minus sign; only its norm is displayed. This uses the previously proved inverse, rather than a new Fredholm argument for the differentiated equation.

Differentiate (11) before estimating:

$$
\begin{aligned}
\mathcal R_A'(z)
={}&p_z'
+\mathcal L'\mathcal B^{-1}\mathcal C
-\mathcal L\mathcal B^{-1}\mathcal B'\mathcal B^{-1}\mathcal C
+\mathcal L\mathcal B^{-1}\mathcal C'.
\end{aligned}
\tag{17}
$$

Each summand contains just one differentiated factor. The factor bounds therefore give

$$
\|\mathcal R_A'(z)\|_{L^2_b\to L^2_{-b}}
\le C_\delta |z|^{-\delta}.
\tag{18}
$$

For nonreal \(z\), the accepted identification (11) makes its derivative the actual \((A-z)^{-2}\). On positive compact subintervals, the selected derivative and its norm continuity pass from the exterior input through (12)–(17). Compact collar regularity transfers convergence to the conormal rows as well.

## Ground and positive point term

The exact spectral identity, with no weighted projection commutation assumption, is

$$
\mathcal R_A'(z)
=(H-z)^{-2}P_0+(\mu-z)^{-2}\Pi_0.
\tag{19}
$$

For \(|z|<\mu/2\), the second term is uniformly bounded from \(L^2_b\) to \(L^2_{-b}\), by (9). Subtracting it from (18) proves (3) for \(P_0\). In particular, the unremoved full resolvent square has the exact ground term \(z^{-2}\Pi_0\); it is not hidden inside an exterior error.

The accepted core inverse also supplies a positive point-energy gap: for \(P_+=P_{\mathrm{pp}}-\Pi_0\), its spectral support lies in \([d,\infty\)) for some \(d>0\). Thus

$$
\|(H-z)^{-2}P_+\|_{L^2\to L^2}\le \frac4{d^2},
\qquad |z|<\frac d2.
\tag{20}
$$

The embeddings \(L^2_b\subset L^2\subset L^2_{-b}\) subtract this term at no singular cost. This proves (3) for \(P_{\mathrm c}\), even if positive point levels occur farther away. Neither \(P_+\) nor \(P_{\mathrm c}\) is assumed to preserve a positively weighted space.

## Physical form lift

Choose one fixed mass \(\sigma\ge1+b^2/2\), and put \(S=(H+\sigma)^{-1}\). The actual physical charge \(D\), with \(H=D^*D\), has the scalar weight product rule. For \(m=\rho^q\), \(q=\pm b\), define \(C_q=m^{-1}[D,m]\). Its multiplication norm obeys the conservative bound \(\|C_q\|\le |q|/\sqrt2\).

The conjugated form of \(m(H+\sigma)m^{-1}\) is

$$
\mathfrak b_q[u,v]
=\langle Du+C_qu,Dv-C_qv\rangle
+\sigma\langle u,v\rangle.
\tag{21}
$$

Its real diagonal is

$$
\operatorname{Re}\mathfrak b_q[u,u]
=q_H[u]+\sigma\|u\|^2-\|C_qu\|^2
\ge q_H[u]+\|u\|^2.
\tag{22}
$$

Bounded logarithmic weight truncations preserve the commutator bound. Coercive form inversion followed by removal of the truncation therefore gives

$$
S:\mathcal Y_q\longrightarrow\mathcal D_q,
\qquad
S:L^2_q\longrightarrow\mathcal D_q,
\qquad q=\pm b.
\tag{23}
$$

This is the massive physical charge-form argument already used in [continuous scattering transform](su2-continuous-scattering-transform.md), with a larger fixed mass paying the weight derivative. It uses the negative spectral parameter and the exact charge product rule; it does not require an ambient kinetic estimate from the cancelling form.

For either spectral projection \(P\) in (1), put \(c=z+\sigma\). Functional calculus gives the exact nonreal identity

$$
\boxed{
(H-z)^{-2}P
=S\left[P+2cR_P(z)+c^2(H-z)^{-2}P\right]S.
}
\tag{24}
$$

The middle bracket is bounded from \(L^2_b\) to \(L^2_{-b}\) by \(C|z|^{-\delta}\). Its first term uses only that \(P\) is an unweighted orthogonal projection, its second uses the accepted first resolvent, and its third is (3). The right \(S\) maps \(\mathcal Y_b\) into \(\mathcal D_b\subset L^2_b\); the left \(S\) maps \(L^2_{-b}\) into \(\mathcal D_{-b}\). Equation (24) therefore proves (5). It first holds on the physical \(L^2\) core and extends by density to the form source space.

Only these two fixed massive inverses are composed across the weighted endpoints. The proof does not compose two outgoing weighted first resolvents whose source and target weights would not match.

## Zero modulus

For nonreal \(z\), the physical form resolvent is holomorphic from the unweighted form dual to the form domain. The embeddings through (4) identify its derivative on \(\mathcal Y_b\to\mathcal D_{-b}\) with the extension in (5). Near a fixed positive parameter, this derivative bound also makes the first form resolvent norm Cauchy as the imaginary part tends to zero; its limit agrees on \(L^2_b\) with the accepted selected first resolvent. Along any nonreal ray,

$$
\begin{aligned}
\|R_P(z)-R_P(tz)\|_{\mathcal Y_b\to\mathcal D_{-b}}
&\le C_\delta |z|^{1-\delta}
\int_t^1 u^{-\delta}\,du\\
&\le\frac{C_\delta}{1-\delta}|z|^{1-\delta}.
\end{aligned}
\tag{25}
$$

Since \(\delta<1\), the family is Cauchy in this operator norm as \(t\downarrow0\). On the dense subspace \(L^2_b\subset\mathcal Y_b\), its limit agrees with the already established common zero resolvent in \(L^2_b\to L^2_{-b}\). Hence all ray limits, including the two nonreal half-planes, are the same bounded form operator. Letting \(t\downarrow0\) proves (6), uniformly in the ray. The selected positive boundary follows either by its local norm limit or by the same integral along that boundary.

Here \((H-\lambda\mp i0)^{-2}P\) denotes the selected norm limit of the nonreal square, equivalently the energy derivative of the selected first resolvent. It does not denote a composition of two operators on an unmatched pair of weighted spaces.

## Scope

The full compact-boundary and finite ground-shift construction introduces no further loss beyond the actual exterior factor \(|z|^{-\delta}\). Ground moments below (5/2), the already proved finite ground dimension and positive point gap, and the existing boundary inverse suffice. There is no remaining compact-core obstruction for the stated SU(2) estimate.

This is a near-zero estimate for the physical rank-two operator, uniformly in all angular support. It supplies neither a uniform critical \(\delta=0\) bound nor an arbitrary-child shifted estimate. In particular it cannot be inserted unchanged into an SU(3) continuum fiber where the small parameter would be \(z-a_{\mathrm{child}}\). The original all-rank point-spectrum assertion remains unresolved.

No earlier calculation was rerun, and no independent mathematical audit was commissioned. Only this new note was written for the task.
