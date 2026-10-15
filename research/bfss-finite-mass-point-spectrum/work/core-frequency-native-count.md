# Native count at the shrinking threshold

For each fixed rank $q\ge2$, the actual full-Gauss Dirichlet count on a ball has an exact small-threshold limit. Let $H_q$ be the canonical operator of [#70](../input/70-bfss-finite-mass-point-spectrum.md), let $H_q^D(B_R)$ be its physical form Dirichlet realization, and put $g_q=\dim\ker H_q$. Then

$$
\boxed{\quad
g_q<\infty,\qquad
\operatorname{Tr}1_{[0,L/R^2]}\!\left(H_q^D(B_R)\right)=g_q
\quad\text{for all sufficiently large }R,
\qquad 0<L<\frac{49}{8}.
\quad}
\tag{1}
$$

The onset may depend on $q$ and $L$. The proof uses the already established actual weighted exterior charge estimate, compactness on a fixed bounded region, and native Dirichlet min--max. It does not assume existence or uniqueness of a zero state, replace the child by a kernel tensor factor, or use a supersymmetric index. Both fermion parities and every rotation type remain present. If the separately accepted canonical zero-state uniqueness theorem is invoked, its value $g_q=1$ can be substituted after this argument.

This sixtieth-batch note also derives a coupled native trace inequality from the accepted complete configuration-frequency source. That inequality keeps the original spectral dimension and the source capacity on the same physical operator. A direct finite-ball phase-space bound is recorded separately. The fixed-rank theorem (1) does not yet provide a count at arbitrary $L$, and its application to the critical cluster scale retains an explicit localization-constant threshold.

## Canonical fixed-rank setting

Fix $q$ throughout this section. Let $Q$ be one actual canonical real unit supercharge, so that $Q^2=H_q$ on the global physical space and

$$
[Q,f]=-i\sigma(\nabla f),\qquad
\sigma(v)^*\sigma(v)=\frac{|v|^2}{2}I
\tag{2}
$$

for real scalar gauge-invariant $f$. These are the accepted closed-domain and symbol statements in [the canonical algebra](../input/openai/threshold-bound-state/sections/02-algebra.tex). Write $r=|X|$ in the original trace metric, and define

$$
\gamma_*:=\frac{49}{8}.
\tag{3}
$$

The input from [weighted global selection](binary-global-selection.md#result) is the following actual exterior statement: for every $0<c<\sqrt{\gamma_*}$ there is $R_{q,c}<\infty$ such that

$$
\|rQv\|\ge c\|v\|,
\qquad
\operatorname{supp}v\subset\{r>R_{q,c}\}.
\tag{4}
$$

Initially $v$ may be taken on the compact physical graph core. The estimate extends by weighted graph closure. Only (4) is used here, not an auxiliary spectral count or any assertion about the dimension of a kernel. The more explicit recursively specified onset in [the global exterior construction](binary-global-onset.md) gives $c=2$; using only that version gives all the conclusions below with $L<4$.

Let $\iota_R$ be zero extension from the physical ball space to the global physical space. The native form is the closure of the same actual charge form on compactly supported physical vectors in $B_R$. Hence

$$
q_q^D[u]=\|Q\iota_Ru\|^2,
\qquad
\iota_Ru\in D(Q).
\tag{5}
$$

This does not say that $Q$ maps the native Dirichlet operator domain into itself. At each fixed radius the form domain is the physical $H_0^1$ space: the matrix potential is bounded on that ball at fixed $q$. The finite fermion fiber and Rellich compactness give compact resolvent. Every scalar radial cutoff used below preserves Gauss invariance.

## Fixed-core observation

Choose $L<c^2<\gamma_*$ and then $\epsilon>0$ such that

$$
L+\frac{\epsilon^2}{2}<c^2.
\tag{6}
$$

Fix $r_0>R_{q,c}$. Choose a smooth radial angle $\theta$ which is zero for $r\le r_0$, is $\pi/2$ for $r\ge S$ with some finite $S>r_0$, and satisfies $|r\theta'(r)|\le\epsilon$. A sufficiently long interval in $\log r$ gives this choice. Put

$$
\chi_0=\cos\theta,\qquad \chi_1=\sin\theta,
\qquad \chi_0^2+\chi_1^2=1.
\tag{7}
$$

Thus $\chi_0$ is supported in the fixed ball $B_S$, while $\chi_1$ is supported in the region where (4) applies. The exact weighted IMS identity, obtained from (2) and cancellation of the cross terms, is

$$
\|rQ(\chi_0v)\|^2+\|rQ(\chi_1v)\|^2
=\|rQv\|^2+
\frac12\int r^2|\theta'(r)|^2|v|^2.
\tag{8}
$$

For $u$ in the native spectral space

$$
\mathcal E_R(L):=
\operatorname{Ran}1_{[0,L/R^2]}\!\left(H_q^D(B_R)\right),
\tag{9}
$$

zero extension and (5) give

$$
\|rQ\iota_Ru\|^2\le R^2q_q^D[u]\le L\|u\|^2.
\tag{10}
$$

Apply (4) to $\chi_1\iota_Ru$, discard the nonnegative first term of (8), and use (6). The result is the uniform observation

$$
\boxed{\quad
\|\chi_0\iota_Ru\|^2\ge b\|u\|^2,
\qquad b:=1-\frac{L+\epsilon^2/2}{c^2}>0,
\qquad u\in\mathcal E_R(L).
\quad}
\tag{11}
$$

The whole spectral subspace is observed, including every linear combination. Its dimension is not inferred from a collection of related charge images.

There is an explicit finite-dimensional native target for this observation. Set $D_\chi=\|\nabla\chi_0\|_\infty/\sqrt2$, take $R\ge r_0$, and regard $\chi_0\iota_Ru$ as a native form vector in $B_{S+1}$. Then

$$
q_q^D[\chi_0\iota_Ru]
\le M^2\|u\|^2,
\qquad M:=\frac{\sqrt L}{r_0}+D_\chi.
\tag{12}
$$

For $P_T=1_{[0,T]}(H_q^D(B_{S+1}))$ and $T=2M^2/b$, the spectral theorem gives

$$
\|P_T\chi_0\iota_Ru\|^2
\ge\left(b-\frac{M^2}{T}\right)\|u\|^2
=\frac b2\|u\|^2.
\tag{13}
$$

Consequently

$$
\boxed{\quad
\sup_{R\ge r_0}\dim\mathcal E_R(L)
\le\operatorname{Tr}1_{[0,T]}\!\left(H_q^D(B_{S+1})\right)<\infty,
\qquad L<\gamma_*.
\quad}
\tag{14}
$$

All operators in the injection (13) are actual native operators. The radii, $T$, and the finite count on the right can depend on the fixed rank. A bounded interval of smaller positive radii can be included by domain monotonicity and a larger fixed energy cutoff.

## Exact threshold count

First, $\ker H_q$ is finite dimensional using the same mechanism. For $v\in\ker H_q$, one has $Qv=0$. Formula (8) and (4) remain valid for $\chi_1v$: insert a radial cutoff $\zeta_A$ which is one on $B_A$ and zero outside $B_{2A}$, with $|r\nabla\zeta_A|\le C$, and then let $A\to\infty$. The extra weighted charge term tends to zero because it is bounded by the $L^2$ norm of $v$ in $A<r<2A$. Thus

$$
\|\chi_0v\|^2\ge
\left(1-\frac{\epsilon^2}{2c^2}\right)\|v\|^2.
\tag{15}
$$

The local charge energy is at most $D_\chi^2\|v\|^2$. The same finite-ball spectral compression as (13), now with this energy and the positive constant in (15), embeds the full global kernel into a finite-dimensional native range. This proves $g_q<\infty$ without assuming a ground-state theorem.

Suppose next that the upper bound in (1) fails. There are $R_j\to\infty$ and $g_q+1$ orthonormal vectors $u_{a,j}\in\mathcal E_{R_j}(L)$. Extend them by zero. After a subsequence, they converge weakly in the global Hilbert space and strongly in $L^2$ on every fixed compact set to vectors $u_a$. The local strong convergence follows from ordinary local ellipticity: the potential is bounded on each fixed compact set, and the localized charge form is uniformly bounded by the scalar product rule. In particular the localized $H^1$ norms are bounded.

Their actual charge norms satisfy

$$
\|Q\iota_{R_j}u_{a,j}\|^2\le L/R_j^2\longrightarrow0.
\tag{16}
$$

Testing against the global physical charge core shows $Qu_a=0$ distributionally. The accepted maximal-domain characterization of the global charge then gives $u_a\in\ker H_q$. For every fixed coefficient vector $z\in\mathbb C^{g_q+1}$, apply (11) before taking the local strong limit. Orthonormality at finite $j$ gives

$$
\left\|\chi_0\sum_a z_au_a\right\|^2
\ge b\sum_a|z_a|^2.
\tag{17}
$$

Thus these $g_q+1$ kernel vectors are linearly independent, a contradiction. This proves the eventual upper bound $\dim\mathcal E_R(L)\le g_q$.

For the matching lower bound, let $\zeta_R(X)=\zeta(X/R)$, where $\zeta=1$ on $B_{1/2}$ and is compactly supported in $B_1$. For $v\in\ker H_q$,

$$
q_q^D[\zeta_Rv]
=\|[Q,\zeta_R]v\|^2
\le\frac{C}{R^2}\|1_{\{r>R/2\}}v\|^2.
\tag{18}
$$

The kernel is finite dimensional, so its unit sphere has uniformly vanishing tails. The cutoff map is eventually injective on the kernel, and every vector in its $g_q$-dimensional image has Rayleigh quotient $o(R^{-2})$. Native min--max proves $\dim\mathcal E_R(L)\ge g_q$ for every fixed $L>0$ and all sufficiently large $R$. This completes (1).

There is also actual spectral-subspace convergence. Let $G_q$ be the global kernel projection and let

$$
\widetilde\Pi_R(L)
=\iota_R1_{[0,L/R^2]}(H_q^D(B_R))\iota_R^*.
\tag{19}
$$

Equation (18) and the spectral theorem give
$\|(I-\widetilde\Pi_R(L))\zeta_RG_q\|^2=o(1)$.
Since $\zeta_RG_q\to G_q$ in operator norm and both projections eventually have rank $g_q$, it follows that

$$
\boxed{\qquad
\|\widetilde\Pi_R(L)-G_q\|\longrightarrow0,
\qquad 0<L<\gamma_*.
\qquad}
\tag{20}
$$

When $g_q=0$, the native range is eventually zero. When $g_q>0$, its $g_q$ eigenvalues are all $o(R^{-2})$. In particular

$$
\liminf_{R\to\infty}R^2\lambda_{q,g_q+1}^D(R)
\ge\frac{49}{8}.
\tag{21}
$$

No assertion at equality or above this threshold is supplied by this argument. Above the weighted exterior threshold, the fixed-core observation (11) ceases to have a positive lower bound.

## Critical child scale

The exact parent-to-child dilation is useful because (1) concerns the original canonical child. Write

$$
d_N=N^2-1,\quad h_N=d_N^{-1},\quad
s_N^2=d_N/N,\quad
a_N=\sqrt{d_N}\,N^{-1/6},\quad
c_N=(d_NN^{1/3})^{-1},\quad
m_N=c_N/N.
\tag{22}
$$

For a traceless $q$-block variable $A^\circ$, the inherited actual operator has kinetic coefficient $h_N^2$, quartic coefficient $s_N^2$, and Yukawa coefficient $h_Ns_N$ in the canonical $-\Delta/2$ normalization. The change $X=a_NA^\circ$ identifies it exactly with $c_NH_q$. Thus the native window $\Lambda m_N$ becomes the actual canonical child window $\Lambda/N$.

If a cluster row has $|A^\circ|\le C_{\rm rad}r_N$ and
$r_N=\delta h_N^{1/6}$, its child ball radius can be taken as

$$
R_N=C_{\rm rad}\delta\sqrt N(1-N^{-2})^{1/3}.
\tag{23}
$$

Suppose the actual transferred child energy budget, including the relevant scalar localization loss, is at most

$$
E_N\le\frac{\Lambda+C_{\rm IMS}\delta^{-2}+o(1)}{N}.
\tag{24}
$$

Then

$$
E_NR_N^2
\le C_{\rm rad}^2
\bigl(\Lambda\delta^2+C_{\rm IMS}+o(1)\bigr).
\tag{25}
$$

For any fixed $q\le K$, the theorem applies whenever the right side has a strict limiting upper bound below $49/8$. For finitely many such child ranks the onset can be made common by taking a maximum. If the energy-radius product has this strict margin, the child count is eventually at most $g_q$; if it also has a positive lower bound, the count is eventually exactly $g_q$. The larger-ball comparison also supplies the upper bound for a child domain contained in that ball.

A concrete sufficient constant condition is

$$
\boxed{\qquad
C_{\rm rad}^2C_{\rm IMS}<\frac{49}{8},
\qquad
\delta>0\text{ fixed and small enough to retain the strict margin}.
\qquad}
\tag{26}
$$

The existing critical cluster estimates give finite geometry-dependent constants, but do not establish (26). Shrinking $\delta$ reduces the $\Lambda\delta^2$ term and leaves $C_{\rm rad}^2C_{\rm IMS}$ unchanged. Thus this is a proved native counting theorem with a specific unresolved constant interface, not an unconditional closure of the cluster count. If a transfer has energy-radius product tending to zero, the eventual upper bound by $g_q$ still follows, but a matching lower count requires information on the actual window relative to the native $o(R^{-2})$ eigenvalues.

## Coupled native source trace

Return to the normalized native operator $L_D$ of [the complete source return](core-frequency-source-return.md), on a fixed bounded physical domain with a compact interior annular cutoff $\chi$. Write $d=N^2-1$, $h=d^{-1}$, $s^2=d/N$, $m_N=hN^{-4/3}$, and

$$
\Pi_0=1_{[0,\Lambda m_N]}(L_D),\qquad
n_0=\operatorname{rank}\Pi_0.
\tag{27}
$$

Use the full frequency range $G=1$ of that construction. Its actual self-adjoint multipliers, source intervals, and scalar observation are

$$
\begin{aligned}
A_{\alpha j}&=\tfrac14\Theta_j\chi\rho(V)U_\alpha,
&F&=\chi^2\rho(V)^2,\\
P_j&=1_{[\kappa h,Bh\sqrt{sa_j}]}(L_D),
&\Omega&=\sum_{\alpha,j}A_{\alpha j}P_jA_{\alpha j}.
\end{aligned}
\tag{28}
$$

Here $\alpha=1,\ldots,16$, $\sum_j\Theta_j^2=1$, $U_\alpha^2=I$ wherever $\rho$ is nonzero, $0<\kappa<1$, and $B\ge1$. The accepted estimates, with all charge and frequency labels retained, are

$$
\sum_{\alpha,j}A_{\alpha j}^2=F,\qquad
0\le\Omega\le F\le I,\qquad
0\le\Pi_0(F-\Omega)\Pi_0\le\eta_N\Pi_0,
\qquad
\eta_N=C(\kappa+B^{-1}+h^{1/2}).
\tag{29}
$$

These facts are used without reopening their source or domain proofs. At fixed $N$, all the native spectral intervals in this section have finite rank. Let

$$
T_0:=\operatorname{Tr}(\Pi_0F),\qquad
\mathcal S_N:=\sum_j\operatorname{Tr}(P_j\Theta_j^2F).
\tag{30}
$$

The trace is on the original physical space, rather than on a separate copy for each input vector. Cyclicity and $0\le\Pi_0\le I$ give

$$
\begin{aligned}
T_0-\eta_Nn_0
&\le\operatorname{Tr}(\Pi_0\Omega)\\
&=\sum_{\alpha,j}\operatorname{Tr}
\bigl(P_jA_{\alpha j}\Pi_0A_{\alpha j}P_j\bigr)\\
&\le\sum_{\alpha,j}\operatorname{Tr}(P_jA_{\alpha j}^2P_j)
=\mathcal S_N.
\end{aligned}
\tag{31}
$$

The last equality uses the charge average exactly:
$\sum_\alpha A_{\alpha j}^2=\Theta_j^2F$.
In particular there is no factor of sixteen in the source capacity. It is not assumed that different charges or different inputs produce independent images.

Take $E_+=CBh\sqrt s$, with the fixed constant large enough to contain every interval in (28), and put

$$
P_+=1_{[\kappa h,E_+]}(L_D),\qquad
\Gamma=1_{[0,E_+]}(L_D).
\tag{32}
$$

Since $P_j\le P_+$ and $\Theta_j^2F\ge0$, positivity of the trace gives

$$
\boxed{\qquad
T_0\le\mathcal S_N+\eta_Nn_0
\le\operatorname{Tr}(P_+F)+\eta_Nn_0.
\qquad}
\tag{33}
$$

If $\Lambda m_N<\kappa h$, the two actual windows $\Pi_0$ and $P_+$ are orthogonal and both lie below $\Gamma$. Therefore

$$
\boxed{\qquad
2T_0\le\operatorname{Tr}(\Gamma F)+\eta_Nn_0.
\qquad}
\tag{34}
$$

The trace deficit

$$
\mathcal B_N:=\operatorname{Tr}(\Pi_0(I-F))=n_0-T_0
\tag{35}
$$

is the actual mass missed by the compact annular and potential observation. Equivalently, the strongest direct full-count form of (34) is

$$
\boxed{\qquad
(2-\eta_N)n_0
\le\operatorname{Tr}(\Gamma F)+2\mathcal B_N.
\qquad}
\tag{36}
$$

This gives a native two-window count balance with a known coefficient and an explicit unresolved observation trace. If a further argument proves $\Pi_0F\Pi_0\ge b\Pi_0$ with $b>\eta_N$, then (33) yields $n_0\le\mathcal S_N/(b-\eta_N)$. Without such an argument, $\mathcal B_N$ cannot be dropped. The Dirichlet boundary alone does not make a fixed interior cutoff observe every low vector uniformly.

For fixed sufficiently small $\kappa$ and sufficiently large $B$, one has $\eta_N<1$ for large $N$ and $E_+=O(h^{7/8})$. The accepted choice $\kappa=h^{1/3}$, $B=h^{-1/3}$ gives $\eta_N=O(h^{1/3})$ and $E_+=O(h^{13/24})$. Both are actual separated-window statements. Reapplying (33) to the larger window would require source estimates at that larger energy; these have not been supplied here. Thus (36) is not silently iterated into a closed scalar recurrence.

Finally, the accepted exponentially small potential loss gives
$\operatorname{Tr}(\Pi_0\chi^2)=T_0+O(e_Nn_0)$.
Hence the same inequalities also control the actual annular trace, with this explicit error. Every spectral projector in (27)--(36) belongs to the same native realization $L_D$.

## Finite-ball phase-space ceiling

For a concrete rank-dependent ceiling on these native traces, use the normalized differential expression of the core source notes:

$$
L_D=-h^2\Delta+2xf(\omega)+2x^4V(\omega),\qquad
\|f\|\le4\sqrt2,\qquad V\ge0.
\tag{37}
$$

The kinetic coefficient in this normalized core operator is $h^2$. The fixed-rank canonical theorem (1) uses $H_q=-\Delta/2+\cdots$; its numerical threshold is tied to that canonical normalization.

Let $D\subset B_R\subset\mathbb R^n$ be gauge invariant, put

$$
n=9d,\qquad M=2^{8d},\qquad
\kappa_0=8\sqrt2,\qquad
A=E+\kappa_0R,\qquad
K_D(E)=\operatorname{rank}1_{[0,E]}(L_D).
\tag{38}
$$

The actual form satisfies
$q_D[u]\ge h^2\|\nabla u\|^2-\kappa_0R\|u\|^2$.
For an orthonormal basis $u_1,\ldots,u_K$ of its low spectral range, extend by zero and put $\varrho(\xi)=\sum_a\|\widehat u_a(\xi)\|^2$. With the unitary Fourier convention, pointwise Bessel inequality in the finite fermion fiber gives

$$
0\le\varrho\le\frac{M|D|}{(2\pi)^n},\qquad
\int\varrho=K,\qquad
h^2\int|\xi|^2\varrho\le AK.
\tag{39}
$$

For a density of mass $K$ with a fixed ceiling, filling a ball around the origin minimizes its second moment. With $\omega_n=\pi^{n/2}/\Gamma(n/2+1)$ this gives

$$
\boxed{\qquad
K_D(E)\le
\frac{M|D|\omega_n}{(2\pi h)^n}
\left(\frac{n+2}{n}A\right)^{n/2}.
\qquad}
\tag{40}
$$

Indeed the minimum second moment is
$\frac{n}{n+2}K[K(2\pi)^n/(M|D|\omega_n)]^{2/n}$,
which can be inserted directly in (39). Using $|D|\le\omega_nR^n$, $h=1/d$, and the Stirling lower bound for $\Gamma(n/2+1)$ gives the explicit ceiling

$$
\boxed{\qquad
K_D(E)\le\frac{2^{8d}}{9\pi d}
\left[
\frac{e^2(1+2/(9d))R^2(E+\kappa_0R)}{81}
\right]^{9d/2}.
\qquad}
\tag{41}
$$

In particular, for fixed $R$ and $E=\Lambda m_N$, the logarithmic exponent is at most

$$
d\left[8\log2+\frac92\log\frac{e^2\kappa_0R^3}{81}\right]
+O_{R,\Lambda}(\log d).
\tag{42}
$$

This is an explicit $\exp(C_RN^2)$ upper bound with no $N^2\log N$ loss. The high-dimensional volume factors in (40) cancel that possible loss because $nh=9$. The estimate remains sensitive to the entire fermion dimension and does not become a uniform count as $N\to\infty$.

## Radial comparison

There is a sharper finite sum when $D\subset\{r_-<|y|<R\}$. Write $\ell=R-r_-$ and

$$
c_l=\left(l+\frac{n-2}{2}\right)^2-\frac14,\qquad
a_n(l)=\binom{n+l-1}{l}-\binom{n+l-3}{l-2},
\tag{43}
$$

where a binomial coefficient with negative lower index is zero. The scalar comparison $-h^2\Delta-\kappa_0R$ on the full annulus has radial form
$h^2\int(|v'|^2+c_l|v|^2/r^2)\,dr$ in angular degree $l$.
Its Dirichlet endpoint conditions and $r\le R$ give

$$
\boxed{\qquad
K_D(E)\le
M\sum_{l\ge0}a_n(l)
\left\lfloor\frac{\ell}{\pi h}
\sqrt{\left(A-\frac{h^2c_l}{R^2}\right)_+}\right\rfloor.
\qquad}
\tag{44}
$$

For $r_-=0$ the origin condition follows by closure of the smooth radial core; the positive centrifugal form only reduces the interval form domain. Formula (44) therefore includes the ball. All its comparison spaces are used only for upper min--max bounds on the original native count.

The largest possibly contributing degree satisfies

$$
l\le L_*:=\left\lfloor
\sqrt{\frac{R^2A}{h^2}+\frac14-\frac{\pi^2R^2}{\ell^2}}
-\frac{n-2}{2}\right\rfloor.
\tag{45}
$$

A negative radicand or a negative $L_*$ gives an empty sum. For $L_*\ge0$ a closed bound follows by replacing each radial multiplicity by $J_*:=\lfloor\ell\sqrt A/(\pi h)\rfloor$ and using
$\sum_{l=0}^{L_*}a_n(l)=\binom{n+L_*-1}{L_*}+\binom{n+L_*-2}{L_*-1}$.
For fixed radii and $E=\Lambda m_N$, set

$$
\tau_R=\sqrt{\kappa_0R^3}-\frac92,\qquad
\mathcal H_9(t)=(9+t)\log(9+t)-9\log9-t\log t.
\tag{46}
$$

If $\tau_R>0$, then $L_*=d\tau_R+O(1)$ and

$$
\log K_D(\Lambda m_N)
\le d[8\log2+\mathcal H_9(\tau_R)]+O_{R,r_-,\Lambda}(\log d).
\tag{47}
$$

The radial multiplicity is only polynomial in $d$. Either (41) or (44) can be used, taking their minimum. At the other side of the centrifugal threshold, the comparison gives the actual gap

$$
L_D\ge
\frac{h^2(n-1)(n-3)}{4R^2}
+\frac{\pi^2h^2}{\ell^2}-\kappa_0R.
\tag{48}
$$

Thus $R^3<81/(32\sqrt2)$ makes the native mass window empty for all sufficiently large $N$. This is a statement about that bounded domain; it does not exclude a global positive eigenvalue.

The Gauss condition can also be retained exactly in (44). Replace $Ma_n(l)$ by

$$
g_{N,l}:=\dim\bigl(\mathscr H_l(\mathbb R^{9d})\otimes F_N\bigr)^{SU(N)}.
\tag{49}
$$

The scalar comparison commutes with the gauge action, so (49) is its actual physical multiplicity. The displayed explicit estimates use only $g_{N,l}\le Ma_n(l)$; no unproved gain from gauge reduction is included.

## Scope of the count

The native trace in [the accepted global-to-native local comparison](core-frequency-local-return.md#local-trace-and-state-count) can now use (41) or (44) as a concrete finite-rank ceiling. More precisely, for its original global low vectors with annular observation at least $b$, its local comparison has leakage $\varepsilon_N=O(h^{1/6})$ into a fixed enlargement of the native mass window. Any $k$ orthonormal such original vectors obey

$$
(b-\varepsilon_N^2)k
\le\operatorname{Tr}(\Pi_D'\chi_D^2)
\le K_D(\Lambda' m_N).
\tag{50}
$$

This counts the original vectors through one actual native target. It does not count the many related source rows as independent states. The stronger whole-subspace observation from that local comparison gives its corresponding direct dimension bound by the same $K_D$.

For the separate fixed-child problem, the bare scalar comparison (40) would grow like $R^{3\cdot9(q^2-1)/2}$ when $ER^2$ stays bounded. It loses the actual supersymmetric threshold cancellation through its linear Yukawa lower bound. The proof of (1) avoids that loss by using the actual exterior charge estimate and compact-core observation. Its remaining limitation is precise: $L<49/8$, with no quantitative large-$q$ control on its onset. The cluster constant condition (26), or a stronger actual threshold count above $49/8$, remains necessary to close that particular cluster interface. None of these count statements determines the positive point-spectrum accumulation required by #70.

## Subsequent development

The sixty-first batch extends the actual native count to every fixed finite scaled threshold, identifies the eventual count away from comparison levels and proves convergence of each fixed scaled Dirichlet eigenvalue. It also enlarges the kernel-only projection window. The fixed-rank scope remains essential. See the [new derivation](core-frequency-threshold-extension.md).
