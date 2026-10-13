# Stopped and free principal current

## Result and scope

The smooth auxiliary first-cut current can be reduced to stopped canonical energy on the actual synthesized coefficient range. Two mechanisms are used. A mixed anticommutation identity handles the descendant-free directional part of the stopped-position form. The common-position part is factored into a bounded Clifford multiplier; that multiplier transports through the original fast maps, and its original cut sum cancels after localization with the original scalar row and copied discard. No distinct canonical products are identified.

Write $E_{{\rm stop},k}^{\eta}$ for the stopped energy of the actual terminal row $(\eta_{c\nu})$ descending from the marked insertion. For $0<\tau<1/4$, $0<\mu\le1$, and the existing polynomial floors, enlarged to include $R\ge q^{-1}$, the resulting estimate is

$$
\boxed{
|\mathcal J_{{\rm ang},k}|
\le \left(\mu+P_N\tau^{1/4}\right)q^2M^2
+\frac{P_N}{\mu\tau^2}E_{{\rm stop},k}^{\eta}
+\frac{P_Nq}{\mu\tau^5R}M^2.
}
\tag{1}
$$

Here $P_N$ is an enlarged polynomial in $N,\delta^{-1}$ with the original fixed-profile and massive-band constants. Thus the angular current has the favorable small-energy-plus-stopped-energy form needed in the descendant-current argument. Summing the original insertion labels costs only a polynomial factor, since their marked stopped energies sum to at most $N E_{m stop}$.

This is a forty-second-batch derivation, pending independent review. The entry was reread in full. The accepted [scalar continuity theorem](stopped-cut-current.md), [actual angular transport](stopped-angular-transport.md), [later Clifford-current estimate](stopped-clifford-transport.md), and [local sixteen-charge factorization](stopped-angular-factor.md) are used unchanged. The actual copied discard is the one recorded in [Domain of the actual angular current](stopped-angular-domain.md), equation (26). This note does not itself perform the final stopped-propagation argument or conclude the original spectral question.

## Actual coefficient and notation

For the unchanged first cut $c=(e,h)$, with all its actual suffix components retained, put

$$
P_c=H_c\Gamma_c,
\quad w=\rho u,
\quad \eta_{c\nu}=P_ca_{c\nu}w,
\quad \xi_c=P_cw,
\quad \xi_{c,\tau}=b_\tau(p_c^f)\sum_\nu a_{c\nu}^f\eta_{c\nu}.
\tag{2}
$$

The superscript $f$ means evaluation on that component's original terminal embedding. It is not an identification between cuts. Before restriction, $p_c=\sum_\nu a_{c\nu}^2$ is the original ancestor scalar. Throughout this note $p_c^\varepsilon$ is exactly the Gaussian auxiliary coefficient of the scalar-continuity theorem, restricted by the same embedding when it appears on an output product.

The accepted estimates, with component sums understood, are

$$
\begin{aligned}
T_{\alpha,c}\xi_{c,\tau}
&=q\xi_{c,\tau}\Gamma_\alpha+g_{\tau,\alpha,c},\\
U:=\|\xi_\tau\|&\le\tau^{-1/2}M,
&G:=\|\Omega g_\tau\|_{\rm rms}&\le P_N\tau^{-3/4}M,\\
s^2:=E_{m stop}[\xi_\tau]
&\le2\tau^{-1}E_{{\rm stop},k}^{\eta}
+P_N\tau^{-3/2}R^{-2}M^2,\\
e:=E_{{\rm free},z}[\xi_\tau]^{1/2}
&\le qU+G/R,
&s&\le qU+G/R.
\end{aligned}
\tag{3}
$$

Here $z$ consists of exactly the marked descendant-free centers dilated by the original $F_c$. Every stopped interacting factor remains in $s$. The full marked surviving position is $x=(y,z)$; variables outside the marked ancestor are spectators. Its radius $r=|x|$ obeys $r\ge c\delta\Omega$ on all actual supports used below.

## Glaeser bound after auxiliary smoothing

The existing bound for the original fixed-cut scalar is

$$
|dp_c(x)|\le P_N|x|^{-1}p_c(x)^{3/4}.
\tag{4}
$$

In addition to the accepted Hessian estimate, its Gaussian auxiliary coefficient obeys the stronger first-derivative estimate

$$
\boxed{
|dp_c^\varepsilon(x)|
\le P_N|x|^{-1}\bigl(p_c^\varepsilon(x)\bigr)^{3/4},
\qquad
|D^2p_c^\varepsilon(x)|
\le P_N\varepsilon^{-2}|x|^{-2}.
}
\tag{5}
$$

In particular the first bound has no inverse power of $\varepsilon$. To prove it, write $D=9(n^2-1)\ge27$, $\sigma=\varepsilon r/\sqrt D$ and $u=x+\sigma Z$. Differentiation of the Gaussian average, equivalently using the weak derivative of $p_c$, gives

$$
|dp_c^\varepsilon(x)|
\le \frac{P_N}{r}\mathbb E
\left[p_c(u)^{3/4}W\right],
\quad
W=\frac r{|u|}\left(1+\frac{\varepsilon|Z|}{\sqrt D}\right)
\le1+\frac{2r}{|u|}.
\tag{6}
$$

The Gaussian inverse moment satisfies $\mathbb E|x+\sigma Z|^{-4}\le r^{-4}$. Indeed,

$$
\begin{aligned}
\mathbb E|x+\sigma Z|^{-4}
&=\int_0^\infty t(1+2\sigma^2t)^{-D/2}
\exp\!\left(-\frac{tr^2}{1+2\sigma^2t}\right)dt\\
&=\int_0^{1/(2\sigma^2)}
s(1-2\sigma^2s)^{D/2-3}e^{-sr^2}ds
\le r^{-4}.
\end{aligned}
\tag{7}
$$

Thus $\mathbb EW^4$ has a universal bound. Hölder in (6), with exponents $4/3$ and $4$, proves (5). The weak differentiation is justified first away from the origin and then by (7); no derivative at the single point $u=0$ is used.

The accepted amplitude estimate also gives

$$
|p_c^\varepsilon-p_c|\le P_N\varepsilon.
\tag{8}
$$

Consequently, on $p_c\le2\tau$, every multiplier linear in $x\otimes dp_c^\varepsilon$ has norm at most $P_N(\tau+\varepsilon)^{3/4}$. The rank constant in (8) is absorbed in $P_N$. The same statement holds on each unchanged terminal embedding. This bound will localize the actual copied discard without dividing by a small original cut weight.

## Ward reduction on one actual product

Suppress $c,\tau$ in this subsection and put $p=p_c^\varepsilon$. Let

$$
V_p=\frac12\sum_I\{\partial_Ip,p_I\},
\qquad C_{z,\alpha}=c_\alpha(z),
\qquad C_{x,\alpha}=c_\alpha(x),
\qquad C_{y,\alpha}=c_\alpha(y).
\tag{9}
$$

The derivative index $I$ includes all marked surviving stopped and free coordinates. On compact physical cores, the canonical relations are

$$
[H,p]=-2i\kappa V_p,
\quad [T_\alpha,p]=-ic_\alpha(dp),
\quad \{T_\alpha,C_{z,\alpha}\}=2\kappa F.
\tag{10}
$$

Apply the same polarized charge identity as in the original angular Ward calculation, now with the identity map on this canonical product. Its two source terms contain $c_\alpha(dp)C_{z,\alpha}$ or its reversed product. By (5), those multipliers are bounded on the actual support. It follows that

$$
\begin{aligned}
\frac q{16}\sum_\alpha
\operatorname{Re}\langle c_\alpha(dp)\xi\Gamma_\alpha,F\xi\rangle
&=\frac q{16}\sum_\alpha
\operatorname{Re}\langle C_{z,\alpha}\xi\Gamma_\alpha,V_p\xi\rangle
+\mathcal E_W,\\
|\mathcal E_W|&\le P_NqUG/R.
\end{aligned}
\tag{11}
$$

Since $C_z=C_x-C_y$, define the symmetric first-order forms

$$
\mathcal O_{a,p}
=\frac1{32}\sum_\alpha\Gamma_\alpha^R\{c_\alpha(a),V_p\},
\qquad a=x,y.
\tag{12}
$$

Then the principal part of (11) is

$$
q\langle\xi,\mathcal O_{x,p}\xi\rangle
-q\langle\xi,\mathcal O_{y,p}\xi\rangle.
\tag{13}
$$

Both stopped and free components of $dp$ are retained in (12). These expressions are initially core forms; their continuous extension is supplied by the bounded factorization and mixed identity below, rather than by assigning an unweighted ordinary-gradient norm to an interacting child.

## Full-position factor and bounded multiplier

Apply the accepted finite Clifford inverse to the marked surviving color space, including its free abelian colors as well as its stopped nonabelian colors. In the notation of the factorization note, set $v=\nabla p$ and replace its position $y$ by the full marked position $x$. The coefficient construction is unchanged:

$$
D^\alpha_{ia,rb}=v_i^a\sum_j(\gamma_j)_{\alpha r}x_j^b,
\qquad D^\alpha_{ij,a,rb}=0,
\qquad F^\alpha=L^*(LL^*)^{-1}D^\alpha,
\tag{14}
$$

$$
B_\beta(p)=\frac1{16}\sum_\alpha\Gamma_\alpha^R J(F^\alpha_\beta).
\tag{15}
$$

All marked potentials cancel by the zero two-form target. The outside canonical charge commutes with $B_\beta$: its fermions are disjoint from this even marked multiplier, and its derivatives do not differentiate the marked coefficient. Consequently the established factorization gives

$$
\boxed{
\mathcal O_{x,p}
=\sum_\beta[T_\beta,B_\beta(p)]+\mathcal C_p,
\qquad
\|B(p)\|\le P_N,
\qquad
\|\Omega\mathcal C_p\|\le P_N\varepsilon^{-2}.
}
\tag{16}
$$

The equality between (12) and the symmetric symbol of that factorization follows by expanding $V_p$: both have principal coefficient $16^{-1}\sum_\alpha\Gamma_\alpha^Rc_\alpha(x)\partial_Ip$, with the same half divergence.

Introduce the self-adjoint bounded multiplier

$$
\boxed{
\mathscr R_p=\sum_\beta[\Gamma_\beta^R,B_\beta(p)].
}
\tag{17}
$$

It is linear in $x\otimes dp$, is gauge equivariant, and is natural under isometric embeddings of color spaces. The last property follows directly from the formula for $(LL^*)^{-1}$: its color dependence consists only of the interchange of its two color slots. In particular, if both slots of the target in (14) belong to a slow color subspace, then every $F^\alpha_\beta$, $B_\beta$ and $\mathscr R_p$ belongs to that same subspace.

Since $B_\beta^*=-B_\beta$, the actual forced equation yields

$$
\boxed{
q\langle\xi,\mathcal O_{x,p}\xi\rangle
=q^2\langle\xi,\mathscr R_p\xi\rangle+\mathcal E_x,
\qquad
|\mathcal E_x|
\le P_Nq\left(UG/R+\varepsilon^{-2}U^2/R\right).
}
\tag{18}
$$

Only a bounded multiplier is paired with the source. This is why the one-power weighted source is sufficient here although it was not sufficient for an arbitrary free-dilation source pairing.

## Transport through the original maps

Let $\mathscr R_c$ be (17) on the original ancestor for $p_c^\varepsilon$, and let $\mathscr R_c^f$ be its actual output version on each component of $P_c$. There is an actual bounded-operator comparison

$$
\boxed{
\left\|(P_c\mathscr R_c-\mathscr R_c^fP_c)_c\right\|
\le P_N\varepsilon^{-2}R^{-3/2}.
}
\tag{19}
$$

Here and below the relevant original marked exterior support is understood; the first extraction collar also keeps every nonzero kernel away from the marked origin. The comparison does not use the canonical graph of the bare vector $P_cw$.

To prove (19), work at one unchanged extraction, in its actual slice $(b,t)$. At $t=0$ the configuration is block diagonal. Conjugation by a block-sign unitary fixes $b$ and sends every off-diagonal coordinate to its negative. This unitary acts by the same conjugation as an element of the physical special unitary group after multiplication by a central phase. Gauge invariance of the auxiliary scalar therefore gives

$$
\partial_{\rm fast}p(b,0)=0,
\qquad x_{\rm fast}(b,0)=0.
\tag{20}
$$

Thus both color slots of the target (14) are slow at $t=0$. The color naturality in (17), followed by the actual even common fast section, intertwines the slow multiplier exactly there. There is no residual fast-fast fermion compression at $t=0$.

For nonzero $t$, the first and second derivative bounds (5) imply the ordinary multiplication estimate

$$
\|\mathscr R_{m old}(b,t)-\mathscr R_{m new}(b)\|
\le P_N\varepsilon^{-2}|t|/\Omega_{m new}.
\tag{21}
$$

The original collars, scalar branch multipliers and fast gate are retained. The actual Gaussian moment $\||t|J\|\le P_N\Omega_{m new}^{-1/2}$ converts (21) into a one-step weight-$3/2$ operator defect. Telescope over the unchanged suffix and use weighted analysis contractivity. Core operations, and operations outside the marked ancestor, have zero defect. At most $N$ actual operations and $9(n-1)$ first cuts occur, giving (19) with a polynomial constant.

The scalar transport argument also gives the following two row bounds. Put

$$
E_{c\nu}=P_ca_{c\nu}-a_{c\nu}^fP_c.
\tag{22}
$$

Then

$$
\boxed{
\|(E_{c\nu}v_c)_{c\nu}\|
+\|(E_{c\nu}^*u_c)_{c\nu}\|
\le P_NR^{-3/2}(\|v\|+\|u\|).
}
\tag{23}
$$

The second inequality in (23) is an adjoint row estimate, not an inference from the norm of the first row. At a single extraction, the scalar difference row has pointwise norm at most $P_N|t|/\Omega$. In the analysis direction, Cauchy--Schwarz against the actual Gaussian gives its first-moment norm. In the synthesis direction, square that same pointwise row and integrate against the Gaussian section, obtaining the same first-moment norm. The original scalar branch synthesis is a contraction, so summing its branches introduces no label count. Telescoping the adjoint kernels uses the established weighted synthesis bound. This proves the second row estimate independently of any equality between row and column operator norms. The first extraction has the stronger quadratic-in-$t$ scalar difference already established; the weaker bound in (23) suffices.

Let $A_c=I-P_c^*P_c$. Taking the actual adjoint in (22) gives

$$
[A_c,a_{c\nu}]=-P_c^*E_{c\nu}+E_{c\nu}^*P_c.
\tag{24}
$$

Thus (23), together with the unchanged copied discard, proves

$$
\boxed{
\|(A_ca_{c\nu}w)_{c\nu}\|
+\|([A_c,a_{c\nu}]w)_{c\nu}\|
\le P_NR^{-3/2}M.
}
\tag{25}
$$

This estimate still concerns each actual $P_c$ separately. It does not assert that $A_cw$ itself is small.

## Actual cut cancellation

The bounded multiplier sum on the actual synthesis obeys

$$
\boxed{
\left|\sum_c
\langle\xi_{c,\tau},\mathscr R_c^f\xi_{c,\tau}\rangle\right|
\le P_N\left[
(\tau+\varepsilon)^{3/4}
+(\varepsilon^{-2}+\tau^{-1/2})R^{-3/2}
\right]M^2.
}
\tag{26}
$$

First replace the actual synthesis by its bare Hilbert vector, without making any graph assertion. The accepted scalar mismatch gives

$$
\xi_{c,\tau}=\beta(p_c^f/\tau)\xi_c+d_c,
\qquad
\|d\|\le P_N\tau^{-1/2}R^{-3/2}M,
\qquad
\|\xi\|\le P_NM.
\tag{27}
$$

On the region where $\beta^2\ne1$, (5)--(8) imply $\|\mathscr R_c^f\|\le P_N(\tau+\varepsilon)^{3/4}$. Everywhere it is at most $P_N$. Therefore (27), at the existing floor $R\ge\tau^{-2/3}$, changes the left side of (26) by at most

$$
P_N\left[(\tau+\varepsilon)^{3/4}
+\tau^{-1/2}R^{-3/2}\right]M^2.
\tag{28}
$$

Next (19) compares each remaining term with

$$
\langle P_cw,P_c\mathscr R_cw\rangle
=\langle w,\mathscr R_cw\rangle
-\langle w,A_c\mathscr R_cw\rangle,
\tag{29}
$$

at cost $P_N\varepsilon^{-2}R^{-3/2}M^2$ after summing cuts.

To estimate the last term of (29), choose a fixed smooth $\chi$ equal to zero below one and one above two, and split

$$
\mathscr R_c^{\rm hi}=\chi(p_c/\tau)\mathscr R_c,
\qquad
\mathscr R_c^{\rm lo}=\mathscr R_c-\mathscr R_c^{\rm hi}.
\tag{30}
$$

The low part costs $P_N(\tau+\varepsilon)^{3/4}M^2$ by (5)--(8) and $\|A_c\|\le1$. Define the bounded matrix multiplier

$$
K_c=\begin{cases}\chi(p_c/\tau)\mathscr R_c/p_c,&p_c>0,\\0,&p_c=0.\end{cases}
\tag{31}
$$

No charge is applied to $K_c$. The original scalar square-sum gives the exact identity

$$
\mathscr R_c^{\rm hi}=\sum_\nu a_{c\nu}K_ca_{c\nu},
\qquad
\|(K_ca_{c\nu}w)_{c\nu}\|
\le P_N\tau^{-1/2}M.
\tag{32}
$$

Commuting just the scalar $a_{c\nu}$ across $A_c$, and then using (25), gives

$$
\begin{aligned}
\langle w,A_c\mathscr R_c^{\rm hi}w\rangle
&=\sum_\nu\langle A_ca_{c\nu}w,K_ca_{c\nu}w\rangle\\
&\quad+\sum_\nu\langle w,[A_c,a_{c\nu}]K_ca_{c\nu}w\rangle,\\
\left|\sum_c\langle w,A_c\mathscr R_c^{\rm hi}w\rangle\right|
&\le P_N\tau^{-1/2}R^{-3/2}M^2.
\end{aligned}
\tag{33}
$$

This is where the original cut weights and actual copied discard enter. Neither the bare extraction nor its Gram operator is replaced by an isometry.

Finally, all ancestor auxiliary coefficients in (13) of the scalar-continuity note use the same Gaussian averaging operation. Hence

$$
\sum_{e,h}p_{e,h}^\varepsilon=1,
\quad
\sum_{e,h}dp_{e,h}^\varepsilon=0,
\quad
\boxed{\sum_c\mathscr R_c=0}
\quad\text{on the original ancestor.}
\tag{34}
$$

The last equality follows from the linearity of (14)--(17). It cancels the first term of (29) on the single original physical vector $w$. Equations (28)--(34) prove (26). The only common space used in this cancellation is the original ancestor input; the different actual output products remain distinct throughout.

Combining (18) and (26) proves

$$
\begin{aligned}
\left|q\sum_c\langle\xi_{c,\tau},\mathcal O_{x,p_c^\varepsilon}
\xi_{c,\tau}\rangle\right|
\le P_N\Bigl\{&q^2\left[(\tau+\varepsilon)^{3/4}
+(\varepsilon^{-2}+\tau^{-1/2})R^{-3/2}\right]M^2\\
&+q\left(UG/R+\varepsilon^{-2}U^2/R\right)\Bigr\}.
\end{aligned}
\tag{35}
$$

## Mixed stopped and free identity

It remains to estimate the stopped-position term of (13). Split $V_p=V_y+V_z$ using the original stopped and descendant-free momentum sets. The $V_y$ part is precisely the local stopped-direction symbol of the accepted sixteen-charge factorization. By (5), its coefficient bounds give

$$
\left|\frac q{16}\sum_{\alpha,c}
\operatorname{Re}\langle C_{y,\alpha}\xi_{c,\tau}\Gamma_\alpha,
V_y\xi_{c,\tau}\rangle\right|
\le P_NqUs+P_Nq\varepsilon^{-2}U^2/R.
\tag{36}
$$

For the free directional part write, on one unchanged product,

$$
T_\alpha=S_\alpha+A_\alpha,
\quad A_\alpha=D_{z,\alpha}+O_\alpha,
\quad C_\alpha=C_{y,\alpha},
\quad V=V_z=\frac12\sum_k\{v_k,p_{z_k}\},
\quad v=\nabla_zp.
\tag{37}
$$

The canonical product relations give $\{A_\alpha,C_\alpha\}=0$ and $[C_\alpha,V]=0$. Replacing $q\xi\Gamma_\alpha$ by $T_\alpha\xi-g_\alpha$ in the mixed form, and symmetrizing the $A$ term, proves the exact identity

$$
\boxed{
\begin{aligned}
\mathcal M
&:=\frac q{16}\sum_\alpha
\operatorname{Re}\langle C_\alpha\xi\Gamma_\alpha,V\xi\rangle\\
&=\frac1{16}\sum_\alpha\operatorname{Re}
\langle S_\alpha\xi,C_\alpha V\xi\rangle
-\frac1{32}\sum_\alpha
\langle\xi,C_\alpha[A_\alpha,V]\xi\rangle
-\frac1{16}\sum_\alpha\operatorname{Re}
\langle g_\alpha,C_\alpha V\xi\rangle.
\end{aligned}
}
\tag{38}
$$

Every interacting stopped potential remains inside $S_\alpha$. The outside operator $O_\alpha$ commutes with $V$ because $p$ depends only on the marked ancestor variables. Thus

$$
[A_\alpha,V]
=-\frac i2\sum_{j,k}c_{\alpha,z_j}
\{\partial_{z_j}v_k,p_{z_k}\}.
\tag{39}
$$

No third derivative is required to estimate its quadratic form. Indeed $-iC_\alpha c_{\alpha,z_j}$ is self-adjoint, and $C_\alpha$ is independent of $z$. The symmetric expression in (39) therefore has quadratic form equal to the real part of the corresponding coefficient times one free derivative. Equations (5), (38), and (39) give, after the original component sum,

$$
\boxed{
|\mathcal M|
\le s\left(P_Ne+P_N\varepsilon^{-2}U/R\right)
+P_N\varepsilon^{-2}Ue/R
+\frac{P_NG}{R}\left(e+\varepsilon^{-2}U/R\right).
}
\tag{40}
$$

Only the free derivative occurs here. For example, $\|C_yV\xi\|\le P_Ne+P_N\varepsilon^{-2}U/R$, whereas $\|\Omega^{-1}C_yV\xi\|\le P_NR^{-1}(e+\varepsilon^{-2}U/R)$ controls the source term. No derivative of $g$ is taken.

Using $s,e\le qU+G/R$ in the terms already carrying $R^{-1}$, equations (36) and (40) imply

$$
\boxed{
|q\langle\xi_\tau,\mathcal O_{y,p^\varepsilon}\xi_\tau\rangle|
\le P_NqUs
+\frac{P_N\varepsilon^{-2}}R
(U+G)(qU+G/R).
}
\tag{41}
$$

This is the required mixed stopped/free estimate; neither component of the original angular derivative was discarded.

## Closure and assembly

The bounded factors in (16) and their $O(\Omega^{-1})$ cubic remainders define continuous forms on the complete canonical graph. The stopped factor in (36) defines a continuous form on the stopped graph. The mixed expression (38)--(40) is continuous in the canonical graph, its free graph, and the one-power weighted source. Consequently the compact-core identities extend by common physical radial truncation and core approximation. The extra cutoff source has one-power weighted norm tending to zero on the escaping annulus. Formula (11) has a continuous original weight-one/free-weight-minus-one left side. These facts justify its extension through the principal forms (13) without separately requiring integrability of a position times an interacting gradient. No positive radius moment is assumed.

Apply Young's inequality to the leading term of (41), choosing its small coefficient proportional to $\mu\tau$. With (3) this gives

$$
P_NqUs
\le\mu q^2M^2
+\frac{P_N}{\mu\tau^2}E_{{\rm stop},k}^{\eta}
+\frac{P_N}{\mu\tau^{5/2}R^2}M^2.
\tag{42}
$$

Put $\varepsilon=\tau^{3/2}$, as in the accepted scalar-continuity theorem. Its current error is $P_N[\tau^{1/4}q^2+q/(\tau^3R)]M^2$. The new bounded-multiplier term in (35) contributes at most

$$
P_N\left[\tau^{3/4}q^2+q^2\tau^{-3}R^{-3/2}
+q\tau^{-4}R^{-1}\right]M^2.
\tag{43}
$$

The remaining term in (41) is at most

$$
P_N\left[q\tau^{-17/4}R^{-1}
+\tau^{-9/2}R^{-2}\right]M^2.
\tag{44}
$$

On the original massive band, with $R\ge q^{-1}$ and the accepted floors, every remainder in (42)--(44) is bounded by the last term of (1), after enlarging $P_N$. Equations (11), (13), (35), and (41) now prove (1). Choosing $\mu$ and then $\tau$ polynomially small makes the coefficient of $q^2M^2$ arbitrarily small; the remaining stopped-energy coefficient and radius requirement remain polynomial.

The new step is the actual favorable angular estimate (1). Its common-position cancellation is performed after bounded-multiplier transport back to the original ancestor and after the copied-discard localization (33). Its free directional term is controlled by the mixed canonical identity (38). Thus neither a new forest partition nor an arbitrary common terminal product is used. The companion [forward assembly](stopped-current-assembly.md) combines it with the retained radial and diagonal terms, with explicit polynomial choices. The resulting inequality keeps stopped energy and the radial spectator cost; it does not yet prove global propagation or exclusion.
