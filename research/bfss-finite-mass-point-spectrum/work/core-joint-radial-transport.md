# A common angular space for the full radial system

The thirty-sixth-batch [simultaneous color reduction](core-radial-count-transfer.md#simultaneous-color-and-potential-reduction) rebuilds the retained space as a low-potential projection inside an exactly high-color ordinary-degree band. The actual low Dirichlet spectrum is preserved to every polynomial order, and both new radial count transfers apply with all outgoing columns recomputed. This does not assert color invariance of the projection defined below.

## Result

The thirty-fifth-batch [radial-equation estimate](core-radial-equation.md), with its [supporting regularity calculation](core-radial-regularity.md), proves a dimension-independent positive-matrix $H^2$ bound on this retained operator's entire low spectral subspace. It gives $\|h\mathbf q'\|\le C(\varepsilon+h)\|\phi\|$ for the full sixteen-charge defect, including all outgoing columns. At the mass-window scale, the squared derivative is $O(h^2)=o(\varepsilon)$ and the absolute pointwise defect and variance are $O(N^{-5/3})$ for normalized vectors. These estimates do not bound the angular dimension or the radial level count.

The thirty-fourth-batch [approximate-variance estimate](core-approximate-variance.md) develops this same retained radial system. Low charge energy now controls the semiclassical derivative of its centered defects, the absolute pointwise retained variance, and the full angular-potential second moment. These statements keep the outgoing columns and do not assume a regular constraint kernel. The low-level count remains open.

The two previously established observations, [ordinary angular degree](core-angular-band.md) and [angular quartic potential](core-potential-observation.md), can be imposed on one finite angular space while preserving every actual low Dirichlet eigenvalue and its multiplicity. This resolves the noncommutation problem for that spectral reduction. It does not give a bound on the number of retained states.

Put

$$
d=N^2-1,\qquad D=9d,\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6},\qquad
R=\rho\mathfrak s_N,\qquad
\Pi_E^D=\mathbf1_{[0,E]}(H_R),\quad E=\frac b{2N}.
\tag{1}
$$

Here $H_R$ is the actual gauge-invariant Dirichlet operator on the ball, with all Spin(9) types and both fermion parities. For fixed $b,\rho>0$, choose a sufficiently small fixed $\rho_->0$. There is an ordinary angular projection $E_A$, supported in a band between two positive multiples of $d$, and a fixed $C>0$ such that

$$
V_A=E_AvE_A,\qquad
P=\mathbf1_{[0,CN/d]}(V_A)\quad\text{on }\operatorname{Ran}E_A,
\tag{2}
$$

has the following property. Restrict the exact Hamiltonian form to radial Dirichlet functions on $(\rho_-\mathfrak s_N,R)$ with angular values in $\operatorname{Ran}P$. If its eigenvalues are $\lambda_j^P$ and those of $H_R$ are $\lambda_j(R)$, then for every $j$ with $\lambda_j(R)\le b/(2N)$,

$$
\boxed{\quad
0\le2N[\lambda_j^P-\lambda_j(R)]
\le C_{b,\rho}e^{-c_{b,\rho}\sqrt{Nd}}.
\quad}
\tag{3}
$$

The same constants work for the entire low spectral subspace; there is no multiplicity factor in the error. The radius and all angular cutoffs are fixed multiples of their stated natural scales.

On this common angular space, each of the sixteen actual polar charge columns satisfies

$$
\boxed{\quad
\|A_\alpha P\|\le C_\rho d,\qquad
\|B_\alpha P\|\le\sqrt{2CN/d}.
\quad}
\tag{4}
$$

These are full columns, including their outgoing parts. Consequently the retained radial Hamiltonian has an exact sixteen-charge mean and variance expression with uniformly bounded matrix coefficients after natural-radius rescaling. No positive gap for its variance, small dimension for its low space, or global point-spectrum conclusion is asserted. These are thirty-second-batch derivations pending independent review.

## Buffered preparation

Write

$$
v(\omega)=\frac12\sum_{i<j}\|[\omega_i,\omega_j]\|_{\mathrm{HS}}^2,
\qquad 0\le v\le\frac49.
\tag{5}
$$

The upper bound follows from $\|[X,Y]\|_{\mathrm{HS}}^2\le2\|X\|_{\mathrm{HS}}^2\|Y\|_{\mathrm{HS}}^2$ and $\sum_i\|\omega_i\|^2=1$. Quartic multiplication has ordinary-degree bandwidth four. The actual Hamiltonian in radial half-density coordinates is

$$
H=-\frac12\partial_r^2+
\frac{-\Delta_S+(D-1)(D-3)/4}{2r^2}
r^4v+rF(\omega).
\tag{6}
$$

Its scalar radial kinetic part and angular Laplacian commute with every ordinary-degree cutoff.

Choose a smooth radial multiplier $\chi$ equal to zero at $r\le\rho_-\mathfrak s_N$ and equal to one above a slightly larger radius. Choose all its transition collars inside the fixed inner forbidden ball supplied by the [Dirichlet inner radial barrier](core-potential-observation.md#angular-potential-consequence). The low subspace has exponentially small norm, of order $e^{-cd}$, throughout a larger collar.

The same collar has exponentially small gradient norm. To see this without a pointwise energy premise, take a scalar cutoff $\eta$ supported in the larger forbidden ball. The spectral IMS identity gives

$$
q_H[\eta u]
=\operatorname{Re}\langle\eta^2u,Hu\rangle
+\frac12\||\nabla\eta|u\|^2,
\qquad u\in\operatorname{Ran}\Pi_E^D.
\tag{7}
$$

As an operator on the low range, the first term is bounded in absolute value by $E\|\Pi_E^D\eta^2\Pi_E^D\|\|u\|^2$. Positivity of $v$ and $F(X)\ge-\kappa_Nr$, with $\kappa_N=4\sqrt{2Nd}$, then bound $\|\nabla(\eta u)\|$ by a polynomial in $N$ times $e^{-cd}$. This proves the required collar gradient estimate. Since

$$
[H,\chi]=-\nabla\chi\cdot\nabla-\frac12\Delta\chi,
\tag{8}
$$

both $\|(1-\chi)\Pi_E^D\|$ and $\|H(1-\chi)\Pi_E^D\|$ are exponentially small, after absorbing polynomial factors. In estimating the latter, use $(1-\chi)H\Pi_E^D=(1-\chi)\Pi_E^DH\Pi_E^D$.

Next choose a smooth ordinary-degree cutoff $p_A$ equal to one on a band slightly wider than the actual low band, and supported in a still wider band. All transitions lie within the established exponentially small angular tails. Choose the sharp band $E_A$ in (2) still wider, with a distance at least $\beta d$ between the support of $p_A$ and either endpoint of $E_A$, where $\beta>0$ is fixed. The lower endpoint stays positive by choosing the nested lower cutoffs sufficiently small.

The commutator $[H,p_A]$ consists only of the quartic and Yukawa multipliers. Their bandwidths are four and one. Enlarging each transition collar by four degrees leaves it within the exponentially small tails; its norm on the ball is at most a polynomial in $N$. Therefore

$$
W_0=p_A\chi\Pi_E^D
\quad\text{satisfies}\quad
\|W_0-\Pi_E^D\|+
\|HW_0-H\Pi_E^D\|
\le C e^{-c\sqrt{Nd}}.
\tag{9}
$$

All operators in (9) act from the actual entire low range. Radial and angular cutoffs preserve the Dirichlet operator domain; the radial cutoff also removes the singular endpoint. The estimates first hold on smooth annular cores and extend using the displayed graph bounds.

The actual potential observation gives a fixed $c_0>0$ with

$$
\|\mathbf1_{\{v>c_0N/d\}}\Pi_E^D\|
\le Ce^{-c\sqrt{Nd}}.
\tag{10}
$$

Although $p_A$ need not commute with this multiplier, (9) implies the same bound for $W_0$. That simple norm comparison is sufficient; no joint spectral decomposition has been assumed.

## Bounded polynomial filter

We need a polynomial bounded on the entire potential interval, so its use does not magnify the small tail in (10). Set $v_*=4/9$ and

$$
v=\frac{v_*}{2}(1-\cos\theta),\quad 0\le\theta\le\pi,
\qquad
v_0=c_0N/d,\quad v_1=2c_0N/d.
\tag{11}
$$

For sufficiently large rank, $v_1<v_*$. Let $\theta_0,\theta_1$ correspond to these thresholds and set $g=\theta_1-\theta_0$. Then $g\asymp\sqrt{N/d}$. On the circle choose integers $n\ge8\pi/g$ and $p\ge1$, and normalize the nonnegative even trigonometric polynomial

$$
K_{n,p}(t)=c_{n,p}
\left[\frac{\sin(nt/2)}{n\sin(t/2)}\right]^{2p}
\tag{12}
$$

to have integral one with respect to normalized circle measure. Its degree is $p(n-1)$. For $|t|\le1/(n\sqrt p)$ the bracket is at least $1-1/(24p)$, so its unnormalized integral is at least $c/(n\sqrt p)$. For circle distance $|t|\ge g/2$, $\sin(|t|/2)\ge |t|/\pi$ gives a bracket of absolute value at most $2\pi/(ng)\le1/4$. Hence

$$
\int_{|t|\ge g/2}K_{n,p}(t)\,\frac{dt}{2\pi}
\le Cn\sqrt p\,16^{-p}.
\tag{13}
$$

Convolve $K_{n,p}$ with the indicator of $|\theta|\ge(\theta_0+\theta_1)/2$. The result is even and has the same trigonometric degree, so it is a real polynomial $q(v)$ of degree at most $p(n-1)$. Positivity and (13) give

$$
\begin{gathered}
0\le q(v)\le1\quad(0\le v\le v_*),\\
q(v)\le\epsilon\quad(0\le v\le v_0),\qquad
q(v)\ge1-\epsilon\quad(v_1\le v\le v_*),\\
\epsilon=Cn\sqrt p\,16^{-p}.
\end{gathered}
\tag{14}
$$

Choose a degree budget $M=\lfloor\beta d/8\rfloor$, take $n=\lceil8\pi/g\rceil$, and $p=\lfloor M/(n-1)\rfloor$. For large rank, $p\asymp\sqrt{Nd}$ and

$$
\deg q\le M,\qquad
\epsilon\le Ce^{-c\sqrt{Nd}}.
\tag{15}
$$

This direct construction preserves the original exponential scale. Powers of $Nv$ alone would introduce a logarithmic loss because they grow on the forbidden potential region.

## Common-space capture

The angular buffer makes the polynomial functional calculus exact on $w=W_0u$:

$$
q(V_A)w=q(v)w.
\tag{16}
$$

Indeed each multiplication by $v$ changes ordinary degree by at most four, and $4\deg q<\beta d$. Thus no intermediate vector reaches the boundary of $E_A$. This is a finite-band identity, not an assertion that the two spectral projections commute.

Take $P$ from (2) with $C=2c_0$, and write $P_>=E_A-P$. Spectral calculus, (14), (16), and the tail bound for $W_0$ imply

$$
\begin{aligned}
\|P_>w\|
&\le(1-\epsilon)^{-1}\|q(V_A)w\|\\
&\le(1-\epsilon)^{-1}
\left[\epsilon\|w\|+\|\mathbf1_{\{v>v_0\}}w\|\right]
\le Ce^{-c\sqrt{Nd}}\|u\|.
\end{aligned}
\tag{17}
$$

This proves norm capture in the common finite angular space. For energy capture, radial derivatives must also be controlled; norm capture alone would not suffice.

Let $H_A$ be the exact Hamiltonian form restriction to $E_A$ on the radial annulus. In half-density coordinates it is $-\partial_r^2/2+K_A(r)$, with $K_A$ a finite matrix. Since the annulus is bounded away from zero and its angular degrees are $O(d)$,

$$
\sup_r\|K_A(r)\|
\le C_{b,\rho}\left(\frac{d^2}{\mathfrak s_N^2}
+\mathfrak s_N^4+\kappa_N\mathfrak s_N\right)
\le C_{b,\rho}N^4.
\tag{18}
$$

The fixed angular projection $P_>$ commutes with the scalar radial kinetic operator. Therefore $[H_A,P_>]$ is a bounded multiplication matrix, of norm at most $2\sup\|K_A\|$. With $w_>=P_>w$, (9), (17), and the exact nonnegative physical form give

$$
\begin{aligned}
q_H[w_>]
&=\operatorname{Re}\langle w_>,P_>H_Aw+[H_A,P_>]w\rangle\\
&\le\|w_>\|\left(\|H_Aw\|+2\sup\|K_A\|\,\|w\|\right)
\le Ce^{-c'\sqrt{Nd}}\|u\|^2.
\end{aligned}
\tag{19}
$$

Polynomial factors have been absorbed by decreasing the exponential constant. This estimate is on the full outgoing physical charge form, rather than on a square of a compressed charge.

The linear map $u\mapsto PW_0u$ thus changes norm by at most $Ce^{-c\sqrt{Nd}}$ and changes the square root of the Hamiltonian form by the same type of error. Apply this map to each whole subspace $\operatorname{Ran}\mathbf1_{[0,\lambda_j(R)]}(H_R)$, using the common upper window in (1). It is injective there for large rank. Min--max gives the upper inequality in (3), with all multiplicities. The lower inequality follows because the annular common-space form is an actual restriction of the original Dirichlet form.

No identification with a global eigenstate is used. A global low vector may have arbitrarily little norm in this ball; the theorem does not supply radial mass capture.

## Exact sixteen-charge radial form

Use the [actual polar charge convention](core-angular-transfer.md#convention):

$$
Q_\alpha=-\frac{i}{\sqrt2}C_\alpha
\left(\partial_r-M_\alpha(r)\right),\qquad
M_\alpha(r)=\frac{A_\alpha}{r}+r^2B_\alpha,
\qquad C_\alpha^*=C_\alpha,\quad C_\alpha^2=I.
\tag{20}
$$

For each fixed rank, the angular range of $P$ consists of smooth vectors with finite ordinary-degree support. Define finite retained matrices and their full outgoing columns by

$$
\begin{gathered}
m_\alpha(r)=PM_\alpha(r)P,\qquad
l_\alpha(r)=(I-P)M_\alpha(r)P,\\
\overline m(r)=\frac1{16}\sum_\alpha m_\alpha(r),\\
\mathcal J_P(r)=\frac1{16}\sum_\alpha(m_\alpha-\overline m)^2
+\frac1{16}\sum_\alpha l_\alpha^*l_\alpha\ge0.
\end{gathered}
\tag{21}
$$

For a radial vector $\Phi=P\Phi$ in the annular Dirichlet form domain, physical supersymmetry and the Hilbert-space variance identity give

$$
\boxed{\begin{aligned}
q_H[\Phi]
&=\frac1{32}\sum_{\alpha=1}^{16}
\int\|\Phi'-M_\alpha\Phi\|^2\,dr\\
&=\frac12\int\left[
\|\Phi'-\overline m\Phi\|^2
+\langle\Phi,\mathcal J_P(r)\Phi\rangle\right]dr.
\end{aligned}}
\tag{22}
$$

The unitary multiplier $C_\alpha$ is removed by norm preservation before making the angular projection. Thus (22) does not assume that $P$ commutes with any $C_\alpha$, and it keeps both outgoing $A_\alpha$ and outgoing $B_\alpha$ columns. It holds first on compact radial tests and then by form closure. Dirichlet boundary conditions are imposed on the Hamiltonian form; no charge-invariant Dirichlet operator domain is presumed.

On the annulus all coefficients are bounded smooth matrices, so integration by parts also gives the exact retained differential expression

$$
H_P=-\frac12\partial_r^2+
\frac12\left(\overline m^2+\overline m'
+\mathcal J_P\right).
\tag{23}
$$

The derivative of the mean cannot be dropped from this expression. Its sign and radial variation are among the remaining dynamical issues.

## Bounded coefficient after rescaling

The free angular operator preserves each ordinary-degree space. On degrees at most $J=O_\rho(d)$, its positive and negative eigenvalues have absolute value at most $a+J$, where $a=(D-1)/2$. This proves the first column bound in (4). The second is stronger than a compressed norm bound: the exact scalar identity $B_\alpha^2=2v$ gives

$$
\|B_\alpha P\|^2
=\|2PvP\|=\|2PV_AP\|
\le2CN/d.
\tag{24}
$$

The same $P$ works for every $\alpha$. Define

$$
\begin{gathered}
x=r/\mathfrak s_N,\qquad h=d^{-1},\qquad
\phi(x)=\mathfrak s_N^{1/2}\Phi(\mathfrak s_Nx),\\
a_\alpha=\frac{PA_\alpha P}{d},\qquad
b_\alpha=\frac{\mathfrak s_N^3}{d}PB_\alpha P,\\
a_\alpha^\perp=\frac{(I-P)A_\alpha P}{d},\qquad
b_\alpha^\perp=\frac{\mathfrak s_N^3}{d}(I-P)B_\alpha P.
\end{gathered}
\tag{25}
$$

All four kinds of columns have norms bounded independently of rank. In particular

$$
\frac{\mathfrak s_N^3}{d}\sqrt{N/d}=1.
\tag{26}
$$

Set

$$
\begin{gathered}
k_\alpha(x)=a_\alpha/x+x^2b_\alpha,\qquad
k_\alpha^\perp(x)=a_\alpha^\perp/x+x^2b_\alpha^\perp,\qquad
\overline k=\frac1{16}\sum_\alpha k_\alpha,\\
J(x)=\frac1{16}\sum_\alpha(k_\alpha-\overline k)^2
+\frac1{16}\sum_\alpha(k_\alpha^\perp)^*k_\alpha^\perp.
\end{gathered}
\tag{27}
$$

On the fixed interval $[\rho_-,\rho]$, these coefficients and every fixed number of their $x$ derivatives are uniformly bounded. Equation (22) becomes

$$
\boxed{\quad
q_H[\Phi]=\frac{d^2}{2\mathfrak s_N^2}
\int_{\rho_-}^{\rho}
\left[\|(h\partial_x-\overline k(x))\phi\|^2
+\langle\phi,J(x)\phi\rangle\right]dx.
\quad}
\tag{28}
$$

The common finite angular space therefore supplies an exact matrix semiclassical radial problem with

$$
\frac{d^2}{\mathfrak s_N^2}=dN^{1/3}\asymp N^{7/3},
\qquad
\int\left[\|(h\partial_x-\overline k)\phi\|^2
+\langle\phi,J\phi\rangle\right]dx
\le\frac b{dN^{4/3}}\|\phi\|^2
\tag{29}
$$

for a retained vector of energy at most $b/(2N)$. The required normalized energy is of order $N^{-10/3}$. Uniformly bounded coefficients do not supply a uniform positive variance gap or a rank-independent low-level count: the matrix dimension grows, the kernel can move with $x$, and the mean transport remains present.

## Remaining count

The [explicit potential multiplicity](core-potential-multiplicity.md) constructs $(d+1)^3$ physical directions in a natural angular interval with scalar-potential quotient of order $N^{-1}$. In that family the selected Schur quotient is nevertheless $O(d^{-1})$, and the radial energy is of order $N^{7/3}$. Thus the common-space reduction does not become a small count simply because its potential threshold is small.

The separate [full-charge potential variance](core-potential-variance.md) also has an exact pointwise kernel, with arbitrarily small positive gaps even under a fixed positive spatial Gram bound and $v=O(N^{-1})$. Those are full-fiber coefficient statements, not estimates for the complete $J(x)$ in (27). They rule out replacing its kinetic and mixed terms by a presumed potential-only gap.

The useful remaining target is the low spectrum of (28), with its actual mean, complete variance, and radial boundary conditions. A sufficient bound on its 256th level would transfer by (3) to the original natural-core criterion. Neither a pointwise potential coefficient nor an exact angular crossing count can replace that radial theorem. Even a successful core count must still be combined with global observation or exterior dynamics before deciding the original question about exact positive spectral atoms at increasing rank.

The thirty-third-batch [common highest-weight calculation](core-joint-highest-weight.md) exhibits an order-$N^{14}$ physical kernel of all sixteen centered kinetic columns, with an exactly positive order-$N^{-1}$ potential variance and order-$N^{7/3}$ restricted radial energy. The [full radial-variance calculation](core-radial-variance.md) retains the kinetic and mixed identities and describes the mean transport of an exact variance kernel under explicit regularity hypotheses. These results sharpen the radial question; they do not establish a count for the particular projection $P$ used here.
