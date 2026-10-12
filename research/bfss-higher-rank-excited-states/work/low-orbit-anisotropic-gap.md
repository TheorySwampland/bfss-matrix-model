# Low-orbit anisotropic gap

Date: 2026-10-12. Status: new actual internal-channel deduction, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full for this continuation. This note proves a uniform small-relative-degree energy gap without a compact angular cone or a ratio condition on the first three target rows. Its inputs are the exact harmonic tensor rule, the bounded internal fourth row, and the fully anisotropic internal remainder.

## Result

Write a dominant target label on either Spin(9) weight lattice as

$$
\lambda=(n,b,m,r),\qquad n\ge b\ge m\ge r\ge0,
\qquad E_0=(bm)^{2/3},\qquad \Omega=b^{2/3}m^{-1/3}.
\tag{1}
$$

There are fixed constants $m_*,g>0$ such that, whenever $m\ge m_*$, every admitted scalar-vacuum internal channel of relative harmonic degree $\ell\le n/2$ satisfies

$$
\boxed{e_2(\mu)\ge\tau+gE_0.}
\tag{2}
$$

Here $\tau$ is the target's own exact ordinary or exact positive-superspin threshold, with either prescribed sign. The admitted coefficient may have the finite ordinary support required by the actual superspin reconstruction. All those fixed representation shifts are included in $m_*$; $g$ is independent of $b/m$, $r/m$, and $n/b$. The statement also holds for internal color types whenever their angular support obeys the same scalar-harmonic relation.

In particular, (2) holds eventually along every family $n\ge b\ge m\to\infty$. It requires neither the combined core/exterior overlap condition nor $\Omega=o(\sqrt n)$. The role of that overlap condition is separate from the internal gap.

Since $\tau\le C_\tau E_0$, equation (2) also gives $e_2(\mu)\ge(1+g/C_\tau)\tau$. This assertion concerns internal channels, not the point spectrum of the full interacting operator.

## Exact angular support

Let $F$ be the fixed center Clifford module, enlarged when needed to cover the bounded ordinary support of an exact superspin label. An admitted coefficient has

$$
V_\lambda\subset V_\mu\otimes\mathcal H_\ell(\mathbb R^9)\otimes F.
$$

There is an intermediate type $\eta$ with

$$
V_\eta\subset V_\mu\otimes\mathcal H_\ell,
\qquad
V_\lambda\subset V_\eta\otimes F,
\qquad
|\eta_i-\lambda_i|\le D,
\tag{3}
$$

where $D$ is fixed. The last inequality is the standard tensor-constituent weight bound already used in the [occupied-label calculation](occupied-channel-label.md#actual-projection-and-remaining-estimate). For the center module $44\oplus84\oplus128$, one may take $D=2$ before the additional fixed transfers.

The [exact harmonic rule](minimal-channel-orbit.md#exact-statement) gives simultaneously

$$
\|\eta-\mu\|_1\le\ell,
\qquad
\min(\eta_i,\mu_i)\ge\max(\eta_{i+1},\mu_{i+1}),
\quad 1\le i\le3.
\tag{4}
$$

Consequently

$$
\boxed{
\mu_i\ge\lambda_i-\ell-D\quad(1\le i\le4),
\qquad
\mu_i\ge\lambda_{i+1}-D\quad(1\le i\le3).
}
\tag{5}
$$

In particular, the coordinate estimate needed in a direct coarse-confinement split is rigorous:

$$
\boxed{\mu_2\ge\max\{b-\ell-D,m-D\}.}
\tag{6}
$$

The same exact harmonic rule yields the stronger [orbital concentration bound](minimal-channel-orbit.md#uniform-orbital-concentration)

$$
|\ell-\eta_1|
\le\|\mu-(\eta_2,\eta_3,\eta_4,0)\|_1.
\tag{7}
$$

Every internal bosonic configuration consists of three spatial vectors, so its orbital fourth row is zero. Tensoring by the fixed internal fermion module therefore bounds the total internal fourth row by a fixed $D_{\rm int}$, independently of color:

$$
0\le\mu_4\le D_{\rm int}.
$$

Define the shifted dropped triple

$$
p=((b-D)_+,(m-D)_+,(r-D)_+).
$$

Equations (3)–(5) imply $\mu_i\ge\eta_{i+1}\ge p_i$ for $i\le3$. Thus the norm on the right of (7) is the sum of nonnegative coordinate differences, and

$$
\boxed{
\sum_{i=1}^3(\mu_i-p_i)
\ge\eta_1-\ell-\mu_4
\ge n-\ell-D-D_{\rm int}.
}
\tag{8}
$$

For $\ell\le n/2$ and $n\ge6(D+D_{\rm int})$, the right side is at least $n/3$. This is the internal angular surplus that supplies the uniform gap.

## Scalar energy estimate

Put $A=F(b,m,r)$ and $K=3\,2^{-2/3}$. The [uniform scalar bounds](low-third-row-angular-core.md#classical-scale-and-bounded-shift) give

$$
K[a(u+v)]^{2/3}\le F(a,u,v),\qquad
K E_0\le A\le4E_0.
\tag{9}
$$

The minimizing first radius of a dominant triple $(a,u,v)$ with $u>0$ obeys

$$
q_1\le a^{4/3}(u+v)^{-2/3}.
$$

The envelope derivatives are its ordered oscillator frequencies. Therefore

$$
\partial_iF\ge\partial_1F=\frac a{q_1}
\ge a^{-1/3}(u+v)^{2/3},\qquad i=1,2,3.
\tag{10}
$$

For the last coordinate at zero, (10) is the right derivative. Continuity at the boundary and integration along a segment suffice; row ties introduce no loss.

Suppose first that

$$
F(\mu_1,\mu_2,\mu_3)<2A.
\tag{11}
$$

For $m\ge2D$, equation (5) gives $\mu_2\ge m/2$. Equations (9) and (11) then imply

$$
K(\mu_1\mu_2)^{2/3}<8(bm)^{2/3},
\qquad
\mu_1<2(8/K)^{3/2}b<32b.
\tag{12}
$$

Along the dominant segment from $p$ to $(\mu_1,\mu_2,\mu_3)$, the first coordinate is at most $32b$ and the second is at least $m/2$. Hence (10) gives

$$
\partial_iF\ge2^{-7/3}b^{-1/3}m^{2/3}.
$$

Combining this with the nonnegative surplus (8) proves

$$
\boxed{
F(\mu_1,\mu_2,\mu_3)-F(p)
\ge\alpha\,n b^{-1/3}m^{2/3}
\ge\alpha E_0,
\qquad \alpha=\frac{2^{-7/3}}3.
}
\tag{13}
$$

The last inequality uses only $n\ge b$. The constant remains positive even as $m/b$ tends to zero.

## Actual internal comparison

The [fully anisotropic remainder theorem](full-anisotropic-su2-remainder.md#yukawa-absorption-and-occupied-channel) gives

$$
e_2(\mu,\text{any color})
\ge F(\mu_1,\mu_2,\mu_3)-C\Omega_+(\mu_1,\mu_2,\mu_3),
\qquad
\tau\le A+C_\tau\Omega_+(b,m,r).
\tag{14}
$$

The same theorem and the bounded-shift estimate give

$$
|F(p)-A|\le C_D\Omega,
\qquad
\Omega_+(b,m,r)\le C\Omega,
\qquad
\frac\Omega{E_0}=\frac1m.
\tag{15}
$$

In case (11), bounds (12) and $\mu_2\ge m/2$ also imply $\Omega_+(\mu_1,\mu_2,\mu_3)\le C\Omega$. Equations (13)–(15) consequently yield

$$
e_2(\mu)-\tau\ge\alpha E_0-C\Omega
\ge\frac\alpha2E_0
\tag{16}
$$

once $m$ exceeds one fixed cutoff.

For the complementary case $F(\mu_1,\mu_2,\mu_3)\ge2A$, equation (9) implies the relative error bound

$$
\frac{\Omega_+(\mu_1,\mu_2,\mu_3)}
{F(\mu_1,\mu_2,\mu_3)}
\le\frac C{\mu_2}\le\frac C m.
\tag{17}
$$

Increase the fixed cutoff so that (14) gives $e_2(\mu)\ge\tfrac34F(\mu_1,\mu_2,\mu_3)$ and $\tau\le\tfrac54A$. Then

$$
e_2(\mu)-\tau\ge\frac14A\ge\frac K4E_0.
\tag{18}
$$

Since $K/4>\alpha/2$, equations (16) and (18) prove (2) with the fixed choice $g=\alpha/2$, after enlarging $m_*$ for every finite representation shift. Both signs and both weight lattices are covered because the support inequalities are necessary for each admitted harmonic degree; prescribing a sign can only remove channels.

## Slow-form consequence

Let $\mathcal B$ be a bounded ordinary neighborhood used in the actual coefficient reconstruction, and put $\tau_0=\min_{\lambda'\in\mathcal B}\tau^J_{\lambda',\chi}$. The threshold comparison in (14) and the finite-shift estimate hold uniformly on this neighborhood. Enlarge $D$ in (3) to absorb this neighborhood and reduce $g$ once. Its admitted channels then have

$$
H_2\ge\tau_0,\qquad
H_2\ge\tau_0+gE_0\quad\text{on }\ell\le n/2.
$$

On a fixed center annulus $|y|\asymp R$, the complementary degrees have $T_{\rm ang}\ge a_0n^2/R^2$ for a fixed $a_0>0$. Choose a fixed $a>0$ with $a\le\min\{a_0,g/2\}$ and set

$$
B_R=a\min\{E_0,n^2/R^2\},\qquad
\theta_R=\frac{B_R}{gE_0}\le\frac12.
$$

The commuting internal and harmonic decompositions then give the actual coefficient-form inequality

$$
\boxed{
q_s[f]\ge(1-\theta_R)q_2[f]
+\theta_R\tau_0\|f\|^2+B_R\|f\|^2.
}
\tag{19}
$$

Radial center kinetic energy can be retained. This is the direct anisotropic replacement for the [compact-cone low-orbit barrier](low-orbit-energy-barrier.md#form-comparison). It is a form inequality on the full admitted coefficient space, not a decomposition of an interacting eigenfunction into invariant channels.

For an exact superspin target with threshold $\tau$, the existing restoration identity uses $\Delta=\tau-\tau_0$. The two-sided anisotropic threshold estimate gives $\Delta=O(\Omega)$, so

$$
\theta_R\Delta
=O\!\left(\frac{\Omega}{E_0}\right)B_R
=O(m^{-1})B_R=o(B_R)
\tag{20}
$$

uniformly in $R$ as $m\to\infty$. Thus the threshold-restoration cost retains a fixed fraction of this barrier. The remaining actual exterior Schur and Clifford-orbit comparison is a separate input to the full gluing theorem.
