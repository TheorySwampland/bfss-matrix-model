# Penalty minimizer curvature obstruction

The displacement-penalty minimizer has an exact spectral optimality condition, but small normalized penalty does not imply bounded normalized curvature within the same operator width. There is a traceless Hermitian BFSS family for which

\[
\frac{\mathcal P_{\tau,L}(B)}n\longrightarrow0,
\qquad
\inf_{\max_I\|Y_I\|_{\rm op}\le L}
\frac{\|[B+Y,B+Y]_R\|^2}{n}
\longrightarrow\infty.
\tag{1}
\]

Its minimizing gradient has full color rank. For that family, an arbitrarily small fixed enlargement from \(L\) to \(L+\epsilon\) eventually reaches an exactly commuting tuple. A separate family supported on one \(2\times2\) block shows that, when \(n\) varies, small \(\mathcal P/n\) cannot imply bounded normalized curvature even after any prescribed fixed width enlargement. That stronger obstruction has rank two.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. This is a new variational deduction and explicit example. The penalty being studied is the one in [displaced affine Mehler penalty](displaced-affine-mehler-penalty.md); no old proof is being independently reviewed.

## Convex problem

Work in the real Hilbert space

\[
\mathcal V=\operatorname{Herm}_0(n)^9,
\qquad
\langle X,Y\rangle=\sum_I\operatorname{Tr}(X_IY_I).
\tag{2}
\]

Fix \(B\in\mathcal V\), \(L>0\), and \(\tau>0\). Define

\[
\begin{aligned}
(\mathcal L_BY)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R,\qquad I<J,\\
T_B&=(\mathcal L_B^\dagger\mathcal L_B)^{1/2},\\
A_B&=T_B\tanh(\tau T_B/2),\\
\mathcal K_L&=\{Y\in\mathcal V:\max_I\|Y_I\|_{\rm op}\le L\},\\
\mathcal P_{\tau,L}(B)
&=\min_{Y\in\mathcal K_L}
\langle B/2+Y,A_B(B/2+Y)\rangle.
\end{aligned}
\tag{3}
\]

Here \([X,Y]_R=-i[X,Y]\), and the two-form norm sums over \(I<J\). The minimum exists because \(\mathcal K_L\) is compact. The objective is a nonnegative convex quadratic function.

For a candidate \(Y_*\), put

\[
Z_*=B/2+Y_*,
\qquad G=A_BZ_*.
\tag{4}
\]

The necessary and sufficient first-order condition is

\[
\boxed{
\langle G,Y-Y_*\rangle\ge0
\quad\text{for every }Y\in\mathcal K_L.
}
\tag{5}
\]

Necessity follows by taking the one-sided derivative along the line segment from \(Y_*\) to \(Y\). For sufficiency, the exact expansion is

\[
\begin{aligned}
\langle B/2+Y,A_B(B/2+Y)\rangle
&=\langle Z_*,A_BZ_*\rangle
+2\langle G,Y-Y_*\rangle\\
&\quad+\langle Y-Y_*,A_B(Y-Y_*)\rangle,
\end{aligned}
\tag{6}
\]

Both remaining terms are nonnegative under (5).

## Scalar median and tracefree operator ball

For any Hermitian matrix \(G\), define

\[
\nu(G)=\min_{\lambda\in\mathbb R}\|G-\lambda I_n\|_1.
\tag{7}
\]

The minimizers \(\lambda\) are precisely the medians of the eigenvalues: the numbers strictly above and strictly below \(\lambda\) are each at most \(n/2\). We claim

\[
\boxed{
\min_{\substack{Y=Y^\dagger,\ \operatorname{Tr}Y=0\\
\|Y\|_{\rm op}\le L}}
\operatorname{Tr}(GY)
=-L\nu(G).
}
\tag{8}
\]

For every real \(\lambda\), tracefreeness and trace duality give

\[
\operatorname{Tr}(GY)
=\operatorname{Tr}((G-\lambda I)Y)
\ge-L\|G-\lambda I\|_1.
\tag{9}
\]

Choose a median \(\lambda\), and let \(n_+,n_-,n_0\) be the multiplicities of positive, negative, and zero eigenvalues of \(G-\lambda I\). Set \(Y=-L\) on the positive spectral subspace and \(Y=+L\) on the negative spectral subspace. On the zero subspace choose a Hermitian contraction of norm at most \(L\) with trace \(L(n_+-n_-)\). Such a choice exists because the median condition implies

\[
|n_+-n_-|\le n_0.
\tag{10}
\]

When \(n_0=0\), the median condition instead gives \(n_+=n_-\), so no extra block is required. This \(Y\) is tracefree and attains (9), proving (8).

The equality condition in (9) also gives the complete minimizer description. Relative to a median \(\lambda\),

\[
\boxed{
Y=-L\ \text{on }\operatorname{ran}(G-\lambda I)_+,
\qquad
Y=+L\ \text{on }\operatorname{ran}(G-\lambda I)_-,
}
\tag{11}
\]

with an arbitrary norm-\(L\) contraction on \(\ker(G-\lambda I)\) that balances the trace. There are no off-diagonal blocks connecting the positive or negative spectral subspaces to their complement. To see this, equality forces the nonnegative matrices \(LI+Y\) and \(LI-Y\) to have zero expectation on the corresponding spectral subspaces; a vector with zero quadratic form for a positive semidefinite matrix lies in its kernel.

Applying (8) separately to every coordinate in (5) proves the exact condition

\[
\boxed{
Y_*\text{ minimizes (3)}
\iff
\operatorname{Tr}(G_IY_{*,I})=-L\nu(G_I)
\quad\text{for every }I.
}
\tag{12}
\]

In particular, \([Y_{*,I},G_I]=0\). The centered gradient \(G_I-\lambda_I I\) is supported on the eigenspaces where \(Y_{*,I}\) reaches \(\pm L\). These eigenspaces can occupy the entire color space; (12) gives no small-rank conclusion.

## Pauli family

Let \(n=2m\) be even, and use the Pauli matrices with

\[
\sigma_x^2=\sigma_y^2=\sigma_z^2=I_2,
\qquad
[\sigma_z,\sigma_x]_R=2\sigma_y.
\tag{13}
\]

Write \(\Sigma_\alpha=\sigma_\alpha\otimes I_m\). Thus

\[
\operatorname{Tr}\Sigma_\alpha=0,
\qquad
\|\Sigma_\alpha\|_{\rm op}=1,
\qquad
\operatorname{Tr}\Sigma_\alpha^2=n.
\tag{14}
\]

Fix \(a>L\), \(c>0\), and define

\[
b=\frac{La+c\sqrt a}{a-L}
=L+\frac{L^2+c\sqrt a}{a-L},
\qquad
s=ab-L(a+b)=c\sqrt a.
\tag{15}
\]

Take the nine-tuple

\[
B_1=a\Sigma_z,\qquad B_2=b\Sigma_x,\qquad B_I=0\quad(I\ge3).
\tag{16}
\]

It is traceless and Hermitian. There is no upper bound on its operator radius.

Consider the real two-dimensional input subspace

\[
\mathcal S=\{Z:Z_1=x\Sigma_z,\ Z_2=y\Sigma_x,\ Z_I=0\ (I\ge3)\}.
\tag{17}
\]

Its Hilbert–Schmidt metric is \(n(dx^2+dy^2)\). On this subspace,

\[
(\mathcal L_BZ)_{12}
=2(bx+ay)\Sigma_y,
\tag{18}
\]

and every other two-form component is zero. Conversely, the adjoint of the output vector with sole component \(R_{12}=\Sigma_y\) belongs to \(\mathcal S\). Indeed, pairing \(R_{12}\) with the general formula for \(\mathcal L_BZ\) only extracts the \(\Sigma_z\) coefficient of \(Z_1\) and the \(\Sigma_x\) coefficient of \(Z_2\). Thus \(\mathcal S\) reduces \(\mathcal L_B^\dagger\mathcal L_B\), and hence also \(A_B\).

Put

\[
\rho=\sqrt{a^2+b^2},
\qquad
u=\frac{(b,a)}{\rho},
\qquad
\alpha=2\rho\tanh(\tau\rho).
\tag{19}
\]

The nonzero singular value of (18) is \(2\rho\). Therefore the restriction of \(A_B\) to \(\mathcal S\) is

\[
A_B|_{\mathcal S}=\alpha uu^\mathsf T.
\tag{20}
\]

All other input directions contribute an orthogonal nonnegative quadratic form.

## Global minimizer and value

For any admissible full nine-tuple \(Y\), its projection onto \(\mathcal S\) has coefficients

\[
y_1=\frac1n\operatorname{Tr}(\Sigma_zY_1),
\qquad
y_2=\frac1n\operatorname{Tr}(\Sigma_xY_2).
\tag{21}
\]

Trace duality gives \(|y_1|,|y_2|\le L\). Since \(a,b>0\), the scalar projection in the positive \(u\) direction obeys

\[
u^\mathsf T\bigl((a/2,b/2)+(y_1,y_2)\bigr)
=\frac{ab+by_1+ay_2}{\rho}
\ge\frac{s}{\rho}>0.
\tag{22}
\]

Using the orthogonal nonnegative complement from (20), every admissible \(Y\) therefore satisfies

\[
\langle B/2+Y,A_B(B/2+Y)\rangle
\ge n\alpha\frac{s^2}{\rho^2}.
\tag{23}
\]

Equality is attained by the full admissible tuple

\[
Y_{*,1}=-L\Sigma_z,\qquad
Y_{*,2}=-L\Sigma_x,\qquad
Y_{*,I}=0\quad(I\ge3).
\tag{24}
\]

This proves global optimality against all nine tuple coordinates and all matrix directions, not just against variations inside \(\mathcal S\). The exact value is

\[
\boxed{
\frac{\mathcal P_{\tau,L}(B)}n
=\frac{\alpha s^2}{\rho^2}
=2c^2\frac a\rho\tanh(\tau\rho)
\le2c^2.
}
\tag{25}
\]

Moreover, equality in (22) forces \(y_1=y_2=-L\). Saturation of the trace-duality inequality with the involutions \(\Sigma_z,\Sigma_x\) forces the first two coordinates of every minimizer to equal those in (24). Extra minimizing coordinates may lie in the common commutant, but cannot change this conclusion.

At the chosen minimizer, the gradient is

\[
\begin{aligned}
G_1&=\frac{\alpha bs}{\rho^2}\Sigma_z,\\
G_2&=\frac{\alpha as}{\rho^2}\Sigma_x,\\
G_I&=0\quad(I\ge3).
\end{aligned}
\tag{26}
\]

Both displayed matrices have full rank \(n\). Every median shift of either nonzero gradient has rank at least \(n/2\). The optimality condition (12) is satisfied with median \(0\), but does not force low-rank support.

## Curvature obstruction at fixed width

For the minimizing correction (24),

\[
[B_1+Y_{*,1},B_2+Y_{*,2}]_R
=2(a-L)(b-L)\Sigma_y
=2(L^2+c\sqrt a)\Sigma_y.
\tag{27}
\]

Consequently

\[
\boxed{
\frac{\|[B+Y_*,B+Y_*]_R\|^2}{n}
=4(L^2+c\sqrt a)^2.
}
\tag{28}
\]

A lower bound holds throughout the entire width-\(L\) correction set. For an arbitrary admissible \(Y\), the coefficient of \(\Sigma_y\) in the affine part of the \(12\) curvature is at least \(2s\), by (22). The remaining quadratic term satisfies

\[
\left|
\frac1n\operatorname{Tr}\bigl(\Sigma_y[Y_1,Y_2]_R\bigr)
\right|
\le\|[Y_1,Y_2]_R\|_{\rm op}
\le2L^2.
\tag{29}
\]

Projection onto the normalized Hilbert–Schmidt direction \(\Sigma_y/\sqrt n\) therefore gives

\[
\boxed{
\inf_{Y\in\mathcal K_L}
\frac{\|[B+Y,B+Y]_R\|^2}{n}
\ge4(c\sqrt a-L^2)_+^2.
}
\tag{30}
\]

The other curvature components are nonnegative contributions to the squared norm and cannot weaken this estimate.

For any fixed \(c>0\), (25) stays below the arbitrarily small prescribed level \(2c^2\), while (30) diverges as \(a\to\infty\). For the stronger vanishing-penalty example, take

\[
c=c(a)=a^{-1/4}.
\tag{31}
\]

Then

\[
\frac{\mathcal P_{\tau,L}(B)}n\le2a^{-1/2}\longrightarrow0,
\qquad
\inf_{Y\in\mathcal K_L}
\frac{\|[B+Y,B+Y]_R\|^2}{n}
\ge4(a^{1/4}-L^2)_+^2\longrightarrow\infty.
\tag{32}
\]

At the same time \(\|G_2\|_{\rm op}\sim2a^{1/4}\) by (26). Thus even a vanishing objective does not bound the gradient magnitude or reduce its color rank.

## Additional width for the full-color family

For fixed \(c\), or for (31), equation (15) gives \(b-L\to0\). Given any fixed \(\epsilon>0\), eventually \(b<L+\epsilon\). The correction

\[
\widetilde Y_1=0,\qquad
\widetilde Y_2=-b\Sigma_x,\qquad
\widetilde Y_I=0\quad(I\ge3)
\tag{33}
\]

then has operator width at most \(L+\epsilon\), and \(B+\widetilde Y\) is exactly commuting.

This full-color family therefore obstructs control within the same closed operator-width constraint, but is cured by a fixed positive amount of additional width.

## Dimension-varying rank-two obstruction

Fix any proposed enlarged correction width \(L'\ge L>0\), choose a fixed \(b>L'\), and fix

\[
\frac12<\gamma<1.
\tag{34}
\]

Now let \(n\to\infty\), put \(a=n^\gamma\), and embed one Pauli block:

\[
\widehat\Sigma_\alpha=
\begin{pmatrix}\sigma_\alpha&0\\0&0_{n-2}\end{pmatrix},
\qquad
B_1=a\widehat\Sigma_z,\quad
B_2=b\widehat\Sigma_x,\quad
B_I=0\ (I\ge3).
\tag{35}
\]

These matrices are traceless and Hermitian for every \(n\ge2\). Their Pauli directions now have squared Hilbert–Schmidt norm \(2\), not \(n\). The two-dimensional subspace analogous to (17) still reduces \(A_B\): its image under \(\mathcal L_B\) is the sole output direction \(\widehat\Sigma_y\), and the adjoint of that output remains in the same input subspace. This conclusion includes the off-diagonal directions coupling the active block to its complement.

For every admissible \(Y\), the coefficients

\[
y_1=\frac12\operatorname{Tr}(\widehat\Sigma_zY_1),
\qquad
y_2=\frac12\operatorname{Tr}(\widehat\Sigma_xY_2)
\tag{36}
\]

still satisfy \(|y_1|,|y_2|\le L\), since
\(\|\widehat\Sigma_\alpha\|_1=2\). The same argument as (22)–(25), with the metric factor \(2\), gives, for all sufficiently large \(n\),

\[
\boxed{
\mathcal P_{\tau,L}(B)
=
\frac{4\tanh(\tau\rho)}{\rho}
\left[ab-L(a+b)\right]^2,
\qquad
\rho=\sqrt{a^2+b^2}.
}
\tag{37}
\]

The admissible minimizer is
\(Y_{*,1}=-L\widehat\Sigma_z\),
\(Y_{*,2}=-L\widehat\Sigma_x\), with all other coordinates zero. Its nonzero gradients are supported on the same two-dimensional color block. Median \(0\) satisfies the exact condition (12).

Because \(b\) is fixed and \(a=n^\gamma\),

\[
\boxed{
\frac{\mathcal P_{\tau,L}(B)}n
\sim4(b-L)^2n^{\gamma-1}
\longrightarrow0.
}
\tag{38}
\]

On the other hand, allow an arbitrary traceless Hermitian correction \(Y\) of the enlarged width \(L'\), including entries between the active block and its complement. Projection of the affine \(12\) curvature onto \(\widehat\Sigma_y\) gives coefficient at least \(2[ab-L'(a+b)]\). The quadratic correction has coefficient bounded by

\[
\left|
\frac12\operatorname{Tr}
\bigl(\widehat\Sigma_y[Y_1,Y_2]_R\bigr)
\right|
\le2(L')^2.
\tag{39}
\]

Projecting in Hilbert–Schmidt norm, with
\(\|\widehat\Sigma_y\|_{\rm HS}^2=2\), proves

\[
\boxed{
\inf_{\max_I\|Y_I\|_{\rm op}\le L'}
\frac{\|[B+Y,B+Y]_R\|^2}{n}
\ge
\frac8n
\left[ab-L'(a+b)-(L')^2\right]_+^2
\sim8(b-L')^2n^{2\gamma-1}
\longrightarrow\infty.
}
\tag{40}
\]

The restriction \(\gamma<1\) gives the vanishing normalized penalty, while \(\gamma>1/2\) gives the divergent normalized curvature. Both are essential to this dimension-varying comparison.

Thus no implication from small \(\mathcal P_{\tau,L}(B)/n\) alone to bounded normalized curvature can hold uniformly in \(n\), even after replacing \(L\) by any fixed \(L'\). The family may depend on the proposed \(L'\) through the choice \(b>L'\). This is not a fixed-dimension obstruction to every enlarged-width theorem.

The defect in (35) occupies only two color directions. Hence (40) leaves intact a route that removes or retains a controlled exceptional color subspace. It also does not rule out a statement with additional spectral information or a width that depends on the exceptional block.
