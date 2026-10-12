# Relative binary gate and nonlinear column

## Result

The exact ordered binary slice permits arbitrary off-block coordinates. Its gauge inverse and Jacobian depend only on the ordered slow matrix. Consequently a fixed total off-block radius is not a coordinate requirement. A residual-gauge-invariant gate in the matrix operator norm gives a rank-independent small principal charge remainder, and captures the scalar fast Gaussian at the balanced separation scale $N^{5/6}$. This improves the fixed gate obstruction identified in [Observation scales in the massive window](mass-window-observation.md#result).

There is nevertheless a separate obstruction to perturbatively replacing the actual channel by its bare Gaussian line. At a collinear scalar-block background, an exact component of the full normal charge column obeys

$$
\|\Pi_{\rm mix}\mathcal V_0\eta\|_f^2
=\frac{7Nnm}{d^2}\|\eta\|^2,
\qquad
\|E_v^{-1}(1-P)\mathcal V_0\eta\|_f^2
\ge\frac{7Nnm}{2d^3}\|\eta\|^2,
\quad n+m=N.
\tag{1}
$$

Here $d$ is the cross-block eigenvalue separation and $\Pi_{\rm mix}$ selects two bosons in distinct transverse spatial directions and the fast fermion vacuum. The normal column includes the exact line derivative, reconstructed gauge momentum, and density–spin term. They cannot cancel the displayed component. For balanced blocks, a small first inverse-fast correction therefore requires separation radius much larger than $N^{3/2}$, even though Gaussian gate capture begins at $N^{5/6}$.

The positive geometric result includes an exact vanishing of the binary scalar half-density potential. The proof below applies to arbitrary ordered block matrices, including internal degeneracy. It also gives a first full-Hamiltonian complement estimate on a narrow open slow tube: if the internal operator radius divided by $d$ is $a$, and the center angle to the slice axis is $\tau$, then $a+\tau^2\le c/(nm)$ and $d^3\ge CNnm$ imply a gap of size $cd$ above the scalar reference line. This estimate retains the full child Hamiltonian, arbitrary fast occupation, and arbitrary slow momentum. The column obstruction concerns a Gaussian perturbation scheme; it neither rules out a nonperturbative dressed band nor supplies a bound on actual positive eigenvalues.

This is a new twenty-fourth-batch derivation, pending independent review. The exact principal estimate and smooth gate were developed with the child-zero-projection subagent; the full-column separation and binary density identity were developed with the frame-free-connection subagent. The accepted starting point is the [exact binary slice](block-line-projection.md#exact-slice) and its [exact charge remainder](block-line-row.md#exact-coefficient).

## Binary normalization

Use the trace metric and real Hermitian bracket $[A,B]=-i(AB-BA)$. For blocks of size $n$ and $m$, write

$$
T_{n,m}=\operatorname{diag}\left(
\sqrt{\frac m{nN}}I_n,
-\sqrt{\frac n{mN}}I_m\right),
\quad \|T_{n,m}\|_{\rm HS}=1,
\quad \kappa=\sqrt{\frac N{nm}}.
\tag{2}
$$

The exact ordered slice is

$$
X_r=b_r+z_r,
\quad b_r=c_rT_{n,m}+u_r\in\mathfrak k_0,
\quad
z_r=\begin{pmatrix}0&Z_r\\ Z_r^\dagger&0\end{pmatrix}\in\mathfrak n,
\quad z_e=0,
\tag{3}
$$

where $u_r$ is traceless inside each child, $\mathfrak k_0=\mathfrak s(\mathfrak u(n)\oplus\mathfrak u(m))$, and $\dim_{\mathbb R}\mathfrak n=2nm$. Let

$$
K_r=\operatorname{ad}(b_r)|_{\mathfrak n},
\qquad g=\operatorname{dist}(\sigma(b_e^{(n)}),\sigma(b_e^{(m)}))>0.
\tag{4}
$$

Ordering fixes the sign of every cross-block difference. The gauge inverse $K_e^{-1}$ has norm $g^{-1}$, and the exact Jacobian is $j=|\det_{\mathfrak n}K_e|$. Both depend only on $b_e$. No bound on $z$ is required to define this slice.

On the collinear scalar axis, $b_e=\rho T_{n,m}$ and $b_r=0$ for $r\ne e$. Then

$$
d=\kappa\rho=g,
\quad D_f=16nm,
\quad
\xi_d(z)=\left(\frac d\pi\right)^{D_f/4}
e^{-d|z|^2/2},
\quad
\mathbb E_d|z|^2=\frac{8nm}{d}.
\tag{5}
$$

The probability measure is $|\xi_d|^2dz$. Each real orthonormal coordinate has variance $(2d)^{-1}$, and each complex entry of each $Z_r$ has $\mathbb E|Z_{r,ab}|^2=(2d)^{-1}$. The fast vacuum is $\chi_d=\xi_d\omega_f$, where $\omega_f$ is the scalar-axis fermion vacuum. In this normalization

$$
E_v\chi_d=0,
\qquad E_v^2=d(\mathcal N_B+\mathcal N_F),
\qquad P=|\chi_d\rangle\langle\chi_d|.
\tag{6}
$$

The inverse $E_v^{-1}$ below acts on $(1-P)$.

## Exact density

Let $A=b_e^{(n)}$ and $B=b_e^{(m)}$. On an ordered domain define

$$
D(A,B)=\det(A\otimes I_m-I_n\otimes B^{\mathsf T})
=\prod_{a=1}^n\prod_{b=1}^m(x_a-y_b)>0,
\qquad j=D^2.
\tag{7}
$$

The sign of $D$ can be reversed once if the chosen ordering is opposite. The real off-block determinant in $j$ has two copies of every positive difference.

The polynomial $D$ is harmonic for the trace-metric Laplacian on the pair of Hermitian blocks. To see this, let $V_n(x)$ and $V_m(y)$ be the Vandermonde polynomials. The radial Hermitian Laplacian on a separately symmetric polynomial $f(x,y)$ is

$$
\Delta_{A,B}f
=\frac1{V_nV_m}\Delta_{x,y}(V_nV_mf).
\tag{8}
$$

The usual zeroth-order term in this identity vanishes because each Vandermonde is harmonic: its Laplacian is alternating of degree two below the minimum possible degree of a nonzero alternating polynomial. Up to a fixed sign, $V_nV_mD=V_N(x,y)$, which is harmonic by the same argument. Thus

$$
\boxed{\ \Delta_{A,B}D=0.\ }
\tag{9}
$$

The derivation on distinct eigenvalues extends to repeated internal eigenvalues because $D$ is a polynomial in the matrix entries. It is invariant under simultaneous scalar translation of the two blocks, so removing the overall trace direction leaves (9) unchanged.

Flattening the density by $D=j^{1/2}$ consequently introduces no scalar kinetic potential. On a compactly supported equivariant slice core the exact kinetic form is

$$
\boxed{
q_K[u]=\frac12\|p_bu\|^2+\frac12\|p_zu\|^2
+\frac12\|\mathcal L_b p_zu+\mathcal L_zp_{b_\perp}u-\mathcal J_bu\|^2
\ge\frac12\|p_bu\|^2+\frac12\|p_zu\|^2.
}
\tag{10}
$$

Here $\mathcal L_b p_z=-K_e^{-1}\sum_{r\ne e}K_rp_{z_r}$, $\mathcal L_zp_{b_\perp}$ is the slow contribution to the reconstructed off-block $e$ momentum, and $\mathcal J_b$ is the fermionic gauge-generator contribution. Signs inside the last square follow the fixed gauge-generator convention and do not affect its positivity. There is no $z p_z$ contribution: $[\mathfrak n,\mathfrak n]\subset\mathfrak k_0$. The remaining density derivatives in the direct $b_e$ kinetic energy combine into $\Delta D/(2D)=0$; the last square differentiates only $z$ and $b_\perp$, so it does not differentiate $D$.

Equation (10) is an actual binary-coordinate statement. It does not discard the slow quartic potential or its Yukawa operator and hence is not, by itself, a full Hamiltonian complement estimate.

## Principal estimate

The exact selected charge has the form

$$
D_v=E_v+D_v^s+\mathcal B_2+R_{\rm der}+\mathcal C_3,
\qquad
\mathcal B_2=-\sum_{i<j}\theta_s(\gamma^{ij}v)\cdot[z_i,z_j],
\tag{11}
$$

where $\mathcal C_3$ is the exact density–spin multiplier from [Ordered line remainder row](block-line-row.md#exact-coefficient). Put

$$
\zeta(z)^2=\sum_{r\ne e}\|Z_r\|_{\rm op}^2,
\qquad \lambda_A=\theta_f^A(\gamma^ev),
\qquad \{\lambda_A,\lambda_B\}=\delta_{AB}.
\tag{12}
$$

Apart from an irrelevant common sign, the exact derivative remainder is $R_{\rm der}=\sum_A\lambda_A(L_zp_{b_\perp})_A$, where

$$
L_zp=K_e^{-1}\sum_{r\ne e}[z_r,p_r].
\tag{13}
$$

For block-diagonal $p_r$, direct matrix multiplication and Cauchy–Schwarz give

$$
\|[z_r,p_r]\|_{\rm HS}\le2\|Z_r\|_{\rm op}\|p_r\|_{\rm HS},
\qquad
\|L_z\|\le\frac{2\zeta}{g}.
\tag{14}
$$

All coefficients depend only on $b_e$ and $z$, while the derivatives in (13) act in $b_\perp$. They therefore commute with every such derivative, and the scalar differential components of $L_zp$ commute with each other. The Clifford relation yields the exact form identity and its consequence

$$
R_{\rm der}^2=\frac12\sum_A(L_zp_{b_\perp})_A^2,
\qquad
\boxed{\ \|R_{\rm der}u\|^2
\le2\int\frac{\zeta(z)^2}{g(b)^2}|\nabla_{b_\perp}u|^2\,db\,dz.\ }
\tag{15}
$$

Thus $\zeta\le ag$ gives a small coefficient $\sqrt2a$ with no rank factor. This is an integrated estimate for arbitrary slice vectors, not only Gaussian vectors. The previous bound through $N|z|^2/g^2$ loses this matrix structure before the commutators are collected.

## Smooth physical gate

Work on an ordered collar with $c_e>0$, $|c|\le C_0c_e$, and

$$
d_e=\kappa c_e,
\qquad
\left(\sum_r\|u_r\|_{\rm op}^2\right)^{1/2}\le a_0d_e,
\qquad 0<a_0<c,
\tag{16}
$$

where $c$ is an absolute small constant. Then $g\asymp d_e$ and $\|K_e^{-1}(K_r)_{r\ne e}\|\le C(C_0)$, independent of rank. Define

$$
F_p(z)=\left[\sum_{r\ne e}\operatorname{tr}(Z_r^\dagger Z_r)^p\right]^{1/(2p)},
\qquad p\in\mathbb N,
\quad p\ge\max\{1,\log(8\min(n,m))\}.
\tag{17}
$$

The Schatten norm comparison and the triangle inequality give

$$
\max_r\|Z_r\|_{\rm op}\le F_p
\le e^{1/2}\max_r\|Z_r\|_{\rm op},
\qquad \zeta\le\sqrt8F_p,
\qquad |\nabla_zF_p|\le C.
\tag{18}
$$

The last constant is rank independent because $F_p$ is a Schatten $2p$ norm on the direct sum of the eight rectangular matrices, and that norm is bounded by the Hilbert–Schmidt norm. Although $F_p$ need not be smooth at zero, a cutoff constant near zero is smooth there. Take $\vartheta\in C_c^\infty([0,2))$ with $0\le\vartheta\le1$ and $\vartheta=1$ on $[0,1]$, and set

$$
\Gamma_{a,p}(b,z)=\vartheta\left(\frac{\sqrt8F_p(z)}{ad_e}\right).
\tag{19}
$$

This is invariant under the residual $U(n)\times U(m)$ action. It consequently extends to a physical gauge-invariant scalar on the ordered chart. Its support satisfies $\zeta\le2ad_e\le Cag$, so (15) gives the desired actual principal bound on every vector localized with this gate.

The charge commutator also has an actual, rank-independent local estimate. The gate has no $b_\perp$ derivative. The reconstructed missing-momentum symbol therefore contains only $\mathcal L_b\nabla_z\Gamma$, whose norm is bounded on (16); the $\mathcal L_z$ term contributes zero. Its remaining derivatives obey

$$
|\nabla_z\Gamma|\le\frac C{ad_e},
\qquad
|\nabla_{b_e}\Gamma|\le\frac C{|c_e|}
\quad\text{on its transition set }\mathcal T_{a,p}.
\tag{20}
$$

Hence the physical Clifford symbol proves

$$
\boxed{
\|[D_v,\Gamma_{a,p}]u\|^2
\le C(C_0)\int_{\mathcal T_{a,p}}
\left(\frac1{a^2d_e^2}+\frac1{c_e^2}\right)|u|^2.
}
\tag{21}
$$

The density and fermionic gauge multiplier commute with this scalar gate. Equation (21) retains the actual state on the transition set. Bounding that state by a Gaussian is not part of this estimate. Closure from the compact slice core gives the charge-form version whenever its right side is finite.

## Gaussian capture

At the scalar axis, let $u\in\mathbb C^n$ and $w\in\mathbb C^m$ be unit vectors. Each $u^\dagger Z_rw$ is a complex Gaussian of variance $(2d)^{-1}$. A $1/4$ net on the two complex unit spheres has total cardinality at most $9^{2(n+m)}$, and the matrix norm is bounded by a fixed multiple of the maximum of these scalar matrix elements over the nets. A union bound over the eight spatial matrices gives

$$
\mathbb P_d\{\zeta>ad\}
\le8\exp(CN-ca^2d^3).
\tag{22}
$$

Changing the absolute constants covers $1-\Gamma_{a,p}$ and its transition set by (18). Thus capture at least $1-\eta$ follows from

$$
\boxed{
d^3\ge Ca^{-2}\bigl(N+\log(1/\eta)\bigr),
\quad\text{equivalently}\quad
\rho^3\ge Ca^{-2}\left(\frac{nm}{N}\right)^{3/2}
\bigl(N+\log(1/\eta)\bigr).
}
\tag{23}
$$

The scale $d^3\asymp N$ is also necessary up to constants for fixed positive capture and fixed $a$: already one matrix obeys $\|Z\|_{\rm op}^2\ge\|Z\|_{\rm HS}^2/\min(n,m)$, and its Hilbert–Schmidt square is concentrated around $nm/(2d)$. Since $\max(n,m)\asymp N$, this gives the same scale. For balanced blocks, (23) gives $\rho\asymp N^{5/6}$; for a $1+(N-1)$ split, it gives $\rho\asymp N^{1/3}$.

Combining (21) with (22) gives a genuine vacuum cutoff-source bound,

$$
\|[D_v,\Gamma_{a,p}]\chi_d\eta\|_f^2
\le C\left(a^{-2}d^{-2}+\rho^{-2}\right)
\exp(CN-ca^2d^3)\|\eta\|^2.
\tag{24}
$$

It controls the source produced by this gate on the vacuum. For an actual eigenstate, (21), with its actual transition mass, is the available conclusion.

For comparison, a total Hilbert–Schmidt gate $|z|\le ad$ requires $d^3\gtrsim nm$, by (5). The proposed special gate $|z|\le\delta_N\rho$ with $\delta_N=(8\sqrt N)^{-1}$ instead requires

$$
\rho^3\gtrsim\sqrt N\,(nm)^{3/2}.
\tag{25}
$$

Both give the balanced scale $N^{7/6}$. Their unbalanced scales differ: $|z|\le ad$ gives $N^{1/3}$ for $1+(N-1)$, whereas the special $\delta_N\rho$ gate gives $N^{2/3}$. The operator-norm construction removes the balanced $N^{7/6}$ restriction from Gaussian capture and principal control.

## Full normal column

Use the exact fast line $J(b)\eta=\chi(b)\eta$ near the scalar axis, with any smooth local phase, and define the full normal column

$$
\mathcal V\eta=(1-P)(D_vJ-JD_v^s)\eta.
\tag{26}
$$

This is a first-order slow differential operator. Its order-zero coefficient at the scalar axis is denoted $\mathcal V_0$. Equivalently one prescribes a slow jet with $p_b\eta=0$ at the point before taking that coefficient. The first-order term will also be killed by the projection below.

Let $\Pi_{\rm mix}$ project onto the fast fermion vacuum and the bosonic subspace containing exactly two oscillator quanta, one in each of two distinct spatial directions $i,j\ne e$. It includes every color and every slow fermion. Then

$$
\Pi_{\rm mix}P=0,
\qquad
\Pi_{\rm mix}E_v^2=2d\,\Pi_{\rm mix}.
\tag{27}
$$

The exact terms in (26) separate under this projection.

* The term $\mathcal B_2\chi_d\eta$ lies entirely in this sector. Every factor $z_i z_j$ with $i\ne j$ creates one boson in each direction; there is no cross-direction contraction.
* The multiplier $\mathcal C_3\chi_d\eta$ has bosonic degree zero, so its projection is zero, regardless of its fast fermion component.
* The term $C_\mu\chi_d p_\mu\eta$ has one boson. The term $C_\mu(\partial_\mu\chi)\eta$ has odd bosonic parity, because the fast Gaussian and all its parameter derivatives are even. Both are killed.
* A derivative of the section in a longitudinal internal direction changes the real Gaussian by degree zero and by two bosons in the same spatial direction. It has no mixed component. A transverse slow derivative has zero first derivative of the Gaussian precision at the scalar axis and only a degree-zero fermion derivative. The same holds for a transverse center derivative.

For the last assertion, vary a single slow matrix at the scalar point. Every such one-parameter family is commuting: the scalar $b_e$ commutes with all internal matrices, and the varied internal matrix can be diagonalized by a fixed block unitary. The exact fast line is therefore the product of cross-root commuting vacua. For longitudinal variations each root frequency changes without mixing spatial coordinates. For transverse variations the root separation vector changes orthogonally to $e$, so both its length and the exact slice Gaussian precision have zero first derivative at the axis. The fast fermion section may vary, but introduces no bosons. This argument includes arbitrary off-Cartan internal directions and does not require distinct internal eigenvalues.

Phase changes add only a multiple of $\chi_d$, also killed. The slow internal curvature itself vanishes at the scalar point. Consequently the exact full column satisfies

$$
\boxed{\ \Pi_{\rm mix}\mathcal V\eta
=\Pi_{\rm mix}\mathcal V_0\eta
=\mathcal B_2\chi_d\eta.\ }
\tag{28}
$$

This identity retains the derivatives of the actual fast line. It is stronger than identifying one term in a frozen polynomial potential. It is a fiber coefficient statement at the scalar locus and therefore obstructs a uniform small-column estimate on any neighborhood containing that locus; it does not impose scalar internal coordinates on a physical wave function.

## Exact size

For an orthonormal off-block color basis $(n_A)$, the restricted Casimir is

$$
\sum_{A,B\in\mathfrak n}\|[n_A,n_B]\|_{m HS}^2=2Nnm.
\tag{29}
$$

Indeed the full adjoint Casimir is $2N$. For a unit off-block color, the block-diagonal part contributes $N$: the two special-unitary fundamental Casimirs contribute $n-1/n$ and $m-1/m$, while the normalized relative center contributes $1/n+1/m$. The off-block part therefore also contributes $N$, and there are $2nm$ such colors. This argument includes a block of size one, whose special-unitary contribution is zero.

Independence of $z_i$ and $z_j$ for $i\ne j$ now gives

$$
\mathbb E_d\|[z_i,z_j]\|_{m HS}^2
=\frac1{4d^2}\sum_{A,B}\|[n_A,n_B]\|_{m HS}^2
=\frac{Nnm}{2d^2}.
\tag{30}
$$

For a fixed pair, $\|\gamma^{ij}v\|=1$. The slow Clifford relation implies
$\|\theta_s(\gamma^{ij}v)\cdot h\,\eta\|^2=\frac12\|h\|^2\|\eta\|^2$ for every real slow color vector $h$ and every slow spin vector $\eta$. Distinct unordered spatial pairs are orthogonal two-boson sectors. There are $\binom82=28$ pairs, so

$$
\boxed{\ \|\mathcal B_2\chi_d\eta\|_f^2
=28\cdot\frac12\cdot\frac{Nnm}{2d^2}\|\eta\|^2
=\frac{7Nnm}{d^2}\|\eta\|^2.\ }
\tag{31}
$$

This is uniform in the slow spin vector; no spin average is taken.

Although $E_v$ need not preserve $\Pi_{\rm mix}$, its square does. The spectral identity $\|E_v^{-1}w\|^2=\langle w,(E_v^2)^{-1}w\rangle$ and (27)--(31) prove

$$
\boxed{
\|E_v^{-1}(1-P)\mathcal V_0\eta\|_f^2
\ge\frac1{2d}\|\Pi_{\rm mix}\mathcal V_0\eta\|_f^2
=\frac{7Nnm}{2d^3}\|\eta\|^2.
}
\tag{32}
$$

Orthogonality in the positive operator $(E_v^2)^{-1}$ prevents cancellation by the other normal-column sectors after applying the fast inverse. The same lower bound applies to the full column evaluated on a prescribed slow jet, since its derivative part has zero $\Pi_{\rm mix}$ component.

## Radius consequence

The first perturbative correction $\chi_1=-E_v^{-1}(1-P)\mathcal V_0$ can be small relative to the bare vacuum only if

$$
d^3\gg Nnm,
\qquad\text{equivalently}\qquad
\boxed{\ \rho\gg (nm)^{5/6}N^{-1/6}.\ }
\tag{33}
$$

For balanced blocks this is $\rho\gg N^{3/2}$; for $1+(N-1)$ it is $\rho\gg N^{2/3}$. By comparison, the radial Gaussian-derivative scale and the operator-norm capture scale are both

$$
\rho\asymp\sqrt{nm}\,N^{-1/6}
\quad\Longleftrightarrow\quad d^3\asymp N.
\tag{34}
$$

At a balanced radius $\rho=C N^{5/6}$, the lower bound in (32) is of order $N^2/C^3$. Meanwhile the fast excitation energy is of order $d\asymp C N^{1/3}$, much larger than the target $N^{-1}$ window. The size of that fast gap does not offset the collective nonlinear column.

The obstruction also survives the smooth relative gate when its Gaussian rejection is exponentially small. On the scalar axis, the exact ungated column acting on a fixed slow jet is a Gaussian times a polynomial in $z$ of degree at most three, with coefficients polynomial in $N,d,d^{-1}$. The difference after inserting $\Gamma$ is exactly

$$
(D_v\Gamma J-\Gamma JD_v^s)-(D_vJ-JD_v^s)
=(\Gamma-1)(D_vJ-JD_v^s)+[D_v,\Gamma]J.
\tag{35}
$$

Gaussian moments, Cauchy–Schwarz and (22), together with (24), bound its fiber norm by

$$
C_a\mathcal P(N,d,d^{-1})
\exp(CN-ca^2d^3)^{1/4}
\bigl(|\eta|+|\nabla_b\eta|\bigr),
\tag{36}
$$

for a fixed polynomial $\mathcal P$. Normalizing the gated section changes it by the same type of error. At $d^3=C_aN$ with a sufficiently large fixed coefficient, and $d$ polynomial in $N$, this error is exponentially small compared with (31). The fast inverse has norm $d^{-1/2}$ on the complement, so (32) retains its leading size after the gate. Thus the negative conclusion is compatible with, and persists under, the positive principal and vacuum-source estimates.

The construction supplies an actual replacement for the fixed total-fast-radius gate at the level of the slice, principal charge, and vacuum cutoff source. At the natural radius it does not establish small actual transition mass in (21) or a full interacting complement bound. The next section proves those stronger form estimates on a narrower tube at the larger scale (33). Neither conclusion removes the common child-radius floor from the forest. To reach the natural radius through this route, a nonperturbative treatment of the collective $[z_i,z_j]$ column is required; changing the gate alone cannot make the Gaussian first correction small.

## Actual complement on a narrow tube

Write $M=nm$. For the scalar center tuple $c_iT_{n,m}$, let its cross-block separation vector be $\lambda=\kappa c=(d,v)$, with the $e$ component $d>0$, and put

$$
r_f=|\lambda|=d\sqrt{1+\tau^2},
\qquad \tau=|v|/d\le1,
\qquad \beta=1+\tau^2,
\qquad
\left(\sum_i\|u_i\|_{\rm op}^2\right)^{1/2}\le ad.
\tag{37}
$$

Here $r_f$ is a root separation, not the full physical radius. Let $\Omega$ be a bounded slow open region whose closure is contained in such an ordered tube, with positive lower $d$. Use Dirichlet slow boundary conditions and the complete fast fiber. The scalar reference oscillator is

$$
H_{0,f}(c)=H_B(c)+H_F(c),
\quad
H_B=K_f(c)+V_2(c,z)-E_0,
\quad
H_F=F_f(c)+E_0,
\quad E_0=8Mr_f.
\tag{38}
$$

Both $H_B$ and $H_F$ are nonnegative, and the ground line $P_0(c)$ satisfies $H_{0,f}\ge r_f(1-P_0)$. The fast kinetic form $K_f$ includes the scalar reconstructed momentum. In particular $K_f\le\beta K_z$, where $K_z=\frac12\|p_z\,\cdot\,\|^2$. This is the exact scalar fast Hamiltonian in the chosen slice. Away from scalar blocks, $P_0$ is used as a reference projection only; no common zero line of all fast charges is asserted.

There are absolute positive constants $c,C,c_0$ such that

$$
\boxed{
a+\tau^2\le\frac cM,
\qquad d^3\ge CNM
\quad\Longrightarrow\quad
q_H[u]\ge q_{H_s}[u]+c_0\int_\Omega d(b)\|u(b)\|_f^2\,db
}
\tag{39}
$$

whenever $P_0(c)u=0$ pointwise. Here $q_H$ is the actual full physical Hamiltonian form in the exact binary chart, and $H_s$ is the canonical sum of the two child Hamiltonians and free center kinetic energy, acting on the full slice-valued section. It is nonnegative by the average of the sixteen slow charge squares. Separate slow Gauss invariance is not assumed.

The proof keeps the nonlinear terms. Binary parity gives the exact potential decomposition into the slow quartic term, the quadratic fast term, the cross term between $[u_i,u_j]$ and $[z_i,z_j]$, and the positive quartic fast term $V_4(z)$. There is no cubic term in $z$. The operator-norm tube and the slice condition $z_e=0$ give

$$
V(b+z)\ge V_b+(1-Ca)V_2(c,z)+V_4(z),
\qquad V_2(c,z)\ge c d^2|z|^2.
\tag{40}
$$

For the quadratic comparison, the change in $[c_iT,z_j]+[z_i,c_jT]$ is bounded by $Ca d|z|$. The curvature cross term is bounded by $Ca^2d^2|z|^2$, using $\|[u_i,u_j]\|_{\rm op}\le2\|u_i\|_{\rm op}\|u_j\|_{\rm op}$. Thus (40) has no hidden Hilbert–Schmidt rank factor.

Split the Yukawa operator as $F=F_s(u)+F_f(c)+F_f(u)+F_{\rm mix}(z)$. The fast internal perturbation satisfies $\|F_f(u)\|\le CMa d$. Combining (10), (38), and (40), while retaining $H_s$ intact, therefore yields

$$
q_H\ge q_{H_s}
 +(1-C(a+\tau^2))H_B+H_F+V_4
 -CM(a+\tau^2)d+F_{\rm mix}.
\tag{41}
$$

The negative scalar term includes the oscillator zero-point loss. Dropping it would incorrectly remove the rank-dependent width restriction in (39).

The mixed Yukawa operator contains one fast and one slow fermion, because $\operatorname{ad}(z)$ exchanges the two color summands. Resolve the fast fermions into creation and annihilation operators for the scalar polarization. Cauchy–Schwarz between each fast annihilator and its linear slow Clifford coefficient gives, for $\epsilon>0$,

$$
\pm F_{\rm mix}(z)
\le\epsilon H_F+\frac{CN}{\epsilon r_f}|z|^2.
\tag{42}
$$

The coefficient follows from the restricted trace identity
$\operatorname{Tr}_{\mathfrak n}(\operatorname{ad}(z)\operatorname{ad}(z)^*)=N|z|^2$: the two off-diagonal blocks of $\operatorname{ad}(z)$ have equal squared Hilbert–Schmidt norm, and the full adjoint trace is $2N|z|^2$. The finite spin trace supplies only an absolute factor. In this estimate the slow Clifford coefficients are retained as operators; their squared norm is bounded by the sum of their scalar coefficient squares. Thus (42) applies to arbitrary slow–fast entangled fermionic vectors.

The scalar oscillator gives

$$
|z|^2\le\frac{2\beta}{r_f^2}H_B+\frac{16\beta M}{r_f}.
\tag{43}
$$

Substitution in (41) proves the unrestricted form lower bound

$$
\begin{aligned}
q_H\ge{}&q_{H_s}
 +\left(1-C(a+\tau^2)-\frac{C\beta N}{\epsilon r_f^3}\right)H_B
 +(1-\epsilon)H_F+V_4\\
&-C\left[M(a+\tau^2)d+\frac{\beta NM}{\epsilon r_f^2}\right].
\end{aligned}
\tag{44}
$$

Take $\epsilon=1/4$, then make the tube constant in (39) small and the separation constant large. The positive oscillator coefficient can be fixed above $1/2$, while the scalar loss is less than a fixed small multiple of $d$. The spectral gap $H_{0,f}\ge r_f$ on $P_0^\perp$ proves (39).

The argument holds on an equivariant compact slow core with Schwartz fast dependence and extends by form closure. On bounded $\Omega$, $P_0(c)$ is a smooth residual-gauge-equivariant Gaussian projection with bounded parameter derivatives and Gaussian moments. Applying it preserves the relevant form core closure: direct slow and fast gradients are controlled, and its Gaussian fast moments control the coefficient linear in $z$ in the reconstructed momentum. The orthogonality constraint therefore defines the usual closed complement form and a self-adjoint restriction with lower bound $c_0\inf_\Omega d$.

In mass-normalized center radius, (39) has the separation scale (33), because $\rho=\kappa^{-1}r_f\asymp d\sqrt{M/N}$. Its geometric limitation is substantial: the internal operator radius is at most $Cd/M$, and the center cone width is at most $C/\sqrt M$. For balanced blocks at $\rho\asymp N^{3/2}$, these widths are respectively of order $N^{-1}$ in operator norm and $N^{-1}$ in angle. The theorem therefore concerns a thin neighborhood of collapsed child blocks. It does not assert that an actual low-energy channel lies in that neighborhood. No global cover with controlled overlap and localization source at these widths has been constructed here.

## Actual fast tail and projected source

Keep the hypotheses of (39), and fix $0<\delta<\delta_0$. Use a smooth outer gate $\Theta_\delta$ which is zero on $\zeta\le\delta d$ and one on $\zeta\ge C\delta d$, with the invariant Schatten construction (17)--(19) supplying fixed comparison constants. Its transition is contained in an operator-norm shell at that scale. The exact symbol calculation (20)--(21) gives

$$
|\nabla_{\rm phys}\Theta_\delta|^2
\le\frac{C}{\delta^2d^2}\,1_{\mathcal T_\delta}.
\tag{45}
$$

Retain a fixed fraction of the quadratic potential in (44), instead of using the fast spectral gap. On the support of $\Theta_\delta$, $|z|^2\ge c\delta^2d^2$, so $V_2(c,z)\ge c\delta^2d^4$. The conversion from $H_B$ to its positive quadratic potential costs at most $CMd$. Consequently, after increasing the absolute separation constant,

$$
\boxed{
d^3\ge C\delta^{-2}NM
\quad\Longrightarrow\quad
q_H[w]\ge c\delta^2\int d^4|w|^2
\quad\text{if }\operatorname{supp}w\subset\{\zeta\ge c\delta d\}.
}
\tag{46}
$$

This bound has no complement condition and concerns actual vectors with arbitrary fast occupation.

Let $\psi$ satisfy $(H-E)\psi=f_\Omega$ weakly on the slow tube, and let $d_0=\inf_\Omega d>0$. The exact IMS identity, (45), and (46) give

$$
\left(c\delta^2d_0^4-E\right)\|\Theta_\delta\psi\|^2
\le\operatorname{Re}\langle f_\Omega,\Theta_\delta^2\psi\rangle
 +\frac{C}{\delta^2d_0^2}\|1_{\mathcal T_\delta}\psi\|^2.
\tag{47}
$$

The source pairing can be read in form duality. In an application, $f_\Omega$ includes the genuine slow localization source. It is not discarded. For the special homogeneous equation $f_\Omega=0$ and $E\le(c/2)\delta^2d_0^4$, this implies

$$
\|\Theta_\delta\psi\|^2
\le\frac{C}{\delta^4d_0^6}\|\psi\|^2.
\tag{48}
$$

There is also a useful first-order source bound for arbitrary actual vectors without knowing their transition mass. The scalar reference vacuum has covariance bounded by $C/d$ on this center cone. The same Gaussian net argument as in (22), and adjointness of the cutoff row and column, give the fiber operator estimate

$$
\boxed{
\|P_0(c)[D_v,\Gamma_{\delta,p}]\|_{f\to f}
\le\frac{C}{\delta d}
\exp(CN-c\delta^2d^3)^{1/2}.
}
\tag{49}
$$

Indeed the adjoint column acts on a scalar vacuum times an arbitrary slow spin vector, and the physical Clifford symbol has squared norm bounded by $C(\delta d)^{-2}1_{\mathcal T_\delta}$. Equation (49) therefore bounds the projected gate source for any actual state on the tube; it does not replace that state by a Gaussian. The projection here is the scalar reference $P_0(c)$ used in (39), rather than an assumed common zero projection of the noncommuting fast charges.

Equations (39), (47), and (49) are the first actual complement and source estimates supplied by this relative-gate construction. They improve the previous global fixed-floor scale in a sharply specified local regime. The narrow internal tube, narrow center cone, slow localization source, and possible nonperturbative behavior at $N^{5/6}$ remain separate issues before this local result can control a massive-window eigenstate.
