# Positive-child saturation of the charge-scale form bound

The later [pair-squeeze rank calculation](commuting-forest-squeeze-gram.md#prescribed-mean-energy-and-rank-lower-bound) extends this mechanism to every fixed rank and gives actual kernel-orthogonal packets with mean energy exactly $1/N$ and curvature $\gtrsim\sqrt N$. It also proves the necessary envelope growth $C_N\ge2\sqrt2\cot(\pi/(2N))$, linear in rank. These are mean-energy form vectors, not spectral-window vectors. Actual source control and a rank-uniform spectral exclusion remain open; the [regular-forest transport estimate](regular-forest-squeeze-transport.md) retains explicit gap and gate costs.

Removing the entire zero eigenspace does not make the rank-two curvature form smaller than the charge scale on arbitrary vectors of small mean energy. Actual physical packets escaping down a commuting valley give a counterexample. A small normal excitation, with no ground-state component required, supplies a curvature expectation of order the square root of the complete physical energy.

This is a batch-80 forward derivation, pending independent review. The packets are form vectors, not eigenvectors or vectors confined to a shrinking spectral interval. They do not contradict the established rank-two low-window compression theorem. They show why the remaining positive-to-positive forced child block cannot be controlled from its mean energy alone.

## Result

Let $H=h_2$, let $Q_\beta^2=H$ be the sixteen actual physical charges, and fix one real unit-spinor curvature multiplier $M=M_\alpha$. Set

$$
P_0=\mathbf1_{\{0\}}(H),\qquad P_+=I-P_0,
\qquad q[u]=\|Q_\beta u\|^2.
\tag{1}
$$

The kernel projection is the whole zero projection; no uniqueness is assumed. There are normalized physical vectors $v_R\in D(q)\cap\operatorname{Ran}P_+$ and constants $c,C>0$ such that, for all sufficiently large $R$,

$$
\boxed{
cR^{-2}\le q[v_R]\le CR^{-2},\qquad
M[v_R,v_R]\ge cR^{-1},\qquad v_R\rightharpoonup0.
}
\tag{2}
$$

In particular,

$$
\liminf_{R\to\infty}
\frac{|M[v_R,v_R]|}{q[v_R]^{1/2}}>0.
\tag{3}
$$

Thus no uniform $o(\sqrt q)$ modulus holds for $P_+MP_+$ on normalized physical form vectors, and no bound $|M[u,u]|\le Cq[u]^\gamma$ with $\gamma>1/2$ holds on that class near zero. This remains true if the zero eigenspace is absent.

## Actual valley packet

Use the exact physical single-pair lift already used in [the moving-collar saturation theorem](binary-collar-scale-saturation.md#sharp-child-inverse-cost). Choose a fixed regular angular cone in the nine-dimensional canonical relative-center variable $c$, a normalized smooth profile $f$ compactly supported in a center annulus in that cone, and one center-fermion vector of definite parity. The actual slice unitary $U_e$ includes the physical density, gauge action and induced fermion action. The compact normalized fast column is $J_h$, with a fixed smooth radial fast gate. Define

$$
f_R(c)=R^{-9/2}f(c/R),\qquad
 g_R=U_e^*J_hf_R.
\tag{4}
$$

Use the honest Weyl extension on the labeled cover, or equivalently the corresponding physical ordered chart. Its normalization is included in (4). Every packet is a smooth physical compact vector and has the same definite total fermion parity. For fixed positive constants $a,b$,

$$
\|g_R\|=1,\qquad
\operatorname{supp}g_R\subset\{aR\le r\le bR\}.
\tag{5}
$$

The actual diagonal and normal-column identities, specialized from [the simultaneous charge calculation](three-center-channel.md#simultaneous-normal-line) to one pair, are

$$
J_h^*U_eQ_\beta U_e^*J_h=D_{c,\beta},
\qquad
\|(I-J_hJ_h^*)U_eQ_\beta U_e^*J_hf_R\|
\le C R^{-1}.
\tag{6}
$$

The pair vacuum is common to all sixteen charges. The extra three-color normal terms of the cited calculation are absent at rank two. Since $D_{c,\beta}^2=-\Delta_c/2$,

$$
\boxed{
c_0R^{-2}\le q[g_R]\le C_0R^{-2},
\qquad c_0=\tfrac12\|\nabla f\|^2>0.
}
\tag{7}
$$

The lower bound uses the exact diagonal in (6), and the upper bound retains its actual normal column. No frozen Hamiltonian is substituted for the physical energy.

## Curvature column and its actual energy

The exact polynomial identity, recorded in [the physical weak-form theorem](physical-virial-domain.md), is $M(X)^2=V_B(X)I$. On the regular one-pair slice, write $X=b+t$, with $|b|\asymp R$ and the selected-axis fast coordinate zero. The actual potential satisfies

$$
cR^2|t|^2\le V_B(b+t)
\le C(R^2|t|^2+|t|^4)
\tag{8}
$$

on the fixed fast tube. The lower bound uses just the commutators with the selected diagonal matrix, as in [the regular-cone estimate](three-center-channel.md#regular-cone).

The [actual axial pair Gaussian](forest-ground-overlap.md#common-commuting-vacuum), including its positive normal-coordinate half-density, has a covariance uniformly comparable to $R^{-1}$ on this cone. Its fixed compact gate changes every fixed moment by an exponentially small quantity. Hence

$$
\int|t|^2|J_hf_R|^2\asymp R^{-1},\qquad
\int|t|^{2j}|J_hf_R|^2\le C_jR^{-j}.
\tag{9}
$$

Equations (8)--(9) give

$$
\boxed{
cR\le\nu_R^2:=\|Mg_R\|^2
=\langle g_R,V_Bg_R\rangle\le CR.
}
\tag{10}
$$

The required energy estimate for this new column also uses the actual charge. In the exact density-flattened axial expression (8)--(9) of [the simultaneous charge calculation](three-center-channel.md#simultaneous-normal-line), rank two has

$$
U_eMU_e^*=E_{t,\alpha}+\mathcal B_{2,h,\alpha},
\qquad
E_{t,\alpha}=O(Rt),\qquad
\mathcal B_{2,h,\alpha}=O(t^2).
\tag{11}
$$

Here $E_{t,\alpha}$ is the position part of the frozen pair charge. The normal-color quadratic term and the normal-color derivative term vanish because the bracket of the two off-diagonal color directions is Cartan. The exact free-center derivative, missing momentum and cubic spin-density term are retained.

For completeness, the leading fast derivative of $(Rt)\chi_h$ is bounded by a sum of $R\chi_h$ and $R^2t^2\chi_h$, plus exponentially small gate terms. The leading position operator acting on it is also bounded by $CR^2t^2\chi_h$. Both have $L^2$ norm at most $CR$ by (9). Derivatives of the quadratic term $t^2\chi_h$ are smaller. Slow derivatives of the profile, angular frame and normalized fast section cost $R^{-1}$; the missing-momentum coefficient is $O(t/R)$ and the cubic spin-density coefficient is $O(R^{-1})$. Their products with (11) are again bounded by $CR$. These are the exact slice coefficients, including the spin–density cancellation, rather than ambient derivatives in a fictitious product metric. Consequently, for every physical charge,

$$
\boxed{
\|Q_\beta Mg_R\|\le CR,
\qquad q[Mg_R]\le CR^2.
}
\tag{12}
$$

All vectors in this calculation have compact physical support in a regular chart, so the multiplication, differentiation and domain products are ordinary core operations. No weak-form estimate is used to infer the norm of $Mg_R$.

## Small normal admixture

Define

$$
w_R=\nu_R^{-1}Mg_R,
\qquad t_R=R^{-3/2},
\qquad u_R=\frac{g_R+t_Rw_R}{\sqrt{1+t_R^2}}.
\tag{13}
$$

The curvature multiplier is odd in fermion parity. Thus $w_R$ has parity opposite to $g_R$, and

$$
\langle g_R,w_R\rangle=0,
\quad M[g_R,g_R]=M[w_R,w_R]=0,
\quad q[g_R,w_R]=0.
\tag{14}
$$

The last equality follows because $H$ is even, or directly because $Q_\beta g_R$ and $Q_\beta w_R$ have opposite parity. Also

$$
M[g_R,w_R]=\nu_R,
\qquad q[w_R]\le CR
\tag{15}
$$

by (10)--(12). Therefore the normalization, energy and curvature are exact:

$$
\begin{aligned}
\|u_R\|&=1,\\
q[u_R]&=\frac{q[g_R]+t_R^2q[w_R]}{1+t_R^2},\\
M[u_R,u_R]&=\frac{2t_R\nu_R}{1+t_R^2}.
\end{aligned}
\tag{16}
$$

It follows that

$$
cR^{-2}\le q[u_R]\le CR^{-2},\qquad
M[u_R,u_R]\ge cR^{-1}.
\tag{17}
$$

Both $g_R$ and $w_R$ have the same physical radial support (5): $M$ is multiplication. The construction has not mixed in a child zero state.

## Removing the whole zero eigenspace

It remains to remove any accidental overlap with the exact kernel. The accepted whole-kernel moment theorem gives, for a fixed $s>1$,

$$
\|\langle r\rangle^sP_0\|<\infty,
\qquad \|MP_0\|<\infty,
\qquad P_0MP_0=0.
\tag{18}
$$

For example, $s=2$ is already supplied by the older whole-kernel moments, so no new endpoint is needed. The bounded multiplier column follows from the finite fourth moment and $M^2=V_B\le Cr^4$. The ground diagonal is the exact weak Ward identity. The [full-kernel observation theorem](binary-full-kernel-observation.md#uniform-zero-mode-moment) supplies uniformity on the finite-dimensional whole kernel; uniqueness is unnecessary.

Using the actual annular support of $u_R$,

$$
\|P_0u_R\|
\le\|P_0\mathbf1_{\{r\ge aR\}}\|
\le C_sR^{-s}.
\tag{19}
$$

Put

$$
v_R=\frac{P_+u_R}{\|P_+u_R\|}.
\tag{20}
$$

The denominator is $1+O(R^{-2s})$. The charge annihilates $P_0$, so $q[P_+u_R]=q[u_R]$. The signed curvature form is legitimate on these vectors by its established charge-graph extension, and (18) gives

$$
\begin{aligned}
M[P_+u_R,P_+u_R]
&=M[u_R,u_R]-2\operatorname{Re}\langle MP_0u_R,u_R\rangle,\\
\left|M[P_+u_R,P_+u_R]-M[u_R,u_R]\right|
&\le C R^{-s}=o(R^{-1}).
\end{aligned}
\tag{21}
$$

Combining (17), (20)--(21) proves (2)--(3). The annular packets $u_R$ converge weakly to zero, and their kernel projections vanish in norm, so $v_R\rightharpoonup0$ as well.

## Consequence for the forced child

The packet has a norm-small normal component whose complete physical energy and curvature cannot be dropped. Removing the exact kernel does not remove that component. Consequently the mean-energy statement $\mathfrak q[P_+\eta_E]\le CE$ alone cannot imply an $o(\sqrt E)$ estimate for its positive-to-positive curvature form.

This does not contradict

$$
\|\mathbf1_{[0,E]}(H)M\mathbf1_{[0,E]}(H)\|
\le CE^{3/4},
\tag{22}
$$

proved in [the normal threshold theorem](normal-curvature-threshold-error.md). In fact (2) and (22) imply that $v_R$ cannot belong to $\operatorname{Ran}\mathbf1_{[0,\Lambda R^{-2}]}(H)$ for any fixed $\Lambda$ and all sufficiently large $R$. These packets are not claimed to be the actual image of a low parent spectral vector. An ordered higher graph estimate, a compatible source cancellation, or a stronger actual spectral allocation may still control that image.

The exact unit entry was read in full. The Markdown style skill is applied. The physical lift, common pair normalization, exact reduced charge and whole-kernel bounds are accepted own-unit inputs. A focused helper supplied the charge-graph estimate (12); the actual admixture and whole-kernel removal are derived above. No external source, numerical premise, other research unit, forum or AGENTS2.md was used, and no metadata or historical proof was changed. The original finite-mass existence question remains unresolved; the new result rules out a proposed all-form shortcut rather than an actual eigenstate mechanism.
