# Positive threshold endpoint localization

Date: 2026-10-16. Batch: 050. Status: the actual pole-subtracted SU(3) resolvent in an established fixed finite high ordinary sector is uniformly bounded with one power of position at each end. This endpoint estimate gives a quantitative spatial uncertainty bound for its shrinking spectral windows at a positive threshold. It does not assert endpoint norm continuity, a growing-energy constant, or an unrestricted low-row theorem. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The physical inverse and exact pole subtraction are the ones in [positive threshold weighted resolvent](positive-threshold-weighted-resolvent.md). The complete exterior construction is retained, including the source dressing, high boundary inverse, internal pole coordinates, and complementary source. The [uniform free radial kernel](uniform-free-radial-derivative.md) and the [weighted exterior bootstrap](positive-threshold-weighted-bootstrap.md) supply the inputs below. No earlier numerical certificate is used or rerun.

## Result

Fix a finite ordinary SU(3) reducing sum with third rows greater than four and either conjugation sign. Let $H$ be the actual physical Hamiltonian in that space, let $\tau>0$ be an admitted child threshold, and put

$$
\rho=(1+|X|^2)^{1/2},\qquad
P_\tau=\mathbf1_{\{\tau\}}(H),\qquad Q_\tau=I-P_\tau,
\qquad \mathcal H_s=\{u:\rho^su\in L^2\}.
\tag{1}
$$

There are $d>0$ and $C<\infty$, depending on this fixed physical sector and matching neighborhood, such that on either physical side

$$
\boxed{
\sup_{|z-\tau|<d,\ \operatorname{Im}z\ne0}
\bigl\|\rho^{-1}Q_\tau(H-z)^{-1}Q_\tau\rho^{-1}\bigr\|
\le C.
}
\tag{2}
$$

One may shrink $d$ so that the only physical eigenvalue in this neighborhood is $\tau$, when present, as in the accepted physical pole-subtraction theorem. The estimate concerns the genuine eigenprojection and remains valid when it is zero.

For $0<a<d/2$, set

$$
E_a=Q_\tau\mathbf1_{[\tau-a,\tau+a]}(H).
\tag{3}
$$

If $\chi_L$ is any bounded multiplication operator with $\|\chi_L\|\le1$ and support in $\rho\le L$, then

$$
\boxed{
\|\chi_LE_a\|=\|E_a\chi_L^*\|
\le (2C)^{1/2}\sqrt a\,L.
}
\tag{4}
$$

In particular, with $a=cR^{-2}$ and $L=\delta R\ge1$,

$$
\boxed{
\|\chi_{\delta R}Q_\tau
\mathbf1_{[\tau-cR^{-2},\tau+cR^{-2}]}(H)\|
\le (2C)^{1/2}\sqrt c\,\delta.
}
\tag{5}
$$

The same bound holds after restricting the spectral window to the continuous subspace. It is uniform in the large outer scale $R$, once the fixed neighborhood condition is met. The spectral projection is not claimed to preserve the support of $\chi_L$.

## Endpoint free kernel

Use the Dirichlet radial operator on $r>R_0\ge1$,

$$
H_\nu=-\tfrac12\partial_r^2+
\frac{\nu^2-1/4}{2r^2},\qquad
\nu=\ell+\tfrac72,\qquad \ell\ge0.
\tag{6}
$$

Equation (22) of the uniform free radial calculation proves, for every real internal energy $b$ and every $z$ on a closed physical half-plane,

$$
|G_{\nu,b}(z;r,t)|\le2\min(r,t).
\tag{7}
$$

The constant is independent of $\nu$, $b$, $R_0$, and the distance to an opening. Thus the kernel of $r^{-1}G_{\nu,b}(z)r^{-1}$ is bounded in modulus by $2/\max(r,t)$.

The Hilbert--Schmidt integral diverges at this endpoint, but the operator remains bounded. Apply the weighted Schur test with the positive test weight $m(r)=r^{-1/2}$. Directly,

$$
\begin{aligned}
\int_{R_0}^\infty\frac{2m(t)}{\max(r,t)}\,dt
&=\frac2r\int_{R_0}^r t^{-1/2}\,dt
+2\int_r^\infty t^{-3/2}\,dt\\
&\le8m(r).
\end{aligned}
\tag{8}
$$

The transposed estimate is identical. Consequently

$$
\boxed{\|r^{-1}G_{\nu,b}(z)r^{-1}\|\le8.}
\tag{9}
$$

Equivalently, the majorant is twice the sum of the Hardy averaging operator and its adjoint. This proves an endpoint operator bound, rather than an invalid endpoint Hilbert--Schmidt estimate. Orthogonal direct sums retain the same norm, with no multiplicity or angular count factor. The free statement also permits a direct integral over a self-adjoint internal operator by its spectral theorem.

For the form topology, use the same fixed massive inverse $T=(K_0+c_0)^{-1}$ and weighted spaces $X_s,Y_s$ as in the exterior construction. The endpoint weight is an ordinary admissible weight for its massive elliptic estimate. For example, the coercive calculation (27)--(28) of the uniform free radial note applies with $q=1$ and $c_0=3/2$. Hence

$$
T:Y_1\longrightarrow L^2_1,\qquad
T:L^2_{-1}\longrightarrow X_{-1}
\tag{10}
$$

are bounded uniformly in the free angular channels. The exact spectral identity

$$
G_0(z)=T+(z+c_0)T^2+(z+c_0)^2T G_0(z)T
\tag{11}
$$

then upgrades (9) to $G_0(z):Y_1\to X_{-1}$. Its fixed-window constant is finite, and the displayed free form lift has at most quadratic energy growth. This free polynomial statement is not assigned to the later global matching inverse.

## Actual exterior endpoint

Keep the exact smoothly eliminated exterior equation

$$
F_z=K_0-z+V_z,
\qquad V_z:X_s\longrightarrow Y_{s+4}.
\tag{12}
$$

Choose an already established inverse weight $1<b<5/4$ and write

$$
C_b(z)=[I+G_0(z)V_z]^{-1}:X_{-b}\longrightarrow X_{-b}.
\tag{13}
$$

It is uniformly bounded on the fixed closed physical half-neighborhood. Let $J:X_{-1}\hookrightarrow X_{-b}$ be the continuous inclusion. For $f\in X_{-1}$, first solve $u=C_b(z)Jf$ in the old space. Since

$$
V_zu\in Y_{4-b}\hookrightarrow Y_1,
\qquad u=f-G_0(z)V_zu,
\tag{14}
$$

the endpoint free estimate puts $u$ in $X_{-1}$ and gives

$$
\|u\|_{X_{-1}}
\le\left[1+
\|G_0(z)\|_{Y_1\to X_{-1}}
\|V_z\|_{X_{-b}\to Y_1}
\|C_b(z)\|\,\|J\|\right]\|f\|_{X_{-1}}.
\tag{15}
$$

The free operators at the two weights agree on their common source space, by their identical physical kernel. Old uniqueness therefore gives a two-sided endpoint inverse with the explicit formula

$$
\boxed{
C_1(z)=I-G_{0,1}(z)V_zC_b(z)J,
\qquad F_z^{-1}=C_1(z)G_{0,1}(z):Y_1\to X_{-1}.
}
\tag{16}
$$

There is no new Neumann smallness assumption at weight one. The argument uses the existing inverse and the actual interaction's gain. In fact the original $5/2$ gain would suffice in (14) with $b<5/4$; retaining the established four-weight form makes every map in (15) immediate.

The smoothly eliminated high-energy factors, the collar-preserving normal-form map, and the actual gapped physical complementary inverse preserve the fixed endpoint weighted spaces by their already established weighted form estimates. Both dressed source legs and the independent complementary source are retained in their exact inverse formula. Thus the complete exterior inverse has the corresponding bound from physical $\mathcal H_1$ to $\mathcal H_{-1}$, with its compact local form and conormal versions. The finite child embedding preserves this weight: the finite admitted child window has the needed fixed child moments and the retained outer radius is comparable to the physical radius on the padded channel cone.

## Complete physical matching

Use precisely the actual finite matching chart of the accepted physical pole subtraction. Its regular reference inverse $B_0(z)$ contains the interior regular inverse, the complete exterior inverse, their boundary source maps, and the coercive high-boundary inverse. Compact collar regularity and (16) make

$$
B_0(z):\mathcal H_1\longrightarrow\mathcal H_{-1}
\tag{17}
$$

uniformly bounded. A fixed compact lift $L_0$ gives the actual Poisson map $\Psi_z=L_0-B_0(z)(H-z)L_0$, which has uniformly bounded columns in $\mathcal H_{-1}$. Its reflected adjoint is bounded on $\mathcal H_1$. Compact boundary operator continuity and the finite matching inverse on the complement of its kernel remain the ones already proved with stricter weights. Endpoint norm continuity is not needed for those finite data.

For clarity retain the exact notation of the physical pole formula. Let $K=\ker M(\tau)$, $U=\Psi_\tau|_K$, $G=U^*U>0$, and $Q_c$ be the finite coordinate projection onto $K^\perp$. Set

$$
Y_z=\Psi_z|_{K^\perp},\qquad
F(z)=Q_cM(z)|_{K^\perp},\qquad
\mathcal E(z)=B_0(z)+Y_zF(z)^{-1}Y_{\bar z}^*.
\tag{18}
$$

The true eigenvectors $U$ have every position moment below $5/2$, in particular $U:K\to\mathcal H_1$. Therefore $P_\tau=UG^{-1}U^*$ and $Q_\tau$ preserve both endpoint weighted spaces. All factors of $\mathcal E(z)$ are uniformly bounded between those spaces by (17), while $F(z)^{-1}$ is bounded on the fixed smaller neighborhood by the existing finite matching result.

With $\zeta=z-\tau$, the exact physical identity is

$$
\begin{aligned}
Q_\tau(H-z)^{-1}Q_\tau
={}&Q_\tau\mathcal E(z)Q_\tau\\
&-\zeta Q_\tau\mathcal E(z)U
[G+\zeta U^*\mathcal E(z)U]^{-1}
U^*\mathcal E(z)Q_\tau.
\end{aligned}
\tag{19}
$$

The finite bracket remains invertible near $\tau$, since $G>0$ and its perturbation is bounded. Equation (19) proves (2). It subtracts the entire physical atom before estimating the remaining family. An exterior Dirichlet inverse alone would not justify this step.

## Spectral uncertainty

At $z=\tau+ia$, scalar spectral calculus gives the positive operator inequality

$$
E_a\le2a\,\operatorname{Im}
\bigl[Q_\tau(H-\tau-ia)^{-1}Q_\tau\bigr],
\tag{20}
$$

because $a/[(\lambda-\tau)^2+a^2]\ge1/(2a)$ on the displayed interval. After sandwiching by $\chi_L,\chi_L^*$ and using (2),

$$
\begin{aligned}
\|\chi_LE_a\|^2
&=\|\chi_LE_a\chi_L^*\|\\
&\le2aC\|\chi_L\rho\|^2
\le2aCL^2.
\end{aligned}
\tag{21}
$$

This proves (4)--(5). By adjunction it also bounds the norm of the spectral window applied to a vector initially supported in the ball. In either direction all spatial and spectral localizers stay in their actual order. For example, if $v$ lies in the continuous spectral window and is normalized, then at most $2Cc\delta^2$ of its mass can lie in $\rho\le\delta R$.

The estimate tensors with an independent outer space. If $R$ is the outer annular parameter and $u$ belongs fiberwise to this exact child spectral window, then

$$
\|\chi(\rho/(\delta R))u\|
\le(2C)^{1/2}\sqrt c\,\delta\,\|u\|
\tag{22}
$$

for any multiplier $\chi$ supported in $[0,1]$ with norm at most one. This supplies a quantitative prohibition of deep inner concentration for the threshold-window branch. It does not replace the actual coarse-child equation by a refined product, or assign an outer-radius weight to an inner interaction source.

There is also an exact total-energy version with correlated child and outer energies. Let $T_y\ge0$ act on an independent outer space, set $K=H+T_y$, choose $0<d_0<d/4$, and fix a real $0\le\omega\le1$ supported in $(-1,1)$. For any total energy $E$, put

$$
\Omega_{E,\tau}=\omega((T_y-(E-\tau))/d_0),
\qquad \mathcal E_{E,a}=\mathbf1_{[E-a,E+a]}(K),
\qquad 0<a<d/4.
\tag{23}
$$

In the spectral representation of $T_y$, every nonzero fiber of $\Omega_{E,\tau}(K-E-ia)^{-1}\Omega_{E,\tau}$ has child parameter $E-t+ia$ within the neighborhood in (2). The exact child projection $Q_\tau$ commutes with the outer operator and with $K$. Thus

$$
\left\|\rho^{-1}Q_\tau\Omega_{E,\tau}
(K-E-ia)^{-1}\Omega_{E,\tau}Q_\tau\rho^{-1}\right\|
\le C.
\tag{24}
$$

Apply the same spectral positivity argument to $K$, keeping the two factors of $\Omega_{E,\tau}$. Since this cutoff commutes with $Q_\tau,\rho$ and $\mathcal E_{E,a}$, the product with its adjoint gives

$$
\boxed{
\|\chi_LQ_\tau\Omega_{E,\tau}\mathcal E_{E,a}\|
\le(2C)^{1/2}L\sqrt a.
}
\tag{25}
$$

The constant is uniform in $E$ and the outer multiplicity; the physical child matching neighborhood remains fixed. In particular

$$
\|\chi_{\delta R}Q_\tau\Omega_{E,\tau}
\mathbf1_{\{|K-E|\le cR^{-2}\}}\|
\le(2C)^{1/2}\sqrt c\,\delta
\tag{26}
$$

once $cR^{-2}<d/4$. This statement allows arbitrary correlations in the exact product spectral shell. The outer cutoff is a momentum or spectral cutoff, with no assigned position support; multiplying an outer annular cutoff on the left preserves the bound. It supplies the positive-child counterpart of the exact total-energy estimate in [deep zero-child localization](deep-zero-child-localization.md), within the fixed high ordinary child space of this note.

## Scope of the endpoint

The estimate (2) is boundedness at weight one. Uniform operator-norm continuity there generally fails already for the free threshold. The zero-energy radial expression is homogeneous of order two. Dilating test vectors to radius $a^{-1/2}$ keeps the norm of the difference between the weight-one kernels at $0$ and $ia$ at a fixed nonzero scale; the fixed inner boundary disappears in that limit. Thus the old $s>1$ norm-continuity statement must not be extended to $s=1$ merely from (9). No endpoint energy derivative is asserted.

The result also is not a global shifted Hardy inequality $\rho^{-2}\lesssim|H-\tau|$. Such an inequality would require an additional inverse absolute-energy estimate across lower open channels. The positive finite-window argument (20) avoids it entirely.

All physical matching constants are for the stated fixed finite high ordinary sector and fixed positive threshold. The free endpoint estimate is angular-uniform, but that does not make the full matching constants angular-uniform. No unrestricted low-row limiting absorption principle, all-rank endpoint theorem, or growing-energy rate is supplied. Extending (5) to the complete SU(3) child collection in the SU(4) deep nested problem still requires that additional actual physical inverse. Within its established sector, (5) is an unconditional positive-threshold counterpart of the zero-child concentration bound and retains the true threshold atom exactly.
