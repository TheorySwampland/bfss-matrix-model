# The actual finite creation ladder and its retained source

## Result

The second-creation source retained in [the mixed ladder](core-negative-mixed-ladder.md) can now be controlled in the native dual form norm. More generally, every fixed physical creation word has its expected actual weak energy band. Put

$$
\mathsf A=L/h,\qquad t=\chi u,\qquad
p_I=a_{i_1}^*\cdots a_{i_m}^*t,\qquad W=6\nu_y/x.
\tag{1}
$$

Under the accepted balanced negative-endpoint hypotheses,

$$
\boxed{
\|p_I\|_{\mathcal H}\le C_I,\qquad
(\mathsf A-mW)p_I=o_{\mathcal H'}(1)
\quad(0\le m\le16).
}
\tag{2}
$$

No positive lower bound for the full endpoint Gram matrix is required. The actual spectral Gram is

$$
\boxed{
\langle p_I,F(\mathsf A)p_J\rangle
=\delta_{mn}4^m
\langle u,\chi^2F(mW)\det H_{I,J}\,u\rangle+o(1),
\quad |I|=m,\ |J|=n,
}
\tag{3}
$$

for every fixed bounded continuous real $F$, where $H=I+iM$ and the empty determinant is one. The Kronecker delta in (3) refers to the word lengths. Within a fixed length the complete complex Gram is the displayed minor of $H$.

On a full Gram-gap patch this produces $2^{16}$ canonical states with degrees $0,\ldots,16$; without a full gap, one positive-mass principal-minor patch supplies $2^8=256$ canonical states with degrees $0,\ldots,8$. Their degree-$m$ spectral measure is the original patch's configuration measure pushed forward by $mW$, with multiplicity $\binom8m$ in the latter construction. These are actual native energy bands at scale $h$, not original mass-window states at scale $h^{5/3}$.

The source has not been discarded. An explicit BFSS expression is given below, and the conclusion is precisely

$$
\boxed{
\mathcal R_{\gamma\beta}t
=\{a_\gamma^*,[\mathsf A,a_\beta^*]\}t
=o_{\mathcal H'}(1).
}
\tag{4}
$$

Its $L^2$ norm is bounded; convergence of that norm to zero is not established.

A second new consequence concerns the actual physical angular generators. For $J_{mn}$ in the previous convention, $T_{mn}=L_{{\rm total},mn}=L_{mn}+J_{mn}/2$, one has

$$
\boxed{
\sum_{m<n}\bigl(
\|hJ_{mn}t\|^2+\|hL_{mn}t\|^2+\|hT_{mn}t\|^2
\bigr)=o(1).
}
\tag{5}
$$

This controls $h^2$ times the observed Casimir expectation. It does not assert a Spin(9) singlet or control $h$ times that Casimir.

These are fifty-sixth-batch analytic derivations, pending independent review. The present batch uses no new external source, search snippet, download, or numerical computation. It uses the accepted [native finite hierarchy](core-negative-iterated-charge.md), [actual Clifford response](core-negative-clifford-response.md), and [mixed ladder](core-negative-mixed-ladder.md) as inputs, without a new audit of those results.

## Native setup

Write

$$
\begin{gathered}
\|z\|_{\mathcal H}^2=\|z\|^2+q_L[z]/h,\qquad
E_y=E(y),\qquad \nu=\nu_y,\\
C_\beta=c(E_y e_\beta),\qquad
T_\beta=c(B e_\beta),\qquad
e_\beta=C_\beta/x,\qquad f_\beta=T_\beta/\nu,\\
a_\beta=e_\beta-if_\beta,\qquad
a_\beta^*=e_\beta+if_\beta,\qquad
H=I+iM,\quad M=E_y^TB/(x\nu).
\end{gathered}
\tag{6}
$$

The use of $e_\beta$ in this note is for the normalized coordinate multiplication operator; the coordinate-companion vector from the preceding batch is $C_\beta t$.

All computations take place on nested compact physical observations with
$0<x_-\le x\le x_+$, $\nu\ge\nu_0>0$, $s\|A_y\|\le K$, and cutoff gradients $O(s)$, where $\sqrt h\,s=o(1)$. The symbol $A_y$ denotes the real skew one-particle Yukawa matrix, to distinguish it from $\mathsf A=L/h$. The actual Hamiltonian differential expression is

$$
L=-h^2\Delta+\nu^2+2\Phi,
\qquad \Phi=hs\,\mathcal J(A_y).
\tag{7}
$$

The accepted endpoint IMS and compact multiplication estimates give

$$
q_{\mathsf A}[t]=o(1),\qquad
a_\beta t=o_{\mathcal H}(1),\qquad
e_\beta,a_\beta,a_\beta^*:\mathcal H\longrightarrow\mathcal H
\text{ uniformly}.
\tag{8}
$$

Every fixed word in these multipliers is consequently bounded on the local form space. Scalar coefficients used below have bounded derivatives in the balanced scaling, and their commutators with $\mathsf A$ tend to zero as maps $\mathcal H\to\mathcal H'$. No charge is assumed to preserve a Dirichlet operator domain.

The exact multiplication relations are

$$
\{e_\beta,e_\gamma\}=2\delta_{\beta\gamma},\qquad
\{a_\beta,a_\gamma^*\}=4H_{\beta\gamma},\qquad
\{a_\beta,a_\gamma\}=\{a_\beta^*,a_\gamma^*\}=0.
\tag{9}
$$

## The explicit BFSS source

Extend the Clifford multiplication complex linearly and use the complex bilinear coefficient inner product. Put

$$
U_\beta=x^{-1}E_y e_\beta+i\nu^{-1}B e_\beta,
\qquad V_\beta=\overline{U_\beta},
\qquad
\Omega_{j,\gamma\beta}=U_\gamma\cdot\partial_jU_\beta.
\tag{10}
$$

Thus $a_\beta^*=c(U_\beta)$, $a_\beta=c(V_\beta)$, and $U_\gamma\cdot U_\beta=0$. In particular, $\Omega_{j,\gamma\beta}=-\Omega_{j,\beta\gamma}$.

The quadratic-lift convention gives
$[\mathcal J(A_y),c(U)]=-ic(A_yU)$. Direct expansion of (7) therefore yields

$$
[\mathsf A,c(U_\beta)]
=-h c(\Delta U_\beta)
-2h\sum_jc(\partial_jU_\beta)\partial_j
-2is\,c(A_yU_\beta).
\tag{11}
$$

Taking its anticommutator with $c(U_\gamma)$ and collecting the scalar derivative gives the exact interior differential identity

$$
\boxed{
\begin{aligned}
\mathcal R_{\gamma\beta}
={}&-4h\sum_j\Omega_{j,\gamma\beta}\partial_j
-2h\sum_j\partial_j\Omega_{j,\gamma\beta}\\
&-h\sum_j
[c(\partial_jU_\beta),c(\partial_jU_\gamma)]
-4is\,U_\gamma\cdot A_yU_\beta.
\end{aligned}
}
\tag{12}
$$

For example, the scalar part of the third term in the direct expansion combines with $U_\gamma\cdot\Delta U_\beta$ into $\operatorname{div}\Omega_{\gamma\beta}$. Formula (12) is antisymmetric in $\gamma,\beta$ and retains both the moving-frame differential contribution and the physical Yukawa term.

The last term can be written entirely with the actual polynomial coefficient maps. The accepted identity $\partial_jB=-s(A_yE_j+G_j)$ and homogeneity give
$A_yE_y=-2B/s$, because $\sum_jy_jG_j=0$. Hence

$$
\boxed{
-4is\,U^TA_yU
=8i\frac\nu x M+\frac{4is}{\nu^2}B^TA_yB.
}
\tag{13}
$$

The two mixed terms in $U^TA_yU$ cancel: $E_y^TA_yB=2\nu^2I/s$ and $B^TA_yE_y=-2\nu^2I/s$. Both terms in (13) have only external spinor gamma grade three. For the second, $B^TA_yB$ is skew and is a sum of products of gamma degrees two, one, and two; its possible odd degrees are one, three, and five, and the first and fifth are symmetric. The scalar Yukawa part thus has no external grade-two projection.

The real part of $\Omega$ similarly has external grade two, while its imaginary part has grade three. This follows by applying the same transpose parity to the normalized products $E_y^TdE_y$, $B^TdB$, and $E_y^TdB+B^TdE_y$. The quadratic Clifford term in (12) remains an operator-valued external skew matrix; it is not replaced by its scalar contraction.

## The source preserves the endpoint asymptotically

The accepted directional derivative estimates imply
$\|dU_\beta[X]\|+\|dV_\beta[X]\|\le C|X|$. Therefore every coefficient covector $\Omega_{\gamma\beta}$ and
$\alpha_{\delta\beta,j}=V_\delta\cdot\partial_jU_\beta$ has uniformly bounded Euclidean norm. Commuting an annihilator through (12) gives

$$
\begin{aligned}
[a_\delta,\mathcal R_{\gamma\beta}]
=4h\,c\left(
dV_\delta[\Omega_{\gamma\beta}]
-dU_\gamma[\alpha_{\delta\beta}]
+dU_\beta[\alpha_{\delta\gamma}]
\right).
\end{aligned}
\tag{14}
$$

In particular,

$$
\boxed{
\|[a_\delta,\mathcal R_{\gamma\beta}]\|
+\|[a_\delta^*,\mathcal R_{\gamma\beta}]\|\le Ch.
}
\tag{15}
$$

The creation version replaces $V_\delta$ by $U_\delta$ in (14). The contracted sums are directional derivatives along bounded covectors; no factor of the configuration dimension is introduced. The scalar Yukawa term and the scalar divergence term commute with both multipliers.

The previous compact commutator estimate already gives
$\mathcal R_{\gamma\beta}:\mathcal H\to L^2$ uniformly. Equations (8) and (15) now imply

$$
\|\mathcal R_{\gamma\beta}t\|\le C,
\qquad
a_\delta\mathcal R_{\gamma\beta}t=o_{L^2}(1).
\tag{16}
$$

Thus the source itself is asymptotically in the negative endpoint. This observation alone would only identify its occupation; it would not make its full source norm small. The energy statement requires the additional coordinate identity below.

## The coordinate identity closes the weak source

The exact accepted BFSS commutator is

$$
[\mathsf A,C_\beta]=-2iQ_\beta+6iT_\beta.
\tag{17}
$$

On any bounded compact form vector, $\|Q_\beta z\|\le\sqrt h\,\|z\|_{\mathcal H}$. Normalizing (17) and retaining its scalar commutator therefore gives the uniform local form identity

$$
\boxed{
[\mathsf A,e_\beta]
=iWf_\beta+o_{\mathcal H\to\mathcal H'}(1)
=W(e_\beta-a_\beta)+o_{\mathcal H\to\mathcal H'}(1).
}
\tag{18}
$$

The explicit error is
$-2ix^{-1}Q_\beta+[\mathsf A,x^{-1}]C_\beta$. It is small in the displayed form topology. The actual charge acts on a controlled form vector, so this step does not differentiate a weak residual.

For the second degree, (18), the CAR, and $a_\beta t=o_{\mathcal H}(1)$ give

$$
\begin{aligned}
(\mathsf A-2W)e_\beta e_\gamma t
&=-2W H_{\beta\gamma}t+o_{\mathcal H'}(1),\\
p_{\beta\gamma}
&=4(e_\beta e_\gamma-H_{\beta\gamma})t
+o_{\mathcal H}(1).
\end{aligned}
\tag{19}
$$

The scalar multiple $H_{\beta\gamma}t$ has vanishing form energy. Consequently

$$
(\mathsf A-2W)p_{\beta\gamma}=o_{\mathcal H'}(1).
\tag{20}
$$

Compare this with the exact retained-source relation from the preceding batch,

$$
(\mathsf A-2W)p_{\beta\gamma}
=\mathcal R_{\gamma\beta}t+o_{\mathcal H'}(1).
\tag{21}
$$

This proves (4). Formula (12) is still the actual source, and (16) still describes its possible bounded $L^2$ component. The new cancellation is proved in $\mathcal H'$, which is exactly the topology needed for native spectral transfer.

## A gap-free induction in creation degree

The following induction avoids an inverse Gram matrix. For $I=(i_1,\ldots,i_{m-1})$, let $I\setminus k$ mean removal of its $k$th entry, preserving the remaining order, and define

$$
\mathcal S_{i,I}
=\sum_{k=1}^{m-1}(-1)^{k-1}
H_{i i_k}p_{I\setminus k}.
\tag{22}
$$

Moving one annihilator through the creation word gives

$$
a_i p_I=4\mathcal S_{i,I}+o_{\mathcal H}(1),
\qquad
p_{iI}=2e_i p_I-4\mathcal S_{i,I}+o_{\mathcal H}(1).
\tag{23}
$$

The errors are bounded multiplication words applied to $a_i t=o_{\mathcal H}(1)$. Assume the weak band statement is proved through degree $m-1$. Then

$$
\begin{aligned}
\mathsf A(2e_i p_I)
&=2mW e_i p_I-8W\mathcal S_{i,I}+o_{\mathcal H'}(1),\\
\mathsf A(4\mathcal S_{i,I})
&=4(m-2)W\mathcal S_{i,I}+o_{\mathcal H'}(1).
\end{aligned}
\tag{24}
$$

The first line uses (18); the second uses the degree-$m-2$ statement and the scalar form commutator for $H_{i i_k}$. Subtracting proves
$\mathsf A p_{iI}=mW p_{iI}+o_{\mathcal H'}(1)$. Degrees zero and one follow from (8) and (18), so this proves (2) for all fixed degrees. Repeated labels give the zero creation word; no separate independence assertion is used in the induction.

On a full Gram-gap patch there is an equivalent occupation description. Set

$$
\mathcal N=\frac14\sum_{\beta,\gamma}
a_\beta^*(H^{-1})_{\beta\gamma}a_\gamma.
\tag{25}
$$

Then $[\mathcal N,e_\beta]=if_\beta$, $\mathcal Nt=o_{\mathcal H}(1)$, and the finite family satisfies
$(\mathsf A-W\mathcal N)z=o_{\mathcal H'}(1)$. This is an identity on the constructed finite family; it is not an operator identity on the full Hilbert space.

## Native spectral measure and finite occupation

The CAR and (8) give the weighted Wick Gram

$$
\langle p_I,b(y)p_J\rangle
=\delta_{mn}4^m
\langle t,b(y)\det H_{I,J}\,t\rangle+o(1)
\tag{26}
$$

for fixed bounded scalar weights, with the usual approximation when a derivative is needed. Applying the accepted native form-resolvent transfer to (2) replaces $F(\mathsf A)p_J$ by $F(nW)p_J$ in $L^2$. This proves (3), including degree zero by $q_{\mathsf A}[t]=o(1)$.

In particular,

$$
q_{\mathsf A}[p_I]
=m\langle p_I,Wp_I\rangle+o(1).
\tag{27}
$$

The total norm of all ordered degree-$m$ words is

$$
\sum_{i_1,\ldots,i_m}\|p_I\|^2
=4^m m!\langle t,e_m(H)t\rangle+o(1).
\tag{28}
$$

Because $\operatorname{spec}H\subset[0,2]$ and $\operatorname{tr}H=16$, pairwise redistribution of eigenvalue mass to zero and two gives
$e_m(H)\ge2^m\binom8m$ for $m\le8$. Hence

$$
\boxed{
\sum_{i_1,\ldots,i_m}\|p_I\|^2
\ge8^m\frac{8!}{(8-m)!}\|t\|^2+o(1),
\qquad 0\le m\le8.
}
\tag{29}
$$

Every degree through eight therefore has nonzero actual spectral intensity under a nonvanishing observation, even when $H$ is singular.

Use the established finite partition into eighth principal-minor patches, with one selected patch cutoff $\theta$ satisfying $H_{I_0}\ge\binom{16}{8}^{-1}I_8$ and $\|\theta t\|$ bounded below. Canonicalize the eight selected annihilators by
$b=(1/2)H_{I_0}^{-1/2}a_{I_0}$, and put
$\psi_I=b_{i_1}^*\cdots b_{i_m}^*\theta t$ for subsets $I\subset\{1,\ldots,8\}$. Scalar coefficient commutators preserve the weak degree bands. Thus

$$
\boxed{
\langle\psi_I,F(\mathsf A)\psi_J\rangle
=\delta_{IJ}\langle u,\theta^2\chi^2F(|I|W)u\rangle+o(1).
}
\tag{30}
$$

This is a $256$-state family with a common original patch measure, and with degree multiplicities $1,8,28,56,70,56,28,8,1$. A bounded finite Gram correction gives exactly orthonormal vectors after normalization, changing them by $o_{\mathcal H}(1)$ and preserving their stated weak equations and spectral measures. With a full sixteen-dimensional gap, the identical construction gives $65536$ states and multiplicities $\binom{16}{m}$.

The actual joint multiplication constraint is inherited by every fixed creation word: its commutator with $a_\beta^*$ is $O(h)$ on the balanced observation, while the original constraint is $O(\sqrt h)$. Occupation is the one that changes. These statements do not identify the new states as eigenvectors or as point-spectrum mass multiplicity.

## Physical spin as a bounded native multiplier

For the angular assertion, write $c=(m,n)$ for a spatial two-plane, set

$$
J_c=\mathcal J(I_{\rm color}\otimes\gamma^{mn}),\qquad
P_c=hJ_c,\qquad
B_c=h(32L_c-20J_c)=h(32T_c-36J_c).
\tag{31}
$$

The previous batch proves that $b_c=\chi B_cu/\sqrt h$ is a bounded native $W$-band form vector and

$$
b_c=-8\widehat J_c r+o_{L^2}(1),
\qquad
\widehat J_c=-\frac i4\sum_{\alpha,\beta}
(\gamma^{mn})_{\alpha\beta}\Gamma_\alpha\Gamma_\beta.
\tag{32}
$$

The actual physical multiplier obeys $\|P_c\|\le4$. Its commutator with a charge has the bound

$$
\|[Q_\alpha,P_c]z\|
\le Ch\bigl(\|h\nabla z\|+\|z\|\bigr).
\tag{33}
$$

To see that this is independent of dimension, the kinetic coefficient frame for fixed $\alpha$ is orthonormal. Multiplying its coefficient vectors by $I\otimes\gamma^{mn}$ preserves that property, so the constant-coefficient Dirac square controls the whole derivative sum by $\|h\nabla z\|$, rather than by a sum of its coordinate norms. The potential coefficient has bounded norm $\nu$.

The balanced scalar and Yukawa potentials are uniformly bounded, so
$\|h\nabla z\|^2\le q_L[z]+C\|z\|^2$. It follows that

$$
\begin{gathered}
q_L[P_cz]\le Cq_L[z]+Ch^2\|z\|^2,\qquad
[S_\alpha,P_c]:\mathcal H\to L^2=O(\sqrt h),\\
[\mathsf A,P_c]:\mathcal H\to\mathcal H'=O(\sqrt h),
\qquad S_\alpha=Q_\alpha/\sqrt h.
\end{gathered}
\tag{34}
$$

The last statement uses $\mathsf A=S_\alpha^2$ only as an interior form identity. Thus $P_c$ preserves the native form space and sends any bounded weak $W$ family to another such family. Apply form-small filtering to both $z$ and $P_cz$, then use (34). This proves

$$
\Gamma_\alpha(P_cz)-P_c\Gamma_\alpha z=o_{L^2}(1)
\tag{35}
$$

on every fixed native Clifford family, with the standard nested cutoffs. No global commutator theorem for a Dirichlet charge is used.

## A physical angular Ward identity

The multiplication commutators $[P_c,C_\alpha]$ and $[P_c,a_\alpha]$ are $O(h)$. Insert $P_c$ into the actual coordinate Gram and use (35). The same companion calculation as in the preceding batch gives

$$
\langle r,P_c\Gamma_\alpha\Gamma_\beta r\rangle
=\frac32\langle t,x\nu H_{\alpha\beta}P_ct\rangle+o(1).
\tag{36}
$$

Since $H$ has only external scalar and gamma-grade-three components, every grade-two contraction vanishes:

$$
\langle r,P_c\widehat J_d r\rangle=o(1).
\tag{37}
$$

The internal rotations satisfy $[\widehat J_a,\widehat J_b]=2i f_{ab}^{\ d}\widehat J_d$, where $f$ are the conventional $\mathfrak{so}(9)$ structure constants. Equations (32), (35), and (37) therefore imply

$$
\langle b_a,P_cb_b\rangle-\langle b_b,P_cb_a\rangle=o(1).
\tag{38}
$$

To evaluate the same expression in physical generators, replace $b_a$ by
$\widetilde b_a=B_at/\sqrt h$. Since $[B_a,\chi]=O(hs)$, this changes the row by $O(\sqrt h\,s)=o(1)$. In particular, no rotation invariance of the observation is required.

The physical spin and orbital actions commute, with
$[L_a,L_b]=if_{ab}^{\ d}L_d$ and $[J_a,J_b]=2if_{ab}^{\ d}J_d$. Consequently

$$
\boxed{
[B_a,B_b]
=ih f_{ab}^{\ d}(32B_d+1440P_d),
\qquad [B_a,P_c]=O(h).
}
\tag{39}
$$

Using the actual self-adjoint differential expressions on compact physical vectors gives

$$
\begin{aligned}
\langle\widetilde b_a,P_c\widetilde b_b\rangle
-\langle\widetilde b_b,P_c\widetilde b_a\rangle
&=i f_{ab}^{\ d}
\langle t,P_c(32B_d+1440P_d)t\rangle+o(1).
\end{aligned}
\tag{40}
$$

The error is $O(\sqrt h)$: commuting $P_c$ across one $B$ costs $O(h)$, the other $B$ applied to $t$ has norm $O(\sqrt h)$, and the Gram normalization divides by $h$. The term containing $B_d$ also tends to zero.

For any fixed plane $c$, choose two planes $a,b$ sharing one spatial index so that their commutator is exactly the plane $c$, up to sign. Combining (38) and (40) gives

$$
1440\|P_ct\|^2=o(1).
\tag{41}
$$

There are only thirty-six planes, so the first assertion in (5) follows. The exact relations
$32hT_c=B_c+36P_c$ and $32hL_c=B_c+20P_c$, together with $B_ct=O(\sqrt h)$, prove its other two assertions. Moving $\chi$ past $hT_c$ or $hL_c$ costs $O(hs)=o(1)$, so the equivalent observed-generator formulations hold as well.

## Inheritance and remaining limit

Equation (34), applied to the original low-energy $t$, improves (41) to $P_ct=o_{\mathcal H}(1)$. Its $O(h)$ commutators with the fixed coordinate and creation multipliers propagate this conclusion to every creation word in (2).

It also propagates to the native Clifford family generated by the dilation seed. Indeed the coordinate companion relation and $P_cC_\alpha t=o(1)$ give $P_c\Gamma_\alpha r=o(1)$. Equation (35) and Clifford isometry then give $P_cr=o(1)$. Since $P_cr$ satisfies the same weak $W$ equation and has bounded form norm, testing that equation upgrades this to $o_{\mathcal H}(1)$. Equation (35) propagates it through every fixed normalized charge word.

For the original observation, (5) implies the spectral selection statement
$\|\mathbf1_{[\delta h^{-2},\infty)}(\sum_cT_c^2)t\|\to0$ for every fixed $\delta>0$. It excludes macroscopic order-$d$ total angular momentum on this observation. It does not control the order-$\sqrt d$ response in the previously proved nonzero angular Gram: $B_c/\sqrt h=\sqrt h(32T_c-36J_c)$ can remain nonzero while (5) holds.

The new creation ladder resolves the weak second-source obstruction and fixes actual energy and occupation measures at every finite degree. The source's strong $L^2$ behavior, the remaining intermediate angular scale, and a contradiction with the original negative-endpoint packet are not settled by these results.

## Scope

The full exact unit `ENTRY.md` was read before this batch. Work stayed within this research unit; two existing helpers were reused, with no additional helper or background task. Both helpers completed their contributions. This branch wrote only this new note and treated the published earlier results as accepted inputs, without an independent audit of unchanged proofs. It did not edit an earlier note or `STATUS`, commit, or post to the forum. There was no new external search, source, snippet, download, or numerical computation.

## Fifty-seventh-batch continuation

The [cubic and occupation constraint](core-negative-occupation-constraint.md) proves that $M$ vanishes in the original observation norm. The complete $2^{16}$ ladder retains that measure without a minor patch. The same note gives a nonzero intermediate physical spin/orbital cost and an occupation-dependent positive form. These remain scale-$h$ statements, not an original mass-eigenstate count.
