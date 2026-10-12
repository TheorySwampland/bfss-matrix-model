# Reduced Hardy form and homogeneous currents

## Result

For every fixed rank, the actual BFSS form is coercive in the critical inverse-radius norm after removal of its stipulated zero state. Let $Q$ be any fixed real unit-spinor charge, so $Q^2=H_N$ on the physical space, let $\Omega_N$ be the normalized zero state, and put

$$
w(X)=\langle r\rangle^{-1},\qquad
\Pi_N=1-|\Omega_N\rangle\langle\Omega_N|,
\qquad
a_N=\inf_{\substack{u\in D(Q)\cap\Omega_N^\perp\\u\ne0}}
\frac{\|Qu\|^2}{\|wu\|^2}.
\tag{1}
$$

Then

$$
\boxed{a_N>0\quad(N\ge2),\qquad
a_N\le49/8\quad(N\ge3).}
\tag{2}
$$

The positivity assertion follows below from this unit's accepted exterior charge estimate, zero-state uniqueness and finite second ground-state moment. It does not use a communicated partner ground-shift theorem. The upper bound is the actual binary-channel test already proved in [Observation scales in the massive window](mass-window-observation.md#hardy-and-a-conditional-point-gap). No quantitative rank-dependent lower bound for $a_N$ is obtained.

This distinction matters for a proposed homogeneous charge current. An inverse-square multiplication remainder is controlled by (1), with constant proportional to $a_N^{-1}$. An uncancelled inverse-radius remainder is not: an explicit nine-dimensional Dirac example below has a positive Hardy coefficient but no finite homogeneous current constant for ordinary dilation. A geometric cancellation of the leading critical coefficient can still change that conclusion for the actual BFSS current.

These are twenty-fourth-batch derivations, pending independent review.

## Exterior form coefficient

The accepted exterior estimate, with its coefficient extracted in [Ground-state measure](ground-measure.md#finite-moment-from-the-exterior-charge-estimate), says that for every fixed $N$ and

$$
0<c<\frac5{2\sqrt2}
$$

there is a finite $R_{N,c}$ such that

$$
\|rQv\|\ge c\|v\|,
\qquad
v\in C_c^\infty,\quad
\operatorname{supp}v\subset\{r>R_{N,c}\}.
\tag{3}
$$

All cores and vectors here are physical. The charge has the exact scalar symbol

$$
[Q,f]=-i\sigma(df),\qquad
\sigma(\xi)^2=\frac{|\xi|^2}{2}I.
\tag{4}
$$

Apply (3) to $v=r^{-1}u$. Since
$rQ(r^{-1}u)=Qu+r[Q,r^{-1}]u$ and
$\|r[Q,r^{-1}]u\|=\|r^{-1}u\|/\sqrt2$, it follows that

$$
\boxed{
\|Qu\|^2\ge\gamma\|r^{-1}u\|^2,\qquad
\gamma=(c-1/\sqrt2)^2,
\quad \operatorname{supp}u\subset\{r>R_{N,c}\}.}
\tag{5}
$$

For example, $c=9/(4\sqrt2)$ gives $\gamma=25/32>1/2$. Fix this choice and a corresponding radius $R_*>1$. Formula (5) extends to exterior-supported ordinary form vectors by scalar cutoffs and form closure. This proof needs only $\gamma>1/2$, rather than the sharper exterior coefficient reported elsewhere.

## Critical weighted zero-mode bootstrap

Suppose $u$ is a physical distributional solution of

$$
Qu=0,\qquad \langle r\rangle^{-1}u\in L^2.
\tag{6}
$$

Local elliptic regularity gives the regularity needed for compactly supported form tests. We claim that $u\in L^2$.

Choose a smooth radial $\chi$ which is zero on $r\le R_*$ and one on $r\ge2R_*$. Let

$$
m_\epsilon(r)=\frac r{1+\epsilon r},\qquad \epsilon>0,
\tag{7}
$$

and first insert an outer cutoff $\eta_T$, equal to one on $r\le T$, zero on $r\ge2T$, with $|d\eta_T|\le C/T$. At fixed $\epsilon$, (4), (6), and compact support give

$$
\gamma\|r^{-1}\chi m_\epsilon\eta_Tu\|^2
\le \|Q(\chi m_\epsilon\eta_Tu)\|^2
=\frac12\|d(\chi m_\epsilon\eta_T)u\|^2.
\tag{8}
$$

This step does not assume that $u$ is globally square integrable. The outer-cutoff term tends to zero because

$$
\|m_\epsilon(d\eta_T)u\|
\le \frac C\epsilon
\|\mathbf1_{\{T<r<2T\}}r^{-1}u\|
\longrightarrow0.
\tag{9}
$$

At fixed $\epsilon$, the remaining differentiated terms belong to $L^2$: the inner term is compactly supported, and $m_\epsilon'=(1+\epsilon r)^{-2}$ is bounded by a fixed $\epsilon$-dependent multiple of $r^{-1}$ in the exterior. Thus (8) passes to $T=\infty$, including its cross terms.

The terms containing $d\chi$ are bounded by
$C_{R_*}\|\mathbf1_{\{R_*<r<2R_*\}}u\|^2$, uniformly in $\epsilon$, since $m_\epsilon\le r$ and $m_\epsilon'\le1$ on this fixed annulus. Away from that annulus,

$$
|m_\epsilon'|^2=(1+\epsilon r)^{-4}
\le (1+\epsilon r)^{-2}
=r^{-2}m_\epsilon^2.
$$

Consequently,

$$
\boxed{
(\gamma-\tfrac12)
\left\|\frac{\chi u}{1+\epsilon r}\right\|^2
\le C_{R_*}
\|\mathbf1_{\{R_*<r<2R_*\}}u\|^2.}
\tag{10}
$$

Letting $\epsilon\downarrow0$ proves $\chi u\in L^2$ by Fatou, while local regularity supplies the interior norm. Finally, outer cutoffs of this now square-integrable $u$ converge in the charge graph norm, because $Qu=0$ and $|d\eta_T|\le C/T$. Hence $u\in D(Q)$ and is an actual zero vector. The stipulated uniqueness gives

$$
\boxed{
u\in L^2_{-1},\ Qu=0
\quad\Longrightarrow\quad
u\in\mathbb C\Omega_N.}
\tag{11}
$$

No positive-energy radiation assertion is contained in (11).

## Positivity on the ground complement

Assume for contradiction that $a_N=0$. There are physical $u_j\in D(Q)\cap\Omega_N^\perp$ with

$$
\|wu_j\|=1,\qquad \|Qu_j\|\longrightarrow0.
\tag{12}
$$

The weighted normalization bounds the $L^2$ norms on every fixed ball. A local first-order elliptic estimate then bounds the local $H^1$ norms. After passage to a subsequence, $u_j$ converges strongly in local $L^2$ and weakly in $L^2_{-1}$ to some $u$, with $Qu=0$. Equation (11) makes this limit a multiple of $\Omega_N$.

The finite second ground-state moment from [Ground-state measure](ground-measure.md#finite-moment-from-the-exterior-charge-estimate) is essential here:

$$
\langle r\rangle\Omega_N\in L^2.
\tag{13}
$$

It lets the original orthogonality pass through the weighted limit. Indeed,

$$
|\langle\mathbf1_{\{r>R\}}\Omega_N,u_j\rangle|
\le
\|\mathbf1_{\{r>R\}}\langle r\rangle\Omega_N\|
\|wu_j\|,
\tag{14}
$$

uniformly in $j$, and the first factor tends to zero with $R$. Thus $u\perp\Omega_N$, so $u=0$.

The entire weighted norm cannot escape to infinity. Fix a radial $\chi_R$ which is zero below $R>R_*$ and one above $2R$, with $|d\chi_R|\le C/R$. Equations (4)--(5) give

$$
\gamma\|r^{-1}\chi_Ru_j\|^2
\le\|Q(\chi_Ru_j)\|^2
\le2\|Qu_j\|^2+\||d\chi_R|u_j\|^2.
\tag{15}
$$

For fixed $R$, the right side tends to zero by (12) and local convergence to zero. The weighted norm inside $2R$ also tends to zero. Since $w\le r^{-1}$ in the exterior, this contradicts $\|wu_j\|=1$ and proves $a_N>0$.

This argument provides a fixed-rank constant by compactness. Neither the interior elliptic estimate nor the contradiction supplies a useful lower bound as $N$ grows.

## Zero Green form

There is a direct critical-weight consequence. Complete
$D(Q)\cap\Omega_N^\perp$ in the norm $\|Qu\|$. By (1), this completion embeds continuously in $L^2_{-1}$. Orthogonality to $\Omega_N$ remains meaningful and closed by (13).

For $f\in L^2_1$, the functional $u\mapsto\langle f,u\rangle$ on this completion satisfies

$$
|\langle f,u\rangle|
\le \|f\|_{L^2_1}\|wu\|
\le a_N^{-1/2}\|f\|_{L^2_1}\|Qu\|.
$$

Riesz representation in the energy completion therefore defines the reduced zero Green operator $G_{0,N}$, with

$$
\langle Qu,Qv\rangle=\langle f,v\rangle,\qquad
u=G_{0,N}f,\quad v\in D(Q)\cap\Omega_N^\perp,
$$

and

$$
\boxed{
HG_{0,N}f=\Pi_Nf,\qquad
\|G_{0,N}\|_{L^2_1\to L^2_{-1}}\le a_N^{-1}.}
\tag{16}
$$

The equation is distributional and the defining solution has finite completed energy; an unweighted bounded inverse of $H$ is not asserted.

For $\epsilon>0$, the ordinary reduced resolvent obeys the same bound,

$$
\|(H+\epsilon)^{-1}\Pi_N\|_{L^2_1\to L^2_{-1}}
\le a_N^{-1},
\tag{17}
$$

by testing its form equation. It converges strongly to $G_{0,N}$ in these critical weighted spaces. One proof uses the energy-space spectral representation: if
$b=H^{-1/2}\Pi_N f$ is the vector supplied by the preceding bounded functional, then

$$
H^{1/2}(H-z)^{-1}\Pi_Nf
=\frac H{H-z}\,b.
\tag{18}
$$

For $z\to0$ in a fixed closed sector separated from the positive real axis, the spectral multiplier in (18) is uniformly bounded and converges strongly to one on the ground complement. This proves energy convergence and hence convergence in $L^2_{-1}$. If $|\arg z|\ge\theta>0$, the corresponding uniform weighted bound is at most
$[\sin(\theta/2)a_N]^{-1}$.

For every $s>1$, the same convergence is in operator norm
$L^2_s\to L^2_{-s}$. Indeed, the critical bound makes both stronger-weight tails uniformly $O(R^{-(s-1)})$; local elliptic regularity for the resolvents and their adjoints, followed by Rellich compactness, gives norm precompactness of the localized family. The strong limit just identified determines every cluster limit. This proves neither operator-norm convergence at $s=1$ nor a positive-axis limiting absorption principle.

## Which current remainders Hardy controls

Write the charge current with the convention

$$
\mathfrak c_Q(A)[x,y]
=i\bigl(\langle Qx,Ay\rangle-\langle Ax,Qy\rangle\bigr).
\tag{19}
$$

The proposed homogeneous estimate has the form

$$
\mathfrak c_Q(A)[x,y]
=\langle x,Qy\rangle+\mathfrak r[x,y],
\qquad
|\mathfrak r[x,y]|
\le C_N\|Qx\|\|Qy\|,
\quad x,y\perp\Omega_N.
\tag{20}
$$

If the actual remainder factors as

$$
\mathfrak r[x,y]=\langle wx,K_Nwy\rangle,
$$

then (1) proves

$$
\boxed{C_N\le\|K_N\|/a_N.}
\tag{21}
$$

In particular, a multiplication remainder $R_N(X)$ with
$\sup_X\langle r\rangle^2\|R_N(X)\|\le K_N$ meets (21).
A remainder with one already present charge factor, such as
$\langle wx,L_NQy\rangle+\langle Qx,\widetilde L_Nwy\rangle$, instead has the bound
$(\|L_N\|+\|\widetilde L_N\|)a_N^{-1/2}$.

The retained forest estimate
$\|\omega^{p+1}B_\alpha\omega^{-p}\|\le L_{N,p}$ from [Recursive eigenstate source](recursive-eigenstate-source.md#exact-retained-correction) supplies one radius power. It does not by itself supply either factorization above. Nor is a critical norm estimate an estimate for its differentiated current; that distinction was already visible in [Forest conjugate form](forest-conjugate-form.md#retained-correction-form).

For ordinary dilation and a multiplication correction,

$$
i[B,A]-B=-X\cdot\nabla B-B.
\tag{22}
$$

An exactly homogeneous coefficient of degree $-1$ has zero defect in (22). Thus the actual geometric cancellation could remove the dangerous term. The critical weighted bound alone does not imply that cancellation or a surviving inverse-square estimate. Increasing the starting radius makes $B$ small in unweighted norm; it does not turn an uncancelled $r^{-1}$ tail into a two-charge form remainder.

## A positive-Hardy counterexample to critical-row promotion

The following is a source-only example, not a BFSS counterexample. On $\mathbb R^9$, let

$$
T=\frac1{\sqrt2}\gamma\cdot p,
$$

and choose a Hermitian involution $M$ anticommuting with all nine Hermitian Clifford matrices $\gamma_j$. For $R_0\ge1$, let $\chi(r/R_0)$ vanish below $R_0$ and equal one above $2R_0$, and put

$$
Q=T+B,\qquad
B(X)=\lambda\chi(r/R_0)\frac{\sin(\log(r/R_0))}{r}M,
\qquad 0<\lambda<\frac7{2\sqrt2}.
\tag{23}
$$

This correction satisfies all the critical weighted bounds, uniformly in $R_0$, and even derivative estimates
$|\partial^kB|\le C_k\lambda(R_0^2+r^2)^{-(k+1)/2}$.
The sharp free Hardy inequality gives

$$
\|Tu\|\ge\frac7{2\sqrt2}\|r^{-1}u\|,
\qquad
\boxed{\|Qu\|\ge
\left(\frac7{2\sqrt2}-\lambda\right)\|r^{-1}u\|.}
\tag{24}
$$

In particular $\ker Q=0$. For ordinary dilation, however, the exterior current defect is

$$
i[Q,A]-Q=-\lambda r^{-1}\cos(\log(r/R_0))M.
\tag{25}
$$

Choose real normalized $f\in C_c^\infty(1<|y|<e^{\pi/4})$, a unit vector $v$ with $Mv=v$, and

$$
u_j(X)=R_j^{-9/2}f(X/R_j)v,\qquad
R_j=R_0e^{2\pi j}.
$$

On these supports the cutoff equals one. Since $T$ exchanges the two $M$ eigenspaces, the kinetic and multiplication images are orthogonal. Exactly,

$$
\begin{aligned}
|\langle u_j,(i[Q,A]-Q)u_j\rangle|
&=\lambda J_f/R_j,\\
\|Qu_j\|^2&=K_f/R_j^2,\\
J_f&=\int |y|^{-1}\cos(\log|y|)|f(y)|^2\,dy>0,\\
K_f&=\tfrac12\|\nabla f\|^2+
\lambda^2\||y|^{-1}\sin(\log|y|)f\|^2.
\end{aligned}
\tag{26}
$$

Therefore (20) would require

$$
C\ge\lambda J_fR_j/K_f\longrightarrow\infty.
\tag{27}
$$

Neither Hardy nor smooth symbol bounds fix this failure. A finite-dimensional zero summand can be added and then removed without changing it.

The example can also retain all sixteen abstract charge relations. Set
$Q_\alpha=\kappa_\alpha\otimes Q$, using a $\mathrm{Cl}_{16}$ family $\kappa_\alpha$ with its chirality grading. Then
$\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}(I\otimes Q^2)$ and every charge is odd. For an even unit vector $e_+$, the opposite-parity tests
$y=e_+\otimes u_j$ and $x=\kappa_\alpha e_+\otimes u_j$ give exactly (26). This does not reproduce BFSS geometry; it isolates why the charge algebra and critical estimates alone do not yield (20).

## A separate cutoff-radius cost

Already for the free charge $T$, an observable $A_{R_0}$ which vanishes on tests supported in $r<R_0$ has a linear radius cost in (20). Choose real normalized $f\in C_c^\infty(|y|<1)$, $\gamma\cdot k\,v=|k|v$, and

$$
u(X)=R_0^{-9/2}e^{ik\cdot X/R_0}f(X/R_0)v.
$$

Its cutoff current is zero, whereas

$$
\langle u,Tu\rangle=\frac{|k|}{\sqrt2R_0},\qquad
\|Tu\|^2=\frac{\|\nabla f\|^2+|k|^2}{2R_0^2}.
$$

Thus

$$
\boxed{
C\ge\frac{\sqrt2|k|R_0}{\|\nabla f\|^2+|k|^2}
=\frac{R_0}{\sqrt2\|\nabla f\|}
\quad\text{if }|k|=\|\nabla f\|.}
\tag{28}
$$

The last expression is the value at that choice of $k$. It applies to an observable whose interior current is genuinely left zero. It is not a universal lower bound for every corrected conjugate operator: the full free dilation has zero remainder independently of any chosen bookkeeping radius, and an interior escape correction can change this test.

## Rank limitation

The later [massive-band inequality](mass-window-hardy-weight.md#actual-band-inequality) gives a coefficient of order $N^{2/3}$ after restriction to $[a/(2N),b/(2N)]$ with $a>0$. Its Euler-current criteria use this actual band restriction; the full-complement counterexample above does not prohibit them. The [actual homogeneous-current calculation](homogeneous-current-rank.md) separately identifies the diagonal cancellation and the remaining connection squeeze term.

The actual new conclusion is positivity of the fixed-rank reduced Hardy coefficient, together with its critical zero Green consequence. The available upper bound $a_N\le49/8$ supplies no growing Hardy coefficient which could automatically offset a growing current numerator in (21).

To reach $C_N=o(\sqrt N)$ by that estimate, the actual inverse-square or charge-factorized remainder and the rank dependence of $a_N$ still have to be controlled together. A surviving inverse-radius Euler defect is a definite obstruction to this route; an exact cancellation can remove it. The starting radius alone forces a linear cost only for the uncorrected interior-vanishing construction in (28), not for an arbitrary physical conjugate operator. No positive spectral atom or massive-window exclusion follows from the present result.
