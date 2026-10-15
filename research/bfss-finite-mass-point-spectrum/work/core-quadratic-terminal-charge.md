# Ordinary charge of a terminal cluster

## Result

The actual compressed internal charge can be compared with the ordinary physical sum of the terminal-child, center and unchanged bulk charges. The previously coarse $h/r^2$ even-potential estimate improves to $C_Kh/r$ after taking its actual Gaussian mean. The improvement comes from the pair structure of the covariance and the weighted first jet of the graph rotation. It does not require a zero Berry connection or a replacement of the retained leaf matrices by scalars.

An additional selected-spinor refinement gives an equivariant section of the actual frozen vacuum line. Its contraction takes the original physical coefficient into the ordinary terminal-child physical domain. The Berry, density, graph and full Gauss means remain in the comparison, with their complete slow Clifford action.

Keep the original parent parameters and notation

$$
\lambda=hs,\qquad \varepsilon=h/s,\qquad m\asymp h^{5/3},\qquad
g=\sqrt{\lambda r},\qquad
\eta=\sqrt{\varepsilon/r^3},\qquad
\beta=h/r.
\tag{1}
$$

For an actual physical input $\psi$ after the paid internal row and normal cutoff, let $f=J_0^*\psi$ be its actual normalized frozen coefficient in the exact coordinate, density and graph representation. The conclusion proved below is

$$
\|S_v f\|
\le(1+o(1))\|D_v\psi\|+C_K\frac hr\|\psi\|,
\qquad f\in\operatorname{Dom}S_{v,\min}^{\rm ord}.
\tag{2}
$$

Here $S_v$ is the ordinary physical sum of all terminal children, their free centers, the interacting bulk and the outer center, with the inherited $h,s$. At $r=h^{7/48}$ this gives leading form transfer with an error below $m$. At $r=c_0h^{1/6}$ it gives mass-order transfer with a fixed constant depending on $c_0$. The actual native norm capture from the [complete internal charge](core-quadratic-cluster-native.md#full-graph-source) remains available. No lower bound on the original observation or positive point-spectrum atom is inferred.

## Accepted native interface

The input is the [ordinary outer canonical cluster coefficient](core-quadratic-canonical-cluster.md#exact-canonical-cluster-row), so the peeled rank is $k\le K$ and the removed outer fast fermions do not occur in its Gauss representation. Use the actual terminal tuple

$$
b_i=\bigoplus_\alpha(a_{\alpha i}I_{q_\alpha}+X_{\alpha i}),\qquad
|X_\alpha|\le C_Kr,\qquad
d_{\alpha\beta}=|a_\alpha-a_\beta|\ge r,
\qquad \delta_{\rm leaf}\le c_Kr^2.
\tag{3}
$$

The fixed curvature constant is sufficiently small. Every pair has an actual separating component with ordered spectra and a buffered gap. The [complete first-order geometry](core-quadratic-cluster-dynamics.md#complete-first-order-geometry) supplies the exact Coulomb normal coordinate $z\in\ker V_b^*$, graph rotation $R_v$, density and full finite-rank Gauss multiplier. The actual modified frozen charge $E'_v$ includes the linear rotation of the retained slow curvature.

The accepted differential result applies on the paid tube

$$
|z|<R=cr^{7/4},\qquad
T_R=\frac{srR^2}{h}\longrightarrow\infty.
\tag{4}
$$

For its actual normalized cut column $J_0$, put $P_0=J_0J_0^*$ and $Q_0=I-P_0$. The full original minimal compression $C_D=Q_0D_v|_{\operatorname{Dom}D_{v,\min}\cap Q_0}$ has its native inverse $K_D=C_D^\dagger$ and actual range projection $\Pi_D=C_DK_D$. With

$$
A_0=J_0^*D_vJ_0,\qquad B_D=Q_0D_vJ_0,\qquad
\tau=\frac{\sqrt\varepsilon}{r^{5/2}},\qquad
\sigma=\frac{(h/r^2)^2}{g},
\tag{5}
$$

the accepted estimates give, for the actual $f=J_0^*\psi$,

$$
\begin{gathered}
\|A_0f\|\le(1+C_K\tau)\|D_v\psi\|+C_K\sigma\|\psi\|,\\
\|p_s^Pf\|\le C_K\bigl(\|D_v\psi\|+\sqrt\lambda\|\psi\|\bigr),\\
\|\psi\|^2-\|f\|^2
\le C_K\bigl(g^{-2}q_D[\psi]+\tau^2\|\psi\|^2\bigr).
\end{gathered}
\tag{6}
$$

The derivative $p_s^P$ concerns only the finite peeled internal slow coordinates, with its actual Berry and residual Gauss connection. Spectator derivatives commute with $J_0$ and are handled by their unchanged complete forms. These are graph bounds on the true coefficient, not an estimate $q\le e\|\psi\|^2$ imposed on an individual observed vector. The accepted native inverse, its range estimate and its physical dressing are not rederived here.

## Pair covariance

Write $e=(\alpha\beta)$ for an unordered terminal pair. The residual block-center torus acts on its complex normal coordinate with character $e^{i(\theta_\alpha-\theta_\beta)}$. The full linear modified symbol is equivariant for this action. Its kinetic and potential maps preserve each real pair space. In particular, the curvature correction to its linear potential stays in the same pair as its normal argument: the retained curvature is block diagonal.

After the canonical pair scaling, the actual normalized linear symbol has uniformly bounded norm and inverse. Its bosonic quadratic form and fermionic polarization therefore split by unordered pair. The exact bosonic vacuum is a product of centered pair Gaussians, with a possible quadratic phase in each pair. If $Q_e$ is its position covariance and $p_e=-ih\partial_{z_e}$, then

$$
\begin{gathered}
\mathbb E(z_ez_{e'}^{\mathsf T})=0\quad(e\ne e'),\qquad
0<Q_e\le C_K\frac{\varepsilon}{d_e}I,\\
\|\mathbb E(z_ep_{e'}^{\mathsf T})\|\le C_Kh\,\mathbf1_{e=e'},
\qquad
\mathbb E|z|^{2j}\le C_{K,j}(\varepsilon/r)^j.
\end{gathered}
\tag{7}
$$

To see the middle estimate including its phase, write the pair vacuum as
$\Omega_e(z)=c_e\exp(-z^{\mathsf T}H_ez/2+iz^{\mathsf T}L_ez/2)$,
where $H_e>0$ and $L_e=L_e^{\mathsf T}$. The pair-scaled ellipticity gives
$H_e\asymp d_e/\varepsilon$ and $\|L_e\|\le C_Kd_e/\varepsilon$.
Since $Q_e=(2H_e)^{-1}$ and
$p_e\Omega_e=h(L_e+iH_e)z_e\Omega_e$, the assertion follows. It does not require $L_e=0$.

The radial cutoff used in $J_0$ preserves the torus symmetry and the inversion $z\mapsto-z$. It changes each fixed Gaussian moment in (7) by an exponentially small quantity on the scale $T_R$. Hence the product Gaussian formulas can be used for the actual cut column with that explicit error. Cross-pair second moments and odd moments still vanish exactly.

## Weighted graph first jet

The needed improvement is a coefficient calculation before taking the mean. Let $\mathfrak o_e$ be the off-block orbit direction of pair $e$, and let

$$
V_e\xi=([\xi,b_i])_i,\qquad \Lambda_e=V_e^*V_e,
\qquad
T_{z,e}\xi=P_s[\xi,z_e].
\tag{8}
$$

The actual pair estimates give $\Lambda_e\asymp d_e^2I$ and
$\|T_{z,e}\|\le C_K|z_e|$. Here $P_s$ in (8) means the retained block-diagonal matrix component; its Clifford counterpart below is distinguished by context.

At $z=0$ the differential of the normal parametrization is orthogonal in the slow, normal and naturally weighted orbit variables. To first order, its slow output is
$\dot b+P_s[\xi,z]$. Therefore the inverse-transpose slow momentum column has fast orbital part
$-V_e\Lambda_e^{-1}T_{z,e}^*p_s$.
The derivative of the normal constraint contributes an orbit-valued correction to the slow tangent, but no first-order slow-to-slow block in this inverse. A change of normal frame only changes the covariant normal derivative.

Let $C_{s,v}^0$ denote the constant slow kinetic Clifford embedding and $C_{f,v}$ the corresponding fast embedding, with the inherited normalization. If $\mathsf A_v(z)$ is the graph map used in $R_v$, its first jet is consequently

$$
\begin{gathered}
\mathsf A_v^{(1)}(z)=\sum_e\mathsf A_{v,e}^{(1)}(z_e),\\
\mathsf A_{v,e}^{(1)}(z_e)
=-C_{f,v}V_e\Lambda_e^{-1}T_{z,e}^*(C_{s,v}^0)^\dagger,
\qquad
\|\mathsf A_{v,e}^{(1)}(z_e)\|\le C_K|z_e|/d_e.
\end{gathered}
\tag{9}
$$

The sign follows the graph convention of the preceding note; the mean bounds are independent of reversing the entire conjugation convention. The pseudoinverse of $C_{s,v}^0$ is uniformly bounded. Thus (9) uses the actual pair gap $d_e$, not the smallest gap multiplied by the largest frequency.

There is also no linear slow metric correction. In the notation $D_s=P_sC_s$ for the unrotated slow part of the kinetic column, the inverse-transpose calculation gives
$D_s=C_{s,v}^0+O_K(|z|^2/r^2)$.
The exact graph identity then gives

$$
P_sR_vC_s=(I+\mathsf A_v^*\mathsf A_v)^{1/2}D_s,
\qquad
P_sR_vC_s-C_{s,v}^0=O_K(|z|^2/r^2).
\tag{10}
$$

The finite-dimensional inverses and positive square roots are smooth on the buffered tube. Differentiating their formulas supplies the corresponding fixed-order Taylor bounds $C_{K,j}r^{-j}$. Only finitely many derivatives are used below. No expansion in a large normal occupation number is made.

## Actual potential mean

Before the graph rotation, write the selected nonquantum potential coefficient as

$$
\kappa_s+B_1z+B_2(z,z),\qquad
\|\kappa_s\|\le C_K\delta_{\rm leaf},\qquad
\|B_{1,e}\|\le C_Kd_e,\qquad
\|B_2\|\le C_K.
\tag{11}
$$

The term $\kappa_s$ is the entire retained leaf curvature, and the linear term is fast. Let $B_{2,s}$ be the slow component of the polarized quadratic term. The actual slow part after rotation has quadratic Taylor term

$$
\mathcal V_2(z)
=B_{2,s}(z,z)
+\mathsf A_v^{(1)}(z)^*B_1z
-\tfrac12\mathsf A_v^{(1)}(z)^*\mathsf A_v^{(1)}(z)\kappa_s.
\tag{12}
$$

The second term is the previously dangerous even potential. It has not been omitted or treated as fast odd. The third term is the rotation of the retained slow curvature.

For a real orthonormal normal basis $e_{e,a}$ of each pair, put
$A_{e,a}=\mathsf A_{v,e}^{(1)}(e_{e,a})$.
The complete quadratic mean is the following actual tensor:

$$
\begin{aligned}
s\mathbb E\mathcal V_2
=s\sum_{e,a,b}(Q_e)_{ab}\Bigl[&
B_{2,s}(e_{e,a},e_{e,b})\\
&+\tfrac12\bigl(A_{e,a}^*B_{1,e}e_{e,b}
+A_{e,b}^*B_{1,e}e_{e,a}\bigr)\\
&-\tfrac14\bigl(A_{e,a}^*A_{e,b}
+A_{e,b}^*A_{e,a}\bigr)\kappa_s\Bigr].
\end{aligned}
\tag{13}
$$

Every cross-pair contraction vanishes by (7). Equations (7), (9) and (11) now give

$$
\|s\mathbb E\mathcal V_2\|
\le C_Kh\sum_e\left(d_e^{-1}
+\delta_{\rm leaf}d_e^{-3}\right)
\le C_Kh/r.
\tag{14}
$$

In particular, the factor $d_e$ in $B_{1,e}$ cancels the same pair denominator in the graph first jet before its Gaussian width is estimated. The global-radius bound $B_1=O_K(1)$ would lose this cancellation and give the unnecessary $h/r^2$.

The odd Taylor terms have zero mean, including for the cut column. After subtracting the terms through degree three, the potential remainder is bounded by
$C_Ks(\delta_{\rm leaf}r^{-4}+r^{-3}+r^{-2})|z|^4$.
Using the curvature collar and (7), its mean is at most

$$
C_Kh\varepsilon/r^5
=C_K(h/r)(\varepsilon/r^4)=o(h/r)
\tag{15}
$$

at both requested scales. The cut/full difference is exponentially small. Thus the whole projected nonquantum potential differs from the ordinary retained curvature multiplier by $C_Kh/r$. No curvature moment or terminal-child positivity was used in this calculation.

## Kinetic and connection mean

The full internal slow principal row has the exact decomposition

$$
\mathbb E(P_sR_vC_s)=C_{s,v}^0+\overline M_v,
\qquad \|\overline M_v\|_{\rm row}\le C_K\varepsilon/r^3=C_K\eta^2.
\tag{16}
$$

This follows from (10) and (7). The row includes every retained internal slow Clifford direction. Its dimension is bounded in terms of $K$; no selected kinetic subspace replaces the full slow fermion fiber.

The normal derivative contributes another actual mean. Its fast Clifford component has zero expectation by fast parity. The linear coefficient of its slow Clifford component is a sum of pair terms of size $C_K|z_e|/d_e$. This follows from the same inverse-transpose calculation and from differentiation of the pair normal projector, whose weighted bound is $C_K/d_e$. In a local covariant normal frame denote that linear coefficient by $L_{e,a}$, with $\|L_{e,a}\|\le C_K/d_e$. Its leading normal kinetic mean is therefore

$$
\sum_{e,a,b}L_{e,a;b}\,\mathbb E(z_{e,a}p_{e,b}),
\qquad
\left\|\sum_{e,a,b}L_{e,a;b}\,\mathbb E(z_{e,a}p_{e,b})\right\|
\le C_Kh/r.
\tag{17}
$$

This formula retains the Gaussian phase through (7). A constant normal coefficient is fast and has zero mean. A quadratic coefficient times $p_z\Omega_B$ has odd total degree and also has zero mean. The third-order remainder can conservatively be bounded by
$C_Kr^{-3}\||z|^3p_zJ_0\|\le C_Kh\varepsilon/r^{9/2}$.
Its ratio to $h/r$ is $\varepsilon/r^{7/2}\to0$. Cutoff derivatives have exponentially small norm.

For completeness, the scalar Berry mean has an explicit form. In any local product frame of the actual Gaussian and occupied fermion subspace $W$, write $J=e^{i\phi}\Omega_B\Omega_F$. The one-form entering the slow derivative is

$$
\langle J,\nabla J\rangle
=i\,d\phi+\frac i2\operatorname{Tr}(Q\,\nabla L)
+\operatorname{Tr}(W^*\nabla W).
\tag{18}
$$

The real Gaussian amplitude terms cancel by normalization. The actual fermion quadratic form commutes with the block-center torus, so it is number preserving in each complex pair sector; its vacuum is the Slater determinant of its occupied half-dimensional subspace. Equation (18) includes its connection and the common phase. The equivariant section constructed below has $\|\nabla J_0\|\le C_K/r$, hence this entire contribution, including multiplication by the bounded exact slow principal coefficient, costs at most $C_Kh/r$.

The remaining quantum multiplier is the actual density, Spin and Gauss multiplier, whose norm is already $C_Kh/r$. Its projection can be stated without dropping any Clifford component. Expand it in ordered slow and fast Clifford generators $c_s^a,c_f^\mu$. It has Clifford degree one or three. Put
$M_{\mu\nu}=\langle\Omega_F,c_f^\mu c_f^\nu\Omega_F\rangle$;
equivalently this is the two-point function determined by the actual occupied projector $WW^*$. Fast odd words have zero expectation. Thus, if $q_a,q_{abc},q_{a\mu\nu}$ denote the corresponding exact coefficient tensors, its full mean is

$$
h\sum_a\mathbb E\left(q_a+\sum_{\mu,\nu}q_{a\mu\nu}M_{\mu\nu}\right)c_s^a
+h\sum_{a,b,c}\mathbb E(q_{abc})c_s^ac_s^bc_s^c,
\qquad \|\text{this mean}\|\le C_Kh/r.
\tag{19}
$$

The order of the Clifford generators is part of the definition of these tensors. The expression includes the complete off-block Gauss fermion generator, the coarea logarithmic derivative and the graph Spin derivative. In particular, the cubic slow term is retained. Equation (19) is their actual Slater contraction; neither a vanishing Gauss mean nor a scalar replacement of the slow Clifford fiber is used. The norm follows from the existing full multiplier estimate and the normalized column, with finite $K$.

Combining (13)–(19), including the differentiation of $J_0$ in the actual left-ordered charge, proves on the compact slow core

$$
\|(A_0-S_v)f\|
\le C_K\eta^2\|p_s^{\rm ord}f\|+C_K\beta\|f\|.
\tag{20}
$$

All symmetric-ordering terms are in (19). The difference between $p_s^{\rm ord}$ and the bundle derivative in (6) is a multiplier of size $C_Kh/r$, once the equivariant section below is used. Thus (20) also holds with $p_s^P$, after changing the fixed constant. No new differentiation of a graph source or of $K_D$ is required.

## Selected row along a contraction

An endpoint choice of phase is insufficient for the ordinary Gauss claim. The following additional scalar refinement makes that phase choice concrete. On the labelled terminal chart use the equivariant contraction

$$
b_\alpha(t)=a_\alpha I+tX_\alpha,\qquad 0\le t\le1,
\qquad [b_{\alpha i}(t),b_{\alpha j}(t)]
=t^2[X_{\alpha i},X_{\alpha j}].
\tag{21}
$$

The actual separating-component gap persists along this path. Its endpoint spectra are separated with one sign, their trace centers have the same ordering, and the intermediate endpoints are their convex affine combinations. The leaf radii and curvature collar also persist. The center distances $d_e$ do not depend on $t$.

There is a fixed positive fraction of selected spinors for which the actual modified normalized symbol is uniformly invertible for the whole path. To prove this, use one commuting comparison $\widetilde X$ with $|X-\widetilde X|\le\epsilon_Kr$, supplied by the accepted fixed-rank small-curvature argument. It is used only to prove a measure lower bound. For each commuting color root its vector along the path is $a_\alpha-a_\beta+t(\widetilde x_{\alpha p}-\widetilde x_{\beta q})$. Its direction traces a great-circle segment of length at most $\pi$ in $S^8$, and it never vanishes. There are at most $K^2$ such segments. The angular $\theta$-tube about their union and its antipode has measure at most $C_K\theta^7$.

Choose a fixed small $\theta_K$. A fixed positive fraction of directions therefore avoids every segment throughout the path. The commuting selected-symbol identity then has a uniform lower bound for these directions. The actual normalized symbol differs by $C_K(\epsilon_K+c_K)$, including its real slow-curvature correction. The fixed collar can be chosen to preserve that lower bound. Normalized Haar measure on the spinor label pushes forward to uniform direction measure, so the same positive fraction is available for the selected-spinor row.

Define its weight using the actual minimum normalized singular value over the path and the finitely many pair spaces, with a fixed buffered scalar cutoff. Normalize its square integral over the compact label space. The actual symbol has slow Lipschitz bound $C_K/r$ and path derivative bound $C_K$. A fixed sufficiently fine time grid may replace the continuous minimum while retaining a whole-path gap. Consequently the real scalar row $\varphi_v$ satisfies

$$
\int\varphi_v^2\,dv=1,\qquad
\sup_v|\varphi_v|\le C_K,\qquad
\int|\nabla_b\varphi_v|^2\,dv\le C_K/r^2.
\tag{22}
$$

Its definition differentiates neither a commuting approximation nor its eigenvectors. Locally Lipschitz invariant weights are enough for the physical scalar form rule. One may use smooth buffered functional-calculus cutoffs on the fixed time grid if desired. This refinement adds $C_Kh^2/r^2$ to the total scalar IMS budget. All accepted native estimates apply to these labels, with their fixed stronger gap buffer. The final frozen projection is still the actual one; the refinement does not replace it by a commuting projection.

## Equivariant vacuum section

At $t=0$ each leaf is scalar. For an oriented pair set $W_e=\operatorname{Hom}(\mathbb C^{q_\beta},\mathbb C^{q_\alpha})$. The physical root Fock vacuum has character $\det(\rho_{W_e}(u))^{-8}$ under the residual block group. This follows directly from its centered fermion generator: the ordinary creation-number generator has the scalar subtraction of eight copies of the color trace. Filling the eight negative spin modes of $\gamma(d_e)$ for every color mode contributes the opposite character. Hence

$$
\det(\rho_{W_e}(u))^{-8}\det(\rho_{W_e}(u))^8=1.
\tag{23}
$$

This cancels the full $U(q_\alpha)\times U(q_\beta)$ action, not just its central phases. The integer exponent gives an honest group action with no remaining lift sign. The normal bosonic Gaussian is radial and invariant. The product over pairs is therefore invariant under the entire residual block group $H$, with its inherited trace restriction. Its fast parity is even, since each occupied dimension is a multiple of eight. A direct creation-annihilation expansion identifies this center state with the neutral zero vacuum of each admissible commuting selected charge; the isolated path projection preserves its parity.

There is a smooth phase choice on the labelled component-gap chart. For a pair's fixed separating component and sign, $\varsigma d_j>0$. With $n=d/|d|$, the real Spin rotation
$(1+\gamma(n)\varsigma\gamma_j)/\sqrt{2(1+\varsigma n_j)}$
transports a fixed negative eight-plane to that of $\gamma(n)$. Its denominator is at least $\sqrt2$ and its derivative is $O_K(1/d)$. Fill its transported real basis and use the cancelling color character (23). Together with the real normalized bosonic Gaussian this gives a center section $J_{\rm cent}$ with derivative $C_K/r$. Its center reference Berry form is zero in this particular real phase convention.

Transport the actual normal fibers along (21) equivariantly and denote the actual fast ground projection by $P_v(t)$. After each pair's canonical $d_e$ scaling, the symbol lies in a compact uniformly invertible set. The path and slow derivatives obey

$$
\|\partial_tP_v\|\le C_K,\qquad
\|\nabla_bP_v\|\le C_K/r,\qquad
\|\nabla_b\partial_tP_v\|\le C_K/r.
\tag{24}
$$

For the mixed estimate, the path variation is $O_K(r)$ while a second derivative of a pair normal projector costs $d_e^{-2}$. The normalized curvature term has path derivative $O_K(r^2/d_e^2)$ and mixed derivative $O_K(r/d_e^2)$. The graph inverses and positive square roots are smooth on the buffered set. The unique Gaussian/Slater ground projection is a smooth function of these finite matrices; frequency coincidences do not affect the isolated ground line. Its first and mixed derivatives have bounded fixed Gaussian excitation degree after scaling. Differentiation of the pair scaling contributes at most $C_K/r$. This proves (24) without selecting individual leaf eigenvectors or symplectic eigenvectors.

Define the Kato transport by

$$
\partial_tU_v=[\partial_tP_v,P_v]U_v,\qquad U_v(0)=I,
\qquad J_v=U_v(1)J_{\rm cent}.
\tag{25}
$$

The generator is bounded and anti-Hermitian. Its slow derivative is $C_K/r$ by (24), so differentiating the unitary evolution over $0\le t\le1$ proves $\|\nabla_bJ_v\|\le C_K/r$. The normal-fiber transport is included in these derivative bounds. The invariant radial cutoff and real normalization give the same bound for $J_0$; the new cutoff contributions have exponentially small Gaussian norm.

Every ingredient is $H$ equivariant. Thus $J_v(ub)=\mathcal U_f(u)J_v(b)$, with the normal-coordinate action included in $\mathcal U_f$. This is a nonvanishing equivariant section on the refined labelled chart. If $u$ stabilizes $b$, it stabilizes the entire path and fixes the line. No residual stabilizer character remains.

This section need not have zero endpoint Berry curvature. In the fixed normal-fiber identification, its real Berry form $\mathcal A_v=i\langle J_v,\nabla_bJ_v\rangle$ is the actual curvature transgression

$$
(\mathcal A_v)_j
=\int_0^1 i\operatorname{Tr}
\bigl(P_v(t)[\partial_tP_v(t),\partial_{b_j}P_v(t)]\bigr)\,dt,
\qquad |\mathcal A_v|\le C_K/r.
\tag{26}
$$

If a nonflat background Hilbert-bundle connection is used, its curvature expectation and the reference connection are retained in the covariant version of (26). Equation (18), or equivalently this transgression in the Kato phase, is the actual connection used in the comparison. Equivariant triviality of the line has not been confused with flatness of its connection.

## Ordinary Gauss and minimal domain

In the exact graph representation a physical vector transforms under the simultaneous slow and fast residual action. Equivariance of the actual section gives

$$
\psi(ub)=\mathcal U_s(u)\mathcal U_f(u)\psi(b),\qquad
f(b)=J_0(b)^*\psi(b),\qquad
f(ub)=\mathcal U_s(u)f(b).
\tag{27}
$$

The last equality is precisely the ordinary terminal-child physical Gauss condition, including every slow Clifford component. At a noncentral tuple the fast Gauss action need not kill $J_v(b)$ by itself: it equals the derivative of the section along the base gauge orbit. These contributions combine in (27). Only a stabilizer fixes the vacuum at a fixed base point. No ordinary child positivity was assumed in deriving this transformation law.

On the compact physical core, contraction by $J_0$ preserves the buffered slow support and gives
$\|h\nabla_bf\|\le C_K(\|p_b\psi\|+(h/r)\|\psi\|)$.
The accepted complete physical graph bound controls its right side. The spectator operators commute through the column and retain their nonnegative complete forms. Thus compact-core approximation converges in the ordinary slow graph norm at each fixed $h,r$. Its coefficient has the original native zero trace on the slow boundary. Extending that coefficient by zero embeds it into the ordinary terminal tensor-product physical form domain. Internal crossings inside a retained leaf create no boundary. The exact coarea unitary has already supplied the ordinary flat slow measure before this contraction.

It follows that $f\in\operatorname{Dom}S_{v,\min}^{\rm ord}$. All sixteen ordinary charges have the same physical form on this single coefficient. This is an equivariant domain statement for the actual projection, rather than a claim that the sixteen selected frozen zero lines coincide.

We may now use ordinary child positivity. Each leaf has radius $C_Kr$, so the sum of its finite-rank Yukawa floors is $-C_K\lambda r$. The centers are free and the bulk remains a nonnegative complete spectator. Therefore, on this ordinary physical domain,

$$
\|p_s^{\rm ord}f\|
\le C_K\bigl(\|S_vf\|+g\|f\|\bigr).
\tag{28}
$$

This step occurs after (27), so it does not assume the physical factorization it is used to estimate. Only internal finite-peeled momenta occur in (28); no bulk kinetic floor is inserted.

## Actual operator comparison

Combining (20) and (28), using $\eta^2g=\beta\eta$, proves the quantitative ordinary graph comparison

$$
\|(A_0-S_v)f\|
\le C_K\eta^2\|S_vf\|+C_K\beta\|f\|.
\tag{29}
$$

It extends from the compact ordinary physical core to its original minimal closure. For small $h$, the relative coefficient tends to zero at both radii, so the actual compressed and ordinary graph norms are equivalent. The bounded Berry term changes no minimal domain at fixed $h,r$.

The returned expression retains its original inverse as well. The accepted graph source and inverse-row bounds give
$\|B_D^*K_DB_Df\|\le C_K(\tau\eta\|p_s^Pf\|+\sigma\|f\|)$.
Since $\tau\eta=\varepsilon/r^4$, $\sigma=o(\beta)$ at both stated radii and $(\varepsilon/r^4)g=\beta\tau$, one obtains

$$
\|(A_0-B_D^*K_DB_D-S_v)f\|
\le C_K\frac{\varepsilon}{r^4}\|S_vf\|+C_K\beta\|f\|.
\tag{30}
$$

The source remains a graph operator. Formula (30) does not turn it into an unrestricted $L^2$ multiplier or replace $\Pi_D$ by the identity. It is optional for the following transfer, which already follows from $A_0$.

For the actual coefficient of (6), absorb the relative term in (29). Since $\sigma=o(\beta)$, this yields

$$
\|S_vf\|
\le(1+C_K(\tau+\eta^2))\|D_v\psi\|
+C_K\beta\|\psi\|.
\tag{31}
$$

Thus the actual Gaussian, Slater, graph, density and Gauss means together have reached the mass-scale ordinary terminal comparison. At the subcritical radius, Young's inequality with parameter $h^{1/48}$ gives the explicit bound

$$
r=h^{7/48}:\qquad
q_S[f]\le(1+C_Kh^{1/48})q_D[\psi]
+C_Kh^{27/16}\|\psi\|^2.
\tag{32}
$$

Both the exponent $27/16$ and the scalar refinement exponent $41/24$ are greater than $5/3$. At the critical radius, a fixed Young parameter gives

$$
r=c_0h^{1/6}:\qquad
q_S[f]\le(2+o(1))q_D[\psi]
+C_{K,c_0}m\|\psi\|^2.
\tag{33}
$$

The connection tensor in (26) and potential tensor in (13) remain genuine mass-order terms at this radius. No extra curvature suppression or $o(m)$ critical comparison is claimed.

## Actual row and original norm

Compose the already constructed canonical cluster coefficient with (22), the paid normal cutoff, the exact internal coordinate unitary and the contraction by its actual $J_0$. Keeping every old and new label, write this family schematically as

$$
\mathcal T_r\psi
=\bigl(J_{0,v}^*\mathscr U_v\,c_R\varphi_v\,
\xi_{r,\tau}\bigr)_{\tau,v}.
\tag{34}
$$

All factors after the exact scalar row are contractions. The output is in the ordinary physical tensor product of terminal children, their center variables and the unchanged bulk and outer center. It may be entangled across these factors. The terminal support remains $|X_\alpha|\le C_Kr$ with the inherited center and gap buffers. For a branch with no internal split, take the normal column to be the identity; the ordinary statement is immediate there.

The additional scalar form cost from (22) is $C_Kh^2/r^2$ times the actual row norm. The normal cutoff is paid by the existing full physical peeled moment; its additive norm losses are $h^{43/96}$ and $h^{1/3}$ at the two radii, and its additive form costs are $h^{31/16}$ and $h^{7/4}$. The further projection loss is exactly bounded by (6). Summing these actual estimates gives, on the original mass window with its original positive observation $A$,

$$
\begin{gathered}
0\le\mathcal T_r^*\mathcal T_r\le A,\qquad
0\le\Pi(A-\mathcal T_r^*\mathcal T_r)\Pi
\le C_{a,K,c_0,\Lambda}h^{1/4}\Pi,\\
r=h^{7/48}:\qquad
q_S[\mathcal T_r\psi]
\le(1+C_{a,K}h^{1/48})Q+C_{a,K}h^{27/16}U,\\
r=c_0h^{1/6}:\qquad
q_S[\mathcal T_r\psi]\le C_{a,K,c_0,\Lambda}mU.
\end{gathered}
\tag{35}
$$

Here $Q$ is the original whole-row form budget and $U=\|\psi\|^2$, with $Q\le C_{a,\Lambda}mU$. The estimates use these totals and do not substitute $Q=eM$ for an observed norm. The new internal squared-norm losses are smaller than the already retained $O(h^{1/4})U$ outer Gram loss.

The new pointwise label factor has norm at most $C_K$ by (22); its remaining factors are contractions. The new Haar measure is normalized and the discrete cluster multiplicity is bounded in terms of $K$. Thus the existing bounded-label trace interface applies to this actual ordinary coefficient family with only a fixed additional constant. No finite dimension is assigned to a direct integral merely because its fibers have finite-dimensional low-energy projections.

There is also a direct interface for a later finite recursion, without the preceding outer reduction. Let $\mathcal I_{k,r}$ denote this internal scalar-cluster, selected-spinor, normal-cutoff and vacuum-contraction row on an ordinary physical factor of rank $k\le K$ in a fixed safe radius ball. The map is defined as a contraction on the whole input Hilbert space. For an arbitrary input family $\xi$ with total squared norm at most $U$ and total complete form at most $EmU$, choose any fixed $\sigma_0>0$ and then let $h\to0$, with $r=\sigma_0h^{1/6}$. The preceding estimates give

$$
\begin{gathered}
0\le\mathcal I_{k,r}^*\mathcal I_{k,r}\le I,\\
0\le\|\xi\|^2-\|\mathcal I_{k,r}\xi\|^2
\le C_{K,\sigma_0,E}h^{1/3}U,\qquad
q_S[\mathcal I_{k,r}\xi]\le C_{K,\sigma_0,E}mU.
\end{gathered}
\tag{36}
$$

The largest new norm loss is the paid tube term $\varepsilon r^{-11/2}$, of order $h^{1/3}$. The curvature loss is of order $h^{7/12}$, the complementary loss $\tau^2$ is of order $h^{5/12}$, and the energy part of the complementary loss is of order $h^{3/4}$. The energy-dependent part of the tube norm loss is smaller still. Thus (36) uses only total form and norm budgets, including for a family entangled with spectator factors. Constants may grow as $\sigma_0$ decreases; the statement permits each of finitely many radii to be fixed first and $h$ to tend to zero afterwards. It asserts no uniform result for $\sigma_0=\sigma_0(h)\to0$.

This internal map preserves the compact slow projection of its actual chart support. It leaves the existing bulk and outer-center coordinates exactly unchanged. Its new internal centers stay in the safe compact slow projection; the contraction integrates only the normal variable. Consequently later spectral projection in one terminal internal coordinate does not require reassigning compact support to the other center or bulk coordinates. The internal map itself performs no such spectral projection. Its pointwise operator bound and integrated label bound have only the fixed finite-$K$ factor described above.

The ordinary Gauss law gives the same canonical Hamiltonian form for all sixteen charges on each one of these coefficients. The full slow Clifford space, parity and original physical symmetry sectors are retained by the equivariant row. Subsequent spectral filtering may use the ordinary terminal operators; its possible effect on the spatial cluster support is a separate operation.

## Scope

The internal dynamical interface is now an actual ordinary terminal-child map with native domain, mass-scale form control, explicit selected-label bound and original positive Gram comparison. The remaining mass-order coefficient at the critical radius is displayed by the actual mean tensors, not hidden in an assumption of flat Berry transport.

The same-batch [finite-depth observation](core-quadratic-recursive-observation.md) now applies (36) to implement actual descent of the bounded peeled rank and count its terminal target. The original observation lower bound, increasing-rank bulk count and point-spectrum retention remain separate. This local comparison does not prove a nonzero original observed norm or an exact positive spectral atom.

## Source record

The own-unit ENTRY was read in full at the start of batch 62. The batch-61 complete differential inverse, range and dressing statements were used as accepted interfaces without reopening their proofs. Only the specific first-order internal coordinate and graph formulas needed for the new mean calculation were read from the preceding dynamics note. The pair covariance, weighted graph first jet, actual projected tensor and ordinary operator comparison above are new derivations.

One existing helper was reused for the path-refined selected row, equivariant section, actual Berry connection and ordinary Gauss/minimal-domain argument; its complete new temporary derivation was read. No other helper was added. No external retrieval, numerical research calculation, other unit, partner-local or partner-linked material, excluded batch-30 source, old-file or index edit, git operation or forum action was used. Only this new work note was written in the repository.

## Support continuation

The [support and parameter transfer](core-quadratic-parameter-transfer.md) adds strict post-filter bulk-radius support, an absolute quadratic-radius mask and exact own-rank dilation. Its explicit finite-rank frozen estimates do not give uniform constants for the entire growing-rank terminal comparison.
