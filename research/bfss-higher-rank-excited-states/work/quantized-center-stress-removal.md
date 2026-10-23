# Quantized center stress removal

Date: 2026-10-23. Batch: 091. Status: an exact stationary differential identity with complete child output, and a quantitative first-order intertwiner on the accepted prepared child window. The [entry](../ENTRY.md) was read fully. This extends [quantum child stress removal](quantum-child-stress-removal.md) from a prescribed time-dependent center to a quantized center coordinate. It does not identify an incomplete physical band coefficient with the full stress.

## Product Hamiltonian

Let $H=H_2$ be the complete physical child Hamiltonian, including its Yukawa operator, and introduce a center coordinate $C\in\mathbb R^9$ with

$$
T_C=\frac{|p_C|^2}{2\mu},\qquad p_C=-i\nabla_C,
\qquad L=H+T_C,\qquad \mu>0.
\tag{1}
$$

The center Clifford factor, if present, is retained and all displayed operators act as its identity. In the orthonormal center coordinate one can take $\mu=1$; the parameter avoids silently changing a relative-coordinate normalization. The child and center operators commute strongly.

For a smooth real symmetric matrix $A(C)$, put

$$
Q_A=\sum_{i,j}A_{ij}(C)\operatorname{Tr}(B_iB_j),
\qquad
S_A=-\frac12[H,[H,Q_A]].
\tag{2}
$$

The preceding stress note proves that $S_A$ includes the child kinetic, quartic and complete Yukawa partners with their actual operator ordering. The derivatives of $A$ do not enter (2), because $H$ differentiates only the child coordinate. Every identity below is initially an identity of differential operators on smooth functions compactly supported away from any singularity of $A$.

## Stationary removal

Define the formally self-adjoint first-order operator

$$
G_A=\frac{i}{2}\left([H,Q_A]-[T_C,Q_A]\right).
\tag{3}
$$

The mixed commutators cancel by $[H,T_C]=0$. Consequently

$$
\boxed{
S_A+i[G_A,L]=\mathcal R_A,
\qquad
\mathcal R_A=-\frac12[T_C,[T_C,Q_A]].}
\tag{4}
$$

Indeed, $i[G_A,L]=[H,[H,Q_A]]/2-[T_C,[T_C,Q_A]]/2$. The first term is $-S_A$. No spectral inverse of the child is used, and no child target projection is inserted.

The remainder has a particularly simple exact Weyl expression:

$$
\boxed{
\mathcal R_A=
\frac{1}{2\mu^2}\operatorname{Op}^{\mathrm W}_C
\left(\sum_{\alpha,\beta}p_{C,\alpha}p_{C,\beta}
\partial_{C,\alpha}\partial_{C,\beta}Q_A\right).}
\tag{5}
$$

Here the child quadratic multiplier is the coefficient of the center Weyl operator. Written as a differential operator, the same formula is

$$
\mathcal R_A=-\frac{1}{2\mu^2}\left(
\sum_{\alpha,\beta}(\partial_{\alpha\beta}Q_A)\partial_{\alpha\beta}
+\nabla_C\Delta_CQ_A\cdot\nabla_C
+\frac14\Delta_C^2Q_A\right).
\tag{6}
$$

Thus (5) retains all first-derivative and scalar ordering terms. It is not the operation of replacing a prescribed velocity by a commuting parameter. The second center derivative in (5) is the stationary counterpart of the acceleration term in the time-dependent removal.

For completeness, if $B$ denotes the full real child coordinate array, then $G_A$ is the symmetric quantization of the real vector field

$$
v_B=A(C)B,\qquad
v_C=-\frac{1}{2\mu}\nabla_C Q_A.
\tag{7}
$$

Equivalently $G_A=\tfrac12(v\cdot p+p\cdot v)$. Formula (7) shows directly that this is a change of both child and center coordinates, with its half-density term. It acts trivially on the Clifford fiber but removes the Yukawa part through its commutator with the full $H$.

Gauge invariance follows from the invariant child quadratic $Q$. If $A(OC)=OA(C)O^T$, the whole construction is also invariant under simultaneous spatial rotations. It therefore preserves the physical gauge condition and the total spatial representation, although an intermediate child tensor need not preserve a child ordinary type.

## Prepared graph estimate

Fix the accepted finite physical child window

$$
P_\Lambda=\mathbf1_{[0,8\Lambda]}(H_2|_{\mu_2>2}),
\qquad \Lambda\ge1.
\tag{8}
$$

The [high-row collar graph](su2-high-row-collar-graph.md) gives every fixed polynomial differential graph on this input. Outputs below remain in the full child Hilbert space, including its continuous spectrum. Constants may depend on $\Lambda$ and $\mu$.

Suppose $A$ is homogeneous of degree $-3$ outside a fixed ball, or more generally obeys

$$
|\partial_C^\alpha A(C)|\le a_\alpha |C|^{-3-|\alpha|}
\quad (|\alpha|\le4).
\tag{9}
$$

Let $f(C)\in\operatorname{Ran}P_\Lambda$ be smooth and supported in $R\le|C|\le2R$. The tensor product notation includes arbitrary center–child entanglement. From (6),

$$
\boxed{
\|\mathcal R_A f\|
\le K_\Lambda\left(
R^{-5}\|\nabla_C^2f\|
+R^{-6}\|\nabla_Cf\|
+R^{-7}\|f\|\right).}
\tag{10}
$$

The first-order generator similarly satisfies

$$
\|G_Af\|\le K_\Lambda\left(
R^{-3}\|f\|+R^{-4}\|\nabla_Cf\|+R^{-5}\|f\|\right).
\tag{11}
$$

The child derivative in (7) is paid by the fixed prepared graph. The center vector has coefficient $O(R^{-4})$ times a child quadratic; its divergence contributes $O(R^{-5})$. These estimates are uniform over the complete finite input space, rather than over a chosen list of child eigenvectors.

There is an exact linear intertwiner that does not require exponentiating the uncut vector field. Put $W_\varepsilon=I-i\varepsilon G_A$. Direct multiplication gives

$$
\boxed{
(L+\varepsilon S_A)W_\varepsilon-W_\varepsilon L
=\varepsilon\mathcal R_A-i\varepsilon^2S_AG_A.}
\tag{12}
$$

The complete child graphs also give

$$
\|S_AG_Af\|\le K_\Lambda\left(
R^{-6}\|f\|+R^{-7}\|\nabla_Cf\|+R^{-8}\|f\|\right).
\tag{13}
$$

Here $S_A$ has no center derivative, so no unrecorded derivative of $A$ is produced in its product with $G_A$. All extra child polynomial factors and derivatives are included in the graph constant.

For bounded outer $H^2$ profiles, the linear stress contribution in (12) is $O(\varepsilon R^{-5})$ and the quadratic correction is $O(\varepsilon^2R^{-6})$. For annular profiles satisfying $\|\nabla_C^kf\|=O(R^{-k})\|f\|$, the linear remainder improves to $O(\varepsilon R^{-7})$, while the quadratic term remains $O(\varepsilon^2R^{-6})$. Those are distinct statements; the annular improvement does not remove the quadratic term. When the indicated center graph norms are bounded relative to $\|f\|$, (11) also gives $\|W_\varepsilon f\|\ge(1-o(1))\|f\|$ at bounded $\varepsilon$. The intertwiner is not claimed to be exactly unitary.

## Physical cutoff realization

A unitary coordinate realization is available when needed, but its cutoff source must be retained. Extend $A$ smoothly over a fixed inner ball and multiply the vector field (7) by a smooth invariant cutoff $\chi$ supported in $|C|\ge R_0$ and $|B|\le 2c|C|$, equal to one for $|C|\ge2R_0$ and $|B|\le c|C|$. In this cone,

$$
|v_B|+|v_C|\le K|C|^{-2}.
\tag{14}
$$

The cutoff vector field is smooth and bounded, with bounded derivatives of the orders used here, and has a complete flow. Its symmetric derivative $G_\chi=\tfrac12(\chi G_A+G_A\chi)$ is the self-adjoint generator of the corresponding unitary pullback with half-density. That construction preserves the physical symmetry conditions when the cutoff is invariant.

Replacing $G_A$ by $G_\chi$ in (4) introduces

$$
\mathcal E_\chi=S_A+i[G_\chi,L]-\mathcal R_A.
\tag{15}
$$

On an outer profile at radius $R\ge4R_0$, every coefficient of $\mathcal E_\chi$ is supported where $|B|\ge c|C|$. It is a fixed polynomial differential expression with at most two center derivatives. The fixed prepared child tails therefore imply, for every $N$,

$$
\|\mathcal E_\chi f\|
\le K_{\Lambda,N}R^{-N}
\sum_{k=0}^2\|\nabla_C^kf\|.
\tag{16}
$$

This estimate uses the child tails only on the input. It does not project the output back into the prepared window. It supplies a legitimate cutoff generator without claiming that an uncut polynomial vector field has a global flow or that its exponential is bounded on every weighted graph.

## Scope

The kinetic tensor from [the true-chart return](survivor-child-kinetic-return.md) corresponds to $A(C)=(I-3ee^T)/(2m^3)$, with $e=C/|C|$ and $m$ the actual fast frequency. The same-batch [normalized chart transfer](binary-normal-chart-transfer.md) now identifies its full child-only scalar and fermionic coefficient with $S_A$ on the accepted fixed-window annular source class. That identification uses the complete transferred affine dressed graph and its matched true-normal coefficient frame; it is not a claim about a bare-vacuum compression or every possible dressed frame. Equations (4)–(13) therefore remove this identified stress term while quantizing the center. The chart transfer also retains its own center commutator, which is a distinct mixed operator.

The identification does not supply the complete physical expansion at arbitrary center momentum. An unknown next physical band coefficient of order $R^{-4}$ is not estimated by (10), and the second-order source (13) remains. The prepared child space need not be invariant under the full band evolution. Consequently no exponentially long survivor estimate, complete effective Hamiltonian, positive eigenvalue, or spectral exclusion is obtained from this first-order identity. The deduction awaits independent review.
