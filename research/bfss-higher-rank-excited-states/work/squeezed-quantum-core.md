# Squeezed quantum core

Date: 2026-10-14. Batch: 036. Status: a new finite-order construction of actual compactly supported physical quasimodes, pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The mode decomposition and cubic cancellation in [averaged cubic core](averaged-cubic-core.md) are accepted inputs; their unchanged calculations were not rerun.

Batch 037 continuation: the [weighted quartic operator](weighted-quartic-core-operator.md) identifies the next full normal expression, including the broken-group charge correction, and the [minimal-domain analysis](quartic-minimal-domain.md) specifies the spectral condition needed for a vanishing original-energy residual. An arbitrary self-adjoint extension of an inverted quartic does not supply that condition.

## Result

The $h^{1/3}$–$h^{2/3}$ squeeze can be implemented without a positive quartic normal Hamiltonian or a long-time propagation theorem. In the ordinary Spin(9) type $\lambda_0=(6,6,6,0)$ and canonical conjugation sign minus, the construction below gives a sequence $h_j\downarrow0$ and normalized physical vectors $u_j\in C_c^\infty(\mathbb R^{72};\mathscr F)$ such that

$$
\boxed{\qquad
\|(P_{h_j}-1)u_j\|\le C h_j^{4/3},\qquad
P_h=-\frac{h^2}{2}\Delta+V_4+hV_F.
\qquad}
\tag{1}
$$

All vectors have support in one fixed compact configuration set. At the original BFSS energy $E_j=h_j^{-4/3}$, (1) gives an absolute residual bounded independently of $j$:

$$
\|(H_3-E_j)\widetilde u_j\|\le C.
\tag{2}
$$

It gives neither a vanishing original-energy error nor an eigenstate.

The construction uses the smooth group-saturated **phase-space** orbit as its base. Its normal bundle retains the residual stabilizer action, so no singular reduced configuration space is treated as a Euclidean chart. A nonzero section of the required fixed type is constructed directly and has an $h$-independent norm. The order-one cubic quantum correction is an exact multiplication phase. All unremoved slow terms, including the negative quartic and transverse matrix-fermion term, are bounded at the required $h^{4/3}$ scale.

## Compact isotropic base

Let $G=\mathrm{SU}(3)\times\mathrm{Spin}(9)$, with its actual actions on bosons and the full Clifford module, and retain the inherited central identifications. Fix the energy-one principal breathing orbit

$$
z(t)=(X(t),P(t)),\qquad
X_i=Aq(At)T_i,\quad P_i=A^2r(At)T_i,
\qquad A=3^{-1/4},
\tag{3}
$$

with $q,r$ and unit-amplitude full period $P_0$ as in the preceding note. Write $T_A=P_0/(2A)$ for the physical half-period. Its point stabilizer is the previously identified

$$
K=\mathrm{Spin}(3)_{\mathrm{diagonal}}\times\mathrm{Spin}(6).
\tag{4}
$$

Choose $n\in\mathrm{Spin}(9)$ above

$$
R_n=\operatorname{diag}(-1,-1,-1,-1,+1,+1,+1,+1,+1).
\tag{5}
$$

One lift is the product of the first four Clifford generators; its square is one. It normalizes $K$, and $n z(t)=z(t+T_A)$. Thus

$$
\Sigma=\{g z(t):g\in G,\ t\in\mathbb R\}
\tag{6}
$$

is the mapping torus of $gK\mapsto gnK$, of dimension $26+1=27$.

This is a smooth compact embedded submanifold of phase space, including the collapse. At $q=0$ its momentum is nonzero and has the same stabilizer (4); at $r=0$ its configuration is nonzero. The time tangent is independent of the group tangents at every point. A group element can identify two orbit points only when their scalar phase-space pairs $(Aq,A^2r)$ agree up to a common sign, giving precisely the full-period and half-period identifications already used in (6).

Every bosonic gauge and spatial momentum map is zero on $\Sigma$. Therefore the symplectic pairing of two group tangents vanishes. The pairing of a group tangent and the time tangent also vanishes, because the Hamiltonian is group invariant. Hence $\Sigma$ is isotropic. Its symplectic normal bundle has real rank

$$
2(72-27)=90.
\tag{7}
$$

The 45 coordinate and 45 momentum columns of the accepted physical Floquet frames give this normal bundle an explicit real polarization. In the notation $(s,c,a,b)$ of that calculation, the half-return map on its coordinate half is

$$
B(s,c,a,b)=(-s,c,-a,-R_6b),
\qquad R_6=\operatorname{diag}(-1,+1,+1,+1,+1,+1).
\tag{8}
$$

The same $B$ acts on the momentum half. Indeed the active physical matrices acquire a minus sign under $n$, while the Floquet half-period signs are $(+,-,+,-)$. Equation (8) follows by comparing the frame at $T_A$ with $n$ times the frame at zero. In particular, $B$ is orthogonal and $B^2=1$.

Let $E\to\Sigma$ be the rank-45 real coordinate bundle defined by the $K$ action and (8), and let $Y$ be a neighborhood of its zero section. Then $\dim Y=72$. The symplectic normal bundle of $\Sigma\subset T^*Y$ is canonically $E\oplus E^*$, identified with the actual normal bundle by the Floquet frames. The isotropic neighborhood construction consequently gives a symplectic embedding

$$
\kappa:\mathcal V\subset T^*Y\longrightarrow T^*\mathbb R^{72}
\tag{9}
$$

near the zero section over $\Sigma$, with this prescribed normal differential. It can be chosen $G$- and $C$-equivariant: take invariant tubular data and average the relative one-form used in the Moser correction over the compact symmetry group. This averaging preserves the required differential along $\Sigma$.

The isotropic neighborhood input is Guillemin–Sternberg, [*Semi-classical Analysis*, §2.4.3, Theorem 5](https://math.mit.edu/~vwg/semiclassGuilleminSternberg.pdf): compact isotropic embeddings with an isomorphism of symplectic normal bundles have symplectomorphic neighborhoods realizing that isomorphism. Here the two embeddings are the zero section over $\Sigma\subset T^*Y$ and (6), and the isomorphism is the explicit Floquet bundle, including (8). The equivariant relative-Moser adaptation was specified above. No statement about stability or propagation for a growing time is imported.

## Finite-order quantum transfer

Here is the precise quantum consequence of (9) needed in the argument. Work on half-densities and insert fixed compact microlocal cutoffs equal to one near $\Sigma$. The model carries the flat phase line determined by the action and Maslov transitions of the canonical graph. There is a scalar graph FIO $T_h$, tensored with the identity of $\mathscr F$, such that

$$
T_h^*T_h=I+O(h^2),\qquad
P_hT_h=T_h\widetilde P_h+O(h^2)
\tag{10}
$$

microlocally near $\Sigma$, in bounded $L^2$ operator norm. Its model symbol has an expansion

$$
\widetilde p=p\circ\kappa+h\widetilde p_1+O(h^2),
\tag{11}
$$

with smooth coefficients on a fixed neighborhood. All the errors in (10) are understood after the fixed cutoffs; the quartic growth at infinity is irrelevant to these local estimates.

For clarity, the finite-order construction of (10) is as follows. Cover the compact canonical graph by finitely many contractible nondegenerate real phase charts. The operator on a chart has the form

$$
(2\pi h)^{-(72+N)/2}
\int e^{i\Phi_\alpha(x,y,\zeta)/h}
a_\alpha(x,y,\zeta;h)f(y)\,dy\,d\zeta,
\tag{10a}
$$

with the usual half-density factors. Its phase critical set parametrizes the graph of (9), and its amplitude is supported in a fixed compact chart. This is the nonhomogeneous semiclassical calculus, which permits zero covectors; it is not the homogeneous FIO calculus on the punctured cotangent bundle.

Let $\lambda_X$ and $\lambda_Y$ be the Liouville forms. The closed form $\kappa^*\lambda_X-\lambda_Y$ has a primitive on each graph chart. Differences of these primitives on overlaps are constants $c_{\alpha\beta}$. After the half-density normalization, the additional phase-chart transition is the locally constant Maslov factor $e^{i\pi m_{\alpha\beta}/2}$. Define the domain phase line $L_h$ to have the inverse transitions required to cancel

$$
e^{ic_{\alpha\beta}/h}e^{i\pi m_{\alpha\beta}/2}.
\tag{10b}
$$

The graph neighborhood retracts onto $\Sigma$, so this flat line is pulled back from $\Sigma$ and extends over $Y$. Equations (27)–(29) impose its remaining holonomy on the chosen coefficient section. Along that sequence the transition holonomies are fixed; local amplitude and operator bounds are uniform in $j$.

Choose a unit half-density principal symbol in this matched line and patch its amplitudes by a partition on the graph. The local facts used here are the symbol surjectivity in §8.4, Theorem 42, and the transverse composition/symbol product in §8.2–§8.4, Theorems 40–41, of the cited primary text. Their exactness hypothesis is satisfied on each contractible phase chart. The graph and inverse graph compose transversally with excess zero because (9) is a local symplectic diffeomorphism. These are the relevant hypotheses; no clean-intersection result with an unknown excess is used.

Adjoint composition now gives $T_h^*T_h=I+hA_1+O(h^2)$ with a self-adjoint order-zero $A_1$ after cutoffs. Replacing $T_h$ by $T_h(I-hA_1/2)$ gives the first relation in (10); the same graph calculation gives its microlocal right inverse. The local Egorov theorem, §8.9.3, Theorem 46, then applies with this inverse. It gives (11), and keeping the subprincipal coefficient leaves a compact order-zero symbol times $h^2$. The usual $L^2$ bound for such a fixed compact smooth symbol gives the second relation in (10). This is an operator-norm remainder before applying a squeezed state, so it carries no inverse power from the transverse width.

The principal symbol can be chosen invariant under $G$ and $C$. The group part of the action one-form is zero. The connected stabilizer acts by cotangent lifts on the chosen real polarization. Its possible scalar action on the symbol line is a character of the connected semisimple $K$, hence is trivial. The gauge center acts trivially on both bosonic charts, and Spin central compatibility is inherited from the actual modules.

There is also no hidden scalar minus from $C$. At the reference orbit, the ambient configuration involution has negative space of dimension $9\dim V_2=45$. On the model configuration tangent, five negative directions are tangent to the gauge orbit and forty are the $c,a,b$ normal directions, again giving 45. The positive dimensions are likewise equal. The equivariant linear symplectic map therefore splits into its positive and negative symplectic blocks. Its metaplectic quantization commutes with the parity on each block, so the scalar intertwining sign is positive. Continuity extends this normalization along the reference orbit, and $G$ covariance extends it over its saturation.

Average the patched operator under these compact actions and apply the same polar normalization. The invariant principal symbol is unchanged, so the averaged operator remains elliptic with norm-one symbol and satisfies (10) after the indicated finite correction. It is exactly equivariant. This operation averages the **transfer operator**, not a normalized packet; it introduces no vanishing state-projection denominator.

The local canonical maps in (9) and the local graph phases may change Fourier chart at a collapse or turning point. Equation (10) is insensitive to such changes: they are included in the graph calculus and its Maslov transitions. A configuration gauge slice whose metric degenerates at $q=0$ is never used.

The action/phase-line gluing for framed isotropic states is explained separately in Guillemin–Uribe–Wang, [*Integral representations of isotropic semi-classical functions and applications*, §2.5](https://arxiv.org/html/2105.13571v1#S2.SS5). Their usual isotropic scale is $\sqrt h$; the different squeeze and its norm estimates here are proved directly below, rather than inferred from that scale-dependent class.

## Symbol below weight four

Use a physical time coordinate $t$ on each orbit chart, group coordinates $y$, normal coordinates $Q$, and their momenta $\tau,\eta,P_s$. The zero section over $\Sigma$ is $Q=P_s=\tau=\eta=0$. Assign

$$
w(Q)=1,\qquad w(P_s)=2,\qquad
w(\tau)=w(\eta)=w(h)=3.
\tag{12}
$$

The cotangent coordinate $\tau$ is chosen so that the orbit vector field is $\partial_t$. Since $p=1$ on $\Sigma$, its differential there is $d\tau$; in particular there is no term linear in the group momentum $\eta$ or normal variables. The prescribed normal differential of (9) is the actual Floquet frame. Its quadratic normal Hamiltonian is therefore

$$
H_2(P_s)=\frac12|p_s|^2-\frac\mu2|p_c|^2
-\frac{3\mu}{4}|p_a|^2+\frac14|p_b|^2,
\tag{13}
$$

and contains no $Q^2$ or $QP_s$ term. The action-dependent canonical lift is included in (9), rather than omitted by freezing the old radial variables.

It follows that the only nonconstant scalar term of weight less than four, apart from $\tau$, is a pure-configuration cubic $C_3(t,Q)$. The accepted averaged-cubic calculation implies

$$
\int_0^{2T_A}C_3(t,Q)\,dt=0.
\tag{14}
$$

This assertion survives the choice of canonical tubular chart. A change of that chart with fixed linear normal differential changes the pure-configuration cubic by a periodic time derivative. Terms containing a normal momentum are already of weight at least four. Equivalently, the averaged cubic on the periodic Jacobi columns is independent of the second-order correction to their loops.

Because the scalar part of $T_h$ is a graph FIO, its scalar subprincipal correction on $\Sigma$ is a real smooth function $a_0(t)$, independent of $y$ by equivariance. In the body frame, the matrix part there is the actual

$$
V_F(X(t))=Aq(At)M.
\tag{15}
$$

Thus, to the only weights that must cancel, the model operator is

$$
\widetilde P_h
=1+hD_t+C_3(t,Q)
+h\bigl[a_0(t)+Aq(At)M\bigr]
+\operatorname{Op}_h(R_{\ge4})+O(h^2).
\tag{16}
$$

Here $R_{\ge4}$ is a smooth symbol whose weighted Taylor expansion starts at weight four. It includes (13), all quartic configuration terms, all cubic terms with momenta, mixed terms $\eta Q$ and $\tau Q$, and the transverse subprincipal variation $hO(Q,P_s,\eta,\tau)$. Local connection changes replace group momenta by expressions containing $QP_s$; these also have weight three, so they preserve (12) and (16).

No complete averaged quartic is needed. In particular its known negative direction causes no loss in the upper norm bound below. Nor is it necessary to average the linear transverse fermion matrices: their instantaneous bounded coefficients already have the permitted weight four.

## Exact cubic phase

Let $S_3(t,Q)$ be the zero-full-period-mean homogeneous cubic solving

$$
\partial_tS_3=-C_3.
\tag{17}
$$

It is a well-defined scalar on the normal bundle. Uniqueness of the zero-mean primitive gives its $K$, $C$, and half-return covariance

$$
S_3(t+T_A,Q)=S_3(t,BQ).
\tag{18}
$$

Use the exact unitary multiplication

$$
\mathcal V_h(t,Q)=\exp\bigl(iS_3(t,Q)/h\bigr).
\tag{19}
$$

It satisfies the identities

$$
\mathcal V_h^{-1}(hD_t+C_3)\mathcal V_h=hD_t,
$$

$$
\mathcal V_h^{-1}hD_Q\mathcal V_h
=hD_Q+\partial_QS_3.
\tag{20}
$$

The shift $\partial_QS_3$ is quadratic in $Q$, of the same weight as $P_s$. Group derivatives of the phase have weight three, the same as $\eta$. Consequently (19) preserves all the weighted estimates required for $R_{\ge4}$.

At $Q=h^{1/3}q_s$, the exponent is the fixed cubic $S_3(t,q_s)$, of order one. Equation (19) treats it exactly. A first-order expansion in $S_3/h$ would not do so. The momentum-containing pieces of the full cubic generator from the preceding note need not be exponentiated for residual (1): their corresponding Hamiltonian terms already have weight at least four. This is a weaker normal form than complete cubic elimination, but it is sufficient for the stronger quasimode residual.

## Fixed-type section and half-return

The accepted [core-sign construction](extremal-angular-selection.md#core-sign) supplies a nonzero intertwiner

$$
F_0\in\operatorname{Hom}_K(V_{\lambda_0},\mathscr F_{C=-1}),
\tag{21}
$$

supported on the common $K$ type $\mathbf1\boxtimes V_{(6,6,6)}$. The normalizer element (5) defines a unitary involution on this finite-dimensional Hom space,

$$
\mathcal B(F)=U_{\mathscr F}(n)F D_{\lambda_0}(n)^{-1},
\qquad \mathcal B^2=1.
\tag{22}
$$

It preserves the conjugation sign. Its reflection on the unused six-space exchanges the inequivalent Spin(6) types $(6,6,6)$ and $(6,6,-6)$. Therefore $F_0$ and $\mathcal B(F_0)$ have orthogonal source-type supports, and both

$$
F_\chi=F_0+\chi\mathcal B(F_0),\qquad \chi\in\{+1,-1\},
\tag{23}
$$

are nonzero and satisfy $\mathcal B(F_\chi)=\chi F_\chi$. This explicitly repairs the half-return matching, without assuming that the original single chiral stabilizer seed matches it by itself.

For $v\in V_{\lambda_0}$, define the induced section in body coordinates by

$$
\mathcal I_{F_\chi,v}(g)
=U_{\mathscr F}(g)F_\chi D_{\lambda_0}(g)^{-1}v,
\tag{24}
$$

where $D_{\lambda_0}$ is trivial on the gauge factor. The $K$ intertwining makes (24) a section over $G/K$. Its $G$ transformation law is exactly the gauge-trivial, ordinary type $\lambda_0$ law. Because $C$ acts on the gauge factor by its actual automorphism and $F_\chi$ has sign minus at the reference orbit, the induced section has the exact physical sign minus.

Schur orthogonality gives, for normalized Haar measure,

$$
\int_{G/K}\|\mathcal I_{F_\chi,v}(g)\|^2\,dg
=\frac{\operatorname{Tr}(F_\chi^*F_\chi)}{\dim V_{\lambda_0}}
\|v\|^2>0.
\tag{25}
$$

This constant has no $h$ dependence. A normal profile invariant under $K$, $B$, and $C$ does not change the covariance or the positivity in (25).

Along the orbit, the complete matrix transport is

$$
U(t)=\exp[-iM\Theta(At)],\qquad
\Theta(s)=\int_0^s q(v)\,dv,
\qquad U(T_A)=I.
\tag{26}
$$

The scalar subprincipal term in (16) is removed by multiplication by $\exp[-i\int_0^t a_0(s)\,ds]$. The full transport is smooth at collapse and uses the entire Clifford module. The possible scalar half-return from this factor and from the graph's Maslov line is denoted $e^{i\beta}$. It is fixed and independent of $h$; its numerical value is unnecessary for existence of a quantization sequence. Any sign in the metaplectic implementation of the orthogonal map (8) belongs to this scalar phase and is not discarded.

The classical half-action is

$$
\mathcal S_{1/2}
=\int_0^{T_A}\sum_i\operatorname{Tr}(P_i\dot X_i)\,dt
=2P_0A^3>0.
\tag{27}
$$

There is no action on a group-orbit path. The only nonzero real action period of $\Sigma$ is therefore generated by (27); group cycles and inherited central identifications introduce no additional independent Bohr–Sommerfeld condition. The latter already act in the actual modules in (21).

Choose one $\chi$ in (23). The combined half-return condition is

$$
e^{i\mathcal S_{1/2}/h}e^{i\beta}\chi=1.
\tag{28}
$$

It has the explicit positive sequence

$$
h_j=\frac{\mathcal S_{1/2}}
{2\pi j-\beta-\arg\chi},\qquad j\ \text{sufficiently large}.
\tag{29}
$$

The convention for $\beta$ in (28) includes the sign convention of the phase line. Changing that convention only shifts its representative, not the existence of (29). Thus a nonzero fiber eigenvector, its half-return condition, and the action/Maslov condition are all imposed on the actual chosen quantum sector.

## Weighted norm estimate

Choose a unit $K$-, $B$-, and $C$-invariant profile $\phi\in C_c^\infty(\mathbb R^{45})$, for instance a smooth radial bump, and set

$$
\phi_h(Q)=h^{-45/6}\phi(Q/h^{1/3}).
\tag{30}
$$

In parallel local trivializations of the phase line, let $v_h$ be (24) times (30), the exact cubic phase (19), and the unitary scalar/matrix transport in (26). Normalize by the constant in (25) and the time-circle volume. Condition (28) glues these expressions to a global unit model section. Their local covariant derivatives in $t$ and $y$ are uniformly bounded after the displayed cubic and fermion phases are retained.

For every fixed set of multi-indices, direct rescaling gives

$$
\left\|Q^\alpha(hD_Q)^\gamma
(hD_t)^k(hD_y)^\delta v_h\right\|
\le C_{\alpha,\gamma,k,\delta}
h^{(|\alpha|+2|\gamma|+3k+3|\delta|)/3}.
\tag{31}
$$

To see that (31) also holds with the phases, set $Q=h^{1/3}q_s$. Then $S_3(t,Q)/h=S_3(t,q_s)$ is a smooth cubic on the fixed support of $\phi$. Each $hD_Q$ becomes $h^{2/3}$ times a derivative plus multiplication by its fixed quadratic gradient. Each $hD_t$ or $hD_y$ contributes $h$ times a bounded operator on this fixed smooth profile and finite-dimensional coefficient. The scalar/matrix transport is unitary with bounded derivatives over the compact base.

A smooth symbol of weighted vanishing order four satisfies

$$
\|\operatorname{Op}_h(R_{\ge4})v_h\|\le C h^{4/3}.
\tag{32}
$$

Here is the operator justification, beyond pointwise power counting. On a fixed local chart, weighted Taylor expansion and Hadamard factorization write the symbol as a finite sum of monomials of weight at least four times smooth bounded symbols, plus a Taylor remainder of arbitrarily high chosen order. Place the monomials on the right in the quantization. Commuting a $Q$ past a $P_s$ inserts $h$, whose weight equals $1+2$; commuting a base momentum past its smooth coefficient also inserts a weight-three $h$. The reordered symbols therefore retain weighted order at least four. Their coefficient operators are uniformly bounded after the fixed microlocal cutoffs, and (31) gives (32). A sufficiently high ordinary Taylor remainder is handled by the same factorization and estimates. The finitely many coordinate patches give one uniform constant.

The exact cancellation (20) and transport equation then imply

$$
\|(\widetilde P_h-1)v_h\|
\le C h^{4/3}+O(h^2).
\tag{33}
$$

This retains the matrix term $hO(Q)$ at size $h^{4/3}$ and the indefinite kinetic terms at the same size. It uses no positivity, spectral assertion, or self-adjoint realization of an inverted effective quartic.

For a fixed microlocal cutoff equal to one near the model zero section, replacing $v_h$ by its cutoff changes every required estimate by $O(h^N)$ for arbitrary $N$. The normal configuration support already shrinks like $h^{1/3}$; repeated application of (31) gives arbitrary powers outside fixed normal or base momentum neighborhoods. This also verifies the microlocal hypothesis in (10), instead of presuming that the unusual squeeze lies in a standard $\sqrt h$ class.

## Transfer, domain, and compact support

Set $w_h=T_hv_h$ with the fixed microlocal cutoff just described. Equations (10), (25), and (33) give

$$
\|w_h\|=1+O(h^2),\qquad
\|(P_h-1)w_h\|\le C h^{4/3}.
\tag{34}
$$

The construction of $T_h$ is exactly symmetry equivariant, so $w_h$ is gauge invariant, has ordinary type $\lambda_0$, and has $C=-1$. Its norm is bounded below uniformly; there is no subsequent division by an unestimated type-projection norm.

Choose a fixed $G$- and $C$-invariant $\rho\in C_c^\infty(\mathbb R^{72})$ equal to one on a neighborhood of the compact configuration projection of $\Sigma$. The FIO wavefront relation and the model cutoff estimate give

$$
\|(1-\rho)w_h\|+
\|h\nabla w_h\|_{\operatorname{supp}\nabla\rho}
=O(h^N)
\tag{35}
$$

for every fixed $N$. The same conclusion follows directly by nonstationary integration on graph charts disjoint from $\Sigma$. The needed physical momenta remain in a fixed compact set, so applying the finitely many physical semiclassical derivatives in (35) does not lose the arbitrary-power estimate.

Consequently $[P_h,\rho]w_h=O(h^N)$ to any desired order. The normalized vector

$$
u_h=\frac{\rho w_h}{\|\rho w_h\|}
\tag{36}
$$

has the same exact symmetry sector, lies in the actual smooth compactly supported physical operator domain, and satisfies (1). Only the differential expression on these domain vectors is used; no unprojected evolution or new global self-adjointness premise is needed.

## Matching corollary

The existing [narrow-window filter](narrow-window-core-conormal.md#result) only requires $2\delta_h<w_h$ and a positive filtered-norm lower bound; it does not require $\delta_h/w_h\to0$. Let $C_\delta$ be the constant in (1) and choose a fixed $L>2C_\delta$. Take

$$
\delta_h\le C_\delta h^{4/3},\qquad
w_h=Lh^{4/3},\qquad
a_h=\chi\!\left(\frac{P_{h,D}-1}{w_h}\right)u_h.
\tag{37}
$$

In the same admitted growing-interface geometry, with interior inscribed radius at least $4c/h$, the accepted filter estimates give

$$
\|a_h\|^2\ge1-\frac{4C_\delta^2}{L^2}>0,
\qquad
\|(P_{h,D}-1)a_h\|\le C_\delta h^{4/3},
$$

$$
\|C_{Z_h}^*a_h\|_{\beta_h^*}
\le C_N(1+Lh^{-2/3})^{-N}=O(h^\infty).
\tag{38}
$$

This is a direct substitution into the existing certificate, not a new finite-propagation argument. Its original-energy window has fixed half-width

$$
Ew_h=L.
\tag{39}
$$

The filtered norm is uniformly positive; it need not tend to one for this fixed $L$. Choosing $L$ large makes the existing bound $\|a_h-u_h\|\le2C_\delta/L$ as small as desired. If a norm tending to one is preferred, the wider choice $w_h=h^{7/6}$ gives $\delta_h/w_h=O(h^{1/6})$ and an original half-width $E^{1/8}$ instead.

Apply [conormal-adapted core matching](conormal-adapted-core-matching.md#fixed-chart) to the window in (37), retaining its complete conormal range. For the normalized pure-core coordinate $x_h=(0,a_h)/\|a_h\|$, the resulting exact finite chart satisfies

$$
T_h(e)x_h=0,\qquad
\|A_h(1)x_h\|=\|M_h(1)x_h\|=O(h^{4/3})
\tag{40}
$$

throughout its stated neighboring-energy chart, with the defect estimate at $e=1$. The complete conormal remains $O(h^\infty)$ in the physical trace norm.

Consequently the sufficient constrained-crossing exponent condition in [core conormal obstruction](core-conormal-obstruction.md#crossing-derivative) improves to

$$
\boxed{\gamma+b<\frac43}
\tag{41}
$$

under the same unevaluated hypotheses $g_h\ge c_0h^\gamma$ for the actual conservative complementary gap and $c_h(e)\le C_0h^{-b}$ for radiation-kernel motion relative to its positive singular gap. Indeed its $\eta_h$ is now $O(h^{4/3})$, its conormal $\tau_h$ is $O(h^\infty)$, and the two non-negligible terms of that test have exponents $2(4/3-\gamma-b)$ and $8/3-3\gamma/2-b$, both positive under (41). The conditional crossing lies within $O(h^{8/3-\gamma})$ of the actual Rayleigh value, provided the required constant-rank interval exists.

Equation (40) does not establish the conservative gap or motion bounds. Even a constrained crossing still needs the exact transverse matching equation $\mathcal L(e_c)w(e_c)=0$ to produce a BFSS eigenvector. Neither a fixed-width original-energy window nor the stronger residual removes that equation.

## Scope and audit point

This finite-order construction closes the four implementation gaps listed in [averaged cubic core](averaged-cubic-core.md#quantum-requirement): the phase-space bundle crosses collapse smoothly; the necessary cubic phase is quantized exactly; the half-return has explicit nonzero fixed-type eigensections; and the weighted estimate (32), microlocal transfer (10), and cutoff estimate (35) control the actual residual and domain.

The result is new and still awaits independent review. Its main analytic audit point is the global equivariant graph-FIO transfer in (10), including its action/Maslov line; the local operator calculus, the compact isotropic geometry, and the required phase-line identifications have been stated explicitly so that this is a checkable construction rather than an unspecified normal-form premise. There is no remaining long-time propagation estimate or positivity hypothesis in the argument.

No conclusion about the exact Hermitian matching kernel, global radiation cancellation, or existence of an embedded eigenvalue follows. The bounded original-energy error in (2) is the strongest spectral claim made here.
