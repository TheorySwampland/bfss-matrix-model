# The charge scale of physical Ward capture

**Batch 83 continuation.** The [angular flux theorem](point-resonant-angular-flux.md) localizes the original angular input beyond an expanding wavelength radius before physical filtering, retains the local whole-atom correction, and bounds the canonical free kinetic fraction by the charge residual and its critical position weight. The [angular connection limit](point-angular-connection-limit.md) isolates the surviving complete connection column. Comparing the ordered physical shrinking filter with the analysis remains open.

## Result and scope

At a fixed rank, the actual low-energy Ward source cannot retain a positive fraction of the full curvature leakage of a primitive point sequence. The signed physical form envelope already forces that fraction to zero. This is a forward correction to the interpretation of [the preceding canonical transfer](point-ward-source-canonical-transfer.md): its norm-transfer theorem remains valid, but the positive-fraction premise discussed there is impossible at that normalization.

A useful replacement uses the physical charge scale. After division by $q=\sqrt E$, the actual source in a fixed relative-energy shell is uniformly bounded and inherits wavelength escape from its originating point multiplet. A sufficiently slowly shrinking shell then gives an actual source with inverse-radius norm $o(q)$ and all sixteen charge residuals $o(q)$. Its norm transfers through the original analysis into the exterior canonical resonance. No positive lower bound for that norm is proved.

Fix a rank $N$ and a hypothetical normalized primitive point sequence

$$
H\Psi_j=q_j^2\Psi_j,\qquad
Q_\alpha\Psi_j=q_j\Psi_j\Gamma_\alpha,\qquad
q_j\downarrow0,\qquad \|\Psi_j\|_{\rm col}=1.
\tag{1}
$$

All column norms below use this normalized convention. Write $\mathsf R_\alpha U=U\Gamma_\alpha$, let $\mathscr P^{\rm ph}$ be the complete simultaneous physical resonant projection, and set

$$
R_{j,\alpha}=M_\alpha\Psi_j-\frac{q_j}{3}\Psi_j\Gamma_\alpha,
\qquad
\ell_j=\|R_j\|_{\rm rms,col}^2,\qquad
W_j=\mathscr P^{\rm ph}\operatorname{av}_\alpha
\mathsf R_\alpha R_{j,\alpha}.
\tag{2}
$$

The right Clifford action is kept in the displayed order. The whole physical $q_j^2$ atom of every $R_{j,\alpha}$, and hence of $W_j$, is zero. The primitive domain theorem gives strong meaning to (2); its energy compressions also have the weak-form meaning used below.

For any fixed $c>0$ and any bounded Borel function $\varphi_j$ supported in $[0,cq_j^2]$, with $\|\varphi_j\|_\infty\le1$, the actual source obeys

$$
\boxed{
\|\varphi_j(H)W_j\|
\le\omega_N(\max\{1,c\}q_j^2)
\le C_{N,c}q_j,
\qquad
\frac{\|\varphi_j(H)W_j\|^2}{\ell_j}=o(q_j^3).
}
\tag{3}
$$

Here $\omega_N$ is the full physical curvature compression, including the zero eigenspace. The last assertion uses the accepted $q_j\ell_j\to\infty$. Thus at the earlier normalization by $\sqrt{\ell_j}$ even the unweighted norm is $o(q_j^{3/2})$.

Choose $0\le\chi\le1$ in $C_c^\infty((-2,2))$, equal to one on $[-1,1]$, and put

$$
\chi_\delta(t)=\chi\left(\frac{t-1}{\delta}\right),
\qquad
X_{j,\delta}=q_j^{-1}\chi_\delta(H/q_j^2)W_j,
\qquad 0<\delta\le\frac14.
\tag{4}
$$

There is a fixed-rank constant $K_N$ independent of $j,\delta$ such that $\|X_{j,\delta}\|\le K_N$. For every fixed $\delta$ and every $A<\infty$,

$$
\boxed{
\|\mathbf1_{\{q_jr\le A\}}X_{j,\delta}\|\longrightarrow0,
\qquad
\|\rho^{-s}X_{j,\delta}\|=o(q_j^s)\quad(0<s<7/2),
\qquad \rho=(1+r^2)^{1/2}.
}
\tag{5}
$$

Consequently there exists a sequence $\delta_j\downarrow0$, chosen from this actual point sequence, such that $X_j=X_{j,\delta_j}$ satisfies

$$
\boxed{
\|X_j\|\le K_N,\qquad
\|\rho^{-1}X_j\|=o(q_j),\qquad
\|(Q-q_j\mathsf R)X_j\|_{\rm rms}=o(q_j).
}
\tag{6}
$$

For the original analysis $F_R$ at an admissible root floor $R$, its exterior part $J_{\rm ext}$, its own canonical resonant projection $\mathscr P_R^{\rm can}$, and the canonical shell $\mathcal I_{j,\theta}^{\rm can}=\mathbf1_{\{|\sqrt{\mathscr H_R}/q_j-1|\le\theta\}}$, one has, for every fixed $0<\theta<1$,

$$
\boxed{
\lim_{R\to\infty}\limsup_{j\to\infty}
\left|
\|\mathcal I_{j,\theta}^{\rm can}\mathscr P_R^{\rm can}
J_{\rm ext}F_RX_j\|^2-\|X_j\|^2
\right|=0.
}
\tag{7}
$$

The shell width in (6) can shrink arbitrarily slowly. No predetermined rate, such as $\delta_j=\sqrt{q_j}$, is asserted at this new normalization. Every source in (3)–(7) is the specified actual physical Ward source. The physical atom is removed by its exact Ward identity, and the physical and canonical projections are never identified.

## The low-energy envelope fixes the normalization

Let $P_E=\mathbf1_{\{E\}}(H)$ and $P(L)=\mathbf1_{[0,L]}(H)$. The exact same-energy Ward compression gives

$$
P_E M_\alpha\Psi=\frac q3\Psi\Gamma_\alpha,
\qquad E=q^2,
\qquad
R_\alpha=(I-P_E)M_\alpha\Psi.
\tag{8}
$$

This uses the whole physical atom, not just the span of $\Psi$. Since $P_E$, $P(L)$ and $\mathscr P^{\rm ph}$ commute, a filter supported in $[0,cE]$ obeys

$$
\varphi(H)W
=\varphi(H)\mathscr P^{\rm ph}(I-P_E)P(L)
\operatorname{av}_\alpha M_\alpha P(L)\Psi\Gamma_\alpha,
\qquad L=\max\{1,c\}E.
\tag{9}
$$

The contraction of the left factors and the normalized average give $\|\varphi(H)W\|\le\omega_N(L)$. In particular, no additional $q/3$ term is needed after the whole atom has been removed. The [physical charge-scale envelope](physical-charge-form-envelope.md#scope) is

$$
\omega_N(L)\le C_N(L+\sqrt L).
\tag{10}
$$

Equations (9)–(10) prove the first bound in (3). The accepted [wavelength-escape consequence](stopped-wavelength-escape.md#result-and-scope) gives $q_j\ell_j\to\infty$, so

$$
\frac{\|\varphi_j(H)W_j\|^2}{\ell_j}
\le C_{N,c}^2\frac{q_j^2}{\ell_j}
=C_{N,c}^2\frac{q_j^3}{q_j\ell_j}
=o(q_j^3).
\tag{11}
$$

Thus the absence of a positive leakage fraction at fixed rank is already decided. This conclusion strengthens the earlier absolute low-window vanishing and is consistent with the escape of the normalized leakage spectral measure to high physical energy. It excludes no eigenstate: the exact same-energy multiplier value $q\mathsf R_\alpha/3$ remains compatible with (10).

There is a conditional rank consequence, separate from the fixed-rank argument. In the mass window $a/(2N)\le E_N\le b/(2N)$, the accepted bosonic filling estimate gives $\ell_N\ge c_{a,b}N^{7/3}$. Hence for every fixed relative low window,

$$
\boxed{
\frac{\|\varphi_N(H_N)W_N\|^2}{\ell_N}
\le C_{a,b,c}C_N^2N^{-10/3}.
}
\tag{12}
$$

A proved envelope bound $C_N=o(N^{5/3})$ would therefore also force this fraction to zero across ranks. Conversely a positive fraction would force every valid envelope constant to be at least of order $N^{5/3}$ along that sequence. The known [pair-squeeze lower bound](commuting-forest-squeeze-gram.md#prescribed-mean-energy-and-rank-lower-bound) is only $C_N\gtrsim N$, and no upper bound with the required growth is available. Equation (12) is not a rank-uniform theorem and is not an exclusion of finite-mass point accumulation.

## A commutator for the actual compressed multiplier

The key to (5) is that the operator taking $\Psi_j$ to $X_{j,\delta}$ has a controlled scalar commutator at the wavelength scale. It is constructed from the actual multiplier form, without using a position moment of $\Psi_j$.

For bounded real gauge-invariant Lipschitz multiplication $a$, put $L_a=\|\nabla a\|_\infty$. The exact scalar symbol gives $\|[Q_\alpha,a]\|\le L_a/\sqrt2$. For a fixed smooth compactly supported function $f$, Fourier functional calculus and Duhamel's formula give

$$
\|[a,f(Q_\alpha/q)]\|\le C_fL_a/q.
\tag{13}
$$

The following graph version is also needed. Put $\phi_q=\phi(H/q^2)=f(Q_\alpha/q)$, where $f(t)=\phi(t^2)$ and $\phi$ is smooth with compact positive-energy support. Then $Q_\alpha\phi_q=qg(Q_\alpha/q)$, with $g(t)=tf(t)$, and

$$
\begin{aligned}
Q_\alpha[a,\phi_q]
&=[Q_\alpha,a]\phi_q+[a,Q_\alpha\phi_q],\\
\|[a,\phi_q]\|&\le C_\phi L_a/q,
\qquad
\|Q_\alpha[a,\phi_q]\|\le C_\phi L_a.
\end{aligned}
\tag{14}
$$

These are bounded operators on the original physical space. Bounded Lipschitz scalar multiplication preserves the charge form domain by the same product rule; smooth approximation supplies (13)–(14) at the stated regularity.

The [mixed signed-form envelope](physical-charge-form-envelope.md#result) says

$$
|M_\alpha[u,v]|
\le2C_N\left(
\|Qu\|\|Qv\|+\|Qu\|\|v\|+\|u\|\|Qv\|
\right).
\tag{15}
$$

The charge norm here is $\|H^{1/2}\cdot\|$ and can be computed with any one physical charge. For fixed smooth filters $\phi,\psi$ with compact positive support, let

$$
\mathcal B_{\alpha,q}
=q^{-1}\phi(H/q^2)M_\alpha\psi(H/q^2),
\qquad 0<q\le1,
\tag{16}
$$

where the product is the bounded operator representing the compressed form. Its norm is at most $C_{N,\phi,\psi}$. More importantly,

$$
\boxed{
\|[a,\mathcal B_{\alpha,q}]\|
\le C_{N,\phi,\psi}L_a/q.
}
\tag{17}
$$

To see the rate directly, a filtered unit vector has norm $O(1)$ and charge norm $O(q)$. A commutator-filtered unit vector in (14) has norm $O(L_a/q)$ and charge norm $O(L_a)$. Pairing these two vectors in (15) costs $O_N(L_a)$, before the division by $q$ in (16).

There are exactly two such terms in the commutator of (16), one from each filter. The middle multiplier contributes none: $M_\alpha$ is local multiplication, so $M_\alpha[au,v]=M_\alpha[u,av]$. This equality holds first on the compact physical core and then on the form domain by (15) and the scalar product rule. These facts prove (17) without estimating $|M_\alpha|$ or the strong norm $\|M_\alpha u\|$ on a general low-energy vector.

## A bounded operator producing the source

Choose a fixed $\psi\in C_c^\infty((0,\infty))$ with $\psi(1)=1$. Choose fixed $\vartheta,\vartheta_0\in C_c^\infty((0,\infty))$, with $\vartheta=1$ on $[1/2,3/2]$ and $\vartheta_0=1$ on $\operatorname{supp}\vartheta$. Define

$$
\begin{aligned}
U_q&=\vartheta(H/q^2)\mathscr P^{\rm ph},\\
\mathcal A_{q,\delta}
&=U_q\left[
\operatorname{av}_\alpha
q^{-1}\chi_\delta(H/q^2)M_\alpha\psi(H/q^2)\mathsf R_\alpha
-\frac13\chi_\delta(H/q^2)
\right].
\end{aligned}
\tag{18}
$$

All products with $M_\alpha$ in (18) use their compressed-form meaning. On the point multiplet, $\psi(H/q^2)\Psi=\Psi$, so the exact source identity is

$$
\mathcal A_{q_j,\delta}\Psi_j=X_{j,\delta}.
\tag{19}
$$

The subtraction in (18) is smooth and bounded. No commutator of $a$ with the sharp atom $P_{q^2}$ is taken.

For completeness, the full polarization in $U_q$ has the exact smooth charge representation

$$
U_q
=\vartheta(H/q^2)
\prod_{\alpha=1}^{16}
\frac12\left[
\vartheta_0(H/q^2)
+Q_\alpha H^{-1/2}\vartheta_0(H/q^2)\mathsf R_\alpha
\right].
\tag{20}
$$

Each bracket is a sum of smooth compactly supported functions of $Q_\alpha/q$, with the displayed right matrix in its second term. The support stays away from zero; the normalized charge has no singularity in this expression. All the intermediate cutoffs equal one on the outer support, which proves equality with the complete sixteen-factor projection. Applying (13) to the factors and using the product rule gives $\|U_q\|\le C$ and $\|[a,U_q]\|\le CL_a/q$.

Use (10) for the norm of the compressed multiplier in (18), and (17) for its commutator. This proves

$$
\boxed{
\|\mathcal A_{q,\delta}\|\le K_N,
\qquad
\|[a,\mathcal A_{q,\delta}]\|
\le K_{N,\delta}L_a/q,
\qquad 0<q\le1,\quad0<\delta\le1/4.
}
\tag{21}
$$

The first constant is uniform in $\delta$: only the supremum and fixed energy support of $\chi_\delta$ are used there. The second may grow as $\delta\downarrow0$, since (13)–(14) differentiate its scalar symbol. No bound uniform in the shell width is assumed.

## Wavelength escape and a slowly shrinking shell

Fix $\delta$ and $A<B$. Choose a real radial multiplier $a_{A,B,q}$ equal to one on $qr\le A$, zero on $qr\ge B$, with $\|\nabla a_{A,B,q}\|_\infty\le Cq/(B-A)$. Splitting the input at $qr=B$, equations (19)–(21) give

$$
\begin{aligned}
\|\mathbf1_{\{q_jr\le A\}}X_{j,\delta}\|
&\le K_N\|\mathbf1_{\{q_jr\le B\}}\Psi_j\|
+\|[a_{A,B,q_j},\mathcal A_{q_j,\delta}]\|\\
&\le K_N\|\mathbf1_{\{q_jr\le B\}}\Psi_j\|
+\frac{CK_{N,\delta}}{B-A}.
\end{aligned}
\tag{22}
$$

The commutator appears because $a$ is one on the output ball and zero on the outer input. The accepted point-state wavelength escape makes the first term tend to zero for each fixed $B$. Letting $B\to\infty$ proves the first assertion in (5). The argument applies to the full finite column multiplet and uses no upper position moment.

Every $X_{j,\delta}$ belongs to the actual positive interval $(0,3q_j^2/2]$. The [whole-positive-window Hardy estimate](binary-improved-threshold-inverse.md#reduced-hardy-estimate) therefore gives, uniformly in $\delta$,

$$
\|\rho^{-p}X_{j,\delta}\|
\le C_{N,p}q_j^pK_N,
\qquad0<p<7/2.
\tag{23}
$$

For $0<s<p<7/2$, apply spatial Hölder on $q_jr\le A$ and the elementary outer-radius bound on its complement:

$$
q_j^{-2s}\|\rho^{-s}X_{j,\delta}\|^2
\le C_{N,p}
\|\mathbf1_{\{q_jr\le A\}}X_{j,\delta}\|^{2(1-s/p)}
+K_N^2A^{-2s}.
\tag{24}
$$

First $j\to\infty$ at fixed $A,\delta$, then $A\to\infty$, proves the second assertion in (5).

To choose a shrinking shell, take $\delta^{(k)}=2^{-k-2}$. By (5), choose strictly increasing integers $j_k$ so that

$$
j\ge j_k
\quad\Longrightarrow\quad
q_j^{-1}\|\rho^{-1}X_{j,\delta^{(k)}}\|\le1/k.
\tag{25}
$$

Put $\delta_j=\delta^{(k)}$ for $j_k\le j<j_{k+1}$. This is a nonincreasing sequence tending to zero, and it proves the inverse-radius assertion in (6). Interpolation with (23) also gives $\|\rho^{-s}X_j\|=o(q_j^s)$ for every $0<s<7/2$.

Finally $X_j$ remains in the complete physical resonant polarization. Its exact charge equation is $Q_\alpha X_j=\sqrt H\,X_j\Gamma_\alpha$, so

$$
\|(Q_\alpha-q_j\mathsf R_\alpha)X_j\|
=\|(\sqrt H-q_j)X_j\|
\le C\delta_jq_j\|X_j\|
\le CK_N\delta_jq_j.
\tag{26}
$$

This proves (6) for every charge. The whole $q_j^2$ atom remains absent by (8)–(9), even though the shrinking shell contains its energy.

## Transfer through the complete original analysis

Use the actual all-form estimate and observation from [the quadratic-probe transfer](point-quadratic-probe-transfer.md#actual-exterior-canonical-transfer-at-a-fixed-rank). At a fixed admissible root floor $R$,

$$
\|(TF_R-F_RQ)u\|_{\rm rms}
\le\kappa_R\|Qu\|_{\rm rms}+C_{N,R}\|\rho^{-1}u\|,
\qquad \kappa_R\longrightarrow0.
\tag{27}
$$

The physical core, scalar gates, original mixed kernels, auxiliary refinement and inherited connection are retained. Put $\eta^X_{Rj}=J_{\rm ext}F_RX_j$ and $r_{\alpha j}=(Q_\alpha-q_j\mathsf R_\alpha)X_j$. Its complete equation is

$$
\begin{aligned}
(T_\alpha-q_j\mathsf R_\alpha)\eta^X_{Rj}
&=h^X_{\alpha,Rj},\\
h^X_{\alpha,Rj}
&=J_{\rm ext}\left[
F_Rr_{\alpha j}
+\bigl((T_\alpha+B_{R,\alpha})F_R-F_RQ_\alpha\bigr)X_j
-B_{R,\alpha}F_RX_j
\right].
\end{aligned}
\tag{28}
$$

In particular, the full coefficient $F_RX_j$ remains on the right of every connection, including $B_{{\rm aux},\alpha}+HB_{0,\alpha}H^*$ and intrinsic discard feedback. The estimates (6), (26) and (27) imply

$$
\limsup_{j\to\infty}
\frac{\|h^X_{Rj}\|_{\rm rms}}{q_j}
\le K_N\kappa_R.
\tag{29}
$$

The all-form observation has a norm-loss coefficient $b_R\to0$ and an energy-loss coefficient fixed at each $R$. The bounded physical core is paid by $C_R\|\rho^{-1}X_j\|$. Hence

$$
0\le\|X_j\|^2-\|\eta^X_{Rj}\|^2
\le K_N^2b_R+o_j(1),
\tag{30}
$$

where $R$ is held fixed in the last term. Applying the complete canonical charge normal-operator inequality to (28), with its own simultaneous projection and total canonical energy, now gives

$$
\begin{aligned}
0\le\limsup_j\left[
\|X_j\|^2-
\|\mathcal I_{j,\theta}^{\rm can}\mathscr P_R^{\rm can}
\eta^X_{Rj}\|^2
\right]
\le K_N^2\left[b_R+(16+\theta^{-2})\kappa_R^2\right].
\end{aligned}
\tag{31}
$$

Let $R\to\infty$ to obtain (7). The canonical shell uses the complete exterior canonical Hamiltonian, not the stopped child Hamiltonian alone. The displayed order of limits is required because the all-form and core constants have no uniform rank or root-floor rate here.

## Remaining question

The fixed-rank fraction $\|\chi_\delta(H/E)W\|^2/\ell$ is forced to vanish; it is no longer a missing positive-capture estimate. At the charge normalization, the bounded quantity $\|\chi_{\delta_j}(H/E_j)W_j/q_j\|$ is not forced to zero by the envelope, and (7) transfers precisely whatever norm it has. A positive lower bound, or a proof that this norm also vanishes, remains open.

Moreover, (28) is the equation of the analyzed physical Ward source. It does not identify that vector or its residual with the original eigenvector's ordered canonical connection source $J_{\rm f}KB\eta_j$, or with its stopped-energy resonant part. The complete angular transport identity retains the corresponding local defect. The physical source estimate, canonical norm transfer and connection-source identification are distinct statements.

The new rigorous conclusions are the capture-scale obstruction (3), the rank-constant threshold (12), and the constructive charge-normalized transfer (5)–(7). They neither construct nor exclude the increasing-rank positive point sequence in the original finite-mass problem.

## Provenance

The own-unit entry was reread in full for batch 82. The signed charge-scale envelope, exact physical Ward atom cancellation, primitive regularity, fixed-rank point-state wavelength escape, whole-positive-window Hardy estimate and original all-form analysis are accepted own-unit inputs. The lead derived the scalar graph commutator, actual compressed-source operator, inherited escape, slow-shell selection and complete canonical transfer above. A separate focused helper explored the charge conditional expectation; no unproved conclusion from that exploration is used here. The Markdown style skill is applied. No external source, other research unit, forum, unchanged-proof audit, shared metadata change or commit is part of this note. New conclusions await independent review.
