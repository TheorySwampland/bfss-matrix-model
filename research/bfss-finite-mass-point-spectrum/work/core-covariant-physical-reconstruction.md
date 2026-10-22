# Physical return of the covariant color source

## Result

The unweighted covariant charge has a physical contraction whose limit can be determined, including its complete next source. Its natural contraction returns a positive covariant excitation to the physical low-energy sector. A separate exact Clifford identity connects that contraction to the actual physical raw tuple and a retained first-order current.

Use the actual setting of [covariant transport](core-vacuum-covariant-transport.md), with

$$
C=\delta G,\quad K=[C,B]/h,\quad Z=C\psi,\quad W=K\psi,
\qquad H=C^*C=\delta^2C_G.
\tag{1}
$$

Here $H$ is constant, gauge invariant and self-adjoint, with $0\le H\le24I$. Define

$$
R=[\mathsf A,H]=\frac2h[\Phi,H],\qquad
\mathscr J_H=[\mathsf A,R]
=-2\sum_j(\partial_jR)h\partial_j+\frac2h[B,R].
\tag{2}
$$

The new actual conclusions are

$$
\boxed{
q_{\mathsf A}[H\psi]=o(1),\qquad
\|R\psi\|_{\mathcal H_{\mathsf A}}=o(1),\qquad
\mathsf A(R\psi)-\mathscr J_H\psi=o_{\mathcal H_{\mathsf A}'}(1),
\quad \|\mathscr J_H\psi\|\le C.
}
\tag{3}
$$

In particular the exact physical reconstruction is

$$
\boxed{
C^*W=\Phi\psi-\tfrac14R\psi,\qquad
\|C^*W+2U\psi\|=o(1).
}
\tag{4}
$$

Every fixed positive physical $\mathsf A$ band of $C^*W$ vanishes, although a fixed positive covariant band of $W$ sends nonzero mass back to the physical low-energy sector through $C^*$.

The small commutator behind (3) is special to the complete, unweighted color Casimir. The exact raw bridge below has a complete kinetic current whose disappearance is not proved. No corresponding smallness is claimed for the inverse-inertia observable or the original raw response. The finite-mass point-spectrum question remains open. These seventy-second-batch derivations are pending independent review.

## Actual setting

All norms and forms use the original full Hamiltonian and original global or native Dirichlet realization. The normalization is

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\delta=hs=(Nd)^{-1/2},\quad \delta^2N=h,\\
L=-h^2\Delta+2\Phi+2U,\quad \mathsf A=L/h,\quad
S_\alpha=Q_\alpha/\sqrt h,\qquad
q_{\mathsf A}[z]=\frac1{16}\sum_{\alpha=1}^{16}\|S_\alpha z\|^2.
\end{gathered}
\tag{5}
$$

The actual section is physical and lies in the moving vacuum, but every coefficient estimate below retains the full fermion module. It obeys

$$
\|\psi\|\le C,\quad q_{\mathsf A}[\psi]=o(1),\quad
\|B\psi\|=O(\sqrt h),\qquad B=\Phi+2U.
\tag{6}
$$

Its support is the existing positive-potential balanced cap, with $x$ bounded above and below, $U\ge u_->0$, and $s\|\mathcal A(y)\|\le C$. The existing scalar buffer equals one near this support. On the buffered cap,

$$
\|h\nabla z\|\le C\|z\|_{\mathcal H_{\mathsf A}}.
\tag{7}
$$

The accepted covariant transport theorem supplies uniform native bounds in both orientations for $C$, $K$, and the constant full force column $D=\delta\mathcal F$. It also gives

$$
[\mathsf A,C]=-2K,\qquad
\mathsf A Z=-2W+o_{\mathcal H_{\mathsf A}'}(1),\qquad
q_{\mathsf A}[Z]=4\langle\psi,U\psi\rangle+o(1).
\tag{8}
$$

All source identities are native form identities. No Hamiltonian spectral domain is assumed invariant under a supercharge.

## Narrow Casimir transition

Let $L_a$ denote the Hermitian generators in the external adjoint representation. On $\mathfrak g_{\mathbb C}\otimes F_N$, the total Casimir is

$$
C_{\rm tot}=I\otimes C_G+2NI+2\sum_aL_a\otimes G_a.
\tag{9}
$$

The two Casimirs in (9) commute. The one-copy Lie--Clifford estimate already used in the orbit-source and covariant-transport notes gives

$$
\left\|\sum_aL_a\otimes G_a^{(u)}\right\|\le CN
\tag{10}
$$

for one adjoint Clifford spin copy. It follows by expanding the square of $\sum_aL_ac(e_a\otimes u)$: its square is a scalar multiple of $NI$ plus this coupling, and its norm is $CN$. Sum the fixed sixteen spin copies to obtain the complete bound. Therefore

$$
\|C_{\rm tot}-I\otimes C_G\|\le CN.
\tag{11}
$$

An equivariant adjoint tensor $T_a$ defines an intertwining map from the adjoint tensor product into $F_N$. If an input color irreducible has Casimir eigenvalue $c$ and an output has eigenvalue $c'$, (11) implies

$$
T_a:\ c\longrightarrow c'\quad\Longrightarrow\quad |c'-c|\le CN.
\tag{12}
$$

This applies to $c(e_a\otimes u)$ and to the complete Yukawa coefficient family $F_{ia}$. It concerns the full fermion representation.

After multiplication by $\delta^2$, their transition width for $H$ is at most $Ch$. A fixed smooth Fourier multiplier equal to the identity on the bounded rescaled frequency interval, applied to $e^{itH}Te^{-itH}$, gives

$$
\|[H,c(v)]\|\le Ch|v|,\qquad
\|([H,D_j])_j\|_{\rm col}\le Ch\|D\|_{\rm col}\le Ch.
\tag{13}
$$

For the column estimate the left and right unitary actions preserve the whole column norm; no sum of separate component estimates is used. Since $D_j$ and $H$ are Hermitian, the corresponding commutator row has the same norm. The argument uses an exact finite-dimensional spectral band and does not depend on the number or spacing of its Casimir eigenvalues.

## Small supercharge commutator

Write $Q_\alpha=-ih\sum_j\Gamma_{j\alpha}\partial_j+P_\alpha(y)$ with the complete Clifford-linear potential. Since $H$ is constant,

$$
[S_\alpha,H]
=-i\sqrt h\sum_j[\Gamma_{j\alpha},H]\partial_j
+\frac1{\sqrt h}[P_\alpha,H].
\tag{14}
$$

For the derivative term, Fourier transform a compact core vector. At momentum $p$, $\sum_j\Gamma_{j\alpha}p_j$ is a single Clifford multiplier whose one-particle length is at most $C|p|$. Equation (13) therefore bounds the complete derivative operator without a coordinate-counting loss. The potential one-particle vector is bounded on the cap, so (13) applies pointwise to it. Thus

$$
\boxed{
\|[S_\alpha,H]z\|\le C\sqrt h
\bigl(\|h\nabla z\|+\|z\|\bigr)
\le C\sqrt h\|z\|_{\mathcal H_{\mathsf A}}.
}
\tag{15}
$$

Extend by the original form closure. Scalar buffering commutes with $H$ and introduces only the accepted scalar product-rule cost. Gauge invariance makes $H\psi$ physical. The complete spin trace gives

$$
q_{\mathsf A}[H\psi]\le
2\|H\|^2q_{\mathsf A}[\psi]
+Ch\|\psi\|_{\mathcal H_{\mathsf A}}^2=o(1).
\tag{16}
$$

Thus $C\psi$ can have positive native energy while its physical quadratic contraction $C^*C\psi$ has vanishing native energy.

## Complete physical Casimir source

The product rule and the adjoint of (8) give

$$
R=2K^*C-2C^*K.
\tag{17}
$$

The accepted row and column bounds prove uniform native bounds for $R$ and its adjoint. Since $\mathsf A\psi=o_{\mathcal H_{\mathsf A}'}(1)$, equation (16) gives

$$
R\psi=\mathsf A(H\psi)-H\mathsf A\psi
=o_{\mathcal H_{\mathsf A}'}(1).
\tag{18}
$$

This source transfer is local: insert the existing buffer in an arbitrary native test before using the local row bound. Interpolation with the uniform native bound yields

$$
\|R\psi\|^2\le
\|R\psi\|_{\mathcal H_{\mathsf A}'}
\|R\psi\|_{\mathcal H_{\mathsf A}}=o(1).
\tag{19}
$$

The full kinetic current strengthens this norm statement. The multiplier $R$ is linear in $y$, so $\Delta R=0$, and

$$
\partial_jR=\frac2h[D_j,H],\qquad
\mathscr J_H=-2\sum_j(\partial_jR)h\partial_j+\frac2h[B,R].
\tag{20}
$$

The derivative row is bounded by (13). The Clifford degree of $R$ is at most four. The one-particle frequencies of the quadratic $\Phi$ on the cap are at most $Ch$, so the fixed-degree Fourier commutator bound gives

$$
\|[\Phi,R]/h\|\le C\|R\|\le C.
\tag{21}
$$

The scalar $U$ commutes with $R$. Hence

$$
\|\mathscr J_Hz\|\le C\|z\|_{\mathcal H_{\mathsf A}},\qquad
\mathsf A(R\psi)=\mathscr J_H\psi+o_{\mathcal H_{\mathsf A}'}(1).
\tag{22}
$$

The second equation transfers $R\mathsf A\psi$ through the already bounded adjoint row. Pair it against $R\psi$ and use (19):

$$
q_{\mathsf A}[R\psi]
=\operatorname{Re}\langle R\psi,\mathscr J_H\psi\rangle+o(1)=o(1).
\tag{23}
$$

This proves (3). In particular $\mathscr J_H\psi=o_{\mathcal H_{\mathsf A}'}(1)$, but only its bounded $L^2$ norm is proved. Neither term of the complete current (20) has separately been shown small.

## Exact physical contraction

The $C_a$ are Hermitian and the $K_a$ are skew-Hermitian. The color double commutator and $\delta^2N=h$ give

$$
C^*K+K^*C
=\frac1h\sum_a[C_a,[C_a,B]]
=2\Phi.
\tag{24}
$$

Combining (24) with (17) gives the exact multiplier identity

$$
C^*K=\Phi-\tfrac14R.
\tag{25}
$$

Equations (6), (19), and (25) prove (4). Since $|\nabla U|\le C$, the scalar $U$ preserves actual form-smallness. Consequently

$$
\|\mathbf1_I(\mathsf A)C^*W\|=o(1)
\quad\text{for every fixed bounded }I\Subset(0,\infty).
\tag{26}
$$

This uses the norm approximation by $-2U\psi$ and does not require form-smallness of $B\psi$.

Nevertheless the previous positive-energy and energy-tail theorem gives some fixed $I=[\epsilon,R_0]\Subset(0,\infty)$ with

$$
\liminf\int_I\lambda\,d\mu_Z(\lambda)>0
\tag{27}
$$

whenever $\liminf\|\psi\|>0$. Write $P_I^{\rm cov}$ for the covariant restriction of the ambient projection. Its source equation gives

$$
\operatorname{Re}\langle\psi,C^*P_I^{\rm cov}W\rangle
=-\frac12\int_I\lambda\,d\mu_Z(\lambda)+o(1).
\tag{28}
$$

For any fixed $e>0$, the physical projection satisfies
$\|(1-P_{\le e}^{\rm phys})\psi\|=o(1)$. The vector $C^*P_I^{\rm cov}W$ is uniformly bounded. Thus

$$
\boxed{
\liminf\|P_{\le e}^{\rm phys}C^*P_I^{\rm cov}W\|>0
\qquad(e>0\text{ fixed}).
}
\tag{29}
$$

No support preservation of a spectral projection is needed: $C^*$ is a global bounded constant row. Equation (29) exhibits energy transfer between the covariant and physical sectors. The row $C^*$ does not preserve a fixed positive Hamiltonian band.

## Exact Clifford bridge to the raw tuple

Use the real skew color generator $A_a$, with $G_a=\mathcal J(A_a\otimes I)$ and $[G_a,c(v)]=-ic((A_a\otimes I)v)$. Let $E_y e_\alpha=\sum_i y_i\otimes\gamma_i e_\alpha$, and put

$$
\begin{gathered}
D_a^{\rm orb}=(A_ay)\cdot\nabla,\qquad
\mathscr G_a=D_a^{\rm orb}-iG_a,\\
T_{a\alpha}=c(E_{A_ay}e_\alpha),\quad
U_{a\alpha}=sT_{a\alpha},\quad
R_\alpha^{\rm pos}=c(E_ye_\alpha),\\
\mathcal K_\alpha=[Q_\alpha,B]/h,\qquad
\mathcal K_\alpha^\perp=\mathcal K_\alpha+iaR_\alpha^{\rm pos},
\quad a=3\nu_d^2,\qquad
V_{a\alpha}=[U_{a\alpha},B]/h.
\end{gathered}
\tag{30}
$$

The symbol $\mathcal K_\alpha$ has a spin index and is distinct from the covariant color column $K$ in (1). Throughout this section it means the full ambient commutator. A physical Gauss-reduced formula for $\mathcal K_\alpha$ must not be applied to the covariant section $U_{a\alpha}\psi$.

The exact spin-traced Clifford identity is

$$
\sum_{\alpha=1}^{16}\{Q_\alpha,T_{a\alpha}\}
=-32ih\,\mathscr G_a-4hG_a.
\tag{31}
$$

Here is the coefficient calculation. The derivative term is $-32ihD_a^{\rm orb}$ because
$\sum_\alpha\langle E_je_\alpha,E_{A_ay}e_\alpha\rangle=16(A_ay)_j$.
Differentiating $T$ supplies

$$
-ih\sum_{j,\alpha}\Gamma_{j\alpha}\partial_jT_{a\alpha}
=-36hG_a.
\tag{32}
$$

Indeed each of the nine spatial directions gives
$\sum_{b,\beta}c(e_b\otimes e_\beta)c(A_ae_b\otimes e_\beta)=-4iG_a$.
The potential anticommutator has spin trace zero by
$\operatorname{tr}(\gamma_i\gamma_{jk})=0$.
Combining $-32ihD_a^{\rm orb}-36hG_a$ gives (31), including its residual $-4hG_a$.

The full $B$ is gauge invariant: $[\mathscr G_a,B]=0$. Commute (31) with $B$ and multiply by $\delta/h^2$. Since $\delta/h=s$, this gives

$$
\boxed{
-4K_a
=\sum_\alpha\bigl(
\{\mathcal K_\alpha^\perp,U_{a\alpha}\}
+\{Q_\alpha,V_{a\alpha}\}\bigr).
}
\tag{33}
$$

The position correction cancels exactly after the spin trace:
$\sum_\alpha\{R_\alpha^{\rm pos},U_{a\alpha}\}
=32s\langle y,A_ay\rangle=0$.
Thus (33) is an ambient identity before using the physical equation for $\psi$.

The returned Clifford multiplier is much smaller than a naive color-column estimate:

$$
\boxed{
M_\alpha=C^*U_\alpha
=\frac1N\sum_aG_aT_{a\alpha}
=\frac{i}{2h}[H,R_\alpha^{\rm pos}]+iR_\alpha^{\rm pos},
\qquad \|M_\alpha\|\le C.
}
\tag{34}
$$

To verify it, $[G_a,R_\alpha^{\rm pos}]=-iT_{a\alpha}$ gives
$\sum_a\{G_a,T_{a\alpha}\}=i[C_G,R_\alpha^{\rm pos}]$.
Also $\sum_a[G_a,T_{a\alpha}]=2iNR_\alpha^{\rm pos}$ by the adjoint Casimir. Equation (34) follows from $\delta s=1/N$ and $\delta^2N=h$. Its norm bound is precisely (13). In comparison the complete column satisfies
$\|U_\alpha\|_{\rm col}^2=2s^2N|y|^2=2|y|^2/h$.

The actual raw representative obeys
$k_\alpha=\mathcal K_\alpha^\perp\psi+o_{L^2}(1)$ by [actual vacuum concentration](core-negative-angular-amplitude.md), with $\|k_\alpha\|\le C$.
Returning (33) through $C^*$ therefore yields

$$
-4C^*W
=\sum_\alpha M_\alpha k_\alpha+\mathcal I_{\rm ret}\psi+o_{L^2}(1),
\tag{35}
$$

where the complete retained operator is

$$
\boxed{
\mathcal I_{\rm ret}
=\sum_\alpha C^*\left(
\frac{[Q_\alpha U_\alpha,B]}h
+iaR_\alpha^{\rm pos}U_\alpha\right).
}
\tag{36}
$$

Products retain their written order and include the full color contraction. To obtain (36), first keep all three remaining terms
$C^*\mathcal K_\alpha^\perp U_\alpha\psi$,
$C^*Q_\alpha V_\alpha\psi$, and
$C^*V_\alpha Q_\alpha\psi$.
The first two combine by the commutator product rule into (36).
The last term is small because

$$
\|V_\alpha\|_{\rm col}\le Ch^{-1/2},\qquad
\|Q_\alpha\psi\|=o(\sqrt h).
\tag{37}
$$

For the column bound, $V$ is a Clifford multiplier with one-particle coefficient $is^2\mathcal A(y)E_{A_ay}e_\alpha$. The cap bound $s\|\mathcal A(y)\|\le C$ and
$\sum_a\|A_ay\|^2=2N|y|^2$ give (37).
Thus no source term has been dropped merely because it contains $Q_\alpha$; the required column scaling is paid explicitly.

For clarity, expansion of the product in (36) gives its complete first-order part and zeroth-order part:

$$
\begin{aligned}
\mathcal I_{\rm ret}
=\sum_{\alpha}C^*\bigg(
&-i\sum_j[\Gamma_{j\alpha}U_\alpha,B]\partial_j
-i\sum_j\Gamma_{j\alpha}U_\alpha(\partial_jB)\\
&-i\sum_j[\Gamma_{j\alpha}(\partial_jU_\alpha),B]
+\frac1h[P_\alpha U_\alpha,B]
+iaR_\alpha^{\rm pos}U_\alpha
\bigg).
\end{aligned}
\tag{38}
$$

Equations (35)--(38) hold first on the native compact core and then as the complete local distributional identity. On the actual representative their right-hand combination has a bounded $L^2$ realization: (35), the bounded $M_\alpha$, the bounded raw tuple, and the bounded $W$ show $\|\mathcal I_{\rm ret}\psi\|\le C$. This does not separately bound every term of (38).

Finally, (4) turns the raw bridge into the nonzero physical balance

$$
\boxed{
8U\psi
=\sum_\alpha M_\alpha k_\alpha+\mathcal I_{\rm ret}\psi+o_{L^2}(1).
}
\tag{39}
$$

This is an actual source identity connecting the positive-potential packet, the original raw tuple, and the complete returned kinetic current. A uniform native multiplier estimate for $M_\alpha$ is not proved here. Its $L^2$ bound alone does not transfer fixed-band escape of $k_\alpha$ through $M_\alpha$. Nor is $\mathcal I_{\rm ret}\psi$ shown small in the native dual. Equation (39) therefore does not close the raw-response estimate.

## Limit and provenance

The new unweighted result proves strong actual cancellation for $[\mathsf A,\delta^2C_G]\psi$ and determines $C^*W$ in norm. The exact spin-traced identity gives a new complete connection to the actual raw tuple with a dimension-uniform $L^2$ returned Clifford multiplier. The unresolved step is native control of that multiplier together with cancellation or absorption of the explicit current (38).

The Casimir argument does not extend automatically to the moving inverse-inertia observable. Its coefficients introduce another kinetic current and do not have the constant-Casimir transition mechanism used in (15). No disappearance of the inverse-inertia phase curvature, raw-response tightness, or finite-mass point spectrum follows here.

The inputs are the actual packet, complete force-column bound, native row/column theorem, Lie--Clifford coupling bound, covariant band theorem, and finite-degree Yukawa commutator bound in the linked local notes. The new derivations are the Casimir transition estimate, complete Casimir source closure, sector-changing physical return, and spin-traced raw-source bridge. One targeted helper derived (31)--(38); its exact signs and normalization were combined with the Casimir estimate in this note. All fermions and the full physical Gauss relation are retained. No external source, other research unit, or forum was used.

## Seventy-third-batch continuation

The [returned-current theorem](core-returned-current-control.md) proves the missing native bounds for the returned multiplier and its adjoint. The full current has a mandatory low-energy component; its connection contribution and complete remaining cancellation are explicit. The current is not shown negligible, and no raw-response or point-spectrum exclusion is inferred.
