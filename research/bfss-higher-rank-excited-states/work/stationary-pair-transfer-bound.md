# Stationary pair-transfer bound

Date: 2026-10-14. Status: an abstract estimate for the direct third-order term and the ordered second-order history at a simple crossing. It distinguishes an operator bound from a bound on a localized packet. It does not establish the needed interaction representation for an unrestricted BFSS Cauchy space. The unit [ENTRY](../ENTRY.md) was read in full.

The motivating transfer is $D=(2,2,0)\to P=(0,0,4)$. The accepted coefficient calculations are [equilateral pair transfer](equilateral-pair-transfer.md), [complete equilateral transfer](complete-equilateral-transfer.md), and [higher-pair local comparison](higher-pair-local-comparison.md). No fiber coefficient is recomputed here. In a positive-Cauchy equation, an order-$h^3$ generator entry has a first Dyson prefactor $h^2$, whereas two order-$h^2$ entries have combined prefactor $h^2$.

## Direct term

Let $X,Y$ be Hilbert spaces, let $V\in C^3([-T,T];\mathcal B(X,Y))$, and suppose the real scalar phase obeys

$$
\phi'(s)=s g(s),\qquad |g(s)|\ge c>0,
\qquad V(0)=0.
\tag{1}
$$

Assume uniformly bounded phase derivatives through order four and amplitude derivatives through order three. The quotient

$$
F(s)=\frac{V(s)}{\phi'(s)}
\tag{2}
$$

extends smoothly through zero with uniformly bounded first two derivatives. On any subinterval $[a,b]\subset[-T,T]$, integration by parts is the exact operator identity

$$
\boxed{
h^2\int_a^b e^{i\phi(s)/h}V(s)\,ds
=\frac{h^3}{i}\left[e^{i\phi(s)/h}F(s)\right]_a^b
-\frac{h^3}{i}\int_a^b e^{i\phi(s)/h}F'(s)\,ds.
}
\tag{3}
$$

The right side has operator norm $O(h^3)$ using only the endpoint values and the total variation of $F$. There is no $h^{5/2}$ stationary contribution, since the amplitude vanishes at the critical point. A generally nonzero $h^3$ boundary term remains. Thus the undressed direct transfer is $O(h^3)$, while dropping its boundary term would change the coefficient at that order.

After that exact boundary term is matched, the remainder in (3) is $O(h^{7/2})$. One can prove the needed Banach-valued Fresnel estimate by separating $|s|\le\sqrt h$ and integrating by parts on its complement:

$$
\left\|\int_a^b e^{i\phi(s)/h}B(s)\,ds\right\|
\le C\sqrt h\left(\|B\|_\infty+\int_a^b\|B'(s)\|\,ds\right).
\tag{4}
$$

This requires the simple stationary-point bounds on the interval and remains valid for truncated intervals. Applying (4) to $B=F'$ proves the claim. On $[-\rho,\rho]$, with $\rho\gg\sqrt h$, truncating the leading full-line stationary formula produces an additional $O(h^4/\rho)$ after the prefactors in (3); this is smaller than $h^{7/2}$. The norm bound itself does not require replacing the finite interval by a full line.

Shrinking masks need separate bookkeeping. If a smooth mask varies at scale $\rho$, bounded total variation of the masked quotient still proves $O(h^3)$ by (3). Its higher derivatives need not be uniform, so the improved $O(h^{7/2})$ remainder cannot be inferred from unmasked derivative bounds alone.

## Transverse localization

Vanishing only at one central phase point is weaker than (1) as an operator statement. For example, in a commuting transverse parameter $z$, take

$$
\phi(s,z)=\frac\alpha2s^2+b(z)s,
\qquad V(s,z)=sV_1(z),\qquad \alpha\ne0.
\tag{5}
$$

The stationary point is $s_*=-b(z)/\alpha$, where $V(s_*,z)=-b(z)V_1(z)/\alpha$. Its full-line integral is

$$
\int_{\mathbb R}e^{i\phi(s,z)/h}s\,ds
=-\frac{b(z)}\alpha
\sqrt{\frac{2\pi h}{|\alpha|}}
e^{i\pi\operatorname{sgn}(\alpha)/4}
e^{-ib(z)^2/(2\alpha h)},
\tag{6}
$$

with the usual oscillatory interpretation. On a fixed phase neighborhood permitting $b(z)=O(1)$, the direct Dyson term can therefore be $O(h^{5/2})$ even though $V(0,z)=0$.

More generally, when the amplitude at the actual stationary point is $O(\delta_h)$ in the indicated graph norm, the sufficient bound is

$$
\boxed{
\|\text{direct third-order transfer}\|
\le C\bigl(h^3+h^{5/2}\delta_h\bigr).
}
\tag{7}
$$

A width-$\sqrt h$ family gives $O(h^3)$, provided its weighted norms and the differentiated interaction amplitudes are controlled. A bound in such a graph is not automatically an $L^2$ operator bound on an arbitrary Cauchy error. In particular, a finite-dimensional source restriction by itself supplies no factor $\sqrt h$ in (7).

## Operator division

There is a stronger route that avoids packet stationary phase for the direct term. Let $U_j(s,t)$ be exact unitary diagonal propagators for $ih\partial_su=C_j(s)u$, including the complete within-block transport. Suppose a bounded microlocal operator $S(s)$, with bounded derivative, obeys

$$
V(s)=C_P(s)S(s)-S(s)C_D(s)+hR(s),
\qquad \|R(s)\|\le C.
\tag{8}
$$

Then

$$
\frac{d}{ds}\bigl[U_P(0,s)S(s)U_D(s,0)\bigr]
=U_P(0,s)
\left[S'(s)+\frac{i}{h}(C_PS-SC_D)\right]
U_D(s,0).
\tag{9}
$$

Integration of (9) proves

$$
\left\|h^2\int_a^bU_P(0,s)V(s)U_D(s,0)\,ds\right\|
\le Ch^3.
\tag{10}
$$

For scalar principal blocks, a smooth principal symbol vanishing on the entire simple gap hypersurface is divisible by that gap. Properly localized pseudodifferential quantization then gives (8), with its Weyl and subprincipal errors inside $hR$. Vanishing only on the codimension-two equilateral locus does not by itself give divisibility by the full direct $P-D$ gap. This distinction must be checked before applying (10) to the complete decorated transfer block.

## Ordered history

Consider the two-time interaction integral

$$
I_h=\int_{-\rho<s_1<s_2<\rho}
e^{i\Phi(s_1,s_2)/h}A_h(s_2,s_1)\,ds_1ds_2,
\tag{11}
$$

where $A_h$ is a bounded $C^1$ operator-valued amplitude. Suppose $\nabla\Phi(0)=0$ and its Hessian is uniformly positive definite, or uniformly negative definite, on a sufficiently small fixed neighborhood. Then

$$
\boxed{
\|I_h\|\le Ch
\left(\|A_h\|_\infty+
\rho\|\nabla A_h\|_\infty\right),
\qquad 0<\rho\le T.
}
\tag{12}
$$

Here the phase has uniformly bounded third derivatives. No commutativity between the matrix factors making up $A_h$ is needed.

For a direct proof, first use the area bound if $\rho\le\sqrt h$. Otherwise remove the disk $|s|\le\sqrt h$, whose contribution is $O(h)$. On its complement put

$$
q(s)=s\cdot\nabla\Phi(s),\qquad
V(s)=\frac{s}{q(s)}.
\tag{13}
$$

Definiteness gives $|q(s)|\ge c|s|^2$, $|V(s)|\le C/|s|$, and $|\operatorname{div}V(s)|\le C/|s|$. In the exactly quadratic case $\operatorname{div}V=0$. Since $V\cdot\nabla e^{i\Phi/h}=(i/h)e^{i\Phi/h}$, one integration by parts gives the bound. The vector field is tangent to the time-ordering boundary $s_1=s_2$, so that boundary contributes nothing. The inner circle and the two outer interval edges have bounded flux integrals. The remaining volume bounds use the integrability of $|s|^{-1}$ in two dimensions.

The equilateral histories have quadratic part

$$
\Phi(s_1,s_2)=\frac\alpha2(s_1^2+s_2^2),
\qquad \alpha\ne0.
\tag{14}
$$

Thus they satisfy the definite-Hessian hypothesis. Multiplication by the two Dyson factors of size $h$ gives an $O(h^3)$ history. The estimate remains uniform with amplitude derivatives of size $O(\rho^{-1})$. Merely bounded amplitudes without derivative control would not justify it.

For packet offsets $\sqrt h\,b\cdot s$, the same proof removes a disk of radius $C\sqrt h(1+|b|)$ instead. It gives a bound of the form $Ch(1+|b|^2)$ on the indicated amplitude seminorms. This is sufficient on uniformly bounded offset sets, or after the corresponding fixed weighted packet estimate. Such a graph bound again should not be called an unrestricted $L^2$ operator bound.

## Fresnel remainder

With fixed endpoints, smooth operator amplitudes, and a nondegenerate definite phase, the local stationary expansion of (11) has leading size $h$ and error $O(h^{3/2})$, including the stationary boundary at $s_1=s_2$. It can be obtained by a boundary-preserving quadratic normal coordinate: the tangential direction gives a full Fresnel integral and the inward normal gives a half Fresnel integral. The differentiated amplitude must be uniformly bounded in the operator or graph norm being asserted.

When the two complementary histories have the same leading ordered tensor, their leading domains fill the full two-time plane. For (14) their scalar factor is

$$
\left(\int_{\mathbb R}e^{i\alpha s^2/(2h)}\,ds\right)^2
=\frac{2\pi i h}{\alpha}.
\tag{15}
$$

No such domain-completion identity is needed for the norm bound (12). It is needed when identifying the leading full-plane coefficient from the two ordered histories.

If endpoints instead shrink with $\sqrt h\ll\rho\ll1$, then

$$
\int_{-\rho}^{\rho}e^{i\alpha s^2/(2h)}\,ds
=\sqrt{\frac{2\pi h}{|\alpha|}}
e^{i\pi\operatorname{sgn}(\alpha)/4}
+O(h/\rho).
\tag{16}
$$

Consequently the finite-square replacement in (15) has error $O(h^{3/2}/\rho+h^2/\rho^2)$. After the two Dyson factors this becomes $O(h^{7/2}/\rho+h^4/\rho^2)$. It is still $o(h^3)$ when $\rho\gg\sqrt h$, but it is not the fixed-endpoint $O(h^{7/2})$ rate. Matched endpoint expansions can remove the displayed tail terms; deleting them without that matching cannot.

Definiteness is material for this simple statement. Two individually simple crossings with opposite slopes can have a degenerate phase on the time-ordering boundary. For example,

$$
\int_{0<s_1<s_2<T}e^{i(s_1^2-s_2^2)/(2h)}\,ds_1ds_2
=-\frac{ih}{2}\log(1/h)+O(h).
\tag{17}
$$

The actual same-sign geometry (14) avoids this issue.

## Complete evolution

For an upper bound, the rest of the Dyson series is inexpensive once the full occupation-diagonal dynamics has been removed exactly. Suppose its interaction generator on a fixed interval has the bounded-operator form

$$
\mathcal V_h(s)=hV_2^{\mathrm I}(s)+h^2V_3^{\mathrm I}(s)
+h^3R_h^{\mathrm I}(s),
\qquad
\|V_2^{\mathrm I}\|+\|V_3^{\mathrm I}\|+\|R_h^{\mathrm I}\|\le C.
$$

Assume the direct $P-D$ block of $V_2$ is zero. Its first Dyson action then has no such transfer. The direct $V_3$ action is $O(h^3)$ under the direct-term hypotheses above. The two-$V_2$ contribution is $O(h^3)$ by (12), and every mixed second action has a prefactor at least $h^3$. The sum of three and more actions is $O(h^3)$ by the ordinary norm-convergent Dyson bound. The $h^3R_h^{\mathrm I}$ term also costs only $O(h^3)$. Thus these assumptions prove the complete interaction transfer bound $\|T_{PD,h}\|\le Ch^3$ without claiming a sharper remainder for each higher history.

Fixed endpoint maps of the form $I+h^2S_2+h^3S_3+O(h^4)$ preserve this upper bound if $(S_2)_{PD}=0$ and their coefficients are bounded. A shrinking endpoint scheme has to verify the corresponding blockwise bounds: the conservative full-matrix estimate $S_3=O(\rho^{-3})$ does not itself imply an $O(h^3)$ endpoint contribution. Either use fixed endpoints, retain the actual divided direct coefficient in (3), or prove the improved $P-D$ endpoint block estimate before using the shrinking scheme.

## Earlier error

If the actual positive-Cauchy transfer obeys $\|T_{PD,h}\|\le Ch^3$ on the normed class containing an earlier error $e_h$, then

$$
\|e_h\|=O(h^{11/8})
\quad\Longrightarrow\quad
\|T_{PD,h}e_h\|=O(h^{35/8})
=O(h^{13/3+1/24}).
\tag{18}
$$

The margin relative to $h^{13/3}$ is only $h^{1/24}$. If (7) is the available estimate with $\delta_h=h^a$, the extra term has exponent $31/8+a$, and it is smaller than $h^{13/3}$ only for $a>11/24$.

A fixed normalized detector can require less than a full transfer-operator bound. It suffices to prove

$$
\|T_{PD,h}^*\xi_h\|\le Ch^3,
\qquad \|\xi_h\|=1,
\tag{19}
$$

on its known backward-propagated packet family. Cauchy--Schwarz then bounds $|\langle\xi_h,T_{PD,h}e_h\rangle|$ by $Ch^3\|e_h\|$, with no weighted localization hypothesis on $e_h$ itself. This is a detector-row estimate, not a full $P\leftarrow D$ operator estimate.

The remaining application requirements are therefore explicit: retain the actual positive-Cauchy source and endpoint maps; place the two ordered histories in an interaction representation with the stated amplitude bounds; and establish either complete-gap divisibility for the direct term, an adequate localized operator class, or the adjoint detector estimate (19). The accepted central fiber zero alone does not supply all three requirements.
