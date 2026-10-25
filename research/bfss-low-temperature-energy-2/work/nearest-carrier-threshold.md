# Nearest carrier threshold

Unique globally nearest two-matrix tuples can require carrier spectral oscillation arbitrarily close to \(\sqrt2\). Consequently global nearestness cannot imply any universal bound \(\operatorname{osc}(A)\le c<\sqrt2\), even after optimizing every free diagonal entry of the carrier.

The explicit family below does not violate a compression inequality: its first matrix is already diagonal, so its joint-spectral compressions are in fact contractive. The result concerns the scope of an argument based only on the oscillation margin in [nearest Hodge compression](nearest-hodge-compression.md).

The [entry](../ENTRY.md) was read in full. The [rank-three certificate counterexample](nearest-certificate-not-necessary.md) separately excludes necessity of the stronger sufficient threshold one. The present family approaches the Hodge threshold in increasing rank, with exact global nearestness and no numerical optimization.

## Spin family

Let \(j\) be a positive integer or half-integer and \(N=2j+1\). In the basis \(|m\rangle\), \(-j\le m\le j\), define

\[
\begin{aligned}
J_z|m\rangle&=m|m\rangle,\\
J_+|m\rangle&=\sqrt{(j-m)(j+m+1)}\,|m+1\rangle,\\
J_-&=J_+^*,\qquad
J_x=\frac{J_++J_-}{2},\qquad
J_y=\frac{J_+-J_-}{2i}.
\end{aligned}
\tag{1}
\]

Thus \(J_x\) has nonnegative nearest-neighbor entries, \(J_y\) is purely imaginary, and \([J_z,J_y]=-iJ_x\). Set

\[
X_1=J_z,\qquad X_2=tJ_x,\qquad
C_1=J_z,\qquad C_2=0,\qquad t>0.
\tag{2}
\]

All matrices are traceless. The other seven BFSS coordinates may be zero.

## Statewise variance estimate

For every normalized complex vector \(\psi\),

\[
\boxed{
|\langle\psi,J_x\psi\rangle|^2
\le2j(j+1)\operatorname{Var}_\psi(J_z).
}
\tag{3}
\]

To prove this, let \(\phi_m=|\psi_m|\). Nonnegativity of the entries of \(J_x\) gives

\[
|\langle\psi,J_x\psi\rangle|
\le\langle\phi,J_x\phi\rangle,
\qquad
\operatorname{Var}_\phi(J_z)=\operatorname{Var}_\psi(J_z).
\tag{4}
\]

The vector \(\phi\) is real and nonnegative. Since \(J_y\) is purely imaginary and Hermitian, \(\langle\phi,J_y\phi\rangle=0\). Its square has diagonal

\[
(J_y^2)_{mm}=\frac{j(j+1)-m^2}{2},
\]

and its only nonzero off-diagonal entries connect \(m\) and \(m+2\); those entries are nonpositive. Therefore

\[
\boxed{
\langle\phi,J_y^2\phi\rangle
\le\frac{j(j+1)}2.
}
\tag{5}
\]

Finally, the commutator identity and Cauchy–Schwarz yield

\[
\begin{aligned}
|\langle\phi,J_x\phi\rangle|
&=|\langle\phi,i[J_z,J_y]\phi\rangle|\\
&\le2\|(J_z-\langle J_z\rangle_\phi)\phi\|
\|J_y\phi\|.
\end{aligned}
\]

Squaring and using (4)–(5) proves (3). This argument includes all complex phases in the original vector; restricting the global optimization to real bases is unnecessary.

## Unique global nearest tuple

Let \(u_1,\ldots,u_N\) be any complex orthonormal basis. Define

\[
z_a=\langle u_a,J_zu_a\rangle,\qquad
x_a=\langle u_a,J_xu_a\rangle,\qquad
v_a=\langle u_a,J_z^2u_a\rangle-z_a^2.
\]

Summing (3) gives

\[
\begin{aligned}
\sum_a(z_a^2+t^2x_a^2)
&\le
\sum_a z_a^2+2t^2j(j+1)\sum_a v_a\\
&=\operatorname{Tr}J_z^2
-[1-2t^2j(j+1)]\sum_a v_a.
\end{aligned}
\tag{6}
\]

The \(J_z\) eigenbasis attains \(\operatorname{Tr}J_z^2\), since \(J_x\) has zero diagonal there. For a fixed orthonormal basis, the best commuting approximation is precisely the diagonal tuple of the expectations of \(X_1,X_2\). Thus (6) proves

\[
\boxed{
t^2\le\frac1{2j(j+1)}
\quad\Longrightarrow\quad
(J_z,0)\text{ is globally nearest to }(J_z,tJ_x).
}
\tag{7}
\]

When the inequality is strict, equality in (6) requires every \(v_a=0\). Every basis vector must then be an eigenvector of \(J_z\). Its spectrum is simple, so all maximizing bases give the same commuting tuple. Hence

\[
\boxed{
t^2<\frac1{2j(j+1)}
\quad\Longrightarrow\quad
(J_z,0)\text{ is the unique global nearest tuple}.
}
\tag{8}
\]

This is a sufficient global range. No claim is made that its endpoint is the exact transition for each finite \(j\).

## Every carrier completion

Put \(D=J_z\), \(Z=X_1+iX_2\). Then

\[
Z=D+[D,A_0],\qquad A_0=-tJ_y,
\tag{9}
\]

because \([J_z,-tJ_y]=itJ_x\). Since \(D\) has simple spectrum, every Hermitian solution of \(Z=D+[D,A]\) is

\[
A=A_0+H,\qquad H\text{ real diagonal}.
\tag{10}
\]

The spectral oscillation is a convex function of a Hermitian matrix:
\(\operatorname{osc}(A)=\lambda_{\max}(A)+\lambda_{\max}(-A)\).
Because \(A_0\) is purely imaginary,

\[
-\overline{A_0+H}=A_0-H.
\]

Complex conjugation preserves the eigenvalues of a Hermitian matrix, and multiplication by minus one preserves their oscillation. Hence

\[
\operatorname{osc}(A_0+H)=\operatorname{osc}(A_0-H).
\]

Convexity gives

\[
\operatorname{osc}(A_0)
\le\frac{\operatorname{osc}(A_0+H)
+\operatorname{osc}(A_0-H)}2
=\operatorname{osc}(A_0+H).
\tag{11}
\]

The spin matrix \(J_y\) has eigenvalues \(-j,-j+1,\ldots,j\), by unitary rotation of \(J_z\). Therefore

\[
\boxed{
\inf_{\substack{A=A^*\\Z=D+[D,A]}}
\operatorname{osc}(A)=2jt.
}
\tag{12}
\]

The infimum is attained at \(H=0\). Changing phases or the ordering of the common eigenbasis of the unique nearest tuple does not change this minimum.

## Approach to the Hodge threshold

Choose the strictly admissible parameters

\[
t_j=\frac1{\sqrt{2j(j+1)+1}}.
\tag{13}
\]

Equation (8) gives unique global nearestness at every rank, while (12) gives

\[
\boxed{
\eta_j:=\inf_A\operatorname{osc}(A)
=\frac{2j}{\sqrt{2j(j+1)+1}}
\longrightarrow\sqrt2
\quad(j\to\infty).
}
\tag{14}
\]

Thus no constant \(c<\sqrt2\) bounds the minimum carrier oscillation of every globally nearest two-matrix pair. For every such \(c\), some finite member of (13) violates it.

This also clarifies a limitation of a statewise variance condition. Equations (3) and (12) imply, when \(j>1\), that all states obey

\[
|\langle X_2\rangle|^2
\le2j(j+1)t^2\operatorname{Var}(D),
\qquad
\inf_A\operatorname{osc}(A)^2
=4j^2t^2>2j(j+1)t^2.
\tag{15}
\]

Consequently such a variance bound does not imply a carrier completion with oscillation bounded by the square root of the same coefficient. Additional information or a larger constant is necessary for that proposed converse.

## Compression scope

For this particular family, any joint-spectral pinching \(\mathcal E\) of \(C\) commutes with \(J_z\). Hence

\[
[\mathcal E X_1,\mathcal E X_2]
=[J_z,\mathcal E(tJ_x)]
=\mathcal E[J_z,tJ_x].
\tag{16}
\]

Hilbert–Schmidt contraction of \(\mathcal E\) shows that the compressed commutator energy is no larger than the full energy. The family therefore does not refute uniform curvature compression. Its residual has only one nonzero spatial component, so its quadratic residual curvature vanishes.

What (14) excludes is a universal positive oscillation margin in the general Hodge estimate. It neither proves nor disproves that every globally nearest two-matrix pair has a completion with oscillation at most \(\sqrt2\). It also gives no example at or beyond that threshold and no unbounded sequence of minimum carrier oscillations.

## Necessary basis variance

There is a separate necessary condition that uses the complete global basis optimization. Let \(N\ge2\), let \(D\) be diagonal Hermitian with simple spectrum, and let \(Y=Y^*\) have zero diagonal in that basis. Suppose that \((D,0)\) is globally nearest to the pair \((D,Y)\). Then every unit vector \(u\) satisfies

\[
\boxed{
|\langle u,Yu\rangle|^2
\le\kappa_N\operatorname{Var}_u(D),
\qquad \kappa_N=\frac{2(N-1)}N.
}
\tag{17}
\]

To prove this, put \(P=I-|u\rangle\langle u|\), and complete \(u\) by an orthonormal eigenbasis \(v_1,\ldots,v_{N-1}\) of the compression \(PDP\) on \(u^\perp\). If \(d=\langle u,Du\rangle\), direct expansion gives

\[
\begin{aligned}
d^2+\sum_{a=1}^{N-1}\langle v_a,Dv_a\rangle^2
&=d^2+\operatorname{Tr}(PDP)^2\\
&=\operatorname{Tr}D^2-2\langle u,D^2u\rangle+2d^2\\
&=\operatorname{Tr}D^2-2\operatorname{Var}_u(D).
\end{aligned}
\tag{18}
\]

Write \(y=\langle u,Yu\rangle\) and \(y_a=\langle v_a,Yv_a\rangle\). Since \(\operatorname{Tr}Y=0\), one has \(\sum_a y_a=-y\). Cauchy–Schwarz therefore gives

\[
y^2+\sum_a y_a^2\ge\frac N{N-1}y^2.
\tag{19}
\]

Global nearestness says that the sum of the squared diagonal expectations of \(D,Y\) in this completed basis cannot exceed \(\operatorname{Tr}D^2\). Combining (18)–(19) proves (17). Simplicity of \(D\) is not needed for this variance argument, although it is useful when specifying all carrier completions.

The necessary condition has the equivalent positive-matrix formulation

\[
\boxed{
(D-aI)^2+b^2I-\frac{2b}{\sqrt{\kappa_N}}Y
\succeq0
\qquad\text{for every }a,b\in\mathbb R.
}
\tag{20}
\]

Indeed, its expectation in a unit vector \(u\) equals

\[
(\langle D\rangle_u-a)^2+
\left(b-\frac{\langle Y\rangle_u}{\sqrt{\kappa_N}}\right)^2+
\operatorname{Var}_u(D)-
\frac{\langle Y\rangle_u^2}{\kappa_N}.
\tag{21}
\]

Thus (17) implies (20). Conversely, choose \(a=\langle D\rangle_u\) and \(b=\langle Y\rangle_u/\sqrt{\kappa_N}\) in (20) to recover (17).

Equation (20) is a necessary scalar quadratic-pencil condition for the actual globally nearest pair. No converse to global nearestness is asserted. It also does not supply a diagonal carrier completion with oscillation at most \(\sqrt{\kappa_N}\): the statewise comparison in (15) already shows why identifying a variance coefficient with the same carrier-oscillation bound requires an additional argument.
