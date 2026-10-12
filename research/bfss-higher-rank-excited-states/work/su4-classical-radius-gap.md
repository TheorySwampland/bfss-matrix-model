# SU(4) classical radius gap

Date: 2026-10-12. Status: complete new classical derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note strengthens the completed [SU(4) weighted-frame bound](su4-weighted-frame-bound.md) to an inverse-radius bound at the original coordinate. It uses the affine confinement method of [the SU(3) radius-gap proof](classical-radius-gap.md#radius-preserving-conclusion) to avoid assuming that the [global paired replacement](global-paired-reduction.md) preserves radius.

## Result

For arbitrary traceless Hermitian SU(4) coordinates and momenta in nine spatial dimensions, write

$$
H_{\rm cl}(X,P)=\frac12\sum_I\operatorname{Tr}P_I^2
+\frac12\sum_{I<J}\|[X_I,X_J]\|_{\rm HS}^2,
\qquad
Q=|X|^2=\sum_I\operatorname{Tr}X_I^2.
$$

Let $\lambda_1\ge\lambda_2\ge\lambda_3\ge\lambda_4\ge0$ be the four skew singular values of $L_{IJ}=\operatorname{Tr}(X_IP_J-X_JP_I)$, and put

$$
F_4(\lambda_3,\lambda_4)
=3\left(\frac{\lambda_3\lambda_4}{2}\right)^{2/3}.
$$

For every $Q>0$, without a Gauss constraint,

$$
\boxed{
H_{\rm cl}(X,P)\ge F_4(\lambda_3,\lambda_4)
+\frac{(\lambda_1+\lambda_2)^2}{2Q}.
}
\tag{1}
$$

For fixed $\lambda_4>0$, the coefficient $(\lambda_1+\lambda_2)^2/2$ is optimal among inequalities of this form that hold at every radius. Optimality already holds on Gauss-constrained configurations. If $\lambda_4=0$, the stronger kinetic estimate

$$
H_{\rm cl}\ge T\ge
\frac{(\lambda_1+\lambda_2+\lambda_3)^2}{2Q}
\tag{2}
$$

proves (1) directly. When $Q=0$, all angular values vanish and only nonnegativity is needed; no value is assigned to the quotient in (1).

## Scalar frame estimate

For an HS-orthonormal SU(4) four-frame, let $c_{ij}=\|[B_i,B_j]\|_{\rm HS}^2$ and order the squared radii as $u\ge v\ge w\ge z>0$. The weighted-frame theorem proves

$$
V(u,v,w,z;B)\ge wz\,m(v/w),
\qquad
m(R)\ge
\begin{cases}
1-(R-2)^2/3,&1\le R\le2,\\
1,&R\ge2.
\end{cases}
\tag{3}
$$

The second branch is in fact equality. A useful consequence, stronger than the harmonic bound used to prove the original classical infimum, is

$$
m(R)\ge\frac{R(R+1)}{R^2+R+1}\qquad(R\ge1).
\tag{4}
$$

For $R\ge2$ the right side is strictly less than one. For $1\le R\le2$, the exact difference between the first branch of (3) and the right side of (4) is

$$
1-\frac{(R-2)^2}{3}-\frac{R(R+1)}{R^2+R+1}
=\frac{(R-1)\bigl[R^2(2-R)+R+1\bigr]}
{3(R^2+R+1)}\ge0.
\tag{5}
$$

Define the effective internal radius

$$
a=\frac{vw(v+w)}{v^2+vw+w^2},
\qquad
\frac1a=\frac1v+\frac1w-\frac1{v+w}.
\tag{6}
$$

Equations (3)--(4) imply the pointwise frame inequality

$$
\boxed{V(u,v,w,z;B)\ge az.}
\tag{7}
$$

The absence of $u$ and the precise subtraction $1/(v+w)$ in (6) are what retain both large angular charges in the radius gap.

## Paired energy

Write the ordered angular values as $A\ge b\ge c\ge d>0$. Rearrangement assigns them in that order to the decreasing radii for a lower bound on kinetic energy. The following identity uses only $b\ge c$:

$$
\frac{b^2}{2v}+\frac{c^2}{2w}
-\frac{b^2}{2(v+w)}-\frac{c^2}{2a}
=\frac{(b^2-c^2)w}{2v(v+w)}\ge0.
\tag{8}
$$

Therefore (7) gives

$$
\begin{aligned}
H_{\rm paired}
&\ge\frac{A^2}{2u}+\frac{b^2}{2(v+w)}
+\left[\frac{c^2}{2a}+\frac{d^2}{2z}+az\right]\\
&\ge F_4(c,d)+\frac{A^2}{2u}+\frac{b^2}{2(v+w)}\\
&\ge F_4(c,d)+\frac{(A+b)^2}{2(u+v+w)}\\
&\ge F_4(c,d)+\frac{(A+b)^2}{2Q_4},
\qquad Q_4=u+v+w+z.
\end{aligned}
\tag{9}
$$

The second line uses the exact elementary minimum

$$
\inf_{a,z>0}\left\{\frac{c^2}{2a}+\frac{d^2}{2z}+az\right\}
=3(cd/2)^{2/3}.
$$

The third line is Cauchy--Schwarz. In particular, at the paired stage there is the stronger denominator $Q_4-z$. Only the last, radius-symmetric version of (9) is needed below.

## Original radius

The energy-decreasing paired replacement need not decrease $Q$. Thus applying (9) to that replacement and then replacing $Q_4$ by the original $Q$ would be unjustified. Fix $t>0$ instead and apply the global paired argument to $H_{\rm cl}+tQ$.

In the notation of that argument, $y_i=\sqrt{q_i}|p_i|$, $a_i=y_i/q_i>0$, and the exchange functional for the actual potential becomes

$$
f_t(\zeta)=\frac12\sum_i a_i\zeta_i
+\sum_{i<j}\frac{c_{ij}}{2a_i a_j}\zeta_i\zeta_j
+t\sum_i\frac{\zeta_i}{a_i}.
\tag{10}
$$

Here $c_{ij}$ retains this note's convention $\|[B_i,B_j]\|_{\rm HS}^2$. The last term is affine, so exchange concavity and the permutahedron vertex reduction remain valid. Removing a zero-charge coordinate also decreases $tQ$. The retained paired spectrum is $(A,\lambda_2,\lambda_3,\lambda_4)$ with $A\ge\lambda_1$, and rearrangement does not change its radius. Applying (9) at its own radius $Q_4$ gives

$$
\begin{aligned}
H_{\rm cl}+tQ
&\ge F_4(\lambda_3,\lambda_4)
+\frac{(A+\lambda_2)^2}{2Q_4}+tQ_4\\
&\ge F_4(\lambda_3,\lambda_4)
+(\lambda_1+\lambda_2)\sqrt{2t}.
\end{aligned}
\tag{11}
$$

Subtract $tQ$ and maximize over $t>0$. For $\lambda_1+\lambda_2>0$ the maximizing value is

$$
t=\frac{(\lambda_1+\lambda_2)^2}{2Q^2},
$$

which proves (1) at the original coordinate. This transfer uses the actual SU(4) potential throughout, with no radius-preservation assertion for the unconfined paired map.

For the boundary $\lambda_4=0$, the same column decomposition and the nuclear triangle inequality give

$$
\sum_i y_i\ge\sum_{j=1}^4\lambda_j,
\qquad
TQ\ge\frac12\left(\sum_i y_i\right)^2.
$$

Since $F_4=0$, this proves both (2) and the boundary case of (1). It also covers $L=0$.

## Optimal coefficient

Fix $A\ge b\ge c\ge d>0$. Take $B_1,B_2$ in the two-dimensional center of a $(2,1,1)$ block algebra, and take $B_3,B_4$ to be an HS-orthonormal pair in its SU(2) block. These four matrices are HS-orthonormal, and their only nonzero bracket coefficient is $c_{34}=2$.

Choose fixed internal squared radii

$$
s=2^{-1/3}c^{4/3}d^{-2/3},
\qquad
z=2^{-1/3}d^{4/3}c^{-2/3}.
$$

They give internal energy $F_4(c,d)$. For $R\to\infty$, set

$$
q_1=\frac{A}{A+b}R^2,
\qquad
q_2=\frac{b}{A+b}R^2,
\qquad
q_3=s,
\qquad q_4=z.
$$

Give each color its own spatial two-plane, with parallel-color transverse momentum carrying the corresponding angular value. Gauss law holds termwise. Directly,

$$
H_R=F_4(c,d)+\frac{(A+b)^2}{2R^2},
\qquad Q_R=R^2+s+z,
$$

and hence

$$
\boxed{
\lim_{R\to\infty}Q_R\,[H_R-F_4(c,d)]
=\frac{(A+b)^2}{2}.
}
\tag{12}
$$

No larger coefficient depending only on these fixed angular values can replace the coefficient in (1). At $d=0$, the optimal coefficient is instead $(A+b+c)^2/2$: three commuting Cartan directions with squared radii proportional to $(A,b,c)$ attain the kinetic bound (2).

## Angular component consequence

The sum of the two largest skew singular values is the maximum pairing with a sum of two orthogonal oriented unit simple two-forms. Consequently, in any orthonormal spatial frame,

$$
|L_{12}+L_{34}|\le\lambda_1+\lambda_2.
$$

Thus (1) also supplies the scalar inequality

$$
\boxed{
H_{\rm cl}(X,P)\ge F_4(\lambda_3,\lambda_4)
+\frac{(L_{12}+L_{34})^2}{2|X|^2}.
}
\tag{13}
$$

The original-coordinate denominator is essential when this is used at a fixed spatial orbit. Equation (13) is a classical statement; turning it into an operator inequality still requires the separate angular support and positive-semidefinite kinetic comparison. No quantum ordering rule, threshold expansion, or absence of point spectrum is asserted here.
