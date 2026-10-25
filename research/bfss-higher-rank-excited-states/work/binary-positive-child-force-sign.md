# Binary positive child force sign

Date: 2026-10-25. Batch: 102. The [entry](../ENTRY.md) was read fully. Every actual physical SU(2) positive eigenspace has the high-energy residual bound

$$
\boxed{
P_\lambda\mathcal M P_\lambda
\ge
\frac{2}{27}\lambda^{3/4}\bigl(\lambda^{3/4}-24\bigr)P_\lambda,
\qquad \lambda\ge12^{4/3}.
}
\tag{1}
$$

In particular the complete matrix is strictly positive for $\lambda>24^{4/3}$, uniformly over every ordinary label, superspin label, multiplicity and coherent vector at that eigenvalue. The argument keeps the kinetic and potential parts of every real supercharge. Their norm inequality and the actual virial identity imply $\langle U\rangle\ge\lambda/9$; the established force inequality then gives (1). The same method gives an explicit long-time average bound on a finite coherent point window, with all cross-energy entries retained and no spectral-gap denominator. This is a new spectral compression bound for the actual residual, whose multiplication operator has negative values. It is not an instantaneous sign claim for a coherent sum of different energies or a sign claim for a higher-rank Hamiltonian. These deductions await independent review.

## Convention and domain

The [complete fifth-order normal form](binary-fifth-order-normal-form.md) leaves

$$
L+m^{-5}\mathcal M+O_{\rm source}(R^{-6}),
\qquad
\mathcal M=\frac14\bigl(|F|^2+V_F(F)\bigr),
\qquad F=\nabla U,
\tag{2}
$$

after the specified unitary removals. The [actual scalar assembly](binary-constant-scalar-assembly.md) gives $c_0=105/4$, so no unknown constant remains in (2). The source meaning of the remainder is the one in the normal-form note. No energy-uniform remainder estimate is added here.

Use the physical child Hamiltonian and full neutral Clifford carrier

$$
H_2=T+U+V_F,
\qquad T=\frac12\sum_{i,a}p_{ia}^2,
\qquad U=\sum_{i<j}|B_i\times B_j|^2.
\tag{3}
$$

All three child colors and all nine spatial directions remain; the complete center Clifford module is a spectator. With $\{\eta_\alpha^a,\eta_\beta^b\}=\delta_{ab}\delta_{\alpha\beta}$ and $\Gamma^{ij}=[\Gamma_i,\Gamma_j]/2$, split the actual Hermitian charge as

$$
\begin{aligned}
Q_\alpha&=K_\alpha+\mathcal P_\alpha,\\
K_\alpha&=\sum_{i,a,\beta}(\Gamma_i)_{\alpha\beta}\eta_\beta^ap_{ia},\\
\mathcal P_\alpha
&=-\frac{s\sqrt2}{2}\sum_{i,j,a,b,c,\beta}
\varepsilon_{abc}B_i^bB_j^c
(\Gamma^{ij})_{\alpha\beta}\eta_\beta^a,
\qquad s=\pm1.
\end{aligned}
\tag{4}
$$

The input convention is $s=-1$ and the globally equivalent fast-calculation convention is $s=+1$, as in the [force Ward note](binary-force-supercharge-ward.md). The proof of `lem:form`, equations `eq:supercharges` and `eq:form`, in the authorized [SU(2) manuscript](../input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex), version 2026-10-05 at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`, gives on the physical Schwartz core

$$
\boxed{
\frac1{16}\sum_\alpha K_\alpha^2=T,
\qquad
\frac1{16}\sum_\alpha\mathcal P_\alpha^2=U,
\qquad
\frac1{16}\sum_\alpha\{K_\alpha,\mathcal P_\alpha\}=V_F.
}
\tag{5}
$$

These follow from the sixteen-dimensional gamma traces and the full forty-eight-generator Clifford relation. In particular the first-order cross term vanishes only after the displayed spinor sum. Neither a frozen charge nor an individual projected charge replaces (4).

Let $P_\lambda$ be the entire physical eigenspace of $H_2$ at $\lambda>0$, tensored with the center carrier. The established [SU(2) positive eigenfunction decay](su2-positive-eigenfunction-decay.md), equations (1)–(4), supplies its finite dimension and Schwartz range without an angular restriction. This is the domain input used here. In particular every vector in its range has finite separate $T$, $U$ and $V_F$ expectations, lies in every polynomial multiplier and charge domain needed below, and admits the ordinary dilation differentiation. The same proof applies to any eigenspace for which this Schwartz premise is separately supplied. No assertion that the unweighted pieces are controlled by the general charge form domain is needed.

## Supercharge norm and virial

Fix a normalized, arbitrary coherent vector $\psi\in\operatorname{Ran}P_\lambda$, and put

$$
t=\langle\psi,T\psi\rangle,
\qquad u=\langle\psi,U\psi\rangle,
\qquad v=\langle\psi,V_F\psi\rangle.
$$

The three identities in (5) give

$$
t=\frac1{16}\sum_\alpha\|K_\alpha\psi\|^2,
\qquad
u=\frac1{16}\sum_\alpha\|\mathcal P_\alpha\psi\|^2,
\qquad
v=\frac2{16}\operatorname{Re}\sum_\alpha
\langle K_\alpha\psi,\mathcal P_\alpha\psi\rangle.
\tag{6}
$$

Thus Cauchy–Schwarz in the direct sum of all sixteen full-output Hilbert spaces proves

$$
\boxed{|v|\le2\sqrt{tu}.}
\tag{7}
$$

No intermediate projection occurs in (6), and $Q_\alpha\psi$ is not set to zero. On the physical eigenspace it has squared norm $\lambda$, as required by the actual charge algebra.

For clarity, the virial identity can be obtained without a formal domain commutator. Define the normalized physical Schwartz curve $\psi_a(B)=e^{27a/2}\psi(e^aB)$. Gauge invariance is preserved by this dilation. Homogeneity gives

$$
\langle\psi_a,H_2\psi_a\rangle
=e^{2a}t+e^{-4a}u+e^{-a}v.
$$

At $a=0$ the derivative is zero, since $H_2\psi=\lambda\psi$ and the curve has constant norm. Consequently

$$
2t-4u-v=0,
\qquad t+u+v=\lambda,
\qquad
t=u+\frac\lambda3,
\quad v=\frac{2\lambda}3-2u.
\tag{8}
$$

Substitution into (7) gives

$$
\left(\frac\lambda3-u\right)^2
\le u\left(u+\frac\lambda3\right),
\qquad
\frac{\lambda^2}{9}\le\lambda u.
$$

As $\lambda>0$, this proves

$$
\boxed{
\langle U\rangle_\psi\ge\frac\lambda9,
\qquad
\langle T\rangle_\psi\ge\frac{4\lambda}{9}.
}
\tag{9}
$$

The inequality is uniform over coherent vectors, rather than only over a chosen eigenbasis or over the ordinary trace. Its proof uses actual positive-energy stationarity in addition to supersymmetry.

## Force growth and residual sign

The [sharp force and Yukawa bounds](binary-force-yukawa-bound.md), equations (9) and (13), state

$$
|F(B)|^2\ge8U(B)^{3/2},
\qquad
\|V_F(X)\|\le\kappa|X|,
\qquad \kappa=16\sqrt{2/3}.
\tag{10}
$$

The full Clifford norm is essential in the second bound. With $S=\|F\psi\|^2$, Jensen's inequality in the scalar probability density $\|\psi(B)\|^2dB$, followed by (9), gives

$$
\boxed{
S\ge8\langle U^{3/2}\rangle_\psi
\ge8u^{3/2}
\ge S_\lambda:=\frac8{27}\lambda^{3/2}.
}
\tag{11}
$$

The actual multiplier (2), its full Clifford norm and scalar Cauchy–Schwarz now imply

$$
\langle\mathcal M\rangle_\psi
\ge\frac14\left(S-\kappa\langle|F|\rangle_\psi\right)
\ge\frac14(S-\kappa\sqrt S).
\tag{12}
$$

The function $f(S)=(S-\kappa\sqrt S)/4$ decreases up to $S=\kappa^2/4=128/3$ and increases thereafter. Minimizing it subject to (11) proves the complete bound

$$
\boxed{
P_\lambda\mathcal M P_\lambda\ge b(\lambda)P_\lambda,
\qquad
b(\lambda)=
\begin{cases}
-32/3,&0<\lambda\le12^{4/3},\\[2mm]
\displaystyle\frac2{27}\lambda^{3/4}(\lambda^{3/4}-24),
&\lambda\ge12^{4/3}.
\end{cases}
}
\tag{13}
$$

The two branches coincide at $12^{4/3}$. In the second branch the coefficient is obtained from $S_\lambda/4=2\lambda^{3/2}/27$ and $\kappa\sqrt{S_\lambda}/4=16\lambda^{3/4}/9$. Thus (13) is strictly positive for $\lambda>24^{4/3}$ and obeys

$$
P_\lambda\mathcal M P_\lambda
\ge\frac1{27}\lambda^{3/2}P_\lambda
\qquad (\lambda\ge48^{4/3}).
\tag{14}
$$

These constants are explicit sufficient bounds, not claimed optimal spectral constants. The inequality in (13) holds as an entire Hermitian matrix because the preceding argument holds for every coherent vector in its range. No choice of a Clifford occupation or angular basis is made.

## Ordinary trace and remaining scope

For the complete positive charge multiplet, the ordinary trace satisfies

$$
\operatorname{Tr}(P_\lambda\mathcal M P_\lambda)
\ge b(\lambda)\operatorname{rank}P_\lambda.
\tag{15}
$$

This does not remove the charge term in the established [positive multiplet Ward identity](binary-force-supercharge-ward.md#positive-multiplet-trace). With its actual compressed operators $q_\alpha$, $y_\alpha$ and $E_\lambda$, that identity still reads

$$
\operatorname{Tr}(P_\lambda\mathcal M P_\lambda)
=\frac1{32}\sum_\alpha\operatorname{Tr}(q_\alpha y_\alpha)
-\frac14\operatorname{Tr}E_\lambda.
\tag{16}
$$

The new lower bound estimates the left side directly using (5)–(12); it does not replace the ordinary trace by a supertrace or assert $Q_\alpha\psi=0$. Both parities and every charge partner remain.

Only finitely many actual positive child eigenspaces lie at or below $24^{4/3}$, by the same SU(2) point-spectrum result used for the domain. Their residual signs remain undetermined by (13). The separately established [strict ground compression](binary-ground-cubic-ward.md) remains valid. Thus all but finitely many same-energy positive child blocks are now strictly positive, and their lower bounds grow at least as $\lambda^{3/2}$.

The actual operator on a point window also contains $P_\lambda\mathcal M P_\mu$ for $\lambda\ne\mu$. Those individual matrix elements are not bounded in sign here. The instantaneous compression to an interval of different energies remains undetermined. The following time average retains them.

## Coherent finite-window time average

Let $P_W$ be a finite sum of entire positive physical eigenspaces, with energies in $[E_-,E_+]\subset(0,\infty)$ and the full center carrier retained. Set

$$
D=\frac12\sum_A(B_Ap_A+p_AB_A),
\qquad C_W=\|DP_W\|<\infty.
\tag{17}
$$

The finiteness follows from the established Schwartz range and finite dimension. It is the norm of the full-output dilation, and no intermediate output is compressed in its definition. For normalized $\psi\in\operatorname{Ran}P_W$, put $\psi_t=e^{-itH_2}\psi$, $E=\langle\psi,H_2\psi\rangle$, and average over $0\le t\le\mathcal T$. Denote averaged expectations by a bar, and write

$$
\delta_{\mathcal T}
=\frac{\langle\psi_{\mathcal T},D\psi_{\mathcal T}\rangle
-\langle\psi,D\psi\rangle}{\mathcal T},
\qquad
|\delta_{\mathcal T}|\le\frac{2C_W}{\mathcal T}.
\tag{18}
$$

The finite spectral sum is a differentiable Schwartz-valued curve. The exact identity $i[H_2,D]=2T-4U-V_F$ can therefore be integrated without a cutoff-domain remainder. With $\bar t$, $\bar u$ and $\bar v$ denoting the three mean energy pieces, it gives

$$
\bar t+\bar u+\bar v=E,
\qquad 2\bar t-4\bar u-\bar v=\delta_{\mathcal T},
\qquad
\bar t=\bar u+\frac{E+\delta_{\mathcal T}}3,
\quad
\bar v=\frac{2E-\delta_{\mathcal T}}3-2\bar u.
\tag{19}
$$

Cauchy–Schwarz applied to (6) in $L^2([0,\mathcal T],dt/\mathcal T;\bigoplus_{\alpha=1}^{16}\mathscr H)$ retains the complete time-dependent charge outputs and gives $|\bar v|\le2\sqrt{\bar t\bar u}$. Substitution of (19) yields

$$
\left(\frac{2E-\delta_{\mathcal T}}6-\bar u\right)^2
\le\bar u\left(\bar u+\frac{E+\delta_{\mathcal T}}3\right),
\qquad
\boxed{\bar u\ge\frac{(2E-\delta_{\mathcal T})^2}{36E}.}
\tag{20}
$$

Here the coefficient of $\bar u$ after expansion is exactly $E>0$; no smallness assumption on the endpoint term is needed. Define

$$
\varepsilon_{\mathcal T}(E,\delta)
=\frac{(2E-\delta)^2}{4E},
\qquad
e_{\mathcal T}(E)
=\frac{(E-C_W/\mathcal T)_+^2}{E},
\qquad x_+=\max\{x,0\}.
\tag{21}
$$

Then $\bar u\ge\varepsilon_{\mathcal T}(E,\delta_{\mathcal T})/9$ and $\varepsilon_{\mathcal T}(E,\delta_{\mathcal T})\ge e_{\mathcal T}(E)$. Apply Jensen and Cauchy–Schwarz, as in (11)–(12), to the normalized space-time probability density $\|\psi_t(B)\|^2dB\,dt/\mathcal T$. With $b(0)=-32/3$ extending (13), the result is

$$
\boxed{
\frac1{\mathcal T}\int_0^{\mathcal T}
\langle\psi_t,\mathcal M\psi_t\rangle\,dt
\ge b\bigl(\varepsilon_{\mathcal T}(E,\delta_{\mathcal T})\bigr)
\ge b\bigl(e_{\mathcal T}(E)\bigr).
}
\tag{22}
$$

Both $b$ and $e_{\mathcal T}$ are nondecreasing on their nonnegative and positive domains, respectively. Hence (22), for every coherent vector in the window, proves the actual matrix inequality

$$
\boxed{
\frac1{\mathcal T}\int_0^{\mathcal T}
P_W e^{itH_2}\mathcal M e^{-itH_2}P_W\,dt
\ge b\left(\frac{(E_--C_W/\mathcal T)_+^2}{E_-}\right)P_W.
}
\tag{23}
$$

Every $P_\lambda\mathcal M P_\mu$ entry, including $\lambda\ne\mu$, remains inside the integral. There is no division by $\lambda-\mu$ and no removal of off-diagonal entries. Put $E_*=24^{4/3}$. If $E_->E_*$, the right side of (23) is strictly positive as soon as

$$
\mathcal T>
\frac{C_W}{E_--\sqrt{E_-E_*}}.
\tag{24}
$$

For a fixed prepared window, the lower bound in (23) tends to $b(E_-)$ as $\mathcal T\to\infty$. The only window constant introduced is $C_W$, not an inverse level spacing. Its behavior as the window or rank varies is not estimated here.

This is a time average along the exact isolated child evolution. It proves neither an instantaneous interval-compression sign nor a long-window approximation for the coupled higher-rank dynamics. Continuous-child coupling, energy-uniform normal-form remainders, and higher-rank point-spectrum existence or exclusion remain outside this result.
