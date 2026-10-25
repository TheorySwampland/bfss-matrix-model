# Binary quadratic kinetic scalar

Date: 2026-10-25. Batch: 100. The [entry](../ENTRY.md) was reread fully. This note computes the constant Weyl scalar of the pure quadratic-band complementary kinetic return. Its value is $-15/m^5$. The calculation includes the scalar lower terms of this return's momentum tensor; they must not be added again in the final assembly.

## Complementary kinetic operator

Let $I=I_0(b)$ be the normalized quadratic fast section in the actual normal connection, $P=II^*$, $Q=1-P$, and $\mathcal R=QH_f^{-1}Q$. The [exact determinant connection](binary-determinant-flat-connection.md) is zero in the positive-overlap frame. Define physical derivatives
$$
d_a=\nabla_a I,\qquad
e=Q\sum_a\nabla_a^2I,\qquad
D=QT_bI=-i\sum_ad_ap_a-\frac12e .
\tag{1}
$$
Indices run over all twenty-seven child and nine canonical-center coordinates. The normal connection is retained; a radial Kato gauge at the scalar point simplifies its evaluation.

The relevant complementary kinetic return is
$$
K_{\mathrm{kin}}=-D^*\mathcal R D.
\tag{2}
$$
Corrections from the common free kinetic operator enter with an additional slow commutator. Their leading term has order $m^{-5}p^3$, whose constant Weyl part requires three more base derivatives and hence starts at order eight. Thus they do not change the constant order-five coefficient of (2). Common child-potential force terms are assigned to the separate normalized force comparison, rather than included in (2).

Put
$$
M_{ab}=\langle d_a,\mathcal R d_b\rangle,\qquad
u_a=\operatorname{Re}\langle d_a,\mathcal R e\rangle,\qquad
v=\langle e,\mathcal R e\rangle.
\tag{3}
$$
The scalar part of $M$ is real and symmetric. Expanding (2) before imposing $p=0$ gives
$$
K_{\mathrm{kin}}
=-p_aM_{ab}p_b+\frac i2(p_au_a-u_ap_a)-\frac14v
$$
at scalar grade. Since $p_aM_{ab}p_b=\operatorname{Op}^{\mathrm W}(M_{ab}p_ap_b)+\partial_a\partial_bM_{ab}/4$, its constant Weyl symbol is
$$
\boxed{
k_{\mathrm{kin},0}
=-\frac14\partial_a\partial_bM_{ab}
+\frac12\partial_au_a-\frac14v.
}
\tag{4}
$$
All three entries in (4) are evaluated below.

## Metric divergence

The scalar principal coefficient of (2) is $-M_{ab}p_ap_b$. Its second child jet is the sum of the already [certified bosonic and fermionic return columns](binary-fifth-order-child-metric-exact.json); the direct inverse-metric column is excluded. The new fourth-derivative contraction of the fourteen invariant polynomials has weights
$$
(12,24,0,0,0,0,48,144,48,96,192,432,1200,528).
\tag{5}
$$
The factor between this contraction and a tensor double divergence is two. Consequently the child contribution is $-675/m^5$.

At $B=0$, the canonical-center tensor is $M_{CC}=3m^{-3}I_9$. Its double divergence is $-54/m^5$. The first child jet of the mixed virtual coefficient follows by differentiating the actual commuting-root quadratic derivative return, then polarizing the unique one-child color tensor. It is
$$
-M_{ab}p_ap_b\big|_{CB,B}
=\frac{6\kappa}{m^4}\sum_cB_e^c\,p_C\cdot p_B^c,
\qquad \kappa=\sqrt{\frac32}.
\tag{6}
$$
This supplies $-108/m^5$ to the double divergence of $M$, including both ordered mixed slots. Therefore
$$
\boxed{\partial_a\partial_bM_{ab}=-\frac{837}{m^5}.}
\tag{7}
$$
No previous physical metric jet is rerun. The independent [new polynomial ordering calculation](binary-direct-metric-ordering.py) verifies the contraction weights in (5).

## Vacuum Laplacian

For this calculation set $m=1$ after taking physical base derivatives. Let $Z=|z|^2$ for the thirty-two real fast coordinates of covariance $I/2$. The four nonzero first bosonic frequency derivatives are $A_c=I_8\otimes a_c$, with three child matrices satisfying $a_c^2=I_4/2$, and the center matrix $a_E=\kappa I_4$. They obey
$$
\sum_cA_c^2=3I_{32},\qquad
\sum_a\nabla_a^2\Omega=24I_{32}.
\tag{8}
$$
The second identity includes all twenty-four child-transverse and eight center-transverse directions. The pure longitudinal frequency has zero second derivative.

Writing $q_A=z^{\mathsf T}Az-\operatorname{tr}A/2$, the complementary bosonic Laplacian has two- and four-boson parts
$$
e_{\mathrm{bos},2}=-\frac{21}{2}(Z-16)I,\qquad
e_{\mathrm{bos},4}=\frac14\sum_c:q_{A_c}^{\,2}: .
\tag{9}
$$
The colons retain only fourth Gaussian chaos. Gaussian contraction gives squared norms $1764$ and $108$, so their inverse-energy-weighted sum is $1764/2+108/4=909$.

The complementary fermionic Laplacian has only four-excitation output at this base. For each transverse direction, let $\delta_a$ be the two-creation coefficient of $d_a$. If $C$ is the $64\times32$ matrix of creation coefficients of the real fast Majoranas and $N_a=\partial_aD_f$, its entries are
$$
(\delta_a)_{rs}=-\frac12(C^{\mathsf T}N_aC)_{rs}\quad(r<s),
\qquad
e_{\mathrm{fer},4}=\sum_a\delta_a\wedge\delta_a.
\tag{10}
$$
The new exact exterior contraction has 672 nonzero entries and squared norm 1344. This adds $1344/4=336$. Restoring the mass therefore gives
$$
\boxed{v=\frac{909+336}{m^5}=\frac{1245}{m^5}.}
\tag{11}
$$
The vacuum component of the Laplacian is removed by $Q$ throughout; it is not included in these norms.

## Mixed divergence

Only first jets of $u_a$ are required. The center vector is $u_C=42\kappa e/m^4$, with divergence $252/m^5$. The child derivative coefficients are:
$$
\begin{array}{c|c|c|c}
\text{direction}&\text{boson}&\text{fermion}&\text{multiplicity}\\ \hline
\text{longitudinal child}&-82&0&3\\
\text{transverse child}&21&-14&24 .
\end{array}
\tag{12}
$$

Here is an explicit finite calculation of the less immediate entries. The two-excitation part of the Gaussian Laplacian is determined by
$$
E_\Omega=\sum_a\nabla_a^2\Omega-\sum_a(\nabla_a\Omega)\Omega^{-1}(\nabla_a\Omega).
$$
At the scalar point it equals $21I$. For a longitudinal child matrix $A$, the new true-normal third-frequency jets satisfy
$$
\operatorname{tr}(A\,\partial_h\partial_v^2\Omega)
=\begin{cases}-8&\text{parallel child color},\\-4&\text{orthogonal child color}.\end{cases}
$$
The eight canonical-center transverse directions add $-12A$ to $\partial_h\Delta\Omega$. With the inverse-frequency factors retained, this gives the first entry $-82$ in (12). A transverse child direction has $\Omega'=0$ and $\Omega''=I/2$, directly giving $21$.

For the fermionic entry, use the negative one-particle projection $\Pi=(1-\operatorname{sgn}D_f)/2$ and $Y_a=(1-\Pi)\Pi_a\Pi$. The one-particle–hole part of its vacuum Laplacian is $(1-\Pi)(\Delta\Pi)\Pi$. Its first derivative includes derivatives of both outside projections. The new exact third Dirac jet gives
$$
\frac14\operatorname{Tr}_{64}\!\left[
Y_a^*\partial_a\bigl((1-\Pi)(\Delta\Pi)\Pi\bigr)
\right]=-14
$$
for a transverse child direction. The factor $1/4$ includes the real-to-complex trace factor $1/2$ and inverse excitation energy $1/2$. All fast and color components are retained. Longitudinal fermion derivatives vanish. These calculations imply
$$
\boxed{
\partial_au_a=\frac{252+3(-82)+24(21-14)}{m^5}
=\frac{174}{m^5}.
}
\tag{13}
$$

## Result and placement

Substitution of (7), (11) and (13) into (4) proves
$$
\boxed{
k_{\mathrm{kin},0}
=\frac1{m^5}\left(\frac{837}{4}+\frac{174}{2}-\frac{1245}{4}\right)
=-\frac{15}{m^5}.
}
\tag{14}
$$

The [new exact script](binary-quadratic-kinetic-scalar.py), [structured record](binary-quadratic-kinetic-scalar.json) and [execution record](binary-quadratic-kinetic-scalar.txt) contain the new frequency, projector and exterior calculations. The script imports only matrix definitions, not earlier coefficient runs. Its use of the accepted virtual-metric record is the new tensor contraction (5), rather than a repeated physical jet.

Equation (14) is the complementary kinetic sector in the [complete scalar assembly](binary-constant-scalar-assembly.md). Ordinary differentiation of the nonlinear static band, the direct inverse metric and its ordering, density, gauge, and canonical force normalization are assigned separately. In particular the virtual metric ordering in (4) is already included in $-15$ and must not be added again. No child inverse, selected neutral occupation or spectral claim is used. The new calculation awaits independent review.
