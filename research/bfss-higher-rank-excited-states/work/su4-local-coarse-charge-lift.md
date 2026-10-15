# SU(4) local coarse charge lift

Date: 2026-10-16. Batch: 050. Status: a local lift into the complete coarse child operator, with a quantitative charge residual and compact padded support. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review. The construction uses a closed-range inverse of a minimal charge; it does not assume that a charge compressed to a Dirichlet chart is self-adjoint.

## Result

In the nested $3+1$ and $2+1+1$ description, let

$$
K_o=H_3+T_y=S_o^2,
\qquad K_f=H_2+T_x+T_y=S_f^2
\tag{1}
$$

for one fixed physical supercharge. All operators include their complete child Clifford spaces and physical gauge restrictions. Use the actual inner $2+1$ vacuum embedding $T$ into the $H_3$ factor, tensored with the identity in $y$. No eigenspace projection of $H_2$ is made.

Fix a separated inner annulus $|x|\asymp L$, $|B_2|\le\epsilon\delta L$, and a spectator ball $|y|\le CL$. The input has support in a smaller such chart. Enlarge its slow boundaries by distances comparable to $L$ and its fixed fast tube by a fixed positive distance. All geometric constants are fixed. Let $\mathcal V_f$ and $\mathcal V_o$ denote the complete model and actual local form domains, respectively.

For every real $q$ with $|q|\le\sqrt M$, and all sufficiently large $L$, there is a linear correction $Z_{q,L}$ with compact support in this padded chart such that

$$
\boxed{
\begin{aligned}
\|Z_{q,L}f\|_{\mathcal V_o}&\le C_ML^{-1}\|f\|_{\mathcal V_f},\\
\|Z_{q,L}f\|&\le C_ML^{-3/2}\|f\|_{\mathcal V_f},\\
\|(S_o-q)(T+Z_{q,L})f-T(S_f-q)f\|
&\le C_ML^{-5/2}\|f\|_{\mathcal V_f}.
\end{aligned}
}
\tag{2}
$$

The output is supported in $|x|\asymp L$, $|B_2|\le\epsilon'\delta L$, and $|y|\le C'L$, with fixed padded constants. The correction is complementary to $T$ pointwise in the slow base. Constants do not depend on an $H_2$ energy, angular momentum, or spectator momentum. The right side of the intertwining expression in (2) is the original $T(S_f-q)f$; an intertwining statement with $(T+Z_{q,L})(S_f-q)f$ is not being asserted.

This result allows a fine coefficient to continue in the abstract full $H_3\otimes L^2_y$ space after the physical outer $3+1$ chart has ended. The inner $2+1$ gap remains the relevant gap. The lemma alone does not identify different fine partitions on their lateral collision boundaries.

## Minimal compressed charge

Put $P=TT^*$ and $Q=1-P$. The fixed invariant fast cutoff in $T$ has compact support $|z|\le K_*$, strictly inside the padded fast tube $|z|<K$. Let $\mathcal V_Q^0$ be the closure of smooth complementary physical vectors with compact support in the padded slow and fast chart. On this core set

$$
B=QS_oT,\qquad U=T^*S_oQ,\qquad C=QS_oQ.
\tag{3}
$$

The [retained supercharge calculation](fixed-rank-retained-supercharge.md) and the actual complementary gap give

$$
\begin{aligned}
T^*S_oT&=S_f+\Delta,\\
\|\Delta f\|&\le CL^{-5/2}\|f\|_{\mathcal V_f},\\
\|Bf\|&\le CL^{-1}\|f\|_{\mathcal V_f},\\
\|Uw\|&\le C\bigl(L^{-3/2}\|w\|_{\mathcal V_o}
+L^{-1}\|w\|\bigr),\\
\|S_ow\|^2&\ge cL\|w\|^2,
\qquad w\in\mathcal V_Q^0.
\end{aligned}
\tag{4}
$$

The last inequality is the full actual complementary estimate, including the child and spectator derivatives. It is not a frozen-fiber estimate with the slow kinetic energy omitted. Since the two output rows of $S_ow$ are orthogonal,

$$
\|Cw\|^2=\|S_ow\|^2-\|Uw\|^2.
\tag{5}
$$

Equations (4)–(5) show, after increasing the lower bound on $L$, that the graph norm of $C$ is equivalent to the $\mathcal V_o$ norm on this complementary core. Thus $C$ closes on $\mathcal V_Q^0$ as a closed symmetric operator. For $D=C-q$,

$$
\boxed{
\|Dw\|\ge c_M\|w\|_{\mathcal V_o},
\qquad
\|Dw\|\ge c_M\sqrt L\,\|w\|.
}
\tag{6}
$$

The shift is absorbed using $|q|\le\sqrt M$ and the last inequality of (4). No surjectivity or self-adjointness of $C-q$ follows from (6), and neither is used below.

The range of $D$ is closed. Let $\Pi$ be the orthogonal projection onto $\ker D^*$, and let $G$ be the bounded inverse on $\operatorname{Ran}D$, extended by zero on $\ker D^*$. Equivalently, if $D=V_D(D^*D)^{1/2}$ is its polar decomposition, then

$$
G=(D^*D)^{-1/2}V_D^*,
\qquad DG=1-\Pi.
\tag{7}
$$

This is the bounded interpretation of the formal least-squares expression $(D^*D)^{-1}D^*$. From (6),

$$
\|Gh\|_{\mathcal V_o}\le C_M\|h\|,
\qquad \|Gh\|\le C_ML^{-1/2}\|h\|.
\tag{8}
$$

## Interior graph lemma

The cokernel cannot simply be discarded. Its overlap with the particular compact source $Bf$ is small because its vectors solve a homogeneous first-order equation in the interior.

Here is the needed local domain statement. If $u\in\ker(C-q)^*$ and $\xi$ is a smooth multiplier compact inside all chart boundaries, with $[\xi,P]=0$, then

$$
\boxed{
\xi u\in\mathcal V_Q^0,
\qquad
(C-q)(\xi u)=Q[S_o,\xi]u.
}
\tag{9}
$$

For completeness, this follows without assuming ellipticity of the compressed operator. Extend the formal expression $\mathscr C=QS_oQ$ to the full local $L^2$ space. In an orthonormal fast trivialization, integration by parts in the compact smooth kernel of $P$ writes it as

$$
\mathscr C=S_o+\sum_j\mathscr K_j(b)\partial_{b_j}
+\mathscr K_0(b).
\tag{10}
$$

The $\mathscr K_j$ are smooth finite-rank integral kernels, compact in both fast variables; $b$ denotes all slow variables, including $y$. Fast derivatives have been moved onto these kernels. Smooth physical core tests $Q\varphi$ show distributionally that $\mathscr C u=q u$. Commutation of $\xi$ with $P$ then gives $\mathscr C(\xi u)=q\xi u+Q[S_o,\xi]u$ in $L^2$.

Apply a product mollifier $J_\varepsilon=J_\varepsilon^bJ_\varepsilon^z$ inside the compact support of $\xi$. The ordinary first-order terms in (10) obey the Friedrichs commutator lemma. For a kernel term, the operator-valued slow Friedrichs argument applies, while

$$
\|[\mathscr K_j,J_\varepsilon^z]\|
+\|\partial_b[\mathscr K_j,J_\varepsilon^z]\|
=O(\varepsilon)
\tag{11}
$$

by smoothness of its compact kernel. This compensates the $O(\varepsilon^{-1})$ norm of $\partial_bJ_\varepsilon^b$. Consequently $[\mathscr C,J_\varepsilon]$ is uniformly bounded on $L^2$ and converges strongly to zero, first on smooth tests and then by density. Projecting once more, $w_\varepsilon=QJ_\varepsilon(\xi u)$ is a complementary smooth core sequence with

$$
w_\varepsilon\longrightarrow\xi u,
\qquad Cw_\varepsilon\longrightarrow
q\xi u+Q[S_o,\xi]u.
\tag{12}
$$

The bound (6) makes this sequence Cauchy in $\mathcal V_Q^0$ and proves (9). One can average the approximants over the compact residual physical group; all operators and chosen cutoffs are equivariant. The mollification is performed at each fixed $L$. Its constants need not be uniform in $L$, because it establishes only domain membership and the exact identity (9). The quantitative estimates below use (6) and the uniform principal commutator bound, not a uniform mollification estimate.

## Cokernel estimate

The source $h=Bf$ is supported in the input slow chart and in $|z|\le K_*$. This includes derivatives of the compact fast vacuum and the final application of $Q$. For any prescribed finite number of nested collars, choose $\xi_0,\ldots,\xi_n$ with the following properties:

* $\xi_0=1$ on the support of $h$.
* Every fast factor equals one on the entire support of $P$ and has compact support inside $|z|<K$.
* $\xi_{j+1}=1$ on the support of $\xi_j$ and its derivative.
* Slow derivatives are $O_n(L^{-1})$, and fast derivatives are $O_n(1)$.

The second property gives $[\xi_j,P]=0$ exactly; no approximate Gaussian commutation is required. The actual first-order principal symbol is uniformly bounded in the fixed fast tube. Equations (6) and (9) therefore give, for $u\in\ker D^*$,

$$
\|\xi_j u\|\le C_{M,n}L^{-1/2}
\|\xi_{j+1}u\|.
\tag{13}
$$

Fast cutoff gradients give $L^{-1/2}$ per step. They do not give $L^{-3/2}$. The number of collars is arbitrary but finite, so iteration and duality yield, for every fixed $m$,

$$
\boxed{\|\Pi h\|\le C_{M,m}L^{-m}\|h\|.}
\tag{14}
$$

The finite-width fast collar can accommodate any prescribed finite number of steps; its derivative constants may depend on $m$. This is sufficient for (14). Fast-boundary traces of a maximal-domain cokernel vector never enter (9), because each interior multiplier removes that boundary.

## Compact correction

First take $g_0=-Gh$. Then

$$
Dg_0=-h+\Pi h,
\quad
\|g_0\|_{\mathcal V_o}\le C_M\|h\|,
\quad
\|g_0\|\le C_ML^{-1/2}\|h\|.
\tag{15}
$$

Its fast tail can also be trimmed without paying an $O(1)$ commutator against the full $L^2$ norm. Choose nested outer fast cutoffs $\zeta_j$ which vanish on the complete support of $P$ and $h$, and equal one near the fast boundary. They satisfy $P\zeta_j=\zeta_jP=0$ and preserve the minimal domain: $g_0$ already belongs to the closure of the compact core. The product rule and (6) give

$$
\|\zeta_jg_0\|
\le C_{M,n}L^{-1/2}
\bigl(\|\Pi h\|+\|\zeta_{j+1}g_0\|\bigr).
\tag{16}
$$

Combining finitely many such inequalities with (14)–(15) makes the $L^2$ norm of $g_0$ on any prescribed fast trimming collar smaller than every specified inverse power of $L$ times $\|h\|$. The same product rule and (6) control its local form norm. Let $\beta_f$ be one on the support of $P,h$ and compact before the fast boundary, with derivative inside such a collar. It follows that

$$
\|[C,\beta_f]g_0\|
\le C_{M,m}L^{-m}\|h\|.
\tag{17}
$$

Finally take a slow cutoff $\alpha$, equal to one on the input slow support, compact in its padded slow chart, and with $|d\alpha|\le C/L$. Define

$$
Z_{q,L}f=g=\alpha\beta_fg_0.
\tag{18}
$$

Both multipliers commute with $P$. The correction has the advertised compact padded support, and (8), (15), and the product rule imply

$$
\begin{aligned}
\|g\|_{\mathcal V_o}&\le C_M\|h\|,\\
\|g\|&\le C_ML^{-1/2}\|h\|,\\
\|h+Dg\|&\le C_ML^{-3/2}\|h\|.
\end{aligned}
\tag{19}
$$

In the last line the surviving loss is the slow cutoff commutator, $L^{-1}\|g_0\|$. The cokernel term and the fast trimming term can be made smaller. Inserting $\|h\|\le CL^{-1}\|f\|_{\mathcal V_f}$ proves the first two lines of (2) and the complementary part of its last line.

For the retained row, (3)–(4) and $g\perp\operatorname{Ran}T$ give the exact identity

$$
(S_o-q)(Tf+g)-T(S_f-q)f
=T(\Delta f+Ug)+(Bf+Dg).
\tag{20}
$$

The adjoint estimate in (4), together with (19), yields

$$
\|Ug\|\le C_ML^{-5/2}\|f\|_{\mathcal V_f}.
\tag{21}
$$

Equations (4), (19), and (20) prove the full residual estimate (2). This derivation keeps the complete $H_3$ charge on the output and the complete $H_2$ charge on the input.

## Dyadic use and remaining interface

The theorem is designed for an extension supported where $L=|x|\gtrsim\langle y\rangle$. A partition only in the inner scale $L$ places its input on each annulus inside $|y|\le CL$. The corrected output remains in $|y|\le C'L$. Consequently the outer weight obeys $\langle y\rangle^{5/2}\lesssim L^{5/2}$ on every local error. The correction in (2) therefore does not generate a factor $(|y|/L)^5$ in the deep coarse region: that region is kept in the exact $H_3$ row, and the fine lift is used only in its complementary extension region.

For a squared partition $\sum_j\beta_j^2=1$, the two principal first-order cutoff sums in $\sum_j\beta_j(T+Z_{q,L_j})\beta_j$ vanish separately by the Leibniz rule. The remaining correction commutator is bounded by $L_j^{-1}\|Z_{q,L_j}\beta_jf\|=O(L_j^{-5/2})\|\beta_jf\|_{\mathcal V_f}$. Compact padded support and finite annular overlap permit the corresponding weighted square sum. This describes use of the local lemma; assembling actual coarse and fine coefficients also requires their physical shared-cutoff matching.

In particular, distinct fine partitions have additional lateral collision boundaries, where the relevant gaps change. Equation (2) removes the local inner complementary charge defect; it does not remove those lateral sources or prove a global first-moment estimate by itself. The accompanying hybrid construction must retain those sources and match the appropriate neighboring coarse row.
