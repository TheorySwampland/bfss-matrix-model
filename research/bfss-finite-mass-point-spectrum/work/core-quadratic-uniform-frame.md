# Quantitative selected frame for the quadratic slice

## Result

The implicit small-curvature threshold of [Selected charge frame for the quadratic slice](core-quadratic-spinor-frame.md) has a dimension-independent power modulus. The new ingredient is an elementary operator-norm commuting approximation for a tuple with bounded total Hilbert–Schmidt norm. It preserves that norm bound and is independent of the number of color states. A projected constraint symbol then gives a better selected oscillator gap than the unweighted square augmented symbol, with an explicit derivative budget.

The statements below concern the actual frozen selected charge and the scalar observation frame. They do not estimate the complete moving quadratic-slice charge or transfer an actual vector to its fast kernel. Those quantum estimates remain separate. The new arguments are fiftieth-batch derivations, pending independent review.

On the actual quadratic-frequency observation, the stronger high/low quadratic-radius information gives a usable range

$$
a\gg h^{3/640},\qquad
\text{scalar form loss}\le Ch^2a^{-40/3}=o(h^{5/3}),
\qquad
E_{v_g}^{h,s}(b)^2\ge chs\,a^{22/3}(1-P_{v_g}(b)).
$$

The exponent is a sufficient coarse power, not a proposed sharp threshold. The scalar row is exactly normalized on its retained support, and every active frozen line keeps the physical character established in the preceding note. The proof and the support restrictions are given below.

## Finite-dimensional clustering

For any finite tuple of Hermitian $m\times m$ matrices $X_i$, put

$$
\kappa=\max_{i<j}\|[X_i,X_j]\|.
\tag{1}
$$

There are commuting Hermitian matrices $Y_i$ satisfying

$$
\boxed{
\max_i\|X_i-Y_i\|\le5m^{3/2}\sqrt\kappa,
\qquad
\|Y_i\|\le\|X_i\|,
\qquad
\operatorname{Tr}Y_i^2\le\operatorname{Tr}X_i^2.
}
\tag{2}
$$

The operator-norm constant is independent of the number of matrices. This lemma is not dimension independent by itself. Its explicit power of $m$ will be combined with a controlled spectral compression. The new [binary commuting-geometry estimate](binary-global-onset.md#quantitative-commuting-geometry) uses a related quadratic pinching error in Hilbert–Schmidt norm; the present operator-norm construction splits color dimension adaptively.

If $\kappa=0$, take $Y=X$. Otherwise fix

$$
\Delta=4\sqrt{m\kappa}.
\tag{3}
$$

Start with the whole color space as a single block. On a current block of dimension $r$, stop if every compressed matrix has spectral diameter at most $(r-1)\Delta$. If this is false, some compressed matrix has two consecutive eigenvalues separated by more than $\Delta$. Split the block into the spectral subspaces below and above that gap, and pinch every current matrix by this binary decomposition. Repeat on each nonterminal child.

Every split increases the number of nonempty color blocks by one, so there are at most $m-1$ splits in the complete construction. Only ordered spectral gaps are used. On one current block let its maximum commutator norm be $\kappa_j$. If $P,Q$ are the two spectral children of the selected matrix $A$, then

$$
(PAP)(PX_iQ)-(PX_iQ)(QAQ)=P[A,X_i]Q,
\qquad \|PX_iQ\|\le\kappa_j/\Delta.
\tag{4}
$$

For completeness, shift the two separated spectra around zero and integrate $e^{-tA_+}Ce^{tA_-}$ over $t\ge0$; its norm integral is at most $\|C\|/\Delta$. This proves the Sylvester bound without a dimension-dependent inverse estimate. The operator norm of the binary off-diagonal Hermitian matrix is exactly its cross-block norm. Thus pinching changes each matrix by at most $\kappa_j/\Delta$.

The new commutator on either child has the exact quadratic error

$$
\begin{aligned}
[PX_iP,PX_lP]
&=P[X_i,X_l]P-PX_iQX_lP+PX_lQX_iP,\\
\kappa_{j+1}&\le\kappa_j+2\kappa_j^2/\Delta^2.
\end{aligned}
\tag{5}
$$

There is no term linear in the pinching error times the full matrix norm. Along any chain of at most $m-1$ splits, induction gives

$$
\kappa_j\le\kappa+\frac{j\kappa}{2m}\le\frac32\kappa.
\tag{6}
$$

Indeed the weaker inductive bound $\kappa_j\le2\kappa$ makes the increment in (5) at most $8\kappa^2/\Delta^2=\kappa/(2m)$. Every split therefore changes each full matrix by at most $2\kappa/\Delta$, and the total pinching error is at most $2m\kappa/\Delta$.

On each terminal block replace every matrix by its mean eigenvalue. All resulting matrices commute, and the final rounding error is at most $m\Delta$. Consequently

$$
\max_i\|X_i-Y_i\|
\le\frac{2m\kappa}{\Delta}+m\Delta
\le5m^{3/2}\sqrt\kappa.
\tag{7}
$$

Pinching is a contraction in both operator and Hilbert–Schmidt norms. Replacing a Hermitian block by its mean is also such a contraction. Both remaining claims in (2) hold separately for every matrix. The construction requires neither a uniform gap in the original tuple nor a simple spectrum.

## Gapped trace compression

Now let $X_1,\ldots,X_9$ have arbitrary finite dimension, with

$$
\sum_i\operatorname{Tr}X_i^2\le1,
\qquad \kappa=\max_{i<j}\|[X_i,X_j]\|.
\tag{8}
$$

There is a commuting Hermitian tuple $Y$ of the same dimension such that

$$
\boxed{
\max_i\|X_i-Y_i\|\le100\kappa^{1/8},
\qquad
\operatorname{Tr}Y_i^2\le\operatorname{Tr}X_i^2.
}
\tag{9}
$$

The large constant and small exponent are deliberately coarse. The assertion is a power modulus, not an optimal almost-commuting theorem.

Only $0<\kappa<1$ needs proof. Set $S=\sum_iX_i^2$. Given $0<t\le1$, at most $t^{-2}$ eigenvalues of $S$ lie in $[t^2,2t^2]$. This interval therefore contains an empty subinterval of length at least $t^4/2$. Place a spectral threshold in its interior, and let $P$ project onto the larger eigenvalues, with $Q=1-P$. Then

$$
\operatorname{rank}P\le t^{-2},
\qquad \|QSQ\|\le2t^2,
\qquad
\operatorname{dist}(\sigma(S|_P),\sigma(S|_Q))\ge t^4/2.
\tag{10}
$$

Endpoint eigenvalues of the empty interval can be assigned to opposite sides; the threshold itself is not an eigenvalue. If one spectral side is empty, the corresponding assertions and estimates are interpreted without a cross block.

Since $X_i^2\le S$, one has

$$
\|X_iQ\|\le\sqrt2t,
\qquad
\|X_i-PX_iP\|\le2\sqrt2t.
\tag{11}
$$

The compression commutator needs a stronger estimate than (11). The original small commutators give

$$
\|[S,X_i]\|
\le2\sum_j\|X_j\|\|[X_j,X_i]\|
\le6\kappa.
\tag{12}
$$

Use the separated spectral Sylvester inverse from (4), now for $S|_P$ and $S|_Q$. Equations (10) and (12) yield

$$
\|PX_iQ\|\le12\kappa t^{-4}.
\tag{13}
$$

Consequently the compressed matrices $A_i=PX_iP|_P$ have

$$
\|[A_i,A_j]\|
\le\kappa+288\kappa^2t^{-8}.
\tag{14}
$$

This is the key use of a spectral gap for the compression. The crude tail bound alone would give an error of order $t^2$ and would not combine with (7) at the desired power.

Choose $t=\kappa^{1/8}$. Then $\kappa^2t^{-8}=\kappa$, so the right side of (14) is at most $289\kappa$. Apply (2) in the range of $P$, then extend its commuting tuple by zero on $Q$. Equations (2), (10) and (11) give

$$
\begin{aligned}
\max_i\|X_i-Y_i\|
&\le2\sqrt2t+5t^{-3}(289\kappa)^{1/2}\\
&\le100\kappa^{1/8}.
\end{aligned}
\tag{15}
$$

Compression and the construction in (2) preserve the individual trace-square inequalities. If $\kappa=0$, take $Y=X$; if $\kappa\ge1$, the zero tuple proves (9). This completes the proof in every dimension.

Rescaling gives the version used for the color blocks. If $\sum_i\operatorname{Tr}X_i^2\le B^2$, then

$$
\boxed{
\max_i\|X_i-Y_i\|
\le100B\left(\frac\kappa{B^2}\right)^{1/8},
\qquad \operatorname{Tr}Y_i^2\le\operatorname{Tr}X_i^2.
}
\tag{16}
$$

The zero-radius case is trivial. Apply (16) separately to the two color blocks; their combined Hilbert–Schmidt radius does not increase. Neither construction has to be gauge covariant: it will be used only to prove a lower bound for a separately defined, intrinsic covariant scalar frame.

## Projected constraint symbol

Retain the exact quadratic-slice notation on the real rectangular color space $\mathcal W$:

$$
\Delta_i z=A_i z-zB_i,
\qquad L_i z=A_i z+zB_i,
\qquad
D\pi=\sum_i\Delta_i\pi_i,
\qquad Lz=\sum_iL_i z_i.
\tag{17}
$$

Assume a fixed radius bound $B\ge1$, a quadratic gap $0<\gamma\le1$, and peeled rank $k\le K$:

$$
\sum_i\operatorname{Tr}(A_i^2+B_i^2)\le B^2,
\qquad T=LD^*=DL^*\ge\gamma I.
\tag{18}
$$

The bounds $\|D\|,\|L\|\le C_B$ imply $\sigma_{\min}(D),\sigma_{\min}(L)\ge c_B\gamma$ on their nonzero singular values. Both rows are surjective. Let

$$
P_b=\operatorname{diag}(P_{\ker D},P_{\ker L})
\tag{19}
$$

on the phase space $\mathcal H=\mathcal W^9\oplus\mathcal W^9$, ordered as $(\pi,z)$. For the original frozen charge coefficient $\mathcal C_v$ from the preceding note, define the rectangular augmented map

$$
\mathcal B_v(b)u=(\mathcal C_v(b)P_bu,(1-P_b)u),
\qquad b_v(b)=\sigma_{\min}(\mathcal B_v(b)).
\tag{20}
$$

Its target is the direct sum of the fast fermion coefficient space and $\mathcal H$. The singular-value infimum is well defined although the target dimension is larger. Orthogonally splitting the domain by $P_b$ gives exactly

$$
\boxed{
b_v(b)=\min\left\{1,
\inf_{\substack{u\in\operatorname{Ran}P_b\\\|u\|=1}}
\|\mathcal C_v(b)u\|\right\}.
}
\tag{21}
$$

Thus this scalar measures the true constrained symbol directly. It does not incur a second inverse-gap loss from the unweighted constraint values $D\pi,Lz$.

For a surjective row $D$ with Moore–Penrose inverse $D^\dagger$, differentiation of its orthogonal kernel projection gives

$$
dP_{\ker D}
=-D^\dagger(dD)P_{\ker D}
-P_{\ker D}(dD)^*(D^\dagger)^*.
\tag{22}
$$

For example, differentiate $DP_{\ker D}=0$ and $P_{\ker D}^2=P_{\ker D}$; the derivative has only off-diagonal blocks, which are precisely (22). The same formula applies to $L$. The coefficient maps are linear in the background, so

$$
\|dP_b\|\le C_B\gamma^{-1}|db|_{\rm HS},
\qquad
|db_v|\le C_B\gamma^{-1}|db|_{\rm HS}.
\tag{23}
$$

There is no trace over the number of background coordinates. For two nearby block tuples at maximum matrix operator-norm distance $\epsilon$, whose connecting segment keeps half the gap, the same proof gives

$$
|b_v(b)-b_v(\widetilde b)|
\le C_B\gamma^{-1}\epsilon,
\tag{24}
$$

uniformly in $v$ and both color ranks.

## Explicit fixed-channel frame

At a commuting pair, retain the root vectors $r=a_p-b_q$ and $l=a_p+b_q$. The accepted exact Clifford identity on $r\cdot\pi=l\cdot z=0$ gives

$$
\|\mathcal C_v(\pi,z)\|^2
\ge\frac{\theta^2}{2}
\left(|\pi|^2+\frac{\gamma^2}{4B^2}|z|^2\right)
\tag{25}
$$

whenever the selected spatial direction has sine angle at least $\theta$ from every root. The root-cap counting argument in the preceding note allows

$$
\theta=c_BK^{-1/6}\gamma^{1/6}
\tag{26}
$$

with a sufficiently small constant, so that at least three quarters of spatial directions are good. In particular (21) and (25) give

$$
b_v\ge c_B\theta\gamma
\tag{27}
$$

on that set. This bound is for the constrained symbol. The unweighted square augmented symbol had the smaller lower bound of order $\theta\gamma^2$.

Let $c_*=c_B\theta\gamma$, with its constant decreased once. The commuting approximation (16), the gap stability and (24) show that the same good set has $b_v\ge4c_*$ provided

$$
\boxed{
\kappa\le c_B(\theta\gamma^2)^{8},
\qquad
\kappa=\max_{i<j}
\max\{\|[A_i,A_j]\|,\|[B_i,B_j]\|\}.
}
\tag{28}
$$

The constants absorb the fixed radius and the factor one half in the preserved quadratic gap. The sufficient approximation accuracy $\epsilon\le c_B\theta\gamma^2$ also ensures gap stability, since $\theta\gamma^2\le\gamma$ in the stated range.

Fix a reference unit spinor with $\gamma^9v_0=v_0$, and write $v_g=gv_0$ for $g\in\operatorname{Spin}(9)$. For a fixed smooth cutoff $\phi$ that is zero below one and one above two, set

$$
F_g(b)=\phi(b_{v_g}(b)/c_*),
\quad S(b)=\int F_g(b)^2\,dg,
\quad f_g(b)=F_g(b)/\sqrt{S(b)}.
\tag{29}
$$

Normalized Haar measure gives $S\ge3/4$ on (28). As in the preceding note, a scalar regularization of the denominator extends the row beyond that region if needed. On the exact region,

$$
\boxed{
\int f_g^2\,dg=1,
\qquad
\int|\nabla_bf_g|^2\,dg
\le C_B\theta^{-2}\gamma^{-4}.
}
\tag{30}
$$

Indeed the numerator derivative is at most $C_B/(\gamma c_*)$, and normalization subtracts a nonnegative scalar derivative term. Equations (19)–(20) are intrinsic under block gauge transformations and spatial rotations, so the new row has the same gauge invariance and rotation covariance as the preceding frame. No choice of a commuting approximation enters its definition.

On every active row the exact canonical phase map has minimum singular value at least $c_*$. The canonical momentum lift satisfies $|(\pi,z)|\ge|(p,t)|$ on the actual slice. The exact linear Dirac oscillator diagonalization therefore gives

$$
\boxed{
E_{v_g}^{h,s}(b)^2
\ge c_Bhs\,\theta^2\gamma^2(1-P_{v_g}(b)).
}
\tag{31}
$$

This is a gap above a unique exact zero line, not a lower bound for the averaged sixteen-charge ground energy. The evenness, full stabilizer character and existence of local equivariant sections follow from the same invertible commuting homotopy as in the preceding note: the approximation is closer than the active symbol margin, and the gap stays open. A global Berry trivialization is not asserted.

## Stronger actual spectral support

The actual [quadratic-radius observation](core-quadratic-block.md) contains more information than (18). Work on a fixed compact annulus $0<x_-\le x\le x_+$ and a bounded potential collar. Write $y=D_b+Z$, where $D_b$ denotes the block-diagonal background, to distinguish it from the constraint row $D$. The normalized spectral threshold is $t\asymp a^2$, and the gap collar has size comparable to $a^4$. The exact quadratic-radius identities are

$$
S_A=P\Bigl(\sum_i y_i^2\Bigr)P-\sum_i z_i z_i^*,
\qquad
S_B=Q\Bigl(\sum_i y_i^2\Bigr)Q-\sum_i z_i^*z_i.
\tag{32}
$$

Here $z_i$ is the rectangular block of $Z_i$, $Q=1-P$, and the physical spectral threshold is $tx^2$. The accepted force observation gives $|Z|\le Cs^{-3/2}a^{-8}$. For $sa^8\to\infty$, equations (32) and the original buffered spectral collars imply

$$
\boxed{
S_A\ge ca^2I,
\quad 0\le S_B\le Ca^2I,
\quad T\ge ca^4I,
\quad k\le Ca^{-2}.
}
\tag{33}
$$

The constants depend on the fixed annulus and cutoff profiles, but not on rank or $a$. The first inequality subtracts at most $C|Z|^2=o(a^2)$; the second loses nothing by subtracting a positive matrix. The quadratic gap loses at most $C|Z|^2=o(a^4)$. A commuting approximation of operator-norm accuracy $\epsilon=o(a^4)$ preserves all three inequalities with fixed weaker constants.

For the approximating commuting root points, put $\alpha=|a_p|$ and $\beta=|b_q|$. They obey

$$
\alpha\ge ca,
\qquad \beta\le Ca,
\qquad \alpha^2-\beta^2\ge ca^4.
\tag{34}
$$

If $\alpha\ge2Ca$, both $|a_p-b_q|$ and $|a_p+b_q|$ are at least a fixed multiple of $\alpha$, and so is $(\alpha^2-\beta^2)/|a_p+b_q|$. Otherwise $\alpha+\beta\le3Ca$, so dividing the last inequality in (34) by this upper bound gives

$$
|r|,|l|\ge ca^3,
\qquad \frac{l\cdot r}{|l|}\ge ca^3.
\tag{35}
$$

The constrained symbol bound (25) consequently improves to

$$
\|\mathcal C_v(\pi,z)\|
\ge c\theta a^3 |(\pi,z)|
\tag{36}
$$

for a direction avoiding all roots with sine margin $\theta$.

The angular count improves as well. Choose the small-bulk cutoff $\delta=c\theta a$, using the first lower bound in (34). There are at most $C/(\theta^2a^2)$ bulk joint points of norm greater than $\delta$, by the preserved trace bound. Every remaining root direction lies within a fixed fraction of $\theta$ of its small-block direction. Since the small block has at most $Ca^{-2}$ points, the total fraction of excluded caps is at most

$$
C(a^{-2}\theta^8+a^{-4}\theta^6).
\tag{37}
$$

Taking $\theta=c_1a^{2/3}$ with sufficiently small fixed $c_1$ leaves a good set of measure at least $3/4$. On that set the constrained singular floor is a fixed multiple of

$$
c_*(a)=c_2a^{11/3}.
\tag{38}
$$

For the commuting tuple, (35) also bounds the nonzero singular values of both constraint rows $D,L$ below by $ca^3$. If the commuting approximation has accuracy $\epsilon\ll a^3$, the original rows and every row on the connecting segment retain a fixed fraction of this floor. Thus (23)–(24) improve to

$$
|db_v|\le Ca^{-3}|db|_{\rm HS},
\qquad |b_v(b)-b_v(\widetilde b)|\le Ca^{-3}\epsilon.
\tag{39}
$$

In particular $\epsilon\le ca^{20/3}$ preserves the good set with margin for the profile in (29). Equation (16) therefore gives the explicit sufficient condition

$$
\boxed{\kappa\le ca^{160/3}.}
\tag{40}
$$

Because $20/3>4$, this accuracy also preserves the high/low quadratic bounds and gap used to obtain (35). There is no circular estimate of the actual row singular values: they follow by direct norm perturbation from the commuting row before differentiating its kernel projection.

Use (29) with the threshold (38). The normalized scalar row and exact selected oscillator satisfy

$$
\boxed{
\int f_g^2\,dg=1,
\qquad \int|\nabla_bf_g|^2\,dg\le Ca^{-40/3},
\qquad E_{v_g}^{h,s}(b)^2
\ge chs\,a^{22/3}(1-P_{v_g}(b)).
}
\tag{41}
$$

This uses the true constrained phase space and canonical momentum lift. There is no additional inverse-gap factor in the lower bound for the oscillator.

## Scalar pullback without a pinching loss

A direct ambient derivative of $D_b=\operatorname{pinch}_{P(y)}y$ would cost $Ca^{-4}$. The scalar row is gauge invariant, so its derivative can instead be computed in a moving color trivialization. This removes that extra power on the actual force-width support.

Along a configuration curve choose a Kato unitary $U$ taking a fixed reference projection to $P(y)$, with

$$
K=\dot U U^*=[\dot P,P].
\tag{42}
$$

The generator is off diagonal relative to $P$. In the fixed reference blocks, let $b=\operatorname{pinch}(U^*yU)$ and let $z$ be the off-diagonal part. Then

$$
\dot b
=\operatorname{pinch}\bigl(U^*\dot yU+[z,U^*KU]\bigr).
\tag{43}
$$

The term $[b,U^*KU]$ is off diagonal and disappears under pinching. The original quadratic spectral projector satisfies $|\dot P|_{\rm HS}\le Ca^{-4}|\dot y|_{\rm HS}$ on the fixed annulus. Consequently

$$
|\dot b|_{\rm HS}
\le C(1+|Z|a^{-4})|\dot y|_{\rm HS}
\le C(1+s^{-3/2}a^{-12})|\dot y|_{\rm HS}.
\tag{44}
$$

Since $s^{-3/2}a^{-12}=(sa^8)^{-3/2}=o(1)$, the scalar derivative bound in (41) pulls back with a uniform factor:

$$
\boxed{\int|\nabla_y f_g(b(y))|^2\,dg\le Ca^{-40/3}.}
\tag{45}
$$

The color transformation does not relabel the spinor parameter. Gauge invariance makes the scalar value independent of the chosen Kato lift or its block-diagonal gauge. Equation (45) concerns only the scalar frame. It is not a bound for a Gaussian-line derivative, the fermionic projector, or the complete moving charge.

## Shrinking frequency threshold

On the bounded actual potential collar, the background curvature obeys the accepted estimate

$$
\kappa\le C(s^{-1}+s^{-3}a^{-16}).
\tag{46}
$$

Use $h=(N^2-1)^{-1}$ and $s=\sqrt{(N^2-1)/N}\asymp h^{-1/4}$. The condition (40) follows for all sufficiently large $N$ if

$$
\boxed{a\gg h^{3/640}.}
\tag{47}
$$

Here $a\gg h^\alpha$ means $a/h^\alpha\to\infty$. The first term in (46) requires precisely the sufficient range in (47); the second only requires $a\gg h^{9/832}$. The already-present force-width condition $a\gg h^{1/32}$ is weaker than (47).

Scalar IMS and (45) give an additional form cost $Ch^2a^{-40/3}$. The original quadratic-threshold derivative cost $Ch^2a^{-8}$ and high-frequency cutoff cost $Ch^2a^{-2}$ are dominated by it for small $a$. The original observation retains its exponentially small error. Thus the total scalar refinement has

$$
\boxed{
\text{form loss}\le Ch^2a^{-40/3}+\text{accepted exponential error}
=o(h^{5/3})
}
\tag{48}
$$

under (47). In fact the polynomial term alone only requires $a\gg h^{1/40}$. The frozen selected gap $hs\,a^{22/3}$ also dominates the mass scale $h^{5/3}$, since that comparison only requires $a\gg h^{1/8}$.

Every actual statement uses a fixed compact annulus, a fixed bounded-potential collar, and the slightly enlarged gap and force collars with fixed numerical margins. The estimates above hold with weaker fixed constants on those open supports. The rows $D,L$ and their kernel projections are needed only there, where their nonzero singular values are at least $ca^3$. The original observation multipliers vanish before leaving these domains. The normalized-row regularization from the preceding note therefore suffices for localization; no new global cutoff across a closing constraint gap is introduced. Weak scalar first derivatives suffice.

## Scope and next estimate

Equations (9) and (16) replace the previous compactness-only commuting approximation by a proved power modulus. The projected constraint scalar improves the selected gap. The actual high/low quadratic support and the Kato scalar pullback then give (41), (45) and (47)–(48), with constants independent of the large rank.

The row preserves the original physical symmetry sectors by gauge invariance and Spin(9) covariance of its Haar parameter. Each active frozen kernel is a single even line, central-torus neutral and trivial under its full color stabilizer. The corresponding projectors are covariant, and equivariant normalized sections exist locally near each color orbit. No trivial spatial-stabilizer character, global Berry section or uniform gauge-chart radius is supplied.

The power in (47) is very small. It establishes a shrinking-threshold regime but does not reach the diffuse scale $a\asymp N^{-1/2}$. The actual frozen gap and scalar IMS budget do not control the complete moving density, frame, Gauss terms or fast-complement response. The companion [actual capture theorem](core-quadratic-capture.md) handles those terms for norm capture at fixed $a$, using its modified selected line and graph Spin rotation. Its constants have not been extended uniformly to the shrinking range (47). A positive lower bound for the observed norm, canonical mass-order child energy and a global count remain separate. No exact spectral atom or massive-window exclusion follows from this scalar and frozen-operator result.

## Fifty-first-batch continuation

The [collective commuting-modulus theorem](core-quadratic-commuting-modulus.md) improves the nine-matrix power to $64/383$, preserving traces and individual Hilbert–Schmidt bounds. With the same actual support and scalar pullback, the sufficient range becomes $a\gg h^{12/1915}$; the scalar cost and selected gap above are unchanged. A separate explicit signature obstruction rules out a general approximation power greater than $1/4$. The [canonical slow-transfer theorem](core-quadratic-slow-transfer.md) supplies a global equivariant vacuum phase on each active selected channel and actual slow energy at order $N^{-2}$, still at fixed $a$. Neither continuation supplies shrinking-threshold moving capture or mass-order transfer.
