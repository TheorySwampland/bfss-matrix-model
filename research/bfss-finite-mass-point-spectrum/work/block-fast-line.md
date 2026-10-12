# Ordered block fast line

## Result

The exact frozen fast charge has a unique even Gaussian ground line on arbitrary spectrally ordered blocks, provided the charge spinor is chosen perpendicular to the slicing axis. The internal block matrices may be noncommuting and may have arbitrarily large diameter compared with the separating gap. This is a result about one selected charge; the common kernel of all sixteen charges remains restricted to commuting block tuples.

Use the real Hermitian bracket $[A,B]=-i(AB-BA)$ and the exact slice $t_9=0$. Let $b_i$ be block diagonal, let $\mathfrak n$ be the real off-block color space, and put

$$
K_i=\operatorname{ad}(b_i)|_{\mathfrak n}.
\tag{1}
$$

Order the blocks by their spectra in direction $9$. On every oriented complex space $\operatorname{Hom}(\mathbb C^{n_\beta},\mathbb C^{n_\alpha})$, choose the orientation with the $\alpha$ spectrum above the $\beta$ spectrum and assume

$$
\Delta_9 Z:=b_9^\alpha Z-Zb_9^\beta,
\qquad \Delta_9\ge sI,
\qquad s>0.
\tag{2}
$$

The other $\Delta_i Z=b_i^\alpha Z-Zb_i^\beta$ are arbitrary Hermitian operators. On this complex space $K_i=-i\Delta_i$. Set

$$
\beta=\frac{\|K_8\|}{s}.
\tag{3}
$$

Choose a real unit spinor $v$ with $\gamma^8v=v$. In particular $v^t\gamma^9v=0$. Then the actual sliced charge $E_v(b)$ is self-adjoint on its oscillator domain and has a unique kernel on the entire fast Hilbert space. Its normalized kernel vector is a bosonic Gaussian times a constant fermion vacuum. With $P_v(b)$ the kernel projection,

$$
\boxed{
E_v(b)^2\ge
\frac{s}{3+4\beta^2}\bigl(1-P_v(b)\bigr).
}
\tag{4}
$$

The kernel is even and neutral for the central torus of the block group. Its projector is block-gauge covariant, and the ordered background domain admits a smooth block-gauge-equivariant normalized section. Thus the full-space uniqueness in this result also proves uniqueness and the same gap on the neutral subspace.

No bound on $K_1,\ldots,K_7$ appears in (4). Spatial rotation gives the same statement for any slice axis $e$ and any unit axis $u\perp e$, with $\gamma^u v=v$ and $\beta=\|K_u\|/s$. This selected-spinor statement is sufficient when the available energy controls all sixteen charges. It does not assert a uniform full-space gap for every spinor.

The argument below derives the charge from the accepted exact slice formula in [the fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), rather than replacing it by an orthogonal-slice model. It establishes the frozen oscillator step needed after the [moving internal-energy comparison](moving-block.md). It does not yet estimate the moving projection error or transfer actual low-energy states onto this line.

## Exact symbol

Let $p_r=-i\partial_{t_r}$ for $r\ne9$. The eliminated fast momentum in the exact slice is

$$
\pi_r=p_r\quad(r\ne9),
\qquad
\pi_9=-K_9^{-1}\sum_{r\ne9}K_rp_r.
\tag{5}
$$

In particular,

$$
\sum_{i=1}^9K_i\pi_i=0.
\tag{6}
$$

To check the order of the color factors, the slice formula uses $w_A=-K_9^{-1}n_A$ and $[w_A,b_r]=K_rK_9^{-1}n_A$. Moving this coefficient from the color basis vector to the momentum gives $(K_rK_9^{-1})^t=K_9^{-1}K_r$, which is precisely (5). No commutativity of $K_r$ with $K_9$ is used.

Writing $F_{ij}=K_it_j-K_jt_i$, the charge is

$$
E_v(b)=
\theta_f\mathbin{\cdot}
\left(\sum_i\gamma^iv\,\pi_i
-\sum_{i<j}\gamma^{ij}v\,F_{ij}\right).
\tag{7}
$$

All coefficients in (7) are frozen in $b$. Thus this is a real linear Dirac oscillator in the canonical variables $(p_r,t_r)_{r\ne9}$. Its fermion space has real dimension $16\dim\mathfrak n$, equal to the dimension of this phase space. The missing momentum (5), including its order of factors, is retained throughout the proof.

The real spin space has the orthogonal decomposition

$$
\mathbb R^{16}
=\operatorname{span}\{\gamma^av:a=1,\ldots,7,9\}
\oplus\mathbb Rv
\oplus\operatorname{span}\{\xi_a:a=1,\ldots,7\},
\qquad \xi_a=\gamma^a\gamma^9v.
\tag{8}
$$

The first summand is the negative $\gamma^8$ eigenspace. The latter two summands form the positive eigenspace. The displayed bases are orthonormal by the Clifford relations. In these bases write the output of the real phase-to-fermion symbol as $(f,g,h)$. Its first two components are

$$
\begin{aligned}
f_a&=\pi_a-K_at_8+K_8t_a,
&&a\in\{1,\ldots,7,9\},\\
g&=p_8,
&&t_9=0.
\end{aligned}
\tag{9}
$$

There is no kinetic contribution to $h$, and no potential contribution to $g$.

## Accretive component

For $a,i,j\in\{1,\ldots,7\}$ set

$$
c_{aij}=\langle\xi_a,\gamma^{ij}v\rangle.
\tag{10}
$$

These real coefficients are totally antisymmetric: for distinct indices they equal $-v^t\gamma^a\gamma^i\gamma^j\gamma^9v$, and they vanish when indices repeat. Define real skew matrices $(J_i)_{aj}=-c_{aij}$. Directly projecting (7) onto the last summand of (8) gives

$$
h_a=K_9t_a-\sum_{i,j=1}^7c_{aij}K_it_j,
\qquad
h=\left(K_9\otimes I_7+\sum_{i=1}^7K_i\otimes J_i\right)t_\perp,
\tag{11}
$$

where $t_\perp=(t_1,\ldots,t_7)$. On each oriented complex cross-block space, multiplication by $i$ turns the matrix in (11) into

$$
\mathcal M
=\Delta_9\otimes I_7+\sum_{i=1}^7\Delta_i\otimes J_i.
\tag{12}
$$

Each $\Delta_i$ is Hermitian and each $J_i$ is skew-Hermitian. They act on different tensor factors. Consequently

$$
\frac{\mathcal M+\mathcal M^*}{2}
=\Delta_9\otimes I_7\ge sI,
\qquad
\boxed{\ \|t_\perp\|\le s^{-1}\|h\|.\ }
\tag{13}
$$

This estimate uses no commutator bound on the $\Delta_i$ and no upper bound on their norms. It applies to the real off-block space by its complex identification and then to the direct sum of all block pairs.

## Inverse bound

First set $s=1$ by the canonical rescaling $p=\sqrt s\,p'$ and $t=t'/\sqrt s$, and replace each $K_i$ by $K_i/s$. Suppress the primes in this subsection. Put

$$
\begin{aligned}
Dq&=(K_aq)_{a\in\{1,\ldots,7,9\}},
&A&=D^*D=-\sum_{a\in\{1,\ldots,7,9\}}K_a^2\ge I,\\
y&=(t_1,\ldots,t_7,0),
&By&=(K_8t_1,\ldots,K_8t_7,0),\\
P&=DA^{-1}D^*,
&\pi&=(p_1,\ldots,p_7,\pi_9).
\end{aligned}
\tag{14}
$$

Here $P$ is an orthogonal projection, $\|A^{-1}D^*\|\le1$, $\|DA^{-1}\|\le1$, and $\|K_8\|=\beta$. Equations (6) and (9) give exactly

$$
\begin{aligned}
D^*\pi&=K_8g,
&f&=\pi-Dt_8+By,\\
t_8&=A^{-1}(K_8g-D^*f+D^*By),\\
\pi&=(I-P)(f-By)+DA^{-1}K_8g.
\end{aligned}
\tag{15}
$$

Using (13), both $\|t_8\|$ and $\|\pi\|$ are bounded by

$$
\|f\|+\beta\|h\|+\beta\|g\|.
\tag{16}
$$

The actual canonical momentum contains $(p_1,\ldots,p_7,p_8)$, whereas $\pi$ also contains the eliminated $\pi_9$. Dropping the latter therefore gives

$$
\begin{aligned}
\|(p,t)\|^2
&\le\|h\|^2+\|g\|^2
+2\bigl(\|f\|+\beta\|h\|+\beta\|g\|\bigr)^2\\
&\le(3+4\beta^2)
\bigl(\|f\|^2+\|h\|^2+\|g\|^2\bigr).
\end{aligned}
\tag{17}
$$

Let $L$ denote the resulting square real matrix from rescaled canonical phase space to the fermion coefficient space. It follows that

$$
\boxed{\ \sigma_{\min}(L)^2\ge(3+4\beta^2)^{-1}.\ }
\tag{18}
$$

In particular $L$ is invertible. Notice that the projection in (15) avoids estimating $D$ by its potentially large norm.

## Oscillator diagonalization

Here is the exact finite-dimensional normal form used to turn (18) into the spectral assertion. For $n$ bosonic coordinates, let $Z=(p,t)$, let $J$ denote their real canonical commutator matrix, and suppose

$$
\mathcal D=\theta\mathbin{\cdot}LZ,
\qquad \{\theta_a,\theta_b\}=\delta_{ab},
\qquad L\in\operatorname{GL}(2n,\mathbb R).
\tag{19}
$$

The real skew matrix $F=LJL^t$ has eigenvalues $\pm i\omega_j$, with every $\omega_j>0$. Orthogonally reduce $F$ to the blocks $\omega_jJ_2$, and write the corresponding positive diagonal matrix as $\Omega^{1/2}$. If $OFO^t=\Omega^{1/2}J\Omega^{1/2}$, then

$$
S=L^{-1}O^t\Omega^{1/2}
\quad\text{satisfies}\quad SJS^t=J.
\tag{20}
$$

Thus a metaplectic change of bosonic coordinates and an orthogonal Clifford change reduce $\mathcal D$ to independent terms $\sqrt{\omega_j}(\theta_{j,1}p_j+\theta_{j,2}t_j)$. Their squares sum to

$$
\mathcal D^2=\sum_{j=1}^n\omega_j
\bigl(N^{\rm bos}_j+N^{\rm fer}_j\bigr)
\tag{21}
$$

after choosing the fermion vacuum that cancels the bosonic zero-point energy. Hence the kernel is one dimensional, and the first positive square eigenvalue is $\min_j\omega_j$. Its bosonic factor is the metaplectic image of the standard Gaussian; its fermion factor is constant in the bosonic variable. This normal form also supplies self-adjointness on the oscillator domain.

Since $F$ is real skew and normal,

$$
\min_j\omega_j
=\|F^{-1}\|^{-1}
\ge\|L^{-1}\|^{-2}.
\tag{22}
$$

The canonical rescaling preceding (14) extracts an overall factor $\sqrt s$ from the charge. Combining (18), (21), and (22) proves (4).

## Gauge covariance

The exact charge is covariant under the block group $K_0=\prod_\alpha U(n_\alpha)$, including its action on the fast fermions. Full-space uniqueness therefore makes its kernel projector covariant. The central torus $Z_0$ fixes every background $b$ and acts on the unique line by a character.

For fixed labels and the chosen ordering, the background domain (2) is convex: each cross-block inequality is an affine Hermitian matrix inequality. Choose an ordered scalar reference $c_9$ satisfying the same gap and put $c_i=0$ for $i\ne9$. The path $b(\lambda)=(1-\lambda)c+\lambda b$ preserves (2). Along this path the simple kernel and its gap persist. Its parity and central-torus character are discrete and cannot change. At the scalar reference the standard product pair vacuum is even and neutral, so the same statements hold for every $b$.

The scalar reference vacuum is $K_0$ invariant. Transport it along this radial path with the projection transport equation generated by $[\partial_\lambda P_v,P_v]$. The path and generator are $K_0$ equivariant, so this constructs a smooth normalized section $\chi_v(b)$ satisfying

$$
\chi_v(gbg^{-1})=U_f(g)\chi_v(b).
\tag{23}
$$

Smoothness follows either from the positive quadratic normal form or from local oscillator resolvents and the nonzero gap. There is consequently no additional scalar gauge character when a physical slice vector is factored as $\chi_v(b)\eta(b)$: its coefficient $\eta$ has the ordinary slow block-gauge equivariance.

## Moving scale

At one splitting vertex of a spectral-tree branch, its children are ordered in that vertex's axis. For $s=\tau r/N^{3/2}$ and $\|b_u\|_{\rm HS}\le r$, the elementary bound $\|K_u\|\le2r$ gives

$$
\frac{s}{3+4\beta^2}
\ge
\frac{\tau r/N^{3/2}}{3+16N^3/\tau^2}
\ge c\,\frac{\tau^3r}{N^{9/2}}
\qquad(0<\tau\le1).
\tag{24}
$$

Thus the frozen square gap at that vertex grows linearly with the exterior radius, with an explicit polynomial rank loss. This estimate does not require each child's internal radius to be small compared with its separating gap. Different vertices can split in different spatial directions. Their terminal leaves need not have one common ordering axis, so (24) does not assert a single simultaneous fast line for the entire final tree. Iteration would require compatible moving projections and their connection estimates.

The first nontrivial root split already provides a proper partition with a common axis. Indeed some $X_e$ has Hilbert–Schmidt norm at least $r/3$. For eigenvalues of mean zero in $[m,M]$, summing $(\lambda-m)(M-\lambda)\ge0$ gives $\sum\lambda^2\le-NmM\le N(M-m)^2/4$. Its spectral spread is therefore at least $2\|X_e\|_{\rm HS}/\sqrt N$, and its largest adjacent gap is at least $2r/[3\sqrt N(N-1)]$. A spectral cut at that gap gives the required ordered children at a polynomial scale. This observation concerns the existence of a cut; a smooth complete partition and its energy cost are provided by the earlier tree construction.

The ninth-batch continuation supplies the [moving-line derivative bound](block-line-connection.md) and [actual remainder and capture](block-line-projection.md) for a binary root split. The [complete ordered partition](root-partition.md) covers the entire exterior without a near-commutation gate. Combining those estimates gives [ordinary physical block energy transfer](physical-block-transfer.md). The [moving-block comparison](moving-block.md) alone still supplies only kinematic internal energy; the equivariant rank-one contraction is the additional step that overcomes its adjoint-gauge obstruction for this first split. Positive exterior norm and transfer of the actual eigenstate equation remain open.
