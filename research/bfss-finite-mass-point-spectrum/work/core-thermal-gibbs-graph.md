# Actual Gibbs graph noise and the absolute-overlap ceiling

**Batch 85 update.** The [integrated drift-entropy theorem](core-thermal-gibbs-drift-entropy.md) now controls the actual Gibbs drift under every variational path tilt. The resulting [weighted graph observability theorem](core-thermal-gibbs-observability.md) proves a purely multiplicative heat bound with a positive extensive time rate, keeping the original killing and endpoints. Its explicit coefficient is still too small for the scalar well. The proof uses integrated prefix entropy; it neither identifies a future-kernel gradient with an instantaneous force nor removes the absolute-overlap limitation below.

## Result

The exact midpoint Gaussian overlap is the principal-angle determinant of two graph subspaces. Their projectors follow a first-order flow, while their velocities have nondegenerate noise under the actual scalar Gibbs bridge: the trace quadratic variation is at least $512d$ per native-time unit, with noise operator norm at most $16$. These bounds are global and retain every soft mode. The actual Gibbs drift remains explicit.

There is also a rank-explicit limitation. The absolute normalized pair overlap, averaged under any of the actual conditional midpoint laws, is at least $2^{1-16d}$. With the chronological amplitudes retained, the absolute-pair upper bound for the heat-trace ratio is at least $2^{1-16d}$ times the square of the half-path entropy Laplace mass. Thus absolute pair separation cannot replace accumulated half-path entropy at arbitrarily large native time. Keeping the full Fock phase remains a different mechanism.

The floor is sharp under Gaussianity and parity alone. No Haar model is assumed for the actual paths. These batch-84 results do not establish the weighted rate needed to overcome the scalar well.

## Exact graph geometry

Use the normalized full-Fock half-path operators from [the Gibbs midpoint identity](core-thermal-gibbs-midpoint.md): $\Xi_j=T_j/\|T_j\|_{\mathrm{HS}}$ and $\alpha_{12}=\operatorname{Tr}_{\mathcal F}\Xi_1^*\Xi_2$. Let $R_j$ be the actual one-particle actions and put

$$
Z_R=\begin{pmatrix}R^*\\I\end{pmatrix},\qquad
U_R=Z_R(I+RR^*)^{-1/2},\qquad
P_R=U_RU_R^*.
\tag{1}
$$

The columns of $U_R$ are orthonormal; $P_R$ is a rank-$m$ orthogonal projector in $\mathbb C^{2m}$, where $m=16d$. The complete Gaussian character formula gives $|\alpha_{12}|^2=|\det(U_{R_1}^*U_{R_2})|$. If $\theta_j$ are the principal angles of the two graph subspaces and $E_{12}=U_{R_2}^*(I-P_{R_1})U_{R_2}$, then

$$
\boxed{
\begin{aligned}
|\alpha_{12}|^2&=\prod_{j=1}^m\cos\theta_j,\qquad
0\le E_{12}\le I,\\
-\log|\alpha_{12}|
&=-\frac14\operatorname{Tr}\log(I-E_{12})\\
&\ge\frac18\|P_{R_1}-P_{R_2}\|_{\mathrm{HS}}^2.
\end{aligned}}
\tag{2}
$$

Indeed $I-E_{12}=(U_{R_1}^*U_{R_2})^*(U_{R_1}^*U_{R_2})$ has eigenvalues $\cos^2\theta_j$, and $\|P_{R_1}-P_{R_2}\|_{\mathrm{HS}}^2=2\operatorname{Tr}E_{12}$. A zero overlap gives infinite logarithmic loss. No branch of the spin character or Fock phase is discarded in the actual midpoint identity; (2) describes its magnitude only.

## Actual native graph flow

In native time $u$, the actual one-particle equation is $R'=Ra(Y_u)$, where $a_y=2d\delta A_y$ and $\delta=(Nd)^{-1/2}$. For a Hermitian one-particle matrix $B$, define $K_B=\operatorname{diag}(B,0)$ and $F_B(P)=K_BP+PK_B-2PK_BP$. Since $Z_R'=K_{a(Y)}Z_R$, differentiation of its orthogonal projector gives

$$
\boxed{
P'=Q=F_{a(Y)}(P),\qquad
D_PF_B(P)[X]=(I-2P)K_BX+XK_B(I-2P).
}
\tag{3}
$$

The graph is continuously differentiable along every actual continuous path. Its velocity, rather than the graph itself, will have Brownian quadratic variation.

Let $J$ be the upper-left $m$-dimensional block of $P$. Then $J=R^*(I+RR^*)^{-1}R$ and $0<J<I$. Complex orthogonality of $R$ pairs its singular values reciprocally, so

$$
\operatorname{Tr}J=m/2,\qquad
\|J-I/2\|_{\mathrm{HS}}^2\le m/4.
\tag{4}
$$

Use the actual matrices $B_{ia}=\gamma_i\otimes\operatorname{ad}_{t_a}$. The complete identities and sharp gap from [the force Casimir note](core-sharp-force-casimir.md) give $\sum B_{ia}^2=18NI$ and $\sum\|[B_{ia},J]\|_{\mathrm{HS}}^2\ge16N\|J-I/2\|_{\mathrm{HS}}^2$. Since $F_B(P)$ is the off-diagonal part of $K_B$ relative to $P$,

$$
\begin{aligned}
\|F_B(P)\|_{\mathrm{HS}}^2
&=2\operatorname{Tr}JB(I-J)B,\\
\sum_{i,a}\|F_{B_{ia}}(P)\|_{\mathrm{HS}}^2
&=36N\operatorname{Tr}J(I-J)
+\sum_{i,a}\|[B_{ia},J]\|_{\mathrm{HS}}^2\\
&\ge4Nm.
\end{aligned}
\tag{5}
$$

For the last inequality put $q=\|J-I/2\|_{\mathrm{HS}}^2$. The right side is at least $9Nm-20Nq\ge4Nm$. Thus soft blocks and hard blocks both contribute: no lower bound on their eigenvalues is required.

The native Cartesian directions are $a_{e_{ia}}=2\sqrt{d/N}\,B_{ia}$. Consequently

$$
\boxed{
\sum_j\|F_{a_{e_j}}(P)\|_{\mathrm{HS}}^2\ge256d^2,
\qquad
\|F_{a_z}(P)\|_{\mathrm{HS}}
\le\|a_z\|_{\mathrm{HS}}
=8\sqrt2\,\sqrt d\,|z|.
}
\tag{6}
$$

The upper bound uses the Hilbert–Schmidt contraction of the off-diagonal projection and the accepted actual identity $\operatorname{Tr}a_z^2=128d|z|^2$.

## Actual Gibbs velocity noise

For the scalar Gibbs half bridge, freeze the full heat parameter $td$ and write its interior SDE as

$$
dY_u=b_u\,du+\sqrt{2/d}\,dW_u,\qquad
b_u=\frac2d\nabla_y\log k^{(t)}_{\,t/2-u}(Y_u,z).
\tag{7}
$$

Here $k^{(t)}$ is the actual killed scalar kernel in native time, with generator $d^{-1}\Delta-dW_{td}$, and $z$ is the conditioned endpoint. This is the Gibbs bridge used in the midpoint identity, not a free bridge. Formula (7) is used locally inside the domain and away from the endpoint; stopping handles any unbounded drift. Its diffusion coefficient is unchanged.

Because $a_y$ is linear in $y$ and $P$ has finite variation, Itô's rule gives the exact velocity equation

$$
\boxed{
dQ=
\left[D_PF_{a(Y)}(P)[Q]+F_{a_{b_u}}(P)\right]du
+\sqrt{2/d}\sum_jF_{a_{e_j}}(P)\,dW_u^j.
}
\tag{8}
$$

There is no omitted spatial Hessian or Itô correction. Equations (6) and (8) prove

$$
\boxed{
\frac{d}{du}\operatorname{Tr}_{\mathrm{HS}}\langle Q\rangle_u
\ge512d,\qquad
\left\|\sqrt{2/d}\,F_{a_{(\cdot)}}(P)\right\|_{\mathbb R^{9d}\to\mathrm{HS}}
\le16.
}
\tag{9}
$$

For two conditionally independent actual half bridges, the trace quadratic variation of $Q_1-Q_2$ is at least $1024d$. On a stopped set where $|Y|\le R$, $\|a(Y)\|\le L$, and $|b_u|\le B$, (3) and (6) also give

$$
\left\|D_PF_{a(Y)}(P)[Q]+F_{a_{b_u}}(P)\right\|_{\mathrm{HS}}
\le8\sqrt2\,\sqrt d\,(2LR+B).
\tag{10}
$$

The value of $B$ has not been estimated for the actual Gibbs bridge. Uniform noise in the graph velocity therefore does not by itself imply separation of the terminal graphs. The restoring drift and subsequent evolution are retained in (8).

## Rank-explicit pair floor

Every actual quadratic-Majorana propagator commutes with fermion parity. The parity-even operator space on the full Fock module has complex dimension

$$
D_F=2^{8d},\qquad M=2(D_F/2)^2=2^{16d-1}.
\tag{11}
$$

Fix any midpoint endpoints and use their actual conditional Gibbs law. Regard each $\Xi$ as a unit vector in this Hilbert–Schmidt space and define the positive frame operator $\Omega=\mathbb E|\Xi\rangle\langle\Xi|$. It has trace one and rank at most $M$. Conditional independence gives

$$
\boxed{
\mathbb E|\alpha_{12}|
\ge\mathbb E|\alpha_{12}|^2
=\operatorname{Tr}\Omega^2
\ge M^{-1}=2^{1-16d}.
}
\tag{12}
$$

The same bound holds after integration over the actual midpoint endpoint distribution. It is uniform in native time, endpoint and scalar Gibbs weight. The dimension of the actual generated algebra may replace $M$ if a smaller value is proved.

Gaussianity alone cannot improve (12). For each even subset $S$ of the $m$ Majorana labels, the monomial $U_S=\prod_{a\in S}c_a$ is a Gaussian Spin unitary: pair its factors and write $c_ac_b=e^{(\pi/2)c_ac_b}$. Clifford trace orthogonality makes the $M$ operators $U_S/\sqrt{D_F}$ an orthonormal basis of the parity-even operator space. Uniform sampling from this finite basis has $|\alpha_{12}|$ equal to one for matching labels and zero otherwise, and saturates both inequalities in (12). This is a structural sharpness example, not a distribution assigned to actual Gibbs paths.

One can express the floor as a necessary exceptional probability. Under the actual endpoint-integrated conditional pair law, for every $q>0$,

$$
\boxed{
\mathbb P\{|\alpha_{12}|>e^{-q}\}
\ge
\frac{[M^{-1}-e^{-2q}]_+}{1-e^{-2q}}.
}
\tag{13}
$$

This follows by bounding $|\alpha_{12}|^2$ by $e^{-2q}$ on the complementary event and by one everywhere. At $q$ proportional to $td$, the right side prevents an exceptional probability with a strictly positive all-time $td$ decay rate once $t$ is sufficiently large.

## Chronological amplitude remains necessary

Let $a=e^{-\mathcal E_{\beta,1/2}}\in(0,1]$ be the exact half-path chronological amplitude, $\nu_\beta$ the actual midpoint endpoint law, and define

$$
\begin{aligned}
\mathcal A_1&=\mathbb E_{\nu_\beta,\Pi_{\beta;x,z}}a,\\
\mathcal B_{\rm abs}
&=\mathbb E_{\nu_\beta,\Pi_{\beta;x,z}^{\otimes2}}
a_1a_2|\alpha_{12}|,\\
\frac{Z_{\mathscr H}(\beta)}{Z_{\rm sc}(\beta)}
&=\mathbb E_{\nu_\beta,\Pi_{\beta;x,z}^{\otimes2}}
a_1a_2\operatorname{Re}\alpha_{12}
\le\mathcal B_{\rm abs}.
\end{aligned}
\tag{14}
$$

For each endpoint pair, use the positive operator $S=\mathbb E[a|\Xi\rangle\langle\Xi|]$. Its trace is $\mathbb E a$, and $\operatorname{Tr}S^2=\mathbb E[a_1a_2|\alpha_{12}|^2]$. The same finite-dimensional purity inequality and then Jensen's inequality over endpoints prove

$$
\boxed{
\mathcal B_{\rm abs}
\ge M^{-1}\mathbb E_{\nu_\beta}(\mathbb E_\Pi a)^2
\ge M^{-1}\mathcal A_1^2.
}
\tag{15}
$$

All expectations in (15) use the actual scalar weight. Thus an absolute-pair argument can give $\mathcal B_{\rm abs}\le e^{-\lambda td}$ only if

$$
\boxed{
\mathcal A_1
\le\exp\left[(8d-\tfrac12)\log2-\frac{\lambda td}{2}\right].
}
\tag{16}
$$

For the scalar-well rate $\lambda=5/4$, dropping the chronological amplitudes altogether leaves an absolute pair average at least $2^{1-16d}$ and cannot pay the well when $t>(64/5-4/(5d))\log2$. With amplitudes retained, (16) requires accumulated half-path entropy at the displayed scale. This is a lower bound on the absolute comparison quantity, not on the true matrix heat trace: its real Fock phase in (14) may still produce additional cancellation.

The graph noise (9) and the floor (12) are compatible. Nondegenerate stochastic velocity can coexist with a bounded terminal overlap budget. A successful all-time bound must quantify the actual weighted chronological amplitude, retain phase cancellation in the conditional mean, or use additional structure beyond an absolute terminal-pair overlap.

## Provenance

The own-unit ENTRY was reread in full. The accepted inputs are the actual midpoint Gibbs law, full Gaussian character, adjoint–Clifford Casimir and native linear-generator identities. The graph determinant, exact actual Gibbs velocity SDE and its noise bounds, parity-frame floor, structural sharpness example and weighted-amplitude necessity are derived here. A focused helper contributed the Gaussian sharpness and graph-noise calculations; no independent review was commissioned. No Haar approximation, gap, numerical certificate, external premise, forum, other unit, AGENTS2.md, old-file edit, shared metadata edit or commit is used. The increasing-rank spectral question remains unresolved.
