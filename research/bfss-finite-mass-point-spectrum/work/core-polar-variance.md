# Strong polar source and radial polarization

## Result

The interior mean image has an actual Hamiltonian source with an $O(h^2)$ remainder. That identity controls the form norm of the previously norm-small charge remainder. A separate radial Clifford image gives a stronger spectral transition: the actual potential-charge image has mass-window component $O(h^{1/2})$, and the actual constraint image has mass-window component $O(h)$.

The radial identity also determines the sign and size of the compressed mean potential. It gives a quantitative restriction on the positive contraction defect from the [bounded mean-charge hierarchy](core-mean-charge-hierarchy.md). It does not force that defect to vanish.

These are forty-fifth-batch direct derivations, pending independent review. They apply to the actual global physical mass packet and, except where stated otherwise, to the native full Dirichlet packet with compact interior observation. No differentiated image is assigned an artificial boundary condition.

Use the established notation

$$
\begin{gathered}
h=(N^2-1)^{-1},\qquad D=h\partial_x,\qquad
q_\alpha=D-K_\alpha,\qquad Q_\alpha=-iC_\alpha q_\alpha,\\
K_\alpha=x^{-1}a_\alpha+x^2b_\alpha,\qquad
t_\alpha=iC_\alpha b_\alpha,\qquad b_\alpha^2=t_\alpha^2=2V,\\
\mathcal C=f+2x^3V,\qquad
\Pi_\lambda=\mathbf1_{[0,\lambda]}(L),\qquad
0\le\varepsilon\le C_0h^{5/3}.
\end{gathered}
\tag{1}
$$

Fix a real smooth cutoff $\chi$ compactly supported in a fixed annulus, strictly inside the domain in the Dirichlet case. For a unit vector $u\in\operatorname{Ran}\Pi_\varepsilon$, put

$$
\begin{gathered}
m=\chi Du,\qquad z_\alpha=x\chi t_\alpha u,\qquad
w=\chi\mathcal C u,\qquad k_\alpha=C_\alpha\chi u,\\
e_\alpha=Q_\alpha m+3hz_\alpha.
\end{gathered}
\tag{2}
$$

The new source and graph estimates are

$$
\boxed{
\begin{aligned}
\|Lm+6hw\|&\le Ch^2,\\
\|Lk_\alpha-6ihz_\alpha\|&\le Ch^{3/2},\\
\|e_\alpha\|&\le Ch^{4/3},\qquad
q_L[e_\alpha]^{1/2}\le Ch^{11/6},\\
\left\|Q_\beta z_\alpha+\frac1{3h}Q_\beta Q_\alpha m\right\|
&\le Ch^{5/6}.
\end{aligned}
}
\tag{3}
$$

All charge labels run through the sixteen actual charges. The last line retains every mixed outgoing image. It is proved using the new form estimate in the preceding line, rather than by differentiating the old $O(h^{4/3})$ norm bound.

For the same native spectral projection as the input, (3) implies

$$
\boxed{
\begin{aligned}
\|\Pi_\lambda z_\alpha\|&\le C\lambda/h+Ch^{1/2},\\
\|\Pi_\lambda w\|&\le C\lambda/\sqrt h+Ch,\\
\|\Pi_{B\varepsilon}z_\alpha\|&\le C_Bh^{1/2},\qquad
\|\Pi_{B\varepsilon}w\|\le C_Bh
\quad(B>0\text{ fixed}).
\end{aligned}
}
\tag{4}
$$

These are uniform operator bounds from the entire original mass packet, including its continuous part in the global case.

## Strong mean source

In radial half-density coordinates the actual physical Hamiltonian is

$$
L=-D^2+R(x),\qquad
R=\frac{h^2\mathcal L}{x^2}+2xf+2x^4V.
\tag{5}
$$

The angular operator $\mathcal L$ is independent of $x$. Hence the exact coefficient identity is

$$
R'=-2x^{-1}R+6\mathcal C.
\tag{6}
$$

We first control the second radial derivative on the whole interior packet. The [mean-image theorem](core-centered-curvature.md) gives, for any fixed annular cutoff $\zeta$,

$$
\|\zeta Du\|+\|V^a\zeta Du\|\le C_a\sqrt h,
\qquad q_L[\zeta Du]\le Ch^2.
\tag{7}
$$

The actual same-charge drift inequality, applied to the compact physical vector $\zeta Du$, therefore gives

$$
\|D(\zeta Du)\|^2
\le q_L[\zeta Du]+Ch\|V^{1/4}\zeta Du\|^2
+Ch^2\|\zeta Du\|^2
\le Ch^2.
\tag{8}
$$

Subtracting the cutoff derivative in (8), and using a larger fixed cutoff when needed, proves

$$
\boxed{\|\zeta D^2u\|\le Ch.}
\tag{9}
$$

This uniform estimate follows from the actual mean form bound. Fixed-rank interior regularity alone would not supply it.

Now $[L,D]=-hR'$ and $Ru=D^2u+Lu$. Expand all cutoff terms before estimating:

$$
\boxed{
\begin{aligned}
Lm+6h\chi\mathcal C u
={}&\chi DLu+2hx^{-1}\chi Lu\\
&+2h(x^{-1}\chi-\chi')D^2u
-h^2\chi''Du.
\end{aligned}
}
\tag{10}
$$

The vector $Lu$ remains in the same bounded spectral range for either realization. The already established localized first radial derivative bound consequently gives

$$
\|\chi DLu\|\le C\sqrt h\|Lu\|
\le C h^{13/6}.
\tag{11}
$$

The next term in (10) is $O(h\varepsilon)$, the second-derivative term is $O(h^2)$ by (9), and the last term is $O(h^{5/2})$. This proves the first line of (3). Every occurrence of $Lm$ uses a smooth compact physical vector in the original operator domain.

The refined [constraint-image theorem](core-constraint-image.md) now also gives

$$
\|Lm\|\le Ch^{23/16},\qquad
q_L[w]\le Ch^{7/4},\qquad
\|w\|\le Ch^{7/16}.
\tag{12}
$$

The source identity (10) contains more information than these separate bounds.

## Form-small charge remainder

The exact compact potential-charge identity is

$$
Q_\alpha z_\alpha
=2w-x\chi t_\alpha Q_\alpha u
+h(x\chi'-\chi)b_\alpha u.
\tag{13}
$$

All scalar cutoff derivatives have been kept. Apply the same charge to $e_\alpha$ from (2). Since $m$ is compactly supported in the physical interior, $Q_\alpha^2m=Lm$ as an actual differential and operator identity there. Thus

$$
\boxed{
Q_\alpha e_\alpha
=(Lm+6hw)-3h x\chi t_\alpha Q_\alpha u
+3h^2(x\chi'-\chi)b_\alpha u.
}
\tag{14}
$$

The first term is $O(h^2)$ by (10). The established weighted physical charge-image bound gives $\|x\chi t_\alpha Q_\alpha u\|\le Ch^{5/6}$, and the compact potential moments bound the last multiplier image. Therefore

$$
\|Q_\alpha e_\alpha\|\le Ch^{11/6}.
\tag{15}
$$

The vector $e_\alpha$ is compact and physical. Its charge form is independent of label, so

$$
\|Q_\beta e_\alpha\|=q_L[e_\alpha]^{1/2}
=\|Q_\alpha e_\alpha\|.
\tag{16}
$$

Equations (15) and (16) prove the new form estimate and mixed relation in (3). In particular no derivative of a norm-only error was silently assumed. The cancellation of the common constraint source in (14) is the new step.

## Radial Clifford source

The true radial Clifford multiplier is independent of $x$ and obeys $C_\alpha K_\alpha C_\alpha=-K_\alpha$. The same-charge square in (5) consequently gives the exact identity

$$
[L,C_\alpha]=2hK_\alpha'C_\alpha,
\qquad K_\alpha'=-x^{-1}K_\alpha+3xb_\alpha.
\tag{17}
$$

Because $b_\alpha C_\alpha=it_\alpha$, expanding $L(C_\alpha\chi u)$ yields

$$
\boxed{
\begin{aligned}
Lk_\alpha-6ihz_\alpha
={}&C_\alpha\chi Lu
+2hx^{-1}\chi C_\alpha K_\alpha u\\
&-2h\chi'C_\alpha Du-h^2\chi''C_\alpha u.
\end{aligned}
}
\tag{18}
$$

The compact original-packet bounds $\|K_\alpha u\|+\|Du\|\le C\sqrt h$ bound this remainder by $Ch^{3/2}$. This proves the second line of (3), including its phase.

Apply a native spectral projection to (10) and (18). The spectral theorem gives $\|\Pi_\lambda Lg\|\le\lambda\|g\|$ for $g=m,k_\alpha$. Since $\|m\|\le C\sqrt h$ and $\|k_\alpha\|\le C$, this proves (4). It does not require a charge to commute with the native Dirichlet spectral projection.

For completeness the preceding radial edge also controls the mean image itself. The exact anticommutator $\{Q_\alpha,C_\alpha\}=-2iD$ gives

$$
m=\frac i2Q_\alpha k_\alpha
+\frac i2\chi C_\alpha Q_\alpha u
-\frac h2\chi'u.
\tag{19}
$$

Charge-form duality on compact $k_\alpha$ then implies

$$
\boxed{
\|\Pi_\lambda m\|\le C\sqrt\lambda+Ch^{5/6},\qquad
\|\Pi_{B\varepsilon}m\|\le C_Bh^{5/6}.
}
\tag{20}
$$

Thus the successive actual images $m$, $z_\alpha$ and $w$ all have small original mass-window components, with different powers and different total norms.

## Native position-charge identity

There is a stronger native Dirichlet compression for the radial potential charge without an interior cutoff. Put $X_\alpha=xC_\alpha$ and $T_\alpha=x^2t_\alpha$. In Cartesian coordinates $X_\alpha$ is a linear Clifford multiplier. Combining $[L,x]=-2hD$ with (17) gives the exact cancellation

$$
\boxed{
[L,X_\alpha]=-2ihQ_\alpha+6ihT_\alpha.
}
\tag{20a}
$$

Indeed $xK_\alpha'=-K_\alpha+3x^2b_\alpha$ and $b_\alpha C_\alpha=it_\alpha$; the first two derivative terms combine into $-2hC_\alpha(D-K_\alpha)=-2ihQ_\alpha$. This is an actual position-charge commutator, with no spectral projection of its intermediate charge.

For a native full Dirichlet ball or annulus of outer radius $\rho$ in the normalized coordinates, $X_\alpha$ preserves the operator domain. To see this, its bounded linear multiplier preserves the zero form trace; the product commutator in (20a) is in $L^2$ on the domain, so the distributional product lies in the same Dirichlet operator domain. Its multiplier norm is at most $\rho$. Sandwiching (20a) between the native low projections therefore gives

$$
\boxed{
\|\Pi_\lambda T_\alpha\Pi_\varepsilon\|
\le\frac{\rho(\lambda+\varepsilon)}{6h}
+\frac13\sqrt\varepsilon.
}
\tag{20b}
$$

The commutator compression is bounded by $\rho(\lambda+\varepsilon)$, while the actual charge form gives $\|Q_\alpha\Pi_\varepsilon\|\le\sqrt\varepsilon$. At $\lambda=B\varepsilon$ this is $O_B(h^{2/3})$. The global uncut statement would require a radius-domain bound for $X_\alpha\Pi_\varepsilon$ and is not asserted. The compact global conclusions (4) and (20) retain their earlier hypotheses.

## Global second polar relation

For this section let $L$ be the global supersymmetric realization. Keep the bounded normalized charges and common vector from the preceding hierarchy:

$$
\mathsf S_\alpha=Q_\alpha L^{-1/2}P_+,
\qquad v=\frac1{3h}L^{1/2}m,
\qquad P_+=\mathbf1_{(0,\infty)}(L).
\tag{21}
$$

Their normalized Clifford relation and strong commutation with $L$ are the same as in that theorem. The new identities imply

$$
\boxed{
\begin{aligned}
\|z_\alpha+\mathsf S_\alpha v\|&\le Ch^{1/3},\\
\|L^{1/2}(z_\alpha+\mathsf S_\alpha v)\|&\le Ch^{5/6},\\
\|w+\tfrac12L^{1/2}v\|&\le Ch,\\
\|Q_\beta z_\alpha-2\mathsf S_\beta\mathsf S_\alpha w\|
&\le Ch^{5/6}.
\end{aligned}
}
\tag{22}
$$

The second line is (15) divided by $3h$. The third is (10) divided by $6h$. For the fourth, use $Q_\beta Q_\alpha m=\mathsf S_\beta\mathsf S_\alpha Lm$ in the last line of (3), then (10). The normalized product is bounded, so its application to the $O(h)$ remainder is valid.

Thus the second charge array is approximated by bounded Clifford transforms of the actual constraint image. Its antisymmetric part is retained explicitly. This is stronger than a source-subtracted symmetric array and does not assert that the whole second array is small relative to $w$ without a lower observation hypothesis.

The positive spectral moment of the common vector is also identified:

$$
\boxed{
q_L[v]=4\|w\|^2+O(h\|w\|+h^2).
}
\tag{23}
$$

Together with $\|L^{-1/2}v\|^2\le C/h$, this constrains both sides of its actual spectral distribution. In particular $q_L[v]=O(h^{7/8})$ by (12).

If $\|\chi u\|\ge a>0$, the established uncertainty estimate gives $\|w\|\ge c_a\sqrt h$. Equation (4) then yields a relative low-energy estimate for that specific nonzero image:

$$
\frac{\|\Pi_\lambda w\|}{\|w\|}
\le C_a\left(\lambda/h+\sqrt h\right).
\tag{24}
$$

Combined with $q_L[w]\le Ch^{7/4}$, its normalized spectral mass is asymptotically confined between $h^{1+\sigma}$ and $h^{3/4-\sigma}$ for any fixed $0<\sigma<1/4$. The fixed positive observation hypothesis is necessary for this relative statement.

## Radial polarization of the mean potential

There is a quantitative restriction on the remaining contraction defect that uses the actual radial derivative. Let $g$ be any compact physical form vector in the fixed annulus for which the following core calculation is justified; approximation then extends its quadratic identity. The radial charge and its same-charge square give

$$
q_L[C_\alpha g]=\|(D+K_\alpha)g\|^2,
\qquad
q_L[g]-q_L[C_\alpha g]=2h\langle g,K_\alpha'g\rangle.
\tag{25}
$$

Since $K_\alpha g=Dg-q_\alpha g$, radial integration by parts gives the exact identity

$$
\boxed{
\begin{aligned}
\langle g,xb_\alpha g\rangle
={}&-\frac2{3h}\|Dg\|^2
+\frac2{3h}\operatorname{Re}\langle Dg,q_\alpha g\rangle\\
&+\frac h6\|x^{-1}g\|^2
-\frac13\operatorname{Re}\langle g,x^{-1}q_\alpha g\rangle.
\end{aligned}
}
\tag{26}
$$

In particular, for $g=\chi u$, the original packet and the compact radial bound give

$$
\boxed{
\langle\chi u,xb_\alpha\chi u\rangle
=-\frac2{3h}\|D(\chi u)\|^2+O(h^{1/3}).
}
\tag{27}
$$

The error is uniform on the whole unit sphere of the mass packet. Polarization therefore identifies an actual compressed operator:

$$
\boxed{
\Pi_\varepsilon\chi x b_\alpha\chi\Pi_\varepsilon
=-\frac2{3h}(D\chi\Pi_\varepsilon)^*(D\chi\Pi_\varepsilon)
+O_{\mathcal B(\mathcal H)}(h^{1/3}).
}
\tag{28}
$$

Here $D\chi\Pi_\varepsilon$ differentiates the entire cutoff image. Equation (28) identifies the common leading negative operator, rather than only the small difference between two compressed charge labels. It is compatible with a substantial norm of the full outgoing centered potential images.

For the bounded polar notation, let

$$
\mathsf W_\alpha=iC_\alpha\mathsf S_\alpha,
\qquad
\overline{\mathsf W}=\frac1{16}\sum_\alpha\mathsf W_\alpha,
\qquad
\mathsf D=P_+-\overline{\mathsf W}^{\,*}\overline{\mathsf W}.
\tag{29}
$$

These operators and their isometry property make sense for both realizations, with the native charge polar operator in the Dirichlet case. The previously proved approximation is

$$
\|x\chi\overline b u-\overline{\mathsf W}v\|\le Ch^{1/3}.
\tag{30}
$$

Average (27), apply Cauchy--Schwarz against $\chi u$, and then use (30). This gives the actual radial restriction

$$
\boxed{
\|\overline{\mathsf W}v\|\,\|\chi u\|
\ge\frac2{3h}\|D(\chi u)\|^2-Ch^{1/3}.
}
\tag{31}
$$

If $\|\chi u\|\ge a>0$, the refined constraint uncertainty bound gives $\|D(\chi u)\|\ge c_a h^{9/16}$ for large rank. Consequently

$$
\boxed{
\|\overline{\mathsf W}v\|\ge c_a h^{1/8},\qquad
\langle v,\mathsf Dv\rangle
\le\|v\|^2-c_a h^{1/4}.
}
\tag{32}
$$

This prevents maximal centered potential variance on a genuinely observed packet. The gap in (32) tends to zero and does not prove small centered variance. More generally (31) shows exactly how a stronger lower bound on the observed radial kinetic norm would strengthen this restriction; no such global stronger bound is inserted here.

## Remaining requirement

The charge remainder now has a proved form norm, the full second charge array has an actual constraint source, and the radial Clifford image improves spectral evacuation. The common mean-potential compression is negative and determined by the radial kinetic form, giving the quantitative defect restriction (31).

The separate endpoint calculation in [the polar endpoint note](core-polar-endpoint.md) concerns the coefficient fiber and its residual fermion degrees of freedom. It must not be substituted for a physical angular state or a radial spectral vector. Conversely the present kinetic and spectral identities do not yet control the contraction defect strongly enough to separate all centered potential norms or count the surviving coupled physical channels. The original increasing-rank positive point-spectrum problem remains unresolved.
