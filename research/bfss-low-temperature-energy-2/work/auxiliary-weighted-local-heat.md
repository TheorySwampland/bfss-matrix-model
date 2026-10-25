# Auxiliary weighted local heat

The completed local heat comparisons extend to an arbitrary auxiliary gauge representation with its own thermal weight. The auxiliary weight stays at the original inverse temperature. The bound requires no auxiliary Casimir estimate: the complete auxiliary charge remains inside the eliminated positive Gauss square until that square is dropped.

This supplies a representation-uniform local induction input. It does not assert a global charged heat theorem or a comparison for an auxiliary Hamiltonian depending on the original coordinates. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This new extension has not undergone independent review; the earlier local heat and geometric lemmas are used in their stated domains.

## Local domain and constant

Let \(G=SU(N)\), let \(\Omega\) be a gauge-invariant open Cartesian region, and write

\[
\mathscr H_\Omega=L^2(\Omega)\otimes\mathscr F_N.
\]

Let \(H_\Omega\) be the original unrestricted massless BFSS Dirichlet realization on this space. The averaged-supercharge identity in [auxiliary charge heat induction](auxiliary-charge-heat-induction.md) gives its nonnegative closed form, before any singlet condition:

\[
H_\Omega\succeq0.
\tag{1}
\]

Its form is gauge invariant, so the resulting self-adjoint operator strongly commutes with the original unitary gauge action. Dirichlet restriction is taken in the original Cartesian variables, with the original energy zero.

Use one of the completed local classes below, with all geometric parameters independent of the auxiliary representation:

* The finite dense covered regions of [positive shell heat composition](positive-shell-heat-composition.md), with its raw coverage, pair profile, retained-dimension bound, and radius assumptions.
* The actual capped-moment regions of [capped collision logarithm](capped-collision-logarithm.md), with its stated residual, capped logarithmic moment, and scale conditions.
* The bounded-width physical block regions of [fixed affine cold atlas](fixed-affine-cold-atlas.md): at most a fixed number \(s_0\) of complete separated blocks, the stated fixed internal and raw normal widths, no buffer, a fixed lower gap margin depending on those widths and temperature, and the center-radius bound. This strengthens [bounded cluster physical heat](bounded-cluster-physical-heat.md) by removing its radius-dependent gap condition. The center patch count and physical atlas cost are included.
* The fixed-block-count regions of [intermediate block heat](intermediate-block-heat.md), and their variable-count union in [physical class warming](physical-class-warming.md). Their bounded raw operator widths, complete cross-block gap \(g\ge cM\), retained-dimension condition \(h\log(e+M)\le A_hN^2\), and center-radius bound are all required. The invariant coarse partition is performed on physical Dirichlet regions before choosing the intermediate time for each block count.
* The bounded-core, arbitrary-buffer regions of [low rank buffer heat](low-rank-buffer-heat.md). A rank-\((N-q)\) core compression has fixed centered operator width, all buffer entries remain unrestricted within the total radius, and no gap condition is required. Its general constant is \(\exp[CN^2+CNq\log(e+D)]\); imposing \(q\log(e+D)\le A N\) gives an extensive constant compatible with (2).

Denote the resulting original local heat constant by \(A_{N,D}(\beta)\). For the first two classes it has the form

\[
A_{N,D}(\beta)
=\exp\!\left[C_\beta N^2+C_\beta N\log(\mathrm e+D)\right].
\tag{2}
\]

The bounded-width cold class has its sharper established constant
\(\exp[C N^2+C_{s_0}\log(\mathrm e+D/R_{\rm c})]\), where \(R_{\rm c}>0\) denotes its fixed internal width parameter. Its constants also retain the stated normal width, gap margin, and temperature range. The larger form (2) may be used there. Constants are uniform on the same compact positive temperature intervals as the corresponding local theorem. The original fermion dimension is already included in \(A_{N,D}\).

For fixed block count \(M\), the intermediate theorem has constant \(\exp[CN^2+CM\log(e+D/R_{\rm c})]\); after the physical coarse partition, the union over all admissible counts has the larger form (2). All geometric constants and the coarse partition remain independent of the auxiliary module.

## Weighted theorem

Let \(\mathscr V\) carry a strongly continuous unitary representation of \(G\). Let \(R\succeq0\) be self-adjoint on \(\mathscr V\), and assume that every spectral projection of \(R\) commutes with that representation. Fix \(\beta>0\) for which

\[
\operatorname{Tr}_{\mathscr V}e^{-\beta R}<\infty.
\tag{3}
\]

Define the joint constrained Hilbert space and tensor-sum Hamiltonian by

\[
\mathscr H_{\Omega,\mathscr V}^{\rm phys}
=(\mathscr H_\Omega\otimes\mathscr V)^G,
\qquad
H_{\Omega,\mathscr V}
=\left.(H_\Omega\otimes1+1\otimes R)\right|_{\mathscr H_{\Omega,\mathscr V}^{\rm phys}}.
\tag{4}
\]

Then

\[
\boxed{
\operatorname{Tr}_{\mathscr H_{\Omega,\mathscr V}^{\rm phys}}
e^{-\beta H_{\Omega,\mathscr V}}
\le A_{N,D}(\beta)
\operatorname{Tr}_{\mathscr V}e^{-\beta R}.
}
\tag{5}
\]

The original gauge constraint is shared between the two factors. Neither factor is required to be separately neutral. An original positive regulator with floor \(m_D\) on \(\Omega\) contributes the additional factor \(e^{-\beta m_D}\) to (5), under the regulator hypotheses of the cited local theorem.

## Finite representation comparison

First let \(\mathscr W\) be any finite-dimensional unitary \(G\)-module. The actual chart argument applies to jointly equivariant functions with values in \(\mathscr F_N\otimes\mathscr W\). Its ambient partition, isometry, geometric determinant, and scalar density bounds are unchanged. Gauge covariance uses only the unitarity of the complete representation.

The normal momentum square contains the complete original and auxiliary Gauss generator. The comparison drops that whole nonnegative square; it never estimates the auxiliary generator or separates one of its cubic terms. The original potential and Yukawa operator act trivially on \(\mathscr W\). After the isometric chart map, the ordinary target operator is therefore the same target used in the local proof, tensored with \(1_{\mathscr W}\).

The only new target heat factor is \(\dim\mathscr W\). Unrestricted positivity (1) supplies the warm-time step in every joint sector; the bounded-width cold comparison is already at the original temperature. Thus the same local constant satisfies

\[
\boxed{
\operatorname{Tr}_{(\mathscr H_\Omega\otimes\mathscr W)^G}
e^{-\beta(H_\Omega\otimes1)}
\le A_{N,D}(\beta)\dim\mathscr W.
}
\tag{6}
\]

This is a consequence of the representation-independent physical comparison, rather than an inference from a singlet-only heat estimate. Its constants do not depend on the highest weight, dimension, or Casimir of \(\mathscr W\).

For the variable-count union, the coarse cutoffs in [physical class warming](physical-class-warming.md) are scalar and gauge invariant. They therefore preserve joint equivariance with \(\mathscr W\), with the same IMS cost. Every resulting operator is the original nonnegative Dirichlet operator in that joint sector. Each piece may then be warmed to its own \(t_0/\sqrt M\), and the fixed-affine atlas again drops the complete positive Gauss square. The proof of (6) thus applies to this union with its stated sum over \(M\); no auxiliary charge enters the coarse or inner debt.

The arbitrary-buffer class uses a different representation-independent transfer. Its single orbit-normalized ambient cutoff is an isometry for the complete jointly equivariant module and retains every original spatial derivative. The exact projected external supercharge is positive on that full ordinary target, so reducing its coefficient introduces no auxiliary generator. The final free comparison acts as the identity on \(\mathscr W\). This proves (6) with the buffer constant just stated; no gauge slice, auxiliary Casimir, or separately neutral buffer is used.

The auxiliary energy can also be kept explicitly during the warm comparison. On a finite spectral cutoff of \(R\), the chart map \(T\) intertwines \(R\): all scalar cutoffs commute with it, and all auxiliary group unitaries commute with it. If the local massless comparison has debt \(E\), positivity gives the form inequality

\[
\beta(H_\Omega\otimes1+1\otimes R)
\succeq_T
\tau K_{\rm target}+\beta R_{\rm target}-\tau E,
\qquad 0<\tau\le\beta.
\tag{7}
\]

The notation \(\succeq_T\) means comparison after applying the isometry to the source form vector. The target heat factors as \(e^{-\tau K}\otimes e^{-\beta R}\). It is not a comparison with \(\tau R\); no trace at a warmer auxiliary temperature is required.

## Infinite auxiliary space

The tensor-sum form in (4) is the closed nonnegative form with domain

\[
\mathcal Q(H_\Omega\otimes1)
\cap\mathcal Q(1\otimes R).
\tag{8}
\]

The two factors strongly commute. The Haar projection onto joint invariants commutes with their spectral projections, so (4) is a reducing form restriction. This defines the operator without imposing domains for individual auxiliary Lie generators.

Let \(P_L=1_{[0,L]}(R)\). Equation (3) gives

\[
\operatorname{rank}P_L
\le e^{\beta L}\operatorname{Tr}_{\mathscr V}e^{-\beta R}<\infty.
\tag{9}
\]

Thus \(\mathscr W_L=P_L\mathscr V\) is a finite-dimensional invariant \(G\)-module, and \(P_L\uparrow1\) strongly. Diagonalize \(R\) on \(\mathscr W_L\); each eigenspace \(\mathscr W_{L,r}\) is gauge invariant. Since the original operator acts on the other tensor factor, the restricted joint trace is exactly

\[
\begin{aligned}
Z_L
&=\sum_{r\le L}e^{-\beta r}
\operatorname{Tr}_{(\mathscr H_\Omega\otimes\mathscr W_{L,r})^G}
e^{-\beta(H_\Omega\otimes1)}\\
&\le A_{N,D}(\beta)
\operatorname{Tr}_{\mathscr W_L}e^{-\beta R},
\end{aligned}
\tag{10}
\]

by (6). The auxiliary cutoffs commute with the joint Hamiltonian and the Haar projector. Normal monotone convergence of the positive trace gives

\[
\operatorname{Tr}_{\mathscr H_{\Omega,\mathscr V}^{\rm phys}}
e^{-\beta H_{\Omega,\mathscr V}}
=\lim_{L\to\infty}Z_L,
\tag{11}
\]

which proves (5) and its finiteness.

For the underlying form core, first apply \(P_L\) and then approximate in the original compactly supported smooth Dirichlet core. Haar averaging preserves support inside \(\Omega\): the orbit of a compact subset is compact and remains in the invariant open region. These averaged finite-cutoff cores are dense in the joint invariant form domain. On each finite auxiliary block all auxiliary generators are bounded; their norms are never used in the comparison. Form closure and (11) therefore require no differentiability assumption on arbitrary infinite-dimensional auxiliary vectors.

## Representation multiplicity

The same result can be stated without choosing an auxiliary weight. Decompose the original local Hilbert space under the compact group:

\[
\mathscr H_\Omega
=\bigoplus_{\pi\in\widehat G}V_\pi\otimes\mathscr M_\pi,
\qquad
H_\Omega=\bigoplus_\pi1_{V_\pi}\otimes h_\pi,
\qquad
z_\pi(\beta)=\operatorname{Tr}_{\mathscr M_\pi}e^{-\beta h_\pi}.
\tag{12}
\]

Taking \(\mathscr W=V_\pi^*\) in (6) and using
\((V_\pi\otimes V_\pi^*)^G\cong\mathbb C\) gives

\[
\boxed{z_\pi(\beta)\le A_{N,D}(\beta)\dim\pi.}
\tag{13}
\]

Conversely, decompose an auxiliary module as
\(\mathscr V=\bigoplus_\sigma V_\sigma\otimes\mathscr L_\sigma\).
Strong gauge commutation gives
\(R=\bigoplus_\sigma1_{V_\sigma}\otimes r_\sigma\).
The exact joint trace is

\[
\sum_\pi z_\pi(\beta)
\operatorname{Tr}_{\mathscr L_{\pi^*}}e^{-\beta r_{\pi^*}}.
\tag{14}
\]

There is no extra factor \(\dim\pi\) in this equality. Inserting (13) gives precisely \(A_{N,D}(\beta)\operatorname{Tr}_{\mathscr V}e^{-\beta R}\). Nonnegative sums justify the passage by Tonelli. Thus (5) and the dimension-normalized local multiplicity bound (13) are equivalent.

## Scope of the induction input

The theorem retains the actual joint charge and controls its local multiplicity uniformly. It applies only on the stated dense, capped, bounded-width cold, intermediate-block, or bounded-core arbitrary-buffer regions and their proved physical unions, with geometric constants fixed independently of the auxiliary sector. It does not supply missing global shell coverage or a heat bound on an unrestricted collision region.

The auxiliary operator in (4) acts only on \(\mathscr V\) and is independent of the original coordinates. A varying auxiliary Hamiltonian, a connection that transports its weight, or additional mixed interactions requires a separate operator comparison. Nor does (13) bound the full unconstrained trace by summing it over all representations without a summable weight. These are distinct steps from the local weighted induction input proved here.
