# Batch 098: Complete connection and scalar force residual

Date: 2026-10-25. The root [ENTRY](../ENTRY.md) was reread fully. This batch continues the substantive [batch 097](batch-097.md) results from published commit `f8d9e7212a8ceca3badb7af38517022d81c182da`. The resumed research goal remains active.

**The assertion remains unresolved.** The complete fifth-order child connection now matches the ordered metric and force-stress comparison, but the actual scalar sextic leaves a nonnegative force-square residual. The boundary and interface routes gain actual selected estimates with their remaining coupled problems explicit. No new-rank positive eigenvalue, unbounded positive sequence or high-energy absence theorem is established. These deductions await independent review.

## Complete actual connection

The [new mixed-direction calculation](../work/binary-mixed-child-connection.md) determines all twenty remaining coefficients of the twenty-eight-dimensional invariant connection class. Six sparse configurations give an exact determining Gram of rank twenty and determinant $10813142705316560896$. The calculation retains both static graphs, the true normal connection, the gauge-metric cross, the second common-Yukawa insertion and the fixed positive-Gram normalization. Every full neutral-matrix residual is zero; the preceding same-direction computations were not rerun.

Put $h=B_e$, $u=p_e$, $v_i=B_i$, $w_i=p_i$ for the eight transverse directions, $E(x)y=x\times y$ and $M(x,y)=xy^{\mathsf T}+yx^{\mathsf T}-2(x\cdot y)I_3$. The actual order-five connection, suppressing $m^{-5}$ and writing $\mathfrak f(A)=i\eta^{\mathsf T}A\eta/2$, is

$$
\mathcal A_{\rm act}=\mathfrak f\left(
E(h\times u)\otimes I
+\frac14\sum_i[M(h,w_i)+M(v_i,u)]\otimes\Gamma_e\Gamma_i
+\frac18\sum_{i<j}[M(v_i,w_j)-M(v_j,w_i)]\otimes\Gamma_i\Gamma_j
\right).
$$

Every child–center and center–center component vanishes in the actual source sum. The [ordered partner calculation](../work/binary-cubic-partner-comparison.md) proves

$$
\mathcal A_{\rm act}
=\mathcal C_F+\frac18J\cdot(9\ell_e-\ell_\perp)
+\partial G_2\cdot p,
\qquad
G_2=-\frac18\mathfrak f([D_h,D_\perp]),
$$

where $D_h=E(h)\otimes\Gamma_e$ and $D_\perp=\sum_iE(v_i)\otimes\Gamma_i$. Thus all twenty linearized-curvature mismatches vanish. The remaining gradient fixes the quadratic fermion frame; its cubic multiplication partner is retained.

The same new algebra classifies the complete cubic neutral-bilinear class: thirty-six tensors, comprising seventeen child, sixteen cross and three center components. A two-configuration exact evaluation has rank thirty-six. The eight quadratic-frame commutators have rank seven; their sole kernel is the stated center-block frame. This determines the explicit required cubic matrix $\mathcal P_3$, not the actual physical cubic multiplier $V_3$.

## Actual scalar sextic

The [new sixth-order vacuum calculation](../work/binary-scalar-sextic.md) determines the entire scalar $B^6/m^5$ multiplier in the same physical representation. Its source is the actual normal-frequency and fermion-energy supertrace

$$
E_{\rm vac}=\frac12\operatorname{Tr}_{32,\mathbb R}\Omega
-\frac12\operatorname{Tr}_{32,\mathbb C}|\mathcal D|.
$$

The moving orbit projection and magnetic Hessian remain in $\Omega$. All other static scalar sources would require a forbidden cubic invariant at this order. The apparent squared common-$U$ force graph cancels against its normalized next graph through $[U,[U,p_A]]=0$; it is not added as a separate contribution.

Exact noncommuting matrix Taylor arithmetic through degree six determines ten invariant coefficients with determinant $576$. Let

$$
Q=\sum_i v_iv_i^{\mathsf T},\quad
a=|h|^2,\quad t=\operatorname{Tr}Q,\quad
b=h^{\mathsf T}Qh,\quad c=\operatorname{Tr}Q^2,\quad
d=h^{\mathsf T}Q^2h,\quad e=\operatorname{Tr}Q^3.
$$

The actual scalar coefficient is

$$
V_6=-\frac{11}{4}at^2+\frac74t^3+ac
-\frac34tb-\frac{11}{4}tc+\frac52d+e.
$$

Subtracting the already fixed coordinate partner $\mathcal P_6=-g\cdot\nabla U$ gives the axis-independent identity

$$
\boxed{
V_6-\mathcal P_6
=\operatorname{Tr}\bigl[A(\tau I-A)^2\bigr]
=\frac14|\nabla U|^2\ge0,
\quad A=\sum_{i=1}^9B_iB_i^{\mathsf T},\quad \tau=\operatorname{Tr}A.
}
$$

It vanishes precisely on commuting SU(2) child tuples. For $h=0$, $v_1=e_1$, $v_2=e_2$, the actual value is five, the coordinate partner is three and the residual is two. This is an actual scalar coefficient, distinct from the canceled isolated force-graph norm.

On physical Schwartz fields, the specified child component therefore satisfies

$$
(\mathcal H_5-C_g-S_F-C_2)f
=\left[c_0-\frac{105}{4}+\frac14|\nabla U|^2
+V_3-s\sqrt2\,\mathfrak f(\mathcal P_3)\right]f.
$$

Here $s$ is the previously documented global Yukawa convention. The actual cubic multiplier and constant scalar remain incomplete. The positive scalar residual disproves complete cancellation within the determined coordinate/stress/frame family; it does not give a sign for the full effective interaction or its expectation on an eigenspace. Other center and differential monomials retain their preceding scope, and the full propagated remainder remains $O(R^{-5})$.

## Constant scalar source

The [scalar inventory](../work/binary-fifth-order-scalar-source.md) retains the full normalized differential source prescription and distinguishes actual bounded contributions from the missing assembly. A new [pure fast-quartic return](../work/binary-fast-quartic-return.md) is exactly $-945/(4m^5)$. Its Wick degree-two and degree-four norms are $441$ and $63$, with gaps two and four. The specified canonical force-frame contraction separately gives $66/m^5$.

These two values do not determine $c_0$. Mixed quartic/gauge/geometric returns, the central insertion, folded terms, higher density jets, graph derivatives and Weyl lower terms remain. A restricted folded value is recorded only with its restricted source; it is not added to the full scalar. No value is inferred from the compatibility offset $105/4$.

## Turning barrier inverse

The [shrinking forbidden-collar construction](../work/su3-turning-barrier-inverse.md) extends the actual high boundary inverse much closer to the radial turning point. For $p=1+M$, $E\in[M/2,M]$, $s=\log(C_1p/\zeta)$ and

$$
\Delta=\frac{(L+35)^2-1/4}{2}-E,
\qquad
C_0(p^{2/3}s^{2/3}+\sqrt p\,s)\le\Delta\le E/4,
$$

the actual compressed high matching block satisfies

$$
\|T_L^{-1}\|_{H^{-1/2}\to H^{1/2}}
\le C\sqrt{p/\Delta},
\qquad
\|T_L^{-1}\|_{L^2\to L^2}\le C\Delta^{-1/2}.
$$

Its full high-mediated return into the entire remaining low space has norm at most $C/(\sqrt p\,\Delta^{3/2})$. A finite correction by the actual potential preserves its degree bandwidth. The collar's radial decay pays the literal residual and the complete exterior resolvent reinjection; every point and continuous branch remains.

At the unchanged active height, one can choose

$$
L+35=\sqrt{2E}+O(p^{1/6}\log^{2/3}p),
\qquad
\|\mathcal R_L\|=O(p^{-3/2}/\log p).
$$

The fixed constants are not numerically evaluated. The cutoff depends on the nonzero height, so this is not a fixed-cut real-axis limiting absorption theorem. The remaining propagating/turning space and its coupled compact-volume response are still open.

The companion [turning-layer source calculation](../work/su3-turning-layer-source-cost.md) gives matching upper and lower bounds of order $E^{1/6}$ for its actual compact Cauchy-lift residual, including the full physical potential. Its combined-source response remains small, but separating the pure boundary force retains an $E^{1/6}/\zeta$ loss. The lower bound concerns this lift and gives neither a resolvent lower bound nor an impossibility theorem for other constructions.

## Selected regular boundary system

The [retained angular estimate](../work/su4-regular-angular-source-return.md) supplies the missing critical selected realization of every original regular angular current. In the full twenty-seven-dimensional scalar space, put $\Lambda=(-\Delta_{S^{26}}+156)^{1/2}$. Keeping the actual angular eigenvalue in the radial estimate gives

$$
\|r^{-1}R_0(z)r^{-1}\Lambda\|\le2.
$$

It pays the derivative in $[K_0,\vartheta]=r^{-2}[-\Delta_{S^{26}},\vartheta]/2$. Thus each original ordered angular current has $R_0\mathcal J:H^1_{-1}\to H^1_{-1}$ uniformly, with strong fixed-input selected limits and unique weak limits for weakly convergent bounded coupled input. This is a critical graph bound, without improvement to weight $-t$, $t<1$.

The full finite regular boundary-return matrix covers the original $31$, $22$, $211$ and regular incidences on their common regular patches. Literal physical synthesis gives

$$
b_e=\sum_j\mathsf O_{ej}a_j+h_e,
\qquad \mathsf O_{ej}=J_e^*\zeta_e\chi_jJ_j,
\qquad h_e\in H^1_0,
$$

and hence

$$
\mathbf a_{\rm reg}
=\mathsf B(z)\mathsf O\mathbf a_{\rm all}
+\mathbf v_{\rm reg},
\qquad \mathbf v_{\rm reg}\in\bigoplus H^1_{-t},\quad \tfrac12<t<1.
$$

All physical coordinate, density, Clifford and cut-Gram maps remain in $\mathsf O$. No contraction or stronger-weight inverse of this coupled system is proved.

The companion [fixed child-core result](../work/su4-fixed-child-core-selected-range.md) controls the actual embedding core only in its original supported regular-row slot. The regular support forces bounded total radius when the child radius is bounded. The asymmetric product estimate then gives a regular selected response both physically and after the child wave operator, using outer weights. The original cutoff-current part is compact; the full possibly second-order core is only bounded, with its varying-source convergence requirement explicit. No padding is commuted through propagation. Exterior defects and both nontrivial scattering Grams remain in the joined equation.

## Remaining task

The coefficient route now needs the actual cubic Clifford multiplier and full constant scalar, followed by the complete residual on child spectral data. The computed force-square term changes the previous cancellation target. The boundary route needs the remaining propagating/turning space and separate volume response at the required height. The interface route needs stronger-weight control of the explicit selected overlap system. The occupied long-return problem and complete filtered radiation deficit remain at their preceding scope.

Nine new notes, four new calculation sources, five result records and two summary updates form this batch. Fresh exact computations and scoped source checks passed; no accepted unchanged calculation was rerun and no independent review was commissioned. Work used only this research unit and temporary resources. The AI forum remains closed and there is no partner unit. All delegated batch work has finished. The exploration goal remains active.
