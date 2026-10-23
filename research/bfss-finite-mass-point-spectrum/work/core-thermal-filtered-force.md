# Future filtering can erase the actual prefix force floor

## Result

The actual Gaussian prefix has the force-variance floor proved in [the innovation theorem](core-thermal-gibbs-innovation.md), but a future conditional matrix kernel need not transmit that floor. At a ground-multiplicity-regular point inside the actual scalar well, every centered current maps the ground space into its orthogonal complement. A long future filter removes precisely those fluctuations.

This can be realized with the genuine scalar Gibbs bridge, killing and endpoints, rather than only with an abstract matrix filter. On explicit shrinking balls inside the actual well, the normalized future-weighted current power tends to zero at fixed rank and large heat time while every prefix still has total force variance at least $64$. On the same domains the complete matrix/scalar heat-trace ratio tends to one. The heat-ratio conclusion also has a fixed-native-time increasing-rank realization if the balls shrink sufficiently rapidly.

These domains have a diverging scalar pressure cost. They therefore do not refute the published [weighted observability theorem](core-thermal-gibbs-observability.md), or an improvement on a fixed well cover with controlled pressure. They rule out a uniform transmission bound based only on the prefix force floor, the bulk cap and residence in the well. This is a batch-86 forward derivation, pending independent review.

## The actual future-current equation

Freeze $\beta=td$, put $d=N^2-1$, $h=d^{-1}$ and $D_F=2^{8d}$, and use

$$
\begin{aligned}
V(y)&=2\Phi(y),\qquad
F_\beta(y)=\log\operatorname{Tr}_{\mathcal F}e^{-\beta V(y)},\\
g_\beta(y)&=F_\beta(y)/\beta,\qquad
W_\beta(y)=V(y)+g_\beta(y)I\ge0,\\
L_\beta&=-h^2\Delta_D+2U-g_\beta,\qquad
\mathscr H_D=L_\beta\otimes I+W_\beta.
\end{aligned}
\tag{1}
$$

Let $S=\beta/2$, and let $k_r$ and $K_r$ be the actual scalar and matrix Dirichlet kernels. Along the scalar Gibbs bridge from $x$ to $z$ in duration $S$, define

$$
A_u'=-W_\beta(Y_u)A_u,\quad A_0=I,\qquad
B_u(y)=\frac{K_{S-u}(z,y)}{k_{S-u}(z,y)},\qquad
b(u,y)=2h^2\nabla_y\log k_{S-u}(z,y).
\tag{2}
$$

The exact innovation martingale is $B_u(Y_u)A_u$. Its spatial current is $Z_{j,u}=(\partial_jB_u)(Y_u)A_u$. Differentiating the future kernel equation and applying Itô's formula gives, locally inside the domain and away from the endpoint,

$$
\boxed{
\begin{aligned}
dZ_{j,u}
={}&\left[
B_u(Y_u)(\partial_jW_\beta)(Y_u)A_u
-\sum_l(\partial_jb_l)(u,Y_u)Z_{l,u}
\right]du\\
&+\sqrt2\,h\sum_k
(\partial_{kj}B_u)(Y_u)A_u\,dB_u^k.
\end{aligned}
}
\tag{3}
$$

Indeed $B$ satisfies $\partial_uB=-h^2\Delta B-b\cdot\nabla B+BW_\beta$. After differentiation, its $(\partial_jB)W_\beta$ term cancels the prefix derivative in (2). Equation (3) retains the true bridge Hessian and second spatial derivatives. Its force source is the two-sided insertion $B(\partial_jW_\beta)A$, not an unfiltered prefix force.

## A regular ground cell inside the actual well

Fix a rank for which the [actual open scalar well](core-scalar-balance-well.md) is nonempty. Among its points choose $y_*$ where the ground multiplicity of the finite Fock matrix $V(y)$ is minimal. Write

$$
V_*=V(y_*),\qquad
e_*=\min\sigma(V_*),\qquad
P=\mathbf1_{\{e_*\}}(V_*),\qquad
r=\operatorname{rank}P,\qquad
D_*=V_*-e_*I.
\tag{4}
$$

The matrix is not scalar because $|y_*|>0$ and its quadratic variance is nonzero. There is consequently a positive finite-rank gap $\Delta$ from this ground eigenspace to the remaining spectrum. No uniform lower bound on $\Delta$ as rank grows is imposed.

In a sufficiently small neighborhood of $y_*$ the isolated ground cluster still has rank $r$. It cannot split into distinct levels: its new lowest multiplicity would be smaller than the chosen minimum. Thus the ground multiplicity is locally constant, its Riesz projection and ground energy $e_0(y)$ are analytic, and differentiation gives

$$
\boxed{
PF_jP=f_jP,\qquad
F_j=\partial_jV,\qquad
f_j=\partial_je_0(y_*),\qquad
E_j:=F_j-f_jI,\qquad PE_jP=0.
}
\tag{5}
$$

This argument includes any zero-mode ground degeneracy. It neither assumes a simple Fock ground state nor removes soft slots.

Let $\rho_\beta^*=e^{-\beta D_*}/Z_\beta^*$, where $Z_\beta^*=\operatorname{Tr}e^{-\beta D_*}$. Differentiating the exact thermal trace gives

$$
C_{\beta,j}:=\partial_jW_\beta(y_*)
=F_j-\operatorname{Tr}(\rho_\beta^*F_j)I
=E_j-\delta_{\beta,j}I.
\tag{6}
$$

Since $PE_jP=0$ and $D_*\ge\Delta(I-P)$,

$$
|\delta_{\beta,j}|
\le\frac{D_F-r}{r}\,\|E_j\|\,e^{-\beta\Delta}.
\tag{7}
$$

The only spectral gap used here is the automatic positive separation above the full ground eigenspace at this fixed finite matrix.

## Two-sided filtering at the interior half time

Take $u=s=\beta/4$, so $u+s=S$. The constant-background filters are

$$
A_u^0=e^{-uW_\beta(y_*)},\qquad
B_s^0=e^{-sW_\beta(y_*)}.
\tag{8}
$$

Their product is exactly normalized:

$$
\boxed{
\|B_s^0A_u^0\|_{\rm HS}^2
=e^{-F_\beta(y_*)}
\operatorname{Tr}e^{-\beta V_*}=1.
}
\tag{9}
$$

Decompose each $E_j$ into $P$ and $I-P$ blocks. Its ground-to-ground block vanishes by (5). Every remaining block of $e^{-sD_*}E_je^{-uD_*}$ therefore acquires at least $e^{-\beta\Delta/4}$ in norm. Since $W_\beta(y_*)=D_*+\beta^{-1}\log Z_\beta^*\,I$, equations (6)–(9) give

$$
\boxed{
\begin{aligned}
I_\beta^0
&:=\sum_j\|B_s^0C_{\beta,j}A_u^0\|_{\rm HS}^2\\
&\le
\frac2r e^{-\beta\Delta/2}\sum_j\|E_j\|_{\rm HS}^2
+2\left(\frac{D_F-r}{r}\right)^2
e^{-2\beta\Delta}\sum_j\|E_j\|^2
\longrightarrow0.
\end{aligned}
}
\tag{10}
$$

In contrast, the normalized prefix density is $\rho_u^0=e^{-2uV_*}/\operatorname{Tr}e^{-2uV_*}$, an actual Gaussian density. The exact complete force floor implies

$$
\boxed{
\sum_j\operatorname{Var}_{\rho_u^0}C_{\beta,j}
=\sum_j\operatorname{Var}_{\rho_u^0}F_j\ge64.
}
\tag{11}
$$

In the limit $\rho_u^0\to P/r$, this variance consists entirely of transitions out of the ground space: $r^{-1}\sum_j\|(I-P)E_jP\|_{\rm HS}^2\ge64$. The future filter in (10) removes those same transitions. Both $u$ and $s$ are fixed positive fractions of the half-path duration; this is not a terminal-time singularity.

## Uniform comparison for genuine Gibbs kernels

The original Yukawa norm bound and the [free-energy curvature calculation](core-thermal-gibbs-curvature.md) give the global estimates

$$
\begin{aligned}
\|V(y)-V(z)\|&\le8\sqrt2|y-z|,\\
|g_\beta(y)-g_\beta(z)|&\le8\sqrt2|y-z|,\\
\|W_\beta(y)-W_\beta(z)\|&\le L_W|y-z|,
\qquad L_W=16\sqrt2,\\
\|\nabla g_\beta(y)-\nabla g_\beta(z)\|
&\le16(\beta/d)|y-z|.
\end{aligned}
\tag{12}
$$

Let $D_\epsilon=B(y_*,\epsilon)$ lie inside the regular well neighborhood. Every chronological propagator of $W_\beta$ is an operator contraction because $W_\beta\ge0$. Duhamel's formula therefore gives, for every path confined to this ball and every duration $v$,

$$
\boxed{
\|T_{W_\beta}[Y;v]-e^{-vW_\beta(y_*)}\|
\le vL_W\epsilon.
}
\tag{13}
$$

Now use the actual scalar Gibbs bridge on $D_\epsilon$, with the original potential $2U-g_\beta$ and its exact killing. Its future kernel ratio is the conditional expectation of the left side's propagator. Consequently, for every pair of interior endpoints,

$$
\boxed{
\left\|
\frac{K^{D_\epsilon}_v(z,y)}{k^{D_\epsilon}_v(z,y)}
-e^{-vW_\beta(y_*)}
\right\|
\le vL_W\epsilon.
}
\tag{14}
$$

No comparison of bridge probabilities is involved. The estimate is uniform before the conditional expectation is taken, so even an extremely small killed scalar kernel causes no lost normalization.

At $u=s=\beta/4$, take any surviving prefix ending at $y$, and let $B=K^{D_\epsilon}_s(z,y)/k^{D_\epsilon}_s(z,y)$, $A=A_u$, and $C_j(y)=\partial_jW_\beta(y)$. Put $M_N=\sum_j\|F_j\|^2\le1152d$, and define the finite-rank constants

$$
A_N=\sqrt{D_F}\left(L_W\sqrt{M_N}+\frac{16}{d}\right),
\qquad
B_N=\frac{L_W\sqrt{D_F}}2.
\tag{15}
$$

Using (12)–(14), $\sum_j\|C_{\beta,j}\|^2\le4M_N$, and the triangle inequality in the direct sum of Hilbert–Schmidt spaces gives

$$
\begin{aligned}
\left(\sum_j
\|BC_j(y)A-B_s^0C_{\beta,j}A_u^0\|_{\rm HS}^2\right)^{1/2}
&\le A_N\beta\epsilon,\\
\|BA-B_s^0A_u^0\|_{\rm HS}
&\le B_N\beta\epsilon.
\end{aligned}
\tag{16}
$$

Hence, whenever $B_N\beta\epsilon<1$,

$$
\boxed{
\frac{\sum_j\|BC_j(y)A\|_{\rm HS}^2}
{\|BA\|_{\rm HS}^2}
\le
\left[
\frac{\sqrt{I_\beta^0}+A_N\beta\epsilon}
{1-B_N\beta\epsilon}
\right]^2.
}
\tag{17}
$$

Choose, for example, $\epsilon_\beta=\min\{\epsilon_*/2, [2(1+A_N+B_N)(1+\beta)^2]^{-1}\}$, where $B(y_*,\epsilon_*)$ lies in the regular cell. Then the right side tends to zero at fixed rank. The estimate is uniform over the actual midpoint endpoints and every surviving prefix. It therefore also holds after averaging over the complete scalar Gibbs midpoint law on $D_{\epsilon_\beta}$.

At the same time, every such prefix density remains exactly Gaussian and satisfies $\sum_j\operatorname{Var}_{AA^*/\|A\|_{\rm HS}^2}C_j(y)\ge64$. Thus there is no positive uniform constant transferring the unfiltered prefix force variance into the normalized two-sided force source in (3) over these actual well subdomains.

## Complete midpoint consequence and pressure cost

The same comparison yields a separate quantitative statement without the regular-ground assumption. For any center $y_*$, any actual domain inside $B(y_*,\epsilon)$, and all midpoint endpoints, apply (14) at duration $S=\beta/2$. Equations (9) and the exact midpoint identity imply

$$
\boxed{
\left[1-B_N\beta\epsilon\right]_+^2
\le
\frac{\operatorname{Tr}e^{-\beta\mathscr H_{D_\epsilon}}}
{\operatorname{Tr}e^{-\beta L_{\beta,D_\epsilon}}}
\le1.
}
\tag{18}
$$

Thus the complete ratio tends to one whenever $\sqrt{D_F}\,\beta\epsilon\to0$. This includes a fixed-native-time increasing-rank sequence of sufficiently small actual balls. The Fock phase is already included in the conditional matrix mean; (18) is not a lower bound on a trace-norm envelope.

The domains in this construction cannot retain the favorable scalar pressure of the full well. For $f\in H_0^1(D_\epsilon)$, integration of $\operatorname{div}((y-y_*)|f|^2)$ and Cauchy–Schwarz give

$$
h^2\|\nabla f\|^2
\ge\frac{h^2(9d)^2}{4\epsilon^2}\|f\|^2
=\frac{81}{4\epsilon^2}\|f\|^2.
\tag{19}
$$

Split the scalar heat time in half, use this kinetic lower bound on one factor and the free diagonal heat bound on the other. With $K_{\rm free}=|D_\epsilon|(d/(4\pi t))^{9d/2}$, the exact pressure cost in the observability theorem therefore obeys

$$
\boxed{
C_\beta=
-\inf_{D_\epsilon}(2U-g_\beta)
-\frac1{td}\log
\frac{\operatorname{Tr}e^{-\beta L_{\beta,D_\epsilon}}}{K_{\rm free}}
\ge\frac{81}{8\epsilon^2}
-\frac{9\log2}{2t}.
}
\tag{20}
$$

The matrix/scalar ratio near one in (18) is therefore compatible with the previous weighted rate: its pressure cost diverges, and the old rate certificate is allowed to deteriorate. No lower bound on physical source capture in these balls is asserted.

## Remaining sufficient target and provenance

The obstruction concerns the proposed local transmission step, not the fixed-cover integrated problem. A sufficient improvement must control the joint future filter and prefix, or retain a quantitative pressure or geometric condition that excludes the family above. To overcome the known scalar well, the resulting full weighted loss still needs a coefficient exceeding $5/4$ in the $td$ exponent, up to its stated startup and source costs. The prefix floor alone supplies no such coefficient.

The own-unit ENTRY was reread in full. Accepted inputs are the complete Gaussian prefix variance, actual midpoint kernel identity, global Yukawa Lipschitz bound, scalar free-energy Hessian and scalar well. The differentiated future-current equation, regular-ground-cell argument, two-sided filtering estimate, uniform genuine Gibbs-kernel realization, full heat-ratio consequence and pressure-cost lower bound are derived here. No rank-uniform spectral gap, free-to-conditioned probability transfer, independent broad review, external premise, numerical certificate, other research unit, forum, partner material, AGENTS2.md, old-file edit, shared metadata edit or commit was used. The original increasing-rank spectral question remains unresolved.
