# A sharper commuting modulus for the quadratic frame

## Result

For a fixed number of Hermitian matrices with bounded Hilbert–Schmidt radius, simultaneous spectral clustering gives a dimension-independent commuting approximation stronger than the preceding $1/8$ modulus. The key is to pinch every cluster of one matrix at once. A Fourier inverse for its commutator bounds the whole off-cluster operator without a factor counting clusters.

Let $p\ge2$, and put

$$
\beta_p=\frac1{6-2^{3-p}}.
\tag{1}
$$

For Hermitian matrices $X_1,\ldots,X_p$ of any common finite size, assume

$$
\sum_i\operatorname{Tr}X_i^2\le B^2,\qquad
\kappa=\max_{i<j}\|[X_i,X_j]\|_{\rm op}.
\tag{2}
$$

There are commuting Hermitian matrices $Y_i$ with

$$
\boxed{
\max_i\|X_i-Y_i\|_{\rm op}
\le C_p B(\kappa/B^2)^{\beta_p},\qquad
\operatorname{Tr}Y_i^2\le\operatorname{Tr}X_i^2,\qquad
\operatorname{Tr}Y_i=\operatorname{Tr}X_i.
}
\tag{3}
$$

The zero-radius and zero-curvature cases are interpreted directly. The constants are independent of matrix size. The construction also preserves any prescribed block decomposition in which all the $X_i$ are block diagonal.

For nine matrices, $\beta_9=64/383$. In the actual high/low quadratic support of [the preceding frame](core-quadratic-uniform-frame.md), this improves the sufficient scalar-frame range to

$$
\boxed{a\gg h^{12/1915}.}
\tag{4}
$$

The scalar cost and selected frozen gap remain $Ch^2a^{-40/3}$ and $chs\,a^{22/3}$, respectively. This is a scalar and frozen-symbol result. The [actual moving capture theorem](core-quadratic-capture.md) still has constants established only at fixed $a$.

A separate explicit three-matrix family proves that no general dimension-independent modulus in (3) can have power greater than $1/4$. The obstruction uses a finite Pauli-matrix signature, not an external approximation theorem. It does not assert an obstruction to the BFSS selected frame itself.

These are fifty-first-batch direct derivations, pending independent review. The preceding frame and its actual support estimates are accepted inputs, without a further independent audit.

## A collective commutator inverse

Use the Fourier convention below, interpreted in the $L^2$ sense when the original integral is not absolutely integrable:

$$
\widehat g(t)=\frac1{2\pi}\int_{\mathbb R}e^{-itx}g(x)\,dx.
$$

Take the continuous real odd function

$$
g(x)=
\begin{cases}
x,&|x|\le1,\\
x^{-1},&|x|>1.
\end{cases}
\tag{5}
$$

It belongs to $H^1(\mathbb R)$ and

$$
\|g\|_2^2=\|g'\|_2^2=\frac83.
$$

Plancherel and Cauchy–Schwarz give the explicit bound

$$
\int|\widehat g(t)|\,dt
\le\left(\int\frac{dt}{1+t^2}\right)^{1/2}
\left(\int(1+t^2)|\widehat g(t)|^2\,dt\right)^{1/2}
=\sqrt{\frac83}.
\tag{6}
$$

In particular Fourier inversion holds pointwise for this continuous function. Put $g_\delta(x)=\delta^{-1}g(x/\delta)$, so that

$$
g_\delta(x)=x^{-1}\quad(|x|\ge\delta),\qquad
\|\widehat g_\delta\|_1\le\sqrt{8/3}\,\delta^{-1}.
\tag{7}
$$

For a Hermitian matrix $A$, define

$$
\mathcal G_{\delta,A}(Z)
=\int_{\mathbb R}\widehat g_\delta(t)e^{itA}Ze^{-itA}\,dt.
\tag{8}
$$

The integral converges in operator norm, with

$$
\|\mathcal G_{\delta,A}(Z)\|
\le\sqrt{8/3}\,\delta^{-1}\|Z\|.
\tag{9}
$$

In an eigenbasis of $A$, its $(r,s)$ entry is $g_\delta(\lambda_r-\lambda_s)Z_{rs}$. Thus (8) gives one collective inverse for every pair of eigenvalues separated by at least $\delta$. No separate Sylvester estimate is summed over clusters.

## One spectral-clustering step

First normalize $B=1$. Retain a prescribed common block decomposition, if any. Inside each of its blocks, order the eigenvalues of $A=X_1$ and start a new cluster exactly where an adjacent gap exceeds $\delta$, with $0<\delta\le1$. Let $P_\nu$ be the resulting refining projections, and let

$$
\mathcal E(Z)=\sum_\nu P_\nu ZP_\nu,\qquad
Z^\perp=Z-\mathcal E(Z).
\tag{10}
$$

The pinching $\mathcal E$ contracts operator norm and Hilbert–Schmidt norm, and $\|1-\mathcal E\|_{\rm op\to op}\le2$. These facts follow either from the block norm and orthogonality or by averaging independent unitary phases on the blocks.

For each remaining $X_j$, every nonzero entry of $X_j^\perp$ connects distinct clusters inside an original block and therefore has eigenvalue separation greater than $\delta$. Entries across different original blocks are zero. Equations (7)–(10) give the exact identity

$$
X_j^\perp
=(1-\mathcal E)\mathcal G_{\delta,A}([A,X_j]).
$$

Consequently

$$
\boxed{\|X_j^\perp\|\le4\kappa/\delta.}
\tag{11}
$$

This bound is independent of both the number and dimensions of the clusters.

The Hilbert–Schmidt radius also controls their spans. Let one cluster have ordered eigenvalues $\lambda_1,\ldots,\lambda_m$, all adjacent gaps at most $\delta$, and let $L=\lambda_m-\lambda_1$. At least one endpoint has absolute value at least $L/2$. In the interval of length $L/4$ adjacent to that endpoint, every eigenvalue has absolute value at least $L/4$. If $L\ge8\delta$, the chain contains at least $L/(8\delta)$ eigenvalues in that interval. Hence

$$
1\ge\operatorname{Tr}A^2
\ge\frac{L}{8\delta}\frac{L^2}{16}
=\frac{L^3}{128\delta}.
\tag{12}
$$

If $L<8\delta$, then $L\le8\delta^{1/3}$ as well. Replacing the eigenvalues in this cluster by their arithmetic mean therefore has operator-norm error at most $8\delta^{1/3}$.

Let $A^\flat$ be the result in every cluster and put $X'_j=\mathcal E(X_j)$ for $j>1$. Then

$$
\boxed{
\|A-A^\flat\|\le8\delta^{1/3},\qquad
[A^\flat,X'_j]=0.
}
\tag{13}
$$

Cluster averaging preserves the trace and decreases the squared Hilbert–Schmidt norm. Pinching has the same properties for each remaining matrix.

Finally the off-diagonal multiplication identity gives

$$
\begin{aligned}
[X'_i,X'_j]
&=\mathcal E([X_i,X_j])
-\mathcal E(X_i^\perp X_j^\perp-X_j^\perp X_i^\perp),\\
\kappa'&\le\kappa+32\kappa^2/\delta^2.
\end{aligned}
\tag{14}
$$

No error linear in the pinching norm occurs. All later operations take place inside the new blocks and so leave $A^\flat$ unchanged.

## Finite spatial recursion

A simple choice $\delta=8\sqrt\kappa$ in (11)–(14), whenever this is at most one, keeps $\kappa'\le3\kappa/2$. Iterating only over the fixed number $p$ of matrices already gives error $C_p\kappa^{1/6}$. The exponent can be slightly improved by treating the final pair directly.

For $p=2$, use $\delta=\kappa^{3/4}$. Keep the pinched second matrix exactly. It commutes with $A^\flat$, and

$$
\max\{\|X_1-A^\flat\|,\|X_2-X'_2\|\}
\le8\kappa^{1/4}.
\tag{15}
$$

There is no need to control another compressed commutator at this final step.

Suppose the assertion for $p-1$ matrices holds with exponent $\beta=\beta_{p-1}\in(1/6,1/4]$. For $0<\kappa\le1$, choose

$$
\delta=\kappa^\alpha,\qquad
\alpha=\frac{6\beta}{1+6\beta}\in(1/2,3/5].
\tag{16}
$$

The remaining tuple has combined Hilbert–Schmidt radius at most one, remains block diagonal, and has

$$
\kappa'\le33\kappa^{2-2\alpha}.
\tag{17}
$$

Apply the $p-1$ theorem within those common blocks. Its construction may use the global maximum curvature and the global radius bound, so no number-of-blocks factor is introduced. The scalarization and recursive errors have equal powers,

$$
\frac{\alpha}{3}
=(2-2\alpha)\beta
=\frac{2\beta}{1+6\beta}
=:\beta_p.
\tag{18}
$$

The pinching power $1-\alpha$ is larger than $\beta_p$, since $\beta\le1/4<1/2$. Thus all errors are bounded by $C_p\kappa^{\beta_p}$. For example one may take

$$
C_2=8,\qquad
C_p=8+4+33^{\beta_{p-1}}C_{p-1}.
\tag{19}
$$

This also covers an intermediate curvature greater than one: replace every remaining matrix by its mean on each common block. Its error is at most two, whereas $C_{p-1}(\kappa')^{\beta_{p-1}}\ge8$ in that case. For initial $\kappa>1$, the same block means give the asserted bound directly.

Solving $1/\beta_p=3+(2\beta_{p-1})^{-1}$ with $\beta_2=1/4$ gives (1). Every step preserves the original block decomposition, each trace and each individual Hilbert–Schmidt bound. Rescaling $X_i$ by $B$ proves (3).

## The actual quadratic scalar frame

Apply (3) separately to the two color blocks of the actual quadratic-radius observation. The total radius stays bounded. Write $\epsilon$ for the maximum operator-norm approximation error and keep the exact projected-constraint scalar from [the preceding theorem](core-quadratic-uniform-frame.md#projected-constraint-symbol).

On its actual high/low quadratic support, the accepted bounds are

$$
S_A\ge ca^2,\quad S_B\le Ca^2,\quad
(S_A)_{\rm left}-(S_B)_{\rm right}\ge ca^4,\quad
k\le Ca^{-2}.
\tag{20}
$$

For a commuting approximation with $\epsilon\ll a^4$, they give root lengths and constraint-row singular values at least $ca^3$. A cap margin $\theta=ca^{2/3}$ leaves a set of directions of measure at least $3/4$, with constrained symbol floor $ca^{11/3}$. The actual scalar has perturbation norm $Ca^{-3}\epsilon$. Thus

$$
\epsilon\le ca^{20/3}
\tag{21}
$$

is the previously proved sufficient approximation accuracy; it preserves the quadratic gap and the selected margin at the same time.

Equation (3) with $p=9$ now makes (21) follow from

$$
\boxed{\kappa\le ca^{1915/48},}
\qquad
\frac{20}{3\beta_9}=\frac{1915}{48}.
\tag{22}
$$

No approximating tuple is chosen in defining the frame itself. The intrinsic scalar, its gauge covariance and its normalized Haar row are unchanged.

The actual curvature estimate is

$$
\kappa\le C(s^{-1}+s^{-3}a^{-16}),
\qquad s\asymp h^{-1/4}.
\tag{23}
$$

The first term satisfies (22) when $a\gg h^{12/1915}$. The second only requires $a\gg h^{36/2683}$. The original force-width condition $a\gg h^{1/32}$ is weaker still. Therefore (4) implies, with the same Kato scalar pullback as before,

$$
\boxed{
\int f_g^2\,dg=1,\qquad
\int|\nabla_y f_g|^2\,dg\le Ca^{-40/3},\qquad
E_{v_g}^{h,s}(b)^2\ge chs\,a^{22/3}(1-P_{v_g}).
}
\tag{24}
$$

Its scalar IMS cost is $Ch^2a^{-40/3}=o(h^{5/3})$ in (4), and its frozen excitation gap is larger than the mass scale. The original open support buffers and vanishing observation multipliers suffice; no new cutoff across a closing constraint gap is introduced.

## A quarter-power obstruction

The following construction is independent of the upper estimate. Let $m\ge2$, $j=(m-1)/2$, and use the orthonormal basis $e_q$ for $q=-j,-j+1,\ldots,j$. Define

$$
J_3e_q=qe_q,\qquad
J_+e_q=\sqrt{(j-q)(j+q+1)}e_{q+1},\qquad
J_-=J_+^*,
$$

with $J_+e_j=0$, and put $J_1=(J_++J_-)/2$, $J_2=(J_+-J_-)/(2i)$. Direct multiplication gives

$$
[J_i,J_j]=i\epsilon_{ijk}J_k,\qquad
\sum_{i=1}^3J_i^2=j(j+1)I,\qquad
\|J_i\|=j.
\tag{25}
$$

For the norm identity, the commutator relations rotate each generator into $J_3$ by a unitary conjugation; this follows by solving the corresponding two-component differential equation. All $J_i$ are traceless.

Set

$$
c=\sqrt{mj(j+1)},\qquad
X_i=J_i/c\ (i=1,2,3),\qquad X_i=0\ (i=4,\ldots,9).
\tag{26}
$$

Then

$$
\sum_i\operatorname{Tr}X_i^2=1,\qquad
\kappa_m=\max_{i<j}\|[X_i,X_j]\|
=\frac2{m(m+1)}.
\tag{27}
$$

For Hermitian Pauli matrices $\sigma_i$, let $\mathscr H(Z)=\sum_{i=1}^3\sigma_i\otimes Z_i$. The Pauli product rule and (25) give

$$
\mathscr H(J)^2=j(j+1)I-\mathscr H(J).
\tag{28}
$$

Its only eigenvalues are $j$ and $-(j+1)$. Its zero trace and dimension $2m$ give multiplicities $m+1$ and $m-1$. Therefore $\mathscr H(X)$ has signature two and spectral distance $j/c$ from zero.

For any commuting Hermitian tuple $Y$ of the same dimension, simultaneous diagonalization decomposes $\mathscr H(Y)$ into matrices $\sum_i y_{i,r}\sigma_i$, whose eigenvalues are paired as $\pm|y_r|$. If this matrix is invertible, its signature is zero.

Writing $e=\max_i\|X_i-Y_i\|$, one has $\|\mathscr H(X)-\mathscr H(Y)\|\le3e$. If $3e<j/c$, the straight interpolation between them remains invertible and cannot change signature. The contradiction proves

$$
\boxed{
\max_i\|X_i-Y_i\|
\ge\frac13\sqrt{\frac{m-1}{m(m+1)}}
\ge\frac16\kappa_m^{1/4}.
}
\tag{29}
$$

The last inequality follows by taking fourth powers and using $(m-1)^2/[m(m+1)]\ge1/6$. No radius, trace or block restriction on the competing $Y$ was imposed.

Since $\kappa_m\asymp m^{-2}$ while the unavoidable error is of order $m^{-1/2}$, every proposed uniform bound $C\kappa^\beta$ with $\beta>1/4$ fails. At radius $B$, the obstruction scales as $B^{1/2}\kappa^{1/4}$.

## Scope

The upper exponent $64/383$ is not asserted optimal. The explicit obstruction leaves room for improvement up to $1/4$. It concerns general bounded-Hilbert–Schmidt tuples; it is neither a selected-charge degeneracy theorem nor an example of a low-energy physical BFSS packet.

The improved sufficient range (4) remains far above $a\asymp N^{-1/2}\asymp h^{1/4}$. Even replacing this general approximation power by the maximal possible power $1/4$, while keeping the sufficient accuracy (21) and worst-case curvature bound (23), would only give the first-term budget $a\gg h^{3/320}$. This describes that particular comparison strategy, not an impossibility theorem for a more intrinsic BFSS frame or for better actual curvature information.

The selected frozen line retains the preceding evenness and full color-stabilizer character by its gapped homotopy. The actual moving norm-capture and canonical slow-energy statements require their own uniform constants. Neither a positive observed probability, a coupled channel count nor an exact positive spectral atom follows from (3) or (24).

## Source

The root derivation supplies the collective Fourier commutator inverse, spectral-chain span estimate and their actual-frame application. A focused helper supplied the terminal-pair exponent optimization and the explicit signature obstruction, with the maximal-commutator convention used here. All arguments are recorded above. No external source, numerical calculation or symbolic computation was used.

## Fifty-second-batch continuation

The [actual shrinking-threshold capture theorem](core-quadratic-shrinking-capture.md) now tracks the complete moving coefficients. It proves $q_f\le C(q_{\rm phys}+N^{-2}a^{-50}M)$ and asymptotically complete norm capture for $a\gg h^{3/688}$. This narrower range includes the scalar-frame condition here. Uniform canonical slow transfer and mass-order comparison remain open.
