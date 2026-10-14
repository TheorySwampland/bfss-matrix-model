# Positive threshold radial normal form

Date: 2026-10-14. Batch: 044. Status: an actual bounded-radial-momentum normal form with a uniform sandwiched operator remainder, including every retained lower open channel, and an exact representation of the compact-source response in that normal form. The unit [entry](../ENTRY.md) was read in full. The result is confined to the established fixed ordinary sector and finite child window; it is not a continuation theorem and has not been independently reviewed.

## Setting and result

Fix the finite ordinary Spin(9) reducing sum with third row greater than four, one conjugation sign, and the complete finite internal spectral window of [global exterior Feshbach reduction](global-exterior-feshbach.md). Every admitted multiplicity and every lower open channel near the positive threshold $\tau$ is retained. Let $A$ be the retained internal Hamiltonian. In the finite relative angular decomposition and radial half-density identification, the free operator is

$$
K_0=A-\frac12\partial_r^2+\frac{D}{2r^2},
\qquad D=\bigoplus_a(\ell_a+3)(\ell_a+4)I_{m_a}.
\tag{1}
$$

Here $r=|y|$ is the canonical center radius and $d(r)=\omega r$, $\omega=\sqrt{3/2}$, is the root separation. The actual exterior Schur form is $F_z=K_0-z+V_z$, with its fixed physical projection and complete complementary inverse. Work on a bounded complex energy neighborhood below that complementary gap and its established physical boundary values.

There is an explicitly constructed, energy-independent retained form-domain isomorphism $B$, equal to the identity on an inner source collar, such that

$$
F^{\rm nf}_z=B^*F_zB=K_0-z+W_z.
\tag{2}
$$

For each fixed compact radial momentum cutoff, the actual interaction $W_z$ satisfies

$$
\boxed{
\left\|\mathcal A_R^*W_z\mathcal A_R\right\|_{L^2\to L^2}
\le C R^{-4}.
}
\tag{3}
$$

To specify the topology, take real $\chi\in C_c^\infty((1,2))$, real $\psi\in C_c^\infty(\mathbb R)$, $h=R^{-1}$, and

$$
\mathcal A_R=\mathcal D_R a_h,\qquad
(\mathcal D_Ru)(r)=R^{-1/2}u(r/R),\qquad
a_h=\chi(x)\psi(hD_x)\chi(x),\quad D_x=-i\partial_x.
\tag{4}
$$

Thus $hD_x$ is the physical radial momentum. The cutoff can equal one on a neighborhood of all the lower-channel momenta $\pm\sqrt{2(\tau-e_a)}$ and of zero. Constants depend on the fixed window, angular sum, cutoff, finitely many child Schwartz seminorms, and bounded energy set. In particular (3) controls annular oscillations of fixed physical wavelength, which the slowly varying profile statement did not control uniformly.

Globally, $W_z$ retains the established bound

$$
W_z:X_q\longrightarrow Y_{q+5/2}
\tag{5}
$$

for every fixed finite interval of the permitted weights, with exponentially bounded separated radial pieces. Equation (3) does not replace (5) by a global four-weight gain on arbitrary $H^1$ data.

## Complete leading coefficient

The [radial coefficient calculation](positive-threshold-radial-symbol.md) extends the actual fast-graph and charge identity to every bounded physical radial momentum $k$, including zero. With $e=y/r$, define the complete-window skew matrix

$$
J(e)=\Pi_\Lambda\left[-i\left(D_e+\frac12D_\perp\right)\right]\Pi_\Lambda,
\qquad K_{\rm ch}(r,e)=d(r)^{-3}J(e).
\tag{6}
$$

The finite angular identification is understood in (6); no intermediate child state in the preceding fast reduction has been truncated. The radial symbol of the full order-$r^{-3}$ interaction is

$$
\boxed{
v_3(r,e,k;z)
=[A,K_{\rm ch}(r,e)]
+\frac{48}{d(r)^3}\left(A+\frac{k^2}{2}-z\right)
-\frac{3k^2}{d(r)^3}I.
}
\tag{7}
$$

The child-center Clifford cross term vanishes in the complete charge reduction. This is not an extrapolation of the internal transverse metric to a center translation. Only the radial center direction is used; in the fixed finite angular window every physical transverse momentum is $O(r^{-1})$.

The [radial remainder proof](positive-threshold-radial-remainder.md) gives the actual operator estimate

$$
\left\|\mathcal A_R^*
\left(V_z-\operatorname{Op}^{\rm W}_r(v_3)\right)
\mathcal A_R\right\|\le C R^{-4}.
\tag{8}
$$

Its source-parametrix argument uses $\|(hD_x)^ja_h\|\le C_j$ for every required finite derivative. The first two actual reconstruction words give a residual of size $O(\eta^3)$, $\eta=R^{-1/2}$, and the fast gap contributes $O(\eta^2)$ to its squared error. Hence the remainder is $O(\eta^8)=O(R^{-4})$. The leading $\eta^4$ product is independent of radial momentum, so it has no additional $h\eta^4$ composition term. Ordering corrections to the $\eta^6$ coefficient begin at $h\eta^6=\eta^8$, while exact fast reflection removes the odd orders. The existing mixed high-child bound contributes $O(R^{-5})$ after its second Schur minimization. Global and annular complementary inverses differ by the established exponentially small collar term. These are estimates for the actual inverse on finite source words, rather than a Neumann expansion on its entire Hilbert space.

## Normalization

Choose a smooth cutoff $\vartheta(r)$ that is zero on the source collar and one beyond a larger fixed radius. It can be scaled with the exterior radius so that each derivative has its corresponding inverse-radius bound. Set

$$
m=48\vartheta d^{-3},\qquad T=(1+m)^{-1/2}I,
\qquad U_{\rm ch}=\exp(\vartheta K_{\rm ch}).
\tag{9}
$$

The coefficient multiplying $A+k^2/2-z$ in (7) is a Schur reconstruction metric. The congruence $TF_zT$ removes it. Symmetric quantization versus the anticommutator with $K_0-z$ changes the present formula only at the allowed later orders; the centrifugal contribution is $O(r^{-5})$. Radial derivatives of $T$ are $O(r^{-4})$. On bounded physical momentum, the remaining child term is removed by conjugation with $U_{\rm ch}$:

$$
U_{\rm ch}TF_zTU_{\rm ch}^{-1}
=K_0-z+\operatorname{Op}^{\rm W}_r(-3d^{-3}k^2)+\mathcal E_{4,z}.
\tag{10}
$$

Here and below $\mathcal E_{4,z}$ means precisely an operator whose double sandwich in (4) is $O(R^{-4})$; it is not a claimed global multiplication remainder. The commutator of the radial kinetic operator with $K_{\rm ch}$ is $O(r^{-4}D_r)$ on this finite window. Angular commutators are $O(r^{-5})$. The bounded multiplication transformations preserve the finite physical-derivative source bounds used for (8).

For the final radial correction put $c=3/(2\omega^3)=1/\omega$ and, in $L^2(dr)$, use the skew generator

$$
K_{\rm out}=a(r)\partial_r+\frac12a'(r),
\qquad a(r)=c\vartheta(r)r^{-2},
\qquad U_{\rm out}=e^{K_{\rm out}}.
\tag{11}
$$

The complete cutoff flow and its half-density are given in [radial threshold coordinate](radial-threshold-coordinate.md). In the tail, the exact Weyl commutator is

$$
\left[-\frac12\partial_r^2,K_{\rm out}\right]
=\operatorname{Op}^{\rm W}_r(-3d^{-3}k^2).
\tag{12}
$$

The centrifugal commutator is $O(r^{-5})$, and the next radial kinetic commutator has second-order coefficient $O(r^{-6})$. Consequently $U_{\rm out}$ removes the last displayed term of (10). Its transported radius is $(r^3+3c)^{1/3}=r+O(r^{-2})$. Transported cutoff inputs stay in a slightly larger compact annulus and retain uniformly bounded physical derivative norms, so the same remainder argument applies to the conjugated $\mathcal E_{4,z}$.

The isomorphism in (2) is therefore

$$
\boxed{B=T U_{\rm ch}^{-1}U_{\rm out}^{-1}.}
\tag{13}
$$

Equations (8)–(13) prove (3). None of these transformations divides by $k$, by a difference between retained energies, or by $z-\tau$. They are regular through the simultaneous threshold channel and all retained lower open channels.

For (5), all factors of $B$ and their inverses preserve every fixed weighted $H^1$ space. The radial flow is a local diffeomorphism with radius comparable to the original radius and uniformly bounded differential. The local form $B^*(K_0-z)B-(K_0-z)$ has coefficients of order $r^{-3}$ in its $H^1$ form graph, including the cutoff transition. The nonlocal form $B^*V_zB$ keeps the original $5/2$ weight gain. The same local coordinate change preserves the separated-support exponential estimate. This proves (5) without promoting the momentum-restricted bound (3) to an unrestricted graph estimate.

## Exact compact-source consequence

Let $S$ be a finite column of retained form-dual sources supported where $B=I$. The inverse congruence is exact:

$$
F_z^{-1}=B(F^{\rm nf}_z)^{-1}B^*,\qquad
\boxed{S^*F_z^{-1}S=S^*(F^{\rm nf}_z)^{-1}S.}
\tag{14}
$$

The outgoing condition is unchanged because the radial displacement is $O(r^{-2})$, its differential tends to one, and the channel multipliers tend to the identity. Equation (5) permits the same physical-side weighted Neumann construction on a sufficiently distant exterior. Thus the actual compact-source response may be written

$$
\boxed{
\mathscr B_\tau(\kappa)
=S^*\left[I+G_{0,\Lambda}(z)W_z\right]^{-1}
G_{0,\Lambda}(z)S,
\qquad z=\tau-\kappa^2/2,
}
\tag{15}
$$

with all retained open, threshold, and closed channels present. This is the same matrix as the original response with $V_z$, not a response obtained by dropping the cutoff transition or replacing the Schur inverse. Its interaction now has the actual four-power bound (3) at bounded radial momentum and the exact global bound (5).

A compact physical source can acquire an exponentially decaying retained tail after complementary elimination. In that case its retained column must be replaced by $B^*S_{\rm eff}(z)$ in (15). The full block congruence $\operatorname{diag}(B,I_Q)$, or the explicit source transformation in [radial threshold coordinate](radial-threshold-coordinate.md#compact-response-and-conormal-data), proves the identical physical response. Compact physical support alone does not justify leaving $S_{\rm eff}$ unchanged.

Equations (3) and (15) settle the bounded-physical-radial-momentum extension of the removed order-$r^{-3}$ coefficient. They do not give a full compact-source asymptotic expansion: the mixed and high-momentum parts of its inverse have not been replaced by a controlled elliptic reduction, and the next order-$r^{-4}$ coefficient is not evaluated. Nor does a finite-order integer tail estimate itself exclude later logarithms or prove a meromorphic germ. The established weighted physical eigenpole theorem remains the threshold resolvent conclusion.
