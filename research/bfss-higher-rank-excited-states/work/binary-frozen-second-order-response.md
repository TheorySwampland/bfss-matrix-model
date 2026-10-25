# Binary frozen second-order response

Date: 2026-10-25. Batch: 104. The [entry](../ENTRY.md) was reread fully. The actual ground-reduced zero inverse and frozen force confinement give a quantitative lower bound on the frozen complementary spectrum. The complete Schur susceptibility then converges to the actual zero-energy susceptibility, with a strict power rate. Consequently every ground-derived frozen level has a strictly negative second-order shift, including within a degenerate ground-compression eigenspace. The frozen ground leakage is small uniformly for all times with every power below $3/4$.

These are statements about the globally defined frozen family $K_\lambda=H_2+\lambda\mathcal M$. The parent physical source expansion remains local and has its own reconstruction remainder. No second-order parent coefficient, physical eigenvalue or adiabatic gap is inferred. The new deductions await independent review.

The inputs are the [frozen force spectrum](binary-frozen-force-spectrum.md), the [actual threshold response](binary-ground-threshold-response.md), its [cutoff multiplier domain](binary-response-force-domain.md), and the [ground tail criterion](su2-ground-force-valley-response.md). Their preceding calculations are not repeated.

## Form and source

Use the complete physical SU(2) Hilbert space, with any finite center Clifford spectator. Write
$$
H=H_2\ge0,\qquad G=\mathbf1_{\{0\}}(H),\qquad Q=1-G,
\qquad \rho=\langle B\rangle,
\qquad \mathcal M=\tfrac14(|\nabla U|^2+V_F(\nabla U)).
\tag{FSR1}
$$
The finite ground space lies in $D(\mathcal M)$. Put
$$
A_0=G\mathcal MG,\qquad S=Q\mathcal MG,
\qquad \mathcal X=(H_Q^{-1/2}S)^*(H_Q^{-1/2}S),
\qquad H_Q=H|_{Q\mathcal H}.
\tag{FSR2}
$$
The inverse square root in (FSR2) has its actual spectral domain; the preceding threshold theorem gives its bounded action on this finite source. The matrix $\mathcal X$ is finite and positive semidefinite. Its definition does not require $H_Q^{-1}S$ to be a Hilbert-space vector.

The frozen family is the closed form sum on
$D(H^{1/2})\cap D(|\nabla U|)$. Use the established constants
$$
\mathcal M\ge-c_*I,\qquad c_*=32/3,
\qquad N=\mathcal M+cI\ge I+\tfrac18|\nabla U|^2,
\qquad c=67/3.
\tag{FSR3}
$$
Ground subtraction preserves this common form domain. Let $D_\lambda$ be the actual form compression of $K_\lambda$ to $Q\mathcal H$, and write $d_\lambda=\inf\sigma(D_\lambda)$. This compression retains the entire positive point and continuous child space.

## Quantitative complementary gap

For every $s>1$, the actual ground-reduced zero resolvent is bounded after multiplication by $\rho^{-s}$ on both sides. The positive point component is included using its established gap. Positivity on the negative real axis and monotone convergence give
$$
\|H_Q^{-1/2}Q\rho^{-s}\|^2
=\|\rho^{-s}QH_Q^{-1}Q\rho^{-s}\|<\infty.
$$
Taking the adjoint and applying it to $H^{1/2}v$ proves the reduced weighted form inequality
$$
\boxed{\|\rho^{-s}v\|^2\le C_s q_H[v],
\qquad v\in QD(H^{1/2}),\quad s>1.}
\tag{FSR4}
$$
This is a consequence of the actual zero inverse, not an ambient kinetic Hardy bound. It would be false on the nonzero ground space before that space is removed.

The force confinement at parameter one gives
$$
\|\rho v\|^2\le C\bigl(q_{H+N}[v]+\|v\|^2\bigr).
$$
For $0<\lambda\le1$ define the positive shifted energy
$\mathcal E_\lambda[v]=q_{K_\lambda}[v]+c\lambda\|v\|^2
=q_H[v]+\lambda q_N[v]$. Then
$$
\|\rho^{-s}v\|^2\le C_s\mathcal E_\lambda[v],
\qquad
\|\rho v\|^2\le C\lambda^{-1}\mathcal E_\lambda[v].
\tag{FSR5}
$$
The second inequality uses $H+N\le\lambda^{-1}H+N$ as forms and $N\ge I$ to absorb the norm. Both estimates apply to the same complete physical vector $v\perp G$.

For $\|v\|=1$, weighted Hölder interpolation gives
$$
1\le
\|\rho^{-s}v\|^{2/(s+1)}
\|\rho v\|^{2s/(s+1)}
\le C_s\mathcal E_\lambda[v]\lambda^{-s/(s+1)}.
$$
Consequently, with $\alpha=s/(s+1)$,
$$
\boxed{
d_\lambda\ge c_s\lambda^\alpha
\quad\text{for all sufficiently small }\lambda,
\qquad \tfrac12<\alpha<1.
}
\tag{FSR6}
$$
The term $-c\lambda$ was absorbed because $\alpha<1$. The constant and smallness threshold depend on the strict exponent. In particular, min--max with the codimension-$d$ space $G^\perp$ gives $e_{d+1}(\lambda)\ge d_\lambda$, where $d=\operatorname{rank}G$. Together with the preceding actual trials,
$$
c_s\lambda^{s/(s+1)}
\le e_{d+1}(\lambda)\le C\lambda^{2/5}.
\tag{FSR7}
$$
No endpoint $s=1$ or matching power is asserted. At $\lambda=m^{-5}$ these bounds still do not put the complementary gap above the outer kinetic scale $m^{-2}$.

## Complete Schur susceptibility

Fix a constant $C_0>\|A_0\|+1$. For real $|E|\le C_0\lambda$, let
$$
T_\lambda(E)=D_\lambda-E,
\qquad
\mathcal X_\lambda(E)=S^*T_\lambda(E)^{-1}S.
\tag{FSR8}
$$
The inverse is positive for sufficiently small $\lambda$ by (FSR6). On the common complementary form domain,
$$
T_\lambda(E)\ge H_Q-(c_*+C_0)\lambda,
\qquad T_\lambda(E)\ge d_\lambda-C_0\lambda.
$$
Take a convex combination with
$\theta_\lambda=(c_*+C_0)\lambda/(d_\lambda+c_*\lambda)$.
Its constant term cancels exactly, giving
$$
\boxed{
T_\lambda(E)\ge(1-\theta_\lambda)H_Q,
\qquad
0\le\theta_\lambda\le C_s\lambda^{1/(s+1)}.
}
\tag{FSR9}
$$
The variational formula for a positive inverse now yields the upper matrix bound
$$
0\le\mathcal X_\lambda(E)
\le(1-\theta_\lambda)^{-1}\mathcal X.
\tag{FSR10}
$$
It is essential that this comparison is with the complete $D_\lambda$, including $Q\mathcal MQ$. The estimate is not a perturbation series around a bounded $H_Q^{-1}$.

For a quantitative lower bound take the actual cutoff response
$Y_\kappa=Y_{\kappa,\kappa^{-1}}$ from the multiplier-domain theorem. Choose
$$
0<\nu<1/2,\qquad
0<\delta<\min\{1/4,1/2-\nu\}.
$$
That theorem and the threshold modulus give
$$
\begin{aligned}
\|Y_\kappa\|&\le C\kappa^{-(1-\nu)/2},
&\|HY_\kappa-S\|&\le C\kappa^{(1+\nu)/2},\\
\|S^*Y_\kappa-\mathcal X\|&\le C\kappa^\nu,
&Y_\kappa^*NY_\kappa&\le C\kappa^{-2-2\delta}G.
\end{aligned}
\tag{FSR11}
$$
For the third bound, compare with $X_\kappa=(H+\kappa)^{-1}S$: the cutoff difference costs $\kappa^{1/2-\delta}$, which is smaller than $\kappa^\nu$. The last bound uses the established positive-part multiplier estimate and the bounded negative part of $\mathcal M$, together with the displayed norm of $Y_\kappa$.

All these trial vectors belong to $Q(D(H)\cap D(\mathcal M))$. Define their zero-energy variational matrix
$Z_\kappa=S^*Y_\kappa+Y_\kappa^*S-Y_\kappa^*HY_\kappa$.
Writing $HY_\kappa=S+r_\kappa$ in (FSR11) proves
$$
0\le\mathcal X-Z_\kappa\le C\kappa^\nu G.
\tag{FSR12}
$$
Its positivity is the zero-energy variational principle, equivalently the square
$(H^{1/2}Y_\kappa-H_Q^{-1/2}S)^*
(H^{1/2}Y_\kappa-H_Q^{-1/2}S)$.
This is a square in the ordinary Hilbert space after one half-power; no full inverse vector was inserted.

Testing the variational formula for $T_\lambda(E)^{-1}$ with $Y_\kappa$ now gives, uniformly in the whole energy window,
$$
\mathcal X_\lambda(E)
\ge\mathcal X-C\left(\kappa^\nu
+\lambda\kappa^{-2-2\delta}\right)G.
\tag{FSR13}
$$
The term involving $E\|Y_\kappa\|^2$ is also bounded by the displayed second error. Set
$\kappa=\lambda^{1/(2+2\delta+\nu)}$.
Combining (FSR10) and (FSR13), and choosing $s$ close enough to one for the upper error, proves
$$
\boxed{
\sup_{|E|\le C_0\lambda}
\|\mathcal X_\lambda(E)-\mathcal X\|
\le C_\eta\lambda^\eta,
\qquad 0<\eta<1/5.
}
\tag{FSR14}
$$
Indeed $\nu/(2+2\delta+\nu)$ approaches $1/5$ as $\nu\uparrow1/2$ and $\delta\downarrow0$ under the preceding strict conditions. No endpoint is used.

## Second-order frozen level

Since $\mathcal MG\in L^2$, the off-diagonal blocks of the closed form family extend boundedly. Relative to $G\oplus Q$, its actual operator is
$$
K_\lambda=
\begin{pmatrix}
\lambda A_0&\lambda S^*\\
\lambda S&D_\lambda
\end{pmatrix},
\qquad D(K_\lambda)=G\mathcal H\oplus D(D_\lambda).
\tag{FSR15}
$$
This follows from the closed diagonal form plus the displayed bounded off-diagonal form. Hence for $|E|\le C_0\lambda$ the exact finite Schur matrix is
$$
\mathcal F_\lambda(E)
=\lambda A_0-EG-\lambda^2\mathcal X_\lambda(E).
\tag{FSR16}
$$
The complementary block is positive. Completing its form square shows that the number of eigenvalues of $K_\lambda$ below $E$ equals the negative index of (FSR16). Thus (FSR14), applied on both sides of each finite eigenvalue, gives
$$
\boxed{
\left|e_j(\lambda)
-\operatorname{eig}_j(\lambda A_0-\lambda^2\mathcal X)\right|
\le C_\eta\lambda^{2+\eta},
\qquad 1\le j\le d,\quad 0<\eta<1/5.
}
\tag{FSR17}
$$
Here both finite lists are ordered increasingly, with multiplicity. The preceding ground-cluster theorem locates exactly these $d$ levels in the energy window; the positive complementary lower bound prevents additional levels there.

Let $E_\mu$ be a full eigenspace projection of $A_0$, and let $x_{\mu,k}$ be the eigenvalues of $E_\mu\mathcal X E_\mu$ on that space. The usual finite-matrix reduction can be seen directly by completing the other $A_0$ blocks, whose fixed distinct eigenvalues have nonzero differences. Their contribution to $A_0-\lambda\mathcal X$ is $O(\lambda^2)$, hence $O(\lambda^3)$ before the scaling in (FSR17). The levels issuing from $\mu$ therefore satisfy
$$
e_{\mu,k}(\lambda)
=\lambda\mu-\lambda^2x_{\mu,k}
+O_\eta(\lambda^{2+\eta}).
\tag{FSR18}
$$
Inside a repeated $\mu$ the ordering is the ordering of the numbers $-x_{\mu,k}$.

Each $x_{\mu,k}$ is strictly positive. If $g\in E_\mu G$ and $\langle g,\mathcal Xg\rangle=0$, injectivity of $H_Q^{-1/2}$ on its domain gives $Sg=0$. Thus $\mathcal Mg=A_0g=\mu g$. The actual polynomial multiplication operator $\mathcal M$ has no nonzero $L^2$ eigenvector, as established in the threshold-response note by its nonzero determinant polynomial. Therefore $g=0$. Finite dimension proves
$$
\boxed{E_\mu\mathcal X E_\mu>0
\quad\text{on every nonzero }E_\mu G.}
\tag{FSR19}
$$
This does not assert that $\mathcal X$ is positive definite on the whole ground space: a vector in its kernel need not be an $A_0$ eigenvector. It proves a strict downward second-order shift for every individual ground-derived frozen level. In particular,
$$
\sum_{j=1}^d e_j(\lambda)
=\lambda\operatorname{Tr}_G A_0
-\lambda^2\operatorname{Tr}_G\mathcal X
+O_\eta(\lambda^{2+\eta}),
\qquad \operatorname{Tr}_G\mathcal X>0\quad(d>0).
\tag{FSR20}
$$
The positive leading order is unchanged. If $G=0$, the ground-level statements are empty and only the complementary gap statements apply.

## Quantitative all-time leakage

Let $\Pi_\lambda$ be the actual low cluster projection, and let $u=g+p$ be one of its normalized eigenvectors. The complete complementary equation from (FSR15) gives
$$
p=-\lambda T_\lambda(E)^{-1}Sg,
\qquad
\|p\|^2
\le\frac{\lambda^2}{d_\lambda-E}
\langle g,\mathcal X_\lambda(E)g\rangle
\le C_s\lambda^{2-s/(s+1)}.
\tag{FSR21}
$$
Taking a finite orthonormal eigenbasis and using equality of the ground and cluster ranks proves
$$
\boxed{
\|\Pi_\lambda-G\|\le C_r\lambda^r,
\qquad
\sup_{t\in\mathbb R}\|(1-G)e^{-itK_\lambda}G\|
\le2C_r\lambda^r,
\qquad 0<r<3/4.
}
\tag{FSR22}
$$
The second estimate splits the initial ground vector into its two invariant $\Pi_\lambda$ components. It is a uniform all-time leakage estimate, not an all-time approximation to the particular phase generated by $A_0$ or by a truncated energy expansion.

Combining (FSR22) with the already uniform all-time first spatial moment yields
$\|\rho^\sigma Qe^{-itK_\lambda}G\|\le C\lambda^{r(1-\sigma)}$ for $0\le\sigma<1$. The ordinary physical form identity, together with $q_H[e^{-itK_\lambda}G]\le C\lambda$, gives
$$
\sup_t\left(\|\nabla Qe^{-itK_\lambda}G\|
+\|\sqrt U\,Qe^{-itK_\lambda}G\|\right)
\le C_r\lambda^{r/2},\qquad 0<r<3/4.
\tag{FSR23}
$$
No higher weighted derivative bound for the parent graph is added by this interpolation.

## Response vector and tail

The variational argument also controls the actual response after one half-power. For $w_\lambda(E)=T_\lambda(E)^{-1}S$, completing the $T_\lambda(E)$ square around the trial $Y_\kappa$ in (FSR13) gives
$$
\|T_\lambda(E)^{1/2}(w_\lambda(E)-Y_\kappa)\|^2
\le C\bigl(\lambda^{1/(s+1)}+\kappa^\nu
+\lambda\kappa^{-2-2\delta}\bigr).
$$
Use (FSR9), (FSR12) and the same parameter choice to obtain
$$
\boxed{
\sup_{|E|\le C_0\lambda}
\|H^{1/2}w_\lambda(E)-H_Q^{-1/2}S\|
\le C_\eta\lambda^{\eta/2},
\qquad 0<\eta<1/5.
}
\tag{FSR24}
$$
The unweighted response $w_\lambda$ need not converge in $L^2$. For a compact smooth physical test $\varphi$, its ground subtraction $Q\varphi$ has sufficient spatial weights to lie in $D(H_Q^{-1/2})$, by the same weighted zero inverse and the accepted ground tails. Therefore
$$
\langle\varphi,w_\lambda(E)g\rangle
=\langle H_Q^{-1/2}Q\varphi,H^{1/2}w_\lambda(E)g\rangle
\longrightarrow\langle\varphi,u_0(g)\rangle,
\tag{FSR25}
$$
where $u_0(g)$ is the actual weighted zero response to $Sg$. Identification follows also by inserting $(H+\kappa)^{-1}Sg$ and taking its known weighted zero limit.

If the ground amplitude $\mathsf A g$ from the tail theorem is nonzero, that limit is not in $L^2$. A bounded $L^2$ subsequence of $w_\lambda(E)g$ would have a weak limit equal to (FSR25), a contradiction. Hence
$$
\mathsf A g\ne0
\quad\Longrightarrow\quad
\|w_\lambda(E)g\|\longrightarrow\infty
\quad\text{uniformly along any }|E|\le C_0\lambda.
\tag{FSR26}
$$
The same conclusion holds for $g_\lambda\to g$ because (FSR24) is a finite-source operator bound. In particular, along normalized low eigenvectors with $Gu_\lambda\to g$ and $\mathsf A g\ne0$, (FSR21) gives $\|Qu_\lambda\|/\lambda\to\infty$. Thus a regular second-order energy expansion can coexist with failure of an $L^2$ first derivative of the corresponding eigenvector. Nonvanishing of $\mathsf A$ is not assumed or proved here.

## Physical limit

For $\lambda=m^{-5}$ the second-order frozen correction is of order $m^{-10}$, whereas the accepted physical one-time ground comparison supplies only $o(m^{-\gamma})$ for every $\gamma<91/16$. That available remainder bound is much larger than $m^{-10}$. Equations (FSR17)--(FSR20) consequently do not identify an order-ten coefficient of the parent Hamiltonian.

Likewise the cutoff response used to optimize (FSR14) has spatial scale $K=\kappa^{-1}=\lambda^{-1/(2+2\delta+\nu)}$, asymptotically approaching $m^2$ in the binary substitution. It is a valid global frozen trial and is outside the established sublinear physical cone. The complete frozen complementary gap and leakage estimates cannot be applied to the actual parent without controlling that cone and the moving reconstruction.

The advances are a quantitative complementary spectral bound, a complete second-order susceptibility limit, strict downward shifts of the frozen ground-derived levels, and all-time quantitative frozen leakage. The original higher-rank positive-point-spectrum assertion remains unresolved.
