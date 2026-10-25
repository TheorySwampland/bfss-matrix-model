# Normal quadratic heat envelope

The nearby frozen physical normal Hamiltonians admit one fixed, residual-gauge-invariant trace-class heat envelope. Its logarithmic trace cost is at most a constant times the rank defect multiplied by \(\varepsilon^{2/3}+e^{-\beta g_*/2}\), where \(\varepsilon\) is the relative internal-block width and \(g_*\) is a common excitation gap. This is stronger than a pointwise scalar heat bound: the envelope is an operator on one fixed fast representation, so it can be combined with a representation-uniform slow heat estimate without making the slow and fast sectors separately neutral.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The frozen physical operator is the one in [physical normal quadratic heat](physical-normal-quadratic-heat.md); the normal-plane identification is the equivariant orthogonal transport in [normal vacuum transport](normal-vacuum-transport.md). This is a new deduction without independent review. The moving slice kinetic comparison and the scalar vacuum-energy debt remain explicit separate requirements.

## Fixed reference representation

Fix scalar centers \(c_p\), block ranks \(n_p\), and

\[
r_{pq}=|c_p-c_q|>0,
\qquad
g=\min_{p<q}r_{pq},
\qquad
\Delta=2\sum_{p<q}n_pn_q.
\tag{1}
\]

Let \(K=S(\prod_pU(n_p))\). On the star-shaped internal tube assume

\[
\|B_{p,I}\|_{\rm op}+\|B_{q,I}\|_{\rm op}
\le\varepsilon r_{pq},
\qquad
0<\varepsilon\le\frac1{320}.
\tag{2}
\]

Use radial Kato transport to identify each physical normal plane with its plane at \(B=0\). This acts orthogonally on real bosonic coordinates, preserves the block-pair decomposition, and is covariant under \(K\). The fixed bosonic reference oscillator on pair \(pq\) has mass \(N\) and frequency \(r_{pq}\). The fixed fermion reference polarization is the negative spectral subspace of

\[
h_{0,pq}=\Gamma\cdot(c_p-c_q)\otimes I_{n_pn_q}.
\tag{3}
\]

Let \(N_0=N_{0,\rm b}+N_{0,\rm f}\) count excitations above these reference vacua. It has \(d_{\rm b}=8\Delta\) real bosonic modes and \(d_{\rm f}=8\Delta\) fermionic occupation modes. Its reference vacuum is the actual neutral scalar-center vacuum, including the original fermionic normal-ordering character. In particular,

\[
[N_0,\mathcal U(K)]=0,
\qquad
\operatorname{Tr}z^{-N_0}
=(1-z^{-1})^{-d_{\rm b}}(1+z^{-1})^{d_{\rm f}},
\quad z>1.
\tag{4}
\]

Write \(\widetilde H_f(B)\) for the physical frozen operator after this normal-plane pullback, and retain its original scalar ground energy \(E_{\rm vac}(B)\). The positive excitation operator is

\[
\mathcal K(B)=\widetilde H_f(B)-E_{\rm vac}(B)I\succeq0.
\tag{5}
\]

Equation (5) is comparison bookkeeping. The original Hamiltonian and its heat trace still contain \(E_{\rm vac}\); no vacuum subtraction is made in the BFSS prescription.

## Envelope theorem

Set

\[
a=1-9\varepsilon,
\qquad
g_*=ag,
\qquad
q=e^{-\beta g_*},
\qquad
\delta=5\varepsilon.
\tag{6}
\]

Assume \(\beta g_*\ge\log16\), so \(q\le1/16\), and define

\[
z=\min\{q^{-1/2},\delta^{-2/3}\},
\qquad
\alpha=\log z,
\qquad
\rho=\sqrt q+\delta^{2/3}.
\tag{7}
\]

Then \(z\ge4\), and the single fixed positive trace-class operator

\[
\boxed{
\mathscr D_\beta
=\exp\!\bigl[2(d_{\rm b}+d_{\rm f})\rho\bigr]\,z^{-N_0}
}
\tag{8}
\]

satisfies, for every \(B\) in the tube,

\[
\boxed{
0\preceq e^{-\beta\mathcal K(B)}\preceq\mathscr D_\beta,
\qquad
\log\operatorname{Tr}\mathscr D_\beta
\le4(d_{\rm b}+d_{\rm f})\rho
=64\Delta\rho.
}
\tag{9}
\]

The constant \(64\) is not optimized. The bound is independent of the ambient mass \(N\), the ranks, and all ratios between different pair gaps. In particular,

\[
\log\operatorname{Tr}\mathscr D_\beta
\le C\Delta\bigl(\varepsilon^{2/3}+e^{-\beta g_*/2}\bigr).
\tag{10}
\]

The entire envelope is fixed before choosing \(B\), commutes with the residual group, and includes all fast charges and occupation levels.

## Relative frequency and polarization bound

For one pair write \(r=r_{pq}\), \(D_I=c_I I+E_I\), with \(\|E_I\|\le\varepsilon r\). Then

\[
\left\|\sum_I D_I^2-r^2I\right\|
\le(6\varepsilon+9\varepsilon^2)r^2,
\qquad
\|2\mathsf C\|\le32\varepsilon^2r^2.
\tag{11}
\]

The first estimate follows from \(\|(E_I)_I\|\le3\varepsilon r\); the second uses the spatial row sum and \(\|[E_I,E_J]\|\le2\varepsilon^2r^2\). Orthogonal compression and pullback therefore give

\[
\|\widetilde A-r^2I\|
\le\eta r^2,
\qquad
\eta=6\varepsilon+41\varepsilon^2.
\tag{12}
\]

An orthogonal diagonalization within the reference pair plane commutes with its isotropic number operator. Its bosonic squeeze parameters are

\[
s_j=\frac12\log\frac{\omega_j}{r},
\qquad
|s_j|\le\frac{\eta}{4(1-\eta)},
\qquad
\sinh|s_j|\le2\varepsilon.
\tag{13}
\]

The mass \(N\) cancels from this frequency ratio. Also \(\omega_j\ge ar\): the sufficient scalar inequality is \(1-6\varepsilon-41\varepsilon^2\ge(1-9\varepsilon)^2\), valid throughout (2).

For the fermions, \(h=h_0+V\) with \(\|V\|\le9\varepsilon r\), so the positive and negative spectral bands stay outside \((-ar,ar)\). Let \(\Pi_t\) be the negative projector of \(h_0+tV\). Its offdiagonal derivative solves a Sylvester equation between two bands separated by \(2ar\), giving

\[
\|\dot\Pi_t\|\le\frac{\|V\|}{2ar},
\qquad
\|\Pi_1-\Pi_0\|\le\frac{9\varepsilon}{2a}\le5\varepsilon.
\tag{14}
\]

The singular angles \(\theta_j\) between the occupied reference and actual subspaces consequently satisfy \(\sin\theta_j\le\delta\). A singular-value decomposition of their overlap splits the change of polarization into independent occupied-unoccupied rotations, preceded and followed by rotations within the occupied or unoccupied reference subspaces. The latter commute with \(N_{0,\rm f}\). Each nontrivial two-dimensional rotation becomes a two-mode fermionic Bogoliubov rotation relative to the filled reference sea. Thus both the bosonic squeeze parameters and fermionic mixing angles are bounded by the same \(\delta\) in (6).

## Weighted trace calculation

Here is the elementary abstract estimate used in (9). Suppose \(\mathcal K\) is a positive boson-fermion quadratic excitation operator whose frequencies are all at least \(g_*\). Suppose its diagonalizing transformation \(U\), relative to a fixed reference number \(N_0\), has bosonic squeeze parameters with \(\sinh|s_j|\le\delta\) and fermionic rotation angles with \(\sin\theta_j\le\delta\). Number-preserving rotations may be arbitrary. Diagonalization gives

\[
e^{-\beta\mathcal K}
\preceq Uq^{N_0}U^*,
\qquad q=e^{-\beta g_*}.
\tag{15}
\]

If

\[
T(z)=\operatorname{Tr}\bigl(z^{N_0}Uq^{N_0}U^*\bigr)<\infty,
\tag{16}
\]

then the Hilbert–Schmidt norm of \(z^{N_0/2}Uq^{N_0/2}\) is \(T(z)^{1/2}\). A positive operator is bounded by its trace times the identity, and therefore

\[
\boxed{Uq^{N_0}U^*\preceq T(z)z^{-N_0}.}
\tag{17}
\]

This argument, first on finite number cutoffs and then by the finite Hilbert–Schmidt norm, also justifies the unbounded weights in (16).

For one real boson, the exact factor is

\[
\boxed{
T_{\rm b}(z,q,s)
=\operatorname{Tr}\bigl(z^{N}S(s)q^NS(s)^*\bigr)
=\left[(1-qz)^2-(z^2-1)(1-q^2)\sinh^2s\right]^{-1/2}.
}
\tag{18}
\]

For completeness, integrate the Mehler kernels first for \(0<z<1\). With \(u=(1+q)/(1-q)\), the resulting Gaussian determinant is

\[
\frac{2}{1-q}
\left[
\bigl((1+z)+(1-z)ue^{2s}\bigr)
\bigl((1+z)+(1-z)ue^{-2s}\bigr)
\right]^{-1/2}.
\tag{19}
\]

Expanding its denominator gives (18). Both expressions have nonnegative Taylor coefficients as the generating function of the diagonal matrix elements in (16). They continue to the first positive singularity. The estimates below keep both Gaussian factors positive and lie strictly before that singularity, so the same trace identity holds for the chosen \(z>1\).

For one fermionic pair, the Bogoliubov rotation mixes \(|00\rangle\) and \(|11\rangle\), while the two odd states retain weight \(q\). Directly tracing the four states gives

\[
\boxed{
T_{\rm f,pair}(z,q,\theta)
=(1+qz)^2+(z^2-1)(1-q^2)\sin^2\theta.
}
\tag{20}
\]

Number-preserving rotations disappear from these weighted traces. Orthogonal bosonic diagonalization and the occupied-unoccupied singular-angle decomposition therefore make the total \(T(z)\) a product of the factors (18) and (20), with possible unmixed factors obtained by setting the angle to zero.

For (7), put \(x=qz\) and \(y=z^2\delta^2\). Then

\[
x\le\sqrt q\le\frac14,
\qquad
y\le\delta^{2/3}\le\frac1{16},
\qquad
z^{-1}\le\rho.
\tag{21}
\]

In particular \((1-x)^2-y\ge1/2\). Taking logarithms in (18), using \(-\log(1-x)\le4x/3\), and then using \(y/(1-x)^2\le1/9\), gives

\[
\log T_{\rm b}
\le2x+2y\le2\rho.
\tag{22}
\]

Equation (20) likewise gives \(\log T_{\rm f,pair}\le2x+y\le2\rho\); the weaker bound \(2\rho\) per fermionic mode is enough. Thus

\[
\log T(z)\le2(d_{\rm b}+d_{\rm f})\rho.
\tag{23}
\]

Equations (15), (17), and (23) prove the operator part of (9). Finally, \(z^{-1}\le1/4\) and (4) give

\[
\log\operatorname{Tr}z^{-N_0}
\le2(d_{\rm b}+d_{\rm f})z^{-1}
\le2(d_{\rm b}+d_{\rm f})\rho,
\tag{24}
\]

which proves its trace bound. The exponent \(2/3\) balances the squeeze cost \(z^2\delta^2\) against the envelope occupation cost \(z^{-1}\); no optimality claim is made.

## Joint heat consequence and boundary

The envelope realizes the common-operator criterion in [equivariant fiber heat selection](equivariant-fiber-heat-selection.md), removing one precise gap in a flat product model. Let \(H_s\) be a residual-gauge-invariant slow operator and assume the representation-uniform auxiliary estimate in [auxiliary charge heat induction](auxiliary-charge-heat-induction.md): for every fixed positive trace-class \(K\)-invariant operator \(D\) on an auxiliary representation,

\[
\operatorname{Tr}_{(\mathscr H_s\otimes\mathscr F)^K}
\bigl(e^{-\beta H_s}\otimes D\bigr)
\le A_s(\beta)\operatorname{Tr}D.
\tag{25}
\]

For the semibounded form-sum model \(H_s\otimes I+\mathcal K(B)\), the operator \(\mathcal K(B)\) is multiplication in the slow variable, covariant under the same joint \(K\)-action. Assume the form-sum Golden–Thompson inequality applies to this realization. Golden–Thompson on the invariant space, followed by the pointwise operator bound (9), yields

\[
\boxed{
\operatorname{Tr}_{(\mathscr H_s\otimes\mathscr F)^K}
 e^{-\beta(H_s\otimes I+\mathcal K(B))}
\le A_s(\beta)\operatorname{Tr}\mathscr D_\beta.
}
\tag{26}
\]

Indeed, sandwich the multiplication heat by \(e^{-\beta H_s/2}\), insert (9) as an operator inequality on the full product space, and use (25). The right side is finite by (9) and (25). No scalar supremum is substituted for a matrix inequality, and the joint gauge projection is retained throughout. In particular, this argument does not compress the fast potential and then assume its compressed heat inherits the same operator envelope.

To restore the original fast Hamiltonian, the exact scalar \(E_{\rm vac}(B)\) must be included in the slow operator in (25), or bounded below by the stated internal-potential debt in the physical quadratic note. A representation-uniform bound for that modified slow operator is still required. The envelope by itself does not turn a subtraction of slow potential into a temperature change.

There is also a useful geometric compatibility. In the fixed-center Kato normal frame, the natural normal-bundle connection acts pairwise by real skew matrices. Its induced bosonic angular-momentum generators commute with the isotropic reference number in each pair, hence with \(\mathscr D_\beta\). This follows directly from simultaneous orthogonal invariance of the reference position and momentum quadratic forms. The envelope can therefore be kept fixed without introducing a spectral squeezing transformation into the kinetic term. The angular-momentum connection can itself be unbounded on high occupation levels; commutation with the envelope alone does not prove (25) for a slow covariant kinetic operator containing it. Nor does it identify that operator with the exact BFSS moving-slice kinetic form.

Thus (9) is an actual full-Fock, charge-preserving envelope for the physical frozen family, and (26) is its rigorous flat-product heat consequence. The physical kinetic transfer, the compatible slow estimate with vacuum debt, and the nonlinear normal interactions remain outside this result.
