# Intrinsic binary channel comparison

## Scope

This note gives a finite-order comparison of an axial binary target with one global intrinsic target. The comparison uses the actual gauge map, including its half-density and full fermion action, and cancels its leading normal outputs by finite fast inverses. It is suitable for smooth shell tests with a fixed finite Sobolev norm. It does not upgrade the earlier $H^1$ interface without loss of test derivatives.

The additional nonlinear angular comparison has error $O_N(R^{-7/2})$ on the packet class specified below. Consequently it is smaller than $o(R^{-1-p/2})$ for every fixed $4<p<5$. Combining this comparison with [the expanding-child charge parametrix](binary-expanding-charge-parametrix.md), including its exact moving coefficient class, ordinary-child graph estimate and smooth adjoint-row convention, gives a global intrinsic weak equation with an $H^8$ test norm. The input lifts remain row-dependent; the output target is common.

At the level of local differential coefficients, the comparison leaves the child cubic commutator in [the cubic factorization](binary-cubic-charge-factorization.md) unchanged. A change of the retained center coordinate can add a closed center term of the form $R^{-3}b^{ij}(\omega)\theta(\Gamma^iv)p_{c,j}$. This note bounds that term but does not claim that the fixed-axis center coefficient is numerically unchanged in intrinsic coordinates.

The entry [ENTRY.md](../ENTRY.md) was reread in full. Only this unit was used; the forum is closed and there is no partner. The Markdown style skill is used. The following is a new finite-order derivation, pending independent review.

## Packet and domain

Fix the rank, a dyadic center shell $|c|\asymp R$, and a sufficiently small fixed tube parameter $\delta$. The child cutoff is supported in $|U|\le 2\delta R$, with a larger fixed physical tube available around it. Write

$$
u_R(c,U)=\Omega_{c,L}(U)\varphi_R(c),\qquad
L=\delta R,\qquad
\varphi_R(c)=R^{-9/2}\varphi(c/R).
\tag{1}
$$

$\Omega_{c,L}$ may include the normalized anisotropic dilation from the cubic note. The child is an actual common zero mode before this cutoff and dilation. All center Clifford components are retained.

The finite coordinate Taylor estimate uses the following norms, uniformly on the cutoff family:

$$
\begin{aligned}
&\|\Omega_{c,L}\|+\||U|\Omega_{c,L}\|
 +\||U|^2\Omega_{c,L}\|
 +\|p_U\Omega_{c,L}\|+\||U|p_U\Omega_{c,L}\|,\\
&\|p_U^2\Omega_{c,L}\|,
\qquad \|\mathcal Z^2\Omega_{c,L}\|,
\qquad \|\mathcal Zp_U\Omega_{c,L}\|.
\end{aligned}
\tag{2}
$$

Here $\mathcal Z$ denotes the finite collection of ordinary first child kinetic and curvature graph operators actually generated when a complete slow charge acts on a fixed slow Clifford coefficient. It is not a replacement of the child charge by a scalar momentum. The last two norms mean the corresponding finite sums of ordered graph words, including coefficient derivatives. They are supplied by equations (5)–(10) of [the expanding-child parametrix](binary-expanding-charge-parametrix.md#actual-child-graph), with $s=p/2$. That estimate assigns cost $1$ to a coordinate and cost $1/2$ to a momentum or curvature letter. Every norm in (2) has cost at most two and is therefore uniformly bounded because $s>2$. This uses the proved ordinary-child graph estimate, rather than inferring derivative norms merely from a fourth position moment.

The already established third and fourth position moments give the first line, including $|U|p_U\Omega\in L^2$. The centered coordinate-shift Taylor remainder needs the second ordinary derivative in (2); this is precisely where a first-order charge-domain assertion alone would be insufficient.

For a finite $p$th moment, $4<p<5$, the child cutoff error satisfies

$$
\|Q_{M,\alpha}\Omega_L\|=o(R^{-1-p/2}).
\tag{3}
$$

Higher center derivatives of the explicit dilation or moving cutoff are taken before estimating them. Factors such as $A^2\Omega_L$ need not have an uncut uniform norm: on this compact support, $\|A^2\Omega_L\|\le C(R^2\|p_U^2\Omega_L\|+R\|p_U\Omega_L\|+\|\Omega_L\|)$, and the accompanying differentiated dilation coefficients supply additional inverse powers of $R$.

## Global reference

Use the intrinsic slice $c\cdot z=0$. Its fast bosonic coordinates are sections of the bundle $c^\perp\otimes\mathbb C^M$ over $\mathbb R^9\setminus\{0\}$; no global tangent frame on $S^8$ is selected.

Let $J_c$ be the central Gaussian and sea. The central vacuum line has a global Spin(9)-equivariant phase because its Spin(8) stabilizer has no nontrivial continuous character. Its first child jet is common to all selected charges: a perturbation in a single child coordinate is a commuting perturbation, and linearity determines the complete first derivative. Equivalently, it can be written with the physical central fast Hamiltonian as

$$
J_1(c,U)
=-\left(H_f^c\big|_{Q_c}\right)^{-1}
 Q_c\,(D_UH_f^c)J_c,
\qquad J_c^*J_1=0.
\tag{4}
$$

The formula is a first jet, not a substitution of a commuting Hamiltonian at nonzero $U$. It has total fast occupation two and norm $O_N(|U|/R)$. Define

$$
J_{\mathrm{ref}}(c,U)
=\frac{J_c+J_1(c,U)}{\|J_c+J_1(c,U)\|}.
\tag{5}
$$

This is global, residual-gauge-equivariant, fast-even, and independent of a selected spinor. Its normalization is uniformly smooth on a sufficiently small fixed tube. The full slow Clifford module is tensored with this fast column.

Changing a local tangent frame acts on (4)–(5) by its exact bundle unitary. The associated connection is part of the pulled-back charge. It is not an additional error term. At a chosen point the tangent frame can be parallel, so its Spin(8) connection vanishes there. In another frame the connection and the derivative of the component expression for $J_1$ transform together. Dropping one of those terms would create a spurious $O(U/R^2)$ charge source. The central Spin(8) generator annihilates $J_c$; its action on $J_1$ is retained covariantly.

## Exact chart identification

Use the actual gauge maps from [the full-angle channel construction](binary-effective-channel-transport.md#全角向粘合). The inversion is only in the separated cross-color directions. On the intrinsic slice its leading matrix is $K_c=r^2I-c\cdot U$, uniformly invertible on the fixed tube. No child eigenvalue difference is inverted.

The comparison first applies the **exact linear fast-coordinate change at the full slow background** $b=(c,U)$, together with its positive density factor and the induced fermion/sea identification. Only after this identification does one use the nonlinear estimates

$$
h=O_N(z/R),\qquad
\delta U,\delta c=O_N(z^2/R),\qquad
\delta z=O_N(z^3/R^2).
\tag{6}
$$

Matching only the central fast frames at $U=0$ would not justify (6): it can leave an uncanceled $O(U/R)$ first-jet difference. Every derivative of the full-$b$ linear identification belongs to the exact transformed charge and is kept there.

Choose the initial child support and the physical fast cutoff with fixed margins inside a larger tube. The implicit coordinate flows then remain in that larger tube, and their Jacobians and the finite derivatives used below are uniformly bounded. The Taylor argument is consequently an ordinary Sobolev Taylor argument along actual diffeomorphisms, not an evaluation of a wavefunction at formally shifted coordinates. The Gaussian tail outside a smaller fast region is exponentially small, or can be made smaller than any prescribed inverse power by the available fast graph cutoff estimates.

## Target Taylor term

Put $x=R^{1/2}z$. After the identification above, the leading additional target terms have the following structure:

$$
\begin{aligned}
\delta J\,f
={}&R^{-3/2}\mathsf S_1(x)J_{\mathrm{ref}}f
 +R^{-2}\sum_a\mathsf W_a(x)J_{\mathrm{ref}}p_{U,a}f\\
&+R^{-2}\sum_i\mathsf W_{c,i}(x)J_{\mathrm{ref}}p_{c,i}f
 +\mathcal R f.
\end{aligned}
\tag{7}
$$

The coefficients depend smoothly on the finite chart overlap and the center direction, with fixed-rank bounds.

* $\mathsf S_1$ is linear in $x$ and contains one fast and one slow fermion. It is fast-odd, so its vacuum component vanishes identically.
* $\mathsf W_a$ is quadratic in $x$. Its central Gaussian mean is zero for a traceless child direction. At scalar children, equivariance under $U(M)$ forces the mean child matrix before traceless projection to be a scalar multiple of the identity. This argument does not remove the center mean.
* The center term is retained as a differential operator. It is not estimated by moving its derivative onto the actual parent state.

For $f=\Omega_{c,L}D_\alpha\varphi_R$, the center term costs $O_N(R^{-4})\|\varphi\|_{H^2}$. In particular, its derivative of $D_\alpha\varphi_R$ is a legitimate second test derivative here. This is why the present comparison has a larger test norm than the old $H^1$ statement.

The needed remainder bounds follow directly from (6), the Gaussian moments, and the uniformly bounded coordinate-flow Jacobians:

$$
\begin{array}{c|c}
\text{term before inserting }f=\Omega_{c,L}D_\alpha\varphi_R
&\text{bound}\\ \hline
\text{first noncentral correction to spin mixing}
&C_NR^{-5/2}\||U|f\|\\
\text{noncentral child-shift coefficient or mean}
&C_NR^{-3}\||U|p_Uf\|\\
\text{half-density, quadratic spin rotation, nonlinear fast shift}
&C_NR^{-3}\|f\|\\
\text{quadratic Taylor remainder of the child flow}
&C_NR^{-4}\|p_U^2f\|.
\end{array}
\tag{8}
$$

For example, $(\delta U)^2p_U^2$ has Gaussian size $R^{-4}p_U^2$, while $\delta z\,p_zJ_c$ has size $R^{-3}$. The correction to the child Gaussian mean is $O_N(U/R^3)$, because its constant traceless part is zero and its dependence on $U/R$ is smooth. Mixed coordinate-flow terms are smaller than the entries displayed in (8).

On (2), the remainder of the target comparison is therefore

$$
O_N(R^{-7/2})\|\varphi\|_{H^m},
\tag{9}
$$

with a fixed finite $m$; taking $m=8$ is sufficient for the finite compositions considered here. At a linear child cutoff, the cutoff error (3) is kept separately.

The existing selected-vacuum/reference difference begins at $O(U^2/R^2)$. Its quadratic normal target correction is a separate same-chart construction; (7) does not replace it. Equation (9) concerns the additional nonlinear gauge/chart difference after that common-target matching and the exact full-background linear fast identification.

## Finite normal correction

Let $P_\alpha$ be the actual selected fast vacuum in the axial chart, $Q_\alpha^f=1-P_\alpha$, and

$$
e_\alpha=(E_\alpha|_{Q_\alpha^f})^{-1}Q_\alpha^f,
\qquad \|e_\alpha\|_{\mathcal X_j\to\mathcal X_{j+1}}
\le C_NR^{-1/2}.
\tag{10}
$$

The notation $Q_\alpha^f$ is a fast projection, not a supercharge. The inverse is the actual moving fast inverse, with the complete residual Gauss equivariance. It is not a child resolvent or an inverse of the complete slow charge.

Let $r_s$ and $r_u$ be the $Q_\alpha^f$ parts of the first and second terms of (7), applied to $\Omega_{c,L}D_\alpha\varphi_R$. Then

$$
\|r_s\|_{\mathcal X_j}=O_N(R^{-5/2}),\qquad
\|r_u\|_{\mathcal X_j}=O_N(R^{-3})
\tag{11}
$$

with the corresponding child graph norms and test norms understood. Subtracting the $P_\alpha$ component of $r_u$ changes the target only by the $O(R^{-4}|U|p_U\Omega_{c,L})$ term already retained in (8).

For the sign of target change being made, add the following correction with that same sign:

$$
\begin{aligned}
w_s&=e_\alpha r_s
 -e_\alpha Q_\alpha^f s_\alpha e_\alpha r_s,\\
w_u&=e_\alpha r_u.
\end{aligned}
\tag{12}
$$

Since $E_\alpha e_\alpha=Q_\alpha^f$, the first term of $w_s$ produces the desired spin-mixing target, and its second term cancels the leading normal slow return. The remaining normal term has size

$$
C_NR^{-7/2}
\bigl(\|\mathcal Z^2\Omega_{c,L}\|
      +\|\mathcal Zp_U\Omega_{c,L}\|
      +\text{lower graph norms}\bigr)
\|\varphi\|_{H^m}.
\tag{13}
$$

The actual differentiated inverse is used when a slow charge acts in (12); its parameter derivative gains a further $R^{-1}$ relative to $e_\alpha$. No inverse output is assumed to remain a polynomial excitation.

There is no new retained cubic coefficient. The first term of $w_s$ is fast-even and normal. Its retained slow return uses $P_\alpha s_\alpha Q_\alpha^f$, which is the differentiated-vacuum row of size $O_N(R^{-1})$; it does not differentiate an arbitrary input as an unrestricted slow charge. The even interaction row has the same size. Both therefore start at $R^{-4}$. The second term of $w_s$ and the term $w_u$ are fast-odd, so the even retained rows vanish. Their first possible retained reconstructed-derivative return is $O_N(R^{-5})$ with at most second child graph norms. These parity statements concern the complete fast/slow Clifford module.

The finite slow and fast cutoffs are inserted with the original physical order and fixed margins. All constructions are equivariant. No normal response is declared to be a separate child singlet.

## Pointwise coefficient comparison

A fixed-axis coefficient at $c=re$ cannot be promoted to a coefficient at a tilted $c$ merely by rotating the selected spinor. The required comparison is a coordinate-chain-rule calculation.

Fix an arbitrary point $c_0=re_0$ and compare the intrinsic slice, whose axis is $\omega(c)=c/|c|$, with the chart having constant axis $e_0$. The position gauge map is the identity at $c_0$. Its **slow jet is not zero**. Differentiating the actual maps gives, at that point,

$$
\partial_c h=O_N(z/R^2),\qquad
\partial_c\delta U=O_N(z^2/R^2),\qquad
\partial_c\delta c=O_N(z^2/R^2).
\tag{14}
$$

These derivatives must act on the full coordinate, fermion and half-density pullback. Their extra normal charge coefficients have sizes $R^{-5/2}$ and $R^{-3}p_U$, respectively, with exactly the fast-odd and centered fast-even structures in (7). Applying (12), now to these connection sources rather than a finite-overlap target difference, removes them with the same $O(R^{-7/2})$ graph remainder. Their retained feedback again begins at $R^{-4}$.

The mean center shear gives the closed term $R^{-3}b^{ij}(\omega)\theta(\Gamma^iv)p_{c,j}$. On shell tests it costs $R^{-4}$. The leading mean traceless-child shear is zero. Its first noncentral correction, after the extra axis derivative, is $O_N(R^{-4}U)p_U$, controlled by the first line of (2).

The full-background linear fast map is still exact in this calculation. Its derivative and the component derivative of its Gaussian/sea are transformed together. One may choose a parallel tangent frame at $c_0$ to remove a pure Spin(8) frame connection. This does **not** remove the $U$-dependent linear-coordinate generator: the term $[h,U_a]$ in the gauge change gives a genuine generator of size $U/R^2$. Its retained expectation against the first child jet could a priori have size $U^2/R^3$. It needs the following cancellation.

Let $\mathcal L(c,U)$ denote the full-background linear fast identification, and $K_i=\mathcal L^*\partial_{c_i}\mathcal L$ its anti-Hermitian connection generator after the central identification. For a normalized Gaussian and sea its retained connection is

$$
\gamma_i(c,U)=-i\langle\Omega(c,U),K_i(c,U)\Omega(c,U)\rangle.
\tag{14a}
$$

It is the sum of connected single traces. For the bosonic coordinate generator with infinitesimal matrix $D_i$, differentiating the half-density cancels the real scalar Gaussian contraction. The surviving Berry term has the form $\operatorname{Tr}(D_i^{\mathsf T}I Z)$, with the Gaussian phase $I$ and position covariance $Z$. For the sea, an infinitesimal orthogonal generator $W_i$ has Clifford lift $\theta_f^{\mathsf T}W_i\theta_f/2$, and (14a) is $-\operatorname{Tr}(W_iJ_f)/4$. These formulas include the density/normalization terms; retaining an uncentered product of traces would not be the same connection.

This complete connection vanishes on commuting child tuples. Diagonalize such a tuple. On each singleton-to-child eigenline the normalized Gaussian is real in either slice, and a real coordinate change with its positive half-density has zero Berry expectation. The physical sea has eight occupied and eight unoccupied modes: its normal-ordered color charge is zero. A spatial fast-frame change acts on the same physical Spin(9) vacuum line with the compatible zero-Berry phase. Off-diagonal color insertions have zero trace against this diagonal direct sum. Thus the two physical commuting-vacuum descriptions have zero relative connection in every center direction.

At the scalar color background, the homogeneous degree-two term of (14a) is therefore a finite sum

$$
R^{-3}\sum_{j,k}b_{i,jk}(\omega)\operatorname{Tr}_{\mathbb C^M}(U_jU_k).
\tag{14b}
$$

There is no noncentral color insertion because the differentiated coordinate is the relative center. Setting $U_j=t_jq$ for an arbitrary fixed nonzero Hermitian traceless $q$ shows that the symmetric part of $b_{i,jk}$ vanishes: (14b) is zero for every real vector $t$ by the commuting-background identity. The remaining antisymmetric part is a sum of $\operatorname{Tr}[U_j,U_k]$, hence is also zero. The complete quadratic retained linear-map connection consequently vanishes for noncommuting children as well.

This argument applies to the reference (5) at this order. After exact central identification the relative zeroth-order generator annihilates $J_c$; equivalently one can use a parallel central frame for this relative calculation. Thus an unknown second child jet could contribute only through matrix elements with $K_{i,0}J_c$, which are zero. The quadratic coefficient computed with $J_c+J_1$ agrees with that of a normalized exact selected Gaussian/sea. In particular one must combine $\langle J_1,K_{i,0}J_1\rangle$, the $K_{i,1}$ cross terms, and $\langle J_c,K_{i,2}J_c\rangle$ before asserting cancellation; annihilation of $J_c$ alone would not justify dropping the first of these terms.

Normal components of this connection remain in the exact transformed charge. In particular, the genuine $O(U/R^2)$ normal component is not claimed to satisfy (9) by itself. It is in the exact $R^{-1}\mathsf A_0(U/R)$ class of the expanding-child parametrix and is included in its five-term normal recurrence. Its first additional retained off-diagonal return is $R^{-4}UZ$: the superficially earlier even–even return with one fast inverse vanishes by parity. The cost-$3/2$ graph estimate bounds this retained term by $O(R^{-4})$. The finite normal remainder has the already proved $o(R^{-1-s})$ bound. The trace cancellation above removes its potentially nonclosed *direct* retained center-Clifford multiplier $U^2/R^3$. This is distinct from the closed center derivative caused by the mean coordinate shear.

Thus the fixed-ray **full slow jet**, the coordinate chain rule (14), and the finite normal cancellation establish that the intrinsic child cubic coefficient is the same commutator

$$
\frac1i[Q_{M,\alpha},A(\omega)].
\tag{15}
$$

The construction of $J_{\mathrm{ref}}$ is independent of a spinor choice. All sixteen retained target equations use this same column and the fixed laboratory Clifford module. No extra angular character of the vacuum line is introduced.

## Weak angular consequence

Equations (3), (19), (21), (24a), and (28)–(31) of [the expanding-child charge parametrix](binary-expanding-charge-parametrix.md) supply the local adjoint row, its complete retained remainder, the variable cutoff $L(c)=\delta_N|c|$, and the same-chart selected/reference correction. They use the same actual density conjugation and nested physical margins as above. The pointwise coordinate-chain-rule calculation identifies their cubic child coefficient with the intrinsic one. Equations (7)–(13) then put every local row into the same intrinsic target with additional error $O(R^{-7/2})\|\varphi\|_{H^8}$ and the explicit cutoff error (3). The full-background linear-map normal terms are handled by that same finite recurrence, as explained after (14b).

A finite smooth angular partition may now be used on this **common intrinsic target**. Its leading derivatives cancel because the partition sums to one. Multiplication by its fixed rescaled derivatives is bounded in $H^m$. The additional center term described after (14) is either retained as a closed center coefficient or bounded directly by $O(R^{-4})$ on the tests. There is no angular boundary at which an unestimated flux is discarded.

Use the smooth adjoint selected rows from that note, rather than treating a varying selected charge as self-adjoint. Its identity $\sum_aD(v_a)^*(v_{a\beta}\varphi)=D_\beta\varphi$ converts the common target back to the sixteen fixed laboratory rows without a connection loss.

Let $a(c)$ be the actual projection of a parent common zero mode onto $J_{\mathrm{ref}}\Omega_{c,L(c)}$ in the intrinsic physical identification. Writing $M_R$ for its mass on the fixed enlarged physical shell, the combined construction proves

$$
\boxed{
\|a\|_{L^2(\mathcal A_R)}\le C_N\sqrt{M_R},\qquad
\left|\langle a,D_\beta\varphi_R\rangle\right|
\le\varepsilon_R R^{-1-p/2}\sqrt{M_R}\,\|\varphi\|_{H^8},
\quad\varepsilon_R\longrightarrow0,
\quad\beta=1,\ldots,16.
}
\tag{16}
$$

This is a higher-test-derivative weak estimate with one actual common output channel and row-dependent physical test lifts. It is not an $H^1$ estimate, a pointwise radial flux statement, or a full asymptotic expansion. The smoothed-amplitude consequence is developed separately in [the amplitude note](binary-smoothed-channel-amplitude.md).

## Hamiltonian graph identity

For reference, the actual positive normal Hamiltonian provides a complementary, exact transition interface. On one common physical tube/domain put

$$
D_P=QHQ,\quad B_P=QHJ,\quad
\Gamma_P=J-D_P^{-1}B_P,\quad H\Gamma_P=JF_P.
\tag{17}
$$

For a second retained column $J'$ and projection $P'$, define $T_{P'P}=J'^*\Gamma_P$. Then

$$
\boxed{
\Gamma_P-\Gamma_{P'}T_{P'P}
=D_{P'}^{-1}Q'JF_P.
}
\tag{18}
$$

If $D_{P'}\ge c_NR$, its norm and charge/form bounds are respectively $C_NR^{-1}\|Q'JF_Pu\|$ and $C_NR^{-1/2}\|Q'JF_Pu\|$. The difference is proportional to the retained Hamiltonian residual, not simply to the vacuum-projection mismatch.

For an actual physical charge $\mathcal Q_\alpha$, set $a_{\alpha,P}=J^*\mathcal Q_\alpha\Gamma_P$ and $C_{\alpha,P}=Q\mathcal Q_\alpha J$. Commutation with the physical Hamiltonian gives the interior identity

$$
\mathcal Q_\alpha\Gamma_P
=\Gamma_Pa_{\alpha,P}+D_P^{-1}C_{\alpha,P}F_P.
\tag{19}
$$

Combining (18)–(19) gives

$$
a_{\alpha,P'}T_{P'P}-T_{P'P}a_{\alpha,P}
=\left[J'^*D_P^{-1}C_{\alpha,P}
 -C_{\alpha,P'}^*D_{P'}^{-1}Q'J\right]F_P.
\tag{20}
$$

These are exact common-core/form identities when the displayed compositions are defined. With slow Dirichlet boundaries, one uses localized graphs on nested interiors; the actual Agmon inverse from the transport note supplies explicit exponentially small collar terms. Neither a charge nor its derivative is silently assumed to preserve the Dirichlet boundary domain. Equations (18)–(20) alone do not estimate an unknown effective remainder or justify dropping derivatives in a coordinate transition.

## Remaining scope

The angular calculation and [the expanding-child parametrix](binary-expanding-charge-parametrix.md) together supply (16), with the physical density, variable child cutoff and finite tube margins matched as stated. The graph and local remainder inputs are supplied results, not outstanding assumptions. The pointwise chain rule and the connected-trace cancellation are essential: a formal rotation of the fixed-axis coefficient would not supply them. The construction does not produce a common physical input lift for all sixteen charges, a rank-uniform onset radius, a natural-shell capacity bound, or a positive spectral atom.
