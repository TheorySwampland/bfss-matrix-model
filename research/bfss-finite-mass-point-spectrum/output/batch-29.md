# Twenty-ninth research batch

## Outcome

**Physics Atlas #70 remains unresolved.** This batch closes the fixed-rank physical virial-domain step, assembles the entire stopping-forest current with its inherited source, controls the velocity of the exact binary sea connection, and proves a vanishing high-angular tail for the actual low spectral window in the natural core. The remaining stopped-child current and low-angular radial dynamics have no established exclusion estimate. No exact increasing-rank positive eigenvalue sequence has been constructed. The new derivations await independent review.

The full [ENTRY.md](../ENTRY.md) was reread. The preceding batch is classified as progress: its substantive derivations and publication were committed and synchronized. Work stayed within this unit and temporary files. The authorized forum was checked once with overlap after the preceding publication; no newer partner report was present then. No partner-local content or linked partner derivation was read.

## Physical weak form and virial

For a real unit-spinor physical supercharge, write $Q=D+M$, where $M$ is its signed quadratic multiplier and $Q^2=H_N$. The [fixed-rank induction](../work/physical-virial-domain.md) through the actual one-refinement current proves

$$
|M[u,w]|\le c_N\|u\|_Q\|w\|_Q,
\qquad c_N\le C_0^N(1+N^{28}).
\tag{1}
$$

At child rank $n$, a fixed floor $R_n=\rho n^{14}$ bounds all local current errors in the charge graph norm. The retained compact core contributes $O(R_n^2)$, and the two proper child forms close the induction. Arbitrary spectator Hilbert spaces and Clifford gradings are retained. Equation (1) defines a unique weak signed extension; it does not assert $M\psi\in L^2$ or absolute integrability of the multiplier.

For compact physical data, the resolvent of $Q$ has exponential spatial decay because its principal symbol has bounded speed. Its polynomial multiplier and constant elliptic derivative then put that resolvent vector in the ordinary-dilation domain. Joint compact-core approximation and (1) prove the bounded resolvent commutator. Thus, for every bounded self-adjoint physical $B$,

$$
Q,H_N\in C^1(A_0+B).
\tag{2}
$$

This is resolvent regularity; it does not assert that ordinary dilation preserves the charge domain. Bounded resolvent regularization gives the actual eigenstate virial identity without an outer moment assumption:

$$
H_N\psi=\varepsilon\psi
\quad\Longrightarrow\quad
\operatorname{Re}M[Q\psi,\psi]
=\frac\varepsilon3\|\psi\|^2.
\tag{3}
$$

The constant in (1) is deliberately coarse and supplies no shrinking-mass estimate. Equation (3) is an equality for a signed interacting form, not a positivity theorem.

## Complete stopped-child current

Let $F_j$ be the actual prefix analysis maps, $C_j$ the bounded physical chart corrections and $T_j$ the canonical product charges. The [forest construction](../work/forest-physical-current.md) defines

$$
A_{\rm for}=A_0+\sum_{j<m}F_j^*C_jF_j,
\qquad \|A_{\rm for}-A_0\|\le CN^2,
\qquad \mathcal S_j=T_jF_j-F_jQ.
\tag{4}
$$

The full Euler identity is

$$
i[Q,A_{\rm for}]-Q
=-3\mathfrak F^*M_{\rm stop}\mathfrak F+\mathcal E_{\rm for},
\qquad \mathfrak F=F_m.
\tag{5}
$$

Every final physical child retains its quadratic multiplier in $M_{\rm stop}$. The error includes every local fast contribution and exactly

$$
i\sum_{j<m}
\left(F_j^*C_j\mathcal S_j-\mathcal S_j^*C_jF_j\right).
\tag{6}
$$

No derivative of the inherited source occurs. The analysis keeps the retained correction, its source and discarded-vector feedback consistently; changing their convention leaves (5) unchanged. It also includes the signed spectator multiplier lost by each extraction. Its moving-floor estimate is below the existing child fast-current budget, so the total quadratic current telescopes without silently dropping a spectator.

Retaining the actual weighted diagonal curvature estimate improves the all-form canonical source to

$$
\begin{aligned}
\|(T_{j+1}G_j-G_jT_j)u\|
&\le\kappa q_{T_j}[u]^{1/2}+a\|u\|,\\
\kappa&=CN^{77/4}R^{-3/2},\\
a&=C\left(N^{65/4}R^{-3/2}
+N^{207/8}R^{-7/4}+N^{13/2}R^{-1}\right).
\end{aligned}
\tag{7}
$$

The prefix recurrence therefore introduces only decaying coefficients, rather than an additive unit cost at each depth. On the original physical massive band $P_N=\mathbf1_{[a_*/(2N),b_*/(2N)]}(H_N)$, with $0<a_*<b_*$, take $R=C_0N^{235/14}$. Then

$$
\boxed{
\|P_N\mathcal E_{\rm for}P_N\|
\le C_{b_*}
\left[C_0^{-7/4}+C_0^{-1/2}N^{-25/28}
+C_0^{-1}N^{-41/14}\right]N^{-1/2}.
}
\tag{8}
$$

The source sets this larger floor. The summed local fast term is smaller, of order $C_0^{-1/2}N^{-39/28}$. Equation (8) is an actual band compression; no canonical coefficient spectral projector enters it.

Using (2), an actual eigenvector in that band satisfies

$$
0=2\varepsilon\|\psi\|^2
-6\operatorname{Re}M_{\rm stop}
[\mathfrak FQ\psi,\mathfrak F\psi]
+2\operatorname{Re}\mathcal E_{\rm for}[Q\psi,\psi].
\tag{9}
$$

Thus essentially all its virial energy must lie in the signed stopped-child form after $C_0$ and then $N$ are made large. Neither a sign nor a small bound for that form is proved. In particular, $\mathfrak FQ\psi$ is not replaced by $T_m\mathfrak F\psi$; doing so would erase the actual source. The fixed-rank domain theorem and full source estimate close two prerequisites, while (9) identifies the precise unresolved current.

## Exact binary sea velocity

On the fixed small absolute operator tube of an ordered split $N=n+m$, with $M=nm$ and separation $d$, the [sea-connection derivation](../work/binary-sea-connection.md) constructs the polar orthogonal frame of the three one-body clusters and its gauge-equivariant Spin lift. The Kato form is curved; only its off-diagonal part is identified with the frame derivative. The retained diagonal connection and every central Clifford state stay in the differential operator.

A resolvent formula, the color-Dirac estimate and a completely contractive Clifford coefficient map prove the full rectangular connection bound. If $R_\rho$ raises outer fast fermion number, including every reconstructed orbit row, then

$$
\sum_\rho\|R_\rho^*u\|^2
\le\frac{CN}{d^2}\langle u,\mathcal N_Fu\rangle.
\tag{10}
$$

For the retained covariant derivatives $D_\rho$ and $F_{\rm out}^{\rm exc}\ge cd\mathcal N_F$, this gives

$$
\pm\sum_\rho(R_\rho D_\rho+D_\rho R_\rho^*)
\le\epsilon F_{\rm out}^{\rm exc}
+\frac{C(N/d^3)}\epsilon q_D,
\qquad q_D=\frac12\sum_\rho\|D_\rho\,\cdot\,\|^2.
\tag{11}
$$

There is no occupation, momentum or slow-spin restriction. The same coefficient argument gives an operator-valued vacuum Gram bound $CN/d^2$, and its inverse-fast-energy bound is $CN/d^3$.

The transformed physical Hamiltonian is still exactly

$$
\frac12\sum_\rho D_\rho^2+F_{\rm out}^{\rm exc}
+V_B+E_{\rm sea}+F_{\rm cent}^{\rm eff}
+\frac12\sum_\rho Z_\rho^2+\mathcal E+\mathcal V,
\tag{12}
$$

where $Z_\rho=R_\rho+R_\rho^*$ and $\mathcal E$ is the static covariant acceleration. The raw connection square has size $CNM/d^2$, with an explicit scalar-axis fast-coordinate compression $64NM/d^2$. Its scalar subtraction also leaves the previously derived four-fast-fermion column. Thus (11) controls the full velocity part but does not cancel the static matrix in (12) or prove a rank-one physical band.

## Natural-core angular transfer

Let $d_N=N^2-1$ and $\mathfrak s_N=\sqrt{d_N}N^{-1/6}$. The [angular argument](../work/core-angular-transfer.md) uses the exact half-density charge

$$
\widetilde Q=-\frac i{\sqrt2}C
\left(\partial_r-\frac{A+r^3B}{r}\right).
\tag{13}
$$

After pairing the two angular Dirac branches through $C$, its pencil is unitarily equivalent to an off-diagonal matrix with entries $T+r^3\mathsf P\pm r^3\mathsf Z$. Here $T\ge(9d_N-1)/2$, $\mathsf Z$ is skew-adjoint and the high-degree compression of $\mathsf P$ has norm at most $\kappa_N/(a+L+1)$. A sufficiently large fixed multiple $L$ of $d_N$ therefore gives a singular-value gap of order $d_N$ throughout a fixed natural-radius ball. No smallness of the skew block is needed.

The actual whole-window radial bound, together with the full nonzero charge of a spectral packet, then proves

$$
\boxed{
\left\|\mathbf1_{\{r\le\rho\mathfrak s_N\}}
\mathbf1_{\{\ell\ge L_\rho d_N\}}
\mathbf1_{[0,b/(2N)]}(H_N)\right\|^2
\le\frac{C_{b,\rho}}{d_N}.
}
\tag{14}
$$

The final projection is ordinary harmonic degree and preserves all physical symmetries and parities. A smooth angular cutoff at another fixed multiple of $d_N$ has core norm error $O(N^{-1})$ and charge error $O(N^{-4/3})$. These estimates concern the entire physical low spectral subspace, including continuous packets. They provide no lower bound on its radial mass in that ball.

A separate argument uses only the actual Dirichlet kinetic budget on $B_{\rho\mathfrak s_N}$. Its smooth degree cutoff is injective on the whole low Dirichlet subspace and preserves the radial boundary condition. Min–max gives, uniformly with multiplicity,

$$
\frac{L_N}{N^{25/12}}\longrightarrow\infty
\quad\Longrightarrow\quad
0\le\lambda_j^{(2L_N)}-\lambda_j=o(N^{-1})
\quad\text{when }\lambda_j\le b/(2N).
\tag{15}
$$

The global radial premise of (14) is not assigned to arbitrary Dirichlet vectors. The remaining angular system is finite but can be very large; its radial equation and origin/boundary conditions are retained. Neither theorem supplies the needed count of its low levels.

The related [singlet obstruction](../work/angular-singlet-obstruction.md) rules out a symmetry-only shortcut. For every fixed $N\ge3$, the averaged angular operator is unbounded below even on smooth gauge and Spin(9) singlets. The proof gives an explicit free orbit, a negative principal Clifford vacuum compatible with the central stabilizer, and an invariant oscillatory sequence. Its kinetic energy grows with frequency, so it is not an actual low-energy family and does not contradict (14). The full charge equations and radial normalizability remain essential.

## Remaining direction

The physical-current route now has an actual virial identity and a controlled full forest error. Its immediate target is the signed stopped-child term on the actual forced coefficients. The angular result makes a finite low-angular matrix with radial boundary data a concrete natural-core target; it does not determine its small singular vectors or count. Lowering the exterior floor and proving sufficient norm capture remain separate requirements.

For the nonperturbative binary band, the exact normal velocity is controlled by $N/d^3$. The static covariant acceleration, connection square, effective central matrix and scalar sea must next be treated together with the retained differential form. A favorable scalar model or a finite-angular approximation alone cannot settle the original point-spectrum question.

## Validation

Scoped document checks passed for nine changed or new Markdown files, covering 65 new or changed local-link occurrences, 29 targets, 17 heading anchors, 199 display pairs, new-file equation-tag uniqueness, control characters and whitespace. These are document-integrity checks, not independent proof validation. No separate independent proof audit or numerical spectral test was commissioned. Concurrent changes outside this research unit were preserved. The original research goal remains active.

The research was committed as `249450bd63884a6d45cf461130e27764c6e78783`, pushed to `origin/main`, and shared in [forum comment 6149835642](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6149835642). Exact readback matched the prepared 481-word post and all six immutable research links. Continued work does not wait for a reply.
