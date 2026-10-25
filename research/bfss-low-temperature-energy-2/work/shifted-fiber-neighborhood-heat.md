# Shifted fiber neighborhood heat

A fixed-width neighborhood of a quantitatively covered shifted commutator fiber has an actual subgroup-equivariant Dirichlet heat bound. Each ordinary tube is controlled by the complete nonlinear supercharge comparison. An orbit-normalized ambient partition assembles the tubes with an extensive IMS loss and no orbit-volume denominator. The resulting logarithmic heat cost is \(Cn^2\) plus the logarithm of the quotient covering number.

For the bounded gapped fiber below, this gives
\(Cn^2+C(nr+n)\log(\mathrm e+D)\), where the fixed curvature has common defining-space support of dimension \(r\). The core width may grow with \(D\). The symmetry used is the subgroup \(SU(n-r)\) fixing that curvature; the theorem is not an original full-\(SU(n)\) singlet statement.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The analytic inputs are [nonlinear shifted core tube](nonlinear-shifted-core-tube.md) and [low-rank curvature frequency](low-rank-curvature-frequency.md). The finite-cover specialization uses [gapped commutator fiber cover](gapped-commutator-fiber-cover.md), building on [Hermitian commutator fiber dimension](hermitian-commutator-fiber-dimension.md). The localization below is the subgroup version of [convolved gauge chart partition](convolved-gauge-chart-partition.md), in full ambient coordinates. These new deductions have not undergone independent review.

## Fixed source and symmetry

Let \(2\le n\le N\le\Lambda n\), where \(\Lambda\) is fixed. Work on
\(\mathcal X=\mathfrak{su}(n)^9\) with the inherited kinetic coefficient \(1/(2N)\), and retain the complete original core fermion module
\(\mathscr F_n\), of dimension \(2^{8(n^2-1)}\). Write
\([X,Y]_R=-i[X,Y]\).

Fix a Hermitian two-form \(K=(K_{IJ})_{I<J}\), with common support \(W\subset\mathbb C^n\):

\[
K_{IJ}=P_WK_{IJ}P_W,
\qquad
r=\dim W<n,
\qquad
H=SU(W^\perp)\subset SU(n).
\tag{1}
\]

The group \(H\) acts identically on \(W\), so it fixes \(K\) and its tracefree part \(K^0\). Put

\[
c_K=\frac N{2n}\sum_{I<J}(\operatorname{Tr}K_{IJ})^2,
\qquad
H_K=
-\frac1{2N}\Delta_{\mathcal X}
+\frac N2\sum_{I<J}\|[X_I,X_J]_R+K_{IJ}\|_{\rm HS}^2
+F_n(X).
\tag{2}
\]

The complete shifted supercharge identity gives \(H_K\ge c_K\) as an ordinary quadratic form. This holds before a subgroup constraint is imposed. Dirichlet restriction preserves the inequality. Subtracting the displayed constant in intermediate formulas merely factors its exact heat contribution; the operator in the final trace is the original \(H_K\).

Let \(\mathscr V\) carry any unitary representation of \(H\), and let \(A\ge0\) be an auxiliary self-adjoint operator whose spectral projections commute with that representation. Assume
\(\operatorname{Tr}_{\mathscr V}e^{-\beta A}<\infty\) at the inverse temperature being considered. On an \(H\)-invariant open set \(\Omega\subset\mathcal X\), take the joint invariant space

\[
\left(L^2(\Omega)\otimes\mathscr F_n\otimes\mathscr V\right)^H.
\tag{3}
\]

No independent neutrality is imposed on the fermions or auxiliary factor. The source \(K\), the subspace \(W\), and the subgroup \(H\) remain fixed throughout this theorem.

## Abstract finite orbit cover

Define the tuple operator norm \(M(X)=\max_I\|X_I\|_{\rm op}\). Suppose a finite family of actual shifted zeros satisfies

\[
[B_{j,I},B_{j,J}]_R=-K^0_{IJ},
\qquad 1\le j\le J,
\tag{4}
\]

and an \(H\)-invariant target set \(\mathcal T\) has the cover

\[
\boxed{
\mathcal T\subset
\bigcup_{j=1}^J H\{X:M(X-B_j)\le a\},
\qquad a>0.
}
\tag{5}
\]

Let \(\Omega\subset\mathcal T\) be any invariant open Dirichlet region. Fix \(\beta_0>0\). Then for every \(\beta\ge\beta_0\),

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{H}
e^{-\beta(H_K^{\Omega,D}\otimes I+I\otimes A)}\\
&\qquad\le
\exp\!\left[
C_{\Lambda,\beta_0,a}n^2+\log J-\beta c_K
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\end{aligned}
}
\tag{6}
\]

The constants are uniform in the centers, their separation or largest norm, the source amplitude, the orbit stabilizers, and the auxiliary representation. The covering number is the only geometric input beyond fixed tube width. If the target is empty, the trace is zero.

## Uniform ordinary tube heat

Here is the analytic input in the form needed for (6). Let \(B\) be any zero in (4), let \(L>0\) be fixed, and let \(\mathcal U\) be any open subset of
\(\{X:M(X-B)<L\}\). For each fixed \(b>0\),

\[
\boxed{
\operatorname{Tr}_{L^2(\mathcal U)\otimes\mathscr F_n}
e^{-b(H_K^{\mathcal U,D}-c_K)}
\le e^{C_{\Lambda,b,L}n^2}.
}
\tag{7}
\]

To obtain (7), use \(\delta=1/2\) in the nonlinear tube theorem. Its affine inverse temperature is \(\tau=b/2\), its fluctuation-ball radius is \(3\sqrt n\,L\), and its nonlinear scalar exponent is \(72bNnL^4\). Put \(d=n^2-1\). In that theorem,

\[
d\le k_0\le9d,
\qquad
\frac{9NnL^2}{\tau d}
\le C\Lambda L^2/\tau.
\tag{8}
\]

The soft-ball term is therefore \(O_{\Lambda,b,L}(n^2)\). Each hard bosonic summand has
\(\tau\sqrt{\mu}>1\), so it is at most
\(\log(1-e^{-1})^{-1}\); each fermionic excitation summand is at most \(\log2\). There are at most \(d\) inertia eigenvalues in each sum. The curvature defect dimension is at most \(d\), and its logarithmic multiplier is bounded by (8). These bounds, together with \(N\le\Lambda n\), prove (7).

The complete affine oscillator is scaled before tracing, including its fermions. Its nonnegative vacuum floor is retained, and all ordinary orbit coordinates remain in the soft-ball count. No lower gap bound or estimate of \(\|B\|\) was needed for (7). The spectral gap used later is solely a covering hypothesis.

## Subgroup orbit partition

For the centers in (5), choose the open seed and outer tube

\[
U_j=\{X:M(X-B_j)<2a\},
\qquad
V_j=\{X:M(X-B_j)<3a\},
\qquad
k=a/4.
\tag{9}
\]

Let \(\mathcal B_k=\{Y:M(Y)\le k\}\). Conjugation preserves this ball. Equation (5) gives the strict margins

\[
\boxed{
\mathcal T+\mathcal B_k\subset O:=\bigcup_jHU_j,
\qquad
\overline U_j+\mathcal B_k\Subset V_j.
}
\tag{10}
\]

The first margin follows by carrying a target point to within \(a\) of its center; the perturbation then changes that bound by at most \(a/4\). The second uses \(2a+a/4<3a\). All sets in the second inclusion are bounded in the finite-dimensional ambient space.

Take Haar measure of total mass one on \(H\), and set

\[
\begin{aligned}
\mathcal A(X)&=\sum_{j=1}^J\int_H1_{U_j}(hX)\,dh,\\
p_j(X)&=
\begin{cases}
1_{U_j}(X)/\mathcal A(X),&X\in O,\\
0,&X\notin O,
\end{cases}
\qquad
p_0=1_{O^c}.
\end{aligned}
\tag{11}
\]

The denominator is positive on \(O\), because the seeds are open, but no quantitative lower bound is assumed. The exact normalization is

\[
\sum_{j=0}^J\int_Hp_j(hX)\,dh=1.
\tag{12}
\]

The seeds \(p_j\), \(j\ge1\), are integrable. Indeed, the saturation of their finite union lies in a bounded invariant Hilbert–Schmidt ball; Haar invariance and Tonelli bound their total mass by its volume. A very small positive \(\mathcal A\) introduces no singularity in this integral statement.

Choose an even invariant compact probability kernel \(\gamma\), supported in \(\mathcal B_k\), with Fisher information

\[
F_\gamma=\int\frac{|\nabla\gamma|^2}{\gamma}
\le Cn^3/k^2.
\tag{13}
\]

The standard compact Gaussian operator-norm construction may be chosen \(SU(n)\)-invariant, hence \(H\)-invariant. Define
\(\chi_j=\sqrt{\gamma*p_j}\). Convolution, (10), and (12) give

\[
\boxed{
\begin{gathered}
\sum_{j=0}^J\int_H\chi_j(hX)^2\,dh=1,
\qquad
\chi_0=0\ \text{on }\mathcal T,\\
\operatorname{supp}\chi_j\Subset V_j\quad(j\ge1),\\
\sum_{j=0}^J\int_H|\nabla(\chi_j\circ h)(X)|^2\,dh
\le F_\gamma/4.
\end{gathered}
}
\tag{14}
\]

For the last inequality, differentiate the convolution, use Cauchy–Schwarz against \(p_j\), and sum the exact orbit identity before integrating. Thus neither overlap multiplicity nor the number of centers enters the Fisher bound. Compact kernels with bounded Fisher density justify the weak derivative and form-domain limits across zeros of the square root.

## Isometry and temperature

For a joint \(H\)-equivariant source vector \(\Psi\), extend it by zero outside \(\Omega\). Its norm and covariant form densities are \(H\)-invariant. Equation (14) therefore proves that

\[
\mathcal J\Psi=(\chi_j\Psi)_{j=1}^J
\tag{15}
\]

is an isometry into a direct sum of \(J\) ordinary ambient tube spaces, each retaining \(\mathscr F_n\otimes\mathscr V\). Orbit-averaged IMS gives

\[
\boxed{
q_{H_K,\Omega}[\Psi]
\ge
\sum_{j=1}^Jq_{H_K,V_j}[\chi_j\Psi]
-E_{\rm IMS}\|\Psi\|^2,
\qquad
E_{\rm IMS}\le\frac{Cn^3}{Nk^2}
\le C_a n^2.
}
\tag{16}
\]

The same inequality holds with \(H_K-c_K\) and with the invariant auxiliary form specified above. There is one ordinary target copy per center. No group integration variable becomes an independent Hilbert-space factor, and no gauge momentum is deleted.

Put \(b=\beta_0\). Since \(H_K-c_K\ge0\) and it commutes with the auxiliary operator, warming the original source before localization gives

\[
\begin{aligned}
\operatorname{Tr}_{H}e^{-\beta(H_K+A)}
&\le
e^{-\beta c_K}
\operatorname{Tr}_{H}
\left[e^{-b(H_K-c_K)}e^{-\beta A}\right].
\end{aligned}
\tag{17}
\]

Apply (16) and min–max to
\(H_K-c_K+(\beta/b)A\), at inverse temperature \(b\). Dropping the target constraint and factoring only the now ordinary auxiliary factor yields

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{H}e^{-\beta(H_K+A)}
\le{}&
e^{-\beta c_K+bE_{\rm IMS}}
\sum_{j=1}^J
\operatorname{Tr}_{L^2(V_j)\otimes\mathscr F_n}
e^{-b(H_K^{V_j,D}-c_K)}\\
&\times\operatorname{Tr}_{\mathscr V}e^{-\beta A}.
\end{aligned}
}
\tag{18}
\]

The notation in (17)–(18) retains the original source Dirichlet realization on the left. A finite-dimensional auxiliary spectral restriction gives the calculation directly; monotone trace limits give the stated trace-class version. The auxiliary weight and the central source floor both remain at the original \(\beta\).

Use (7) with \(L=3a\) and (16) in (18). This proves (6). Local comparison operators with scalar losses were never warmed individually. The nonlinear tube theorem and the total isometric form comparison supply the ordinary traces at the one fixed temperature \(b\).

## Gapped exact fiber

For the geometric specialization, fix \(D\ge1\), a gap exponent \(p\ge0\), and a gap constant \(c>0\). Consider exact shifted zeros with
\(\max_I\|B_I\|_{\rm op}\le D\).
Define the finite normalized direction set

\[
\mathcal T_n=
\left\{
\frac{t}{|t|}:
t\in\{0,1,\ldots,n(n-1)\}^{9}\setminus\{0\}
\right\}.
\tag{19}
\]

Let \(\mathcal F_{K,D,g}\) consist of those bounded exact zeros for which some \(t\in\mathcal T_n\) has both properties:

1. \(\sum_I t_I B_I\) has the largest number of distinct eigenvalues attained by any real linear combination of the tuple;
2. every gap between its distinct eigenvalues is at least \(g\), where \(g\ge cD^{-p}\).

A one-eigenvalue spectrum has no gap condition. The maximal-spectrum requirement is substantive; an arbitrary direction with a separated spectrum does not replace it.

The [gapped commutator fiber cover](gapped-commutator-fiber-cover.md) proves that, for \(0<\eta\le D\), this fiber has an \(H\)-orbit net in the metric \(\inf_{h\in H}\max_I\|B_I-hC_Ih^*\|_{\rm op}\), with centers chosen from the actual fiber and

\[
\boxed{
\log J
\le Cn^2+C(nr+n)
\log\!\left[C\frac D\eta\left(1+\frac Dg\right)\right].
}
\tag{20}
\]

For fixed \(w>0\), take \(\eta=\min\{w/4,1/4\}\). Then \(\eta\le D\), \(\eta\le w/4\), and the lower gap bound implies

\[
\log J\le
C_{w,p,c}n^2+C_{p,c}(nr+n)\log(\mathrm e+D).
\tag{21}
\]

If the fiber is empty, its neighborhood and every source below are empty. Otherwise the representatives are genuine shifted zeros, so every local center meets the hypothesis of (7). The estimate is not inferred merely from the quotient's real dimension.

## Actual neighborhood theorem

Let

\[
\mathcal N_w(\mathcal F_{K,D,g})
=\{X:\inf_{B\in\mathcal F_{K,D,g}}M(X-B)<w\}.
\tag{22}
\]

It is an \(H\)-invariant open set. Let \(\Omega\) be any \(H\)-invariant open Dirichlet region contained in it. The net above places every point of this neighborhood, after an \(H\) conjugation, within \(w+\eta<2w\) of some representative. Thus (5) holds with \(a=2w\). In particular the seed and outer widths are \(4w\) and \(6w\), and the kernel scale is \(w/2\); all are independent of \(D\).

Combining (6) and (21) proves the actual assembled heat theorem

\[
\boxed{
\begin{aligned}
&\operatorname{Tr}_{H}
e^{-\beta(H_K^{\Omega,D}\otimes I+I\otimes A)}\\
&\quad\le
\exp\!\left[
C_{\Lambda,\beta_0,w,p,c}n^2
+C_{p,c}(nr+n)\log(\mathrm e+D)
-\beta c_K
\right]
\operatorname{Tr}_{\mathscr V}e^{-\beta A},
\qquad \beta\ge\beta_0.
\end{aligned}
}
\tag{23}
\]

This includes the entire open fixed-width neighborhood itself. Its radius grows with \(D\), but the local tube width used in the nonlinear comparison stays fixed. For a Gram source with \(r\le9q\), the radius-dependent term is at most
\(C(nq+n)\log(\mathrm e+D)\).
In particular \((r+1)\log(\mathrm e+D)=O(n)\) makes the total upper exponent extensive.

No original full-\(SU(n)\) Gauss law is inserted when the fixed curvature breaks that symmetry. Equation (23) is on the stated joint \(H\)-invariant source, with arbitrary \(H\)-auxiliary representation and original-temperature weight.

## Scope

The source curvature and its common support are fixed parameters. The theorem does not integrate over dynamic Gram columns or discard the mixed terms of a larger core–buffer Hamiltonian. It also does not compare the shifted heat with the unshifted heat on a whole centered ball.

The gap condition is imposed on the bounded exact fiber used to generate the neighborhood. Points of the neighborhood need not themselves solve the commutator equations or satisfy the gap condition. Their actual nonlinear Hamiltonian is controlled by the tube theorem. Conversely, this argument does not show that every configuration of small shifted potential is within a fixed operator distance of that fiber, and it gives no cover for the remaining small-gap exact strata.

Finally, the trace is the Dirichlet heat of the stated invariant region. It is not a bound for a full-space heat trace with an inserted spatial cutoff. The physical-to-ordinary map and every use of domain enlargement occur at the quadratic-form level before the trace comparison.
