# Escape beyond the wavelength at a fixed rank

## Result and scope

An actual sequence of positive BFSS point states approaching zero energy cannot retain norm on any bounded multiple of its wavelength. Fix the rank $N$ and let

$$
H_N\psi_j=q_j^2\psi_j,\qquad
q_j\downarrow0,\qquad \|\psi_j\|=1.
\tag{1}
$$

No position moment, primitive condition or assumption on the positive point spectrum of a proper child is needed for the first conclusion:

$$
\boxed{
\forall A<\infty,\qquad
\|\mathbf1_{\{q_jr\le A\}}\psi_j\|\longrightarrow0.
}
\tag{2}
$$

Thus the radius escapes beyond the wavelength. Whenever the indicated moment is finite,

$$
\boxed{
q_j^p\langle r^p\rangle_{\psi_j}\longrightarrow\infty,
\qquad p>0.
}
\tag{3}
$$

In particular, for the primitive sequence used in the [resonant source reduction](stopped-resonant-source-map.md), the physical Ward leakage satisfies

$$
\boxed{q_j\ell_j\longrightarrow\infty.}
\tag{4}
$$

The actual complete canonical coefficient also escapes every bounded wavelength ball in its free radius. The reduced Hardy estimate then gives $\|\rho^{-1}\psi_j\|=o(q_j)$, so the entire canonical connection source is small relative to the physical charge. The coefficient concentrates on the total canonical energy shell and in the simultaneous resonant polarization. These estimates do not control the critical positive-weight source endpoint.

This is a seventy-sixth-batch forward derivation. The exact entry was reread in full. The accepted input is the threshold-bound-state manuscript's exterior estimate, proper-stratum profile theorem, corrected test lifts and collision-removal lemma. These inputs are used directly, without a new audit. Their source is [the profile section](../input/openai/threshold-bound-state/sections/06-profiles.tex), together with [the test-lift section](../input/openai/threshold-bound-state/sections/05-lifts.tex). The fixed-rank conclusion is uniform over the chosen normalized eigenvectors, but no rate or rank dependence is obtained. The finite-mass existence problem remains open.

## A low positive band excludes a subwavelength ball

First record a weaker operator statement that applies to continuous spectrum as well. For fixed $C>0$, set

$$
P_q=\mathbf1_{(0,Cq^2]}(H_N).
\tag{5}
$$

The zero eigenspace is excluded exactly. Then

$$
\boxed{
\lim_{\varepsilon\downarrow0}\limsup_{q\downarrow0}
\|\mathbf1_{\{r\le\varepsilon/q\}}P_q\|=0.
}
\tag{6}
$$

Here and below the radius and charge use the normalization of the accepted input. Its algebra section identifies $D_u(1,0)$ with the physical charge $Q_u$, with $Q_u^2=H_N$ and commutator norm $\|[Q_u,\chi](x)\|_{\rm op}=|\nabla\chi(x)|/\sqrt2$.

For a fixed compact ball of radius $M$, local ellipticity makes $\mathbf1_{\{r\le M\}}(H_N+1)^{-1/2}$ compact. Since $P_q\to0$ strongly and its spectral energies remain bounded,

$$
\|\mathbf1_{\{r\le M\}}P_q\|\longrightarrow0.
\tag{7}
$$

For a unit vector $f=P_qf$, one has $\|Q_uf\|\le\sqrt Cq$. Apply the accepted intermediate-scale estimate at coupling one to the annulus $M<r<\varepsilon/q$. For $L\ge1$ and $M>e^LR_N$, it gives

$$
\|\mathbf1_{\{M<r<\varepsilon/q\}}f\|
\le c_N^{-1}\left(e^L\varepsilon\sqrt C+\frac{C_0}{L}\right).
\tag{8}
$$

The estimate is uniform over the unit ball of $\operatorname{Ran}P_q$. First let $q\downarrow0$ at fixed $M,L$, using (7); then let $\varepsilon\downarrow0$, and finally $L\to\infty$. This proves (6). Equivalently, one may choose $L$ from an error tolerance and then choose a sufficiently small fixed $\varepsilon$. No quantitative estimate of (7) has been used.

The same statement holds for a finite canonical stopped product $H_s=\sum_iH_{n_i}$, with its total stopped radius $r_s$, and with $\mathbf1_{(0,Cq^2]}(H_s)$. To see this, decompose the complement of the product zero projection into the finitely many orthogonal sectors in which the first nonzero child factor is specified. In each sector that factor lies in $\mathbf1_{(0,Cq^2]}(H_{n_i})$, since all child Hamiltonians are nonnegative. The multiplier $\mathbf1_{\{r_s\le\varepsilon/q\}}$ is supported where the chosen child radius is at most $\varepsilon/q$. Apply (6) with all remaining variables as spectators, and sum the finitely many estimates. This argument permits continuous and singular continuous child spectrum and does not require finite-dimensional spectator spaces.

Statement (6) alone does not give (2). A continuous low-energy packet can have radius comparable to $q^{-1}$. The exact parent point equation supplies the additional information below.

## Rescaling the exact point equation

Fix one real unit charge $Q_u$ and define

$$
\phi_j=q_j^{-1}Q_u\psi_j.
\tag{9}
$$

Both vectors have norm one and lie in the same physical eigenspace. They satisfy

$$
Q_u\psi_j=q_j\phi_j,\qquad
Q_u\phi_j=q_j\psi_j.
\tag{10}
$$

Using two sequences avoids choosing charge eigenbases or a right Clifford module. It also applies to an arbitrary normalized vector in an eigenspace.

Let $d_N=9(N^2-1)$, let $y=q_jx$, and use the unitary dilation

$$
(U_qf)(y)=q^{-d_N/2}f(y/q),\qquad h_j=q_j^{-3}.
\tag{11}
$$

The physical derivative scales by $q_j$ and the quadratic bracket multiplier by $q_j^{-2}$. Therefore

$$
U_{q_j}Q_uU_{q_j}^*=q_jD_u(h_j,0).
\tag{12}
$$

Writing $u_j=U_{q_j}\psi_j$ and $v_j=U_{q_j}\phi_j$, the exact equations become

$$
\boxed{
D_u(h_j,0)u_j=v_j,\qquad
D_u(h_j,0)v_j=u_j.
}
\tag{13}
$$

The two norms and the two global charge graph norms are all one. The local graph hypotheses of the accepted proper-stratum profile theorem follow by the scalar product rule; the cutoff commutator is independent of $h_j$.

Take any subsequence and extract simultaneously the two profile families. On a proper stratum $C$, denote them by $F_C,G_C$. Both are globally square integrable in the free center variables, with values in the child zero-mode coefficient space. The accepted profile theorem also identifies their squared norms with the restrictions of the limiting norm measures to that stratum.

For a compactly supported profile test $f$, move the charge in (13) to the corrected lift $I_{h_j,u,0}f$. Its graph-output convergence and the profile overlap identity give

$$
\langle F_C,D_u^C(0)f\rangle=\langle G_C,f\rangle,
\qquad
\langle G_C,D_u^C(0)f\rangle=\langle F_C,f\rangle.
\tag{14}
$$

The common leading identification suffices; no equality of the corrected lifts for different charges is required. The accepted collision-removal lemma extends both distributional equations across all center collision sets. Hence both profiles belong to the full free graph domain and

$$
D_u^C(0)F_C=G_C,\qquad
D_u^C(0)G_C=F_C.
\tag{15}
$$

On the labeled center space, the square of this free charge is $-\nu\Delta_c$, with $\nu=1/2$. Equation (15) implies

$$
(-\nu\Delta_c-1)F_C=0.
\tag{16}
$$

Its Fourier transform is supported on the sphere $\nu|k|^2=1$, which has Lebesgue measure zero. An $L^2$ function supported there vanishes. This works with the child kernel coefficient space and after imposing the finite permutation symmetry. Thus

$$
F_C=G_C=0\qquad\text{for every proper stratum }C.
\tag{17}
$$

## No mass remains at full collapse

The possible atom at $y=0$ is excluded directly by the positive low-band estimate (6), with $C=1$. Both original sequences lie in that band, so

$$
\lim_{\varepsilon\downarrow0}\limsup_j
\left(
\|\mathbf1_{\{|y|\le\varepsilon\}}u_j\|
+\|\mathbf1_{\{|y|\le\varepsilon\}}v_j\|
\right)=0.
\tag{18}
$$

Test the limiting norm measure against a smooth radial cutoff equal to one on $|y|\le\varepsilon$ and zero beyond $2\varepsilon$. Equation (18), followed by $\varepsilon\downarrow0$, makes its atom at zero vanish. This step uses neither a full-collapse profile construction nor global tightness.

Every limiting norm measure is supported on the commuting quotient. That quotient is the disjoint union of the origin and the finitely many proper stratum types. Equations (17) and (18) therefore make every limiting measure zero on compact sets. For a compactly supported radial multiplier equal to one on $|y|\le A$, this proves

$$
\|\mathbf1_{\{|y|\le A\}}u_j\|\longrightarrow0.
\tag{19}
$$

The extraction argument applies to every subsequence, so (19) holds for the original sequence. This is (2). In particular, the rescaled norm measures are not tight; their total unit mass escapes to infinity.

For each fixed $A$, (2) gives

$$
q_j^p\langle r^p\rangle_{\psi_j}
\ge A^p\|\mathbf1_{\{q_jr>A\}}\psi_j\|^2
\longrightarrow A^p.
\tag{20}
$$

Letting $A\to\infty$ proves (3). For a finite-moment primitive sequence, the accepted fixed-rank Ward comparison $\langle r\rangle_j\asymp_N\ell_j$ now gives (4).

## Transfer to the actual canonical coefficient

Retain the fixed complete physical forest, every original mixed kernel, and its actual coefficient $\eta_j=F\Psi_j$. The preceding argument applies to every column of the normalized finite charge multiplet $\Psi_j$. Let $\rho$ be the physical regularized total radius and $\Omega$ the canonical total radius.

The accepted raw radial covariance gives the bounded ordered difference

$$
\Omega F-F\rho\in\mathcal R_1\subset\mathcal B.
\tag{21}
$$

This is the original extraction, without moving a sharp stopped projection through it. Duhamel's formula for the two multiplication groups implies, for every $\chi\in C_c^\infty(\mathbb R)$,

$$
\|\chi(q\Omega)F-F\chi(q\rho)\|
\le q\|\Omega F-F\rho\|
\int_{\mathbb R}|t|\,|\widehat\chi(t)|\,dt.
\tag{22}
$$

The harmless Fourier normalization constant can be included in the integral. Together with (2), this yields

$$
\|\mathbf1_{\{q_j\Omega\le A\}}\eta_j\|\longrightarrow0.
\tag{23}
$$

On the actual retained coefficient, the accepted stopping support compares the total radius with the free radius by $\Omega\le c_*\zeta+A_0$. Hence

$$
\boxed{
\|\mathbf1_{\{q_j\zeta\le A\}}J_{\rm f}\eta_j\|\longrightarrow0,
\qquad \|J_{\rm f}\eta_j\|\longrightarrow1.
}
\tag{24}
$$

The bounded no-free core rows have vanishing norm. The stopping support is used before any sharp stopped projection; (24) makes no assertion that such a projection or the physical compatible contraction preserves support.

## Consequence for the complete resonant source

At the first rank with a primitive accumulation, keep the exact source convention of the preceding batch:

$$
v_{\alpha,j}=J_{\rm f}K B_\alpha\eta_j,\qquad
\Pi=Fa^2F^*,\quad K=I-\Pi,\quad
B_\alpha=B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*.
\tag{25}
$$

Here $\Pi$ is a positive contraction, and every source-side component of $\eta_j$ remains. The established half-position estimate says that

$$
X_j:=\|\zeta^{3/2}v_j\|_{\rm rms}
+q_j\|\zeta^{5/2}P_{q_j,\theta}(H_s)
\mathscr P\operatorname{av}_\alpha\mathsf R_\alpha v_{\alpha,j}\|
\ge c_{N,\theta}\sqrt{\ell_j}-o(1).
\tag{26}
$$

Combining it with (4) now gives the stronger necessary growth law

$$
\boxed{\sqrt{q_j}\,X_j\longrightarrow\infty.}
\tag{27}
$$

The shrinking positive stopped band is still purely continuous at this first accumulating rank. The subwavelength band estimate (6) applies to it, but it is not an estimate of the weighted source in (26). In particular, the band projection cannot be moved across $K B_\alpha$ or substituted for a spatial cutoff on its source. Nor does escape of the actual coefficient in (24) imply smallness of its unbounded weighted moments or of the second term in (26).

The new information is a necessary spatial scale for actual point states and a stronger required connection-source growth. The still missing step is an upper bound or a structural cancellation for the actual ordered source in (26). Generic continuous spectral packets and forced canonical sources are not excluded by the proof of (2), because they do not satisfy the exact coupled point equations (13).

## Relative smallness of the inverse radius

The wavelength exclusion does yield a new upper bound in the critical physical inverse-radius norm:

$$
\boxed{\|\rho^{-1}\psi_j\|=o(q_j).}
\tag{28}
$$

This conclusion uses two already available fixed-rank inputs: the [reduced Hardy form](reduced-hardy-form.md), and the [zero-state moment bound](ground-measure.md#finite-moment-from-the-exterior-charge-estimate). With $P_0=\mathbf1_{\{0\}}(H_N)$, they give

$$
\|\rho^{-1}(I-P_0)u\|\le C_N\|Q_uu\|,
\qquad
\|\rho^sP_0\|<\infty\quad(0<s<5/2).
\tag{29}
$$

The accepted input supplies the stipulated unique ground vector. Alternatively, neither assertion needs uniqueness if $P_0$ denotes the full kernel: the exterior product-rule moment argument is uniform over normalized kernel vectors, its uniform tails and local ellipticity make that kernel finite dimensional, and the reduced Hardy contradiction passes orthogonality against every basis vector. Its weighted distributional zero-mode bootstrap identifies the limit with the full actual kernel. Thus no dimension factor affecting a limiting parameter is hidden in (29).

Fix $A>0$, put $R_j=A/q_j$, and let $\chi_j$ equal one for $r\le R_j$ and zero for $r\ge2R_j$, with $|\nabla\chi_j|\le C/R_j$. Apply (29) to $\chi_j\psi_j$. By (9),

$$
\begin{aligned}
\|Q_u(\chi_j\psi_j)\|
&\le q_j\|\chi_j\phi_j\|
+\frac{Cq_j}{A}\|\mathbf1_{\{q_jr\le2A\}}\psi_j\|\\
&=o(q_j).
\end{aligned}
\tag{30}
$$

Both local norms vanish by (2), since $\phi_j$ is another normalized point state at the same energy. The kernel correction is also negligible. Positive point states satisfy $P_0\psi_j=0$, so for any fixed $1<s<5/2$,

$$
\begin{aligned}
\|P_0\chi_j\psi_j\|
&=\|P_0(1-\chi_j)\psi_j\|\\
&\le\|(1-\chi_j)P_0\|
\le C_{N,s}R_j^{-s}=o(q_j).
\end{aligned}
\tag{31}
$$

Equations (29)--(31) imply $\|\rho^{-1}\chi_j\psi_j\|=o(q_j)$. On the complement,

$$
\|\rho^{-1}(1-\chi_j)\psi_j\|\le q_j/A.
\tag{32}
$$

First let $j\to\infty$ at fixed $A$, and then $A\to\infty$. This proves (28). Since $\rho\ge1$, interpolation and monotonicity also give

$$
\|\rho^{-t}\psi_j\|=o(q_j^t)\quad(0<t<1),
\qquad
\|\rho^{-t}\psi_j\|=o(q_j)\quad(t\ge1).
\tag{33}
$$

The companion [weighted Hardy estimate](point-weighted-hardy-escape.md) improves this to $\|\rho^{-t}\psi_j\|=o(q_j^t)$ for every $0<t<5/2$, using a family of reduced inequalities and uniform integrability. Equations (28)--(33) give the shorter critical-exponent proof needed for the source consequence here.

## The complete canonical source is small relative to the charge

Retain the full ordered maps in (25) and the exact canonical equations

$$
(T_\alpha-q_j\mathsf R_\alpha)\eta_j
=g_{\alpha,j},\qquad
 g_{\alpha,j}=e_{\alpha,j}-B_\alpha\eta_j.
\tag{34}
$$

The accepted full connection has one-radius order, $BFb\in\mathcal R_1$, while the genuine point error has order $5/2$. The compatible contraction and its complement have order zero. Their right-weighted estimates, followed by (28), therefore give the actual bounds

$$
\boxed{
\|B\eta_j\|_{\rm rms}
+\|J_{\rm f}KB\eta_j\|_{\rm rms}
+\|e_j\|_{\rm rms}
+\|g_j\|_{\rm rms}=o(q_j).
}
\tag{35}
$$

No connection term was discarded to obtain (35). In particular it covers the inherited mixed term $HB_0H^*$ and retains the complete $\eta_j$ on its source side. It is stronger than the unweighted vanishing that follows from local escape alone.

The fixed-order bound also gives $\|\zeta J_{\rm f}KB\eta_j\|_{\rm rms}\le C_N$. Interpolating it with (35) gives, for $0\le t<1$,

$$
\boxed{
\|\zeta^tJ_{\rm f}KB\eta_j\|_{\rm rms}=o(q_j^{1-t}).
}
\tag{36}
$$

The uniform free-weight bounds of $\mathscr P$ and the fact that $P_{q_j,\theta}(H_s)$ commutes with $\zeta$ give the same estimate after the ordered resonant source map $P_{q_j,\theta}\mathscr P\operatorname{av}_\alpha\mathsf R_\alpha$. The endpoint $t=1$ is bounded, with no vanishing conclusion.

There is also exact information about the actual coefficient. On the free-row sum let

$$
s=(H_s+H_z)^{1/2},\qquad
\mathscr N_{q_j}
=\operatorname{av}_\alpha(T_\alpha-q_j\mathsf R_\alpha)^2.
\tag{37}
$$

The preceding simultaneous-charge calculation gives

$$
\mathscr N_{q_j}\ge(s-q_j)^2,
\qquad
\mathscr N_{q_j}\ge\frac{(s+q_j)^2}{16}(I-\mathscr P).
\tag{38}
$$

Apply these form bounds to $J_{\rm f}\eta_j$ using (34)--(35). They yield

$$
\boxed{
\left\|\left(\frac{s}{q_j}-1\right)J_{\rm f}\eta_j\right\|\longrightarrow0,
\qquad
\|(I-\mathscr P)J_{\rm f}\eta_j\|\longrightarrow0.
}
\tag{39}
$$

Thus the full actual free-row coefficient is an approximate canonical charge eigenmultiplet at relative error $o(1)$; it concentrates in the simultaneous resonant polarization and on the total canonical energy surface $H_s+H_z=q_j^2$. More explicitly, for every fixed $\delta>0$,

$$
\left\|\mathbf1_{\{|s/q_j-1|>\delta\}}J_{\rm f}\eta_j\right\|
\longrightarrow0,
\qquad
q_j^{-2}\langle J_{\rm f}\eta_j,(H_s+H_z)J_{\rm f}\eta_j\rangle
\longrightarrow1.
\tag{40}
$$

The last assertion follows from $\|sJ_{\rm f}\eta_j/q_j-J_{\rm f}\eta_j\|\to0$ and $\|J_{\rm f}\eta_j\|\to1$. This statement concerns the total canonical energy, and does not assert that the stopped energy by itself approaches $q_j^2$ or that the free kinetic energy vanishes.

The combination of (24), (35) and (39) is actual parent-state information: the coefficient escapes every bounded free wavelength ball while its complete canonical source is $o(q_j)$. The remaining inverse estimate still requires the critical one-power norm and the extra-weight resonant norm. Neither (35) nor (36) controls those endpoints, and (27) shows how strongly the half-position source combination must grow. No positive-point exclusion follows without that final weighted estimate.
