# Survivor child kinetic return

Date: 2026-10-23. Batch: 090. The [entry](../ENTRY.md) was read in full. The [direct compressed metric](binary-compressed-child-metric.md) identifies an actual anisotropic child kinetic term in the complete physical compression $K_1$. This note adds its leading massive virtual kinetic return and identifies the tensor whose remaining partners must be calculated before a child point-sector preservation theorem can be claimed.

The resulting child quadratic-momentum coefficient is $(|p_B|^2-3|p_{B,e}|^2)/(2m^3)$, times the identity on the full neutral Clifford fiber. This is one local derivative-symbol coefficient of a further normalized effective operator. It is not the complete order-$m^{-3}$ operator. In particular the scalar and fermionic partners are not inferred from this principal symbol.

## Momentum convention

Use unit Planck parameter and the trace-orthonormal child and center coordinates of the metric note. The root separation is $m$, the spatial center direction is $e$, and $p_i^a$ is the momentum of the $a$th orthonormal child color in spatial direction $i$. Let $p_{B,e}$ and $p_{B,\perp}$ denote the parallel and perpendicular spatial parts.

For fixed bounded child coordinates, the direct physical compression has

$$
\delta k_{\mathrm{dir},B}
=\frac{3}{2m^3}|p_{B,\perp}|^2I_{\mathrm n}
+O_K(m^{-4})|p_B|^2.
\tag{1}
$$

It has no leading longitudinal child correction. The derivation uses the true Kato normal chart, including its orbit-range derivative. It cannot be replaced by the corresponding coefficient in a fixed affine slice.

## Actual leading derivative source

At the scalar leading base, the accepted [vacuum coefficient calculation](binary-vacuum-coefficient.md#bornhuang-term) gives, for each child color and spatial direction,

$$
\|\partial_{B_i^a}I_q\|^2=\frac2{m^2}.
\tag{2}
$$

This coefficient is used as an input, not recalculated. A derivative parallel to $e$ is a pure two-boson excitation. A transverse derivative is a pure two-fermion excitation of the filled fast ground. Both have total fast excitation energy $2m$. Color and spatial covariance give the diagonal symmetric derivative metric; parallel–transverse cross terms also vanish by their different excitation contents. The statement retains the neutral identity.

The reference slow kinetic operator therefore has the leading complementary symbol

$$
c_B(p_B)=-i\sum_{i,a}p_i^a\partial_{B_i^a}I_q,
\qquad
c_B^*c_B=\frac2{m^2}|p_B|^2I_{\mathrm n},
\qquad
H_fc_B=2m c_B.
\tag{3}
$$

At the scalar base, the canonical normal connection $C_t$ vanishes. The mixed orbit/spin terms of the true metric have additional normal-coordinate and inverse-separation factors and do not change this leading coefficient linear in the independent child momentum. They remain present as separate symbols. Likewise the static normal Yukawa source has one boson and one fast fermion, so it has no quadratic-momentum cross term with (3).

The exact nonlinear band and bounded-child variation change the normalized derivative source only beyond its leading $m^{-1}$ term. The full fast Sylvester gap is $2m+O_K(1)$ on the finite excitation range in (3). Common slow kinetic energy cancels from its two sides; no inverse child spectral gap is taken. Thus the normalized Hermitian return formula of the [local virtual coefficient](local-virtual-band-coefficient.md) gives

$$
\boxed{
\delta k_{\mathrm{virt},B}
=-c_B^*(H_f|_Q)^{-1}c_B
=-\frac1{m^3}|p_B|^2I_{\mathrm n}
+O_K(m^{-4})|p_B|^2.
}
\tag{4}
$$

Equation (4) computes the degree-two child-momentum monomial. Derivative ordering, derivatives of its coefficients, and mixed monomials with other slow momenta belong to the remaining effective operator. It is not an unrestricted operator-norm expansion on all coefficient momenta.

## Combined quadratic coefficient

Adding (1) and (4) gives

$$
\boxed{
\delta k_{B,2}
=\frac1{2m^3}\left(|p_B|^2-3|p_{B,e}|^2\right)I_{\mathrm n}
+O_K(m^{-4})|p_B|^2.
}
\tag{5}
$$

The analogous accepted center derivative norm is $6/m^2$, so the center virtual return is $-3|p_C|^2/m^3$. Together with the direct metric term, its quadratic coefficient is

$$
\delta k_{C,2}
=\frac3{2m^3}\left(|p_C|^2-3|p_{C,e}|^2\right)I_{\mathrm n}.
\tag{6}
$$

Its radial specialization is the earlier $-3p_{C,e}^2/m^3$ coefficient. Equation (6) connects that accepted radial result to the newly computed transverse true-chart metric; it is not an independent rerun of the radial calculation.

The virtual term (4) is not already part of the direct compression $K_1=I^*H_3I$. It is the principal kinetic contribution when the next complementary momentum graph is returned to the retained block. The distinction matters when discussing $[K_1,P_L]$ or changing the coefficient preparation.

## Actual child-rotation selection

There is a concrete consequence for the direct operator $K_1$. Choose a unit direction $f\perp e$ and let

$$
J_{ef}^{B}=\sum_a(B_e^a p_f^a-B_f^a p_e^a)
+J_{ef}^{\mathrm{child\ fermion}}
\tag{7}
$$

be the ordinary child rotation generator with the center direction held fixed. The principal coefficient in (1) gives

$$
\boxed{
\sigma_{p_B^2}([J_{ef}^{B},K_1])
=-\frac{3i}{m^3}\sum_a p_e^a p_f^a\,I_{\mathrm n}
+O_K(m^{-4})|p_B|^2.
}
\tag{8}
$$

Indeed $[J_{ef}^{B},p_f^a]=-ip_e^a$ and $[J_{ef}^{B},p_e^a]=ip_f^a$. The leading Clifford coefficient is the neutral identity. Multiplication and first-order terms in $K_1$ cannot cancel this second-order child-momentum symbol. Mixed center or orbit monomials are distinguished by their other independent covectors. Hence the full direct compression does not have an independent child Spin(9) symmetry in a fixed center direction. Simultaneous parent rotation also rotates $e$ and remains compatible with the result.

The isotropic virtual term (4) commutes with the child rotation, so the same anisotropic tensor appears in the returned quadratic coefficient (5). This is an actual mechanism by which child angular types can couple. It does not by itself prove that a specified finite spectral window $P_L$ has nonzero net leakage: complete scalar and fermionic terms can change matrix elements and can turn a coupling into a removable commutator.

## Missing virial partner

Put $T_{ij}=\delta_{ij}-3e_ie_j$ and define the symmetric child dilation generator

$$
\mathcal D_T=\frac12\sum_{i,j,a}
\left(B_i^aT_{ij}p_j^a+p_j^aT_{ij}B_i^a\right).
\tag{9}
$$

Its exact commutator with the complete child Hamiltonian is

$$
-i[\mathcal D_T,H_2]
=\sum_{i,j,a}T_{ij}p_i^ap_j^a
-(TB)\cdot\nabla_BV_4(B)
-(TB)\cdot\nabla_BV_F(B).
\tag{10}
$$

The second term is the corresponding magnetic virial and the last retains the full neutral fermion operator. Formula (5) fixes only the first term on the right of (10). To identify the complete coefficient with $(2m^3)^{-1}(-i[\mathcal D_T,H_2])$, the actual reduction would still have to supply precisely its other two partners, together with any first-order and coordinate-frame terms. They have not been calculated in this note.

An anisotropic coordinate conjugation can flatten the known quadratic metric while moving its effect into such lower-order terms. Therefore neither its sign nor (8) establishes an irreversible transition or a failure of a suitably dressed point preparation. The [exact full-child stress removal](quantum-child-stress-removal.md) describes what an eventual coefficient matching would imply. That mechanism is relevant only after this matching; no absence of child small denominators is assumed merely from the principal symbol.

The new result is the actual true-chart kinetic tensor and its leading massive return, with a nonzero separate-child rotation commutator in the direct compression. The full $[K_1,P_L]$, its normal-form removal with all partners, and propagation through the exponential survivor window remain open. No localization estimate or earlier coefficient certificate was rerun. The new deductions await independent review.
