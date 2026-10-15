# A physical barrier from quadratic spectral moments

## Result

The actual compact low spectrum cannot concentrate where both the quadratic purity excess and its weighted spectral variance are small. This gives a larger forbidden angular region than a sufficiently narrow minimum-operator-radius cone. It also excludes, without a balanced-cap premise, the entire purity tube

$$
\operatorname{Tr}(Q-I/N)^2\le \kappa N^{-4/3}
\tag{1}
$$

for a sufficiently small fixed $\kappa>0$ depending on the compact bulk radius.

The gap is an order-one full physical native gap. The actual global and native low spectral observations are exponentially small at rate $\exp(-cN^{5/3})$. A real scalar multiplier removes the forbidden region with the same norm and square-root-form error. It preserves every physical Spin(9) type, both parities and the full Clifford module. The result is a restriction on actual low spectral vectors, not a claim about an auxiliary scalar oscillator.

This is a sixty-fifth-batch derivation, pending independent review. The accepted [minimal-cone calculation](core-quadratic-minimal-cone.md) supplies the exact spherical Laplacian identity and physical charge barrier. Its unchanged proof is not independently audited. New work below uses higher spectral moments to enlarge the angular domain, improves the cutoff derivative scale, and transfers the gap to actual spectral observations.

## Normalization and moment

Use the ordinary physical normalization of the preceding note:

$$
d=N^2-1,\quad h=d^{-1},\quad
a_N=\sqrt d\,N^{-1/6},\quad c_N=(dN^{1/3})^{-1},
\quad y=X/a_N,\quad L_N=c_NH_N,\quad m_N=hN^{-4/3}.
\tag{2}
$$

The kinetic form of $L_N$ is $h^2\|\nabla_yu\|^2/2$. Put $x=|y|$, $\omega=y/x$, and

$$
Q=\sum_{i=1}^9\omega_i^2,\qquad
p_j=\operatorname{Tr}Q^j,\qquad
s=\|Q\|_{\rm op},\qquad
F=p_2-\frac1N,\qquad
Z=NF,\qquad W=N^2(p_3-p_2^2).
\tag{3}
$$

Every $\omega_i$ is traceless Hermitian, $Q\ge0$ and $p_1=1$. Both $Z$ and $W$ are smooth gauge-invariant and Spin(9)-invariant scalar functions on the configuration sphere. Neither involves a choice of an eigenvector or an eigenvalue crossing.

For the eigenvalues $\lambda_j$ of $Q$, Cauchy--Schwarz gives $p_2^2\le p_3p_1$. The elementary moment bounds are

$$
\begin{gathered}
F\ge0,\qquad V:=p_3-p_2^2\ge0,\qquad F\le s-\frac1N,\\
V=\operatorname{Tr}\bigl(Q(Q-I/N)^2\bigr)-F^2
\le F(s-F),\\
s\le\frac1N+\sqrt{\frac{N-1}{N}F}
\le\frac1N+\sqrt F,\qquad
V\le \frac FN+F^{3/2}.
\end{gathered}
\tag{4}
$$

For the bound on $s$, the remaining $N-1$ deviations from $1/N$ have sum $-(s-1/N)$, and hence square sum at least $(s-1/N)^2/(N-1)$. The final inequality follows from the preceding two. These statements concern the actual $Q$, including repeated or zero eigenvalues.

## A sharper angular gradient

The Euclidean gradient of $p_j$ in the traceless Hermitian coordinates is

$$
(\nabla p_j)_i=j\{\omega_i,Q^{j-1}\}^{\circ}.
\tag{5}
$$

The superscript denotes traceless projection. For Hermitian $A,B$,
$\operatorname{Tr}\{A,B\}^2\le4\operatorname{Tr}(A^2B^2)$.
Projection can only decrease the Hilbert--Schmidt norm. Consequently

$$
\|\nabla p_j\|^2\le4j^2p_{2j-1}.
\tag{6}
$$

For $p_2$, its radial derivative is exactly $4p_2$. Removing that component gives the stronger tangent estimate

$$
\boxed{|\nabla_SF|^2=|\nabla_Sp_2|^2
\le16(p_3-p_2^2)=16W/N^2.}
\tag{7}
$$

The accepted exact Laplacian identity is

$$
\Delta_SF=\frac{4(N^2-4)}N-4(9d+2)F.
\tag{8}
$$

It follows from the harmonic matrix quadratic
$\sum_i y_i^2-|y|^2I/N$ and the completeness relation of the traceless Hermitian basis. The gradient bound (7) keeps the third moment instead of replacing it by the largest eigenvalue.

Fix $0<z<1/9$ and $\eta>0$. On

$$
\mathcal A_N(z,\eta)=\{\omega:Z(\omega)<z,\ W(\omega)<\eta\},
\qquad C_N(z)=N^2-4-(9N^2-7)z,
\tag{9}
$$

one has $\Delta_SF\ge4C_N(z)/N$ and $|\nabla_SF|\le4\sqrt\eta/N$.
For all sufficiently large $N$, $C_N(z)>0$.
Integration by parts against any compactly supported spinor-valued $u$ in this angular domain gives

$$
\frac{4C_N(z)}N\|u\|^2
\le 2\left|\int\langle u,\nabla_SF\cdot\nabla_Su\rangle\right|
\le\frac{8\sqrt\eta}{N}\|u\|\,\|\nabla_Su\|.
\tag{10}
$$

Thus the full vector-valued angular Dirichlet form obeys

$$
\boxed{\|\nabla_Su\|^2\ge\frac{C_N(z)^2}{4\eta}\|u\|^2.}
\tag{11}
$$

The form closure proves the same inequality on the native angular domain. No assertion of a regular boundary or a separate boundary condition for a charge image is needed.

## Full native physical gap

Let $\mathcal D_N(R,z,\eta)$ be the invariant open set
$0<x<R$, $\omega\in\mathcal A_N(z,\eta)$, and let $L_N^D$ be the closure of the full physical compact form core there. The ordinary radial Hardy inequality and (11) imply

$$
T[u]\ge \frac{B_N(z,\eta)}{R^2}\|u\|^2,\qquad
B_N(z,\eta)=\frac{(9d-2)^2}{8d^2}
+\frac{C_N(z)^2}{8\eta d^2}.
\tag{12}
$$

All radial and angular kinetic components are counted once. The accepted full charge inequality and Yukawa norm bound are

$$
L_N=T+U+Y,\quad T,U\ge0,\qquad
Y[u]\ge-2\sqrt{T[u]U[u]},\qquad
Y[u]\ge-4\sqrt2R\,\|u\|^2.
\tag{13}
$$

Minimizing these scalar bounds with the kinetic lower bound in (12) gives

$$
\boxed{
L_N^D(\mathcal D_N(R,z,\eta))
\ge g_N(R,z,\eta)I,\qquad
g_N=\left(
\frac{\sqrt{B_N(z,\eta)}}R
-\frac{2\sqrt2R^2}{\sqrt{B_N(z,\eta)}}
\right)_+^2.}
\tag{14}
$$

For example, at unit norm set $A=4\sqrt2R$ and $T_0=B_N/R^2$. The minimum of
$T+U-\min(2\sqrt{TU},A)$ over $T\ge T_0$, $U\ge0$ is
$(\sqrt{T_0}-A/(2\sqrt{T_0}))_+^2$.
This retains the negative Yukawa term.

The limiting kinetic constant is

$$
B_\infty(z,\eta)=\frac{81}{8}+\frac{(1-9z)^2}{8\eta}.
\tag{15}
$$

For every fixed $R$ and $z<1/9$, choosing $\eta>0$ sufficiently small makes the gap uniformly positive. A sufficient strict condition is

$$
R^3<\frac{81+(1-9z)^2/\eta}{16\sqrt2}.
\tag{16}
$$

Intersecting the domain with any other invariant native open set preserves the bound, by zero extension of compact form vectors. This includes a low-quadratic-radius native domain. Such zero extension is used only as a form operation; it does not identify spectral projections of different realizations.

## A uniform derivative budget on the forbidden region

The two moment coordinates have smaller derivatives here than a generic scaled operator-radius cutoff. On $Z\le z$, $W\le\eta$,

$$
p_2\le(1+z)/N,\qquad
p_3\le M_3/N^2,\qquad
M_3=(1+z)^2+\eta,\qquad
p_5\le p_3^{5/3}.
\tag{17}
$$

The last inequality is monotonicity of finite-dimensional positive $\ell^p$ norms, with no dimension factor. Equations (6)--(7) give

$$
\begin{aligned}
|\nabla_SZ|&\le4\sqrt\eta,\\
|\nabla_SW|
&\le N^2\bigl(6\sqrt{p_5}+8p_2\sqrt V\bigr)\\
&\le6M_3^{5/6}N^{1/3}+8(1+z)\sqrt\eta
\le C_{z,\eta}N^{1/3}.
\end{aligned}
\tag{18}
$$

Also $s^3\le p_3$, so the entire forbidden region satisfies

$$
s\le M_3^{1/3}N^{-2/3},\qquad
\rho=\sqrt s\le M_3^{1/6}N^{-1/3}.
\tag{19}
$$

This is a geometric consequence on the specified forbidden region. It is not capture of the original packet in that critical-radius region.

On a fixed annulus $x\ge r_0>0$, the gradients in $y$ are the sphere gradients divided by $x$. Smooth scalar cutoffs in $x,Z,W$, with fixed buffers and supported where (17) holds, therefore have derivative square at most $CN^{2/3}$. A row of $J$ nested transitions has derivative square at most $CJ^2N^{2/3}$.

## Actual original and native observation

Fix $R_0<R_1$, $0<z_0<z_1<1/9$, and $0<\eta_0<\eta_1$, with the outer parameters satisfying (16). Choose a fixed positive energy $E_0$ smaller than half the resulting uniform gap and smaller than a fixed inner-core gap. Let $\Pi_{E_0}$ denote either the original global physical projection $\mathbf1_{[0,E_0]}(L_N)$ or the corresponding projection of any invariant native realization inside $x<R_0$.

Then

$$
\boxed{
\left\|\mathbf1_{\{x\le R_0,\ Z\le z_0,\ W\le\eta_0\}}
\Pi_{E_0}\right\|
\le C e^{-cN^{5/3}}.}
\tag{20}
$$

Here and below the constants depend on the fixed geometric buffers and energy margin, not on $N$.

To prove this, remove $x\le2r_0$ by the accepted inner-core spectral observation, with error $Ce^{-cd}$. Choose nested real scalar cutoffs $f_j$ in the remaining annulus, whose supports lie inside the outer gapped set and whose derivative supports lie where $f_{j-1}=1$. The scalar spectral IMS identity is used in the original chosen realization. For the whole spectral projection it gives the operator-norm iteration

$$
(g-E_0)\|f_j\Pi_{E_0}\|^2
\le C h^2J^2N^{2/3}\|f_{j-1}\Pi_{E_0}\|^2.
\tag{21}
$$

In particular $f_jL_N\Pi_{E_0}=f_j\Pi_{E_0}(L_N\Pi_{E_0})$ has norm at most $E_0\|f_j\Pi_{E_0}\|$. Thus the argument does not assume that $f_j$ commutes with the Hamiltonian or that the individual observed vector is a new eigenvector.

Taking

$$
J=\left\lfloor\frac{c_0}{hN^{1/3}}\right\rfloor
\asymp N^{5/3}
\tag{22}
$$

with $c_0$ small makes each squared-norm factor at most $1/4$. The first cutoff has norm at most one; iteration proves (20). In a native realization, each multiplier preserves its original form domain, and the intersected-domain gap following (16) applies. No self-adjoint Dirichlet supercharge is introduced.

The same argument gives the result for any smaller spectral window, including the actual mass window. It includes zero and continuous spectrum of the global operator.

## A genuine scalar output

For a native target inside a fixed ball, choose two additional fixed moment buffers and an outer radius so that the largest set still satisfies (16). Let $\chi_{\rm in}$ be zero for $x\le r_0$ and one for $x\ge2r_0$, with $2r_0$ inside the accepted forbidden inner core. Let $\theta_Z$ be one on $Z\le z_0$ and zero on $Z\ge z_1$, and let $\theta_W$ be one on $W\le\eta_0$ and zero on $W\ge\eta_1$. Both take values in $[0,1]$. Define

$$
G_{\rm mom}=\chi_{\rm in}(x)
\bigl(1-\theta_Z(Z)\theta_W(W)\bigr).
\tag{23}
$$

This is a real invariant contraction preserving the native form domain. The radial factor makes it regular at the origin. Its nonzero support is contained in

$$
x>r_0,\qquad Z>z_0\ \text{or}\ W>\eta_0.
\tag{24}
$$

For the original native low projection $P_0$, the buffered version of (20) and scalar IMS give

$$
\boxed{
\|(1-G_{\rm mom})P_0\|
+\|L_N^{1/2}(1-G_{\rm mom})P_0\|
\le C e^{-cN^{5/3}}.}
\tag{25}
$$

For the form estimate, the scalar IMS identity bounds the energy of the removed image by its low-window term and the derivative norm. The latter is at most $CN^{2/3}$ times the squared norm of a larger forbidden observation. Its polynomial factor is absorbed into the exponential. The inner radial transition has the stronger $e^{-cd}$ control. Equation (25) is proved in the original native realization, not by projecting a zero extension in the full ball.

Thus for $P_m=\mathbf1_{[0,Em_N]}(L_N^D)$ with fixed $E$ and large $N$,

$$
0\le P_m-P_mG_{\rm mom}^2P_m
\le C e^{-cN^{5/3}}P_m,\qquad
\|L_N^{1/2}G_{\rm mom}P_m\|
\le\sqrt{Em_N}+C e^{-cN^{5/3}}.
\tag{26}
$$

For a compact observation of the global packet, a further fixed outer cutoff gives the same local conclusion on its specified interior ball; no positive mass of that compact observation is inferred.

## Purity floor and comparison with the preceding cone

Choose $\kappa>0$ so small that

$$
\kappa\le z_0,\qquad \kappa+\kappa^{3/2}\le\eta_0.
\tag{27}
$$

If $F\le\kappa N^{-4/3}$, (4) gives

$$
Z\le\kappa N^{-1/3}\le z_0,\qquad
W\le\kappa N^{-1/3}+\kappa^{3/2}\le\eta_0.
\tag{28}
$$

It follows that the whole purity tube in (1) has the spectral estimate (20), and that the exact nonzero support of $G_{\rm mom}$ satisfies

$$
\boxed{F>\kappa N^{-4/3},\qquad Z>\kappa N^{-1/3}.}
\tag{29}
$$

These bounds require no prior operator-radius cap. They are weaker than the fixed positive $Z$ observation proved under a captured balanced cap in the preceding note, but apply to the entire actual compact native low range. They do not assert a fixed positive $Z$ lower bound as $N\to\infty$.

For comparison, let $\beta=Ns-1$. If $0\le\beta\le\delta<1$, then $F\le\delta/N$ and (4) gives

$$
Z\le\delta,\qquad
W\le N^2F(s-F)\le\delta.
\tag{30}
$$

Indeed $F(s-F)$ is increasing on $0\le F\le s-1/N$ when $s\le2/N$, and its endpoint equals $(s-1/N)/N$. Thus every sufficiently narrow minimum-radius cone lies in the new forbidden moment region.

The enlargement is substantial in operator radius. For fixed small $t>0$, take eigenvalues $s=tN^{-2/3}$ and $(1-s)/(N-1)$ repeated $N-1$ times. Then

$$
Z\longrightarrow0,\qquad W\longrightarrow t^3,\qquad
Ns-1\asymp tN^{1/3}.
\tag{31}
$$

These spectra are realizable by actual diagonal traceless tuples: give the first diagonal color a vector of length $\sqrt s$ along one spatial axis; give each other color component $-\sqrt s/(N-1)$ on that axis and arrange equal-length residual vectors as a regular polygon in two other axes. Their sum is zero and their squared lengths are the specified eigenvalues. The residual length is real for $s\le(N-1)/N$, which holds here for large $N$. This only demonstrates the geometric enlargement. It constructs neither a low-energy wavefunction nor an eigenstate.

## Native capacity interface

The scalar $G_{\rm mom}$ commutes with constant fermion Casimir filters and with scalar bulk/center support masks. It also commutes with the total remaining-radius multiplier. It can therefore replace the preceding minimal-cone filter in the positive regularizer of [the low-domain capacity](core-low-domain-capacity.md).

In detail, let $F_C$ be the actual native high-Casimir filter of [the native dynamics theorem](core-casimir-native-dynamics.md), with its Hamiltonian normalization matched to (2). On a genuine low product projection $P$, bounded inherited rank loss uses the exact natural-rank dilation first. The identity

$$
(1-G_{\rm mom}F_C)P
=(1-F_C)P+F_C(1-G_{\rm mom})P
\tag{32}
$$

and $q[F_Cv]\le q[v]+2C_R\|v\|^2$ on the fixed ball give norm and square-root-form error bounded by

$$
\epsilon_N=C\left(e^{-cN/a^2}+e^{-c'N^{5/3}}\right).
\tag{33}
$$

Genuine internal kernels and nonnegative commuting free-center factors are retained. The same proof applies to an invariant joint native domain whenever the native Casimir estimate is established there; no product spectral convolution is asserted for a nonproduct domain.

Set $A=G_{\rm mom}F_C$ and $C=APA$. The accepted positive-contraction argument gives the original-space Gram loss, mass-form bound and actual masked capacity with $G_{\rm mom}^2F_C^2$ in the prescribed noncommuting trace order. The final image has high Casimir, the alternative (24), and the purity floor (29). The scalar factors preserve any genuine joint support inherited from the coefficient.

The remaining weighted interacting-bulk capacity is not estimated by this theorem. Neither the purity floor nor the third-moment alternative forces a shrinking center volume or a small remaining center-energy fraction.

## Direct entry for an actual form-bounded row

The improved derivative scale also gives a direct entry theorem without a spectral-input premise. It applies, in particular, to a compact physical coefficient produced by an actual canonical map before a new spectral regularization.

Keep fixed moment buffers as above, and choose a smooth radial angle $\vartheta_r$ equal to zero below $r_0$ and $\pi/2$ above $2r_0$, with $2r_0$ inside the fixed forbidden radial core. Put

$$
\begin{gathered}
a(x)=\sin\vartheta_r(x),\qquad i(x)=\cos\vartheta_r(x),\\
\Xi(Z,W)=\frac{\pi}{2}\bigl(1-\theta_Z(Z)\theta_W(W)\bigr),\\
b=a\cos\Xi,\qquad \widehat G=a\sin\Xi,\qquad
i^2+b^2+\widehat G^2=1.
\end{gathered}
\tag{34}
$$

The inner row $i$ lies in the radial gap domain. The row $b$ lies in the moment gap domain, since its nonzero angular support requires $Z<z_1$ and $W<\eta_1$. The retained row $\widehat G$ has the exact support (24), and hence (29). All three multipliers preserve the original physical form domain.

Every angular derivative of $\Xi$ is supported where both moment coordinates have the larger fixed bounds. Indeed $\nabla\theta_Z$ is multiplied by $\theta_W$, and $\nabla\theta_W$ by $\theta_Z$. Thus (18) applies on each such derivative support. The exact sine/cosine cancellation gives

$$
\sum_{f=i,b,\widehat G}|\nabla_yf|^2
=|\nabla_y\vartheta_r|^2+a^2|\nabla_y\Xi|^2
\le C N^{2/3}.
\tag{35}
$$

The factor $a$ removes the angular singularity near $x=0$. This estimate would not follow from independently differentiating a large-$Z$ cutoff where $W$ is unrestricted.

Let $u$ be any physical native form vector supported in $x<R_0$, with no spectral assumption. Nonnegativity of the complete physical form and the two forbidden-domain gaps give, for a fixed $g_*>0$,

$$
\begin{aligned}
q[iu]+q[bu]+q[\widehat Gu]
&\le q[u]+Cm_N\|u\|^2,\\
g_*\bigl(\|iu\|^2+\|bu\|^2\bigr)
&\le q[u]+Cm_N\|u\|^2.
\end{aligned}
\tag{36}
$$

Here the exact scaling comparison is
$h^2N^{2/3}/m_N=hN^2=N^2/(N^2-1)$.
The first inequality is the full scalar IMS identity with (35); the second also uses the gap separately on each discarded row. The negative Yukawa term has not been dropped.

Consequently, if $q[u]\le E m_N\|u\|^2$, then

$$
\boxed{
\|u\|^2-\|\widehat Gu\|^2
\le \frac{E+C}{g_*}\,m_N\|u\|^2,\qquad
q[\widehat Gu]\le(E+C)m_N\|u\|^2.}
\tag{37}
$$

This is nearly complete norm capture with a fixed mass-order energy increase. It is not an exponentially accurate form-graph approximation of an arbitrary form vector. The exponential graph statement (25) uses the actual low spectral equation and remains a separate stronger assertion.

For an actual labelled coefficient row $\mathcal Z$ with original Gram $A_0=\mathcal Z^*\mathcal Z\le I$ and total output form at most $E m_N I$, sum (36) before taking the original-space operator bound. The resulting actual row obeys

$$
\boxed{
0\le A_0-(\widehat G\mathcal Z)^*(\widehat G\mathcal Z)
\le C_E m_N I,\qquad
q_{\rm out}[\widehat G\mathcal Z u]\le(E+C)m_N\|u\|^2.}
\tag{38}
$$

The constants are uniform over a fixed bounded-rank-loss family after its exact natural-scale dilation. Genuine kernel and nonnegative center spectators are retained. The scalar multipliers preserve every previous joint support or radius-moment bound. No native spectral tail is paid to make this particular purity observation. A later Casimir or spectral operation still needs its own valid input and domain interface.

Global compact capture, useful remaining interacting-bulk capacity, a full growing-parameter canonical map and the exact increasing-rank positive-point-spectrum question remain open.

No external research source, numerical spectral experiment, partner-local or partner-linked derivation, or excluded source was used. The new estimates follow from actual matrix moments, physical form inequalities and scalar spectral localization in the stated domain.

## Sixty-sixth-batch continuation

The sixty-sixth-batch [interaction estimate](core-casimir-potential-entropy.md) adds a genuine positive-potential capture to the actual moment-supported row. The [supported localization](core-low-capacity-localization.md) composes these scalar constraints with sharp native Casimir capture while retaining original Gram and source density.
