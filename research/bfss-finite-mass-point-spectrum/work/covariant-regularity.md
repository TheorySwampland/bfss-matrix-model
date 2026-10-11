# Covariant slow regularity

## Result

The large positive power of the separation scale in the ambient graph estimate can be removed from the actual slow second-derivative estimate. The mechanism is transport of the fast vacuum while differentiating the full Hamiltonian form. The frozen zero-point contribution then cancels exactly.

Use the bounded separated scalar chart and exact physical Dirichlet Hamiltonian $H=H_\Omega$ of [projected-regularity.md](projected-regularity.md). Every fast variable and oscillator level is retained. Write $q[u]=\|Du\|^2$, $d=N^2-1$, $m=N(N-1)$, $n_s=9(N-1)$, and assume

$$
\rho\ge1,\qquad \min|\delta_{ab}|\ge\rho,
\qquad \max r_{ab}\le\kappa\rho.
\tag{1}
$$

Require the explicit separation conditions in equation (3) of the preceding note. Its result is

$$
H\ge\frac12K_s+\frac{3\rho}{32}Q-\frac{\mathcal L}{\rho^2},
\qquad K_s=\frac12\|\nabla_c\cdot\|^2.
\tag{2}
$$

Here $\mathcal L$ is the explicit polynomial with one logarithm stated there. Increase a universal constant $C_*$ as needed and set

$$
\delta=\frac{C_*(\mathcal L+\kappa^2N^8+1)}{\rho^2},
\qquad A=\frac{C_*\kappa^2N^6}{\rho},
\qquad q_\delta[u]=q[u]+\delta\|u\|^2.
\tag{3}
$$

In addition assume $\delta\le\rho/100$ and $\kappa N^4\rho^{-3/2}\le1$. All these conditions hold in the polynomial regime below. The numerical constant in $\delta\le\rho/100$ has no significance; it supplies a fixed positive $Q$ gap from (2).

For every $\psi\in D(H)$ with compact slow support in the chart, its actual amplitude $a=J_0^*\psi$ satisfies

$$
\boxed{
\|\nabla_c^2a\|\le
C\left[\|H\psi\|+
(\sqrt\delta+\sqrt{n_s}A)\sqrt{q_\delta[\psi]}\right].}
\tag{4}
$$

The same bound holds for $\|\nabla_c^2\psi\|$ in the flat slice. Constants are independent of the support's location, the fermion-module dimension, and fast occupation. Compact slow support eliminates a slow boundary term, not the fast variables.

For an actual forced equation $(H-\varepsilon)\psi=f\in L^2$, replace $\|H\psi\|$ by $|\varepsilon|\|\psi\|+\|f\|$. Thus the source norm remains explicit. If $\|\psi\|\le1$, $q[\psi]=O(N^{-1})$, $\varepsilon=O(N^{-1})$, and $\|f\|=O(N^{-1})$, then

$$
\boxed{
\kappa=O(N^k),\quad \rho=N^p,\quad k\ge0,\quad p>2k+7
\quad\Longrightarrow\quad
\|\nabla_c^2a\|=O(N^{-1}).}
\tag{5}
$$

This improves the derivative input for the exact Schur form. A source known only by the earlier coarse bound $\|f\|=O(\kappa N^2\rho)$ does not give (5).

## Exact translation form

The reason ordinary slow translations are controllable is visible in the missing gauge momentum. Write its coefficient row as

$$
M_A=-\sum_r\langle[w_A,c_r+z_r],p_{c_r}+p_{z_r}\rangle+J(w_A),
\qquad w_A=-K_e(c)^{-1}n_A.
$$

For a constant Cartan displacement $h$, the root blocks commute. With
$R_h=-(\partial_hK_e)K_e^{-1}$, direct differentiation gives

$$
\partial_hM=R_h^tM-Z_hp_z,
\qquad
\|R_h\|,\|Z_h\|\le\frac{\sqrt2|h|}{\rho}.
\tag{6}
$$

The factor $R_h$ multiplies the entire missing-momentum row. It does not separate terms that can cancel for large $z$. Since the exact flattened kinetic form is
$K=(\|p_c\cdot\|^2+\|p_z\cdot\|^2+\|M\cdot\|^2)/2$, this proves

$$
|\partial_h K[u]|\le\frac{3\sqrt2|h|}{\rho}K[u].
\tag{7}
$$

The bracket derivative and $V\ge\rho^2|z|^2/2$ similarly give
$|\partial_hV|\le2\sqrt2|h|V/\rho$.
The fermion derivative has norm at most $4\sqrt{2mN}|h|$. Put

$$
C_0=4m\kappa\rho+576Nd\rho^{-2}.
$$

The established bound $|F|\le V/2+C_0$ implies $K+V\le2(H+C_0)$, hence the genuine full-form estimate

$$
|\partial_hH[u]|\le
\frac{C|h|}{\rho}\left(q[u]+C_0\|u\|^2\right).
\tag{8}
$$

This estimate proves local translation stability of the physical form domain. The large $C_0$ is removed in the covariant estimate below.

## Vacuum transport and cancellation

Let $P=J_0J_0^*$ be the exact fast-vacuum projection in the Berry-zero section. Define the anti-Hermitian bounded connection and its derivative by

$$
\Gamma_h=[P,\partial_hP],\qquad
\nabla_h^P=\partial_h+\Gamma_h.
\tag{9}
$$

Then $[\Gamma_h,P]=-\partial_hP$, $[\nabla_h^P,P]=0$, and $\nabla_h^PJ_0=J_0\partial_h$. The slow Clifford coefficients commute with $\Gamma_h$: this connection is even in the fast fermions and acts trivially on the slow spin module.

The full Hamiltonian covariant derivative is the form of $H'_h+[\Gamma_h,H]$. For the frozen fast Hamiltonian, $H_fP=0$ gives the exact identity

$$
\left(H'_{f,h}+[\Gamma_h,H_f]\right)P=0.
\tag{10}
$$

Both the vacuum diagonal and the vacuum-to-complement cross term vanish. Its $Q$ block is $QH'_{f,h}Q$. The oscillator estimate and the fast gap therefore imply

$$
\left|\left\langle u,
(H'_{f,h}+[\Gamma_h,H_f])u\right\rangle\right|
\le\frac{C\kappa N^2|h|}{\rho}\langle u,H_fu\rangle.
\tag{11}
$$

This is a statement on the entire fast form domain. A finite-excitation approximation is not part of its hypothesis.

For the full charge put

$$
D_h=[\nabla_h^P,D]=\partial_hD+[\Gamma_h,D].
$$

The useful stronger estimate is

$$
\boxed{\quad
\|D_hu\|\le A|h|\sqrt{q_\delta[u]}.
\quad}
\tag{12}
$$

Here are its ingredients and the rank bookkeeping. The Gaussian derivative bounds give $\|\Gamma_h\|\le C\kappa\sqrt N|h|/\rho$; their first slow derivatives have polynomial bounds of order $\rho^{-2}$. On fixed fast polynomial degree, the already established charge coefficient bounds are

$$
\|G\|\le C\kappa N^4\rho^{-1},\qquad
\|\partial_hG\|\le C\kappa N^4\rho^{-2}|h|.
$$

Since $EJ_0=0$ and $\nabla_h^PJ_0=J_0\partial_h$, differentiating $DJ_0=J_0D_s+V+CJ_0$ covariantly cancels the entire differentiated $E$ column. Product differentiation of the remaining finite columns gives

$$
\|D_hJ_0a\|\le
C\kappa^2N^5|h|
\left(\rho^{-5/2}\|\nabla a\|+\rho^{-2}\|a\|\right).
\tag{13}
$$

For detail, the $G$ and $[\Gamma_h,D_s]$ columns cost $C\kappa^2N^5\rho^{-2}$. The differentiated principal $C$ column costs $C\kappa^{3/2}N^4\rho^{-5/2}$, and its zero-order column costs $C\kappa^{5/2}N^4\rho^{-7/2}$. The latter is bounded by the zero-order coefficient in (13) under $\rho^3\ge\kappa/N^2$, already implied by the separation assumptions. These fixed-degree estimates are used only on the vacuum column.

For $u\in QD(q)$, the actual complement gap from (2) controls $\|u\|$ and $\|\nabla_cu\|$ by $q[u]^{1/2}$. Differentiation of the exact charge, using (6) and Clifford Cauchy–Schwarz, yields

$$
\|(\partial_hD)u\|\le
\frac{CN|h|}{\rho}\sqrt{(K+V)[u]}
+\frac{CN^2|h|}{\rho^2}\|u\|.
$$

Here $(K+V)[u]\le C(1+C_0/\rho)q[u]$. Also $\Gamma_hu=J_0b_h$ on $Q$, with $b_h$ obtained by contraction with a first vacuum derivative. Thus the first vacuum-column graph estimate, the complement gap, and slow coercivity control $D\Gamma_hu$. They give the safe bound

$$
\|D_hu\|\le\frac{C\kappa^2N^5|h|}{\rho}\sqrt{q[u]},
\qquad u\in QD(q).
\tag{14}
$$

Finally, no cancellation assumption about the particular state is needed to split it. The vacuum column and the actual projected first-derivative estimate imply

$$
q[Pu]\le Cq_\delta[u],\qquad
q[Qu]\le2q[u]+2q[Pu]\le Cq_\delta[u].
\tag{15}
$$

Indeed $q[J_0a]\le C(\|\nabla a\|^2+\kappa^2N^8\rho^{-2}\|a\|^2)$ in the stated regime. Combining (13)–(15) proves (12), with the conservative $A$ in (3).

Consequently the covariant Hamiltonian form derivative obeys the polarized estimate

$$
\boxed{\quad
|q'_{h,\mathrm{cov}}(u,v)|
\le CA|h|\sqrt{q_\delta[u]q_\delta[v]},
\quad
q'_{h,\mathrm{cov}}(u,v)
=q'_h(u,v)-q(\Gamma_hu,v)-q(u,\Gamma_hv).
\quad}
\tag{16}
$$

It follows directly by writing this derivative as
$\langle D_hu,Dv\rangle+\langle Du,D_hv\rangle$; the two terms containing $\Gamma_hD$ cancel because $\Gamma_h$ is anti-Hermitian. Equations (12) and (16) concern the actual interacting charge and Hamiltonian, not just the frozen oscillator.

## From the form derivative to the actual graph estimate

Here the slow coercivity needed to turn (16) into second regularity is kept explicit. Let $\nabla_j=\partial_j+\Gamma_j$, $v_j=\nabla_j\psi$, $X=\|\nabla_c^2\psi\|$, and $Q_0=q_\delta[\psi]$. The Gaussian derivative bounds, with the deliberately generous $\delta$ in (3), imply

$$
\begin{aligned}
\sum_j\|v_j\|^2&\le CQ_0,\\
\left\|\sum_j\nabla_j^2\psi\right\|
&\le X+C\sqrt\delta\sqrt{Q_0},\\
\sum_jq[v_j]&\ge cX^2-C\delta Q_0.
\end{aligned}
\tag{17}
$$

For the second line use the flat Fourier identity $\|\Delta_c\psi\|=\|\nabla_c^2\psi\|$ for compact slow support and then expand the connection terms. For the last line apply (2) to each $v_j$, expand $\partial_kv_j=\partial_k\partial_j\psi+\Gamma_j\partial_k\psi+(\partial_k\Gamma_j)\psi$, and absorb the connection terms. In particular, their summed operator bounds obey
$\sum_j\|\Gamma_j\|^2\le C\delta$ and
$\sum_{j,k}\|\partial_k\Gamma_j\|^2+\|\sum_j\partial_j\Gamma_j\|^2\le C\delta^2$.

On a smooth core, skew-adjoint integration by parts in the slow variables gives

$$
\sum_jq[v_j]
=\operatorname{Re}\left\langle H\psi,-\sum_j\nabla_j^2\psi\right\rangle
-\operatorname{Re}\sum_jq'_{j,\mathrm{cov}}(\psi,v_j).
\tag{18}
$$

By (16), the last term has absolute value at most

$$
CA\sqrt{n_s}\sqrt{Q_0}
\left(\sum_jq[v_j]+\delta\sum_j\|v_j\|^2\right)^{1/2}.
$$

Since $H\ge0$, each $q[v_j]\ge0$. Young's inequality absorbs half their sum and leaves at most $C(n_sA^2+\delta)Q_0$. Using (17) in (18), and absorbing the term $\|H\psi\|X$, proves

$$
X\le C\left[\|H\psi\|+
(\sqrt\delta+\sqrt{n_s}A)\sqrt{Q_0}\right].
\tag{19}
$$

For operator-domain vectors the primary justification is a weak difference-quotient argument, not an assumption of mixed fast regularity. Extend a compactly supported slow section by zero, and use the unitary local translations $U_j(t)=e^{t\nabla_j}$, which combine ordinary translation with parallel transport by $\Gamma_j$. For small $|t|$, all supports below stay inside the chart. Equation (8) and the finite-column form bound on $\Gamma_j$ first give form-domain stability. Equation (16) then gives $q_\delta[U_j(t)u]\le e^{CA|t|}q_\delta[u]$ there.

Put $d_{j,t}=(U_j(t)-I)/t$ and use $\sum_jd_{j,t}^*d_{j,t}\psi$ as a form test against $H\psi$. No derivative of $H\psi$ is taken. Subtracting the translated and original forms yields the difference-quotient version of (18); its commutator error is at most

$$
CA\sqrt{n_s}\sqrt{Q_0}
\left(\sum_jq[d_{j,t}\psi]+\delta\sum_j\|d_{j,t}\psi\|^2\right)^{1/2},
$$

uniformly as $t\to0$. This follows by integrating (16) along the translation. Let $X_t^2=\sum_{j,k}\|\partial_kd_{j,t}\psi\|^2$. The first-order form coercivity already gives slow $H^1$ regularity, so $\sum_j\|d_{j,t}\psi\|^2\le CQ_0$ and

$$
\sum_jq[d_{j,t}\psi]\ge cX_t^2-C\delta Q_0.
$$

The source pairing has the required dimension-independent bound

$$
\left\|\sum_jd_{j,t}^*d_{j,t}\psi\right\|
\le X_t+C\sqrt\delta\sqrt{Q_0}.
$$

Indeed, for ordinary translations this is the Fourier inequality
$\|\sum_j\delta_{j,t}^*\delta_{j,t}\psi\|^2\le\sum_{j,k}\|\partial_k\delta_{j,t}\psi\|^2$.
Replacing ordinary translation by $U_j(t)$ adds bounded first-order terms controlled by the summed $\Gamma_j$ bounds, and bounded zero-order terms controlled by their first derivatives in (17). These are at most $C\sqrt\delta\sqrt{Q_0}$, uniformly in $t$.

The same Young inequalities used above therefore bound $X_t$ by the right side of (19), uniformly in $t$. Weak compactness supplies $\partial_k\nabla_j\psi\in L^2$; subtracting the bounded connection terms and applying lower semicontinuity proves (19). This argument uses the exact form derivative, actual slow coercivity, and controlled parallel transport; it imposes no initial slow Hessian, fast occupation cutoff, or weighted ambient Hessian hypothesis.

Twice differentiating $a=J_0^*\psi$ adds at most
$CN\rho^{-1}\|\nabla_c\psi\|+CN^2\rho^{-2}\|\psi\|$.
These terms are bounded by $C\sqrt\delta\sqrt{Q_0}$, proving (4).

For the power count, $\delta=O((\kappa^2N^8+\kappa^3N^4+\kappa^2N^4\log(2+\rho))\rho^{-2})$. At $p>2k+7$, $\delta=o(N^{-1})$ and
$\sqrt{n_s}A\sqrt{q_\delta[\psi]}=O(\kappa^2N^6/\rho)=o(N^{-1})$ for the states in (5). The other term is smaller. This proves the stated sufficient exponent without assuming an energy-scale Hessian in advance.

## Source and collar

For a pure longitudinal slow cutoff $\eta(c_e)$, the flattened exact kinetic square has no missing-momentum coefficient involving $p_{c_e}$. Consequently

$$
[H,\eta]\psi
=-\nabla_{c_e}\eta\cdot\partial_{c_e}\psi
-\frac12\Delta_{c_e}\eta\,\psi.
\tag{20}
$$

This formula is in the flat slice; before density flattening the coordinate expression includes the Vandermonde drift. Norms of the corresponding physical source agree by the chart unitary.

Let a further cutoff $\theta$ equal one near the derivative support of $\eta$, and suppose $\theta\psi$ belongs to the chart form domain. Define $\ell=\|\nabla\eta\|_\infty$ and $h=\|\Delta\eta\|_\infty$. The already proved full-form coercivity, without a projection argument, gives

$$
\boxed{
\|[H,\eta]\psi\|
\le2\ell\left(q[\theta\psi]+
\mathcal L\rho^{-2}\|\theta\psi\|^2\right)^{1/2}
+\frac h2\|\theta\psi\|.}
\tag{21}
$$

Thus a longitudinal collar with $\ell=O(R^{-1})$, $h=O(NR^{-2})$, local form energy $O(N^{-1})$, and bounded local norm supplies an $O(N^{-1})$ source when $R\gtrsim N$. In the large-separation regime the usual longitudinal radial scales are much larger. If the actual localized state also has the compact slow support required in (4), this proves its energy-scale Hessian from its equation. Any other cutoff factors in that state have their own source terms; (21) does not remove them.

There is also a useful exact control for general slow cutoffs. If $g=\|\nabla_c\theta\|_\infty$, the Clifford symbol and $V\ge\rho^2|z|^2/2$ imply, for every form vector $u$,

$$
\|[D,\theta]u\|^2
\le\frac{8g^2}{\rho^4}q[u]
+g^2\left(\frac12+\frac{8C_0}{\rho^4}\right)\|u\|^2.
\tag{22}
$$

The graph coefficient is small, of order $g\rho^{-2}$, rather than a positive power of $\rho$. Nevertheless a general interior version of (4) requires a localization argument retaining the outer-collar derivative energy: the derivative of a cutoff need not be supported where the cutoff is bounded below. Equation (22) alone does not justify absorbing an unrestricted outer-collar Hessian into an inner estimate. The result proved here is (4) with its explicit equation and support hypothesis, together with the exact source estimate (21).

## Graph control on the actual compressed domain

A separate consequence supplies weighted fast regularity needed for boundary estimates of the exact Schur resolvent. Let $C=QH_\Omega Q$ be the self-adjoint operator associated with the restricted form. Put $T=N\kappa\rho\ge1$. Every $u\in D(C)$, with ambient representative $U$, obeys

$$
\boxed{
\|Vu\|+\|\sqrt V\,\nabla_xU\|
\le CT^7(\|Cu\|+\|u\|).}
\tag{23}
$$

In particular

$$
\||z|^2u\|\le C\rho^{-2}T^7(\|Cu\|+\|u\|),\qquad
\||z|\nabla_xU\|\le C\rho^{-1}T^7(\|Cu\|+\|u\|).
\tag{24}
$$

Membership in $D(H_\Omega)$ is not assumed. To prove it, set
$\mathscr E[u]=K[u]+V[u]+\|u\|^2$,
$D_0=C_FR_c+C_F^2/\rho^2$, where $C_F=24\sqrt{Nd}$ and $R_c^2\le(N-1)\kappa^2\rho^2/2$. Then $D_0\le CT^3$, $|F|\le V/2+D_0$, and

$$
\mathscr E[u]\le C(\|Cu\|^2+T^3\|u\|^2).
$$

Choose smooth bounded concave truncations $W_L=L f(V/L)$ with $f(t)=t$ near zero, $0\le f'\le1$, and $0\le W_L\le V$. Since $\Delta V=16N|x|^2$, one has $\Delta W_L\le16N|x|^2$. For each finite $L$, $QW_Lu$ is an admissible restricted-form test: $W_L$ has bounded physical derivative on the bounded slow chart, and $P$ preserves its form domain.

The projection correction is uniformly controlled in $L$. For $b_L=J_0^*W_Lu$, Gaussian polynomial moments give

$$
\|b_L\|\le CT^4\|u\|,\qquad
\|\nabla_cb_L\|\le CT^4\|\nabla_cu\|+CT^5\|u\|.
$$

The exact vacuum kinetic square gives
$\mathscr E[J_0b]\le C(T^2\|\nabla b\|^2+T^6\|b\|^2)$.
Hence $\mathscr E[PW_Lu]\le CT^{14}\mathscr E[u]$. Because $u\perp PW_Lu$, shifted-form Cauchy–Schwarz yields
$|q(u,PW_Lu)|\le CT^{10}\mathscr E[u]$.

Testing the compressed equation against $QW_Lu$, and integrating the scalar multiplier by parts, now gives

$$
\frac12\int W_L|\nabla_xU|^2+\frac14\|W_Lu\|^2
\le(\|Cu\|+D_0\|u\|)^2
+|q(u,PW_Lu)|+4N\int|x|^2|U|^2.
$$

The right side is at most $CT^{13}(\|Cu\|^2+\|u\|^2)$. Dirichlet traces remove the multiplier boundary term. Fatou's lemma proves (23), and $V\ge\rho^2|z|^2/2$ proves (24). This direct compressed-form argument avoids the unjustified inference that $Cu\in L^2$ implies $Hu\in L^2$.
