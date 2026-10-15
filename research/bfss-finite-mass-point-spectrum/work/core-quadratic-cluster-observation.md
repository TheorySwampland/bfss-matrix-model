# Canonical kernel observation and strict finite-rank descent

## Result

The fixed constant comparison \(C_{\rm rad}^2C_{\rm IMS}<49/8\) can be avoided in one actual canonical observation. The alternative is to observe the entire finite peeled child's genuine kernel before geometrically splitting its exterior part. It requires neither an unproved child zero state nor spatial tightness of an arbitrary low-energy vector.

Let \(k\le K\) be fixed. The accepted ordinary outer canonical space already contains the physical SU(\(k\)) child with the parent parameters

\[
h=(N^2-1)^{-1},\quad s^2=(N^2-1)/N,\quad
a_N=\sqrt{N^2-1}\,N^{-1/6},\quad
c_N=((N^2-1)N^{1/3})^{-1},\quad
m_N=c_N/N.
\tag{1}
\]

Its nonnegative form is \(q_s=q_A^{h,s}+q_{\rm rest}\). Under \(X=a_NA^\circ\), its internal operator equals \(c_N\mathsf H_k\), where \(A^\circ\) is the traceless peeled tuple and \(\mathsf H_k\) is the specified original canonical BFSS operator. Let

\[
G_k=\mathbf1_{\{0\}}(\mathsf H_k),\qquad
K_{k,N}=\mathcal D_{N,k}^{-1}G_k\mathcal D_{N,k}\otimes I.
\tag{2}
\]

The actual kernel dimension \(g_k\) is finite by the accepted native threshold theorem. No value, or nonzero value, is assumed for it. The identity on the spectator space includes the full bulk, relative center and their fermions.

For any prescribed \(\epsilon>0\) and fixed mass-energy bound \(\Lambda\), there is a fixed \(\sigma>0\), independent of \(N\), and a smooth real scalar \(\beta_{\sigma,N}\) which is zero for \(|A^\circ|\le\sigma h^{1/6}\) and one for \(|A^\circ|\ge2\sigma h^{1/6}\), such that the actual linear row

\[
\boxed{
\mathcal W_{k,N}f
=\frac1{1+t_{k,N}}
\left(K_{k,N}f,\ \beta_{\sigma,N}f\right),
\qquad t_{k,N}\longrightarrow0,
}
\tag{3}
\]

is a contraction and, on \(q_s[f]\le\Lambda m_N\|f\|^2\), satisfies

\[
\begin{aligned}
\|\mathcal W_{k,N}f\|^2
&\ge(1-\epsilon-o(1))\|f\|^2,\\
q_s[\mathcal W_{k,N}f]
&\le q_s[f]+C_\sigma m_N\|f\|^2.
\end{aligned}
\tag{4}
\]

The first branch has the genuine finite internal multiplier \(g_k\). The second branch is multiplication of the original ordinary canonical coefficient by a gauge-invariant scalar, so it retains its existing compact support and all safe external buffers. It is not a projection onto a charged fast section.

On this exterior branch, apply the accepted curvature localization and finite-cluster row at

\[
r_{\rm cl}=\frac{\sigma}{2C_K}h^{1/6},
\tag{5}
\]

where the accepted one-leaf bound is \(|A^\circ|\le C_Kr_{\rm cl}\). Every nonzero retained outcome then has at least two leaves. Every child rank is at most \(k-1\). The additional energy is of mass order and the curvature discard has vanishing norm. This proves an actual canonical kernel-or-strict-split observation. Turning the split branch into a product of smaller physical child operators still requires the separate internal charge/domain reduction.

## Accepted actual input

The only fixed-child spectral input used for the construction is the [native small-threshold theorem](core-frequency-native-count.md), already established in batch 60. For every fixed \(q\ge2\), every \(0<L_0<49/8\), and canonical radius \(R\to\infty\), it gives

\[
g_q:=\dim\ker\mathsf H_q<\infty,
\qquad
\left\|\iota_R\mathbf1_{[0,L_0/R^2]}
(\mathsf H_q^D(B_R))\iota_R^*-G_q\right\|\longrightarrow0.
\tag{6}
\]

The Dirichlet operator and the global kernel in (6) use the actual physical Gauss space, full Clifford module and canonical kinetic coefficient \(-\Delta/2\). Zero extension is denoted by \(\iota_R\). The canonical charge symbol gives scalar IMS error \(\frac12|\nabla f|^2\). We use (6) as an accepted interface and do not reopen its proof.

The spectator Hilbert space may vary with \(N\) and have infinite dimension. Tensoring the bounded operators in (6) with its identity preserves every operator-norm estimate. Since only \(q\le K\) occur, all subsequent qualitative limits can be made uniform over the needed finite set of ranks. A rank-one internal factor is trivial: \(K_{1,N}=I\), and no exterior internal-radius branch occurs.

## A nested-radius observation

First work entirely in the fixed-rank canonical variable \(X\). Let \(q_q[f]=\|Q_qf\|^2\) be the nonnegative actual physical form, including arbitrary spectator factors. Fix a smooth nondecreasing angle \(\theta\) with

\[
\theta(t)=0\ (t\le1),\qquad
\theta(t)=\pi/2\ (t\ge2),\qquad
|\theta'|\le B.
\tag{7}
\]

Choose an integer \(M\ge1\) and radii

\[
R_j=2^{j-1}R_1,\qquad 1\le j\le M,
\qquad
\chi_j(X)=\cos\theta(|X|/R_j).
\tag{8}
\]

Complete each \(\chi_j\) to its exact sine/cosine partition. Nonnegativity of the companion form and scalar IMS give

\[
q_q[\chi_jf]
\le q_q[f]
+\frac1{2R_j^2}\int
|\theta'(|X|/R_j)|^2|f|^2.
\tag{9}
\]

The transition shells \(R_j<|X|<2R_j\) are disjoint up to their endpoints. Therefore

\[
\boxed{
\sum_{j=1}^M R_j^2q_q[\chi_jf]
\le\frac43R_M^2q_q[f]+\frac{B^2}{2}\|f\|^2.
}
\tag{10}
\]

The weighted derivative budget in (10) has no factor \(M\). This is the reason for the geometrically separated transitions.

Let \(P_j\) be the zero-extended actual Dirichlet projection in \(B_{2R_j}\) at energy \(L_0/(2R_j)^2\). The product \(\chi_jf\) belongs to that native form domain, and its spectral tail satisfies

\[
\|(1-P_j)\chi_jf\|^2
\le\frac{4R_j^2}{L_0}q_q[\chi_jf].
\tag{11}
\]

Every \(\chi_j\) is one on \(B_{R_1}\). Summing (11), dividing by \(M\), and using (10) gives

\[
\begin{aligned}
\|\mathbf1_{B_{R_1}}f\|^2
&\le\frac1M\sum_j\|P_j\chi_jf\|^2\\
&\quad+\frac{16}{3L_0M}R_M^2q_q[f]
+\frac{2B^2}{L_0M}\|f\|^2.
\end{aligned}
\tag{12}
\]

Keep \(M\) fixed and let \(R_1\to\infty\). Equation (6) gives \(P_j\to G_q\) in operator norm. The finite-dimensional kernel has uniformly vanishing spatial tails, so \(G_q\chi_j\to G_q\) in operator norm as well. Hence

\[
\max_{j\le M}\|P_j\chi_j-G_q\|\longrightarrow0.
\tag{13}
\]

Combining (12) and (13) proves the new observation inequality

\[
\boxed{
\|\mathbf1_{B_{R_1}}f\|^2
\le\|G_qf\|^2
+\frac{C_0}{M}\bigl(R_M^2q_q[f]+\|f\|^2\bigr)
+\rho_{q,M}(R_1)\|f\|^2,
\qquad \rho_{q,M}(R_1)\to0.
}
\tag{14}
\]

It holds for every form vector, not only a spectral vector, and for arbitrary spectator spaces. Its constants depend on the one fixed profile and \(L_0\). No child radius support assumption is imposed on \(f\). The characteristic function on the left is used only as a bounded norm observation, never as a form-domain cutoff.

For example, choose \(R_M=\sqrt N\) and \(R_1=2^{1-M}\sqrt N\). If \(q_q[f]\le\Lambda\|f\|^2/N\), the error in (14) is at most \(C_0(\Lambda+1)/M+o(1)\). Thus, for any prescribed error, a sufficiently small fixed multiple of the canonical scale \(\sqrt N\) is observed by the actual kernel. The conclusion is one-sided: a low-energy state with little kernel component has little mass in that small ball. It does not assert that every low-energy state lies in the ball or is tight at a fixed physical radius.

## Parent normalization of the observation

Return to the parent coordinate \(A^\circ\). Use

\[
\sigma=2^{-M},\qquad r_0=\sigma h^{1/6},
\qquad R_1=2a_Nr_0,
\qquad R_M=a_Nh^{1/6}.
\tag{15}
\]

For fixed \(M\), every \(R_j\to\infty\). The exact scale relation is

\[
\frac{R_M^2}{c_N}=h^{-5/3},\qquad
\frac{m_N}{h^{5/3}}=(1-N^{-2})^{2/3}\le1.
\tag{16}
\]

Consequently (14), with \(q_A^{h,s}\le q_s\), becomes

\[
\boxed{
\|\mathbf1_{\{|A^\circ|\le2r_0\}}f\|^2
\le\|K_{k,N}f\|^2
+\frac{C_0}{M}\left(m_N^{-1}q_s[f]+\|f\|^2\right)
+\rho_{k,M,N}\|f\|^2,
\quad \rho_{k,M,N}\to0.
}
\tag{17}
\]

This version also applies directly to a row-summed energy bound. It does not divide by the norm of an individual row component. An actual mass-order bound relative to the original input norm can be substituted on the right at precisely that scope.

The scalar \(M\) is chosen first, as a finite number determined by the desired observation error and the known energy constant. Then \(N\to\infty\). No unproved rate of kernel decay or native-projector convergence is required. Allowing \(M\) to grow with \(N\) would require a separate quantitative result and is not used here.

## A contractive kernel and exterior row

Abbreviate \(K=K_{k,N}\), and let

\[
\alpha(A)=\cos\theta(|A^\circ|/r_0),\qquad
\beta(A)=\sin\theta(|A^\circ|/r_0),\qquad
\alpha^2+\beta^2=1.
\tag{18}
\]

The scalar is gauge invariant and spatially invariant. It preserves every physical Gauss condition, parity and rotation sector of the ordinary canonical coefficient.

Consider first the exact benchmark row

\[
\mathcal V f=(Kf,\ \beta(1-K)f).
\tag{19}
\]

It is a contraction, with the exact norm defect

\[
\|f\|^2-\|\mathcal V f\|^2
=\|\alpha(1-K)f\|^2.
\tag{20}
\]

The kernel projection strongly commutes with the actual canonical sum, and \(K(1-K)=0\). Apply (17) to \((1-K)f\); its kernel term vanishes, its norm does not increase, and its form is at most \(q_s[f]\). Since \(\alpha\) is supported in \(|A^\circ|\le2r_0\),

\[
\|f\|^2-\|\mathcal V f\|^2
\le\frac{C_0}{M}\left(m_N^{-1}q_s[f]+\|f\|^2\right)
+\rho_{k,M,N}\|f\|^2.
\tag{21}
\]

The exact form orthogonality of \(K\) and \(1-K\), followed by scalar IMS on the latter, also gives

\[
q_s[\mathcal V f]
\le q_s[f]+\frac{B^2h^2}{2r_0^2}\|f\|^2.
\tag{22}
\]

Here the kernel branch has no internal child form, while its bulk and relative-center form is retained.

The benchmark exterior \(\beta(1-K)f\) need not preserve the original compact buffer. It can be replaced, in the mass-rescaled graph norm, by the actual scalar output \(\beta f\). Define

\[
t_{k,N}:=\|\mathbf1_{\{|X|\ge a_Nr_0\}}G_k\|.
\tag{23}
\]

Finite dimensionality of the actual kernel implies \(t_{k,N}\to0\); if the kernel is zero, this number is zero. The spatial tail and charge product rule yield

\[
\begin{aligned}
\|\beta Kf\|&\le t_{k,N}\|f\|,\\
q_s[\beta Kf]
&\le t_{k,N}^2
\left(q_s[f]+\frac{B^2h^2}{2r_0^2}\|f\|^2\right).
\end{aligned}
\tag{24}
\]

For the internal form in the second line, \(Q_AKf=0\), so only \([Q_A,\beta]Kf\) remains. Its derivative lies in \(|A^\circ|\ge r_0\), giving the displayed tail factor. For the rest form, \(\beta K\) commutes with its operator and has norm at most \(t_{k,N}\). This proves (24) with all spectator derivatives retained.

The row \((Kf,\beta f)\) differs from (19) only by \((0,\beta Kf)\). Its operator norm is at most \(1+t_{k,N}\). Moreover, (22) and (24), followed by the triangle inequality in the direct-sum form norm, show that division by that same scalar gives

\[
\boxed{
\|\mathcal W_{k,N}\|\le1,\qquad
q_s[\mathcal W_{k,N}f]
\le q_s[f]+\frac{B^2h^2}{2r_0^2}\|f\|^2.
}
\tag{25}
\]

Its norm defect is bounded by the right side of (21) plus \(C t_{k,N}\|f\|^2\). Since

\[
\frac{h^2}{r_0^2}
=\sigma^{-2}h^{5/3}
=\sigma^{-2}(1-N^{-2})^{-2/3}m_N,
\tag{26}
\]

this proves (3)–(4), by taking \(M\) large enough that \(C_0(\Lambda+1)/M<\epsilon\). It also proves

\[
\|(I+H_s^\oplus/m_N)^{1/2}
\bigl((K,\beta)-(K,\beta(1-K))\bigr)f\|
=o(1)\|f\|
\tag{27}
\]

on every fixed mass-order form subspace. Thus the use of the support-preserving scalar exterior branch is justified in the actual canonical graph norm, rather than by norm closeness alone.

The kernel branch is an abstract canonical counting target. Its spatial support and the original external quadratic-gap geometry need not be preserved. No physical lift of that branch through the same fast chart is claimed. The exterior branch \(\beta f\) retains the original safe geometry exactly, which is the branch used for further geometric refinement.

## Strict descent on the scalar exterior

Suppose now that \(f\) is the accepted ordinary outer canonical coefficient with the original fixed compact support. Its existing physical block estimate gives

\[
\|\kappa_Af\|^2
\le C_{a,K}\left(s^{-2}q_s[f]+(h/s)\|f\|^2\right).
\tag{28}
\]

The exterior multiplication commutes with \(\kappa_A\), so the same upper bound controls \(\kappa_A\beta f\). Let \((c_r,b_r)\) be the accepted peeled-curvature sine/cosine partition, with good support \(\kappa_A\le r^2/(8K)\). Apply it to \(\beta f\), and then apply the accepted exact finite-cluster row \((f_\tau^{\rm cl})_\tau\) to the good branch. No complementary native inverse is commuted through these scalars.

At the choice (5), the bad norm is at most

\[
\|b_{r_{\rm cl}}\beta f\|^2
\le C_{a,K,\sigma}
\left(h^{3/2}m_N^{-1}q_s[f]+h^{7/12}\|f\|^2\right).
\tag{29}
\]

The curvature IMS error is at most

\[
C_{a,K,\sigma}\left(h^{7/6}q_s[f]+h^{23/12}\|f\|^2\right),
\tag{30}
\]

while the finite-cluster IMS error is \(C_{a,K,\sigma}m_N\|f\|^2\). These follow directly from \(|\nabla\kappa_A^2|^2\le C\kappa_A^2\), the exact curvature partition, and the accepted cluster derivative sum \(C_Kr^{-2}\). All estimates use the original canonical physical metric and retain every spin component.

The geometric strict-descent assertion needs no spectral claim. If an outcome had exactly one leaf, its projection would be the entire peeled space, and the accepted stopped-cluster estimate would give

\[
|A^\circ|\le C_Kr_{\rm cl}=r_0/2.
\tag{31}
\]

But \(\beta=0\) on \(|A^\circ|\le r_0\). Hence that outcome vanishes identically on the scalar exterior. Every nonzero remaining outcome has at least two leaves, and each leaf rank is strictly below \(k\).

Combining the unchanged kernel branch of (3) with these scalar exterior branches gives a contractive canonical row after the same harmless normalization. For a mass-order input it has norm loss at most \(\epsilon+o(1)\), energy \(O_{a,K,\sigma,\Lambda}(m_N)\), and the exact alternative:

* The entire finite peeled child lies in its actual kernel factor of dimension \(g_k\), with bulk and center still present.
* Its scalar exterior has at least two geometric leaves, all of rank below \(k\), on the accepted curvature and separation support.

The second alternative is still an ordinary outer canonical coefficient with a geometric internal split. The internal fast modes, their Gauss terms, density, graph Spin transform and phase remain until an actual internal reduction handles them. This note does not replace that reduction with the one-leaf exclusion.

## Conditional recursive use

If an internal reduction supplies ordinary physical child factors and a mass-order canonical form at every fixed critical gap \(\delta h^{1/6}\), the same observation can be repeated on its finite children. Each exterior split strictly reduces rank, so at most \(K-1\) such descent steps occur along a branch. At each step the observation error can be chosen in advance, and the new fixed energy constant determines the next finite \(M\) and \(\sigma\). The constants can be large, but they do not depend on \(N\). This is a finite induction, not a claim of uniformity as \(\sigma\to0\).

The procedure avoids requiring every geometrically localized child to fit the numerical product \(C_{\rm rad}^2C_{\rm IMS}<49/8\). The small threshold is used only for the controlled nested native projections in (11), and their weighted derivative cost is averaged before the kernel observation is inferred. The complementary actual position branch is retained and split, rather than discarded by a presumed radius bound.

A full recursive count still needs the actual internal reduction, the remaining bulk/center target and a positive observation of the original input. This note supplies the canonical observation and rank descent, not those missing dynamic or global observation statements.

## What a scalar constant can and cannot improve

A separate sharp scalar calculation clarifies the original constant question. It applies to a specified bounded-support class and does not impose a limitation on the kernel/exterior row above.

Suppose a real exact square partition on \(\mathbb R^d\), with discrete or continuous labels, satisfies

\[
\int f_\lambda(x)^2\,d\mu(\lambda)=1,
\qquad
\operatorname{supp}f_\lambda\subset\overline{B(c_\lambda,R)},
\qquad
I_f(x)=\frac12\int|\nabla f_\lambda(x)|^2\,d\mu(\lambda).
\tag{32}
\]

Let \(\lambda_d\) be the first Dirichlet eigenvalue of \(-\Delta\) on the unit ball. For any compact smooth scalar \(\zeta\), apply its Dirichlet Rayleigh inequality to each \(\zeta f_\lambda\) and sum. Exact square normalization cancels the cross term, giving

\[
\int\zeta^2I_f
\ge\frac{\lambda_d}{2R^2}\int\zeta^2
-\frac12\int|\nabla\zeta|^2.
\tag{33}
\]

Replacing \(\zeta(x)\) by \(\zeta(x/L)\) and sending \(L\to\infty\) proves the sharp lower bound

\[
\boxed{R^2\operatorname*{ess\,sup}I_f\ge\lambda_d/2\ge d^2/8.}
\tag{34}
\]

The last inequality follows from \(d\|u\|^2=-2\operatorname{Re}\int\bar u\,x\cdot\nabla u\) on the unit ball and Cauchy–Schwarz. Sharpness of the first bound is attained in the limit by the continuous translation bank \(f_a(x)=\phi(x-a)\), with \(\|\phi\|=1\) and \(\phi\) approaching the ball's Dirichlet ground state. In nine free-center dimensions, (34) is at least \(81/8>49/8\).

Two-scale refinement does not bypass this theorem if every final branch still satisfies its full-ball support hypothesis. Indeed for exact real rows, the product row obeys

\[
\sum_{a,b}|\nabla(f_ag_{ab})|^2
=\sum_a|\nabla f_a|^2
+\sum_af_a^2\sum_b|\nabla g_{ab}|^2.
\tag{35}
\]

It is again an exact full-ball row, with nonnegative added cost. If only a retained part of such a row has pointwise square mass at least \(p>0\), normalizing that part gives the bound \(R^2\sup I_f\ge p\lambda_d/2\). Dividing the cost by that retained norm restores the same \(\lambda_d/2\) floor. The derivation is the identity
\(\int|\nabla(f_a/\sqrt\beta)|^2=\beta^{-1}\int|\nabla f_a|^2-|\nabla\beta|^2/(4\beta^2)\), where \(\beta=\sum_{a\text{ retained}}f_a^2\).

If exactness is imposed only on an open set \(\Omega\), (33) only holds for tests supported there. For example on \(B_{2R}\) it gives \(R^2\sup I_f\ge3\lambda_d/8\), still at least \(243/32>49/8\) in nine dimensions. These are free-coordinate statements. A rank-changing child construction leaves relative centers free and may have cylindrical support; it need not satisfy (32). The bounds therefore do not prove that the accepted cluster constant itself cannot be improved.

Conversely, an ordinary inner/outer cut can have a constant below \(49/8\). Let an angle be zero up to radius \(R/2\), increase linearly to \(\pi/2\) at radius \(R\), and then stay constant. Its cosine/sine row has

\[
\operatorname{supp}f_{\rm in}\subset\overline{B_R},
\qquad f_{\rm in}=1\text{ on }B_{R/2},
\qquad
R^2I_f\le\pi^2/2<49/8.
\tag{36}
\]

Smooth profiles approach this Lipschitz value while keeping the strict inequality. The outer branch is unbounded, so there is no conflict with (34). More generally the optimal uniform cost of this two-angle class is \(\pi^2/[8(R-a)^2]\) if complete inner retention ends at radius \(a\).

An actual inner count still needs its observed norm. If a normalized form vector has mass at least \(p\) in \(B_{R/2}\) and annular mass \(M_{\rm ann}\), scalar IMS only gives

\[
\frac{q[f_{\rm in}f]}{\|f_{\rm in}f\|^2}
\le\frac{q[f]+h^2\pi^2 M_{\rm ann}/(2R^2)}p.
\tag{37}
\]

The favorable unnormalized constant in (36) does not establish the lower norm or eliminate the factor \(p^{-1}\). The nested actual-kernel argument (10)–(25) handles this issue by retaining the exterior branch and proving what the small inner observation measures.

## The current counting interface

There is now an independent way to remove the original numerical gate from the counting step. The new [fixed-rank threshold extension](core-frequency-threshold-extension.md), proved from actual polarized profile exhaustion, supplies for every fixed \(q\) and every fixed \(L<\infty\)

\[
n_q^D(L/R^2,B_R)\le\mathcal N_q(L)<\infty
\quad\text{for all sufficiently large }R.
\tag{38}
\]

Its finite comparison count retains the actual child kernels, free-center Clifford factors, equal-block permutations and native center Dirichlet boundaries. It is an actual native count bound, rather than an identification of the physical operator with its comparison space. Its qualitative onset may depend on \(q,L\).

The extension identifies the first free-center Dirichlet level as \(\beta_9=\lambda_9/2\). Thus the sharp all-branch scalar floor in (34), for one fully localized nine-dimensional free center, is exactly that comparison threshold. This comparison concerns the explicitly bounded-support class (32); the rank-changing cluster cylinders and the kernel/exterior observation have a different scope.

Consequently, once an actual internal reduction supplies a child with \(ER^2\le L_*<\infty\), a fixed critical cluster constant is sufficient for counting; it need not be smaller than \(49/8\). This independently closes the numerical count gate left in batch 60. It does not identify the smaller physical child operator or supply its energy comparison. The kernel/exterior construction above remains useful as a direct canonical rank-descent observation, rather than as a replacement proof of (38).

The new [actual canonical entry and label trace](core-quadratic-canonical-cluster.md) supplies the genuine initial coefficients and their original Gram comparison. In particular their pointwise operators \(C_\lambda\) obey \(\int\|C_\lambda\|_{\rm op}^2d\mu(\lambda)<\infty\) at fixed observation threshold. The present normalized kernel/exterior maps are contractions in each such fiber. The finite geometric row has only a number of branches bounded in terms of \(K\). Thus, for any later actual finite-rank projections \(P_\lambda\), the same concrete trace argument applies:

\[
\operatorname{Tr}\int C_\lambda^*D_\lambda^*P_\lambda D_\lambda C_\lambda\,d\mu(\lambda)
\le\int\operatorname{rank}P_\lambda\,
\|D_\lambda\|^2\|C_\lambda\|^2\,d\mu(\lambda),
\tag{39}
\]

whenever the right side is finite. Here \(D_\lambda\) denotes the actual bounded post-observation maps, with any finite branch factor retained. No label derivative or sampling is required for these actual coefficient operators. The original observation lower bound and the target bulk/center count are still necessary; a finite peeled kernel multiplier alone does not make the full target finite dimensional.

## Source record

The exact own-unit ENTRY was read in full at the start of batch 61. Batch-60 normalization and native small-threshold results are accepted inputs and were not re-audited. The new canonical-cluster/actual-label source and the new threshold-extension source were read in full before using their stated interfaces; their linked older proofs were not reopened. The existing helper's complete new scalar-localization derivation was read before integrating (32)–(37). The nested observation, normalized kernel/exterior row, mass-graph tail comparison and strict descent are new derivations in this note. Only own-unit and temporary files were used. No external or numerical calculation was used, no new helper was spawned, and the frozen temporary manuscript was copied into this research unit by the main task.

## Sixty-second-batch continuation

The sixty-second-batch [recursive observation](core-quadratic-recursive-observation.md) implements this strict descent using the newly proved ordinary terminal map. It retains the original positive Gram through finite depth, identifies the true kernel/center/bulk targets, and keeps the missed bulk trace explicit.
