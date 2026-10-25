# Binary force Yukawa bound

Date: 2026-10-25. Batch: 099. The [entry](../ENTRY.md) was reread fully. The newly computed cubic Clifford multiplier completes the nonconstant child residual as a scalar force square plus one quarter of the force-contracted Yukawa operator. This note determines its exact pointwise Clifford norm and sharp lower bound, and gives its ordered compression on an actual child eigenspace. The actual constant scalar remains unknown. No sign for the full physical fifth-order coefficient is inferred.

## Actual residual

Suppress the overall factor $m^{-5}$. Write
$$
H_2=T+U+V_F,\qquad T=\frac12\sum_Ap_A^2,\qquad
U=\sum_{i<j}|B_i\times B_j|^2,
\qquad F_A=\partial_AU,\quad W_A=\partial_AV_F.
\tag{1}
$$
The index $A=(i,a)$ ranges over twenty-seven real child coordinates. The $W_A$ are constant Hermitian neutral bilinears. The [actual cubic calculation](binary-child-cubic-clifford.md) and [actual sextic calculation](binary-scalar-sextic.md), together with their completed differential comparison, leave
$$
\boxed{
\mathcal R_5=c_0-\frac{105}{4}+\mathcal M(B),
\qquad
\mathcal M(B)=\frac14\bigl(|F(B)|^2+V_F(F(B))\bigr),
\quad V_F(F)=\sum_AF_AW_A.
}
\tag{2}
$$
The notation $V_F(F)$ means the same linear Yukawa map evaluated on the force tuple. Every cross and center term of this cubic coefficient has canceled in the actual computation. The full center Clifford module is still present as a spectator. This is the specified child component after the stated differential subtraction, not a calculation of all other fifth-order monomials.

For $E(x)y=x\times y$ and $\mathfrak f(A)=i\eta^{\mathsf T}A\eta/2$, the convention is
$$
V_F(X)=s\sqrt2\,\mathfrak f(D(X)),\qquad
D(X)=\sum_iE(X_i)\otimes\Gamma_i,\qquad s=\pm1.
\tag{3}
$$
The sign is the documented [global Yukawa convention](binary-yukawa-sign-convention.md). The bounds below are independent of it.

## Exact finite Clifford norm

Consider any real $9\times3$ tuple $X$, not necessarily a force. A spatial rotation and color rotation put it into three singular values $x_1,x_2,x_3\ge0$. An orientation change on the spatial three-plane can be compensated in its unused six-dimensional complement, so the reduction uses the physical spatial and color rotations. Put
$$
S=x_1^2+x_2^2+x_3^2=|X|^2,\qquad P=x_1x_2x_3.
\tag{4}
$$

Let $J_a=iE(e_a)$ be the spin-one matrices and $\sigma_a$ the Pauli matrices. On a six-dimensional color/spin space the Hermitian matrix
$$
A(x)=\sum_{a=1}^3x_aJ_a\otimes\sigma_a
$$
has characteristic polynomial
$$
\boxed{\det(\lambda I_6-A(x))=(\lambda^3-S\lambda+2P)^2.}
\tag{5}
$$
The single new [exact Clifford calculation](binary-force-clifford-completion.py), with its [record](binary-force-clifford-completion.json), proves this symbolic identity. Its result is shared with the companion square-completion note; no second run was made for this deduction.

The three selected gamma matrices in the sixteen-dimensional Spin(9) spinor split into four copies of each complex two-dimensional Clifford chirality. Thus the full $48\times48$ Hermitian matrix $iD(X)$ has the three roots of the cubic in (5) and their negatives, each with multiplicity eight. This keeps the complete child neutral module.

For a real antisymmetric matrix with positive singular values $\nu_j$ counted once per two-dimensional block, the bilinear $\mathfrak f$ has eigenvalues $\frac12\sum_j\epsilon_j\nu_j$, $\epsilon_j=\pm1$. Indeed, on one block, $i\eta_1\eta_2$ has eigenvalues $\pm1/2$ because $\{\eta_a,\eta_b\}=\delta_{ab}$. Consequently
$$
\|\mathfrak f(D(X))\|=\frac14\operatorname{Tr}|iD(X)|.
\tag{6}
$$
This is an ordinary norm on the full finite Clifford carrier, without constructing its exponentially large matrices.

If $S>0$, let $\mu$ be the largest real root of
$$
\mu^3-S\mu-2P=0.
\tag{7}
$$
The cubic in (5) has two nonnegative roots and one nonpositive root $-\mu$, with limiting zero roots allowed. Their sum is zero. Equations (5)–(7) prove the exact formula
$$
\boxed{
\|V_F(X)\|=8\sqrt2\,\mu,
\qquad
\min\sigma(V_F(X))=-8\sqrt2\,\mu.
}
\tag{8}
$$
Both extrema are attained by the appropriate Clifford occupations. For $X=0$, they are zero.

Since $P\le(S/3)^{3/2}$ and the left side of (7) is strictly increasing for $\mu\ge\sqrt S$, one has
$$
\mu\le2\sqrt{S/3},\qquad
\boxed{\|V_F(X)\|\le16\sqrt{2/3}\,|X|.}
\tag{9}
$$
The constant is sharp, with equality when $x_1=x_2=x_3$. At rank one the norm is instead $8\sqrt2\,|X|$. No trace average over fermions substitutes for the minimum in (8).

## Sharp residual bound

Apply (9) to the actual force in (2). For every child tuple and every Clifford vector,
$$
\begin{aligned}
\mathcal M(B)
&\ge\frac14|F|^2-4\sqrt{2/3}\,|F|\\
&=\frac14\left(|F|-8\sqrt{2/3}\right)^2-\frac{32}{3}.
\end{aligned}
\tag{10}
$$
Thus the actual nonconstant multiplier has the uniform lower bound
$$
\boxed{
\mathcal M\ge-\frac{32}{3}I,
\qquad
\mathcal R_5\ge\left(c_0-\frac{443}{12}\right)I.
}
\tag{11}
$$

The constant in the first inequality is attained pointwise by an actual force tuple. Choose three child spatial directions with $B_a=q e_a$, $a=1,2,3$, and set the other six to zero. Then $F_a=4q^3e_a$. Taking
$$
q^3=\frac{2\sqrt2}{3}
$$
gives equal force singular values $8\sqrt2/3$ and $|F|=8\sqrt{2/3}$. The lowest Clifford eigenvalue in (8) saturates (10).

This sharpness is compatible with the physical Gauss restriction. A full-rank tuple has no nontrivial adjoint color stabilizer. A local slice through its compact gauge orbit admits an equivariant smooth Clifford section with the chosen value, multiplied by an invariant cutoff. The SU(2) center acts trivially in this sixteen-copy adjoint Clifford realization. Normalized physical test fields supported in progressively smaller orbit neighborhoods therefore approach the value $-32/3$ for this multiplication operator. This does not make them eigenvectors of $H_2$ or control their kinetic energy.

In particular the known nonconstant residual is not nonnegative. A sufficient pointwise positivity condition for this specified child multiplier is $c_0\ge443/12$, and a smaller $c_0$ gives negative test expectations for that multiplier. Neither alternative can be selected before the actual constant is computed. Other fifth-order components and the full Hamiltonian are not covered by this criterion.

## Coercivity away from the commuting set

The force-square identity has a useful quantitative refinement. Set
$$
C=\sum_iB_iB_i^{\mathsf T},\qquad \tau=\operatorname{Tr}C,
\qquad u=U=\sum_{a<b}\lambda_a\lambda_b,
\qquad r=\lambda_1\lambda_2\lambda_3,
$$
where $\lambda_a\ge0$ are the eigenvalues of $C$. The actual scalar part is
$$
\Phi:=\frac14|F|^2=\tau u+3r.
\tag{12}
$$
It obeys the sharp inequality
$$
\boxed{\Phi\ge2U^{3/2}.}
\tag{13}
$$
For a direct proof, if $\tau\ge2\sqrt u$, equation (12) suffices. Otherwise $\sqrt3\le z=\tau/\sqrt u<2$. The elementary identity
$$
\tau^3+9r-4\tau u
=\sum_a\lambda_a(\lambda_a-\lambda_b)(\lambda_a-\lambda_c)\ge0
$$
has nonnegative right side: for $x\ge y\ge z\ge0$ it is $(x-y)^2(x+y-z)+z(x-z)(y-z)$. Hence
$$
\frac{\Phi}{u^{3/2}}\ge\frac{7z-z^3}{3}\ge2
$$
on $\sqrt3\le z\le2$. The case $u=0$ is immediate. Equality for $u>0$ occurs at two equal positive eigenvalues and one zero eigenvalue.

For $0<\epsilon\le1$, (9) and a scalar square give
$$
\mathcal M\ge(1-\epsilon)\Phi-\frac{32}{3\epsilon}I.
\tag{14}
$$
In particular
$$
\boxed{\mathcal R_5\ge U^{3/2}+c_0-\frac{571}{12}.}
\tag{15}
$$
This bound grows in noncommuting directions. It does not confine the commuting valleys, where $U=F=0$. It is an inequality for the determined multiplier, without a high-energy uniform estimate for its spectral compression.

## Ordered spectral compression

The actual combination in (2), including its cubic fermion term, also has an exact stationary identity. Since $U$ is scalar and commutes with $V_F$,
$$
\boxed{
[H_2,[H_2,U]]
=-\operatorname{Op}^{\rm W}(p\cdot\operatorname{Hess}U\,p)
+|F|^2+F\cdot W.
}
\tag{16}
$$
The kinetic commutator follows exactly from the quadratic kinetic symbol; its Moyal expansion has no higher remainder. The other two terms follow from $[U,p_A]=i\partial_AU$ and $[V_F,p_A]=iW_A$. This retains the actual Yukawa multiplier, rather than applying a bosonic equation of motion to a quantum state.

For this twenty-seven-coordinate SU(2) potential,
$$
\Delta U=32|B|^2,\qquad \Delta^2U=1728,
$$
because each pair $|B_i\times B_j|^2$ contributes $4|B_j|^2$ under $\Delta_{B_i}$. Weyl ordering consequently gives
$$
\boxed{
\operatorname{Op}^{\rm W}(p\cdot\operatorname{Hess}U\,p)
=\sum_{A,B}p_AU_{AB}p_B-432I.
}
\tag{17}
$$
Combining (2), (16) and (17), on physical Schwartz fields,
$$
\boxed{
\mathcal R_5
=c_0-\frac{537}{4}
+\frac14\sum_{A,B}p_AU_{AB}p_B
+\frac14[H_2,[H_2,U]].
}
\tag{18}
$$
The Hessian form is not positive: already at $B_1=e_1$, $B_2=e_2$, the variation $p_1=e_2$, $p_2=e_1$ gives second variation $-4$. It also has zero classical color Gauss current. Thus the last reorganization supplies no independent positivity assertion.

Let $P_\lambda$ be an actual finite physical child eigenspace with Schwartz range. Retaining all child output gives
$$
\boxed{
P_\lambda\mathcal R_5P_\lambda
=\left(c_0-\frac{537}{4}\right)P_\lambda
+\frac14P_\lambda\left(\sum_{A,B}p_AU_{AB}p_B\right)P_\lambda.
}
\tag{19}
$$
The removed double commutator has the gap-free full-output response
$$
\left\|
(H_2-\lambda-i\eta)^{-1}
\frac14[H_2,[H_2,U]]P_\lambda
-\frac14(H_2-\lambda)UP_\lambda
\right\|
\le\frac\eta4\|UP_\lambda\|.
\tag{20}
$$
Every other point level and the continuum remain in this identity. The Hessian term and constant survive; equation (20) does not remove (2) or preserve a prepared child window.

## Scope

The companion [Clifford square completion](binary-force-clifford-completion.md) gives another exact form of the same actual force/cubic pair, retaining a negative Gauss-current square. The pointwise result (11) is sharper for its uniform lower bound and does not replace that operator identity.

The background-field one-loop action has a different established cancellation statement: its lower-order bosonic terms cancel off shell, while lower-order fermionic terms require the background equations of motion. See [Taylor–Van Raamsdonk, hep-th/9812239v3, §2.3.1–2.3.2](https://arxiv.org/html/hep-th/9812239v3#S2.SS3). Identifying that action with the present normalized physical quantum coefficient would require its actual change of field and operator ordering. It cannot be used to set (2) to zero. Equations (16)–(20) display the kinetic term that remains in a direct quantum equation-of-motion reorganization.

The new results determine a sharp lower bound and an exact spectral-compression formula for the calculated nonconstant child residual. Full $c_0$, the other fifth-order monomials, stronger propagated remainder estimates and the original higher-rank spectral assertion remain open. These deductions await independent review.
