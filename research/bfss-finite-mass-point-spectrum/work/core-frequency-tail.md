# Frequency weight and actual observation near a small color block

## Result

There are two new controls of the complete actual mass packet. A compensating configuration-frequency weight gives a global square-root constraint estimate, without assuming positive mass in the small-frequency sector. On the high-frequency part, the actual packet is exponentially close to an observation near a split with a small color block. The latter observation has negligible additional form cost at a quantitative range of frequency scales.

Use

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad s=\sqrt{d/N},\qquad
\delta=(Nd)^{-1/2}=hs,\\
x=|y|,\qquad\omega=y/x,\qquad
V=s^2v(\omega),\qquad f=F(\omega)/\sqrt{Nd},\\
\mathcal C=f+2x^3V,\qquad
A(\omega)=\sum_i\operatorname{ad}_{\omega_i}\otimes\gamma^i,
\qquad\mu=\|A(\omega)\|,\\
\Pi_\varepsilon=\mathbf1_{[0,\varepsilon]}(L),
\qquad0\le\varepsilon\le C_0h^{5/3}.
\end{gathered}
\tag{1}
$$

Here $L$ is the actual global physical Hamiltonian or its native full Dirichlet realization. Fix a real smooth cutoff $\chi$ supported in a fixed annulus, strictly inside the domain in the Dirichlet case. All rotation types, both parities and the global continuous spectrum are retained. The preceding [configuration-frequency theorem](core-configuration-frequency.md) gives
$\sqrt2/s\le\mu\le6$. Define the positive scalar weight

$$
W=(s\mu)^{-1/2}.
\tag{2}
$$

For every fixed polynomial $p(V,f)$, with fixed bounded smooth radial coefficients allowed,

$$
\boxed{
\|L^{1/2}W\chi p\mathcal C\Pi_\varepsilon\|^2\le C_ph^2,
\qquad
\|W^{1/2}\chi p\mathcal C\Pi_\varepsilon\|\le C_p\sqrt h.
}
\tag{3}
$$

The proof uses a squared dyadic partition and has no logarithmic factor from the number of frequency bands. It also supplies an actual direct-sum image estimate below.

For the high-frequency observation, let $\alpha$ be a fixed smooth scalar function equal to zero on $[0,1]$ and one on $[2,\infty)$, with $0\le\alpha\le1$, and put

$$
H_a=\alpha(\mu/a),\qquad 2/s\le a\le6.
\tag{4}
$$

There is a gauge- and Spin(9)-invariant scalar distance $d_R(\omega)$ to the union of two-block configurations with one block of rank at most $R$, defined precisely below. For

$$
R_a=\min\!\left(N-1,\left\lceil1296a^{-2}\right\rceil\right),
\qquad r_a=\frac{C_*T_*^{1/4}}{(sa)^{1/2}},
\qquad B_a=\beta(d_{R_a}/r_a),
\tag{5}
$$

choose $C_*$ as in (24), a sufficiently large fixed $T_*$ depending only on the observed annulus and the accepted packet cutoff, and a fixed $\beta=1$ on $[0,1]$, zero on $[2,\infty)$. Then the actual physical scalar observation $Z_a=B_aH_a\chi$ obeys

$$
\boxed{
\begin{aligned}
\|(1-B_a)H_a\chi\Pi_\varepsilon\|
&\le Ce^{-c\sqrt{Nd}},\\
\|[Q_\alpha,B_a]H_a\chi\Pi_\varepsilon\|
&\le C\frac h{r_a}e^{-c\sqrt{Nd}},\\
\|L^{1/2}Z_a\Pi_\varepsilon\|^2
&\le\varepsilon\|Z_a\Pi_\varepsilon\|^2
+Ch^2(1+a^{-2})+Ce^{-c\sqrt{Nd}}.
\end{aligned}
}
\tag{6}
$$

The norm and charge-error conclusions hold throughout the displayed range, with the rank cap in (5). For $a\ge M/s$ with a sufficiently large fixed $M$, the rank bound is below $N/2$ for large rank. The tube shrinks whenever $sa\to\infty$. For capture at the original cutoff $\varepsilon=b/(dN^{4/3})\asymp h^{5/3}$, the stronger condition $a\gg h^{1/6}$ makes the added form error $o(\varepsilon)$; then $R_a=O(a^{-2})=o(N^{2/3})$. The high-frequency observed norm is retained up to exponential error. This is an actual scalar observation near a union of block configurations; it does not select a smooth block frame, control that frame's charge error, or assert that the high-frequency probability itself is small.

These are forty-sixth-batch derivations. They use the preceding [refined force estimate](core-balanced-force.md), [configuration-frequency calculation](core-configuration-frequency.md), [actual constraint image](core-constraint-image.md), and [actual compact potential observation](core-mass-scale-resolution.md#compact-global-moment), without reexamining those inputs.

## Dyadic force with its full sum

Choose a fixed smooth squared partition $\theta_j(t)$, $j\ge0$, for $t\ge\sqrt2$, with

$$
\sum_j\theta_j(t)^2=1,
\qquad
\operatorname{supp}\theta_j\subset\{c2^j\le t\le C2^j\},
\qquad |\theta_j'(t)|\le C/t.
\tag{7}
$$

Such a partition is obtained by normalizing a fixed family of overlapping dyadic bumps by the square root of their sum of squares. At most a fixed number of terms is nonzero at each point. On the actual range $\sqrt2\le t=s\mu\le6s$ there are only $O(\log s)$ nonzero channels, but their number will not appear in a bound. Write

$$
\Theta_j=\theta_j(s\mu),\qquad a_j=2^j/s.
\tag{8}
$$

The frequency is Lipschitz, $|\nabla_y\mu|\le C/x$ almost everywhere, and it is radially constant. Thus

$$
\sum_j sa_j|\nabla_y\Theta_j|^2
\le\frac{Cs}{\mu x^2}\le\frac{Cs^2}{x^2},
\qquad
\sum_j sa_j\Theta_j^2\le Cs.
\tag{9}
$$

Let $z$ be any physical form vector with support in the fixed annulus. The established comparison $m(\omega)\le3\mu$, where $m^2=\sum_i\|\omega_i\|_{\rm op}^2$, bounds the Cartesian matrix size on $\operatorname{supp}\Theta_j$ by a fixed multiple of $a_j$. Applying the refined force theorem to each actual vector $\Theta_jz$ gives, with $\mathcal F=|\nabla_y(s^2v(y))|$,

$$
\|\mathcal F\Theta_jz\|^2
\le C\left[s^2a_j^2q_L[\Theta_jz]+(sa_j+1)\|\Theta_jz\|^2\right].
\tag{10}
$$

Multiply by $(sa_j)^{-1}$ and sum. The charge product rule and (9), for any fixed actual charge label, give

$$
\begin{aligned}
\sum_j sa_jq_L[\Theta_jz]
&\le2\int\sum_j sa_j\Theta_j^2|Q_\alpha z|^2
+2h^2\int\sum_j sa_j|\nabla\Theta_j|^2|z|^2\\
&\le Cs\,q_L[z]+Ch^2s^2\|x^{-1}z\|^2.
\end{aligned}
\tag{11}
$$

Since $\sum_j(sa_j)^{-1}\Theta_j^2\asymp(s\mu)^{-1}=W^2$, (10)–(11) prove the uniform weighted force inequality

$$
\boxed{
\|W\mathcal Fz\|^2
\le C\left[s\,q_L[z]+\|z\|^2+h^2s^2\|x^{-1}z\|^2\right].
}
\tag{12}
$$

All sums here are squared norms of actual images. In particular they are not sums of unrelated channel operator norms.

For $z=\chi_0P(V,f)u$, with $u$ a unit vector in the entire packet $\Pi_\eta$, the accepted image and moment bounds give $q_L[z]\le C_P(\eta+h^{7/4})$ and bounded ordinary and inverse-radius norms. Consequently, for any fixed compact annular cutoff $\chi_0$ and fixed polynomial $P$,

$$
\boxed{
\|W\chi_0P x^{-1}|\nabla_SV|\Pi_\eta\|^2
\le C_P(1+s\eta).
}
\tag{13}
$$

Here homogeneity gives $\mathcal F^2=x^6(16V^2+|\nabla_SV|^2)$, and the annulus has a fixed positive inner radius. At the mass cutoff $s\varepsilon=O(h^{17/12})$, so the right side is bounded independently of rank. Equation (13) is the extra summed control that would be lost by adding the separate low-frequency estimates band by band.

## Weighted constraint image

The weight satisfies

$$
0<W\le2^{-1/4},\qquad
|\nabla_yW|\le\frac{CW}{\mu x}\le\frac{Cs}{x},
\qquad \partial_xW=0.
\tag{14}
$$

Take a real fixed polynomial $R$ and the Hermitian multiplier $B=W\chi R\mathcal C$. The exact matrix multiplier identity is

$$
\begin{aligned}
q_L[Bu]
={}&\operatorname{Re}\langle Bu,BLu\rangle
+h^2\sum_j\|(\partial_jB)u\|^2\\
&+h^2\operatorname{Re}\sum_j
\langle\partial_ju,[B,\partial_jB]u\rangle.
\end{aligned}
\tag{15}
$$

For a unit actual packet vector, the whole-packet spectral term is at most $\varepsilon\|B\Pi_\varepsilon\|^2$. The preceding constraint bound makes this $O(h^{61/24})$. Ordinary radial and Yukawa derivative squares cost $O(h^2)$, while scalar-potential derivative squares cost $O(h^2)$ by (13). Derivatives of the frequency weight retain the small constraint norm:

$$
h^2\|\nabla W\,\chi R\mathcal C u\|^2
\le Ch^2s^2\|\chi R\mathcal C u\|^2
\le Ch^{19/8}.
\tag{16}
$$

The scalar derivative of $W$ creates no matrix commutator. The pointwise correlated Yukawa commutator column is bounded by $C\mu\delta$ with the fixed polynomial weights retained. Its factor after multiplication by $W^2$ is exactly

$$
W^2\mu\delta=\frac\delta s=h.
\tag{17}
$$

The compact ordinary kinetic bound and fixed potential moments therefore bound the last line of (15) by $Ch^2$. This proves $q_L[Bu]\le Ch^2$. Real and imaginary parts give the first estimate in (3) for any complex $p$.

For the norm improvement set $w=\chi u$, $P=p^*p$, $\psi=xWP\mathcal Cw$, and $Y=\|W^{1/2}p\mathcal Cw\|$. The exact radial charge pairing gives

$$
\begin{aligned}
2Y^2-2h\operatorname{Re}\langle W^{1/2}p\mathcal Cw,
W^{1/2}pb_\alpha w\rangle
={}&-\operatorname{Re}\langle q_\alpha\psi,b_\alpha w\rangle\\
&-\operatorname{Re}\langle b_\alpha\psi,q_\alpha w\rangle.
\end{aligned}
\tag{18}
$$

The first image estimate gives $\|q_\alpha\psi\|\le Ch$. Fixed moments bound $\|b_\alpha w\|$ and $\|W^{1/2}pb_\alpha w\|$. The preceding weighted constraint estimate gives $\|b_\alpha\psi\|\le C_ph^{7/16}$, while $\|q_\alpha w\|\le C(h^{5/6}+h)$. Thus
$2Y^2\le ChY+Ch+Ch^{61/48}$, and absorption proves the second estimate in (3). The weight is radially constant, so the two radial derivatives cancel exactly as in the original pairing.

For $p=1$, this gives an actual frequency-adapted multiplier observation:

$$
\left\|
\mathbf1_{\{|\mathcal C|>\lambda\sqrt h\,(s\mu)^{1/4}\}}
\chi\Pi_\varepsilon\right\|
\le C/\lambda,
\qquad\lambda>0.
\tag{19}
$$

The characteristic function is pointwise in the fermion fiber. Equation (19) does not bound $\mu$ separately.

## Actual dyadic image and capture

For a unit packet vector let $z=W\chi p\mathcal C u$ and retain the same $\Theta_j$ as in (8). Scalar IMS for the squared partition gives the exact identities

$$
\begin{gathered}
\sum_j\|\Theta_jz\|^2=\|z\|^2,\\
\sum_j q_L[\Theta_jz]
=q_L[z]+h^2\int\sum_j|\nabla\Theta_j|^2|z|^2.
\end{gathered}
\tag{20}
$$

The added term is at most $Ch^2s^2\|\chi p\mathcal C u\|^2=O(h^{19/8})$. Therefore

$$
\boxed{
\sup_{\substack{u\in\operatorname{Ran}\Pi_\varepsilon\\\|u\|=1}}
\sum_jq_L[\Theta_jW\chi p\mathcal C u]\le C_ph^2,
\qquad
\sup_{\substack{u\in\operatorname{Ran}\Pi_\varepsilon\\\|u\|=1}}
\sum_j\|\mathbf1_{(\tau,\infty)}(L)
\Theta_jW\chi p\mathcal C u\|^2
\le\frac{C_ph^2}{\tau}.
}
\tag{21}
$$

This is a direct-sum statement with every outgoing component retained and no factor $\log s$. Its capture bound is absolute in the original input norm; an arbitrarily small observed image is not renormalized.

## Threshold-averaged high-frequency split

For a normalized angular tuple let $r=\max_i\|\omega_i\|_{\rm op}$. The adjoint bound gives $\mu\le18r$. Choose a signed component $X=\pm\omega_{i_0}$ with largest eigenvalue $r$, and let $P_t=\mathbf1_{[t,\infty)}(X)$ for $r/2\le t\le r$. Tracelessness and the Hilbert–Schmidt normalization give, apart from irrelevant threshold endpoints,

$$
1\le\operatorname{rank}P_t\le\min(N-1,4/r^2)
\le\min(N-1,1296\mu^{-2}).
\tag{22}
$$

In an eigenbasis of $X$, write its eigenvalues as $\lambda_b$. The integral of an off-block matrix entry counts the length of thresholds separating its two eigenvalues, which is at most their eigenvalue difference. Cauchy–Schwarz and the full scalar potential therefore give

$$
\begin{aligned}
\int_{r/2}^r\sum_i\|P_t\omega_i(1-P_t)\|_{\rm HS}^2\,dt
&\le\sum_{i,b,c}|\lambda_b-\lambda_c|\,|(\omega_i)_{bc}|^2\\
&\le\left(\sum_i\|[X,\omega_i]\|_{\rm HS}^2\right)^{1/2}
\left(\sum_i\|\omega_i\|_{\rm HS}^2\right)^{1/2}
\le\sqrt{2v}.
\end{aligned}
\tag{23}
$$

Some threshold $t$ has off-block squared norm at most $2\sqrt{2v}/r$. With $P=P_t$ and $Q=1-P$, this proves

$$
\boxed{
\begin{aligned}
\sum_i\|\omega_i-P\omega_iP-Q\omega_iQ\|_{\rm HS}^2
&=2\sum_i\|P\omega_iQ\|_{\rm HS}^2\\
&\le\frac{4\sqrt{2v}}r
\le\frac{C_*^2\sqrt V}{s\mu},
\qquad C_*^2=72\sqrt2.
\end{aligned}
}
\tag{24}
$$

This threshold-averaging argument is a new main-task derivation. It requires no gap in the spectrum of $X$. The selected projection need not vary smoothly with the configuration.

A separate gap selection gives a finer bound at fixed frequency. If $K$ counts the eigenvalues of $X$ at least $r/2$, then $K\le4/r^2$ and the first $K$ consecutive gaps sum to more than $r/2$. One gap is at least $r^3/8$. Its upper spectral projection has the same rank bound (22), and the commutator estimate across that gap gives

$$
\sum_i\|\omega_i-P\omega_iP-Q\omega_iQ\|_{\rm HS}^2
\le\frac{C_{\rm gap}^2V}{s^2\mu^6},
\qquad C_{\rm gap}^2=128\cdot18^6.
\tag{24a}
$$

For this alternative projection the component gap is at least $(\mu/18)^3/8$. The gap estimate gives distance $O((s\mu^3)^{-1})$ on a bounded-potential region; the averaged estimate (24) gives distance $O((s\mu)^{-1/2})$ and remains useful much nearer the minimal frequency.

Define the scalar distance used in (5) by

$$
d_R(\omega)=
\inf_{\substack{P^2=P=P^*\\1\le\operatorname{rank}P\le\min(R,N-1)}}
\left(\sum_i\|\omega_i-P\omega_iP-(1-P)\omega_i(1-P)\|_{\rm HS}^2\right)^{1/2}.
\tag{25}
$$

Its homogeneous Cartesian extension $\mathfrak d_R(y)=x d_R(\omega)$ is $1$-Lipschitz: for each fixed $P$ the deleted off-block tuple is an orthogonal projection of the Cartesian tuple, and an infimum of distances with the same Lipschitz constant keeps that constant. Color conjugation permutes the projections in the infimum, while Spin(9) rotations preserve the summed Hilbert–Schmidt norm. Thus $d_R$ is gauge and Spin(9) invariant and has $|\nabla_y d_R|\le C/x$ almost everywhere on the annulus.

Equation (24) implies the precise pointwise inclusion

$$
\{\mu\ge a,\ d_{R_a}>r\}
\subset
\left\{V>C_*^{-4}s^2a^2r^4\right\}.
\tag{26}
$$

Fixed actual potential moments therefore already give

$$
\|\mathbf1_{\{\mu\ge a,\ d_{R_a}>r\}}\chi\Pi_\varepsilon\|^2
\le C_k(s^2a^2r^4)^{-k},
\tag{27}
$$

with the right side capped by the fixed cutoff norm. The optional gap estimate (24a) gives instead $C_k(s^2a^6r^2)^{-k}$. Only fixed potential moments enter; no derivative of the chosen color projection is taken.

## Actual tube observation and its charge cost

The accepted actual compact upper-potential observation supplies fixed $T_0,C,c>0$, depending on a fixed radial enlargement of the observed annulus, such that

$$
\|\chi_0\mathbf1_{\{V>T_0\}}\Pi_\varepsilon\|
\le Ce^{-c\sqrt{Nd}}.
\tag{28}
$$

Choose $T_*>T_0$ in (5). On the support of $(1-B_a)H_a$ or of $(\nabla B_a)H_a$ one has $\mu\ge a$ and $d_{R_a}\ge r_a$. Equation (26) then forces $V\ge T_*>T_0$. This proves the first line of (6), and the scalar charge product rule gives

$$
\|[Q_\alpha,B_a]H_a\chi\Pi_\varepsilon\|
\le h\||\nabla B_a|H_a\chi\Pi_\varepsilon\|
\le C\frac h{r_a}e^{-c\sqrt{Nd}}.
\tag{29}
$$

The fixed annular constants absorb the factor $x^{-1}$ when passing from the homogeneous Cartesian distance to its angular restriction. This is a first-derivative estimate for the scalar distance to the union, not a derivative estimate for a selected $P$.

Finally apply exact scalar IMS to the actual Lipschitz multiplier $Z_a=B_aH_a\chi$. Its spectral term on the whole packet is

$$
\left|\langle Z_au,Z_aLu\rangle\right|
\le\varepsilon\|Z_a\Pi_\varepsilon\|^2\|u\|^2.
\tag{30}
$$

The derivatives of $H_a$ and $\chi$ cost $Ch^2(a^{-2}+1)$. The derivative of $B_a$ costs at most $Ch^2r_a^{-2}e^{-c\sqrt{Nd}}$ by (28). Since $r_a^{-1}\le C\sqrt s$ for $a\le6$, its polynomial factor is absorbed in the exponential. This proves the last line of (6), without a spectral premise for the localized vector itself.

If $a\ge M/s$ with a fixed sufficiently large $M$ (for example $M>72$), then $R_a<N/2$ for large rank. The tube radius tends to zero as soon as $sa\to\infty$, and in that regime $R_a=o(N)$. To retain the original mass energy order one needs $a\gg h^{1/6}$, because

$$
\frac{h^2(1+a^{-2})}{\varepsilon}
\le C_bh^{1/3}(1+a^{-2})=o(1)
\quad\text{under this stronger condition}.
\tag{31}
$$

Thus for every fixed $A>0$ the same actual output Hamiltonian satisfies

$$
\boxed{
\|\mathbf1_{(A\varepsilon,\infty)}(L)Z_a\Pi_\varepsilon\|^2
\le A^{-1}\bigl(\|Z_a\Pi_\varepsilon\|^2+o(1)\bigr).
}
\tag{32}
$$

For fixed $a>0$ this captures the high-frequency observation, up to exponential norm loss, near a two-block locus with a block of uniformly bounded rank. The averaged construction has angular off-block radius $O(s^{-1/2})$. If desired, the gap estimate (24a) and the same scalar distance argument replace (5) by the finer radius $C_{\rm gap}\sqrt{T_*}/(sa^3)$, giving $O(s^{-1})$ at fixed $a$; its shrinking-radius range is only $a\gg s^{-1/3}$. The averaged observation remains exponentially accurate for all $a\ge2/s$ with the rank cap, including scales below the separate mass-capture condition. The norm of $H_a\chi\Pi_\varepsilon$ may still be large.

## Why a high-frequency tube remains possible

Bounded positive scalar potential does not force the configuration frequency to its smallest order. An explicit outlier and balanced bulk show this without making a statement about a Hamiltonian eigenvector.

Let $N=2k+1$, $n=N-1$, fix $0<\alpha<1$, and put $\beta=1-\alpha$, $t^2=\alpha n/N$, $c^2=\beta/(3n)$. On $\mathbb C\oplus(\mathbb C^2\otimes\mathbb C^k)$ set

$$
\omega_1=\operatorname{diag}(t,-tI_n/n),\qquad
\omega_{a+1}=0\oplus c(\sigma_a\otimes I_k),\quad a=1,2,3,
\tag{33}
$$

and set the other five components to zero. The tuple is traceless and has squared Hilbert–Schmidt norm one. The first component commutes with the other three, whose Pauli commutators give

$$
V=\frac{2\beta^2(N+1)}{3N}\longrightarrow\frac{2\beta^2}{3}>0.
\tag{34}
$$

Its diagonal outlier has adjoint norm $g=tN/n=\sqrt{\alpha N/n}$. In the one-particle coefficient, its spin factor anticommutes with the three bulk spin factors and its color action commutes with the bulk actions. The square therefore has no cross term. The bulk matrix size is $\sqrt{\beta/n}$, so

$$
\frac{\alpha N}{n}\le\mu^2
\le\frac{\alpha N}{n}+\frac{36\beta}{n},
\qquad\mu\longrightarrow\sqrt\alpha>0.
\tag{35}
$$

The tuple already has a rank-one split. It is therefore compatible with (24) and illustrates why (6) controls proximity to a split, rather than the total high-frequency probability.

## Domain and remaining input

All new scalar multipliers are gauge and Spin(9) invariant, Lipschitz on the fixed annulus, and use only their weak first derivatives. They preserve the physical form domain and a native zero Dirichlet trace. The matrix multipliers are the same fixed polynomial ones as before. Form approximation justifies the charge pairing, matrix identity and scalar IMS; no second derivative of an operator norm or union distance is used.

The packet estimates retain all outgoing angular and fermion components. A scalar observation supported near the union of small-block tuples is not yet a controlled smooth frame of actual block channels. Constructing that frame, estimating its charge connection, relating the internal block radius to the accepted channel regime, and retaining exact spectral atoms remain separate requirements. Neither the weighted constraint nor the tube observation gives a coupled count or resolves the original positive point-spectrum question.

The forty-seventh-batch [actual frequency block frame](core-frequency-block.md) subsequently constructs a continuous scalar frame of genuine spectrally separated binary channels, with integrated localization cost $O(h^2a^{-6})$, while retaining the exact physical slice charge and original Gauss constraint. The accompanying [gap-force observation](core-gap-force-observation.md) gives the narrower actual transverse radius $O(g^{-2}s^{-3/2})$ with exponentially small loss for a component gap $g\gtrsim s^{-1/2}$; the frame integrates this observation without a channel-count loss. These later results supply the gapped frame and stronger spatial observation left open here. They do not yet establish fast-line spectral capture, the required coupled slow-energy estimate, or control of the fast orthogonal complement.

## Sixty-second-batch continuation

The sixty-second-batch [original observation cover](core-original-observation-cover.md) uses this weighted constraint to observe the genuine intermediate domain by a high color-Casimir multiplier. It also gives the complementary quadratic-radius frame, actual active/orbital control and a quantified full matrix-form budget, without inferring mass-order energy or original annular capture.
