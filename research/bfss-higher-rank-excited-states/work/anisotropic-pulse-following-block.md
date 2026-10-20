# Pulse extension through a following gap block

Date: 2026-10-20. Batch: 061. Status: a phase-independent finite-block extension, a rigorous Lamé area comparison, and an actual four-gap continuation excluding two consecutive half-speed pulses on the first two gap pairs. The unit [ENTRY](../ENTRY.md) was reread in full. The AI forum is closed and there is no partner unit.

The [completed-pulse phase obstruction](anisotropic-completed-pulse-phase-obstruction.md) rules out iteration by a full child-phase output circle. The present result instead follows every output of an already completed pulse through a subsequent finite block, without imposing new line conditions. A sufficiently strong final contraction leaves too little transverse action for that block to cause another substantial slowdown.

For the actual frozen Lamé family, the new analytic estimate is

$$
\boxed{\mathcal S_2-\mathcal S_3-\mathcal S_4>10^{-6}a_H^2,\qquad
 a_H=(H/4)^{1/4}.}
$$

Consequently, every sufficiently slow half-speed growing–decaying pulse across gaps $1,2$ continues through gaps $3,4$ with only exponentially small additional speed loss. It cannot be followed there by another half-speed pulse. The proof includes a positive lower bound on the continuing state; it does not obtain another exact pair of Floquet-line matches.

## Finite-block extension

Fix $H>0$ and an actual selected adjacent growing–decaying pulse from the [input-action construction](anisotropic-input-action-covering.md). Write

$$
s_{\mathrm{in}}=v,\qquad
\Delta=v-w,\qquad s_{\mathrm{out}}=w,\qquad
0<\Delta\le v/2.
$$

Let $B>0$ be the physical-time growth integral of its final, decaying frozen gap. Let $e_*$ be its exterior stable output section, with action $J_*$. Choose a fixed later stable section $e_f$. Suppose the finite corridor $[e_*,e_f]$ contains finitely many open frozen gaps, of total growth integral

$$
T=\sum_{\text{gaps in }[e_*,e_f]}\mathcal S_k(H)<B.
$$

Stable portions are included in this corridor. All choices are fixed before the incoming speed is sent to zero.

**Theorem.** For every $0<\eta<2(B-T)$, choose sufficiently thin fixed edge strips and corresponding pulse matching sections. For sufficiently small $v>0$, every resulting completed-pulse output reaches $e_f$ monotonically. Its additional speed loss obeys

$$
\boxed{
0\le w-s_f\le
C_\eta\frac vw\Delta
\exp\!\left[-\frac{2(B-T)-\eta}{w}\right].
}
$$

At the final stable section,

$$
\boxed{
 c_\eta v\Delta
 \exp\!\left[-\frac{2(B+T)+\eta}{w}\right]
 \le J_f\le
 C_\eta v\Delta
 \exp\!\left[-\frac{2(B-T)-\eta}{w}\right].
}
$$

The same action bounds hold at any fixed intermediate stable section with $T$ replaced by the accumulated gap area of that prefix. The constants and speed threshold are uniform in $\Delta$ and in the phases of the completed-pulse outputs. They depend on the entire finite corridor and the strip choices.

This theorem is an implication for actual completed pulses. It assumes neither a future pulse nor a future Floquet-line match.

### Terminal pulse estimate

The terminal speed localization from Batch 059 gives, after allocating a small error allowance $\varepsilon>0$,

$$
 c_\varepsilon v\Delta
 e^{-(2B+\varepsilon)/w}
 \le J_*\le
 C_\varepsilon v\Delta
 e^{-(2B-\varepsilon)/w}.
$$

The estimate is uniform as $\Delta\downarrow0$. On each retained compact part of the final decaying gap, backward cone expansion makes the remaining forward amplitude and radial loss exponentially small. Its speed therefore equals $w$ up to an exponentially small relative error. The omitted edge pieces absorb the prescribed $\varepsilon$ margin. The comparability $v/2\le w<v$ is essential to this stated uniform family.

### Phase-independent prefix estimate

Choose a fixed number

$$
T/B<r<1.
$$

Temporarily restrict the continuation to a prefix on which $s\ge rw$. The exact radial identity is

$$
s'=-6eu^2.
$$

On this positive finite corridor it gives $\int u^2dt\le Cw$. Unit-time observability, with the known initial state used on a short initial prefix, gives a pointwise bound $u^2+u'^2\le Cw$. The identity

$$
(uu')'=u'^2-(3e^2+2w_{\rm child}^2+u^2)u^2
$$

then gives $\int(u^2+u'^2)dt\le Cw$. Here $w_{\rm child}$ denotes the child coordinate called $w(t)$ in the equations; the unadorned scalar $w$ in this theorem denotes the outgoing radial speed.

The energy relation and $\int s^2dt=\int s\,de\le Cw$ imply

$$
\int|a-a_H|dt\le Cw.
$$

Thus the actual amplitude correction to each fixed-core Floquet exponent is integrable, even if the passage takes a long time. The moving-frame error has the form $O(s+u^2)$ and also has a bounded time integral.

Use positive Floquet metrics on stable portions and a diagonal Floquet frame on each compact gap core. Across every prefix, regardless of transverse phase,

$$
\sup(u^2+u'^2)
\le C_\varepsilon J_*
\exp\!\left[\frac{2T+\varepsilon}{rw}\right].
$$

The positive core exponents contribute their integrated areas divided by the minimum speed. Stable segments cost bounded factors. The finitely many thin edge strips account for $\varepsilon/(rw)$.

Combining this estimate with the terminal upper bound gives

$$
\sup(u^2+u'^2)
\le C_\varepsilon v\Delta e^{-\gamma/w},
\qquad \gamma>0,
$$

because $r>T/B$ and $\varepsilon$ can be chosen sufficiently small.

### Closing the speed bootstrap

The duration of a prefix is at most $(e_f-e_*)/(rw)$. Therefore

$$
0\le w-s\le
C\frac{v\Delta}{w}e^{-\gamma/w}
\le C\Delta e^{-\gamma/w}.
$$

Since $\Delta\le w$, this is smaller than $(1-r)w$ for sufficiently small $v$. The speed cannot reach the bootstrap boundary. Bounded energy prevents finite-time blowup in the fixed corridor, and $s\ge rw$ forces the trajectory to reach $e_f$.

The established bound improves the actual speed to

$$
s=w\bigl[1+O(e^{-\gamma/w})\bigr]
$$

throughout the block. Repeating the same transfer estimate with this now-known speed replaces $rw$ by $w$ with a bounded logarithmic error. Splitting the remaining strip allowance proves the sharp exponent $2(B-T)-\eta$ in the theorem.

### Positive action bound

Along the realized exact trajectory, $X=(u,u')^T$ solves a linear equation with its actual coefficient,

$$
X'=\begin{pmatrix}0&1\\-3e^2-2w_{\rm child}^2-u^2&0\end{pmatrix}X.
$$

This matrix has trace zero, so its fundamental matrix has determinant one. The same Floquet estimate bounds its largest singular value by

$$
C_\varepsilon\exp[(T+\varepsilon)/w].
$$

Its smallest singular value is the reciprocal of the largest one. Stable metric comparability therefore gives

$$
J_f\ge c_\varepsilon J_*e^{-(2T+\varepsilon)/w}.
$$

Together with the terminal lower bound, this proves the stated positive lower action estimate. This determinant argument concerns the propagator along one actual trajectory; it is not a claim about the derivative of the nonlinear Poincaré map.

If the first pulse has $\Delta\ge\delta_0v$ for fixed $\delta_0>0$, its initial action already satisfies

$$
J_{\mathrm{in}}\ge
c_\eta\delta_0v^2e^{-(2\mathcal S_{\mathrm{first}}+\eta)/v}>0.
$$

Every such root has a quantitatively nonzero continuation through the chosen finite block. The allowable $v$ can still shrink when the block is enlarged.

## Analytic Lamé area certificate

The following establishes $\mathcal S_2>\mathcal S_3+\mathcal S_4$ for the actual frozen family. It uses Fourier coefficients, resolvent bounds, and a trace expansion. No numerical trajectory or monodromy integration is used.

### Centered spectral coordinate

Let $K=K(1/2)$ and $E=E(1/2)$, using the elliptic parameter convention. Put

$$
\alpha=\frac\pi{2K},\qquad C=\frac EK-\frac12,
\qquad q=e^{-\pi}.
$$

For a frozen child $w_{\rm child}(t)=a\,\operatorname{cn}(2at\mid1/2)$, set $x=2a\alpha t$. The transverse equation becomes

$$
-y_{xx}+V(x)y=\lambda(e)y,
\qquad
\lambda(e)=\frac{3e^2/(4a^2)+C}{\alpha^2},
$$

where $V$ has period $\pi$, mean zero, and Fourier coefficients

$$
V(x)=\sum_{m\ne0}v_m e^{2imx},\qquad
v_m=-\frac{4|m|q^{|m|}}{1-q^{2|m|}}.
$$

These coefficients follow by centering and rescaling the squared Jacobi-function Fourier expansion in [DLMF 22.11.13](https://dlmf.nist.gov/22.11.E13).

The elementary bounds $1/24<q<1/23$ give

$$
\|V\|_\infty\le
\frac{8q}{(1-q)^2(1-q^2)}<\frac25=:r,
$$

$$
L:=\int_0^\pi|V(x)|dx
\le 16\sum_{m\ge1}\frac{mq^m}{1-q^{2m}}<\frac45.
$$

The second bound uses $\int_0^\pi|\cos(2mx)|dx=2$. The $n$th pair of periodic or antiperiodic edges lies in

$$
I_n=[n^2-r,n^2+r].
$$

Write its centered spectral width as $g_n=\lambda_n^+-\lambda_n^-$.

### Fourier–Schur width bound

On the Fourier lattice $k\equiv n\pmod2$, let $P$ project onto the modes $e^{inx},e^{-inx}$, and let $Q=1-P$. The free diagonal operator has entries $k^2$. For $\lambda\in I_n$ and $n=2,3,4$, put

$$
d_n=4(n-1)-r.
$$

The free and full complementary resolvents obey

$$
\|R_0\|\le d_n^{-1},\qquad
\|R\|\le(d_n-r)^{-1}.
$$

Each coupling column $a_\pm=QV e_{\pm n}$ has squared norm at most

$$
A^2:=\frac{32q^2(1+q^2)}{(1-q^2)^5}<33q^2.
$$

Reflection symmetry gives an exact effective matrix

$$
\begin{pmatrix}n^2+a(\lambda)&\beta(\lambda)\\
\beta(\lambda)&n^2+a(\lambda)\end{pmatrix},
\qquad
\beta=v_n+\langle a_+,Ra_-\rangle.
$$

Its second-order approximation $\beta_0=v_n+\langle a_+,R_0a_-\rangle$ satisfies

$$
|\beta-\beta_0|
\le\frac{A^2r}{d_n(d_n-r)}
\le c_nq^2,
\qquad
(c_2,c_3,c_4)=\left(\frac{55}{48},\frac{55}{228},\frac{165}{1624}\right).
$$

To bound $\beta_0$, set $D_n=4nq^n/(1-q^{2n})$. Its interior and exterior terms give

$$
\beta_0=-D_n+I_n^{\mathrm{int}}-O_n,
\qquad 0\le O_n<9q^{n+2},
$$

$$
I_2^{\mathrm{int}}=v_1^2/\lambda,\qquad
I_3^{\mathrm{int}}=2v_1v_2/(\lambda-1),\qquad
I_4^{\mathrm{int}}=2v_1v_3/(\lambda-4)+v_2^2/\lambda.
$$

For completeness, the exterior sum is

$$
O_n=2\sum_{\ell\ge1}
\frac{|v_\ell v_{n+\ell}|}{(n+2\ell)^2-\lambda}
\le\frac{80}{9}\frac{q^{n+2}}{(1-q^2)^3}<9q^{n+2}.
$$

The interior bounds on the indicated windows are

$$
I_2^{\mathrm{int}}\le\frac92q^2,
\qquad
\frac{160}{21}q^3\le I_3^{\mathrm{int}}<9q^3,
$$

$$
\left(\frac{240}{31}+\frac{160}{41}\right)q^4
\le I_4^{\mathrm{int}}<13q^4.
$$

Direct rational comparison at $q=1/23$ then gives

$$
\beta_2\le-\frac{113}{48}q^2,
\qquad
|\beta_{0,3}|<\frac92q^3,
\qquad
|\beta_{0,4}|<\frac92q^4.
$$

For example, the two latter upper comparisons are

$$
\frac{12}{1-q^6}-\frac{160}{21}+9q^2<\frac92,
$$

$$
\frac{16}{1-q^8}-\frac{240}{31}-\frac{160}{41}+9q^2<\frac92.
$$

The diagonal term obeys $a'(\lambda)=-\langle a_+,R^2a_+\rangle$. Hence

$$
1\le\frac{d}{d\lambda}[\lambda-n^2-a(\lambda)]
\le1+\frac{A^2}{(d_n-r)^2}.
$$

The two edge equations are $\lambda-n^2-a=\pm\beta$. They yield an upper width bound $g_n\le2\sup|\beta|$, and a lower bound by $2\inf|\beta|$ divided by the last derivative upper bound when $\beta$ has fixed sign. Therefore

$$
\boxed{
 g_2>\frac1{125},\qquad
 g_3<\frac1{600},\qquad
 g_4<\frac1{2300}.
}
$$

Explicit rational estimates sufficient for these assertions are

$$
g_2\ge\frac{(113/24)q^2}{1+825q^2/256}
>\frac{113/24}{576+825/256}>\frac1{125},
$$

$$
g_3\le9q^3+\frac{55}{114}q^2<\frac1{600},\qquad
g_4\le9q^4+\frac{165}{812}q^2<\frac1{2300}.
$$

### Discriminant curvature and physical area

Let $D(\lambda)$ be the period-$\pi$ discriminant and

$$
\beta_F(\lambda)=\frac1\pi
\operatorname{arcosh}\frac{|D(\lambda)|}{2}.
$$

The exact physical exponent and area are

$$
\gamma(e)=2a\alpha\,\beta_F(\lambda(e)),
$$

$$
\mathcal S_n=
\frac{2a^2\alpha^3}{\sqrt3}
\int_{\lambda_n^-}^{\lambda_n^+}
\frac{\beta_F(\lambda)}{\sqrt{\alpha^2\lambda-C}}\,d\lambda.
$$

A mean-zero Dyson expansion gives

$$
\left|D''(\lambda)-(2\cos\pi\sqrt\lambda)''\right|
\le\frac{2\pi^2}{\lambda}
\left(e^{L/\sqrt\lambda}-1-\frac L{\sqrt\lambda}\right).
$$

To derive it, at a fixed real $\lambda$ normalize the first-order system with $k=\sqrt\lambda$. Its free propagators are orthogonal. Both a potential insertion and a spectral-parameter insertion have norm $1/k$. Summing the ordered words with $r$ potential insertions and two parameter insertions bounds their second derivative by

$$
\frac{2\pi^2}{\lambda}\frac{(L/\sqrt\lambda)^r}{r!}.
$$

The first-order potential contribution to the discriminant vanishes identically because the potential has mean zero. Summing $r\ge2$ gives the estimate. Summing all terms gives the useful absolute bound

$$
|D''(\lambda)|\le\frac{2\pi^2}{\lambda}e^{L/\sqrt\lambda}.
$$

With $L<4/5$, these imply

$$
D''<-0.4\quad(3.6\le\lambda\le4.4),
$$

$$
|D''|<3.1\quad(\lambda\ge8.6),\qquad
|D''|<1.6\quad(\lambda\ge15.6).
$$

For the first inequality, the free negative curvature has magnitude greater than $0.978$ and the correction is less than $0.564$. The other two inequalities follow directly from the absolute bound. On the second-gap window the same absolute bound is less than $9$.

Inside a gap put

$$
F=(-1)^nD-2,\qquad x=\lambda-\lambda_n^-,\qquad
y=\lambda_n^+-\lambda.
$$

Its endpoint values vanish. The curvature estimates give

$$
F\ge0.2xy\quad(n=2),\qquad
F\le\frac{3.1}{2}xy\quad(n=3),\qquad
F\le\frac{1.6}{2}xy\quad(n=4).
$$

Also $F<9g_2^2/8<1$ on the second gap because $g_2\le0.8$. Use

$$
\frac{\sqrt F}{\sqrt{1+F/4}}
\le\operatorname{arcosh}(1+F/2)\le\sqrt F,
\qquad
\int_{\lambda^-}^{\lambda^+}\sqrt{xy}\,d\lambda
=\frac{\pi g^2}{8}.
$$

The elementary elliptic bounds $0.84<\alpha<0.85$ and $0.2<C<0.25$ now yield

$$
\boxed{
 \mathcal S_2>\frac9{500}a^2g_2^2,\qquad
 \mathcal S_3<\frac1{20}a^2g_3^2,\qquad
 \mathcal S_4<\frac3{100}a^2g_4^2.
}
$$

These elliptic bounds can be obtained without a numerical special-function evaluation. If $b_j=[\binom{2j}{j}/4^j]^2$, then

$$
\frac K{\pi/2}=\sum_{j\ge0}b_j2^{-j},\qquad
\frac E{\pi/2}=1-\sum_{j\ge1}\frac{b_j2^{-j}}{2j-1}.
$$

Truncate at $j=8$ and use $b_j\le1$ to bound each tail by $2^{-8}$. The resulting rational intervals imply the stated looser bounds.

Combining the width and area estimates proves

$$
\begin{split}
\frac{\mathcal S_2-\mathcal S_3-\mathcal S_4}{a^2}
&>\frac{9}{500\cdot125^2}
-\frac{1}{20\cdot600^2}
-\frac{3}{100\cdot2300^2}\\
&=\frac{2398211}{2380500000000}>10^{-6}.
\end{split}
$$

It also proves $\mathcal S_3+\mathcal S_4<\mathcal S_2/7$. All rational comparisons in the Schur estimate and the final area combination were evaluated with exact rational arithmetic. This checks the new analytic certificate; no previous numerical spectral calculation was rerun.

## Concrete four-gap consequence

Take a sufficiently slow completed half-speed pulse across the first two positive gaps:

$$
s_L=v,\qquad s_*=v/2,\qquad\Delta=v/2.
$$

Use the certified inequality with $B=\mathcal S_2$ and $T=\mathcal S_3+\mathcal S_4$. Every such actual root continues through the third and fourth gaps to a fixed stable section beyond them, with

$$
\boxed{
 s_f=\frac v2\bigl[1-O(e^{-c/v})\bigr],\qquad
 c v^2e^{-C/v}\le J_f\le C v^2e^{-c/v}.
}
$$

Both constants in the exponential estimates are positive and independent of the choice of root. The initial action also has a positive lower bound of this form for fixed $v$. This is an exact nonzero four-gap continuation with the full child and radial feedback.

For any fixed $\rho>0$, no second pulse contained in that following block can lose a fraction $\rho$ of its incoming speed once $v$ is sufficiently small. In particular, the first half-speed pulse cannot be followed by another half-speed growing–decaying pulse across gaps $3,4$, regardless of phase selection. A possible second line-matched pulse with exponentially small loss is not excluded.

The mechanism differs from the earlier topological obstruction. The obstruction to a second substantial pulse here is dynamical: the entire available future amplification is smaller than the preceding attenuation, and the exact radial budget forces negligible slowdown for every phase.

## Remaining scope

The finite-block theorem can be applied to any other fixed block once its area inequality is established. It supplies genuine finite continuations and a nonzero state bound, but it does not assert a new pair of exact line conditions at the far end. The constructed future passage may lie outside the completed-pulse locus.

The proof has not established a uniform bound on stable transfer constants, edge-strip choices, or admissible speeds as the final gap index grows. The present certificate concerns gaps $2,3,4$; no infinite tail inequality is inferred from it. Enlarging the block while shrinking the allowed initial speed can still send the quantitative initial-state lower bound to zero.

Thus this batch excludes the first proposed pair of consecutive substantial slowdowns and proves a concrete four-gap extension. Small-loss second-pulse matching, arbitrary compatible pulse chains, and infinite logarithmic escape remain unresolved. No quantum BFSS spectral conclusion follows.
