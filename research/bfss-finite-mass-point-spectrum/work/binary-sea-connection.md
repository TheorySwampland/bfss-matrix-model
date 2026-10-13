# Exact binary sea connection

## Result

The nonperturbative outer sea from [Actual binary coercivity](binary-interacting-band.md#nonlinear-scalar-sea-scaffold) has an exact, residual-gauge-equivariant Spin connection on the full small operator tube. Its normal velocity coupling, including the reconstructed missing momentum and its orbit-spin term, has an all-occupation, all-momentum form bound controlled by

$$
\lambda=\frac N{d^3},\qquad N=n+m,\qquad M=nm.
\tag{1}
$$

The relevant bound is a rectangular operator norm over the complete central slow Clifford module, not a Hilbert–Schmidt norm followed by a sum over the derivative direction. If $R_\rho$ denotes the part of the exact normal connection that increases outer fast fermion number, then

$$
\boxed{\quad
\sum_\rho\|R_\rho^*u\|^2
\le\frac{CN}{d^2}\langle u,\mathcal N_Fu\rangle.
\quad}
\tag{2}
$$

The index $\rho$ includes every direct coordinate derivative and every reconstructed orbit row. No bosonic occupation restriction or slow momentum restriction is used. If $D_\rho$ is the retained, cluster-diagonal covariant differential operator, the exact first-order normal velocity term is

$$
\mathcal V=\sum_\rho(R_\rho D_\rho+D_\rho R_\rho^*),
\qquad
\boxed{\quad
\pm\mathcal V
\le\epsilon F_{\rm out}^{\rm exc}
 +\frac{C\lambda}{\epsilon}q_D,
\qquad q_D=\frac12\sum_\rho\|D_\rho\,\cdot\,\|^2.
\quad}
\tag{3}
$$

Here $F_{\rm out}^{\rm exc}\ge cd\mathcal N_F$, and the inequality is a quadratic-form statement. The entire central slow Clifford matrix and the cluster-diagonal connection remain in $D_\rho$ and in the central fermionic Hamiltonian.

There is an equally useful vacuum-column statement. If $P$ is the outer fermion vacuum projection, $Q=1-P$, and $C_\rho=Q(R_\rho+R_\rho^*)P$, then the complete operator-valued Gram matrix satisfies

$$
\boxed{\quad
\left\|\sum_\rho C_\rho\eta_\rho\right\|^2
\le\frac{CN}{d^2}\sum_\rho\|\eta_\rho\|^2,
\qquad
\mathfrak C^*(F_{\rm out}^{\rm exc}|_Q)^{-1}\mathfrak C
\le C\lambda I,
\quad}
\tag{4}
$$

where $\mathfrak C(\eta_\rho)=\sum_\rho C_\rho\eta_\rho$. Each $\eta_\rho$ may be an arbitrary central-spin vector. This is stronger than a bound obtained by contracting the derivative label with a scalar vector.

The full connection square still has the extensive bound $CNM/d^2$. Equation (3) does not remove its Born term, the static covariant acceleration, or the central effective fermion matrix. An exact formula below isolates those terms. Thus the result controls the velocity part of the actual matrix-valued differential comparison required by the scalar sea scaffold, but does not yet prove a rank-one physical band gap or settle the positive point-spectrum question.

The unit's [ENTRY.md](../ENTRY.md) was reread in full. The derivation uses only this research unit, including the defining-representation color-Dirac bound in [Collective binary dressing](binary-collective-band.md#color-dirac-estimate). The connection-casimir subagent developed the completely contractive Clifford argument and the full-Fock row estimate. The new result has not undergone an independent proof audit.

## Cluster geometry

Use the ordered binary slice $z_e=0$ and the normalization of the preceding notes. Let $x=(b,z)$, and suppose

$$
\left(\sum_I\|b_I-b_I^{\rm axis}\|_{\rm op}^2\right)^{1/2}
\le a_0d,
\qquad
\zeta(z)^2=\sum_{r\ne e}\|z_r\|_{\rm op}^2\le\eta^2d^2,
\tag{5}
$$

with fixed sufficiently small absolute $a_0,\eta$. The relative center angle is included in the first bound. No child commutator is assumed to vanish. Work locally on a separation annulus if a single constant $d_0$ is required in form estimates.

On the complexification of the real spin/color space, set

$$
L(x)=i\sum_{I=1}^9\Gamma^I\otimes\operatorname{ad}_{\mathbb R}(b_I+z_I).
\tag{6}
$$

Its three spectral clusters are small fixed relative neighborhoods of $-d,0,d$. Write their projections as $P_-,P_0,P_+$. The real outer space $F$ has dimension $32M$, and its quantization has $16M$ complex excitation modes. The real central space $S$ carries all central slow Clifford generators. Complex conjugation exchanges $P_-$ and $P_+$ and preserves $P_0$.

Choose Riesz contours with length $O(d)$ and distance at least $cd$ from the spectrum. At each point, a contour may be fixed while taking a derivative; the contour's ability to move with $d$ causes no additional derivative term. For an orthonormal slice coordinate $x_h$, put

$$
W_h=\partial_hL,
\qquad
\partial_hP_\sigma
=\frac1{2\pi i}\oint_{\gamma_\sigma}
 (\xi-L)^{-1}W_h(\xi-L)^{-1}\,d\xi.
\tag{7}
$$

The three-cluster Kato form is

$$
K_h=\sum_{\sigma\in\{-,0,+\}}(\partial_hP_\sigma)P_\sigma.
\tag{8}
$$

It is real skew, has zero block diagonal relative to these three projections, and satisfies

$$
[K_h,P_\sigma]=\partial_hP_\sigma.
\tag{9}
$$

The Kato form is generally curved. Consequently it must not be declared equal to $U^{-1}dU$ in every direction. An exact frame and its retained diagonal connection can nevertheless be constructed without selecting eigenvectors within a cluster.

Let $P_\sigma^{\rm ax}$ be the scalar-axis projections and set

$$
T=\sum_\sigma P_\sigma P_\sigma^{\rm ax},
\qquad
U=T(T^*T)^{-1/2}.
\tag{10}
$$

For (5), $T$ is invertible and $U$ is a real orthogonal direct rotation with $UP_\sigma^{\rm ax}U^{-1}=P_\sigma$. It lies in a fixed operator-norm neighborhood of the identity. Its continuous Spin lift $\mathcal U$ is fixed by the identity at the scalar axis. The lift need not be close to the identity in its full Fock-space norm.

The off-diagonal part of $U^{-1}\partial_hU$ is exactly $U^{-1}K_hU$. Its remaining block-diagonal part must be retained. Equivalently, one may work intrinsically with the cluster-preserving connection $\partial_h-\operatorname{Spin}(K_h)$, whose curvature is allowed to be nonzero.

Every construction in (6)–(10) is equivariant under the residual binary gauge group. The scalar-axis projections commute with that group, so the polar frame and its identity-based Spin lift are equivariant as well. The formulas therefore preserve the physical equivariant form core; they do not select a central Clifford state or average over central fermions.

## One-body square

The full adjoint Casimir, with the trace-orthonormal color convention used here, gives

$$
\sum_h W_h^*W_h\le CN I.
\tag{11}
$$

Restriction to the slice coordinate directions can only decrease the positive sum. The constant absorbs the fixed spatial and spin multiplicities. Minkowski's inequality for the $\ell^2(h)$ row, applied directly to (7), gives

$$
\sum_h(\partial_hP_\sigma)^*(\partial_hP_\sigma)
\le\frac{CN}{d^2}I,
\qquad
\boxed{\quad\sum_hK_h^*K_h\le\frac{CN}{d^2}I.\quad}
\tag{12}
$$

There is also a directional Hilbert–Schmidt bound

$$
\|K(v)\|_{\rm HS}^2\le\frac{CN}{d^2}|v|^2.
\tag{13}
$$

It follows from $\operatorname{Tr}W(v)^2\le CN|v|^2$ and the same contours. Neither (12) nor (13), by itself, gives the complete Clifford-valued row bound in (4). The next step is needed to prevent an extra dimension factor when different derivative directions carry different central-spin vectors.

## Clifford coefficient

For a tuple of one-body matrices $V_h$, define the rectangular operator matrix

$$
\mathcal Q(V)_{\alpha h}
=\sum_\beta(V_h)_{\alpha\beta}\theta_\beta.
\tag{14}
$$

The derivative label $h$ is the input column. The one-body label $\alpha$ is the output row. This order matters: the desired estimate is an operator norm on a coordinate tuple of arbitrary Clifford-valued vectors.

For $V_h=W_h$, the antisymmetry of the structure constants identifies each fixed spin/spatial block of (14), up to a fixed sign or phase, with

$$
\mathscr D_{\rm ad}=\sum_a\operatorname{ad}(t_a)\otimes\theta_a.
\tag{15}
$$

The adjoint representation embeds in $\operatorname{End}(\mathbb C^N)$. On that space, (15) is the difference of a defining and a conjugate-defining color-Dirac operator. The bound already derived for both representations is $\|\mathscr D_{\rm def}\|^2\le2N$. Thus

$$
\|\mathscr D_{\rm ad}\|\le2\sqrt{2N},
\qquad
\boxed{\quad\|\mathcal Q(W)\|\le C\sqrt N.\quad}
\tag{16}
$$

There are only a fixed number of spin/spatial blocks. Restricting the derivative input to the actual slice is an orthogonal column restriction and costs nothing.

The resolvents in (7) do not destroy (16). To see this without summing absolute values of their matrix entries, let $B$ be a real contraction. The isometry

$$
v\longmapsto Bv\oplus(I-B^*B)^{1/2}v
\tag{17}
$$

induces a homomorphism of Clifford algebras. Compose it with the trace-preserving conditional expectation onto the first Clifford algebra. The resulting unital completely positive map obeys

$$
\Phi_B(\theta(v))=\theta(Bv).
\tag{18}
$$

Every rectangular matrix amplification of $\Phi_B$ is contractive. Applying it to (14), with the appropriate transpose of $B$, proves

$$
\|\mathcal Q(AWB)\|
\le C\sqrt N\,\|A\|\,\|B\|.
\tag{19}
$$

For complex $B$, split its real and imaginary parts; this costs only an absolute factor two. Noncontractive matrices are handled by scaling. Orthogonal changes of the instantaneous one-body frame are included in the same estimate.

Each term of (8) has the form of an integral of $AW_hB$, with

$$
\sum_\sigma\int_{\gamma_\sigma}\|A\|\,\|B\|\,|d\xi|
\le\frac C d.
\tag{20}
$$

Consequently

$$
\boxed{\quad
\|\mathcal Q(K)\|\le\frac{C\sqrt N}{d}.
\quad}
\tag{21}
$$

The same bound holds after left projection onto any outer polarization and right projection onto the central space or either outer polarization. This is a completely bounded coefficient argument; it is not a Frobenius estimate on a many-body Spin generator.

## Spin row

Use an instantaneous adapted Clifford frame and let $c_k$ annihilate the outer excitation vacuum. Quantization of $K_h$ has only the components changing $\mathcal N_F$ by $\pm1$ or $\pm2$. A central-central component is absent, and the outer-outer component has no number-preserving block.

After multiplying the skew Spin generator by the appropriate factor of $i$ to obtain the Hermitian momentum connection, write

$$
Z_h=R_h+R_h^*,
\qquad
R_h=\sum_kc_k^*\ell_{kh}.
\tag{22}
$$

Here $R_h$ is the sum of the increasing-number components. Each $\ell_{kh}$ is linear in central Clifford generators and outer creation operators; the two-creation coefficient is divided by two in this presentation. The coefficient matrix is obtained from (21) by the polarization projections just described, so

$$
\|\mathscr L\|\le\frac{C\sqrt N}{d},
\qquad \mathscr L=(\ell_{kh}).
\tag{23}
$$

For an arbitrary vector $u$ in the full Fock space,

$$
(R_h^*u)_h=\mathscr L^*(c_ku)_k.
\tag{24}
$$

Taking norms proves (2) for the direct connection rows. In particular the assertion is not confined to the outer vacuum, to a finite excitation band, or to vectors that factor between central and outer fermions.

For a tuple of vacuum inputs $\eta_h=P\eta_h$, each component of $\mathscr L(\eta_h)_h$ has at most one outer excitation. The final creation row in (22) has norm at most $\sqrt2$ on these sectors. Since $R_h^*P=0$, this proves

$$
\left\|\sum_hQZ_hP\eta_h\right\|
\le\frac{C\sqrt N}{d}
 \left(\sum_h\|\eta_h\|^2\right)^{1/2}.
\tag{25}
$$

The inverse fast-energy bound in (4) follows immediately, because the range in (25) has at least one outer excitation. This establishes the complete matrix Gram bound rather than only its contraction with a scalar momentum.

For comparison, the uncontracted connection square is extensive. In a real adapted frame, write

$$
\operatorname{Spin}(K_h)
=\sum_{a\in F}\theta_a m_{ah}
=-\sum_{a\in F}m_{ah}\theta_a,
\qquad
m_{ah}=\sum_\beta
 [P_FK_h(P_S+\tfrac12P_F)]_{a\beta}\theta_\beta.
\tag{26}
$$

The entries $m_{ah}$ are selfadjoint. The second equality uses the skew diagonal of $K_h$. The matrix $(m_{ah})$ has norm at most $C\sqrt N/d$ by (21). Since $\theta_a^2=1/2$ and $\dim_{\mathbb R}F=32M$,

$$
\boxed{\quad
\sum_hZ_h^*Z_h\le\frac{CNM}{d^2}I.
\quad}
\tag{27}
$$

This bound holds on the full Clifford module and needs no excitation weight. It cannot generally be replaced by $CN/d^2$ on the vacuum. For example, at the scalar axis the fast-coordinate sea generator is the exact linear diagonalization generator $-(L_{h,+}-L_{h,-})/d$. The contraction $\sum_hP L_{h,-}L_{h,+}P=64NM I$, already computed in [Vacuum correction](binary-vacuum-correction.md#complete-static-column), gives

$$
P\sum_{h\ {m fast}}Z_h^2P
=\frac{64NM}{d^2}P.
\tag{28}
$$

There is no contradiction between (25) and (28). Equation (25) bounds the operator norm of a row; (28) sums the norms of its individual columns.

## Reconstructed momentum

Before the Spin change of frame, the exact density-flattened physical kinetic form is

$$
q_K[u]
=\frac12\|p_bu\|^2+\frac12\|p_zu\|^2
 +\frac12\|Ap_zu+Bp_{b_\perp}u-\mathcal J_bu\|^2.
\tag{29}
$$

This is the kinetic identity of [Binary background band](binary-background-band.md#exact-annihilation-factorization). The principal coefficient $A$ depends on $b$, $B$ is linear in $z$, and $\mathcal J_b=K_e^{-1}G_{\rm off}^{\rm spin}$ is the orbit-spin term, with the consistent sign convention inside the square. On (5),

$$
\|A\|\le Ca_0,
\qquad
\|B\|\le C\zeta/d\le C\eta,
\qquad
\|K_e^{-1}\|\le C/d.
\tag{30}
$$

These are operator bounds from the canonical slow/fast coordinate cotangent spaces, not Hilbert–Schmidt bounds on coefficient arrays.

Put $u=\mathcal Uv$ and $\mathcal A_h=-i\mathcal U^{-1}\partial_h\mathcal U$. Then (29) becomes exactly

$$
q_K[\mathcal Uv]
=\frac12\|(p_b+\mathcal A_b)v\|^2
 +\frac12\|(p_z+\mathcal A_z)v\|^2
 +\frac12\|A(p_z+\mathcal A_z)v
            +B(p_{b_\perp}+\mathcal A_{b_\perp})v
            -\mathcal J_b'v\|^2,
\qquad
\mathcal J_b'=\mathcal U^{-1}\mathcal J_b\mathcal U.
\tag{31}
$$

Retain the one-body cluster-diagonal part of each $\mathcal A_h$ and of each row of $\mathcal J_b'$ in the differential operator $D_\rho$. Put all their off-diagonal parts in $Z_\rho=R_\rho+R_\rho^*$. The index $\rho$ now runs through direct and orbit rows. This gives the exact identity

$$
\boxed{\quad
q_K[\mathcal Uv]=\frac12\sum_\rho\|(D_\rho+Z_\rho)v\|^2.
\quad}
\tag{32}
$$

Each $D_\rho$ is formally symmetric on the equivariant compact core and preserves $\mathcal N_F$. For the orbit row, symmetry uses the same divergence-free coefficient identity as in (29). No diagonal central-spin term has been estimated by a scalar.

The orbit multipliers obey the same coefficient estimate as the connection. Indeed, before multiplication by $K_e^{-1}$ their one-body coefficients are adjoint color generators with the identity in spatial spin. Reshuffling the color index gives the color-Dirac matrix of (15), now with a fixed spin multiplicity. Conjugation by $U$ and projection onto the increasing-number components are allowed by (19). Finally $K_e^{-1}$ acts on the external orbit-row index with norm $C/d$. Thus their increasing coefficient matrix has norm $C\sqrt N/d$.

Combining it with the connection coefficient matrix and the bounded principal map $(I,A,B)$ proves (2), (4), and the raw bound

$$
\sum_\rho Z_\rho^2\le CNM/d^2
\tag{33}
$$

for the full physical collection of rows. This includes the cross term between the derivative connection and the spin Gauss generator inside the original reconstructed square.

## Differential estimate

The transformed fermionic operator splits exactly as

$$
\mathcal U^{-1}F\mathcal U
=E_{\rm sea}+F_{\rm out}^{\rm exc}+F_{\rm cent}^{\rm eff},
\qquad
F_{\rm out}^{\rm exc}\ge cd\mathcal N_F.
\tag{34}
$$

The central Clifford operator $F_{\rm cent}^{\rm eff}$ is retained as a matrix. Let $V_B$ denote the entire physical bosonic potential in the slice. Expanding (32) only algebraically, define

$$
\mathcal E
=\frac12\sum_\rho
 \bigl([D_\rho,R_\rho]-[D_\rho,R_\rho^*]\bigr),
\qquad
\mathcal V
=\sum_\rho(R_\rho D_\rho+D_\rho R_\rho^*).
\tag{35}
$$

The commutators in $\mathcal E$ are multiplication operators: $D_\rho$ has a scalar principal vector field and a matrix-valued zeroth-order term. In particular, $\mathcal E$ contains the actual covariant acceleration and derivatives of the reconstructed coefficients. It is not set to zero by freezing $b$ or $z$ before differentiating.

The exact differential identity is

$$
\boxed{
\mathcal U^{-1}H\mathcal U
=\frac12\sum_\rho D_\rho^2
 +F_{\rm out}^{\rm exc}
 +V_B+E_{\rm sea}+F_{\rm cent}^{\rm eff}
 +\frac12\sum_\rho Z_\rho^2+\mathcal E+\mathcal V.
}
\tag{36}
$$

For every vector in the full equivariant core, (2) implies

$$
\begin{aligned}
|\langle v,\mathcal Vv\rangle|
&=2\left|\operatorname{Re}\sum_\rho
       \langle R_\rho^*v,D_\rho v\rangle\right|\\
&\le\frac{C\sqrt N}{d}
       \|\mathcal N_F^{1/2}v\|
       \left(\sum_\rho\|D_\rho v\|^2\right)^{1/2}\\
&\le\epsilon\langle v,F_{\rm out}^{\rm exc}v\rangle
       +\frac{C\lambda}{\epsilon}q_D[v].
\end{aligned}
\tag{37}
$$

This proves (3). It also gives the exact physical lower bound with its residual matrix visible:

$$
\begin{aligned}
q_H[\mathcal Uv]\ge{}&
 \left(1-\frac{C\lambda}{\epsilon}\right)q_D[v]
 +(1-\epsilon)\langle v,F_{\rm out}^{\rm exc}v\rangle\\
&+\left\langle v,
 \left(V_B+E_{\rm sea}+F_{\rm cent}^{\rm eff}
       +\frac12\sum_\rho Z_\rho^2+\mathcal E\right)v\right\rangle.
\end{aligned}
\tag{38}
$$

On a separation annulus, use $\lambda_0=N/d_0^3$. The velocity form extends by closure to the joint $q_D+F_{\rm out}^{\rm exc}$ form domain. The identities hold first on compactly supported smooth equivariant sections inside the tube. They therefore apply with arbitrary fast bosonic oscillation, every allowed fermionic occupation, and arbitrarily large coordinate momenta. No assertion is made that multiplication by an independently chosen fast cutoff commutes with the kinetic form.

## Static limit

The exact remaining comparison is the matrix-valued static term

$$
V_B+E_{\rm sea}+F_{\rm cent}^{\rm eff}
+\frac12\sum_\rho Z_\rho^2+\mathcal E,
\tag{39}
$$

together with the retained covariant differential form $q_D$. The scalar scaffold controls only its scalar potential contribution $V_{q,b}+V_4+E_{\rm sea}$ combined with the frozen principal fast kinetic form. In particular, its extensive negative energy $e_{\rm sc}$ cannot be canceled simply by invoking (37).

Equation (28) shows why discarding the connection square or bounding it by an extensive scalar loses the relevant information. Subtracting its scalar vacuum expectation does not make every remaining static column per-mode small either: the already computed Slater acceleration has a four-fast-fermion column of norm $\sqrt{56M(M+1)}/d^2$ in [Vacuum correction](binary-vacuum-correction.md#slater-acceleration). At balanced rank this is of order $M/d^2$. A scalar Born subtraction cannot remove that orthogonal column.

The new conclusion is therefore specific. Exact sea polarization, residual gauge covariance, the full central Clifford module, reconstructed orbit momentum, and arbitrary occupation are compatible with an $N/d^3$ velocity estimate. An extensive parameter is not forced by the derivative coupling itself. The unresolved step is a joint nonperturbative estimate of (39) with the scalar sea band and the retained physical covariant kinetic form, including its static normal column. No additional scalar perturbation order is used here to replace that task.
