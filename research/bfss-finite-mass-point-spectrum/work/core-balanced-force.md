# Force on a configuration with small matrix operator norm

## Result

The complete sixteen-charge force identity has a stronger estimate when the individual matrix operator norms are small. This is a supported-vector inequality; it makes no assertion that the actual low packet is concentrated on such configurations.

Put

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad x=|y|,\\
m(y)=\left(\sum_{i=1}^9\|y_i\|_{\mathrm{op}}^2\right)^{1/2},\\
v(y)=\frac12\sum_{i<j}\|[y_i,y_j]_{\mathfrak g}\|_{\mathrm{HS}}^2,
\qquad V(\omega)=s^2v(\omega),\\
\mathcal F(y)=|\nabla_y(s^2v(y))|,
\qquad L=-h^2\Delta_y+2xf+2x^4V.
\end{gathered}
\tag{1}
$$

Here $L$ is the actual normalized physical Hamiltonian, or its true full Dirichlet realization on a fixed natural ball or annulus. All rotation types and both fermion parities are retained. For every physical form vector $z$ supported in $\{x\le\rho,\ m\le m_0\}$,

$$
\boxed{
\|\mathcal Fz\|^2
\le C_\rho\left[s^2m_0^2q_L[z]+(sm_0+1)\|z\|^2\right].
}
\tag{2}
$$

No spectral premise is required. In particular, if $m_0=M/s$ with fixed $M$, then

$$
\|\mathcal Fz\|^2\le C_{\rho,M}(q_L[z]+\|z\|^2).
\tag{3}
$$

The estimate extends to fixed scalar-potential and Yukawa weights by applying it to the actual weighted physical vector. A uniform packet specialization, including the first-derivative cost of localization in $m$, is proved below. This is a forty-fifth-batch derivation from the [complete actual force identity](core-force-packet.md#complete-derivative-tensor).

## Pointwise matrix estimate

Retain the coefficient matrices of the actual force theorem:

$$
\begin{gathered}
A=\sum_i\operatorname{ad}_{y_i}\otimes\gamma^i,
\qquad
K=\sum_{i<j}\operatorname{ad}_{[y_i,y_j]_{\mathfrak g}}\otimes\gamma^{ij},\\
G\xi=\left(\sum_i(\partial_{y_i^a}v)\gamma^i\xi\right)_a,
\qquad M=sAG,\qquad T_\alpha=c(Me_\alpha).
\end{gathered}
\tag{4}
$$

The pointwise adjoint bound and Cauchy–Schwarz over the nine spatial labels give

$$
\|A\|\le2\sum_i\|y_i\|_{\mathrm{op}}\le6m,
\qquad \|A\|_{\mathrm{HS}}^2=32Nx^2.
\tag{5}
$$

Also $\|[y_i,y_j]\|_{\mathrm{HS}}\le2\|y_i\|_{\mathrm{op}}\|y_j\|_{\mathrm{HS}}$, so

$$
v(y)\le C m^2x^2,
\qquad
\|K\|_{\mathrm{HS}}^2=64Nv(y)\le CNm^2x^2.
\tag{6}
$$

Consequently the three terms formerly bounded just on a fixed ball satisfy the sharper pointwise trace-norm inequality

$$
\boxed{
\|A^3\|_1+\|KA\|_1+\|AK\|_1
\le CNm x^2.
}
\tag{7}
$$

Indeed use $\|A^3\|_1\le\|A\|\|A\|_{\mathrm{HS}}^2$ and $\|KA\|_1\le\|K\|_{\mathrm{HS}}\|A\|_{\mathrm{HS}}$; the estimate for $AK$ is identical. No rank factor is introduced by replacing the full Clifford module with a trace average.

## Variable-coefficient force pairing

The already established exact multiplication identity is

$$
\sum_{\alpha=1}^{16}\{Q_\alpha,T_\alpha\}
=-ihc^TDc-32s^2|\nabla_yv|^2I,
\qquad \|Q_\alpha z\|^2=q_L[z],
\tag{8}
$$

where its relevant skew coefficient is

$$
D_{\mathrm{sk}}
=s\left[8A^3-\frac52(KA+AK)-7A(\nabla v)\right].
\tag{9}
$$

The first three terms of (9), (7), and $hsN=s^{-1}$ contribute at most
$Cs^{-1}\int m x^2|z|^2$ to the absolute quadratic pairing. The final term uses the full actual Yukawa bound
$\|\mathcal J(A(Z))\|\le C\sqrt{Nd}|Z|$ and $hs\sqrt{Nd}=1$. Thus

$$
\left|\langle z,-ihc^TDcz\rangle\right|
\le\frac Cs\|m^{1/2}xz\|^2
+C\int|\nabla v|\,|z|^2.
\tag{10}
$$

Furthermore $\sum_\alpha|Ge_\alpha|^2=16|\nabla v|^2$. Equations (4)–(5) give the variable-coefficient column estimate

$$
\sum_\alpha\|T_\alpha z\|^2
\le Cs^2\|m|\nabla v|z\|^2
=\frac C{s^2}\|m\mathcal Fz\|^2.
\tag{11}
$$

Pair (8) with $z$, use symmetry of the actual charge and Cauchy–Schwarz across all sixteen labels, and multiply by $s^2$. The resulting inequality retains the local matrix size:

$$
\boxed{
32\|\mathcal Fz\|^2
\le Cs\,q_L[z]^{1/2}\|m\mathcal Fz\|
+Cs\|m^{1/2}xz\|^2
+C\|\mathcal Fz\|\|z\|.
}
\tag{12}
$$

This is valid for every compact physical form vector; no derivative of $m$ occurs in it. If $m\le m_0$ and $x\le\rho$ on the support, then the first term is at most $Csm_0q_L[z]^{1/2}\|\mathcal Fz\|$, and the second is at most $C\rho^2sm_0\|z\|^2$. Absorbing the first and third terms with Young's inequality proves (2). The additive $1$ in (2) is the contribution from the actual $A(\nabla v)$ term; it has not been discarded.

## First-derivative localization

The function $m$ is invariant under simultaneous color conjugation and is $1$-Lipschitz in the Cartesian Hilbert–Schmidt norm. In fact,

$$
|m(y)-m(\widetilde y)|
\le\left(\sum_i\bigl|\|y_i\|_{\mathrm{op}}-\|\widetilde y_i\|_{\mathrm{op}}\bigr|^2\right)^{1/2}
\le|y-\widetilde y|.
\tag{13}
$$

Fix a real smooth profile $\vartheta$ with $0\le\vartheta\le1$, supported in $[0,c_\vartheta]$, and put

$$
\Theta_{m_0}(y)=\vartheta(m(y)/m_0).
\tag{14}
$$

It is a gauge-invariant Lipschitz scalar multiplier with
$|\nabla\Theta_{m_0}|\le\|\vartheta'\|_\infty/m_0$ almost everywhere. It need not be twice differentiable.
Write $S_{m_0}=\{y:m(y)/m_0\in\operatorname{supp}\vartheta'\}$ for its transition region.

For any real scalar Lipschitz multiplier $g$, the actual Cartesian charge satisfies

$$
Q_\alpha(gz)=gQ_\alpha z-ih\,c(E(\nabla g)e_\alpha)z,
\qquad |E(\nabla g)e_\alpha|=|\nabla g|.
\tag{15}
$$

The last equality follows from the Clifford anticommutation relations, separately in each color component. Consequently,

$$
q_L[\Theta_{m_0}z]
\le2q_L[z]+C_\vartheta\frac{h^2}{m_0^2}\|\mathbf1_{S_{m_0}}z\|^2.
\tag{16}
$$

Apply (2) to $\Theta_{m_0}z$, whose support has $m\le c_\vartheta m_0$. For every physical form vector $z$ supported in $x\le\rho$ this yields

$$
\boxed{
\|\mathcal F\Theta_{m_0}z\|^2
\le C_{\rho,\vartheta}\left[
s^2m_0^2q_L[z]
+(sm_0+1+h^2s^2)\|z\|^2
\right].
}
\tag{17}
$$

Thus the $h^2/m_0^2$ charge cost of the cutoff appears as $h^2s^2=(Nd)^{-1}$ in the force bound, independent of the cutoff scale. This is a bound in the uncut input norm, with no lower bound on the localized norm assumed.
More precisely, its right side can be replaced by

$$
C_{\rho,\vartheta}\left[
s^2m_0^2q_L[z]
+h^2s^2\|\mathbf1_{S_{m_0}}z\|^2
+(sm_0+1)\|\Theta_{m_0}z\|^2
\right].
\tag{17a}
$$

## Fixed weight on an actual packet

Let $\Pi_\eta=\mathbf1_{[0,\eta]}(L)$ with $0\le\eta\le E_0$ for fixed $E_0$, and take a fixed compact radial cutoff $\chi$ in the global case. The native Dirichlet case allows $\chi=1$. Let $P=P(x,V,f)$ be any fixed polynomial with fixed smooth bounded radial coefficients and first radial derivatives. The [actual compact polynomial image theorem](core-mass-scale-resolution.md#global-polynomial-image-and-joint-constraint) and fixed potential moments give

$$
\|\chi P\Pi_\eta\|\le C_P,
\qquad
\|L^{1/2}\chi P\Pi_\eta\|^2
\le C_P(\eta+h^{7/4}).
\tag{18}
$$

Apply (17) to $z=\chi Pu$ for a unit actual packet vector. For $0<m_0\le M_0$ with $M_0$ fixed,

$$
\boxed{
\|\mathcal F\Theta_{m_0}\chi P\Pi_\eta\|^2
\le C_{P,\chi,\vartheta,E_0,M_0}
\left(s^2m_0^2\eta+sm_0+1\right).
}
\tag{19}
$$

Indeed the intermediate right side is
$C_P[s^2m_0^2(\eta+h^{7/4})+sm_0+1+h^2s^2]$; both extra terms are bounded uniformly because $s^2h^{7/4}=O(h^{5/4})$ and $h^2s^2=(Nd)^{-1}$. Only the preceding unrestricted image theorem is used here, so there is no circular use of the new balanced force estimate. For a scalar weight $P=V^k$, the older bound $q_L[\chi V^ku]\le C_k(\eta+(Nd)^{-1})$ already suffices, since $s^2/(Nd)=N^{-2}$.

On a fixed annulus $\rho_-\le x\le\rho_+$, the exact homogeneous identity

$$
\mathcal F^2
=x^6\left(16V^2+|\nabla_SV|^2\right)
\tag{20}
$$

implies the angular version

$$
\boxed{
\|x^{-1}\Theta_{m_0}\chi P|\nabla_SV|\Pi_\eta\|^2
\le C_{P,\chi,\vartheta,E_0,M_0}
\left(s^2m_0^2\eta+sm_0+1\right).
}
\tag{21}
$$

Here $x^{-1}|\nabla_SV|\le\rho_-^{-4}\mathcal F$. In particular (21) includes every fixed $V^{k}$ weight needed when differentiating a polynomial in $V$, with any fixed bounded Yukawa factors.

The same angular bound holds on a ball and for a global cutoff that meets the origin. Insert a fixed radial cutoff outside the established forbidden inner ball and apply (19) there. On its inner complement use the existing exponentially small inverse-radius packet observation and

$$
|\nabla_SV|^2\le8s^2V,\qquad V\le Cs^2,
\qquad \|f\|\le4\sqrt2.
\tag{22}
$$

For example, for $P=V^k$, the squared inner contribution is bounded by $C_ks^{4k+4}e^{-cd}$, independently of $m_0$, because $|\Theta_{m_0}|\le1$. The radial coefficients and a fixed polynomial in $f$ do not change this conclusion. No derivative of $\Theta_{m_0}$ is used in the inner estimate.

At the balanced scale $m_0=M/s$, (19)–(21) reduce to $C_{P,\chi,M}(\eta+1)$. Thus at the actual mass cutoff they give a rank-independent weighted force column, and its contribution to a matrix multiplier form identity has order $h^2$.

## Constraint-weighted input

For use with the actual constraint image, put $\mathcal C=f+2x^3V$ and $0\le\varepsilon\le C_0h^{5/3}$. The [forty-fourth-batch constraint-image theorem](core-constraint-image.md) gives

$$
\|\chi p\mathcal C\Pi_\varepsilon\|^2\le C_ph^{7/8},
\qquad
\|L^{1/2}\chi p\mathcal C\Pi_\varepsilon\|^2\le C_ph^{7/4}
\tag{23}
$$

for every fixed polynomial $p$ with the same radial coefficients. Substitution in (17) retains this small input norm:

$$
\boxed{
\|\mathcal F\Theta_{m_0}\chi p\mathcal C\Pi_\varepsilon\|^2
\le C_p\left[
s^2m_0^2h^{7/4}
+(sm_0+1+h^2s^2)h^{7/8}
\right].
}
\tag{24}
$$

The corresponding localization energy, before any new matrix multiplier argument, is

$$
\|L^{1/2}\Theta_{m_0}\chi p\mathcal C\Pi_\varepsilon\|^2
\le C_p\left(h^{7/4}+h^2m_0^{-2}h^{7/8}\right).
\tag{25}
$$

For the angular force column on a fixed annulus, (24) holds with $\mathcal F$ replaced by $x^{-1}|\nabla_SV|$, up to a fixed radial constant. The inner-ball argument following (22) handles a cutoff meeting the origin as well. Formula (25) records only the scalar localization cost; a sharper energy statement requires the separate matrix multiplier calculation.

## Domain and scope

The exact force identity first holds on a smooth physical core and extends by physical form closure, since its polynomial test multipliers and their derivatives are bounded at each fixed rank on a compact region. Inequality (12) therefore holds before imposing a support restriction or introducing the Lipschitz cutoff. Its use on $\Theta_{m_0}z$ needs only the weak first derivative in (15). Gauge invariance of $m$ preserves the physical constraint, and scalar multiplication preserves a zero Dirichlet trace. No second derivative of an operator norm and no charge invariance of a self-adjoint Dirichlet operator domain is used.

The constants above do not contain a spectral multiplicity factor. The estimates apply to actual packet vectors and actual multiplier images, including global continuous spectral vectors. They do not prove a probability bound for the region $m\le M/s$, a global $\sqrt h$ constraint estimate, a state count, or a positive point-spectrum conclusion.
