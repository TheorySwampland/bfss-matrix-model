# Zero-mode spatial moment

Date: 2026-10-12. Status: a consequence of the accepted threshold manuscript, with the cutoff argument made explicit. The threshold-channel criterion below is conditional and does not establish a first spatial moment for positive BFSS eigenfunctions.

## Result

For the specified physical BFSS operator at every finite rank, every zero mode satisfies

\[
H_N\psi=0
\quad\Longrightarrow\quad
\int (1+|X|)^p|\psi(X)|^2\,dX<\infty
\qquad(0\le p<5).
\tag{1}
\]

This follows from the accepted exterior charge estimate and its stated fixed-annulus constant. It is not a new claim of ground-state existence or uniqueness. In particular, the internal zero modes used in ground-cluster channels have finite first and second spatial moments. No endpoint claim is made at $p=5$.

The source is [Section 6 of the supplied threshold manuscript](../input/openai/threshold-bound-state/sections/06-profiles.tex), Proposition `prop:exterior-estimate`, equation `prof:fixed-annulus-bound`, and the following logarithmic IMS argument, at commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. The charge-domain and commutator statements are [Section 2, Lemma `lem:domains` and equation `alg:symbol`](../input/openai/threshold-bound-state/sections/02-algebra.tex). These inputs retain the authority assigned by [input/README.md](../input/README.md).

## Exterior constant

Write $r=|X|$ and let $Q$ be any one real unit-spinor charge at coupling one. The source proves the fixed-annulus lower limit

\[
\liminf_{h\to\infty}\|rD_u(h,0)F_h\|
\ge L_*:=\frac{5}{2\sqrt2}
\tag{2}
\]

for normalized vectors supported in any fixed compact annulus away from zero. The displayed proposition subsequently chooses a convenient weaker constant $1/\sqrt2$. Its same argument gives the following stronger range: for every

\[
0<c<L_*,
\]

there is $R_{N,c}<\infty$ such that

\[
\|rQF\|\ge c\|F\|,
\qquad \operatorname{supp}F\subset\{r>R_{N,c}\},
\tag{3}
\]

for compactly supported physical graph-domain vectors.

Here is the parameter choice. Choose $b$ with $c<b<L_*$. For a logarithmic annulus of width $A$, equation (2) gives an annular lower bound $b$ once the dilated coupling exceeds a threshold depending on $A,b,N$. The source's logarithmic partition has weighted IMS error at most $C/A^2$. Choose $A$ sufficiently large that $C/A^2<b^2-c^2$, then choose the exterior radius so every partition member obeys that annular bound. Summing gives

\[
\|rQF\|^2\ge\left(b^2-\frac C{A^2}\right)\|F\|^2
\ge c^2\|F\|^2.
\]

The radius may depend on $c$ and become large as $c\uparrow L_*$. The constant $L_*$ itself is not asserted to hold on one fixed exterior region.

## Cutoff proof

Supersymmetric positivity gives $Q\psi=0$ for every zero mode. Fix $0\le s<5/2$ and choose

\[
\frac s{\sqrt2}<c<L_*.
\]

Take a smooth radial function $\chi$ that vanishes on a neighborhood of $r\le R_{N,c}$ and equals one for $r\ge R_1$, with fixed $R_1>R_{N,c}$. For $M>R_1$, set

\[
w_M(r)=\min(r^s,M^s),\qquad F_M=\chi w_M\psi.
\]

Lipschitz weights suffice; they can also be smoothed without changing the estimates. At fixed $M$, the multiplier is bounded, $F_M\in L^2$, and the maximal-domain statement gives

\[
QF_M=[Q,\chi w_M]\psi.
\]

The Clifford symbol satisfies $\|[Q,f](X)\|=|\nabla f(X)|/\sqrt2$. Since $r|w_M'|\le s w_M$,

\[
\|rQF_M\|
\le\frac{s}{\sqrt2}\|F_M\|+C_{\chi,s,\psi},
\tag{4}
\]

where the second term comes from the fixed support of $\nabla\chi$. On that support $w_M=r^s$, so this constant is independent of $M>R_1$. Equation (4) also proves $rQF_M\in L^2$ at each fixed $M$.

To apply (3), choose an outer radial cutoff $\eta_L$ equal to one for $r\le L$ and zero for $r\ge2L$, with $|r\nabla\eta_L|\le C$. Then

\[
rQ(\eta_LF_M)=\eta_LrQF_M+r[Q,\eta_L]F_M.
\]

The first term converges to $rQF_M$ in $L^2$. The second obeys

\[
\|r[Q,\eta_L]F_M\|
\le C\|\mathbf1_{\{L<r<2L\}}F_M\|\longrightarrow0.
\tag{5}
\]

Only the already established $F_M\in L^2$ is used in (5); no spatial moment of $\psi$ is assumed. The compact graph-domain estimate (3) therefore passes to $F_M$. Combining it with (4) gives

\[
\left(c-\frac s{\sqrt2}\right)\|F_M\|
\le C_{\chi,s,\psi}
\]

uniformly in $M$. Monotone convergence proves $r^s\psi\in L^2$ outside the fixed ball, and the bounded interior causes no difficulty. This is (1), with $p=2s$. The [moment equivalence](eigenfunction-moment.md) then gives finite separate kinetic, quartic, and absolute Yukawa expectations for these zero modes.

For $E>0$, the same computation contains $\chi w_M Q\psi$, which does not vanish. Multiplication by $r$ prevents controlling that term with the assumed $L^2$ norm alone. Thus this source consequence does not remove the missing moment hypothesis for positive eigenstates.

## Threshold channel

Consider a partition into $k\ge2$ clusters and use orthonormal trace-metric center coordinates. Their dimension and measure are exactly

\[
d=9(k-1),\qquad r^{d-1}\,dr\,d\omega.
\]

The source's [Section 6 profile space](../input/openai/threshold-bound-state/sections/06-profiles.tex) includes no extra orbit-volume factor in this measure. Suppose a justified reduction at an internal threshold $E$ gives the homogeneous exterior operator

\[
H_{\mathrm{eff}}-E
=-\frac12\left(\partial_r^2+\frac{d-1}{r}\partial_r\right)
+\frac{A}{2r^2}
+\mathcal R,
\tag{6}
\]

where $A$ is the self-adjoint angular operator, including any Berry connection and genuine inverse-square interaction. First take one isolated angular eigenvalue $a$ and $\mathcal R=0$. Define

\[
\nu^2=\frac{(d-2)^2}{4}+a.
\]

For real $\nu>0$, the subordinate radial branch is

\[
f_-(r)=r^{-(d-2)/2-\nu}.
\]

Its radial norm density is $r^{1-2\nu}$ and its first-moment density is $r^{2-2\nu}$. Consequently,

\[
f_-\in L^2\ \Longleftrightarrow\ \nu>1,
\qquad
\int r|f_-|^2r^{d-1}\,dr<\infty
\ \Longleftrightarrow\ \nu>\frac32.
\tag{7}
\]

At $\nu=1$ the norm diverges logarithmically; at $\nu=3/2$ the first moment diverges logarithmically. A scalar homogeneous remainder $O(r^{-2-\epsilon})$, $\epsilon>0$, preserves the leading subordinate power and these endpoint divergences. Coupled forcing or longer-range corrections require a separate argument; they can create logarithmic factors. For a coupled angular space, a uniform spectral margin above $\nu=3/2$ is a sufficient condition. Checking individual modes without controlling spectral accumulation at that value is insufficient.

If $A\ge0$, then $d\ge9$ gives $\nu\ge7/2$. Every subordinate branch then has finite moments of all orders $p<5$, uniformly at the lowest angular edge. In a scalar angular mode with a potential $-\kappa/r^2$ and relative kinetic energy $-\Delta/(2\mu)$,

\[
\nu^2=\left(\ell+\frac{d-2}{2}\right)^2-2\mu\kappa.
\]

At $d=9$, $\ell=0$, the exceptional interval is

\[
\frac5\mu\le\kappa<\frac{45}{8\mu}:
\quad f_-\in L^2\ \text{but}\ \langle r\rangle=\infty.
\tag{8}
\]

Equivalently, in (6), this interval is $-45/4<a\le-10$. Thus nine-dimensional relative motion supplies a substantial centrifugal margin, but dimension alone does not prove the moment if an attractive inverse-square term has not been controlled.

## Form criterion

A sufficient condition can be stated directly for the actual operator, without identifying individual asymptotic branches. Suppose $\psi$ is an $E$ eigenfunction in a reducing sector preserved by radial multipliers, and for all exterior-supported sector vectors one proves

\[
q_H[u]-E\|u\|^2
\ge\gamma\int r^{-2}|u|^2,
\qquad \gamma>\frac98.
\tag{9}
\]

Then $\psi$ has finite first spatial moment. Indeed, apply the exact eigenfunction localization identity to $u=\chi\min(r^s,M^s)\psi$, with an inner cutoff as above. The exterior derivative obeys $|\nabla w_M|\le s w_M/r$, while every term involving $\nabla\chi$ is supported on a fixed compact annulus. Therefore

\[
\left(\gamma-\frac{s^2}{2}\right)
\int r^{-2}\chi^2w_M^2|\psi|^2
\le C_{\chi,s,\psi}.
\]

At fixed $M$, bounded multipliers and outer cutoffs justify the identity in the charge form domain without a prior moment. Take $s=3/2$ and then $M\to\infty$ to obtain $\int r|\psi|^2<\infty$. More generally, this argument gives moments of order $p=2s-2$ whenever $s^2/2<\gamma$.

For the model (6), radial Hardy gives

\[
\gamma=\frac12\left(\frac{(d-2)^2}{4}+\inf\sigma(A)\right)
\]

before a lower-order error is absorbed. The criterion $\gamma>9/8$ is precisely the strict version of (7). In the free nine-dimensional channel the coefficient is $49/8$, leaving a margin of $5$ above the first-moment requirement.

## BFSS boundary

The accepted [fast-line lemma and diagonal-compression lemma](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `lem:fast-line` and `lem:diagonal-compression`, establish zero Berry form at scalar centers, no extra scalar permutation character, and the leading free center charge. The corrected lifts and profile theorem apply to internal zero modes. These are concrete reasons that the free value $A\ge0$ is compatible with the BFSS ground-cluster limit.

They do not, by themselves, give a positive excited-cluster reduction through every term of order $r^{-2}$. In particular, zero Berry form on the scalar fast line does not identify all Born-Huang, complementary-resolvent, or internal-state-mixing contributions to an effective Hamiltonian. The existing [SU(3) threshold equality](su3-exterior-threshold.md) controls the exterior form up to errors tending to zero, rather than proving the stronger inverse-square remainder estimate (9).

For a positive threshold state, the missing actual estimate is therefore either (9) in its reducing sector or an equivalent weighted channel reduction: the effective angular coefficient must remain above the critical value, the discarded channel component and source terms must have finite first moment, and the estimates must remain valid through further cluster faces. If lower channels are open at $E$, (9) cannot hold on the entire sector; one additionally needs a justified projection and control of the resulting coupled source. The global [transverse exponential estimate](transverse-eigenfunction-localization.md) controls fast deviations from commuting valleys but supplies none of these slow radial bounds by itself.

The all-rank positive point-spectrum assertion remains unresolved. Equation (1) settles this moment question for actual zero modes only; equations (7) and (9) specify the precise threshold information still needed for positive states.
