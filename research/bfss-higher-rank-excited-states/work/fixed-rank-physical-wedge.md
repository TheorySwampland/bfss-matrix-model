# Fixed-rank physical wedge

Date: 2026-10-16. Batch: 047. Status: an induction proving the unshifted physical spectral wedge and the exact angle-independent real intersection for the actual fixed-rank deformation. The proof uses the batch-046 global Fredholm equality and its Gaussian-test identity. The new deduction awaits independent review. The unit [entry](../ENTRY.md) was read in full.

## Result

Use the single actual family $H_n(s)$ fixed for every rank in the [balanced deformation construction](fixed-rank-balanced-deformation-induction.md). No map or child prescription is changed below. For each finite $N$ there is $\varepsilon_N>0$, chosen nonincreasing in $N$, such that every $0<|\theta|<\varepsilon_N$ is simultaneously admissible at all ranks $n\le N$ and

$$
\boxed{
\sigma(H_n(i\theta))\subset\mathcal W_\theta
:=\{x+e^{-2i\theta}y:x,y\ge0\},
\qquad 2\le n\le N.
}
\tag{1}
$$

Take $\varepsilon_N<\pi/4$. For $\theta>0$, this is the closed wedge with arguments between $-2\theta$ and $0$; for negative $\theta$ it is its reflected counterpart. Equation (1) concerns the complete physical spectrum, including its essential part and all possible poles. It is a spectral inclusion, not an unshifted numerical-range or form-coercivity estimate.

Put

$$
\mathcal P_n=\sigma_{\rm p}(H_n)\cap(0,\infty),\qquad
\Lambda_n=\{0\}\cup\mathcal P_n,
\qquad \mathcal P_1=\varnothing,\quad\Lambda_1=\{0\}.
\tag{2}
$$

The zero in $\Lambda_n$ is a bookkeeping threshold. It does not assert a normalizable zero mode. Let $\mathfrak P_N^{\rm prop}$ denote the proper integer partitions of $N$, with at least two blocks, and let $\mathfrak P_N$ also include the one-block partition $(N)$. For the actual complete channel set $\Sigma_{N,\theta}$ from the [global Fredholm theorem](fixed-rank-distorted-essential-spectrum.md), define

$$
T_N(\theta)=\Sigma_{N,\theta}\cap[0,\infty),\qquad
R_N(\theta)=\sigma(H_N(i\theta))\cap[0,\infty).
\tag{3}
$$

Then, without adding closures,

$$
\boxed{
\begin{aligned}
T_N(\theta)
&=\bigcup_{(n_1,\ldots,n_r)\in\mathfrak P_N^{\rm prop}}
\bigl(\Lambda_{n_1}+\cdots+\Lambda_{n_r}\bigr),\\
R_N(\theta)
&=T_N(\theta)\cup\mathcal P_N\\
&=\bigcup_{(n_1,\ldots,n_r)\in\mathfrak P_N}
\bigl(\Lambda_{n_1}+\cdots+\Lambda_{n_r}\bigr).
\end{aligned}
}
\tag{4}
$$

In particular, both sets are independent of every admissible nonzero angle and its sign. Write them as $T_N$ and $R_N$ once this has been proved. A point of $T_N$ need not be a pole or a parent eigenvalue. The physical eigenvalue/pole correspondence is used only on $(0,\infty)\setminus T_N$.

## Fixed family and common angle

There are three rank-dependent analytic inputs: the actual common forms and adjoint identity, the global Fredholm theorem, and the forward Gaussian-test identity with totality at both parameter signs. For each $m\ge2$, choose a positive radius $\eta_m$ on which all three inputs hold for the already fixed family $H_m(s)$, including every required proper-child estimate. The [rank-two physical-sheet exclusion](su3-binary-model-spectrum.md#physical-sheet-pole-exclusion) supplies the base wedge after a further fixed reduction of $\eta_2$ if necessary.

For a finite target $N$, one may take

$$
\varepsilon_N
=\tfrac12\min\{\pi/4,\eta_2,\ldots,\eta_N\}.
\tag{5}
$$

Shrinking these parameter ranges restricts the same actual families; it does not reconstruct a child map, modify a cutoff, or assign a different angle to different blocks. At a rank-$n$ induction step all children have rank less than $n$ and are evaluated at the identical $i\theta$ in the same already fixed families. Equation (5) ensures that their established conclusions apply at that parameter.

Only finitely many positive bounds are minimized. No rank-independent angle is asserted, and no resolvent estimate uniform as $\theta\to0$ is needed. The spectral and test identities below hold separately at every allowed nonzero angle. Their final real-set formulas will then establish cross-angle equality without identifying complex-distorted eigenfunctions at different angles.

## Independent global input

The [fixed-rank Fredholm equality](fixed-rank-distorted-essential-spectrum.md#result) was proved using shifted numerical sectors and full channel form inverses, without an unshifted physical wedge. It gives

$$
\begin{aligned}
\sigma_{\mathrm{ess,F}}(H_n(i\theta))&=\Sigma_{n,\theta},\\
\Sigma_{n,\theta}
&=\bigcup_{(n_1,\ldots,n_r)\in\mathfrak P_n^{\rm prop}}
\left(\sum_{a=1}^r\sigma(H_{n_a}(i\theta))
+e^{-2i\theta}[0,\infty)\right).
\end{aligned}
\tag{6}
$$

Here a rank-one child has spectrum $\{0\}$. Each channel acts on the complete physical graded tensor coefficient, with its actual equal-block exchange identification. The [channel-spectrum theorem](fixed-rank-channel-spectrum.md) proves the full finite child sum formula and its closedness using the actual sectorial realizations. Thus (6) is available before the induction in this note.

Off $\Sigma_{n,\theta}$ the actual operator is Fredholm of index zero, its resolvent is meromorphic with finite-rank principal parts, and every noninvertible point is an isolated finite pole. The complement is connected and contains sufficiently negative real resolvent points. None of these assertions assumes that spectral points on $\Sigma_{n,\theta}$ are poles.

Let $\mathscr D_n$ be the gauge-averaged polynomial Gaussian space in the full physical Hilbert space, and let $T_s^{(n)}$ be the actual forward entire-test half-density pullback. The [Gaussian part of the global theorem](fixed-rank-distorted-essential-spectrum.md#positive-real-pole-away-from-the-channel-set) gives totality of both $T_{i\theta}^{(n)}\mathscr D_n$ and $T_{-i\theta}^{(n)}\mathscr D_n$. Initially near a sufficiently negative $z$,

$$
\left\langle T_{-i\theta}^{(n)}\psi,
(H_n(i\theta)-z)^{-1}T_{i\theta}^{(n)}\phi\right\rangle
=\left\langle\psi,(H_n-z)^{-1}\phi\right\rangle,
\qquad \psi,\phi\in\mathscr D_n.
\tag{7}
$$

The right side is holomorphic on $\mathbb C\setminus[0,\infty)$ because the original physical $H_n$ is self-adjoint and nonnegative. The test pullbacks are used only on their specified entire test space. Boundedness or invertibility of $T_{i\theta}^{(n)}$ on the entire Hilbert space is not assumed.

## Wedge induction

Fix a target $N$ and $0<\theta<\varepsilon_N$. The rank-two case is the cited base theorem. Suppose the wedge inclusion has been proved at every proper rank below $n\le N$.

The set $\mathcal W_\theta$ is a closed convex cone. Every complete proper-child spectrum in (6) lies in it by the induction hypothesis, and $e^{-2i\theta}[0,\infty)$ is one of its boundary rays. Therefore

$$
\Sigma_{n,\theta}\subset\mathcal W_\theta.
\tag{8}
$$

This step retains full child spectra. In particular, inherited real thresholds, child essential spectra, and child nonreal poles all remain included.

Consider

$$
\mathcal U_\theta=\mathbb C\setminus\mathcal W_\theta.
\tag{9}
$$

It is open and connected, contains the negative real axis, and is a subset of $\mathbb C\setminus[0,\infty)$. Equation (8) puts it entirely in the Fredholm region. For fixed $\psi,\phi\in\mathscr D_n$, the left side of (7) is therefore meromorphic on $\mathcal U_\theta$, while the right side is holomorphic there. Their initial equality continues as an equality of meromorphic functions throughout this connected domain.

Suppose $z_0\in\mathcal U_\theta$ were a pole of the operator resolvent. Write its finite Laurent principal part as

$$
(H_n(i\theta)-z)^{-1}
=\sum_{k=1}^{m}(z-z_0)^{-k}A_{-k}+A_0(z).
\tag{10}
$$

The holomorphic right side of (7) forces

$$
\left\langle T_{-i\theta}^{(n)}\psi,
A_{-k}T_{i\theta}^{(n)}\phi\right\rangle=0
\quad\text{for every }\psi,\phi\in\mathscr D_n\text{ and }k\ge1.
\tag{11}
$$

Each $A_{-k}$ is bounded, and both test families are total, so $A_{-k}=0$. The putative pole is removable and cannot be a noninvertible Fredholm point. Thus $\mathcal U_\theta$ lies in the actual resolvent set. Together with (8), this proves (1) at rank $n$ and completes the finite induction.

For negative angles the actual adjoint identity

$$
H_n(-i\theta)=H_n(i\theta)^*
\tag{12}
$$

conjugates the spectrum and gives the reflected wedge. Alternatively the same induction applies with both imaginary signs reversed. In particular there is no spectrum on $(-\infty,0)$ and no spectrum in $\operatorname{sgn}(\theta)\operatorname{Im}z>0$.

The order of this argument matters: the global Fredholm theorem first identifies the non-Fredholm set without using an unshifted wedge; the child wedge then places that set inside the parent wedge; only afterward does the tested physical-sheet identity remove every possible outside pole. There is no assumption about pole structure at an inherited threshold.

## Real channel intersection

For the moment retain the angle in $R_n(\theta)$ and $T_n(\theta)$, and put $R_1(\theta)=\{0\}$. If $\theta>0$, all proper-child spectral points in (6) have nonpositive imaginary part. A nonnegative real sum

$$
E=\sum_{a=1}^r\mu_a+e^{-2i\theta}t,
\qquad \mu_a\in\sigma(H_{n_a}(i\theta)),\quad t\ge0,
\tag{13}
$$

therefore requires $t=0$ and $\operatorname{Im}\mu_a=0$ for every $a$. The wedge also makes each real $\mu_a$ nonnegative. Conversely every such sum is in the channel spectrum by (6). Negative angles give the same conclusion by reversing all imaginary signs. Hence

$$
\boxed{
T_N(\theta)=
\bigcup_{(n_1,\ldots,n_r)\in\mathfrak P_N^{\rm prop}}
\bigl(R_{n_1}(\theta)+\cdots+R_{n_r}(\theta)\bigr).
}
\tag{14}
$$

There is no limiting spectral operation in this argument: the actual channel formula is an exact finite Minkowski sum and is already closed. Complete breakup shows $0\in T_N(\theta)$ for every $N\ge2$, independently of any normalizable zero mode.

If $E>0$ is outside $T_N(\theta)$, it is outside the entire complex channel set. The [actual real-pole correspondence](fixed-rank-distorted-essential-spectrum.md#positive-real-pole-away-from-the-channel-set) then says precisely

$$
E\in\sigma(H_N(i\theta))
\quad\Longleftrightarrow\quad
E\in\mathcal P_N,
\qquad E\in(0,\infty)\setminus T_N(\theta).
\tag{15}
$$

At a point of $T_N(\theta)$, spectral membership follows instead from the essential-spectrum equality in (6), whether or not a parent eigenstate exists there. These two regions give the exact recursion

$$
\boxed{R_N(\theta)=T_N(\theta)\cup\mathcal P_N.}
\tag{16}
$$

Equation (16) also covers a physical eigenvalue lying at an inherited threshold, but supplies no pole, finite Riesz projection, or multiplicity conclusion at that point.

## Flattening and angle independence

The recursion has a finite explicit form. At rank one, $R_1(\theta)=\Lambda_1$. Suppose the second formula in (4) has been established for every proper child. Substitute those formulas into (14). Each proper parent partition is refined by a partition of each of its children. The resulting leaves form a proper partition of $N$: refinement cannot remove the original separation into at least two blocks. Each resulting sum is a sum of the corresponding $\Lambda$ sets.

Conversely, for any proper partition of $N$, every $\Lambda_{n_a}$ lies in $R_{n_a}(\theta)$ by (16) and the rank-one convention. Its sum therefore occurs in (14). This proves the first formula in (4). Adding $\mathcal P_N$ in (16), and recalling that $0$ is already present, adds exactly the one-block partition and proves the second formula. The induction is finite and uses no spectral discreteness at any intermediate threshold.

An equivalent rank-budget expression is

$$
\begin{aligned}
T_N
&=\{0\}\cup
\bigcup_{\substack{\ell\ge1,\ 2\le k_j\le N-1\\
\sum_{j=1}^{\ell}k_j\le N}}
(\mathcal P_{k_1}+\cdots+\mathcal P_{k_\ell}),\\
R_N
&=\{0\}\cup
\bigcup_{\substack{\ell\ge1,\ 2\le k_j\le N\\
\sum_{j=1}^{\ell}k_j\le N}}
(\mathcal P_{k_1}+\cdots+\mathcal P_{k_\ell}).
\end{aligned}
\tag{17}
$$

Only finitely many rank multisets occur. To obtain (17), discard zero-valued leaves from (4); to reverse this operation, fill the unused rank with singleton zero leaves. In the first line, a lone positive leaf has rank at most $N-1$, so at least one additional singleton is available and the partition is proper.

The right sides of (4) and (17) use only the original physical point sets. They contain no angle. Consequently, for any $0<|\theta_1|,|\theta_2|<\varepsilon_N$,

$$
T_N(\theta_1)=T_N(\theta_2),\qquad
R_N(\theta_1)=R_N(\theta_2).
\tag{18}
$$

These total unions are closed because the left sides of (3) are closed. Individual physical point sets or individual sums in (4) need not have been proved closed; no extra closure is appended to them. Potential accumulation at inherited thresholds is retained by the exact union. Formula (18) does not assert angle independence of the complete complex spectral set or of its nonreal poles.

## Positive-energy consequence and scope

For $E\in(0,\infty)\setminus T_N$, the parent physical eigenvalue condition, the real distorted spectral condition, and the real pole condition are equivalent at every admissible nonzero angle. When present, the pole is simple as a resolvent pole, its finite eigenspace is semisimple, and the [finite transfer theorem](fixed-rank-distorted-essential-spectrum.md#positive-real-pole-away-from-the-channel-set) identifies its multiplicity with the physical eigenspace. On the full physical space that multiplicity is divisible by $256$. A compact positive interval disjoint from the closed $T_N$ contains only finitely many such eigenvalues.

At $E\in T_N$, this note establishes its angle-independent membership in the actual Fredholm essential spectrum. It does not decide whether $H_N$ has a normalizable eigenstate at that energy, or give a finite-pole description there. The companion [positive threshold analysis](fixed-rank-positive-threshold.md) studies the geometry and possible accumulation of the sets in (17).

The wedge and real-set formulas are conditional on the already recorded fixed-rank construction and global Fredholm theorem; their new step is the finite induction from those inputs. They concern the complete physical Hilbert space. A specified ordinary or superspin sector requires its own channel-admission statement before replacing its threshold set by (4). Neither the wedge nor the inherited sums prove existence or absence of a positive-energy parent bound state.
