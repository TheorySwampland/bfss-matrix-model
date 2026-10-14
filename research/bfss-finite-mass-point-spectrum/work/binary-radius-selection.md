# Quantitative local radius selection

## Result

The forty-ninth batch gives a finite-coupling coercivity estimate in an actual separated-center chart without extracting any internal ground state. Its starting scale depends on finite chart geometry and oscillator norms, but not on a child ground-state radius, moment, weighted gap or compactness threshold.

Write the canonical selected charge in the source coupling convention as $Q_\tau=Q_{\rm kin}+\tau Q_{\rm pot}$, with $\tau\ge1$. Fix a compact proper separated-center chart. Let $c$ denote its block centers, $w$ its internal traceless block variables and $z$ its transverse variable. Choose a fixed smaller center set with $0<a\le |c|\le b$, a fixed physical transverse tube, and a fixed larger chart on which the accepted neutral fast line and its first derivatives have bounded oscillator moments. Constants below may depend on these fixed data and on rank. They remain uniform when the internal support thickness $\epsilon$ is decreased within this larger chart.

For every actual physical graph-domain vector $\psi$ supported in the smaller chart with $|w|\le\epsilon$, the estimate is

$$
\boxed{
\|rQ_\tau\psi\|
\ge
\left[\sqrt{45/8}
-C_{\rm chart}\left(\epsilon+\tau^{-1/4}
+\epsilon^{-1}\tau^{-3/4}\right)\right]\|\psi\|.
}
\tag{1}
$$

Here $r=|x|$ is the original full radius, not the center radius. The state retains all internal and fast fermions and the actual Gauss law. A single fixed charge is used. The proof uses the source's exact slice and neutral fast line at their accepted scope; it does not assume the state is a slow eigenvector or a product of child ground states.

Consequently, after enlarging $C_{\rm chart}$ if necessary, any $0<\delta<\sqrt{45/8}$ admits the explicit local onset

$$
\epsilon\le\frac{\delta}{3C_{\rm chart}},\qquad
\tau\ge
\max\left\{
1,
\left(\frac{3C_{\rm chart}}\delta\right)^4,
\left(\frac{3C_{\rm chart}}{\epsilon\delta}\right)^{4/3}
\right\}.
\tag{2}
$$

Then the coefficient in (1) is at least $\sqrt{45/8}-\delta$. Under the canonical spatial rescaling $X=Rx$, one has $\tau=R^3$ and $r_XQ_1$ is unitarily identified with $r_xQ_\tau$. Thus (2) is also an explicit physical starting radius for this prescribed chart family.

The result quantitatively replaces a local internal-kernel extraction step. It does not yet give a global exterior radius or an upper bound at the natural $n^{5/6}$ scale. The unresolved gluing loss is stated below.

## Arbitrary internal state

On any proper partition with $k\ge2$ blocks, the exact physical slow charge is

$$
Q_s=Q_C+B,\qquad
B=\sum_{\alpha:n_\alpha>1}Q_{\alpha,\tau},
\qquad \{Q_C,B\}=0.
\tag{3}
$$

The center space has dimension $m=9(k-1)\ge9$ in its orthonormal trace metric. Put $r_C=|c|$. The internal charge $B$ commutes with $r_C$. The graded Clifford factors, including the center factor, are retained in (3).

The free weighted Dirac inequality derived in [Global selection by a weighted charge](binary-global-selection.md) is valid with an arbitrary spectator coefficient Hilbert space:

$$
\|r_CQ_C\eta\|^2\ge\frac{(m-2)^2}{8}\|\eta\|^2.
\tag{4}
$$

On a compact common core, anticommutation in (3) gives exactly

$$
\begin{aligned}
\|r_CQ_s\eta\|^2
={}&\|r_CQ_C\eta\|^2+\|r_CB\eta\|^2\\
&+\langle\eta,[Q_C,r_C^2]B\eta\rangle.
\end{aligned}
\tag{5}
$$

The last operator is symmetric, and the actual Clifford symbol gives

$$
\left|\langle\eta,[Q_C,r_C^2]B\eta\rangle\right|
\le\sqrt2\,\|\eta\|\,\|r_CB\eta\|.
\tag{6}
$$

Completing the square proves

$$
\boxed{
\|r_CQ_s\eta\|^2
\ge c_m^2\|\eta\|^2,
\qquad
c_m^2=\frac{(m-2)^2-4}{8}\ge\frac{45}{8}.
}
\tag{7}
$$

This estimate holds for arbitrary physical internal states, at every coupling. In particular, no child zero-state theorem is needed for (7). A version retaining part of the internal form is

$$
\|r_CQ_s\eta\|^2
\ge
\left[\frac{(m-2)^2}{8}-\frac1{2\theta}\right]\|\eta\|^2
+(1-\theta)\sum_\alpha\|r_CQ_{\alpha,\tau}\eta\|^2,
\quad 0<\theta\le1.
\tag{8}
$$

All statements extend by graph closure. One may first truncate the internal operators spectrally, use the free center core with spectators, and then remove those truncations. The multiplication commutator with $r_C$ is bounded, so the closed weighted realization and its adjoint have the expected distributional expressions.

In particular, set $S=r_CQ_s$. Inequality (7) makes $S^*$ onto. For every $\eta$ there is a vector $g$ with

$$
S^*g=\eta,\qquad
\|g\|\le c_m^{-1}\|\eta\|.
\tag{9}
$$

For example, use $g=S(S^*S)^{-1}\eta$. Thus $\zeta_0=r_Cg$ solves $Q_s\zeta_0=\eta$ distributionally. This right inverse will supply the test vector in the actual charge equation; it does not project any internal factor to a kernel.

## Quantitative fast projection

Use the exact source slice unitary, including its density, with $t=\sqrt\tau z$. In these variables the charge is

$$
Q_\tau=\sqrt\tau E(b)+Q_s+R_0(b,t,p_t)
+\tau^{-1/2}\sum_j M_j(b,t)p_{b_j}.
\tag{10}
$$

The fixed-mass parameter is zero. The source formulas include every gauge-spin and density term in $R_0$. Its types are quadratic multiplication in $t$, first-order $tp_t$, and bounded spin and density multipliers. The coefficients of the derivative rows $M_j$ are linear in $t$ and odd in the fast fermions. Let $J\zeta=\chi(b,t)\zeta(b)$ be the normalized even neutral fast section, $P=JJ^*$, and

$$
\eta=J^*\psi,\qquad q=(1-P)\psi,\qquad
G=\|Q_\tau\psi\|+\|\psi\|.
\tag{11}
$$

The source's raw square estimate and the exact slice give, uniformly for $\tau\ge1$,

$$
\|t\psi\|+\|p_t\psi\|
+\tau^{-1/2}\|p_b\psi\|\le C G.
\tag{12}
$$

The qualitative fast projection estimate has the following finite version:

$$
\boxed{\ \|q\|\le C\tau^{-1/4}G.\ }
\tag{13}
$$

To prove it, use the source's even neutral fast cutoff $\rho_M$, equal to one on $|t|\le M$ and zero outside $|t|\le2M$. Equation (12) gives $\|(1-\rho_M)\psi\|\le CG/M$. On its support,

$$
\|t^2\rho_M\psi\|\le 2M\|t\psi\|,
\tag{14}
$$

so every term in $\tau^{-1/2}R\rho_M\psi$ is bounded by $C\tau^{-1/2}(1+M)G$. The cutoff charge commutator is bounded by $CG/M$. Therefore

$$
\|(E+\tau^{-1/2}Q_s)\rho_M\psi\|
\le C\left(M^{-1}+\tau^{-1/2}(1+M)\right)G.
\tag{15}
$$

Every slow potential multiplier anticommutes with $E$. The remaining anticommutator is a fixed linear combination of $p_t,t$ with bounded slow Clifford coefficients. Its expectation on $\rho_M\psi$ is bounded by $CG^2$, uniformly for $M\ge1$, using (12). Squaring (15), dropping the nonnegative slow square and applying the fast gap gives

$$
\|(1-P)\rho_M\psi\|
\le C\left(M^{-1}+\tau^{-1/2}(1+M)+\tau^{-1/4}\right)G.
\tag{16}
$$

The choice $M=\tau^{1/4}$ and the fast tail bound prove (13). This uses the complete fast complement, with no imposed occupation cutoff on the input state.

## Actual projected equation

Let $\zeta$ be a physical slow test supported in the larger chart. Applying (10) to $J\zeta$ gives the exact weak comparison with $JQ_s\zeta$. The fast term vanishes. The source's diagonal cancellation states that, after the explicitly $\tau^{-1/2}$-small coefficients are set aside, the additional diagonal multiplication coefficient is smooth and zero at $w=0$. It is therefore bounded by $C(\epsilon+\tau^{-1/2})$ on the present support.

There is also an exact parity cancellation for every derivative row:

$$
J^*M_jJ=0,\qquad J^*M_j(\partial_{b_j}J)=0.
\tag{17}
$$

Indeed $\chi$ and every parameter derivative of $\chi$ are even in the fast fermions, whereas $M_j$ is odd. Thus the seemingly dangerous $\tau^{-1/2}p_b$ term has no diagonal part, even before taking a limit.

The other off-diagonal rows have bounded norms after moving a fast derivative onto the Gaussian bra when necessary. Consequently

$$
\begin{aligned}
\big|\langle\eta,Q_s\zeta\rangle
-\langle Q_\tau\psi,J\zeta\rangle\big|
\le{}&C(\epsilon+\tau^{-1/2})\|\eta\|\|\zeta\|\\
&+C\|q\|\left(\|\zeta\|
+\tau^{-1/2}\|p_b\zeta\|\right).
\end{aligned}
\tag{18}
$$

The ordinary physical slow square controls the last derivative. Its fermion term depends only on the internal traceless blocks and has norm at most $C\tau\epsilon$ on $|w|\le2\epsilon$; the centers contribute no Yukawa multiplier. Positivity of the bosonic potential then yields

$$
\tau^{-1/2}\|p_b\zeta\|
\le C\left(\tau^{-1/2}\|Q_s\zeta\|
+\sqrt\epsilon\|\zeta\|\right).
\tag{19}
$$

Equations (18)–(19) are estimates in the dual of the slow graph norm. They do not assert an unproved strong estimate on $p_bq$.

To finish, use (9) for the actual $\eta$ and choose a smooth invariant cutoff $\kappa(b)$ equal to one near its slow support. Its support lies in the larger center chart and $|w|\le2\epsilon$, with $|\nabla\kappa|\le C/\epsilon$. Put $\zeta=\kappa r_Cg$. Then

$$
\begin{aligned}
\langle\eta,Q_s\zeta\rangle&=\|\eta\|^2,\\
\|\zeta/r_C\|&\le c_m^{-1}\|\eta\|,\\
\|\zeta\|&\le C\|\eta\|,\\
\|Q_s\zeta\|&\le C(1+\epsilon^{-1})\|\eta\|.
\end{aligned}
\tag{20}
$$

The first identity follows because $Q_s(r_Cg)=\eta$ and the cutoff commutator vanishes on the support of $\eta$. These are legitimate graph-domain tests: after the slow cutoff, the exact charge square and local elliptic regularity give the first derivatives required in (18). Gaussian moments place their lifts in the local charge domain. Core approximation then proves the same identities for the original graph-domain state.

The full radius satisfies exactly $r^2=r_C^2+|w|^2+\tau^{-1}|t|^2$ on the slice. Therefore

$$
\|J\zeta/r\|\le\|\zeta/r_C\|,
\qquad
|\langle Q_\tau\psi,J\zeta\rangle|
\le c_m^{-1}\|rQ_\tau\psi\|\|\eta\|.
\tag{21}
$$

Normalize $\|\psi\|=1$. If $\|rQ_\tau\psi\|\ge\sqrt{45/8}$ there is nothing to prove. Otherwise the fixed lower radius on the support bounds $G$ uniformly. Equations (13) and (11) give $\|\eta\|^2=1-\|q\|^2\ge1-C\tau^{-1/2}$. Substituting (19)–(21) into (18) and dividing by $\|\eta\|$ proves (1), with the finitely many small-$\tau$ cases absorbed into its constant.

## Finite internal kernel projection

A separate consequence of the preceding batch's positive weighted gap is useful if a later gluing argument does need actual child kernels. For a nontrivial block, let $\gamma_n>0$ be the gap of $(rQ_{n,1})^*(rQ_{n,1})$ above its one-dimensional kernel, and let $\Pi_{n,\tau}$ project onto the actual scaled ground state at coupling $\tau$.

The unitary coupling dilation identifies $|w|Q_{n,\tau}$ with $rQ_{n,1}$. Hence for any physical internal vector, with arbitrary spectators,

$$
\|(1-\Pi_{n,\tau})f\|^2
\le\gamma_n^{-1}\||w|Q_{n,\tau}f\|^2.
\tag{22}
$$

If $|w_\alpha|\le\epsilon_\alpha$ on a physical slow vector $\eta$, the commuting block projections and the exact block square identity give

$$
\boxed{
\left\|\left(1-\prod_\alpha\Pi_{n_\alpha,\tau}\right)\eta\right\|^2
\le
\max_\alpha\frac{\epsilon_\alpha^2}{\gamma_{n_\alpha}}
\,\|Q_s\eta\|^2.
}
\tag{23}
$$

This is an actual finite-coupling projection, not a subsequence statement. It has no child moment or radius premise. The projected vector may extend beyond the support of $\eta$; the norm of that extension is included in the error in (23). Rank dependence of the $\gamma_n$ is still unknown. Neither (22) nor (23) is needed for (1).

## Gluing obstruction

For a partition of unity $\sum_j\chi_j^2=1$, the exact weighted IMS identity is

$$
\sum_j\|rQ_\tau(\chi_j\psi)\|^2
=\|rQ_\tau\psi\|^2
+\frac12\int r^2\sum_j|\nabla\chi_j|^2|\psi|^2.
\tag{24}
$$

Applying (1) to every localized state and summing would subtract the last term. A fine separated-center covering can have weighted derivatives much larger than $45/8$; increasing $\tau$ does not shrink this loss. Thus a finite covering by the present charts is not itself a global exterior estimate. The source's profile proof avoided this particular loss through compatible global profile gluing. Quantifying that gluing, or constructing a global test operator with controlled commutators, is the remaining step before (1) can locate the radial scale.

More precisely, if chart $j$ has local coefficient $c_j$ and every exterior point is covered, the direct IMS method requires a positive lower bound on

$$
\sum_j c_j^2\chi_j(x)^2
-\frac{r(x)^2}{2}\sum_j|\nabla\chi_j(x)|^2.
\tag{24a}
$$

The current construction supplies the $c_j$ and their finite onset, but not a positive rank-controlled bound in (24a). Merely enlarging the coupling addresses the local remainder, not this geometric deficit. Changing the selected charge between charts also requires a new comparison: the weighted forms $\|rQ_v f\|^2$ are not identified merely by the unweighted physical identity $Q_v^2=H$.

There is an independent coverage limitation for the fixed-threshold small-block frame of [Actual capture across a fixed gap](core-gap-capture.md). It holds already on actual low-energy spectral packets, rather than only on a classical commuting example.

Let

$$
T=\operatorname{diag}(t_1,\ldots,t_N),\qquad
t_j=\sqrt{\frac{12}{N(N^2-1)}}\left(j-\frac{N+1}{2}\right).
\tag{25}
$$

Then $\operatorname{Tr}T^2=1$, the configuration $\omega_*=(T,0,\ldots,0)$ commutes, and its angular fermion frequency is

$$
\mu(\omega_*)
=\|\operatorname{ad}_T\otimes\gamma^1\|
=\sqrt{\frac{12(N-1)}{N(N+1)}}.
\tag{26}
$$

Fix $N$ and a threshold $a>\mu(\omega_*)$. Choose a compact ordered-diagonal center neighborhood of $\omega_*$ with a strict frequency margin below $a$ and strictly positive first-component gaps. A normalized Cartan packet $\chi_R(b)=R^{-9(N-1)/2}\chi(b/R)$ has derivative norm $O_{N,a}(R^{-1})$. Multiply it by the even neutral fast vacuum and a fixed even center-fermion vector, then reconstruct through the exact slice unitary. On this support, every fast frequency is comparable to $R$; the fast coordinate moments are $O_{N,a}(R^{-p/2})$, momentum moments are $O_{N,a}(R^{p/2})$, and center derivatives of the vacuum cost $O_{N,a}(R^{-1})$.

The full charge formula therefore costs $O_{N,a}(R^{-1})$: the quadratic transverse multiplier, gauge-spin and density terms have that order, and the mixed derivative term is smaller. A fast cutoff at $|z|\le R^{-1/2+\vartheta}$, with $0<\vartheta<1/2$, changes the norm and charge only by polynomial factors times $e^{-c_{N,a}R^{2\vartheta}}$. This gives actual normalized smooth compact even physical vectors with

$$
q_N[\psi_R]\le C_{N,a}R^{-2},\qquad
\operatorname{supp}\psi_R\subset
\{R/2<r<3R,\ \mu<a\}.
\tag{27}
$$

All constants in this construction may depend on the fixed rank. No uniform-rank trial estimate is asserted.

Remove the actual zero-state component before projecting spectrally. Escaping support gives $\langle\Omega_N,\psi_R\rangle\to0$. For every fixed $\varepsilon>0$, spectral Markov applied to the normalized orthogonalized vector shows that its projection into $\mathbf1_{(0,\varepsilon]}(H_N)$ has discarded norm $O_{N,a,\varepsilon}(R^{-1})$. The resulting normalized actual positive-window vectors $\Phi_R$ satisfy

$$
\|\mathbf1_{\{\mu\ge a\}}\Phi_R\|\longrightarrow0,
\qquad
\|\mathbf1_{\{r\le A\}}\Phi_R\|\longrightarrow0
\quad\text{for every fixed }A.
\tag{28}
$$

Thus iterating a fixed-$a$ high-frequency frame cannot exhaust general actual low-energy packets without a mechanism for the diffuse $\mu=O(N^{-1/2})$ sector. Equation (28) is not a statement about the globally selected ground state, Spin(9)-singlet vectors or positive spectral atoms.

## Source

The local input is the exact slice, neutral fast line, raw estimate and diagonal compression in the supplied manuscript's [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). Its [profile argument](../input/openai/threshold-bound-state/sections/06-profiles.tex) supplies the comparison with the earlier qualitative extraction and gluing procedure. The weighted free Dirac inequality and positive child weighted gap are accepted from [the forty-eighth batch](binary-global-selection.md). The fixed-gap frame is used at the scope stated in [its capture note](core-gap-capture.md). The arbitrary-internal estimate, finite projection rate, projected dual estimate, explicit local onset and finite child projection are new derivations here. No external source search is used in this batch.

## Global onset continuation

The fiftieth-batch [global onset theorem](binary-global-onset.md) now glues the same-partition atlas and controls the cross-stratum weighted IMS loss. It proves $\|rQ_N\psi\|\ge2\|\psi\|$ outside a finite recursively specified $R_N=K_N\max(1,R_m:m<N)$, without child ground moments or a compact quantum threshold. The rank growth of the finite geometric constants $K_N$ remains uncontrolled, so a natural-radius bound does not follow.
