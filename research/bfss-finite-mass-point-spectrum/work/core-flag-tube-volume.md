# Block tube volume with the complete flag entropy

Batch-96 update: the [actual Dirichlet bridge](core-actual-heat-source-bridge.md) applies the complete volume bound to the original kinetic operator. An explicit union containing the capped repeated-Pauli neighborhoods has gap greater than $20$, exponentially small low-window occupation on a bounded domain, a separate global margin estimate, and a true heat comparison after domain restriction. This is additional physical input beyond the geometric estimates below.

## Result and scope

An arbitrary block profile has a rank-uniform covering estimate with its actual flag dimension. After paying that covering entropy, a neighborhood of the orbit-saturated block-diagonal locus retains eight transverse dimensions per broken color direction. The estimate is finite-rank, applies both to Euclidean volume and to an isotropic Gaussian, and includes the relative scalar centers of all blocks.

More precisely, put $q=N^2-\sum_j n_j^2$ for a nontrivial profile $(n_j)$, and measure the neighborhood width as $\delta=\eta\sqrt q/N$. Under the native matrix cap $\|\sum_i y_i^2\|_{\rm op}^{1/2}\le M/\sqrt N$ and the width condition $0<\eta\le M$, the volume fraction is at most

$$
\min\left\{1,\left[C_{\rm flag}\frac M R
\left(\frac\eta R\right)^8\right]^q\right\},
\qquad
C_{\rm flag}=64\pi\left(\frac98\right)^9e^{9/2},
\tag{1}
$$

relative either to the radius-$R$ Euclidean ball or to the Gaussian of mean squared radius $R^2$. There is no additional $N\log N$ covering cost. Summing over every block profile costs at most $2^{N-1}$. A scalar invariant localization to these neighborhoods has a direct IMS bound and does not require localization into the individual covering charts.

This is a geometric and physical-comparison interface, not a proof that every configuration or source enters a thin block neighborhood. A hierarchy supplying the width and a complementary inertia estimate is separate input. All fermion sectors remain in the heat statement below. These batch-94 derivations await independent review.

## The actual block locus

Let $\mathcal Y_N$ be the real space of nine traceless Hermitian matrices, equipped with the sum of their Hilbert--Schmidt squared norms. Set

$$
d=N^2-1,\qquad n=9d,\qquad
\tau(y)=\left\|\sum_{i=1}^9y_i^2\right\|_{\rm op}^{1/2}.
\tag{2}
$$

Fix positive integers $\boldsymbol n=(n_1,\ldots,n_s)$ summing to $N$, with $s\ge2$. A flag of this profile is a tuple of mutually orthogonal projections $P_j$ with ranks $n_j$ and sum $I_N$. Define

$$
\begin{gathered}
q=N^2-\sum_jn_j^2=2\sum_{j<l}n_jn_l,\qquad
\mathcal F_{\boldsymbol n}=U(N)/\prod_jU(n_j),\\
\mathsf E_Py=\left(\sum_jP_jy_iP_j\right)_{i=1}^9,\qquad
e_P(y)=\|y-\mathsf E_Py\|,\qquad
e_{\boldsymbol n}(y)=\min_{P\in\mathcal F_{\boldsymbol n}}e_P(y).
\end{gathered}
\tag{3}
$$

The fixed-flag block space $\operatorname{Ran}\mathsf E_P$ has real dimension $9(d-q)$; its orthogonal complement has dimension $9q$. The $s-1$ relative scalar block centers in each matrix are included. No separate traceless constraint is imposed on each block.

The quantity $e_{\boldsymbol n}$ is exactly the Euclidean distance to the orbit-saturated block-diagonal locus. The minimum exists because the flag space is compact. Consequently it is globally $1$-Lipschitz and gauge invariant. The sum over all nine matrices also makes it invariant under their orthogonal rotation.

For $M,\delta>0$, write

$$
\mathcal T_{\boldsymbol n}(M,\delta)
=\left\{y:\tau(y)\le M/\sqrt N,\quad
e_{\boldsymbol n}(y)\le\delta\right\}.
\tag{4}
$$

These sets depend on the original tuple, not on a selected least-inertia eigenvector.

## A finite flag cover

Equip the flag space with the extrinsic projection metric

$$
d_F(P,Q)^2=\sum_j\|P_j-Q_j\|_{\rm HS}^2.
\tag{5}
$$

For every $0<\varepsilon<2\sqrt{q/N}$ there is a finite $\varepsilon$-net satisfying

$$
\boxed{
\#\mathcal N_\varepsilon
\le\left(\frac{4\pi\sqrt{q/N}}{\varepsilon}\right)^q.
}
\tag{6}
$$

To prove (6), give $U(N)/\prod_jU(n_j)$ the normal homogeneous metric induced by the Hilbert--Schmidt metric on its Lie algebra. Its dimension is $q$. A horizontal anti-Hermitian matrix $A$ has zero diagonal blocks, and

$$
\sum_j\|[A,P_j]\|_{\rm HS}^2=2\|A\|_{\rm HS}^2.
\tag{7}
$$

Thus $d_F\le\sqrt2\,d_{\rm quot}$. The normal homogeneous quotient has nonnegative sectional curvature, hence nonnegative Ricci curvature. This follows from the bi-invariant curvature formula and the submersion curvature formula; see [Schwachhöfer, section 2](https://wwwold.mathematik.tu-dortmund.de/~lschwach/papers/Leeds/NonnegDisk.pdf).

Let $n_{\max}=\max_jn_j$ and $r=N-n_{\max}$. Given two flags, a unitary matching them can fix the intersection of their largest corresponding blocks. It therefore acts nontrivially on at most $2r$ dimensions. A principal anti-Hermitian logarithm has Hilbert--Schmidt norm at most $\pi\sqrt{2r}$. Since $\sum_jn_j^2\le Nn_{\max}$, the quotient diameter obeys

$$
D_{\rm quot}\le\pi\sqrt{2r}
\le D:=\pi\sqrt{2q/N}.
\tag{8}
$$

Bishop--Gromov comparison with zero Ricci lower bound now gives, for normalized invariant volume,

$$
\mu\{Q:d_{\rm quot}(P,Q)<u\}\ge(u/D)^q,
\qquad0<u\le D.
\tag{9}
$$

One can obtain exactly this form by applying the monotonicity of $\operatorname{Vol}B(u)/u^q$ at $u$ and $D$. The monotonicity follows from the trace Riccati inequality for radial Jacobi fields, with the radial Jacobian set to zero past the cut locus; see [Donaldson, page 11](https://www.ma.ic.ac.uk/~skdona/differentialgeometrynotes.pdf).

A maximal $d_F$-separated family with separation $\varepsilon$ is an $\varepsilon$-net. Its intrinsic balls of radius $\varepsilon/(2\sqrt2)$ are disjoint by (7). Equation (9) bounds its size by $(2\sqrt2D/\varepsilon)^q$, which is (6). In particular the volume comparison is used at the actual quotient diameter; replacing that diameter by a rank-independent multiple of $\sqrt N$ would lose the useful small-block normalization.

## The matrix cap controls motion of the flag

For two flags of the same profile, put $D_j=P_j-Q_j$. The identity

$$
\mathsf E_Py_i-\mathsf E_Qy_i
=\sum_jD_jy_iP_j+\sum_jQ_jy_iD_j
\tag{10}
$$

and orthogonality of the column projections in the first sum and row projections in the second give

$$
\begin{aligned}
\sum_i\left\|\sum_jD_jy_iP_j\right\|_{\rm HS}^2
&\le\sum_j\operatorname{Tr}\left(D_j^2\sum_i y_i^2\right),\\
\|\mathsf E_Py-\mathsf E_Qy\|
&\le2\tau(y)d_F(P,Q).
\end{aligned}
\tag{11}
$$

The same bound applies to $|e_P(y)-e_Q(y)|$. In particular, if $y$ lies in (4) and $Q$ is within $\varepsilon$ of a minimizing flag, then

$$
e_Q(y)\le\delta+\frac{2M\varepsilon}{\sqrt N}.
\tag{12}
$$

Choose a positive number $v$ and set

$$
\delta=\eta\frac{\sqrt q}{N},\qquad
\varepsilon=\frac{v\delta\sqrt N}{2M}.
\tag{13}
$$

Whenever $\varepsilon<2\sqrt{q/N}$, equations (6) and (12) cover the capped tube by at most

$$
\left(\frac{8\pi M}{v\eta}\right)^q
\quad\text{fixed-flag tubes of width }(1+v)\delta.
\tag{14}
$$

The exponent is the full flag dimension $q$, while each fixed tube has $9q$ normal directions. The cap is used only to transfer from the moving flag to a finite fixed cover. It is then permissible to discard the cap inside each covering tube when estimating its volume from above.

## Euclidean and Gaussian volume

For a fixed flag, orthogonal coordinates split into $9(d-q)$ block coordinates and $9q$ off-block coordinates. Hence, for $a>0$,

$$
\begin{aligned}
\frac{\operatorname{Vol}\{y\in B_n(R):e_P(y)\le a\}}
{\operatorname{Vol}B_n(R)}
&\le
\frac{\Gamma(9d/2+1)}
{\Gamma(9q/2+1)\Gamma(9(d-q)/2+1)}
\left(\frac aR\right)^{9q}\\
&\le\left(\sqrt{\frac{ed}{q}}\frac aR\right)^{9q}.
\end{aligned}
\tag{15}
$$

The first line bounds each block cross-section by the full block ball of radius $R$. For the second, $9q/2$ is an integer, the ratio of the two gamma functions involving $d$ is at most $(9d/2)^{9q/2}$, and $m!\ge(m/e)^m$.

Let $\nu_{N,R}$ be the centered isotropic Gaussian on $\mathcal Y_N$ with covariance

$$
\sigma^2I_n,\qquad \sigma^2=\frac{R^2}{9d}.
\tag{16}
$$

Then $\mathbb E_{\nu_{N,R}}|y|^2=R^2$, and $e_P(y)^2/\sigma^2$ has the chi-square distribution with $9q$ degrees of freedom. Its negative exponential moment yields

$$
\nu_{N,R}\{e_P\le a\}
\le\min\left\{1,
\left(\frac{\sqrt e\,a}{\sigma\sqrt{9q}}\right)^{9q}
\right\}
=\min\left\{1,
\left(\sqrt{\frac{ed}{q}}\frac aR\right)^{9q}
\right\}.
\tag{17}
$$

For a sharper fixed-tube estimate when $u=a^2/(9q\sigma^2)<1$, the right side can instead be bounded by $\exp[-(9q/2)(u-1-\log u)]$. The simpler common expression in (15)--(17) suffices for the flag count.

Combining those inequalities with (14), and using $\sqrt d/N\le1$, gives

$$
\begin{aligned}
\frac{\operatorname{Vol}(\mathcal T_{\boldsymbol n}(M,\eta\sqrt q/N)\cap B_n(R))}
{\operatorname{Vol}B_n(R)}
&\le
\min\left\{1,
\left[\frac{8\pi M}{v\eta}
\left(\frac{(1+v)\sqrt e\,\eta}{R}\right)^9\right]^q
\right\},\\
\nu_{N,R}\bigl(\mathcal T_{\boldsymbol n}(M,\eta\sqrt q/N)\bigr)
&\le
\min\left\{1,
\left[\frac{8\pi M}{v\eta}
\left(\frac{(1+v)\sqrt e\,\eta}{R}\right)^9\right]^q
\right\}.
\end{aligned}
\tag{18}
$$

Taking $v=1/8$ minimizes $(1+v)^9/v$. If $0<\eta\le M$, the covering condition in (13) is automatically satisfied. Equation (18) becomes exactly (1) for both measures. Its power $\eta^{8q}$ is the paid difference $9q-q$. No singular-value gap, minimum-inertia bound or separation between the diagonal blocks is required.

## Summing every profile

There are at most $2^{N-1}$ ordered compositions of $N$, hence at most that many profiles. Permuting blocks does not require an additional factor, since every flag for each ordered profile was already included. Define

$$
B=C_{\rm flag}\frac M R\left(\frac\eta R\right)^8.
\tag{19}
$$

If $B<1$ and $q_0>0$, the union over all profiles with $q\ge q_0$ obeys

$$
\boxed{
\nu_{N,R}\!\left(
\bigcup_{\boldsymbol n:\,q\ge q_0}
\mathcal T_{\boldsymbol n}(M,\eta\sqrt q/N)
\right)
\le\min\{1,\,2^{N-1}B^{q_0}\}.
}
\tag{20}
$$

The identical bound holds for normalized Euclidean volume in $B_n(R)$. In particular, $q_0=\theta N^2$ with fixed $\theta>0$ gives $\exp[\theta N^2\log B+O(N)]$. For a single small block, $q$ may be only of order $N$; the estimate then gives an order-$N$ saving and does not claim an extensive $N^2$ deficit.

For an independently supplied hierarchy with width

$$
\delta_{\boldsymbol n}^2
\le2M\sqrt{\epsilon}\,\frac q{N^2},
\tag{21}
$$

one may set $\eta=\sqrt{2M}\,\epsilon^{1/4}$. Provided $\epsilon\le M^2/4$, the condition $\eta\le M$ holds, and the complete per-direction factor is

$$
B=16C_{\rm flag}\frac{M^5}{R^9}\epsilon^2.
\tag{22}
$$

Thus the hierarchy width in (21), if proved independently for the original tuple, matches the transverse dimension with no residual rank loss. This note does not assert the hierarchy or any lower inertia estimate on its leaves.

## An invariant IMS localization

The geometric net is used only for counting volume. It need not be promoted to an operator partition with a large overlap multiplicity. For a fixed profile, use its invariant distance $e=e_{\boldsymbol n}$ and the Lipschitz angle

$$
\vartheta(y)=\frac\pi2
\min\left\{1,\max\left\{0,\frac{e(y)-\delta}{\delta}\right\}\right\},
\qquad
\chi_0=\cos\vartheta,\quad\chi_1=\sin\vartheta.
\tag{23}
$$

Then $\chi_0^2+\chi_1^2=1$, $\chi_0=1$ on $e\le\delta$, and $\chi_0=0$ on $e\ge2\delta$. Since $e$ is $1$-Lipschitz, the sum of the squared gradients is at most $\pi^2/(4\delta^2)$ almost everywhere. For the native kinetic coefficient $h=d^{-1}$, the exact IMS defect therefore has operator bound

$$
\boxed{
h^2\sum_{a=0}^1|\nabla\chi_a|^2
\le\frac{\pi^2}{4d^2\delta^2}
=\frac{\pi^2N^2}{4d^2\eta^2q}.
}
\tag{24}
$$

The cutoffs preserve the physical gauge space, all rotation sectors and both fermion parities. They commute with every constant fermion color projection. The original scalar and Yukawa potentials commute with them, so no additional interaction error enters the IMS identity.

For a family of profiles with $q\ge q_0$, the function $\min_{\boldsymbol n}Ne_{\boldsymbol n}/\sqrt q$ is $N/\sqrt{q_0}$-Lipschitz. Cutting it between $\eta$ and $2\eta$ gives the same bound (24) with $q$ replaced by $q_0$. This handles the union in (20) without summing gradient costs over its profiles.

## Interface with the actual physical heat comparison

Let $\Omega$ be a bounded gauge-invariant open domain contained in a tube from (4), and retain the full field of [the actual correlated gauge comparison](core-correlated-gauge-heat.md). Set $\beta=td$, $\ell=2t\omega>0$, and let $A_{\beta,\omega}(y)$ be its physical oscillator diagonal. Positivity and its unitary integral imply

$$
0\le A_{\beta,\omega}(y)\le k_{\beta,\omega}(y)I.
\tag{25}
$$

Define the full fermion trace and the exact normalized gauge factor by

$$
\begin{gathered}
Z_F(\beta;y)=\operatorname{Tr}_{\mathcal F_N}e^{-2\beta\Phi(y)},\\
\Gamma_{\beta,\omega}(y)
=\frac{\operatorname{Tr}(A_{\beta,\omega}(y)e^{-2\beta\Phi(y)})}
{k_{\beta,\omega}(y)Z_F(\beta;y)}
\in[0,1],\\
\mathcal W(y)=e^{td(\omega^2|y|^2-2U(y))}Z_F(td;y).
\end{gathered}
\tag{26}
$$

The ordinary oscillator diagonal integrates to $(2\sinh(\ell/2))^{-9d}$. After division by that integral it is the Gaussian $\nu_{N,R_\omega}$ with

$$
R_\omega^2=\frac9{2\omega\tanh(\ell/2)}.
\tag{27}
$$

Consequently the original Golden--Thompson majorant has the exact form

$$
\mathcal C_N(t,\ell;\Omega)
=(2\sinh(\ell/2))^{-9d}
\int_\Omega\mathcal W(y)\Gamma_{\beta,\omega}(y)
\,d\nu_{N,R_\omega}(y).
\tag{28}
$$

If $\Omega\subset\mathcal T_{\boldsymbol n}(M,\eta\sqrt q/N)$ and $0<\eta\le M$, (1) yields the physical upper bound

$$
\boxed{
\operatorname{Tr}_{\rm phys}e^{-tdD_\Omega}
\le\mathcal C_N(t,\ell;\Omega)
\le(2\sinh(\ell/2))^{-9d}
\operatorname*{ess\,sup}_{y\in\Omega}
[\mathcal W(y)\Gamma_{\beta,\omega}(y)]
\min\left\{1,
\left[C_{\rm flag}\frac M{R_\omega}
\left(\frac\eta{R_\omega}\right)^8\right]^q
\right\}.
}
\tag{29}
$$

Here $D_\Omega=-h^2\Delta_\Omega^D+2U+2\Phi$ is its original physical Dirichlet realization. The full original quartic, field and gauge factor are still specified in (26); using $\Gamma\le1$ gives a simpler valid bound if needed. A constant full-color form restriction has heat trace at most that of $D_\Omega$ by min--max, so (29) also bounds such restrictions without replacing their compressed exponential by an unjustified fiber formula. An arbitrary block Hamiltonian or a selected fermion sector is not substituted.

The union bound (20) can replace the final factor in (29) when the domain is contained in the corresponding union of tubes. More informative integral bounds can keep $\mathcal W\Gamma$ inside the integral and use the Gaussian tube estimate only on selected level sets. The oscillator normalization and the full spatial phase still have to be paid; the geometric saving alone is not a complete capacity estimate. At $\omega=0$, the Euclidean estimate (1) supplies the analogous bounded-domain interface without a normalized oscillator Gaussian.

## Provenance

The unit entry and batch-93 report were read in full. The actual heat-comparison normalization and the full Fock/color scope are accepted inputs. The flag diameter, net normalization, capped flag Lipschitz estimate, fixed-tube dimensions, Euclidean and Gaussian bounds, profile sum and invariant IMS cost are derived here. The two geometric comparison inputs were checked in the author-hosted sources linked above. A focused helper checked the flag argument and its source statements without editing repository files. The Markdown style skill is applied. No AGENTS2.md, other research unit, forum, shared metadata edit or commit is part of this focused derivation.
