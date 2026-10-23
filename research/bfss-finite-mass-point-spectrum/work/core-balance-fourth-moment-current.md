# Balance fourth moment and angular fermion current

Batch 85 continuation: the [actual current-transport theorem](core-balance-current-transport.md) derives the necessary graph coefficient $192$, exact potential-image energy compensation, and a non-Gaussian characteristic/cumulant identity with the angular current retained. The coefficient is a necessary lower bound, not a contradiction with the existing unspecified upper bound. The [mean-observation calculation](core-balance-mean-gradient-energy.md) separately pays an $h$-scale scalar sorting cost; at native heat time this may be only an order-one debit. Actual current control and source avoidance remain unresolved.

## Result

The complete physical charge equations give an exact identity for the balance second moment, which is fourth order in the fermions. After the physical Gauss cancellation and the sum over all sixteen charges, the remaining differential term is an explicit quadratic fermion current. Its principal coefficient is angular and does not cancel. On a normalized component near $r^2=3$, $U=4$, with complete energy $o(h)$ and balance variance $O(h)$, the identity forces

$$
\boxed{\quad
\liminf(\mathcal K-\mathcal F)\ge8\sqrt6-12>0.
\quad}
\tag{1}
$$

Here $\mathcal K$ is the actual quadratic fermion current and $\mathcal F$ is a quadratic force expectation, defined below. Both retain the original section and its environment. The inequality concerns their signed combination, not a positive lower bound for $\mathcal K$ alone.

The new identity expresses the conditional mean-square plus connected fourth-moment defect in terms of the same current and the actual conditional covariance. It does not bound that current by the balance norm or prove a small fourth-moment defect. A concrete horizontal coefficient calculation shows why deleting the current after summing the charges would be incorrect.

These are batch-84 direct derivations, pending independent review. The accepted batch-83 variance threshold is used without rechecking its proof. No uniform graph estimate for $B\Psi$ is assumed. The original finite-mass point-spectrum problem remains unresolved.

## Physical input and cubic test

Use the complete actual physical form, with both fermion parities and all rotation types,

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\\
L=-h^2\Delta+2\Phi+2U\ge0,\qquad
B=\Phi+2U,\qquad U=s^2v,\\
Q_\alpha=-ih\sum_j\Gamma_{\alpha j}\partial_j+P_\alpha,
\qquad \Gamma_{\alpha j}=c(E_je_\alpha),
\qquad P_\alpha=c(\mathbf p e_\alpha),\qquad
\mathbf p=s\mathbf b.
\end{gathered}
\tag{2}
$$

The real frame $\mathbf b$ is the actual quadratic potential frame denoted $b$ in the [physical Gauss cancellation](core-diffuse-equality.md#physical-gauss-cancellation). It is distinguished here from the scalar norm $b=\|B\Psi\|$. The actual Clifford convention is $\{c_a,c_b\}=2\delta_{ab}$.

Let $\Psi$ be a normalized physical form vector on a bounded native capped annulus, or a compactly supported global physical vector there. It may take values in the full fermion space tensored with an unchanged environment. The factorwise physical charge identities must hold on that input. Put

$$
e=q_L[\Psi],\qquad b=\|B\Psi\|,\qquad
p_*^2=\sup 2U,\qquad
g=\|\,|\nabla U|\Psi\|.
\tag{3}
$$

The cap makes $g$ uniformly bounded for a normalized vector on the fixed region. At fixed rank the polynomial multipliers preserve the compact physical form domain. The accepted same-charge identities are

$$
\|Q_\alpha\Psi\|^2=e,\qquad
\{Q_\alpha,P_\alpha\}=2B,\qquad
[B,P_\alpha]=-ihG_\alpha,
\qquad G_\alpha=c(E(\nabla U)e_\alpha).
\tag{4}
$$

Introduce the Hermitian odd multiplier $T_\alpha=\{B,P_\alpha\}/2$. It has Clifford degrees one and three. Direct operator algebra on the physical core gives

$$
\boxed{
\{Q_\alpha,T_\alpha\}
=2B^2+\frac12[[Q_\alpha,B],P_\alpha],
\qquad
T_\alpha\Psi=P_\alpha B\Psi-\frac{ih}{2}G_\alpha\Psi.
}
\tag{5}
$$

Consequently, with the full sixteen-charge average retained,

$$
\begin{gathered}
\mathscr D=\frac1{16}\sum_\alpha[[Q_\alpha,B],P_\alpha],
\qquad
\mathscr R=\frac1{16}\sum_\alpha
\operatorname{Re}\langle Q_\alpha\Psi,T_\alpha\Psi\rangle,\\
\boxed{\quad
b^2=\mathscr R-\frac14\langle\Psi,\mathscr D\Psi\rangle,
\qquad
|\mathscr R|\le\sqrt e\left(p_*b+\frac h2g\right).
\quad}
\end{gathered}
\tag{6}
$$

This tests the charge on $\Psi$ against an actual multiplication image. It does not estimate $Q_\alpha B\Psi$ separately. In particular, if $e=o(h)$, $b^2=O(h)$ and $g=O(1)$, then $\mathscr R=o(h)$ with the explicit finite bound in (6).

## Complete physical commutator

Let $I=(a,k,i)$ with $k<i$, and define

$$
\begin{gathered}
c_I=[y_k,y_i]_{\mathfrak g}^a,\qquad
\mathscr C_I=[y_k,\partial_i]_{\mathfrak g}^a
-[y_i,\partial_k]_{\mathfrak g}^a,\\
Z_Ie_\alpha=e_a\otimes\gamma^{ki}e_\alpha,\qquad
\mathbf b=-\sum_Ic_IZ_I,\qquad
\mathbf G=E(\nabla U),\\
\mathcal J(M)=-\frac i4c^{\mathsf T}Mc
\quad(M\text{ real skew}),\\
M_I=Z_I\mathbf b^{\mathsf T}-\mathbf bZ_I^{\mathsf T},
\qquad
M_G=\mathbf G\mathbf b^{\mathsf T}-\mathbf b\mathbf G^{\mathsf T}.
\end{gathered}
\tag{7}
$$

The scalar $c_I$ is a structure-bracket coefficient; $c(\cdot)$ is Clifford multiplication. Each real curl field has zero divergence. The accepted physical cancellation gives the complete first commutator, including its derivative part,

$$
\boxed{
[Q_\alpha,B]
=h^2s\sum_I c(Z_Ie_\alpha)\mathscr C_I
-ih\,c(\mathbf Ge_\alpha)
}
\tag{8}
$$

on physical inputs. The cubic Gauss term has already canceled in (8); neither its differential remainder nor any outgoing angular component is omitted.

For real frames $V,W$, the Clifford identities needed for the complete label sum are

$$
\begin{aligned}
\frac1{16}\sum_\alpha c(Ve_\alpha)c(We_\alpha)
&=\frac1{16}\operatorname{Tr}(V^{\mathsf T}W)I
+\frac i8\mathcal J(VW^{\mathsf T}-WV^{\mathsf T}),\\
\frac1{16}\sum_\alpha[c(Ve_\alpha),c(We_\alpha)]
&=\frac i4\mathcal J(VW^{\mathsf T}-WV^{\mathsf T}).
\end{aligned}
\tag{9}
$$

Expanding the commutator in (6) using (8)--(9), including the differentiation of $P_\alpha$, gives

$$
\boxed{
\mathscr D
=-16hr^2I
+\frac{ih^2s^2}{8}\sum_I
\{\mathcal J(M_I),\mathscr C_I\}
+\frac{hs}{4}\mathcal J(M_G).
}
\tag{10}
$$

The scalar term is exact. Gamma trace orthogonality gives $\operatorname{Tr}(Z_I^{\mathsf T}Z_J)=16\delta_{IJ}$, so the scalar part from differentiating $P_\alpha$ is

$$
\begin{aligned}
\frac{h^2s^2}{16}\sum_I
\operatorname{Tr}(Z_I^{\mathsf T}\mathscr C_I\mathbf b)
&=-h^2s^2\sum_I\mathscr C_Ic_I\\
&=-h^2s^2\Delta v=-16hr^2.
\end{aligned}
\tag{11}
$$

Here $\Delta v=16Nr^2$ is the accepted [exact divergence](core-diffuse-algebra.md#exact-divergence), and $h^2s^2N=h$. The quadratic derivative terms combine as an anticommutator in (10); its differentiated coefficient is not discarded. The final term has the displayed positive sign because $-i[c(\mathbf Ge_\alpha),P_\alpha]$ contributes the real quadratic lift in (9).

## Actual density and current

Define the unnormalized conditional density and its curl current by

$$
\begin{gathered}
\rho(y)=\operatorname{Tr}_{\mathcal R}|\Psi(y)\rangle\langle\Psi(y)|,
\qquad p(y)=\operatorname{tr}\rho(y),
\qquad \rho=p\sigma,\\
I_I(y)=\frac h{2i}\operatorname{Tr}_{\mathcal R}
\left(
|\mathscr C_I\Psi(y)\rangle\langle\Psi(y)|
-|\Psi(y)\rangle\langle\mathscr C_I\Psi(y)|
\right),\\
\mathcal K=\frac{s^2}{16}\sum_I
\int\operatorname{tr}\bigl(\mathcal J(M_I)I_I\bigr)\,dy,
\qquad
\mathcal F=\frac s{16}
\int\operatorname{tr}\bigl(\mathcal J(M_G)\rho\bigr)\,dy.
\end{gathered}
\tag{12}
$$

The matrices $I_I$ are Hermitian and need not be positive. They are defined from the actual derivative of the full section. Their contractions with quadratic fermion multipliers are not determined by the conditional covariance at a single position.

Since each $\mathscr C_I$ is divergence free, integration by parts gives

$$
\int\operatorname{tr}\bigl(\mathcal J(M_I)I_I\bigr)
=-\frac{ih}{2}
\langle\Psi,\{\mathcal J(M_I),\mathscr C_I\}\Psi\rangle.
\tag{13}
$$

Combining (6), (10) and (13) proves the actual moment identity

$$
\boxed{
\frac{b^2}{h}
=4\langle r^2\rangle+\mathcal K-\mathcal F+\frac{\mathscr R}{h},
\qquad
\left|\frac{\mathscr R}{h}\right|
\le p_*\sqrt{\frac eh}\frac b{\sqrt h}
+\frac g2\sqrt e.
}
\tag{14}
$$

Here $\langle f\rangle=\int p(y)f(y)\,dy$. Equation (14) is an equality for the original source, rather than a frozen occupation or scalar-reference calculation. Inserting the accepted low-energy well threshold $\liminf b^2/h\ge8\sqrt6$ and $\langle r^2\rangle\to3$ proves (1).

At the actual mass energy $e=O(h^{5/3})$, with $b^2=O(h)$ and $g=O(1)$, the displayed remainder satisfies $\mathscr R/h=O(h^{1/3})$. A fixed-buffer scalar cap cutoff with gradient $O(h^{-1/4})$ gives energy $O(h^{3/2})$ instead and hence remainder $O(h^{1/4})$, after normalization when the observed norm stays bounded below. Thus the required small remainder survives the established paid localization scale.

Let $C_y$ be the actual conditional Majorana covariance, $V_{\rm qf}(C_y,J_y)$ its Wick variance for $\Phi(y)$, and $\mathcal M,\mathcal W$ the actual conditional balance mean-square and connected fourth-moment defect defined in the [Gaussian-defect note](core-balance-gaussian-defect.md#actual-fourth-moment-defect). Its exact variance decomposition and (14) yield

$$
\boxed{
\frac{\mathcal M+\mathcal W}{h}
=4\langle r^2\rangle
-\frac1h\int p(y)V_{\rm qf}(C_y,J_y)\,dy
+\mathcal K-\mathcal F+\frac{\mathscr R}{h}.
}
\tag{15}
$$

The force term depends only on quadratic conditional expectations. The remaining new datum is the quadratic fermion current $I_I$. Thus the fourth moment has been converted into an explicit transport identity, but it has not been bounded solely in terms of the conditional covariance or $\|B\Psi\|$. In particular, dropping $\mathcal K$ or estimating it as $o(1)$ from the latter norm alone is not justified.

A scalar phase $\Psi\mapsto e^{i\theta(y)}\Psi$ leaves $\rho$ and all its conditional fermion moments unchanged, but changes the Cartesian current by $I_j\mapsto I_j+h(\partial_j\theta)\rho$. This directly distinguishes the current datum from the covariance density. The same phase also changes the charge residual; it is not a construction of another low-energy section or a claim that its energy cost is negligible.

## Angular coefficient and force

There is a useful Cartesian expression for the surviving coefficient. Let $\mathbf p_j=\partial_j\mathbf p$ and define real skew matrices

$$
N_j=\mathbf p\mathbf p_j^{\mathsf T}-\mathbf p_j\mathbf p^{\mathsf T}.
\tag{16}
$$

If $I_j$ denotes the current in (12) with $\mathscr C_I$ replaced by $\partial_j$, then the derivative of the actual frame gives

$$
\boxed{
s^2\sum_I(\mathscr C_Iy_j)M_I=N_j,
\qquad
\mathcal K=\frac1{16}\sum_j
\int\operatorname{tr}\bigl(\mathcal J(N_j)I_j\bigr),
\qquad
\sum_jy_jN_j=0.
}
\tag{17}
$$

Indeed $\partial_Z\mathbf b=-\sum_I(\mathscr C_Iy\cdot Z)Z_I$, proving the first identity. The final one follows from the degree-two homogeneity $\sum_jy_j\mathbf p_j=2\mathbf p$. Thus the full principal coefficient annihilates a radial derivative even though an individual curl field need not do so. The retained current is angular.

On an annulus put $\nabla_\perp U=\nabla U-(4U/r^2)y$ and $\mathbf G_\perp=E(\nabla_\perp U)$. The accepted normal-spin multiplier is $\overline C=(i/16)\sum_\alpha c(E(y)e_\alpha)P_\alpha$. Its relation to the quadratic lift gives the exact force decomposition

$$
\begin{gathered}
\mathcal F=-2\left\langle\frac{U}{r^2}\overline C\right\rangle
+\mathcal F_\perp,\\
\mathcal F_\perp=\frac s{16}
\int\operatorname{tr}\left[
\mathcal J(\mathbf G_\perp\mathbf b^{\mathsf T}
-\mathbf b\mathbf G_\perp^{\mathsf T})\rho
\right],\\
\boxed{
\frac{b^2}{h}
=4\langle r^2\rangle
+2\left\langle\frac{U}{r^2}\overline C\right\rangle
+\mathcal K-\mathcal F_\perp+\frac{\mathscr R}{h}.
}
\end{gathered}
\tag{18}
$$

For the sign and coefficient, $\overline C=-(s/8)\mathcal J(E\mathbf b^{\mathsf T}-\mathbf bE^{\mathsf T})$. Substitute $\mathbf G=(4U/r^2)E+\mathbf G_\perp$ into (12).

The force has a finite covariance-independent estimate, but not a vanishing one:

$$
\boxed{
|\mathcal F|\le\frac12\langle\sqrt{2U}\,|\nabla U|\rangle,
\qquad
|\mathcal F_\perp|
\le\frac12\langle\sqrt{2U}\,|\nabla_\perp U|\rangle.
}
\tag{19}
$$

For example $\|\mathcal J(M)\|\le\|M\|_1/4$, while $\|\mathbf G\|_{\rm HS}=4|\nabla U|$ and $\|\mathbf b\|_{\rm HS}=4\sqrt{2v}$. These prove (19) directly. No sign of the angular force or current has been assigned.

## Noncancellation at an actual coefficient

The coefficient in (17) does not vanish after the full spinor sum, even in an angular direction orthogonal to the gauge and spatial-rotation tangents. This is a statement about the actual algebraic coefficients, not a proposed low-energy section.

Let $N=2m$ and use trace-orthonormal matrices

$$
T_i=\frac{\sigma_i\otimes I_m}{\sqrt N},\qquad
[T_i,T_j]_{\mathfrak g}=f\epsilon_{ijk}T_k,
\qquad f=\frac2{\sqrt N}.
\tag{20}
$$

Take $y_1=aT_1$, $y_2=b_0T_2$ and all other components zero, with fixed $a,b_0>0$. Test the direction $Z_3=T_3$, $Z_i=0$ for $i\ne3$. Then

$$
\begin{gathered}
r^2=a^2+b_0^2,\qquad
U=\frac{2d}{N^2}a^2b_0^2,\qquad
\left\|\sum_i y_i^2\right\|_{\rm op}^{1/2}=\frac r{\sqrt N},\\
\mathbf p=-sab_0f\,e_3\gamma^{12},\qquad
\partial_Z\mathbf p=sf\left(ae_2\gamma^{13}-b_0e_1\gamma^{23}\right),\\
N(Z):=\mathbf p(\partial_Z\mathbf p)^{\mathsf T}
-(\partial_Z\mathbf p)\mathbf p^{\mathsf T},\qquad
N(Z)_{32}=-t_0\gamma^{23},\qquad
t_0=s^2f^2a^2b_0=4\frac d{N^2}a^2b_0.
\end{gathered}
\tag{21}
$$

The direction is radial-orthogonal because $y_3=0$. A gauge tangent also has zero third spatial component. A spatial-rotation tangent has its third component in $\operatorname{span}(T_1,T_2)$, orthogonal to $T_3$. Thus the displayed nonzero coefficient is not restricted to one of those tangent directions.

Both off-diagonal blocks of the real skew $N(Z)$ contribute to its Hilbert--Schmidt norm. With $D_{\mathcal F}=2^{8d}$, the exact infinite-temperature quadratic moment gives

$$
\frac1{D_{\mathcal F}}\operatorname{tr}\mathcal J(N(Z))^2
=\frac18\operatorname{Tr}N(Z)^{\mathsf T}N(Z)
\ge4t_0^2,
\qquad
\|\mathcal J(N(Z))\|\ge2t_0.
\tag{22}
$$

For comparison with the cubic test, write its symmetric principal symbol in the momentum convention $-ih\partial_j$. From (5) and (10), the averaged coefficient of that symbol is $-h\mathcal J(N_j)/8$. Consequently

$$
\boxed{
\left\|-\frac h8\mathcal J(N(Z))\right\|
\ge h\frac d{N^2}a^2b_0.
}
\tag{23}
$$

This is an order-$h$ surviving coefficient, rather than a coefficient vanishing faster than the natural balance scale. Taking $a^2=1$, $b_0^2=2$ gives $r^2=3$, $U\to4$ and a bounded color cap. The negative-offset gate $G-2U>0$ is not established for this example and is not asserted. No actual physical packet is constructed.

At each such even rank the Cartesian coefficient is a nonzero polynomial in $y$. Thus an algebraic identity cannot set the entire coefficient to zero on a nonempty open negative-offset well either: vanishing on an open set would force polynomial vanishing everywhere. This observation supplies no rank-uniform lower size of the coefficient in that well, no probability of visiting it and no lower bound for its expectation in an actual source.

## Domain and remaining control

The equalities begin on compact smooth physical inputs. The frame multipliers preserve physicality, so (8) may also be applied to $P_\alpha\Psi$ in the commutator calculation. At fixed rank the compact coefficient bounds and physical form approximation justify (5)--(14) for the stated inputs. Zero native Dirichlet trace or compact interior support removes the boundary term in (13). No charge is required to preserve a native operator domain or spectral interval.

The new identity retains the whole fourth moment through an explicit signed angular current and a quadratic force expectation. It gives a necessary nonzero current-force combination at the scalar well, and it identifies the conditional transport datum missing from a covariance-only estimate. It does not control $\mathcal K$ from $\|B\Psi\|$, does not make $\mathcal M=o(h)$ or $\mathcal W=o(h)$, and does not furnish a sharp upper balance coefficient. Any such conclusion requires an additional bound for the retained actual current or a further signed identity.

The research-unit entry was reread in full. Accepted inputs are the physical Gauss cancellation, the curl divergence, the native Clifford normalization, the batch-83 conditional variance decomposition and its physical uncertainty threshold. One focused helper supplied the conditional-current viewpoint and the explicit horizontal noncancellation example. The cubic test, full physical commutator sum, force decomposition and finite source remainder are derived here. No other unit, forum, `AGENTS2.md`, old-note edit, shared metadata or commit was used.
