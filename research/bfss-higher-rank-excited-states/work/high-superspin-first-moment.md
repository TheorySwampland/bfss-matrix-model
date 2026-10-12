# High-superspin first moment

Date: 2026-10-12. Status: a new first-spatial-moment theorem for actual SU(3) eigenfunctions at sufficiently high fixed superspin, away from a specified discrete set of internal thresholds. It uses the accepted fast-slice identities and the unit's preceding projection and Fourier deductions. The combined derivation has not been independently reviewed. It is not an absence theorem or a positive-eigenvalue construction.

Batch-008 update: [high-superspin-polynomial-moment.md](high-superspin-polynomial-moment.md) iterates the weighted argument to all finite polynomial moments and then proves ambient Schwartz regularity, with the same angular cutoff and exceptional energy set. The [uniform first-moment consequence](high-superspin-point-spectrum.md) gives locally finite point spectrum in each fixed sector away from that set. The first-step proof below remains the basis of both extensions.

Batch-011 update: [actual complementary reconstruction](threshold-complement-reconstruction.md) improves the complete eigenfunction charge defect to weight $5/2$. [Threshold channel decay](threshold-channel-decay.md) removes the internal-threshold exclusion from the first moment and proves every spatial moment $p<5$, with a stronger uniform point-spectrum consequence. The earlier proof below remains a historical intermediate result.

## Result

Let $\Pi_9$ be the original physical internal SU(2) projection onto the full reducing sum of ordinary types $\mu_2\ge9$, and let

$$
\Sigma_9=\sigma(H_2|_{\operatorname{Ran}\Pi_9}).
$$

Let $\psi$ be an actual physical SU(3) eigenfunction in an exact positive superspin/color-conjugation sector $(\kappa,\chi)$. Then

$$
\boxed{\quad
\kappa_3\ge13,\quad H_3\psi=E\psi,\quad E>0,\quad
E\notin\Sigma_9
\quad\Longrightarrow\quad
\int\sqrt{1+|X|^2}\,|\psi(X)|^2\,dX<\infty.
\quad}
$$

Both conjugation signs are included. The set $\Sigma_9$ is discrete with finite multiplicities and has no finite accumulation point. Excluding this entire set is sufficient; no claim is made that every one of its values is an admitted threshold of the particular superspin sector. The proof does not address $E\in\Sigma_9$ and does not bound the number or energies of positive eigenvalues.

The key new estimate is an actual globally extracted coefficient $v$ whose boundedly regularized slow residual satisfies

$$
\langle y\rangle^{3/2}(1+K)^{-1}(K-E)v\in L^2.
$$

The [fractional channel criterion](fractional-channel-moment.md) then gives its first center moment. The local weighted charge estimate by itself had only one radius power and was insufficient for this step.

## Internal coercivity

The coercivity and weighted dual facts in this section and the next are also proved, with explicit constants and domains, in [high-type-channel-coercivity.md](high-type-channel-coercivity.md).

Write $T=-\Delta_B/2$, $V=V_{4,\mathrm{int}}$, and $V_Y$ for the internal Yukawa multiplier. Equation (8) of [su2-explicit-threshold.md](su2-explicit-threshold.md), at kinetic coefficient $1/2$, gives on the entire internal reducing sum $\mu_2\ge m$

$$
T+V\ge\frac{3d_m}{\sqrt2}\mathcal A(B),\qquad
d_m=8+\max(0,\lceil m-6\rceil).
$$

The same note gives $\|V_Y(B)\|\le16\sqrt2\,\mathcal A(B)$ and $\mathcal A(B)\ge|B|/2$. At $m=9$, $d_m=11$, so, as closed forms,

$$
\boxed{T+V\le33H_2,\qquad |B|\le2\sqrt2\,H_2}
$$

on $\operatorname{Ran}\Pi_9$. Uniform form equivalence extends the core inequalities to the whole reducing sum. The kinetic bound and internal radius bound imply compactness of its form inclusion by local Rellich compactness and radius tightness. Its kernel is zero; in particular $\Sigma_9$ is a discrete positive set with finite multiplicities. The later [occupation estimate](su2-global-occupation-bound.md) supplies the explicit lower bound $H_2|_{\Pi_9}\ge4$.

For the exact slow superspin projector $P=P^W_{\kappa,\chi}$, ordinary total constituents lie in $\kappa\otimes F_{16}$, hence have $\lambda_3\ge\kappa_3-2$. The original ordinary $2+1$ branching rule gives $\mu_2\ge\lambda_3-2$. Therefore

$$
\operatorname{Ran}P\subset\{\mu_2\ge\kappa_3-4\},\qquad
\Pi_9P=P\quad(\kappa_3\ge13).
$$

This concerns the original physical internal coordinates, not the sharper recoupled multiplicity label. Since the slow charges $S_\alpha$ commute with exact superspin, $\Pi_9S_\alpha P=S_\alpha P$. The projection $\Pi_9$ commutes with all center-coordinate multipliers.

## Weighted dual estimate

Put $A=H_2$, $K=A-\Delta_y/2$, $r=\langle y\rangle$, and

$$
J_0=(1+K)^{-1}P,\qquad
J_1=S_\alpha(1+K)^{-1}P.
$$

The gapped projection lemma in [fractional-channel-moment.md](fractional-channel-moment.md#gapped-superspin-projection) applies with internal gap $a=4$. It bounds $P$ on center-weight spaces of exponents $0\le s\le2$ in every internal energy graph scale. Self-adjointness extends this to negative exponents.

Factor $J_\nu=B_\nu P$, where in center Fourier variables

$$
B_0(p)=(1+A+|p|^2/2)^{-1},\qquad
B_1(p)=S_\alpha(p)(1+A+|p|^2/2)^{-1}.
$$

The symbols $(1+A)^{1/2}B_\nu(p)$ and $p_jB_\nu(p)$ have uniformly bounded derivatives through order two, using the affine dependence of $S_\alpha(p)$ and $S_\alpha(p)^2=A+|p|^2/2$. Product rules, interpolation, and adjoints give, for $|t|\le2$,

$$
\|r^t(1+A)^{1/2}J_\nu f\|
+\sum_j\|r^t\partial_{y_j}J_\nu f\|
\le C_t\|r^tf\|.
$$

This factorization treats the Haar projector as a bounded operator, not as a pointwise Fourier multiplier. Since $r^tJ_\nu f$ remains in $\operatorname{Ran}\Pi_9$, the coercivity inequality applies to that entire output. Consequently, if $\mathcal C(B)^*\mathcal C(B)\le cV(B)$, then at $s=3/2$

$$
\boxed{
r^{-s}\mathcal C J_\nu r^s,\qquad
r^{-s}\partial_{B_j}J_\nu r^s,\qquad
r^{-s}\partial_{y_j}J_\nu r^s
\ \text{are bounded on }L^2.
}
$$

No coercivity estimate is applied to an individually expanded Clifford word or a separately differentiated superspin projector. The derivative and commutator outputs may be ambient tensor-valued vectors.

## Retained diagonal cancellation

Use the exact intrinsic moving slice from [positive-energy-projection.md](positive-energy-projection.md). At a scalar base $c$, choose a local orthonormal fast frame $L(c)$ with connection $L^t\,dL=0$ at that point. In the exact orbit-slice differential

$$
\begin{pmatrix}
I&0&B\\ C_t&I&D\\ C_\ell&0&K_e
\end{pmatrix},
$$

one then has $C_t=0$ at that scalar base, while $D=\Pi_{e^\perp}[w,c]=0$ because the scalar center vector points along $e=c/|c|$. Thus the only new leading $tp_t$ term from changing the fast frame vanishes there. Terms involving $C_\ell B$ are quadratic in the fast displacement $z$; after $z=t/\sqrt h$, they retain the smaller classes $h^{-1/2}t^2p_t$ and $h^{-1}t^2p_b$. The moving density differs from the fixed-slice density by $1+O(z^2)$ and introduces only correspondingly smaller terms.

The remaining order-one diagonal is exactly the accepted fixed-slice diagonal compression, which vanishes at scalar blocks. The covariant section agrees there with the scalar vacuum, and its Berry form vanishes there: in internal directions this is $P(dP)P=0$ in the phase obtained from the scalar reference section; in center directions it is the accepted scalar-vacuum Berry identity.

Consequently the combined retained nondifferential defect, including the bra derivative, is bounded in physical coordinates by

$$
C\left(\frac{|B_{\mathrm{int}}|}{r^2}+r^{-5/2}\right).
$$

Here the first term follows from smoothness in $b-c=B_{\mathrm{int}}/r$, and the second from the $h^{-1/2}$ corrections with $h=r^3$. The statement concerns the combined diagonal coefficient, not each orbit-spin, density, and connection term separately.

At weight $r^{3/2}$ its square is bounded by

$$
C\left(\frac{|B_{\mathrm{int}}|^2}{r}+r^{-2}\right)|f|^2
\le C(1+|B_{\mathrm{int}}|)|f|^2
$$

on the fixed tube $|B_{\mathrm{int}}|\le\delta r$. Thus the internal first moment pays for this term. The discarded component is multiplied by a bounded fast bra of size $r^{-1}$, and its previously proved first moment pays for the same $3/2$ weight. Slow derivative remainder coefficients have size $r^{-3/2}$ or smaller and are controlled after integration by parts against $J_\nu$, using the weighted dual estimate above. The leading fast bra has adjoint norm at most $Cr^{-3/2}\|\mathcal C(B)f\|$ and is controlled by the same dual estimate without requiring a commutator moment of the source.

## One global extraction

The covariant line has an exact dilation law. If $d_f$ is the real fast dimension and

$$
(\mathcal D_\lambda v)(t)=\lambda^{d_f/4}v(\sqrt\lambda\,t),
$$

the frozen formula gives

$$
E_\alpha(\lambda b)\mathcal D_\lambda
=\sqrt\lambda\,\mathcal D_\lambda E_\alpha(b).
$$

The momentum coefficients are homogeneous of degree zero in $b$, and the linear-fast potential coefficients have degree one; the intrinsic direction $e=c/|c|$ is unchanged. Thus $P_\alpha$, its spinor average, its isolated top projection, and the normalized scalar-reference section all obey the same dilation covariance. In particular

$$
\chi_B(Y)=R^{d_f/4}\chi_{B/R}(\sqrt R\,Y)
$$

is independent of the choice of $R>0$. This is a physical fast section on the entire small conic tube, not a family of incompatible dyadic choices.

In the intrinsic coordinates write the slow variable as $(B_{\mathrm{int}},y)$, put $r_0=|y|$, and work where $r_0$ is larger than a fixed positive constant. Choose one smooth invariant cutoff

$$
\tau=\eta(r_0)\,
\tau_{\mathrm{int}}(|B_{\mathrm{int}}|^2/r_0^2)\,
\tau_f(|Y|^2/r_0^2),
$$

equal to one on a smaller $2+1$ tube and supported on a slightly larger fixed tube. Here $\eta$ is only an inner radial cutoff; there is no outer radial cutoff. Choose all supports inside the uniform covariant-line neighborhood. An enlarged cutoff $\tau_+$ is chosen equal to one on the support of $\tau$ and its derivatives, with support still inside that neighborhood.

Use the exact physical orbit-slice density $j(B,Y)$ and define $L$ by contraction of the flat pullback of $\tau\phi$ against $\chi_B$. This density, section, and cutoff are ordinary-Spin(9)- and color-conjugation-equivariant. Let $u$ be that flat pullback and $f=L\phi$. There is no annular index in $L$.

For estimates choose smooth functions $\beta_R(r_0)$ with $\sum_R\beta_R^2=1$ on the slow support, bounded overlap, and $|\beta_R'|\le C/R$. Since they depend only on the slow variable, the old localized extraction is exactly

$$
L_R\phi=\beta_RL\phi.
$$

Its physical annulus satisfies $|X|\asymp r_0\asymp R$ on the tube. The results of [weighted-covariant-charge-defect.md](weighted-covariant-charge-defect.md) therefore apply to these cutoffs.

In particular $\sum_Rq_K[\beta_R f]<\infty$. Local domain membership and the identity

$$
\sum_R\beta_R[S_\alpha,\beta_R]=0
$$

show that $S_\alpha f$ is the $L^2$ sum of the localized derivatives. Equivalently, compact outer cutoffs and closedness give $f\in D(S_\alpha)$. No position moment is required in this step.

Put $F_\alpha=S_\alpha L-LQ_\alpha$. The exact local identity is

$$
F_{\alpha,R}\phi
=\beta_RF_\alpha\phi+[S_\alpha,\beta_R]f.
$$

The local one-radius estimate and $|[S_\alpha,\beta_R]|\le C/R$ imply

$$
\|rF_\alpha\phi\|^2
\le C\bigl(q_3[\phi]+\|\phi\|^2\bigr),
\qquad r=\langle y\rangle.
\tag{10}
$$

Every term of the global defect has slow support in the fixed tube or in a compact inner region, so the full slow radius $\rho=(1+|B_{\mathrm{int}}|^2+|y|^2)^{1/2}$ is comparable with $r$ there. Thus also $\rho F_\alpha\phi\in L^2$.

For the stronger estimate below, the exact global charge identity is used before introducing the $\beta_R$. Hence no outer dyadic cutoff source remains. This can also be seen from $L=\sum_R\beta_RL_R$ and the displayed cancellation of $\sum_R\beta_R[S_\alpha,\beta_R]$. It does not require commuting a superspin projector through a radial reconstruction factor.

## Internal moment and projection error

Let $\psi$ lie in the exact positive-energy sector $(\kappa,\chi)$, with $\kappa_3\ge13$. Its finite normalized-charge orbit remains in that same superspin sector. Every orbit vector has ordinary Spin(9) support contained in $\kappa\otimes F_{16}$. The invariant cutoffs and the global extraction preserve that ordinary support. Therefore the unprojected coefficients $L\zeta$ and $L_+\zeta$ for every orbit vector $\zeta$ already satisfy

$$
\Pi_9L\zeta=L\zeta,\qquad
\Pi_9L_+\zeta=L_+\zeta.
$$

Their slow charge-domain membership proved above and the internal coercivity give

$$
\int |B_{\mathrm{int}}|\,|L\zeta|^2<\infty,
\qquad
\int |B_{\mathrm{int}}|\,|L_+\zeta|^2<\infty.
\tag{11}
$$

The global fast complement also has

$$
\int r\,\|(1-P_{\mathrm{cov}}(B))u(B,\cdot)\|_f^2\,dB<\infty,
\tag{12}
$$

and the same holds for the enlarged cutoff. This follows from [covariant-fast-moment.md](covariant-fast-moment.md) and the now identical physical projection on every dyadic annulus.

Apply the normalized-charge mismatch and Haar argument in [weighted-normalized-charge-transfer.md](weighted-normalized-charge-transfer.md) directly to the single global map $L$ on the finite eigenfunction orbit. Its inputs are precisely $L\zeta\in D(S_\alpha)$, the exact ordinary/color covariance, and $\rho F_\alpha\zeta\in L^2$ from (10). The same sign-mismatch identity and full-position multiplier estimate yield

$$
e=(P-1)f\in D(\rho),\qquad f=L\psi.
\tag{13}
$$

There is no sum of nonlocal projected dyadic errors in this application. In particular, no identity of the form $PL=\sum_R\beta_RPL_R$ is used. Equation (13) is stronger than the first-moment error needed for reconstruction.

## Actual tube cutoff source

The global defect contains $T[Q_\alpha,\tau]\zeta$. Its inner radial contribution is compactly supported and has every required moment. The other two boundary contributions have the following bounds.

On the internal boundary, $|B_{\mathrm{int}}|\asymp\delta r_0$ and $|\nabla\tau|\le C/r_0$. Use the enlarged-tube vector $u_+$ and write

$$
u_+=\chi_Bf_++u_{+,\perp}.
$$

The contracted cutoff Clifford coefficient is a uniformly bounded fast bra times $r_0^{-1}$. Its retained contribution therefore satisfies

$$
\|r^{3/2}F_{\mathrm{cut,int}}^{\mathrm{ret}}\|^2
\le C\int_{\{|B_{\mathrm{int}}|\asymp\delta r_0\}}
r\,|f_+|^2
\le C_\delta\int |B_{\mathrm{int}}|\,|f_+|^2<\infty.
$$

Its discarded contribution is bounded by $C\int r\|u_{+,\perp}\|_f^2$, finite by (12). This proof allows the ambient gradient coefficient to depend on the fast coordinate; only its uniform norm and its slow-base support are used.

On the fast boundary, $|Y|\asymp\delta r_0$. The exact tube bound gives $V_4(X)\ge cr_0^2|Y|^2\ge c_\delta r_0^4$. Hence the unconditional inverse-radius estimate already gives

$$
\int_{\mathrm{fast\ boundary}}r\,|\zeta|^2<\infty.
$$

After fast contraction, $|\nabla\tau|\le C/r_0$ proves that this source also belongs to $L^2(r^3\,dB\,dy)$. The stronger transverse exponential estimate would give the same conclusion but is not needed. These arguments apply to every vector of the finite charge orbit.

## Three-half-power residual

Fix one vector $\zeta$ of the finite eigenfunction charge orbit and let $u$ be the flat pullback of $\tau\zeta$. In the following estimates, $r=\langle y\rangle$ and $|y|$ are interchangeable outside the compact inner region. Write $u=\chi_Bf+u_\perp$, where $f=L\zeta$.

The exact global charge identity from the weighted-defect note can be organized distributionally as

$$
F_\alpha\zeta
=\mathcal A_\alpha u
+\sum_j\partial_{z_j}q_{\alpha j}
+h_\alpha,
\qquad z=(B_{\mathrm{int}},y),
\tag{14}
$$

with the following precise bounds:

$$
\begin{aligned}
\|\mathcal A_\alpha(B,y)^*w\|_f
&\le Cr^{-3/2}\|\mathcal C(B)w\|,\\
\|r^{3/2}q_{\alpha j}\|&<\infty,\\
\|r^{3/2}h_\alpha\|&<\infty.
\end{aligned}
\tag{15}
$$

Here $\mathcal C(B)$ is the finite collection of internal commutator multipliers, so $\mathcal C^*\mathcal C$ is a fixed positive multiple of $V_{4,\mathrm{int}}$. No factorization of the fast bra through a smooth choice of independent minors is asserted or needed.

For completeness, each part of (14) has the following origin.

* The leading fast term is $\mathcal A_\alpha u$. Its physical coefficient is $r^{1/2}E_\alpha(B/r)$ after fast dilation. The commutator-sized covariant-line estimate therefore gives its adjoint bound in (15), since $[B/r,B/r]=r^{-2}[B,B]$. This is a pointwise norm estimate for the actual smooth fast bra.
* Every remainder containing a slow derivative has, after fast contraction, a coefficient of size at most $Cr^{-3/2}$ from $h^{-1/2}tp_b$, or the smaller $Cr^{-3}$ from $h^{-1}t^2p_b$. Its physical base derivative has size at most $Cr^{-5/2}$. This follows by differentiating the normalized smooth coefficients and the oscillator section: a physical base derivative costs $r^{-1}$, including the derivative of fast dilation. Thus it can be rewritten as $\partial_{z_j}q_{\alpha j}$ plus a term bounded by $Cr^{-5/2}\|u(B,y)\|_f$. The coefficient of $q_{\alpha j}$ has fast-bra norm at most $Cr^{-3/2}$, proving the second line of (15) from $u\in L^2$. Finite fast-frame trivializations give the same statement intrinsically; differentiating a transition cutoff also costs $r^{-1}$ and belongs to the smaller term.
* Move every fast derivative in the remaining remainder onto its smooth bra. The combined nondifferential bra, including the derivative of the section in the slow charge, has norm at most $Cr^{-1}$. Acting on $u_\perp$, its squared $r^{3/2}$-weighted norm is bounded by $C\int r\|u_\perp\|_f^2$, finite by (12).
* On $\chi_Bf$, the same combined bra has the diagonal bound proved above: $C(|B_{\mathrm{int}}|r^{-2}+r^{-5/2})|f|$. Its $r^{3/2}$-weighted norm is finite by (11) and $|B_{\mathrm{int}}|\le C\delta r$ on the slow support.
* The actual inner, internal-tube, and fast-tube cutoff sources belong to $h_\alpha$ by the preceding section. There is no outer dyadic cutoff source in (14).

All terms placed in $h_\alpha$ therefore have the third bound in (15). The argument uses only derivatives of the known fast kernels and coefficients. It does not assume a globally square-integrable unweighted derivative of the full eigenfunction. The divergence in (14) is initially a weak derivative; the preceding one-radius theorem separately ensures that their actual total $F_\alpha\zeta$ is an $L^2$ vector.

Now set

$$
f=L\psi,\qquad v=Pf,\qquad
g=(1+K)^{-1}(K-E)v.
$$

The two-charge weak identity proved in the weighted-defect note, now for the single global map, gives

$$
g=J_1F_\alpha\psi+J_0F_\alpha(Q_\alpha\psi).
\tag{16}
$$

This is also consistent with the bounded formula $g=[1-(1+E)(1+K)^{-1}]v$, so its initial definition needs no $v\in D(K)$ assumption. The second input $Q_\alpha\psi=\sqrt E\,\Gamma_\alpha\psi$ remains in the finite eigenfunction orbit to which (14)–(15) apply.

Take $s=3/2$. The weighted dual estimate bounds the leading term in (16) by testing against a smooth finite-energy vector $w$:

$$
\begin{aligned}
|\langle r^sJ_\nu\mathcal A_\alpha u,w\rangle|
&=|\langle\mathcal A_\alpha u,J_\nu r^sw\rangle|\\
&\le C\|u\|\,
\|r^{-s}\mathcal C(B)J_\nu r^sw\|\\
&\le C\|u\|\,\|w\|.
\end{aligned}
\tag{17}
$$

The identity uses the self-adjoint commuting factors in $J_\nu$. Crucially, the internal commutator acts on the regularized dual test, where high-type coercivity applies. No internal commutator moment of the source $u$, including its odd fast component, is imposed.

For a divergence term in (14), integration by parts and the other part of the same dual estimate give

$$
\begin{aligned}
|\langle r^sJ_\nu\partial_{z_j}q_{\alpha j},w\rangle|
&\le\|r^sq_{\alpha j}\|\,
\|r^{-s}\partial_{z_j}J_\nu r^sw\|\\
&\le C\|r^sq_{\alpha j}\|\,\|w\|.
\end{aligned}
\tag{18}
$$

Finally $J_\nu$ is bounded on the positive center-weight space $L^2_s$, so the $h_\alpha$ term is bounded by $C\|r^sh_\alpha\|$. Density, the bounded definition of $g$, and closedness of multiplication by $r^s$ justify the passage from the displayed test identities to the actual weighted norm. Equations (15)–(18) prove

$$
\boxed{\quad
\langle y\rangle^{3/2}(1+K)^{-1}(K-E)PL\psi\in L^2.
\quad}
\tag{19}
$$

This is a statement about the physical center variable after the exact nonlocal projection. It is not an estimate on an annulus label.

## Nonthreshold conclusion and reconstruction

The vectors $v=PL\psi$ and $g$ in (19) lie in the fixed internal reducing sum $\operatorname{Ran}\Pi_9$. That sum has compact resolvent by the coercivity argument above. If $E\notin\Sigma_9$, its spectrum has a positive distance from $E$ in a sufficiently small neighborhood and has only finitely many finite-multiplicity eigenvalues below $E$. The hypotheses of [fractional-channel-moment.md](fractional-channel-moment.md) therefore apply to $A=H_2|_{\Pi_9}$ and the nine-dimensional free center. They give

$$
\langle y\rangle^{1/2}v\in L^2.
\tag{20}
$$

Also $v\in D(K^{1/2})$, because $f\in D(K^{1/2})$ and $P$ commutes with $K$. Its physical internal support is still $\Pi_9$, so coercivity gives $\int|B_{\mathrm{int}}||v|^2<\infty$. Thus $v$ has finite first full slow moment. The global projection error (13) has even a second full slow moment; hence $f=L\psi$ has finite first full slow moment as well.

It remains to return to the full eigenfunction. The invariant exterior partition used in the SU(3) exterior-threshold construction has a small $2+1$ tube, a regular singleton region away from its collision boundary, and a region separated from the commuting locus. It can be chosen with the global tube cutoff above as its $2+1$ factor.

In the $2+1$ piece, $|X|\asymp|y|$ on the input support. Fiber orthogonality gives

$$
\int r\,\|u(B,\cdot)\|_f^2\,dB
=\int r\,|f(B)|^2\,dB
+\int r\,\|u_\perp(B,\cdot)\|_f^2\,dB<\infty,
$$

using (12) and the just-proved moment of $f$. The exact unitary density pullback therefore gives the physical first moment of that piece.

In the regular singleton piece, the common scalar-vacuum extraction is exactly ordinary-rotation-equivariant and has only ordinary types with third coordinate at most $4$. The original superspin sector has ordinary constituents $\lambda_3\ge\kappa_3-2\ge11$. Its regular scalar coefficient consequently vanishes identically. The whole regular piece is its fast complement, whose first moment is already proved in [slow-channel-moment.md](slow-channel-moment.md).

On the remaining normalized cone, $V_4(X)\ge c|X|^4$. The inverse-radius quartic estimate gives $\int|X|^3|\psi|^2<\infty$ there, which is more than needed. The compact inner part has finite first moment automatically. Summing the invariant squared partition proves the stated full-space first moment.

The exclusion $E\notin\Sigma_9$ is used exactly in passing from (19) to (20). At a threshold, the nonzero Fourier energy sphere collapses to zero momentum and the cited division argument does not apply. Nothing in this proof removes that exceptional case, proves absence of an embedded eigenvalue, or establishes the existence of any positive point spectrum.
