# SU(4) coherent connection counterterm

Date: 2026-10-20. Batch: 066. Status: an exact simultaneous correction of the compressed product return in the common free model, a positive connection realization with the correct coherent resolvent, and an explicit scaling test showing why that correction is critical at the opening. This identifies the operator that an actual coherent synthesis must reproduce. It does not replace the actual synthesis by the free connection or establish the final physical threshold inverse. The unit [entry](../ENTRY.md) was reread in full.

The inputs are the actual [comparable interface source](su4-comparable-interface-source.md), [mixed source discrepancy](su4-mixed-source-discrepancy.md), [finite network source](su4-finite-network-source.md), and [finite angular interface](su4-finite-angular-interface.md). The distinction below concerns the physical return itself, before a conclusion about its selected kernel.

## Exact common return

Work on one common finite positive leaf of energy \(e\), with its complete finite Clifford factor. Subtract \(e\), write

$$
T=-\frac12\Delta_{\mathbb R^d},\qquad
b=T+\gamma,\qquad
R_b(z)=(b-z)^{-1},\qquad \gamma>0,
\tag{1}
$$

and use \(d=18\) for the inherited single-leaf fine model. The same calculation is valid with the usual exterior Dirichlet realization. Let \(w_1,\ldots,w_n\) be the unchanged smooth common-center incidence weights on this model, with

$$
\sum_{j=1}^n w_j^2=1,\qquad
Wf=(w_1f,\ldots,w_nf).
\tag{2}
$$

The weights act on the right in every displayed expression. Set

$$
M(z)=1-\gamma R_b(z),\qquad
M_{\mathrm{cmp}}(z)=\sum_j w_jM(z)w_j.
\tag{3}
$$

Here \(M\) is the physical return of \(T\) relative to \(T+\gamma\). The second operator is the compressed independent-product candidate. Even when the physical column and every local model are exactly equal, they are related by the nonzero identity

$$
\boxed{
\begin{aligned}
M-M_{\mathrm{cmp}}
&=\gamma\left(\sum_jw_jR_bw_j-R_b\right)\\
&=-\frac{\gamma}{2}\sum_j[w_j,[w_j,R_b]].
\end{aligned}}
\tag{4}
$$

The last equality follows by expanding the double commutator and using (2) on both sides of \(R_b\). No source Gram has been approximated.

For comparison with the actual whole-column algebra, let \(I_0\) be a fixed isometric physical embedding in this ideal model and put

$$
I=D=I_0W^*,\qquad
J=\sqrt\gamma\,W,\qquad
A=IJ=\sqrt\gamma\,I_0.
\tag{5}
$$

Complete \(W\) to a unitary \([W,Z]\) on the finite path index and set \(K=\sqrt\gamma\,Z\). Then

$$
IK=0,\qquad A^*D-J^*=0,\qquad
F=I_0\bigl([T,w_1],\ldots,[T,w_n]\bigr).
\tag{6}
$$

Thus the mismatch column and dressed source Gram discrepancy vanish, while the raw differential synthesis source \(F\) does not. The exact correction to the compressed return is

$$
\boxed{
A^*R_A(z)F(z)R_{b,\oplus}(z)J
 =\gamma R_b\sum_j[T,w_j]R_bw_j
 =M-M_{\mathrm{cmp}},
}
\tag{7}
$$

where \(R_A=I_0R_bI_0^*\) on the physical model and \(R_{b,\oplus}\) is the diagonal product inverse. The second equality uses
\[
R_b[T,w_j]R_b=[w_j,R_b].
\]

Consequently an estimate for the compressed interface, including all of its massive couplings, does not remove the correction (7). It is present when every geometric source discrepancy is zero.

## Critical size at the opening

Suppose the weights depend only on direction outside a fixed radius. For smooth test functions supported in a fixed exterior annulus let
\[
(\mathcal U_Rf)(x)=R^{-d/2}f(x/R).
\]
On their dilated support, the weights are unchanged under \(\mathcal U_R\) and
\[
\mathcal U_R^*T\mathcal U_R=R^{-2}T.
\]

At the opening \(z=0\), normalize the two returns by the same positive massive operator:

$$
\mathcal L=b^{1/2}Mb^{1/2}=T,\qquad
\mathcal L_{\mathrm{cmp}}=b^{1/2}M_{\mathrm{cmp}}b^{1/2}.
\tag{8}
$$

The resolvent expansion on the fixed smooth test core gives

$$
\boxed{
R^2\mathcal U_R^*
(\mathcal L_{\mathrm{cmp}}-\mathcal L)
\mathcal U_R
\longrightarrow
v_W:=\frac12\sum_j|\nabla w_j|^2
}
\tag{9}
$$

in the corresponding core form pairing. Indeed, after dilation,
\[
(\gamma+R^{-2}T)^{-1}
 =\gamma^{-1}-\gamma^{-2}R^{-2}T+O(R^{-4}),
\]
while
\[
\sum_jw_jTw_j-T
 =\frac12\sum_j|\nabla w_j|^2.
\]
The two factors \((\gamma+R^{-2}T)^{1/2}\) in (8) tend to \(\sqrt\gamma\). These identities give the sign and coefficient in (9). The expansion is used only on this fixed smooth core; no unbounded-operator norm expansion is asserted.

If \(v_W\) is nonzero on the chosen annulus, take \(f\) supported there with \(\langle f,v_Wf\rangle>0\), and set
\[
f_R=R\mathcal U_Rf.
\]
The sequence has bounded critical weighted first-form norm, tends weakly to zero in that space, and (9) gives

$$
\langle f_R,
(\mathcal L_{\mathrm{cmp}}-\mathcal L)f_R\rangle
\longrightarrow \langle f,v_Wf\rangle>0.
\tag{10}
$$

The low-frequency test therefore excludes compactness from the critical weighted form space to its dual. This is an inverse-square interface contribution. Spatial decay of its coefficient alone does not make it a strictly better-than-two-power source. It must be incorporated or cancelled in the principal construction.

## Positive parallel connection

There is a direct positive realization of the correctly coherent free operator. Put

$$
P=WW^*,\qquad Q=1-P,\qquad
\Gamma_j=[P,\partial_jP],\qquad
\nabla_j^\parallel=\partial_j+\Gamma_j.
\tag{11}
$$

The matrices \(\Gamma_j\) are skew-adjoint. The projection identity \(P^2=P\) gives

$$
\partial_jP+[\Gamma_j,P]=0.
\tag{12}
$$

The real incidence vector in (2) also satisfies \(W^*\partial_jW=0\). It follows exactly that

$$
\nabla_j^\parallel(Wf)=W\partial_jf.
\tag{13}
$$

Define the Friedrichs form

$$
\mathfrak h_\parallel[u]
 =\frac12\sum_j\|\nabla_j^\parallel u\|^2
  +\gamma\|Qu\|^2.
\tag{14}
$$

The low bundle \(P\mathscr H\) and its orthogonal complement reduce the associated operator \(H_\parallel\), by (12). Equation (13) identifies its low restriction with \(T\), while the complementary restriction is at least \(\gamma\). Hence, first for nonreal \(z\) and then in every admitted selected free boundary realization,

$$
\boxed{
H_\parallel W=WT,\qquad
W^*(H_\parallel-z)^{-1}W=(T-z)^{-1}.
}
\tag{15}
$$

This works for any finite number of incidence paths. It requires no global choice of a basis for the complementary bundle. A higher-rank coherent frame has its induced connection \(W^*dW\); the zero induced connection used in (13) is the actual real scalar incidence situation, tensored with its unchanged finite leaf fiber.

For the angular weights, \(\Gamma_j=O(r^{-1})\) and \(\partial_i\Gamma_j=O(r^{-2})\). The differential expression is

$$
H_\parallel
 =T+\gamma Q
  -\sum_j\Gamma_j\partial_j
  -\frac12\sum_j(\partial_j\Gamma_j+\Gamma_j^2).
\tag{16}
$$

Thus the difference from the ordinary angular mass operator \(T+\gamma Q\) consists of precisely critical connection terms. Its positivity comes from (14). The ordinary angular mass operator solved in the finite-angular note and the parallel operator in (14) are different positive operators; they are not interchanged by a compact-perturbation assertion.

Equations (4)–(7) are the return-level correction, and (11)–(15) give a coherent positive operator realization with the correct low free resolvent. They do not identify either correction with the full physical SU(4) source without its actual comparison maps.

## Actual common fine synthesis

The common fine collar has an actual local source cancellation, rather than only the ideal calculation above. Retain the full normalized local columns and their original energy factors:

$$
(H_4-z)D_p(z)=I_p(h-z)+F_p(z),\qquad
p_p=w_p^2,\qquad \sum_pp_p=1.
\tag{17}
$$

On the admitted common fine region, define

$$
D_{\mathrm{coh}}=\sum_pD_pp_p,\qquad
I_{\mathrm{coh}}=\sum_pI_pp_p.
\tag{18}
$$

For any one common comparison section \(I_0\), direct multiplication gives

$$
\boxed{
(H_4-z)D_{\mathrm{coh}}
 =I_{\mathrm{coh}}(h-z)
  +\sum_pF_pp_p
  +\sum_p(I_p-I_0)[h,p_p].
}
\tag{19}
$$

The common term \(I_0[h,\sum_pp_p]\) vanishes. In the actual nested implementation the cutoff/dressing commutator term already controlled in the comparable-interface note is retained as well. The normalized extraction difference gains \(3/2\), and the center current gains one; the last term in (19) therefore has the admitted \(5/2\) form-source gain after its prescribed energy factors. No derivative of the difference \(I_p-I_0\) is taken.

The source column is still the original physical column. Its difference from \(I_{\mathrm{coh}}C_f\) retains the physical path deficit and every amplitude in the mixed-discrepancy note. The original tree partition is \(1-D_\ell\), not an asserted exact scalar partition on every continued abstract fine plateau. All fast source metrics, source cross Grams and finite borders remain in that comparison.

In the exact common model, (18) is simply \(D_{\mathrm{coh}}=I_0\). It cancels (7) at the source level. This is the concrete cancellation that a physical coherent return uses.

## Remaining global identity

The unresolved step is now narrower than a free angular inverse or the order-two source-amplitude estimate. A global construction must combine (19) with the complete deep \(31\) and \(22\) columns on one selected coordinate realization, with the actual physical Gram and its reflected identity. It must show that the remaining synthesis current has the required source weight, or place its explicitly identified critical part in the same coherent principal.

This cannot be obtained by replacing the full deep child Hamiltonian by \(h=e+T_{x,y}\). An inner \(x^{-5/2}\) source is not a total-radius source when \(x\ll y\). It also cannot be obtained by independently applying pair inverses to reused source rows; the finite-network note retains the additional cross feedback in that operation.

Once that actual identity is supplied, the existing [complete-product radiation-free division](complete-product-radiation-free-division.md) handles the whole child continuum and its fractional bootstrap. The new positive kernel weight, the mixed source estimate and the massive Schur improvement supply the appropriate local bounds. The present result does not assume the missing global identity in order to infer a physical \(L^2\) kernel or the original \(H_4\) reduced threshold inverse.
