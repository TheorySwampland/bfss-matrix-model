# SU(2) charge Cauchy matching

Date: 2026-10-25. Batch: 107. The [entry](../ENTRY.md) was read fully, together with the second next step in [status](../STATUS.md). The sum of the two outward Schrödinger Dirichlet-to-Neumann maps has an exact factorization by all sixteen Poisson charge maps. The tangential charge boundary operators cancel between the two sides. On a trace of an actual exterior common-charge stable field, the matching defect is exactly the interior charge energy. It is nonnegative, but neither its vanishing nor strict positivity follows automatically.

The accepted inputs are the [actual zero Poisson construction](su2-zero-core-inversion.md), its [full exterior inverse](su2-zero-resolvent.md), the physical square and domain convention in the supplied [charge algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex), and the newly established [exact exterior stable singlet](su2-exact-exterior-stable-singlet.md). This note derives the boundary charge identity and its domain consequences; it does not repeat the core Fredholm construction or exterior continuation. The new deduction awaits independent review.

## Interface and physical charge

Work on the unreduced Cartesian matrix space \(\mathbb R^{27}\), imposing the actual gauge-equivariance condition on its Clifford-valued fields. Let \(\Sigma\) be a smooth compact proper interface, invariant under the physical gauge group and Spin(9), with bounded interior \(\Omega_i\) and exterior \(\Omega_e\). Use the same Cartesian Clifford frame on both sides and the outward normals

\[
n_i=n,\qquad n_e=-n.
\tag{CM1}
\]

This avoids a singular quotient at the interface. The Euclidean surface measure and trace spaces are the actual unreduced ones, restricted to the physical invariant sector. The entire finite Clifford fiber, and any finite center spectator, are retained.

For each physical charge, write

\[
Q_\alpha=-i\,c_\alpha(\nabla)+P_\alpha(B),\qquad
c_\alpha(v)^*=c_\alpha(v),\qquad
\{c_\alpha(v),c_\alpha(w)\}=\langle v,w\rangle I.
\tag{CM2}
\]

In particular \(c_\alpha(n)^2=I/2\). The multiplier \(P_\alpha\) is Hermitian and quadratic. In the actual real-bracket convention it is
\[
P_\alpha(B)
=-\sum_{i<j}\theta(\gamma^{ij}e_\alpha)\cdot[B_i,B_j],
\qquad
c_\alpha(v)=\sum_i\theta(\gamma^ie_\alpha)\cdot v_i.
\]
The square identity \(Q_\alpha^2=H\) is used on physical fields, including their local distributional extensions; it is not asserted before imposing Gauss law.

Gauge invariance of the interface gives one useful pointwise cancellation. Put
\(\ell_\alpha^j=e_\alpha^t\gamma^je_\alpha\) and
\(w_\alpha=\sum_j\ell_\alpha^jB_j\).
The CAR and the skewness of the three-gamma product give

\[
\{c_\alpha(n),P_\alpha\}
=-\sum_i\langle n_i,[B_i,w_\alpha]\rangle I
=0.
\tag{CM3}
\]

The final equality is the orthogonality of the normal to every gauge-orbit tangent. Thus no gauge-normal boundary term remains.

## Tangential charge operator

Let \((t_a)\) be a local orthonormal tangent frame on \(\Sigma\). Tangential differentiation below acts on the original Cartesian Clifford-valued field, so its frame is fixed. Define

\[
Q_{\alpha,\Sigma}
=-i\sum_a c_\alpha(t_a)\nabla^{\mathrm{amb}}_{t_a}
+P_\alpha|_\Sigma,
\qquad
\boxed{
\mathcal B_\alpha(n)
=i\,c_\alpha(n)Q_{\alpha,\Sigma}
=\sum_a c_\alpha(n)c_\alpha(t_a)
  \nabla^{\mathrm{amb}}_{t_a}
+i\,c_\alpha(n)P_\alpha.
}
\tag{CM4}
\]

The tangent projection is unchanged under \(n\mapsto-n\). Hence

\[
\mathcal B_\alpha(-n)=-\mathcal B_\alpha(n).
\tag{CM5}
\]

This identity uses one common physical frame on the interface. No independent Clifford identification is chosen on either side.

The operator in (CM4) is formally symmetric. For its potential term this follows from (CM3). For its principal term, \(c_\alpha(n)c_\alpha(t_a)\) is skew-Hermitian, and its tangential divergence vanishes. To see the latter, choose a tangential geodesic frame at a point and put \(W t=\nabla_t n\). The two terms in that divergence are
\[
\sum_a c_\alpha(Wt_a)c_\alpha(t_a)
-c_\alpha(n)^2\operatorname{tr}W
=\tfrac12\operatorname{tr}W-\tfrac12\operatorname{tr}W=0.
\]
This is the full curvature cancellation in the fixed ambient frame. A description in an adapted boundary spin frame would redistribute these terms into its connection and curvature multiplier; dropping that connection would give a different operator.

Consequently (CM4) extends as a symmetric bounded form map

\[
\mathcal B_\alpha(n):
H^{1/2}(\Sigma)\longrightarrow H^{-1/2}(\Sigma)
\tag{CM6}
\]

on the physical boundary sector. It preserves the fermion parity because it is the product of two odd charge symbols.

## Green identity

Use Hilbert products antilinear in their first entry. For smooth physical fields on a domain with outward normal \(n\), the first-order Green identity is

\[
\langle Q_\alpha u,v\rangle_\Omega
-\langle u,Q_\alpha v\rangle_\Omega
=i\langle\gamma u,c_\alpha(n)\gamma v\rangle_\Sigma.
\tag{CM7}
\]

Applying it to \(v=Q_\alpha w\), using \(Q_\alpha^2w=Hw\), and splitting the normal derivative on the boundary gives

\[
\begin{aligned}
\langle Q_\alpha u,Q_\alpha w\rangle_\Omega
&=\langle u,Hw\rangle_\Omega\\
&\quad+\left\langle\gamma u,
\tfrac12\partial_n w+\mathcal B_\alpha(n)\gamma w
\right\rangle_\Sigma.
\end{aligned}
\tag{CM8}
\]

Indeed
\(i c_\alpha(n)Q_\alpha w
=\tfrac12\partial_nw+\mathcal B_\alpha(n)\gamma w\)
on smooth boundary data.

Let \(q_{\mathrm{Sch},\Omega}\) denote the unrestricted-trace Schrödinger form
\[
q_{\mathrm{Sch},\Omega}[u,w]
=\tfrac12\langle\nabla u,\nabla w\rangle_\Omega
+\langle u,(U+V_F)w\rangle_\Omega.
\]
Its usual Green identity therefore yields the exact difference

\[
\boxed{
\langle Q_\alpha u,Q_\alpha w\rangle_\Omega
=q_{\mathrm{Sch},\Omega}[u,w]
+\langle\gamma u,\mathcal B_\alpha(n)\gamma w\rangle_\Sigma.
}
\tag{CM9}
\]

In particular, the charge norm and the Schrödinger form coincide on the zero-trace domain. They must not be identified on arbitrary Poisson fields with nonzero trace.

## Natural Poisson domain

Let \(\mathcal P_j\), \(j=i,e\), be the actual zero-energy Poisson maps, with the accepted decaying zero condition on the exterior. Their natural boundary data are

\[
b\in H^{1/2}_{\mathrm{phys}}(\Sigma),\qquad
u_j=\mathcal P_jb,\qquad
Hu_j=0,\qquad
\gamma u_j=b,\qquad
\Lambda_jb=\tfrac12\partial_{n_j}u_j
\in H^{-1/2}_{\mathrm{phys}}(\Sigma).
\tag{CM10}
\]

The conormal derivative here is weak. A compact \(H^1\) collar lift and the actual zero form inverse extend the accepted Poisson construction to this trace space. On a compact collar, ordinary elliptic regularity gives the bounded conormal map in (CM10). The exterior zero-channel bounds and full reconstruction give the required finite global charge norms. Their polynomial moment and Yukawa bounds also make the ordinary kinetic and potential terms used in (CM9) finite.

For smooth boundary data, the exterior Green identity follows by a proper cutoff at infinity. Its escaping charge commutator tends to zero, so no outer boundary current remains. Approximation in \(H^{1/2}\) then extends the identities to (CM10).

For rough data, \(\gamma(Q_\alpha u_j)\) need not be an ordinary Sobolev trace. The expression
\(\Lambda_jb+\mathcal B_\alpha(n_j)b\)
is its weak charge conormal. Thus (CM8) is not being used to assign a classical trace to an \(L^2\) charge field.

Polarization of (CM9) gives the natural boundary identity

\[
\boxed{
\langle Q_\alpha\mathcal P_jb,
        Q_\alpha\mathcal P_jc\rangle_{\Omega_j}
=\left\langle b,
\bigl(\Lambda_j+\mathcal B_\alpha(n_j)\bigr)c
\right\rangle_\Sigma.
}
\tag{CM11}
\]

Each operator
\(\Lambda_j+\mathcal B_\alpha(n_j)\)
is therefore a nonnegative boundary form. Its principal symbol is

\[
\frac{|\xi|_\Sigma}{2}I
+i\,c_\alpha(n_j)c_\alpha(\xi),
\qquad
\bigl(i\,c_\alpha(n_j)c_\alpha(\xi)\bigr)^2
=\frac{|\xi|_\Sigma^2}{4}I.
\tag{CM12}
\]

On the complete Clifford fiber its principal eigenvalues are \(0\) and \(|\xi|_\Sigma\). Thus positivity of one side's charge boundary form is not an elliptic strict lower bound on all boundary data.

## Opposite-normal cancellation

Define the complete Poisson charge map by

\[
\mathcal C_jb
=\frac14\bigl(
Q_1\mathcal P_jb,\ldots,Q_{16}\mathcal P_jb
\bigr),\qquad
\overline{\mathcal B}_j
=\frac1{16}\sum_{\alpha=1}^{16}\mathcal B_\alpha(n_j).
\tag{CM13}
\]

The adjoint below is the form adjoint from the charge output space to \(H^{-1/2}(\Sigma)\). Equation (CM11) and the exact cancellation (CM5) give

\[
\boxed{
\begin{aligned}
\mathcal C_j^*\mathcal C_j
&=\Lambda_j+\overline{\mathcal B}_j,\\
M:=\Lambda_i+\Lambda_e
&=\mathcal C_i^*\mathcal C_i+\mathcal C_e^*\mathcal C_e.
\end{aligned}
}
\tag{CM14}
\]

In particular,
\[
\langle b,Mb\rangle_\Sigma
=\frac1{16}\sum_{\alpha=1}^{16}
\left(
\|Q_\alpha\mathcal P_ib\|^2
+\|Q_\alpha\mathcal P_eb\|^2
\right)\ge0.
\]
For any one fixed \(\alpha\), the corresponding two terms also sum to the same boundary form. Averaging retains all charge outputs explicitly.

The principal symbols in (CM12) are complementary between the two outward normals, and their sum is \(|\xi|_\Sigma I\), the ordinary Schrödinger matching symbol. No tangential charge form is left over in the sum.

## Actual stable trace

Take a nonzero exact whole-exterior stable singlet \(v_e\) from the accepted construction, at an interface in its region of validity. It decreases exponentially and satisfies every physical charge equation. Put \(b=\gamma v_e\). Exterior Dirichlet uniqueness identifies \(v_e=\mathcal P_eb\), and the weak form of (CM8) gives, for every \(\alpha\),

\[
\boxed{
\bigl(\Lambda_e+\mathcal B_\alpha(n_e)\bigr)b=0,
\qquad
\Lambda_eb=\mathcal B_\alpha(n_i)b.
}
\tag{CM15}
\]

In particular, these traces satisfy the actual tangential compatibility
\[
\bigl(\mathcal B_\alpha(n_i)-\mathcal B_\beta(n_i)\bigr)b=0
\qquad(\alpha,\beta=1,\ldots,16).
\]
No projection of the charge output back onto the singlet sector has been made.

For the interior Poisson field with this same trace, the complete matching defect is

\[
\boxed{
Mb=\bigl(\Lambda_i+\mathcal B_\alpha(n_i)\bigr)b
\quad\text{for every }\alpha,\qquad
\langle b,Mb\rangle_\Sigma
=\frac1{16}\sum_{\alpha=1}^{16}
\|Q_\alpha\mathcal P_ib\|^2.
}
\tag{CM16}
\]

This is a sign statement for the matching quadratic form and for the interior charge energy. It is not a proof that either one is zero or strictly positive.

Precisely,

\[
\begin{aligned}
\langle b,Mb\rangle_\Sigma=0
&\Longleftrightarrow Q_\alpha\mathcal P_ib=0
       \quad\text{for all }\alpha\\
&\Longleftrightarrow Mb=0
 \Longleftrightarrow
 \mathcal P_ib\ \text{and}\ v_e
 \ \text{match to a global ground vector}.
\end{aligned}
\tag{CM17}
\]

For the last implication, matching traces give a global \(H^1_{\mathrm{loc}}\) field. If both sides are charge zero, the first-order distribution has no interface delta term and is zero globally. The field is in \(L^2\), so the maximal physical charge domain identifies it as a ground vector. Conversely, a matched global ground vector is killed by every charge. Since the chosen exterior field decreases exponentially, any such matched ground vector has zero scalar tail amplitude.

The ordinary Schrödinger energies retain the tangential terms:

\[
q_{\mathrm{Sch},e}[v_e]
=\langle b,\Lambda_eb\rangle_\Sigma
=\langle b,\mathcal B_\alpha(n_i)b\rangle_\Sigma,
\qquad
q_{\mathrm{Sch},i}[\mathcal P_ib]
=\langle b,Mb\rangle_\Sigma
-\langle b,\mathcal B_\alpha(n_i)b\rangle_\Sigma.
\tag{CM18}
\]

Neither individual Schrödinger energy has a sign supplied by charge positivity alone. Only their sum is the nonnegative form (CM16). Dropping the tangential contribution would incorrectly turn an exterior charge-zero condition into a zero ordinary Dirichlet-to-Neumann value.

## Remaining condition

The exact stable exterior field supplies admissible nonzero traces satisfying (CM15). Compact-core matching is the additional condition (CM17). The all-charge energy identity exposes that condition as a nonnegative interior charge defect; it does not remove it. A strict lower bound on the relevant stable traces, or a vanishing defect for one such trace, requires information about the compact-core Poisson map beyond exterior charge algebra and positivity.
