# Fixed-tail high-row resolvent

Date: 2026-10-12. Status: new synthesis of the angular-uniform exterior form, the all-angular free resolvent, and a compact Casimir barrier. The deduction has not been independently reviewed. The energy ceiling is fixed; no polynomial dependence of the angular cutoff on that ceiling is established.

## Result

Fix an ordinary SU(3) lower tail $(b,m,r_4)$ with $m>4$, on either weight lattice, and let $\lambda_n=(n,b,m,r_4)$. Fix $E_{\max}<\infty$. There are a first-row cutoff $N$ and constants $C_s$ such that

$$
\boxed{
\sup_{\substack{n\ge N,\ 0\le\operatorname{Re}z\le E_{\max}\\
0<|\operatorname{Im}z|\le1}}
\left\|\rho^{-s}(H_{3,\lambda_n,\chi}-z)^{-1}\rho^{-s}\right\|
\le C_s,
\qquad s>1,
}
\tag{1}
$$

for both conjugation signs. Here $\rho=(1+|X|^2)^{1/2}$, and the estimate is on the actual physical ordinary restriction. Incoming and outgoing strong weighted boundary values exist throughout $[0,E_{\max}]$, including admitted internal thresholds. In particular,

$$
\boxed{\sigma_{\rm p}(H_{3,\lambda_n,\chi})\cap[0,E_{\max}]=\varnothing
\qquad(n\ge N).}
\tag{2}
$$

The previous finite total point count already implied qualitative eventual absence at bounded energy. The added result here is an actual uniformly bounded incoming/outgoing inverse, with an explicit contraction test for its first-row cutoff. It controls the complete matching problem without requiring a lower bound on an exponentially small radiation entry. It neither excludes positive eigenvalues at unbounded energy nor gives a high-energy power law for $N(E_{\max})$.

## Uniform exterior inverse

The [fixed-tail channel form](fixed-tail-channel-current.md#one-window-for-the-tower) constructs one actual finite internal window, one physical cut and Gram-normalized embedding, and one sufficiently distant exterior

$$
\Omega_R=\{\widetilde r>R\}
$$

for the whole first-row tower. All center derivatives remain in the full $H_y^1$ graph. Its complementary gap is uniform above the chosen energy ceiling, and its exact retained form is

$$
F_{n,z}=K_{n,\Lambda}-z+V_{n,z},
\qquad
\|V_{n,z}\|_{X_{-s}^0\to Y_s}
\le C_VR^{2s-5/2}.
\tag{3}
$$

Use $1<s<5/4$ initially. The constants in (3) are independent of $n$ and of the magnetic-state dimension. They concern a fixed finite internal spectral window and the complete center graph, not a bound for one fixed harmonic degree. Both stable sign patterns can be included by taking the larger constant and a common window.

The new free ingredient is the [all-angular nine-dimensional bound](su2-zero-free-resolvent.md#statement), rather than a fixed-order Hankel estimate:

$$
\|G_{0,n}^\pm(z)\|_{Y_s\to X_{-s}^0}
\le C_0R^{2-2s}.
\tag{4}
$$

Apply it to each internal energy shift $z-e_a$. The finite window makes all those shifts lie in one bounded energy set. It includes open, closed and zero-energy free blocks. The estimate is uniform over every relative harmonic degree and the fiber dimension, so the growing centrifugal turning radius does not change $C_0$.

Choose the common exterior radius so that

$$
\theta=C_0C_VR^{-1/2}<\frac12.
\tag{5}
$$

Then

$$
G_{n,z}^\pm=(I+G_{0,n}^\pm V_{n,z})^{-1}G_{0,n}^\pm
\tag{6}
$$

is a uniformly bounded exact retained inverse. Reconstructing with the actual complementary inverse gives the full physical exterior inverse $\mathscr R_{{\rm ext},n}^\pm(z)$ from the existing Feshbach formula. In particular,

$$
\boxed{
\|\mathscr R_{{\rm ext},n}^\pm(z)f\|_{L^2_{-s}}
\le C_{\rm ext}\|f\|_{L^2_s},
}
\tag{7}
$$

uniformly in the tower and the bounded spectral set. Compact subsets also have uniform local $H^1$ output bounds. The physical source-to-retained map is form-dual bounded; the complementary reconstruction preserves the indicated weighted $L^2$ spaces. These are the same global weighted maps used in [global exterior Feshbach reduction](global-exterior-feshbach.md), with the angular uniformity established in the fixed-tail companion.

For nonreal $z$, the complementary resolvent identity extends (3) over the stated bounded strip. The additional difference is the actual product of two complementary resolvents with the same coupling maps; their weighted graph bounds are uniform because the real part stays below the fixed complementary gap. The local fast Schur estimates consequently have the same bounds with $|z|$ bounded. No self-adjointness of $V_{n,z}$ is needed for the Neumann contraction. The incoming and outgoing real boundary inverses follow by strong limits of the free blocks and the uniformly convergent series. At a threshold use the zero Green block supplied by the all-angular free theorem.

No boundary datum with nonzero trace is estimated by (3). Every inverse and every application of the contraction has zero Dirichlet trace on the actual exterior. This point permits the gluing below without an unproved fast boundary-layer conormal estimate.

## Fixed compact barrier

Choose several nested invariant radii outside $R$, all fixed independently of $n$, and let $\Omega_c$ be a bounded invariant core containing them. Write $R_c=\sup_{\Omega_c}|X|$. The finite fermionic angular shift gives a fixed $D$ such that

$$
\frac12\|\nabla u\|^2
\ge \frac{(n-D)_+^2}{2R_c^2}\|u\|^2
\tag{8}
$$

for physical type-$\lambda_n$ functions supported in this core. Invariance of its boundary lets the angular generators act tangentially, so the same estimate applies to its Dirichlet form and to invariantly cut-off solutions. The BFSS quartic potential is nonnegative and its Yukawa norm is bounded by $C_FR_c$ there.

Reserve half of the kinetic form in (8). For $\operatorname{Re}z\le E_{\max}$,

$$
\operatorname{Re}q_z[u]
\ge\frac14\|\nabla u\|^2+g_n\|u\|^2,
\qquad
g_n=\frac{(n-D)_+^2}{4R_c^2}-C_FR_c-E_{\max}.
\tag{9}
$$

Above an explicit core onset, $g_n\ge c_c(n-D)^2$. Thus the actual core Dirichlet inverse exists and obeys

$$
\|R_{{\rm int},n}(z)f\|_2\le C(n-D)^{-2}\|f\|_2,
\qquad
\|R_{{\rm int},n}(z)f\|_{H^1}\le C(n-D)^{-1}\|f\|_2.
\tag{10}
$$

There are no interior poles in this high-row core regime. The constants are determined by the fixed core geometry, $E_{\max}$ and the actual linear Yukawa bound.

The same barrier suppresses transfer across a fixed source-free collar. If $(H_3-z)u=0$ on the support of a real invariant cutoff $\eta$, the exact localized energy identity is

$$
\operatorname{Re}q_z[\eta u]
=\frac12\||\nabla\eta|u\|^2.
\tag{11}
$$

It remains valid when the support meets the artificial exterior boundary, since $u$ has zero Dirichlet trace there. Equations (9)--(11) imply

$$
\|\eta u\|_2\le \frac{C}{n-D}\|u\|_{L^2(\operatorname{supp}\nabla\eta)},
\qquad
\|\nabla(\eta u)\|_2\le C\|u\|_{L^2(\operatorname{supp}\nabla\eta)}.
\tag{12}
$$

Use an outer cutoff first and then an inner one whose derivative support lies where the outer cutoff is one. This yields the source-free transfer estimate

$$
\boxed{
\|u\|_{H^1(U_{\rm inner})}
\le\frac{C}{n-D}\|u\|_{L^2(U_{\rm outer})},
}
\tag{13}
$$

for fixed separated collar regions. Repeating the nesting yields any prescribed inverse power, but one power is enough below. This is a bound for the full physical solution; no scalar-channel approximation or sign of a nonlocal Feshbach derivative enters it.

## Contractive gluing

Choose a partition $\chi_0+\chi_1=1$, with $\chi_0$ supported in the fixed core and $\chi_1$ zero on a neighborhood of the inner exterior boundary. Choose larger cutoffs $\widetilde\chi_j=1$ on the supports of $\chi_j$. The derivative support of $\widetilde\chi_1$ lies a positive distance inside the region where $\chi_1=0$; $\widetilde\chi_0$ has compact support strictly inside $\Omega_c$. All cutoffs are invariant and fixed independently of $n$.

Define

$$
G_{{\rm app},n}^\pm(z)
=\widetilde\chi_0R_{{\rm int},n}(z)\chi_0
+\widetilde\chi_1\mathscr R_{{\rm ext},n}^\pm(z)\chi_1.
\tag{14}
$$

The genuine differential operator gives

$$
(H_3-z)G_{{\rm app},n}^\pm
=I+K_n^\pm,
$$

$$
K_n^\pm
=[H_3,\widetilde\chi_0]R_{{\rm int},n}\chi_0
+[H_3,\widetilde\chi_1]\mathscr R_{{\rm ext},n}^\pm\chi_1.
\tag{15}
$$

The commutators are first-order compact-collar operators. The first term is $O((n-D)^{-1})$ by (10). In the second term the exterior field is homogeneous around the commutator support; apply (13), then (7). Since all output supports are in a fixed compact collar, the weighted and unweighted local norms are equivalent. Thus

$$
\boxed{
\|K_n^\pm(z)\|_{L^2_s\to L^2_s}
\le\frac{C_{\rm glue}(1+C_{\rm ext})}{n-D}.
}
\tag{16}
$$

Choose $N$ above the core onset and so that

$$
N-D>2C_{\rm glue}(1+C_{\rm ext}).
\tag{17}
$$

The inverse

$$
\boxed{
\mathscr R_n^\pm(z)
=G_{{\rm app},n}^\pm(z)(I+K_n^\pm(z))^{-1}
}
\tag{18}
$$

then solves the full physical equation and has a uniform $L^2_s\to L^2_{-s}$ bound. Every tail in this expression has the actual outgoing or incoming condition. The construction uses only zero-trace exterior inverses and compactly supported commutator sources.

For completeness, uniqueness does not need to be inferred from a right inverse. If $u$ is a homogeneous outgoing weighted solution, choose $\chi$ zero near the inner interface and one outside a fixed larger radius. Exterior uniqueness gives

$$
\chi u=\mathscr R_{{\rm ext},n}^+[H_3,\chi]u.
\tag{19}
$$

Two nested applications of (11), now to the global homogeneous solution in the core, bound the $H^1$ norm on $\operatorname{supp}\nabla\chi$ by $C(n-D)^{-1}$ times a farther compact annular norm where $\chi=1$. Combining with (7),

$$
\|\chi u\|_{L^2_{-s}}
\le\frac{C C_{\rm ext}}{n-D}\|\chi u\|_{L^2_{-s}}.
\tag{20}
$$

Enlarge $N$ once to make that factor less than one. Then $u$ vanishes outside the compact core, and the coercive identity (9) makes the remaining compactly supported homogeneous solution zero. The incoming proof is identical.

For nonreal $z$, (18) is the ordinary physical resolvent. The uniform bound and strong limits of the exterior factors give (1) and the claimed boundary values. Larger weights follow from multiplication by the bounded factor $\rho^{-(s-s_0)}$ after choosing $1<s_0<\min(s,5/4)$.

## Matching consequence and limit

For every $n\ge N$ and $0\le E\le E_{\max}$, the actual outgoing matching problem has no nonzero homogeneous solution. Hence every exact finite core realization in [finite core radiation matrix](finite-core-radiation-matrix.md) satisfies

$$
\ker A_{n,E}\cap\ker T_{n,E}=\{0\}.
\tag{21}
$$

This concludes the joint-kernel question in the stated large-first-row, fixed-ceiling regime. It does not claim a positive lower bound for a particular radiation entry, or for the mixing block by itself. The free coefficient may be super-exponentially small, as computed in [fixed-tail radiation tunnelling](fixed-tail-radiation-tunnelling.md); the contraction proves global uniqueness without trying to resolve that coefficient.

The cutoff (17) is quantitative in the actual exterior and compact-collar constants, but those constants have not been numerically evaluated. Their dependence on a growing internal window or on $E_{\max}\to\infty$ has not been controlled here. Thus (1) supplies no fixed power-law region $E\le c n^\alpha$ and no conclusion about the unbounded positive point-spectrum assertion. It strengthens the qualitative bounded-energy angular finiteness by constructing the actual uniform outgoing/incoming inverse, including every admitted threshold.
