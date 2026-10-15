# Quartic graph local compactness

Date: 2026-10-16. Batch: 048. Status: a summed bounded-observable estimate and local compactness for the actual minimal equivariant graph domain; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The [complete quartic operator](weighted-quartic-core-operator.md) and [characteristic collar construction](tetrahedral-microlocal-flux.md) are accepted inputs. No old coefficient calculation is rerun.

## Result

On the full 45-dimensional normal configuration space, write

$$
K=\frac12D_Y^{\mathsf T}G D_Y+V(Y)I+F(Y),
\qquad
G=\operatorname{diag}(I_5,I_{30}/2,-\mu I_7,-3\mu I_3/2).
\tag{1}
$$

The scalar $V$ is the actual homogeneous quartic polynomial, $F$ is the complete Hermitian linear Clifford matrix, and the fiber is the full finite-dimensional coefficient space. Let $K_{\min}$ be the graph closure of the compact smooth inherited equivariant domain. No self-adjoint extension is selected.

Choose fixed real radial functions $\chi,q\in C_c^\infty$, with $\chi=1$ on the unit ball and supported in the ball of radius two, and $q=1$ on $1\le|\eta|\le2$, supported in $1/2<|\eta|<4$. For dyadic $M_j=2^jM_0$, define

$$
L_{\delta,M_j}
=\chi\!\left(\frac{Y}{\delta\sqrt{M_j}}\right)q(D_Y/M_j).
\tag{2}
$$

There are $\delta_0>0$ and a constant $C$, independent of $\delta,M_0,\lambda$, such that for every $0<\delta<\delta_0$ there is $C_\delta<\infty$ with

$$
\boxed{\begin{aligned}
\sum_{j\ge0}\|L_{\delta,M_j}u\|^2
\le{}&C\delta\|u\|^2
+C_\delta M_0^{-3/2}\|u\|^2\\
&+C_\delta M_0^{-1/2}
\|(K_{\min}-\lambda)u\|\,\|u\|,
\end{aligned}}
\qquad M_0\ge1,
\tag{3}
$$

for every $u\in\operatorname{Dom}(K_{\min})$ and real $\lambda$. The constants retain the actual finite Clifford matrices and are uniform within the chosen inherited sector. In fact the construction is scalar and invariant, so it preserves every inherited sector directly.

The estimate controls mass at frequencies much larger than the square of the configuration scale. It has no global support-radius assumption and imposes no momentum moment on $u$. Its two limits have a specified order: first fix $\delta$, then increase $M_0$, and finally decrease $\delta$.

A consequence is

$$
\boxed{\quad
u\longmapsto \vartheta u:
\operatorname{Dom}(K_{\min})\longrightarrow L^2
\text{ is compact for every }\vartheta\in C_c^\infty,
\quad}
\tag{4}
$$

where the domain carries its graph norm. The cutoff in (4) need not preserve the sector, since its target can be the full vector-valued $L^2$ space. An invariant cutoff does preserve it.

Thus normalized approximate eigenvectors cannot retain positive mass in a bounded configuration region through ever faster characteristic oscillation. A locally nonzero limit is an actual eigenfunction in the minimal domain. If no such eigenfunction exists, all approximate-eigenvector mass escapes every bounded configuration region. Neither (3) nor (4) supplies an estimate at configuration infinity.

## Quartic scaling

Let $n=45$ and use the unitary dilation

$$
(S_M w)(Y)=M^{-n/4}w(Y/\sqrt M),
\qquad h=M^{-3/2}.
$$

Homogeneity gives the exact identity

$$
M^{-2}S_M^{-1}(K-\lambda)S_M
=P_{h,M}
=\frac12(hD_y)^{\mathsf T}G(hD_y)
+V(y)I+hF(y)-\lambda M^{-2}I.
\tag{5}
$$

The scalar principal symbol is

$$
p(y,\eta)=\frac12\eta^{\mathsf T}G\eta+V(y).
\tag{6}
$$

The physical band $|\xi|\asymp M$ becomes $|\eta|\asymp1$, and $|Y|\lesssim\delta\sqrt M$ becomes $|y|\lesssim\delta$. The complete Clifford term is $hF$, at subprincipal order. It is not replaced by an expectation or an eigenvalue.

## Uniform short passage

Put

$$
b_\delta(y,\eta)=\chi(y/\delta)^2q(\eta)^2.
\tag{7}
$$

There is a fixed small time $T>0$ with the following property. Every trajectory of (6) which meets the support of $b_\delta$ during a time interval of length $T$ spends at most $C\delta$ time in that support. All such trajectory segments lie in a fixed compact phase-space set, with

$$
0<c_0\le|\eta|\le C_0.
\tag{8}
$$

Here the constants and $T$ are independent of sufficiently small $\delta$.

Indeed $G$ is invertible, so $|G\eta|$ has a fixed positive lower bound on the initial frequency annulus. The equations are

$$
\dot y=G\eta,\qquad \dot\eta=-\nabla V(y).
\tag{9}
$$

Choose $T$ small enough that a segment starting in $|y|\le2\delta_0$ and $1/2\le|\eta|\le4$ remains in a fixed small configuration ball and a fixed enlargement of the frequency annulus. The force is bounded there. Decreasing $T$ further makes the velocity variation smaller than half the initial speed. Projection on the initial velocity direction is then strictly monotone, with derivative bounded below by a positive constant throughout the segment. The projection of the ball $|y|\le2\delta$ has length $4\delta$, proving the passage-time bound. The same argument applies when the segment is started at its first intersection with the support; it also excludes repeated visits within the chosen time interval.

Only this local flow is needed. For a global definition of the observable below, extend the Hamiltonian smoothly outside a fixed compact neighborhood of these segments so that its flow is complete and agrees with (9) on that neighborhood. An invariant phase-space cutoff provides such an extension. The resulting observable is supported strictly inside the region where the Hamiltonians agree. This auxiliary extension defines a bounded observable; it does not change $K$.

## Bounded time average

Let $\Phi_t$ denote the preceding flow and set

$$
\begin{aligned}
a_\delta(y,\eta)
&=\int_0^T\left(1-\frac tT\right)
b_\delta(\Phi_{-t}(y,\eta))\,dt,\\
c_\delta(y,\eta)
&=\frac1T\int_0^T
b_\delta(\Phi_{-t}(y,\eta))\,dt.
\end{aligned}
\tag{10}
$$

These are real smooth symbols supported in a fixed compact phase-space set. Their derivative bounds may depend on $\delta$; the support and frequency annulus do not. Differentiating along the flow and integrating by parts yields

$$
H_pa_\delta=b_\delta-c_\delta,
\qquad
0\le c_\delta\le C\delta.
\tag{11}
$$

The bound on $c_\delta$ is the short-passage estimate. Choose a fixed radial $\widetilde q\in C_c^\infty$ supported away from zero and equal to one on the frequency projection of the supports in (10). Then

$$
0\le c_\delta(y,\eta)
\le C\delta\,\widetilde q(\eta)^2.
\tag{12}
$$

All choices in (7)–(12) can be made invariant under the inherited compact configuration actions. The scalar flow commutes with those actions, including the finite return and conjugation actions. Consequently $a_\delta$ is invariant as well.

Let $A_{h,\delta}=\operatorname{Op}_h^w(a_\delta)$. It is a bounded self-adjoint scalar operator, with

$$
\|A_{h,\delta}\|\le C_\delta,
\qquad0<h\le1.
\tag{13}
$$

Standard bounded-symbol estimates suffice here and below. The needed positivity estimate can also be obtained directly from Gaussian coherent states: anti-Wick quantization of a nonnegative scalar symbol is positive, its Weyl symbol is the Gaussian smoothing $e^{h\Delta/4}f$, and the difference from Weyl quantization of $f$ has norm $O_f(h)$. Thus a nonnegative smooth symbol with the fixed bounded-derivative properties used here has Weyl quadratic form bounded below by $-C_fh\|w\|^2$. This observation applies to $C\delta\widetilde q^2-c_\delta$ as well as to compact symbols; it does not introduce a fiber projection.

## Exact polynomial commutator

The scalar Weyl commutator expansion with $V$ terminates: only its first and third derivatives occur. The kinetic symbol is quadratic and has no third-order contribution. The linear matrix $F$ has only its first derivative, and its zeroth-order matrix commutator with $a_\delta I$ is zero. Therefore

$$
\frac{i}{h}[P_{h,M},A_{h,\delta}]
=\operatorname{Op}_h^w(b_\delta-c_\delta)I
+hR_{h,\delta},
\qquad \|R_{h,\delta}\|\le C_\delta.
\tag{14}
$$

The scalar third-derivative contribution is actually $O(h^2)$; the displayed $O(h)$ also includes the full Clifford contribution. Every remainder symbol is supported in a fixed compact phase-space set and has bounded derivatives for fixed $\delta$. Equation (14) is an exact finite polynomial calculation followed by a bounded operator estimate, with no localization error acting on $w$ outside that set. The constant scalar shift in (5) commutes exactly.

Let

$$
\mathsf L_{h,\delta}=\chi(y/\delta)q(hD_y),
\qquad \widetilde Q_h=\widetilde q(hD_y).
$$

The Weyl symbol of $\mathsf L_{h,\delta}^*\mathsf L_{h,\delta}$ equals $b_\delta$ up to an operator error of norm $C_\delta h$. Combining this with (12), the preceding positivity estimate, and (14) gives

$$
\left\langle w,\frac{i}{h}[P_{h,M},A_{h,\delta}]w\right\rangle
\ge
\|\mathsf L_{h,\delta}w\|^2
-C\delta\|\widetilde Q_hw\|^2
-C_\delta h\|w\|^2.
\tag{15}
$$

All operators in (15) act as scalar operators on the complete coefficient fiber, apart from the already bounded remainder in (14).

## Dyadic sum

Return to the physical coordinates and define the bounded self-adjoint operator

$$
B_{\delta,M}=M^{-1/2}S_MA_{M^{-3/2},\delta}S_M^{-1}.
\tag{16}
$$

Since $M^{3/2}h=1$, (15) becomes

$$
\langle u,i[K,B_{\delta,M}]u\rangle
\ge
\|L_{\delta,M}u\|^2
-C\delta\|\widetilde q(D/M)u\|^2
-C_\delta M^{-3/2}\|u\|^2.
\tag{17}
$$

The compensating factor $M^{-1/2}$ in (16) is essential. Its norm is summable over dyadic bands:

$$
\left\|\sum_{j=0}^N B_{\delta,M_j}\right\|
\le C_\delta\sum_{j=0}^N M_j^{-1/2}
\le C_\delta M_0^{-1/2}.
\tag{18}
$$

Meanwhile the support of $\widetilde q$ stays in a fixed annulus, so Plancherel and finite overlap give

$$
\sum_{j=0}^N\|\widetilde q(D/M_j)u\|^2
\le C\|u\|^2,
\qquad
\sum_{j=0}^N M_j^{-3/2}\le C M_0^{-3/2}.
\tag{19}
$$

For a compact smooth physical test vector, sum (17), use (18)–(19), and pair the commutator with the actual residual:

$$
\left|\left\langle u,i\left[K,\sum_{j=0}^N B_{\delta,M_j}\right]u\right\rangle\right|
\le C_\delta M_0^{-1/2}\|(K-\lambda)u\|\,\|u\|.
\tag{20}
$$

There is no derivative norm of $u$ on this right-hand side. The compact phase-space symbols map compact smooth vectors to Schwartz vectors, so polynomial integration by parts justifying (20) has no boundary term. Such Schwartz vectors also belong to the minimal graph closure by ordinary smooth truncation.

For each finite $N$, (17)–(20) extend to $\operatorname{Dom}(K_{\min})$ by approximation in its defining graph norm; the operators in (2), (16), and (19) are bounded on $L^2$. Finally let $N\to\infty$ and use monotonicity of the nonnegative sum on the left. This proves (3). The proof does not silently substitute the maximal distributional domain for the inherited minimal domain.

## Local compactness

Let $\vartheta\in C_c^\infty$ be supported in $|Y|\le A$. If $\delta\sqrt{M_0}\ge A$, then

$$
\|\vartheta q(D/M_j)u\|
\le\|\vartheta\|_\infty\|L_{\delta,M_j}u\|.
\tag{21}
$$

The smooth Fourier kernel also gives

$$
\|[q(D/M_j),\vartheta]\|\le C_\vartheta M_j^{-1},
\qquad
\sum_{j\ge0}\|[q(D/M_j),\vartheta]u\|^2
\le C_\vartheta M_0^{-2}\|u\|^2.
\tag{22}
$$

For example, subtract $\vartheta(Y)$ from $\vartheta(Y')$ inside the convolution kernel and use its first absolute moment; this proves the first bound directly. The second is the geometric sum of its square.

Because $q=1$ on the annulus $1\le|\eta|\le2$, the dyadic functions $q(\xi/M_j)$ cover $|\xi|\ge M_0$. Plancherel, (21)–(22), and (3) imply

$$
\begin{aligned}
\|\mathbf1_{\{|D|\ge M_0\}}\vartheta u\|^2
\le{}&C_\vartheta\delta\|u\|^2
+C_{\vartheta,\delta}M_0^{-3/2}\|u\|^2\\
&+C_{\vartheta,\delta}M_0^{-1/2}
\|(K_{\min}-\lambda)u\|\,\|u\|
+C_\vartheta M_0^{-2}\|u\|^2.
\end{aligned}
\tag{23}
$$

On a graph-norm bounded set, first choose $\delta$ small and then $M_0$ large. The high-frequency tail of $\vartheta u$ is uniformly small. Its configuration support is fixed and bounded. The elementary Fourier compactness criterion therefore makes the set of all such $\vartheta u$ precompact in $L^2$, proving (4).

This is local compactness of the global minimal graph domain. It does not assert an elliptic estimate controlling all derivatives, and it does not assert compactness of the unlocalized graph embedding.

## Normalized approximate sequence

Suppose

$$
u_j\in\operatorname{Dom}(K_{\min}),\qquad
\|u_j\|=1,\qquad
\lambda_j\to\lambda\in\mathbb R,\qquad
\|(K_{\min}-\lambda_j)u_j\|\to0.
\tag{24}
$$

The graph norms are bounded. Pass to a weak $L^2$ subsequence $u_j\rightharpoonup u$. Then $K_{\min}u_j\rightharpoonup\lambda u$. The graph of a closed linear operator is a closed linear subspace of $L^2\oplus L^2$, hence weakly closed. Consequently

$$
u\in\operatorname{Dom}(K_{\min}),\qquad K_{\min}u=\lambda u.
\tag{25}
$$

By (4), $\vartheta u_j\to\vartheta u$ strongly for every compact smooth $\vartheta$. If $u\ne0$, (25) is an actual minimal-domain eigenfunction, with the full inherited covariance. If $u=0$, the subsequence loses all mass from every bounded configuration set. In particular, if $\lambda$ is not an eigenvalue of $K_{\min}$, every family satisfying (24) obeys

$$
\|\vartheta u_j\|\longrightarrow0
\quad\text{for every }\vartheta\in C_c^\infty.
\tag{26}
$$

Indeed any contrary subsequence would have a weakly convergent further subsequence with a nonzero local limit.

Equivalently, the real approximate point spectrum consists of minimal-domain eigenvalues together with those real energies admitting normalized approximate sequences that escape every bounded configuration region. Compact smooth vectors can be used in this characterization by graph-core approximation. This is a reduction of the remaining normal spectral problem, not a determination of either set.

## Relation to the collar obstruction

The graph-small packets from [microlocal flux](tetrahedral-microlocal-flux.md) have vanishing mass, so (3) is compatible with their large norm commutator. More generally, bounded mass observables are unchanged in the limit by graph-small perturbations. The dyadic observable in (18) is bounded with an explicit norm, which is why its pairing with the global residual is controlled.

The positive derivative energy used in supported cone estimates is unbounded. Its localized boundary stress can survive under graph-small perturbations, as shown in [quadratic localization](quartic-quadratic-localization.md). Thus (3) does not license replacing that stress by a mass error. The complementary [graph regularization](quartic-graph-regularization.md) addresses a choice of representative; it likewise needs a separate argument to connect the existing cone estimates across configuration infinity.

The remaining alternatives are concrete: a minimal-domain eigenfunction, or a normalized sequence escaping in configuration while avoiding concentration at frequencies arbitrarily far above the natural quadratic scale in the sense of (3). Determining all real minimal-domain kernels or proving compactness of the unlocalized graph embedding would address these alternatives further. Outgoing tails in a maximal domain can instead carry boundary data excluded by the minimal closure; their existence does not decide either question. The full mixed angular region can still permit an escaping approximate sequence. No global angular coverage, at-infinity gap, or real approximate eigenvalue has been established here.
