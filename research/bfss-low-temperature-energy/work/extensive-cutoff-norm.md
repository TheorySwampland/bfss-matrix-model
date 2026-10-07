# Extensive cutoff norm

This canonical note preserves the mathematics of the [frozen source](../msg/rank-amplification19.md); promotion changes its title, links, and provenance only.

The complete entry, problem, planar variational route, cutoff rank comparison, planar existence, tensor color amplification, correlated color amplification, and singlet moment entropy notes were read. The previously established product and exact-marginal amplification failures are not repeated here. This note proves a different limitation of a direct symmetric-tensor mean-field route: the actual full-singlet BFSS Hamiltonian compressed to the extensive oscillator window has operator norm of order at least \(N^3\), for every fixed positive window parameter. This is a physical singlet witness, not a crude ambient upper estimate.

The result does not concern the Gibbs expectation or disprove a pressure limit. It separates the available oscillator compression theorem from a stronger uniform operator-norm approximation that would be needed to directly apply a bounded Hamiltonian-density mean-field construction.

All seventeen numbered equations, singlet support, and the weighted cutoff limit pass the [independent review](extensive-cutoff-norm-review.md). That review supplies explicit Haar-cap and Poisson-tail estimates for the abbreviated bounds below.

## Statement

Fix \(K>0\) and \(m>0\). Let \(P_{N,K}\) be the exact singlet projection onto \(Q_N\le KN^2\), as in the planar variational route, and let \(H^{(K)}_{N,m}=P_{N,K}H_{N,m}P_{N,K}\). There are physical unit vectors \(u_N\in\operatorname{Ran}P_{N,K}\) such that

\[
\langle u_N,H_{N,m}u_N\rangle
\ge \frac{K^2}{16}N^3
\qquad\text{for all sufficiently large }N.
\tag{1}
\]

Consequently

\[
\liminf_{N\to\infty}N^{-3}\|H^{(K)}_{N,m}\|
\ge K^2/16>0.
\tag{2}
\]

The numerical constant is deliberately loose. The already established bound \(\|H^{(K)}_{N,m}\|\le C_{m,K}N^3\) then gives the correct norm order, even after singlet restriction. No fermionic path-weight representation is used.

## Coherent orbit

Let \(D=9(N^2-1)\), write \(x\) for all real bosonic coefficients, and let

\[
\phi_A(x)=(N/\pi)^{D/4}
\exp[-N\|x-A\|^2/2]
\tag{3}
\]

be the real displaced frequency-one oscillator vacuum. Fix \(0<\kappa<K\), put \(a^2=\kappa N\), and use the normalized Pauli matrices in a fixed two-dimensional color subspace:

\[
A_1=a\sigma_1/\sqrt2,\qquad
A_2=a\sigma_2/\sqrt2,\qquad A_I=0\ (I\ge3).
\tag{4}
\]

They are embedded as traceless \(N\times N\) matrices. Thus

\[
\|A\|^2=2a^2,\qquad
\|[A_1,A_2]\|_{\mathrm{HS}}^2=2a^4,\qquad
V_N(A)=Na^4=\kappa^2N^3.
\tag{5}
\]

The total oscillator occupation in \(\phi_A\) has the Poisson distribution with mean

\[
\mu_N=\frac N2\|A\|^2=\kappa N^2.
\tag{6}
\]

Let \(P_s^{\mathrm b}\) be the bosonic gauge projection. The scalar center of \(U(N)\) acts trivially, so Haar integration over \(U(N)\) and \(SU(N)\) gives the same projection. The real Gaussian overlap is

\[
\langle\phi_A,\phi_B\rangle
=\exp[-N\|A-B\|^2/4].
\]

Therefore

\[
w_N:=\|P_s^{\mathrm b}\phi_A\|^2
=\int_{U(N)}
\exp[-N\|A-UAU^*\|^2/4]\,dU>0.
\tag{7}
\]

There is a constant \(C_\kappa\), independent of rank, such that

\[
w_N\ge\exp[-C_\kappa N\log(N+1)].
\tag{8}
\]

Only the first two Haar columns matter. If both \(Ue_j\) lie within \(1/N\) of \(e_j\), \(j=1,2\), then expanding the rank-two matrices in these columns gives

\[
\|A-UAU^*\|\le C a/N,
\]

and the integrand in (7) is at least \(e^{-C\kappa}\). The probability of this two-column event is at least \(e^{-C N\log(N+1)}\). An elementary proof uses the first two independent standard complex Gaussian columns before Gram–Schmidt. Demand that these Gaussian columns lie in balls of radius \(c/N\) around \(e_1,e_2\), respectively, with a fixed sufficiently small \(c>0\). Gram–Schmidt then produces the required Haar-column event. Each Gaussian-ball probability is bounded below by

\[
e^{-2}(c/N)^{2N}/N!
\]

after reducing \(c\) if needed. Squaring and using \(N!\le N^N\) proves the stated bound. This verifies (8) without a fixed-rank asymptotic Haar formula.

## Quartic expectation

Set \(\psi_N=P_s^{\mathrm b}\phi_A/\sqrt{w_N}\). For two real centers, their normalized wavefunction product is a Gaussian probability density with mean \(C=(A+B)/2\) and covariance \(1/(2N)\) in every real coordinate. Hence

\[
\frac{\langle\phi_A,V_N\phi_B\rangle}
{\langle\phi_A,\phi_B\rangle}
=\mathbb E V_N(C+Z)\ge V_N(C).
\tag{9}
\]

To check the last sign, expand

\[
[C_I+Z_I,C_J+Z_J]
=[C_I,C_J]+[C_I,Z_J]+[Z_I,C_J]+[Z_I,Z_J].
\]

The constant–linear and linear–quadratic cross expectations vanish by centered Gaussian parity. The constant–quadratic term vanishes because \(\mathbb E[Z_I,Z_J]=0\) for \(I\ne J\). What remains is the constant norm square plus two nonnegative mean squares. This proves (9) for the complete quartic sum.

For \(B=UAU^*\), suppose \(\|A-B\|\le a/4\). Write \(C=A+E\), so \(\|E\|\le a/8\). The elementary Hilbert–Schmidt commutator inequality \(\|[L,M]\|_{\mathrm{HS}}\le2\|L\|_{\mathrm{HS}}\|M\|_{\mathrm{HS}}\) gives

\[
\begin{aligned}
\|[C_1,C_2]-[A_1,A_2]\|_{\mathrm{HS}}
&\le2a(\|E_1\|+\|E_2\|)+2\|E_1\|\|E_2\|\\
&\le2\sqrt2 a\|E\|+\|E\|^2
\le(\sqrt2/4+1/64)a^2.
\end{aligned}
\]

Since \(\sqrt2-\sqrt2/4-1/64>1\), this implies

\[
V_N(C)\ge\frac N2\|[C_1,C_2]\|_{\mathrm{HS}}^2
\ge\frac{Na^4}{2}.
\tag{10}
\]

The probability of the complement under the normalized positive overlap weight in (7) is at most

\[
\frac{e^{-Na^2/64}}{w_N}
\le\exp[-\kappa N^2/64+C_\kappa N\log(N+1)]
=o(1).
\tag{11}
\]

The exact relation \(\langle\psi_N,V_N\psi_N\rangle=\langle\phi_A,V_NP_s^{\mathrm b}\phi_A\rangle/w_N\), followed by (9)–(11), proves

\[
\langle\psi_N,V_N\psi_N\rangle
\ge\frac{\kappa^2}{2}N^3(1-o(1)).
\tag{12}
\]

Only the positive overlap of real bosonic Gaussians is used here. This is unrelated to positivity of a fermionic thermal integrand.

## Exact occupation cutoff

Let \(P_L=\mathbf1_{\{Q_N\le L\}}\) on the bosonic space, with \(L=\lfloor KN^2\rfloor\). Gauge projection commutes with \(Q_N\). Poisson Chernoff bounds applied to (6), for fixed \(\kappa<K\), give

\[
\|(1-P_L)\psi_N\|^2
\le w_N^{-1}\mathbb P\{\operatorname{Pois}(\kappa N^2)>KN^2\}
\le\exp[-c_{K,\kappa}N^2+C_\kappa N\log(N+1)].
\tag{13}
\]

The same exponential bound, multiplied by a fixed polynomial in rank, holds with a fixed polynomial weight in \(Q_N\). For completeness, the occupation-block creation and annihilation bounds give the full-vector estimate

\[
\|r^4\eta\|
\le\frac C{N^2}\|(Q_N+D+4)^2\eta\|,
\qquad
\|V_N\eta\|
\le\frac C N\|(Q_N+D+4)^2\eta\|.
\tag{14}
\]

The first follows by applying twice \(r^2=(B+B^\dagger+2Q_N+D)/(2N)\), where \(B=\sum_Aa_A^2\), and using its occupation changes of at most two. The second uses the pointwise inequality \(0\le V_N\le Nr^4\). In particular this is a weighted-vector bound; it does not improperly square a form inequality.

Put \(\eta_N=(1-P_L)\psi_N\). Projection commutation, (8), and the polynomially weighted Poisson tail imply

\[
\|V_N\eta_N\|=o(1),\qquad \|\eta_N\|=o(1).
\tag{15}
\]

For example the square of the weighted norm before division by \(w_N\) is bounded by \(\mathbb E[(J+D+4)^4\mathbf1_{\{J>L\}}]\), where \(J\) is Poisson of mean \(\kappa N^2\). This is polynomial in \(N\) times \(e^{-cN^2}\). There is no dependence on an unproved oscillator-tail bound for the Gibbs state.

The difference between the quartic expectations in \(\psi_N\) and the unnormalized \(P_L\psi_N\) is bounded in absolute value by

\[
2\|V_N\eta_N\|+\|\eta_N\|\|V_N\eta_N\|=o(1).
\]

Normalize \(P_L\psi_N\) to obtain \(\widetilde\psi_N\). Its norm before normalization tends to one, and positivity of \(V_N\) ensures that this normalization cannot reduce its quartic expectation. Thus (12) survives this exact cutoff.

Finally tensor \(\widetilde\psi_N\) with the invariant exterior fermion vacuum. The resulting vector \(u_N\) is a full physical singlet and belongs to the exact oscillator window. Its Yukawa expectation is zero: the constant vacuum fermion covariance is diagonal in color, and the color structure constant is antisymmetric. Both the kinetic and regulator terms are nonnegative. Therefore

\[
\langle u_N,H_{N,m}u_N\rangle
\ge\frac{\kappa^2}{2}N^3(1-o(1)).
\tag{16}
\]

Choosing \(\kappa=K/2\) and allowing a factor two for the eventual error proves (1).

## Mean-field boundary

At canonical oscillator scaling \(Y_I=\sqrt N X_I\), \(\Pi_I=P_I/\sqrt N\), the exact Hamiltonian is

\[
H_{N,m}
=\frac12\sum_I\operatorname{Tr}\Pi_I^2
+\frac{m^2}{2}\sum_I\operatorname{Tr}Y_I^2
-\frac1{4N}\sum_{I,J}\operatorname{Tr}[Y_I,Y_J]^2
-\frac1{2\sqrt N}\sum_{I,\alpha,\beta}
\operatorname{Tr}\psi_\alpha\Gamma^I_{\alpha\beta}[Y_I,\psi_\beta].
\tag{17}
\]

There are order \(N^2\) oscillator/color sites. A symmetric-tensor mean-field Hamiltonian built from fixed bounded few-site observables and their normalized symmetrizations has \(\|H_N\|=O(N^2)\). Equations (1)–(2) rule out placing the present compressed Hamiltonian in that class simply by invoking its finite dimension or its occupation cutoff. The quadratic cutoff controls the sum of occupations, but permits a coherent configuration with \(O(N^2)\) occupation concentrated in a low-rank noncommuting color block, whose quartic energy is \(O(N^3)\).

There is a separate symmetry issue: permutation of color vertices acts simultaneously on matrix row and column indices, preserving which matrix entries share a vertex; it is not arbitrary exchangeability of \(N^2\) oscillator sites. Neither gauge invariance nor vertex-permutation invariance supplies the latter hypothesis. No claim is made that every quantum exchangeability theorem requires bounded local observables or full site exchangeability; any alternative must state and verify its different hypotheses.

A thermal spectral cutoff, an energy-sensitive norm, or a controlled entropy recovery theorem could bypass this witness. The witness has high energy and is not asserted to have significant Gibbs weight. It gives no lower bound on the Gibbs mass of the high-energy portion and no obstruction to the uniform oscillator approximation of pressure already proved. The separate scalar rank criteria are recorded in [rank amplification criterion](singlet-rank-continuity.md).
