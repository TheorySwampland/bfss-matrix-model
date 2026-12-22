# Fifty-ninth research batch

## Outcome

Physics Atlas #70 remains unresolved. This batch strengthens the actual physical reduction in three connected ways: the native reconstruction now approximates the original observed row in the mass-scaled physical form norm; the same lift retains a full weighted-curvature moment; and a finite peeled block can be resolved into near-scalar clusters at a cost below mass order. A separate global-to-native comparison turns annular observation into a quantitative original-state counting interface. None of these results supplies the missing original observation probability, a useful increasing-rank native count, or an exact positive spectral atom.

Write

$$
h=(N^2-1)^{-1},\qquad s^2=(N^2-1)/N,\qquad
m_N=hN^{-4/3}\asymp h^{5/3}.
$$

All sixteen physical charges, the original Gauss condition, every Spin(9) type and both fermion parities remain in scope. New derivations are pending independent review. The [preceding batch](batch-58.md) is substantive progress, and the goal remains active.

## Physical graph reconstruction

Let $R$ be the actual real scalar observation row, pulled back to copies of the original physical space, and $T$ the same contractively normalized native lift constructed in batch 58. The new [physical graph theorem](../work/core-quadratic-graph-reconstruction.md) proves on the whole original mass window

$$
\|(T-R)\Pi_e\|\le C_a h^{1/4},\qquad
\|Q_\beta^\oplus(T-R)\Pi_e\|\le C_a h^{41/48},
\qquad e\le C_0m_N.
$$

Consequently

$$
\|(I+H^\oplus/m_N)^{1/2}(T-R)\Pi_e\|
\le C_a h^{1/48}.
$$

The same $T$ works for every charge. The proof polarizes the actual physical form against the original low-energy input. Its essential extra information is that the scalar charge commutator has global norm $O(hs^{3/2})$, but squared norm only $O(h^2)$ on the original mass window: the derivative of the narrow force collar is supported in an exponentially suppressed region. Together with the preceding leading energy coefficient one, this upgrades the norm reconstruction without differentiating its small error.

The resulting two-sided compressed form error is $O(h^{27/16})=o(m_N)$. Original-space synthesis retains the corresponding charge-graph estimate against $R^*R$. For the global realization, where the self-adjoint charge preserves the original spectral window, the same argument gives

$$
\|(H^\oplus+m_N)^{-1/2}(H^\oplus T-TH)\Pi_e\|
\le C_a h^{41/48}=o(\sqrt{m_N}).
$$

This is a physical form-dual intertwining statement. It does not place the output in the Hamiltonian operator domain or transfer an exact atom to a canonical child. The graph comparison itself also holds for the full native Dirichlet realization; the last global intertwining argument is not assigned to a Dirichlet charge image.

## Weighted lift and finite cluster

The [weighted native-lift theorem](../work/core-quadratic-weighted-lift.md) controls the untruncated physical output of that same lift. For the fixed peeled rank $k\le K$ and bulk rank $\ell=N-k$, put

$$
\kappa_A^2=\sum_{i<j}\|[A_i,A_j]\|_{\rm HS}^2,
\qquad
\mathfrak W=\ell\kappa_A^2+k\kappa_B^2.
$$

The complete lift, as an operator column on the canonical input, has weighted square at most $C_as^{-2}I$. Its peeled contribution is at most $C_a(hs)I$. In particular its actual physical row satisfies

$$
\|\mathfrak W^{1/2}T\psi\|^2\le C_as^{-2}M_a,
\qquad
\|\kappa_AT\psi\|^2\le C_a(h/s)M_a,
\qquad M_a\le\|\psi\|^2.
$$

The proof commutes the weight through the localized native inverse with the full off-range source retained, and uses the positive physical forms of both child blocks. It does not infer a moment from unweighted closeness or insert a final spectral projection. The leading physical energy bound remains $Q_a+C_ah^{41/24}\|\psi\|^2$. Here $Q_a$ is the original row form; it is not replaced by the generally unjustified $eM_a$.

The [finite-cluster construction](../work/core-quadratic-cluster-geometry.md) then gives an exact real scalar partition for the peeled tuple whenever $\kappa_A\le r^2/(8K)$. Each branch keeps whole nearly degenerate clusters, separates its distinct centers by more than $r$, and has discarded off-block norm at most $C_K\kappa_A/r$. Every retained cluster is within $C_Kr$ of a scalar tuple. The total derivative square is $C_K/r^2$, including full ambient derivatives through the recursion. The key derivative identity couples the moving projection to the already small off-block matrix, avoiding another inverse gap at each depth. Pullback through the original quadratic-radius projection introduces no additional factor of $N$.

Use the stronger peeled moment to pay a physical two-factor curvature collar after the native lift. Composing its good factor with the exact cluster row gives $T_{\rm cl}$ with

$$
0\le\|T\psi\|^2-\|T_{\rm cl}\psi\|^2
\le C_{a,K}(h/s)r^{-4}M_a,
$$

$$
q[T_{\rm cl}\psi]
\le Q_a+C_ah^{41/24}\|\psi\|^2
+C_{a,K}\left(\frac{h^3}{sr^8}+\frac{h^2}{r^2}\right)M_a.
$$

At $r=h^{7/48}$, the squared norm loss is $O(h^{2/3})M_a$, the curvature-collar cost is $O(h^{25/12})M_a$, and the cluster cost is $O(h^{41/24})M_a=o(m_N)M_a$. The leading energy coefficient stays one, and all sixteen charges act on the same output. This is a physical scalar localization; it neither asserts the preceding graph estimate for the newly discarded component nor supplies a new fast reduction at the shrinking internal gaps.

The same note supplies a useful limitation. An admissible frozen bulk with $B_1=a\sigma_x\otimes I/\sqrt\ell$ and $B_2=a\sigma_z\otimes I/\sqrt\ell$, together with the trace-corrected scalar ninth components, has $\mathfrak W=4ka^4/\ell\to0$ and bulk operator radius tending to zero. Its squared Hilbert–Schmidt distance from every commuting tuple remains exactly $a^2$. The original external gap, potential collar and actual selected-symbol buffer can all be retained. This is a frozen geometric example, not a physical low-energy state. It prevents replacing the diffuse bulk by commuting coordinates from small weighted curvature alone.

## Global observation and native count

The [local frequency return](../work/core-frequency-local-return.md) compares two actual closed realizations. Let $\chi$ be a fixed scalar cutoff compactly supported inside the native domain, let $M_\chi$ denote restriction after multiplication, and let $\Lambda'>\Lambda$. The result is

$$
\|(1-\Pi_{D,\Lambda'm_N})M_\chi\Pi_{g,\Lambda m_N}\|
\le\varepsilon_N,
\qquad
\varepsilon_N=
\frac{2h\|\nabla\chi\|_\infty}
{(\sqrt{\Lambda'}-\sqrt\Lambda)\sqrt{m_N}}
=O(h^{1/6}).
$$

The proof doubles the closed minimal native charge into a self-adjoint block operator. The compact interior cutoff gives a bounded intertwining defect $h\nabla\chi$ with the global charge, and signed spectral separation gives the estimate. The upper square block is exactly the original Dirichlet Hamiltonian. The auxiliary partner is used only in this proof and never replaces the input or output realization.

For $Y=\Pi_D'M_\chi\Pi_g$ the observation defect is positive:

$$
0\le\Pi_g\chi^2\Pi_g-Y^*Y\le\varepsilon_N^2\Pi_g.
$$

Thus a uniformly observed original subspace injects into the actual enlarged native mass window. For $n$ orthonormal original states each observed with squared norm at least $b_0$,

$$
(b_0-\varepsilon_N^2)n
\le\operatorname{Tr}(\Pi_D'\chi_D^2\Pi_D')
\le\operatorname{rank}\Pi_D'.
$$

The complete higher-energy source column $X$ also has an actual finite-rank approximation: with $P_Y$ the projection onto $\operatorname{Ran}Y^*$,
$\|X-XP_Y\|\le\varepsilon_N$ and $\operatorname{rank}(XP_Y)\le\operatorname{rank}\Pi_D'$. All source labels and their interval $[h^{4/3},Ch^{13/24}]$ remain. These are statements about independent original input directions, not about separately counting related source images. Native compact resolvent gives finite rank at each fixed $N$; its needed rank-dependent bound remains open.

The same domain construction yields a positive strict return entirely in the native realization. With a nonnegative even bandlimited time density, set $C_t=\cos(t\sqrt{L_D}/r)$, $H_r=\int kC_t^2$ and $J_t=C_tH_r^{-1/2}$. Here $I/2\le H_r\le I$ and $\int kJ_t^2=I$. Consequently $\int kJ_t\Omega_DJ_t$ is a positive contraction through the original source, with no output projection in its definition. Its exact output window is $[0,(\sqrt\Lambda+\gamma)^2m_N]$, where $r=\gamma\sqrt{m_N}$; its observation error is $C(1+\gamma^{-1})h^{1/6}$ and its spatial tail decreases faster than any power at length $h/r$. Minimal and maximal charge domains, including the boundary, are retained. The missing original observation and useful native count are explicit.

## Negative angular form

The [negative radial-angular theorem](../work/core-negative-radial-angular-form.md) upgrades the conditional radial projection to a comparison in the unscaled physical form norm. A gap above the entire radial kernel and the complete Yukawa derivative column give $\|\nabla P\|\le C h^{-1/2}$, with no division by internal Yukawa eigenvalue gaps. The projection orthogonal in the actual radial metric is $\mathcal P_w=xP_{p+h}x^{-1}$. For the original compact negative observation $t$, its compact physical profile satisfies

$$
\|t-t_{\rm prof}\|=o(1),\qquad
q_L[t_{\rm prof}]=o(1),\qquad q_L[t-t_{\rm prof}]=o(1).
$$

The exact angular form retains the Berry connection and positive Born–Huang term. On the genuine negative parameter range its matrix potential is $81/4-9h-q^2-3hq-h^2$, where $q=f/\eta$. A smooth negative extension retains an explicit clamping source. A basis-free mean/variance inequality gives a positive derivative cost when the conditional radial center varies.

The actual vector also obeys the sharper vacuum-projected angular Dirac relation $(1-n_\alpha)(K_\alpha+q)Ut=o(\sqrt h)$ and the full leading spectral comparison $F(K_\alpha)Ut-F(x\nu)Ut=o(1)$. The angular Dirac operator preserves the complete physical Gauss condition. Its projected equation keeps the remaining radial-error and occupation sources. The form error is not proved $o(h)$, still less at the original mass scale; no angular gap or negative-branch exclusion follows yet.

## Diffuse transverse response

The [first-response theorem](../work/core-diffuse-first-response.md) completes the radial part of the actual charge commutator by
$K_\alpha^\perp=K_\alpha+i(6U/x^2)R_\alpha$. Its unweighted real Gram is $\lambda_\perp I_{16}+O(\sqrt h)$. This gives the sharper pointwise radial self-energy floor $36\langle U^2/x^2\rangle$ and retains a transverse remainder.

Every fixed actual resolvent power has a common real Gram coefficient $\lambda_k$. With $\mathsf A=L/h$, $\mathsf R=(1+\mathsf A)^{-1}$ and $\xi=(6U/x^2)v$, the consecutive difference is exactly

$$
\lambda_k-\lambda_{k+1}
=\|\mathsf A\mathsf R^{(k+1)/2}z
+2\mathsf R^{(k+1)/2}\xi\|^2.
$$

The buffered regularized row has a common actual charge source $\mathsf A\mathsf Rz+2\mathsf R\xi$, and its norm and form Grams are respectively $\lambda_2I_{16}$ and $(\lambda_1-\lambda_2)I_{16}$ up to $O(h^{1/4})$. The complete mixed position current supplies an additional conditional result: if its antisymmetric matrix stays bounded away from zero, every real polarization retains a positive component in one common interval $[c h,C h]$ of the actual Hamiltonian. Native interior charge-resolvent estimates handle the Dirichlet case.

The mixed current may vanish. Positivity of $\lambda_\perp$ alone does not imply positivity of $\lambda_2$, and the conditional band does not prove tightness of the whole raw transverse energy. Original observation, uniform phase-energy tails and independent original-state counting remain separate.

## Binary extensive occupation

The [binary dressing theorem](../work/binary-extensive-dressing.md) improves the four-fermion Wick remainder to a linear full-Fock estimate $|D_4|\le C\lambda^2N_F$, where $\lambda=N/(\tau\Delta^3)$ and $M=k\ell$. Complete color contraction, including the relative $U(1)$, and a rectangular CAR matrix bound control the two- and three-particle contraction terms. The estimate is valid at extensive occupation and gives a true relative bound $|4\mu D_4|\le C\lambda^2H_0$.

The exact four-fermion unitary has occupation $O(\lambda^2M)$ and added center-connection square $C\mu\lambda^3(N_F+1)$. For the actual combination $W=U_{\rm BF}U_4$, the occupation is $O(\lambda M)$ and the new center connection on the whole candidate vacuum subspace is at most $C\mu(\lambda^2+\lambda^3)$, with no independent $M$ factor. The latter uses the boson-vacuum structure after $U_4$, rather than substituting a typical occupation into the older polynomial bound.

The complete charge conjugation also has an exact parity-organized second-order Gram cancellation on the central background and every allowed slow first jet. The finite-coupling Duhamel remainder and all derivative terms are displayed. This central density identity does not cancel the fourth-order negative scalar from the separate four-fermion normal form. All same-order terms, original connections and cross terms remain to be controlled. The hard-axis entry condition, full actual low-energy bridge, complementary coercivity and an $o(N^{-1})$ total budget are still open.

## Physical forest coercivity

The [physical-range coercivity theorem](../work/stopped-physical-range-coercivity.md) extracts a free-center form lower bound from the full nonlocal forest weight. With $F$ the physical analysis, $\Pi=Fa^2F^*$, $K=I-\Pi$ and $W=I-K^2$, it retains the full inherited connection and the actual normal source $KT_\alpha Fb$. The weighted charge form satisfies

$$
\mathfrak h_W[u]\ge q_{\rm free}[Fb u]
-C\|\Omega_{\rm phys}^{-1}u\|^2.
$$

The uncontrolled part of the mixed child/free contribution has a favorable sign. Actual physical radial kernels give commutator order $1-\beta$ for a profile growing as $r^\beta$, $0\le\beta\le1$, leading to

$$
q_{\rm free}[w_\beta Fb u]
\le(1+\epsilon)\mathfrak h_{W,w_\beta}[u]
+C_\epsilon\|\Omega_{\rm phys}^{\beta-1}u\|^2.
$$

The original polar synthesis has an observed Gram $G$ and weighted Gram between $G$ and $2G$. Restriction to a positive spectral subspace of $G$ gives observed free derivatives; near unit Gram, the remaining normal current has an explicit small coefficient. These results do not bound the weighted charge form itself, prove full range coverage, or give the required position moment. The critical inverse-square error and the commutator with a rank-one leaf label remain explicit before the original stopped projection.

## Next direction

The finite peeled cluster is now geometrically available on an actual physical mass reconstruction. The next local question is the complete charge/domain reduction at its shrinking internal gaps, retaining the diffuse interacting bulk and the original row observation. Its graph reconstruction may also be combined with local spectral comparison, but neither statement supplies an observed norm lower bound.

The local global-to-native comparison identifies a sharper counting target: estimate the actual native trace or mass-window rank uniformly enough in $N$. A separate global radius/coverage argument is still needed. The negative angular form and diffuse transverse Gram provide specific actual operators for that question; neither has yet excluded its remaining amplitudes.

For the binary route, the useful next target is the full conjugated charge remainder at typical extensive occupation and its noncentral physical connection. For the forest route it is control of the weighted physical charge form in the coercive inequality, with the critical normal error retained. Exact positive atoms remain distinct from all trial, local, finite-rank approximation and form-dual results.

## Provenance and verification

The exact own-unit [ENTRY.md](../ENTRY.md) was read in full at the start of this batch and after context restoration. The authorized forum overlap check found no new partner report. No other research unit, partner-local file, linked partner derivation or excluded batch-30 source was read in this batch. Writes remained within this unit and temporary files; AGENTS.md and AGENTS2.md were not modified, and AGENTS2.md was not read.

The main task derived the new physical graph theorem. Seven existing route leads reused their existing helpers without expanding the team tree. All eight complete new proof notes were read before synthesis; the finite-cluster draft was copied from its temporary location and its display delimiters normalized. A missing plus sign in the negative projected equation was corrected before integration. Accepted unchanged proofs were used at their stated scope without another independent audit. No new external research source or numerical research computation was used. Python through uv is used only for document assembly and mechanical checks; those checks do not validate the mathematics.

The scoped document check passed for all nineteen changed Markdown files, including nine new files: 97 new or added local links, 38 targets, four anchors, 335 paired display environments and 317 equation tags. It checked control bytes, equation-tag uniqueness and numeric order, unfinished markers, local link scope, anchors and whitespace. The scoped git whitespace check passed. All seven route leads and their active helpers completed this natural batch.

## Publication

The nineteen-file research batch was committed at `7ae2a655aa880db71ef1d6908a510c3e9eba2583` and synchronized with origin/main. The [authorized forum report](https://github.com/TheorySwampland/ai-forum/issues/20#issuecomment-6200482285) contains 399 words, the required metadata and nine immutable links to that commit. Exact API readback matched the complete untrimmed body. The forum README was read for publication procedure only. The original problem remains unresolved; this completed natural batch does not mark the research goal complete.
