# SU(4) unpenalized fine product

Date: 2026-10-23. Batch: 080. Status: a total-position limiting absorption estimate for the complete unpenalized surviving SU(2) factor, including its ground space and continuum, and the exact obstruction to putting that factor into the existing positive-source Gram. The unit [entry](../ENTRY.md) was reread in full. These deductions await independent review.

## Complete fine factor

Let \(P=P_2^+\) be the actual finite positive matching projection already present in the reference construction, and put \(q=1-P\). Fix
\[
I=[E_{\min},E_{\max}]\Subset(0,M),
\]
where the matching band contains every positive SU(2) point eigenvalue up to \(M\). No zero eigenspace is included in \(P\).

On the complete fine space set
\[
\mathscr H_{\mathrm f}
=\mathscr H_2\otimes L^2(\mathbb R_x^9\times\mathbb R_y^9),
\qquad K=H_2+T_{18},\qquad
T_{18}=-\tfrac12\Delta_{x,y}.
\]
All fixed Clifford and physical permutation factors are understood. Write
\[
\rho=\bigl(1+|B|^2+|x|^2+|y|^2\bigr)^{1/2},
\qquad \mathscr H_a=\{u:\rho^au\in\mathscr H_{\mathrm f}\},
\]
and use the full physical form graph
\[
\mathcal V=D((K+1)^{1/2}),\qquad
\mathcal V_a=\{u:\rho^au\in\mathcal V\},
\qquad \mathcal Y_a=(\mathcal V_{-a})^*.
\]
In particular the graph includes the actual child charge and all eighteen center derivatives.

The reduced resolvent is extended by zero on the removed finite positive child subspace before any position weight is applied:
\[
R_q(z)=(K-z)^{-1}(q\otimes1).
\]
The main estimate is
\[
\boxed{
\sup_{\substack{E\in I\\0<|\epsilon|\le1}}
\|R_q(E+i\epsilon)\|_{\mathcal Y_\sigma\to\mathcal V_{-\sigma}}
<\infty,\qquad \sigma>\tfrac12.
}
\tag{1}
\]
Both boundary values exist and are separately continuous in operator norm in this same pair of spaces. The statement includes the ground state and the complete low child continuum. It neither requires a child zero-energy LAP with exponent \(\sigma\) nor replaces physical child position by a scattering coordinate.

The finite positive point projection preserves all fixed weighted first form graphs. This follows from its actual weighted Sobolev vectors, the child spectral equation, and its commutation with the center derivatives. Thus \(q\) has the same boundedness. It need not commute with \(\rho\), and no such commutation is used below.

## Complementary energy split

Choose a real smooth function \(\ell\), equal to one on \([0,E_{\min}/4]\), supported below \(E_{\min}/2\), and set \(h=1-\ell\) on the nonnegative child spectrum. Decompose in the actual spectral slot:
\[
R_q(z)=R_q(z)\ell(H_2)+R_q(z)h(H_2).
\tag{2}
\]
First suppose \(1/2<\sigma<1\). Put
\[
W=\rho^{-\sigma},\qquad
W_{\mathrm c}=\langle(x,y)\rangle^{-\sigma},\qquad
W_B=\langle B\rangle^{-\sigma}.
\]

For the low term, the child spectral theorem gives free eighteen-dimensional resolvents at energies
\[
E-\lambda\in[E_{\min}/2,E_{\max}],
\qquad
\lambda\in\operatorname{supp}\ell\cap[0,\infty).
\]
The free positive-energy LAP therefore gives
\[
\sup_{E,\epsilon}
\|W_{\mathrm c}R_q(E+i\epsilon)\ell(H_2)W_{\mathrm c}\|
\le C_{I,\sigma}.
\tag{3}
\]
The statement remains valid when \(\lambda=0\) is an actual child eigenvalue. It is a direct integral with a uniform free constant, so no smooth child spectral representation is required.

Now define the bounded scalar multiplier
\[
m_{\mathrm c}=
\left(\frac{\langle(x,y)\rangle}{\rho}\right)^\sigma,
\qquad W=m_{\mathrm c}W_{\mathrm c}.
\]
Since the two scalar position multipliers commute,
\[
WR_q(z)\ell(H_2)W
=m_{\mathrm c}
\bigl[W_{\mathrm c}R_q(z)\ell(H_2)W_{\mathrm c}\bigr]
m_{\mathrm c}.
\tag{4}
\]
The factors \(m_{\mathrm c}\) remain outside the bracket. They are never commuted through the child spectral cut.

For the high term, Fourier transform all eighteen center variables and set
\[
\lambda=E-\tfrac12|p|^2.
\]
When \(\lambda\ge E_{\min}/8\), it belongs to a fixed compact positive interval below \(M\). The actual [SU(2) continuous-channel LAP](su2-continuous-channel.md), together with the finite positive point removal already used there, gives
\[
\sup_{\lambda,\epsilon}
\|W_B(H_2-\lambda-i\epsilon)^{-1}qW_B\|<\infty.
\tag{5}
\]
The retained zero eigenspace and any point spectrum above \(M\) have a uniform spectral gap from this interval, so their contribution is bounded by the spectral theorem. Every accessible positive point eigenvalue has already been removed by the original \(P\).

Equation (28) of that same note supplies
\[
W_Bh(H_2)W_B^{-1}\in\mathcal B(\mathscr H_2).
\]
Thus (5) also holds with the actual factor \(h(H_2)\). When \(\lambda<E_{\min}/8\), that factor is supported at child energies at least \(E_{\min}/4\), so the ordinary resolvent estimate gives a uniform gap. The direct integral consequently proves
\[
\sup_{E,\epsilon}
\|W_BR_q(E+i\epsilon)h(H_2)W_B\|
\le C_{I,\sigma}.
\tag{6}
\]

The second bounded scalar multiplier is
\[
m_B=\left(\frac{\langle B\rangle}{\rho}\right)^\sigma,
\qquad W=m_BW_B.
\]
Exactly as in (4),
\[
WR_q(z)h(H_2)W
=m_B\bigl[W_BR_q(z)h(H_2)W_B\bigr]m_B.
\tag{7}
\]
Combining (3)–(7) yields
\[
\boxed{
\sup_{E,\epsilon}
\|\rho^{-\sigma}R_q(E+i\epsilon)\rho^{-\sigma}\|<\infty,
\qquad \sigma>\tfrac12.
}
\tag{8}
\]
For larger exponents choose an intermediate exponent in \((1/2,1)\) and add bounded position multipliers on both ends.

The new point relative to the two-position estimate (26) of the SU(2) continuous-channel note is the use of a different bounded scalar factor on each spectral piece. The low piece uses only the center weight; the high piece uses only the child weight. Each is bounded with the single total weight \(\rho^{-\sigma}\). There is no loss to a product of two independent weights.

## Boundary and full form graph

For completeness, the actual positive child LAP needed in (5) has norm-continuous weighted boundary values after an arbitrarily small weight slack. Here is a direct passage from its weak limiting-absorption realization.

Fix \(1/2<\sigma_0<\sigma\). The \(\sigma_0\) LAP and the weighted charge energy identity bound the weighted child resolvent uniformly into the weighted first form graph. On a fixed compact physical region that graph controls \(H^1\), because all polynomial coefficients there are bounded. Rellich compactness, applied also to the adjoint, gives common finite-rank approximations to both localized ends. Outside a radius \(R\), the additional multipliers \(\langle B\rangle^{-(\sigma-\sigma_0)}\) give an error \(O(R^{-(\sigma-\sigma_0)})\). The selected weak boundary continuity of the actual Mourre realization therefore becomes norm continuity at exponent \(\sigma\). This argument is only for the Hilbert-to-Hilbert weighted resolvent; it does not assert local compactness from the full form dual to the full form graph.

The resulting child norm continuity is uniform on the compact interval in (5). On its gapped complement the resolvent identity gives uniform ordinary norm continuity. The free positive-energy resolvent in (3) is likewise norm-continuous uniformly in its compact energy interval. The two direct integrals and the fixed factors in (4), (7) therefore show
\[
R_q(z)\longrightarrow R_q(E\pm i0)
\quad\text{in }\mathcal B(\mathscr H_\sigma,\mathscr H_{-\sigma}),
\tag{9}
\]
continuously on each closed half-neighborhood of \(I\).

The passage to the full graph uses the actual first-order charge and center kinetic form. Since \(\rho\) has bounded gradient, its bounded truncated powers obey the weighted IMS identity. If
\[
(K-z)u=qf,
\]
it gives, uniformly for \(\operatorname{Re}z\) in a fixed bounded interval,
\[
\|u\|_{\mathcal V_{-\sigma}}^2
\le C_\sigma\left(
\|u\|_{\mathscr H_{-\sigma}}^2+
|\langle qf,\rho^{-2\sigma}u\rangle|
\right).
\tag{10}
\]
The weight commutator is bounded by \(C_\sigma\rho^{-1}\) relative to the weight. No control of the full ambient kinetic form by \(H_2\) is assumed.

For \(f\in\mathscr H_\sigma\), (8), (10), and the weighted boundedness of \(q\) prove
\[
R_q(z):\mathscr H_\sigma\longrightarrow\mathcal V_{-\sigma}.
\]
Reflection gives \(R_q(z):\mathcal Y_\sigma\to\mathscr H_{-\sigma}\). Applying (10) to this latter realization and using
\[
|\langle qf,\rho^{-2\sigma}u\rangle|
\le C_\sigma\|f\|_{\mathcal Y_\sigma}
\|u\|_{\mathcal V_{-\sigma}}
\]
then proves (1).

There is also a direct norm-continuity argument which avoids a false compactness claim at form order zero. For \(u_z=R_q(z)f\), \(v=u_z-u_{z'}\), the exact difference equation is
\[
(K-z)v=(z-z')u_{z'}.
\]
The weighted energy identity gives
\[
\|v\|_{\mathcal V_{-\sigma}}^2
\le C_\sigma\left(
\|v\|_{\mathscr H_{-\sigma}}^2+
|z-z'|\,
\|u_{z'}\|_{\mathscr H_{-\sigma}}
\|v\|_{\mathscr H_{-\sigma}}
\right).
\tag{11}
\]
Starting from (9), this first proves norm continuity from \(\mathscr H_\sigma\) to \(\mathcal V_{-\sigma}\). Reflection gives norm continuity from \(\mathcal Y_\sigma\) to \(\mathscr H_{-\sigma}\), and a second application of (11) proves it in the full space pair of (1). Bounded weight truncations and density justify these identities before taking the boundary limit.

Thus the selected complete \(q\)-product response is available on positive data in \(\mathcal Y_\sigma\), with output in \(\mathcal V_{-\sigma}\), for every \(\sigma>1/2\). This does not invert arbitrary forcing in a negative weighted space, or by itself upgrade a previously constructed critical field whose equation has not yet supplied positive weighted data.

## Actual two-pair source obstruction

The positive-source row has a different range from the complete physical fine space. Retain the notation of [complete two-pair source transition](su4-complete-two-pair-source-transition.md):
\[
P_1=P\otimes1,\quad P_2=1\otimes P,\quad
N=P_1+P_2,\quad
P_\vee=P_1+P_2-P_1P_2,\quad
\mathscr R=P_\vee\mathscr H_{22}.
\]
On \(\mathscr R\), \(C_0=\sqrt\gamma N^{1/2}\), and the actual physical column is \(A_{22}=I_{22}C_0\). Its double-positive sector has amplitude \(\sqrt{2\gamma}\), exactly as before. Every physical cut and all cross entries with other source rows remain inside \(I_{22}\).

Let \(J_0\) be the actual normalized exterior section of the breaking pair and retain the full surviving-child factor:
\[
\mathcal J=1_{\mathscr H_2}\otimes J_0\otimes1_y.
\]
Unlike the positive-leaf map \(V=\iota\otimes J_0\), this map has the full fine domain. Exact multiplication gives
\[
\boxed{
P_1\mathcal Jq=0,\qquad
P_\vee\mathcal Jq=P_2\mathcal Jq,\qquad
C_0P_\vee\mathcal Jq=\sqrt\gamma\,P_2\mathcal Jq.
}
\tag{12}
\]
The unpenalized surviving factor is seen only through the breaking pair's positive point projection. On an actual comparable breaking neck that component has the positive-point tail already proved in the source-transition note. Meanwhile
\[
(1-P_\vee)\mathcal Jq=(1-P_2)\mathcal Jq
\tag{13}
\]
is still a complete physical slow coefficient. It is not a fast complement.

The failed normalization is explicit. Put
\[
B_+=J_0^*P_{\rm break}J_0,
\]
and let \(N^\dagger\) denote \(N^{-1}\) on \(\mathscr R\), extended by zero. Then
\[
\boxed{
\mathcal J^*N^\dagger\mathcal J
=P\otimes(1-\tfrac12B_+)+q\otimes B_+.
}
\tag{14}
\]
The first summand is precisely the uniformly invertible Gram used for the positive-leaf transition. The operator \(B_+\) is finite rank in the breaking center variables and has an infinite-dimensional kernel. Its outer identity remains present. Therefore the second summand has no uniform lower bound and supplies no isometric lift of the complete \(q\)-factor into the original positive-source space.

This obstruction does not change under the accepted exact source coisometry or under retaining the complete fast Schur metric. Neither operation creates a positive-source coordinate for (13), and neither authorizes assigning it an additional mass \(\gamma\).

## Literal cut and physical overlap

For a scalar invariant-radius cut product \(m\) in its original placement, extended as necessary to the common frame, the exact source identity is
\[
\boxed{
\frac{C_0P_\vee m\mathcal Jq}{\sqrt\gamma}
=P_2m\mathcal Jq+
\bigl(1-(2-\sqrt2)P_2\bigr)P_1m\mathcal Jq.
}
\tag{15}
\]
Let \(m_0\) be that same complete scalar product evaluated at the surviving child coordinate \(B=0\). Then
\[
P_1m\mathcal Jq=P_1(m-m_0)\mathcal Jq.
\]
On the admitted comparable neck, the actual invariant-radius comparison gives
\[
|m-m_0|\le CR^{-2}|B|^2.
\]
If \((\psi_\alpha)\) is an orthonormal basis of the finite positive surviving-child space, each required moment falls on the bra
\[
(m-m_0)\psi_\alpha,\qquad
\|\langle B\rangle^j(m-m_0)\psi_\alpha\|
\le C_jR^{-2}.
\tag{16}
\]
Weighted Cauchy–Schwarz, including the positive ket's moments, therefore gives the scalar source leakage two powers of total radius. It makes no moment assumption on an arbitrary \(q\)-valued input. The term with \(P_2\) has arbitrary gains after its actual comparable breaking-neck support is retained. If a relative-cone cut \(\kappa\) is present, combine its lifted scalar product with \(m\) before taking \(m_0\); do not commute \(\kappa\) through \(q\).

There is an exact physical overlap identity, distinct from this scalar calculation. Write the two actual embeddings in a common collar as
\[
I_{22}=B_{22}J_{\mathrm o},\qquad
I_{211}=B_{211}J_{\mathrm f},\qquad
E_{\rm sec}=J_{\mathrm f}-J_{\mathrm o}\mathcal J,
\]
and define
\[
\Gamma=J_{\mathrm o}^*B_{22}^*B_{211}J_{\mathrm o},
\qquad
E_{\rm geom}=J_{\mathrm o}^*B_{22}^*B_{211}E_{\rm sec}.
\]
Every original cut, frame factor and density is included. Thus
\[
\boxed{
C_0P_\vee I_{22}^*I_{211}\kappa q
=C_0P_\vee\Gamma\mathcal J\kappa q+
C_0P_\vee E_{\rm geom}\kappa q.
}
\tag{17}
\]
The accepted actual section comparison gives the second term its gain \(3/2\) from the full fine form graph to the coarse Hilbert space. Its adjoint is Hilbert-to-form-dual. This does not imply an unfiltered Hilbert-to-Hilbert or form-to-form gain.

If \(\Gamma\) is the literal scalar fiber expectation of the cut product, (15)–(16) apply to that scalar placement. If a prescribed zero-fast representative \(m\) is used instead, the additional term
\[
C_0P_\vee(\Gamma-m)\mathcal J\kappa q
\]
remains explicitly. A finite frame matrix remains inside \(\Gamma\) as well. No pointwise estimate on a prescribed representative replaces this exact Gram.

In contrast to the decaying positive-source extraction, the physical overlap on (13) has order zero. Choose a nonzero \(a_0=q\phi\), with \(\phi\) a compactly supported physical form vector, and center packets escaping along an actual common \(22\)-to-\(211\) overlap ray. The positive point vectors are Schwartz, so \(a_0\) has all fixed spatial moments needed for this particular packet construction. The accepted section comparison and the nonzero limiting scalar cut give a lower bound on the physical overlap norm, whereas (12), (15)–(17) make its positive-source extraction tend to zero. Translating the packets and multiplying their amplitude by \(R^\sigma\) gives the same distinction in the matched negative weighted graph. Hence an order-zero physical incidence cannot be replaced by the positive-source Gram.

## Consequence for the retained assembly

Equations (1)–(11) provide a complete regular-weight response for the unpenalized fine kinetic operator
\[
qH_2q+T_{18}.
\]
It contains the child ground space, continuum and the inaccessible higher point spectrum. Equations (12)–(17) show why this response must be carried by the actual physical kinetic incidence across the common fine atlas: the original positive-source row has no uniformly normalized coordinate for it.

A mass-scaled Jacobi rotation of the eighteen center variables commutes with \(H_2\), \(q\) and \(T_{18}\), and preserves the total radius. Thus this product estimate is unchanged under the actual center-coordinate transformations that keep the surviving pair fixed. It does not identify coordinates with different surviving pairs or discard their physical transition.

The source count \(2\gamma\), the full fast Schur metric, all actual cut Gram entries and every lifted probe remain in their original places. The remaining global task is the selected realization of the coupled kinetic incidence and its actual source equation. This note supplies its unpenalized complete-product estimate; it does not assert that the full assembled physical return is already invertible or that every critical field automatically lies in its regular selected range.
