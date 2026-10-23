# Normal curvature error at the threshold

**Batch 86 update.** The [rank-two energy-column theorem](rank-two-curvature-energy-column.md#result) improves the full rank-two compression to $O(E)$, including the whole zero kernel and positive continuum, using an energy-form bound for the complete rank-two remainder. The [dimer current consequence](dimer-mass-current-column.md#necessary-high-rank-current) then places the leading massive point-state current in leaves of rank at least three. The general-rank $O(E^{3/4})$ remainder estimate below is unchanged.

Batch 78 continuation: [paired first-cut contraction](paired-first-cut-curvature.md) removes redundant dyadic curvature and its scalar source at $O(E)$, retaining the finite different-cut/axis connection. [Spectral-moment descent](spectral-moment-curvature-descent.md) identifies a sufficient higher graph premise without asserting it for the actual map.

The complete one-refinement curvature error is smaller than the charge scale on the entire reduced low-energy interval. The critical inverse-radius term in the previous budget came from bounding the quadratic fast remainder by a constant on the original hard tube. The actual oscillator moment removes that loss. Weighted versions of the same physical tube estimate then control the complete normal block, removed common band, original fast tail, cutoff current and scalar patch together.

For rank two, there is no retained interacting child multiplier. Combining the new error bound with the previously proved squeeze compression and core estimate therefore gives an actual $O(E^{3/4})$ curvature compression and a positive point-spectrum gap immediately above zero. This is a fixed-rank statement with no useful quantitative gap constant. It does not decide the original increasing-rank finite-mass question. These seventy-seventh-batch derivations are pending independent review.

## Result

Fix the physical rank $n$ and one sufficiently large fixed original floor $R$. Keep the actual one-refinement analysis map, physical squeeze observable and all original gates. Let $\mathcal E_{n,R,\alpha}$ denote precisely the complete error in [the gated physical current](gated-chart-current.md#complete-one-refinement-identity), so

$$
\begin{aligned}
-3M_{n,\alpha}[u,u]+\mathfrak c_{C_{n,R},\alpha}[u,u]
={}&-3M_{n,\alpha}[a_{0,R}u,a_{0,R}u]\\
&-3\sum_jM_{s,j,\alpha}[\eta_j,\eta_j]
+\mathcal E_{n,R,\alpha}[u].
\end{aligned}
\tag{1}
$$

Every child in (1) remains an ordinary physical child. Write $q_n[u]=\|Q_\alpha u\|^2$, $P_n^+(E)=\mathbf1_{(0,E]}(h_n)$ and $P_{0,n}=\mathbf1_{\{0\}}(h_n)$. There is a finite $C_{n,R}$ such that

$$
\boxed{
|\mathcal E_{n,R,\alpha}[u]|
\le C_{n,R}\left(q_n[u]+q_n[u]^{3/4}\|u\|^{1/2}\right),
\qquad u\in D(q_n)\cap\operatorname{Ran}(I-P_{0,n}).
}
\tag{2}
$$

In particular, uniformly over the sixteen physical charges,

$$
\boxed{
\|P_n^+(E)\mathcal E_{n,R,\alpha}P_n^+(E)\|
\le C_{n,R}E^{3/4},\qquad 0<E\le1.
}
\tag{3}
$$

The reduced Hardy inequality is used at its established fixed-rank scope. Its [whole-kernel formulation](point-weighted-hardy-escape.md) permits the full zero eigenspace to be removed; uniqueness is unnecessary here. The signed forms in (1) have the same interpretation as in the [weak-curvature domain theorem](physical-virial-domain.md).

At rank two, let $P_2(E)=\mathbf1_{[0,E]}(h_2)$. The stronger consequence is

$$
\boxed{
\max_\alpha\|P_2(E)M_{2,\alpha}P_2(E)\|
\le C_2 E^{3/4}\qquad(0<E\le E_2^*).
}
\tag{4}
$$

There is consequently an $e_2^*>0$ such that

$$
\boxed{\sigma_{\rm p}(h_2)\cap(0,e_2^*)=\varnothing.}
\tag{5}
$$

Equations (4)--(5) concern the prescribed physical rank-two Hamiltonian. No spectral gap in its continuous spectrum is claimed.

## Actual weighted tube budget

Put $\rho=(1+r^2)^{1/2}$. For $0\le p\le2$, define

$$
\begin{aligned}
\mathcal J_p[u]
={}&\frac1{16}\sum_{\beta=1}^{16}
\|\rho^{-p/2}Q_\beta u\|^2\\
&+\|\rho^{-(p+1)/2}u\|^2
+\|\rho^{-(p+2)/2}u\|^2.
\end{aligned}
\tag{6}
$$

These are finite on the physical form domain, and $\mathcal J_{p'}\le\mathcal J_p$ for $p'\ge p$. All constants below may depend on the fixed rank and floor.

In each original root chart let $f_j=a_ju$, $v_j=U_j\zeta_jf_j$, and let $B_j$ be its slow radius. Keep the complete averaged fast energy $q_{f,j}$ and the curvature-grouped slow form $q_{A,j}$ from [the ordered Schur calculation](block-schur.md#curvature-grouping). For every $0\le a\le1$,

$$
\boxed{
\sum_j\left(q_{f,j}[B_j^{-a}v_j]+q_{A,j}[B_j^{-a}v_j]\right)
\le C_{n,R}\mathcal J_{2a}[u].
}
\tag{7}
$$

The same weighted scalar localization controls the original sine-tail forms:

$$
\sum_j q_n[B_j^{-a}y_{f,j}]
\le C_{n,R}\mathcal J_{2a}[u],
\qquad y_{f,j}=\sqrt{1-\zeta_j^2}\,a_ju.
\tag{8}
$$

Here the tail expressions are written in physical coordinates, with $B_j$ pulled back on the matching ordered chart. No projected vector is assigned the hard support of $v_j$.

For completeness, (7)--(8) follow from the accepted tube coercivity with its radius dependence kept before taking a supremum. On the actual root supports $B_j\asymp_n r$, $|\nabla_XB_j|\le C_n$, and the complete root partition gives

$$
\sum_j|B_j^{-a}a_j|^2\le C_n\rho^{-2a},
\qquad
\sum_j|\nabla_X(B_j^{-a}a_j)|^2
\le C_{n,R}\rho^{-2a-2}.
\tag{9}
$$

The radius derivative bound follows by differentiating the block projection: its derivative costs an inverse ordered gap, and the actual root has $r/g_j\le C_n$. The gate derivative is supported where $1\le|t_j|\le2$. There the matching root inequality $t_j^2\le C_nV_B(X)/r^2$ bounds the summed weighted gate loss by

$$
C_n\int \rho^{-2a-2}V_B(X)|u(X)|^2\,dX.
\tag{10}
$$

Apply the physical form identity to $\rho^{-a-1}u$ and use the Yukawa lower bound $F(X)\ge-C_n\rho(X)$. The quantity in (10) is at most

$$
C_n\left(
\|\rho^{-a-1}Qu\|_{\rm rms}^2
+\|\rho^{-a-2}u\|^2
+\|\rho^{-a-1/2}u\|^2
\right)
\le C_n\mathcal J_{2a}[u].
\tag{11}
$$

The derivative identity used here is just $Q_\beta(wu)=wQ_\beta u+[Q_\beta,w]u$. Weighted scalar IMS, with both members of the original fast sine/cosine pair retained before dropping a nonnegative term, proves (8) and the physical tube-energy bound. The tube coercivity error is the original $C_n(B_j^{-2}+B_j^{-1})$ multiplication term; after the weight insertion it is also bounded by (6). This proves (7). All statements begin on compact physical cores and extend by the already established weighted form closure. No new chart, spectral cutoff or fast line has been introduced.

## Repair of the normal slow budget

On an original hard tube $|t|<h$, the quadratic fast remainder satisfies $\|\mathcal B_2(t)\|\le C|t|^2$. The full fast oscillator estimate therefore gives

$$
\begin{aligned}
\|\mathcal B_2v\|^2
&\le C_h\|tv\|^2\\
&\le C_h\left(n^{9/2}R^{-2}q_f[v]
+n^5R^{-1}\|v\|^2\right).
\end{aligned}
\tag{12}
$$

The first inequality uses $|t|^4\le h^2|t|^2$ only on the original input. The second is the same covariance and occupation estimate used for the fast multiplier in the complete current calculation. It holds for all fast fermion components and needs no occupation cutoff.

Recall the original local budget

$$
\mathfrak F=C_h\left[q[v]+(n^{24}R^{-2}+n^{11/2}R^{-1})\|v\|^2\right].
\tag{13}
$$

Since $D_s=\mathcal A-\mathcal B_2$, tube coercivity and (12) give $q_s[v]\le C_h\mathfrak F$. The former separate $+\|v\|^2$ is unnecessary: both mass terms in (12) are already paid by (13). The original commutator with $\sigma(1-P)$ costs $C n^{29/4}/R$ in norm. Its square is likewise included in $n^{24}R^{-2}\|v\|^2$. Hence, for the actual $w=\sigma(1-P)v$,

$$
\boxed{
q_s[w]\le C_h\mathfrak F,
\qquad K_w+V_w\le C_hn^6\mathfrak F.
}
\tag{14}
$$

Here the second estimate uses the actual normal fast-gap moment to pay the slow Yukawa term. There is no assertion that $w$ remains hard supported.

For the actual removed common band $y=\tau v$, $\tau=\sqrt{1-\sigma^2}$, the scalar commutator $[D_s,\tau]$ has coefficient $C_n/B$ and is supported in the original transition. Its fast-gap mass estimate pays this derivative. The original $y$ does remain hard supported, and its quadratic remainder costs at most $C_h\|y\|^2$, already paid by its fast gap. Thus (14) holds with $w$ replaced by $y$ as well.

In the old floor notation, substituting (14) into the exact normal-normal and offband blocks removes their $\sqrt{\mathfrak F\|v\|^2}$ terms. The improved estimates are

$$
\begin{aligned}
|\langle w,r_*w\rangle|_{\rm rms}
&\le C_h(n^7R^{-1/2}+n^{51/4}R^{-2})\mathfrak F,\\
|\langle y,B_{\rm quad}y\rangle|_{\rm rms}
&\le C_h(n^7R^{-1/2}+n^{19/2}R^{-2})\mathfrak F.
\end{aligned}
\tag{15}
$$

The exact blocks, including their signs and finite-rank feedback, are unchanged. The improvement repairs one estimate within their complete calculation.

## Weighted normal estimate

For the actual chart coefficients put

$$
\eta_j=\sigma_jJ_j^*v_j,\qquad
w_j=\sigma_j(1-P_j)v_j,\qquad
y_j=\tau_jv_j.
\tag{16}
$$

The fast-gap estimate commutes with the slow weights in (7). Thus, for $0\le a\le1$,

$$
\boxed{
\sum_j\int B_j^{1-2a}(\|w_j\|_f^2+\|y_j\|_f^2)
\le C_{n,R}\mathcal J_{2a}[u],
\qquad
\sum_j q_{f,j}[B_j^{-a}w_j]+q_{f,j}[B_j^{-a}y_j]
\le C_{n,R}\mathcal J_{2a}[u].
}
\tag{17}
$$

The offband part uses its actual positive ground-energy threshold, including the region where $\sigma=0$. No common ground projection is needed there.

The argument of (12)--(14), now using (7) before replacing $B_j$ by its floor, also yields

$$
\boxed{
\sum_j\bigl(q_{s,j}[\eta_j]+q_{s,j}[w_j]+q_{s,j}[y_j]
+K_{w_j}+V_{w_j}+K_{y_j}+V_{y_j}\bigr)
\le C_{n,R}\mathcal J_0[u].
}
\tag{18}
$$

For $\eta_j$, the section commutator costs $C_n/B_j$ and is bounded by $\|\rho^{-1}u\|^2\le\mathcal J_0[u]$. For $w_j,y_j$, their normal slow Yukawa integrals are paid by (17) at $a=0$. Equation (18) bounds ordinary slow charge forms on the actual coefficients; it does not assert that any coefficient lies in a child spectral interval.

Now apply the exact normal block formula

$$
Zr_*Z=-3ZB_{\rm quad}Z
-\frac{3i}{2}(\mathcal Cs^*-s\mathcal C^*),
\qquad B_{\rm quad}=M_s+E_t+\mathcal B_2.
\tag{19}
$$

The slow multiplier costs $\sqrt{V_w}\|w\|$, hence at most $C\sqrt{\mathcal J_0\mathcal J_1}$ by (17)--(18). The oscillator estimate for $E_t\sim Bt$ has squared norm controlled by $q_f[w]+\int B\|w\|_f^2$, again giving $C\sqrt{\mathcal J_0\mathcal J_1}$ after pairing with $w$. The quadratic fast expectation costs $C\|tw\|^2$; the weighted oscillator estimate and (17) at $a=1$ bound it by $C\mathcal J_2\le C\mathcal J_1$.

In the finite-rank feedback of (19), the common fast row on the simple band has coefficient $C_nB^{1/2}$. Its pairing with the bounded squeeze row costs $C\sum_j\int B_j^{1/2}\|w_j\|_f^2$, bounded by $C\mathcal J_{1/2}$ through (17) at $a=1/4$. The static row has coefficient $C_n/B$, and the derivative row has coefficient $C_nB^{-3/2}$. Their signed pairings are bounded by $C_{n,R}(\mathcal J_1+\sqrt{\mathcal J_0\mathcal J_1})$. These are precisely the three feedback terms in the original complete normal-normal calculation; no derivative of a newly introduced discard is taken.

The removed-band multiplier has the same first three bounds and no finite-rank feedback. Therefore the summed complete normal-normal and removed-band contribution is at most

$$
C_{n,R}\left(\mathcal J_{1/2}[u]
+\sqrt{\mathcal J_0[u]\mathcal J_1[u]}\right).
\tag{20}
$$

## Remaining terms of the complete current

The actual normal Euler column is retained in its exact form

$$
U=\frac32\left[Z(L_f-E_f)J-iZA_t\mathcal C\right].
\tag{21}
$$

Its graph estimate may keep the multiplication weight that was formerly replaced by $R^{-1}$. The physical slow weighted identity gives

$$
\int B^{-3}\delta_b^2|\eta|^2
+\|B^{-3/2}\nabla_b\eta\|^2
\le C_n\left(R^{-3}q_s[\eta]+\|B^{-1}\eta\|^2\right).
\tag{22}
$$

To obtain (22), test the canonical slow form on $B^{-3/2}\eta$, use its Yukawa bound $-C_nB$, and commute the scalar weight. The derivative cost is $\|B^{-5/2}\eta\|^2$, absorbed by the last norm for $R\ge1$. The frozen fast-column curvature estimate, the actual derivative coefficient $B^{-3/2}$ and the static coefficient $B^{-1}$ in (21) then imply

$$
\|U\eta\|_{\rm rms}
\le C_n\left(R^{-3/2}q_s[\eta]^{1/2}
+\|B^{-1}\eta\|\right).
\tag{23}
$$

The Gaussian polynomial-degree estimate for $A_t\mathcal C\eta$ is the original one. Combining (17)--(18), weighted contraction of the actual extraction, and (23), the retained-normal pairing costs at most $C_{n,R}\sqrt{\mathcal J_0\mathcal J_1}$.

On the original fast tail, the potential dominates the physical Yukawa term at the fixed exterior floor. The original tail coercivity gives

$$
\sum_j\|M_{n,\alpha}y_{f,j}\|^2\le C_{n,R}\mathcal J_0[u],
\qquad
\sum_j\|y_{f,j}\|^2\le C_{n,R}\mathcal J_2[u].
\tag{24}
$$

For the second estimate apply the same coercivity to $B_j^{-1}y_{f,j}$ and use (8); $r\asymp_n B_j$ on the matching root. Hence the entire original-tail current is bounded by $C\sqrt{\mathcal J_0\mathcal J_1}$. This is the actual removed tail, not a substitute compactly supported Gaussian.

It remains to keep both bounded physical patch terms. Write $d=(I-\Gamma^*\Gamma)Vu$ for the original complete copied-space discard. In each exterior component its exact decomposition is

$$
d_j=(1-\zeta_j^2)f_j
+\zeta_jU_j^*(\sigma_jw_j+\tau_jy_j).
\tag{25}
$$

The normal and removed-band parts have half-radius norm bounded by $C\mathcal J_0^{1/2}$ through (17). For the first term apply tail coercivity to $B_j^{-1/2}y_{f,j}$ and use (8) at $a=1/2$. The core component of $d$ is zero. Thus the strengthened all-form discard bound is

$$
\boxed{\|\Omega_\oplus^{1/2}d\|\le C_{n,R}\mathcal J_0[u]^{1/2}.}
\tag{26}
$$

Here $\Omega$ is the original physical weight and $\Omega_\oplus$ its copied-space version. Both are comparable to $\rho$ on every nonzero term. This proof of (26) uses neither an eigenstate equation nor a positive radius moment of $u$.

The [scalar patch](squeeze-kato-patch.md) is the sum of an order-four retained form and a row acting on this same $d$; the [cutoff current](gated-squeeze-error.md) factors entirely through $d$. The gated kernels retain both fast endpoints, so their proved weight comparison allows the row weights $3/2$ and $-1/2$ in place of $5/2$ and $-3/2$. Explicitly,

$$
\|\Omega^{3/2}\mathsf J_{{\rm K},\alpha}\Omega_\oplus^{-1/2}\|
+\|\Omega^{3/2}\mathsf J_{{\rm cut},\alpha}\Omega_\oplus^{-1/2}\|
\le C_{n,R}.
\tag{27}
$$

This is the same kernel estimate with one total inverse-radius power; it introduces no new commutator. Together with (26), the complete two patch terms are bounded by

$$
C_{n,R}\left(\|\rho^{-2}u\|^2
+\|\rho^{-3/2}u\|\,\mathcal J_0[u]^{1/2}\right)
\le C_{n,R}\left(\mathcal J_1[u]
+\sqrt{\mathcal J_0[u]\mathcal J_1[u]}\right).
\tag{28}
$$

All terms in the exact error (1) have now been included. Combining (20), (23)--(24) and (28) proves the all-form weighted estimate

$$
\boxed{
|\mathcal E_{n,R,\alpha}[u]|
\le C_{n,R}\left(
\mathcal J_{1/2}[u]
+\sqrt{\mathcal J_0[u]\mathcal J_1[u]}
\right),\qquad u\in D(q_n).
}
\tag{29}
$$

This controls the exact signed error form without discarding any of its components. It does not assign a sign to a retained child multiplier.

## Reduced threshold rate

Let $u\perp\ker h_n$, $A=q_n[u]^{1/2}$ and $M=\|u\|$. The reduced Hardy inequality gives $\|\rho^{-1}u\|\le C_nA$. Interpolation between that norm and $M$ yields

$$
\begin{aligned}
\mathcal J_0[u]&\le C_n(A^2+AM),\\
\mathcal J_1[u]&\le C_nA^2,\\
\mathcal J_{1/2}[u]&\le C_n(A^2+A^{3/2}M^{1/2}).
\end{aligned}
\tag{30}
$$

For example, the last mass term is $\|\rho^{-3/4}u\|^2\le\|\rho^{-1}u\|^{3/2}\|u\|^{1/2}$; its other weighted mass term is bounded by $\|\rho^{-1}u\|^2$. All weighted charge norms in (6) are at most $A$. Equations (29)--(30) prove (2). Uniform diagonal estimates and polarization prove (3). The stronger weighted Hardy hierarchy is compatible with this calculation, but its higher exponents are unnecessary for the displayed $E^{3/4}$ rate.

## Rank-two compression and point gap

At rank two, every exterior split in (1) has ranks $1+1$. Both physical child multipliers vanish, so the retained child sum is exactly zero. On $P_2^+(E)$, the earlier [actual squeeze compression](low-energy-squeeze-compression.md) gives

$$
\|P_2^+(E)\mathfrak c_{C_{2,R},\alpha}P_2^+(E)\|
\le C_RE^{5/6},
\qquad
\|P_2^+(E)a_{0,R}M_{2,\alpha}a_{0,R}P_2^+(E)\|
\le C_RE.
\tag{31}
$$

Insert (3), (31) and the zero child sum into the exact current (1). At one fixed admissible $R$ this proves

$$
\max_\alpha\|P_2^+(E)M_{2,\alpha}P_2^+(E)\|
\le C_2(E^{3/4}+E^{5/6}+E)
\le C'_2E^{3/4}.
\tag{32}
$$

The zero compression is exactly zero. The [whole-kernel quadratic Ward primitive](point-quadratic-ward-resonance.md) additionally gives

$$
\|\mathbf1_{(0,E]}(h_2)M_{2,\alpha}P_{0,2}\|
\le\frac{E^{3/2}}3\|fP_{0,2}\|,
\qquad f=r^2/2,
\tag{33}
$$

with $\|fP_{0,2}\|<\infty$ at the stated fixed-rank ground-domain scope. Equations (32)--(33) prove the full interval assertion (4).

Finally suppose that $h_2$ has an actual positive eigenvalue $e$. Its eigenspace is invariant under $Q_\alpha$, and a nonzero vector in one of the two charge eigenspaces has charge eigenvalue $\pm\sqrt e$. The actual weak charge virial identity then gives $M_{2,\alpha}[\psi,\psi]=\pm\sqrt e/3$ for a normalized such vector. It follows from (32), already without using (33), that

$$
\frac{\sqrt e}{3}\le C'_2e^{3/4}
\tag{34}
$$

whenever $e$ lies in the interval where (32) holds. This is impossible for sufficiently small positive $e$. For example, after fixing its validity interval, one may take any $e_2^*<\min\{E_2^*,(3C'_2)^{-4}\}$. This proves (5) for all actual physical positive point vectors, without a position-moment premise on those vectors. Their weak virial domain is the previously proved one.

## Higher-rank remainder

At a general fixed rank, (3) and the earlier core and squeeze estimates give the concrete recursive current approximation

$$
\left\|P_n^+(E)\left(
M_{n,\alpha}-F_{{\rm ext},R}^*M_{s,\alpha}F_{{\rm ext},R}
\right)P_n^+(E)\right\|
\le C_{n,R}E^{3/4}.
\tag{35}
$$

The child term in (35) is the actual direct-sum weak form on the original extracted coefficients. This is the only retained obstruction in this current estimate.

An additional distinction is necessary before trying to iterate (32) as a full spectral-window theorem. The corrected common-frame charge satisfies an intertwining identity whose scalar geometric source acts only on the actual discard. Returning to the canonical direct-sum charge restores the exact term $\Gamma L$, where $L=([Q_\alpha,a_j])_j$. Its angular derivative has order $r^{-1}$. A reduced Hardy bound controls that term by $O(\sqrt E)$ on the full low interval, with no proved coefficient tending to zero merely as the fixed exterior floor increases. The canonical coefficient therefore cannot be assigned a sharp child spectral interval just from the improved current error. The corresponding actual point-state source has additional wavelength information, which is a separate input.

The exact own-unit entry was reread in full. The forum is closed and there is no partner unit. The new result uses the original physical normal algebra and all its actual gates; the repair (12) and weighted assembly (7)--(29) are the forward derivations. No unchanged proof was re-audited, and no auxiliary model is used as evidence for the rank-two conclusion. The original finite-mass accumulation question remains unresolved.
