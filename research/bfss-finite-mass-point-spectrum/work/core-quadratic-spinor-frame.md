# Selected charge frame for the quadratic slice

## Result

A small-curvature quadratic-radius channel admits a continuous scalar frame of selected charges with uniformly invertible fast symbols. The curvature threshold in this result is not explicit. Its constants are independent of the large block rank when the peeled rank, Hilbert–Schmidt radius and quadratic-radius gap are fixed. The statement supplies exact selected-charge zero lines, complement gaps and their symmetry characters. It does not transfer the actual packet to these lines or estimate the full moving quadratic-slice remainder.

Fix $K,B,\gamma>0$. Let $A_i$ be Hermitian $k\times k$ matrices and $B_i$ Hermitian $\ell\times\ell$ matrices, with

$$
1\le k\le K,\qquad
\sum_i\operatorname{Tr}(A_i^2+B_i^2)\le B^2,
\qquad
S_A\otimes I-I\otimes S_B^t\ge\gamma I,
\tag{1}
$$

where $S_A=\sum_iA_i^2$ and $S_B=\sum_iB_i^2$. The notation $B$ for the fixed radius bound is distinct from the nine matrices $B_i$. Put

$$
\kappa=\sum_{i<j}
\left(\|[A_i,A_j]\|_{\rm op}+\|[B_i,B_j]\|_{\rm op}\right).
\tag{2}
$$

There are $\kappa_0,c,C>0$, depending only on $K,B,\gamma$, with the following property. If $\kappa\le\kappa_0$, there is an exact scalar frame $(f_g)_{g\in\operatorname{Spin}(9)}$, with normalized Haar measure, such that

$$
\boxed{
\int f_g^2\,dg=1,
\qquad
\int|\nabla_b f_g|^2\,dg\le C.
}
\tag{3}
$$

It is gauge invariant and rotation covariant as a row. For every active $g$, the actual frozen selected charge of the [quadratic slice](core-quadratic-slice.md#frozen-fast-symbol), with spinor $v_g=g v_0$, has

$$
\boxed{
E_{v_g}^{h,s}(b)^2\ge chs(1-P_{v_g}(b)).
}
\tag{4}
$$

Its full fast-space kernel is a single Gaussian line. The line is even and central-torus neutral. Its projector is block-gauge covariant; all color stabilizers act trivially on the line, so ordinary equivariant normalized sections exist locally near each orbit. A global trivialization of its Berry line is not asserted.

The frame retains every original physical symmetry sector. It neither asserts a common kernel of all sixteen charges nor gives a fixed shrinking-threshold range in the high-frequency parameter. The following is a forty-ninth-batch direct derivation, pending independent review.

## Intrinsic augmented symbol

On $\mathcal W=\operatorname{Hom}(\mathbb C^\ell,\mathbb C^k)$ define Hermitian operators

$$
\Delta_i z=A_i z-zB_i,\qquad
L_i z=A_i z+zB_i,
\qquad K_i=-i\Delta_i.
\tag{5}
$$

Regard $\mathcal W$ as a real color space. For a real unit spinor $v$, and arbitrary nine-tuples $\pi,z$ in this color space, set

$$
\mathcal C_v(\pi,z)
=\sum_i\gamma^iv\,\pi_i
-\sum_{i<j}\gamma^{ij}v(K_iz_j-K_jz_i).
\tag{6}
$$

The actual quadratic slice and horizontal orbital Gauss constraints are

$$
Lz:=\sum_iL_i z_i=0,
\qquad D\pi:=\sum_i\Delta_i\pi_i=0.
\tag{7}
$$

Use the square real augmented map

$$
\mathcal A_v(b)(\pi,z)
=\bigl(\mathcal C_v(\pi,z),Lz,D\pi\bigr),
\qquad a_v(b)=\sigma_{\min}(\mathcal A_v(b)).
\tag{8}
$$

Both sides have real dimension $18\dim_{\mathbb R}\mathcal W$. This definition chooses neither a color eigenbasis nor a frame for the moving slice. Its operator norm is bounded by $C(1+B)$. If the block sizes are fixed,

$$
|a_v(b)-a_v(b')|
\le\|\mathcal A_v(b)-\mathcal A_v(b')\|
\le C|b-b'|_{\rm HS}.
\tag{9}
$$

The last constant is independent of the block sizes and of $v$: each coefficient difference is a left or right matrix multiplier, whose operator norm is at most its Hilbert–Schmidt norm, and there are only nine spatial directions. Thus $a_v$ is a dimension-independent Lipschitz scalar, including at singular-value crossings.

The relation in (1) is

$$
T:=LD^*=DL^*=\sum_iL_i\Delta_i
=(S_A)_{\rm left}-(S_B)_{\rm right}\ge\gamma I.
\tag{10}
$$

It implies surjectivity of both constraint rows. If $E_b$ is any orthonormal frame of $\ker L$, the actual canonical momentum is

$$
z=E_bt,\qquad
\pi=(I-L^*T^{-1}D)E_bp,
\qquad E_b^*\pi=p,
\tag{11}
$$

as derived in the exact slice note. In particular

$$
|t|=|z|,\qquad |p|\le|\pi|
\le(1+4B^2/\gamma)|p|.
\tag{12}
$$

On the constrained phase space, $a_v\ge c$ therefore implies a lower bound $c^2(|p|^2+|t|^2)$ for the true selected coefficient square. The passage to canonical variables has no rank-dependent norm loss.

## Commuting channel and good spinor

First suppose that all $A_i$ commute with one another, and all $B_i$ commute with one another. Simultaneous diagonalization gives joint points $a_p,b_q\in\mathbb R^9$. Every root pair obeys

$$
|a_p|^2-|b_q|^2\ge\gamma,
\qquad |a_p|,|b_q|\le B,
\qquad \sum_p|a_p|^2+\sum_q|b_q|^2\le B^2.
\tag{13}
$$

For that pair put $r=a_p-b_q$, $l=a_p+b_q$, and let $J$ be multiplication by $-i$ on its real two-dimensional color plane. Then $K_i=Jr_i$. The constraints are $r\cdot\pi=0$ and $l\cdot z=0$. Let $n$ be a unit spatial vector and choose any real unit $v$ with $\gamma^n v=v$. Its vector bilinear is $v^t\gamma^iv=n_i$. The Clifford identities give exactly

$$
|\mathcal C_v(\pi,z)|^2
=|\pi|^2+|r|^2|z_\perp|^2
+2(n\cdot r)\sum_i\langle\pi_i,Jz_{\perp,i}\rangle,
\quad
z_\perp=z-r\frac{r\cdot z}{|r|^2}.
\tag{14}
$$

The degree-three spin bilinear vanishes. The potential two-form is $r\wedge Jz$, so its four-form Gram term vanishes as well. The first mixed contraction is zero by $r\cdot\pi=0$, leaving the last term in (14). In particular, if the sine of the angle between $n$ and $r$ is at least $\theta$, then

$$
|\mathcal C_v(\pi,z)|^2
\ge\frac{\theta^2}{2}
\left(|\pi|^2+|r|^2|z_\perp|^2\right).
\tag{15}
$$

The oblique slice does not destroy this coercivity. Since $l\cdot r\ge\gamma$ and $l\cdot z=0$,

$$
|r|^2|z_\perp|^2
\ge\frac{(l\cdot r)^2}{|l|^2}|z|^2
\ge\frac{\gamma^2}{4B^2}|z|^2.
\tag{16}
$$

These inequalities include both real color components of every complex root pair.

There is a uniform set of good $n$ despite an arbitrarily large number of bulk colors. Take $0<\theta<1/8$ and put $\delta=\theta\sqrt\gamma/8$. The number of points $b_q$ with $|b_q|>\delta$ is at most

$$
64B^2/(\theta^2\gamma).
\tag{17}
$$

If $|b_q|\le\delta$, the direction of $a_p-b_q$ is within $\theta/4$ in chordal distance of the direction of $a_p$, since $|a_p|\ge\sqrt\gamma$. Exclude caps around both signs of every $a_p$ direction, with sine aperture $2\theta$, and around both signs of every remaining root difference, with aperture $\theta$. A cap on $S^8$ has measure at most $C\theta^8$. The total excluded fraction is bounded by

$$
CK\left(\theta^8+\frac{B^2}{\gamma}\theta^6\right).
\tag{18}
$$

Choose $\theta=\theta(K,B,\gamma)>0$ so that this is below $1/4$. Every other $n$ satisfies (15) for all root pairs, including the small-$b_q$ tail. Thus at least three quarters of all spatial directions give a uniform constrained-symbol lower bound.

This also bounds the augmented symbol. Project arbitrary $\pi$ onto $r^\perp$ and arbitrary $z$ onto $l^\perp$. Their distances from the respective kernels are bounded by

$$
\frac{2B}{\gamma}|r\cdot\pi|,
\qquad
\frac{2B}{\gamma}|l\cdot z|,
\tag{19}
$$

because $|r|,|l|\ge\gamma/(2B)$. Applying (15)–(16) to the projected pair and the upper bound on $\mathcal C_v$ to the correction proves

$$
a_v(b)\ge4c_0
\tag{20}
$$

for a constant $c_0=c_0(K,B,\gamma)>0$ on this good set. The same proof holds for a countably infinite commuting compact bulk, because (17) still leaves only finitely many significant points and all root estimates have one common constant.

## Compactness with bounded matrix trace

The required almost-commuting statement has an elementary compactness proof in the present trace-bounded regime. It does not use an operator-norm approximation theorem for unrestricted large matrices.

Consider a sequence of nine Hermitian bulk tuples with $\sum_i\operatorname{Tr}B_i^2\le B^2$. Diagonalize $S_B=\sum_iB_i^2$ in decreasing eigenvalue order and embed each color space into $\ell^2(\mathbb N)$, extending the tuple by zero. If $P_M$ is the first-$M$ coordinate projection, the ordered trace bound gives

$$
\|B_i(1-P_M)\|_{\rm op}\le\frac B{\sqrt{M+1}},
\qquad
\|B_i-P_MB_iP_M\|_{\rm op}\le\frac{2B}{\sqrt{M+1}}.
\tag{21}
$$

After a diagonal subsequence, every finite upper-left matrix block converges. Equation (21) makes that subsequence Cauchy in operator norm. Its limits are compact self-adjoint operators, and the sum of their Hilbert–Schmidt norm squares is at most $B^2$ by entrywise lower semicontinuity. The small block has dimension at most $K$, so a further subsequence fixes its dimension and makes its entire tuple converge.

If $\kappa\to0$, the limiting tuples commute within each block. The radius and gap conditions pass to the operator-norm limit. Compact commuting self-adjoint operators admit simultaneous diagonalization, with joint points converging to zero. Thus every such limit satisfies the commuting analysis above.

This argument also gives uniform approximation by commuting tuples in the original finite dimensions: for every $\eta>0$, sufficiently small $\kappa$ makes the tuple operator-norm distance to a commuting pair less than $\eta$, with radius bound $B+\eta$ and quadratic gap at least $\gamma/2$. To justify the finite-dimensional conclusion, truncate a limiting commuting compact tuple to finitely many common eigenvectors. For large original bulk dimension, project these vectors onto its coordinate subspace and orthonormalize their Gram matrix. The resulting finite-rank diagonal tuple is commuting, lies in the original bulk space, and converges in norm to the truncation. If the original dimensions are bounded, ordinary finite-dimensional compactness suffices. A contrary sequence would contradict (21).

No effective modulus relating $\kappa$ and $\eta$ is obtained here. Bounded Hilbert–Schmidt radius is essential in this proof: it prevents a macroscopic number of independent order-one color directions.

## Uniform frame and derivative cost

Fix a unit $v_0$ with $\gamma^9v_0=v_0$. For $g\in\operatorname{Spin}(9)$ put $v_g=gv_0$ and $n_g=R(g)e_9$. Haar measure pushes forward to uniform measure on $S^8$, and $\gamma^{n_g}v_g=v_g$.

Choose a smooth nondecreasing profile $\phi$ with $\phi=0$ below one and $\phi=1$ above two, and define

$$
F_g(b)=\phi(a_{v_g}(b)/c_0),
\qquad S(b)=\int F_g(b)^2\,dg.
\tag{22}
$$

There is a rank-independent $\kappa_0>0$ for which

$$
S(b)\ge\tfrac12
\quad\text{throughout (1) with }\kappa\le\kappa_0.
\tag{23}
$$

Indeed a contrary sequence has the compact commuting limit just constructed. The augmented operators converge uniformly in $g$ after the bulk is embedded by zero. On the added zero colors, the singular-value infimum can only decrease; hence the original finite-dimensional $a_{v_g}$ is no smaller than the infimum of its extended operator. The latter converges in norm to the limiting augmented operator. Equation (20) holds on a set of Haar measure at least $3/4$, so eventually $F_g=1$ there, contradicting the proposed failure of (23).

On this region set $f_g=F_g/\sqrt S$. For an extension outside it, replace $S$ by a smooth scalar majorant $\widehat S\ge S$ which is bounded below by a positive constant and agrees with $S$ when $S\ge1/2$. Then the row is globally bounded, and it is exact on (23). Equation (9) gives

$$
\int|\nabla_bF_g|^2\,dg\le C,
\qquad
\int|\nabla_bf_g|^2\,dg
=\frac{\int|\nabla_bF_g|^2dg}{S}
-\frac{|\nabla_bS|^2}{4S^2}\le C
\tag{24}
$$

on the exact region, and a comparable global bound for the regularized extension. This is a scalar Lipschitz-gradient estimate, with no trace over the number of color coordinates. The frame only needs first weak derivatives.

Block conjugation unitarily conjugates every factor in (8), so each scalar $F_g$ is gauge invariant. A spatial rotation acts simultaneously on the tuple, phase coordinates and spinor. It relabels $g$ in (22); Haar integration makes $S$ rotation invariant. This proves the covariance and derivative assertions in (3).

## Selected oscillator and symmetry

Whenever $f_g\ne0$, equations (8), (11) and (12) give an invertible real canonical phase-to-fermion map with lower singular value at least $c_0$. In normalized variables, the canonical dilation

$$
p=\sqrt{s/h}\,p',\qquad t=\sqrt{h/s}\,t'
\tag{25}
$$

extracts the factor $\sqrt{hs}$ from the charge. The [exact linear Dirac oscillator diagonalization](block-fast-line.md#oscillator-diagonalization) therefore gives its unique Gaussian kernel and (4). Its upper oscillator bounds are also uniform in rank, by (12) and the coefficient bound $C(1+B)$.

Decrease $\kappa_0$ if necessary so that the commuting approximation is closer than a fixed small multiple of $c_0$. For a given active spinor, linear interpolation to that commuting tuple keeps the augmented symbol invertible and the quadratic gap positive. The unique line varies continuously along this path. At its commuting endpoint, every root pair has the standard common fast vacuum, which is even and has zero relative central charge. Parity and the central-torus character cannot change along a path of simple kernel projections. This proves the asserted evenness and neutrality.

The same argument identifies the full stabilizer character. The real phase map intertwines the ordinary complex structure of the rectangular color space on both sides. The canonical phase commutator commutes with that complex structure, so the fermionic skew matrix $\mathscr L_vJ_{\rm can}\mathscr L_v^t$ does as well. Its vacuum is therefore an occupied complex eigenspace in the usual oriented Fock representation. Along the invertible homotopy its occupied dimension cannot change.

Decompose the two matrix algebras into irreducible factors with unitary multiplicity spaces. Each irreducible color pair inherits the radius, curvature and quadratic-gap bounds. Its selected oscillator is a tensor copy of one irreducible-pair oscillator, whose active symbol remains invertible. Commuting approximation on that pair shows that its fermion vacuum occupies exactly half of its complex color-spin modes. If the irreducible dimensions are $p,q$, the occupied stabilizer module consists of $8pq$ copies of the corresponding multiplicity-space Hom module. Its determinant cancels the half-determinant character of the fermion Fock representation. The centered bosonic Gaussian is invariant. Thus the complete stabilizer acts trivially, including the restriction to the special-unitary block group.

Full-space uniqueness makes the projector block-gauge covariant. Near one orbit, the compact-group slice construction gives an equivariant normalized section explicitly: project a stabilizer-fixed reference vacuum onto the nearby simple lines and normalize, then extend along the group orbit. The projected section is equivariant under the stabilizer, so this extension is well defined. This is a local assertion. It supplies neither a global Berry gauge nor a uniform quantitative orbit-chart radius.

## Actual quadratic observation and scope

For the actual [quadratic-radius frame](core-quadratic-block.md), write $y=D+Z$ and use its force-width observation at fixed $a>0$. The diagonal background satisfies

$$
\sum_i\operatorname{Tr}D_i^2\le\rho^2,
\qquad
(S_A)_{\rm left}-(S_B)_{\rm right}
\ge\gamma-C|Z|^2,
\qquad
\kappa\le C\bigl(\sqrt{v(y)}+|Z|^2\bigr).
\tag{26}
$$

On a fixed potential collar $s^2v\le T$, one has $\kappa=O_a(s^{-1})\to0$ and a fixed positive gap for large $N$. The peeled rank is bounded by $K_a$. Thus the new spinor frame applies to every retained channel for all sufficiently large $N$, with constants depending on $a$.

Its scalar pullback to the actual configuration has bounded first derivative at fixed $a$. Indeed the quadratic spectral projector has Hilbert–Schmidt directional derivative at most $C_a|dy|$, and differentiating $D=\operatorname{pinch}_{P(y)}y$ gives $|dD|\le C_a|dy|$. Equation (24) therefore costs only $C_a h^2$ in scalar IMS after summing over the new frame. A bounded potential collar can be added with exponentially small actual norm and charge error using the accepted potential observation. The whole-projection spectral term retains the operator norm of the entire observation row.

This is an actual scalar refinement with uniformly gapped frozen selected lines. It is not fast-line capture for the quadratic slice: the exact $t$-dependent density, moving slice frame, full Gauss terms and their complement response still have to be estimated on the observed vector. The curvature threshold here is nonconstructive, so the theorem is a fixed-$a$ result and supplies no explicit range $a=a_N\to0$. All statements concern the prescribed physical operator; no exact positive spectral atom or global mass-window exclusion follows.

## Quantitative and actual continuation

The fiftieth-batch [uniform frame](core-quadratic-uniform-frame.md) replaces the compactness-only modulus by an explicit rank-independent $1/8$ commuting-approximation power. The projected constraint symbol and actual high/low quadratic support give scalar cost $Ch^2a^{-40/3}$ and selected gap $chs\,a^{22/3}$ for $a\gg h^{3/640}$. The companion [actual capture theorem](core-quadratic-capture.md) proves fixed-$a$ norm capture after the required graph Spin rotation and curvature correction of the selected line. Actual capture uniform in shrinking $a$, canonical mass-order transfer and a positive observed-norm lower bound remain open.
