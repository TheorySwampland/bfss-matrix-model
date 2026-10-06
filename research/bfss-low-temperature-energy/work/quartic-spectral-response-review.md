# Quartic spectral response review

The complete [spectral response](quartic-spectral-response.md) passes this independent review of all thirty-two numbered equations and the final unnumbered diagnostic and obstruction statements. The deterministic bridge, the fifth/seventh physical Ward identity, and the conditional implications are valid. The actual Gibbs bound \(\langle\operatorname{Tr}K_0^2\rangle=O(N^4)\) remains unproved, as the source states.

Lacia read the complete [entry](../ENTRY.md), [problem](../input/problem.md), [response task](../msg/quartic-response-task18.md), [physical separated pin](physical-separated-pin.md), [earlier moment response](../msg/single-trace-moment-response18.md), and [cubic stress proof](../msg/single-trace-stress-response18.md). The three new support notes were read in full: [Schatten estimate](../msg/quartic-spectral-response18-schatten.md), [general Ward derivation](../msg/quartic-spectral-response18-ward.md), and [hierarchy and obstruction](../msg/quartic-spectral-response18-obstruction.md). The upstream [Gaussian-orbit singlet construction](../msg/quartic-corner-spike18.md) was also reread in full when checking the phase argument. The Ward support was independently derived by this reviewer and subsequently passed a separate complete review, including its analytic passage; the main synthesis and the other two supports were audited separately here.

## Verdict by equation

| Main equation | Result | Decisive check |
| --- | --- | --- |
| (1) | PASS | Both deterministic constants follow from the pair estimate and Schatten Hölder. |
| (2)–(6) | PASS | The ordered-pair potential normalization, force sign, trace subtraction, and positive divided differences agree. |
| (7)–(13) | PASS | The noncommuting square is controlled by a trace argument; the constants are \(288\) and \(32\). |
| (14)–(17) | PASS | Complete regularized equivariant flows give the original physical Gibbs identity and a noncircular kinetic limit. |
| (18)–(21) | PASS | Traceless completeness gives every displayed correction coefficient and its stated sign and bound. |
| (22)–(24) | PASS | The full sixteen-Majorana current, midpoint estimate, and optimized Young constant retain an \(N^2\) remainder. |
| (25)–(30) | PASS | Every sufficient condition and the seventh-excess equivalence has the stated implication and rank power. |
| (31) | PASS | Existing mixed moments yield only \(N^{p+1}\) stress and force scales. |
| (32) | PASS | The two-event estimate uses the sixteenth radial moment and precisely the stated probability power. |

## Matrix normalization

For a single unordered pair, put \(C=[X,Y]\). Expanding the two ordered force terms in the anticommutator definition gives

\[
K_{IJ}=N(-C^2+XCY-YCX).
\]

This verifies the coefficient in main (7) directly. With \(D=iC\) and \(S=X^2+Y^2\), the inequalities \(-S\le D\le S\) yield, in an eigenbasis of \(D\),

\[
d_a^4\le d_a^2S_{aa}^2\le d_a^2(S^2)_{aa}.
\]

Summation and \(S^2\le2(X^4+Y^4)\) prove main (9). This does not square a Loewner inequality. Write \(u_X=\operatorname{Tr}(C^*CX^4)\) and define \(u_Y\) similarly. Hilbert–Schmidt Cauchy–Schwarz also gives

\[
\|XCY\|_{\rm HS}^2
\le\sqrt{u_Xu_Y}\le\frac{u_X+u_Y}{2},
\qquad
\|C^2\|_{\rm HS}^2\le2(u_X+u_Y).
\]

Here \(CC^*=C^*C\) because \(C\) is anti-Hermitian. The same bound applies to \(YCX\). The triangle inequality consequently gives \(\|K_{IJ}\|_{\rm HS}^2\le8N^2(u_X+u_Y)\), including the factor eight.

The exact fifth-power divided-difference identity in main (12) implies \(B_{5,IJ}\ge N(u_X+u_Y)\). Combining the 36 unordered pairs gives \(\operatorname{Tr}K^2\le288NB_5\). Each ordered trace word in \(B_5/N\) has six copies of one matrix and two of the other, so Schatten Hölder gives \(4a_I^{3/4}a_J^{1/4}\), where \(a_I=\operatorname{Tr}X_I^8\). Weighted Young over the eight other flavors yields \(B_5\le32NA_8\). Thus the full constant is \(288\cdot32=9216\).

The sharpness statement also checks. Nine equal-amplitude Hermitian Clifford generators on a sixteen-dimensional block give \(K_{IJ}=8Na^4I\) on that block and align all pair responses. They saturate both uncentered inequalities. Embedding the fixed block in rank \(N\) changes the centered response by the factor \(1-16/N\), so both constants remain optimal uniformly in rank. This is a statement about deterministic configurations, without an assigned Gibbs probability.

## Physical domain

The polynomial vector field itself need not generate a complete flow. The support proof correctly replaces it by

\[
h_{q,L}(t)=\int_0^t\frac{qs^{q-1}}{(1+s^2/L^2)^{(q-1)/2}}\,ds.
\]

At fixed rank and cutoff, this field and its required matrix derivatives are bounded or have at most linear growth. Its complete equivariant flow and Jacobian half-density preserve the full physical Hilbert space. The kinetic pullback is bounded in the kinetic form norm, radius growth is controlled, and the quartic commutator bound gives local two-sided comparison of the potential form. The linear fermion term is controlled by the radius. These estimates give a common physical form domain and permit differentiation of the actual Gibbs energy at fixed cutoff. Entropy is unchanged by this physical unitary variation.

The half-density contribution has the exact sign and coefficient \(-\Delta\operatorname{div}f/(4N)\). The third-derivative bound in the Ward support controls the regularized correction by a fixed-rank polynomial dominator independent of the cutoff. The radial Laplacian includes both the traceless diagonal projection and the two real off-diagonal directions for each eigenvalue pair. Its symmetry bound is valid at eigenvalue collisions as well.

The derivatives \(h'_{q,L}\) increase with the cutoff. Integrating them along each spectral segment proves monotonicity of \(h_{q,L}^{[1]}\), hence of the positive kinetic forms. The positive quartic response increases too. Existing radial and mixed moments dominate the remaining multiplication terms. The truncated stationary identity therefore bounds the kinetic expectations before removing the cutoff; monotone convergence establishes their finiteness. Dominated convergence for the other terms proves main (14) without assuming the sought weighted kinetic estimate.

No step uses cyclicity of an unbounded commutator, a charged-coordinate thermal trace, or a replacement of the complete fermionic singlet state. A separate full review of all twenty-six Ward-support equations, with two additional focused checks, passed this domain argument.

## Correction and fermion coefficient

The independent product-rule calculation starts from

\[
\operatorname{div}P_0X^q=\sum_{a+b=q-1}s_as_b-\frac qN s_{q-1}.
\]

Its second Laplacian is

\[
\Delta\operatorname{div}P_0X^q
=\frac{4q}{3}\sum_{a+b+c=q-3}s_as_bs_c
-\frac{2q(q-1)}N\sum_{a+b=q-3}s_as_b
+q(q-1)(q-2)\left(\frac13+\frac1{N^2}\right)s_{q-3}.
\]

Substitution of \(q=3,5,7\), followed by division by \(4N\) and the nine-flavor sum, gives main (20) exactly. In particular the seventh correction contains both \(A_4\) and \(\sum_I(\operatorname{Tr}X_I^2)^2\). All its coefficients are positive for \(N\ge2\). The two upper bounds in main (21) use different inequalities: the first uses the total \(R^4\), while the second uses the separate-flavor inequality \((\operatorname{Tr}X_I^2)^2\le N\operatorname{Tr}X_I^4\). The text explicitly preserves this distinction.

The full-CAR norm \(8\sum_{a<b}|y_a-y_b|\) makes trace subtraction harmless. Ordering eigenvalues yields weights \(w_a=2a-N-1\); their midpoint quadrature is bounded by \(N^{2p+1}/(2p+1)\). Optimizing the one-variable Young difference reproduces the full coefficient in main (24), including \(7^7/(\varepsilon^7m^{14})\) at the eighth moment. Every fixed positive mass is allowed; no mass-removal uniformity is claimed.

## Conditional implication

The sign in the stationary identity gives

\[
\langle\mathcal E_q\rangle
=Nm^2\langle A_{q+1}\rangle+\langle J_q\rangle+\langle Q_q\rangle,
\qquad \mathcal E_q=\mathcal T_q-B_q.
\]

This checks both directions of main (28). Since the already established \(\langle Q_7\rangle=O(N^3)\) suffices in the upper direction and \(Q_7\ge0\) suffices in the lower direction, \(\langle A_8\rangle=O(N^2)\) is equivalent to the stated upper bound \(\langle\mathcal E_7\rangle\le CN^3\). The source correctly does not require an absolute-value bound as its additional hypothesis.

For the fifth power, the bridge uses the positive force \(B_5\). A raw stress estimate \(\langle\mathcal T_5\rangle=O(N^3)\) controls it through main (25). The absorbable version in main (27) works by choosing \(\varepsilon<1-\theta\). An upper bound on \(\mathcal E_5\) alone only controls \(A_6\); the force has been subtracted. The added two-by-two diagnostic independently checks:

\[
R^2=2(N^{2/3}+N^{1/3}),\quad V=4N^2,\quad
A_6=2(N^2+N),\quad B_5=8(N^{10/3}+N^{8/3}).
\]

Thus the listed scalar scales do not bound \(B_5/N^3\). This position-space example does not assert a probability estimate for the actual thermal state.

If the additional hierarchy in main (30) held, the same absorption and division by \(N\) would recursively give \(A_4,A_6,A_8=O(N)\). The main text labels this as an unproved thermal hypothesis. Existing moments instead yield only \(B_{2p-1},\mathcal T_{2p-1}=O(N^{p+1})\), so the new bridge currently gives \(O(N^5)\) for the response.

For main (32), the small-norm event contributes at most \(L_0^6N\langle R^2\rangle=O(N^2)\). The remaining event contributes at most \(\langle R^{16}\rangle^{1/2}\Pr(\text{event})^{1/2}=O(N^4)O(N^{-2})\). The required spectral probability bound is additional information; the existing radial comparison does not provide it at the \(N^{1/6}\) threshold.

## Obstruction scope

The invariant-phase calculation is exact on the explicit smooth singlet vectors. For a real scalar amplitude \(a_N\), the cross term cancels in the real symmetric Jacobian quadratic form, while homogeneity gives \(X\cdot Df_q(X)X=qA_{q+1}\). Multiplication by \(e^{icNR^2}\) therefore changes the stress by precisely

\[
4c^2qN\langle A_{q+1}\rangle.
\]

The upstream Gaussian-orbit configuration has total squared radius \(4N+2\), including its second flavor. This verifies the coefficient in the obstruction note's posterior-score calculation. Direct differentiation of the phase gives the four displayed kinetic terms, all with norm \(O_c(N^2)\). Together with the unchanged multiplication moments, this proves \(\langle H^2\rangle=O_{c,m}(N^4)\), \(\langle V^2\rangle=O(N^4)\), and every fixed radial bound \(\langle R^{2j}\rangle=O_j(N^j)\).

The main note's final precision wording asserts exactly these bounds. It does not assert bounds for all powers of the Hamiltonian. The support also preserves the correct quantifiers: phase-dependent numerical energy constants are allowed, and these vectors need not satisfy the Gibbs stationary relation. They exclude the proposed stress absorption as a state-universal consequence of the listed rank exponents; they do not exclude a bound restricted to the actual Gibbs state or a smaller numerical energy budget.

## Preserved problem

The complete ordinary singlet trace, nine traceless matrices, sixteen adjoint Majoranas, and fixed positive mass remain unchanged. The new result consists of the deterministic response estimate and the justified higher Ward identities. The force, stress, eighth-moment, and spectral-tail gains remain explicitly open. No potential-pin factorization, full-sequence rank limit, mass-removal limit, or low-temperature coefficient is claimed. This canonical review preserves every displayed and inline mathematical block from the frozen [independent review](../msg/quartic-spectral-response18-review.md).
