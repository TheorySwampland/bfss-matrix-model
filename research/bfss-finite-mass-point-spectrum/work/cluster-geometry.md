# Low-energy cluster geometry

## Result

The local energy bound first forces approximately commuting geometry above, rather than at, the natural raw matrix radius $N^{5/6}$. The norm convention is essential. Write

$$
d=N^2-1,\qquad
r^2=\sum_{I=1}^9\operatorname{Tr}X_I^2,\qquad
B(X)=\sum_{I<J}\|[X_I,X_J]\|_{\mathrm{HS}}^2=2V(X),
$$

and, for $r>0$, set

$$
A_I=\frac{\sqrt N}{r}X_I,\qquad
\|A\|_2^2=\frac1N\operatorname{Tr}A^*A,\qquad
\eta(A)^2=\sum_{I<J}\|[A_I,A_J]\|_2^2.
$$

Then

$$
\sum_I\|A_I\|_2^2=1,\qquad
\eta(A)^2=\frac{NB(X)}{r^4}.
\tag{1}
$$

For a candidate eigenvector with energy $O(N^{-1})$, the localized mean of $\eta^2$ on $r\asymp R$ is $O(N^{5/2}/R^3)$, apart from the explicit cutoff term below. A repeated Pauli configuration shows that the order-one bound at $R\asymp N^{5/6}$ does not imply small distance to commuting matrices.

There is nevertheless a rank-independent implication above that scale. The envelope argument below proves, for a fixed number $k$ of Hermitian matrices,

$$
\inf_{\substack{C_I=C_I^*\\[C_I,C_J]=0}}
\sum_I\|A_I-C_I\|_2^2
\le C_k\eta(A)^{\alpha_k},
\qquad
\sum_I\|A_I\|_2^2=1,
\qquad
\alpha_k=3^{1-k}.
\tag{2}
$$

For BFSS, $\alpha_9=1/6561$. There is no separate operator-norm hypothesis. Thus a shell with $R/N^{5/6}\to\infty$ has commuting approximants in localized mean and probability. The exponent is a sufficient bound, not a claim of optimality.

Equation (2) supplies no minimum eigenvalue separation, no control of proper-block internal diameters, and no small fast-vacuum dressing. Two additional spectral partition estimates below make some of these losses explicit. An exceptional-free two-block construction gives a positive transverse bosonic Hessian under the stronger sufficient scale $R\gg N^{5/2}$, but still does not establish a supersymmetric fast ground bundle or a point-spectrum exclusion.

The final section removes shell conditioning altogether: an inverse-square radial multiplier gives an exterior probability bound for every exact candidate eigenvector, regardless of how little norm lies in a particular annulus.

## Local energy estimate

Let $h_N\psi=\varepsilon\psi$, $\|\psi\|=1$, and take a real radial cutoff $\chi$ supported in $R\le r\le2R$, with $|\nabla\chi|\le K/R$. Set

$$
p=\|\chi\psi\|^2>0,\qquad
p_{\mathrm{ann}}=\int_{R\le r\le2R}|\psi|^2,\qquad
\phi=\chi\psi/\sqrt p.
$$

The local IMS identity is

$$
q_N(\chi\psi)
=\varepsilon p+\frac12\int|\nabla\chi|^2|\psi|^2.
\tag{3}
$$

Local form regularity and the exact multiplier bound

$$
\|F(X)\|_{\mathrm{op}}\le24\sqrt{Nd}\,r
$$

are recorded in [Interior escape bound](interior-escape.md). Since the local kinetic form is nonnegative,

$$
\langle B\rangle_\phi
\le2\varepsilon+96\sqrt{Nd}\,R
+\frac{K^2}{R^2}\frac{p_{\mathrm{ann}}}{p}.
$$

Consequently,

$$
\boxed{
\langle\eta^2\rangle_\phi
\le
\frac{2N\varepsilon}{R^4}
+\frac{96N\sqrt{Nd}}{R^3}
+\frac{K^2N}{R^6}\frac{p_{\mathrm{ann}}}{p}
=:\mathcal K_{N,R,\chi}.}
\tag{4}
$$

This formulation displays the conditioning cost when a cutoff has very small norm. Equivalently, multiply (4) by $p$ to obtain an unconditioned shell estimate without division by $p$. No global kinetic, potential, or radius moment is assumed.

For $\varepsilon\le b/N$, $R=N^{5/6}\ell_N$, and bounded $p_{\mathrm{ann}}/p$,

$$
\mathcal K_{N,R,\chi}
\le(96+o(1))\ell_N^{-3}
+2bR^{-4}+K^2NR^{-6}\frac{p_{\mathrm{ann}}}{p}.
\tag{5}
$$

If $\mathcal D(A)$ denotes the distance squared on the left of (2), Jensen and Markov give

$$
\langle\mathcal D(A)\rangle_\phi
\le C_9\mathcal K_{N,R,\chi}^{\,1/(2\cdot6561)},
\qquad
\Pr_\phi\{\mathcal D(A)>u\}
\le\frac{C_9}{u}
\mathcal K_{N,R,\chi}^{\,1/(2\cdot6561)}.
\tag{6}
$$

These are geometric statements about the configuration distribution of an assumed eigenvector. They neither construct such an eigenvector nor prove that its mass lies at radii larger than every multiple of $N^{5/6}$.

## Canonical-radius obstruction

For $N=2m$, identify $\mathbb C^N=\mathbb C^2\otimes\mathbb C^m$ and put

$$
A_1=\frac{\sigma_1\otimes1_m}{\sqrt2},\qquad
A_2=\frac{\sigma_3\otimes1_m}{\sqrt2},\qquad
A_3=\cdots=A_9=0.
$$

The tuple is traceless and Hermitian, with

$$
\sum_I\|A_I\|_2^2=1,\qquad
\eta^2=1,\qquad
\mathcal D(A)=\frac12.
\tag{7}
$$

To prove the distance assertion without restricting the norms of the commuting approximants, use a joint eigenbasis $v_a$ of any commuting Hermitian tuple $C$. Write $c_{I,a}$ for its eigenvalues and $a_{I,a}=\langle v_a,A_Iv_a\rangle$. Completing squares gives

$$
\sum_I\|A_I-C_I\|_2^2
=
1-\frac1N\sum_{a,I}a_{I,a}^2
+\frac1N\sum_{a,I}(c_{I,a}-a_{I,a})^2.
$$

The qubit Bloch inequality implies $a_{1,a}^2+a_{2,a}^2\le1/2$, including when $v_a$ is entangled with the multiplicity space. Hence the distance squared is at least $1/2$. Equality holds for $C_1=A_1$ and all other $C_I=0$.

For $X_I=(R/\sqrt N)A_I$,

$$
r=R,\qquad
B(X)=\frac{R^4}{N},\qquad
V(X)=\frac{R^4}{2N}.
\tag{8}
$$

There is also an exact fermion-fiber calculation. Put $s=R/\sqrt{2N}$ and

$$
D_X=\Gamma^1\operatorname{ad}X_1+\Gamma^2\operatorname{ad}X_2.
$$

The color representation decomposes into $m^2$ spin-one triplets and $m^2-1$ singlets. With $J_i=\frac12\operatorname{ad}\sigma_i$ on a triplet and $K=i\Gamma^1\Gamma^2$,

$$
D_X^2=4s^2(2-J_2^2-KJ_2).
$$

Thus $D_X$ has eigenvalues $\pm2\sqrt2s$, each $16m^2$ times, and zero $32m^2-16$ times. The Majorana quadratic multiplier therefore satisfies

$$
\|F(X)\|=\frac14\operatorname{Tr}|D_X|
=4N^{3/2}R,\qquad
\frac{V(X)}{\|F(X)\|}
=\frac{R^3}{8N^{5/2}}.
\tag{9}
$$

At $R=N^{5/6}$, $V=N^{7/3}/2$ and $\|F\|=4N^{7/3}$. This noncommuting shape is compatible with the pointwise inequality $V\le\|F\|$ up to $R=2N^{5/6}$. It demonstrates the limitation of deriving commuting geometry from (4) at the canonical scale. It is not a physical low-energy wavefunction: no stabilizer-invariant minimizing polarization, kinetic estimate, or eigenstate construction is asserted.

## Envelope reduction to bounded matrices

Here is the proof of (2), with its norm dependence retained. For Hermitian $A_1,\ldots,A_k$, let

$$
M^2=\sum_i\|A_i\|_2^2,\qquad
\delta^2=\sum_{i<j}\|[A_i,A_j]\|_2^2.
$$

Then there are commuting Hermitian $C_i$ with

$$
\sum_i\|A_i-C_i\|_2^2
\le C_k M^{2-2\alpha}\delta^\alpha,
\qquad \alpha=3^{1-k}.
\tag{10}
$$

It suffices to consider $M>0$ and $0<\delta\le M^2$. If $\delta=0$, use $C_i=A_i$; if $\delta>M^2$, use $C_i=0$ and increase $C_k$ if necessary.

The bounded input is the following normalized-HS theorem for Hermitian contractions: a $k$-tuple $T_i$ has commuting contraction approximants with total squared error at most

$$
K_k\left(\sum_{i<j}\|[T_i,T_j]\|_2^2\right)^\alpha.
\tag{11}
$$

This follows directly from [Bansil–Kachkovskiy, Corollary 1.4](https://arxiv.org/html/2608.31000v1#S1.SS2). The argument below derives the removal of the operator-norm restriction; it is not an additional assertion quoted from that source.

Set

$$
\mathcal R=\left(\sum_iA_i^2\right)^{1/2}.
$$

The key commutator estimate is

$$
\|[\mathcal R,A_j]\|_2^2
\le2\sum_i\|[A_i,A_j]\|_2^2,
\qquad
\sum_j\|[\mathcal R,A_j]\|_2^2\le4\delta^2.
\tag{12}
$$

For completeness, define the self-adjoint block matrix

$$
T=
\begin{pmatrix}
0&A_1&\cdots&A_k\\
A_1&0&\cdots&0\\
\vdots&\vdots&&\vdots\\
A_k&0&\cdots&0
\end{pmatrix},
\qquad
J_j=\operatorname{diag}(A_j,\ldots,A_j).
$$

The upper-left block of $|T|$ is $\mathcal R$. In a spectral basis of any self-adjoint $T$, the scalar inequality $||a|-|b||\le|a-b|$ gives

$$
\|[|T|,J_j]\|_{\mathrm{HS}}
\le\|[T,J_j]\|_{\mathrm{HS}}.
$$

Taking the upper-left block and observing that the latter commutator contains two copies of every $[A_i,A_j]$ proves (12). All enlarged-block norms in this step are unnormalized; division by $N$ gives the displayed convention.

Partition the spectrum of $\mathcal R$ into intervals of width $\Delta=M$, using a uniformly shifted grid. Let $P_b$ be the resulting spectral projections and set

$$
B_i=\sum_bP_bA_iP_b,\qquad
e^2=\sum_i\|A_i-B_i\|_2^2.
$$

For spectral values $a,b$ of $\mathcal R$, the probability of lying in different bins is at most $\min(1,|a-b|/\Delta)$. Entrywise summation and Cauchy–Schwarz give

$$
\mathbb E e^2
\le\frac1M\sum_i\|[\mathcal R,A_i]\|_2\|A_i\|_2
\le2\delta.
$$

Fix a shift with $e^2\le2\delta$. In each nonempty block, let $a_b$ be the larger of $M$ and the upper endpoint of its spectral interval. For $u\in\operatorname{Ran}P_b$,

$$
\sum_i\|A_iu\|^2=\|\mathcal Ru\|^2\le a_b^2\|u\|^2.
$$

In particular, $\|P_bA_i\|_{\mathrm{op}}=\|A_iP_b\|_{\mathrm{op}}\le a_b$. With $p_b=\operatorname{rank}P_b/N$,

$$
W:=\sum_bp_ba_b^2\le4M^2.
\tag{13}
$$

Indeed, on the nonnegative spectrum $a_b\le\mathcal R+M$, so $a_b^2\le2\mathcal R^2+2M^2$ after restriction and tracing.

Let $B_{i,b}=P_bA_iP_b$. Define the weighted compressed commutator sum

$$
S=
\sum_{b,i<j}
\frac{\|[B_{i,b},B_{j,b}]\|_{\mathrm{HS}}^2}{Na_b^2}.
$$

The identity

$$
[B_{i,b},B_{j,b}]
=P_b[A_i,A_j]P_b
-P_bA_i(1-P_b)A_jP_b
+P_bA_j(1-P_b)A_iP_b
$$

implies

$$
S\le\frac{3\delta^2}{M^2}+3(k-1)e^2
\le(6k-3)\delta.
\tag{14}
$$

For the second and third terms, divide by $a_b^2$ and use the operator bound on $P_bA_i$, leaving an off-block Hilbert–Schmidt norm. Summing over $b$ gives the corresponding component of $e^2$; each component appears $k-1$ times. This is where the spectral envelope replaces a global operator-norm bound.

Apply (11) to the contractions $B_{i,b}/a_b$, with each block's normalized trace. Write

$$
s_b=\sum_{i<j}
\left\|[B_{i,b}/a_b,B_{j,b}/a_b]\right\|_{2,b}^2,
\qquad
w_b=p_ba_b^2.
$$

Then $\sum_bw_b=W$ and $\sum_bw_bs_b=S$. The sum of the block approximation errors is at most

$$
K_k\sum_bw_bs_b^\alpha
\le K_kW^{1-\alpha}S^\alpha
\le K_k4^{1-\alpha}(6k-3)^\alpha
M^{2-2\alpha}\delta^\alpha.
$$

The block-diagonal approximation error is Hilbert–Schmidt orthogonal to the original off-block part, so one adds $e^2$, rather than using a triangle inequality. Finally,

$$
e^2\le2\delta
\le2M^{2-2\alpha}\delta^\alpha
$$

because $\delta\le M^2$. This proves (10), for example with $C_k=2+K_k4^{1-\alpha}(6k-3)^\alpha$.

If the original matrices are traceless, subtracting the scalar trace of each $C_i$ preserves commutativity and decreases its squared distance to $A_i$. Thus (2) can use traceless commuting approximants.

## Spectral strip partition

A direct partition supplies actual directional spectral gaps, at the cost of an exceptional subspace. Suppose $\sum_i\|A_i\|_2^2=1$, set $S=A_1$, and write

$$
\eta_1^2=\sum_i\|[S,A_i]\|_2^2\le\eta^2.
$$

Choose $0<g<L$. For a shifted grid of period $L$, let $Q$ be the spectral projection of $S$ onto all strips of width $g$, and let $P_j$ project onto the intervening intervals of width $L-g$. Put

$$
B_i=QA_iQ+\sum_jP_jA_iP_j.
$$

There is a shift for which

$$
\frac{\operatorname{rank}Q}{N}\le\frac{2g}{L},
\qquad
\sum_i\|A_i-B_i\|_2^2\le\frac{4\eta_1}{L}.
\tag{15}
$$

Distinct nonempty good blocks have exact $S$-spectral gap at least $g$. To prove (15), average over the shift. The exceptional rank has mean $Ng/L$. A pair of eigenvalues has distinct block labels with probability at most $\min(1,2|a-b|/L)$, giving mean pinching error at most $2\eta_1/L$. A shift where the sum of these two quantities, divided by their respective mean bounds, is at most two gives both conclusions. The case $\eta_1=0$ follows separately with zero pinching error.

In physical coordinates the good-block projected gap is at least $rg/\sqrt N$, while

$$
\sum_i\|A_i-B_i\|_{\mathrm{op}}^2
\le\frac{4N\eta_1}{L}.
\tag{16}
$$

At fixed $L$, the sufficient condition $N\eta/g^2\to0$ makes this operator error small relative to the gap. Under (4), shrinking $g$ can meet that condition at the sufficient scale $R\gg N^{3/2}$, after controlling the shell conditioning and discarding a set of probability tending to zero.

A small exceptional rank does not imply small exceptional normalized-HS mass. Its spectrum also interlaces the good blocks, so (15) gives no separation of $Q$ from them. Internal diameters in the first coordinate are bounded by $L-g$, which can greatly exceed $g$; the other internal matrices have no diameter bound. The partition may have only one good block. These limitations prevent its direct identification with a complete proper-block channel cover.

## Exceptional-free two-block Hessian

A coarser construction avoids the exceptional subspace. Choose a traceless coordinate $S=A_1$ with $\|S\|_2^2\ge1/9$. Since the variance of numbers in an interval of length $D$ is at most $D^2/4$, the spectral diameter of $S$ is at least $2/3$. One of its consecutive spectral gaps obeys

$$
g\ge\frac{2}{3(N-1)}.
\tag{17}
$$

Split there into two nonempty spectral projections $P$ and $1-P$. Define the exactly block-diagonal tuple $B_i=PA_iP+(1-P)A_i(1-P)$ and $Z_i=A_i-B_i$. Then $B_1=S$, $Z_1=0$, and

$$
e^2:=\sum_i\|Z_i\|_2^2\le\frac{\eta^2}{g^2},
\qquad
\sum_i\|Z_i\|_{\mathrm{op}}^2
\le\frac{N\eta^2}{g^2}.
\tag{18}
$$

The first inequality follows by writing $[S,A_i]$ in the spectral basis and retaining its cross-block entries. Furthermore,

$$
F_{\max}:=\max_{i,j}\|[B_i,B_j]\|_{\mathrm{op}}
\le\sqrt N\,\eta+\frac{N\eta^2}{g^2}.
\tag{19}
$$

Indeed, compress the full commutator and bound its cross-block product correction by $\|Z_i\|_{\mathrm{op}}^2+\|Z_j\|_{\mathrm{op}}^2$.

Set

$$
t=\frac{\sqrt N\,\eta}{g^2};
\qquad
F_{\max}\le g^2(t+t^2).
$$

For any cross-block Hermitian variation $Y$ with $Y_1=0$, the quadratic coefficient in the bosonic potential is

$$
Q_B(Y)
=
\frac12\sum_{i<j}\|[B_i,Y_j]+[Y_i,B_j]\|_{\mathrm{HS}}^2
+\sum_{i<j}\operatorname{Re}
\langle[B_i,B_j],[Y_i,Y_j]\rangle_{\mathrm{HS}}.
$$

The terms with $i=1$ in the first sum contribute at least $g^2\sum_i\|Y_i\|_{\mathrm{HS}}^2/2$. The curvature terms have $i,j\ge2$ and are bounded in absolute value by

$$
7F_{\max}\sum_i\|Y_i\|_{\mathrm{HS}}^2,
$$

using $\big|\langle C,[Y_i,Y_j]\rangle\big|\le2\|C\|_{\mathrm{op}}\|Y_i\|_{\mathrm{HS}}\|Y_j\|_{\mathrm{HS}}$. Therefore

$$
t\le\frac1{32}
\quad\Longrightarrow\quad
Q_B(Y)\ge\frac{g^2}{4}
\sum_i\|Y_i\|_{\mathrm{HS}}^2.
\tag{20}
$$

For exactly two blocks, a block-diagonal matrix is Hilbert–Schmidt orthogonal to an off-block matrix, and the commutator of two off-block matrices is block diagonal. Thus both the linear and cubic potential terms vanish, giving the exact identity

$$
V(B+Y)=V(B)+Q_B(Y)+V(Y).
\tag{21}
$$

The corresponding physical directional gap is

$$
\rho=\frac r{\sqrt N}g
\ge\frac{2r}{3\sqrt N(N-1)}.
\tag{22}
$$

The physical version of (20) has coefficient $\rho^2/4$. By (17),

$$
t^2\le\frac{81}{16}N(N-1)^4\eta^2.
$$

Consequently (4) implies $t\to0$ in shell probability under the sufficient condition

$$
R\gg N^{5/2},
\tag{23}
$$

with the cutoff term controlled as in (4). This is a genuine positive transverse bosonic Hessian, and the directional gauge inverse has norm at most $\rho^{-1}$ on the cross-block subspace.

It still does not identify the full supersymmetric fast spectrum or its ground-state bundle. In particular, a block's internal diameter can be of order $N$ times the selected gap. The accepted corrected-charge channel estimates require further control of internal dynamics, fermionic matching, vacuum derivatives, and chart localization. Neither (20) nor the commuting approximation (2) supplies those facts.

## Unconditioned exterior estimate

The shell ratio in (4) can be avoided by using the eigenvalue equation with a decaying multiplier. Choose a smooth function $\chi_R(r)$ equal to zero for $r\le R$, equal to one for $r\ge2R$, with $0\le\chi_R\le1$ and $|\chi_R'|\le2/R$. Put

$$
f_R(r)=\frac{\chi_R(r)}{r^2}.
$$

It is a bounded Lipschitz multiplier, and $|\nabla f_R|\le4/R^3$. The charge product rule and the exact eigenvalue equation imply

$$
q_N(f_R\psi)=\varepsilon\|f_R\psi\|^2
+\frac12\||\nabla f_R|\psi\|^2.
$$

One may first apply this identity with a compact outer cutoff and then remove it. The fermionic term is absolutely integrable because $r f_R^2\le R^{-3}$, and the nonnegative kinetic and quartic terms pass by the usual form lower semicontinuity. Hence the calculation requires no global kinetic, potential, or radius moment.

Using $V=B/2$, $F\ge-24\sqrt{Nd}\,r$, and nonnegativity of the kinetic term gives

$$
\begin{aligned}
\int\chi_R^2\eta(A)^2|\psi|^2
&=N\int Bf_R^2|\psi|^2\\
&\le2N\varepsilon\int f_R^2|\psi|^2
+48N\sqrt{Nd}\int rf_R^2|\psi|^2
+N\int|\nabla f_R|^2|\psi|^2.
\end{aligned}
$$

In particular,

$$
\boxed{\quad
\int_{r\ge2R}\eta(A)^2|\psi|^2
\le\frac{2N\varepsilon}{R^4}
+\frac{48N\sqrt{Nd}}{R^3}
+\frac{16N}{R^6}
=:\mathcal B_N(R).
\quad}
\tag{24}
$$

The estimate controls the whole exterior at once. Let $\alpha=1/6561$ and let $C_9$ be the rank-independent constant in (2). For every $u>0$,

$$
\boxed{\quad
\Pr_\psi\{r\ge2R,\ \mathcal D(A)>u\}
\le\min\!\left\{1,
\left(\frac{C_9}{u}\right)^{2/\alpha}\mathcal B_N(R)
\right\}.
\quad}
\tag{25}
$$

The same bound (24) holds on the entire low spectral subspace: for any normalized $\psi\in\operatorname{Ran}\mathbf1_{[0,E]}(h_N)$, replace $\varepsilon$ by $E$. Indeed, the multiplier identity has $\operatorname{Re}\langle h_N\psi,f_R^2\psi\rangle$ in place of $\varepsilon\|f_R\psi\|^2$, and this is at most $\|h_N\psi\|\|f_R^2\psi\|\le E/R^4$. All other estimates are unchanged. Thus (25) and the ensuing geometric dichotomy also apply to those spectral-window vectors.

To see (25), note that $\mathcal D(A)>u$ and (2) imply $\eta(A)^2>(u/C_9)^{2/\alpha}$, and apply (24). An expectation version is

$$
\int_{r\ge2R}\mathcal D(A)|\psi|^2
\le C_9\mathcal B_N(R)^{\alpha/2}.
$$

For a target-window eigenvector, $\varepsilon\le b/(2N)$, and $R=L\sqrt d\,N^{-1/6}$,

$$
\mathcal B_N(R)
\le\frac{b}{R^4}
+\frac{48N^2}{dL^3}
+\frac{16N^2}{d^3L^6}.
\tag{26}
$$

Thus for every fixed $u>0$,

$$
\lim_{L\to\infty}\limsup_{N\to\infty}
\Pr_{\psi_N}\{r\ge2Ls_N,\ \mathcal D(A)>u\}=0.
\tag{27}
$$

This is a useful dichotomy for any putative eigenbranch: its natural-radius component can remain strongly noncommuting, but any norm escaping beyond every multiple of that radius must approach the commuting variety in normalized Hilbert–Schmidt distance. The proof does not assume a lower bound on the escaped norm. It does not assert that the natural-radius component is absent.

The same unconditioned estimate also removes the shell qualification in the sufficient two-block Hessian scale. By the largest-gap construction above, failure of $t\le1/32$ implies

$$
\eta(A)^2>\frac{1}{5184N(N-1)^4}.
$$

Consequently its exterior failure probability is at most

$$
5184N(N-1)^4\mathcal B_N(R).
\tag{28}
$$

For $R/N^{5/2}\to\infty$, this tends to zero throughout the target window. Every remaining configuration admits the specified two-block split with positive transverse bosonic Hessian and an explicit directional gap. Smoothness of this configuration-dependent split, the fermionic fast spectrum, and the internal block dynamics remain separate requirements for an operator reduction.
