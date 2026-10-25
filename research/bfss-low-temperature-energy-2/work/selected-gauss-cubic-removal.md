# Selected Gauss cubic removal

The fermionic Gauss contribution for an arbitrary selected root set has operator norm at most \(CN/\rho\), uniformly in the size of retained buffer fields. This includes its exterior cubic and the linear Clifford contraction in the ordered product. Consequently it can be removed by warming one complete supercharge square, with scalar cost \(CN^2/(\eta\rho^2)\). No slow-only Clifford compatibility or separate neutrality assumption is needed.

On the fixed scalar-center slice, principal ordering and the actual integrated-density conjugation also have bounded linear Clifford costs at the same scale. The result concerns all original rank-\(N\) fermions. An added auxiliary representation has an explicit conditional Casimir bound, rather than a representation-independent scalar estimate. Freezing changing principal coefficients and controlling nonlinear multipliers remain separate comparisons.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The selected principal map is from [selected root frozen heat](selected-root-frozen-heat.md), and the integrated density is from [partial root Coulomb slice](partial-root-coulomb-slice.md). The cubic input is the equal-rank CAR estimate in [cubic primitive norm](cubic-primitive-norm.md), with the independent-leg contraction and exterior return from [intrinsic Gauss cubic norm](intrinsic-gauss-cubic-norm.md). This new deduction has not undergone independent review.

## Selected coefficient

Let \(\mathfrak g=\mathfrak{su}(N)\), with trace-orthonormal Hermitian basis and structure constants normalized by

\[
\sum_{a,b}f^{abc}f^{abd}=2N\delta_{cd}.
\tag{1}
\]

Let \(E\subset\mathfrak g\) be any selected union of real root planes of a commuting center tuple \(C\), and put \(m=\dim E\). The selected root lengths are at least \(\rho>0\). Write \(U:E\to\mathfrak g^9\) for the fixed scalar-center orbit isometry and \(S=(\operatorname{ran}U)^\perp\) for the fixed partial slice. At \(X\in S\), define

\[
M_X=P_E\mathcal G_X^*U,
\qquad
T_Xp=p-U M_X^{-1}P_E\mathcal G_X^*p,
\qquad p\in S.
\tag{2}
\]

Suppose selected colors are supported in a core projection \(P\), and

\[
\max_I\|P(X_I-C_I)P\|_{\rm op}\le K,
\qquad g_*:=\rho-6K>0.
\tag{3}
\]

Every buffer-incident coordinate is retained. Buffer blocks make no contribution to \(M_X\), and the selected-root estimate gives

\[
\|M_X^{-1}\|\le g_*^{-1}.
\tag{4}
\]

No symmetry of \(M_X\) is required. Let \(v\) be any real unit spinor and \(\mathcal D_v\) the original kinetic Clifford isometry. Extend the coefficient by zero to all colors:

\[
L_X=\mathcal D_v U M_X^{-1}P_E:
\mathfrak g\longrightarrow\mathbb R^{16}\otimes\mathfrak g.
\tag{5}
\]

The two isometries \(\mathcal D_v,U\) give

\[
\boxed{
\|L_X\|\le g_*^{-1},
\qquad
\|L_X\|_{\rm HS}^2
=\|M_X^{-1}\|_{\rm HS}^2
\le m g_*^{-2}.
}
\tag{6}
\]

The selected set need not be a Lie algebra or the complement of one.

## Ordered multiplier and exterior cubic

Retain the complete original Majorana family, with \(\{\psi(u),\psi(w)\}=\langle u,w\rangle\), and

\[
G_F^a=-\frac i2\sum_{\beta,b,c}
f^{abc}\psi_\beta^b\psi_\beta^c.
\tag{7}
\]

The selected Gauss equation has the coefficient order

\[
p_{\rm amb}=T_Xp-U M_X^{-1}P_EG_F
\tag{8}
\]

on the physical chart core. Its ordered contribution to the original kinetic supercharge is therefore

\[
B_X=-\frac1{\sqrt N}\sum_a\psi(L_Xe_a)G_F^a.
\tag{9}
\]

Only selected inputs contribute. Its Hermitian exterior cubic is

\[
S_X=-\frac1{2\sqrt N}
\sum_a\{\psi(L_Xe_a),G_F^a\}.
\tag{10}
\]

The anticommutator of a degree-one Clifford operator with a pure degree-two operator removes the linear contraction and equals twice the exterior degree-three product.

For any real coefficient \(L\), write \(L_\beta:\mathfrak g\to\mathfrak g\) for its spin components and put

\[
w_\beta=\sum_a\operatorname{ad}_R(e_a)L_\beta e_a,
\qquad w=(w_\beta)_\beta.
\tag{11}
\]

The gauge commutator \([G_F^a,\psi(u)]=i\psi(\operatorname{ad}_R(e_a)u)\) gives the exact decomposition

\[
\boxed{
B_X=S_X+R_X,
\qquad
R_X=\frac{i}{2\sqrt N}\psi(w_X).
}
\tag{12}
\]

The linear contraction \(R_X\) is anti-Hermitian. It is not an independently symmetric physical potential: in an exactly symmetric expression for the pulled-back supercharge, it combines with principal ordering and density conjugation. Equation (12) retains it explicitly without assuming such a cancellation.

## Full-color norm

The accepted equal-rank CAR identity gives norm \(N^{3/2}\) for the Hermitian sum of a three-family matrix creation trace and its adjoint. Its pure creation part has no larger norm, by charge Fourier projection. A real three-Majorana trace expands into eight creation/annihilation patterns; particle-hole exchange in independent families reduces each pattern to the same bound. The structure-constant contraction is a difference of two matrix traces. Consequently three independent real adjoint Majorana copies satisfy

\[
\left\|\sum_{a,b,c}f^{abc}
\chi_a^{(1)}\chi_b^{(2)}\chi_c^{(3)}\right\|
\le C N^{3/2}.
\tag{13}
\]

Adding and subsequently removing the central color mode is a norm-contractive CAR projection and does not change the structure constants.

Apply the real contraction \(L/\|L\|\) on the distinguished first copy by its CAR dilation and conditional expectation. Return the three independent copies to the original Clifford space and retain exterior degree three. The exterior-return factor is universal. The sixteen spin flavors in (7), including arbitrary spin mixing in \(L\), add only a fixed finite factor. Retaining the physical \(N^{-1/2}\) coefficient proves

\[
\boxed{
\|S_L\|^2\le C N^2\|L\|^2,
\qquad
\|S_X\|^2\le C\frac{N^2}{g_*^2}.
}
\tag{14}
\]

Projection onto arbitrary \(E\) is simply a contraction on this distinguished leg. The proof uses no selected subgroup, block partition, separately neutral fermion sector, or normalized-trace replacement for operator norm.

The linear part has a direct bound. By (1), bracket contraction has Hilbert–Schmidt-to-color norm \(\sqrt{2N}\), so
\(\|w\|^2\le2N\sum_\beta\|L_\beta\|_{\rm HS}^2=2N\|L\|_{\rm HS}^2\).
Since \(\|\psi(w)\|^2=\|w\|^2/2\),

\[
\boxed{
\|R_L\|^2\le\frac14\|L\|_{\rm HS}^2,
\qquad
\|R_X\|^2\le\frac{m}{4g_*^2},
\qquad
\|B_X\|^2\le C\frac{N^2}{g_*^2}.
}
\tag{15}
\]

These bounds hold pointwise on the complete original fermion module. They are independent of every buffer amplitude and also apply to the constant frozen coefficient \(L_A\).

## Fixed-slice principal ordering

Put \(\mathcal B_X=M_X^{-1}P_E\mathcal G_X^*|_S\), so \(T_X=1_S-U\mathcal B_X\). For an orthonormal slice basis \((e_\mu)\), direct differentiation gives

\[
\boxed{
\operatorname{div}_S T_X
=U M_X^{-1}\sum_\mu
P_E\mathcal G_{e_\mu}^*U\mathcal B_Xe_\mu.
}
\tag{16}
\]

The other product-rule term is zero because \(\mathcal G_{e_\mu}^*e_\mu=0\) for every tuple \(e_\mu\). Buffer variations do not differentiate \(M_X\), so only active core directions contribute. On the core slice,
\(\|\mathcal B_X\|\le6K/g_*\).
The contraction \(A\mapsto\sum_\mu\mathcal G_{e_\mu}^*Ae_\mu\) has Hilbert–Schmidt-to-color norm at most \(\sqrt{18N}\): its nine spatial diagonal blocks each have the bracket contraction (1). Since \(U\mathcal B_X\) has rank at most \(m\), restricted to those core directions,

\[
\|\operatorname{div}_S T_X\|^2
\le648NmK^2/g_*^4.
\tag{17}
\]

Writing the ordered principal operator as its symmetric ordering adds

\[
R_{\rm pr}
=\frac{i}{2\sqrt N}\psi(\mathcal D_v\operatorname{div}_S T_X),
\qquad
\boxed{\|R_{\rm pr}\|^2\le81mK^2/g_*^4.}
\tag{18}
\]

This bounds the contraction of coefficient derivatives, not a sum of their individual norms. The principal coefficient on retained buffer momenta can remain arbitrarily large.

## Actual fixed-slice density

Let \(\mathsf R\) be the selected scalar root-length operator. For the injective fixed-slice product chart, use its actual Jacobian and integrated density:

\[
\begin{aligned}
B_w(X)&=\mathsf R^{-1}U^*\mathcal G_XA_w|_E,\\
J(w,X)&=\det(\mathsf R)\det B_w(X),\\
j(X)&=\int a(w)^2J(w,X)\,dw.
\end{aligned}
\tag{19}
\]

Assume \(\|w\|_{\rm op}\le\delta\) and \(\zeta=\delta+6K/\rho<1\). The core exponential derivative \(A_w\) has norm at most one and \(\|B_w^{-1}\|\le(1-\zeta)^{-1}\). Determinant differentiation has the exact factorization

\[
\begin{aligned}
d\log J(v)&=\operatorname{Tr}(\mathcal G_v\Lambda_w),\\
\Lambda_w&=A_w I_E B_w^{-1}\mathsf R^{-1}U^*,\\
\|\Lambda_w\|_{\rm HS}^2
&\le(1-\zeta)^{-2}\operatorname{Tr}_E\mathsf R^{-2},
\end{aligned}
\tag{20}
\]

where \(I_E:E\to\mathfrak g\) is the inclusion. Since
\(\|\mathcal G_v\|_{\rm HS}^2=2N|v|^2\), the full gradient, followed by positive averaging in \(w\), satisfies

\[
\boxed{
|\nabla_S\log j|^2
\le\frac{2N}{(1-\zeta)^2}
\operatorname{Tr}_E\mathsf R^{-2}.
}
\tag{21}
\]

Both the determinant and \(j\) are independent of buffer coordinates. Their core gradients also have zero core trace: adding a scalar multiple of the core projection commutes with every selected core generator. Thus the global traceless constraint does not create a hidden buffer component. Orthogonality in \(T_Xp=p-U\mathcal B_Xp\) gives
\(\|T_X\nabla\log j\|^2\le(1+36K^2/g_*^2)|\nabla\log j|^2\).

Conjugating the ordered principal supercharge by \(\sqrt j\) therefore adds

\[
\boxed{
\begin{aligned}
R_j&=\frac{i}{2\sqrt N}
\psi(\mathcal D_vT_X\nabla_S\log j),\\
\|R_j\|^2
&\le\frac{1+36K^2/g_*^2}{4(1-\zeta)^2}
\operatorname{Tr}_E\mathsf R^{-2}.
\end{aligned}
}
\tag{22}
\]

This uses the integrated chart density, rather than replacing it by \(\det M_X\). No cancellation with (12) is assumed. If \(K/\rho\) and \(\zeta\) stay below fixed admissible constants, the complete multiplier
\(S_X+R_X+R_{\rm pr}+R_j\) has norm squared at most \(CN^2/\rho^2\).
Orbit-chart normalization and cutoff derivatives retain their separate localization cost.

## One complete square comparison

Suppose the exact local supercharge expression on a common compact chart core is

\[
Q_{\rm exact}=Q_{\rm base}+\mathcal E_X,
\qquad
\sup_X\|\mathcal E_X\|^2\le C N^2/\rho^2.
\tag{23}
\]

The choice \(\mathcal E_X=B_X\) is valid before principal reordering and density conjugation, with \(g_*\) replacing \(\rho\). After those fixed-slice operations, take
\(\mathcal E_X=S_X+R_X+R_{\rm pr}+R_j\); then \(Q_{\rm base}\) contains the symmetric principal term and unchanged full multiplication superpotential. No symmetry assumption on the two summands separately is needed for the norm inequality.

For \(0<\eta<1\),

\[
\boxed{
\|Q_{\rm exact}\Psi\|^2
\ge(1-\eta)\|Q_{\rm base}\Psi\|^2
-C\frac{N^2}{\eta\rho^2}\|\Psi\|^2.
}
\tag{24}
\]

The upper inequality has \(1+\eta\) and a scalar cost of the same order. Only one complete square is warmed: its kinetic, bracket, Yukawa, and retained-coordinate effects remain together. A positive prescribed scalar mass term may be added unchanged to both squared forms; the lower comparison then retains at least \(1-\eta\) of that mass term.

For the frozen model with \(Q_{\rm base}=\mathcal Q_{v,A,c}\) from the selected-root heat theorem and a constant bounded Gauss multiplier, (24) and Dirichlet min–max give

\[
\operatorname{Tr}e^{-\beta H_{\rm frozen+Gauss}^D}
\le
\exp\!\left(C\beta\frac{N^2}{\eta\rho^2}\right)
\operatorname{Tr}e^{-\beta(1-\eta)H_{\rm frozen}^D}.
\tag{25}
\]

The two operators are the closures of their squared-supercharge forms on the same original Dirichlet domain. This is a trace consequence of a total form inequality, not a Loewner inequality between compressed heat operators. The selected-root frozen theorem applies at inverse temperature \(\beta(1-\eta)\), with its stated gap and radius assumptions.

For a variable actual chart, (24) removes only the bounded terms just displayed. It does not freeze \(T_X\), identify \(Q_{\rm base}\) with \(\mathcal Q_{v,A,c}\), or control the nonlinear bracket multiplier. Those remain separate comparisons.

## Additional auxiliary charge

If an earlier auxiliary representation contributes Hermitian generators \(J_a\), commuting with the original Majoranas, its selected multiplier is

\[
B_{\rm aux}=-\frac1{\sqrt N}
\sum_a\psi(L_Xe_a)\otimes J_a.
\tag{26}
\]

It has no Clifford cubic interpretation and no universal scalar norm bound. On a common generator form core, operator row-column Cauchy–Schwarz gives

\[
\boxed{
B_{\rm aux}^*B_{\rm aux}
\preceq\frac{\|L_X\|_{\rm HS}^2}{2N}
\left(I\otimes C_E^{\rm aux}\right)
\preceq\frac{m}{2Ng_*^2}
\left(I\otimes C_E^{\rm aux}\right),
\qquad C_E^{\rm aux}=\sum_{a\in E}J_a^2.
}
\tag{27}
\]

Here one uses \(\sum_a\psi(L_Xe_a)^2=\|L_X\|_{\rm HS}^2I/2\). A separately assumed bound of \(C_E^{\rm aux}\) by auxiliary energy supplies the corresponding energy debt in (24). Without it, growing highest weights exclude a representation-independent scalar bound. The arbitrary selected set need not make \(C_E^{\rm aux}\) central; it is simply the positive sum of selected generator squares.

## Moving-graph corollary and boundary

The universal multiplier bounds also apply pointwise to [moving core Coulomb chart](moving-core-coulomb-chart.md). Let \(N_x\) be its orthonormal selected normal frame, \(J_x\) its graph derivative, and

\[
K_x=(\mathcal G_X|_E)^*N_x,
\qquad
L_{\rm graph}=\mathcal D_vN_xK_x^{-1}P_E.
\tag{28}
\]

If \(\|J_x\|\le\alpha\) and the normalized graph determinant matrix satisfies \(\|B_0-1\|\le\zeta<1\), the exact factorization
\(K_x^*=(1+J_xJ_x^*)^{-1/2}\mathsf R B_0\) gives

\[
\boxed{
\|L_{\rm graph}\|
\le\frac{\sqrt{1+\alpha^2}}{(1-\zeta)\rho},
\qquad
\|B_{\rm graph}\|^2
\le C\frac{N^2(1+\alpha^2)}{(1-\zeta)^2\rho^2}.
}
\tag{29}
\]

All selected covectors and normal frames in (28) are core supported, so this estimate is independent of the retained buffer amplitude. It removes the eliminated Gauss multiplier pointwise; it does not bound derivatives of the moving principal frame or its nonlinear density. The fixed-slice derivative calculation (16)–(22) is not asserted for that graph.

At a frozen background \(A\), the coefficients \(L_A,T_A\) and the principal Clifford vectors are constant, so that frozen operator has no coefficient derivatives. The result proved here removes the complete original fermionic Gauss multiplier at the full-supercharge-square level and bounds the ordering terms in the actual fixed scalar-center chart. Principal-coefficient freezing, nonlinear multipliers, moving-graph derivative terms, and uncontrolled auxiliary charge remain explicit requirements.
