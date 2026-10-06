# Sparse root graph form review

**Verdict: pass for the fixed-graph, capped form comparison.** Lacia independently checked all twenty-six numbered displays of [the sparse root graph form](sparse-root-graph-form.md), including the final leakage-retaining reference, both transcribed matrix witnesses, and its original-Gauss and frozen-versus-moving scope. The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The [supercharge derivation](../msg/live-graph-supercharge18.md) supplies a separately checked algebraic derivation, while the [actual obstruction](../msg/live-graph-obstruction18.md) and its independent records check the uncapped limitation. A delegated second check independently passed the path factors and full Clifford normalization. The two initial wording clarifications recorded below have been incorporated. Earlier canonical sources and status files remain unchanged.

## Positive square

The parity projection in (3) is symmetric in the three color labels, so both tensors remain totally antisymmetric. For any real antisymmetric tensor, the traced kinetic and multiplication squares need no Jacobi identity. The multiplication coefficient commutes with itself, and the CAR first reduce its square to the Euclidean coefficient norm; the spin trace then gives the displayed quartic. The mixed first-order term vanishes by the trace of one gamma with a two-gamma product. Differentiating the coefficient supplies the stated Yukawa term. This verifies (5)–(6), with cross-potential coefficient N and complete odd-Yukawa coefficient one.

The polynomial in λ is nonnegative for every core vector, including vectors entangled with all fermion and spectator factors. Its discriminant therefore gives |〈R+F_o〉|≤2√(q_e〈V_o〉). Applying Young's inequality with coefficient 1−θ gives precisely θ/(1−θ) in (7). The physical mass term keeps coefficient one. No sign condition on a separated Yukawa expectation is used.

The positive form is the closure of the full polynomial first-order supercharge column. On a specified Dirichlet cap, V_o is bounded multiplication. The discriminant then bounds the mixed form relatively to q_e. Conversely, Q_e=Q−W_o gives q_e≤2q_H+2〈V_o〉, which supplies the reverse graph-form control needed for completion. Thus the core comparison extends to the stated form closure. This does not establish a moving projection or a new singlet-preserving Hamiltonian.

## Root and cap bound

Equations (8)–(9) have the correct output parity. Diagonal commutation preserves every root plane, so the error indeed contains no diagonal spread. The slow leakage has exactly the common-neighbor paths counted in (2). Summing the complex exterior-product estimate over both root orientations gives (11), with no missing factor two.

For (12), each ordered slow output has at most 2Δ mixed paths. After Cauchy–Schwarz, the two path orientations sum separately to Σ_i s_i^A s_i^Y. Their combined coefficient is therefore 4Δ. The diagonal mixed output vanishes because a given root cannot be both slow and fast.

The full Gram cap implies both s_i^Y≤τ² and Tr Σ_IY_I²≤Nτ². The commutator square bound in (14) is valid without commutation. The slow and fast output components of C_o are Hilbert–Schmidt orthogonal; only the two terms within its fast-output component need a Young parameter. Multiplying these bounds by the physical N/2 gives exactly (15), including all three coefficients. The remaining μσ⁴ term is correctly identified as nonvanishing when only the fast cap shrinks.

## Projected and Clifford check

In (16), the kinetic part differentiates only a slow color. Exactly one of the two equal mixed-color contributions to the complete physical Yukawa therefore remains. This gives λF_SF/2, not λF_SF. Its discriminant is |〈F_SF〉|≤4√(q_proj〈V_leak〉), and the Young remainder 4/ε in (18) is correct. The projected Hamiltonian is positive even though its tensor need not satisfy Jacobi; it is correctly not identified with a canonical child.

For (19), each normalized root-plane entry is (c_1±ic_2)/√2. With {c_i,c_j}=δ_ij it is a single normalized CAR operator of norm one. The operator-valued matrix has at most Δ such entries in each row and column, so Schur's bound is Δ. The Cartan covariance identity Σ_a(t^a_ii)²=1−1/N and the CAR make each diagonal entry square to (1−1/N)I/2. The sum of these two bounds is exactly (19). No false identification of the projected colors as a Lie representation occurs. The same separate bounds apply to left and right actions, so their difference costs at most twice the displayed constant.

## Leakage-retaining extension

The final equations (21)–(23) pass independently. The actual physical cubic column decomposes exactly as Q=Q_r+W_err, because adding L=F C_BB to the even column leaves precisely S C_BY+F C_YY. The latter outputs are orthogonal, so no Young splitting parameter or slow-leakage allowance remains: V_err≤N²(2Δσ²τ²+τ⁴).

In (22), the multiplication square adds V_leak and the cross term N〈L,F C_BY〉 with exactly that order and coefficient. Differentiating W_L with the full kinetic column still differentiates only slow input coordinates, since L depends only on B. Its Yukawa contribution is consequently one half of F_SF, exactly as in (16). The displayed H_r is therefore the genuine positive sum of squared supercharges even though its individually written summands have no fixed sign.

For Q_r+λW_err, the same all-state quadratic discriminant applies directly; it does not require the new column to arise from a Lie algebra or a tensor satisfying Jacobi. It gives precisely θ/(1−θ) times V_err. This verifies (23) and the complete mass coefficient. The cap also bounds the W_err column in norm, so Q_r=Q−W_err supplies the corresponding form-closure control.

With τ²=L²/R and θ=1−R⁻¹ᐟ², θ/(1−θ)=√R−1≤√R. Multiplying the two terms in the scalar bound yields 2Δσ²L²/R¹ᐟ²+L⁴/R³ᐟ², as claimed. This is uniform only for a family with the displayed amplitude and degree parameters bounded. It supplies neither a fast spectral gap nor a reference trace estimate.

The cross term N〈L,F C_BY〉 is quartic in the full bosonic coordinates, linear in Y and cubic in B. Describing its B-dependent coefficient as a cubic source is consistent; it should not be mistaken for a degree-three interaction of the full coordinates. Retaining this signed term and its paired Yukawa is essential: separate positivity or an additive child/oscillator identification would contradict the actual cancellation witness.

The final direct square-remainder identity also passes: H_N−θH_r+θV_err/(1−θ)=(1−θ)Σ_α(Q_r,α+W_err,α/(1−θ))²/16. Its expansion gives the unchanged cross term and the required V_err coefficient 1/(1−θ). This identity is on the full differential core. The added warning that fast derivatives of W_err can remain nonzero at Y=0 is necessary and correct; vanishing of its multiplication coefficient at one submanifold does not justify freezing those derivatives.

## Final witness and multiplicity transcription

Equations (24)–(25) exactly reproduce the independently checked zero-diagonal commuting matrices and the physical N/2 normalization. Both the background distances and the graph remain fixed while the amplitude t grows. The t⁴ deficit is −4Nθt⁴, with precisely the stated quadratic remainder. Its physical singlet extension is correctly attributed to the separate tube construction, which retains orbital kinetic energy and the full invariant Fock vacuum.

Equation (26) exactly reproduces the fixed-fast family. Its fast Gram matrix is b² diag(1,0,1)≤b²I; the actual adjacent distances are √(s²+b²), and the endpoint distance remains 2s. The necessary pointwise retention bound θ≤s²/(s²+b²) and coefficient-one failure are therefore correctly stated. The source does not substitute this weaker quadratic pointwise example for the separately proved t⁴ physical form obstruction.

The new full-Fock multiplicity sentence agrees with the [fermion calculation](../msg/live-graph-fermion18.md). For the endpoint edge 12 of a path with N≥3, there are N−3 third vertices whose incident root pairs are both fast. Each supplies two real color skew blocks of frequency |s|/√2; the sixteen spin copies have total quadratic-fermion norm 8√2|s|. Disjoint blocks commute and admit simultaneous extremal occupations, giving exactly 8√2(N−3)|s|. This does not contradict the bounded-degree fundamental-matrix estimate (19): it concerns the norm of the entire quadratic operator on the full Clifford module. Retaining this term coherently, as the response does, avoids falsely replacing its multiplicity by Δ.

## Wording and physical scope

The sentence after (8) now refers specifically to a **two-block decomposition**. For two blocks, the slow/fast sign is a Lie algebra involution and every odd triple vanishes. For three or more blocks, three fast roots around a color triangle can have a nonzero structure constant. The earlier overly broad wording was corrected during review.

Only the graph projection is frozen. The diagonal D in (1) remains the actual dynamical diagonal coordinate in the full-flat identity; the final response explicitly uses a separate reference commuting D⁰ to choose the fixed graph initially. Treating D itself as frozen would contradict the complete kinetic sum in (4). The final wording preserves every diagonal kinetic direction.

The unchanged physical Gauss generator in (20) is correct. The graph forms need not preserve the physical invariant subspace, and the response does not assert otherwise. An expectation inequality before restriction can be tested on singlets, but this alone neither supplies a nonempty invariant cap nor constructs an equivariant moving-frame domain. The stated chart, derivative, graph-transition, reference-trace, and coverage gaps remain genuine.

The uncapped obstruction is compatible with the result: it excludes a different comparison retaining an ordinary positive slow quartic with graph-only scalar error. The capped interacting reference instead keeps specific slow/fast cancellations internally. The fixed-fast coefficient constraint in the obstruction note is explicitly pointwise; its physical all-state conclusion is separately justified using the stronger quartic family. The assembled response is a valid new fixed-graph form result and makes no unwarranted heat or thermal claim.
