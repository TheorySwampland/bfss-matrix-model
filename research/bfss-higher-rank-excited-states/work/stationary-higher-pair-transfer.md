# Stationary higher-pair transfer

Date: 2026-10-14. Batch: 043. Status: a complete selected canonical two-transfer tensor on the stationary contact coefficient, its nonzero contraction after actual large-speed planar transport, and the selected lower-order exclusion. The new contraction and its physical Pin phases have been checked independently. A complete two-stage stationary passage estimate is not proved here. The unit [ENTRY](../ENTRY.md) was read in full; no unchanged certificate was rerun.

## Allowed channel

The [exact angular selection rule](extremal-angular-selection.md) excludes every genuine two-quantum single-root occupation in the physical sector \(\Lambda=(6,6,6,0)\), \(C=-1\). In particular, a formal \(D\to T\to P_{002}\) Clifford product with independently chosen bends cannot establish physical emission in this sector. The full angular and conjugation projection makes that occupation zero.

The four-quantum occupation \(P_4=(0,0,4)\) is allowed. The stationary contact output selected in [the Clifford angular calculation](stationary-contact-clifford-angular-symbol.md) has fast \(H=\operatorname{Spin}(7)\) type \((3,0,0)\) and Cartan type \((3,0,0)\). Its natural four-long target has three transverse \(z\) polarizations and one in-plane \(u\) polarization. This differs from the preceding two-\(z\), two-\(u\) detector, whose Cartan type was \((4,0,0)\).

## New pair coefficient

At an equilateral configuration with root length \(s\), use the exact horizontal-frame conventions of [the complete equilateral transfer](complete-equilateral-transfer.md). For \(i=12,23,13\), put

$$
q_i=B_{i,z}^{\dagger}B_{-i,z}^{\dagger}\Omega,\qquad
a_i=B_{i,z}^{\dagger}B_{-i,u}^{\dagger}\Omega,\qquad
b_i=B_{i,u}^{\dagger}B_{-i,z}^{\dagger}\Omega .
\tag{1}
$$

Here \(z^*z=1\), \(z\cdot z=0\), and \(z\cdot u=0\). Each state in (1) is normalized. Let \(\chi_i(z)\) be the normalized opposite-root fermion-pair vector in the earlier note. Its complete mixed-vector transfer rows are

$$
\begin{aligned}
\ell_i^A&=k\,a_i^*+l\,b_i^*+m_i\,\chi_i^*,\\
\ell_i^B&=l\,a_i^*+k\,b_i^*+m_i\,\chi_i^*,\\
k&=-\frac3{2s^2},\qquad l=\frac1{2s^2},\qquad
m_{12}=\frac{\sqrt6}{2s^2},\quad m_{23}=-\frac{\sqrt6}{2s^2}.
\end{aligned}
\tag{2}
$$

The additional coefficient required here is

$$
\boxed{\langle q_{13},T_iq_i\rangle=t=-\frac2{s^2},\qquad i=12,23.}
\tag{3}
$$

It is a complete selected row. The fast fermion-pair representation is
\(8\otimes8=1\oplus7\oplus21\oplus35\), so it contains no symmetric traceless \((2,0,0)\) vector-pair type. The highest \(zz\) input is therefore the unique possible pair input for this row.

For completeness, (3) was calculated directly from the same actual potential, orbital Gauss square, and virtual complete bosonic cubic as the earlier mixed row. Take two distinct real transverse polarizations \(f,g\), both perpendicular to the center plane. Write the transverse tensor as

$$
T_{ij,kl}=a\,\delta_{ik}\delta_{jl}
+b\,\delta_{il}\delta_{jk}
+c\,\delta_{ij}\delta_{kl}.
$$

The \(zz\) eigenvalue is \(a+b\); the trace coefficient is irrelevant. At \(s=1\), the new extraction gives

| Entry | Quartic potential | Orbital Gauss square | Virtual cubic | Total |
| --- | ---: | ---: | ---: | ---: |
| \(f_+g_-\to f_+g_-\) | \(1/4\) | \(-4\) | \(9/4\) | \(-3/2\) |
| \(f_+g_-\to g_+f_-\) | \(-1/2\) | \(0\) | \(0\) | \(-1/2\) |

For the first row the two intermediate states each have energy \(3s\), with cubic product \(-9/8\) at \(s=1\). The crossed row has no cubic intermediate. Both short-root choices give the same table. Homogeneity supplies \(s^{-2}\).

The static frame pair creation on the aligned root \(13\) is a trace, whose contraction with \(zz\) is zero. The slow–fast longitudinal alternative contains \((p_0)_{13}=0\). The momentum-dependent two-root quadratic virtual terms cancel between their opposite energy denominators, as in the preceding coefficient proof. Fermionic terms have insufficient external bosonic degree. These facts complete the selected row without setting a Cartan expectation value or omitting a relevant frame term.

The focused certificate [stationary_higher_pair_transfer.py](stationary_higher_pair_transfer.py) performs only this new three-polarization extraction. It does not execute the old mixed-pair or contact certificate.

## Complete two-transfer row

Define normalized target states

$$
p_A=\frac{q_{13}a_{13}}{\sqrt2},\qquad
p_B=\frac{q_{13}b_{13}}{\sqrt2},\qquad
p_d=\frac{p_A-p_B}{\sqrt2},\qquad
p_s=\frac{p_A+p_B}{\sqrt2}.
\tag{4}
$$

The factor \(\sqrt2\) in the first two expressions is the Bose norm of the repeated \(z\) mode. Put

$$
M=B_{P_4M_1}B_{M_1D}+B_{P_4M_2}B_{M_2D},
\qquad M_1=(0,2,2),\quad M_2=(2,0,2).
\tag{5}
$$

The complete rows on the entire decorated \(D=(2,2,0)\) fiber are

$$
\boxed{
\begin{aligned}
p_A^*M&=2\sqrt2\,t
\left(\ell_{12}^A\otimes q_{23}^*
+q_{12}^*\otimes\ell_{23}^A\right),\\
p_B^*M&=2\sqrt2\,t
\left(\ell_{12}^B\otimes q_{23}^*
+q_{12}^*\otimes\ell_{23}^B\right).
\end{aligned}}
\tag{6}
$$

The Cartan identity is implicit. Equation (6) includes both fermionic columns in (2). Its two rows are orthogonal and each has norm \(16/s^4\).

To see completeness, the occupation distance from \(D\) to \(P_4\) is eight. Each quartic transfer must use all four factors externally and remove one entire opposite-charge source pair. The only intermediate occupations are \(M_1,M_2\). To produce three \(z\)'s and one \(u\), one target pair is \(zz\) and the other is mixed. The first uses (3); the second uses the entire row (2). Every other pair type is excluded by its representation or parity. There is no Cartan-dependent term with four required external fast factors at this order.

## Actual stationary source

Retain the physical collective/relative convention of the stationary symbol note and let \(\lambda=4/a^3\), where \(a\) is the initial equal short spacing. Write

$$
F_+=|u_+z_-\rangle,\qquad F_-=|z_+u_-\rangle
\tag{7}
$$

with the two collective fast highest vectors understood. These are unit fast vectors of type \((3,0,0)\). Let the four orthonormal Cartan vectors \(c_{\mathrm{col},\pm},c_{\mathrm{rel},\pm}\) denote the corresponding single replacements \(z\mapsto u\) in the four-factor Cartan highest vector. Define unit vectors

$$
c_{\mathrm{col}}=
\frac{c_{\mathrm{col},+}+c_{\mathrm{col},-}}{\sqrt2},
\qquad
c_{\mathrm{rel}}=
\frac{c_{\mathrm{rel},-}-c_{\mathrm{rel},+}}{\sqrt2}.
\tag{8}
$$

Then the complete stationary selected contact coefficient is

$$
\boxed{
\mathcal R_C=\sqrt\lambda
\left[-(F_+-F_-)\otimes c_{\mathrm{col}}
+(F_++F_-)\otimes c_{\mathrm{rel}}\right],
\qquad
\|\mathcal R_C\|^2=4\lambda.
}
\tag{9}
$$

This is exactly \(A_C+Q/\alpha\), with the physical relative coefficient, not a newly prepared fast vector.

The even-opposite-root-pair parts of the two fast vectors are

$$
\begin{aligned}
\Pi_{\rm even\,pair}F_+
&=\frac12(b_{12}q_{23}+q_{12}b_{23}),\\
\Pi_{\rm even\,pair}F_-
&=\frac12(a_{12}q_{23}+q_{12}a_{23}).
\end{aligned}
\tag{10}
$$

The omitted components have their two fermions on equal-charge roots: either \(12,23\), or \(21,32\). Thus each opposite-charge root pair has odd fast fermion parity. Neither component can feed (6); in particular it is not an omitted \(\chi_{12}\) or \(\chi_{23}\) input.

The signs in (10) use the same physical negative-root Pin convention as the contact source. The Pin map \(2uu^t-I\) fixes \(u\) and sends \(z\) to \(-z\) on each negative-orientation vector module. Consequently physical \(F_-\), which has one negative fast \(z\) and one negative fast \(u\), maps to \(-P(v_-)\) in the unified exterior convention, whereas \(F_+\) maps to \(P(v_+)\). The negative Cartan replacements also change relative phase; transforming both the source and detector gives (9)--(10). Treating \(F_-\) as \(+P(v_-)\) would give an incorrect tensor even though its norm happens to agree.

Substitution into the complete row gives

$$
\begin{aligned}
MF_+&=2\sqrt2\,t(l p_A+k p_B),\\
MF_-&=2\sqrt2\,t(k p_A+l p_B).
\end{aligned}
\tag{11}
$$

Hence

$$
\boxed{
M\mathcal R_C=
\frac{8\sqrt\lambda}{s^4}
\left(2p_d\otimes c_{\mathrm{col}}
+p_s\otimes c_{\mathrm{rel}}\right),
\qquad
\|M\mathcal R_C\|^2=\frac{320\lambda}{s^8}.
}
\tag{12}
$$

In particular the unit target

$$
p_*=\frac{2p_d\otimes c_{\mathrm{col}}
+p_s\otimes c_{\mathrm{rel}}}{\sqrt5}
\tag{13}
$$

has overlap \(8\sqrt{5\lambda}/s^4\). The normalized contact vector
\(\widehat{\mathcal R}_C=\mathcal R_C/(2\sqrt\lambda)\)
has overlap \(4\sqrt5/s^4\).

Every displayed fast and Cartan highest tensor in (12) has combined \(H\)-type \((6,0,0)\). Rotation induction and the actual Weyl lift are taken on the complete source and its equivariant image. Thus this target preserves the source ordinary type and conjugation sign. The equal-shape odd scalar profile used to repair the disconnected stabilizer remains necessary; a nonzero value of that scalar at the symmetric shape is not asserted.

## Actual planar transport

Let \(U_v\) be the complete internal \(D\) transport along the actual symmetric principal trajectory

$$
\ddot a=-\frac{2a}{r},\qquad
\ddot z=-\frac{6z}{r},\qquad
r=\sqrt{a^2+z^2},
$$

starting with \(a(0)=a\), \(\dot a(0)=0\), \(z(0)=0\), \(\dot z(0)=v\). It reaches the equilateral surface \(z_*=\sqrt3a_*\), with

$$
s_*=2a+O(v^{-2}),\qquad
\alpha_*=3\dot a_*-\sqrt3\dot z_*=-\sqrt3v+O(v^{-1}).
\tag{14}
$$

This is the established physical trajectory, with its full constrained internal Yukawa transport, rather than an independently imposed change of bend.

The exact two-matrix transport formula gives \(U_v=I+O(v^{-1})\). Both \(\mathcal R_C\) and (13) have even fast and Cartan parity, while every first internal insertion flips both. The rescaled trajectory depends analytically on \(v^{-2}\). Therefore

$$
\boxed{
\langle p_*,M(s_*)U_v\mathcal R_C\rangle
=\frac{8\sqrt{5\lambda}}{s_*^4}+O(v^{-2}),
}
\tag{15}
$$

which is nonzero for sufficiently large fixed \(v\). This argument uses the full source including its fermionic pieces. It does not replace internal transport by a bosonic compression.

## Selected lower-order exclusion

Let \(\Pi_{4,3}\) project onto the two fast \(H\)-type \((3,0,0)\) copies generated by \(p_A,p_B\), tensor the full Cartan identity. The corresponding canonical rows satisfy

$$
\boxed{\Pi_{4,3}H_j^{\rm eff}\Pi_D=0,\qquad j=1,2,3,}
\tag{16}
$$

throughout the same regular planar shape neighborhood used for the preceding mixed-polarization calculation, for every incoming decoration.

The first two orders are excluded by occupation distance. At third order, the only possible degree-eight term consists of two triangle factors and root-\(13\) quadratic pair creation. Its bosonic connection part is the trace pair, but

$$
\left(\sum_j B_{13,j}B_{31,j}\right)p_A
=
\left(\sum_j B_{13,j}B_{31,j}\right)p_B=0
\tag{17}
$$

because every possible target subpair is \(zz\) or \(zu\). A Cartan–root quadratic would leave a target fermion; degree saturation permits no internal contraction to remove it. The longitudinal alternative has \((p_0)_{13}=0\). Covariance extends (17) from the highest vectors to their entire \(H\)-types.

Equation (16) is a selected target statement. It is not asserted for the full \(P_4\) fiber, and it must not be substituted for a full-block third-order zero.

## Local order and remaining comparison

For a prepared local \(D\) input with the ordinary equilateral packet normalization, the two transverse simple crossings give

$$
\mathcal S_{P_4D}^{\rm lead}
=-\frac{i\pi h^3}{\alpha_*}\,
M(s_*)\,e^{i\Theta_{\rm sh}},
\tag{18}
$$

where \(\Theta_{\rm sh}=-((3A-\sqrt3Z)^2+X^2)/\alpha_*\) is the preceding unit-modulus shape phase. The two time orders are already contained in \(M\). The coefficient \(-i\pi/\alpha_*\) uses that convention and agrees with the earlier complete row.

The stationary contact symbol is
\(h^{4/3}\eta_E\mathcal R_C\), with

$$
\eta_E=c_0\sqrt\chi\,\nu^{-1}\kappa^{-1/3},
\qquad c_0=3^{-1/6}\Gamma(1/3).
$$

Consequently its selected composed symbol has the nonzero order

$$
-\frac{i\pi\eta_E}{\alpha_*}
\langle p_*,M(s_*)U_v\mathcal R_C\rangle\,h^{13/3}.
\tag{19}
$$

Equations (12) and (15) prove its algebra and its actual internal transport. They do not establish that (19) is the leading output of the complete original stationary field. That further statement needs a selected \(D\)-restricted secondary operator estimate, reconstruction of the physical source and endpoint maps, and separation or control of the other incoming occupations and histories. In particular the former absolute \(O(h^{11/8})\) contact remainder cannot simply be compared directly with \(h^{13/3}\).

If a suitable selected secondary operator bound \(O(h^3)\) is proved in the same source and detector norms, its action on the isolated \(D\) remainder is \(O(h^{35/8})=o(h^{13/3})\). This is a conditional consequence, not an operator bound proved by the finite tensor calculation. The [stationary transfer estimate reduction](stationary-equilateral-transfer-bound.md) identifies an adjoint prepared-detector estimate sufficient for this purpose, the required higher-order physical reconstruction, and the endpoint term accompanying the full third-order resonance cancellation.

## Check

The new polynomial extraction was executed for both root choices, first in a focused temporary copy, and the saved certificate was checked on root \(12\). Its [original execution output](stationary_higher_pair_transfer_output.txt) records the exact command and result; the certificate was not rerun to produce that record. It yields the displayed exact table and the symmetric traceless scalar \(-2\). An independent calculation checked (9)--(12), including the negative-root Pin phases and the absence of the opposite-charge fermionic-pair component. The third-order selected trace exclusion and the Fresnel normalization were also checked independently. No previous contact, old mixed-pair, or higher-order overlap certificate was executed.
