# Cluster extraction and internal mass

## Result

Approximate commutation does not, by itself, yield a proper cluster decomposition that simultaneously retains almost all colors, retains almost all Hilbert–Schmidt radius, has polynomially bounded minimum separation, and has internal diameters negligible relative to separation. This failure already occurs for bounded, exactly commuting, traceless matrices in one spatial direction.

A finite Cantor cloud gives a quantitative sharp obstruction. For every fixed polynomial exponent $C>0$, choose $a>\max(C,1)$. There are normalized commuting rank-$N$ tuples, along $N=2^m$, such that every retained proper partition with normalized gap at least $\delta=N^{-C}$ and local diameter-to-gap ratio at most $\tau$ satisfies

$$
\boxed{
\frac{\text{retained color count}}N
\le K_a\left(\tau^{1/a}+N^{C/a-1}\right).}
\tag{1}
$$

Every color has comparable squared radius, so the retained Hilbert–Schmidt radius obeys the same upper bound. Thus if $\tau\to0$, the retained fraction tends to zero, even when $\tau$ tends to zero arbitrarily slowly.

The result applies to actual subspaces spanned by the commuting color eigenvectors. It does not forbid moving centers to obtain a commuting approximation: the necessary motion can be comparable to the desired separation, which does not give a tube whose error is negligible relative to that separation. It also does not construct low-energy BFSS states on these clouds. The dynamical step needed to exclude them from low-energy states remains separate.

For channel energy accounting, the full internal Hamiltonians must remain. If $N=\sum_a n_a$, $\alpha_a=n_a/N$, $\varepsilon_a$ is an internal block energy, and $k_a$ is its center momentum, the decoupled channel model has

$$
\boxed{
2NE=\sum_a\frac{2n_a\varepsilon_a+|k_a|^2}{\alpha_a}.}
\tag{2}
$$

Neither discarding $o(N)$ colors nor separating their centers implies that their contribution to ambient finite mass is negligible. A blockwise version of the interior radius bound supplies a concrete additional dynamical constraint, described below, but transferring it to arbitrary full BFSS eigenvectors requires the channel reduction that geometry alone cannot provide.

## Normalization and local separation

For a commuting traceless tuple, write its joint eigenvalues as $z_1,\ldots,z_N\in\mathbb R^9$, and put

$$
\sum_jz_j=0,\qquad
R^2=\sum_j|z_j|^2,\qquad
x_j=\frac{\sqrt N}{R}z_j.
$$

Then $N^{-1}\sum_j|x_j|^2=1$. For a retained index set $T$ and a proper partition $T=\bigsqcup_{i=1}^s C_i$, $s\ge2$, define

$$
D_i=\operatorname{diam}\{x_j:j\in C_i\},\qquad
\ell_i=\operatorname{dist}(C_i,T\setminus C_i).
$$

The local separation requirement used in (1) is

$$
\ell_i\ge\delta,\qquad D_i\le\tau\ell_i
\quad\text{for every }i.
\tag{3}
$$

It is weaker than the global requirement $\max_iD_i\le\tau\min_i\ell_i$. A hierarchy is obstructed whenever it is required to produce a nontrivial retained partition meeting (3). Merely drawing a tree whose parent contains all colors imposes no such conclusion.

A normalized gap $\delta$ corresponds to physical separation

$$
\rho=\frac R{\sqrt N}\delta.
\tag{4}
$$

For example, at $R=N^p$, asking for $\rho\ge N^\gamma$ requires $\delta\ge N^{-(p-1/2-\gamma)}$. Therefore the obstruction covers any fixed polynomial radius and positive polynomial physical-gap requirement, by choosing the Cantor exponent appropriately. It is an obstruction to a universal deduction from commutator bounds, not an assertion about the support of actual eigenstates.

## Cantor color cloud

Fix $q=2^{-a}<1/2$, $N=2^m$, and let $\sigma=(\sigma_0,\ldots,\sigma_{m-1})\in\{-1,1\}^m$. Set

$$
A_m=\left(\sum_{j=0}^{m-1}q^{2j}\right)^{-1/2},
\qquad
x_\sigma=A_m\sum_{j=0}^{m-1}\sigma_jq^j\,e_1.
\tag{5}
$$

Uniform averaging over the signs gives

$$
\frac1N\sum_\sigma x_\sigma=0,\qquad
\frac1N\sum_\sigma|x_\sigma|^2=1.
$$

Moreover,

$$
\sqrt{1-q^2}\frac{1-2q}{1-q}
\le |x_\sigma|
\le\frac1{1-q}.
\tag{6}
$$

In particular, there is no large-eigenvalue concentration: the diagonal matrix with entries $x_\sigma$ has an operator norm bounded independently of $N$, and every color contributes a fixed multiple of $1/N$ to normalized squared radius. Taking this as one matrix and the other eight matrices zero makes the BFSS commutator defect identically zero.

Let $\mu=N^{-1}\sum_\sigma\delta_{x_\sigma}$ and $d=1/a$. The smallest spacing satisfies

$$
s_m=2A_mq^{m-1}\asymp_q q^m\asymp_q N^{-a}.
\tag{7}
$$

A prefix cylinder of depth $h$ fixes the first $h$ signs. It has mass $2^{-h}=q^{hd}$ and diameter at most $b_qq^h$, where $b_q=2/(1-q)$. Distinct depth-$h$ cylinders have separation at least $c_qq^{h-1}$ for a constant $c_q>0$.

These facts imply the elementary finite counting estimates

$$
c'_qr^d\le\mu(B(x,r))\le C'_qr^d,
\qquad
s_m\le r\le\operatorname{diam}\{x_\sigma\},
\tag{8}
$$

for every support point $x$. For the lower bound, choose $h$ so that a whole depth-$h$ cylinder fits into $B(x,r)$; its mass is bounded below by a constant times $r^d$. For the upper bound, choose $h$ with $q^h\le r<q^{h-1}$: an interval of length $2r$ meets only a $q$-dependent bounded number of depth-$h$ cylinders. Below $s_m$, a ball contains at most one point. Thus an upper bound valid at every radius is

$$
\mu(B(x,r))\le C_q\max(r,s_m)^d.
\tag{9}
$$

No continuum limit or external regularity theorem is needed.

Take a retained partition satisfying (3), choose $x_i\in C_i$, and put

$$
r_i=\max(D_i/\tau,\delta).
$$

Then $r_i\le\ell_i$. For distinct clusters $i,j$,

$$
\max(r_i,r_j)
\le\operatorname{dist}(C_i,C_j)
\le|x_i-x_j|.
$$

Consequently the ambient balls $B(x_i,r_i/3)$ are disjoint. Properness also gives $r_i\le\operatorname{diam}\{x_\sigma\}$.

Assume $\delta/s_m\to\infty$, which holds for $\delta=N^{-C}$ and $a>C$. If $D_i>0$, then $D_i\ge s_m$, and (8)–(9) give

$$
\mu(C_i)\le C_qD_i^d
\le K_q\tau^d\mu(B(x_i,r_i/3)).
$$

If $D_i=0$, the cluster is a singleton and

$$
\mu(C_i)=\frac1N
\le\frac{K_q}{N\delta^d}\mu(B(x_i,r_i/3)).
$$

Summing over the disjoint balls proves

$$
\boxed{
\mu(T)\le K_q\left(\tau^d+\frac1{N\delta^d}\right).}
\tag{10}
$$

By (6), the same expression, with another constant, bounds $N^{-1}\sum_{\sigma\in T}|x_\sigma|^2$. Recentring the retained cloud only decreases that squared radius.

The estimate is sharp up to $q$-dependent constants. Choose a depth $h$ whose cylinder separations are comparable to $\delta$, so there are $\asymp_q\delta^{-d}$ cylinders. Inside each, retain one descendant cylinder of depth $h+t$, with $q^t\asymp_q\tau$. This keeps fraction $\asymp_q\tau^d$ and meets (3), provided $h+t\le m$. If that depth exceeds $m$, retain one singleton in each depth-$h$ cylinder, keeping fraction $\asymp_q(N\delta^d)^{-1}$. Thus the largest attainable retained fraction is comparable to

$$
\max\left\{\tau^d,\frac1{N\delta^d}\right\}.
\tag{11}
$$

For a single cloud sequence that defeats every fixed choice of $C$, take $q_m=2^{-(2+v_2(m))}$, where $v_2(m)$ is the exponent of $2$ dividing $m$. Every fixed integer $a\ge2$ recurs infinitely often. Given $C$, select such an $a>C$ and apply (10) on that subsequence. The matrices remain uniformly bounded, with every squared eigenvalue bounded above and below by absolute positive constants.

## All-color exponential loss

There is a complementary universal theorem if every color must remain. For the strong global condition

$$
M(\mathcal P)=\max_{C\in\mathcal P}\operatorname{diam}C
\le\tau\,g(\mathcal P),\qquad
g(\mathcal P)=\min_{C\ne C'}\operatorname{dist}(C,C'),
\qquad 0<\tau<1,
$$

the optimal worst-case guaranteed gap is, up to absolute constants,

$$
\boxed{
\frac R{\sqrt N}
\left(\frac{\tau}{1+\tau}\right)^{N-2}.}
\tag{12}
$$

Here the cloud is centered and has raw squared radius $R^2$. This is an exponential rank loss, even for line clouds.

To prove the lower bound, set $D=\operatorname{diam}\{z_j\}$, $b=1+1/\tau$, and $g_0=Db^{-(N-2)}$. Start with singleton clusters. If the current minimum gap $g$ is at least $g_0$ and the maximum diameter is at most $\tau g$, stop; otherwise merge a closest pair. If $S$ is the sum of cluster diameters, the update obeys

$$
S_{\mathrm{new}}\le S+g,\qquad
g<\max(g_0,S/\tau).
$$

After the first merge, $S_1<g_0$, and induction gives $S_k<g_0b^{k-1}$. A full merge would imply $D=S_{N-1}<g_0b^{N-2}=D$, a contradiction. The algorithm therefore stops with a proper partition. Since

$$
R^2=\frac1N\sum_{i<j}|z_i-z_j|^2
\le\frac{N-1}{2}D^2,
$$

its gap is at least $\sqrt{2/(N-1)}\,R\,b^{-(N-2)}$.

The exponential dependence is sharp. For $2<q<b$, the line cloud

$$
0,\ a,\ aq,\ldots,aq^{N-2}
$$

admits only the singleton proper partition under the global condition. Any nonsingleton gives maximum diameter at least $a$, forcing the first two points into the same cluster. Once that cluster contains a prefix through $z_j$, the next gap $(q-1)z_j<z_j/\tau$ forces the next point into it. This eventually contradicts properness. Hence the largest admissible gap is $a=Dq^{-(N-2)}$.

The $R/\sqrt N$ normalization is also sharp. For balanced $m+n=N$, form a cascade $A$ of $m$ points with first gap $a$ and diameter $D_A=aq^{m-2}$, and a cascade $B$ of $n$ points with first gap $(q-1)D_A$ and diameter $D_B=a(q-1)q^{N-4}$. Place $B$ in $[0,D_B]$ and $A$ in $[qD_B,qD_B+D_A]$. A nonsingleton first forces all of $A$ together, then all of $B$, and finally both together. Thus only singletons remain admissible. Cross pairs give

$$
R^2\ge\frac{mn}{N}\bigl((q-1)D_B\bigr)^2.
$$

Taking $q=b-(b-2)/(2N)$ yields an admissible best gap at most

$$
\frac{16R}{\sqrt{N-1}}b^{-(N-2)}.
$$

This construction proves (12) for $N\ge4$ up to absolute constants. It is specifically an all-color result; the Cantor construction gives the stronger obstruction when deletion is allowed.

## Rank, radius, and physical gap

Two simpler configurations clarify the quantities that an extraction argument must preserve.

For the evenly spaced line cloud,

$$
z_j=h\left(j-\frac{N+1}{2}\right)e_1,\qquad
h^2=\frac{12R^2}{N(N^2-1)},
\tag{13}
$$

delete $d=o(N)$ colors and impose the strong global condition with any fixed $\tau<1$. All retained clusters must eventually be singletons, and the retained minimum separation is exactly $h$. Therefore a diverging minimum physical gap requires

$$
R/N^{3/2}\longrightarrow\infty.
\tag{14}
$$

One quantitative proof is as follows. If adjacent cluster hulls have gaps at least $L>1$ times the larger diameter, let $M$ count retained points in nonsingleton clusters and put $a_0=\lceil L\rceil-1$. In units of lattice spacing, write $w_j$ for cluster spans and $g_j$ for intervening gaps. If $W=\sum_jw_j$ and $s$ clusters are nonsingletons,

$$
d\ge a_0\sum_j\max(w_j,w_{j+1}),\qquad
M\le W+s,\qquad
2\sum_j\max(w_j,w_{j+1})\ge W+s-2.
$$

Thus $M\le2+2d/a_0=o(N)$. There are $N-o(N)$ singleton colors, so two have consecutive original indices. The global minimum gap is therefore $h$, and every nonsingleton would violate its diameter bound $\tau h<h$.

This line cloud retains its radius after almost-full color retention: any retained set of $n=N-d$ colors, recentered at its own mean, satisfies

$$
R_{\mathrm{ret}}^2
\ge R^2\frac{n(n^2-1)}{N(N^2-1)}.
\tag{15}
$$

This follows from the variance identity and the fact that increasing distinct integer indices have pair differences at least those of consecutive integers.

The opposite behavior is possible. Take $k=o(N)$ satellite colors and $n=N-k$ core colors, set $\nu=kn/N$, and choose a centered core cloud $y_j$ with raw radius $r=\theta R$. Put

$$
D=\frac{R\sqrt{1-\theta^2}}{\sqrt\nu},\qquad
z_{\mathrm{sat}}=\frac nNDe_1,\qquad
z_{\mathrm{core},j}=-\frac kNDe_1+y_j.
$$

Then

$$
R^2=\nu D^2+r^2,\qquad
\frac{R_{\mathrm{sat}}^2}{R^2}=\frac nN(1-\theta^2),
\qquad
\frac{R_{\mathrm{core,recentered}}^2}{R^2}=\theta^2.
\tag{16}
$$

Taking $\theta\to0$ allows deletion of $o(N)$ colors to remove almost all radius. If the core itself is evenly spaced,

$$
\frac{\operatorname{diam}(\mathrm{core})}{D}
=
\frac{\theta}{\sqrt{1-\theta^2}}
\sqrt{\frac{12k(n-1)}{N(n+1)}}\longrightarrow0
$$

even for fixed $\theta<1$. Thus excellent operator-scale geometric separation can coexist with a core of rank $N-o(N)$ and with substantial internal raw radius. These are different norms and must not be conflated.

## Exact internal energy accounting

The following statements concern the decoupled channel model. They do not identify it with a restriction of the full BFSS operator.

For a partition $N=\sum_a n_a$, write

$$
X_I=\bigoplus_a(c_{aI}1_{n_a}+Y_{aI}),
\qquad
\operatorname{Tr}Y_{aI}=0,\qquad
\sum_an_ac_a=0.
$$

The trace metric splits as

$$
\sum_I\operatorname{Tr}(dX_I)^2
=
\sum_{a,I}\operatorname{Tr}(dY_{aI})^2
+\sum_an_a|dc_a|^2.
\tag{17}
$$

The internal commutator and Yukawa polynomials retain their canonical rank-$n_a$ coefficients. Choose an orthonormal basis $u^\ell$ of the orthogonal complement of $(\sqrt{n_a})_a$, and set

$$
q_\ell=\sum_au^\ell_a\sqrt{n_a}\,c_a,\qquad
k_a=\sqrt{n_a}\sum_\ell u^\ell_a p_\ell.
$$

Then

$$
\sum_an_a|dc_a|^2=\sum_\ell|dq_\ell|^2,\qquad
\sum_ak_a=0,\qquad
T_{\mathrm{center}}=\frac12\sum_\ell p_\ell^2
=\sum_a\frac{|k_a|^2}{2n_a}.
$$

The model Hamiltonian is

$$
H_{\mathrm{ch}}=\sum_a h_{n_a}+T_{\mathrm{center}},\qquad h_1=0.
\tag{18}
$$

Center fermions have zero Hamiltonian. Defining $M_a^2=2n_a\varepsilon_a$ and $\alpha_a=n_a/N$ gives (2), including its version for expectations of the nonnegative channel terms.

For $2NE\le b$, each $M_a^2\le b\alpha_a$, but a sublinear block can still contribute a nonzero ambient mass:

$$
\alpha_a\to0,\qquad
M_a^2\sim C\alpha_a
\quad\Longrightarrow\quad
M_a^2/\alpha_a\to C.
$$

Negligibility requires $M_a^2=o(\alpha_a)$, equivalently $N\varepsilon_a\to0$. A macroscopic block can instead carry the entire finite mass while $T_{\mathrm{center}}\to0$.

Any binary hierarchy has an exact Jacobi formulation. At an internal node $v$ with child ranks $n_L,n_R$, put

$$
n_v=n_L+n_R,\qquad
\nu_v=\frac{n_Ln_R}{n_v},\qquad
q_v=\sqrt{\nu_v}(c_L-c_R).
$$

Repeated weighted variance identities yield

$$
H_{\mathrm{ch}}
=\sum_{\text{leaf }a}h_{n_a}
+\frac12\sum_{\text{internal }v}p_{q_v}^2,
$$

and the mass recursion

$$
\boxed{
M_v^2=\frac{n_v}{n_L}M_L^2+
\frac{n_v}{n_R}M_R^2+n_v|p_{q_v}|^2.}
\tag{19}
$$

Thus a hierarchy does not remove internal threshold energies.

For the center dilation $A_c=\frac12\sum_\ell(q_\ell\cdot p_\ell+p_\ell\cdot q_\ell)$,

$$
i[H_{\mathrm{ch}},A_c]=2T_{\mathrm{center}}.
$$

On an internal bound-state tensor factor with threshold $\lambda=\sum_a\varepsilon_a$,

$$
2N\,i[H_{\mathrm{ch}},A_c]
=2\bigl(2NH_{\mathrm{ch}}-2N\lambda\bigr).
\tag{20}
$$

Broad translated center packets can have arbitrarily small kinetic energy at arbitrarily large separation. Therefore geometric separation does not bound $E-\lambda$ from below.

There is also a conditional rank-inflation observation. If positive internal point energies satisfy $\varepsilon_j\in\mathcal P_{m_j}$ and $2m_j\varepsilon_j\to0$, then for any prescribed $\mu^2>0$,

$$
N_j=\left\lfloor\frac{\mu^2}{2\varepsilon_j}\right\rfloor
\quad\Longrightarrow\quad
\frac{m_j}{N_j}\to0,\qquad
2N_j\varepsilon_j\to\mu^2.
\tag{21}
$$

An excited $m_j$-block plus scalar spectators gives decoupled channel thresholds in that ambient finite-mass window. This constructs neither full-rank eigenvectors nor a rank-uniform embedding of the channel. It shows why discarding sublinear blocks or excluding only their intrinsic positive finite-mass accumulation cannot close the threshold problem.

## A dynamical condition beyond geometry

The internal radius bound provides a concrete possible discriminator. Let $\Psi$ be a normalized channel form state with

$$
q_{\mathrm{ch}}(\Psi)\le b/(2N).
$$

Because all channel terms in (18) are nonnegative, every rank-$n$ internal form expectation is at most $b/(2N)$. Applying the vector-valued [interior form bound](interior-escape.md) to this factor gives, for every fixed $0<c<3/8$ and $d_n=n^2-1$,

$$
\Pr_\Psi\{r_n\le c\sqrt{d_n}\,n^{-1/6}\}
\le
\frac{bc^2}{2N(81/32-48c^3)d_n n^{1/3}}
+
\frac{\pi^2}{8(81/32-48c^3)d_n^2}.
\tag{22}
$$

For $n\to\infty$, this tends to zero uniformly when $N\ge n$. This uses only a form-energy bound and retains entanglement with the other channel factors.

There is a stronger conditional statement for the exact channel spectral subspace. If

$$
\Psi\in\operatorname{Ran}\mathbf1_{[0,b/(2N)]}(H_{\mathrm{ch}}),
\qquad \|\Psi\|=1,
$$

then positivity and strong commutation of the terms in (18) imply, for every block of rank $n$,

$$
\bigl(\mathbf1_{[0,b/(2N)]}(h_n)\otimes1\bigr)\Psi=\Psi,
\qquad
\frac{b}{2N}\le\frac{b}{2n}.
$$

The block need not be in a product state. Its reduced density operator has spectral support in the indicated internal interval. Applying [Radial barrier](radial-barrier.md) on that factor gives, for each fixed $0<c<3/4$,

$$
\boxed{
\Pr_\Psi\{r_n\le c s_n\}
\le
\exp\!\left[-\kappa_c n^2
+O_b(n^{1/3}+\log n)\right],
\qquad s_n=\sqrt{n^2-1}\,n^{-1/6},
\quad\kappa_c>0.}
\tag{22a}
$$

At any fixed deeper radius $L\sqrt n$,

$$
\boxed{
\Pr_\Psi\{r_n\le L\sqrt n\}
\le
\exp\!\left[-3n^2\log n+O_{b,L}(n^2)\right].}
\tag{22b}
$$

Equivalently, the internal radial estimates bound the norm of the corresponding spatial cutoff composed with the internal spectral projection; tensoring with the other factors preserves that norm. This proves the same bounds for entangled channel vectors. The estimates are uniform in the ambient rank $N\ge n$. They remain conditional on the decoupled model and do not transfer its block spectral projections to the full BFSS operator.

A commuting internal $n$-point cloud of diameter $L$ has recentered raw radius at most $\sqrt n\,L$. A tube of raw width $w$ around it has internal radius at most $\sqrt n\,L+w$. Hence such a channel state cannot put substantial probability in a tube satisfying

$$
\sqrt n\,L+w\le c\sqrt{d_n}\,n^{-1/6}.
\tag{23}
$$

At the level of scales, a retained internal block must have $L+w/\sqrt n\gtrsim n^{1/3}$ unless its rank remains bounded.

For the physical Cantor hierarchy at $R=N^p$, a depth-$h$ cylinder has

$$
n_h=Nq^{hd},\qquad
L_h\asymp_q N^{p-1/2}q^h,\qquad d=1/a.
$$

The relation $L_h\asymp n_h^{1/3}$ occurs at the physical scale

$$
L_h\asymp
N^{[1-d(p-1/2)]/(3-d)}.
\tag{24}
$$

If $a>p-1/2$, this scale and the corresponding block rank diverge. Deeper exact Cantor localization conflicts with (22) in the decoupled channel model. Thus the geometric counterexample is not evidence for an actual low-energy eigenstate: block dynamics could remove it.

For the full BFSS operator, one cannot simply replace (18) by an operator inequality that discards the cross-block coupling. Establishing an appropriate localized internal-energy estimate, including fast-mode cancellation and chart errors, is the substantive missing step. The geometric and mass formulas identify that step more precisely; they do not settle the positive point-spectrum question.
