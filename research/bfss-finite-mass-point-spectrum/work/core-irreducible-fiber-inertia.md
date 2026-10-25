# An irreducible balanced fiber beyond every thin block tube

Batch-98 update: the [proper-color retention theorem](core-irreducible-color-retention.md) retains this fiber in the actual window $1<C_G/(Nd)<3$. Selected constant boundaries yield field-mean and original balance-square errors $O(h/N)=o(h)$ after exact radial balancing. Its native finite-Fock contribution and negative joint potential survive. The full orbit kinetic cost is bounded away from zero, and a narrow physical orbit tube has gap of order $N$; a spatial source or heat contribution is still unproved.

## Result and scope

There are actual native traceless Hermitian tuples inside radius and matrix cap two whose complete color inertia satisfies $N\Lambda_y\ge81/40$, yet whose full-Fock field has a balanced quasifree eigenvector with negative optimized joint gauge-comparison potential. Every nontrivial block profile has normalized distance at least $9/(4\sqrt5)>1$. These tuples therefore survive both the fixed block-tube deletion of batch 96 and deletions with any shrinking width, including the almost-full-block restriction of batch 97.

The construction uses four independent Haar unitaries and their real and imaginary parts. The only imported probability theorem is the stated Haar quantum-expander theorem; all required radius, quartic and field moments follow from finite Haar contractions derived below. The actual stabilizer is the gauge center, so the balanced vector defines a genuine covariant orbit section. Its complete inverse-inertia kinetic cost is bounded above by $320/81+o(1)$ and remains part of the physical problem.

The result excludes a uniform positive joint multiplication potential on the retained geometry, including a full-dimensional neighborhood of fixed native cap width. It supplies neither a low-energy spatial source nor a lower bound for physical heat. No proper full-color compression is imposed on the new vector. These batch-97 conclusions await independent review.

## Native convention and Haar tuple

Use the original full $16d$ Majoranas and the native convention

$$
\begin{gathered}
d=N^2-1,\qquad h=d^{-1},\qquad
U_N(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,\\
\Phi_N(y)=\mathcal Q(J_y),\qquad
J_y=\frac1{\sqrt{Nd}}\sum_{i=1}^9\gamma_i\otimes\operatorname{ad}_{y_i},\\
\mathcal Q(J)=\frac14\sum_{a,b}c_aJ_{ab}c_b,\qquad
\Lambda_y=\sum_i\operatorname{ad}_{y_i}^*\operatorname{ad}_{y_i},\qquad
\tau(y)=\left\|\sum_i y_i^2\right\|_{\rm op}^{1/2}.
\end{gathered}
\tag{1}
$$

Write $\operatorname{tr}_N=\operatorname{Tr}/N$ for the normalized matrix trace; it is distinct from the tuple cap $\tau(y)$. Fix

$$
r=\frac95,\qquad c=\frac r2,
\qquad X_{2j-1}=c\operatorname{Re}U_j,\qquad
X_{2j}=c\operatorname{Im}U_j\quad(1\le j\le4),
\tag{2}
$$

where the $U_j$ are independent Haar matrices in $U(N)$. Put $a_i=\operatorname{tr}_N X_i$, $x_i=X_i-a_iI$, $y_i=x_i/\sqrt N$ for $1\le i\le8$, and $y_9=0$. Before scalar trace removal,

$$
\sum_{i=1}^8X_i^2=4c^2I=r^2I,\qquad
\|X_i\|\le c,\qquad
|y|^2=r^2-\sum_i a_i^2.
\tag{3}
$$

The exact Haar identity $\mathbb E|\operatorname{tr}_NU_j|^2=N^{-2}$ gives $\mathbb E\sum_i a_i^2=r^2/N^2$. Moreover,

$$
N\sum_i y_i^2
=r^2I-2\sum_i a_iX_i+\sum_i a_i^2I.
\tag{4}
$$

Consequently $|y|\to r$ and $\sqrt N\,\tau(y)\to r$ in probability. In particular both native constraints are strictly below two with probability tending to one. Scalar trace removal changes no adjoint or commutator used below.

## Complete inertia and distance to every block profile

For this Hermitian eight-component model, define the self-adjoint channel

$$
\mathcal H_N=\frac18\sum_{j=1}^4
\bigl(\operatorname{Ad}_{U_j}+\operatorname{Ad}_{U_j^*}\bigr).
\tag{5}
$$

The Hermitian model in [Hastings, *Random Unitaries Give Quantum Expanders*, arXiv:0706.0556v1, pages 1–2, equation (3) and the following main statement](https://arxiv.org/pdf/0706.0556v1) uses $D/2$ independent Haar unitaries together with their adjoints. At degree $D=8$, its nontrivial spectral radius converges in probability to $2\sqrt7/8=\sqrt7/4$. Thus

$$
\mathbb P\left\{
\left\|\mathcal H_N\big|_{I^\perp}\right\|\le\frac{11}{16}
\right\}\longrightarrow1.
\tag{6}
$$

Here $I^\perp$ is the entire complex traceless matrix space. This directly matches (5); no Gaussian tensor-factor replacement is involved. A real-and-imaginary-part expansion gives the exact identity

$$
N\Lambda_y
=\sum_{i=1}^8\operatorname{ad}_{X_i}^*\operatorname{ad}_{X_i}
=8c^2(I-\mathcal H_N)=2r^2(I-\mathcal H_N).
\tag{7}
$$

On the event (6), therefore,

$$
\boxed{N\Lambda_y\big|_{I^\perp}\ge gI,
\qquad g:=\frac{5r^2}{8}=\frac{81}{40}.}
\tag{8}
$$

The common matrix commutant is scalar, and the inequality covers every real Hermitian color direction.

For a nontrivial block profile $\boldsymbol n=(n_j)$, let $q=N^2-\sum_jn_j^2>0$ and let $e_{\boldsymbol n}(y)$ be its orbit-saturated Euclidean block distance, with all block centers allowed, as in [the actual block-tube theorem](core-actual-heat-source-bridge.md#the-original-operator-and-block-distance). For any orthogonal projector family $P_j$ of these ranks, orthogonal pinching and (8) give

$$
\begin{aligned}
\sum_i\left\|y_i-\sum_jP_jy_iP_j\right\|_{\rm HS}^2
&=\frac12\sum_{i,j}\|[P_j,y_i]\|_{\rm HS}^2\\
&\ge\frac g{2N}\sum_j
\left\|P_j-\frac{n_j}{N}I\right\|_{\rm HS}^2
=\frac{gq}{2N^2}.
\end{aligned}
\tag{9}
$$

Taking the infimum over all flags proves

$$
\boxed{
\frac{N e_{\boldsymbol n}(y)}{\sqrt{q(\boldsymbol n)}}
\ge\sqrt{\frac g2}=\frac9{4\sqrt5}>1
\quad\text{for every nontrivial profile.}
}
\tag{10}
$$

In particular every nonempty profile minimum $f_\theta$ from the block-tube theorem has this lower bound, including rank-dependent $\theta$. This is well outside the batch-96 outer width $1/16$, and also outside $b_N=N^{-p}$ for every fixed $p>0$ and all sufficiently large $N$. The conclusion follows from the full gap, not merely from a stiff compression of almost all color directions.

## Elementary finite Haar moment

Set

$$
Q_N=\sum_{i<j}\operatorname{tr}_N
\bigl([X_i,X_j]^*[X_i,X_j]\bigr),\qquad
A_N=\sum_{i=1}^8\gamma_i\otimes\operatorname{ad}_{X_i},\qquad
m_{k,N}=\frac{\operatorname{Tr}A_N^k}{16N^2}\quad(k=2,4).
\tag{11}
$$

These traces use the complete matrix space $\operatorname{End}(\mathbb C^N)$; its scalar identity direction is a zero mode. For two different unitary labels $U,V$, the change from $(U,U^*)$ to $(\operatorname{Re}U,\operatorname{Im}U)$ gives

$$
\sum_{\alpha,\beta\in\{\operatorname{Re},\operatorname{Im}\}}
\operatorname{tr}_N
\bigl([c\alpha U,c\beta V]^*[c\alpha U,c\beta V]\bigr)
=2c^4\bigl[1-\operatorname{Re}\operatorname{tr}_N(UVU^*V^*)\bigr].
\tag{12}
$$

Indeed the sum is one quarter of the sum of the four squared commutator norms for $U^{\pm1},V^{\pm1}$, and these four norms are equal. The two components associated with one unitary commute. Hence

$$
Q_N=12c^4-2c^4\sum_{j<l}
\operatorname{Re}\operatorname{tr}_N(U_jU_lU_j^*U_l^*).
\tag{13}
$$

Here is a direct second-moment bound for each word. Conditional on $V$, put $a=\operatorname{tr}_NV$, $V_0=V-aI$, and $B_0=V^*-\bar aI$. Then $T=\operatorname{tr}_N(UVU^*V^*)$ satisfies

$$
\mathbb E_U T=|a|^2,\qquad
\mathbb E_U|T-|a|^2|^2
=\frac{(1-|a|^2)^2}{N^2-1}.
\tag{14}
$$

To obtain the second identity, average the rank-one covariance of $UV_0U^*$ in the irreducible conjugation representation on traceless matrices. Its average is $\|V_0\|_{\rm HS}^2I/(N^2-1)$; pairing with $B_0$ and dividing by $N^2$ gives (14). The elementary two-copy Haar contraction gives $\mathbb E|a|^4=2/N^4$ for $N\ge2$. Thus, in fact,

$$
\mathbb E|T|^2
=\frac2{N^4}+
\frac{1-2/N^2+2/N^4}{N^2-1}
=\frac1{N^2-1}\le\frac2{N^2}.
\tag{15}
$$

The same one- and two-copy contractions give $\mathbb E|\operatorname{tr}_NU^2|^2=2/N^2$ and $\mathbb E|\operatorname{tr}_N(U_j^\epsilon U_l^\eta)|^2=1/N^2$ for $j\ne l$ and $\epsilon,\eta\in\{1,-1\}$. For example, the latter product is itself Haar; for the former the two permutation contractions in $U^{\otimes2}$ each contribute one before normalized tracing. Expanding the real and imaginary parts therefore gives the finite covariance limit

$$
\operatorname{tr}_N(X_iX_j)
\longrightarrow\frac{c^2}{2}\delta_{ij}
\quad\text{in }L^2.
\tag{16}
$$

No asymptotic freeness theorem is needed. For the same unitary the relevant identities are $\operatorname{tr}_N((\operatorname{Re}U)^2)=(1+\operatorname{Re}\operatorname{tr}_NU^2)/2$, $\operatorname{tr}_N((\operatorname{Im}U)^2)=(1-\operatorname{Re}\operatorname{tr}_NU^2)/2$, and $\operatorname{tr}_N(\operatorname{Re}U\operatorname{Im}U)=\operatorname{Im}\operatorname{tr}_NU^2/2$.

To compute the field fourth moment, let $L_X,R_X$ be left and right multiplication, and put $K=\sum_iL_{X_i}R_{X_i}$ and $\mathscr L=\sum_i\operatorname{ad}_{X_i}^2=2r^2I-2K$. Clifford tracing gives

$$
A_N^2=I_{16}\otimes\mathscr L
+\sum_{i<j}\gamma_i\gamma_j\otimes\operatorname{ad}_{[X_i,X_j]},
\qquad
m_{4,N}=\frac{\operatorname{Tr}_{\operatorname{End}}\mathscr L^2}{N^2}+2Q_N.
\tag{17}
$$

The cross terms vanish in the spin trace, while $-N^{-2}\operatorname{Tr}_{\operatorname{End}}\operatorname{ad}_{[X_i,X_j]}^2 =2\operatorname{tr}_N([X_i,X_j]^*[X_i,X_j])$. Also $N^{-2}\operatorname{Tr}K=\sum_i a_i^2$ and $N^{-2}\operatorname{Tr}K^2=\sum_{i,j}\operatorname{tr}_N(X_iX_j)^2$. Consequently the exact finite-rank formulas are

$$
\begin{aligned}
m_{2,N}&=2r^2-2\sum_i a_i^2,\\
m_{4,N}&=4r^4-8r^2\sum_i a_i^2
+4\sum_{i,j}\operatorname{tr}_N(X_iX_j)^2+2Q_N.
\end{aligned}
\tag{18}
$$

Equations (13), (15) and (16) now prove, jointly in probability,

$$
\boxed{
Q_N\longrightarrow12c^4=\frac{3r^4}{4},\qquad
U_N(y)=\frac d{2N^2}Q_N\longrightarrow U_*:=\frac{3r^4}{8},\qquad
m_{2,N}\longrightarrow2r^2,\qquad m_{4,N}\longrightarrow6r^4.
}
\tag{19}
$$

There are only finitely many scalar moments, so their concentration events can be intersected with (6) and the cap event. A diagonal choice selects one deterministic tuple at every sufficiently large rank satisfying all displayed limits and the exact gap (8).

## An actual balanced full-Fock eigenvector

Let $m_{1,N}=(16N^2)^{-1}\operatorname{Tr}|A_N|$. The original field is $J_y=A_N/(N\sqrt d)$. Removing the scalar color zero mode changes neither its trace norm nor the full-Fock ground magnitude, so

$$
G_N(y):=-\min\sigma\Phi_N(y)
=\frac14\operatorname{Tr}|J_y|
=\frac{4N}{\sqrt d}\,m_{1,N}
\ge\frac{4N}{\sqrt d}\frac{m_{2,N}^{3/2}}{m_{4,N}^{1/2}}.
\tag{20}
$$

The last inequality is the normalized-trace Hölder interpolation between moments one, two and four. Equation (19) yields

$$
\liminf G_N(y)\ge\frac{8r}{\sqrt3},\qquad
2U_*=\frac{3r^4}{4},\qquad
\frac{8r}{\sqrt3}>\frac{3r^4}{4}
\quad\left(r=\frac95\right).
\tag{21}
$$

The two sides of the strict inequality are approximately $8.31384$ and $7.8732$. Since $\|A_N\|\le16c=8r$, each one-mode occupation increment of $\Phi_N$ is at most $8r/(N\sqrt d)\le8r/d$. Starting at the ground occupation and flipping modes until crossing $-2U_N$ gives an actual eigenlevel

$$
\Phi_N(y_N)\psi_N=\mu_N\psi_N,\qquad
0\le\mu_N+2U_N(y_N)\le\frac{8r}{d},\qquad
\mu_N\longrightarrow-2U_*.
\tag{22}
$$

This construction retains every original fermion mode and allows both parities. It is a finite occupation argument, not a continuum relaxation.

Choose the canonical occupation planes by a real singular-value decomposition in the two eigenspaces of $\Gamma=\gamma_9\otimes I_d$. Because $y_9=0$, the one-particle field anticommutes with $\Gamma$, while all color generators commute with it. Pairing the zero singular directions as well gives a pure quasifree eigenvector whose Hermitian covariance obeys $K_N^2=I$ and $\Gamma K_N\Gamma=-K_N$. Thus every color mean vanishes. The accepted pure quasifree Wick identity, used in [the joint-well construction](core-joint-gauge-well-limitation.md#a-balanced-eigenvector-with-small-color-moment), gives

$$
\begin{gathered}
\langle\psi_N,G_a\psi_N\rangle=0,\\
\langle C_G\rangle_{\psi_N}
=\frac1{16}\sum_a\|[I_{16}\otimes\operatorname{ad}_{t_a},K_N]\|_{\rm HS}^2
\le8Nd,\qquad
c_N:=\frac{\langle C_G\rangle_{\psi_N}}{Nd}\le8.
\end{gathered}
\tag{23}
$$

The bound uses $\operatorname{Tr}_{16\otimes\mathrm{ad}}(I_{16}\otimes\operatorname{ad}_{t_a})^2=32N$ for an orthonormal color generator. No commutation of $C_G$ with $\Phi_N$ is assumed.

## Joint gauge potential with actual inertia

Put $r_N=|y_N|$ and retain the actual inertia coefficient and positive operator from [the joint gauge comparison](core-joint-gauge-well-limitation.md#native-convention-and-comparison):

$$
\begin{gathered}
\mathfrak a_N=\frac dN\|\Lambda_{y_N}\|,\qquad
\mathcal D_N=240I-\frac{9C_G}{Nd}-\frac{\Phi_N(y_N)^2}{r_N^2}\succeq0,
\qquad\gamma_N=\frac{(9-2h)^2}{4},\\
\mathcal M_{\theta,u}(y_N)
=2U_N+2\Phi_N
+\theta\left[\frac{\gamma_N}{r_N^2}I
+2u\Phi_N-u^2\mathfrak a_N^2\mathcal D_N\right].
\end{gathered}
\tag{24}
$$

The accepted operator comparison has $0\le\theta<1$; allowing its pointwise endpoint $\theta=1$ strengthens the optimization below. The trace identity $\operatorname{Tr}\Lambda_y=2N|y|^2$ gives $\mathfrak a_N\ge2r_N^2$. With $\rho_N=|\psi_N\rangle\langle\psi_N|$, equations (22)–(23) therefore imply

$$
\begin{aligned}
D_N:=\operatorname{Tr}(\rho_N\mathcal D_N)
&=240-9c_N-\frac{\mu_N^2}{r_N^2}
\ge168-\frac{\mu_N^2}{r_N^2},\\
\liminf D_N&\ge D_*:=168-\frac{4U_*^2}{r^2}
=\frac{37217031}{250000}>0,\\
\limsup\frac{\mu_N^2}{\mathfrak a_N^2D_N}
&\le\frac{4U_*^2}{4r^4D_*}
=\frac{492075}{49622708}.
\end{aligned}
\tag{25}
$$

Complete the scalar $u$ square: $2u\mu_N-u^2\mathfrak a_N^2D_N\le\mu_N^2/(\mathfrak a_N^2D_N)$. The optimized bracket in (24) is positive, so its largest allowed $\theta$ is one. Using $U_*=19683/5000$ yields

$$
\boxed{
\limsup_{N\to\infty}\ \sup_{\substack{u\in\mathbb R\\0\le\theta\le1}}
\operatorname{Tr}\bigl(\rho_N\mathcal M_{\theta,u}(y_N)\bigr)
\le-2U_*+\frac{81}{4r^2}+\frac{4U_*^2}{4r^4D_*}
=-\frac{50034690391}{31014192500}
<-\frac85.
}
\tag{26}
$$

Thus the actual balanced fiber stays negative after optimizing every real scalar calibration and retaining the complete realized color and field-square moments. If the unused kinetic fraction is also replaced by its scalar Hardy bound, its contribution is $(1-\theta)\gamma_N/r_N^2$; the same upper bound (26) still applies to that resulting multiplication potential.

## Actual orbit section and the kinetic debit

The full gap (8) makes the common commutant scalar. The stabilizer in $SU(N)$ is consequently its finite center. The original Fock representation has trivial central action: after pairing the sixteen real flavors it is the exterior representation on eight copies of the complex color adjoint. Hence every fiber vector, including $\psi_N$, is fixed by the complete stabilizer. The formula $\psi_N(gy_N)=U_g\psi_N$ defines a smooth normalized covariant section on the actual gauge orbit.

The exact orbit-section formula in [the physical orbit calculation](core-joint-well-orbit-section.md#exact-orbit-kinetic-energy-after-color-deletion) and the same Wick bound as (23) retain the entire inverse inertia:

$$
\begin{aligned}
\mathcal E_{\rm orb}(\psi_N;y_N)
&=h^2\sum_{a,b}(\Lambda_{y_N}^{-1})_{ab}
\operatorname{Re}\langle G_a\psi_N,G_b\psi_N\rangle\\
&\le8Nh^2\operatorname{Tr}\Lambda_{y_N}^{-1}
\le\frac{8N^2}{gd},\\
\boxed{\limsup_{N\to\infty}\mathcal E_{\rm orb}(\psi_N;y_N)
\le\frac8g=\frac{320}{81}.}
\end{aligned}
\tag{27}
$$

This is an upper bound on a required kinetic cost, not a claim that this cost vanishes. A local extension by nearest-point projection exists at each fixed rank, but localization of its scalar amplitude transverse to the orbit has an additional cost. No low-energy Rayleigh quotient follows from (26) or (27).

## A uniform capped neighborhood

The negative optimized expectation persists throughout a neighborhood of fixed native cap width. Keep the same Fock vector $\psi_N$ while writing $z=y_N+\Delta$, with $\Delta$ any traceless Hermitian nine-component tuple and $\sqrt N\,\tau(\Delta)\le\varepsilon$. Then $|\Delta|\le\varepsilon$, and the commutator-map difference has norm at most $2\varepsilon/\sqrt N$. Hence

$$
N\Lambda_{y_N+\Delta}
\ge(\sqrt g-2\varepsilon)^2I
\quad\text{on }I^\perp,
\qquad 0\le\varepsilon<\sqrt g/2.
\tag{28}
$$

Put $M_N=\sqrt N\,\tau(y_N)$. Expanding each commutator in the quartic and applying the row bound $\sum_i\|[y_i,B]\|_{\rm HS}^2\le4\tau(y)^2\|B\|_{\rm HS}^2$ gives

$$
\begin{gathered}
\bigl|\sqrt{U_N(z)}-\sqrt{U_N(y_N)}\bigr|
\le2M_N\varepsilon+\varepsilon^2,
\qquad
\|\Phi_N(z)-\Phi_N(y_N)\|\le4\sqrt2\,\varepsilon,\\
\bigl||z|-r_N\bigr|\le\varepsilon,\qquad
\sqrt N\,\tau(z)\le M_N+\varepsilon.
\end{gathered}
\tag{29}
$$

For the first inequality, the mixed commutator row has norm at most $2\sqrt2 M_N\varepsilon/\sqrt N$, the pure perturbation row at most $\sqrt2\varepsilon^2/\sqrt N$, and multiplication by $\sqrt{d/(2N)}$ leaves the displayed bound. The field inequality is the accepted global full-Fock bound applied to $\Delta$.

The fixed vector has the unchanged color moment $c_N\le8$. The global inequality $\Phi_N(z)^2\le32|z|^2I$ therefore gives $\langle\mathcal D_z\rangle_{\psi_N}\ge136$, without requiring that $\psi_N$ remain a field eigenvector at $z$. Also $\mathfrak a_z\ge2|z|^2$. Choose $\varepsilon=1/1000$ and $b_\varepsilon=2r\varepsilon+\varepsilon^2=3601/10^6$. Optimizing the scalar square exactly as before, and using the elementary upper bounds $\sqrt{U_*}<2$ and $\sqrt2<3/2$, proves

$$
\begin{aligned}
&\limsup_{N\to\infty}\,
\sup_{\substack{\sqrt N\tau(\Delta)\le\varepsilon\\u\in\mathbb R,\ 0\le\theta\le1}}
\langle\psi_N,\mathcal M_{\theta,u}(y_N+\Delta)\psi_N\rangle\\
&\quad\le-2U_*+8b_\varepsilon+2b_\varepsilon^2+12\varepsilon
+\frac{81}{4(r-\varepsilon)^2}
+\frac{(2U_*+6\varepsilon)^2}{544(r-\varepsilon)^4}\\
&\quad=-\frac{2842685112048213385438367}{1816968922016500000000000}
<-\frac32.
\end{aligned}
\tag{30}
$$

For all sufficiently large $N$, the whole neighborhood is inside radius and cap two. Since $\sqrt g<3/2$, its rescaled gap in (28) is larger than $g-6\varepsilon=2019/1000>2$; equation (9) therefore gives $Ne_{\boldsymbol n}(z)/\sqrt q>1$ for every profile throughout the neighborhood. The strict inequality version of the cap condition defines a full-dimensional open set at every rank. The fixed vector used in (30) is a comparison-fiber witness; no regular balanced eigensection across this set is asserted.

No adequate neighborhood heat mass or proper-color retention estimate is inferred. The construction shows that even full irreducibility with a fixed rescaled gap does not remove this actual joint-potential obstruction. The unresolved task is to use the spatial kinetic energy and the retained field correlation to control genuine source or heat capacity on the remaining core.

## Provenance and check

The own-unit entry was reread in full. Accepted own-unit inputs are the original normalization, joint gauge comparison, chiral pure quasifree Wick identity, full adjoint Fock representation and exact orbit kinetic formula. Hastings' stated Hermitian Haar model and main spectral-radius theorem were read directly in the linked primary version; its proof was not re-audited. The Haar tuple, elementary finite-moment calculation, full block-distance obstruction, balanced cap-two fiber and rational joint-potential constant are the new derivation. Focused helper work supplied the fourth-moment, Haar-contraction and uniform-continuity calculation. Exact rational arithmetic checked (25)–(27) and (30); no simulated spectrum is used. The Markdown style skill is applied. No other research unit, forum, AGENTS2.md, shared metadata or commit was changed.
