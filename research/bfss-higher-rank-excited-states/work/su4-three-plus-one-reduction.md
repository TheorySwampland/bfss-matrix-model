# SU(4) 3+1 binary reduction

Date: 2026-10-14. Batch: 042. Status: a new local SU(4) $3+1$ common-form and Schur reduction with a complete noncommuting SU(3) child. The [entry](../ENTRY.md) was read in full. The new input is the [ungauged SU(3) common form](su3-ungauged-balanced-form.md), together with a [linear curvature bound through the singular commuting stratum](su3-commuting-curvature-bound.md). This note does not assemble a global SU(4) deformation or assert its essential spectrum.

## Result

Let $B=(B_i)_{i=1}^9$ be the entire traceless Hermitian SU(3) child, and let $c$ be the separation between its center and the singleton. Put $R=|c|$ and fix

\[
R>R_0,\qquad |B|<\epsilon R,\qquad |Y|<K_f,
\tag{1}
\]

with small fixed $\epsilon$ and fixed fast width $K_f$. The child has no independent position, energy, occupation, or angular cutoff. Use the actual global SU(3) child map $\Phi_s^{(3)}$ already defined in [cluster-compatible deformation](su3-cluster-compatible-deformation.md), now on its full ungauged form domain, and set

\[
\Psi_s(c,B,Y)=\bigl(e^sc,\Phi_s^{(3)}B,e^{-s/2}Y\bigr).
\tag{2}
\]

The actual local physical form, including its full Gauss metric and density, obeys

\[
\boxed{|q_s-q_0|\le C|s|(q_0+C\|\cdot\|^2)}
\tag{3}
\]

on one completed Dirichlet form domain, uniformly over the unrestricted child in (1). Its positive reference is

\[
q_{\rm ref}=q_3^{\rm ung}+t_C+q_{\rm ext}.
\tag{4}
\]

On a slow annulus $R_*<R<2R_*$, retain the fixed real covariant external fast section. Its projection preserves the actual form domain; the complex complementary form has a uniform energy-dual inverse and Hilbert-space inverse $O(R_*^{-1})$. For a fixed sufficiently small angle $\theta$ and bounded spectral parameter $z$, the exact Schur form is

\[
\boxed{
S_{i\theta}(z)=H_3^{\rm phys}(i\theta)
+e^{-2i\theta}T_C-z+V_{R_*,\theta}(z),
\qquad
\|V_{R_*,\theta}(z)\|_{\mathcal V_K\to\mathcal V_K^*}
\le C R_*^{-\beta_\theta},\quad \beta_\theta>0.
}
\tag{5}
\]

Here $\mathcal V_K$ is the local coefficient form space of the undeformed physical SU(3) child plus center kinetic energy and one. A separate full-model inverse is required before using (5) in a global parametrix.

## Actual ungauged child input

The child Hamiltonian on the full kinematical Hilbert space, with arbitrary spectator variables, satisfies the averaged charge identity

\[
q_3^{\rm ung}[u]
=\frac1{16}\sum_\alpha\|Q_{3,\alpha}u\|^2
=T_B[u]+V_B[u]+V_{F,3}[u]\ge0.
\tag{6}
\]

The gauge term in an individual supercharge square vanishes under the spinor trace. Residual SU(3) covariance can be imposed diagonally with the external spectator after (6); no representation constant enters its positivity.

The [ungauged SU(3) companion](su3-ungauged-balanced-form.md) establishes for the same given global child map

\[
\begin{aligned}
\Phi_s^{(3)}B&=e^sB+\delta_s(B),\\
\|\delta_s\|_\infty+\|D\delta_s\|_\infty
 +\|D^2\delta_s\|_\infty&\le C|s|,\\
|q_3^{\rm ung}(s)-q_3^{\rm ung}|
&\le C|s|(q_3^{\rm ung}+C\|\cdot\|^2).
\end{aligned}
\tag{7}
\]

The last estimate retains every child color-angular representation. This is additional input beyond the earlier physical SU(3) theorem. Copying that theorem with its finite fermion Gauss multiplier replaced by an unbounded child orbital momentum would not prove (7).

The extra issue occurs already in a child $2+1$ chart. In its scalar-center transverse slice, the unreduced coset momentum $\eta$ contributes
$\langle K_e^{-*}\eta,K_e^{-*}\mathsf D^*p_Y\rangle$.
Its coefficient has relative size $|B_2|/R_2$, and it cannot be treated as a decaying finite-spin error. The companion instead uses a true normal slice to the gauge-saturated block-diagonal manifold. Its leading form retains a positive full coset kinetic energy in addition to the ungauged SU(2) child, center, and cancelling fast form.

Returning to the prescribed scalar-center map requires a position-dependent gauge shear. After its finite fermion frame rotation, the exact supercharge chain rule produces $(d\Omega)G$, where $G$ is the **full** gauge generator. The off-block coefficient is $O(|s|/R_2)$ and is controlled by the positive coset kinetic form; residual block components have an additional inverse radius and are controlled by weighted child and fast kinetic forms. A remaining $O(|s|/R_2)$ ambient coordinate error is handled at charge level using weighted Cartesian derivatives. Thus the companion proves (7) for the actual pre-existing global map, without assigning bounded spin to an unbounded gauge covector or invoking a bounded complex gauge-flow operator.

## External geometry and cancellation

On the labeled $3+1$ chart write

\[
b_i=\begin{pmatrix}c_iI_3/4+B_i&0\\0&-3c_i/4\end{pmatrix},
\qquad
Y_i=\begin{pmatrix}0&Z_i\\Z_i^\dagger&0\end{pmatrix},
\qquad Z_i\in\mathbb C^3,\quad Z_e=0,
\quad e=c/R.
\tag{8}
\]

The induced center mass metric is retained in $T_C$; its precise normalization is immaterial for its factor $e^{-2s}$. The singleton projector is the unique nondegenerate rank-one maximum of $\sum_i\operatorname{tr}(PX_i)^2$ in the small relative cone. This gives an intrinsic chart with transverse condition $\sum_i c_iZ_i=0$. Map (2) preserves that condition and the block projector for small real $s$, between the tube and its image.

The external real color space is $\mathbb C^3_{\mathbb R}$, and its adjoint maps are

\[
K_iZ=-i(c_iI_3+B_i)Z,
\qquad
[K_i,K_j]Z=-iF_{ij}Z,
\quad F_{ij}=-i[B_i,B_j].
\tag{9}
\]

Put $\kappa(B)^2=\sum_{i<j}\|F_{ij}\|^2$. Then

\[
\|K_e^{-1}\|\le C/R,\qquad
\|K_i\|\le CR,\qquad
\|[K_i,K_j]\|\le C\kappa(B).
\tag{10}
\]

The complete frozen longitudinal Gauss substitution and metric are

\[
P_e=-K_e^{-1}\sum_{a\ne e}K_ap_{Y_a},\qquad
G=I+\mathsf D\mathsf K^{-1}\mathsf K^{-*}\mathsf D^*,
\qquad T_G=\tfrac12p_Y^TGp_Y.
\tag{11}
\]

In particular $G-I=O(|B|^2/R^2)$ stays inside the fast reference. Using (11) in the frozen supercharges gives

\[
H_{\rm ext}(b)=\frac1{16}\sum_\alpha E_\alpha(b)^2
=T_G+\tfrac12\|J_bY\|^2+\widetilde M(b)\ge0,
\quad (J_bY)_{ij}=K_iY_j-K_jY_i.
\tag{12}
\]

The Clifford contraction of its finite fermion term differs from the actual external Yukawa multiplier only by linear combinations of $K_e^{-1}[K_i,K_j]$. Consequently

\[
\|\widetilde M-V_{F,f}\|\le C\kappa(B)/R,
\qquad
T_Y+R^2|Y|^2\le C(H_{\rm ext}+R).
\tag{13}
\]

There are three external roots when the child commutes. With child eigenvalue vectors $\beta_a$, their separations are $\lambda_a=c+\beta_a$. On each root, for $a_\lambda=\lambda_e$, $u_\lambda=\lambda_\perp$, and $\omega=|\lambda|$,

\[
G_\lambda=I+u_\lambda u_\lambda^T/a_\lambda^2,
\qquad A_\lambda=\omega^2I-u_\lambda u_\lambda^T,
\qquad G_\lambda A_\lambda=\omega^2I.
\tag{14}
\]

Thus the bosonic energy $8\omega$ cancels the fermionic energy $-8\omega$ on each of the three roots, including a commuting child of size comparable to the allowed $\epsilon R$. The total transverse fast dimension is 48. No exact common fast kernel is asserted for a noncommuting SU(3) child.

## Uniform full-form comparison

The actual potential and fermion terms split as

\[
\begin{aligned}
V_4(b+Y)&=V_B+\tfrac12\|J_bY\|^2
 +\langle F_B,F_Y\rangle+V_Y,\\
V_F(b+Y)&=V_{F,3}(B)+V_{F,f}(b)+V_F(Y),
\qquad |\langle F_B,F_Y\rangle|\le C\kappa(B)|Y|^2.
\end{aligned}
\tag{15}
\]

The child form in (6) controls the necessary decaying weights:

\[
\begin{aligned}
\int R^{-1}(T_B+V_B)
&\le R_0^{-1}q_3^{\rm ung}+C\epsilon\|u\|^2,\\
\int R^{-1}\kappa(B)|u|^2
&\le CR_0^{-1}q_3^{\rm ung}[u]
 +C(\epsilon+R_0^{-1})\|u\|^2.
\end{aligned}
\tag{16}
\]

Indeed $R$ is external to the child, $|V_{F,3}(B)|\le C|B|\le C\epsilon R$, and $\kappa\le C(V_B+1)$. The argument holds on arbitrary spectator fibers before restricting the full physical gauge condition.

Multiplying the fast coercivity in (13) by $\kappa/R^2$ gives

\[
|\langle F_B,F_Y\rangle[u]|
\le C\epsilon^2q_{\rm ext}[u]
 +C\int R^{-1}\kappa|u|^2.
\tag{17}
\]

The off-block space remains a two-block symmetric pair: $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$. The exact physical inverse orbit-slice differential consequently has the same matrix form as in [nested binary form](nested-binary-balanced-form.md#undeformed-comparison), with the entire SU(3) child in its slow block. At fixed $a=|Y|$, $b=|B|$, its remainder coefficients relative to the retained full metric are

\[
\begin{array}{c|c}
\text{slow--slow}&Ca^2/R^2\\
\text{slow--fast}&Cab/R^2\\
\text{fast--fast}&Ca^2b^2/R^4\\
\text{slow spin}&Ca/R^2\\
\text{fast spin}&Cb/R^2\\
\text{spin square and density}&C_{K_f}/R^2.
\end{array}
\tag{18}
\]

Only the eliminated **external** Gauss multiplier is finite spin. The unbounded residual SU(3) orbital action stays in $q_3^{\rm ung}$. The external real density determinant now has degree six; its logarithmic derivatives retain the orders in (18). Weighted Cauchy estimates, (13), and (16) therefore give

\[
|q_0-q_{\rm ref}|
\le(C\epsilon^2+C_{K_f}/R_0)q_{\rm ref}+C\|\cdot\|^2.
\tag{19}
\]

This identifies the actual shifted physical domain with the positive reference domain in (4).

Under simultaneous uniform scaling of $c,B$ and inverse square-root scaling of $Y$, the complete external charge scales by $e^{s/2}$, so $H_{\rm ext}$ scales by $e^s$. The child correction $\delta_s$ in (7) is bounded. The external coefficient derivatives satisfy
$\partial_BG=O(R^{-1})$, $\partial_B(J_b^*J_b)=O(R)$, and
$\partial_B\widetilde M=O(1)$.
They give the actual fast-form estimate

\[
|q_{\rm ext}^{\,s}-e^sq_{\rm ext}|
\le C|s|(R_0^{-1}q_{\rm ext}+\|\cdot\|^2).
\tag{20}
\]

The curvature increment is bounded by $C|s|(|B|+1)|Y|^2$, and the anchored kinetic errors in (18) acquire a factor $|s|$. Thus, on the actual compact physical core,

\[
\begin{aligned}
q_s-q_0={}&q_3^{\rm ung}(s)-q_3^{\rm ung}
+(e^{-2s}-1)t_C+(e^s-1)q_{\rm ext}+\mathcal R_s,\\
|\mathcal R_s|\le{}&C|s|
\bigl[(\epsilon^2+C_{K_f}/R_0)q_{\rm ref}+C\|\cdot\|^2\bigr].
\end{aligned}
\tag{21}
\]

The actual ungauged child estimate (7) and (19) prove (3). Closure and polarization are taken only after grouping the cancelling expressions. Coefficient holomorphy then gives the common sectorial realization. Neither a child spectral decomposition nor an exhaustion by compact child supports is used.

## Singular commuting-stratum estimate

The SU(2) rank-one matrix description cannot be applied directly to a nine-tuple of SU(3) matrices. The needed replacement is the following theorem from [commuting curvature bound](su3-commuting-curvature-bound.md).

If a Banach-valued $C^2$ map $F$ on a ball of SU(3) tuples vanishes on every commuting tuple in that ball, then

\[
\boxed{\|F(B)\|\le C\sup\|D^2F\|\,\kappa(B).}
\tag{22}
\]

There is no equivariance hypothesis or loss of power in the commutator. The proof is pointwise and includes the origin. Commuting tuples span the ambient tuple space, so $DF(0)=0$. For $B\ne0$, choose a component with norm comparable to $|B|$. Its traceless Hermitian spectrum has a $2+1$ gap comparable to $|B|$. With that fixed splitting write $B=A+Y$. Then

\[
|Y|\le C\kappa(B)/|B|,
\qquad
\|F(B)-F(A)\|\le C\sup\|D^2F\|\,|B||Y|.
\tag{23}
\]

The denominator cancels. At fixed scalar block centers, the noncommuting part of $A$ is a single SU(2) child, so the earlier rank-one lemma applies to $F(A)$. Its child commutator is at most $C(\kappa(B)+|Y|^2)\le C\kappa(B)$. All line segments used stay inside the original ball. This proves (22) uniformly through the singular strata without selecting a smooth child eigenbasis. The separate [direct-sum induction](commuting-curvature-induction.md) extends this static estimate to fixed higher rank; it supplies no ungauged deformation theorem by itself.

## Covariant vacuum and retained charge

The accepted [neutral fast-line construction](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex) gives one-charge kernel projections $P_v$ with uniform prescribed finite oscillator and parameter derivatives on the small external relative cone. On every commuting SU(3) child they agree with the three-root vacuum from (14).

Apply (22), in oscillator smoothing norm, to $P_v-P_{v'}$, average over the unit spinor sphere, and take the rank-one spectral projection near one. Normalizing against the scalar reference gives an even, exactly covariant section $\Omega$. In physical units it obeys

\[
\|E_\alpha\Omega\|_f\le CR^{-3/2}\kappa(B).
\tag{24}
\]

An independent [normal-Gaussian construction](normal-fast-gaussian-curvature.md) obtains the same estimate directly from $[K_i,K_j]$ and the external gap, with trial energy $C\kappa^2/R^3$. Neither route assigns an exact common zero mode to a noncommuting child.

The complete leading retained coefficient of the actual charge also vanishes on every commuting SU(3) child. To see this, choose a diagonalizing frame only at that commuting tuple.

* The three root vacua have a positive-overlap parallel product section. Diagonal child variations vary only their separation vectors and have zero Berry coefficient. Off-diagonal child variations transform under nontrivial weights of the diagonal torus, which fixes the tuple and section; invariance forces their Berry coefficient to vanish. This also works at a collision or the zero child, since the diagonal torus remains a stabilizer there.
* Each root Gaussian has zero quadratic-bracket expectation, and different roots have zero cross covariance. Fast-fermion-odd terms have zero diagonal.
* A Cartan slow color gives the rootwise orbit-spin/logarithmic-density cancellation; an off-diagonal SU(3) color mixes distinct root factors and has zero diagonal-root trace. The imaginary color trace vanishes in each root plane.
* The moving intrinsic frame contributes divergence $-2\lambda_{a,\perp}\cdot\partial e/\lambda_{a,e}$ on each root. Its expectation cancels the corresponding derivative of $\log j_0=2\sum_a\log|\lambda_{a,e}|$.

These are all terms of the [leading diagonal coefficient](covariant-channel-diagonal-form.md). Applying (22) to that finite-dimensional coefficient gives the actual retained charge error. With a fixed-width even fast cutoff and normalization in $Jf=\Omega f$, define $P=JJ^*$ and $Q=1-P$. Then

\[
\begin{aligned}
\Delta_\alpha&=J^*Q_\alpha J-S_\alpha,
\qquad B_\alpha=Q Q_\alpha J,\\
\|\Delta_\alpha f\|
&\le CR^{-3}(\|\kappa f\|+\|\nabla_{B,C}f\|)
 +CR^{-5/2}\|f\|,\\
\|B_\alpha f\|
&\le CR^{-3/2}(\|\kappa f\|+\|\nabla_{B,C}f\|)
 +CR^{-1}\|f\|.
\end{aligned}
\tag{25}
\]

Here $S_\alpha$ is the exact SU(3)-plus-center charge. All finite moments and cutoff derivatives are uniform in the entire child cone.

## Fixed physical domain and complementary inverse

The section is external-fermion even and exactly residual SU(3)-equivariant and central-neutral. Thus its contraction identifies the retained coefficient with the ordinary physical SU(3) child, tensor the center Clifford factor. There is no equal-size block exchange in $3+1$. Its form is

\[
K_s=H_3^{\rm phys}(s)+e^{-2s}T_C,
\qquad \mathcal V_K=D((K_0+1)^{1/2}),
\tag{26}
\]

with the local slow Dirichlet restriction when appropriate.

The pointwise section derivatives are $O(R^{-1})$. The child charge product rule therefore bounds $q_3^{\rm ung}[Pu]$ by $2q_3^{\rm ung}[u]+CR_0^{-2}\|u\|^2$; only derivatives of $P$ appear in its commutator with the child charge. The fast term is bounded by

\[
q_{\rm ext}[Pu]\le C\int R^{-3}\kappa^2|u|^2+O(R_0^{-m})\|u\|^2
\le CR_0^{-3}q_3^{\rm ung}[u]+C\epsilon R_0^{-2}\|u\|^2.
\tag{27}
\]

The same averaged-charge argument gives $J^*:\mathcal V\to\mathcal V_K$. Hence $P,Q$ preserve the actual common form domain and its slow Dirichlet trace; the cut section has an interior fast support collar. Set $\mathcal V_Q=Q\mathcal V$.

The scalar-center three-root oscillator has a unique fast vacuum and excitation gap $cR$. Its small-cone quadratic comparison with $H_{\rm ext}$ and $P-P_0=O(\epsilon)$ give

\[
q_{\rm ref}[w]\ge c\|R^{1/2}w\|^2,
\qquad w\in\mathcal V_Q.
\tag{28}
\]

Use (19), followed by (3), to obtain directly for small fixed $|s|$ and bounded $z$

\[
\operatorname{Re}(q_s[w]-z\|w\|^2)
\ge c q_{\rm ref}[w]
\tag{29}
\]

once $R_0$ is large. The restricted actual sectorial form therefore has an inverse
$\mathcal R_Q(s,z):\mathcal V_Q^*\to\mathcal V_Q$
with uniform norm. Its Hilbert-space realization is $O(R_0^{-1})$, or $O(R_*^{-1})$ on an annulus. This argument uses quantitative complex coercivity, not analytic continuation of a real gap.

## Retained Schur form

On an annulus $R\asymp R_*$, the finite child Yukawa norm is at most $CR_*$. Consequently

\[
\|\kappa f\|^2+\|\nabla_{B,C}f\|^2
\le C(K_0[f]+R_*\|f\|^2).
\tag{30}
\]

The exact averaged charge identity and (25) give real retained and mixed form estimates

\[
\begin{aligned}
|q_0[Jf,Jg]-K_0[f,g]|
&\le CR_*^{-2}\|f\|_{\mathcal V_K}\|g\|_{\mathcal V_K},\\
|q_0[w,Jf]|+|q_0[Jf,w]|
&\le CR_*^{-1}\|w\|_{\mathcal V_Q}\|f\|_{\mathcal V_K}.
\end{aligned}
\tag{31}
\]

The mixed estimate uses the actual adjoint charge block after transferring fast derivatives onto the known section. The remaining child kinetic and quartic terms are controlled by the complementary energy: the full tube potential controls $V_B$, while (28) absorbs the Yukawa shift $CR_*\|w\|^2$. In this way $\|B_\alpha^*w\|\le CR_*^{-3/2}\|w\|_{\mathcal V_Q}$. It is a Hamiltonian form estimate, not an identification of its mixed block with $B_\alpha$.

For real $t$, transport the section by the actual pullback and child-plus-center pullback: $J_t=U_tJV_t^{-1}$. Its homogeneous part cancels, leaving the bounded child correction $e^{-t}\delta_t$ in its slow argument. Therefore

\[
\|J_t-J\|_{\mathcal V_K\to\mathcal V}\le CR_*^{-1/2},
\qquad
\|J_t^*-J^*\|_{\mathcal V\to\mathcal V_K}\le CR_*^{-1}.
\tag{32}
\]

The factor $R_*^{1/2}$ from the full fast energy explains the first exponent. Child derivatives of the difference are only $O(R_*^{-1})$, and their charge product-rule terms are retained. The real comparisons are between a tube and its image in a larger fixed collar; no dilation-invariant Dirichlet boundary is assumed.

Transport (31) and compare $J_t$ with fixed $J$. The three fixed form maps

\[
E(s)=q_s[J\cdot,J\cdot]-K_s,
\qquad M(s)=q_s[Q\cdot,J\cdot],
\qquad N(s)=q_s[J\cdot,Q\cdot]
\tag{33}
\]

are $O(R_*^{-1/2})$ on a real interval. They are uniformly bounded holomorphic maps on a fixed disk by (3), (7), and the domain bounds above. The [two-constants argument](deformed-binary-schur.md#holomorphic-transfer-of-decay), applied separately to the two mixed maps, gives

\[
\|E(i\theta)\|+\|M(i\theta)\|+\|N(i\theta)\|
\le CR_*^{-\beta_\theta},
\quad
\beta_\theta=\tfrac12\left(1-\tfrac4\pi\arctan\frac{|\theta|}{a}\right)>0
\tag{34}
\]

for a fixed half-disk radius $a$ and $0<|\theta|<a$ within the coercive parameter range. The exact form Schur identity is

\[
S_s(z)=K_s-z+E(s)-N(s)\mathcal R_Q(s,z)M(s).
\tag{35}
\]

Equations (29) and (34) prove (5). The physical local operator domain for Hilbert-space source reconstruction follows from the sectorial form representation theorem. No child operator-core cutoff or high child moment is inserted.

## Overlap geometry and remaining work

For sufficiently narrow relative cones, a commuting configuration cannot simultaneously have a tight $3+1$ cluster and two tight $2+2$ clusters. A direct overlap of their innermost descriptions is therefore not the required gluing interface. Their relevant common refinement is a $2+1+1$ configuration: a double cluster and two separated singleton centers.

On the $3+1$ side of such a collar, the SU(3) child uses its own $2+1$ branch. Both levels of the recursive map scale the coarse centers by $e^s$, the coarse external fast variables by $e^{-s/2}$, and the surviving SU(2) child by $\Phi_s^{(2)}$. On the $2+2$ side, splitting one of its two children gives the same intended coarse prescription. These matching weights alone do not identify the ambient first jets: the scalar-center slices can differ by a vertical gauge shear, just as in the rank-three binary-to-regular transition.

Where all three coarse block separations are bounded below by a fixed multiple of the total radius, the coarse external orbit Gram matrix has inverse $O(R^{-2})$. This is the geometric input for an analytic gauge alignment. The surviving SU(2) child may remain noncommuting and unbounded, so a full regular-Cartan argument cannot replace the needed $2+1+1$ form calculation. One must construct that cluster-normal coordinate and its actual map, prove uniform full-form estimates with the residual child, compare the recursive first jets including bounded child corrections, and estimate the blended physical remainder.

Those mixed $2+1+1$ gluing estimates are not established in this note. The results proved here are the complete local $3+1$ common form, fixed-projection domain, complementary inverse, and decaying physical-child Schur reduction. Together with the separate [two-child $2+2$ reduction](su4-two-child-binary-reduction.md), they remove the two main local unbounded-child reductions without claiming a global SU(4) theorem.
