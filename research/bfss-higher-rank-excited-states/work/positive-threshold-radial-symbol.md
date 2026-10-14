# Positive threshold radial symbol

Date: 2026-10-14. Batch: 044. Status: the actual leading Schur coefficient is extended to bounded physical radial momentum, including zero. The deduction is not independently reviewed. The unit [entry](../ENTRY.md) was read in full. The result is a coefficient calculation; it does not by itself prove a pseudodifferential remainder estimate or threshold continuation.

## Radial convention

Let $\rho=|y|$ be the canonical center radius, let $e=y/\rho$, and put $r=\kappa\rho$, $\kappa=\sqrt{3/2}$. Thus $r$ is the scalar cross-block root separation. In the annular scaling $y=Rx$, write

$$
\eta=R^{-1/2},\qquad d(x)=\kappa|x|,\qquad r=Rd(x).
\tag{1}
$$

The momentum $k$ below is conjugate to the canonical radius $\rho$, so its free kinetic energy is $k^2/2$. Fix $|k|\le K_0$. Work in a fixed finite ordinary sector and the complete finite child energy window. Its finite relative angular enlargement has physical transverse momentum $O(\rho^{-1})$. Those transverse derivatives enter beyond the coefficient calculated here.

For one real unit supercharge spinor $v$, define

$$
S(k)=S_{\mathrm{child}}+S_C(k),\qquad
S_C(k)=k\,\vartheta_C(\gamma_e v).
\tag{2}
$$

With the established Clifford normalization,

$$
S(k)^2=H_2+k^2/2,\qquad
\{S_{\mathrm{child}},S_C(k)\}=0.
\tag{3}
$$

All fast block operations below are performed on the complete physical slow output before ordinary-sector compression.

## Actual charge extension

Use the notation $a_6,\beta,\gamma,c,T,g=c^{-1}$ from [the dressed charge calculation](positive-threshold-dressed-charge.md). Conjugating the physical radial derivative by $e^{ik\rho}$ replaces the leading slow charge and its complementary lift by $S(k)$ and $T(k)$. It does not change the first fast charge source $\beta$.

There is also no new radial-$k$ contribution to $\gamma$. Its longitudinal derivative term contains the fast transverse coordinate contracted with slow momentum, and $Y_e=0$. The canonical radial center vector $eC$ is exactly orthogonal to the fast, internal, and gauge-orbit directions. Consequently the direct retained metric coefficient $a_6$ has no radial-center principal correction either. This is the same intrinsic geometric fact used in [the radial vacuum coefficient](binary-vacuum-coefficient.md#radial-momentum-coefficient). The noncommuting child part of $\gamma$ is unchanged.

The common fast graph now has

$$
\begin{aligned}
X_3&=-g\beta=-L^{-1}W_1,\\
X_4(k)&=-g\gamma-g^2\bigl(T(k)\beta+\beta S(k)\bigr)
=-L^{-1}W_2(k).
\end{aligned}
\tag{4}
$$

The Hamiltonian jets $W_1,W_2(k)$ are common to every charge spinor, so (4) gives the same simultaneous charge reduction as before. In particular $X_3$ is independent of $k$ and $X_4(k)$ is affine in $k$. The finite oscillator and Schwartz child-source bounds are uniform on $|k|\le K_0$; no division by $k$ is involved.

The Clifford contraction in the previous note weights an internal slow Clifford generator by $d^{-3}$ and a center slow Clifford generator by $3d^{-3}$. Its reconstruction metric remains

$$
M=48d^{-3}I.
\tag{5}
$$

Thus the normalized effective charge coefficient is

$$
\begin{aligned}
q_6(k)
&=a_6-\beta^*g\gamma-\gamma^*g\beta
-d^{-3}S_{\mathrm{child}}-3d^{-3}S_C(k)\\
&=\boxed{[S_{\mathrm{child}},K_{\mathrm{ch}}]
-3d^{-3}S_C(k)},
\end{aligned}
\tag{6}
$$

where

$$
K_{\mathrm{ch}}=-id^{-3}\left(D_e+\frac12D_\perp\right)
\tag{7}
$$

is the child dilation generator already determined by the kinetic, quartic, and charge-rigidity calculations. The full complementary inverse and all intermediate child states are retained in (4)--(6).

## Frozen Schur coefficient

At a frozen outer point, $d$ and $e$ commute with the child operator and with the center Clifford factor. The first term on the right of (6) has one internal Clifford generator. Therefore

$$
\{S_C(k),[S_{\mathrm{child}},K_{\mathrm{ch}}]\}=0,
\qquad
\{S_{\mathrm{child}},S_C(k)\}=0.
\tag{8}
$$

There is no surviving child-center Clifford cross term. Squaring the normalized charge gives

$$
\boxed{
H_{6,\mathrm{norm}}(k)
=[H_2,K_{\mathrm{ch}}]-3d^{-3}k^2.
}
\tag{9}
$$

The exact charge-to-Hamiltonian Schur identity then yields

$$
\boxed{
C_3(z;k)
=[H_2,K_{\mathrm{ch}}]
+48d^{-3}(H_2+k^2/2-z)-3d^{-3}k^2.
}
\tag{10}
$$

The coefficient is polynomial in $k$ and affine in $z$, hence uniform together with every required finite parameter derivative on compact $(k,z)$ sets. The formula includes $k=0$ without changing its projection or inverse. In particular it extends the threshold coefficient to the bounded radial momenta of the lower open channels.

For a complete child eigenspace of energy $e_a$, its diagonal on-shell value is

$$
\boxed{
\Pi_a C_3(e_a+k^2/2;k)\Pi_a
=-3d^{-3}k^2\Pi_a.
}
\tag{11}
$$

It vanishes at the threshold $k=0$ but is nonzero in an open channel in this coordinate convention. Between distinct child eigenspaces the off-diagonal coefficient is exactly

$$
\Pi_a C_3(z;k)\Pi_b
=(e_a-e_b)\Pi_aK_{\mathrm{ch}}\Pi_b,
\qquad a\ne b.
\tag{12}
$$

The scalar reconstruction metric and radial kinetic correction contribute only to the diagonal child block.

## Radial coordinate correction

The open-channel term in (11) is an explicit coordinate correction as well. After the radial unitary to $L^2(d\rho)$, put

$$
v(\rho)=\frac1{\kappa\rho^2},\qquad
A_\rho=v(\rho)\partial_\rho+\frac12v'(\rho).
\tag{13}
$$

This is skew-symmetric on the compactly supported radial core. Direct differentiation gives

$$
\begin{aligned}
\left[-\frac12\partial_\rho^2,A_\rho\right]
&=-v'\partial_\rho^2-v''\partial_\rho-\frac14v'''\\
&=\operatorname{Op}^{\mathrm W}\bigl(v'(\rho)k^2\bigr)
=\operatorname{Op}^{\mathrm W}\bigl(-3r^{-3}k^2\bigr).
\end{aligned}
\tag{14}
$$

The Weyl identity in (14) is exact. The equality $v'=-3r^{-3}$ uses $\kappa^2=3/2$. The corresponding coordinate change agrees with the earlier scalar-vacuum convention $s=\rho-1/(\kappa\rho^2)$ to the stated order.

The physical child generator is $-ir^{-3}(D_e+D_\perp/2)$. Its commutator with the radial kinetic operator has one additional inverse-radius derivative and is of order $r^{-4}p_\rho$ on the finite child source class. The commutator of (13) with a fixed centrifugal coefficient of order $\rho^{-2}$ is $O(\rho^{-5})$. Likewise differentiation of $e$, $d$, the reconstruction metric, and the finite graph coefficients contributes at the next radial order when the physical momentum is bounded. These facts identify the terms that a radial symbol remainder proof must retain.

On bounded physical momentum, $A_\rho$ itself is of order $\rho^{-2}$; it should not be called an order-$\rho^{-3}$ change of the prepared coefficient. There is nevertheless no singularity at $k=0$. Combining (13) with the child generator removes the normalized order-$r^{-3}$ symbol. The positive reconstruction Gram factor removes the separate energy-dependent term in (10), subject to the same next-order derivative bookkeeping.

## Scope

The completed calculation is the actual bounded-radial-momentum coefficient (10), its absence of an extra Clifford cross term, and the explicit coordinate commutator (14). All child multiplicities in the retained energy window remain present. The formulas do not truncate intermediate child energies or replace the actual fast inverse by a finite matrix inverse.

Promoting this calculation to a uniform radial pseudodifferential operator expansion requires estimates for the differentiated actual source parametrix, cutoffs, and the high child elimination. Establishing compact-source threshold continuation requires additional control of that remainder. Neither conclusion follows solely from the coefficient identity, even though the present formulas are regular in $k$ through every retained channel opening.
