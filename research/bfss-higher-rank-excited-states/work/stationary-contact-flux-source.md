# Stationary contact flux source

Date: 2026-10-14. Batch 040. Status: exact cutoff-source and Cauchy-trace factorizations for the actual exterior radiation map. They distinguish an outgoing continuation from a compactly cut local stationary field and identify the complete conormal restriction still needed for a sharp-energy contact observation. No packet precision or radial multiplicity cutoff is increased. The new deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. The actual exterior inverse and its test normalization are those of [distorted exterior matching](distorted-exterior-matching.md#physical-outgoing-inverse), with the complete complementary reconstruction of [global exterior Feshbach reduction](global-exterior-feshbach.md). The source annihilator is consistent with [local BFSS radiation observability](local-bfss-radiation-observability.md); the new point is its exact relation to a contact Cauchy pair and to the missing outgoing continuation. [Stationary Cauchy freedom](stationary-contact-cauchy-freedom.md) supplies local solutions but does not supply that continuation.

## Actual exterior convention

Fix an allowed finite ordinary reducing sum with third row greater than four, a compatible conjugation sign, and $E>0$. Choose the sufficiently distant exterior $\Omega_{\rm ext}$ and its actual Dirichlet realization as in the cited construction. Its retained closed and threshold channels, as well as the eliminated complement, remain present. The open channels have $k_a=\sqrt{2(E-e_a)}>0$.

Write

$$
P_E=H_3-E,
\qquad
H_3=-\frac12\Delta_X+V_4(X)I+V_F(X),
\tag{1}
$$

and denote the complete physical outgoing inverse by $\mathcal G_{\rm ext}^+(E)$. This is the actual weighted form inverse from equation (P2) of the exterior construction, not just its retained-channel part. Its outgoing condition includes the decreasing closed response and the specified threshold Green condition. All compact collar sources below lie in its required weighted source spaces; the usual fixed choice $1<s<5/4$ is sufficient for the underlying inverse. Constants may depend on the fixed energy and open wave numbers.

Let $\Xi_a^-$ be the complete physical adjoint scattering tests, with zero trace at the original exterior interface $\Sigma_R$. Define the flux-normalized source radiation map by

$$
(\mathscr A_Es)_a
=c_a(E)\langle\Xi_a^-,s\rangle,
\qquad
c_a(E)=\frac{\sqrt{2k_a}}{h_a^+(R)}.
\tag{2}
$$

The inner product is conjugate-linear in its first argument. Thus $\mathscr A_Es$ is the radiation of $\mathcal G_{\rm ext}^+(E)s$, with the same normalization as the finite matching matrix. Formula (2) includes every repeated exterior interaction and all Clifford and complementary components. There is no replacement by a bare local vertex.

## Outgoing cutoff

Let $u$ be an actual homogeneous outgoing field on $\Omega_{\rm ext}$, for example the actual exterior Poisson field with prescribed interface trace. Choose a smooth invariant cutoff $\zeta_\infty$ which vanishes near $\Sigma_R$, equals one sufficiently far out, and has compactly supported derivative. Then

$$
P_E(\zeta_\infty u)=[H_3,\zeta_\infty]u,
\qquad
[H_3,\zeta]u
=-\nabla\zeta\cdot\nabla u-\frac12(\Delta\zeta)u.
\tag{3}
$$

The left side has zero Dirichlet trace and the same outgoing tail as $u$. Actual outgoing uniqueness therefore gives

$$
\boxed{
\zeta_\infty u
=\mathcal G_{\rm ext}^+(E)[H_3,\zeta_\infty]u,
\qquad
\operatorname{Rad}_E u
=\mathscr A_E[H_3,\zeta_\infty]u.
}
\tag{4}
$$

This factorization is exact. Although the source on the right is compactly supported, its reconstructed field is not compact: the cutoff equals one at infinity. Its use requires the outgoing field $u$, or a construction that supplies its compatible continuation. A local contact solution alone is not such a field.

## Compact cutoff

The corresponding statement for a compact cutoff is different. Suppose $u$ solves $P_Eu=0$ on a neighborhood of the support of $\chi\in C_c^\infty(\Omega_{\rm ext})$. Then $\chi u$ belongs to the actual Dirichlet operator domain and has no radiation. Consequently

$$
\boxed{
\mathcal G_{\rm ext}^+(E)[H_3,\chi]u=\chi u,
\qquad
\mathscr A_E[H_3,\chi]u=0.
}
\tag{5}
$$

Indeed, $[H_3,\chi]u=P_E(\chi u)$, and the compact field itself is the unique outgoing solution of that inhomogeneous equation. Local elliptic regularity justifies the domain statement; the same identities hold first in the form-dual sense when only local form data are used.

In particular, for any local stationary Poisson map $\mathcal P_{\rm loc}(E)$ whose values are homogeneous on this support,

$$
\boxed{\mathscr A_E[H_3,\chi]\mathcal P_{\rm loc}(E)=0.}
\tag{6}
$$

The auxiliary Robin map in the preceding Cauchy note is allowed here, whenever the compact support lies in the actual exterior. Compactly cutting that map does not convert its freely prescribed incoming datum into a radiating source at the same sharp energy.

A contact region is not assumed to lie in the sufficiently distant exterior. If it does not, (5)--(6) cannot be invoked there with $\mathcal G_{\rm ext}^+$ by declaration. One must first construct a physical transfer to a section inside that exterior, or retain the intervening core matching problem. The exact exterior inverse does not provide an inverse through the unknown core.

## Complete Green row

The volume source in (3) has a useful exact current form. Whenever $P_Eu=P_E\Xi_a^-=0$ on the cutoff collar, integration by parts gives

$$
\begin{aligned}
\langle\Xi_a^-,[H_3,\zeta]u\rangle
=\frac12\int\nabla\zeta\cdot
\left[(\nabla\Xi_a^-)^*u-(\Xi_a^-)^*\nabla u\right]dX.
\end{aligned}
\tag{7}
$$

The divergence of the vector in brackets is zero, since both fields solve the same Hermitian matrix equation. No Clifford component has been compressed in this identity.

Let $\Gamma$ be a complete smooth enclosing section inside the actual exterior, and orient $n$ from its bounded side toward infinity. Put

$$
f=\gamma_\Gamma u,
\qquad g=d_nu=\frac12\partial_nu\big|_\Gamma,
\qquad
\xi_a=\gamma_\Gamma\Xi_a^-,
\qquad d_a=d_n\Xi_a^-.
\tag{8}
$$

For the outgoing continuation in (4), deforming the cutoff collar to this section yields

$$
\boxed{
(\operatorname{Rad}_E u)_a
=c_a(E)\left[
\langle d_a,f\rangle_\Gamma
-\langle\xi_a,g\rangle_\Gamma
\right].
}
\tag{9}
$$

Both Cauchy traces are essential. At the original interface $\Sigma_R$, the adjoint test has $\xi_a=0$. Since its exterior outward normal is $n_{\rm ext}=-n$, equation (9) becomes

$$
(T_{\partial,E}b)_a
=-c_a(E)\left\langle
\frac12\partial_{n_{\rm ext}}\Xi_a^-,b
\right\rangle_{\Sigma_R},
\tag{10}
$$

exactly the existing [boundary radiation row](bfss-boundary-radiation-rank.md). The value row vanishes there because of that particular adjoint boundary condition. It generally does not vanish at a contact section.

For a bounded collar, Green's formula has both cap terms and the lateral term. Equivalently, split the compact commutator source in (5) according to a partition of its support into the two transition caps and the lateral cutoff region:

$$
s_\chi=s_-+s_++s_{\rm lat}.
$$

Then

$$
\boxed{\mathscr A_Es_+
=-\mathscr A_Es_- -\mathscr A_Es_{\rm lat}.}
\tag{11}
$$

This is an exact cancellation identity. Observing one cap does not estimate the sum. A localized contact patch is not a complete enclosing section, so omitting its lateral term requires a separate stationary estimate; the finite-time packet localization does not supply that estimate for every sharp-energy field.

## Poisson factorization

Suppose an actual stationary continuation $\mathcal P_c^+(E)$ has been constructed from the chosen contact input to an outgoing field beyond $\Gamma$. Define its two trace maps by

$$
C_0(E)=\gamma_\Gamma\mathcal P_c^+(E),
\qquad
C_1(E)=d_n\mathcal P_c^+(E).
\tag{12}
$$

Then the selected radiation map is precisely the corresponding subset of rows

$$
\boxed{
(F_c(E)a)_j
=c_j(E)\left[
\langle d_j,C_0(E)a\rangle
-\langle\xi_j,C_1(E)a\rangle
\right].
}
\tag{13}
$$

If the admissible Cauchy relation is a graph $g=\mathcal N_c(E)f$, the same row is

$$
c_j(E)\left\langle
d_j-\mathcal N_c(E)^*\xi_j,f\right\rangle.
\tag{14}
$$

It can vanish by cancellation between its two terms even when both are nonzero. At an interior Dirichlet pole, the Cauchy relation must instead retain its pole coordinates; no inverse defining $\mathcal N_c(E)$ is presumed there.

There is also an exact distinction between completing a value trace and continuing a Cauchy pair. At an interface covered by the actual exterior construction, let $P_\Gamma^+(E)b$ be its outgoing Poisson field and define $\Lambda_\Gamma^+(E)b=d_nP_\Gamma^+(E)b$ with the same normal orientation as (8). If a contact-side field has traces $(b,g_c)$, matching the value produces a piecewise homogeneous field whose remaining distributional source is

$$
\boxed{
P_Eu_{\rm glued}
=\gamma_\Gamma^*\bigl(g_c-\Lambda_\Gamma^+(E)b\bigr).
}
\tag{14a}
$$

Here $\gamma_\Gamma^*$ inserts the conormal mismatch as a surface source. Thus genuine stationary continuation requires the full vector equation $g_c=\Lambda_\Gamma^+(E)b$. Equality of a scalar flux, or matching $b$ alone, is insufficient. Smooth cutoffs give the equivalent volume-source formulation without applying the exterior inverse to a differentiated surface distribution.

The independence of the conormal rows in (10) on arbitrary interface Dirichlet data does not bound (13) on this restricted Poisson range. An exact bright inverse for a finite ray matrix also does not invert (13), which acts on stationary transverse data and includes the complete conormal relation.

The original physical source convention stays in both $C_0$ and $C_1$. For a matrix frame $u=Gv$, the conormal transformation is

$$
\gamma_\Gamma u=G_\Gamma\gamma_\Gamma v,
\qquad
d_nu=G_\Gamma d_nv+
\frac12(\partial_nG)_\Gamma\gamma_\Gamma v.
\tag{15}
$$

For a tangential operator frame use its actual commutator with the conormal derivative. A general reconstruction uses its induced physical trace pair. Retaining only the endpoint map on the value trace would omit a source term in (13). All Fourier, divided-endpoint, finite-band, density, Clifford and Weyl identifications remain those of the specified preparation.

## Global conormal condition

There is already an exact instance of (13) for the genuine matching reconstruction. For every finite matching coordinate $x$, the exterior of $\Psi_Ex$ is an actual homogeneous outgoing field. Therefore

$$
\boxed{T_E=\mathcal B_E^\Gamma\mathcal C_\Gamma\Psi_E,}
\qquad
\mathcal C_\Gamma u=(\gamma_\Gamma u,d_nu),
\tag{16}
$$

where $\mathcal B_E^\Gamma$ denotes all rows in (9). Its full distributional source remains

$$
(H_3-E)\Psi_Ex=J_E^*M_Ex,
\qquad M_E=A_E-iT_E^*T_E.
\tag{17}
$$

Thus the actual radiation and the complete conormal residual are separate parts of one reconstruction. Equation (16) alone does not enforce (17) with zero source.

In the Hermitian high-lift notation of [matched collar transmission](matched-collar-transmission.md), let $S=S^*$ and $N_E=\ker F=\ker T_E$. On $N_E$ one has $M_En=A_En=Sn$. The radiation-free reconstruction is square-integrable, but it is an eigenfunction only when

$$
\boxed{
\begin{pmatrix}
P_{N_E}S|_{N_E}\\
P_{N_E^\perp}S|_{N_E}
\end{pmatrix}n=0.
}
\tag{18}
$$

The second row is not a scalar flux condition. Both rows contribute to

$$
\|Sn\|^2
=\|P_{N_E}Sn\|^2+
\|P_{N_E^\perp}Sn\|^2.
\tag{19}
$$

Their values contain the actual bounded-core conormal response, every pole coordinate and the full high-boundary lift. Local Cauchy freedom and (5) do not set them to zero.

One can also display the complete stationary source response without discarding a row. In a fixed complex-energy chart, the existing identities

$$
J\Psi_z=I,
\qquad (H_3-z)\Psi_z=J^*M(z)
$$

imply, for $\operatorname{Im}z>0$,

$$
\boxed{J(H_3-z)^{-1}J^*=M(z)^{-1}.}
\tag{20}
$$

All maps in (20) have their form-dual meanings. At a real energy where the actual outgoing matching matrix $M_E$ is invertible, the radiation of the complete finite source $J_E^*e$ is $T_EM_E^{-1}e$, and

$$
\boxed{\operatorname{Im}M_E^{-1}
=(T_EM_E^{-1})^*(T_EM_E^{-1}).}
\tag{21}
$$

This follows from $\operatorname{Im}M_E=-T_E^*T_E$. A joint kernel makes $M_E$ singular, so (21) is not an inverse construction at the very energy whose exclusion remains to be proved.

## Remaining continuation

The missing sharp-energy input is a physical map from the admissible contact source to the complete Cauchy pair in (12), with the actual outgoing condition and the global conormal compatibility retained. If the contact section lies before the constructed exterior, this includes the intervening propagation and core response. It must also account for the other cap and lateral terms exposed by (11).

The finite-family absolutely continuous packet observation in [radial family coercivity](radial-family-coercivity.md) does not construct this map. Its energy-spread observation matrix is a different operator from (13) or (21). Neither an auxiliary local Robin solution nor a compact cutoff turns it into the required stationary Poisson inverse. The exact identities here locate the missing condition; they do not prove a positive sharp-energy radiation minor, exclude a stationary cancellation graph, or decide the BFSS point-spectrum question.
