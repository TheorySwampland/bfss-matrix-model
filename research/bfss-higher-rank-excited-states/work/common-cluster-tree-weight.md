# Common cluster tree weight

Date: 2026-10-16. Batch: 051. Status: a single positive weight with an exact Laplacian identity for every binary cluster tree, a global positive isotropic-current remainder, and one specified global convex center potential with simultaneous deep binary plateaus. The interpolation remains positive with the same summed tree weight, uniformly in nested child radii. Nested pair-stratum flattening and a bounded regularization of this new field remain unproved. The unit [ENTRY](../ENTRY.md) was read in full. These deductions await independent review.

## Cluster radius

Fix $n\in\{2,3,4\}$ labeled center blocks with positive masses, remove their common center of mass, and use the mass metric on

$$
Z=\left\{(z_1,\ldots,z_n)\in(\mathbb R^9)^n:
\sum_i m_i z_i=0\right\},\qquad D=9(n-1).
\tag{1}
$$

The masses can be the block sizes in a physical refinement chart. Every constant below may depend on this finite collection of masses. For a nonsingleton cluster $C$, let $P_C$ be the orthogonal projection onto its internal relative-coordinate subspace, and set

$$
\rho_C=|P_Cz|,
\qquad d_C=9(|C|-1),
\qquad \rho=\rho_{\{1,\ldots,n\}}.
\tag{2}
$$

Thus $\rho_C=0$ means that all centers in $C$ coincide. A vanishing Jacobi vector between two centers of mass does not by itself make $\rho_C$ vanish. This distinction is necessary near a configuration with two separated pairs whose centers of mass happen to coincide with those of a different grouping.

For disjoint clusters, their projections are orthogonal. For $C\subset B$, one has $P_CP_B=P_C$. Consequently

$$
\nabla\log\rho_C\cdot\nabla\log\rho_B
=\rho_B^{-2}\quad(C\subset B),
\qquad
\nabla\log\rho_C\cdot\nabla\log\rho_B=0
\quad(C\cap B=\varnothing).
\tag{3}
$$

All identities are first taken off the finite union of cluster collision subspaces.

## Exact tree identity

A rooted full binary tree $T$ on the $n$ labeled leaves has $n-1$ internal nodes. Define

$$
\boxed{
 w_T(z)=\rho^{-5}
 \prod_{\substack{C\text{ internal in }T\\C\ne\{1,\ldots,n\}}}
 \rho_C^{-9/2}.
}
\tag{4}
$$

Its homogeneity degree is $-\alpha$, where

$$
\alpha=5+\frac92(n-2)=\frac{D+1}{2}.
\tag{5}
$$

For a product $\prod_C\rho_C^{-a_C}$ on a laminar cluster family, (3) gives

$$
\frac{\Delta w_T}{w_T}
=\sum_C\frac{a_C}{\rho_C^2}
\left(a_C-d_C+2+2\sum_{B\subsetneq C}a_B\right).
\tag{6}
$$

The sum inside a node contains only its proper internal descendants. A node with $k$ leaves has $k-2$ such descendants. For a proper node, the coefficient in (6) is therefore

$$
\frac92\left(\frac92-9(k-1)+2+9(k-2)\right)
=-\frac{45}{4}.
\tag{7}
$$

The root coefficient is $5[5-9(n-1)+2+9(n-2)]=-10$. Hence

$$
\boxed{
\frac{\Delta w_T}{w_T}
=-\frac{10}{\rho^2}
-\frac{45}{4}
\sum_{\substack{C\text{ internal in }T\\C\ne\{1,\ldots,n\}}}\frac1{\rho_C^2}.
}
\tag{8}
$$

This identity retains every nested scale exactly. It does not compare a deep child radius with the outer annular radius.

Choose positive constants $c_T$ and form the finite sum

$$
 w=\sum_Tc_Tw_T,\qquad
 \pi_T(z)=\frac{c_Tw_T(z)}{w(z)},\qquad
 \sum_T\pi_T=1.
\tag{9}
$$

Equal constants give permutation invariance when all labeled leaves have equal mass. For unequal masses, choose the coefficients invariant under the physical mass-preserving permutations. Equation (8) implies

$$
\boxed{
-\frac{\Delta w}{w}
=\frac{10}{\rho^2}
+\frac{45}{4}\sum_T\pi_T
\sum_{C\text{ proper internal in }T}\rho_C^{-2}.
}
\tag{10}
$$

The positivity in (10) is preserved by the finite sum; it does not require one tree to dominate everywhere.

## Global isotropic current

For a real potential $\Phi$, write $H_\Phi=\operatorname{Hess}\Phi$ and

$$
\mathcal R_w[\Phi]
=-w^{-1}\operatorname{div}(H_\Phi\nabla w)
-\frac14\Delta^2\Phi.
\tag{11}
$$

The free current for $T_Z=-\Delta_Z/2$ satisfies the exact ground-state identity

$$
\begin{aligned}
\langle u,i[T_Z,A_\Phi]u\rangle
&=\int w^2H_\Phi\left(\nabla\frac uw,
\nabla\frac{\overline u}w\right)
+\int\mathcal R_w[\Phi]|u|^2,\\
A_\Phi&=\tfrac12(\nabla\Phi\cdot p+p\cdot\nabla\Phi).
\end{aligned}
\tag{12}
$$

Take $\Phi_0=\rho^5/5$. Its Hessian is $\rho^3(I+3e_\rho\otimes e_\rho)$. Since $w$ has homogeneity $-(D+1)/2$, direct differentiation gives the cancellation

$$
\boxed{
\mathcal R_w[\Phi_0]
=-\rho^3\frac{\Delta w}{w}
\ge10\rho.
}
\tag{13}
$$

For completeness, the coefficient removed by this homogeneity is

$$
3\alpha(D+2-\alpha)
-\frac34(D+3)(D+1)=0.
\tag{14}
$$

Thus (10) gives the stronger explicit remainder

$$
\mathcal R_w[\Phi_0]
=10\rho+\frac{45}{4}\rho^3
\sum_T\pi_T\sum_{C\text{ proper internal in }T}\rho_C^{-2}.
\tag{15}
$$

Equations (12)–(15) first apply to compact tests avoiding collisions. The resulting lower bound $\langle u,i[T_Z,A_{\Phi_0}]u\rangle\ge10\int\rho|u|^2$ extends to arbitrary compact smooth tests by cutting out the collision subspaces and taking the limit. Each has codimension at least nine; away from the total origin, the Hessian is bounded and a cutoff of width $\eta$ has energy $O(\eta^{7})$. A finite union is handled by a product of cutoffs. The origin can be removed separately, since the Hessian vanishes there as $\rho^3$. This density argument avoids assigning an unproved global boundary trace to the singular factorization in (12).

## Compatible coarse tree

Fix a binary partition $P=A\mid B$, with mass-normalized outer coordinate $y\in\mathbb R^9$ and complete internal coordinates $x_A,x_B$. Write

$$
 r=|y|,\qquad
 s^2=|x_A|^2+|x_B|^2,\qquad
 \rho^2=r^2+s^2.
\tag{16}
$$

A tree is compatible with $P$ when its root children are exactly $A,B$. Its other internal nodes lie wholly within one of these blocks. For the sum over compatible trees one therefore has the exact factorization

$$
 w_P=\sum_{T\text{ compatible with }P}c_Tw_T
 =\rho^{-5}a_P(x_A,x_B),
\tag{17}
$$

where $a_P$ is independent of $y$. It is not necessary to replace $\rho$ by $r$ in (17).

Consider the exact coarse plateau $\Phi_P=r^5/5$, which acts only on the outer nine-dimensional coordinate. Set $t=r^2/(r^2+s^2)$. The internal factor in (17) drops out, and direct nine-dimensional differentiation yields

$$
\boxed{
\frac{\mathcal R_{w_P}[\Phi_P]}r
=240t-140t^2-90.
}
\tag{18}
$$

Indeed $H_{\Phi_P}\nabla_yw_P=-20r^3y\,w_P/\rho^2$, while $\Delta_y^2\Phi_P=360r$. The polynomial in (18) is at least $10$ for $5/7\le t\le1$. Consequently

$$
\mathcal R_{w_P}[\Phi_P]\ge10r
\quad\text{whenever}\quad s^2\le\frac25r^2.
\tag{19}
$$

This includes $31$ and $22$ without a restriction on ratios between their internal radii.

## Incompatible tree suppression

Suppose $s\le\delta r$, with $\delta$ sufficiently small. Every cluster meeting both blocks has radius between $c r$ and $C r$, because all cross-block particle gaps are comparable to $r$. Every cluster contained in one block has radius at most $C\delta r$. These assertions use the full cluster variance in (2), and remain true if a different pair of centers of mass coincides.

Given an incompatible tree $T$, retain every proper node of $T$ lying wholly inside $A$ or $B$. These nodes form a laminar forest in each block. Complete each forest to a binary tree on its block, and join the two roots. Call the resulting compatible tree $T'$. The two trees have the same total number $n-2$ of proper internal nodes. All shared nodes cancel in $w_T/w_{T'}$. Each remaining old node crosses the blocks and has radius comparable to $r$; each corresponding added node lies inside a block and has radius at most $C\delta r$. There is at least one such replacement. Thus

$$
\boxed{
 w_T\le C\delta^{9/2}w_{T'},\qquad
 w-w_P\le C\delta^{9/2}w_P.
}
\tag{20}
$$

The constant is finite because there are finitely many labeled trees. Crucially, arbitrarily small shared internal nodes have canceled before this estimate. The bound has no factor involving a ratio of deep internal scales.

For an incompatible tree, only its root and cross-block nodes vary with $y$. Every such radius is comparable to $r$, so

$$
 |\nabla_yw_T|\le Cr^{-1}w_T,
 \qquad |\nabla_y^2w_T|\le Cr^{-2}w_T,
 \qquad |\mathcal R_{w_T}[\Phi_P]|\le Cr.
\tag{21}
$$

Equation (11) is linear in the weight before division by that weight. Therefore

$$
\mathcal R_w[\Phi_P]
=\sum_T\pi_T\mathcal R_{w_T}[\Phi_P].
\tag{22}
$$

Combining (19)–(22) proves the uniform common-weight plateau estimate

$$
\boxed{
\mathcal R_w[\Phi_P]\ge
\frac{10-C\delta^{9/2}}{1+C\delta^{9/2}}\,r
\ge5r
}
\tag{23}
$$

for one fixed sufficiently small $\delta$. The same choice works for every physical binary partition at the fixed rank. The estimate includes arbitrarily deep internal refinements and all angular directions. Singular internal axes are removed by the same cutoff-density argument: on the exact plateau the Hessian has no internal component, so their cutoff cost vanishes.

## Incompatible tree current

The common weight also survives the broad one-cone interpolation in [logarithmic cluster flattening](logarithmic-cluster-flattening.md). This requires controlling derivatives of the incompatible weights, not only their masses.

For one incompatible tree, write $w_T=A(x)B(x,y)$, where $A$ contains its $k$ proper nodes wholly inside $A\mid B$, while $B$ contains the root and all cross-block nodes. In this paragraph the factor $A(x)$ is unrelated to the name of the first block. Put $q=9k/2$ and $d=\dim x$. Every within-block node retains all its original tree descendants, so the forest identity is exact:

$$
\frac{\Delta_xA}{A}
=-\frac{45}{4}\sum_{C\text{ within}}\rho_C^{-2}\le0,
\qquad
\partial_s\log A=-q/s,
\qquad
\frac{\partial_s^2A}{A}=q(q+1)/s^2.
\tag{24}
$$

All crossing radii are comparable to $r$. Hence $|D^jB|\le Cr^{-j}B$ for $j\le2$. The potentially singular mixed contraction is also bounded. A within node and a cross-block node in the same tree are either nested or disjoint, and (3) gives

$$
\nabla_x\log A\cdot\nabla_x\log B
=\sum_{\substack{C\text{ within},\ D\text{ crossing or root}\\C\subset D}}
\frac{a_Ca_D}{\rho_D^2}
=O(r^{-2}).
\tag{25}
$$

No lower bound on a within-block radius is needed in (24)–(25).

Write $\Phi=r^5F(t)$, $t=s/r$, $b=F'$, and define

$$
\begin{aligned}
\beta&=b/t,&g&=b'-b/t,&h&=4b-tb',\\
L&=60F+(1+t^2)b'+[(d-1)/t-16t]b.
\end{aligned}
\tag{26}
$$

Then $\Delta\Phi=r^3L$ and its Hessian blocks are

$$
\begin{aligned}
H_{xx}&=r^3(\beta I+g e_s\otimes e_s),\\
H_{xy}&=r^3h e_s\otimes e_r,\\
H_{yy}&=r^3[(5F-tb)I+(15F-7tb+t^2b')e_r\otimes e_r].
\end{aligned}
\tag{27}
$$

Here $H_{xy}$ is written as the map from the outer radial direction to the internal radial direction. Expanding (11), using (24), gives the exact decomposition

$$
\begin{aligned}
\frac{\mathcal R_{AB}[\Phi]}r
={}&-r^2\beta\frac{\Delta_xA}{A}
-\frac{q(q+1)g}{t^2}+\frac{qL'}t\\
&-2r^2\beta(\nabla_x\log A\cdot\nabla_x\log B)
+\frac{2qg}t(r\partial_s\log B)
+\frac{2qh}t(r\partial_r\log B)
+\frac{\mathcal R_B[\Phi]}r.
\end{aligned}
\tag{28}
$$

If $b\ge0$, the first term is nonnegative. The remaining occurrences of $A$ are bounded by (25) and its Euler identities. In particular, no unbounded angular derivative of a deep internal factor has been estimated in absolute value on its own.

For the last term, the explicit identities

$$
\begin{aligned}
L'={}&(1+t^2)b''+[(d-1)/t-14t]b'
+[44-(d-1)/t^2]b,\\
L''={}&(1+t^2)b'''+[(d-1)/t-12t]b''
+[30-2(d-1)/t^2]b'+2(d-1)b/t^3,\\
\Delta^2\Phi/r={}&(1+t^2)L''+[(d-1)/t-12t]L'+30L
\end{aligned}
\tag{29}
$$

and the two derivative bounds on $B$ give, for $0<t\le1$ and uniformly bounded $F$,

$$
\boxed{
\frac{\mathcal R_{w_T}[\Phi]}r
\ge-C\left(1+\frac b{t^3}
+\frac{|b'|}{t^2}+\frac{|b''|}t+|b'''|\right).
}
\tag{30}
$$

The constants in (25)–(30) use only the finite cluster geometry and the indicated profile bounds. They are uniform as any number of shared child radii tend to zero.

On the logarithmic ramp of the companion construction, $1\le m=d\log b/d\log t\le4$, $|\dot m|,|\ddot m|\le1$, and $b\le2t$. Its derivative identities therefore imply

$$
\frac b{t^3}+\frac{|b'|}{t^2}
+\frac{|b''|}t+|b'''|
\le C\frac b{t^3}.
\tag{31}
$$

Apply (20) with $\delta$ replaced by the actual ratio $t$. The total incompatible weight is at most $Ct^{9/2}w_P$. Consequently the negative incompatible contribution to (22) is bounded by

$$
Cr\left(t^{9/2}+bt^{3/2}\right)
\le Cr\left(t^{9/2}+2t^{5/2}\right).
\tag{32}
$$

On the flat-start switch $t\asymp\eta$, the companion profile is $b=\beta_0t^4\theta(t/\eta)$ with $\beta_0\eta C_*\le1$. The bracket in (30) is then bounded by a finite constant depending only on the fixed cutoff. On the exact plateau it is bounded as well. Their incompatible contribution is $O(t^{9/2})r$.

The compatible weight has remainder at least $7\rho$ throughout the entire construction. Choose the outer cone size $\delta$ smaller, if necessary, so that the finite loss in (32), together with the compatible weight fraction $1/(1+Ct^{9/2})$, is at most $2\rho$. Rebuild the same explicit logarithmic profile with that fixed $\delta$. Its estimates are uniform under this choice, because (31) has fixed constants and the flat-start scale is chosen after its coefficient $\beta_0$. This proves

$$
\boxed{
\mathcal R_w[\Phi_P^{\rm flat}]\ge5\rho
}
\tag{33}
$$

for the full common weight, throughout one flattened binary cone and its isotropic continuation. The potential is convex, equals $c r^5$ on its deepest plateau, and equals $\rho^5/5$ when $s/r\ge\delta$. The constant $c>0$ is common when the same profile is used for every partition. It is independent of the internal angular weight.

## Simultaneous binary plateau

At the fixed rank, the cones $s_P/r_P<\delta$ for distinct binary partitions are disjoint when $\delta$ is sufficiently small. To see this, $r_P\asymp\rho$ on such a cone. A pair belonging to one block of $P$ has separation at most $C\delta\rho$, while a pair in different blocks has separation at least $c\rho$. Distinct binary partitions have at least one pair classified differently. The two requirements contradict each other for a common fixed small $\delta$. The finite mass list makes the constants uniform.

Use the same profile in each cone and set

$$
\Phi_{\rm bin}(z)=
\begin{cases}
\Phi_P^{\rm flat}(z),&s_P/r_P<\delta
\text{ for a binary partition }P,\\
\rho^5/5,&\text{otherwise}.
\end{cases}
\tag{34}
$$

The profiles agree to all orders with the isotropic potential at their outer boundaries. Hence (34) is smooth away from the total origin, convex, and homogeneous of degree five. It can be made invariant under the physical permutations by using the same profile on their orbits. Equations (15) and (33) prove

$$
\boxed{
\mathcal R_w[\Phi_{\rm bin}]\ge5\rho,
\qquad
\langle u,i[T_Z,A_{\Phi_{\rm bin}}]u\rangle
\ge5\int\rho|u|^2.
}
\tag{35}
$$

The compact-test statement extends across cluster collisions by the previous cutoff-density argument. In particular, (35) is one specified global center potential with every sufficiently deep $31$ and $22$ binary plateau, using a single common tree weight. It is stronger than separate endpoint positivity. Dividing the entire potential by $5c$ makes every outer plateau exactly $r_P^5/5$, with the same global rescaling of the lower bound.

## Remaining physical requirement

The construction is not yet a compatible field for the full SU(4) retained cover. On a $211$ region, a retained pair's internal coordinate must be inactive even while the other two center scales vary through a broader $31$ transition. Formula (34) has not flattened that additional normal direction. Away from its deep binary plateau, it can differentiate the full internal norm $s_P$, including that retained pair. Separate binary cones are disjoint, but nested pair strata inside those cones are not removed by that fact.

There is also no uniform bounded-coefficient positivity proof for the specific logarithmic family (34). [Bounded plateau current](bounded-plateau-current.md) proves that step for the earlier two-vector separable profile; its common weight is $r^{-5}s^{-5}$, so its finite-$N$ positivity cannot simply be transferred to (34).

The actual retained-row comparisons are provided separately by [projection switch current](su4-projection-switch-current.md), [lateral refinement assembly](su4-lateral-refinement-assembly.md), and [common refinement matrix current](su4-common-refinement-matrix-current.md). They control the physical matching once a principal field with the required nested plateau and bounded-current properties is supplied. Neither those comparisons nor (35) alone proves an unrestricted global SU(4) first moment.
