# Scalar continuity of the original cut current

## Result and scope

The remaining first-cut current is continuous under a small bounded change of its scalar coefficient in a stronger sense than its defining first-derivative pairing suggests. A charge integration identity estimates that change by the scalar amplitude, the actual one-power weighted source, and one bounded dilation derivative. It does not differentiate a source or require a positive radius moment. Consequently the collision Hessian can be removed from an auxiliary coefficient calculation, with an explicit perturbative error, while retaining every original cut, fast map, suffix, terminal component and synthesized coefficient.

With the original $0<\tau<1/4$, let $\xi_{c,\tau}$ be exactly the canonical synthesis of [Actual transport of the angular row](stopped-angular-transport.md), equation (19). There are smooth gauge-invariant auxiliary coefficients $p_c^{\varepsilon}$, obtained from the original $p_c$ before restriction to its actual terminal embedding, such that

$$
\boxed{
\left|\mathcal J_{{\rm cut},k}(\tau)
-\frac q{16}\sum_{\alpha,c}
\operatorname{Re}\left\langle
c_\alpha(dp_c^{\varepsilon})\xi_{c,\tau}\Gamma_\alpha,
F_c\xi_{c,\tau}\right\rangle\right|
\le P_N\left(
\varepsilon\tau^{-5/4}q^2
+\frac q{\varepsilon\tau^{3/2}R}
\right)M^2.
}
\tag{1}
$$

The auxiliary coefficient is not used to construct an analysis partition, a fast map, a source or a new coefficient vector. All of those remain the original objects. Equation (1), rather than an identification of different canonical products, is the justification for the scalar comparison.

In particular, put $\varepsilon=\tau^{3/2}$ and combine (1) with [Current of the later Clifford transport](stopped-clifford-transport.md). Then

$$
\boxed{
\mathcal J_{{\rm ang},k}
=\frac q{16}\sum_{\alpha,c}
\operatorname{Re}\left\langle
c_\alpha(dp_c^{\tau^{3/2}})\xi_{c,\tau}\Gamma_\alpha,
F_c\xi_{c,\tau}\right\rangle
+O\!\left(P_N\left[\tau^{1/4}q^2+\frac q{\tau^3R}\right]M^2\right).
}
\tag{2}
$$

Every coefficient in the retained principal form has the ordinary bound $|D^2p_c^{\tau^{3/2}}|\le P_N\tau^{-3}r^{-2}$, including across crossings of eigenvalues in different retained blocks. Thus a cubic coefficient derivative produced by the local stopped-charge factorization has an inverse-radius bound whenever that factorization actually applies to the principal form.

Equation (2) does not supply the missing reduction of its complete stopped/free principal form to favorable stopped energy. In particular, its two derivative components are still present, and the actual compatibility between distinct cuts has not been proved or replaced. The original finite-mass point-spectrum question remains unresolved.

This is a forty-first-batch derivation, pending independent review. The entry was reread in full. The unchanged inputs are the actual synthesis and first-derivative bounds in the thirty-ninth-batch note, the completed fortieth-batch current estimate, and the one-power canonical source in [Recursive eigenstate source](recursive-eigenstate-source.md). No unchanged earlier proof is independently rechecked here.

## Weighted source of the existing synthesis

Suppress the insertion index. The original actual terminal row satisfies

$$
T_{\alpha,c}\eta_{c\nu}
=q\eta_{c\nu}\Gamma_\alpha+g_{\alpha,c\nu},
\qquad
\|\Omega g\|_{\rm rms}\le P_NM.
\tag{3}
$$

This is the canonical source obtained by moving the established weight-one correction into the recursive equation. It is stronger than the unweighted specialization displayed in equation (21) of the transport note and is already used for the intermediate synthesis in the fortieth-batch argument.

The original synthesis row $m_{c\nu}=b_\tau(p_c)a_{c\nu}$ satisfies

$$
\|m_c\|_{\ell^2(\nu)}\le\tau^{-1/2},
\qquad
\|\Omega\,dm_c\|_{\ell^2(\nu)}\le P_N\tau^{-3/4}.
\tag{4}
$$

Applying the scalar charge product rule directly to $\xi_{c,\tau}=\sum_\nu m_{c\nu}\eta_{c\nu}$ gives

$$
\boxed{
T_{\alpha,c}\xi_{c,\tau}
=q\xi_{c,\tau}\Gamma_\alpha+g_{\tau,\alpha,c},
\quad
U:=\|\xi_\tau\|\le\tau^{-1/2}M,
\quad
G:=\|\Omega g_\tau\|_{\rm rms}\le P_N\tau^{-3/4}M.
}
\tag{5}
$$

All norms include the unchanged actual component sum. The canonical graded energy decomposition, which retains every interacting factor, implies

$$
E:=E_{\rm free}[\xi_\tau]^{1/2}
\le qU+G/R,
\qquad
V:=\|\Omega^{-1}F\xi_\tau\|
\le C(E+NU/R).
\tag{6}
$$

No ordinary gradient of an interacting child is estimated in (6).

## A scalar current identity

Work first on one actual terminal product. Write $T_\alpha\xi=q\xi\Gamma_\alpha+g_\alpha$, let $F$ be its unchanged descendant-free dilation, and put $D_\alpha=T_{\alpha,{\rm desc\,free}}$. The conventions are

$$
[T_\alpha,F]=-iD_\alpha,
\qquad
[T_\alpha,d]=-ic_\alpha(dd),
\qquad
F(d\xi)=dF\xi-iZ_d\xi,
\quad Z_d=z\cdot d_zd.
\tag{7}
$$

Here $d$ is any real bounded locally Lipschitz scalar multiplier, and $dd$ denotes its differential. Assume $|\Omega\,dd|$ and $|Z_d|$ are bounded on the relevant support. Define

$$
\mathcal I[d]
=\frac q{16}\sum_\alpha
\operatorname{Re}\langle c_\alpha(dd)\xi\Gamma_\alpha,F\xi\rangle.
\tag{8}
$$

The pairing in (8) uses weights one and minus one. Set $K=d\xi$. The product rule gives the exact identity

$$
c_\alpha(dd)\xi
=i(T_\alpha K-qK\Gamma_\alpha-dg_\alpha).
\tag{9}
$$

Move $T_\alpha$ across the pairing in (8), use (7), and cancel the two $q$ terms. Moving $F$ in the remaining source pairing onto $d\xi$ gives, with the inner product linear in its second slot,

$$
\boxed{
\frac{\mathcal I[d]}q
=-\frac1{16}\sum_\alpha\operatorname{Re}
\langle d\xi\Gamma_\alpha,D_\alpha\xi\rangle
-\frac2{16}\sum_\alpha\operatorname{Im}
\langle dg_\alpha\Gamma_\alpha,F\xi\rangle
+\frac1{16}\sum_\alpha\operatorname{Re}
\langle Z_d\xi\Gamma_\alpha,g_\alpha\rangle.
}
\tag{10}
$$

In particular, if $\|d\|_\infty\le a$ and $\|Z_d\|_\infty\le L$, then

$$
\boxed{
|\mathcal I[d]|
\le q\left(aUE+2aGV+\frac L RUG\right).
}
\tag{11}
$$

The same estimate holds for the original component direct sum by Cauchy--Schwarz. Its constants do not count dyadic decorations. The derivative of $d$ only enters the last term through its dilation derivative. Thus a small scalar amplitude is useful even if its first derivative is not small near a collision.

For the domain justification, first multiply $\xi$ by a bounded common physical radial cutoff $\theta(\Omega/A)$. Its new source is $\theta g+[T,\theta]\xi$. The extra source tends to zero in the one-power weighted norm: $\Omega|d\theta(\Omega/A)|$ is uniformly bounded and is supported in the escaping annulus. On a fixed compact radial set, $d\xi$ lies in the complete canonical graph, $F(d\xi)$ lies in $L^2$ by (7), and integration by parts is valid after physical-core approximation. Lipschitz multipliers are reached using ordinary local scalar approximation; only bounded first derivatives occur. Finally (6), boundedness of $\Omega dd$, and the weighted source estimates pass each term of (8) and (10) to the limit. The derivative of the radial cutoff inside $F\xi$ is harmless after multiplication by $\Omega^{-1}$. This argument needs neither $\Omega\xi\in L^2$ nor a derivative of $g$.

## Auxiliary coefficient on the original ancestor

Let $p_{e,h}(x)$ be the original fixed-cut square-sum on the marked ancestor, before restriction to any suffix product. Its Cartesian dimension is $D=9(n^2-1)$, its radius is $r=|x|$, and the existing scalar estimates imply

$$
0\le p_{e,h}\le1,
\qquad
|dp_{e,h}|\le P_N/r
\quad\text{almost everywhere on }r>0.
\tag{12}
$$

For $0<\varepsilon<1/4$ and a standard Gaussian vector $Z\in\mathbb R^D$, define only the following auxiliary multiplication coefficient:

$$
\boxed{
p_{e,h}^{\varepsilon}(x)
=\mathbb E\left[p_{e,h}
\left(x+\frac{\varepsilon|x|}{\sqrt D}Z\right)\right],
\qquad x\ne0.
}
\tag{13}
$$

The value assigned to $p$ at the origin does not affect the integral. The Gaussian kernel is smooth for $r>0$, so (13) is smooth there. The original gauge action is orthogonal on the ancestor Cartesian space; isotropy of $Z$ therefore proves gauge invariance. Positive homogeneity of degree zero is also preserved. These properties are established before choosing a cut-dependent terminal embedding.

For completeness, the amplitude estimate follows by separating $|\varepsilon rZ/\sqrt D|\le r/2$ from its complement. On the first event, (12) along the joining segment gives a difference at most $P_N\varepsilon|Z|/\sqrt D$. On the second event, the difference is at most one and the probability is at most $4\varepsilon^2$. Thus

$$
\|p_{e,h}-p_{e,h}^{\varepsilon}\|_\infty
\le P_N\varepsilon.
\tag{14}
$$

Differentiating the Gaussian kernel, including its scale $\varepsilon r/\sqrt D$, gives

$$
\boxed{
|dp_{e,h}^{\varepsilon}|
\le\frac{P_N}{\varepsilon r},
\qquad
|D^2p_{e,h}^{\varepsilon}|
\le\frac{P_N}{\varepsilon^2r^2}.
}
\tag{15}
$$

For example, the first logarithmic derivative of that kernel is $Z_i/\sigma+(|Z|^2-D)x_i/r^2$, where $\sigma=\varepsilon r/\sqrt D$. Its Gaussian $L^1$ norm is polynomial in $D$ times $(\varepsilon r)^{-1}$; a second differentiation has the corresponding polynomial bound times $(\varepsilon r)^{-2}$. Thus (15) introduces no exponential dimension constant.

For each original cut and unchanged suffix component use precisely its old isometric embedding $E_c$ and define

$$
p_c^{\varepsilon}=p_{e,h}^{\varepsilon}\circ E_c,
\qquad
d_c=p_c-p_c^{\varepsilon}.
\tag{16}
$$

This step identifies no distinct cuts or products. Restriction by $E_c$ preserves the derivative bounds. On the actual coefficient support, the original marked radius obeys $r\ge c\delta\Omega$, so

$$
\|d_c\|_\infty\le P_N\varepsilon,
\qquad
|\Omega\,dd_c|+|z_c\cdot d_{z_c}d_c|
\le P_N\varepsilon^{-1}.
\tag{17}
$$

As in the original synthesis argument, smooth extensions near the marked origin may be chosen without altering the actual vectors. The support needed here is that of the original $\xi_{c,\tau}$ and its source; it is not inferred from the auxiliary coefficient.

Apply (11) with (5)--(6) and (17). The terms proportional to the scalar amplitude contribute at most $P_N\varepsilon\tau^{-5/4}q^2M^2$ and $P_Nq\varepsilon\tau^{-3/2}R^{-1}M^2$. The dilation-derivative term is bounded by $P_Nq\varepsilon^{-1}\tau^{-5/4}R^{-1}M^2$. Enlarging the second term proves (1). The completed later-current theorem then gives (2).

## Consequence for the local cubic term

On each unchanged terminal product write the marked variables as $(y_c,z_c)$, with $y_c$ stopped and $z_c$ descendant free. The retained coefficient in (2) still has the exact decomposition

$$
c_\alpha(dp_c^{\varepsilon})
=c_\alpha(d_{y_c}p_c^{\varepsilon})
+c_\alpha(d_{z_c}p_c^{\varepsilon}).
\tag{18}
$$

If a justified principal-form reduction produces the stopped directional symbol in [Algebra of the stopped angular form](stopped-angular-factor.md) with $v=\nabla_y p_c^{\varepsilon}$, then (15) and $|y_c|\le r$ give

$$
|y_c||v|\le P_N\varepsilon^{-1},
\qquad
|v|+|y_c||\nabla_yv|
\le P_N\varepsilon^{-2}r^{-1}.
\tag{19}
$$

The exact sixteen-charge potential cancellation of that note therefore has a cubic remainder bounded by $P_N/(\varepsilon^2\Omega)$. Its contribution on the existing coefficient is at most $P_Nq\varepsilon^{-2}\tau^{-1}R^{-1}M^2$. At $\varepsilon=\tau^{3/2}$ this is $P_Nq\tau^{-4}R^{-1}M^2$, a polynomial floor cost. The commutator term, when applicable, has the ordinary Young bound by a small multiple of $q^2\|\xi_\tau\|^2$ plus a polynomial multiple of $E_{\rm stop}[\xi_\tau]$. The original comparison of that stopped energy with the actual $\eta$ row remains available.

This is a conditional application of the existing local factorization, not a factorization of (2). In particular, the original $F_c$ differentiates descendant-free variables, and a stopped-charge commutator alone cannot produce that principal derivative. Neither auxiliary smoothing nor (10) changes this fact.

## Remaining compatibility

The original fixed-cut weights retain their exact relation

$$
p_h=\omega_e^2\left(\prod_{i<h}q_i\right)(1-q_h),
\qquad q_i=u_0(g_i/s)^2.
\tag{20}
$$

The collision coefficient identity already proved for this family requires comparison of the actual cut-dependent operator coefficients, not only the scalar identity $\sum_{e,h}p_{e,h}=1$. The new estimate does not claim that those coefficients agree, or that their suffixes define a common canonical product. The auxiliary coefficients in (13) also do not acquire any such operator compatibility merely by being smooth.

What has changed is the analytic obligation: collision Hessian cancellation is no longer necessary in a cut-by-cut auxiliary calculation, because its current discrepancy from the original scalar is controlled by (1). The next substantive requirement is a stopped/free principal-form reduction on the actual coefficient range, with its original cross-cut compatibility. Establishing that reduction would make (19) usable. Without it, the retained principal current in (2) still has no proved favorable stopped-energy bound.

## Forty-second-batch continuation

The [forty-second-batch principal-current theorem](stopped-free-principal-current.md) uses this exact auxiliary smoothing and closes the stopped/free reduction on the actual coefficient range. It proves the preserved Glaeser bound, transports a bounded full-position Clifford factor back to the original ancestor, localizes the actual copied discard by the original scalar row and controls the mixed free derivative by an exact anticommutation identity. Its favorable angular estimate retains actual stopped energy with a polynomial coefficient.
