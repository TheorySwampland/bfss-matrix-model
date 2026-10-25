# Binary force supercharge Ward identity

Date: 2026-10-25. Batch: 100. The [entry](../ENTRY.md) was read fully. Varying the actual quadratic supercharge potential along the bosonic force gives a new Ward identity with an explicit cubic Clifford correction. A localized version proves weighted integrability of the complete force and actual cubic residual on every child ground state, using only the already established moments below order five. On a complete positive-energy multiplet the ordinary trace retains a specific charge matrix element; its vanishing does not follow from the supertrace identity.

The physical residual is the [completed fifth-order coefficient](binary-child-cubic-clifford.md), and the ground input is the accepted [zero-mode moment](zero-mode-moment.md). This note does not repeat the square completion, pointwise norm bound, or Hessian compression. It evaluates a different odd multiplier and its exact physical charge anticommutator. The constant scalar is supplied independently by the same batch's [complete source assembly](binary-constant-scalar-assembly.md), not by a Ward cancellation. These deductions await independent review.

## Actual odd variation

Use the physical SU(2) Hamiltonian, with the center Clifford module retained as a spectator:

$$
H=T+U+V,
\qquad F_A=\partial_AU,
\qquad W_A=\partial_AV,
\qquad
\mathcal M=\frac14(|F|^2+F\cdot W).
\tag{1}
$$

The common physical factor $m^{-5}$ is suppressed. Thus the known child residual is $\mathcal R_5=c_0-105/4+\mathcal M$.

Let $A=(i,a)$, $p_A=-i\partial_A$, $\Gamma^{ij}=[\Gamma_i,\Gamma_j]/2$ and $\mathfrak f(M)=i\eta^{\mathsf T}M\eta/2$. The [fixed supercharge convention](frozen-charge-square.md#source-and-convention), written consistently with $V=s\sqrt2\mathfrak f(D(B))$, is

$$
\begin{aligned}
Q_\alpha&=\sum_A c_{A,\alpha}p_A+\mathcal P_\alpha(B),
&c_{ia,\alpha}&=(\Gamma_i)_{\alpha\beta}\eta_\beta^a,\\
\mathcal P_\alpha(B)
&=-\frac{s\sqrt2}{2}\varepsilon_{abc}
B_i^bB_j^c(\Gamma^{ij})_{\alpha\beta}\eta_\beta^a,
&s&=\pm1.
\end{aligned}
\tag{2}
$$

The input convention is $s=-1$; the finite fast calculations use its globally equivalent $s=+1$ representative. Both kinetic and potential parts in (2) are kept. On physical fields $Q_\alpha^2=H$ and the sixteen charges commute with $H$.

For a real polynomial gauge-equivariant vector field $g(B)$, define the Hermitian odd multiplier

$$
Y_{g,\alpha}=\sum_Ag_A\partial_A\mathcal P_\alpha.
\tag{3}
$$

In particular $Y_{F,\alpha}$ is quartic in the child coordinates. It transforms as a spinor and preserves the physical gauge subspace. No fermion parity is discarded. The variation (3) is not declared to be a full supersymmetric deformation of the Hamiltonian.

## Ward multiplication operator

The spinor average removes every first-order differential term because $\operatorname{Tr}(\Gamma_i\Gamma^{jk})=0$. Differentiating the potential-square identity and the complete Yukawa cross term then gives

$$
\boxed{
\frac1{16}\sum_\alpha\{Q_\alpha,Y_{g,\alpha}\}
=g\cdot\nabla U+g\cdot\nabla V+\mathcal E_g,
\qquad
\mathcal E_g=-\frac i{16}
\sum_{\alpha,A,B}c_{A,\alpha}
(\partial_Ag_B)(\partial_B\mathcal P_\alpha).
}
\tag{4}
$$

These are differential-operator identities on the ambient Schwartz core, and therefore on its physical subspace. In detail, the derivative-free anticommutator of the two superpotential multipliers gives $g\cdot\nabla U$. The kinetic derivative acting on $Y_g$ gives two terms: the derivative of $\partial\mathcal P$ is $g\cdot\nabla V$, and the derivative of $g$ is the last term in (4). No color Gauss term, cubic multiplier, or scalar contraction has been discarded.

Set

$$
A_c=\sum_iB_iB_i^{\mathsf T},\qquad
\tau=\operatorname{Tr}A_c,\qquad
D(X)=\sum_iE(X_i)\otimes\Gamma_i,
\qquad E(x)y=x\times y,
$$

and introduce the full Spin(9)-invariant cubic matrix

$$
\mathcal T_3(B)
=\sum_{i<j<k}\det(B_i,B_j,B_k)
I_3\otimes\Gamma_i\Gamma_j\Gamma_k.
\tag{5}
$$

The new explicit correction for $g=F=\nabla U$ is

$$
\boxed{
\mathcal E_F
=s\sqrt2\,\mathfrak f\!\left[
\frac98D(\tau B)+\frac78D(A_cB)
+\frac32\mathcal T_3(B)
\right].
}
\tag{6}
$$

Here $(A_cB)_i=A_cB_i$. Every matrix acts in the child block; there is no child–center or center–center term. Unlike $F\cdot W$, this particular correction need not vanish at a commuting tuple.

For completeness, differentiate $F_i=2(\tau I-A_c)B_i$. Its Hessian is

$$
U_{ia,jb}=2\left[
\bigl(\tau\delta_{ab}-(A_c)_{ab}\bigr)\delta_{ij}
+2B_i^aB_j^b-\delta_{ab}(B_i\cdot B_j)-B_j^aB_i^b
\right].
\tag{7}
$$

After inserting (2) into (4), the raw matrix in $\mathcal E_F=s\sqrt2\mathfrak f(M)/8$ is the antisymmetric part of

$$
M^{\rm raw}_{ac}
=\sum_{i,j,k,b,d}U_{ia,jb}\varepsilon_{cbd}B_k^d
\Gamma_i\Gamma^{jk}.
$$

Use $\Gamma_i\Gamma^{jk}=\Gamma^{ijk}+\delta_{ij}\Gamma_k-\delta_{ik}\Gamma_j$. The single-gamma part before color antisymmetrization is $14\tau E(B_i)-10A_cE(B_i)+2E(A_cB_i)$. The identity

$$
A_cE(x)+E(x)A_c=E((\tau I-A_c)x)
$$

reduces its antisymmetric part to $E(9\tau B_i+7A_cB_i)$. The triple-gamma part is $12\mathcal T_3$, using

$$
x(y\times z)^{\mathsf T}
+y(z\times x)^{\mathsf T}
+z(x\times y)^{\mathsf T}
=\det(x,y,z)I_3.
$$

This proves (6) as a polynomial Clifford identity. A [new small exact calculation](binary-force-supercharge-ward.py) evaluates the raw Hessian contraction on three child tuples in the full $48\times48$ matrix space, with zero integer residual. Its [record](binary-force-supercharge-ward.json) calibrates this new contraction; no old physical coefficient calculation was run.

Combining (1), (4), and (6), the resulting Ward identity is

$$
\boxed{
4\mathcal M+\mathcal E_F
=\frac1{16}\sum_\alpha\{Q_\alpha,Y_{F,\alpha}\}.
}
\tag{8}
$$

The extra term $\mathcal E_F$ is essential. Equation (8) does not represent $\mathcal M$ alone as a supercharge anticommutator.

## Weighted ground force

Let $G$ be the complete finite child ground projection, with the zero projection allowed. The accepted ground estimate gives, for every $\psi\in\operatorname{Ran}G$,

$$
Q_\alpha\psi=0,
\qquad
\rho^r\psi\in L^2\quad(0\le r<5/2),
\qquad \rho=\langle B\rangle.
\tag{9}
$$

No fourth-degree multiplier is assumed to map $\psi$ into $L^2$. To apply (8), choose a smooth radial cutoff $\eta_R$, equal to one for $|B|\le R$, zero for $|B|\ge2R$, with $|\nabla\eta_R|\le C/R$. For $0\le s<1$, put $w_R=\eta_R^2\rho^{2s}$. Local elliptic regularity and compact support make $w_RY_{F,\alpha}\psi$ an admissible charge-domain test. Consequently

$$
0=\left\langle\psi,
w_R(|F|^2+F\cdot W+\mathcal E_F)\psi
\right\rangle
-\frac i{16}\sum_{\alpha,A}
\left\langle\psi,c_{A,\alpha}(\partial_Aw_R)
Y_{F,\alpha}\psi\right\rangle.
\tag{10}
$$

The spinor average of the displayed cutoff term is Hermitian. Indeed its potentially non-Hermitian anticommutator is exactly the vanished principal symbol from (4).

The pointwise bounds needed in (10) are

$$
\|Y_{F,\alpha}(B)\|\le C\rho|F(B)|,
\qquad
\|F\cdot W\|\le C|F|,
\qquad
\|\mathcal E_F(B)\|\le C\rho^3.
\tag{11}
$$

The first follows from the linear coefficients $\partial\mathcal P$; the last follows directly from (6). On the cutoff annulus $\rho/R$ is bounded. Thus the differentiated-weight term has absolute value at most

$$
C_s\int \eta_R\rho^{2s}|F|\,|\psi|^2.
$$

Young's inequality absorbs a fixed fraction of $\int\eta_R^2\rho^{2s}|F|^2|\psi|^2$. The same treatment applies to $F\cdot W$. Equation (10) therefore gives uniformly in $R$

$$
\int\eta_R^2\rho^{2s}|F|^2|\psi|^2
\le C_s\int\rho^{2s+3}|\psi|^2<\infty.
\tag{12}
$$

The last inequality uses exactly $2s+3<5$. Monotone cutoffs or Fatou's lemma now prove the full-output statement

$$
\boxed{
\rho^s\nabla U\,G:\operatorname{Ran}G\longrightarrow
L^2\otimes\mathbb R^{27}\ \text{bounded},
\qquad 0\le s<1.
}
\tag{13}
$$

Finite ground dimension makes the constants uniform over its unit sphere. Every center Clifford component remains. By the [actual Yukawa norm bound](binary-force-yukawa-bound.md), the same conclusion holds for $\rho^sV_F(\nabla U)G$. The sharp force inequality from that note also gives $\rho^sU^{3/4}G\in L^2$. These conclusions improve the placement of the actual cubic force coefficient on a ground input; they do not assert $\mathcal M G\in L^2$, since its scalar term contains $|F|^2$ rather than $F$.

## Ground compression

For $s=0$, the remaining cutoff term in (10) is bounded by $C\int_{R<|B|<2R}|F|\,|\psi|^2$. Equation (13), Cauchy–Schwarz and the $L^2$ tail of $\psi$ make it tend to zero. The other cubic terms are integrable by (9), and the positive force square is integrable by (13). Taking the limit in (10) and polarizing over the complete ground space gives

$$
\boxed{
G\mathcal M G=-\frac14G\mathcal E_FG,
\qquad
G\mathcal R_5G
=\left(c_0-\frac{105}{4}\right)G
-\frac14G\mathcal E_FG.
}
\tag{14}
$$

These are finite quadratic-form compressions. The cubic expectation on the right uses only the known spatial moment of order three. Neither $Y_FG\in L^2$ nor $\mathcal R_5G\in L^2$ has been assumed or concluded. In particular, the cutoff limit has not been justified by a nonexistent fourth moment in norm.

Equation (14) identifies a concrete remaining cubic ground matrix element; it does not make it zero or give it a sign. Spin(9) invariance alone does not annihilate the scalar operator in (6). The separate physical source assembly now gives $c_0=105/4$, so the actual ground form compression is $G\mathcal R_5G=-G\mathcal E_FG/4$. This substitution changes none of the domain or trace arguments.

## Positive multiplet trace

Let $P_\lambda$ be any finite complete physical eigenspace at $\lambda>0$ with Schwartz range, retaining every charge partner and both parities. Put

$$
q_\alpha=P_\lambda Q_\alpha P_\lambda,
\quad y_\alpha=P_\lambda Y_{F,\alpha}P_\lambda,
\quad M_\lambda=P_\lambda\mathcal M P_\lambda,
\quad E_\lambda=P_\lambda\mathcal E_FP_\lambda.
$$

Charge commutation with $H$ gives $q_\alpha^2=\lambda P_\lambda$ and ensures that compression of the charge anticommutator retains exactly

$$
\boxed{
4M_\lambda+E_\lambda
=\frac1{16}\sum_\alpha\{q_\alpha,y_\alpha\}.
}
\tag{15}
$$

No projection was inserted in a derivative or squared-force product before deriving (8). The intermediate full-space identities and the Schwartz-domain hypothesis justify this finite compression.

Ordinary cyclicity and graded cyclicity now give different statements:

$$
\boxed{\begin{aligned}
\operatorname{Tr}M_\lambda
&=\frac1{32}\sum_\alpha\operatorname{Tr}(q_\alpha y_\alpha)
-\frac14\operatorname{Tr}E_\lambda,\\
\operatorname{Str}M_\lambda
&=-\frac14\operatorname{Str}E_\lambda.
\end{aligned}}
\tag{16}
$$

Here $\operatorname{Str}X=\operatorname{Tr}((-1)^{\mathsf F}X)$. Since positive charge multiplets have equal even and odd dimensions, $\operatorname{Str}P_\lambda=0$; their supertrace is blind to the scalar $c_0$ in the first place.

The missing ordinary-trace datum is precisely the charge-parallel component of the actual quartic odd multipliers $y_\alpha$. Abstract physical charge algebra, parity and Spin(9) covariance permit $y_\alpha=tq_\alpha$ with either real sign of $t$. Such a component contributes $t\lambda P_\lambda/2$ to $M_\lambda+E_\lambda/4$. This observation does not substitute a different multiplier for the actual $Y_F$; it shows why those algebraic constraints do not set its ordinary-trace contribution to zero. A further physical identity or an actual matrix-element estimate is required.

Thus the new Ward identity supplies a weighted ground force theorem and an exact ground form compression. For positive multiplets it isolates the remaining charge matrix element instead of assigning a false supersymmetric cancellation. It fixes neither the complete fifth-order spectral sign nor the higher-rank positive point spectrum.
