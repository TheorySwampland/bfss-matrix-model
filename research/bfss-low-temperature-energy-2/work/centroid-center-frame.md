# Centroid center frame

The regular centroid inverse transports the root center-fermion estimate to an intrinsic connection on the full regular branch. Its squared mixing coefficients cost \(O((k-1)/g_\kappa^2)\) in kinetic energy. The quadratic-form comparison retains connection derivatives and the actual localization cost. A center Clifford trace gives a sharper exact scalar correction.

The [entry](../ENTRY.md) was read in full. The branch geometry and inverse are [regular centroid current](regular-centroid-current.md), the root estimate is [physical center parity, equation (6)](physical-center-parity.md#physical-center-parity), and the potential estimate is [centroid center pairing](centroid-center-pairing.md#low-rank-potential-bound). This concerns the fermion bundle; it supplies no flat bosonic center product or domain factorization.

## Intrinsic connection

On a smooth regular branch with \(k\) retained blocks, let \(P_c\) be the color-center projection and put \(r=k-1\), \(\Pi=I_9\otimes P_c\). The regular centroid inverse satisfies

\[
\|J\|\le j_*:=\frac{\mathsf L}{g_\kappa},
\qquad \mathsf L=\frac{1+\lambda}{\lambda}.
\tag{1}
\]

Use any proved active-center gap \(g_\kappa\). For the entropy penalty of [entropy centroid compaction](entropy-centroid-compaction.md), it is
\(g_\kappa=(1+\lambda)\sqrt{8\kappa\log2}\).
No residual-to-gap or tubular smallness condition is added.

Define the real skew color map \(\mathsf a_hZ=-i[Z,h]\). The moving partition obeys

\[
\partial_A P_c=[\mathsf a_{Je_A},P_c],
\qquad P_c\mathsf a_hP_c=0.
\]

Consequently the canonical center-preserving connection is

\[
\boxed{
\Omega_A=[P_c,\partial_AP_c]
=-\bigl(P_c\mathsf a_{Je_A}+\mathsf a_{Je_A}P_c\bigr),
\qquad
\partial_AP_c+[\Omega_A,P_c]=0.
}
\tag{2}
\]

Its skew-adjoint Clifford lift and Hermitian momentum coefficient are

\[
\mathfrak s(\Omega_A)
=\frac12\sum_{\beta,a,b}(\Omega_A)_{ab}\psi_\beta^a\psi_\beta^b,
\qquad C_A=-i\mathfrak s(\Omega_A),
\qquad D_A=p_A+C_A.
\tag{3}
\]

The sign follows from
\([\mathfrak s(\Omega),\psi(v)]=\psi(\Omega v)\).
Thus \(\partial+\mathfrak s(\Omega)\) preserves the moving center Clifford subbundle. Gauge covariance makes its kinetic form physical. Its curvature is \([\partial_AP_c,\partial_BP_c]\), which preserves the splitting and is not discarded. Complement-preserving fermion connection and gauge-charge terms remain.

## Root and Gram bound

For a real Hilbert–Schmidt orthonormal root generator joining blocks \(p,q\), the mixing lift is, up to sign,

\[
G_{a,c}=-i\sum_{\beta=1}^{16}c_\beta(v_{pq})f_{\beta,a},
\qquad
|v_{pq}|^2=\frac1{n_p}+\frac1{n_q}.
\]

The CAR give \(\|G_{a,c}\|\le8|v_{pq}|\). The two real generators for each matrix entry reproduce the cited root estimate:

\[
\sum_{a\ {\rm interblock}}G_{a,c}^2
\le128\sum_{p<q}n_pn_q
\left(\frac1{n_p}+\frac1{n_q}\right)I
=128Nr\,I.
\tag{4}
\]

Equation (2) gives \(C_A=-G_c(Je_A)\) with these sign conventions. Since \(JJ^*\le j_*^2I\), positivity of the operator-valued Gram contraction proves

\[
\boxed{
\sum_A C_A^2\le128Nrj_*^2I,
\qquad
W_C:=\frac1{2N}\sum_A C_A^2\le64rj_*^2I.
}
\tag{5}
\]

Commutativity of the \(G_{a,c}\) is unnecessary: factor the positive matrix \(j_*^2I-JJ^*\) and sum the resulting squares. This is the transport through the regular centroid inverse; it introduces no configuration-dimension factor.

## Exact kinetic transfer

On the physical compact core of the branch define

\[
T_c[u]=\frac1{2N}\sum_A\|D_Au\|^2,
\qquad T[u]=\frac1{2N}\sum_A\|p_Au\|^2.
\]

The comparison is an exact quadratic-form estimate:

\[
\boxed{
|T_c[u]-T[u]|
\le2\sqrt{T[u]\langle u,W_Cu\rangle}
+\langle u,W_Cu\rangle.
}
\tag{6}
\]

Equivalently, for every \(\eta>0\),

\[
\pm(T_c-T)\le\eta T+(1+\eta^{-1})W_C.
\tag{7}
\]

The operator expansion contains \((2N)^{-1}\sum_A(\{p_A,C_A\}+C_A^2)\), including \(-i\partial_AC_A\). Equations (6)–(7) retain that derivative through the covariant form; no separate bound on a second derivative of the partition is needed.

Let \(f\) be a real smooth gauge-invariant cutoff compactly supported in this branch, \(0\le f\le1\), and let \(\rho\) be the original physical Gibbs density. Set

\[
\eta_f=f\rho f,\qquad p_f=\operatorname{Tr}\eta_f,
\qquad \tau_f=\frac{\operatorname{Tr}(\eta_fT)}{N^2}.
\]

Applying (6) to a spectral decomposition of \(\eta_f\) gives the actual cutoff-state estimate

\[
\boxed{
\frac{|\operatorname{Tr}\eta_f(T_c-T)|}{N^2}
\le\frac{16j_*}{N}\sqrt{r p_f\tau_f}
+\frac{64rj_*^2p_f}{N^2}.
}
\tag{8}
\]

The cutoff kinetic cost is retained explicitly:

\[
\tau_f\le
2\frac{\langle T\rangle_\rho}{N^2}
+\frac{\langle|\nabla f|^2\rangle_\rho}{N^3}.
\tag{9}
\]

Thus the coefficient cost is \(O(r/N^2)\), and its kinetic interference is \(O(\sqrt r/N)\), at fixed \(j_*\) and localized kinetic budget. The state \(f\rho f\) has not been identified with a Dirichlet Gibbs state.

## Exact center trace

Locally choose an adapted fermion frame and let \(\mathbb E_c\) be the normalized trace over its \(16r\) center Majoranas. The center-center connection is zero: a center basis is a fixed linear combination of the block projections, and its derivative is interblock. All complement-preserving connection terms are retained.

Let \(D_c\) be diagonal in the real root basis, with entry \(1/n_p+1/n_q\) on a root joining blocks \(p,q\). Direct center CAR contraction yields

\[
\boxed{
\mathbb E_c\sum_A C_A^2
=4\operatorname{Tr}(D_cJJ^*)I,
\qquad
V_{\rm geom}:=\frac2N\operatorname{Tr}(D_cJJ^*)
\le4rj_*^2.
}
\tag{10}
\]

Indeed the center trace contracts two center Majoranas to one half their inner product. The symmetric Gram coefficient then contracts the complementary Majoranas to another factor of one half, and the sixteen flavors give the factor four. Finally \(\operatorname{Tr}D_c=2Nr\).

In this frame the full kinetic operator splits into the center-preserving covariant kinetic operator, its linear mixing term, and \(\sum_A C_A^2/(2N)\). The center trace kills the linear term and the center-dependent Yukawa term. Therefore the traced Hamiltonian retains the complete complement covariant kinetic operator, all scalar bosonic potentials, the complement Yukawa term, and exactly \(V_{\rm geom}\). This is a local operator trace identity, not a factorization assertion about the actual state.

There is also the exact traced ordinary-current identity on this branch:

\[
\mathbb E_c\!\left(\frac1{16}\sum_\alpha
i[Q_\alpha,\sqrt N\,B\cdot\sigma_\alpha]\right)
=\frac12\operatorname{Tr}(\Pi H).
\tag{11}
\]

In the adapted frame the probe uses only center Majoranas. Center traces of multiplication commutators vanish; the momentum derivative leaves precisely the displayed contact. Equation (11) does not replace the actual Gibbs expectation by this center trace.

## Remaining scope

The proved gains are the intrinsic connection estimate (5), the actual localized form transfer (8), and the sharper trace correction (10). Existing frozen-orbit notes are unchanged. Reset pressure closure is **not proved**: subplanar energy or entropy cost alone does not control the unbounded current. Global physical completely positive patching across the active branches and a uniform current-cumulant modulus remain unresolved. No global branch coverage, bosonic center product, or joint mass-limit interchange is asserted.
