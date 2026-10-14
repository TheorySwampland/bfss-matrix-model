# Compact child data for the binary charge response

## Result

The state premise in the [completed interaction response](binary-interaction-response.md) reduces to an actual compact physical child-energy problem. For $n=N-1$, put

$$
s_n=\sqrt{n^2-1}\,n^{-1/6},\qquad r_n=|U|_{\mathrm{HS}}.
\tag{1}
$$

If a normalized physical child form vector $v_n$ satisfies

$$
\operatorname{supp}v_n\subset\{r_n<Cs_n\},\qquad
q_n[v_n]\le C_0 n^{1/3},
\tag{2}
$$

then a compact relative-center packet supplies every initial premise of that response theorem at $d=A N^{5/6}$, with $A$ a sufficiently large fixed constant. In particular the kinetic and curvature norms are $O(N^{7/6})$, and the compressed selected charge is $O(N^{1/6})$. Thus (2), including its normalization, is the actual weak availability question. It is equivalent to an upper bound of this scale for the first physical child Dirichlet level in a fixed natural-radius ball.

The stronger condition $q_n[v_n]=O(n^{-1})$ gives a conditional physical parent lift with

$$
\boxed{
q_N[\widehat\Psi_N]
=q_n[v_n]+\frac12\|\nabla_c\varphi_N\|^2
 +O(N^{-13/12}),\qquad
\|\widehat\Psi_N\|=1,
}
\tag{3}
$$

where the compact center packet has $\|\nabla_c\varphi_N\|=O(d^{-1})$. Uniformity on the 256-dimensional relative-center Clifford fiber gives the corresponding conditional bound for the parent's 256th Dirichlet level in a fixed larger natural-radius ball. The construction uses one selected charge and produces physical charge-form vectors. It does not assert the existence of the data in (2), a correction common to all sixteen charges, or an exact spectral atom.

This note gives two quantitative reductions of the missing data: an optimal radial cutoff criterion for the accepted child zero state, and a concentration criterion using the true physical child spectral projection. The existing lower-radius barrier forbids both the weak and strong data in a fixed sufficiently small natural-radius ball; it gives no positive concentration bound in a larger fixed ball. No such missing lower bound is inferred here.

This is forty-fourth-batch forward exploration, pending independent review. [ENTRY.md](../ENTRY.md) was read in full. The completed forty-third-batch response and the earlier finite Schur and normal-elimination results are used unchanged. A focused helper derived the radial cutoff criterion below. All child and parent states are physical; the intermediate inverse operators in the lift retain their full Gauss action.

## Physical child reduction

For a normalized physical $v_n$ supported in $r_n<R_n=Cs_n$, the exact child square and the known Yukawa bound give

$$
\begin{aligned}
q_n[v_n]&=K_n[v_n]+V_n[v_n]+\langle v_n,F_n v_n\rangle,\\
F_n(U)&\ge-\kappa_n r_n,
\qquad \kappa_n=4\sqrt{2n(n^2-1)},\\
K_n[v_n]+V_n[v_n]&\le q_n[v_n]+\kappa_n R_n.
\end{aligned}
\tag{4}
$$

Since $\kappa_n s_n=O(n^{7/3})$, (2) implies

$$
\|p_Uv_n\|+\|[U,U]v_n\|_{\mathrm{HS}}
\le C n^{7/6}.
\tag{5}
$$

This is applied to the initial child singlet. No singlet substitution is subsequently made after a derivative, Clifford insertion or inverse response.

Choose a fixed smooth normalized center profile $\varphi$ in nine dimensions, supported in a sufficiently small ball about the axial unit vector, and set

$$
\varphi_N(c)=c_N^{-9/2}\varphi(c/c_N),\qquad
c_N=\sqrt{\frac nN}\,d,\qquad d=A N^{5/6}.
\tag{6}
$$

The profile can have fixed smaller collars so that all required slow cutoffs are equal to one near its support. It satisfies $\|\nabla_c\varphi_N\|\le C/d$. Take any unit vector $\xi$ in the relative-center Clifford fiber and put

$$
u_N(U,c)=v_n(U)\varphi_N(c)\xi.
\tag{7}
$$

The graded Clifford tensor product gives the exact positive slow decomposition on this physical initial coefficient,

$$
\|s_{\mathrm{can}}u_N\|^2
=q_n[v_n]+\frac12\|\nabla_c\varphi_N\|^2.
\tag{8}
$$

The child and center charges anticommute. The center Clifford vector in (7) therefore does not affect (8). Since the center entries have weight $N$ in the singleton kinetic norm,

$$
\|p_*u_N\|^2
\le Cn^{7/3}+CN/d^2=O(N^{7/3}).
\tag{9}
$$

The moving Berry multiplier on this natural support is $O(d^{-1})$, so

$$
\|\widehat su_N\|
\le\sqrt{q_n[v_n]+C/d^2}+C/d
=O(N^{1/6})
\tag{10}
$$

under (2). If $q_n[v_n]=O(n^{-1})$, the canonical charge in (8) is instead $O(N^{-1/2})$.

All geometric requirements can be achieved with fixed constants. Indeed $\bigl(\sum_i\|U_i\|_{\mathrm{op}}^2\bigr)^{1/2}\le r_n\le Cs_n$, while the center separation is comparable to $d$. Choose $A$ sufficiently large relative to $C$ and the fixed tube width. The child support then lies strictly inside the allowed operator tube, and the two longitudinal block spectra remain ordered with a positive gap comparable to $d$. Shrink the fixed center profile if needed for its angular collar. The natural trace-radius condition is $r_n\le Ld$ with fixed $L=C/A+o(1)$.

The child vector, scalar cutoffs and center profile are residual-gauge-invariant in the appropriate Clifford representation. Equivariance of the actual moving vacuum $J$ makes $Ju_N$ a physical slice section. The prescribed chart and cutoff construction therefore apply without gauge averaging that could destroy its norm.

Let $\lambda_{1,n}^D(R)$ denote the first physical Dirichlet energy. Its compact resolvent at fixed rank and the variational principle show that (2) is equivalent, up to an arbitrarily small enlargement of the ball and harmless constants, to

$$
\lambda_{1,n}^D(Cs_n)=O(n^{1/3}).
\tag{11}
$$

Smooth physical approximation in the Dirichlet form norm preserves the first-charge and curvature controls needed above. An enlargement from $C$ to any fixed $C'>C$ supplies a literal interior support margin. No second slow derivative is required by the completed response theorem.

## Conditional physical lift

This paragraph assembles the previously completed operators only after an actual normalized $v_n$ as above has been provided. Set $f=Ju_N$, $\sigma_N=\|s_{\mathrm{can}}u_N\|$, and use the exact finite Schur identity

$$
S_2f=(I+GW_\chi C)Af-GW_\chi Hf-GE_\chi Cf.
\tag{12}
$$

The unchanged inputs give

$$
\begin{gathered}
Af=Js_{\mathrm{can}}u_N+O_{L^2}(N^{-5/6}),\\
\|GW_\chi C\|\le C\delta^2,
\qquad \|Cf\|_{X_k}=O(t),\\
\|GW_\chi Hf\|+\|GE_\chi Cf\|\le CN^{-7/12},
\qquad \delta=O(N^{-1/4}),\quad t=O(N^{1/6}).
\end{gathered}
\tag{13}
$$

The full square-column contraction in (13) uses the explicit low-charge condition (10). The reconstructed metric has the already proved form meaning. Equations (12)–(13) imply

$$
\|S_2f-Js_{\mathrm{can}}u_N\|
\le C\delta^2\sigma_N+CN^{-7/12}.
\tag{14}
$$

The three normal corrections, their actual nested slow cutoffs and the final fast cutoff give a physical vector $\Psi_N$ in the selected charge graph. Their accepted norm and output estimates yield

$$
\begin{aligned}
\|\Psi_N\|^2&=1+O(N^{-1/2}),\\
\|\mathcal Q_v\Psi_N-Js_{\mathrm{can}}u_N\|
&\le C N^{-1/2}\sigma_N+CN^{-7/12}.
\end{aligned}
\tag{15}
$$

In (15), the fast-cutoff copy of $J$ can be used literally; its difference from $J$ has exponentially small norm on the compact slow support and is absorbed in the displayed estimate. The completed inverse itself has not been changed. Its nonlocal tails are handled by the already established cutoff theorem.

Normalize $\widehat\Psi_N=\Psi_N/\|\Psi_N\|$. On physical graph vectors, the actual identity $\|\mathcal Q_v\psi\|^2=q_N[\psi]$ holds for any fixed real unit selected spinor. Therefore

$$
\boxed{
\left|q_N[\widehat\Psi_N]-\sigma_N^2\right|
\le C\left(N^{-1/2}\sigma_N^2
          +N^{-7/12}\sigma_N+N^{-7/6}\right).
}
\tag{16}
$$

Under the strong child condition $q_n[v_n]=O(n^{-1})$, equations (8) and (16) prove (3). This is an actual conditional charge-form energy statement, with no inference about the spectral type of the resulting trial vector. It neither proves that the strong child condition holds nor converts that vector to a positive eigenstate.

There is a finite-dimensional consequence. Fix the child vector, center profile and selected spinor, and let $\xi$ in (7) range over the full relative-center Clifford module, of complex dimension $256$. The normal corrections and their cutoffs define one linear map on this module. Equations (8), (13) and (15) hold uniformly on its unit sphere, and its norm Gram differs from the identity by $O(N^{-1/2})$. It is therefore injective for sufficiently large $N$. The final slow and fast cutoffs put its image inside a physical parent ball of radius $C_*s_N$, with $C_*$ fixed by the geometric constants in (6).

Dirichlet min–max consequently gives, under the same strong compact-child premise,

$$
\boxed{
\lambda_{256,N}^D(C_*s_N)
\le q_n[v_n]+\frac12\|\nabla_c\varphi_N\|^2
     +CN^{-13/12}.
}
\tag{16a}
$$

The near-isometry and uniform form bound are needed before counting this fiber. No claim that sixteen independently chosen corrections coincide is used: a fixed selected physical charge already computes the Hamiltonian form on every vector in this image.

## True spectral packet

The child zero state is not the only possible source of compact data. Let

$$
\Pi_{n,E}=\mathbf1_{[0,E]}(H_n),
\qquad
A_{\chi,E}=\Pi_{n,E}\chi^2\Pi_{n,E},
\qquad
p_{\chi,E}=\|\chi\Pi_{n,E}\|^2,
\tag{17}
$$

where $\chi$ is a real smooth radial cutoff supported in $r_n<R$ and $0\le\chi\le1$. The operator $A_{\chi,E}$ is compact at each fixed rank. Indeed the local physical kinetic estimate from the exact square and bounded local Yukawa coefficient bounds $\chi\Pi_{n,E}$ into the ordinary local $H^1$ space; Rellich compactness on the fixed ball then applies. The Clifford dimension is finite at fixed rank. No uniform compactness constant in $n$ is claimed or needed here.

The accepted zero state gives $p_{\chi,E}>0$ for every nonzero such cutoff. Hence there is a normalized actual spectral vector $\psi$ with

$$
A_{\chi,E}\psi=p_{\chi,E}\psi,\qquad
\psi\in\operatorname{Ran}\Pi_{n,E}.
\tag{18}
$$

Set $v=\chi\psi/\sqrt{p_{\chi,E}}$. Scalar IMS and (18) give the exact normalized identity

$$
\boxed{
q_n[v]=\langle\psi,H_n\psi\rangle
 +\frac{\|\,|\nabla\chi|\psi\|^2}{2p_{\chi,E}}
\le E+\frac{\|\nabla\chi\|_\infty^2}{2p_{\chi,E}}.
}
\tag{19}
$$

For its spectral term, insert $\Pi_{n,E}$ on both sides of $\chi^2$ because $\psi,H_n\psi$ belong to its range. Then

$$
\langle\chi^2\psi,H_n\psi\rangle
=\langle A_{\chi,E}\psi,H_n\psi\rangle
=p_{\chi,E}\langle\psi,H_n\psi\rangle.
\tag{20}
$$

This is the reason the energy in (19) is $E$, rather than $E/p_{\chi,E}$. It neither moves the cutoff through the spectral projection nor assumes a pointwise spectral-energy inequality. The maximizing vector in (18) can contain continuum spectrum.

For a natural-width cutoff, $\|\nabla\chi\|_\infty\le C/s_n$, formula (19) gives the following sufficient conditions, taking for example a genuine child window $E=O(n^{-1})$:

| Desired compact child energy | Sufficient actual concentration |
| --- | --- |
| $q_n[v]=O(n^{1/3})$ | $p_{\chi,E}\ge c n^{-2}$ |
| $q_n[v]=O(n^{-1})$ | $p_{\chi,E}\ge c n^{-2/3}$ |

These are bounds on an actual operator norm. Positivity at each fixed rank is insufficient to establish either displayed rate.

There is also a converse that makes the larger-window formulation precise. If $v$ is normalized, supported where $\chi=1$, and $q_n[v]\le\lambda$, then for every $E>0$,

$$
\|\chi\Pi_{n,E}\|^2
=\|\Pi_{n,E}\chi\|^2
\ge\|\Pi_{n,E}v\|^2
\ge1-\lambda/E.
\tag{21}
$$

Thus weak compact data imply concentration at least $1/2$ in a true window $E=2C_0n^{1/3}$, while strong compact data imply the same concentration in a true $E=O(n^{-1})$ window. Conversely, a concentration bounded below in either respective window gives the corresponding compact data by (19), because $s_n^{-2}=O(n^{-5/3})$ is smaller than both target energy scales. Up to a fixed inner/outer radius collar and fixed energy constants, compact-data availability is therefore equivalent to nonvanishing observation of the relevant actual spectral window.

## Radial cutoff criterion

Let $\Omega_n$ be the accepted normalized physical child zero state and let $w_n(r)\,dr$ be its actual radial probability law:

$$
w_n(r)=r^{D_n-1}\int_{\mathbb S^{D_n-1}}
          \|\Omega_n(r\omega)\|^2\,d\omega,
\qquad D_n=9(n^2-1),\qquad
M_n(x)=\int_0^xw_n(r)\,dr.
\tag{22}
$$

For a real radial cutoff, the exact selected-charge product rule gives

$$
v_\zeta=\frac{\zeta\Omega_n}{\|\zeta\Omega_n\|},\qquad
q_n[v_\zeta]
=\frac{\frac12\int_0^R|\zeta'|^2w_n\,dr}
       {\int_0^R\zeta^2w_n\,dr}.
\tag{23}
$$

Define the optimal cutoff energy and the radial resistance quantity by

$$
\begin{aligned}
\lambda_{\mathrm{cut},n}(R)
&=\inf_{\zeta\ne0,\,\zeta(R)=0}
\frac{\frac12\int_0^R|\zeta'|^2w_n\,dr}
       {\int_0^R\zeta^2w_n\,dr},\\
B_n(R)&=\sup_{0<x<R}
M_n(x)\int_x^R\frac{dt}{w_n(t)}.
\end{aligned}
\tag{24}
$$

The form infimum in (24) can equivalently use smooth cutoffs constant near zero and supported strictly inside $R$. These yield actual compact physical vectors in (23), and approximation preserves their norm and charge energy. The criterion is

$$
\boxed{\qquad
\frac1{8B_n(R)}\le\lambda_{\mathrm{cut},n}(R)
\le\frac1{2B_n(R)}.
\qquad}
\tag{25}
$$

For the actual smooth zero state, $w_n(r)>0$ at every $r>0$. If it vanished at $r_0$, continuity would make $\Omega_n$ vanish on the entire sphere. Its restriction to the ball, extended by zero, would then be a physical compact $H^1$ vector because its boundary trace is zero. The distributional first-order product rule would make every charge kill that extension. It is nonzero by unique continuation, contradicting uniqueness of the global zero state and the impossibility of a nonzero compactly supported analytic zero mode. Thus the integrals in (24) beginning at $x>0$ are ordinary finite resistance integrals. The regular local behavior of $\Omega_n$ at zero also ensures that $B_n(R)$ is finite at fixed rank and radius.

To prove the upper bound, write $S_x=\int_x^Rdt/w_n(t)$ and choose the capacitary cutoff

$$
\zeta_x(r)=
\begin{cases}
1,&0\le r\le x,\\
S_x^{-1}\displaystyle\int_r^R\frac{dt}{w_n(t)},&x<r<R,\\
0,&r\ge R.
\end{cases}
\tag{26}
$$

Cauchy–Schwarz applied to the total drop of one shows that this is the least-energy transition with its stated plateau and boundary values. Its energy numerator is $1/(2S_x)$ and its exact normalization is

$$
\|\zeta_x\Omega_n\|^2
=M_n(x)+S_x^{-2}\int_x^R
       \left(\int_r^R\frac{dt}{w_n(t)}\right)^2w_n(r)\,dr.
\tag{27}
$$

In particular its Rayleigh quotient is at most $[2M_n(x)S_x]^{-1}$. Taking the supremum in (24) proves the upper half of (25). The transition norm in (27) can improve this estimate; it is not discarded in the actual normalized vector.

For the lower bound suppress $n$ and put $S(r)=\int_r^Rdt/w(t)$. Weighted Cauchy–Schwarz gives, for a cutoff with zero outer trace,

$$
|\zeta(r)|^2
\le2\sqrt{S(r)}\int_r^R
       |\zeta'(t)|^2w(t)\sqrt{S(t)}\,dt.
\tag{28}
$$

Indeed the second Cauchy–Schwarz factor is $\int_r^R[ w(t)\sqrt{S(t)}]^{-1}dt=2\sqrt{S(r)}$. Integration by parts and $M(r)S(r)\le B$ imply

$$
\begin{aligned}
\int_0^t\sqrt{S(r)}w(r)\,dr
&\le M(t)\sqrt{S(t)}
   +\frac12\int_0^t\frac{M(r)}{w(r)\sqrt{S(r)}}\,dr\\
&\le\frac{2B}{\sqrt{S(t)}}.
\end{aligned}
\tag{29}
$$

One may first integrate from a positive inner endpoint and drop its nonpositive boundary term. Integrating (28), interchanging nonnegative integrals, and applying (29) yields

$$
\int_0^R\zeta^2w\,dr
\le4B\int_0^R|\zeta'|^2w\,dr,
\tag{30}
$$

which proves the lower half of (25). The form closure gives the general case.

For an exact version, the positive Green operator on $L^2((0,R),w_n\,dr)$ has kernel

$$
(T_Rf)(r)=\int_0^R
 \left(\int_{\max(r,t)}^R\frac{ds}{w_n(s)}\right)
 f(t)w_n(t)\,dt.
\tag{31}
$$

Integrating $-(w_n\zeta')'=w_nf$ with zero outer trace and natural zero inner flux gives (31). Therefore

$$
\lambda_{\mathrm{cut},n}(R)=\frac1{2\|T_R\|},\qquad
B_n(R)\le\|T_R\|\le4B_n(R).
\tag{32}
$$

The single-supremum quantity in (24) thus measures the exact cutoff problem within a universal factor four, rather than providing only one chosen cutoff's sufficient estimate.

## Conditional radial shape

At $R=Cs_n$ define $\Xi_n(C)=B_n(Cs_n)/s_n^2$. The uniform cutoff-existence criteria furnished by (25) are

$$
\boxed{
\begin{aligned}
\lambda_{\mathrm{cut},n}(Cs_n)=O(n^{1/3})
&\quad\Longleftrightarrow\quad \Xi_n(C)\gtrsim n^{-2},\\
\lambda_{\mathrm{cut},n}(Cs_n)=O(n^{-1})
&\quad\Longleftrightarrow\quad \Xi_n(C)\gtrsim n^{-2/3}.
\end{aligned}}
\tag{33}
$$

The first exact scale is $(n^2-1)^{-1}$ and the second is $n^{4/3}/(n^2-1)$; the powers in (33) are their large-rank forms. In unscaled units, the corresponding resistance bounds are $B_n(Cs_n)\gtrsim n^{-1/3}$ and $B_n(Cs_n)\gtrsim n$.

These conditions depend only on the radial distribution conditioned on the ball. In fact let

$$
g_{n,C}(y)=\frac{s_nw_n(s_ny)}{M_n(Cs_n)},\qquad
F_{n,C}(x)=\int_0^xg_{n,C}(y)\,dy.
\tag{34}
$$

Changing variables in (24) gives

$$
\boxed{\quad
\Xi_n(C)=\sup_{0<x<C}
F_{n,C}(x)\int_x^C\frac{dy}{g_{n,C}(y)}.
\quad}
\tag{35}
$$

The total ground-state probability $M_n(Cs_n)$ cancels exactly. Consequently a probability lower bound is sufficient but not necessary for the normalized zero-state cutoff construction. Even a very small probability in the ball can give useful data if the conditional law has enough radial resistance. This does not assert that the actual law has that property.

For comparison, Cauchy–Schwarz on any $0<a<b\le Cs_n$ gives

$$
B_n(Cs_n)\ge
\frac{(b-a)^2M_n(a)}{M_n(b)-M_n(a)}.
\tag{36}
$$

With $b-a$ a fixed multiple of $s_n$, (36) recovers the shell/interior sufficient ratios $O(n^2)$ for the weak data and $O(n^{2/3})$ for the strong data. The latter is the earlier [proper-block cutoff criterion](core-trial.md#internal-zero-state-cutoff-for-a-proper-block). Formula (35) can also detect a narrow low-density interval that those coarse shell ratios miss.

A local sufficient condition can be phrased using the reverse hazard $h_n(r)=M_n'(r)/M_n(r)$. If

$$
h_n(r)\le K_n/s_n
\quad\text{on some }[a,a+s_n/K_n]\subset(0,Cs_n),
\tag{37}
$$

then $M_n(r)\le M_n(a)e^{K_n(r-a)/s_n}$ there and

$$
\Xi_n(C)\ge\frac{1-e^{-1}}{K_n^2}.
\tag{38}
$$

Indeed $w_n=h_nM_n\le(K_n/s_n)M_n(a)e^{K_n(r-a)/s_n}$, and integration of its reciprocal proves (38). Thus $K_n=O(n)$ on an interval of length comparable to $n^{-1/6}$ is sufficient for the weak scale, while $K_n=O(n^{1/3})$ on an interval of length comparable to $n^{1/2}$ is sufficient for the strong scale. These are concrete sufficient local shape estimates, not asserted properties of the ground state.

## Lower-radius restriction

The [balanced physical charge barrier](core-balanced-barrier.md) applies to every compact physical child vector, including the constructions above. Put $d_n=n^2-1$, $D_n=9d_n$ and

$$
\begin{gathered}
\rho_{\mathrm{bal}}=
\left(\frac{81}{16\sqrt2}\right)^{1/3},\\
g_n(C)=\left(
\frac{9-2/d_n}{2C}
-\frac{8\sqrt2 C^2}{9-2/d_n}\right)_+^2.
\end{gathered}
\tag{39}
$$

Its finite-rank inequality is

$$
\lambda_{1,n}^D(Cs_n)
\ge\frac{d_n^2}{2s_n^2}g_n(C).
\tag{40}
$$

For every fixed $C<\rho_{\mathrm{bal}}$, the right side is of order $n^{7/3}$. Thus even the weak data in (2) are impossible in such a ball. Combining (40) with the upper half of (25) gives the unconditional shape restriction

$$
\boxed{\quad
\Xi_n(C)\le\frac1{d_n^2g_n(C)}=O(n^{-4}),
\qquad C<\rho_{\mathrm{bal}}.
\quad}
\tag{41}
$$

This is incompatible with either threshold in (33). It shows why positivity of the cutoff norm at each rank cannot be used to normalize an arbitrarily small natural core at low charge cost.

The exact same barrier also gives a quantitative moving-radius necessity. Define its finite-rank turning radius

$$
R_{*,n}=\left(\frac{(D_n-2)^2}{4\kappa_n}\right)^{1/3},
\qquad a_n=\frac{D_n-2}{2\sqrt2}.
\tag{42}
$$

For $R\le R_{*,n}$ the positive square root of the lower bound is

$$
\frac{a_n}{R}\left[1-(R/R_{*,n})^3\right]
\ge\frac{3a_n}{R_{*,n}^2}(R_{*,n}-R).
\tag{43}
$$

To verify the last inequality, the magnitude of the derivative of $a_n/R-a_nR^2/R_{*,n}^3$ is minimized at $R_{*,n}$ on this interval. Hence a normalized physical vector supported in $B_R$ with energy at most $\lambda_n$ must satisfy

$$
R\ge R_{*,n}-\frac{R_{*,n}^2}{3a_n}\sqrt{\lambda_n}.
\tag{44}
$$

Since $R_{*,n}^2/a_n\asymp n^{-1/3}$, the possible deficit below this barrier radius is only $O(n^{-1/6})$ for the weak energy $O(n^{1/3})$, and $O(n^{-5/6})$ for the strong energy $O(n^{-1})$. This is a necessary condition from the existing barrier, not an upper construction at or beyond its turning radius.

For the true spectral-packet version, the established nested-cutoff proof extends without change to every energy sequence $E_n=o(n^{7/3})$:

$$
\left\|\mathbf1_{\{r_n\le C_0s_n\}}
\mathbf1_{[0,E_n]}(H_n)\right\|
\le C e^{-c n^2},\qquad C_0<\rho_{\mathrm{bal}}.
\tag{45}
$$

Choose $C_0<C_1<\rho_{\mathrm{bal}}$, scale $X=s_ny$, and normalize the Hamiltonian by $2s_n^2/d_n^2$. Its Dirichlet gap on $|y|<C_1$ is a fixed $\nu>0$, and its spectral ceiling tends to zero under the stated assumption on $E_n$. For $J$ nested cutoffs with gradient $O(J)$, scalar IMS gives $m_j\le C J/d_n\,m_{j-1}$ on that spectral range. Taking $J$ a sufficiently small fixed multiple of $d_n$ gives (45). The spectral pairing is bounded using the norm of the compressed multiplier, as in (20), rather than a pointwise energy estimate. In particular (45) covers both $E_n=O(n^{-1})$ and the larger weak window $E_n=O(n^{1/3})$ in (21).

## Remaining input

No available estimate proves (33) or the corresponding lower bound in (17) at any fixed sufficiently large $C$. Ground-state uniqueness and local regularity give positivity, not its rank dependence. The accepted finite moments have rank-dependent constants involving an uncontrolled exterior starting radius. The global radial derivative and inverse-radius estimates constrain low states but do not bound the conditional normalization or radial resistance inside a specified larger ball.

The completed new reduction is therefore precise. A bound $\Xi_n(C)\gtrsim n^{-2}$ supplies the actual weak compact zero-state data for the forty-third-batch interaction theorem. The stronger $\Xi_n(C)\gtrsim n^{-2/3}$ supplies actual strong compact data and then the physical energy and finite-dimensional conclusions (3) and (16a). Alternatively the true spectral concentration in (19) supplies these data without a zero-state ansatz. Neither route currently establishes its required lower bound. The conditional lift is complete at the selected charge-form level once that input is given; the original positive point-spectrum problem remains unresolved.

## Forty-fifth-batch continuation

The [actual radial descent theorem](binary-radial-availability.md) proves that a first logarithmic-slope descent to order $n$ before $Cs_n$ automatically supplies the weak resistance lower bound used here. Its anticommutator keeps the full angular profile. The balanced barrier supplies a lower location for that descent, while the required uniform upper radius and the stronger resistance threshold remain unproved.

The forty-sixth-batch [radial cancellation calculation](binary-radial-cancellation.md) also supplies the weak compact datum directly by freezing the normalized angular profile at a first weak-frequency crossing and using a compact radial packet. Its $O(n^{1/3})$ energy bound is conditional on that crossing occurring in a fixed natural-radius ball; the required uniform upper radius remains unproved.
