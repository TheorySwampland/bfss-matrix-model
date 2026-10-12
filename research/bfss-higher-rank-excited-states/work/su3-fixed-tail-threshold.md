# SU(3) fixed-tail threshold

Date: 2026-10-12. Status: new leading asymptotic of the actual integral ordinary-sector essential threshold, including either prescribed color-conjugation sign, combining the actual SU(2) oscillator estimate and a finite branching calculation. The result has not been independently reviewed and does not establish a subthreshold SU(3) state.

## Result

Let

$$
\lambda=(n,b,m,r),\qquad n\ge b\longrightarrow\infty,
\qquad m>4,\quad 0\le r\le m,
$$

be integral ordinary Spin(9) highest weights with fixed $m,r$. Put

$$
p_* = \left\lceil\frac{m+r-4}{2}\right\rceil.
\tag{1}
$$

For the coupling-one normalization used throughout this unit, the actual threshold satisfies

$$
\boxed{
\tau_\lambda
=\inf\sigma_{\mathrm{ess}}(H_{3,\lambda})
=3p_*^{2/3}b^{2/3}+o(b^{2/3}).
}
\tag{2}
$$

The error is uniform in $n\ge b$; no positive lower bound on $n-b$ is needed. The explicit accessible-channel upper bound is

$$
\tau_\lambda\le 3p_*^{2/3}b^{2/3}+O(b^{-1/3}).
\tag{3}
$$

The identification with the actual essential bottom is [SU(3) exterior threshold](su3-exterior-threshold.md). The lower and upper actual SU(2) estimates are proved in [SU(2) fixed-tail oscillator asymptotic](su2-fixed-tail-oscillator-asymptotic.md). The finite representation and physical normalizer input is developed in [SU(2) fixed-tail channel branch](su2-fixed-tail-channel-branch.md). These statements concern ordinary rotation types; neither a superspin restriction nor a prescribed conjugation sign is silently added to (2).

## Exact finite occupation

At an SU(2) rank-one point $X=yT_3$, the trace-normalized root separation is $\sqrt2|y|$. A fast bosonic or fermionic creation raises the energy by $\sqrt2|y|$. There are charge-positive creators in $8_v\oplus8_s$ and charge-negative creators in $8_v\oplus8_c$, where the two spinor names can be interchanged. Physical residual $U(1)$ neutrality forces equal numbers of the two charges. Consequently a neutral level is $N=2p$, with Spin(8) fiber

$$
\begin{aligned}
K_p&=A_p^s\otimes A_p^c,\\
A_p^s&=\bigoplus_{j=0}^{\min(8,p)}
\operatorname{Sym}^{p-j}(8_v)\otimes\Lambda^j(8_s),
\end{aligned}
\tag{4}
$$

and the analogous formula for $A_p^c$. The fast vacuum is a Spin(8) singlet. In particular, $K_1$ has the same Spin(8) character as the single Cartan Clifford module $F_{16}$.

The $2+1$ channel has two slow vectors: the internal Cartan direction and the outer center direction. At an independent pair their connected spatial stabilizer is Spin(7). Its finite fiber at neutral level $2p$ is

$$
\mathcal E_p=
F_{16}^{\otimes2}\big|_{\operatorname{Spin}(7)}
\otimes K_p\big|_{\operatorname{Spin}(7)}.
\tag{5}
$$

For a Spin(7) highest weight $\sigma=(\sigma_1,\sigma_2,\sigma_3)$ occurring in $V_\lambda$ at this stabilizer, orthogonal interlacing gives

$$
\sigma_1\ge m,\qquad\sigma_2\ge r.
\tag{6}
$$

Every weight of either slow Clifford factor has first-two-coordinate sum at most two. A transverse vector creator restricts to $7\oplus1$, and a fast spinor creator restricts to the Spin(7) spinor; either has that weight functional at most one. Therefore every highest weight of (5) obeys

$$
\sigma_1+\sigma_2\le 4+2p.
\tag{7}
$$

Equations (6)–(7) exclude every level $p<p_*$.

Conversely, let $V=\mathbb C^7$. The bosonic part of $K_p$ contains $\operatorname{Sym}^pV\otimes\operatorname{Sym}^pV$. Each slow $44$ contains the traceless symmetric square of $V$ and a copy of $V$. If $m+r$ is even, use the two symmetric-square factors; if $m+r$ is odd, use one symmetric square and one vector. The resulting polynomial degree is respectively

$$
2p_*+4=m+r,
\qquad 2p_*+3=m+r.
$$

The product of symmetric powers contains the two-row GL(7) representation $(m,r)$: its Young diagram dominates the sorted degree composition $(p_*,p_*,2,2)$ or $(p_*,p_*,2,1)$, since $m\ge p_*$ and $m>4$. This is the elementary Pieri criterion. Its highest traceless component is the Spin(7) type $(m,r,0)$. Removing traces from the symmetric-square factors cannot remove this top-total-degree component. Thus (5) contains a stabilizer type admitted by $\lambda$ already at $p=p_*$.

## Channel label and physical reflection

The finite stabilizer occurrence can be realized with an internal Spin(9) label

$$
\mu_1=b+O(1),\qquad
\mu_2,\mu_3,\mu_4=O_{m,r}(1).
\tag{8}
$$

The stable branching construction in the companion note gives $|\mu_1-b|\le3$. It first couples the outer finite Clifford factor into an intermediate label $\eta$ within two units of $\lambda$, then interlaces a finite Spin(8) fiber label with an internal label whose first row is $\eta_2$. A possible increase by one imposes the physical normalizer parity. The scalar spherical-harmonic coupling remains valid at $n=b$.

There is also a direct explanation for why the internal gauge reflection does not raise $p$. It sends $y\mapsto-y$ and fixes the outer vector $z$. The scalar $y\cdot z$ is Spin(9)-invariant, is odd under this reflection, and preserves fast occupation. Multiplication by it switches the two reflection extensions and changes a separate internal harmonic degree by at most one. This argument concerns the internal physical gauge identification. Global color conjugation sends both $y$ and $z$ to their negatives, so $y\cdot z$ is even under that separate involution; it does not establish both global conjugation signs.

## Actual lower and upper bound

The actual exterior threshold is the infimum of $e_2(\mu)$ over the internal labels admitted by the outer scalar channel. Every such label has $\mu_1\ge b-2$. If one of these internal labels admitted a neutral principal oscillator level below $2p_*$, coupling that level to its allowed outer factor would contradict (6)–(7). Hence the entire admitted internal direct sum has no level below $2p_*$.

The uniform actual lower estimate (7) of [the SU(2) oscillator asymptotic](su2-fixed-tail-oscillator-asymptotic.md) therefore gives

$$
\tau_\lambda\ge[3p_*^{2/3}-o(1)]b^{2/3}.
\tag{9}
$$

This lower bound does not restrict the minimizing internal label to a compact angular window. It includes arbitrarily large internal first rows and lower tails, and the entire continuous internal spectrum.

For the matching upper bound, take the physical level-$2p_*$ channel from (8). The actual SU(2) trial of the companion note has energy

$$
e_2(\mu)\le
\min_{R>0}\left\{\frac{\mu_1^2}{2R^2}
+2\sqrt2p_*R\right\}+O(b^{-1/3})
=3p_*^{2/3}\mu_1^{2/3}+O(b^{-1/3}).
\tag{10}
$$

Since $\mu_1=b+O(1)$, this proves (3). Equations (9)–(10) prove (2).

## Scope

For example, $m=5,r=0$ and $m=5,r=1$ both give the ordinary threshold coefficient $3$, while $m=5,r=2$ gives $3\,2^{2/3}$. These are exact leading coefficients of the actual threshold, rather than the classical homogeneous comparator plus an error of the same order.

The signed refinement below supplies the separate finite extension calculation. Its scope remains integral ordinary highest weights. No half-integral or superspin extension is asserted here.

## Signed threshold

Use the unit's canonical color-conjugation lift, with its scalar fast vacuum phase fixed as in [SU(3) Cartan fast cost](su3-cartan-fast-cost.md), and let $\chi\in\{+1,-1\}$. Define

$$
p_{\lambda,\chi}=
\begin{cases}
p_*+1,&r=0,\ m\text{ even},\ \chi=-(-1)^{n+b},\\
p_*,&\text{otherwise}.
\end{cases}
\tag{11}
$$

Then, on every subsequence with the indicated sign and parity,

$$
\boxed{
\tau_{\lambda,\chi}
=3p_{\lambda,\chi}^{2/3}b^{2/3}+o(b^{2/3}),
\qquad
\tau_{\lambda,\chi}
\le3p_{\lambda,\chi}^{2/3}b^{2/3}+O(b^{-1/3}).
}
\tag{12}
$$

The actual threshold identification uses the same exterior argument on the closed $\chi$ eigenspace: scalar contractions, invariant partitions, and channel lifts commute with color conjugation. We prove the exact finite minimum in (11) next.

At the two-vector stabilizer, a fast pair of symmetric powers has the two-row component $(2p-q,q)$, $0\le q\le p$, with exchange sign $(-1)^q$. The two slow symmetric-square factors have components $(4-j,j)$, $j=0,1,2$, with positive intrinsic sign. For the saturated even case $m+r=2p+4$, the target $(m,r)$ occurs when

$$
r=q+j+t,\qquad
0\le t\le\min(2p-2q,4-2j).
\tag{13}
$$

This is the GL(2) Clebsch–Gordan rule; the corresponding top-degree Spin(7) occurrence survives trace removal. If $r\ge1$, two choices of opposite $q$ parity are available:

| Range | First $(q,j,t)$ | Second $(q,j,t)$ |
|---|---|---|
| $1\le r\le p$ | $(r,0,0)$ | $(r-1,1,0)$ |
| $r=p+1$ | $(p,1,0)$ | $(p-1,2,0)$ |
| $r=p+2$ | $(p,2,0)$ | $(p-1,1,2)$ |

Thus both conjugation signs occur at $p=p_*$ whenever $r\ge1$ and $m+r$ is even.

For the odd case $m+r=2p+3$, use a symmetric-square slow factor and a vector slow factor. The vector has two embeddings of opposite conjugation sign and the same physical reflection sign. On the independent-pair locus, put

$$
\widehat y=\frac y{|y|},\qquad
\widehat z_\perp=
\frac{z-(z\cdot\widehat y)\widehat y}
{|z-(z\cdot\widehat y)\widehat y|},\qquad
u\perp y,z.
$$

The two Spin(9)-equivariant embeddings are

$$
i_{44}(u)=\widehat y\odot u,
\qquad
i_{84}(u)=\widehat y\wedge\widehat z_\perp\wedge u.
\tag{14}
$$

Both $44$ and $84$ have even slow Clifford chirality. Under global $C:(y,z)\mapsto(-y,-z)$, their embedding signs are respectively $-$ and $+$; under physical $W:(y,z)\mapsto(-y,z)$ they are both $-$. Replacing $i_{44}$ by $i_{84}$ therefore flips the actual $C$ sign while preserving the physical normalizer condition. This is an identity of equivariant bundles, so the common fast-line phase cancels. A smooth Gram-invariant cutoff can keep the construction away from dependent pairs without changing any symmetry.

The product of a slow symmetric square and vector contains $(3,0)$ and $(2,1)$. If $r\le p$, take fast $q=r$ and slow $(3,0)$; if $r=p+1$, take fast $q=p$ and slow $(2,1)$. These cover every dominant odd target. The two embeddings (14) consequently supply both signs at $p=p_*$.

For $r=0$, $m$ even, the identity $m=2p_*+4$ saturates the first-weight bound. Each fast creator must be the highest vector boson, and both slow factors must be the highest first-weight vector of $44$. This top-weight fiber is one dimensional, has positive fast exchange sign, and has global sign

$$
\chi_{\mathrm{sat}}=(-1)^{n+b}
\tag{15}
$$

under the canonical lift. The phase and the two-frame sign relation are fixed in [the Cartan fast-cost calculation](su3-cartan-fast-cost.md). Thus the opposite sign cannot occur at level $2p_*$.

At level $2(p_*+1)=m-2$, take the highest symmetric fast component and two slow vector components. Their Cartan product has first weight $(m-2)+1+1=m$. The choices $i_{44}\otimes i_{44}$ and $i_{44}\otimes i_{84}$ have opposite global signs and the same physical reflection condition, so the absent sign occurs at $p_*+1$. Neutrality excludes an intermediate level. This proves (11).

For a prescribed sign, replace $p_*$ by this exact finite minimum in the actual lower and upper argument. The stable internal-label construction preserves the sign: physical Weyl repair uses the $C$-even scalar $y\cdot z$, and a bounded same-parity adjustment of the internal first row preserves the finite extension. Hence the uniform actual lower estimate and the actual upper trial prove (12), uniformly in $n\ge b$.

For the saturated family $r=0$, $m$ even, one sign has coefficient $3p_*^{2/3}$ and the other has coefficient $3(p_*+1)^{2/3}$. Every other integral fixed-tail family with $m>4$ has the same coefficient for both signs. These are threshold statements; binding still requires a trial with strictly smaller actual energy.
