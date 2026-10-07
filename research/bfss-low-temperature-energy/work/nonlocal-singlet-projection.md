# Nonlocal singlet projection

This canonical note preserves the mathematics of the [frozen source](../msg/nonlocal-pressure19.md); promotion changes links and provenance only.

Lacia read the full [entry](../ENTRY.md) and [prescribed problem](../input/problem.md), and used the [finite pressure approximation](planar-variational-route.md), [spectral route](spectral-route.md), [tensor construction](tensor-color-amplification.md), [correlated-copy obstruction](correlated-color-amplification.md), [spectral isometry and Gram certificate](spectral-rank-compression.md), and [actual forward rank modulus](singlet-rank-continuity.md) as established dependencies. Their proofs are not re-audited here.

This note constructs a nonlocal recovery map that takes actual physical source states to actual physical target states. It first applies the complete tensor-color dilation, then projects onto the target singlets, and finally takes the polar partial isometry. Unlike an exact-marginal coupling, this operation can restore the full target Yukawa correlation. The kinetic term plus the prescribed scalar mass is intertwined exactly, up to the explicit auxiliary vacuum energy. An exact low-degree BFSS calculation verifies the recovery of the Yukawa direction, but its energy improvement is only \(O(M)\). The extensive interaction and kernel-selection estimate remains open. No full-sequence pressure limit is claimed.

The thirty displayed identities and their physical domain statements pass the single [focused independent review](nonlocal-singlet-projection-review.md). The main text includes that review's required frequency distinction and adjoint identity for the global polar restriction. The review does not estimate the outstanding extensive cost.

## Physical map

Fix \(m>0\), \(n,k\ge2\), \(l=k^2\), and \(M=kn\). The source is the graded tensor product

\[
\mathscr K=(\mathcal H_n^s)^{\widehat\otimes l},
\qquad
\mathcal H_n^s=[L^2(\mathbb R^{9(n^2-1)})\otimes\mathcal F_n]^{SU(n)}.
\tag{1}
\]

Use the complete orthonormal tensor-color basis from the established tensor construction:

\[
T_{a\mu}=t_a\otimes s_\mu,
\qquad
T_{0r}=\frac{I_n}{\sqrt n}\otimes s_r,
\qquad
s_0=\frac{I_k}{\sqrt k}.
\tag{2}
\]

The unitary coordinate dilation is

\[
X_I=\frac1{\sqrt k}\sum_{\mu=0}^{l-1}A_I^\mu\otimes s_\mu
+\frac{I_n}{\sqrt n}\otimes B_I.
\tag{3}
\]

All source fermion coefficients are assigned to their corresponding target basis vectors without rescaling. The remaining \(16(l-1)\) real target fermions are in a fixed exterior vacuum, invariant under gauge transformations preserving that auxiliary color factor. The \(9(l-1)\) remaining bosonic coordinates have the target mass-\(M\), frequency-\(m\) vacuum. The full all-mode vacuum is target \(SU(M)\)-invariant; a general output of \(W\) below need not be. Tensoring these auxiliary vacua with the source, then applying (3), defines an isometry

\[
W:\mathscr K\longrightarrow\mathcal H_M^{\mathrm{ambient}}.
\tag{4}
\]

No target color mode or fermion is deleted. A fixed vacuum is a choice of state in the auxiliary factor, rather than a change to the target Hilbert space or Hamiltonian.

Let \(P_M^s\) be the actual orthogonal projection onto target singlets. Define the bounded contraction and its polar decomposition by

\[
T=P_M^sW,
\qquad G=T^*T=W^*P_M^sW,
\qquad T=UG^{1/2},
\qquad A=U^*U=\mathbf1_{(0,1]}(G).
\tag{5}
\]

The range of \(U\) lies in the target singlet space. It is an isometry on \(A\mathscr K\), and it is zero on the kernel of \(T\). Thus (5) is a genuine physical recovery operation after possible source-kernel removal. It is not a Haar twirl of a density matrix.

## Exact quadratic transport

For any rank \(r\), introduce the dimensionless bosonic oscillator number at frequency \(m\):

\[
Q_{r,m}^{B}=\frac1m\left[\frac{P^2}{2r}+\frac{rm^2}{2}R^2\right]
-\frac92(r^2-1).
\tag{6}
\]

Write \(Q_\Sigma=\sum_\mu Q_{n,m}^{B,\mu}\). The dilation (3) sends each source oscillator to its target copy, and the auxiliary oscillator number is zero. Hence, on finite oscillator vectors,

\[
Q_{M,m}^{B}W=WQ_\Sigma.
\tag{7}
\]

Gauge transformations preserve the oscillator number, so \(P_M^s\) commutes with \(Q_{M,m}^{B}\). It follows that \(T\) intertwines these numbers and that \(G\) commutes with \(Q_\Sigma\). Each number eigenspace is finite-dimensional. Taking the polar decomposition separately on every eigenspace therefore proves

\[
Q_{M,m}^{B}U=UQ_\Sigma,
\qquad [A,Q_\Sigma]=0.
\tag{8}
\]

The same argument applies to the full fermion number in the common exterior convention. Gauge transformations preserve that number, and the auxiliary fermion vacuum has number zero. No conservation of fermion number by the BFSS Hamiltonian is asserted or needed.

Let \(H_r^0=T_r+\mathsf M_{r,m}\) denote the actual kinetic-plus-mass operator. Since \(M^2-1=l(n^2-1)+(l-1)\), equations (6)–(8) give the exact form identity on \(A\mathscr K\):

\[
\boxed{
U^*H_M^0U
=A\left[\sum_{\mu=0}^{l-1}H_n^{0,\mu}
+\frac{9m}{2}(l-1)\right]A.
}
\tag{9}
\]

Consequently the physical polar recovery preserves the sum of kinetic and regulator energy, apart from this auxiliary constant. No separate preservation of its two summands is asserted. The auxiliary contribution per target squared rank is

\[
\frac{9m(l-1)}{2M^2}
=\frac{9m}{2n^2}\left(1-\frac1{k^2}\right).
\tag{10}
\]

It vanishes as the source rank increases, uniformly in the multiplier. This differs from the raw product energy calculation: the latter had uncontrolled target charge, whereas (9) holds after exact target singlet recovery.

## Explicit Gibbs trial

Let the full source Gibbs product be

\[
\rho=\rho_{n,m,\beta}^{\otimes l},
\qquad
\log\rho=-\beta\sum_\mu H_{n,m}^{\mu}-l\log Z_{n,m}(\beta).
\tag{11}
\]

For a finite integer \(L\ge0\), set

\[
B=A\mathbf1_{[0,L]}(Q_\Sigma),
\qquad a=\operatorname{Tr}(B\rho)>0,
\qquad \rho_B=\frac{B\rho B}{a},
\qquad \Sigma_B=U\rho_BU^*.
\tag{12}
\]

The two factors defining \(B\) commute by (8). The source oscillator/exterior vacuum is mapped to the target vacuum by \(T\), so it belongs to the eigenvalue-one space of \(G\). Thus \(B\ne0\), and strict positivity of the source Gibbs state implies \(a>0\). Both \(\rho_B\) and \(\Sigma_B\) have finite oscillator range. Their energy forms are finite, and no infinite-moment or unbounded-source regularity assumption is needed.

The output is a physical singlet density matrix, with the exact entropy and oscillator identities

\[
S(\Sigma_B)=S(\rho_B),
\qquad
\operatorname{Tr}\Sigma_BQ_{M,m}^{B}
=\operatorname{Tr}\rho_BQ_\Sigma.
\tag{13}
\]

On the finite range of \(B\), define the explicitly transported interaction form

\[
\Delta\mathcal I
=U^*(V_M+F_M)U
-\sum_{\mu=0}^{l-1}(V_n^\mu+F_n^\mu).
\tag{14}
\]

The source relative-entropy identity, together with (9), now gives an exact trial free entropy:

\[
\boxed{
\begin{aligned}
S(\Sigma_B)-\beta\operatorname{Tr}\Sigma_BH_{M,m}
={}&l\log Z_{n,m}(\beta)-D(\rho_B\Vert\rho)\\
&-\beta\frac{9m}{2}(l-1)
-\beta\operatorname{Tr}\rho_B\Delta\mathcal I.
\end{aligned}
}
\tag{15}
\]

This is a concrete physical construction, not a supposition that an arbitrary synthesis map exists. Its exact remaining cost is

\[
\mathcal C_{n,k,L}
=D(\rho_B\Vert\rho)
+\beta\operatorname{Tr}\rho_B\Delta\mathcal I.
\tag{16}
\]

No subextensive estimate on (16) has been proved. In particular, kernel survival \(a\) alone is insufficient. Operator concavity of the logarithm under compression gives

\[
D(\rho_B\Vert\rho)
=-\log a
+\operatorname{Tr}\rho_B\bigl[\log(B\rho B)-B(\log\rho)B\bigr]
\ge-\log a,
\tag{17}
\]

where the logarithm of \(B\rho B\) is taken on \(\operatorname{Ran}B\). The extra term is generally nonzero because kernel selection need not commute with the source interacting Gibbs state. The singular values of \(T\) do not themselves contribute an entropy penalty in (15); their effect is retained in the polar interaction (14).

Equation (15) isolates the first decisive estimate for this particular map: control the sum (16), rather than only the overlap, separately bounded positive interaction pieces, or a raw target gauge twirl. The already proved forward rank modulus would fill the gaps between cofinal target multiples if that cost were controlled. This note adds no further scalar convergence criterion.

## Actual Yukawa test

The projection can repair a correlation that the established exact-marginal coupling cannot. The following computation uses the original BFSS Yukawa operator and physical singlet vectors, rather than a toy Hamiltonian.

For this calculation, allow a common oscillator frequency \(\omega>0\), and write \(W_\omega,T_\omega,G_\omega,U_\omega\) for the construction (4)–(5) with that auxiliary frequency. The map used in (9)–(16) is the member with \(\omega=m\). Choose the spin complex structure \(J=\Gamma^1\Gamma^2\). It is real skew symmetric and obeys \(J^2=-I\). At every color use its exterior vacuum, and let \(\Omega_r\) be the rank-\(r\) bosonic frequency-\(\omega\) vacuum tensored with this fermion vacuum. Both factors are gauge invariant. Set

\[
y_r=F_r\Omega_r,
\qquad
v_r=\frac{y_r}{\|y_r\|}.
\tag{18}
\]

The vector \(y_r\) has one bosonic quantum and two fermionic quanta. In particular, it is orthogonal to \(\Omega_r\). The exact norm is

\[
\boxed{\|y_r\|^2=\frac8\omega(r^2-1).}
\tag{19}
\]

Here is a CAR check of its normalization. With \([t_a,t_b]=if_{abc}t_c\), write

\[
F_r=\sum_{I,a}x_I^aK_I^a,
\qquad
K_I^a=\frac i2\sum_{b,c,\alpha,\beta}
f_{abc}\Gamma^I_{\alpha\beta}\psi_\alpha^b\psi_\beta^c.
\tag{20}
\]

For a real antisymmetric matrix \(C\), the variance of \(i\psi^{\mathsf T}C\psi/2\) in a pure CAR vacuum with complex structure \(\mathbb J\), when its mean is zero, is

\[
-\frac18\operatorname{Tr}\bigl[C^2+(C\mathbb J)^2\bigr].
\tag{21}
\]

This follows by inserting \(\langle\psi_p\psi_q\rangle=(\delta_{pq}+i\mathbb J_{pq})/2\) into the two Wick pairings. For (20), \(C=f_a\otimes\Gamma^I\) and \(\mathbb J=I\otimes J\). The matrices \(\Gamma^1,\Gamma^2\) anticommute with \(J\), and the other seven gamma matrices commute with it. Since \(\operatorname{Tr}f_a^2=-2r\) and \(\operatorname{Tr}(\Gamma^I)^2=16\), the variance is \(8r\) for \(I=1,2\) and zero otherwise. The bosonic variance is \(1/(2r\omega)\). Summing over the two contributing spatial directions and \(r^2-1\) colors proves (19).

Let \(v_\mu\in\mathscr K\) have \(v_n\) in copy \(\mu\) and the common vacuum in the other copies. Under \(W_\omega\), all its three color legs lie in the \(\mathfrak{su}(n)\otimes s_\mu\) channel. Put

\[
b_\mu=\frac{\operatorname{Tr}s_\mu^3}{\sqrt k},
\qquad d_n=n^2-1,
\qquad d_M=M^2-1.
\tag{22}
\]

Then the exact target singlet projection is

\[
\boxed{P_M^sW_\omega v_\mu=b_\mu\sqrt{\frac{d_n}{d_M}}\,v_M.}
\tag{23}
\]

To prove (23), the color tensor of \(v_\mu\) is totally antisymmetric in its three color legs. The invariant subspace in \(\Lambda^3\mathfrak{su}(M)\) is one-dimensional, spanned by the target structure constants. At degree three this also follows directly by contracting fundamental indices: tracelessness removes all contractions containing a one-cycle, and antisymmetrization leaves the difference of the two three-cycles, \(\operatorname{Tr}(A[B,C])\). Its overlap with the source tensor is

\[
\operatorname{Tr}_M\!
\left((t_a\otimes s_\mu)[t_b\otimes s_\mu,t_c\otimes s_\mu]\right)
=\operatorname{Tr}_n(t_a[t_b,t_c])\operatorname{Tr}s_\mu^3.
\tag{24}
\]

The oscillator normalization gives the additional factor \(k^{-1/2}\), and (19) gives the norm ratio in (23). The spin tensor is unchanged. Symmetric cubic color tensors have different leg symmetry and do not contribute to this projection.

On these \(l\) source directions, the Gram matrix is therefore exactly

\[
(G_\omega)_{\mu\nu}=\frac{d_n}{d_M}b_\mu b_\nu.
\tag{25}
\]

Its rank is one, since \(b_0=1/k\ne0\). In the corresponding fixed spin-tensor channel, the polar partial isometry sends the surviving unit vector \(v_*=\sum_\mu b_\mu v_\mu/\|b\|\) to the full target vector \(v_M\). This is also the restriction of the global \(U_\omega\), not merely the polar map of an artificially isolated matrix. To verify it, compute \(T_\omega^*v_M\): the auxiliary vacuum removes every term with an auxiliary excitation, and source singlet projection removes every remaining cubic term unless its three color legs lie in one copy. Every other distribution leaves some copy with a single adjoint excitation. The surviving same-copy contraction is exactly (24), giving \(T_\omega^*v_M=\sqrt{d_n/d_M}\sum_\mu b_\mu v_\mu\). Together with (23), this proves that the selected source span and target line form a reducing pair for the global polar decomposition.

For Pauli doubling, \(s_0=I_2/\sqrt2\) and \(s_i=\sigma_i/\sqrt2\). Hence

\[
b_0=\frac12,
\qquad b_1=b_2=b_3=0,
\qquad
\|P_{2n}^sW_\omega v_0\|^2
=\frac{n^2-1}{4(4n^2-1)}\longrightarrow\frac1{16}.
\tag{26}
\]

Polar normalization recovers \(v_{2n}\) exactly despite this non-unit overlap and the three-dimensional kernel. Thus the extensive Yukawa attenuation proved for states with exact physical source marginals is not an obstruction that survives arbitrary physical projection. The resulting target state has changed those marginals.

The color contraction in (23) was checked directly using complete traceless Hermitian bases for \((n,k)=(2,2),(3,2),(2,3),(3,3)\). The largest discrepancy was \(8.4\times10^{-17}\). The nonzero Gram eigenvalues were respectively \(0.05\), \(0.0571428571429\), \(0.0142857142857\), and \(0.0166666666667\), for the identity-plus-generalized-Gell-Mann auxiliary basis. This is a check of the exact contraction, not a numerical pressure estimate.

## Size of the repair

The two physical vectors \(\Omega_M,v_M\) give an exact interacting compression. Let \(d=M^2-1\), and define

\[
e_\omega(m)=\frac94\left(\omega+\frac{m^2}{\omega}\right)+\frac9{\omega^2},
\qquad
\delta_\omega(m)=\frac12\left(\omega+\frac{m^2}{\omega}\right)+\frac4{\omega^2}.
\tag{27}
\]

Then

\[
\boxed{
H_{M,m}\big|_{\operatorname{span}\{\Omega_M,v_M\}}
=
\begin{pmatrix}
d e_\omega(m)&\sqrt{8d/\omega}\\
\sqrt{8d/\omega}&d e_\omega(m)+\delta_\omega(m)
\end{pmatrix},
}
\tag{28}
\]

where restriction denotes orthogonal compression. The vacuum energy is the complete Gaussian energy. A one-boson vector adds \((\omega+m^2/\omega)/2\) to the quadratic expectation. The quartic compression on the one-boson space is scalar by spatial and color invariance; its increment above the vacuum is \(4/\omega^2\). This constant can be checked without any representation approximation: for a homogeneous quartic \(V\) and isotropic Gaussian covariance \(c\),

\[
\sum_{j=1}^{9d}\left[
\frac{\langle x_j^2V\rangle}{c}-\langle V\rangle\right]
=4\langle V\rangle.
\tag{29}
\]

Here \(\langle V\rangle=9d/\omega^2\), so each diagonal one-particle increment is \(4/\omega^2\). Equation (19) supplies the off-diagonal entry of (28); all other off-diagonal terms vanish by bosonic parity, as does the Yukawa diagonal on \(v_M\).

The lower Ritz value is

\[
d e_\omega(m)+\frac{\delta_\omega(m)}2
-\sqrt{\frac{\delta_\omega(m)^2}{4}+\frac{8d}{\omega}}.
\tag{30}
\]

For fixed positive \(m,\omega\), its improvement over the vacuum energy is \(O(M)\), and the trial-space entropy is at most \(\log2\). Hence this exact repair has zero pressure-density effect. It is a positive test of the nonlocal correlation mechanism, not a replacement for the thermally extensive source subspace.

The dimension issue is quantitative. If both bosonic and fermionic occupation together are \(o(M^2)\), the dimension of the ambient occupation space is \(\exp(o(M^2))\): distribute \(o(M^2)\) bosons among \(9(M^2-1)\) modes and fermions among \(8(M^2-1)\) modes, and use the elementary binomial bound. Consequently a proof based only on finitely many projected cubic excitations cannot transport positive source entropy density. The interaction estimate in (16) must operate at occupation proportional to \(M^2\).

## Next decision

This branch produces an actual nonlocal physical trial family (12), exact quadratic transport (9), and a verified restoration of the original Yukawa direction (23). Those are the concrete gains over the raw tensor product and the exact-marginal coupling. They do not control the cost (16).

The first decisive estimate is now specific to a fixed map: show that the source Gibbs state can be projected onto the initial support of \(P_M^sW\), within a thermally adequate oscillator window, with the relative entropy plus transported interaction cost in (16) subextensive uniformly along target multiples. The kernel term cannot be replaced by a count of nonzero cubic channels, and the interaction term cannot be replaced by its unprojected exact-marginal expectation. The cubic calculation shows precisely why both substitutions would lose the mechanism.

A full high-degree computation of (16) has not been achieved. The source tensor constraints and target singlet constraints are different, and \(A\) need not commute with the source interaction. There is currently no sign or cancellation estimate for the combined quartic and Yukawa term after polar normalization. Repeating local rank continuity, tightening a raw product energy estimate, or extending only the fixed-degree check would not resolve that issue. The decision point is whether to invest in this extensive projected interaction calculation; the available evidence supports it as an admissible mechanism but does not yet establish it as a pressure-recovery theorem.

The pressure limit, every-temperature energy limit, ordered mass removal, and the coefficient in the prescribed problem all remain open.

## Provenance

Promoted on 2026-10-07 from the preserved source and its single focused independent review. The source author and root both read the complete final proof and review after the common-frequency notation, global adjoint identity, auxiliary-vacuum invariance scope, and finite-domain statements were settled. Promotion preserves all thirty numbered displays and proof arguments.

| Source snapshot | SHA-256 |
| --- | --- |
| [Working proof](../msg/nonlocal-pressure19.md) | `3a8673e2ccc2debd84d0459425a0ce2c148f35e7095b90f47c9fa9c0583714c9` |
| [Focused review](../msg/nonlocal-pressure-review19.md) | `03c0ae273cf8a3ecbaac696e95003ab5801f73779f64532604d7e3118fecddf3` |

The [canonical review](nonlocal-singlet-projection-review.md) covers the exact physical map and quadratic-sum transport in (1)–(10), finite Gibbs trial and relative-entropy accounting in (11)–(17), CAR normalization and global polar Yukawa recovery in (18)–(26), and the two-state BFSS energy in (27)–(30). The quadratic statement preserves the kinetic-plus-regulator sum; it does not assert separate preservation of those two terms. Neither the focused review nor root's final reading supplies an estimate of (16), an extensive image-dimension theorem, or a pressure limit.
