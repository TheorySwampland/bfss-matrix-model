# All-rank zero-energy Hardy estimate and Green operator

Date: 2026-10-12. Status: a consequence of the accepted threshold manuscript's profile compactness, norm exhaustion, and full-space derivative lower limit, followed by a weighted-form argument. At every fixed rank, the actual physical Hamiltonian has an exterior inverse-square Hardy estimate with every constant below $49/8$. It gives an explicit open weight interval for the zero-energy exterior inverse, rules out additional sufficiently mild zero resonances, and yields a weighted zero Green operator. The deductions below await independent review. No positive-energy limiting absorption principle or higher-rank eigenvalue existence is inferred.

## Result

Fix $N\ge2$, coupling one, the physical gauge-invariant Hilbert space, and

$$
r=|X|,\qquad \rho=(1+r^2)^{1/2},\qquad
q_N[u]=\|Q u\|^2=\langle u,H_Nu\rangle.
\tag{1}
$$

Here $Q$ is any real unit-spinor supercharge. On the physical core it has the scalar Clifford symbol $\|[Q,f]u\|^2=\tfrac12\||\nabla f|u\|^2$. The following statements hold for the actual operator, with all angular types and both conjugation signs retained.

* For every $\gamma<49/8$ there is $R_{N,\gamma}$ such that

    $$
    q_N[u]\ge\gamma\|r^{-1}u\|^2,
    \qquad \operatorname{supp}u\subset\{r>R_{N,\gamma}\}.
    \tag{2}
    $$

* With a sufficiently large exterior Dirichlet boundary, $H_N$ at zero is an isomorphism between the weighted charge-form spaces specified below for every

    $$
    -\frac92<q<\frac52.
    \tag{3}
    $$

* Every physical distributional zero solution in $L^2_{-s}$ for some $0<s<9/2$ is an actual $L^2$ zero mode. Here $L^2_t=\{u:\rho^t u\in L^2\}$. In particular, the statement excludes extra resonances in this weight range; it does not exclude the ground state.

* Let $\Pi_0$ be the actual zero-mode projection and $\mu>0$. There is $c_{N,\mu}>0$ such that

    $$
    H_N+\mu\Pi_0\ \ge\ c_{N,\mu}\rho^{-2}
    \tag{4}
    $$

    as quadratic forms. Thus, for $s\ge1$, the weighted zero Green operator with the zero eigenspace removed is bounded. It is compact when $s>1$.

* For $s>1$, the zero-reduced resolvent converges in operator norm to that Green operator as $z\to0$ in every fixed sector separated from the positive real axis. For $s=1$ the same construction proves strong convergence. The full continuous projection can replace the zero-reduced projection.

The sector restriction in the last statement is essential to the argument. This is weaker in approach direction than the earlier [SU(2) zero-resolvent theorem](su2-zero-resolvent.md), but it applies at every fixed rank and does not first require positive-energy scattering theory. No constant uniform in $N$ is claimed.

## Accepted input

The source is [Section 6 of the supplied threshold manuscript](../input/openai/threshold-bound-state/sections/06-profiles.tex), at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`: Proposition `prop:profile-compactness`, Proposition `prop:profile-liminf`, Lemma `lem:collision-removal`, and equation `prof:annulus-norm-exhaustion`. The domains and Clifford symbol are given in [Section 2](../input/openai/threshold-bound-state/sections/02-algebra.tex). These results have the accepted authority assigned in [input/README.md](../input/README.md).

The source derives a weighted-charge estimate by applying the profile Hardy inequality to $rF_j$ and then subtracting the commutator with $r$. The improvement used here is to apply the same derivative lower limit directly to $F_j$. It preserves the inverse-square norm and avoids that triangle-inequality loss. No new profile theorem is assumed.

## Exterior Hardy constant

Fix $0<a<b<\infty$. Suppose $h_j\to\infty$ and $F_j$ are normalized physical vectors supported in $a\le r\le b$. It suffices to treat a subsequence with bounded $\|D_u(h_j,0)F_j\|$, since otherwise the desired lower bound is immediate. The accepted profile theorem and collision-removal statement then give proper-cluster profiles $F_C$, with

$$
\begin{aligned}
\liminf_j\|D_u(h_j,0)F_j\|^2
&\ge \sum_{C\text{ proper}}\|D_u^C(0)F_C\|^2,\\
\sum_C\|F_C\|^2&=1.
\end{aligned}
\tag{5}
$$

The center space of a $k$-cluster profile has dimension $d_C=9(k-1)\ge9$. In its orthonormal trace coordinates, the squared profile charge is the free center Hamiltonian $-\Delta_c/2$, tensored with the internal zero-mode space. Consequently its full-space Hardy inequality is

$$
\|D_u^C(0)F_C\|^2
=\tfrac12\|\nabla_c F_C\|^2
\ge\frac{(d_C-2)^2}{8}\||c|^{-1}F_C\|^2
\ge\frac{49}{8}\||c|^{-1}F_C\|^2.
\tag{6}
$$

On this fixed annulus, $r^{-2}$ is bounded and restricts to $|c|^{-2}$ on every proper stratum. The source's norm-measure convergence and exhaustion therefore also give

$$
\lim_j\|r^{-1}F_j\|^2
=\sum_C\||c|^{-1}F_C\|^2
\tag{7}
$$

after taking a subsequence. Combining (5)--(7) proves that for every $\gamma_1<49/8$ the uniform annular inequality

$$
\|D_u(h,0)F\|^2\ge\gamma_1\|r^{-1}F\|^2
\tag{8}
$$

holds once $h$ is sufficiently large. Indeed, a violating normalized sequence would have $\|r^{-1}F_j\|^2\ge b^{-2}$ and would contradict the strict gap between $\gamma_1$ and $49/8$.

Dilation $X=s\xi$ replaces the coupling by $hs^3$ and scales both sides of (8) by $s^{-2}$. For a logarithmic partition $\{\chi_j(\log r)\}$ with width $A$, the exact unweighted charge IMS identity is

$$
\sum_jq_N[\chi_j u]
=q_N[u]+\frac12\int\sum_j|\nabla\chi_j|^2|u|^2,
\qquad
\sum_j|\nabla\chi_j|^2\le\frac{C}{A^2r^2}.
\tag{9}
$$

Given $\gamma<49/8$, choose $\gamma<\gamma_1<49/8$, then $A$ so that $C/(2A^2)<\gamma_1-\gamma$, and only afterward choose the exterior radius. Every partition member meeting the support then satisfies the dilated version of (8). Summation proves (2). The estimate first holds on the physical compact smooth core and extends to the exterior form closure. The endpoint $49/8$ is not asserted on any one exterior region.

## Weighted exterior inverse

Choose $\gamma>0$ in (2) and write $\Omega_R=\{r>R\}$. Let $\mathcal E_R$ be the completion of compactly supported smooth physical sections in $\Omega_R$ for the norm $q_N^{1/2}$. Hardy controls their $r^{-1}$ norm. On every compact subset, it also controls $L^2$; local ellipticity of $Q$ then controls $H^1$. Thus the completion has an unambiguous distributional realization and zero Dirichlet trace at the finite boundary. It is a homogeneous charge-form space; it need not lie globally in unweighted $L^2$.

For any real $q$, define $\mathcal Z_q$ as the completion of that same core for

$$
\|u\|_{\mathcal Z_q}^2
=\|r^qu\|^2+\|r^{q+1}Qu\|^2.
\tag{10}
$$

Multiplication by $r^{q+1}$ is an isomorphism from $\mathcal Z_q$ to $\mathcal E_R$, with equivalent norms. This follows from the Clifford commutator and (2); it does not require a global estimate of the free gradient by $H_N$.

Set $a=q+1$. On compact tests consider

$$
b_a(v,w)=q_N(r^{-a}v,r^a w).
\tag{11}
$$

After commuting the scalar weights through $Q$, this is a bounded form on $\mathcal E_R\times\mathcal E_R$. The mixed terms in $b_a(v,v)$ are purely imaginary, so

$$
\operatorname{Re} b_a(v,v)
=q_N[v]-\frac{a^2}{2}\|r^{-1}v\|^2
\ge\left(1-\frac{a^2}{2\gamma}\right)q_N[v].
\tag{12}
$$

Lax--Milgram therefore gives an isomorphism

$$
H_{N,R}^{\mathrm D}:\mathcal Z_q
\longrightarrow\mathcal W_{q+2},
\qquad
\mathcal W_{q+2}:=(\mathcal Z_{-q-2})^*,
\qquad |q+1|<\sqrt{2\gamma}.
\tag{13}
$$

The duality is distributional extension of the physical $L^2$ pairing. In particular,

$$
L^2_{q+2}(\Omega_R)\subset\mathcal W_{q+2},
\qquad
\|G_{R,q}(0)f\|_{\mathcal Z_q}
\le C_{q,N,R}\|r^{q+2}f\|.
\tag{14}
$$

This is the actual Hamiltonian inverse; no channel truncation or Feshbach remainder occurs in (13). Taking $\gamma$ arbitrarily close to $49/8$ gives exactly the open interval (3). For any compact subinterval of (3), one may choose one radius that works for all its weights.

The inverses agree on common data in their respective source spaces. For $q_1>q_2$, the inclusion $\mathcal Z_{q_1}\subset\mathcal Z_{q_2}$ and uniqueness in $\mathcal Z_{q_2}$ prove this. Whenever two weights are compared, enlarge the radius once so both estimates hold.

## Zero resonance and ground-state moment

Let $H_Nu=0$ distributionally, with $\rho^{-s}u\in L^2$, $0<s<9/2$. Local ellipticity makes $u$ smooth. Choose a radial $\theta$ that vanishes near the exterior boundary and is one beyond a fixed larger radius. Then

$$
H_N(\theta u)=[H_N,\theta]u=:f,
\tag{15}
$$

where $f$ is compactly supported and locally square-integrable.

A weighted Caccioppoli argument gives $\theta u\in\mathcal Z_{-s}$. For clarity, apply the exact charge localization identity to a compact outer cutoff times $r^{1-s}\theta u$. The equation vanishes outside the fixed inner collar. The derivatives of $r^{1-s}$ contribute at most $C\|r^{-s}u\|^2$, while the outer-cutoff derivative contributes at most the same weighted norm on its moving annulus. The latter tends to zero. Monotone bounded-weight approximation yields

$$
\|r^{1-s}Q(\theta u)\|<\infty.
\tag{16}
$$

Together with $r^{-s}\theta u\in L^2$, this proves the claim. Outer graph cutoffs show membership in the completion, rather than only finiteness of the displayed norm.

The solution $v=G_{R,0}(0)f$ lies in $\mathcal Z_0\subset\mathcal Z_{-s}$, and $q=-s$ is in (3). Uniqueness in (13) implies $\theta u=v\in L^2$. Thus $u\in L^2$ globally. The same cutoff identity now gives $Qu\in L^2$ and $q_N[u]=0$; the accepted maximal-domain statement identifies $u$ with an actual zero mode. This proves the resonance assertion without assuming in advance that a distributional zero solution is in the self-adjoint domain.

The same reasoning gives a useful inhomogeneous version: if $H_Nu=g$, $u\in L^2_{-s}$ with $0<s<9/2$, and $\rho^2g\in L^2$, then $u\in L^2$. In the Caccioppoli identity the new pairing is bounded by

$$
\big|\langle r^{2-2s}\theta^2u,g\rangle\big|
\le C_R\|r^{-s}u\|\|r^2g\|.
\tag{17}
$$

The right side of (15) becomes $\theta g+[H_N,\theta]u\in L^2_2$, and the same uniqueness argument applies.

For an $L^2$ zero mode $\phi$, weighted Caccioppoli with $s=0$ first gives $\theta\phi\in\mathcal Z_0$. The source in (15) is compactly supported, so compatibility with every $G_{R,q}(0)$, $0\le q<5/2$, yields

$$
\|\rho^q\phi\|\le C_{q,N}\|\phi\|,
\qquad 0\le q<5/2.
\tag{18}
$$

The compact-collar source is bounded by the local elliptic estimate and $Q\phi=0$. This recovers the earlier [zero-mode moment](zero-mode-moment.md) directly from the stronger Hardy estimate. Uniform tail tightness from any positive $q$ in (18), together with local ellipticity and Rellich compactness, makes $\ker H_N$ finite-dimensional. No existence or uniqueness theorem is needed for this particular finiteness deduction. In particular, every vector in this finite-dimensional space has $\rho^2\phi\in L^2$.

## Global Hardy estimate after the ground-state shift

An inner/exterior IMS partition and (2) give, for some fixed compact region $K$,

$$
\|\rho^{-1}u\|^2
\le C q_N[u]+C_K\|\mathbf1_Ku\|^2.
\tag{19}
$$

Suppose (4) failed. There would be form-domain vectors $u_j$ with

$$
\|\rho^{-1}u_j\|=1,
\qquad
q_N[u_j]+\mu\|\Pi_0u_j\|^2\longrightarrow0.
\tag{20}
$$

The weighted norm bounds $L^2$ on every compact set, and $Qu_j\to0$ supplies local $H^1$ bounds. After a subsequence, $u_j\to u$ strongly in local $L^2$, with $u\in L^2_{-1}$ and $Qu=0$. The zero-resonance result implies that $u$ is an actual $L^2$ zero mode.

For every normalized zero mode $\phi$, (18) implies $\rho\phi\in L^2$. Hence

$$
|\langle\mathbf1_{r>L}u_j,\phi\rangle|
\le\|\rho^{-1}u_j\|\|\mathbf1_{r>L}\rho\phi\|
\longrightarrow0
\tag{21}
$$

uniformly in $j$. Local convergence and finite-dimensionality therefore give $\Pi_0u_j\to\Pi_0u=0$. Since $u$ is itself a zero mode, $u=0$. Equation (19) now contradicts the unit weighted norm in (20). This proves (4).

## Zero Green operator

Write

$$
A=H_N+\mu\Pi_0,\qquad P=1-\Pi_0,\qquad W_s=\rho^{-s}.
\tag{22}
$$

The global form estimate makes $W_1A^{-1/2}$ bounded on its initial dense spectral domain, hence bounded by extension. Its adjoint gives the bounded operator $A^{-1/2}W_1$. For $s\ge1$, define

$$
B_s=P A^{-1/2}W_s,
\qquad
G_{N,P,s}(0)=B_s^*B_s.
\tag{23}
$$

The inverse half-power in this notation is understood through that bounded extension. It need not map an arbitrary unweighted vector to an unweighted spatial function before the left weight is applied. Thus (23) does not presume a spectral gap at zero.

For $s>1$, $B_s$ is compact. To see this, use its adjoint $W_sA^{-1/2}P$. The global Hardy estimate controls $\rho^{-1}A^{-1/2}P$, while its charge form is bounded by the input norm. Local ellipticity and Rellich compactness make its restriction to each fixed ball compact. Its tail is bounded by

$$
\|\mathbf1_{r>L}W_sA^{-1/2}P\|
\le C(1+L^2)^{(1-s)/2}.
\tag{24}
$$

The local assertion may first be proved after positive lower and finite upper spectral cutoffs and then passed to the homogeneous form completion. Equation (24) gives norm convergence of the compact local restrictions. The Green operator in (23) is therefore bounded, positive, and compact for $s>1$.

For $z\notin[0,\infty)$, spectral calculus gives the exact identity

$$
W_s(H_N-z)^{-1}P W_s
=B_s^*\frac{H_N}{H_N-z}B_s.
\tag{25}
$$

Fix $\vartheta>0$ and let $z\to0$ with

$$
\operatorname{dist}(z,[0,\infty))\ge\vartheta |z|.
\tag{26}
$$

The multiplier $t/(t-z)$ is uniformly bounded for $t\ge0$ and tends to one for every $t>0$. Since $P$ removes the zero atom, it tends strongly to the identity on $P\mathcal H$. Compactness of $B_s$ makes the right side of (25) converge in operator norm to $B_s^*B_s$ for $s>1$. Boundedness alone gives strong convergence for $s=1$.

All these statements remain valid with $P$ replaced by any reducing projection dominated by $1-\Pi_0$, in particular the full continuous spectral projection. The stronger choice $P=1-\Pi_0$ retains every positive eigenvalue and still proves the sectorial zero limit. It does not control approach to positive eigenvalue poles.

## Consequence and remaining boundary

For a normalized positive eigenvector, orthogonality to $\Pi_0$ and (4) give

$$
\|\rho^{-1}\psi_E\|^2\le C_{N,\mu}E,
\qquad
\|\mathbf1_{r\le L}\psi_E\|^2
\le C_{N,\mu}(1+L^2)E.
\tag{27}
$$

Thus any positive-eigenvalue sequence tending to zero must escape every fixed compact region. This quantitative necessary condition neither produces nor excludes such a sequence.

The present argument proves zero-energy coercivity and a sectorial zero limit. It does not provide the positive-axis boundary values needed for a higher-rank LAP, control interacting continuous cluster necks at positive total energy, calculate the finite SU(3) matching matrix, or determine the Atlas assertion. The natural next use is as an actual all-rank input for the low internal-energy strip of a future cluster argument; that gluing still requires its own proof.
