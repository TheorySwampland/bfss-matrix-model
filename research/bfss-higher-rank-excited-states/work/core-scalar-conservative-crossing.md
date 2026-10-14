# Core scalar conservative crossing

Date: 2026-10-14. Batch: 039. Status: an exact recomputation of one-core coupling mass and a gap-free scalar conservative crossing for the actual filtered squeezed-core family. The crossing lies $O(h^{4/3})$ from its core Rayleigh energy and from at least one actual retained Dirichlet pole. Its imaginary part remains unevaluated, and this scalar crossing is not a crossing of the full-window Hermitian matching matrix. No positive BFSS eigenvalue sequence is established. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the actual positive-background identity in [core Fano reduction](core-fano-reduction.md), the filtered family in [core interface flight](core-interface-flight.md), and the actual constrained reference construction proved in [core background LAP transfer](core-background-lap-transfer.md). The [core-lead example](core-quasimode-matching.md#no-crossing-model) is used to distinguish the scalar crossing obtained here from a full Hermitian matching zero.

## Result and interpretation

Work in the constructed ordinary type $\lambda_0=(6,6,6,0)$ and canonical-conjugation sign minus, which satisfy the reference construction's admitted-sector condition. Let $a_h$ be a normalized smoothly filtered squeezed-core vector in the full retained Dirichlet window. Write

$$
\lambda_h=\langle a_h,D_ha_h\rangle,
\qquad
d_h=\|(D_h-\lambda_h)a_h\|=O(h^{4/3}),
\qquad
\tau_h=\|G_ha_h\|=O(h^\infty).
\tag{1}
$$

Fix this vector while energy varies. Recompute the exact background by restricting the full physical form to $(J_ha_h)^\perp$, thereby including all the other retained core directions in that background. Its scalar Feshbach function is

$$
f_h(z)=\lambda_h-z-\Sigma_h^{(1)}(z),
\qquad
\Sigma_h^{(1)}(z)
=\int_{[0,\infty)}\frac{t+1}{t-z}\,d\Omega_h^{(1)}(t).
\tag{2}
$$

The new measure is positive and has total mass

$$
0<m_h:=\Omega_h^{(1)}([0,\infty))=O(h^{8/3}).
\tag{3}
$$

For all sufficiently small $h$ on the actual construction sequence, there is an energy $e_{c,h}$ with

$$
\boxed{|e_{c,h}-\lambda_h|\le6\sqrt{m_h}=O(h^{4/3})}
\tag{4}
$$

having one of the following properties:

* The scalar background is regular there and $\operatorname{Re}f_h(e_{c,h}+i0)=0$.
* The energy is an invisible background atom, whose eigenfield is already an actual full physical eigenfield.

In the first alternative put $\gamma_h(e)=\operatorname{Im}\Sigma_h^{(1)}(e+i0)\ge0$. Then

$$
f_h(e_{c,h}+i0)=-i\gamma_h(e_{c,h}).
\tag{5}
$$

The equality $\gamma_h(e_{c,h})=0$ is precisely the additional real matching condition for a full eigenfield with nonzero component along $J_ha_h$. If $\gamma_h(e_{c,h})>0$, the scalar conservative equation has a root while the actual outgoing equation has none there. No lower or upper pointwise bound for this width is obtained.

There is also at least one actual retained Dirichlet eigenvalue $p_h$ with $|p_h-\lambda_h|\le d_h$. Consequently (4) lies $O(h^{4/3})$ from an actual retained pole, without a spacing assumption on that pole or on the other retained levels. The pole is not prescribed in advance.

## Recomputed coupling mass

Suppress $h$ temporarily. Keep the original full retained window $Z$, its Dirichlet matrix $D$, its complete conormal $G$, and its zero-extension isometry $J$. The accepted negative-energy identity is

$$
A_-:=D+1-G^*G
=\bigl[J^*(P+1)^{-1}J\bigr]^{-1},
\qquad I\preceq A_-\preceq D+1\preceq\tfrac52I.
\tag{6}
$$

Let $a\in Z$ be any normalized vector, and define

$$
\lambda=\langle a,Da\rangle,
\quad d=\|(D-\lambda)a\|,
\quad \tau=\|Ga\|,
\quad Q=I_Z-|a\rangle\langle a|,
$$

$$
C_-=\left.QA_-Q\right|_{a^\perp},
\qquad r=Q(D-G^*G)a.
\tag{7}
$$

The omitted core complement has $I\preceq C_-\preceq\tfrac52I$ at this negative reference energy. This is a known positive-form bound, not an unknown real-energy complementary gap. If $a^\perp=0$, terms involving $C_-^{-1}$ are omitted.

For the one-dimensional core $f=Ja$, exact orthogonal form elimination gives

$$
\Sigma^{(1)}(-1)
=\lambda+1-\bigl[\langle f,(P+1)^{-1}f\rangle\bigr]^{-1}.
\tag{8}
$$

The compression in brackets is $\langle a,A_-^{-1}a\rangle$. Taking the ordinary finite Schur complement of (6) relative to $\mathbb Ca\oplus a^\perp$ proves

$$
\boxed{
m:=\Omega^{(1)}([0,\infty))
=\tau^2+\langle r,C_-^{-1}r\rangle.
}
\tag{9}
$$

This identifies the precise additional coupling introduced by moving the other interior levels into the background. It is generally not the original $\tau^2$.

Since $\|G\|\le\sqrt{3/2}$,

$$
\|r-(D-\lambda)a\|\le\sqrt{3/2}\,\tau,
$$

and (9) gives the uniform comparisons

$$
\boxed{\begin{aligned}
\tau^2&\le m\le\tau^2+(d+\sqrt{3/2}\,\tau)^2,\\
\frac15(d^2+\tau^2)&\le m\le4(d^2+\tau^2).
\end{aligned}}
\tag{10}
$$

For the lower bound, $m\ge\tau^2+\tfrac25\|r\|^2$ while $d^2+\tau^2\le2\|r\|^2+4\tau^2$. These estimates use no separation between eigenvalues of $D$.

The coupling is strictly positive for every nonzero normalized vector in an actual retained Dirichlet window. Indeed $m=0$ would imply $Ga=0$ and $r=0$, hence $Da=\lambda a$. Exact-pole Cauchy uniqueness would then force $a=0$. This strict positivity gives no useful polynomial lower bound as $h\to0$.

For an exact retained pole vector, $d=0$ and the sharper consequence is

$$
\tau^2\le m\le\tfrac52\tau^2.
\tag{11}
$$

Thus any particular actual pole whose complete conormal is small has a correspondingly weakly coupled scalar reduction, even without a gap to its neighboring interior poles.

## Actual real-axis coverage

The scalar crossing argument needs real boundary values. Positivity of the measure alone would not justify continuous coverage through arbitrary singular spectrum. Here that coverage follows from the actual admitted-sector construction.

For a compact positive interval, retain a reference Dirichlet window large enough to include both the one-core vector and every interior level near that interval. In its fixed matching chart, the constrained background equation is the principal compression to

$$
\mathscr B_{\rm fin}\oplus(Z_{\rm ref}\cap a^\perp).
\tag{12}
$$

The exterior inverse, the high-boundary inverse, and the reference operator are unchanged. A background matching kernel has zero exterior radiation and therefore the same weighted $L^2$ reconstruction as a full matching kernel. In the constrained form equation the additional Lagrange multiplier along $Ja$ vanishes against all constrained tests. The reference source identity consequently gives, on a background kernel at $p$,

$$
M_{b,K}(e)=-(e-p)\mathcal G_K+(e-p)^2L(e),
\qquad \mathcal G_K>0,
\tag{13}
$$

where $L$ is continuous. The off-diagonal blocks divided by $e-p$ are continuous by the same weighted source pairings. Inverting this finite Schur block gives an isolated spectral pole plus a continuous remainder. Compactness of the real interval and local isolation yield only finitely many background poles. All these statements include the retained internal thresholds; no uniform estimate of their constants as $h\to0$ is needed.

Pairing that resolvent with the actual compact form-dual coupling source gives

$$
\boxed{
\Sigma^{(1)}(e+i0)
=\sigma(e)+\sum_{j=1}^N\frac{c_j}{p_j-e},
\qquad \sigma\in C(I;\mathbb C),\quad c_j\ge0.
}
\tag{14}
$$

The full constrained derivation, including the form-dual source and continuous pole subtraction, is in [core background LAP transfer](core-background-lap-transfer.md). Formula (14) supplies qualitative regular coverage without a quantitative lower bound for any complementary inverse.

At a visible pole $c_j>0$, the real scalar function

$$
F_{m R}(e)=\lambda-e-\operatorname{Re}\Sigma^{(1)}(e+i0)
\tag{15}
$$

tends to $-\infty$ from the left and $+\infty$ from the right. Such a pole cannot bypass a change from a positive value to a later negative value without a regular zero. If a background eigenspace has $c_j=0$, the coupling annihilates that entire eigenspace. Its eigenfields then solve the full physical equation already. This explains the second alternative following (4).

## Positive-measure crossing estimate

The following argument uses only (14), positivity of $\Omega^{(1)}$, and its actual total mass $m$. Suppose $\lambda\in[1/2,3/2]$, $0<m\le1/256$, and set

$$
r=4\sqrt m\le\tfrac14,
\qquad c_\pm=\lambda\pm r,
\qquad s=r/2.
\tag{16}
$$

Assume the compact interval $[\lambda-3r/2,\lambda+3r/2]$ is covered by the actual construction in (14). This is available for the small-$h$ family by choosing one slightly larger positive reference interval initially.

Use the semicircle probability weight

$$
\rho_{c,s}(e)=\frac{2}{\pi s^2}
\sqrt{s^2-(e-c)^2}\;\mathbf1_{|e-c|<s}.
\tag{17}
$$

Its real Cauchy transform $H_{c,s}(t)=\operatorname{PV}\int\rho_{c,s}(e)/(t-e)\,de$ is, with $x=t-c$,

$$
H_{c,s}(t)=
\begin{cases}
2x/s^2,& |x|\le s,\\
2\bigl[x-\operatorname{sgn}(x)\sqrt{x^2-s^2}\bigr]/s^2,& |x|>s.
\end{cases}
\tag{18}
$$

This follows directly by substituting $e=c+s\cos\theta$ in (17). In particular

$$
|H_{c,s}(t)|\le2/s,
\qquad |(t-c)H_{c,s}(t)|\le2,
\qquad
|(t+1)H_{c,s}(t)|\le2+2(c+1)/s.
\tag{19}
$$

Apply Fubini first at positive imaginary height and then take its Abel limit. For the complex transform $H(z)=\int\rho_{c,s}(e)/(z-e)\,de$, the same square-root formula gives $|H(z)|\le2/s$ and $|(z-c)H(z)|\le2$ off the real axis. Hence $|(t+1)H(t-i\eta)|\le2+2(c+1+\eta)/s$, uniformly in $t$. For $0<\eta\le s$ this is an integrable constant against the finite measure, and its real part converges at every $t$, including the endpoints of the semicircle. Dominated convergence and (19) therefore justify the limit. The resulting averaged self-energy satisfies

$$
\left|\operatorname{Abel}\!\int\rho_{c,s}(e)
\operatorname{Re}\Sigma^{(1)}(e+i0)\,de\right|
\le[2+2(c+1)/s]m.
\tag{20}
$$

For either $c=c_\pm$ in (16), the right side is at most $12m/r$. The affine term in (15) averages to $\lambda-c$, giving

$$
\operatorname{Abel}\!\int\rho_{c_-,s}F_{m R}
\ge r-12m/r>0,
\qquad
\operatorname{Abel}\!\int\rho_{c_+,s}F_{m R}
\le-r+12m/r<0.
\tag{21}
$$

To turn these averaged signs into pointwise signs, first treat any interior visible atom of an averaging interval. Its two one-sided limits already provide both signs there. If there is no interior visible atom, the semicircle weight makes a possible endpoint pole integrable; (21) is then an ordinary signed integral and supplies a regular point of the indicated sign. Hence there are $e_L<e_R$ in the left and right averaging intervals with

$$
F_{m R}(e_L)>0,
\qquad F_{m R}(e_R)<0.
\tag{22}
$$

If no visible pole lies between them, continuity gives a zero. Otherwise use the first visible pole to the right of $e_L$; its left-hand limit is negative, so a zero occurs before that pole. The zero lies within $3r/2=6\sqrt m$ of $\lambda$. A zero at an invisible atom has the already-existing full eigenfield described after (15); every other zero lies in the regular scalar background domain.

This proves (4) without a quantitative background gap, a bound for $\sigma'$ or $\sigma''$, a uniform modulus of continuity, or a separation assumption on the finite poles. The positivity of each atomic residue is essential to the pole step.

## Application and scope

For the actual filtered family, the spectral variance satisfies

$$
d_h\le\|(D_h-e_h)a_h\|=O(h^{4/3}),
\qquad e_h=1+h^{4/3}\lambda_{\rm profile}.
\tag{23}
$$

The complete conormal is superalgebraically small. Equation (10) therefore proves (3), and the qualitative reference coverage gives (4). In original units $E=h^{-4/3}$, the scalar conservative center lies within $O(1)$ of $E\lambda_h$ and of at least one actual interior eigenvalue. An $o(1)$ location estimate would require an improved actual residual; it is not implied by a fixed quartic profile.

For an exact retained pole vector with sufficiently small complete conormal, (11) instead gives a scalar conservative center within $6\sqrt{5/2}\,\tau$ of that specified pole. The present filtered family does not by itself supply such a small-conormal exact pole vector, so this is a separate corollary rather than an identification of the pole selected in (4).

The scalar reduction here is exact, but taking its real part does not commute with eliminating the other complex outgoing coordinates. Thus $\operatorname{Re}f_h(e)=0$ need not imply a zero of the full-window Hermitian matching matrix or even of its original core compression. The earlier nonnegative core-lead model displays this directly: its full Hermitian determinant is constantly negative, while its scalar function is

$$
f_L(e)=1-e-\frac{i}{L\sqrt{e-\kappa}},
\qquad e>\kappa,
\tag{24}
$$

whose real part crosses at $e=1$ with strictly positive radiation. The result here therefore respects that counterexample.

What has changed is the existence of an actual scalar conservative center, with a uniform location estimate and no unevaluated real complementary gap. The full stationary question is still the exact value of $\gamma_h$ at such a center, or the separate invisible-atom alternative. Neither the small total coupling mass nor the positive-measure crossing argument decides that value.
