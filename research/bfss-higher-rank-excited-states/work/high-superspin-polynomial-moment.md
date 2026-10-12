# High-superspin polynomial moment

Date: 2026-10-12. Status: a new all-polynomial-moment theorem for actual SU(3) eigenfunctions in the specified high-superspin nonthreshold sector, with a Schwartz-regularity corollary. It extends the completed first-moment theorem and uses the accepted fast-slice identities and the unit's preceding channel deductions. The combined derivation has not been independently reviewed. No absence or exponential-decay conclusion is asserted.

Batch-011 update: [threshold channel decay](threshold-channel-decay.md) proves all spatial moments $p<5$ even at admitted internal thresholds and reduces the exceptional set for Schwartz regularity to the sector-admitted threshold set. Its smooth momentum recoupling and multipole criterion describe the remaining threshold endpoint. The argument below is the earlier nonthreshold bootstrap.

## Result and convention

Use the notation of [high-superspin-first-moment.md](high-superspin-first-moment.md). In particular,

$$
\Pi_9=\mathbf1_{\{\text{ordinary internal }\mu_2\ge9\}},
\qquad
\Sigma_9=\sigma(H_2|_{\operatorname{Ran}\Pi_9}),
\qquad
\rho(X)=\sqrt{1+|X|^2}.
$$

Let $\psi$ be an actual physical SU(3) eigenfunction in an exact superspin/color-conjugation sector, with

$$
\kappa_3\ge13,\qquad H_3\psi=E\psi,\qquad
E>0,\qquad E\notin\Sigma_9,
$$

Then, for both conjugation signs,

$$
\boxed{\quad
\rho^a\psi\in L^2\quad\text{for every finite }a\ge0.
\quad}
$$

Equivalently, every spatial polynomial moment $\int\rho^m|\psi|^2$ is finite. The internal exceptional set $\Sigma_9$ is the same discrete set used in the first-moment theorem. The induction step is the more precise implication

$$
\rho^a\psi\in L^2
\quad\Longrightarrow\quad
\rho^{a+1/2}\psi\in L^2,
\qquad a\ge0.
\tag{1}
$$

A power $a$ in this notation is a power in the $L^2$ multiplier: its squared norm is the spatial moment of order $2a$.

The first-moment proof already supplies the geometry, homogeneous covariant fast line, scalar retained-diagonal cancellation, and one global extraction. This note does not repeat those calculations. It records how their estimates change under a polynomial weight.

## Weighted eigenfunction orbit

Let $\zeta$ be an actual eigenfunction at energy $E$. Smooth bounded radial truncations $w_M$ of $\rho^a$, with $w_M\uparrow\rho^a$ and $|\nabla w_M|\le C_a\rho^{a-1}$, satisfy the exact eigenfunction localization identity

$$
q_3[w_M\zeta]
=E\|w_M\zeta\|^2
+\frac12\||\nabla w_M|\zeta\|^2.
\tag{2}
$$

If $\rho^a\zeta\in L^2$, the right side is bounded uniformly in $M$. The identity follows first with a compact outer cutoff, then by the charge-domain localization identity. Closedness of the form gives $\rho^a\zeta\in D(Q_\alpha)$ for every charge. The charge Leibniz identity then yields

$$
\rho^aQ_\alpha\zeta
=Q_\alpha(\rho^a\zeta)-[Q_\alpha,\rho^a]\zeta\in L^2.
\tag{3}
$$

The last term is bounded by $C_a\rho^{a-1}|\zeta|$. Thus a moment of an eigenfunction propagates to its entire finite normalized-charge orbit

$$
\mathcal V=\operatorname{span}\{\Gamma_I\psi\},
\qquad \Gamma_\alpha=E^{-1/2}Q_\alpha.
$$

Every vector of this orbit has the same energy and exact superspin/color-conjugation sector. Fix a finite spanning set and write

$$
M_a=\sum_I\|\rho^a\Gamma_I\psi\|^2<\infty.
\tag{4}
$$

All constants below may depend on this fixed energy, the superspin label, the exponent, and the fixed finite geometric data. No uniform bound in the exponent is claimed.

The inverse-radius form estimate applied to $w_M\zeta$, followed by the same limit, also gives

$$
\int \rho^{2a-1}V_4(X)|\zeta(X)|^2\,dX<\infty.
\tag{5}
$$

Indeed, its right side is bounded by $C(q_3[w_M\zeta]+\|w_M\zeta\|^2)$; the quartic multiplier commutes with $w_M$. Equation (5) needs only the already assumed moment of order $2a$, not the moment being proved.

## Global weighted extraction

Choose the single dilation-compatible global extraction $L$, tube cutoff $\tau$, enlarged extraction $L_+$, and $r=\langle y\rangle$ from the first-moment proof. For a fixed bootstrap step, choose all finite fast-kernel orders needed in its estimates before fixing the small tube. No uniform neighborhood over infinitely many orders is required.

The previous global charge-domain estimate is

$$
\|L\phi\|_{D(K^{1/2})}\le C\|\phi\|_{D(H_3^{1/2})},
\qquad
\|rF_\alpha\phi\|\le C\|\phi\|_{D(H_3^{1/2})},
\qquad
F_\alpha=S_\alpha L-LQ_\alpha.
\tag{6}
$$

It holds for every physical form-domain input, and also for $L_+$. These are global identities; dyadic multipliers are used only to establish their estimates before any superspin projection.

To pass a center weight through the extraction exactly, extend $r(B,y)$ from a slightly larger physical tube to a positive smooth invariant ambient function $\widetilde\rho(X)$ such that

$$
\widetilde\rho\asymp\rho,\qquad
|\nabla\widetilde\rho|\le C,\qquad
\widetilde\rho(X)=r(B,y)
\quad\text{on the support of }\tau_+.
$$

Such an extension follows by a smooth angular cutoff on the fixed cone and a compact inner extension; both the local function and the cutoff are invariant. In particular, this function is constant along each contracted fast fiber on the support of the extraction.

For smooth bounded truncations $w_M(r)$ of $r^a$, set $\widetilde w_M(X)=w_M(\widetilde\rho(X))$. Then the exact identities are

$$
L(\widetilde w_M\zeta)=w_M L\zeta,
\qquad
L(\widetilde w_MQ_\alpha\zeta)=w_MLQ_\alpha\zeta.
\tag{7}
$$

Equations (3)–(4), the charge Leibniz rule, and $|\nabla\widetilde w_M|\le C_a\rho^{a-1}$ bound $\widetilde w_M\zeta$ in the physical charge graph norm uniformly in $M$. Apply (6) and closedness to (7). For $f=L\zeta$ and $f_+=L_+\zeta$, this gives

$$
r^af,\ r^af_+\in D(K^{1/2}).
\tag{8}
$$

The high ordinary-type support from the first-moment proof still gives $\Pi_9f=f$ and $\Pi_9f_+=f_+$. Since $\Pi_9$ commutes with the center weight, internal coercivity yields

$$
\int r^{2a}|B_{\mathrm{int}}|
\bigl(|f|^2+|f_+|^2\bigr)\,dB_{\mathrm{int}}\,dy<\infty.
\tag{9}
$$

There is also a weighted improvement of the complete actual charge defect. Using (7) in its definition gives

$$
F_\alpha(\widetilde w_M\zeta)
=w_MF_\alpha\zeta
+[S_\alpha,w_M]f
-L[Q_\alpha,\widetilde w_M]\zeta.
\tag{10}
$$

Apply the one-radius estimate in (6) to the left side. The last two terms, after multiplication by $r$, have norms bounded by $C_aM_a^{1/2}$, because their scalar derivatives are of order $r^{a-1}$ on the relevant tube. Letting $M\to\infty$ proves

$$
r^{a+1}F_\alpha\zeta\in L^2
\quad(\zeta\in\mathcal V).
\tag{11}
$$

This argument uses an ambient extension of the center weight, not the false identity $L(\rho^a\zeta)=r^aL\zeta$ for the full physical radius.

## Gapped projection error

Put $A=H_2$ and $G_4=\mathbf1_{[4,\infty)}(A)$. The established bound $A|_{\Pi_9}\ge4$ gives

$$
G_4L\zeta=L\zeta,\qquad
G_4LQ_\alpha\zeta=LQ_\alpha\zeta.
$$

The slow charges strongly commute with $A$, so their actual defect also satisfies

$$
G_4F_\alpha\zeta=F_\alpha\zeta.
\tag{12}
$$

This internal energy support is retained by every normalized target charge, Clifford word, ordinary rotation, and color-conjugation operator used in normalized-charge transfer.

On $G_4$, the center Fourier multipliers

$$
s_\alpha(p)=S_\alpha(p)(A+|p|^2/2)^{-1/2},
$$

and, for $\sigma=\pm1$,

$$
\mathcal M_\sigma(p)
=(1-\sigma s_\alpha(p))
\bigl((A+|p|^2/2)^{1/2}+\sqrt E\bigr)^{-1}
$$

have bounded derivatives of every finite order, uniformly in $p$ and the internal spectrum. Thus they preserve every finite center-weight space. The all-order proof is recorded in [all-weight-channel-regularizer.md](all-weight-channel-regularizer.md).

Apply the exact sign-mismatch identity, finite-word telescoping, and Haar integration from [weighted-normalized-charge-transfer.md](weighted-normalized-charge-transfer.md) directly to the one global map $L$. Equations (11)–(12) supply their weighted input. Ordinary rotations and color conjugation preserve $r$. Therefore, with the exact slow projector $P=P^W_{\kappa,\chi}$,

$$
e=(P-1)L\psi,\qquad
r^{a+1}e\in L^2.
\tag{13}
$$

Only a center weight is used here. No estimate of an arbitrary internal-position commutator is needed. Nor is a nonlocal projector commuted through a dyadic reconstruction cutoff.

## Weighted complement and boundary

The new [weighted fast-complement estimate](weighted-fast-moment-bootstrap.md) gives, under (4),

$$
\int r^{2a+1}\|u_\perp(B,y,\cdot)\|_f^2\,dB\,dy<\infty,
\qquad
u_\perp=(1-P_{\mathrm{cov}})u,
\tag{14}
$$

and the same estimate for the enlarged cutoff. Here $u$ is the flat-density pullback of $\tau\zeta$. Its proof multiplies the existing local concentration estimate by $R^{2a}$, uses the weighted eigenfunction localization identity, and pays the covariant projection correction by (5). Exact dilation covariance makes these the local pieces of one physical complement. The companion note also controls the created fast-fiber tails with finite oscillator moments; no higher fast moment of the original eigenfunction is assumed.

The two actual exterior tube boundaries in the global charge defect satisfy the needed weight at every step.

* On the internal boundary, $|B_{\mathrm{int}}|\asymp\delta r$ and the cutoff gradient is $O(r^{-1})$. Decompose the enlarged-tube input as $u_+=\chi_Bf_++u_{+,\perp}$. The retained cutoff term has squared $r^{a+3/2}$-weighted norm at most

  $$
  C\int_{\{|B_{\mathrm{int}}|\asymp\delta r\}}
  r^{2a+1}|f_+|^2
  \le C_\delta\int r^{2a}|B_{\mathrm{int}}||f_+|^2<\infty
  $$

  by (9). The discarded term is bounded by the enlarged version of (14).
* On the fast boundary, $|Y|\asymp\delta r$ and $V_4(X)\ge c_\delta r^4$. Equation (5) gives $\int_{\mathrm{fast\ boundary}}r^{2a+3}|\zeta|^2<\infty$. In particular, the $O(r^{-1})$ cutoff gradient has a finite squared $r^{a+3/2}$-weighted norm after contraction.

The inner radial boundary is compact. There is no outer radial cutoff in $L$ and hence no outer cutoff source in this argument. The dyadic functions remain estimate devices only.

## Weighted residual gain

Use the exact global decomposition of the first-moment proof,

$$
F_\alpha\zeta
=\mathcal A_\alpha u
+\sum_j\partial_{z_j}q_{\alpha j}
+h_\alpha,
\qquad z=(B_{\mathrm{int}},y).
\tag{15}
$$

Its leading smooth fast bra satisfies

$$
\|\mathcal A_\alpha(B,y)^*w\|_f
\le Cr^{-3/2}\|\mathcal C(B)w\|,
\qquad
\mathcal C^*\mathcal C=cV_{4,\mathrm{int}},
\tag{16}
$$

with a harmless positive normalization constant $c$. Every term has the following weighted bound:

$$
\|r^au\|<\infty,\qquad
\|r^{a+3/2}q_{\alpha j}\|<\infty,\qquad
\|r^{a+3/2}h_\alpha\|<\infty.
\tag{17}
$$

The first is the input moment on the physical tube. The divergence coefficient has a fast-bra norm $O(r^{-3/2})$, so it needs precisely that same input moment. Differentiating it costs one further inverse power; its contribution to $h_\alpha$ is bounded by $Cr^{-5/2}\|u\|_f$.

For the remaining nondifferential term, the discarded fast part is multiplied by a bra of size $O(r^{-1})$. At the new weight its square is bounded by $Cr^{2a+1}\|u_\perp\|_f^2$, integrable by (14). The retained scalar cancellation established in the first-moment proof leaves the coefficient

$$
C\bigl(|B_{\mathrm{int}}|r^{-2}+r^{-5/2}\bigr)f.
$$

On the tube its squared weighted norm is bounded by

$$
C r^{2a}
\left(\frac{|B_{\mathrm{int}}|^2}{r}+r^{-2}\right)|f|^2
\le C r^{2a}(1+|B_{\mathrm{int}}|)|f|^2,
$$

which is integrable by (8)–(9). The actual cutoff contributions were just proved to have the same weight. This accounts for every term of $h_\alpha$ in (17).

Set

$$
J_0=(1+K)^{-1}P,\qquad
J_1=S_\alpha(1+K)^{-1}P,
\qquad s=a+\frac32.
$$

The all-order weighted regularizer lemma gives bounded operators

$$
r^{-s}\mathcal C J_\nu r^s,\qquad
r^{-s}\partial_{z_j}J_\nu r^s,
\qquad
r^sJ_\nu r^{-s},
\quad \nu=0,1.
\tag{18}
$$

For the internal commutator and derivative bounds it applies coercivity to the entire weighted output $r^{-s}J_\nu r^sw$, which stays in $\Pi_9$. It does not apply coercivity to separately expanded Clifford words or differentiated projectors.

Put $f=L\psi$, $v=Pf$, and define the bounded residual

$$
g=(1+K)^{-1}(K-E)v
=\bigl[1-(1+E)(1+K)^{-1}\bigr]v.
$$

The two-charge weak identity is still exactly

$$
g=J_1F_\alpha\psi+J_0F_\alpha(Q_\alpha\psi).
\tag{19}
$$

The second input lies in the finite orbit for which all preceding weighted estimates hold. Apply (18) by duality to (15). For the leading term, a smooth finite-energy test vector $w$ gives

$$
\begin{aligned}
|\langle r^sJ_\nu\mathcal A_\alpha u,w\rangle|
&\le C\|r^au\|\,
\|r^{-s}\mathcal C J_\nu r^sw\|\\
&\le C_s\|r^au\|\,\|w\|.
\end{aligned}
\tag{20}
$$

Here the identity $s-a=3/2$ is exactly the factor supplied by the leading fast bra. No commutator moment of the source is needed.

For a divergence term, integration by parts gives

$$
|\langle r^sJ_\nu\partial_{z_j}q_{\alpha j},w\rangle|
\le \|r^sq_{\alpha j}\|\,
\|r^{-s}\partial_{z_j}J_\nu r^sw\|
\le C_s\|r^sq_{\alpha j}\|\,\|w\|.
\tag{21}
$$

The $h_\alpha$ term is bounded using the last operator in (18). The original defect is already an actual $L^2$ vector by (11); its decomposition (15) uses weak derivatives only. The bounded definition of $g$, density, and closedness of the weight therefore justify the test limit and prove

$$
\boxed{\quad
r^{a+3/2}(1+K)^{-1}(K-E)PL\psi\in L^2.
\quad}
\tag{22}
$$

This is an actual center weight after the exact nonlocal projection. No annulus label is substituted for a position variable.

## Division and reconstruction

Both $v=PL\psi$ and its bounded residual lie in the original internal reducing sum $\Pi_9$. The restriction $A=H_2|_{\Pi_9}$ has compact resolvent, and $E\notin\Sigma_9$. Apply the [all-order channel division theorem](all-order-channel-division.md) to (22), at output exponent $a+1/2$. It gives

$$
r^{a+1/2}v\in L^2.
\tag{23}
$$

The global projection error (13) has the stronger center weight $a+1$. Recombine the projected coefficient and error before reconstruction:

$$
f=v-e,\qquad r^{a+1/2}f\in L^2.
\tag{24}
$$

Although $v$ and $e$ separately have lost the original slow support, their sum is the original $f=L\psi$. It still has $|B_{\mathrm{int}}|\le C\delta r$. Thus no arbitrary internal-position moment of a separately projected term is required.

Return to the exact flat-density pullback $u$ of the tube-localized state. Orthogonality in each fast fiber and (14), (24) give

$$
\int r^{2a+1}\|u(B,y,\cdot)\|_f^2\,dB\,dy
=\int r^{2a+1}|f|^2
+\int r^{2a+1}\|u_\perp\|_f^2<\infty.
\tag{25}
$$

On the support of the physical tube input, $\rho(X)\asymp r$. The exact unitary density pullback therefore proves $\rho^{a+1/2}\tau\psi\in L^2$.

Use the same invariant exterior partition as in the first-moment theorem. In the regular singleton region, the scalar extraction vanishes identically because its ordinary types have $\lambda_3\le4$, whereas the source orbit has $\lambda_3\ge\kappa_3-2\ge11$. Its whole component is consequently a fast complement, and the regular version of the weighted complement lemma supplies the same $\rho^{a+1/2}$ moment. On the remaining cone, $V_4\ge c\rho^4$; equation (5) gives even $\int\rho^{2a+3}|\psi|^2<\infty$. The compact inner region is harmless. Summing the squared invariant partition proves (1).

Starting from $a=0$ and iterating (1) gives $\rho^{n/2}\psi\in L^2$ for every nonnegative integer $n$. Domination then gives every finite real exponent. The same conclusion holds for the entire finite normalized-charge orbit by (3).

## Schwartz regularity

Under the same hypotheses, the actual eigenfunction is a Schwartz function in the ambient matrix coordinates:

$$
\boxed{\quad
\psi\in\mathcal S(\mathbb R^{72};\mathscr F),
\quad}
\tag{26}
$$

where $\mathscr F$ is the finite-dimensional fermion fiber. The gauge constraint selects equivariant functions in this ambient space.

First justify the ambient equation despite that constraint. Let $\mathcal G$ be compact SU(3) gauge averaging, including its action on $\mathscr F$. For any ambient test vector $\phi\in C_c^\infty(\mathbb R^{72};\mathscr F)$, the average $\mathcal G\phi$ is smooth, compactly supported, and in the physical differential-operator core. Gauge covariance gives $[\mathcal G,H_{\mathrm{diff}}]=0$, where

$$
H_{\mathrm{diff}}=-\frac12\Delta+V_4I+V_F.
$$

Since $\mathcal G\psi=\psi$, the physical eigen-equation implies

$$
\langle\psi,(H_{\mathrm{diff}}-E)\phi\rangle
=\langle\psi,(H_{\mathrm{diff}}-E)\mathcal G\phi\rangle=0.
$$

Thus, on the full ambient Euclidean space,

$$
\Delta\psi=2W_E(X)\psi,\qquad
W_E=V_4I+V_F-EI
\tag{27}
$$

holds distributionally. There is no passage to singular quotient coordinates. The matrix $W_E$ has polynomial entries of degree at most four, so every fixed finite collection of its derivatives on $B_{k+1}(x)$ is bounded by $C_{k,E}\langle x\rangle^4$.

Use the translation-invariant interior estimate for the Laplacian on two concentric balls with radii differing by one:

$$
\|u\|_{H^{m+2}(B_R(x))}
\le C_{m,R}\bigl(
\|\Delta u\|_{H^m(B_{R+1}(x))}
+\|u\|_{L^2(B_{R+1}(x))}\bigr).
$$

It follows from the Fourier estimate $\|v\|_{H^{m+2}}\le C_m(\|\Delta v\|_{H^m}+\|v\|)$ by smooth cutoffs and absorption of the cutoff first-derivative terms on nested balls. Its distributional version first gives $H^2_{\mathrm{loc}}$ from (27); iteration gives all local Sobolev orders. The product rule, the polynomial coefficient bound, and successive nested balls give, for each integer $k\ge0$,

$$
\|\psi\|_{H^{2k}(B_1(x))}
\le C_{k,E}\langle x\rangle^{4k}
\|\psi\|_{L^2(B_{k+1}(x))}.
\tag{28}
$$

Choose a lattice of spacing $72^{-1/2}$, so its unit balls cover the ambient space. At each fixed radius the lattice balls have bounded overlap, and $\langle X\rangle$ is comparable with $\langle x\rangle$ on $B_{k+1}(x)$, with constants depending on $k$. Squaring (28), multiplying by $\langle x\rangle^{2b}$, and summing over the lattice therefore yields

$$
\sum_{|\alpha|\le2k}
\|\rho^b\partial^\alpha\psi\|^2
\le C_{b,k,E}\|\rho^{b+4k}\psi\|^2<\infty,
\qquad b\ge0.
\tag{29}
$$

The right side is finite by the polynomial-moment theorem. Thus every derivative has every polynomial $L^2$ weight. For arbitrary $\alpha$ and integer $N\ge0$, the product rule shows $\rho^N\partial^\alpha\psi\in H^q$ for any fixed integer $q>72/2$, because derivatives of $\rho^N$ are bounded by constants times $\rho^N$. Fourier Sobolev embedding gives $\|\rho^N\partial^\alpha\psi\|_\infty<\infty$. These are all Schwartz seminorms, proving (26). The same argument applies to every eigenvector in the finite normalized-charge orbit.

## Scope

The gain uses the same fixed high-superspin cutoff and the same excluded threshold set at every iteration. No growing representation-theoretic cutoff or progressively larger internal spectral subspace is introduced. The finite internal energy gap is what permits arbitrary center weights for the normalized-charge transfer.

Each finite-order argument has finite constants, but this proof does not estimate their growth with the order. The polynomial localization and Schwartz regularity do not establish an exponential moment, a threshold-energy assertion, or absence of positive eigenvalues.
