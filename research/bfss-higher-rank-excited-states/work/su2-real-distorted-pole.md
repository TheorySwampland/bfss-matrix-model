# SU(2) real distorted pole

Date: 2026-10-14. Batch: 039. Status: new corollary and density derivation, awaiting independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Let $H=H_2\ge0$ be the original physical SU(2) Hamiltonian and let $H_\theta=H_2(i\theta)$ be the actual global balanced deformation. Use the common physical form and initial matrix-element identity from [global SU(2) balanced form](su2-global-balanced-form.md), together with the Fredholm theorem in [SU(2) distorted essential spectrum](su2-distorted-essential-spectrum.md).

After reducing the allowed parameter interval if necessary, fix $0<|\theta|<\theta_*$. Then, for every $E>0$,

$$
\boxed{
E\in\sigma_{\mathrm p}(H)
\quad\Longleftrightarrow\quad
E\text{ is a pole of }(H_\theta-z)^{-1}.
}
\tag{1}
$$

Each such deformed pole is simple as a resolvent pole, its eigenvalue is semisimple, and its algebraic multiplicity equals $\dim\ker(H-E)<\infty$. The original positive eigenvalues remain embedded in the physical continuum; “simple pole” does not mean multiplicity one.

For one fixed $\theta$, the poles are locally finite off $e^{-2i\theta}[0,\infty)$. Consequently,

$$
\boxed{
\sigma_{\mathrm p}(H)\cap[a,b]\text{ is finite for every }0<a<b<\infty,
}
\tag{2}
$$

and every eigenvalue in that finite set has finite multiplicity. This statement retains all angular modes and the full physical Clifford module.

The forward implication and local finiteness already follow from the initial resolvent identity without assuming totality of the complex-transformed test vectors. The reverse implication, the exact multiplicity statement, and semisimplicity require that additional input. The next section proves it for the actual smooth-cutoff deformation.

## Complex Gaussian totality

Fix one Gaussian width $a_0>0$ and let $\mathscr P_{a_0}$ be the span of ambient finite-Clifford-valued vectors

$$
\psi(X)=p(X)e^{-a_0|X|^2},
\qquad X\in\mathbb R^{27},
\tag{3}
$$

where $p$ is a polynomial. Its physical projection $\mathscr D=\Pi_{\mathrm{phys}}\mathscr P_{a_0}$ is dense in the physical Hilbert space.

For the direct global map $\Phi_s$, write

$$
A_s(X)=D\Phi_s(X),\qquad
j_s(X)=\det A_s(X),\qquad
m_s(X)=j_s(X)^{1/2},
\qquad
T_s\psi(X)=m_s(X)\psi(\Phi_s(X)).
\tag{4}
$$

The square root is the branch near one. Polynomial and Gaussian evaluation at the complex point $\Phi_s(X)$ uses the bilinear polynomial continuation. The global map satisfies $\Phi_s(0)=0$. Shrinking the complex parameter disk gives

$$
\|D\Phi_s-I\|_\infty<\varepsilon<\frac14,
\tag{5}
$$

uniformly in $X$. In particular $j_s,m_s,m_s^{-1}$ are bounded. The claim is

$$
\boxed{
\overline{\operatorname{span}T_s\mathscr D}
=\mathcal H_{\mathrm{phys}}
\quad\text{for every sufficiently small complex }s.
}
\tag{6}
$$

Both signs $s=\pm i\theta$ are included. The operator $T_s$ is only being used on its specified entire test space; boundedness or invertibility on all of $L^2$ is not assumed.

First prove the ambient scalar statement. Suppress the subscript $s$ and write $d=27$. If $h=x-y$ is real, (5) gives

$$
\Phi(x)-\Phi(y)=h+e(x,y),
\qquad |e(x,y)|\le\varepsilon|h|.
$$

Therefore

$$
\operatorname{Re}\bigl((\Phi(x)-\Phi(y))\cdot
(\Phi(x)-\Phi(y))\bigr)
\ge(1-2\varepsilon-\varepsilon^2)|x-y|^2
=:c|x-y|^2.
\tag{7}
$$

Suppose $f\in L^2(\mathbb R^d)$ is orthogonal to every $T_s\psi$ in (3), and set $g=\bar f/m\in L^2$. Since $m^2=j$, this is exactly the moment identity

$$
\int_{\mathbb R^d}
g(x)j(x)p(\Phi(x))e^{-a_0\Phi(x)\cdot\Phi(x)}\,dx=0
\quad\text{for every polynomial }p.
\tag{8}
$$

Introduce an auxiliary complex Gaussian width $b$ and vector $z\in\mathbb C^d$:

$$
F(b,z)=\int_{\mathbb R^d}
g(x)j(x)e^{-b\Phi(x)\cdot\Phi(x)+z\cdot\Phi(x)}\,dx.
\tag{9}
$$

Equation (7) with $y=0$, together with $\Phi(0)=0$ and (5), shows that (9) is holomorphic in $b$ on a connected open sector containing the entire positive real axis, and entire in $z$. On every compact parameter set, Cauchy–Schwarz and a strictly decaying Gaussian justify differentiation under the integral.

The polynomial moments (8) make all Taylor coefficients of $F(a_0,z)$ vanish, so $F(a_0,z)=0$ for every $z$. Moreover,

$$
\partial_b^k F(a_0,z)=(-\Delta_z)^kF(a_0,z)=0.
\tag{10}
$$

The identity theorem in $b$ gives $F(b,z)=0$ for every positive $b$ and every $z$. Thus varying the auxiliary width uses only the original fixed-width test family.

For real $b>0$ define

$$
K_bg(y)=\left(\frac b\pi\right)^{d/2}
\int_{\mathbb R^d}
j(x)e^{-b(\Phi(x)-\Phi(y))\cdot(\Phi(x)-\Phi(y))}
g(x)\,dx.
\tag{11}
$$

This equals $(b/\pi)^{d/2}e^{-b\Phi(y)\cdot\Phi(y)}F(b,2b\Phi(y))$, hence vanishes for all $b>0$.

On the other hand, these kernels form an approximate identity on $L^2$:

$$
K_b\longrightarrow I
\quad\text{strongly as }b\to+\infty.
\tag{12}
$$

Indeed, (7) gives

$$
|K_b(y,x)|\le Cb^{d/2}e^{-cb|x-y|^2}.
\tag{13}
$$

Both Schur integrals are uniformly bounded. For $g\in C_c^\infty$, put $x=y+u/\sqrt b$ in (11). Dominated convergence gives the local limiting mass

$$
\begin{aligned}
j(y)\pi^{-d/2}
\int_{\mathbb R^d}
e^{-u^TA(y)^TA(y)u}\,du
&=\frac{j(y)}{\det A(y)}\\
&=1.
\end{aligned}
\tag{14}
$$

The transpose in (14) is ordinary transpose. The complex Gaussian identity uses the branch continued from $A=I$; (5) keeps its real quadratic part positive. Convergence is dominated on bounded $y$ sets. Outside a fixed neighborhood of $\operatorname{supp}g$, the bound (13) supplies an integrable Gaussian majorant uniformly for $b\ge1$. Thus convergence holds in $L^2$ on $C_c^\infty$. Uniform Schur bounds extend it to all of $L^2$, proving (12).

Since $K_bg=0$, (12) implies $g=0$, hence $f=0$. This proves ambient scalar totality and, componentwise, totality for the finite Clifford module.

Finally, compact gauge averaging commutes with the test-vector map:

$$
T_s\Pi_{\mathrm{phys}}\psi
=\Pi_{\mathrm{phys}}T_s\psi.
\tag{15}
$$

This follows directly from gauge equivariance of $\Phi_s$ and invariance of $j_s$, also at complex $s$. Gauge averaging preserves polynomial times the fixed Gaussian because the coordinate action is orthogonal and the Clifford action is finite dimensional. Projecting the dense ambient distorted span proves (6).

The proof uses the explicit near-identity direct map. It requires no analytic spatial inverse and no assertion that a small deformation automatically preserves density.

## Meromorphic identity

The Fredholm theorem and the existence of a sufficiently negative resolvent point give a finite-rank meromorphic resolvent

$$
R_\theta(z)=(H_\theta-z)^{-1},
\qquad
z\in\Omega_\theta
:=\mathbb C\setminus e^{-2i\theta}[0,\infty).
\tag{16}
$$

For $\psi,\phi\in\mathscr D$, the initial identity is

$$
\langle T_{-i\theta}\psi,
R_\theta(z)T_{i\theta}\phi\rangle
=\langle\psi,(H-z)^{-1}\phi\rangle.
\tag{17}
$$

It holds near a sufficiently negative real $z$ and hence extends as a meromorphic identity on the component of the common slit domain containing that point. For $\theta>0$ this includes the upper half-plane; for $\theta<0$ it includes the lower half-plane. Meromorphic identity here does not assume that every possible deformed pole is visible to the test vectors.

Fix $E>0$, put $\sigma=\operatorname{sgn}\theta$, and approach it through

$$
z_\eta=E+i\sigma\eta,\qquad \eta\downarrow0.
$$

Self-adjointness gives

$$
\|(H-z_\eta)^{-1}\|\le\eta^{-1}.
\tag{18}
$$

The spectral theorem also gives the strong limit

$$
-\,(z_\eta-E)(H-z_\eta)^{-1}
\longrightarrow P_E,
\qquad P_E=\mathbf1_{\{E\}}(H).
\tag{19}
$$

The scalar multiplier in (19) has modulus at most one and tends to the indicator of the atom at $E$. No isolation of $E$ from the physical continuous spectrum is needed.

## Pole and multiplicity

If $E$ is a deformed pole, write its finite Laurent principal part as

$$
R_\theta(z)=
\sum_{k=1}^{m}\frac{B_{-k}}{(z-E)^k}
+R_{\mathrm{reg}}(z).
\tag{20}
$$

If it is regular, set every principal coefficient to zero. For every $\psi,\phi\in\mathscr D$, equations (17)–(18) force

$$
\langle T_{-i\theta}\psi,
B_{-k}T_{i\theta}\phi\rangle=0,
\qquad k\ge2.
\tag{21}
$$

Otherwise the largest nonzero scalar Laurent order would grow faster than $\eta^{-1}$ along $z_\eta$. The two totality statements (6) now imply $B_{-k}=0$ as operators for all $k\ge2$. Thus any positive real pole is simple and has no nilpotent Jordan part.

Let $\Pi_\theta(E)$ be its finite-rank Riesz projection, or zero at a regular point. With the convention $R_\theta(z)=(H_\theta-z)^{-1}$,

$$
B_{-1}=-\Pi_\theta(E).
$$

Taking (19) in (17) yields the exact residue pairing

$$
\boxed{
\langle T_{-i\theta}\psi,
\Pi_\theta(E)T_{i\theta}\phi\rangle
=\langle\psi,P_E\phi\rangle,
\qquad \psi,\phi\in\mathscr D.
}
\tag{22}
$$

If $P_E\ne0$, density of the original $\mathscr D$ supplies a vector $\phi$ with $\langle\phi,P_E\phi\rangle>0$. Equation (22) forces $\Pi_\theta(E)\ne0$. This proves the forward implication in (1).

Conversely, if $\Pi_\theta(E)\ne0$, totality of $T_{i\theta}\mathscr D$ provides an input on which it is nonzero, and totality of $T_{-i\theta}\mathscr D$ detects that output. Equation (22) then forces $P_E\ne0$. This proves the reverse implication.

The rank of the sesquilinear form on the right of (22) is $\dim\operatorname{Ran}P_E$, including the possibility of infinite rank before this argument. The rank on the left is exactly $\operatorname{rank}\Pi_\theta(E)$ because both transformed test families are total. Consequently,

$$
\boxed{
\dim\ker(H-E)
=\operatorname{rank}\Pi_\theta(E)
=\dim\ker(H_\theta-E)<\infty.
}
\tag{23}
$$

The last equality uses the absence of a Jordan part already established from (21). This is a statement about ranks of actual operators. It does not apply $T_{i\theta}$ to a physical eigenfunction whose entire extension or membership in the test space has not been proved.

## Consequence and logical dependency

For any fixed small nonzero $\theta$, a compact interval $[a,b]\subset(0,\infty)$ lies strictly inside $\Omega_\theta$. Meromorphic Fredholm poles cannot accumulate there. Equation (1) proves (2), and (23) gives finite total eigenvalue multiplicity on that interval. Any accumulation of positive physical eigenvalue values can therefore occur only at zero or at infinity.

The role of complex totality can be separated precisely. Before using (6), the scalar bound (18) already removes every higher Laurent coefficient in each tested pairing, and the limit (19) gives the paired residue identity (22). A nonzero physical atom therefore forces a deformed pole using only density of the original physical test space. The finite rank of that residue also bounds the physical eigenspace dimension, and local finiteness follows. These conclusions would survive an unresolved transformed-totality question.

What would remain unproved without (6) is that a nonzero deformed residue cannot be invisible to all tested pairings, and that an invisible higher Laurent coefficient cannot occur. The explicit complex Gaussian argument closes both gaps here. It yields the converse, exact multiplicity, and semisimplicity.

The result does not establish absence of positive physical eigenvalues: that problem is now equivalent to absence of positive real poles of this actual deformed resolvent. Zero remains a threshold on the rotated ray and is outside the argument. Nonreal deformed poles are not identified with physical eigenvalues by these real-axis limits.
