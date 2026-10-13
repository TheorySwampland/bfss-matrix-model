# Angular transfer in the natural core

## Result

The thirtieth batch strengthens both observations to exponential accuracy at a fixed $O(N^2)$ cutoff: see the [actual global observation](core-angular-observation.md) and the [Dirichlet spectral transfer](core-chiral-coercivity.md#finite-angular-dirichlet-spectrum). The estimates below remain valid and supply the angular algebra used there.

The actual radial charge algebra gives a stronger angular statement than the degree tightness in [Radial compatibility curvature](radial-compatibility-curvature.md#actual-angular-scale). For every fixed natural-radius ball and fixed low-energy window, the entire physical spectral subspace has squared angular tail $O(N^{-2})$ above a sufficiently large **fixed multiple of $N^2$**. An ordinary smooth angular cutoff at another fixed multiple of $N^2$ then has charge error $O(N^{-4/3})$ in that ball. This is smaller than the mass-scale charge budget $N^{-1/2}$.

A separate theorem applies to the actual Dirichlet low spectral subspace, without assuming that it comes from global low spectral vectors. Every low Dirichlet eigenvalue, with multiplicity, is approximated to $o(N^{-1})$ by a finite angular system if its degree cutoff satisfies $L/N^{25/12}\to\infty$. This theorem retains the radial Dirichlet condition, every physical Spin(9) type and both fermion parities.

The mechanism is an exact chiral angular pencil. Its large off-diagonal block is skew-adjoint after identifying the two angular Dirac branches; the diagonal block has a much smaller Sylvester bound. A sufficiently high angular block therefore has a uniform singular-value gap at natural radius even when the off-diagonal block is large. This supplies the angular tail theorem. It does not bound the number of low modes in the remaining finite angular system, prove radial ground energy $O(N^{-1})$, or produce or exclude a positive spectral atom. These are twenty-ninth-batch derivations, without a separate review.

## Convention

Put

$$
d=N^2-1,\qquad D=9d,\qquad a=\frac{D-1}{2},\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
\kappa_N=4\sqrt{2Nd}.
\tag{1}
$$

Let $\mathsf P_\ell$ be the ordinary spherical harmonic projection of degree $\ell$, including the entire fermion fiber. It commutes with gauge and Spin(9) actions. For a fixed real unit charge label, use the actual polar half-density operators from [Radial charge profile](radial-charge-profile.md#actual-radial-operator):

$$
\widetilde Q=-\frac{i}{\sqrt2}C\left(\partial_r-\frac{K(r)}r\right),
\qquad K(r)=A+r^3B,
\tag{2}
$$

where

$$
\begin{gathered}
C^*=C,\quad C^2=I,\quad CAC=-A,\quad CBC=-B,\\
A^2-A=-\Delta_S+a(a-1),\qquad
\{A+1,B\}=2F(n),\qquad B^2=2V(n).
\end{gathered}
\tag{3}
$$

The Yukawa bound is $\|F(n)\|\le\kappa_N$. The commutator estimate already used in the angular compatibility note gives

$$
0\le V(n)\le\frac49,\qquad \|B\|\le\frac{2\sqrt2}{3}.
\tag{4}
$$

Here $B$ is the bounded cubic angular multiplier in (2), not the degree-two ambient potential term in a supercharge. In particular $B$ changes ordinary harmonic degree only by $\pm1,\pm3$, while the linear multiplier $F(n)$ changes it only by $\pm1$. The operator $A$ preserves each ordinary harmonic degree.

## Chiral angular pencil

Let $\mathcal H_+=\mathbf1_{(0,\infty)}(A)\mathcal H_{\mathrm{ang}}$ on the gauge-invariant angular space, and set $T=A|_{\mathcal H_+}$. The map

$$
U:\mathcal H_+\oplus\mathcal H_+\longrightarrow\mathcal H_{\mathrm{ang}},
\qquad U(x,y)=x+Cy
\tag{5}
$$

is unitary. Its two coordinates are not separately asserted to be Spin(9) invariant. In these coordinates,

$$
U^*AU=\begin{pmatrix}T&0\\0&-T\end{pmatrix},\qquad
U^*BU=\begin{pmatrix}\mathsf P&\mathsf Z\\-\mathsf Z&-\mathsf P\end{pmatrix},
\qquad T\ge a,\quad \mathsf P^*=\mathsf P,\quad \mathsf Z^*=-\mathsf Z.
\tag{6}
$$

The last two signs follow from $B=B^*$ and $CBC=-B$. Write $E_k=\mathbf1_{\{a+k\}}(T)$ for monogenic degree $k\ge0$. Its positive-branch vectors have ordinary harmonic degree $k$; their images under $C$ have ordinary degree $k+1$. The exact selection rule is

$$
\boxed{\begin{aligned}
E_j\mathsf P E_k&=0&&\text{unless }j-k\in\{-1,1\},\\
E_j\mathsf Z E_k&=0&&\text{unless }j-k\in\{-2,0,2\}.
\end{aligned}}
\tag{7}
$$

Indeed, between $A$ eigenvalues $\lambda,\mu$, equation (3) reads

$$
(\lambda+\mu+2)B_{\lambda\mu}=2F_{\lambda\mu}.
\tag{8}
$$

On the positive branch the denominator never vanishes, so the linear degree rule for $F$ proves the first line. Cubic multiplication initially permits $j-k\in\{-2,0,2,4\}$ for $\mathsf Z$. Skew-adjointness also requires its negative, leaving exactly the second line.

The same-branch part has the convergent Sylvester representation

$$
\mathsf P=2\int_0^\infty e^{-s(T+1)}F_{++}e^{-s(T+1)}\,ds,
\qquad
\boxed{\ \|\mathsf P\|\le\frac{\kappa_N}{a+1}.\ }
\tag{9}
$$

The identity follows first on spectral blocks from $\{T+1,\mathsf P\}=2F_{++}$ and then in the bounded operator norm. For $E_{\ge L}=\mathbf1_{[a+L,\infty)}(T)$ it also gives

$$
\|E_{\ge L}\mathsf P E_{\ge L}\|
\le\frac{\kappa_N}{a+L+1}.
\tag{10}
$$

In contrast, the available unconditional bound on $\mathsf Z$ is of order one. The exact square relation retains its correlation with the potential:

$$
\mathsf P^2-\mathsf Z^2=2V_{++},\qquad
\|\mathsf Zx\|^2=2\langle x,V_{++}x\rangle-\|\mathsf Px\|^2.
\tag{11}
$$

For $t=r^3$, let $\mathsf D(t)=T+t\mathsf P$. A fixed Hadamard unitary changes $K=A+tB$ into

$$
\begin{pmatrix}0&\mathsf D(t)-t\mathsf Z\\
\mathsf D(t)+t\mathsf Z&0\end{pmatrix}.
\tag{12}
$$

Consequently the skew block cannot destroy a strictly positive lower bound on $\mathsf D(t)$: its contribution to the real quadratic form of $\mathsf D(t)\pm t\mathsf Z$ is zero. Compress both coordinates to $E_{\ge L}$, and denote the resulting angular pencil by $K_{\ge L}(r)$. Equations (10)--(12) prove

$$
\boxed{\quad
\|K_{\ge L}(r)w\|
\ge\left(a+L-\frac{r^3\kappa_N}{a+L+1}\right)\|w\|
\quad}
\tag{13}
$$

whenever the displayed coefficient is positive. This is a singular-value estimate for the compressed self-adjoint pencil; it assumes no smallness of the off-diagonal block. It also follows directly by pairing $K_{\ge L}w$ with $\operatorname{diag}(I,-I)w$ before the Hadamard change.

At $r\le R=\rho\mathfrak s_N$, the identity $\kappa_N\mathfrak s_N^3=4\sqrt2d^2$ shows that one can choose a fixed $\Lambda=\Lambda(\rho)$ and $c_\rho>0$ such that

$$
L_0=\lceil\Lambda d\rceil,
\qquad
\|K_{\ge L_0}(r)w\|\ge c_\rho d\|w\|
\quad(0<r\le R).
\tag{14}
$$

For example it suffices to choose $\Lambda$ with a strict margin in $(9/2+\Lambda)^2>4\sqrt2\rho^3$. The compression preserves the paired chiral branches. An arbitrary cutoff in only one branch would not justify (13).

## Vanishing angular tail of the actual low window

Fix $b,\rho>0$ and write $\Pi_{N,b}=\mathbf1_{[0,b/(2N)]}(H_N)$. The established [whole-window radial estimate](low-window-radial-bound.md#radial-derivative) gives, uniformly for normalized $u\in\operatorname{Ran}\Pi_{N,b}$,

$$
\|\Phi'\|^2\le C_bN^{1/3},\qquad
\|\widetilde Q\Phi\|^2\le\frac b{2N},
\qquad \Phi=r^a u(r\cdot).
\tag{15}
$$

Choose a smooth function $g$, equal to zero below $\Lambda$ and to one above $\Lambda+1$, with $0\le g\le1$. In the coordinates (5), put

$$
G=\operatorname{diag}\left(g((T-a)/d),g((T-a)/d)\right).
\tag{16}
$$

A harmless enlargement of $\Lambda$ makes its support lie in the high block of (14). It commutes with $A$ and has support in that block. The finite shift rule (7) and the rank-independent bound (4) imply

$$
\|[B,G]\|\le C_g/d.
\tag{17}
$$

For completeness, decompose $B$ into its finitely many shifts with respect to monogenic degree. Each shift has norm at most a fixed multiple of $\|B\|$, by orthogonality of its input and output degree blocks. The coefficient difference of $g$ across a shift of size at most two is at most $2\|g'\|_\infty/d$. This proves (17) without an angular dimension factor.

The actual charge equation, retaining the nonzero charge of a spectral packet, is

$$
K(r)\Phi=r\Phi'-i\sqrt2rC\widetilde Q\Phi.
\tag{18}
$$

Apply the compressed estimate (14) to $G\Phi$. Since $G$ commutes with $A$, its only pencil commutator is $r^3[B,G]$. Thus, for almost every $0<r\le R$,

$$
\|G\Phi(r)\|
\le\frac C d\left(r\|\Phi'(r)\|+
r\|\widetilde Q\Phi(r)\|+\frac{r^3}{d}\|\Phi(r)\|\right).
\tag{19}
$$

The projections in (19) can be dropped from the right-hand norms; no commutation between $G$ and the radial Clifford multiplier is needed. Local regularity on annuli supplies the angular domains. The closed radial and charge bounds in (15) then justify integration and exhaustion toward the origin. Integrating (19) gives

$$
\|\mathbf1_{\{r\le R\}}G\Phi\|^2
\le C_{b,\rho}\left[
\frac{R^2}{d^2}(N^{1/3}+N^{-1})+\frac{R^6}{d^4}\right]
\le\frac{C_{b,\rho}}d.
\tag{20}
$$

On ordinary harmonic degree $\ell$, the monogenic degree is either $\ell$ or $\ell-1$. Therefore $G$ is the identity on every sufficiently high ordinary harmonic degree. Enlarging a fixed constant $L_\rho$ yields the actual operator estimate

$$
\boxed{\quad
\left\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
\mathbf1_{\{\ell\ge L_\rho d\}}\Pi_{N,b}\right\|^2
\le\frac{C_{b,\rho}}d=O_{b,\rho}(N^{-2}).
\quad}
\tag{21}
$$

The intermediate paired-branch cutoff uses a fixed charge label, but the final projection in (21) is the ordinary harmonic projection and commutes with both physical symmetry actions. The theorem includes every rotation type, both parities and continuous low-energy packets. It assumes no outer moment, ground-state mass in the ball or eigenvector condition.

## Actual core cutoff at degree proportional to rank squared

Let $p\in C^\infty([0,\infty);[0,1])$ equal one on $[0,1]$ and zero on $[2,\infty)$, and write

$$
P_L=p(\ell/L)=\sum_{\ell\ge0}p(\ell/L)\mathsf P_\ell.
\tag{22}
$$

Because $P_L$ commutes with each $A_\alpha$, the exact first-order identity on the physical annular core is

$$
\boxed{\quad
\widetilde Q_\alpha P_L
=C_\alpha P_LC_\alpha\widetilde Q_\alpha
-\frac{i}{\sqrt2}C_\alpha r^2[P_L,B_\alpha].
\quad}
\tag{23}
$$

The first term contains a contraction. The cubic bandwidth gives the stronger localized commutator bound

$$
\|[P_L,B_\alpha]v\|
\le\frac{C_p}{L}\|\mathbf1_{\{\ell\ge L-3\}}v\|,
\tag{24}
$$

uniformly in rank and charge label. To see this, decompose $B_\alpha$ into its four shifts $s=\pm1,\pm3$. Each shift has operator norm at most $\|B_\alpha\|$, and its coefficient difference is at most $|s|\|p'\|_\infty/L$. Both cutoff coefficients equal one when the input degree is below $L-3$.

Choose $L=c_\rho d$ with a fixed $c_\rho>L_\rho+1$. For $u\in\operatorname{Ran}\Pi_{N,b}$, (21), (24) and $R=\rho\mathfrak s_N$ give

$$
\boxed{\begin{aligned}
\|\mathbf1_{\{r\le R\}}(I-P_L)u\|&\le C_{b,\rho}N^{-1}\|u\|,\\
\|\mathbf1_{\{r\le R\}}r^2[P_L,B_\alpha]u\|
&\le C_{b,\rho}N^{-4/3}\|u\|.
\end{aligned}}
\tag{25}
$$

If $\chi$ is a real radial cutoff supported inside $B_R$, with $|\chi|\le1$, equation (23) holds for $\chi u$ and its error is bounded by the second line of (25). In particular,

$$
\sqrt{q_H[P_L\chi u]}
\le\sqrt{q_H[\chi u]}+C_{b,\rho}N^{-4/3}\|u\|.
\tag{26}
$$

For a fixed smooth cutoff scaled with $\mathfrak s_N$, the scalar charge localization formula further bounds its right side by
$[\sqrt{b/(2N)}+C\mathfrak s_N^{-1}+CN^{-4/3}]\|u\|$.
The norm loss in (25) is absolute relative to $\|u\|$; it is not a lower bound on $\|\chi u\|$. Thus this result does not supply the missing radial capture of a global packet.

## Dirichlet low-subspace transfer

The preceding stronger estimate uses the global radial bound (15). An independent argument controls every low vector of the actual Dirichlet Hamiltonian $H_{N,R}^D$ on $B_R$, without transferring that premise to the Dirichlet problem.

Let $\mathcal V\subset D(q_{H_{N,R}^D})$ be a subspace with

$$
q_{H_{N,R}^D}[u]\le E\|u\|^2\quad(u\in\mathcal V).
\tag{27}
$$

Since $V\ge0$ and $F(X)\ge-\kappa_NR$ on the ball,

$$
\frac12\|\nabla u\|^2\le(E+\kappa_NR)\|u\|^2.
\tag{28}
$$

The angular part of this gradient therefore gives, for every integer $m\ge1$,

$$
\boxed{\quad
\|\mathbf1_{\{\ell\ge m\}}u\|^2
\le\frac{2R^2(E+\kappa_NR)}{m(m+D-2)}\|u\|^2.
\quad}
\tag{29}
$$

For $L\ge6$, define

$$
\varepsilon^2=\frac{2R^2(E+\kappa_NR)}{(L-3)(L+D-5)},
\qquad
\delta=C_p\frac{R^2}{L}\varepsilon.
\tag{30}
$$

The ordinary degree cutoff preserves the Dirichlet form domain: it is a contraction for the scalar gradient, commutes with radius, and preserves the zero boundary trace. On the bounded ball the multiplication coefficients are bounded. Approximating by the smooth physical Dirichlet core therefore extends (23) to this form domain. Combining (23)--(24) with (29) proves the uniform subspace estimates

$$
\boxed{\begin{aligned}
\|P_Lu\|^2&\ge(1-\varepsilon^2)\|u\|^2,\\
\sqrt{q_{H_{N,R}^D}[P_Lu]}
&\le\sqrt{q_{H_{N,R}^D}[u]}+\delta\|u\|.
\end{aligned}}
\tag{31}
$$

In particular $P_L|_{\mathcal V}$ is injective when $\varepsilon<1$. No basis-dependent summation or dimension factor enters (31).

Let $H_{N,R;2L}^D$ be the restriction of the physical Dirichlet form to ordinary harmonic degrees at most $\lfloor2L\rfloor$, and let $\lambda_j(R)$ and $\lambda_j^{(2L)}(R)$ denote the full and restricted eigenvalues. For every $j$ with $\lambda_j(R)\le E$, min--max and (31) give

$$
\boxed{\quad
\lambda_j(R)\le\lambda_j^{(2L)}(R)
\le\frac{(\sqrt{\lambda_j(R)}+\delta)^2}{1-\varepsilon^2}.
\quad}
\tag{32}
$$

The same map works on the entire Dirichlet spectral subspace below $E$. Hence (32) retains all multiplicities, including degeneracies crossing rotation type or parity. The left inequality is the ordinary form-domain restriction inequality; the right inequality uses the injective image of the first $j$ full eigenspaces.

At $R=\rho\mathfrak s_N$ and $E=b/(2N)$, for $L\gg d$ the estimates become

$$
\varepsilon^2=O_{b,\rho}(N^4/L^2),\qquad
\delta=O_{b,\rho}(N^{11/3}/L^2).
\tag{33}
$$

Consequently

$$
\boxed{\quad
\frac{L_N}{N^{25/12}}\longrightarrow\infty
\quad\Longrightarrow\quad
0\le\lambda_j^{(2L_N)}(R)-\lambda_j(R)=o(N^{-1})
\quad\text{uniformly when }\lambda_j(R)\le\frac b{2N}.
\quad}
\tag{34}
$$

Using only (28)--(29), the cutoff $L\asymp N^2$ gives a charge error of order $N^{-1/3}$, which is too large for this conclusion. Equation (21) repairs that error for actual global low states, but it has not been established here for arbitrary Dirichlet low vectors.

## Remaining finite radial datum

After the finite angular restriction in (32), the half-density Hamiltonian is an ordinary finite system of radial equations with matrix coefficients:

$$
H_{N,R;2L}^D
=-\frac12\partial_r^2+
\frac{\mathsf L(\mathsf L+D-2)+a(a-1)}{2r^2}
+r^4V_{2L}+rF_{2L},
\tag{35}
$$

where $\mathsf L$ is ordinary harmonic degree, $V_{2L}$ and $F_{2L}$ are the exact compressed physical angular matrices, the origin has the inherited Friedrichs condition, and the boundary condition at $R$ is Dirichlet. This is finite in angular dimension, not in radial dimension. That angular dimension can be very large; no efficient numerical implementation is claimed.

The chiral form (12) also identifies information absent from a mere angular tail bound. Small singular vectors of

$$
T+r^3\mathsf P+r^3\mathsf Z
\tag{36}
$$

in the retained block must sample negative drift in $T+r^3\mathsf P$. The potential identity (11) controls the magnitude of the skew block but not its correlation with that negative drift. Radial normalizability still imposes the global boundary condition on this system. The radial evolution is self-adjoint rather than unitary, so the two branch norms do not obey an ordinary probability-transfer law.

Equations (21), (25) and (34) remove uncontrolled high angular degree as an independent core obstacle at the stated scales. They leave a concrete low-angular matrix and radial-boundary problem. A uniform count for (35), an estimate of its small-singular-vector correlation in (36), or another actual stopped-block coercivity estimate is still needed. No finite angular level in this note is identified with a global positive eigenvalue.
