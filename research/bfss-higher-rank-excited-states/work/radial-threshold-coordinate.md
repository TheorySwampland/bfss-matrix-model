# Radial threshold coordinate

Date: 2026-10-14. Batch: 044. Status: an exact coordinate and half-density calculation for the known scalar-center radial kinetic coefficient, and an exact covariance identity for the actual compact-source Schur response. The unit [ENTRY](../ENTRY.md) was read in full. The calculation does not supply the missing complete fixed-physical-momentum BFSS symbol expansion or a threshold continuation theorem. It has not been independently reviewed.

## Coefficient and coordinate

Let $r=|y|$ be the canonical nine-dimensional center radius and $d=\omega r$ the physical block separation, where

$$
\omega=\sqrt{3/2},\qquad
c=\frac3{2\omega^3}=\frac1\omega.
\tag{1}
$$

The actual scalar-center radial virtual kinetic symbol calculated in [binary vacuum coefficient](binary-vacuum-coefficient.md#radial-momentum-coefficient) is

$$
-\frac{3k^2}{d^3}=-2cr^{-3}k^2.
\tag{2}
$$

Here the physical radial momentum $k$ can stay in a fixed compact set. The fixed finite ordinary and child window admits only finitely many relative angular channels, so the angular momentum divided by $r$ is $O(r^{-1})$. This differs from the slowly varying annular profiles used in [positive threshold static virial](positive-threshold-static-virial.md), on which the whole contribution (2) has order $R^{-5}$.

Choose radii $R_0<R_1<R_2$ beyond the physical inner interface and a smooth radial cutoff $\chi$ which is zero on $r<R_1$ and one on $r>R_2$. Set

$$
v(r)=-c\chi(r)r^{-2},\qquad
K_{\rm out}=-\left(v\partial_r+\frac12\operatorname{div}(v e_r)\right),
\qquad
\operatorname{div}(v e_r)=v'+\frac8r v.
\tag{3}
$$

The vector field is smooth, bounded, and zero near the inner interface. Its complete flow defines an exactly unitary group $U_t=e^{tK_{\rm out}}$ on $L^2(r^8dr\,d\omega)$; it preserves the exterior Dirichlet form domain. It also acts boundedly, with bounded inverse, on every fixed polynomially weighted $H^1$ space used in the exterior construction. The radius and its transported value are comparable, and the flow and inverse have bounded first derivatives.

Where the flow remains in $\chi=1$, put

$$
\rho_t(r)=(r^3+3ct)^{1/3}.
$$

The exact transformation is

$$
\boxed{
(U_tf)(r,\omega)=\left(\frac{\rho_t(r)}r\right)^3
f(\rho_t(r),\omega).
}
\tag{4}
$$

Indeed $\rho_t'=r^2/\rho_t^2$, so its nine-dimensional Jacobian is $(\rho_t/r)^6$. The factor in (4) is its positive square root. After the radial half-density $u=r^4f$, the same unitary is

$$
\boxed{(\widetilde U_tu)(r)=\frac r{\rho_t(r)}u(\rho_t(r)).}
\tag{5}
$$

At $t=1$, the inverse coordinate is $s=r-cr^{-2}+O(r^{-5})$. Thus it agrees to the required order with the correction $s=r-1/(\omega r^2)$ found from the radial virtual coefficient. The cutoff is essential for a global unitary realization; the uncut vector field is incomplete at the origin.

## Exact commutator

Let $L_\ell=\ell(\ell+7)$ and $\Lambda_\ell=L_\ell+12=(\ell+3)(\ell+4)$. In the physical radial measure the free center operator is

$$
T_\ell=-\frac12\left(\partial_r^2+\frac8r\partial_r-\frac{L_\ell}{r^2}\right).
$$

On $\chi=1$, equation (3) gives

$$
K_{\rm out}=c(r^{-2}\partial_r+3r^{-3}),
$$

and direct differentiation gives

$$
[T_\ell,K_{\rm out}]
=c\left(2r^{-3}\partial_r^2+10r^{-4}\partial_r
+(L_\ell+18)r^{-5}\right).
\tag{6}
$$

In $L^2(dr)$ the corresponding formulas are

$$
\widetilde T_\ell=-\frac12\partial_r^2+\frac{\Lambda_\ell}{2r^2},
\qquad
\widetilde K_{\rm out}=c(r^{-2}\partial_r-r^{-3}),
$$

$$
\boxed{
[\widetilde T_\ell,\widetilde K_{\rm out}]
=2c\partial_r r^{-3}\partial_r
+c(\Lambda_\ell+6)r^{-5}.
}
\tag{7}
$$

The principal symbol of (7) is exactly (2). In particular the half-density terms cannot be omitted: the symmetric radial completion is $2c\partial_r r^{-3}\partial_r$, rather than $2cr^{-3}\partial_r^2$ alone.

The exact conjugation of the free operator can also be given without a formal series. Write $a_t(r)=\rho_t(r)^4/r^4$. On the same transported exterior region,

$$
\boxed{
\widetilde U_t\widetilde T_\ell\widetilde U_t^{-1}
=-\frac12\partial_r a_t\partial_r
+\frac{\Lambda_\ell}{2\rho_t^2}
-\frac{6ct\rho_t}{r^6}.
}
\tag{8}
$$

For a direct all-time check, put $j=\rho_t'=r^2/\rho_t^2$. The half-density conjugation has principal coefficient $-j^{-2}/2=-a_t/2$, first-derivative coefficient $j'/j^3=-a_t'/2$, and scalar kinetic term

$$
\frac14j^{-3}j''-\frac58j^{-4}(j')^2
=-\frac{6ct\rho_t}{r^6}.
$$

These are exact identities for the finite coordinate map, not just its linearization.

In the original radial measure this is

$$
U_tT_\ell U_t^{-1}
=-\frac1{2r^8}\partial_r(r^8a_t\partial_r)
+\frac{L_\ell}{2\rho_t^2}
-\frac{18ct}{\rho_t^2r^3}.
\tag{9}
$$

Both formulas differentiate at $t=0$ to $[K_{\rm out},T_\ell]$, with the sign needed to cancel (6). The free angular potential changes by

$$
\frac{\Lambda_\ell}{2\rho_t^2}
=\frac{\Lambda_\ell}{2r^2}-ct\Lambda_\ell r^{-5}+O(r^{-8}).
\tag{10}
$$

The separate flat half-density scalar in (8) begins with $-6ct r^{-5}$. No inverse-square indicial coefficient changes.

For an exact differential completion $A=[T,K_{\rm out}]$, differentiation of the unitary group gives the useful finite identity

$$
U_1(T+A)U_1^{-1}
=T+\int_0^1 t\,U_t[K_{\rm out},A]U_t^{-1}\,dt.
\tag{11}
$$

Outside the cutoff transition the last operator has second-, first-, and zero-order coefficient bounds $O(r^{-6})$, $O(r^{-7})$, and $O(r^{-8})$, respectively, for the fixed angular window. In particular it is smaller than $r^{-3}$ for physical $k$ in a compact set. If one starts with only the symmetric radial term

$$
A_{\rm rad}=2c\partial_r r^{-3}\partial_r
$$

in the flat radial measure, the corresponding formula is

$$
\widetilde U_1(\widetilde T_\ell+A_{\rm rad})\widetilde U_1^{-1}
=\widetilde T_\ell-c(\Lambda_\ell+6)r^{-5}+\mathcal R_6,
\tag{12}
$$

with those same later coefficient orders for $\mathcal R_6$. Equation (12) identifies the angular and half-density cost of removing that radial term. It does not identify the actual BFSS scalar coefficient at $r^{-5}$, which can have other contributions.

The cutoff also creates terms in its compact transition region. Every such term belongs to the exactly transformed operator and must be retained in a response calculation. Dropping it would change the problem.

## Complete change of channel coordinate

The finite child normalization from [positive threshold static virial](positive-threshold-static-virial.md#threshold-and-finite-window-normalization) can be given the same cutoff. Let

$$
m(r)=48\chi(r)d^{-3},\qquad
T(r)=(1+m(r))^{-1/2}I,
$$

and let $U_{\rm in}$ be the exponential of the cutoff, complete-window compression of the skew child dilation from that note. Then $T,T^{-1}$ are bounded positive multiplication operators, $U_{\rm in}$ is exactly unitary, and both equal the identity near the inner collar. They preserve the finite retained window with all multiplicities and lower open channels.

For the actual exterior Schur form $F_z=K_\Lambda-z+V_z$, define

$$
B=T U_{\rm in}^{-1}U_1^{-1},\qquad
\boxed{F'_z=B^*F_zB
=U_1U_{\rm in}T F_zT U_{\rm in}^{-1}U_1^{-1}.}
\tag{13}
$$

All transformations here are independent of $z$. They are bounded isomorphisms of the retained form domain and its fixed weighted versions. Consequently the exact form inverse obeys

$$
\boxed{(F'_z)^{-1}=B^{-1}F_z^{-1}(B^*)^{-1},
\qquad F_z^{-1}=B(F'_z)^{-1}B^*.}
\tag{14}
$$

This identity uses the actual nonlocal $V_z$, with its full complementary inverse. No replacement by a frozen denominator or local potential is made.

The established global weight gain is preserved. In the notation of the exterior construction, $B$ and its inverse act boundedly on every fixed $X_q$; their adjoints act boundedly on the corresponding form-dual $Y_q$. Therefore $B^*V_zB:X_q\to Y_{q+5/2}$ has the same gain. If

$$
V'_z=F'_z-(K_\Lambda-z),
$$

the remaining difference $B^*(K_\Lambda-z)B-(K_\Lambda-z)$ is local. Its second-order center coefficients are $O(r^{-3})$, first-order coefficients are $O(r^{-4})$, and its zeroth-order coefficients are $O(r^{-3})$ on the bounded child window and bounded energy set. Their required derivatives have the corresponding later orders. These estimates also hold through the fixed cutoff transition after enlarging their constants. The associated form consequently gains three weights and in particular preserves the known $5/2$ gain. The outer flow moves radial supports by a bounded $O(r^{-2})$ amount, while $T$ and $U_{\rm in}$ preserve them, so the established exponentially small separated-support estimates also persist. This gives global control of the transformed interaction at the previous strength; it does not promote a compact-momentum coefficient expansion to a global four-weight gain.

The effects of $T$ and $U_{\rm in}$ on center derivatives must still be counted at fixed physical momentum: their radial derivatives start at $r^{-4}$, giving terms of order $r^{-4}k$, while the angular derivative corrections start at $r^{-5}$ in the fixed angular window. The earlier slowly varying annular argument put both within smaller errors; it does not by itself establish the complete fixed-$k$ expansion. Also $[K_{\rm out},\log U_{\rm in}]$ starts at $r^{-6}$, so the order of the two unitary normalizations does not affect the coefficient (2).

Because $T$ is not unitary, a congruence of a linear operator pencil $H-z$ is $B^*HB-zB^*B$, not generally $H'-z$ in the original Hilbert metric. Equation (14), including its source factors, is the correct inverse statement. The exact Schur form was already energy-dependent.

## Compact response and conormal data

Let $S$ be any finite collection of retained form-dual source columns supported in the inner collar where $B=I$. Equation (14) implies the exact identity

$$
\boxed{S^*F_z^{-1}S=S^*(F'_z)^{-1}S.}
\tag{15}
$$

Thus the compact-source tail response in [positive threshold indicial form](positive-threshold-indicial-form.md#continuation-input-still-needed) is unchanged when its complete operator and source are expressed in these new coordinates. This holds first on the known physical resolvent set and then for the established outgoing boundary values by their weighted limits. The radial flow preserves their outgoing condition: $\rho_1-r=O(r^{-2})$, its derivative tends to one, and the amplitude in (5) tends to one. The leading open-channel outgoing amplitudes and free threshold powers are unchanged.

The same statement applies to a conormal map defined by the Green form. If $P_za$ is the original solution with boundary trace $a$, then $P'_za=B^{-1}P_za$ has the same trace. Choose the extension $e_b$ of a test trace inside the collar where $B=I$. The transformed pairing is

$$
F'_z[P'_za,e_b]=F_z[P_za,Be_b]=F_z[P_za,e_b].
\tag{16}
$$

This proves equality of the corresponding conormal response; it does not assume that a nonlocal Schur correction has an ordinary local normal derivative. It applies equally to a fixed augmented matching chart, since the inner coordinate and trace factors are untouched.

There is a source distinction in the full physical Feshbach formula. A compact physical source need not produce a compact retained source after complementary elimination. Write the exact physical block as

$$
H-z=\begin{pmatrix}A-z&b^*\\b&D-z\end{pmatrix},\qquad
R_Q(z)=(D-z)^{-1},\qquad
F_z=A-z-b^*R_Q(z)b.
$$

For a source column $s=(s_P,s_Q)$, the effective retained source is

$$
s_{\rm eff}(z)=s_P-b^*R_Q(z)s_Q.
\tag{17}
$$

It can have a decaying tail. Under (13), its correct transformed value is $B^*s_{\rm eff}(z)$; it cannot in general be left unchanged by an appeal to the original compact support.

Equivalently, use the full block change $\mathbb B=\operatorname{diag}(B,I_Q)$. Its congruence leaves the complementary inverse unchanged, produces exactly (13) as its Schur form, and is the identity on genuinely compact physical collar sources. The complete physical response decomposes as

$$
s^*(H-z)^{-1}s
=s_Q^*R_Q(z)s_Q
+s_{\rm eff}(\bar z)^*F_z^{-1}s_{\rm eff}(z).
\tag{18}
$$

The second term is unchanged after replacing its three factors by the transformed source, inverse, and source. This proves invariance without discarding the tail in (17). It also retains every complementary and child multiplicity.

Equations (15)–(18) mean that this normalization cannot create or remove a branch or pole of the compact response. If a continuation of that response is constructed, the equality persists on its continuation domain. They do not construct such a continuation. The next missing input is still the actual fixed-momentum radial expansion and remainder control for the transformed interaction, including the $r^{-4}$ and later terms and all retained channels.

The exact differential identities are reproduced in [radial-threshold-coordinate.py](radial-threshold-coordinate.py), with [execution output](radial-threshold-coordinate-output.txt). The commutator, all-time second-, first-, and zero-order half-density conjugation identities, and their first flow derivatives simplify to zero residual exactly.
