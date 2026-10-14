# Ungauged SU(2) balanced form

Date: 2026-10-14. Batch: 039. Status: an extension of the global balanced common form to the full ungauged child Hilbert space, uniformly after tensoring with an arbitrary spectator representation. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) and both the [global physical form](su2-global-balanced-form.md) and [balanced chart](su2-balanced-chart.md) were read in full. No higher-rank gluing or spectral conclusion is asserted here.

## Result

Let

$$
\mathscr H_2=L^2(\mathbb R^{9\times3};\mathcal F_2),
\qquad
q_2^{\mathrm{ung}}=T+V+V_F
\tag{1}
$$

be the ungauged SU(2) child form with its complete finite Clifford module. Let $\mathscr K$ be any spectator Hilbert space, possibly carrying an arbitrary strongly continuous unitary SU(2) representation with unbounded generators. The form in (1) acts on $\mathscr H_2\otimes\mathscr K$ as $q_2^{\mathrm{ung}}\otimes1$. Its nonnegative closed realization is denoted by the same symbol, with domain $\mathcal Q_{2,\mathscr K}^{\mathrm{ung}}$.

The global coordinate map $\Phi_s$ from the balanced chart defines a holomorphic family of closed sectorial forms on precisely this domain, satisfying

$$
\boxed{
|q_{2,s}^{\mathrm{ung}}[u]-q_2^{\mathrm{ung}}[u]|
\le C|s|\bigl(q_2^{\mathrm{ung}}[u]+C_0\|u\|^2\bigr).
}
\tag{2}
$$

The parameter disk and both constants depend on the fixed geometric cutoffs, but not on the spectator space, its color representation, or an oscillator occupation cutoff. The real-parameter realization is the exact ambient half-density coordinate pullback. The same conclusion holds on the closed subspace invariant under the diagonal action of child color and any spectator SU(2) representation.

The additional ingredient is to retain the principal color axis as a genuine base coordinate. Its full, potentially unbounded angular momentum remains in a positive slow kinetic form. Replacing it by a bounded fermion-spin matrix is unnecessary. The resulting angular metric error is $O(K/r)$, rather than the stronger $O_K(r^{-2})$ available after the physical singlet constraint; the weaker decay is sufficient for (2).

## Ungauged positivity

On the compact smooth Cartesian core, use the sixteen canonically normalized symmetric supercharges $Q_\alpha$. Their normalization is the one in which a physical charge square equals the Hamiltonian. Before imposing Gauss law, their diagonal square identity has the form

$$
Q_\alpha^2
=H_2^{\mathrm{ung}}
+\sum_{I=1}^9(\gamma^I)_{\alpha\alpha}\mathcal G_I,
\tag{3}
$$

where $\mathcal G_I$ is the corresponding Gauss multiplier, including the sign and coefficient fixed by the charge convention. The precise common coefficient in this gauge term does not enter the following trace. Every real $16\times16$ Spin(9) gamma matrix has zero trace: conjugation by any different gamma matrix changes its sign. Thus

$$
\boxed{
q_2^{\mathrm{ung}}[u]
=\frac1{16}\sum_{\alpha=1}^{16}\|Q_\alpha u\|^2\ge0.
}
\tag{4}
$$

This is the child-only version of the [averaged slow-charge identity](charged-su2-semiclassical-lower.md#averaging-the-slow-charge-square), also used in the [charged occupation comparison](su3-fixed-tail-outer-schur.md#charged-occupation-comparison). It does not replace a single charged supercharge square by the ungauged Hamiltonian. Each symmetric first-order charge is closable; the finite sum of its squared norms defines a closable nonnegative form. Its closure is the canonical Friedrichs form of the Cartesian expression (1). Tensoring (4) with $1_{\mathscr K}$ preserves the identity and nonnegativity, without imposing an internal singlet condition.

All calculations below start on compact smooth Cartesian vectors with finite spectator tensor rank. Their closure is taken only after the cancelling terms have been combined.

## Full principal-axis coordinate

On the simple-largest-singular-value chart, write

$$
X=re\,a^T+Y,
\qquad
e\in S^8,\quad a\in S^2,\quad
Ya=0,\quad Y^Te=0,
\tag{5}
$$

with the identification $(e,a,Y)\sim(-e,-a,Y)$. The $16$-dimensional normal fiber is $e^\perp\otimes a^\perp$. The color sphere $S^2$ in (5) is retained. There is no gauge-orbit integration or color-singlet condition at this stage.

Choose local orthonormal frames of both perpendicular bundles, and write the normal coordinate as an $8\times2$ matrix $Z$. Set

$$
G=Z^TZ,\qquad S=r^2I_2-G,
\qquad |Z|<K,\quad r>R_0,\quad R_0\ge8K.
\tag{6}
$$

Let $w$ be the spatial-axis differential and let $\vartheta\in\mathbb R^2$ describe the color-axis differential with the convention used in the [principal-axis metric](su2-principal-axis-geometry.md#exact-metric-and-density). If $v$ is the normal covariant differential, the exact ambient Euclidean metric is

$$
\boxed{
|dX|^2=dr^2+|v|^2
+|rw+Z\vartheta|^2
+|Z^Tw+r\vartheta|^2.
}
\tag{7}
$$

For example, at a point where both frame connections vanish, the column-one transverse variation is $rw+Z\vartheta$, while the two other longitudinal variations are $-Z^Tw-r\vartheta$. These are orthogonal to the radial and normal variations. This proves (7) directly in the ambient space. The two bundle connections supply its intrinsic interpretation in arbitrary local frames.

The coordinate count is $1+8+2+16=27$. Relative to

$$
d\mu_0=r^8\,dr\,d\Omega_e\,d\Omega_a\,d^{16}Z,
\tag{8}
$$

with the finite identification in (5) understood, the ambient density is exactly

$$
\boxed{
j(r,Z)=\frac{\det(r^2I_2-Z^TZ)}{r^2}.
}
\tag{9}
$$

Indeed the determinant of the ten-dimensional angular block in (7) is $r^{12}\det(S)^2$, so its volume factor is $r^6\det S$, giving (9) after division by the $r^8$ in (8). Retaining $d\Omega_a$ leaves this density unchanged from the quotient calculation; it restores the angular derivative that the quotient had replaced by spin.

The Clifford and spectator factors may be kept in their original Cartesian trivializations. Then no spectator generator occurs in the coordinate construction. Frame changes act on $Z$ and preserve its Euclidean measure; a moving Clifford frame gives an equivalent unitary bundle description. Every such connection commutes with scalar normal dilation. The principal-axis reversal also commutes with that dilation.

## Exact angular square

Let

$$
\xi=-i\nabla_e^{\mathrm{hor}},
\qquad
\eta=-i\nabla_a^{\mathrm{hor}}
\tag{10}
$$

be the actual horizontal covectors. The sign of $\eta$ is chosen according to $\vartheta$ in (7). In particular, $\eta$ is an unbounded derivative on the full color sphere. Its connection can contain normal orbital derivatives in a local trivialization, but it is retained as one whole horizontal covector.

For ambient transverse and longitudinal covectors $\mathcal P,\mathcal Q$, inversion of (7) gives

$$
\xi=r\mathcal P-Z\mathcal Q,
\qquad
\eta=Z^T\mathcal P-r\mathcal Q,
\tag{11}
$$

and therefore

$$
\boxed{
\mathcal Q=S^{-1}(Z^T\xi-r\eta),
\qquad
\mathcal P=r^{-1}(\xi+Z\mathcal Q).
}
\tag{12}
$$

Coefficients in (12) multiply on the left. These are quadratic-form expressions and require no implicit ordering prescription. The exact unflattened kinetic form is

$$
T[f]=\frac12\int j\bigl(
|\partial_rf|^2+|\nabla_Zf|^2
+|\mathcal Pf|^2+|\mathcal Qf|^2
\bigr)\,d\mu_0.
\tag{13}
$$

Equation (13) is valid for all vector-valued ambient functions. It makes no bound on the size of $\eta$ and imposes no angular representation cutoff.

For a quantitative comparison put

$$
E=Z/r,\qquad p=\xi/r,\qquad k=\eta/r,
\qquad R_E=(I_2-E^TE)^{-1}.
\tag{14}
$$

Then

$$
\begin{pmatrix}\mathcal P\\\mathcal Q\end{pmatrix}
=B(E)\begin{pmatrix}p\\k\end{pmatrix},
\qquad
B(E)=
\begin{pmatrix}
I_8+ER_EE^T&-ER_E\\
R_EE^T&-R_E
\end{pmatrix}.
\tag{15}
$$

Define $A(E)=B(E)^TB(E)$, with ordinary matrix transpose. For real $E$ with $\|E\|\le1/8$, uniformly in every Hilbert-valued pair $(p u,k u)$,

$$
\begin{aligned}
cI&\le A(E)\le CI,\\
\|A(E)-I\|&\le C\|E\|,\\
\left||\mathcal Pu|^2+|\mathcal Qu|^2
-|pu|^2-|ku|^2\right|
&\le C\frac{|Z|}{r}\bigl(|pu|^2+|ku|^2\bigr).
\end{aligned}
\tag{16}
$$

These follow directly from the convergent inverse series for $R_E$. The linear term is $-4\operatorname{Re}\langle pu,Eku\rangle$, so a general $O((K/r)^2)$ relative estimate is unavailable when both angular derivatives are unbounded. The $O(K/r)$ estimate contains no separate $\nabla_Z$ term. A normal orbital derivative already included in $\xi$ or $\eta$ is controlled by its complete positive base square.

## Density and positive base form

Set $u=j^{1/2}f$. Horizontal transport preserves $r$ and the singular values of $Z$, so both angular covectors annihilate $j$. The exact radial and normal density computation is unchanged by the restored color sphere. With

$$
\mathfrak t=\operatorname{tr}S^{-1},
\qquad \mathfrak u=\operatorname{tr}S^{-2},
\tag{17}
$$

the Hamiltonian kinetic density multiplier is

$$
W(r,Z)=\frac12\left(
\mathfrak t-2r^2\mathfrak u-\frac6{r^2}
\right),
\qquad |W(r,Z)|\le Cr^{-2}.
\tag{18}
$$

In particular $W(r,0)=-4/r^2$. Define the exact positive base form and the normal kinetic form by

$$
\begin{aligned}
t_{\mathrm{base}}[u]
&=\frac12\int\bigl(
|\partial_ru|^2+|\mathcal Pu|^2+|\mathcal Qu|^2
\bigr)\,d\mu_0,\\
t_Z[u]&=\frac12\int|\nabla_Zu|^2\,d\mu_0.
\end{aligned}
\tag{19}
$$

The flattened ambient kinetic form is exactly

$$
T[u]=t_{\mathrm{base}}[u]+t_Z[u]+\langle u,Wu\rangle.
\tag{20}
$$

The simpler form

$$
t_{\mathrm{base}}^{\mathrm{flat}}[u]
=\frac12\int\bigl(|\partial_ru|^2+r^{-2}|\xi u|^2+r^{-2}|\eta u|^2\bigr)\,d\mu_0
\tag{21}
$$

is uniformly equivalent to (19), with relative difference at most $CK/R_0$. Keeping (19) gives an exact positive decomposition and avoids even this comparison in the coercivity argument.

The potential has the exact identity

$$
V(X)=r^2|Z|^2+\det(Z^TZ),
\qquad V_F(X)=rM(e,a)+V_F(Y).
\tag{22}
$$

On each full normal fiber,

$$
H_f(r,e,a)=\frac12p_Z^2+r^2|Z|^2+rM(e,a)\ge0.
\tag{23}
$$

This positivity does not require residual color neutrality. There are sixteen real normal oscillator coordinates of frequency $\sqrt2r$, with total zero-point energy $8\sqrt2r$. After rotating the color and spatial axes, diagonalizing $\gamma(e)$ expresses the off-axis fermion multiplier as sixteen fermionic mode contributions of frequency $\sqrt2r$, with minimum $-8\sqrt2r$. The Cartan fermion factor is retained. Thus the lowest combined energy is zero on the full Clifford module, and every spectator factor is untouched. An inner compact-core vector extends by zero in the normal fiber, so (23) also supplies the local form inequality for support in $|Z|<K$.

Let $q_f$ be the nonnegative form of (23). Combining the three fast terms on the core gives the exact identity

$$
\boxed{
q_2^{\mathrm{ung}}[u]
=t_{\mathrm{base}}[u]+q_f[u]+\langle u,B_Ku\rangle,
\qquad
B_K=W+\det(Z^TZ)+V_F(Y).
}
\tag{24}
$$

Since $|Z|<K$, $\|B_K\|\le C_K$ independently of $r$ and every color representation. Consequently

$$
t_{\mathrm{base}}[u]+q_f[u]
\le q_2^{\mathrm{ung}}[u]+C_K\|u\|^2,
\tag{25}
$$

and the reverse estimate holds with the same type of bounded shift. No external occupation energy is needed in this local comparison.

## Balanced pullback

In the inner tube the map fixes $(e,a)$ and sends

$$
r\longmapsto\lambda r,
\qquad Z\longmapsto\mu Z,
\qquad
\lambda=e^s,\quad\mu=e^{-s/2},\quad\nu=\mu/\lambda=e^{-3s/2}.
\tag{26}
$$

After the exact density flattening, its real unitary action is

$$
(D_su)(r,e,a,Z)=e^{s/2}u(\lambda r,e,a,\mu Z).
\tag{27}
$$

The factor is $(\lambda^9\mu^{16})^{1/2}$ for (8); the color sphere is unchanged. Horizontal parallel transport commutes with normal dilation, so

$$
D_s\xi D_s^{-1}=\xi,
\quad D_s\eta D_s^{-1}=\eta,
\quad D_s\partial_rD_s^{-1}=\lambda^{-1}\partial_r,
\quad D_sp_ZD_s^{-1}=\mu^{-1}p_Z.
\tag{28}
$$

It follows from (15) that the angular block of the transformed form is exactly

$$
\frac12\int
\begin{pmatrix}pu\\ku\end{pmatrix}^{\!*}
\lambda^{-2}A(\nu E)
\begin{pmatrix}pu\\ku\end{pmatrix}\,d\mu_0
\tag{29}
$$

for real $s$. The polynomial-rational coefficient in (29), with ordinary transpose in $A$, defines its holomorphic continuation. For small complex $s$ the inverse series remains uniform, and

$$
\|A(\nu E)-A(E)\|\le C|s|\|E\|.
\tag{30}
$$

Indeed differentiation in $s$ always inserts the factor $E$, and the first derivative of the rational matrix $A$ is bounded on a fixed complex neighborhood of $\|E\|\le1/8$. Combining (16) and (30) gives a bound relative to the exact undeformed angular square.

The density term becomes $W(\lambda r,\mu Z)$, and its parameter difference is bounded by $C|s|r^{-2}$. Thus

$$
\boxed{
T_s-T_0=(e^{-2s}-1)t_{\mathrm{base}}
+(e^s-1)t_Z+\mathcal E_s,
}
\tag{31}
$$

where $\mathcal E_0=0$ and

$$
|\mathcal E_s[u]|
\le C|s|\left(
\frac K{R_0}t_{\mathrm{base}}[u]
+R_0^{-2}\|u\|^2\right).
\tag{32}
$$

The same estimate holds sesquilinearly by the corresponding Cauchy–Schwarz bound. Both base angular derivatives have weight $e^{-2s}$ at leading order. Treating the color derivative as a fast kinetic term would lose precisely this property.

The transformed potential and fermion terms are

$$
\begin{aligned}
V(\Phi_sX)&=e^sr^2|Z|^2+e^{-2s}\det(Z^TZ),\\
V_F(\Phi_sX)&=e^srM(e,a)+e^{-s/2}V_F(Y).
\end{aligned}
\tag{33}
$$

Combining (31) and (33) on the compact core yields

$$
\begin{aligned}
q_{2,s}^{\mathrm{ung}}-q_2^{\mathrm{ung}}
={}&(e^{-2s}-1)t_{\mathrm{base}}+(e^s-1)q_f+\mathcal E_s\\
&+(e^{-2s}-1)\det(Z^TZ)
+(e^{-s/2}-1)V_F(Y).
\end{aligned}
\tag{34}
$$

The last two forms are bounded by $C_K|s|\|u\|^2$. Equations (25) and (32) therefore establish (2) on the inner support, uniformly in the complete angular representation. Formula (34), rather than a separate extension of its three unbounded fast summands, defines the continuation to the local cancelling form domain.

## Global assembly

Use the same global equivariant map as in the physical construction:

$$
\Phi_s(X)=e^sX+(e^{-s/2}-e^s)\chi(X)Y(X),
\tag{35}
$$

where $\chi=1$ on a smaller fixed-width rank-one tube and vanishes before the principal-eigenvalue collision set. Its bounded correction and uniformly bounded first three spatial derivatives are ambient properties. They require no Gauss constraint. The same is true of the potential estimate

$$
|V(\Phi_sX)-V(X)|\le C|s|V(X),
\quad
\|V_F(\Phi_sX)-V_F(X)\|\le C|s||X|.
\tag{36}
$$

On a compact region or a region with fixed positive distance $\delta$ from rank one, $V\ge\tfrac12|X|^2\delta^2$ and the linear Clifford multiplier is absorbed into $V$ up to a bounded constant. Hence

$$
T[u]+\langle u,Vu\rangle
\le C\bigl(q_2^{\mathrm{ung}}[u]+C_K\|u\|^2\bigr)
\tag{37}
$$

on the outer support. The generic ambient pullback estimate controls the kinetic difference by $C|s|(T+1)$ there, so (36)–(37) establish the outer version of (2). All matrix bounds are unchanged after tensoring with $1_{\mathscr K}$.

Choose the invariant smooth squared partition from the physical construction, with the inner piece supported strictly where $\chi=1$ and the outer piece in the region of (37). If $A_s^{\mathrm{amb}}=(D\Phi_s)^{-1}(D\Phi_s)^{-T}$ is the ambient inverse-metric coefficient, the exact IMS identity is

$$
\sum_jq_{2,s}^{\mathrm{ung}}[\zeta_ju]-q_{2,s}^{\mathrm{ung}}[u]
=\frac12\int\sum_j(\nabla\zeta_j)^TA_s^{\mathrm{amb}}(\nabla\zeta_j)|u|^2\,dX.
\tag{38}
$$

The density first-order terms cancel by $\sum_j\zeta_j\nabla\zeta_j=0$. The right side is bounded, and its difference from the $s=0$ expression is $O(|s|)\|u\|^2$. Combining the inner and outer estimates and the undeformed IMS identity proves (2) on the global ungauged core.

## Common closure and spectator restriction

Equip the closed form domain with

$$
\|u\|_{\mathcal Q}^2=q_2^{\mathrm{ung}}[u]+C_0\|u\|^2.
\tag{39}
$$

Polarization of (2) extends $q_{2,s}^{\mathrm{ung}}-q_2^{\mathrm{ung}}$ to a bounded sesquilinear form on this space. For a sufficiently small parameter disk its relative norm is less than $1/2$. The perturbed forms are closed and sectorial on the same domain. Their compact-core coefficients are holomorphic and their bounds locally uniform, so form-norm approximation proves holomorphy for every pair of domain vectors. For real $s$, the ambient pullback maps the compact smooth core bijectively to itself; uniqueness of closure identifies this form with the exact unitary pullback of the ungauged Hamiltonian. In particular the real pullback preserves (39).

The proof already applies to Hilbert-valued vectors: the matrices in (15) act on the finite coordinate index, and the actual child Clifford matrices act as their tensor products with $1_{\mathscr K}$. None of the estimates depends on $\dim\mathscr K$. Alternatively, finite spectator tensor rank is dense in the tensor form domain and all estimates pass to its closure.

Let $\rho_{\mathscr K}$ be any strongly continuous unitary SU(2) representation. Since (35) is gauge equivariant, $U_s\otimes1$ commutes with the diagonal child-plus-spectator action for real $s$. The core form identities and their holomorphic continuation are invariant under that action for every small complex $s$. The group-average projection preserves the common form domain and yields the same estimate on its invariant subspace, with the same constants.

If this invariant subspace is expressed in a gauge-fixed frame, its color-axis derivative is replaced by the appropriate combination of internal spin and spectator generators. Those generators can have arbitrarily large orbital occupation. Equations (12), (19), and (25) retain their entire positive angular contribution, so no bounded-spin estimate and no external occupation defect is needed. The ambient proof is preferable because it does not introduce domains for separate spectator generators that the invariant coupled form does not require.

## Recursive scope

This establishes the child common-form input required when a full external oscillator transforms under residual SU(2). It removes the restriction that the child itself be a color singlet or that the spectator occupation be bounded. The original physical theorem follows by taking the invariant subspace with a trivial spectator.

It does not control the additional mixed child–external normal metric of an SU(3) binary chart. Terms involving the external fast momentum and the unbounded child still require their own joint oscillator cancellation estimate. Uniformity of the child form in the spectator representation supplies one ingredient for that estimate; it does not imply that the external normal metric is a tensor product. No global SU(3) form, deformed essential spectrum, or point-spectrum conclusion follows from this note alone.
