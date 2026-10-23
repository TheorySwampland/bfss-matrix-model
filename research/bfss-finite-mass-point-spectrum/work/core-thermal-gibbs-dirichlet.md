# Exact scalar Gibbs diffusion and the one-gap limitation

**Batch 84 update.** The [Gibbs innovation theorem](core-thermal-gibbs-innovation.md) supplies an exact weighted Dirichlet identity and caloric-amplitude equation. Its actual prefix density is Gaussian, while the mean-kernel density entering the spatial metric need not be. The [replica curvature comparison](core-thermal-gibbs-curvature.md) makes the remaining killed-boundary cost explicit, and the [graph theorem](core-thermal-gibbs-graph.md) distinguishes local stochastic noise from terminal suppression. Its absolute-overlap floor limits that comparison quantity; neither it nor the local noise bounds determine the true integrated heat-decay rate.

## Result

The actual scalar-weighted killed loop has an exact reversible diffusion representation after a scalar ground-state transform. In that representation, the full fermion problem is a positive matrix potential plus the weighted diffusion Dirichlet form. This retains the endpoint Fock trace and every soft mode. It supplies a direct variational formulation of the spatial cost omitted by instantaneous scalarization.

A single scalar Poincaré gap does not supply the needed extensive native-time rate. On each connected component of the actual gauge-invariant scalar well, coordinate tests force that gap to be at most $9/(dr_0^2)$. The sharp certificate using only this gap, the mean matrix potential, and its bounds can consequently pay at most a fixed thermal entropy debit plus $9t/r_0^2$ in the heat exponent. The scalar well instead has a positive exponent of order $td$. This is a limitation of the specified information, not an upper bound on the actual matrix energy shift or stochastic chronological entropy.

This batch-83 derivation is independent of a Haar rotation assumption or an assertion that physical sources capture the well. The accepted batch-82 entropy and polar-loss results are unchanged.

## Exact scalar transform

Fix a rank, a heat parameter $\beta=td>0$, and a bounded connected component $D$ of the [actual scalar well](core-scalar-balance-well.md). The following transform also applies to any bounded connected domain on which the stated coefficients are bounded. Freeze $\beta$ as a parameter in all operators below. Write

$$
\begin{aligned}
d&=N^2-1,\qquad h=d^{-1},\qquad n=9d,\\
F_\beta(y)&=\log\operatorname{Tr}_{\mathcal F}e^{-2\beta\Phi(y)},\\
V_\beta&=2U-\beta^{-1}F_\beta,\qquad
L_\beta=-h^2\Delta_D+V_\beta,\\
W_\beta&=2\Phi+\beta^{-1}F_\beta I,\qquad
\mathscr H_D=L_\beta\otimes I+W_\beta.
\end{aligned}
\tag{1}
$$

The last identity is an operator identity. If $G=-\min\sigma(\Phi)=\max\sigma(\Phi)$, the complete Fock partition gives

$$
W_\beta\ge0,\qquad
\rho_\beta(y):=\min\sigma W_\beta(y)
=\frac{F_\beta(y)}{\beta}-2G(y),
\qquad
0\le\rho_\beta(y)\le\frac{8\log2}{t}.
\tag{2}
$$

Indeed the full fermion dimension is $2^{8d}$ and $e^{2\beta G}\le e^{F_\beta}\le2^{8d}e^{2\beta G}$. Thus even the pointwise thermal floor is retained rather than silently removed.

Let $\phi_\beta>0$ be the normalized scalar Dirichlet ground state of $L_\beta$, with ground energy $e_\beta$, and set $d\mu_\beta=\phi_\beta^2\,dy$. The map $f\mapsto\phi_\beta f$ is unitary from $L^2(\mu_\beta)$ to $L^2(D,dy)$. The ground-state equation and one integration by parts give

$$
\begin{aligned}
A_\beta&=\phi_\beta^{-1}(L_\beta-e_\beta)\phi_\beta
=-h^2\mu_\beta^{-1}\operatorname{div}(\mu_\beta\nabla),\\
K_\beta&=\phi_\beta^{-1}(\mathscr H_D-e_\beta)\phi_\beta
=A_\beta\otimes I+W_\beta,\\
\langle f,K_\beta f\rangle_{\mu_\beta}
&=\int_D\left[h^2\|\nabla f\|^2+
\langle f,W_\beta f\rangle_{\mathcal F}\right]d\mu_\beta.
\end{aligned}
\tag{3}
$$

The form is initially verified for compactly supported smooth fields and then closed. Equivalently, its domain consists of fields for which $\phi_\beta f$ belongs to the original Dirichlet form domain. No boundary value or differentiability of a fermion eigenvector is assumed.

In particular, the exact matrix ground-energy shift is

$$
\boxed{
\eta_\beta:=\inf\sigma(\mathscr H_D)-e_\beta
=\inf_{\int\|f\|^2d\mu_\beta=1}
\int_D\left[h^2\|\nabla f\|^2+
\langle f,W_\beta f\rangle\right]d\mu_\beta.
}
\tag{4}
$$

This field takes values in the entire finite Fock space. Equation (4) does not replace it by an instantaneous eigensea, and does not identify it with a scalar trial.

## The actual weighted loop and endpoint trace

Let $k_\tau^\beta(x,y)$ be the killed kernel of $e^{-\tau L_\beta}$, with $\beta$ still frozen. The transformed scalar Markov kernel, relative to $\mu_\beta$, is

$$
p_\tau^\beta(x,y)=
\frac{e^{\tau e_\beta}k_\tau^\beta(x,y)}
{\phi_\beta(x)\phi_\beta(y)}.
\tag{5}
$$

It is conservative because $L_\beta\phi_\beta=e_\beta\phi_\beta$. Its generator is $-A_\beta=h^2\Delta+2h^2\nabla\log\phi_\beta\cdot\nabla$, interpreted through the closed form when necessary.

Take its loop law of duration $\beta$, with endpoint density

$$
\frac{p_\beta^\beta(x,x)\,d\mu_\beta(x)}
{\operatorname{Tr}_{L^2(\mu_\beta)}e^{-\beta A_\beta}},
\tag{6}
$$

and, conditional on $x$, the corresponding diffusion bridge from $x$ back to $x$. The $\phi_\beta$ factors in a product of kernels telescope. Consequently this is exactly the original killed scalar Gibbs loop with potential $V_\beta$, including its endpoint integration. It is not an approximation by a typical unconstrained diffusion.

The complete matrix Feynman–Kac representation and (3) therefore give

$$
\boxed{
\begin{aligned}
\frac{\operatorname{Tr}e^{-\beta\mathscr H_D}}
{\operatorname{Tr}e^{-\beta L_\beta}}
&=
\frac{\operatorname{Tr}_{L^2(\mu_\beta)\otimes\mathcal F}
e^{-\beta K_\beta}}
{\operatorname{Tr}_{L^2(\mu_\beta)}e^{-\beta A_\beta}}\\
&=
\mathbb E_{\mathbb Q_\beta}
\operatorname{Tr}_{\mathcal F}
\mathcal T\exp\left[-\int_0^\beta W_\beta(Y_\tau)\,d\tau\right].
\end{aligned}
}
\tag{7}
$$

Here $\mathbb Q_\beta$ is the positive scalar loop law just defined. The chronological matrix trace inside the expectation need not itself be positive; its complete expectation is the positive heat-trace ratio. Thus it must not be used as a classical probability density without additional justification. The [conditional midpoint Gram identity](core-thermal-gibbs-midpoint.md) gives a positive endpoint representation without discarding this matrix information.

In native time $\tau=ds$, the scalar diffusion generator and matrix killing in (7) are

$$
\frac1d\Delta+\frac2d\nabla\log\phi_\beta\cdot\nabla,
\qquad dW_\beta,
\qquad 0\le s\le t.
\tag{8}
$$

Its bridge additionally has the appropriate endpoint Doob drift. Equation (8) identifies the reversible underlying process; it is not permission to omit the bridge drift. Both the killing and the original scalar weight are already present in (7).

## A sharp estimate from one scalar gap

Let $\lambda_\beta$ be the scalar spectral gap of $A_\beta$, equivalently the best constant in

$$
h^2\int|\nabla f|^2d\mu_\beta
\ge\lambda_\beta
\int|f-\mu_\beta f|^2d\mu_\beta.
\tag{9}
$$

Write $P$ for the orthogonal projection onto constant Fock-valued fields. Suppose, for the moment, that

$$
0\le W\le MI,\qquad PWP=wP,\qquad 0\le w\le M,
\qquad A\ge\lambda(I-P).
\tag{10}
$$

Then the weighted matrix operator has the explicit lower bound

$$
\boxed{
A+W\ge
\gamma(\lambda,w,M)I,\qquad
\gamma(\lambda,w,M)=
\frac{\lambda+M-\sqrt{(\lambda+M)^2-4\lambda w}}2.
}
\tag{11}
$$

The formula is taken by continuity when a parameter vanishes.

Here is a direct proof. For $0\le z<\lambda$, the scalar convex chord bound on $[0,M]$, followed by functional calculus, gives

$$
P(\lambda+W-z)^{-1}P
\le
\left[
\frac{1-w/M}{\lambda-z}
+\frac{w/M}{\lambda+M-z}
\right]P.
\tag{12}
$$

Multiplying the bracket by $\lambda$ makes it at most one precisely when $z^2-(\lambda+M)z+\lambda w\ge0$. For $z$ below the smaller root in (11), the inequality $\lambda P(\lambda+W-z)^{-1}P\le P$ is equivalent to $\lambda+W-z\ge\lambda P$: conjugate by the positive square root of $\lambda+W-z$. Hence $\lambda(I-P)+W\ge zI$. Letting $z$ approach the root proves (11). This is a form argument and remains valid for the diffusion operator.

The estimate is sharp if only the data in (10) are retained. On a two-state probability space with probabilities $p=w/M$ and $1-p$, take $A=\lambda(I-P)$ and the scalar multiplication potential $W=M$ on the first state and zero on the second. In an orthonormal basis the resulting matrix is

$$
\begin{pmatrix}
M+\lambda(1-p)&-\lambda\sqrt{p(1-p)}\\
-\lambda\sqrt{p(1-p)}&\lambda p
\end{pmatrix}.
\tag{13}
$$

Its trace is $\lambda+M$, its determinant is $\lambda w$, and its smaller eigenvalue is exactly (11). Tensoring with any finite auxiliary space preserves $PWP=wP$. This two-state model is not a BFSS realization; it proves the limitation of a bound based only on the listed scalar-gap and mean-potential data.

## Actual well mean and gap

Every connected component of the scalar well is invariant under the connected gauge group: a continuous gauge orbit cannot leave the component that contains its starting point. The scalar potential is gauge invariant, and the positive scalar ground state on a connected component is unique. Hence $\mu_\beta$ is gauge invariant. Each $\mu_\beta y_i$ is a traceless matrix commuting with every gauge transformation, and must vanish. Since $\Phi$ is linear,

$$
\boxed{
\int y\,d\mu_\beta=0,\qquad
PW_\beta P=w_\beta P,\qquad
w_\beta=\int\frac{F_\beta}{\beta}\,d\mu_\beta.
}
\tag{14}
$$

No evenness or connectedness of the entire well is needed. The construction is applied component by component, as is the original Dirichlet operator.

If the well uses $\big||y|^2-3\big|<\epsilon$ and $|U-4|<\epsilon$, its negative-offset gate $G-2U>1/8$ gives

$$
w_\beta\ge2\int G\,d\mu_\beta
>16+\frac14-4\epsilon.
\tag{15}
$$

Thus the mean positive matrix potential is genuinely of order one. It is not made small by the original scalar ground-state weighting. Also, on a radius cap $|y|\le R$,

$$
\|W_\beta\|
\le M_\beta:=16\sqrt2R+\frac{8\log2}{t},
\tag{16}
$$

using $G\le4\sqrt2R$ and (2).

However, every coordinate $y_j$ is an admissible mean-zero test in (9). Its weighted gradient energy is exactly $h^2$. At least one coordinate has variance at least $\int|y|^2d\mu_\beta/(9d)$. Therefore

$$
\boxed{
\lambda_\beta
\le\frac{9}{d\int|y|^2d\mu_\beta}
\le\frac{9}{dr_0^2}.
}
\tag{17}
$$

This is an actual weighted-measure bound, independent of the unknown detailed scalar ground state. The coordinate fields are admissible because $y_j\phi_\beta$ belongs to the Dirichlet form domain. It is enough that the support lies in the stated annulus. The bound concerns the complete Cartesian scalar reference in (7); a scalar form restricted to gauge-invariant functions would require a separate gap estimate.

## The thermal floor and the remaining rate

Retain the exact uniform thermal floor

$$
c_\beta=\operatorname*{ess\,inf}_{y\in D}\rho_\beta(y),
\qquad
0\le c_\beta\le\frac{8\log2}{t}.
\tag{18}
$$

Apply (11) to $W_\beta-c_\beta I$. The resulting actual lower certificate for (4) is

$$
\boxed{
\eta_\beta\ge
C_\beta:=
c_\beta+
\gamma(\lambda_\beta,w_\beta-c_\beta,M_\beta-c_\beta).
}
\tag{19}
$$

At fixed finite temperature this includes a potentially useful positive pointwise floor. The smaller root always satisfies $0\le\gamma(\lambda,w,M)\le\lambda$. Equations (17)–(19) consequently bound the *certificate*, not the true shift:

$$
\boxed{
C_\beta\le\frac{8\log2}{t}+\frac{9}{dr_0^2},
\qquad
\beta C_\beta\le8d\log2+\frac{9t}{r_0^2}.
}
\tag{20}
$$

The first term in the heat exponent is a fixed fermion entropy debit. The transport correction from the one scalar gap is only of order $t$. For fixed sufficiently large $t$ and increasing rank, this cannot pay the scalar-well exponent $5td/4$. In particular, after removing the time-independent entropy debit, this method has no positive rank-uniform coefficient of $td$.

Equation (19) is an energy-shift certificate, not by itself a complete trace comparison: the excited scalar and matrix spectra still contribute to (7). It would be unjustified to multiply the scalar trace by $e^{-\beta C_\beta}$ solely from a ground-energy bound. The limitation (20) already occurs before that additional heat-trace issue.

The exact representation (3)–(8) leaves a useful target. A successful argument must retain more than a single scalar Poincaré number and the averaged matrix potential. It can use the simultaneous directional gradients of the full Fock field, the force commutator geometry, or the conditional operator alignment in the midpoint identity. None of those quantities is captured by the sharp two-state reduction (13). The result does not obstruct the positive linear-time stochastic entropy already proved in [the commutator note](core-thermal-commutator-rate.md), nor place an upper bound on its true rate.

The [actual-density Bures calibration](core-thermal-bures-calibration.md) develops such direction-resolved information with an explicit local trace-distance debit. Its thermal Gaussian floor applies to an arbitrary actual source only after paying that debit. In particular, low conditional source rank can force large trace distance from the full thermal state; this note makes no thermal-tracking assumption.

## Provenance

The own-unit ENTRY was reread in full. Accepted inputs are the actual scalar well, full-Fock partition and normalization, bounded-domain heat representation, and the published chronological entropy construction. The exact scalar ground-state loop transform, weighted matrix variational representation, sharp one-gap coefficient, actual gauge-invariant coordinate-gap bound, and its thermal-floor limitation are derived here. No independent review, old-result rerun, external premise, numerical certificate, other research unit, forum, partner material, AGENTS2.md, old-file edit, shared metadata edit or commit was used. The original increasing-rank spectral question remains unresolved.
