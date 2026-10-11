# SU(2) fermion constant

The calculation uses exactly the normalization of the supplied [SU(2) source](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), equations `eq:form` and `eq:potential`: $\{\theta_I,\theta_J\}=\delta_{IJ}$, $f_{abc}=\sqrt2\,\varepsilon_{abc}$, and

$$
H=\tfrac12p^2+\sum_{a<b}|x^a\wedge x^b|^2+B(x),\qquad
B(x)=\frac i2\sqrt2\,\varepsilon_{abc}x_i^a\Gamma^i_{\beta\delta}\theta^b_\beta\theta^c_\delta.
$$

All norm statements in the first part concern the full irreducible complex Clifford module $\mathcal F$ of the 48 real fermions. The result is an exact pointwise bound, hence is available on gauge-invariant wavefunctions as well. The algebra below is a new derivation and awaits independent review.

## Exact norm

Let $s_1,s_2,s_3\geq0$ be the singular values of the $9\times3$ coordinate matrix $X$, and put

$$
r^2=|x|^2=s_1^2+s_2^2+s_3^2,\qquad p=s_1s_2s_3.
$$

Define $t$ as the largest eigenvalue of

$$
L(s)=\begin{pmatrix}
0&s_3&s_2\\
s_3&0&s_1\\
s_2&s_1&0
\end{pmatrix}.
$$

Then

$$
\boxed{\ \|B(x)\|_{\mathrm{op}}=8\sqrt2\,t\ },\qquad
\boxed{\ t^3-r^2t-2p=0,\quad r\leq t\leq\frac{2r}{\sqrt3}\ }.
$$

For $r>0$, an explicit expression is

$$
\|B(x)\|_{\mathrm{op}}
=16\sqrt{\frac23}\,r\cos\!\left[\frac13\arccos\!\left(\frac{3\sqrt3\,p}{r^3}\right)\right].
$$

At $r=0$ the norm is zero. In particular,

$$
\boxed{\ C_{\mathrm{sharp}}=16\sqrt{\frac23}=13.063945\ldots\ },\qquad
\|B(x)\|_{\mathrm{op}}\leq C_{\mathrm{sharp}}|x|.
$$

Nonzero equality holds precisely when $s_1=s_2=s_3$. If $\operatorname{rank}X\leq2$, the exact norm is instead $8\sqrt2\,r$.

### Reduction to a three-dimensional matrix

Spin(9) rotation and SO(3) color covariance permit the singular-value representative $x_i^a=s_a\delta_{ia}$. The rectangular SVD can use proper transformations because there are unused spatial directions. Set

$$
A_{b\beta,c\delta}=\sqrt2\,\varepsilon_{abc}s_a\Gamma^a_{\beta\delta},\qquad K=iA.
$$

The matrix $A$ is real antisymmetric, $K$ is Hermitian, and $B=(i/2)\theta^TA\theta$. If the eigenvalues of $K$ are $\pm a_j$, $j=1,\ldots,24$, with $a_j\geq0$, orthogonal canonical form gives 24 commuting fermionic mode terms with eigenvalues $\pm a_j/2$. Consequently

$$
\|B\|_{\mathrm{op}}=\frac12\sum_{j=1}^{24}a_j=\frac14\operatorname{Tr}|K|.
$$

Conjugate $K$ by $U=\operatorname{diag}(\Gamma^1,\Gamma^2,\Gamma^3)$. The Clifford relations give

$$
UKU=\sqrt2\,L(s)\otimes J,\qquad J=-i\Gamma^1\Gamma^2\Gamma^3.
$$

Here $J=J^*$, $J^2=1$, and its $+1$ and $-1$ eigenspaces both have dimension eight: $\Gamma^4$ exchanges them. Thus

$$
\operatorname{Tr}|K|=16\sqrt2\operatorname{Tr}|L|.
$$

The characteristic polynomial is $z^3-r^2z-2p$. For $p>0$, $L$ has one positive and two negative eigenvalues: its determinant is $2p>0$, its trace vanishes, and its Perron eigenvalue is positive. The same trace-norm identity follows by continuity when $p=0$. Therefore $\operatorname{Tr}|L|=2t$, proving the exact formula.

### Sharp maximum and shape correction

For fixed $r$, the relevant positive root $t$ increases with $p$, since

$$
\frac{\partial t}{\partial p}=\frac{2}{3t^2-r^2}>0.
$$

The arithmetic–geometric mean inequality gives $0\leq p\leq r^3/(3\sqrt3)$. The endpoints produce $t=r$ and $t=2r/\sqrt3$, respectively, and prove the sharp constant and its equality statement.

Two convenient explicit refinements are

$$
\|B(x)\|_{\mathrm{op}}
\leq8\sqrt2\min\!\left\{\frac{2r}{\sqrt3},\ r+\frac{p}{r^2},\ s_1+s_2+s_3\right\},\qquad r>0.
$$

For the second entry, write $t=r+\delta$ in the cubic to obtain $2r^2\delta+3r\delta^2+\delta^3=2p$, hence $\delta\leq p/r^2$. For the third, split $L$ into its three weighted two-vertex adjacency matrices and apply the operator-norm triangle inequality. The nuclear-norm triangle inequality then gives

$$
\boxed{\ \|B(x)\|_{\mathrm{op}}\leq8\sqrt2\sum_{a=1}^3|x^a|\ }.
$$

The constant $8\sqrt2$ in this last form is sharp, as seen by taking only one nonzero color column.

## Fermion rotation constant

Use orthogonal highest-weight coordinates for Spin(9), so the vector representation has highest weight $(1,0,0,0)$ and Casimir eight. The diagonal Spin(9) action on $\mathcal F$ is the tensor product of three copies of the 16-generator Clifford module $\mathcal F_{16}$.

### Stabilizer weight

The Spin(9) real spinor has complexified first-plane weights $+1/2$ and $-1/2$, each with multiplicity eight. Its Clifford module therefore has first Cartan eigenvalues

$$
\frac14\sum_{j=1}^{8}\epsilon_j,\qquad \epsilon_j\in\{\pm1\}.
$$

The maximum is two, and the corresponding eigenspace has dimension one. The three color copies give the sharp maximum six. Restricting to Spin(8) preserves this Cartan direction. The constant in the supplied SU(2) oscillator exclusion lemma can therefore be taken to be exactly

$$
\boxed{\ M=6\ }.
$$

### Casimir and two-plane support

The one-color decomposition is

$$
\mathcal F_{16}=V_{(2,0,0,0)}\oplus V_{(1,1,1,0)}\oplus V_{(3/2,1/2,1/2,1/2)},
$$

of dimensions $44+84+128=256$. Denote these highest weights by $A,B,C$.

The decomposition can be checked directly without a character table. If $V$ is the nine-dimensional vector representation and $S$ the 16-dimensional spinor, the 256-term Clifford character is

$$
\prod_{\epsilon_2,\epsilon_3,\epsilon_4=\pm1}
\left(e^{(e_1+\epsilon_2e_2+\epsilon_3e_3+\epsilon_4e_4)/4}
+e^{-(e_1+\epsilon_2e_2+\epsilon_3e_3+\epsilon_4e_4)/4}\right)
=\chi_{\operatorname{Sym}^2V}-1+\chi_{\Lambda^3V}+\chi_{V\otimes S}-\chi_S.
$$

Expanding the two sides gives identical weight multiplicities. The three terms are the traceless symmetric tensor, three-form, and gamma-traceless vector-spinor representations, with highest weights $A,B,C$ as stated. An exact integer weight enumeration checked this identity and the dimensions $44,84,128$.

With

$$
c(\lambda)=|\lambda|^2+(7,5,3,1)\cdot\lambda,
$$

any highest weight $\nu$ in a product $V_a\otimes V_b\otimes V_c$ obeys $\nu\preceq\Lambda=a+b+c$. Dominance gives $c(\nu)\leq c(\Lambda)$. Moreover $\Lambda$ lies in the convex hull of $3A,3B,3C$, so convexity of $c$ gives

$$
c(\nu)\leq\max\{c(3A),c(3B),c(3C)\}=\max\{78,72,72\}=78.
$$

The Cartan product $V_{(6,0,0,0)}\subset V_A^{\otimes3}$ attains 78. Thus, for Hermitian fermion rotation generators,

$$
\boxed{\ \left\|\sum_{i<j}S_{ij}^2\right\|=78,\qquad s_{\mathcal F}=\sqrt{78}\ }.
$$

Both sharp constants survive restriction to gauge-singlet fermions. The first Cartan eigenvalue six has a one-dimensional eigenspace, preserved by the commuting SU(2) action. SU(2) has no nontrivial one-dimensional representation, so this line and its Spin(9) orbit $V_{(6,0,0,0)}$ are gauge singlets.

A stronger support bound for large second weight avoids using the scalar Casimir maximum. The largest $H_1+H_2$ eigenvalue in each of $V_A,V_B,V_C$ is two, hence its largest value in $\mathcal F$ is six. If a total rotation type $\mu$ occurs in $V_\nu\otimes\mathcal F$, then

$$
\mu_1+\mu_2\leq\nu_1+\nu_2+6.
$$

For $\mu_2\geq m\geq3$, put $S=\nu_1+\nu_2\geq2m-6$. Dominance and positivity of the remaining Casimir terms give

$$
c(\nu)\geq\nu_1^2+\nu_2^2+7\nu_1+5\nu_2
\geq\frac12S^2+6S
\geq\boxed{\ 2m^2-18\ }.
$$

In the middle inequality, writing $\nu_1=S/2+d$, $\nu_2=S/2-d$, $d\geq0$, leaves the nonnegative remainder $2d^2+2d$. This support argument is stronger than subtracting $\sqrt{78}$ from the total angular-momentum norm.

## Immediate confinement refinement

Retain the sum of column lengths in the supplied SU(2) proof after its equation `eq:one-color`. Its original averaging gives

$$
q(\Psi)\geq\frac14\|\nabla\Psi\|^2+
\int\left[\frac{m+9}{3}\sum_a|x^a|-\|B(x)\|_{\mathrm{op}}\right]|\Psi|^2.
$$

The exact column bound therefore yields, whenever the source's oscillator exclusion hypothesis $\lambda_2>m+6$ holds,

$$
q(\Psi)\geq\frac14\|\nabla\Psi\|^2+
\left(\frac{m+9}{3}-8\sqrt2\right)\int |x|\,|\Psi|^2.
$$

Already $m=25$ makes the coefficient positive. Thus this direct refinement of that particular proof establishes compact resolvent and strict positivity whenever $\lambda_2>31$. This is a sufficient estimate, with no assertion that the label cutoff is optimal. The improved kinetic-budget allocation and gauge averaging explored separately can lower the sufficient cutoff further.

## Sharp gauge average

Define the sphere average

$$
\mathcal A(s)=\mathbb E_{v\in S^2}|Xv|
=\frac1{4\pi}\int_{S^2}\sqrt{s_1^2v_1^2+s_2^2v_2^2+s_3^2v_3^2}\,d\Omega(v).
$$

Then

$$
\boxed{\ \mathcal A(s)\geq\frac{t(s)}2\ },\qquad
\boxed{\ \|B(x)\|_{\mathrm{op}}\leq16\sqrt2\,\mathcal A(s)\ }.
$$

Equality holds exactly at isotropy $s_1=s_2=s_3$ and at rank at most one. In particular, the sharp coefficient relative to the gauge average of the sum of three column lengths is

$$
\boxed{\ \sup_{X\ne0}\frac{\|B(X)\|_{\mathrm{op}}}{3\mathcal A(s)}=\frac{16\sqrt2}{3}\ }.
$$

This inequality was developed jointly with the fermion-weight subtask. The proof is explicit and does not depend on the exploratory quadrature that first tested the claim.

### Reduction to a prolate shape

Write

$$
Q=s_1^2+s_2^2+s_3^2,\qquad E_2=s_1^2s_2^2+s_1^2s_3^2+s_2^2s_3^2,\qquad P=s_1s_2s_3.
$$

The Gaussian radial decomposition and the elementary Laplace representation of the square root yield

$$
\mathcal A(s)=\frac14\int_0^\infty
\left[1-\frac1{\sqrt{1+Qz+E_2z^2+P^2z^3}}\right]z^{-3/2}\,dz.
\tag{1}
$$

For the normalization, take $g\sim N(0,I_3)$, use $\mathbb E|g|=2\sqrt{2/\pi}$, and apply

$$
\sqrt w=\frac1{2\sqrt\pi}\int_0^\infty(1-e^{-uw})u^{-3/2}\,du
$$

to $w=\sum_i s_i^2g_i^2$, followed by $z=2u$. Equation (1) shows that $\mathcal A$ strictly increases with $E_2$ at fixed $Q,P$. The eigenvalue $t$ depends only on $Q,P$.

Suppose $0<P<(Q/3)^{3/2}$ and minimize $E_2$ at fixed $Q,P$. Set $q_i=s_i^2$. The constraint set is compact inside the positive octant. If its coordinates are not all equal, the two constraint gradients are independent. Lagrange multipliers imply

$$
q_i(Q-q_i)=\alpha q_i+\beta.
$$

Thus at least two coordinates are equal. If their common value is $z$, the third is $Q-2z$ and $z^2(Q-2z)=P^2$. There are precisely two positive possibilities $x,y$ with

$$
0<x<Q/3<y<Q/2.
$$

The equality of their products implies $Q(x+y)=2(x^2+xy+y^2)$. Since $E_2(z)=2Qz-3z^2$,

$$
E_2(y)-E_2(x)
=(y-x)\bigl(2Q-3(x+y)\bigr)
=\frac{(y-x)^3}{x+y}>0.
$$

The minimizing shape therefore has two smaller equal singular values: $(a,b,b)$ with $a\geq b>0$. It is enough to prove the inequality for this prolate shape.

### Prolate comparison

By homogeneity set $a=1$ and $b=\rho\in(0,1]$. Direct integration over the axial sphere coordinate and diagonalization of $L$ give

$$
\mathcal A(1,\rho,\rho)
=\frac12+\frac{\rho^2}{2\sqrt{1-\rho^2}}
\operatorname{arsinh}\frac{\sqrt{1-\rho^2}}\rho,
\qquad
\frac t2=\frac{1+\sqrt{1+8\rho^2}}4.
$$

The first formula at $\rho=1$ is understood by continuity. For $x=\sqrt{1-\rho^2}/\rho$, the desired inequality becomes

$$
\operatorname{arsinh}x\geq\frac{4x}{\sqrt{x^2+9}+\sqrt{x^2+1}}.
\tag{2}
$$

Let $f$ be the left side minus the right side. Rationalizing the denominator gives

$$
f'(x)=\frac12\left[
\frac{2x^2+3}{\sqrt{x^2+1}}-
\frac{2x^2+9}{\sqrt{x^2+9}}
\right]\geq0,
$$

because

$$
(2x^2+3)^2(x^2+9)-(2x^2+9)^2(x^2+1)=8x^4.
$$

Since $f(0)=0$, equation (2) follows and is strict for $x>0$. This proves the positive-product case, including the equality condition.

If $P=0$, compare equation (1) with $E_2=0$. This gives $\mathcal A(s)\geq\sqrt Q/2=t/2$, strictly unless $E_2=0$, which is exactly rank at most one. The same integral also proves the useful universal bound $\mathcal A(s)\geq r/2$ by comparison with the rank-one shape at fixed $Q$.

## Full spherical degree bound

The companion confinement calculation observes that the full Euclidean spherical harmonic degree is stronger than the Spin(9) Casimir bound above. On degree-$k$ harmonics in $\mathbb R^{27}=\mathbb R^9\otimes\mathbb R^3$, the largest eigenvalue of $H_1+H_2$ is at most $k$: each coordinate factor has maximum one, and harmonic projection commutes with Spin(9). Tensoring with $\mathcal F$ adds at most six. Therefore a wavefunction in total Spin(9) type $\mu$ has only degrees

$$
k\geq k_{\min}:=\max\{0,\lceil\mu_1+\mu_2-6\rceil\}.
$$

For each allowed harmonic, the angular term of the 27-dimensional Euclidean kinetic form is $k(k+25)r^{-2}$. The 27-dimensional radial Hardy inequality adds $25^2/(4r^2)$. Consequently

$$
\boxed{\ \|\nabla\Psi\|^2\geq(k_{\min}+25/2)^2\int\frac{|\Psi(x)|^2}{r^2}\,dx\ }.
$$

This inequality holds before gauge restriction and hence on the physical space. It supplies an explicit inverse-square term for finite-label lower bounds without a fermion Casimir subtraction.
