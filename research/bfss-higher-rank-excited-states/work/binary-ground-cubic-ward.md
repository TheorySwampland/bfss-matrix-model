# Binary ground cubic Ward sign

Date: 2026-10-25. Batch: 101. The [entry](../ENTRY.md) was read fully. Two new polynomial supercharge Ward identities, combined with a radial ground-state localization identity, determine a strictly positive sign for the actual fifth-order child residual on the complete child ground space. The result is a finite quadratic-form inequality and uses only the previously established spatial moments below order five. The stronger full-output domain statement is supplied separately by [ground force domain](binary-ground-force-domain.md).

Let $G$ be the complete physical SU(2) ground projection, including every ground vector, with the full neutral center Clifford module as spectator. With the independently computed $c_0=105/4$, the actual residual is $\mathcal M=(|\nabla U|^2+\nabla U\cdot\nabla V)/4$. The new result is

$$
\boxed{
G\mathcal M G\ge\delta_*G,
\qquad
\delta_*:=\frac{659}{8}-19\sqrt{13}
=13.869525766\ldots>0.
}
\tag{1}
$$

If $G=0$, the statement is vacuous. No projection onto one ground polarization or fermion parity is used. In the notation of the [force Ward identity](binary-force-supercharge-ward.md), it also gives $G\mathcal E_FG\le-4\delta_*G$. The common factor $m^{-5}$ is suppressed. These deductions await independent review.

## Actual coefficient and notation

Write

$$
H=T+U+V,
\qquad F=\nabla U,
\qquad
\mathcal M=\frac14(|F|^2+F\cdot\nabla V),
\qquad U=\sum_{i<j}|B_i\times B_j|^2.
\tag{2}
$$

The physical coefficient and constant are those of [complete scalar assembly](binary-constant-scalar-assembly.md). Let

$$
A_c=\sum_iB_iB_i^{\mathsf T},\quad
\tau=\operatorname{Tr}A_c=|B|^2,\quad
c=\operatorname{Tr}A_c^2,\quad e=\operatorname{Tr}A_c^3,
\quad V_A:=V(A_cB).
$$

Here $(A_cB)_i=A_cB_i$, and $V(X)$ is the complete linear Yukawa map. Use the same global sign convention $V(X)=s\sqrt2\mathfrak f(D(X))$, $s=\pm1$, as in the physical coefficient. Define

$$
\mathcal T=s\sqrt2\,\mathfrak f\!\left(
\sum_{i<j<k}\det(B_i,B_j,B_k)
I_3\otimes\Gamma_i\Gamma_j\Gamma_k
\right).
\tag{3}
$$

Every displayed Clifford multiplier acts in the child block and as the identity on the center spectator.

## Two polynomial Ward images

Let $\mathcal P_\alpha$ be the actual quadratic potential part of $Q_\alpha$, and retain the odd multiplier $Y_{g,\alpha}=g\cdot\nabla\mathcal P_\alpha$. The previously proved exact differential identity is

$$
\frac1{16}\sum_\alpha\{Q_\alpha,Y_{g,\alpha}\}
=g\cdot\nabla U+g\cdot\nabla V+\mathcal E_g.
$$

Apply it now to the two new cubic vector fields

$$
g_1=\tau B,\qquad g_2=A_cB.
\tag{4}
$$

Their Jacobians, in coordinates $B_i^a$, are

$$
\begin{aligned}
\partial_{ia}(g_1)_{jb}
&=\tau\delta_{ij}\delta_{ab}+2B_i^aB_j^b,\\
\partial_{ia}(g_2)_{jb}
&=(A_c)_{ab}\delta_{ij}
+\delta_{ab}(B_i\cdot B_j)+B_j^aB_i^b.
\end{aligned}
\tag{5}
$$

Substitution into the raw Clifford contraction from the force Ward note gives

$$
\begin{aligned}
\mathcal E_{g_1}
&=\frac54\tau V-\frac14V_A+\frac12\mathcal T,\\
\mathcal E_{g_2}
&=\frac{11}{16}\tau V-\frac{11}{16}V_A-\frac14\mathcal T.
\end{aligned}
\tag{6}
$$

To see the polynomial reduction explicitly, use $\Gamma_i\Gamma^{jk}=\Gamma^{ijk}+\delta_{ij}\Gamma_k-\delta_{ik}\Gamma_j$ and $A_cE(x)+E(x)A_c=E((\tau I-A_c)x)$. The antisymmetric raw matrices for (5) are respectively

$$
10D(\tau B)-2D(A_cB)+4\mathcal T_3,
\qquad
\frac{11}{2}D(\tau B)-\frac{11}{2}D(A_cB)-2\mathcal T_3,
$$

where $\mathcal T_3$ is the matrix inside $\mathfrak f$ in (3). Multiplying by $s\sqrt2/8$ proves (6). The single-gamma part uses the displayed color identity; the triple-gamma part uses the alternating three-vector identity $x(y\times z)^{\mathsf T}+y(z\times x)^{\mathsf T}+z(x\times y)^{\mathsf T}=\det(x,y,z)I_3$.

Define the nonnegative scalar sextics

$$
S_1=4\tau U=2\tau(\tau^2-c),
\qquad
S_2=2(\tau c-e).
\tag{7}
$$

Since $g_1\cdot\nabla V=\tau V$ and $g_2\cdot\nabla V=V_A$, the two complete new Ward multiplication operators are

$$
\boxed{\begin{aligned}
\frac1{16}\sum_\alpha\{Q_\alpha,Y_{g_1,\alpha}\}
&=S_1+\frac94\tau V-\frac14V_A+\frac12\mathcal T,\\
\frac1{16}\sum_\alpha\{Q_\alpha,Y_{g_2,\alpha}\}
&=S_2+\frac{11}{16}\tau V+\frac5{16}V_A-\frac14\mathcal T.
\end{aligned}}
\tag{8}
$$

A [new exact calculation](binary-ground-cubic-ward.py), with its [structured record](binary-ground-cubic-ward.json), calibrates both raw contractions on two new tuples in the full $48\times48$ matrix space and performs the scalar elimination below. Every residual is an exact zero. It reuses fixed definitions only and executes none of the preceding physical coefficient or force-contraction programs.

## Ground limit and cubic elimination

The accepted [zero-mode moment](zero-mode-moment.md) gives $\int\langle B\rangle^p|\psi|^2<\infty$ for $p<5$ and every $\psi\in\operatorname{Ran}G$. The [weighted force theorem](binary-force-supercharge-ward.md#weighted-ground-force) gives $F\psi\in L^2$. These suffice for the following limits.

Let $\eta_R$ be a radial cutoff supported in $|B|<2R$ and equal to one for $|B|<R$. Apply (8) to the compact charge-domain test $\eta_RY_{g_j,\alpha}\psi$. Since $Q_\alpha\psi=0$, its expectation vanishes. The differentiated cutoff has norm at most $C|B|^3$ on its annulus, because $Y_{g_j}$ has degree four. Its expectation tends to zero by the spatial moment of order three. The cubic terms in (8) are absolutely integrable by the same moment.

The scalar terms are integrable as well. If the eigenvalues of $A_c$ are $\lambda_1,\lambda_2,\lambda_3\ge0$, write $P=\lambda_1\lambda_2\lambda_3$ and $S=\sum_{a\ne b}\lambda_a^2\lambda_b$. Then

$$
S_1=4S+12P,\qquad S_2=2S,
\qquad |F|^2=4S+24P=2S_1-2S_2.
\tag{9}
$$

Thus $0\le S_1\le|F|^2$ and $0\le S_2\le|F|^2/2$. There is no need to assume $Y_{g_j}G\in L^2$ in this argument. Taking the limits and polarizing proves the two ground form identities obtained by setting the left sides of (8) to zero.

For a normalized ground vector, set

$$
a=\langle S_1\rangle,\quad b=\langle S_2\rangle,
\quad x=\langle\tau V\rangle,\quad y=\langle V_A\rangle,
\quad z=\langle\mathcal T\rangle,\quad m=\langle\mathcal M\rangle.
$$

The two identities are $a+9x/4-y/4+z/2=0$ and $b+11x/16+5y/16-z/4=0$. Also $F=2(g_1-g_2)$, so $m=(a-b+x-y)/2$. Eliminating $y,z$ gives the actual ground relation

$$
\boxed{m=\frac{11a+13b+32x}{6}.}
\tag{10}
$$

One accompanying cubic constraint is $29x+3y=-8(a+2b)$. It follows, for example, that the full ground compression of $29\tau V+3V_A$ is negative definite whenever $G\ne0$. The sign of $m$ still requires the radial identity below; it is not inferred from the signs of those individual cubic operators.

## Physical radial identity

Put $r=|B|$ in the twenty-seven real child coordinates. The known first spatial moment in norm gives $r\psi\in L^2$. The maximal charge-domain statement and $Q_\alpha\psi=0$ imply

$$
Q_\alpha(r\psi)=[Q_\alpha,r]\psi,
\qquad q_H[r\psi]=\frac12\|\psi\|^2.
\tag{11}
$$

The Clifford symbol has norm $|\nabla r|/\sqrt2=1/\sqrt2$ almost everywhere. Smooth radial approximations at the origin and outer cutoffs justify the same equality in the closed physical form domain. Every multiplier is gauge invariant.

The Yukawa part is absolutely integrable since $r^2\|V(B)\|\le C r^3$. Moreover $\langle r^2U\rangle=a/4<\infty$ by (9). Therefore (11) separates into the ordinary kinetic, quartic and Yukawa forms and proves $r\psi\in H^1$. It gives

$$
x=\frac12-\frac12\|\nabla(r\psi)\|^2-\frac a4.
$$

The ambient Hardy inequality in dimension twenty-seven applies to this same physical vector:

$$
\|\nabla(r\psi)\|^2
\ge\frac{(27-2)^2}{4}\int\frac{|r\psi|^2}{r^2}
=\frac{625}{4}.
$$

It introduces no quotient-coordinate measure or additional gauge boundary condition. Consequently

$$
\boxed{x\le-\frac a4-\frac{621}{8}.}
\tag{12}
$$

Combining (10) and (12), and setting $t=\|F\psi\|^2=2a-2b$, yields

$$
m\le\frac{3a+13b}{6}-414
\le\frac{19}{12}t-414.
\tag{13}
$$

The last step is the exact scalar relation $3S_1+13S_2=(19/2)|F|^2-192\det A_c\le(19/2)|F|^2$. Thus the discarded term has a known favorable sign.

## Strict sign of the actual residual

The accepted [sharp full-Clifford estimate](binary-force-yukawa-bound.md#exact-finite-clifford-norm) is $\|V(X)\|\le\kappa|X|$, $\kappa=16\sqrt{2/3}$. Apply it to $X=F(B)$ and use Cauchy–Schwarz with $\|\psi\|=1$. This gives

$$
\boxed{m\ge\frac14\left(t-\kappa\sqrt t\right).}
\tag{14}
$$

This is an expectation estimate with the complete Clifford vector. It does not replace $V(F)$ by a trace or assume pointwise positivity of $\mathcal M$.

The lower and upper bounds (13)–(14) imply, with $u=\sqrt t$,

$$
u^2+\sqrt6\,u-\frac{621}{2}\ge0,
\qquad
\boxed{
u\ge2\sqrt{78}-\frac{\sqrt6}{2},
\quad
t\ge\frac{627}{2}-12\sqrt{13}.
}
\tag{15}
$$

This lower endpoint exceeds $\kappa^2$. The function $(t-\kappa\sqrt t)/4$ is increasing for $t\ge\kappa^2/4$. Substituting the endpoint in (14) therefore proves

$$
\boxed{
\langle\psi,\mathcal M\psi\rangle
\ge\frac{659}{8}-19\sqrt{13}=\delta_*>0.
}
\tag{16}
$$

All steps hold for every normalized coherent vector in the complete ground space, including arbitrary center-Clifford coefficients. Thus they prove the operator-form inequality (1), not only a diagonal estimate in one selected basis. They also prove

$$
(FG)^*(FG)\ge\left(\frac{627}{2}-12\sqrt{13}\right)G,
\qquad
G\mathcal E_FG\le-4\delta_*G,
\tag{17}
$$

where the second statement uses the already established exact ground Ward compression $G\mathcal M G=-G\mathcal E_FG/4$.

## Scope

The calculation determines the sign of the previously unresolved cubic ground compression and of the actual child residual after its fixed coordinate, stress and frame subtraction. The constant scalar was supplied by the physical source calculation, so no unknown offset remains in (1).

Only the prior spatial moments below five and the batch-100 force domain are needed for this form sign. The separate [ground force domain](binary-ground-force-domain.md) uses a stronger decay result to establish full-output domains and a resolvent identity. Those stronger conclusions are not premises of the present proof.

For positive child eigenvalues $Q_\alpha\psi$ does not vanish. The left sides of (8) then retain their actual charge matrix elements, and (11) acquires the nonzero-energy term. Nothing here sets the ordinary positive-multiplet trace to zero or determines its sign. The complete [fifth-order normal form](binary-fifth-order-normal-form.md) is proved separately on its bounded-carrier child-Schwartz source class; the present ground form sign does not extend that remainder estimate to a ground-supported family. Global coupled channel dynamics and the original higher-rank positive point spectrum remain outside (1). In particular a strictly positive ground-channel coefficient alone is neither a complete higher-rank binding theorem nor an absence theorem.
