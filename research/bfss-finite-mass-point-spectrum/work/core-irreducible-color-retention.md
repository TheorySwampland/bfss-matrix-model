# Proper color retention of the irreducible balanced fiber

Batch-99 update: the [horizontal metric theorem](core-irreducible-horizontal-metric.md) gives an actual pure-quasifree eigenoccupation cost at least $0.1735837032$ asymptotically at the center, and an explicit open-region bound $1/400$, after removing both gauge and radial directions. Arbitrary amplitude variation is retained. The proper projected vector below is generally non-Gaussian; its norm and field retention do not bound the discarded horizontal derivative, so the new metric is not automatically transferred to it.

## Result and scope

The irreducible cap-two fiber from [batch 97](core-irreducible-fiber-inertia.md) survives a genuine two-sided color projection. Its normalized Casimir mean lies asymptotically between $1.19574225$ and $2.80425775$, so the fixed proper window $1<C_G/(Nd)<3$ loses only $O(h)$ of its norm, where $d=N^2-1$ and $h=d^{-1}$.

A choice of constant-in-space cut endpoints inside that window gives a sharper energy statement. The actual Yukawa propagation and averaging over order-$N$ disjoint boundary shells make the projected field-mean error and the original balance-square expectation $O(h/N)=o(h)$. A radial change of size $O(h)$ makes the initial balance exact. Consequently the compressed finite-Fock exponential retains the balanced center contribution with a relative $1+o(1)$ factor at fixed native time, even with an original balance-square penalty of strength $o(N)$.

The complete physical orbit kinetic cost has limiting lower and upper bounds $0.10935$ and $1.384818642$. Projection changes that cost by at most $O(h)$; it does not eliminate it. A genuine covariant extension exists in an explicit orbit tube, but the tube has a physical Dirichlet gap of order $N$. Thus proper-color retention is now proved, while a low-energy spatial amplitude and the corresponding physical core heat contribution remain unproved. These batch-98 conclusions await independent review.

## A field-dependent Casimir mean bound

Retain the original full Fock space, both parities, and the native normalization

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
J_y=\frac1{\sqrt{Nd}}\sum_i\gamma_i\otimes\operatorname{ad}_{y_i},
\qquad\Phi(y)=\mathcal Q(J_y),\\
A_a=I_{16}\otimes\operatorname{ad}_{t_a},\qquad
G_a=\mathcal Q(A_a),\qquad C_G=\sum_aG_a^2,\\
\mathcal C_{\rm col}(B)=\sum_a[A_a,[A_a,B]],
\qquad\sum_aA_a^2=2NI_{16d}.
\end{gathered}
\tag{1}
$$

The generators $t_a$ are orthonormal for the fundamental Hilbert–Schmidt metric. The accepted [sharp color Casimir calculation](core-sharp-force-casimir.md#color-casimir-bound-at-every-rank) gives

$$
0\le\mathcal C_{\rm col}\le(4N+4)I,
\qquad
\mathcal C_{\rm col}(J_y)=2NJ_y,
\qquad
\operatorname{Tr}J_y^2=\frac{32|y|^2}{d}.
\tag{2}
$$

The upper bound follows there from the highest-weight bound $\lambda\le2\theta$ on $\operatorname{End}(\mathrm{ad})$ and $c(2\theta)=4N+4$. It includes $N=2$ and is merely repeated over the spin matrix indices.

Let $\psi$ be any pure quasifree vector with all charge means zero, and let $K$ be its Hermitian imaginary-skew covariance. Then $K^2=I$, $\|K\|_{\rm HS}^2=16d$, and the accepted Wick normalization gives

$$
\langle C_G\rangle_\psi
=\frac1{16}\langle K,\mathcal C_{\rm col}K\rangle_{\rm HS},
\qquad
|\mu|:=|\langle\Phi(y)\rangle_\psi|
=\frac14|\operatorname{Tr}(KJ_y)|.
\tag{3}
$$

For $y\ne0$, let $P_y$ be Hilbert–Schmidt projection onto the line spanned by $J_y$. Equations (2)–(3) imply

$$
\|P_yK\|_{\rm HS}^2
=\frac{d\mu^2}{2|y|^2},\qquad
2NP_y\le\mathcal C_{\rm col}
\le(4N+4)I-(2N+4)P_y.
\tag{4}
$$

The line is reducing because the color Casimir is self-adjoint and has the stated eigenvalue there; the remaining operator is positive and bounded above by $4N+4$. Therefore the exact finite-rank sandwich is

$$
\boxed{
s:=\frac{\mu^2}{16|y|^2}
\le c_\psi:=\frac{\langle C_G\rangle_\psi}{Nd}
\le4+\frac4N-\left(1+\frac2N\right)s.
}
\tag{5}
$$

This uses the same realized covariance and field mean. In particular it is stronger than the previous bound $c_\psi\le8$, and it is not an assumption about a thermal state or an independent scalar color label.

## Exact balance at the irreducible center

Take the actual tuples and chiral pure quasifree vectors $y_N^0,\psi_N$ from the [irreducible construction](core-irreducible-fiber-inertia.md). They obey

$$
\begin{gathered}
|y_N^0|\longrightarrow r=\frac95,\qquad
\sqrt N\,\tau(y_N^0)\longrightarrow r,
\qquad U_N(y_N^0)\longrightarrow U_*:=\frac{3r^4}{8},\\
\Phi(y_N^0)\psi_N=\mu_N^0\psi_N,
\qquad 0\le\mu_N^0+2U_N(y_N^0)\le8rh,\\
gI\le N\Lambda_{y_N^0}\le a_*I,
\qquad g=\frac{81}{40},\qquad a_*:=\frac{27r^2}{8}=\frac{2187}{200}.
\end{gathered}
\tag{6}
$$

The upper inertia bound follows from the same channel event $\|\mathcal H_N|_{I^\perp}\|\le11/16$ used for the lower bound. Both bounds concern the whole traceless color space. The charge means of $\psi_N$ vanish because its covariance anticommutes with $\gamma_9\otimes I_d$.

For all sufficiently large $N$, set

$$
\lambda_N=
\left(\frac{-\mu_N^0}{2U_N(y_N^0)}\right)^{1/3}
=1-O(h),\qquad
y_N=\lambda_Ny_N^0,\qquad
\mu_N=\lambda_N\mu_N^0.
\tag{7}
$$

Here $0<\lambda_N\le1$. Quartic and field homogeneity give

$$
\boxed{\Phi(y_N)\psi_N=-2U_N(y_N)\psi_N.}
\qquad
N\Lambda_{y_N}\in[\lambda_N^2g,\lambda_N^2a_*].
\tag{8}
$$

This small rescaling preserves every limiting radius, cap, block-distance and joint-potential margin from the preceding note. In particular the tuple still lies outside every block tube of normalized width at most one for all sufficiently large ranks. The ratio $\mu_N^2/|y_N|^2$ is unchanged by the rescaling.

Applying (5) gives

$$
\boxed{
s_*\le\liminf c_N\le\limsup c_N\le4-s_*,
\quad
c_N:=\frac{\langle\psi_N,C_G\psi_N\rangle}{Nd},
\quad
s_*:=\frac{9r^6}{256}=\frac{4782969}{4000000}.
}
\tag{9}
$$

Thus the limiting mean interval is contained strictly in $(1,3)$. The accepted uniform [quasifree Casimir variance](core-thermal-casimir-band.md) also applies to these actual pure eigenvectors:

$$
\operatorname{Var}_{\psi_N}\!\left(\frac{C_G}{Nd}\right)
\le\frac{4128}{d}.
\tag{10}
$$

Chebyshev already shows that the fixed proper projection $R_N=\mathbf1_{\{1<C_G/(Nd)<3\}}$ loses $O(h)$ norm. This projection is independent of position and acts on the original full Fock space.

## Selecting boundaries with smaller field loss

Write

$$
T_N=\sqrt{\frac{C_G}{2N}}.
\tag{11}
$$

The actual Yukawa field has propagation at most one in this operator: $\mathbf1_I(T_N)\Phi(y)\mathbf1_J(T_N)=0$ if $\operatorname{dist}(I,J)>1$. This accepted [color propagation statement](core-physical-color-heat.md#actual-physical-input) holds for every tuple and keeps the outgoing transitions of the full field.

For all sufficiently large ranks, (9) places $c_N$ in $[7/6,17/6]$. Use the two normalized-Casimir buffer intervals

$$
I_-=[1,9/8],\qquad I_+=[23/8,3],\qquad
\eta=\frac1{24}.
\tag{12}
$$

Each buffer is at least $\eta$ from $c_N$. In $T_N$ coordinates its endpoints are $\sqrt{d a/2}$ and $\sqrt{d b/2}$ for $I=[a,b]$. It contains $m_{I,N}$ disjoint closed shells $[t_j-1,t_j+1]$, with centers separated by three and

$$
m_{I,N}
\sim\frac{\sqrt{d/2}}3(\sqrt b-\sqrt a)
\asymp N.
\tag{13}
$$

Removing a bounded number of endpoint shells ensures that they lie entirely inside the stated buffer. Their combined $\psi_N$ mass is at most $4128/(d\eta^2)$ by (10). Choose one shell of smallest mass in each buffer, with centers $t_{-,N},t_{+,N}$, and let $E_N$ be the spectral projection onto their union. Then

$$
\boxed{
b_N:=\|E_N\psi_N\|^2
\le\frac{4128}{d\eta^2}
\left(\frac1{m_{-,N}}+\frac1{m_{+,N}}\right)
=O\!\left(\frac1{dN}\right).
}
\tag{14}
$$

Define the selected proper color projection and normalized vector by

$$
\begin{gathered}
P_N=\mathbf1_{(t_{-,N},t_{+,N})}(T_N)\le R_N,
\qquad Q_N=I-P_N,\\
\delta_N=\|Q_N\psi_N\|^2
\le\frac{4128}{d\eta^2}=O(h),\qquad
v_N=\frac{P_N\psi_N}{\sqrt{1-\delta_N}}.
\end{gathered}
\tag{15}
$$

The endpoints may depend on rank and on the chosen center, but are thereafter constant in position. No position-dependent color projection or its derivative is introduced. The two cut buffers themselves are fixed, and $v_N$ belongs to the fixed proper window $(1,3)$. It therefore also belongs to every larger prescribed target with lower endpoint at most one and upper endpoint at least three. The present argument does not assert that the sharper inner cuts themselves preserve every physical low-energy source.

## Original field and balance after projection

Put $\Phi_N=\Phi(y_N)$ and $M_N=\|\Phi_N\|\le4\sqrt2|y_N|$. Finite propagation gives the two-sided boundary support

$$
[\Phi_N,P_N]=E_N[\Phi_N,P_N]E_N,
\qquad \|[\Phi_N,P_N]\|\le M_N.
\tag{16}
$$

The norm bound follows by writing the commutator as its two off-diagonal blocks relative to $P_N$. Since $\Phi_N\psi_N=\mu_N\psi_N$, it follows exactly that

$$
\begin{aligned}
\| (\Phi_N-\mu_N)v_N\|^2
&\le\frac{M_N^2b_N}{1-\delta_N},\\
\left|\langle v_N,\Phi_Nv_N\rangle-\mu_N\right|
&\le\frac{M_Nb_N}{2(1-\delta_N)}.
\end{aligned}
\tag{17}
$$

For the first line use $(\Phi_N-\mu_N)P_N\psi_N=[\Phi_N,P_N]\psi_N$. For the second use the exact cross-boundary expression $\langle P_N\psi_N,(\Phi_N-\mu_N)P_N\psi_N\rangle=-\langle P_N\psi_N,\Phi_NQ_N\psi_N\rangle$. Both vectors in this last pairing can be restricted to $E_N$, and their norm product is at most $b_N/2$.

The exact balance (8) therefore yields

$$
\boxed{
\begin{aligned}
\langle v_N,\Phi_Nv_N\rangle
&=-2U_N(y_N)+O(h/N),\\
\langle v_N,P_N(\Phi_N+2U_N(y_N))^2P_Nv_N\rangle
&=O(h/N)=o(h),\\
\langle v_N,\Phi_N^2v_N\rangle
&=4U_N(y_N)^2+O(h/N).
\end{aligned}
}
\tag{18}
$$

The middle line retains the original field square. It is not replaced by the square of the compressed field. The vector $v_N$ is generally non-Gaussian; no Wick identity is applied after projection.

Color commutation and $0\le C_G/(Nd)\le24$ give

$$
c_N^P:=\frac{\langle v_N,C_Gv_N\rangle}{Nd}
\le\frac{c_N}{1-\delta_N},\qquad
|c_N^P-c_N|\le\frac{24\delta_N}{1-\delta_N}=O(h).
\tag{19}
$$

Thus all realized joint moments required by the previous optimized gauge potential have the same limits. In particular, with $\mathcal M_{\theta,u}$ defined in that note,

$$
\boxed{
\limsup_N\sup_{u\in\mathbb R,\,0\le\theta\le1}
\langle v_N,P_N\mathcal M_{\theta,u}(y_N)P_Nv_N\rangle
\le-\frac{50034690391}{31014192500}<-\frac85.
}
\tag{20}
$$

The previously proved lower bound for the comparison denominator remains valid because $c_N^P\le8$ eventually and (18) retains the original second field moment. The stronger color mean could improve the scalar constant, but is not needed for (20). The fixed capped perturbation argument from the preceding note also applies to the fixed projected vector: throughout $\sqrt N\,\tau(\Delta)\le10^{-3}$, the optimized expectation is below $-3/2$ eventually, with radius and cap below two and every normalized block distance greater than one. After such a perturbation the balance assertion (18) is no longer asserted.

## The actual finite-Fock exponential

For $\kappa_N\ge0$, define the actual finite matrix on $\operatorname{Ran}P_N$

$$
F_{N,\kappa}
=P_N\left[2U_N(y_N)+2\Phi_N
+\kappa_N(\Phi_N+2U_N(y_N))^2\right]P_N.
\tag{21}
$$

Equations (17)–(18) and finite-dimensional spectral Jensen give, for fixed $t>0$,

$$
\boxed{
\operatorname{Tr}_{\operatorname{Ran}P_N}e^{-tF_{N,\kappa}/h}
\ge\langle v_N,e^{-tF_{N,\kappa}/h}v_N\rangle
\ge\exp\!\left[\frac{2tU_N(y_N)}h
-O\!\left(\frac{1+\kappa_N}{N}\right)\right].
}
\tag{22}
$$

For every $\kappa_N=o(N)$ this retains the original exactly balanced eigenlevel contribution with relative loss at most $1+o(1)$. The analogous statement for the compressed Yukawa exponential alone has leading exponent $4tU_N(y_N)/h$. The proof pays the two actual color boundaries and the original balance-square penalty at native time; a norm-loss estimate alone would give only an order-one exponential debit.

Equation (22) is a finite-Fock statement at the center. It is not a lower bound for a physical spatial heat trace, and it does not commute the color cut through the field exponential. The surviving matrix is the original ordinary compression.

## Complete orbit kinetic cost

The rescaled tuple still has scalar common commutant. Its stabilizer is the gauge center, which acts trivially on the original exterior Fock representation. Since $P_N$ commutes with the gauge action, $v_N(gy_N)=U_gv_N$ is a genuine covariant orbit section.

For a stabilizer-invariant vector $w$, use the exact orbit quadratic form

$$
\mathcal E_{\rm orb}(w;y_N)
=h^2\sum_{a,b}(\Lambda_{y_N}^{-1})_{ab}
\operatorname{Re}\langle G_aw,G_bw\rangle.
\tag{23}
$$

The full inertia bounds in (6)–(8), together with (19), give

$$
\frac{N^2c_N^P}{d\lambda_N^2a_*}
\le\mathcal E_{\rm orb}(v_N;y_N)
\le\frac{N^2c_N^P}{d\lambda_N^2g}.
\tag{24}
$$

Consequently

$$
\boxed{
\frac{2187}{20000}
\le\liminf_N\mathcal E_{\rm orb}(v_N;y_N)
\le\limsup_N\mathcal E_{\rm orb}(v_N;y_N)
\le\frac{11217031}{8100000}.
}
\tag{25}
$$

The endpoints are approximately $0.10935$ and $1.384818642$. This sharpens the former upper bound $320/81$ and also proves that the required orbit kinetic cost does not vanish.

Since the orbit quadratic operator commutes with $C_G$, the exact projection identity remains

$$
\mathcal E_{\rm orb}(v_N;y_N)
=\frac{\mathcal E_{\rm orb}(\psi_N;y_N)
-\mathcal E_{\rm orb}(Q_N\psi_N;y_N)}{1-\delta_N}.
\tag{26}
$$

Its operator norm is bounded by $24N^2/(d\lambda_N^2g)$, using the full Fock Casimir maximum. Thus projection changes the orbit cost by $O(h)$. The selected-boundary improvement for the field does not by itself improve this separate kinetic debit to $o(h)$.

## Transverse localization is still paid

There is an explicit physical extension, and its spatial limitation can also be stated quantitatively. For large $N$, (8) gives $\lambda_{\min}(\Lambda_{y_N})\ge2/N$. The accepted [inertia-to-reach argument](core-well-inverse-inertia.md#global-orbit-reach), applied to the actual complete commutant, gives for $\mathcal O_N=SU(N)y_N$

$$
\operatorname{reach}(\mathcal O_N)
\ge\frac{\sqrt{2/N}}{16},\qquad
\kappa_N:=\sup_{\text{unit normal }\nu}\|S_\nu\|
\le\sqrt{2N}.
\tag{27}
$$

Choose $a=1/2000$ and $\eta_N=a/\sqrt N$. This tube lies within the fixed negative capped neighborhood after gauge saturation, because $\sqrt N\tau(z-\pi(z))\le\sqrt N|z-\pi(z)|<a<10^{-3}$. It also lies strictly within the reach, has shape product at most $\sqrt2a<1/16$, and stays inside radius two. Nearest-point projection $\pi$ gives the normalized smooth physical section $\widetilde v_N(z)=v_N(\pi(z))$, still in the same constant proper color window, with

$$
h^2\|\nabla\widetilde v_N(z)\|_{\rm HS}^2
\le\left(\frac{16}{15}\right)^2
\mathcal E_{\rm orb}(v_N;y_N).
\tag{28}
$$

For a gauge-invariant scalar amplitude $f$, the real cross derivative vanishes because $\|\widetilde v_N\|=1$. The kinetic form of $f\widetilde v_N$ therefore splits into the scalar amplitude energy and the section energy. The latter is controlled by (28); the former cannot be omitted.

The actual [normal-codimension Dirichlet and IMS theorem](core-joint-well-orbit-section.md#actual-tube-gap-and-source-observation) applies to this tube, including the constant color restriction. It proves

$$
\boxed{
L^D_{T_{\eta_N}(\mathcal O_N)}\ge\frac{12N}{a^2},\qquad
\left\|\mathbf1_{\{\operatorname{dist}(z,\mathcal O_N)\le\eta_N/2\}}\Psi\right\|^2
\le\frac{a^2}{12N}q_L[\Psi]
+\frac{\pi^2h^2}{12}\|\Psi\|^2.
}
\tag{29}
$$

Here $\Psi$ is any vector in the original nonnegative physical form domain, or its ordinary constant-color restriction. Intersecting the tube with another physical Dirichlet domain only strengthens its gap. For a source with form budget $e_N=o(h)$ and bounded norm, the observed mass is $o(h/N)+O(h^2)$. Thus confining a normalized physical trial vector to this one tube cannot turn (22) into a low-energy contribution.

The tube estimate does not cover the whole fixed capped neighborhood or the remaining core. Those contain transverse changes of the tuple, not merely its gauge orbit. Controlling that geometry together with its fermion variation and amplitude multiplicity remains necessary for a physical heat conclusion. The new result is the proper-color survival with an $o(h)$ original balance error, its native finite-Fock exponential consequence, and the complete nonvanishing orbit cost; it does not settle the finite-mass positive point-spectrum problem.

## Provenance and check

The own-unit entry was reread in full for batch 98. Accepted inputs are the batch-97 irreducible construction, the sharp color Casimir range, uniform quasifree variance, actual field propagation, and the established orbit and tube form identities. The field-dependent mean sandwich, exact radial balance, selected-boundary loss estimate, native compressed finite-Fock contribution and sharper orbit interval are the new derivation. Two focused helpers supplied the color-channel and boundary-selection calculations. Exact rational arithmetic checked the mean and orbit constants; equation numbering, display delimiters and local links were checked. The Markdown style skill is applied. No new external source, other research unit, forum, AGENTS2.md, shared metadata or commit was used or changed.
