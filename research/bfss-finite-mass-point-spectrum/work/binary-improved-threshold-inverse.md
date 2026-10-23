# Improved physical threshold inverse

## Result

The stronger exterior coefficient already established in [weighted global selection](binary-global-selection.md), equation (19), improves the later physical Hardy and child-inverse interfaces. The improvement uses the actual fixed-rank operator on the complete gauge-physical Hilbert space. It does not require a new profile theorem, a point-spectrum restriction, or uniqueness of the zero mode.

Fix a rank $n\ge2$, a real unit physical charge $Q$ with $Q^2=H_n$, and put

$$
\rho=\langle U\rangle,\qquad
\mathcal Z=\ker H_n,\qquad
P_0=\mathbf1_{\{0\}}(H_n),\qquad P_+=1-P_0.
\tag{1}
$$

At this fixed rank the following estimates hold:

$$
\boxed{
\begin{aligned}
\|\rho^{-s}u\|&\le C_{n,s}\|\rho^{1-s}Qu\|,
&&u\perp\mathcal Z,\quad 0<s<7/2,\\
\|\rho^aQ^{-1}P_+g\|&\le C_{n,a}\|\rho^{a+1}g\|,
&&0\le a<5/2,\\
\|H_n^{-\nu}P_+g\|&\le C_{n,\nu}\|\rho^{2\nu}g\|,
&&0\le\nu<7/4.
\end{aligned}}
\tag{2}
$$

The first line is for the physical charge domain with the displayed weighted right side finite. The inverse expressions are the actual reduced spectral inverses, with their closed domains justified below. Constants have no established uniform rank bound.

For the canonical nine-dimensional center Hamiltonian $K_C=-\Delta_C/2$, a source compact in both center and child variables consequently satisfies

$$
\boxed{
(H_n+K_C)^{-1}P_+g
\in L^2(\langle C\rangle^q\,dC;\mathcal H_n)
\quad\text{for every }q<12.
}
\tag{3}
$$

In particular, the complete compact positive-child inner-boundary response has an eleventh center moment. The thirteenth moment and the endpoint twelve are not supplied. The complete noncompact moving-collar source and full Schur bulk term remain in the actual equation.

## Stronger exterior input and whole kernel

The input is precisely the accepted fixed-rank exterior inequality

$$
\|rQv\|\ge c\|v\|,
\qquad \operatorname{supp}v\subset\{r>R_{n,c}\},
\qquad c<\frac7{2\sqrt2}.
\tag{4}
$$

The proof in [weighted global selection](binary-global-selection.md), equations (8)–(19), tests the adjoint $Q_hr$ on the corrected actual profile lift and retains the free angular Clifford operator. Its $7/(2\sqrt2)$ coefficient already applies to one real physical charge and every fermion component. No singlet restriction is needed for (4). The later [Hardy note](point-weighted-hardy-escape.md) and [weighted inverse note](binary-weighted-child-inverse.md) used the weaker coefficient $5/(2\sqrt2)$; their domain arguments introduce no separate restriction at that value.

The zero-mode multiplier argument behind equation (22) of the stronger note works for an arbitrary $\Omega\in\mathcal Z$ after restoring $\|\Omega\|$. Thus, for every $0<p<7$ and sufficiently large fixed $R$,

$$
\|r^{p/2}\Omega\|^2
\le(2R)^p\left[1+\frac{64}{(7-p)^2}\right]\|\Omega\|^2.
\tag{5}
$$

It follows that $\rho^sP_0$ is bounded for every $s<7/2$. This conclusion retains the entire zero kernel; the uniqueness assertion appearing elsewhere in the older note is unnecessary here. Uniform tails from (5) and local charge ellipticity also make the unit ball of $\mathcal Z$ compact, as in [the full-kernel observation](binary-full-kernel-observation.md). Hence $\dim\mathcal Z<\infty$.

The weighted distributional kernel has the corresponding range. Suppose $Qu=0$ distributionally and $\rho^{-s}u\in L^2$, with $s<7/2$. Choose $c>s/\sqrt2$ in (4), a fixed inner exterior cutoff $\chi$, and $m_\epsilon(r)=(1+\epsilon r)^{-s}$. For each $\epsilon>0$, $\chi m_\epsilon u\in L^2$. Outer cutoffs and the exact scalar symbol give

$$
\left(c-\frac{s}{\sqrt2}\right)
\|\chi m_\epsilon u\|
\le C\|\mathbf1_{\{R<r<2R\}}u\|,
\qquad |r m_\epsilon'|\le s m_\epsilon.
\tag{6}
$$

The right side is independent of $\epsilon$. Local ellipticity gives its finiteness. Fatou as $\epsilon\downarrow0$ yields $u\in L^2$; ordinary charge-core approximation then gives

$$
\boxed{
Qu=0,\quad\rho^{-s}u\in L^2,\quad0<s<7/2
\quad\Longrightarrow\quad u\in\mathcal Z.
}
\tag{7}
$$

This is the exact distributional-kernel input needed by both reduced estimates. It is a zero-energy assertion, not a positive-energy radiation estimate.

## Reduced Hardy estimate

Apply (4) to $r^{-s}u$ in the exterior. The symbol identity gives

$$
\left(c-\frac{s}{\sqrt2}\right)\|r^{-s}u\|
\le\|r^{1-s}Qu\|,
\qquad 0<s<7/2.
\tag{8}
$$

The extension to the indicated weighted domains uses outer cutoffs exactly as in (6). Replacing $r$ by $\rho$ changes only fixed exterior constants.

For completeness, the global reduced argument uses all of (5)–(8). Failure of the first line of (2) supplies $u_j\perp\mathcal Z$ with $\|\rho^{-s}u_j\|=1$ and $\|\rho^{1-s}Qu_j\|\to0$. Local ellipticity and compactness give a weighted weak and locally strong limit $u$ satisfying $Qu=0$. Equation (7) puts it in $\mathcal Z$. For every $\omega\in\mathcal Z$,

$$
|\langle\mathbf1_{\{r>R\}}\omega,u_j\rangle|
\le\|\mathbf1_{\{r>R\}}\rho^s\omega\|\longrightarrow0
\quad(R\to\infty),
\tag{9}
$$

uniformly in $j$, by (5). Orthogonality therefore passes to the limit and $u=0$. Applying (8) to a fixed exterior cutoff of $u_j$ makes its exterior weighted norm tend to zero; local convergence does the same in the interior. This contradicts its normalization. Thus the first line of (2) holds in the claimed full range.

Let $P_q=\mathbf1_{(0,q^2]}(H_n)$, $0<q\le1$. The case $s=1$, Hölder for $s<1$, and the ordered induction

$$
\|\rho^{-s}P_q\|
\le C_{n,s}q\|\rho^{-(s-1)}P_q\|
\tag{10}
$$

for $s>1$ prove

$$
\boxed{\|\rho^{-s}P_q\|\le C'_{n,s}q^s,
\qquad0<s<7/2.}
\tag{11}
$$

This covers the whole positive low spectral interval. For an actual point sequence $H_n\psi_j=q_j^2\psi_j$, $q_j\downarrow0$, the accepted [wavelength escape theorem](stopped-wavelength-escape.md) and interpolation between exponents $s<p<7/2$ give $\|\rho^{-s}\psi_j\|=o(q_j^s)$. No corresponding little-$o$ operator bound on the continuous interval is inferred.

In particular the already accepted ordered source rows of radius order $5/2$ now have their exact zero-weight endpoint $O(q^{5/2})$ on the full low interval, and $o(q_j^{5/2})$ on an actual point sequence. The order-one inherited connection keeps its original critical weight obstruction. Improving the exterior coefficient does not turn that connection into an order-$5/2$ row.

## Common-domain inverse

Set $C=[Q,\rho]$, so $C^*=-C$ and $\|C\|\le1/\sqrt2$. On the maximal common graph domain

$$
\mathcal D=\{f\in L^2:\rho Qf\in L^2
\text{ distributionally}\},
\tag{12}
$$

define

$$
T_a=\rho^{a+1}Q\rho^{-a}=\rho Q-aC,
\qquad T_a^*=\rho Q+(a+1)C.
\tag{13}
$$

Both domains equal $\mathcal D$. Closedness, physical core approximation and the adjoint identity follow from the same bounded commutator and local ellipticity used in [the weighted inverse construction](binary-weighted-child-inverse.md#a-common-domain-fredholm-family). Radial core cutoffs have $\|\rho[Q,\chi_R]f\|\to0$. No unproved invariance of an operator domain under a sharp spectral projection is used.

For $0\le a<5/2$, choose

$$
\frac{a+1}{\sqrt2}<c<\frac7{2\sqrt2}.
\tag{14}
$$

Equation (4) gives exterior lower bounds for both $T_a$ and its adjoint. The fixed compact interior multiplier is graph compact. Both operators therefore have closed range and finite-dimensional kernel and cokernel. Equations (5) and (7) identify them exactly:

$$
\ker T_a=\rho^a\mathcal Z,
\qquad
\ker T_a^*=\rho^{-(a+1)}\mathcal Z.
\tag{15}
$$

For $g\perp\mathcal Z$, the right side $\rho^{a+1}g$ is orthogonal to the second space in (15). Solve $T_av=\rho^{a+1}g$, put $u=\rho^{-a}v$, and subtract $P_0u$. The subtraction costs a bounded weighted norm by (5). The resulting solution lies in $\mathcal Z^\perp$, solves $Qu=g$, and is the actual spectral inverse. For unrestricted $g$, the bounded whole-kernel weighted projection gives

$$
\|\rho^{a+1}P_+g\|
\le C_{n,a}\|\rho^{a+1}g\|.
\tag{16}
$$

This proves the second line of (2). Composing two such inverses in their actual weighted domains gives

$$
\boxed{
\|\rho^aH_n^{-1}P_+g\|
\le C_{n,a}\|\rho^{a+2}g\|,
\qquad0\le a<3/2.
}
\tag{17}
$$

The first application has exponent $a+1<5/2$, and its output is exactly in the weighted domain required by the second. Both outputs are orthogonal to the complete kernel.

## Fractional extension with the longer strip

The stronger exponent in (17) requires a longer interpolation strip than the one used in the previous inverse note. Its endpoint $a=0$ proves $H_n^{-1}P_+\rho^{-2}\in\mathcal B$. Use the regularized ordered family

$$
F_\epsilon(z)=(H_n+\epsilon)^{-z/2}P_+\rho^{-z},
\qquad0\le\operatorname{Re}z\le2.
\tag{18}
$$

The line $\operatorname{Re}z=0$ has norm at most one. On the other line factor

$$
F_\epsilon(2+it)
=(H_n+\epsilon)^{-it/2}
\bigl[(H_n+\epsilon)^{-1}P_+\rho^{-2}\bigr]\rho^{-it}.
\tag{19}
$$

The middle factor is bounded uniformly in $\epsilon$: it equals $H_n(H_n+\epsilon)^{-1}$ times the established reduced inverse. Three-lines interpolation and spectral Fatou give

$$
\|H_n^{-\theta/2}P_+f\|
\le C_n^{\theta/2}\|\rho^\theta f\|,
\qquad0\le\theta\le2.
\tag{20}
$$

Apply (20) with $\theta=a$ to the actual vector $H_n^{-1}P_+g$ in (17). Its ordered spatial norm is available before the additional inverse is applied. Therefore

$$
\|H_n^{-(1+a/2)}P_+g\|
\le C_{n,a}\|\rho^{a+2}g\|,
\qquad0\le a<3/2.
\tag{21}
$$

Together with (20), this proves the third line of (2). The endpoint $\nu=7/4$ is not reached: it would require the limiting exterior/Fredholm estimate and the seventh zero-mode moment.

## Complete compact boundary response

Let $g(C,U)$ have center support $|C|\le L_C$, $L_C\ge1$, and child support $\rho\le L_U$. All physical cutoff terms are first combined into this raw source. Then

$$
\|H_n^{-\nu}P_+g\|_{L^2_C}
\le C_{n,\nu}L_U^{2\nu}\|g\|,
\qquad1\le\nu<7/4.
\tag{22}
$$

The projection $P_+$ may spread child support. It is paid by (16), rather than commuted through that support.

Set $q=4\nu+5$ and $b=(H_n+K_C)^{-1}P_+g$. The spectral Green-kernel identity used in [the previous compact-source proof](binary-weighted-child-inverse.md#compact-source-response) gives the far-source estimate. The source region uses the separate joint spectral bound $\|b\|\le\|H_n^{-1}P_+g\|$. Together,

$$
\boxed{
\|\langle C\rangle^{q/2}b\|
\le C_q\left(
L_C^{9/2}C_{n,\nu}\|\rho^{2\nu}g\|
+L_C^{q/2}C_{n,1}\|\rho^2g\|
\right),
\quad9\le q<12.
}
\tag{23}
$$

This proves (3), including lower moments. At the eleventh moment the concrete numerator is $\nu=3/2$, so the raw spatial source cost is $\rho^3g$.

For the actual inner-boundary source of [the forced boundary equation](binary-forced-boundary-moment.md), retain $x=\chi_{\rm total}\Psi_N$, $h=J^*x$ and $g_\partial=[K_C,\eta]h$. The complete $\chi_{\rm total}$ includes the child-side and every auxiliary physical cutoff; $\eta$ has a fixed compact center transition. Then $h$ and $g_\partial$ have bounded child support on that transition, and local physical first-derivative regularity gives $g_\partial\in L^2$. Equation (23) applies to the complete positive-child response

$$
\boxed{
(H_n+K_C)^{-1}P_+g_\partial
\in L^2(\langle C\rangle^{11}\,dC;\mathcal H_n).
}
\tag{24}
$$

It retains all positive child states, including any point spectrum. Separate normal Schur terms are not declared compact, because their inverse can spread support.

The sharper adjusted-moment criterion in [the inner-boundary note](binary-inner-boundary-source.md#sharp-compact-source-criterion) is also paid at $q=11$. On a bounded positive child-energy band, the exact required list is

| Adjusted source moment | Required spectral integral |
| --- | --- |
| $m_{00,0}+\frac H9m_{00,1}$ | $\int\lambda^{-3}\,d\mu<\infty$ |
| $m_{1m,0}$ | $\int\lambda^{-2}\,d\mu<\infty$ |
| $m_{2m,0}$ | $\int\lambda^{-1}\,d\mu<\infty$ |
| $m_{3m,0}$ | $\int\log(2+\lambda^{-1})\,d\mu<\infty$ |

Indeed $g_\partial=H^{3/2}w$ on $P_+$ with $w\in L^2$ and compact center support. Every bounded-energy adjusted moment commutes with this child power, so the first listed inverse norm and all weaker ones are finite. This argument keeps the corrected monopole and the complete source; it does not assign a condition to an isolated ordinary monopole.

## Remaining source and rank dependence

On a moving side collar $|C|\asymp R$ with child support $O(R)$, the same theorem costs $R^{2\nu}$. For the actual raw charge commutator $e_R$, whose norm is $O(R^{-1}\sqrt{m_R^\chi})$, it gives only

$$
\|H_n^{-\nu}P_+J^*e_R\|
\le C_{n,\nu}R^{2\nu-1}\sqrt{m_R^\chi},
\qquad1\le\nu<7/4,
\tag{25}
$$

when the raw compression retains that support. The complete Schur projected row still needs its own ordered weighted estimate. A better available inverse exponent does not provide additional radial decay of the source. The child-zero boundary component, noncompact moving collar and full Schur correction remain present. No amplitude nonvanishing, rank-uniform constant or finite-mass positive point-spectrum conclusion follows from (2)–(25).

## Provenance

The own-unit entry was reread in full for batch 79. A focused helper found the already established stronger exterior coefficient while examining the rank-two amplitude problem. The route lead then reconciled the actual whole-kernel, distributional-kernel, common-domain and ordered interpolation steps with that input. The larger interpolation strip in (18) is essential. The earlier stronger exterior proof and unchanged compact Green-kernel computation were not re-audited or rerun. Only this unit and temporary resources were used; no forum, partner, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new forward exploration, pending independent review; no shared metadata or commit is changed by this route.
