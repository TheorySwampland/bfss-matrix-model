# Corner dilation slack review

All twenty-two equations and the unnumbered domain and scope arguments of [Corner dilation slack](corner-dilation-slack.md) pass this independent audit. The complete source, including its repaired prose, and the full [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The imported corner coefficients and quartic positivity, the fixed-mass Gibbs moment argument, the countable-sector finiteness argument, and [Gibbs corner entropy gap](gibbs-corner-entropy-gap.md) equations (25)–(28), especially its exact defect (27), were checked.

The source proves a quantitative lower bound on an actual corner's sector relative entropy and improves the comparison that discards that entropy. The complete retained rank defect is unchanged. The all-ratio quadratic gain estimate does not control the remaining joint defect or any of the requested thermal limits.

## State and domain

Source (1)–(4) preserve the prescribed Hamiltonian normalization. The exact corner factors are \(\alpha\) for kinetic and mass expectations, \(\alpha\sqrt{x}\) for Yukawa, and \(\alpha[xV+(1-x)W]\) for quartic. The additional scalar dilation contributes respectively \(r^{-2},r^2,r,r^4\). This recovers \(q_x\) with all bosonic and fermionic corner modes retained.

The imported nonnegative quartic \(W_N\) is well defined for every case here, because \(N>n\ge2\) implies \(N\ge3\). No rank-\(n\) observable \(W_n\) is needed, so the rank-three restriction of the closed interaction-family theorem need not be imposed on the corner.

The actual Gibbs state has finite kinetic, quartic, mass, and fourth-radius expectations at fixed positive mass. The fourth-radius bound controls \(W\), and the linear fermion bound controls \(|F|\), giving source (3) with a rank-independent \(C_{m,I}\). The scalar and parity variational arguments are legitimate on the common positive-mass form domain and prove the virial identity and \(F\le0\). Neither step differentiates an unbounded operator commutator.

Scalar dilation preserves that form domain and is a unitary commuting with \(SU(n)\). In the charge decomposition it acts on each multiplicity space, preserving charge probabilities, carrier dimensions, and multiplicity entropies. At every fixed positive scale the dilated corner still has finite form energy and entropy.

## Scalar certificate

The virial identity gives source (5) directly:

\[
q_x'(1)=-2T+4V_x+\sqrt{x}F+2\mathsf M
=(1-x)\left[4(W-V)-\frac{F}{1+\sqrt{x}}\right].
\]

The derivatives in (6) are exact. Since \(T,\mathsf M>0\), \(q_x'\) tends to opposite infinities at the two endpoints, while \(q_x''\ge2\mathsf M>0\). Thus the minimum in (7) is unique and occurs at a finite positive scale.

For source (9), dilate the physical rank-\(N\) source state by \(x^{1/6}\) and use positivity of its massless Hamiltonian. Multiplication of the resulting expectation by \(x^{1/3}\) gives \(T+xV+\sqrt{x}F\ge0\). Put \(B=-\sqrt{x}F\). Then

\[
0\le B\le T+xV\le T+V_x,\qquad
\mathcal J_x=-2T+4V_x+2\mathsf M-B.
\]

Consequently \(-3P_x\le\mathcal J_x\le4P_x\). This uses only source singlet positivity, without assuming charged-sector positivity.

On \(3/4\le r\le5/4\), the three positive coefficients of \(q_x''\) are at most

\[
6(4/3)^4=\frac{512}{27}<19,\qquad
12(5/4)^2=\frac{75}{4}<19,\qquad 2<19.
\]

Hence \(q_x''\le19P_x\). The trial scale in (10) lies in
\([15/19,22/19]\subset[3/4,5/4]\). Taylor's inequality gives the exact gain \(\mathcal J_x^2/(38P_x)\), proving the lower certificate in (8).

Global strong convexity gives

\[
q_x(r)\ge q_x(1)+\mathcal J_x(r-1)+\mathsf M(r-1)^2
\ge q_x(1)-\frac{\mathcal J_x^2}{4\mathsf M}.
\]

This proves (11) and the upper certificate. Strong monotonicity of \(q_x'\) also gives
\(|r_x-1|\le|\mathcal J_x|/(2\mathsf M)\). In particular, zero gain is equivalent to zero derivative at one. Every statement in (5)–(11) holds for the full range \(0<x<1\).

## Sector relative entropy

The countable charge decomposition in (12) requires no charge cutoff. Finite corner entropy gives finite charge-label entropy, mean carrier logarithm, and mean multiplicity entropy. A common lower bound for the ambient Hamiltonian, together with finite form energy, makes \(\sum_\lambda p_\lambda|E_\lambda(r)|\) finite. The two inequalities in (13) then control both parts of the partition-function logarithm. Thus each occupied sector Gibbs identity and its weighted sum are finite before rearrangement.

The dilation leaves the entropies and probabilities fixed, so only its energy changes in that identity:

\[
R_{\rm sec}(r)-R_{\rm sec}(1)
=\beta\alpha\,[q_x(r)-q_x(1)].
\]

Evaluating at the unique minimizer and using nonnegativity of relative entropy proves all three claims in source (14), including the lower bound with coefficient \(1/38\).

Source (15) agrees with the imported entropy-gap equation (27): the carrier term is \(2L_A/d_n\), the overlap term is \(-J_{\rm ov}/(\gamma d)\), and the multiplicity logarithm retains its representation-dimension denominator. The original global state and its overlap gaps do not change.

The cancellation in (16) uses the exact normalization

\[
\frac{\beta\alpha G_x}{d_n}=\frac{\beta G_x}{d}.
\]

The energy term decreases by the right-hand side; the negative sector-relative-entropy term increases by the same amount. Thus the complete \(\mathcal K_{N,n}\) is invariant, while dropping the remaining nonnegative \(R_{\rm sec}^*\) improves the older relaxed upper bound by \(\beta G_x/d\). The imported \(O_{m,I}(1/n)\) remainder is unchanged.

## Explicit scale

Solving the virial relations for the source expectations gives

\[
F=\frac23E-2V-\frac43\mathsf M,\qquad
T=V+\frac13E+\frac13\mathsf M.
\]

Substitution proves source (17). Its mass coefficient has the nonnegative decomposition

\[
\frac{r^{-2}+3r^2-4\sqrt{x}r}{3}
=\frac{(r-1)^2(3r^2+2r+1)}{3r^2}
+\frac43(1-\sqrt{x})r.
\]

The other three coefficients are also nonnegative. Minimizing the coefficient
\((r^{-2}+2\sqrt{x}r)/3\) gives \(x^{1/3}\) at \(r=x^{-1/6}\). Since \(E\ge0\), this proves the lower bound in (18). At the same scale, the coefficient of \(V\) vanishes, while the mass and \(W\) coefficients become \(x^{-1/3}-x^{1/3}\) and \(h x^{-2/3}\). This proves the upper bound in (18), including its favorable kinetic scaling.

For (19), \(V>0\) because the zero set of the nonzero nonnegative quartic polynomial has Lebesgue measure zero and cannot support a normalized bosonic density matrix. Therefore \(V_x>0\). The trial scale \((T/(2V_x))^{1/6}\) makes the kinetic-plus-quartic contribution

\[
\left(2^{1/3}+2^{-2/3}\right)T^{2/3}V_x^{1/3}
=\frac3{2^{2/3}}T^{2/3}V_x^{1/3}.
\]

Its mass and Yukawa contributions are exactly the other two terms in (19). Keeping the negative Yukawa term is valid and improves this explicit trial bound. The statement about cubic-root dependence holds with the other displayed moments fixed; it is not an additional assertion about how actual Gibbs moments vary.

## Uniform expansion

The full source has \(9d\) bosonic coordinates. Its oscillator lower bound at every frequency \(\omega>0\) is

\[
T+\frac{\omega^2}{m^2}\mathsf M\ge\frac{9d\omega}{2}.
\]

Optimizing this scalar quadratic inequality in \(\omega\) gives
\(T\mathsf M\ge81m^2d^2/16\). Since \(T\le Cd\), source (20) follows with the stated factor \(81/16\).

The nonnegative moment sum in (3) and the expression for \(\mathcal J_x\) give \(|\mathcal J_x|\le4Chd\). Combining this with (8) and (20) gives precisely

\[
G_x\le\frac{64C^3}{81m^2}h^2d,\qquad
|r_x-1|\le\frac{32C^2}{81m^2}h.
\]

No small-\(h\) condition enters this derivation, verifying (21) for every allowed rank ratio.

Finally,

\[
q_x(1)-E=h(W-V)-\frac{hF}{1+\sqrt{x}},
\qquad
V=\frac E3-\frac F2-\frac{2\mathsf M}{3}.
\]

Substitution and \(1-\sqrt{x}=h/(1+\sqrt{x})\) give the exact equality in (22) after subtracting \(G_x\). Its positive correction lies in \([0,(C/2)h^2d]\), while \(-G_x\) lies in
\([-64C^3h^2d/(81m^2),0]\). This proves both one-sided remainder bounds without an exchange of limits or a derivative in matrix rank.

The optimized scalar dilation therefore changes the energy defect only at quadratic order in the deleted fraction. The first-order coefficient remains \(W-E/3+2\mathsf M/3\); its sign is not determined here. All uniform constants are for fixed positive mass, and the source correctly leaves the remaining joint charge and overlap comparison, mass removal, and low-temperature coefficient open.
