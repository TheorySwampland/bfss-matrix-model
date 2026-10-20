# SU(4) physical partition Feshbach assembly

Date: 2026-10-20. Batch: 067. Status: an exact global lift of the physical operator through its original scalar partition, a closed full-fast compression with one global inverse, and exact reflected reconstruction of the retained operator and source return. The physical and retained kernels are isomorphic, including in an admitted polynomially weighted form class. This constructs the actual global operator before taking a threshold boundary. It does not yet compare its complete retained operator with a selected invertible threshold principal. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Physical partition

Let \(\mathcal H\) be the physical SU(4) Hilbert space, with its gauge and graded permutation restrictions, and choose one physical supercharge \(Q_4\), so \(H_4=Q_4^2\). Use the original finite physical scalar squared partition

$$
\sum_a\chi_a(X)^2=1,\qquad \chi_a\ \text{real}.
\tag{1}
$$

It includes the regular, coercive, and core terminals. Frame labels, when present, are part of the finite index. No common-center scalar representative replaces a physical \(\chi_a\).

Take a padded physical chart \(\Omega_a\) whose artificial boundaries lie outside the complete support of \(\chi_a\) and its required derivatives. Use the strict margins of the original cover. Core and coercive charts are included. Let \(\mathcal H_a=L^2(\Omega_a)\) with the physical restrictions, and let \(\mathcal V_a^0\) be its minimal charge form domain, obtained by closing the compact physical core. Zero extension is understood. In particular no self-adjointness of a Dirichlet-compressed first-order charge is assumed.

Set

$$
\mathscr H=\bigoplus_a\mathcal H_a,\qquad
\mathscr V=\bigoplus_a\mathcal V_a^0,\qquad
\mathsf U_\chi u=(\chi_a u)_a.
\tag{2}
$$

Then \(\mathsf U_\chi^*\mathsf U_\chi=1\) on \(\mathcal H\), and \(\mathsf U_\chi\) maps \(D(Q_4)\) into \(\mathscr V\). Conversely \(\mathsf U_\chi^*(v_a)=\sum_a\chi_av_a\) maps \(\mathscr V\) into \(D(Q_4)\). These form-domain statements follow by the scalar charge product rule and approximation on the padded cores. They do not impose an artificial boundary condition on the original \(u\).

If a larger exterior radius is required for the fast gap, first subdivide each original row by a finite radial squared partition. Its inner piece is retained as a full physical core row and its outer piece is used for fast compression. This is the original coisometric source subdivision: all siblings are kept, and neither the physical operator nor its original source penalty changes. Below \(a\) includes such a subdivision.

Write \(\chi=(\chi_a)_a\) and

$$
P_\chi=\mathsf U_\chi\mathsf U_\chi^*=\chi\chi^*,
\qquad
\Gamma_j=[P_\chi,\partial_jP_\chi]
=\chi(\partial_j\chi)^*-(\partial_j\chi)\chi^*.
\tag{3}
$$

The formula is in the common physical coordinates on chart intersections. Its coefficient in row \(a,b\) is supported where those padded rows coexist. It therefore defines an operator on the direct sum of the padded minimal domains. Exact physical chart unitaries may subsequently be applied to each row; their coordinate, density, and Clifford factors are not omitted.

The identities

$$
\Gamma_j^*=-\Gamma_j,\qquad
\partial_jP_\chi+[\Gamma_j,P_\chi]=0,\qquad
(\partial_j+\Gamma_j)\chi=0
\tag{4}
$$

hold before any fast restriction. The original derivative bounds have two parts: homogeneous slow derivatives are \(O(\rho^{-1})\), while fixed fast-cutoff and potential-gate derivatives are bounded and have coercive support. Thus \(\Gamma_j\) is globally bounded; its noncoercive slow part is \(O(\rho^{-1})\). This is the actual partition estimate in [fixed-rank cluster cover](fixed-rank-cluster-cover.md), under “Fixed width and partition,” not a claim that every original derivative has an inverse-radius factor.

## Closed covariant lift

Write the physical scalar product rule as
\[
[Q_4,\varphi]=\sum_j\sigma_j\partial_j\varphi.
\]
The \(\sigma_j\) are the physical first-order principal coefficients; they act identically on every row. Define the closed first-order operator on the minimal row domain

$$
\mathcal Q_\chi=\operatorname{diag}(Q_4)+\sum_j\sigma_j\Gamma_j.
\tag{5}
$$

The added multiplication operator is bounded. Thus its closed graph domain is \(\mathscr V\). On the common core, and then by closure,

$$
\mathcal Q_\chi\mathsf U_\chi=\mathsf U_\chi Q_4,
\qquad
\mathcal Q_\chi P_\chi=P_\chi\mathcal Q_\chi.
\tag{6}
$$

The first equality is the global cancellation of every original scalar partition current. In particular it does not arise from averaging independent product resolvents.

Fix a bounded physical energy window with upper endpoint \(M\), and choose one constant \(\gamma>M+1\). Define the closed nonnegative form

$$
\mathfrak h_\chi[v]
=\|\mathcal Q_\chi v\|^2
+\gamma\|(1-P_\chi)v\|^2,
\qquad D(\mathfrak h_\chi)=\mathscr V.
\tag{7}
$$

Let \(\mathbb H_\chi\) be its associated self-adjoint operator. Equations (6) make \(P_\chi\) a reducing form projection. Consequently

$$
\boxed{
\mathbb H_\chi
\simeq H_4\oplus H_\perp,\qquad H_\perp\ge\gamma,
\qquad
\mathsf U_\chi^*\mathbb H_\chi\mathsf U_\chi=H_4.
}
\tag{8}
$$

The unitary identification in (8) uses \(\mathsf U_\chi\) on the coherent summand and the unchanged orthogonal complement on the other summand. It does not claim that the minimal row charge itself is self-adjoint. The auxiliary mass is constant; multiplying it by \(\rho\) is unnecessary and would change the decay bookkeeping of a later section comparison.

This gives a global physical operator with exact coherence. An auxiliary row direction cannot produce a physical threshold state in the window, because its operator is bounded below by \(\gamma\).

## Full fast projection

On an exterior channel row use the actual normalized fast-vacuum projection \(P_a=J_aJ_a^*\), before any child spectral restriction. Its retained space contains the complete child:
\[
H_3+T_y,\quad H_2\otimes1+1\otimes H_2+T_y,\quad
H_2+T_{18},\quad\text{or }T_{27},
\]
as appropriate. On a full physical core row take \(P_a=1\); on an exterior coercive row take \(P_a=0\). Put

$$
\mathsf P=\bigoplus_aP_a,\qquad \mathsf Q=1-\mathsf P.
\tag{9}
$$

The actual normalized sections and their fixed fast supports preserve the minimal physical form domain. This is the local projection-domain input in [positive threshold resolvent](su4-positive-threshold-resolvent.md), equation (15), and [fixed-rank complement Schur](fixed-rank-complement-schur.md). Since the connection term in (5) is bounded, \(\mathsf P,\mathsf Q\) also preserve \(\mathscr V\).

No commutation of \(\mathsf P\) with \(P_\chi\) is asserted. Indeed their failure to commute contains genuine coarse/fine overlap data.

For \(w\in\mathsf Q\mathscr V\), the local full-fast estimate on every channel row and the coercive estimate on every coercive row give, after the preceding core subdivision,
\[
\sum_a\|Q_4w_a\|^2\ge c\|\rho^{1/2}w\|^2.
\]
Here each row radius is comparable with the physical radius on its padded tube. The bounded connection satisfies
\[
\left\|\sum_j\sigma_j\Gamma_jw\right\|
\le C\|w\|.
\]
Thus

$$
\mathfrak h_\chi[w]
\ge \frac12\sum_a\|Q_4w_a\|^2
-C\|w\|^2
\ge c_1\|\rho^{1/2}w\|^2.
\tag{10}
$$

Increase the exterior subdivision radius so that the last lower bound exceeds \(M+1\) in Hilbert norm. This proves a gap for one global full-fast form compression. It does not assign a gap to the complement of a finite positive child eigenspace, or to a complete coarse child on its deep region.

Let \(D_{\rm f}\) be that closed form compression and

$$
R_{\rm f}(z)=(D_{\rm f}-z)^{-1}.
\tag{11}
$$

It is a single global inverse on the complete row system, holomorphic near the fixed real window. All matrix connection couplings inside the fast block are retained.

The inverse has the usual fixed polynomial weighted form maps. Use diagonal slow weights constant on each complete fast kernel, and the physical radius on a coercive or core row. Their softened versions \((L^2+r_a^2)^{b/2}\) commute with \(P_a\). On an intersection of fixed-width physical tubes, the slow squared radius differs from the physical squared radius only by the bounded fast squared norm. Hence \(r_a^2-r_b^2=O(1)\) there. Conjugating (5) changes its diagonal first-order part by \(O_b(L^{-1})\), and even its bounded-gradient off-diagonal connection by \(O_b(L^{-2})\). Coercivity gives weighted inversion for sufficiently large \(L\), with norms equivalent to the desired fixed polynomial weights. Reflection gives the dual weights. This uses one global inverse, not separately chosen annular inverses. The same argument, with the common physical weight commuting with \(P_\chi\), gives weighted inversion of \(H_\perp-z\).

## Exact retained operator

Use the form decomposition \(\mathscr H=\mathsf P\mathscr H\oplus\mathsf Q\mathscr H\), and write

$$
\mathbb H_\chi-z=
\begin{pmatrix}
A(z)&B\\
B^*&D_{\rm f}-z
\end{pmatrix}.
\tag{12}
$$

The entries are actual form maps. Define

$$
\begin{aligned}
\mathcal S(z)&=A(z)-BR_{\rm f}(z)B^*,\\
V(z)&=-R_{\rm f}(z)B^*,\\
\mathcal D(z)&=\binom1{V(z)},\qquad
\mathcal I=\binom10.
\end{aligned}
\tag{13}
$$

With \(X^\sharp(z)=X(\bar z)^*\), the exact factorization is

$$
\boxed{
\begin{pmatrix}1&-BR_{\rm f}\\0&1\end{pmatrix}
(\mathbb H_\chi-z)
\begin{pmatrix}1&0\\-R_{\rm f}B^*&1\end{pmatrix}
=
\begin{pmatrix}\mathcal S(z)&0\\0&D_{\rm f}-z\end{pmatrix}.
}
\tag{14}
$$

All factors act on the corresponding form domain or form dual. In particular

$$
\boxed{
(\mathbb H_\chi-z)\mathcal D(z)=\mathcal I\mathcal S(z),
\qquad
\mathcal D^\sharp(\mathbb H_\chi-z)\mathcal D=\mathcal S(z),
\qquad
\mathcal I^*\mathcal D=1.
}
\tag{15}
$$

The reflected dressed Gram is retained:
\[
\mathcal D^\sharp\mathcal D=1+V^\sharp V.
\]
It is not replaced by one.

For nonreal \(z\), (8) and (11) imply that the inverse in the following identity exists:

$$
(\mathbb H_\chi-z)^{-1}
=\mathcal D(z)\mathcal S(z)^{-1}\mathcal D^\sharp(z)
+\mathsf Q R_{\rm f}(z)\mathsf Q.
\tag{16}
$$

This is an exact Schur factorization of the actual global operator. No inverse of a source-change operator such as \(T_B\) is assumed.

Define the physical columns

$$
D_{\rm phys}(z)=\mathsf U_\chi^*\mathcal D(z),\qquad
I_{\rm phys}=\mathsf U_\chi^*\mathcal I.
\tag{17}
$$

They satisfy the global asymmetric physical identity and inverse formula

$$
\boxed{
(H_4-z)D_{\rm phys}(z)=I_{\rm phys}\mathcal S(z),
}
\tag{18}
$$

$$
\boxed{
(H_4-z)^{-1}
=D_{\rm phys}\mathcal S^{-1}D_{\rm phys}^\sharp
+\mathsf U_\chi^*\mathsf Q R_{\rm f}\mathsf Q\mathsf U_\chi.
}
\tag{19}
$$

Here \(\mathcal S(z)\) contains the full retained connection and all fast feedback. Equation (18) does not assert that it is already a direct sum of the complete product Hamiltonians plus a \(5/2\)-gain error.

## Full overlap

The retained physical coherence matrix is literally

$$
\mathcal G_\chi=\mathsf P P_\chi\mathsf P.
\tag{20}
$$

In the normalized retained chart coordinates its \(a,b\) entry is
\[
J_a^*\chi_a\chi_bJ_b,
\]
with the actual physical coordinate pullback, density, and Clifford transport. There is no orthogonality assumption for different rows. In particular (20) is a positive contraction, not an asserted projection with a uniform gap.

The physical dressed Gram is

$$
D_{\rm phys}^\sharp D_{\rm phys}
=\mathcal D^\sharp P_\chi\mathcal D.
\tag{21}
$$

Both (20) and (21) remain in the construction. The almost-kernels created by physical cutoffs are not divided out by a polar inverse.

On a deep \(31\) or \(22\) region, the corresponding retained child is still complete. On a comparable overlap an additional inner fast compression may be made using the genuine inner vacuum before point restriction. Its gap is available only on that separated support. A vector orthogonal to a selected finite leaf is not thereby in that fast complement.

## Kernel correspondence

For real \(E\le M\), there is an exact form-kernel isomorphism

$$
\boxed{
\ker(H_4-E)
\longleftrightarrow
\ker\mathcal S(E),\qquad
u\longmapsto \mathsf P\mathsf U_\chi u,\qquad
f\longmapsto \mathsf U_\chi^*\mathcal D(E)f.
}
\tag{22}
$$

Here the unweighted kernels are understood in their actual form domains. To prove the forward direction, set \(v=\mathsf U_\chi u\) and \(f=\mathsf Pv\). Its fast equation gives \(\mathsf Qv=-R_{\rm f}B^*f\), so \(v=\mathcal Df\) and \(\mathcal Sf=0\). If \(f=0\), the fast gap forces \(v=0\).

Conversely, \(\mathcal Sf=0\) gives \(v=\mathcal Df\) and \((\mathbb H_\chi-E)v=0\). By (8), \((1-P_\chi)v\) solves \((H_\perp-E)(1-P_\chi)v=0\), hence vanishes. Therefore \(v=\mathsf U_\chi u\), and (18) gives the original physical equation. The representation theorem places the reconstructed unweighted form solution in \(D(H_4)\).

The same argument applies to an admitted polynomially weighted local form-distribution kernel, with the minimal boundary condition at every artificial row boundary retained. Both \(R_{\rm f}\) and \((H_\perp-E)^{-1}\) have the fixed weighted inverse maps just described. Their gapped homogeneous equation has no nonzero polynomially weighted solution: weighted conjugation, or a cutoff energy argument followed by the gap, gives uniqueness. Thus the auxiliary component still vanishes and the two maps in (22) are inverse. This statement does not turn a negatively weighted kernel into an unweighted eigenvector; that is the separate threshold regularity step.

## Original source and full fast metric

Let \(\mathcal A\) be the actual active physical source after any already justified coisometric source change and exterior mismatch elimination:
\[
K_{\mathcal A}=H_4+\mathcal A\mathcal A^*.
\]
It retains every child probe, the complete \(22\) spectator, the true double-leaf count, core mismatch columns, and the finite parent border. Lift it without alteration:

$$
\mathcal A_\chi=\mathsf U_\chi\mathcal A,\qquad
\mathcal A_\chi^*\mathcal A_\chi=\mathcal A^*\mathcal A.
\tag{23}
$$

The lifted reference splits exactly as \(K_{\mathcal A}\oplus H_\perp\). Thus its physical source return is the original return, including all cross Grams.

Put

$$
a=\mathsf P\mathcal A_\chi,\qquad
d=\mathsf Q\mathcal A_\chi,\qquad
j(z)=a-BR_{\rm f}(z)d
=\mathcal D^\sharp(z)\mathcal A_\chi,
\tag{24}
$$

and keep the exact full-fast source metric

$$
M_d(z)=1+d^*R_{\rm f}(z)d.
\tag{25}
$$

It is boundedly invertible in the stated neighborhood, with
\[
M_d^{-1}=1-d^*(D_{\rm f}+dd^*-z)^{-1}d.
\]
At a real parameter below the fast gap \(M_d\ge1\). The fast inverse in this formula is the complete global one; its row cross entries are not discarded.

Eliminating that fast reference block gives exactly

$$
\boxed{
\mathcal S_{\mathcal A}(z)
=\mathcal S(z)+j(z)M_d(z)^{-1}j^\sharp(z).
}
\tag{26}
$$

For nonreal \(z\), the original physical return consequently has the exact realization

$$
\boxed{
1-\mathcal A^*(K_{\mathcal A}-z)^{-1}\mathcal A
=M_d^{-1}
-M_d^{-1}j^\sharp\mathcal S_{\mathcal A}^{-1}jM_d^{-1}.
}
\tag{27}
$$

This can be proved either by the two block inversions or by applying the Woodbury identity to
\[
1+\mathcal A_\chi^*(\mathbb H_\chi-z)^{-1}\mathcal A_\chi
=M_d+j^\sharp\mathcal S^{-1}j.
\]
It makes no source-Gram normalization and retains every source endpoint.

The whole finite border can be included as columns in \(\mathcal A\), or carried as a separate finite row and column through (14). In either representation its off-diagonal blocks remain. A full physical core row is not declared finite-dimensional.

## Selected boundary still required

The strict physical reference \(K_{\mathcal A}\), where already established, and the auxiliary gap provide the selected weighted inverse of the reference lift. Its retained compression is \(\mathcal S_{\mathcal A}^{-1}\). This does not automatically give a selected inverse of the unperturbed retained \(\mathcal S\), or an action of the raw return (27) on every negatively weighted source space.

The exact global identities (15), (18), and (27) remove the ambiguity between a physical coherent assembly and the compression of independent product returns. All original scalar partition currents have been canceled in (6) before restricting a fast sector. The remaining retained operator nevertheless contains the projected connection, the entire matrix (20), and the actual global fast feedback.

The outstanding analytic comparison is to place those terms, after the admissible comparable-overlap inner fast elimination, in the complete deep-product/coherent principal with its \(5/2\)-gain reflected source and its proved energy-factor placements. On a common fine collar a section difference of gain \(3/2\) paired with the slow connection of gain one has the required power; bounded-gradient coercive terms retain their separate actual support estimates. A complete coarse complement on a deep region cannot be treated as fast. The source-amplitude feedback is already controlled by [massive source Schur reduction](su4-massive-source-schur.md), and the actual \(22\) source transition by [complete two-pair source transition](su4-complete-two-pair-source-transition.md).

Accordingly, (22) supplies the exact physical kernel identification once a retained solution has been put in the unweighted form class. It does not supply that regularity, a threshold limiting absorption principle, or the missing global principal comparison by itself.
