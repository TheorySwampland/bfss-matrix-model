# Sparse root graph shift review

**Verdict: pass for the exact fixed-graph translation and the complete weighted form comparison.** Lacia independently checked the proposed shift, physical metric, derivative constants, translated operator, and all twenty-five numbered displays of [the sparse root graph shift](sparse-root-graph-shift.md). The [entry](../ENTRY.md), [problem](../input/problem.md), and [shift task](../msg/live-graph-shift-task18.md) were read. The calculation uses the established graph reference unchanged. The linked messages preserve its independent derivation and review records.

The translation does not identify that reference with independent fast oscillators. Actual matrix examples below show exactly why its surviving interactions matter, including on arbitrarily small positive caps. These are obstructions to specified dropping or exact-identification steps, not an impossibility theorem for a later capped heat comparison. Independent detailed checks are recorded in the [direct translation algebra](../msg/live-graph-shift-algebra-check18.md) and [surviving-interaction calculation](../msg/live-graph-shift-obstruction-check18.md).

## Shift sign and physical metric

For one ordered fast root let d=d_i−d_j be real, and use the two-form norm summing over I<J. The actual Hermitian commutator coefficient is

\[
T_dy=-i\,d\wedge y,\qquad
T_d^*=i\,\iota_d,\qquad
\iota_d(d\wedge y)=|d|^2y-d(d\cdot y).
\]

On a physical Hermitian root plane, both vector and two-form norms contain the same factor two from the two ordered color entries. Taking the real inner product therefore adds no factor to the adjoint. This verifies the real-coordinate normalization in assembled (3)–(4).

Writing L=F C_BB, the candidate s=iι_dL/|d|² is precisely T_d*L/|d|². It satisfies d·s=0 and T_ds=P_dL, with P_d=d∧ι_d/|d|². Opposite roots obey d_ji=−d_ij and L_ji=conj(L_ij), hence s_ji=conj(s_ij). Thus s is an actual Hermitian traceless fast tuple. The correct coordinate is Z=Y+s, and

\[
T_dY+L=T_dZ+L_\perp,
\qquad
|T_dY+L|^2=|T_dZ|^2+|L_\perp|^2.
\]

This identity holds even with longitudinal components present. It does not remove them. A nonzero three-color example with a diagonal distinguished coordinate in the independent algebra record verifies the sign directly.

## Sparse bound and weighted derivative

Let a_ik be the complex nine-vector of slow edge entries and s_i^A=Σ_k|a_ik|²≤σ². At a fast pair,

\[
L_{ij}=-i\sum_{k\in N(i)\cap N(j)}a_{ik}\wedge a_{kj}.
\]

The complex exterior inequality gives |L_ij|≤Σ_k|a_ik||a_kj|. Applying the row Cauchy inequality twice proves Σ_j|L_ij|≤Δσ². Cauchy over common neighbors first instead proves Σ_j|L_ij|²≤μσ²s_i^A≤μσ⁴. These are the actual row estimates needed for (7), not an inferred completely bounded entrywise multiplier bound.

The scalar nonnegative matrix with entries |a_ij| has operator norm at most √Δσ. It majorizes the vector entries of s through its square divided by r. Equivalently, a block Schur argument uses the same row and column sums. This gives ρ(s)≤Δσ²/r with no spatial factor. The squared entry-row bound in (8) follows separately from the second leakage-row estimate.

Differentiating the two slow factors in L produces two wedge terms per path. Their squared sum over ordered output roots is at most 4μΣ_i s_i^A s_i^H. Thus the physical off-diagonal derivative constant is 2√μσ/r. The diagonal derivative combines numerator and denominator into the single reflection

\[
D_ds[h]=\frac{i}{|d|^2}
\iota_{h-2d(d\cdot h)/|d|^2}L.
\]

Its root norm is at most |h||L|/|d|². Summing h_i−h_j with the symmetric squared-leakage weights gives 2√μσ²/r². Both calculations use the physical ordered-entry norm already, so no further realification factor occurs. They confirm (9)–(11), including the ordinary derivative's possible longitudinal component.

Multiplying the output by √ω_ij changes the root denominator from ω_ij to √ω_ij for the A derivative, and from ω_ij² to ω_ij³ᐟ² for the D derivative. The same proofs give squared constants 4μσ²/r and 4μσ⁴/r³. Cauchy–Schwarz in the two orthogonal physical input sectors yields exactly

\[
\|J\|^2\le4\mu(\sigma^2/r^2+\sigma^4/r^4),\qquad
\|\Omega^{1/2}J\|^2
\le4\mu(\sigma^2/r+\sigma^4/r^3).
\]

This independently verifies both constants in (12). It supplies the frequency weight needed below without an upper bound on the diagonal spread.

## Exact operator transport

For (Uf)(B,Z)=f(B,Z−s(B)), the real Jacobian is triangular with identity diagonal blocks. The exact conjugations are UP_YU*=P_Z and UP_BU*=P_B+J*P_Z. The plus sign follows by differentiating U*f(B,Y)=f(B,Y+s(B)). The coefficients commute with P_Z, while their B derivatives remain present when the slow square is expanded. No density drift is generated in the full flat coordinates.

The exact cap is ρ(Z−s(B))≤τ, and the mass is Nm²(|B|²+|Z−s|²)/2. A centered cap of radius τ+Δσ²/r is only a later enlargement. These establish (13)–(15) in their stated setting, and do not supply a physical quotient measure or a moving normal frame.

The original retained coefficient is C_r=C_BB+S C_YY+F C_BY. Substitution gives exactly

\[
S C_r=S C_{BB}+S C_{(Z-s)(Z-s)},
\qquad
F C_r=C_{DZ}+F C_{AZ}+L_\perp-F C_{As}.
\]

The paired half-Yukawa remains F_SF(B)/2, while the other fermionic multiplication is evaluated at Z−s(B). These facts verify every term in (16)–(18). In particular, the inner product of L_perp with C_DZ vanishes, but its inner product with F C_A,(Z−s) need not vanish or have a fixed sign.

## Complete supercharge check

The complete transformed supercharge is Q_flat+E, with E_α=N⁻¹ᐟ²Σ_i c_αi(J*P_Z)_i and Q_flat retaining every slow and fast derivative. Its flat reference is defined by the actual summed square, so it is positive independently of any asserted separation into bosonic and fermionic pieces.

For any quadratic two-form coefficient W, the traced mixed first-order coefficient vanishes by the one-gamma/two-gamma trace. The remaining fermion term is −iΣ_αi c_αi∂_iW/(16√N). Applying the chain rule to W(B,Z−s(B)) subtracts J_ji∂_Z_jW in the slow derivative and therefore adds

\[
\Xi=\frac{i}{16\sqrt N}
\sum_{\alpha,i\ \mathrm{slow},j\ \mathrm{fast}}
c_{\alpha i}J_{ji}\partial_{Z_j}\widetilde W_{{\rm r},\alpha}.
\]

This verifies the sign, factor, and complete derivative content of (20). The term is Hermitian after the spin contraction. Its gamma product can have a three-gamma part; it cannot be replaced without proof by an ordinary one-gamma Yukawa operator.

The operators (J*P_Z)_i commute with each other, since their coefficients depend only on B. The CAR and Σ_αTr(Γ^IΓ^J)=16δ_IJ give Σ_αE_α²/16=|J*P_Z|²/(2N), exactly as in (21). The weighted derivative estimate is equivalent to JJ*≤c_ω²Ω⁻¹. Because Ω depends only on B, it commutes with the fast derivatives, giving T_J≤c_ω²T_Ω⁻¹ as a quadratic form.

The vector-square inequality applied to Q_flat+E yields (22) with θ/(1−θ), keeping the same θ on every term of the complete positive reference. Multiplication by θ₀ and addition of the original graph allowance give precisely θ₀θ₁/(1−θ₁) in (23), with the full physical mass coefficient unchanged. This is not a bare kinetic estimate followed by an unjustified reduction of a signed Yukawa term.

The core identities pass. Unitary conjugation transports the closure of the actual original supercharge column. The comparison (22) is correctly restricted to the common form domain of its displayed weighted kinetic term; no separate domination of that kinetic form by H_flat alone is inferred. The source also gives a valid extension of (23), conditional on an actual admissible physical Dirichlet domain satisfying the hypotheses, at fixed N and m>0: the established confinement bound controls the original kinetic form, whose exact translate contains T_Z as a nonnegative summand. The original graph comparison controls the translated Q_r column. Since Q_flat=UQ_rU*−E and q_E≤c_0²q_T_Z, the same massive form norm controls the new column and T_Ω⁻¹. Core approximation therefore passes to that physical closure. This does not construct a nonempty invariant cap or a moving chart, and does not supply uniform domain equivalence as m tends to zero.

## Perpendicular leakage counterexample

Here is an actual capped example showing why the remaining terms cannot be dropped by the isolated completion. Use N=4 and

\[
D_1=\frac s2\operatorname{diag}(-1,1,3,-3),\qquad
D_I=0\ (I\ne1),\qquad s<R<2s.
\]

The threshold slow graph is the path 4–1–2–3. With H_ij=E_ij+E_ji and A_ij=E_ij−E_ji, set

\[
A_2=a(H_{12}+H_{14}),\qquad A_3=bH_{23},
\qquad Y_3=-bH_{34}.
\]

The only leakage and mixed fast-curvature output are

\[
L_{23}=-iabA_{13},\qquad
(F C_{AY})_{23}=+iabA_{13}=-L_{23}.
\]

All this leakage is perpendicular to the diagonal curl, so s(B)=0 and Z=Y at the point. Yet

\[
\|C_{DY}+F C_{AY}+L_\perp\|^2=18s^2b^2,
\qquad
\|C_{DY}+F C_{AY}\|^2=18s^2b^2+2a^2b^2.
\]

Dropping the leakage from the full fast square would increase the potential by Na²b². The slow vertex weights are (2a²,a²+b²,b²,a²), and the fast Gram matrix is b²(E_33+E_44). Nonzero a,b can satisfy arbitrary positive caps. This proves failure of that dropping step even on small capped regions. It does not exclude paying its quantified scalar deficit or retaining the interference.

## Fast curl and slow-output square

A second four-color example keeps X_1 exactly diagonal and all fast vectors transverse. Put D=s diag(−3/2,−1/2,1/2,3/2), choose R/2<√2s<R, and take

\[
B_1=D,\qquad B_2=D+aH_{12},\qquad
Y_3=bH_{24}+cH_{14}.
\]

The actual diagonal tuple is (D,D,0,…,0), so the threshold graph is 1–2–3–4. Here L=s(B)=0, but the retained potential is

\[
V_r=N\bigl[s^2a^2+(8s^2+a^2)b^2
+(18s^2+a^2)c^2-10asbc\bigr].
\]

Subtracting the slow potential and the diagonal fast harmonic leaves N[a²(b²+c²)−10asbc]. At b=c=t/√2 it is Nt²(a²−5as)<0 for 0<a<5s. The exact caps are a²≤σ² and b²+c²≤τ², so this also occurs at arbitrarily small positive caps. Its fast quadratic matrix is nevertheless positive, with eigenvalues 13s²+a²±5s√(s²+a²). It exhibits changed frequencies and mixing, not a negative Hessian. A further slow-dependent diagonalization would have its own connection.

For the slow-output square, use the three-color path with D_1=diag(−s,0,s), and put

\[
U=H_{12}+H_{23},\quad V=i(A_{12}+A_{23}),
\quad F=iA_{13},\quad G=H_{13},
\]
\[
B_2=aU,\qquad B_3=bV,\qquad
Y_2=yF,\qquad Y_3=zG.
\]

Again L=s(B)=F C_AY=0, while the retained potential is exactly

\[
V_r=2Ns^2(a^2+b^2)+4Ns^2(y^2+z^2)
+4N(yz-ab)^2.
\]

The slow-output curvature contributes a genuine quartic fast interaction and the signed quadratic term −8Nab yz. The caps are 2(a²+b²)≤σ² and y²+z²≤τ². A negative Hessian occurs only if |ab|>s², which requires σ²>4s²; this is excluded in the fixed-small-cap, sufficiently-large-gap regime. The exact interaction remains there nonetheless, with capped negative allowance at most Nσ²τ² in this example. The independent record also gives a nonzero-shift example where a slow-dependent fast quadratic coefficient survives after the leakage is fully translated away.

All examples are actual traceless Hermitian matrices with the physical N/2 commutator normalization. Their matrix algebra has a second independent check and an exact symbolic readback. They exclude an exact unchanged diagonal-oscillator identification by this translation alone. They do not prove the absence of a useful further squeeze or an interacting heat estimate.

## Conditional occupation and final scope

For r>1 and θ₁=1−r⁻¹ᐟ², the coefficient in (23) is bounded by the displayed (24), since θ₀θ₁/(1−θ₁)≤√r. In (25), the annihilator must have the dimensionless normalization

\[
a_j=\frac{\sqrt{N\omega_j}\,Z_j+iP_j/\sqrt{N\omega_j}}{\sqrt2}.
\]

Then P_j²/(2Nω_j)≤a_j* a_j+1/2 is the exact oscillator energy inequality. Thus an independently proved occupation bound on these same modes would charge only the stated O(N²/√r) scalar cost when μ,σ stay bounded. A lower gap alone would not justify multiplying the unweighted derivative estimate by an unrestricted largest frequency; the weighted bound (12) correctly avoids that issue.

The response expressly leaves the occupation domination, interacting reference heat trace, longitudinal Gauss reduction, and physical moving chart unproved. That qualification is necessary. Ordinary derivatives of the transverse shift may have longitudinal components, and every original Gauss generator is conjugated by the same U. The shift does not create a graph gauge algebra, remove its chain-rule fermion, or turn the transported cap into a centered product domain.

Three formatting clarifications sent during review have been incorporated: the slow/fast subscripts of (19)–(20) contain no control characters, the dimensionless annihilator in (25) is explicit, and the chosen θ₁ is stated with r>1. The response's annihilator differs from the one displayed here only by the harmless phase −i and has the same number operator. These changes do not alter the checked algebra. The valid endpoint is precisely the exact transport and complete form comparison (23), with the surviving interactions above and no asserted heat or thermal theorem.
