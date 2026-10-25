# Dense cloud quartic form obstruction

The inverse-root profile of a dense commuting cloud does not extend the vacuum-scale quartic upper form to a growing relative operator-norm tube. There are neutral Dirichlet vectors inside such a tube whose completed quadratic excitation energy is subextensive while their normal quartic expectation is at least \(N^2K^4/192\). The construction uses only a linear number of adjacent weak-root modes.

Thus a bound of the form \(V_4\preceq C N^2/D^2+b(D,K)H_{\mathrm{osc}}\), uniform in rank with finite \(b(D,K)\), necessarily restricts \(K\) to the natural scale \(O(D^{-1/2})\). It cannot hold on general relative tubes \(K=\eta D\). This excludes that particular perturbative upper-form route, not a bound on the actual interacting heat trace: the quartic energy in the example is positive and can suppress the offending states when retained.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The commuting grid and its rank-uniform vacuum matrix-width bound are those of [dense cloud variance profile](dense-cloud-variance-profile.md). The frozen oscillator and tube conventions are those of [relative tube nonlinear square](relative-tube-nonlinear-square.md). The deduction has not undergone independent review.

## Adjacent triple field

Let \(m\) tend to infinity through multiples of three, put \(N=m^9\), and use the centered midpoint grid of side \(D>0\) in nine dimensions. Its mesh is \(h=D/m\). Along each grid line parallel to coordinate one, split the colors into consecutive triples \((a,b,c)\). There are exactly \(N/3\) triples, and within each,

\[
c_b-c_a=h e_1,
\qquad c_c-c_b=h e_1.
\tag{1}
\]

For a pair of distinct colors, define the trace-normalized Hermitian matrix

\[
T_{ab}=\frac{E_{ab}+E_{ba}}{\sqrt2}.
\]

Define a fixed normal displacement \(Y^0\) by

\[
Y^0_2=\frac K2\sum_{(a,b,c)}T_{ab},
\qquad
Y^0_3=\frac K2\sum_{(a,b,c)}T_{bc},
\qquad Y^0_I=0\quad(I\ne2,3).
\tag{2}
\]

The summands have disjoint three-color supports. Every active root vector is parallel to \(e_1\), so (2) lies in the exact perpendicular linear normal plane of the grid. Direct computation gives

\[
\max_I\|Y^0_I\|_{\mathrm{op}}=\frac K{2\sqrt2},
\qquad |Y^0|^2=\frac{NK^2}{6}.
\tag{3}
\]

On one triple,
\([T_{ab},T_{bc}]=(E_{ac}-E_{ca})/2\), with squared Hilbert–Schmidt norm \(1/2\). Therefore

\[
\boxed{
V_4(Y^0)
=\frac N2\|[Y^0_2,Y^0_3]\|_{\mathrm{HS}}^2
=\frac{N^2K^4}{192}.
}
\tag{4}
\]

All displaced oscillator coordinates have frequency \(h\). Their classical displacement cost in the completed quadratic oscillator is

\[
\boxed{
\frac N2\sum_e r_e^2|Y^0_e|^2
=\frac{N^2h^2K^2}{12}.
}
\tag{5}
\]

Only \(2N/3\) real normal coordinates are displaced. Thus the number of active weak modes is linear in rank, even though (4) is extensive at fixed \(K\).

## Dirichlet packet

Let \(\phi_0\) be the normalized completed bosonic oscillator vacuum, and let \(\Omega_F\) be its balanced neutral fermion ground vector. In the shifted variable \(Z=Y-Y^0\), choose a Lipschitz scalar cutoff \(\chi\) satisfying

\[
\chi(Z)=1\quad\text{if }M(Z)\le K/4,
\qquad
\chi(Z)=0\quad\text{if }M(Z)\ge K/2,
\qquad
|\nabla\chi|\le C/K,
\tag{6}
\]

where \(M(Z)=\max_I\|Z_I\|_{\mathrm{op}}\). It may be chosen as a scalar function of \(M(Z)\). The latter is one-Lipschitz in the ambient Hilbert–Schmidt metric, and hence on the normal plane. Thus (6) is available without a rank factor in its gradient.

The vacuum matrix-width estimate gives \(\mathbb E_\gamma M(Z)\le C_*D^{-1/2}\), uniformly in \(m\). Choose

\[
K\ge8C_*D^{-1/2}.
\tag{7}
\]

Markov's inequality then gives

\[
p:=\int\chi(Z)^2|\phi_0(Z)|^2dZ
\ge\Pr_\gamma\{M(Z)\le K/4\}\ge\frac12.
\tag{8}
\]

Define the normalized spinor

\[
\psi(Y)=p^{-1/2}\chi(Y-Y^0)\phi_0(Y-Y^0)\Omega_F.
\tag{9}
\]

By (3), (6), its support satisfies

\[
M(Y)\le\left(\frac1{2\sqrt2}+\frac12\right)K<K.
\tag{10}
\]

It therefore has positive distance from the boundary of the original operator-norm tube \(\Omega_K\) and belongs to its Dirichlet form domain. Lipschitz cutoffs can equivalently be approximated within that support margin by smooth cutoffs.

The law of \(Z\) in (9) is even. The shifted oscillator ground-state transform consequently removes the term linear in \(Z\) and gives exactly

\[
\langle\psi,H_{\mathrm{osc}}\psi\rangle
=\frac{N^2h^2K^2}{12}
+\frac1{2Np}\int|\nabla\chi|^2d\gamma
\le\frac{N^2h^2K^2}{12}+\frac{C}{NK^2}.
\tag{11}
\]

The constant \(E_0\) from the boson ground is canceled by the unchanged fermion ground. It has not been bounded or subtracted from the actual interacting Hamiltonian.

## Quartic expectation

The cutoff law of \(Z\) is invariant under the diagonal color torus and under simultaneous matrix transposition. The Gaussian is invariant under both because its real root-space covariance is proportional to the identity in the two color directions and to the real perpendicular spatial projector. The cutoff (6) has the same symmetries.

Diagonal-torus invariance makes \(\mathbb E[Z_I,Z_J]\) diagonal. Transposition gives

\[
[Z_I^{\mathsf T},Z_J^{\mathsf T}]
=-[Z_I,Z_J]^{\mathsf T}.
\]

The transpose of a diagonal matrix is itself, so the expectation must vanish:

\[
\mathbb E[Z_I,Z_J]=0.
\tag{12}
\]

For every pair of spatial indices, expand

\[
[Y^0_I+Z_I,Y^0_J+Z_J]
=C_{IJ}+L_{IJ}(Z)+Q_{IJ}(Z),
\]

where the three terms have degrees zero, one, and two in \(Z\). Evenness kills the pairings of \(L\) with both \(C\) and \(Q\), and (12) kills the pairing of \(C\) with \(Q\). The remaining nonconstant squared norms are nonnegative. Hence

\[
\boxed{
\langle\psi,V_4\psi\rangle
\ge V_4(Y^0)=\frac{N^2K^4}{192}.
}
\tag{13}
\]

This lower bound does not require a pointwise smallness estimate for the Gaussian perturbation of the shifted commutator.

## Neutralization without an energy loss

The packet (9) need not itself be invariant under the residual diagonal torus. The counterexample can nevertheless be put in its neutral sector.

Let \(f(Y)\ge0\) be the scalar amplitude in (9), let \(T\) be the diagonal torus, and set

\[
\rho_T(Y)=\int_T f(UYU^\dagger)^2dU,
\qquad
f_T(Y)=\sqrt{\rho_T(Y)}.
\tag{14}
\]

The function \(f_T\) is normalized, invariant, and has the same tube support margin. The pointwise Cauchy–Schwarz inequality gives the Fisher-information convexity bound

\[
|\nabla f_T(Y)|^2
\le\int_T|\nabla[f(UYU^\dagger)]|^2dU.
\tag{15}
\]

Both the scalar oscillator potential and \(V_4\) are torus invariant. Their expectations under \(f_T^2\) therefore equal those under \(f^2\). The kinetic expectation cannot increase by (15). Since \(\Omega_F\) is neutral, \(\psi_T=f_T\Omega_F\) is a neutral Dirichlet spinor and satisfies the same bounds (11), (13).

This construction concerns the physical residual torus of the fixed regular normal fiber. It is not a global moving-gauge extension of the packet to the original angular configuration space.

## Consequence for an upper form

For each fixed \(D,K\) satisfying (7), along \(N=m^9\) with \(3\mid m\), equations (11), (13) give

\[
\boxed{
\lim_{N\to\infty}
\frac{\langle H_{\mathrm{osc}}\rangle_{\psi_T}}{N^2}=0,
\qquad
\frac{\langle V_4\rangle_{\psi_T}}{N^2}\ge\frac{K^4}{192}.
}
\tag{16}
\]

Suppose a proposed bound on these full neutral Dirichlet tubes had the form

\[
V_4\preceq C_0\frac{N^2}{D^2}+b(D,K)H_{\mathrm{osc}},
\tag{17}
\]

with \(C_0\) independent of \(D,K,N\), and finite \(b(D,K)\) independent of rank. Testing (17) on (16) forces

\[
\boxed{K^4\le192C_0D^{-2}.}
\tag{18}
\]

In particular, for any fixed \(\eta>0\), choosing \(K=\eta D\) and sufficiently large \(D\) contradicts (18). Even allowing a large finite coefficient \(b(D,K)\) does not repair the estimate. The fixed local density exponent nine and all inverse row-profile estimates of the cloud remain valid throughout this construction.

The obstruction is stronger than the failure of global positive-tilt log-concavity: the desired upper form itself fails on a wide fixed-center tube. It also shows why counting only a small fraction of weak root modes is insufficient if their quartic interaction is subsequently replaced by a vacuum-scale scalar allowance. The grid center is not asserted to remain the nearest commuting tuple to these displaced configurations. A cover that imposes additional variational conditions from a genuine nearest commuting center can exclude them; no obstruction to such an adaptive restriction is claimed.

## Retained weak sector

A viable next comparison can retain the nonlinear weak-root sector. Under the local density hypothesis with exponent \(\nu\), the number of roots below a threshold \(\rho\) is \(O(N^2(\rho/D)^\nu)\). A threshold \(\rho=D/\log(\mathrm e+D)^{1/\nu}\) leaves a sector of dimension \(O(N^2/\log(\mathrm e+D))\), whose ordinary bounded-domain kinetic counting can have only an extensive cost. The remaining roots have a growing gap and can use a relative-tube comparison if the actual mixed interaction and kinetic transfer is proved.

Weak roots do not form a block partition in general. Their transitive closure may contain the whole cloud, so an independent block factorization is not supplied by this count. The construction above makes retaining their actual positive quartic especially natural: it is precisely that term, absent from the reference quadratic energy, which penalizes the coherent packets. A full interacting heat comparison still has to preserve that positive contribution together with the mixed cubic, Yukawa, and gauge terms.
