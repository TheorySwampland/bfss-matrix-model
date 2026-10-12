# SU(3) adapted channel obstruction

Date: 2026-10-12. Status: new local channel comparison and explicit obstruction to copying the SU(2) compact-intertwining proof channel by channel. The local estimates below remove the high-angular-type hypothesis from the fixed-tube charge blocks. They do not yet establish an actual SU(3) Mourre estimate or an unrestricted first moment. This derivation has not been independently reviewed.

## Result

Three conclusions separate the remaining tasks.

* Low-type internal kinetic energy can be controlled sufficiently well on a fixed conic $2+1$ tube. The strong global inequality $T_B+V_B\lesssim H_2$ is unnecessary for the local block estimates and complementary gap.
* On a compact root-separated overlap, the covariant iterated embedding $J_{21}J_2$ and the regular three-singleton embedding have the same leading fast vacuum. Their difference has size $R^{-3/2}$, with a smaller $R^{-2}$ coefficient multiplying one slow derivative.
* The individual identification defects multiplied by dilation need not be compact when conic channel cutoffs are present. This already fails in an exactly free model. The actual global commutator must combine the channels before estimating their partition terms.

The unresolved estimate is the generator or aggregate commutator comparison on arbitrary actual low-energy vectors, as stated below. The actual extraction comparison in [regular chart graph comparison](regular-chart-graph-comparison.md) closes the local geometric comparison; it does not by itself supply this generator estimate.

## Local low-type estimate

Use the notation of [covariant channel diagonal form](covariant-channel-diagonal-form.md), with slow center radius $r\asymp R$, $|B|\le\delta R$, and $K=H_2-\Delta_y/2$. The internal Yukawa matrix is linear, so on this support

$$
\|\nabla_{B,y}f\|^2+\|\mathcal C(B)f\|^2
\le C\bigl(q_K[f]+R\|f\|^2\bigr).
\tag{1}
$$

Indeed, $T_B+V_B=H_2-F_B$ and $\|F_B\|\le C|B|$. Equation (1) is a localized inequality with an $R$-dependent scalar cost; it does not claim global kinetic coercivity of $H_2$.

Insert (1) in the actual covariant charge estimates. On physical slow inputs,

$$
\begin{aligned}
\|(\mathsf A_R-S)f\|
&\le CR^{-3}q_K[f]^{1/2}+CR^{-5/2}\|f\|,\\
\|B_Rf\|
&\le CR^{-3/2}q_K[f]^{1/2}+CR^{-1}\|f\|,\\
q_3[J_{21}f]
&\ge(1-CR^{-3})q_K[f]-CR^{-2}\|f\|^2 .
\end{aligned}
\tag{2}
$$

Thus the same useful powers as in the SU(2) scalar case survive without a restriction on internal ordinary type. The raw projected estimate also gives

$$
\|U_Rg\|\le C\bigl(R^{-3/2}q_3[g]^{1/2}+R^{-1}\|g\|\bigr).
\tag{3}
$$

For its covariant frozen-charge term, use the bra estimate $R^{-3/2}\mathcal C(B)$ and the actual tube quartic comparison $\|\mathcal C(B)g\|^2\le C(q_3[g]+R\|g\|^2)$; the other terms are the raw moving-slice estimate in [weighted covariant charge defect](weighted-covariant-charge-defect.md).

There is also an unrestricted local complementary gap. In the proof of [actual threshold complementary gap](actual-threshold-complement-gap.md), omit the occupation-threshold inequality and retain the nonnegative ungauged internal form $q_2\ge0$ from its equation (4). In its equation (14), take a fixed small $\varepsilon>0$ and $L=M R^{-1/2}$. Then

$$
\eta=\frac{CM^2}{\varepsilon R^3},\qquad
L^{-2}=\frac R{M^2},\qquad RL^2=M^2.
\tag{4}
$$

Choose the fixed conic width $\delta$ small, then $M$ large, then $R$ large. The scalar oscillator gap on the covariant complement absorbs the $O(\delta R)$ zero-point loss, the small projection mismatch, and the IMS cost $CR/M^2$. Outside the fast cutoff, $V_4\ge cR^2|Y|^2$ gives the same gap by increasing $M$. Hence the actual Dirichlet complementary form satisfies

$$
q_3[g]\ge cR\|g\|^2,\qquad J_{21}^*g=0.
\tag{5}
$$

The domain statement is unchanged: the compact fast kernel preserves the fixed-radius physical minimal form domain. Equations (2)--(5) concern a compatible fixed conic tube. They do not remove its internal boundary.

## Transition on the regular overlap

Choose a compact cone of commuting three-singleton configurations on which all three root separations obey $|\lambda_{ab}|\ge cR$. The constant $c>0$ is fixed; on a $2+1$ overlap it may be small and depend on the fixed partition. Let $z=(x,y)\in\mathbb R^{18}$ be mass-normalized Jacobi centers and $Y$ the 48 fast real coordinates.

The nested and regular exact slices have different transverse planes. In particular the outer nested condition uses the center direction, while a root-plane regular slice uses the individual root direction. Their leading transverse change is therefore an invertible oblique linear map $M(z)$, which need not tend to the identity. This map and its density factor must be retained.

After a common diagonal gauge choice, compose the two actual slice maps. On the commuting locus both have the same slow coordinate $z$. Their first normal differentials have no Cartan component, since the first gauge correction to a diagonal tuple is off-diagonal. Smoothness, homogeneity, and the inverse function theorem on the compact root-separated cone therefore give

$$
z'=z+O(|Y|^2/R),\qquad
Y'=M(z)Y+O(|Y|^2/R).
\tag{6}
$$

The statements include any fixed finite number of normalized parameter derivatives. In oscillator variables $t=R^{1/2}Y$ this becomes

$$
z'-z=O(R^{-2}\operatorname{poly}(t)),\qquad
t'=M(z)t+O(R^{-3/2}\operatorname{poly}(t)).
\tag{7}
$$

The residual gauge rotation and the exact half-density ratio, after removing the leading linear unitary associated with $M$, differ from their leading values by $O(R^{-3/2}\operatorname{poly}(t))$.

At a commuting internal tuple, the covariant outer section is exactly the product of the two outer root vacua, with their actual separation vectors. This is the root-by-root identity proved in [covariant channel diagonal form](covariant-channel-diagonal-form.md). Multiplying by the scalar SU(2) child vacuum supplies the third root vacuum. Under the leading linear unitary above, the product equals the regular three-singleton vacuum, including its equivariant fermion vector and positive phase. Replacing the covariant outer line by the scalar-center line would destroy this identity at a fixed nonzero ratio $|x|/|y|$.

In the nested embedding the internal tuple also contains its child fast displacement. This changes the normalized outer parameter by $O(R^{-3/2}t_{12})$. The established finite Schwartz-seminorm parameter bounds for the covariant section control that change. Taylor expansion of (7), the half-density and fermion factors, and the known fast sections thus proves, for an annular slow coefficient supported strictly inside this overlap,

$$
\boxed{
\|(J_{21}J_2-J_{111})f\|
\le C\bigl(R^{-3/2}\|f\|+R^{-2}\|\nabla_z f\|\bigr).
}
\tag{8}
$$

Both sides are compared as actual physical vectors, using the exact coordinate pullbacks. The slow displacement in (7) is handled by the fundamental theorem of calculus in $H^1$; it cannot be estimated in operator norm on unrestricted $L^2$ inputs. Fast polynomial factors are integrable against the uniformly controlled sections. Remote compact fast cutoffs contribute arbitrarily high inverse powers. Differentiating the coefficient kernels once in a slow variable adds $R^{-1}$ to these bounds; dimensionless radial differentiation preserves their powers. Constants in (8) are not uniform as $c\downarrow0$.

In particular, the two retained channels have an order-one overlap: on escaping bounded-frequency packets, $J_{111}^*J_{21}J_2$ tends to the identity. This is compatible with a coisometric physical identification built using a squared partition. It rules out treating the two copies as asymptotically orthogonal channel ranges.

## Why the SU(2) compactness criterion does not glue

The SU(2) proof uses compactness of

$$
\bigl((H-z_0)^{-1}I-I(K-z_0)^{-1}\bigr)a.
\tag{9}
$$

Applying (9) separately to conically cut channel identifications is too strong even when the actual and reference Hamiltonians are exactly equal.

To see this, let $K=-\Delta/2$ on $\mathbb R^{18}$, $R_0=(K+1)^{-1}$, and let $\theta$ be a smooth degree-zero conic cutoff near an exterior ray $\omega$. Suppose $b=\nabla\theta(\omega)\ne0$. Since $\theta$ is homogeneous, $b\cdot\omega=0$. Choose $p$ with both $b\cdot p\ne0$ and $\omega\cdot p\ne0$, and use normalized packets

$$
v_R(z)=L_R^{-9}\phi((z-R\omega)/L_R)e^{ip\cdot z},
\qquad L_R=R^{1/2},\qquad \phi\in C_c^\infty.
\tag{10}
$$

They converge weakly to zero. The exact resolvent commutator identity and the free Fourier multiplier give

$$
(R_0\theta-\theta R_0)a v_R
=i\,\frac{(b\cdot p)(\omega\cdot p)}
{(1+|p|^2/2)^2}v_R+o_{L^2}(1),
\tag{11}
$$

up to the immaterial sign set by the commutator convention. One can obtain the error directly from $[K,\theta]=-\nabla\theta\cdot\nabla-\Delta\theta/2$: coefficient variation costs $L_R/R$, envelope derivatives cost $L_R^{-1}$, and the resolvent multiplier is smooth at $p$. The leading norm in (11) is nonzero. Therefore (9) is not compact for $I=\theta$.

Nevertheless, for a real squared partition $\sum_j\theta_j^2=1$,

$$
\sum_j\theta_j a\theta_j=a.
\tag{12}
$$

The leading partition terms cancel exactly before taking norms. This example disproves the proposed channelwise compactness argument, not the existence of a suitable global conjugate operator. A direct-sum reference is still possible, but it must verify the aggregate commutator comparison rather than use (9) separately for its columns.

## Actual missing overlap estimate

The natural candidates on the overlap are

$$
A_{21}=J_{21}(A_2+a_y)J_{21}^*,\qquad
A_{111}=J_{111}(a_x+a_y)J_{111}^*,
\tag{13}
$$

with the appropriate inner cutoffs. Here $A_2$ is the actual adapted SU(2) generator. On the doubly retained subspace, (8) and its parameter bounds give

$$
\|(A_{21}-A_{111})J_{111}f_R\|
\le CR^{-1/2}\|f_R\|_{H^2_z}.
\tag{14}
$$

One dilation coefficient costs a factor $R$. On that subspace, $A_2+a_y$ is exactly the free total Jacobi dilation after the child embedding, so there is no surviving order-one transition mismatch.

Equation (14) is not yet the estimate required on arbitrary actual spectral vectors. A useful sufficient target, for a smooth physical overlap cutoff $\zeta$ and $\eta\in C_c^\infty((0,\infty))$, is

$$
\boxed{
\|\zeta\,1_{\rho>R}(A_{21}-A_{111})\eta(H_3)\|
\longrightarrow0,
}
\tag{15}
$$

together with the corresponding adjoint/domain control. A weaker direct target is compactness of the aggregate partition contribution to

$$
\eta(H_3)i[H_3,\sum_j\theta_jA_j\theta_j]\eta(H_3),
\tag{16}
$$

after the common principal generator has cancelled as in (12).

The unresolved part of (15) is explicit. Decompose an actual low-energy vector on the regular overlap into $J_{111}f+g$. The term $a_y$ in $A_{21}$ acts even on the internal child complement retained by $J_{21}^*$. An $R^{-1/2}$ complementary norm bound from the form gap, or an $R^{-1}$ bound for arbitrary resolvent data, does not control $R\partial_y$ on that component.

Compact spectral support does improve the undifferentiated bound. Let $P$ be the retained projection on this overlap, choose compatible annular cutoffs $\chi_R$, and set

$$
a_R=\|(1-P)\chi_RE_I(H_3)\|,
$$

where $I$ is compact. In the complementary reconstruction with $H_3+1$, the external source is $(1-P)\chi_R(H_3+1)E_I(H_3)$. Since $H_3+1$ commutes with $E_I(H_3)$, its norm is at most $C_Ia_R$. The local reconstruction and complementary gap therefore give, uniformly over the compatible cutoffs,

$$
a_R\le C_IR^{-3/2}+C_IR^{-1}a_R.
$$

Absorbing the last term proves $a_R=O(R^{-3/2})$, and the corresponding complementary form norm is $O(R^{-1})$. Thus the spectral complementary norm already has the desired power. Even when the complementary form estimate retains the free slow kinetic energy, it gives only $\|\nabla_zg_R\|=O(R^{-1})$; multiplying by the dilation coefficient $R$ leaves an order-one bound. This feedback does not establish a vanishing generator mismatch.

A sufficient stronger estimate is a retained $H^2_z$ bound and, after the outer extraction, a differentiated complementary reconstruction of the form

$$
\|J_{21}^*g_R\|+\|\nabla_yJ_{21}^*g_R\|
\le C_\eta R^{-3/2}\|\xi\|,
\qquad u=\eta(H_3)\xi.
\tag{17}
$$

The spectral feedback proves the norm part of (17), but the existing gap and charge-form reconstruction do not prove its derivative part. A direct proof of (16) may avoid this stronger operator-norm target by keeping both resolvents and the partition derivative together, as in the SU(2) proof. Neither route has been completed here. The known parameter regularity of the vacuum in (8) and the actual graph comparison are not regularity of the unknown complementary vector in (17).

## First-moment boundary

The continuous internal spectrum is not itself an obstruction to the final division step. Estimate (U1) in [threshold channel decay](threshold-channel-decay.md) applies to every self-adjoint internal $A\ge0$, without compact resolvent:

$$
\|r^{1/2}f\|\le C(1+E)
\|r^{5/2}[1-(1+E)(1+K)^{-1}]f\|.
\tag{18}
$$

Thus an actual cutoff-free $5/2$ residual would yield the outer first moment even for the full internal $H_2$. The older [all-order channel division](all-order-channel-division.md) hypothesis about finitely many discrete open channels is unnecessary for this first step.

With the present conic extraction, however, the internal cutoff contributes

$$
J_{21}^*[Q_\alpha,\tau_{\mathrm{int}}]\psi,
\qquad |B|\asymp\delta r,\qquad
\|[Q_\alpha,\tau_{\mathrm{int}}]\|\lesssim r^{-1}.
\tag{19}
$$

This boundary contains fully commuting escaping three-singleton states. Its quartic potential vanishes, and the unrestricted regular scalar extraction need not vanish. Multiplying (19) by $r^{5/2}$ would require control of $r^{3/2}$ times its retained amplitude, which is not provided by the energy or the local complementary gap. Estimating the separate channel sources by absolute values therefore does not close the first moment.

The [SU(2) continuous-channel](su2-continuous-channel.md) product LAP controls the decoupled $2+1$ resolvent, including zero internal energy, with weights in both internal and outer position. It maps positively weighted sources to negatively weighted solutions; it does not turn (19) into a positive spatial moment. The local transition (8) supplies the leading compatibility needed to cancel opposite partition sources, but an assembled actual channel equation or aggregate commutator estimate is still required.

The concrete next step is consequently (16), or the sufficient differentiated reconstruction (17), on the fixed regular overlap. A successful proof would need to retain the internal continuous child and use the matching covariant vacuum; it cannot treat the overlap as compact support or discard its regular scalar component.
