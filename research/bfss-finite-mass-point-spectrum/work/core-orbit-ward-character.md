# Full-displacement Ward bound and thermal character

Batch-95 update: the [thermal inertia correlation](core-thermal-inertia-correlation.md) evaluates the double map $\mathfrak L(\Lambda_y)$ and uses weighted Jensen to lower-bound $\mathfrak L(M_y)$. It yields a direct original-time joint displacement bound with no clipping debit, together with a sharp free-energy/mixedness coupling and full-spectrum curvature deficit. The complete interacting phase and source capacity remain distinct.

## Result and scope

The actual bosonic displacement and the Gaussian thermal character admit a joint Haar comparison using the largest eigenvalue of a positive commutator operator. This requires no lower inertia gap, no replacement of the tuple by a scalar color displacement, and no change of the physical Yukawa time. The estimate has no additional exponential normalization constant.

Two complementary statements are retained. Positive invariant moments allow the mixedness matrix to be enlarged inside an arbitrary positive displacement background, preserving the full displacement integral. A direct differential identity then bounds the combined positive matrix itself, including the orientation of the thermal mixedness in its commutator operator. The latter is stronger than first replacing that matrix by its operator norm.

These are finite-rank upper comparisons for the existing physical heat interface. They do not establish a negative complete spatial exponent, a strict summed source capacity below $256$, or the positive point-spectrum conclusion. New batch-94 conclusions await independent review.

## Metric and positive commutator map

Let $V$ be the real space of traceless Hermitian $N\times N$ matrices, with inner product $\langle X,Y\rangle=\operatorname{Tr}(XY)$, and put $d=N^2-1$. Equip $SU(N)$ with the bi-invariant metric for which $it_a$ is orthonormal whenever $t_a$ is a trace-orthonormal basis of $V$. Write $R_g=\operatorname{Ad}_g$ and use the nonpositive Laplacian $\Delta=\sum_a\partial_{it_a}^2$.

For a positive real symmetric operator $B$ on $V$, choose any decomposition $B=\sum_\alpha|v_\alpha\rangle\langle v_\alpha|$ and define

$$
\begin{gathered}
F_B(g)=\operatorname{Tr}(BR_g)
=\sum_\alpha\operatorname{Tr}(v_\alpha gv_\alpha g^\dagger),
\qquad H_B(g)=\operatorname{Tr}B-F_B(g),\\
\mathcal L(B)=\sum_\alpha\mathcal D_{v_\alpha}^*\mathcal D_{v_\alpha},
\qquad \mathcal D_vX=i[v,X],
\qquad L_B=\|\mathcal L(B)\|.
\end{gathered}
\tag{1}
$$

The map $\mathcal L$ is linear and independent of the decomposition. For example, in the basis $t_a$ it is the contraction of the coefficient matrix $B_{ab}$ with the bilinear commutator form. It preserves the positive order because

$$
\langle X,\mathcal L(B)X\rangle
=\sum_\alpha\|[v_\alpha,X]\|_{\rm HS}^2\ge0.
\tag{2}
$$

The completeness identity $\sum_at_aXt_a=\operatorname{Tr}(X)I-X/N$ gives

$$
\sum_a[t_a,[t_a,X]]=2NX\quad(X\in V),\qquad
\mathcal L(I)=2NI,\qquad
\operatorname{Tr}_V\mathcal L(B)=2N\operatorname{Tr}_VB.
\tag{3}
$$

Thus this metric has adjoint Casimir $2N$, as in the preceding thermal notes. In particular $\mathcal L(B)\preceq2N\|B\|I$. A nonzero $B\succeq0$ has $L_B>0$.

## Differential identity

Each summand of $F_B$ is an adjoint matrix coefficient. Equation (3) therefore gives

$$
\Delta F_B=-2NF_B,\qquad
\Delta H_B=2N(\operatorname{Tr}B-H_B),\qquad
H_B=\frac12\sum_\alpha\|gv_\alpha g^\dagger-v_\alpha\|_{\rm HS}^2\ge0.
\tag{4}
$$

The needed gradient bound retains the actual matrix $B$. Set $\delta_\alpha=gv_\alpha g^\dagger-v_\alpha$. Differentiating along $e^{ist_a}g$ identifies the gradient of $F_B$, up to an irrelevant sign, with $\sum_\alpha i[v_\alpha,\delta_\alpha]$. Let $\mathcal T((X_\alpha)_\alpha)=\sum_\alpha\mathcal D_{v_\alpha}X_\alpha$. Since each $\mathcal D_v$ is skew-adjoint, $\mathcal T\mathcal T^*=\mathcal L(B)$. Consequently

$$
|\nabla H_B|^2
=\left\|\sum_\alpha i[v_\alpha,\delta_\alpha]\right\|_{\rm HS}^2
\le L_B\sum_\alpha\|\delta_\alpha\|_{\rm HS}^2
=2L_BH_B.
\tag{5}
$$

All operators and functions are finite-dimensional and smooth on the compact group. Define $Z_B(s)=\int e^{-sH_B(g)}\,dg$ for $s\ge0$. Integrating $\Delta e^{-sH_B}$ and using (4)--(5) yields

$$
\begin{aligned}
2N\bigl[(\operatorname{Tr}B)Z_B(s)+Z_B'(s)\bigr]
&=s\int|\nabla H_B|^2e^{-sH_B}\,dg\\
&\le-2sL_BZ_B'(s).
\end{aligned}
\tag{6}
$$

For $s=0$ the corresponding statement follows by continuity. Rearranging and integrating from zero to one proves

$$
\boxed{
\int e^{-H_B(g)}\,dg
\le
\exp\!\left[-\frac{N\operatorname{Tr}B}{L_B}
\log\!\left(1+\frac{L_B}{N}\right)\right].
}
\tag{7}
$$

For $B=0$, the right side is defined as one. Any established upper bound for $L_B$ may replace it: $x\mapsto\log(1+x)/x$ decreases for $x\ge0$. Equation (7) is an upper bound obtained from the gradient inequality; no gamma distribution for the actual Haar random variable is asserted.

## Full displacement

For the actual tuple $y=(y_1,\ldots,y_9)$ put

$$
\begin{gathered}
A_y=\sum_i|y_i\rangle\langle y_i|,\qquad
r^2=\operatorname{Tr}A_y=\sum_i\operatorname{Tr}y_i^2,\\
\Lambda_y=\mathcal L(A_y)=\sum_i\mathcal D_{y_i}^*\mathcal D_{y_i},
\qquad L_y=\|\Lambda_y\|,\\
D_y(g)=\|y-gyg^\dagger\|^2
=2\operatorname{Tr}A_y-2\operatorname{Tr}(A_yR_g).
\end{gathered}
\tag{8}
$$

The notation $A_y$ in this note denotes the positive color covariance of the spatial tuple, not the Yukawa one-body operator used in other notes. Its rank is at most nine. Applying (7) to $B=2qA_y$ gives the exact finite-rank comparison

$$
\boxed{
\int e^{-qD_y(g)}\,dg
\le
\left(1+\frac{2qL_y}{N}\right)^{-Nr^2/L_y},
\qquad q\ge0.
}
\tag{9}
$$

The value is one when $y=0$ or $q=0$. Equivalently, directly from (4)--(5), $\Delta D_y=2N(2r^2-D_y)$ and $|\nabla D_y|^2\le4L_yD_y$. No least positive eigenvalue of $\Lambda_y$ occurs.

For $Q_y=\sum_i y_i^2$, the elementary commutator estimate gives

$$
\langle X,\Lambda_yX\rangle
\le2\sum_i\bigl(\|y_iX\|_{\rm HS}^2+\|Xy_i\|_{\rm HS}^2\bigr)
\le4\|Q_y\|\|X\|_{\rm HS}^2.
\tag{10}
$$

Hence a matrix cap $Q_y\preceq M_0^2I/N$ implies

$$
\boxed{
\int e^{-qD_y(g)}\,dg
\le
\exp\!\left[-\frac{N^2r^2}{4M_0^2}
\log\!\left(1+\frac{8qM_0^2}{N^2}\right)\right].
}
\tag{11}
$$

For $q$ of order $N^2$, fixed $M_0$, and radius bounded below, this is an extensive saving. The cap is an additional hypothesis and is not inferred from a radius bound. At the actual two-component Pauli tuple, $L_y=4r^2/N$ by its established inertia spectrum, so (9) becomes $(1+8qr^2/N^2)^{-N^2/4}$. This last specialization does not use a least inertia gap; the Pauli commutant remains present.

## Direct joint thermal comparison

Let $\rho_K$ be the full even Gaussian thermal density, with the accepted covariance convention, and put

$$
S=I+K^2,\qquad M=\operatorname{Tr}_{\rm spin}S,\qquad
0\preceq M\preceq16I,\qquad
\chi_K(g)=\operatorname{Tr}(\rho_KU_g).
\tag{12}
$$

The established orientation-sensitive determinant bound implies $|\chi_K(g)|\le e^{-H_{M/8}(g)}$. If $p>0$ and $0\preceq C\preceq pM/8$, positivity of $I-(R_g+R_g^T)/2$ gives

$$
e^{-qD_y(g)}|\chi_K(g)|^p
\le e^{-H_{2qA_y+C}(g)}.
\tag{13}
$$

Define

$$
\mathcal G_p(q;y,K)=\int e^{-qD_y(g)}|\chi_K(g)|^p\,dg,
\qquad
L(q,C)=\|2q\Lambda_y+\mathcal L(C)\|.
\tag{14}
$$

Equation (7) proves the principal direct comparison:

$$
\boxed{
\mathcal G_p(q;y,K)
\le
\inf_{0\preceq C\preceq pM/8}
\exp\!\left[-\frac{N(2qr^2+\operatorname{Tr}C)}{L(q,C)}
\log\!\left(1+\frac{L(q,C)}N\right)\right].
}
\tag{15}
$$

The zero-matrix case uses the convention in (7). This variational statement concerns auxiliary comparison matrices, not a change to the physical density. Both $C=pM/8$ and its spectral clippings are admissible. The actual orientation of $C$ is retained through the positive commutator map $\mathcal L(C)$; no assumption that it commutes with $\Lambda_y$ is made. For a simpler bound one may use $L(q,C)\le2qL_y+2N\|C\|$.

## Positive moment comparison with full displacement

There is also an exact reduction preserving the entire displacement integral. For positive matrices $B\preceq E$ on the adjoint space, tensor-product monotonicity gives $B^{\otimes k}\preceq E^{\otimes k}$. With $\Pi_k=\int R_g^{\otimes k}\,dg\succeq0$, the invariant-moment argument therefore proves

$$
\int F_B(g)^k\,dg
=\operatorname{Tr}(B^{\otimes k}\Pi_k)
\le\operatorname{Tr}(E^{\otimes k}\Pi_k)
=\int F_E(g)^k\,dg.
\tag{16}
$$

The tensor inequality follows inductively by replacing one positive tensor factor at a time. All exponential series converge absolutely, so (16) can be summed even though the individual matrix coefficients can have either sign.

Set $C_\lambda=\min(pM/8,\lambda I)$ and define

$$
\begin{gathered}
\mathcal D_{p,M}(\lambda)
=\operatorname{Tr}(\lambda I-pM/8)_+,
\qquad
\mathcal J_y(q,\lambda)
=\int e^{-qD_y(g)-\lambda(N^2-|\operatorname{Tr}g|^2)}\,dg.
\end{gathered}
\tag{17}
$$

Apply (16) to $2qA_y+C_\lambda\preceq2qA_y+\lambda I$, keeping the constant normalization outside the integral. Since $\operatorname{Tr}R_g=|\operatorname{Tr}g|^2-1$, this gives

$$
\boxed{
\mathcal G_p(q;y,K)
\le
\inf_{0\le\lambda\le2p}
e^{\mathcal D_{p,M}(\lambda)}\mathcal J_y(q,\lambda).
}
\tag{18}
$$

Thus the thermal comparison can be combined with any valid upper estimate of the full displaced integral $\mathcal J_y$. There is no division by the large eigenvalues of $qA_y$, no separate multiplication of two averaged penalties, and no Hölder step. Values $\lambda>2p$ cannot improve this comparison: then $C_\lambda=pM/8$ is fixed and the remaining unnormalized positive moment generator increases with $\lambda$.

For an explicit complementary bound, apply (7) to $2qA_y+\lambda I$. Its commutator operator is $2q\Lambda_y+2N\lambda I$, so

$$
\boxed{
\mathcal J_y(q,\lambda)
\le
\exp\!\left[-\frac{2qr^2+\lambda d}{2(\lambda+qL_y/N)}
\log\!\left(1+2\lambda+\frac{2qL_y}{N}\right)\right].
}
\tag{19}
$$

The value at $q=\lambda=0$ is one. On the matrix cap in (11), $L_y$ may be replaced by $4M_0^2/N$. Equations (15) and (18)--(19) are separate valid options; the direct comparison (15) has no positive-part debit and need not scalarize $\mathcal L(C)$. A full-spectrum displaced integral estimate can instead be inserted into (18).

## Radius-only limitation

A fixed radius and rank at most nine of $A_y$ do not force an extensive bosonic displacement saving. Let $P$ be a rank-one fundamental projection and take a single nonzero matrix

$$
y=a(P-I/N),\qquad a^2=\frac{Nr^2}{N-1}.
\tag{20}
$$

Then $D_y(g)=2a^2(1-|g_{11}|^2)$. A Haar unitary column is a normalized complex Gaussian column, so $|g_{11}|^2$ has the beta distribution with parameters $(1,N-1)$. Its modulus distribution is the same for $SU(N)$. Writing $t=2qa^2$ gives the exact expression

$$
\begin{aligned}
\int e^{-qD_y(g)}\,dg
&=(N-1)\int_0^1u^{N-2}e^{-tu}\,du\\
&=\Gamma(N)t^{-(N-1)}
\left[1-e^{-t}\sum_{j=0}^{N-2}\frac{t^j}{j!}\right].
\end{aligned}
\tag{21}
$$

For $q=\kappa(N^2-1)$ with fixed $\kappa,r>0$, Stirling's formula gives $\log\int e^{-qD_y}=-N\log N+O_{\kappa,r}(N)$. The exponent divided by $N^2$ tends to zero. Here $L_y=a^2$ and $Nr^2/L_y=N-1$, so the scaling of (9) is consistent with the exact example. This is a limitation on a displacement-only radius claim, not on the thermal character contribution or the direct joint estimate.

## Exact Pauli thermal commutator

The direct comparison can be evaluated on the actual Pauli tuple without an extra matrix cap. Let $N=2m$, $m\ge1$, and use

$$
\begin{gathered}
y_1=\frac a{\sqrt N}\sigma_3\otimes I_m,
\qquad y_2=\frac b{\sqrt N}\sigma_1\otimes I_m,
\qquad x^2=a^2+b^2>0,\\
v=\tanh^2\!\left(2tx\frac{\sqrt d}{N}\right),
\qquad C=M_y/8,\\
c_0=2,\quad c_1=2(1-va^2/x^2),\quad
c_2=2(1-v),\quad c_3=2(1-vb^2/x^2).
\end{gathered}
\tag{22}
$$

The $c_\alpha$ are the four actual eigenvalues of $C$ on the Pauli color components, from [the exact mixedness specialization](core-thermal-invariant-moment.md#exact-pauli-specialization). The limit $v=1$ is also permitted by continuity. This notation keeps $q$ for the physical displacement coefficient.

Choose an orthonormal Hermitian basis $K_A$ of $\operatorname{Herm}_m$, including $K_0=I_m/\sqrt m$, and put $\sigma_0=I_2$. The complete orthonormal color basis is $t_{\alpha A}=\sigma_\alpha\otimes K_A/\sqrt2$, excluding the global identity $t_{00}$ on $V$. Completeness gives

$$
\sum_A K_A ZK_A=\operatorname{Tr}(Z)I_m,
\qquad \sum_AK_A^2=mI_m,
\qquad
\sum_A[t_{\alpha A},[t_{\alpha A},\sigma_\beta\otimes Z]]
=m\sigma_\beta\otimes Z
-\sigma_\alpha\sigma_\beta\sigma_\alpha\otimes\operatorname{Tr}(Z)I_m.
\tag{23}
$$

The omitted global identity contributes zero to every commutator. Equation (23) proves the complete action of $\mathcal L(C)$:

$$
\begin{array}{c|c}
\text{color subspace}&\text{eigenvalue of }\mathcal L(C)\\ \hline
\sigma_\beta\otimes\operatorname{Herm}_m^0,\quad\beta=0,1,2,3
&m\sum_{\alpha=0}^3c_\alpha=2N(2-v)\\
\mathbb R\sigma_\beta\otimes I_m,\quad\beta=1,2,3
&2m\displaystyle\sum_{\substack{\alpha=1\\\alpha\ne\beta}}^3c_\alpha .
\end{array}
\tag{24}
$$

Here $\operatorname{Herm}_m^0$ is the traceless spectator space. The actual inertia has eigenvalues $0,4a^2/N,4x^2/N,4b^2/N$ on Pauli components $\beta=0,1,2,3$, respectively. It therefore commutes with $\mathcal L(C)$ in this particular example. Define $\Gamma=q\Lambda_y+\tfrac12\mathcal L(C)$, the matrix entering the full-inertia determinant comparison. Its full spectrum on $V$ is

$$
\begin{array}{c|c|c}
\text{color subspace}&\text{eigenvalue of }\Gamma&\text{multiplicity}\\ \hline
\sigma_0\otimes\operatorname{Herm}_m^0
&N(2-v)&m^2-1\\
\sigma_1\otimes\operatorname{Herm}_m^0
&N(2-v)+4qa^2/N&m^2-1\\
\sigma_2\otimes\operatorname{Herm}_m^0
&N(2-v)+4qx^2/N&m^2-1\\
\sigma_3\otimes\operatorname{Herm}_m^0
&N(2-v)+4qb^2/N&m^2-1\\
\mathbb R\sigma_1\otimes I_m
&N[2-v(1+b^2/x^2)]+4qa^2/N&1\\
\mathbb R\sigma_2\otimes I_m
&N(2-v)+4qx^2/N&1\\
\mathbb R\sigma_3\otimes I_m
&N[2-v(1+a^2/x^2)]+4qb^2/N&1 .
\end{array}
\tag{25}
$$

The multiplicities sum to $4(m^2-1)+3=d$. For $m=1$ the four spectator rows have multiplicity zero. The full matrix-space determinant includes one additional zero eigenvalue from the global identity. Any further zero at a degenerate amplitude and limiting temperature is retained by the table.

The maximum occurs on the second Pauli component, so for $B=2qA_y+C$ the exact quantities in (15) are

$$
\boxed{
L(q,C)=2\|\Gamma\|
=\frac{8qx^2}{N}+2N(2-v),
\qquad
\operatorname{Tr}B=2qx^2+(2-v)N^2-2.
}
\tag{26}
$$

Consequently the actual Pauli thermal multiplier satisfies

$$
\boxed{
\mathcal G_1(q;y,K_y)
\le
\exp\!\left[-\frac{2qx^2+(2-v)N^2-2}
{8qx^2/N^2+2(2-v)}
\log\!\left(1+\frac{8qx^2}{N^2}+2(2-v)\right)\right].
}
\tag{27}
$$

This is a direct joint bound at the actual covariance. It is independent of the amplitude balance except through the radius and thermal parameter, while the full determinant spectrum (25) retains that balance. Neither formula asserts an optimal Haar integral or a neighborhood estimate around the Pauli orbit.

## Physical interface and provenance

In the accepted physical Mehler comparison, take exactly $q=q_{t,\ell}=\ell d/(4t\sinh\ell)$, with its continuous value at $\ell=0$, and the same thermal covariance $K_y$ at $\beta=t/h=td$. Equation (15), or (18) with a valid estimate of $\mathcal J_y$, can replace the joint factor in [the invariant-moment heat comparison](core-thermal-invariant-moment.md#joint-physical-heat-at-the-unchanged-time). The [full-inertia determinant comparison](core-full-inertia-determinant.md#the-actual-thermal-commutator-matrix) applies to the same $q\Lambda_y+\tfrac12\mathcal L(C)$ and retains every eigenvalue, at the cost of its displayed entropy constant. Taking the minimum of these independently valid upper estimates is legitimate. The scalar quartic phase, harmonic compensation, actual spatial domain and source masks are unchanged. Constant color compressions must first use the accepted form-restriction comparison; no compressed Yukawa exponential is declared Gaussian.

The unit entry, [invariant-moment note](core-thermal-invariant-moment.md), and [determinant refinement](core-thermal-determinant-refinement.md) were read in full for this continuation. The Gaussian character inequality and physical heat interface are accepted own-unit inputs. The metric normalization, gradient estimate, differential comparison, positive-background moment monotonicity and joint consequences are derived here. A focused helper independently found the two-level specialization and helped identify the general direct positive-matrix form; the proof above supplies the full normalization. No new external source was imported. The Markdown style skill is applied. No other research unit, forum, AGENTS2.md, repository metadata or commit is used or changed.
