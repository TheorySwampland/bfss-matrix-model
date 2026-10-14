# Block extraction from the quadratic color radius

## Result

The quadratic color radius gives a rotation-invariant version of the actual high-frequency block observation. Unlike a threshold in one spatial component, this construction makes every matrix in the surviving large block small in operator norm at once. Its normal constraint also gives a force estimate across a spectral gap of the quadratic radius.

Use the actual normalized physical operator and notation

$$
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
x=|y|,\qquad\omega=y/x,
$$

$$
v(y)=\frac12\sum_{i<j}\|[y_i,y_j]_{\mathfrak g}\|_{\rm HS}^2,
\quad V(\omega)=s^2v(\omega),\quad
\mu(\omega)=\left\|\sum_i\operatorname{ad}_{\omega_i}\otimes\gamma^i\right\|.
\tag{1}
$$

Fix a compact annulus $x_-\le x\le x_+$ and an annular scalar cutoff $\chi$. Let $\Pi_\varepsilon$ be the actual global physical low spectral projection, or the native full Dirichlet projection, with $\varepsilon\le C_0h^{5/3}$. Put $H_a=\alpha(\mu/a)$, where $\alpha=0$ below one and $\alpha=1$ above two. For $0<a\le6$ and $Na^2>1296$, there is a continuous scalar observation

$$
\mathcal Z_a u=(B_tf_tH_a\chi u)_t
\tag{2}
$$

with an actual color projection $P_t$ on every active channel. Write $Q_t=1-P_t$. Its properties are

$$
\boxed{
\begin{gathered}
1\le\operatorname{rank}P_t\le1296a^{-2}<N,\\
\left\|\sum_i\operatorname{ad}_{Q_t\omega_iQ_t}
\otimes\gamma^i\right\|\le a/\sqrt2,\\
\sum_i\|\omega_i-P_t\omega_iP_t-Q_t\omega_iQ_t\|_{\rm HS}^2
\le \frac{C}{s^2a^8}
\quad\text{on the output support}.
\end{gathered}}
\tag{3}
$$

The adjoint operator in the second line acts on the large block. Subtracting its scalar center does not change it. Both the scalar observation and the projection prescription respect spatial rotations and gauge conjugation. All original Spin(9) types and parities are retained.

The complete actual packet obeys

$$
\begin{aligned}
0\le\|H_a\chi u\|^2-\|\mathcal Z_a u\|^2
&\le Ce^{-c\sqrt{Nd}}\|u\|^2,\\
\int q_L[B_tf_tH_a\chi u]\,dt
&\le\left[\varepsilon\|\mathcal Z_a\Pi_\varepsilon\|^2
+Ch^2(1+a^{-8})+Ce^{-c\sqrt{Nd}}\right]\|u\|^2.
\end{aligned}
\tag{4}
$$

At a mass cutoff comparable to $h^{5/3}$, this scalar cost is smaller than the cutoff for $a\gg h^{1/24}$. A sharper force-based choice of $B_t$ is available when $a\gg h^{1/32}$: it replaces the Cartesian off-block radius $C/(sa^4)$ by

$$
\boxed{\qquad C s^{-3/2}a^{-8},\qquad}
\tag{5}
$$

with exponential error $Ce^{-cN/a^4}$ and the same polynomial form cost in (4). The ratio of (5) to the quadratic-radius gap $a^4$ tends to zero.

This construction provides a finite small block and a simultaneous operator-norm bound on its complement. It does not select a fast line, provide a physical charge normal form in these new coordinates, or estimate the probability of the high-frequency part. The following is a forty-eighth-batch direct derivation, pending independent review.

## Quadratic spectral frame

Set

$$
R(\omega)=\sum_{i=1}^9\omega_i^2,
\qquad R\ge0,\qquad\operatorname{Tr}R=1.
\tag{6}
$$

For $m(\omega)^2=\sum_i\|\omega_i\|_{\rm op}^2$, one has $\mu\le6m$ and

$$
\lambda_{\max}(R)
\ge\max_i\|\omega_i\|_{\rm op}^2
\ge m^2/9\ge\mu^2/324.
\tag{7}
$$

Choose

$$
I_a=[a^2/1296,a^2/648],\qquad
\delta_a=c_*a^4,
\tag{8}
$$

with $c_*>0$ an absolute sufficiently small constant. It is chosen so that $2\delta_a\le a^2/2592$ throughout $a\le6$. Let $\xi_a(t)$ be a fixed rescaled smooth threshold profile, supported in $I_a$, bounded by one and equal to one on a subinterval $J_a$ of length $c_Ja^2$. With $\eta=0$ below one and $\eta=1$ above two, define

$$
F_t=\xi_a(t)\eta\!\left(
\frac{\operatorname{dist}(t,\operatorname{spec}R)}{\delta_a}\right),
\qquad S_a=\int F_t^2\,dt.
\tag{9}
$$

Every eigenvalue whose $2\delta_a$ neighborhood meets $I_a$ is at least $a^2/2592$. Equation (6) bounds their number by $2592a^{-2}$. Removing their neighborhoods from $J_a$ deletes length at most $4\cdot2592c_*a^2$. Taking $c_*$ sufficiently small gives, on the entire unit sphere,

$$
c a^2\le S_a\le Ca^2.
\tag{10}
$$

Consequently $f_t=F_t/\sqrt{S_a}$ is defined everywhere on the annulus and satisfies

$$
\int f_t^2\,dt=1,
\qquad f_t^2\le Ca^{-2}.
\tag{11}
$$

No choice of an eigenbasis or spectral rank is made in the scalar normalization.

The differential of $R$ satisfies

$$
\|DR(\omega)[u]\|_{\rm HS}
\le2m(\omega)|u|\le2|u|.
\tag{12}
$$

Thus spectral distance is $2/x$-Lipschitz as a function of $y$ on the annulus. The threshold profile is independent of $y$. Setting $D_F=\int|\nabla_yF_t|^2dt$, one obtains

$$
D_F\le\frac{Ca^2}{x^2\delta_a^2},
\qquad
|\nabla S_a|^2\le4S_aD_F,
$$

$$
\boxed{
\int|\nabla_yf_t|^2\,dt
=\frac{D_F}{S_a}-\frac{|\nabla S_a|^2}{4S_a^2}
\le\frac{C}{x^2a^8}.
}
\tag{13}
$$

On an active channel put

$$
P_t=\mathbf1_{(t,\infty)}(R),\qquad Q_t=I-P_t.
\tag{14}
$$

Its two spectra have distance greater than $2\delta_a$. On the support of $H_a$, (7) gives $\lambda_{\max}(R)\ge a^2/324>t$, so $P_t\ne0$. Also $\operatorname{rank}P_t\le1/t\le1296a^{-2}<N$.

Most importantly, $Q_tRQ_t\le tQ_t$. Since every summand in (6) is positive,

$$
\|Q_t\omega_iQ_t\|_{\rm op}^2
\le\|Q_t\omega_i^2Q_t\|_{\rm op}\le t.
\tag{15}
$$

Therefore the entire large-block one-particle operator satisfies

$$
\left\|\sum_i\operatorname{ad}_{Q_t\omega_iQ_t}\otimes\gamma^i\right\|
\le2\sum_i\|Q_t\omega_iQ_t\|_{\rm op}
\le18\sqrt t\le a/\sqrt2.
\tag{16}
$$

This statement involves every spatial matrix, not just the matrix used to choose an axis. The construction is rotation invariant because $\sum_i\omega_i^2$ is unchanged by an orthogonal change of the nine spatial labels.

## Potential localization

The actual matrix identity

$$
[R,\omega_j]
=\sum_i\left(\omega_i[\omega_i,\omega_j]
+[\omega_i,\omega_j]\omega_i\right)
\tag{17}
$$

gives

$$
\sum_j\|[R,\omega_j]\|_{\rm HS}^2
\le16m(\omega)^2v(\omega)\le16v(\omega).
\tag{18}
$$

Write $D_t$ for the angular off-block norm in (3). In an eigenbasis of $R$, each opposite-block matrix entry has eigenvalue difference at least $2\delta_a$. Thus

$$
D_t^2\le\frac{C v(\omega)}{\delta_a^2}
=\frac{CV}{s^2\delta_a^2}.
\tag{19}
$$

The spectral-projector derivative uses (12) and the actual gap, so its Hilbert–Schmidt directional norm is at most $C/(x\delta_a)$. Differentiating the scalar off-block norm then gives

$$
|\nabla_yD_t|\le Cx^{-1}(1+\delta_a^{-1}).
\tag{20}
$$

This is the derivative norm of one scalar function; no sum over a color basis is inserted.

Choose $T$ larger than the accepted compact potential threshold and put

$$
B_t=\beta\!\left(\frac{D_t}{C_*\sqrt T/(s\delta_a)}\right),
\tag{21}
$$

with $\beta=1$ below one and zero above two. Increasing $C_*$ makes both its missing-norm region and its derivative region subsets of the actual exponentially small event $V>T_0$. Equation (20) gives $|\nabla B_t|\le Cs/x$. Multiplication by $f_t$, integration, and (11) retain the actual exponential observation with no threshold-count factor.

Scalar IMS on $B_tf_tH_a\chi u$ now proves (4). The spectral term is bounded by $\varepsilon\|\mathcal Z_a\Pi_\varepsilon\|^2\|u\|^2$ for the whole spectral map, rather than by a separate spectral bound on each output vector. The derivative of $H_a$ costs $Ch^2a^{-2}$, which is included in (4); the transverse derivative is exponentially small on the actual input. This proves the potential-only version of (3).

## Normal identity across a quadratic-radius gap

For the stronger observation, work first at a Cartesian configuration $y$ with $|y|\le\rho$. Set

$$
S(y)=\sum_i y_i^2,
\quad P=\mathbf1_{(\tau,\infty)}(S),\quad Q=I-P,
\quad y_i=D_i+Z_i.
\tag{22}
$$

Assume the two spectra of $S$ are separated by at least $\gamma>0$. Since $P$ commutes with $S$, its off-block part vanishes exactly:

$$
\boxed{\qquad\sum_i(D_iZ_i+Z_iD_i)=0.\qquad}
\tag{23}
$$

This constraint replaces $Z_e=0$ in a component spectral slice. To use it, write the rectangular upper-right blocks as $z_i:Q\mathbb C^N\to P\mathbb C^N$ and the diagonal blocks as $A_i,B_i$. On the rectangular Hilbert–Schmidt space define

$$
K_i z=A_i z-zB_i,\qquad
L_i z=A_i z+zB_i,
\qquad\sum_iL_i z_i=0.
\tag{24}
$$

Both $K_i,L_i$ are self-adjoint on that finite-dimensional space. The off-block linear commutator is $M_{ij}=K_i z_j-K_j z_i$. With

$$
\mathsf T=\sum_iL_iK_i
=\left(\sum_iA_i^2\right)_{\rm left}
-\left(\sum_iB_i^2\right)_{\rm right},
\tag{25}
$$

one has the exact curl identity

$$
\mathsf T z_j
=\sum_iL_iM_{ij}+\sum_i[L_i,K_j]z_i.
\tag{26}
$$

The two diagonal parts of $S$ differ from $\sum_iA_i^2$ and $\sum_iB_i^2$ by $\sum_i z_i z_i^*$ and $\sum_i z_i^*z_i$. Hence

$$
\mathsf T\ge(\gamma-C|Z|^2)I.
\tag{27}
$$

Also $[L_i,K_j]$ is the sum of left and right multiplication by the diagonal commutators. Their row norm is bounded by $C(\sqrt{v(y)}+|Z|^2)$, since

$$
[D_i,D_j]
=[y_i,y_j]_{\rm diag}-[Z_i,Z_j].
\tag{28}
$$

Cauchy–Schwarz in (26), using $\sum_i\|L_i\|^2\le C\rho^2$, therefore gives

$$
\left(\gamma-C\sqrt v-C|Z|^2\right)|Z|
\le C\rho\left(\sum_{i<j}\|M_{ij}\|^2\right)^{1/2}.
\tag{29}
$$

The norm convention in (29) uses the complete Hermitian off-block matrices; the fixed factor between rectangular and full norms is absorbed into $C$.

Equation (18), now in Cartesian variables with $m(y)\le\rho$, also gives

$$
|Z|^2\le C\rho^2v/\gamma^2.
\tag{30}
$$

Consequently there is $K_\rho$ such that the single condition

$$
\gamma^2\ge K_\rho\sqrt{v(y)}
\tag{31}
$$

makes the left coefficient in (29) at least $\gamma/2$. To see this uniformly, use $\sqrt v\le\gamma^2/K_\rho$ and $|Z|^2\le C\rho^2\gamma^2/K_\rho^2$, then $\gamma\le\rho^2$ for a nontrivial split of $S$. Thus the linear off-block commutator controls $c_\rho\gamma^2|Z|^2$.

The exact [off-block Euler identity](core-gap-force-observation.md#exact-off-block-identity) holds for any fixed projection:

$$
\langle Z,\nabla v(y)\rangle
=\sum_{i<j}\|M_{ij}\|^2
+2\sum_{i<j}\langle C_{ij}+B_{ij},B_{ij}\rangle,
\tag{32}
$$

where $C=[D,D]$ and $B=[Z,Z]$. Its last term is at least $-4\sqrt v|Z|^2$. Increasing $K_\rho$ in (31) therefore proves

$$
\boxed{
\langle Z,\nabla v(y)\rangle\ge c_\rho\gamma^2|Z|^2,
\qquad
|Z|^2\le\frac{C_\rho}{s^4\gamma^4}
|\nabla(s^2v)(y)|^2.
}
\tag{33}
$$

The second inequality follows by Cauchy–Schwarz. No commuting-diagonal-block assumption is used. The quadratic spectral constraint (23), the actual potential and the actual radius gap supply the needed normal coercivity.

## Whole-packet force observation

For fixed $T$, condition (31) holds on $s^2v\le T$ whenever $\gamma\ge C_{\rho,T}s^{-1/2}$. Combining (33) with the complete physical force estimate

$$
\|\,|\nabla(s^2v)|u\|^2
\le C_\rho(s^2q_L[u]+s\|u\|^2)
\tag{34}
$$

gives a form barrier $2/s$ on

$$
|Z|\ge A_\rho\gamma^{-2}s^{-3/2}.
\tag{35}
$$

For a constant quadratic threshold $\tau$, the gap distance $\operatorname{dist}(\tau,\operatorname{spec}S(y))$ is $2\rho$-Lipschitz on the ball. Its spectral projection has directional derivative bounded by $C\rho/\gamma$, and the transverse norm has scalar derivative at most $C_\rho(1+\gamma^{-1})$. For the angular threshold $\tau=t x^2$, the extra perturbation $-2t x\,dx\,I$ has no opposite-block entry. The same bounds hold uniformly for bounded $t$ on the fixed annulus.

Nested scalar collars in radius, potential, quadratic gap and transverse norm therefore have derivative at most $C J\gamma s^{3/2}$ when $\gamma\ge Cs^{-1/2}$. The whole-projection IMS recursion is

$$
\left(2/s-\varepsilon\right)m_j^2
\le Ch^2J^2\gamma^2s^3m_{j-1}^2.
\tag{36}
$$

Since $hs^2=1/N$, choosing $J=\lfloor cN/\gamma\rfloor$ gives exponential decay $Ce^{-cN/\gamma}$ for $\varepsilon\le1/s$. The accepted upper-potential observation removes the potential collar at mass energy, since

$$
\frac{\sqrt{Nd}}{N/\gamma}=\gamma s\ge C\sqrt s.
\tag{37}
$$

This proves the same whole-packet transverse observation as in the component-gap theorem, now for the quadratic-radius projection. In the frame (14), the Cartesian distance from threshold is at least $x_-^2\delta_a$. Set $\gamma_0=x_-^2\delta_a/2$ and replace (21) by

$$
\widetilde B_t
=\beta\!\left(\frac{xD_t}{K\gamma_0^{-2}s^{-3/2}}\right).
\tag{38}
$$

The pointwise bound $f_t^2\le C/a^2$ and threshold interval length $Ca^2$ allow the uniform squared observation to be integrated without loss. Its first-derivative charge error is polynomial times the same exponential. Thus (4) holds with the new exponential and radius (5). The condition $a\gg h^{1/32}$ is exactly $s a^8\to\infty$ up to fixed comparability constants; it implies both $\gamma_0\gg s^{-1/2}$ and

$$
\frac{s^{-3/2}a^{-8}}{a^4}
=(s a^8)^{-3/2}\longrightarrow0.
\tag{39}
$$

It also implies the mass-order scalar localization condition $a\gg h^{1/24}$.

## Domain and remaining task

All scalar multipliers use only first weak derivatives. They are gauge invariant and rotation invariant, preserve the physical form domain, and preserve a native zero Dirichlet trace. The spectral projection is used only on its open gap patch; products with $f_t$ vanish before the gap closes. Finite-dimensional matrix identities are pointwise, and the force and IMS arguments extend from the physical core by form approximation. No charge image receives an artificial operator boundary condition.

The extracted small block may retain noncommuting internal matrices. The large-block estimate (16) uses the parent's normalized coordinates. Renormalizing that block by its own possibly small Hilbert–Schmidt radius can enlarge its normalized frequency; no child-radius lower bound is asserted. Its physical ordinary kinetic energy and fermion occupation are also not bounded by (16). The normal slice condition (23) differs from the single-component gauge condition of the preceding binary normal form, so transferring a fast-line theorem requires its own actual coordinate and connection calculation. The present result supplies the scalar frame, exact normal identity and true-packet observation only. It does not close a coupled count, radial capture or the original positive point-spectrum question.

The accompanying [exact slice calculation](core-quadratic-slice.md) now supplies those coordinates, coarea density and complete Gauss momenta. It also gives a gap-only selected-symbol obstruction outside the small-curvature regime and an averaged sixteen-charge principal lower bound inside that regime. The physical lowest fast band remains open.

## Frozen quantum continuation

The [forty-ninth-batch averaged-band calculation](core-quadratic-band.md) now determines the unique even full-stabilizer-trivial lowest line and an explicit dimension-independent excitation gap under the small-curvature hypothesis. Its ground energy need not be zero. A separate [selected spinor frame](core-quadratic-spinor-frame.md) gives exact selected-charge zero lines with bounded scalar derivative cost, at an implicit curvature threshold and fixed peeled rank. These are frozen-operator conclusions. The full moving quadratic-slice remainder and actual fast-line capture remain to be estimated.
