# SU(2) transverse occupation estimate

Date: 2026-10-12. This note retains the fast fermion occupation number in the principal-axis slice. It supplies exact finite-dimensional block information and a sharp operator completion for the off-diagonal Yukawa coupling. These estimates improve the isolated norm bound used in [su2-low-label-cancellation.md](su2-low-label-cancellation.md). They do not by themselves establish a numerical SU(2) threshold at $\mu_2\geq6$; the principal-axis kinetic measure and localization must also be included.

## Principal-axis convention

Use

$$
x^1=R e_9,\qquad x^2=z_2,\qquad x^3=z_3,\qquad z_2,z_3\perp e_9,\qquad R>0.
$$

Write $\xi=\theta^1$ for the sixteen slow real fermions and introduce sixteen fast complex modes

$$
c=\frac{\theta^2+i\Gamma^9\theta^3}{\sqrt2},\qquad N=\sum_{\alpha=1}^{16}c_\alpha^\dagger c_\alpha.
$$

Then

$$
B_0=\sqrt2R(N-8),\qquad
B_\perp=C_++C_-,\qquad [N,C_\pm]=\pm C_\pm,\qquad C_-=C_+^*.
$$

With all slow fermions placed to the left,

$$
C_+=\xi^T\bigl(\Gamma(z_2)\Gamma^9+i\Gamma(z_3)\bigr)c^\dagger.
\tag{1}
$$

A simultaneous residual SO(2) color and Spin(8) spatial rotation preserves $B_0,N$ and puts $z_2=a e_1,z_3=b e_2$, where $a,b\geq0$ are the transverse singular values. Put $\rho^2=|z_2|^2+|z_3|^2=a^2+b^2$.

## Sharp occupation completion

Let $t(r,a,b)$ be the largest eigenvalue of

$$
\begin{pmatrix}0&b&a\\b&0&r\\a&r&0\end{pmatrix},
\qquad
 t^3-(r^2+a^2+b^2)t-2rab=0.
$$

For every $s>0$, the exact lowest eigenvalue of $sN+B_\perp$ is

$$
\boxed{\ \inf\sigma(sN+B_\perp)
=8s-8\sqrt2\,t(s/\sqrt2,a,b)\ }.
\tag{2}
$$

Indeed, $sN+B_\perp=B(s/\sqrt2,a,b)+8s$, and the [exact fermion norm](su2-fermion-constant.md) gives the symmetric extremal eigenvalues $\pm8\sqrt2\,t$.

At fixed $r$ and $a^2+b^2=\rho^2$, the root $t$ increases with $ab$. Its largest value occurs at $a=b=\rho/\sqrt2$, where the cubic factors and gives

$$
t(r,a,b)\leq\frac{r+\sqrt{r^2+4\rho^2}}2.
$$

Consequently

$$
\boxed{\ sN+B_\perp\geq4s-4\sqrt{s^2+8\rho^2}\ }.
\tag{3}
$$

Equation (3) is the sharp lower bound uniform over transverse shapes at fixed $\rho$. There is no norm estimate of a many-body matrix in this argument; the entire calculation uses the three-dimensional characteristic polynomial.

A useful quadratic version retaining the shape is

$$
\boxed{\ sN+B_\perp\geq-\frac{8(a+b)^2}{s}\geq-\frac{16\rho^2}{s}\ }.
\tag{4}
$$

For completeness, let $d=(a+b)^2$ and test the cubic at $r+d/(2r)$. Its value is

$$
\frac{d(3d-2\rho^2)}{4r}+\frac{d^3}{8r^3}\geq0.
$$

The cubic has exactly one strictly positive root, so $t\leq r+d/(2r)$, proving (4). Expansion at fixed transverse shape and $a,b\to0$ gives

$$
8s-8\sqrt2\,t(s/\sqrt2,a,b)
=-\frac{8(a+b)^2}{s}+O(\rho^4/s^3).
$$

Thus the coefficient in the quadratic estimate is sharp; no smaller universal coefficient can be obtained while retaining only $sN$ and a quadratic function of the transverse coordinates.

For $0<\epsilon\leq1$, set $s=\sqrt2\epsilon R$ and retain the rest of $B_0$. Equations (3)–(4) become

$$
\boxed{\ B_0+B_\perp
\geq\sqrt2R\bigl[(1-\epsilon)N-8\bigr]
+4\sqrt2\epsilon R-4\sqrt2\sqrt{\epsilon^2R^2+4\rho^2}\ },
\tag{5}
$$

and

$$
B_0+B_\perp
\geq\sqrt2R\bigl[(1-\epsilon)N-8\bigr]
-\frac{4\sqrt2(a+b)^2}{\epsilon R}
\geq\sqrt2R\bigl[(1-\epsilon)N-8\bigr]
-\frac{8\sqrt2\rho^2}{\epsilon R}.
\tag{6}
$$

This converts the transverse Yukawa coupling into a correction to the quadratic transverse potential while retaining an explicit fast occupation gap. For example, the quadratic coefficient in $R^2\rho^2+B_0+B_\perp$ remains positive whenever $R^3>8\sqrt2/\epsilon$. The exact square-root version (5) is stronger at moderate $R$ and remains finite in the limit $s\downarrow0$.

## Exact occupation block

Let $P_n$ denote fast occupation $N=n$. The following uniform block estimate holds:

$$
\boxed{\ \|P_{n+1}B_\perp P_n\|
\leq(a+b)\sqrt{\frac{(n+1)(16-n)}2},\qquad0\leq n\leq15\ }.
\tag{7}
$$

If one transverse singular value vanishes, (7) is an equality for every $n$. In that case the raising operator is a sum of sixteen commuting local ladder operators. Its rescaling $J_+=\sqrt2C_+/a$, together with $J_-=J_+^*$ and $J_3=N-8$, obeys the $\mathfrak{su}(2)$ algebra. The largest spin is eight and occurs. Its ladder coefficient is exactly the right side of (7) with $b=0$. For general $a,b$, apply the triangle inequality to the two rank-one transverse contributions, each of which raises the same $N$.

At the extreme occupations there is a stronger exact statement:

$$
\boxed{\ \|B_\perp P_0\|^2
=\|P_{16}B_\perp P_{15}\|^2=8(a+b)^2\ }.
\tag{8}
$$

Thus the transition out of the fast ground has squared norm at most $16\rho^2$, whereas the squared full-fiber norm is $128\rho^2$.

### Small exact cell representation

The occupation block can be reduced further without constructing the $2^{24}$-dimensional fermion matrix. The transverse Clifford matrices give eight independent cells, each containing two fast complex modes $f,g$ and one slow complex mode $d$. Up to unitary phases, its raising operator is

$$
C_{+,\mathrm{cell}}=(a+b)f^\dagger d+(a-b)g^\dagger d^\dagger.
\tag{9}
$$

Each eight-dimensional cell splits into two three-state chains with fast occupations $0,1,2$ and ladder weights $(a+b,a-b)$ or their reversal, plus two dark singlets at fast occupation one. The sign of $a-b$ can be removed by a phase.

Equation (8) follows immediately: on the fast vacuum each cell contributes either $(a+b)^2$ or $(a-b)^2$ to $C_-C_+$ depending on its slow occupation. The largest sum of the eight cell contributions is $8(a+b)^2$.

For exact intermediate-occupation computation, tensor the eight small chains and use permutation symmetry among cells of each orientation. A group of $p$ identical chains has the symmetric occupation basis $(u_0,u_1,u_2)$ with $u_0+u_1+u_2=p$. Its two raising coefficients are

$$
(a+b)\sqrt{u_0(u_1+1)},\qquad
|a-b|\sqrt{u_1(u_2+1)},
$$

with the weights reversed for the other orientation. The maximum block norm is attained in these symmetric subspaces: the matrices have nonnegative entries, and averaging a Perron vector of $C_-C_+$ over permutations preserves its top eigenspace and yields a nonzero invariant vector. One may retain all choices of the two chain counts and the dark-singlet count. The product symmetric space has dimension at most $225$ before imposing the total fast occupation, so it is already a small exact matrix problem.

## Lowest allowed joint oscillator block

Now use the full principal-axis quadratic oscillator with source normalization:

$$
H_0=-\tfrac12\Delta_z+R^2\rho^2+B_0
=\sqrt2R(N_b+N).
\tag{10}
$$

The fast vacuum is a Spin(8) singlet. The slow Clifford module has first stabilizer weight at most two, the bosonic excitation level contributes at most $N_b$, and $N$ fast creators contribute at most $\tfrac12\min\{N,16-N\}$. Thus a parent type with $\mu_2\geq6$ can only contain joint levels satisfying

$$
N_b+\frac12\min\{N,16-N\}\geq4.
\tag{11}
$$

The least eigenvalue of $H_0$ permitted by (11) is $4\sqrt2R$. Equality forces $(N_b,N)=(4,0)$. Its only stabilizer type with first coordinate at least six is

$$
\nu=(6,0,0,0).
$$

Let $P$ project onto this level and type, including its multiplicity from the two transverse colors. Then

$$
\boxed{\ P B_\perp P=0,\qquad
P B_\perp^2P=\frac{48\sqrt2}{R}P\ }.
\tag{12}
$$

Moreover $B_\perp P$ lies entirely in the $H_0$ level $6\sqrt2R$.

### Coupling calculation

On the fast vacuum, direct contraction of the $c,c^\dagger$ pair in (1) gives

$$
P_0B_\perp^2P_0
=8\rho^2+2i\,\xi^T\Gamma(z_3\wedge z_2)\Gamma^9\xi,
\tag{13}
$$

up to the harmless sign convention for the wedge. Consider the highest-weight multiplicity space for $\nu=(6,0,0,0)$. Its slow fermion vector is the unique $H_1=2$ vector $v$, and its bosons are homogeneous degree-four polynomials in the two creation modes of spatial weight $+e_1$.

Every slow quadratic multiplier $i\xi^T\Gamma^i\Gamma^j\Gamma^9\xi$ has zero expectation in $v$. One direct way to see this is to use the pure-state Clifford covariance of the extremal $H_1$ line: its antisymmetric part is proportional to $\Gamma^{12}$. The expectation therefore reduces to a multiple of $\operatorname{Tr}(\Gamma^{12}\Gamma^i\Gamma^j\Gamma^9)$, which vanishes since this is an odd Clifford trace of degree at most five, strictly below nine. This proves zero compression of the second term in (13) on the entire highest-weight multiplicity space. Spin(8) covariance propagates it to $P$.

The scalar oscillator moment on level $N_b=4$ is

$$
P\rho^2P=\frac{4+8}{\sqrt2R}P.
$$

Equation (12) follows. Zero compression is sufficient here; the individual slow quadratic multipliers need not annihilate $v$.

Finally, multiplication by $z$ changes $N_b$ by $\pm1$, and $B_\perp$ changes $N$ by $\pm1$. Starting from $(4,0)$, the possible images are $(3,1)$ and $(5,1)$. The first has stabilizer first weight at most $3+2+1/2<6$ and hence vanishes after applying the scalar Spin(8) intertwiner to $P$. The second has energy $6\sqrt2R$. This proves the exact gap statement.

### Exact second-order coefficient and its limit

Let $Q=1-P$ in the fixed stabilizer type and the even $N_b+N$ parity subspace. Both $B_\perp$ and the quartic remainder preserve this parity. On the image $QB_\perp P$, the unperturbed denominator $H_0-4\sqrt2R$ is exactly $2\sqrt2R$. Hence

$$
\boxed{\ P B_\perp Q(H_0-4\sqrt2R)^{-1}Q B_\perp P
=\frac{24}{R^2}P\ }.
\tag{14}
$$

This is an exact statement about the unperturbed resolvent on the coupled image. It is not a global lower bound $H_0+B_\perp\geq4\sqrt2R-24/R^2$. Such a Feshbach inequality additionally requires a controlled lower bound on $Q(H_0+B_\perp)Q$, or a convergent comparison replacing its interacting denominator. Equation (14) identifies a substantially smaller and representation-specific coupling constant for that next step.
