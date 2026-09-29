# Two-block Gauss heat comparison

This note proves an actual local two-block heat comparison that retains the residual Gauss constraint. Equivariant bosonic and fermionic dressings identify the actual fast vacuum with a residual-trivial reference line. Their complete internal derivative cost is bounded by a fraction of the fast excitation plus \(O(N^2/r^2)\). The resulting heat bound contains an explicit sum of canonical internal multiplicity traces against fast representation multiplicities. Its vacuum term is exactly the product of internal singlet traces; charged internal sectors remain, with an explicit excitation penalty.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [canonical connection comparison](two-block-canonical-connection.md), [canonical heat comparison](two-block-canonical-heat.md), and [cluster charge estimate](cluster-charge-control.md) fix the conventions. The new inputs are the [bosonic squeeze](two-block-bosonic-squeeze.md), its [actual Hessian derivative estimate](two-block-squeeze-derivative.md), and the [fermion dressing](block-fermion-dressing.md), each with a complete independent review.

The theorem is local to a selected injective two-block tube. It does not supply a collision cover, a comparison of all charged internal traces with the singlet trace, or the prescribed rank-first thermal limit.

## Physical domain and reference space

Fix \(\beta,m>0\), and put

\[
N=n_1+n_2,\qquad d=N^2-1,\qquad
h=n_1n_2,\qquad q=2h,\qquad n_{\rm f}=8q=16h.
\tag{1}
\]

Let \(C=\operatorname{diag}(c_1 1_{n_1},c_2 1_{n_2})\), with \(n_1c_1+n_2c_2=0\). Write \(r_0(C)=|c_1-c_2|\). Fix constants satisfying

\[
r_0(C)\ge R,\qquad
\max_I\|A_I\|_{\rm op}<M\le R/64,\qquad
r=R-6M\ge16.
\tag{2}
\]

Each internal block of \(A_I\) is traceless. Let \(\Omega_{\rm tube}\) be a gauge-invariant Dirichlet domain in an injective normal patch of this selected reducible branch, with

\[
L_{C+A}^*Y=0,\qquad
a_Y:=\max_I\|Y_I\|_{\rm op}<r/4096.
\tag{3}
\]

The selected branch and injectivity are hypotheses as in [block normal geometry](block-normal-geometry.md#branch-qualification). Center separation alone does not imply them. A smaller physical center or internal domain is allowed.

After the existing physical Jacobian and Kato-frame transformations, the [canonical form comparison](two-block-canonical-connection.md) gives

\[
\widetilde H_{\rm tube}
\ge T_C^\nabla+M_m(C)
+\frac14H_{{\rm int},m}^{\rm can}
+\frac14N_{\rm b}(C,A)+F_{\rm exc}(C,A)
-\frac{802d}{r^2}.
\tag{4}
\]

The normal mass has been dropped. The canonical internal operator contains the complete BFSS Hamiltonian in both blocks with ambient kinetic coefficient \(1/(2N)\), ambient quartic coefficient \(N/2\) in the unordered-pair convention, the original Yukawa term, and internal mass \(Nm^2|A|^2/2\). It is nonnegative on the full internal Hilbert space. The relative center has nine orthonormal coordinates for \(\sum_s n_s|dc_s|^2\); \(T_C^\nabla\) has coefficient \(1/(2N)\). Equation (4) retains residual \(H=S(U(n_1)\times U(n_2))\) equivariance.

At fixed center, the real reference normal space is the center-normal space. Its bosonic one-particle complexification is \(8(\mathcal W\oplus\mathcal W^*)\), where
\(\mathcal W=\operatorname{Hom}(\mathbb C^{n_2},\mathbb C^{n_1})\).
Let \(Q_{\rm b}^0\) be the total occupation number for its scalar-frequency-\(r_0\) oscillator, and put \(N_0=r_0Q_{\rm b}^0\).

For the cross fermions, use the negative polarization of \(\Gamma\cdot(c_1-c_2)\). Its particle and hole excitation space is also \(8(\mathcal W\oplus\mathcal W^*)\). Write \(\mathsf n_{\rm ex}^0\) for the corresponding excitation number and

\[
Q_{\rm ref}(C)=Q_{\rm b}^0(C)+\mathsf n_{\rm ex}^0(C).
\tag{5}
\]

This integer-valued reference operator is independent of \(A\), although it depends on \(C\). Both reference vacua are \(H\)-trivial. For the fermion vacuum this includes the normal-ordering determinant character and the relative central \(U(1)\); it is proved in [balanced vacuum and residual charge](block-fermion-dressing.md#balanced-vacuum-and-residual-charge).

## Combined dressing and actual form

Let \(\mathcal U_B\) be the bosonic coordinate squeeze from the actual compressed Hessian to the reference Gaussian, and let \(\mathcal U_F\) be the fermionic direct rotation from the reference negative subspace to the actual one. The combined multiplication and coordinate-change unitary is

\[
\mathscr D=\mathcal U_B\mathcal U_F^*.
\tag{6}
\]

Both factors intertwine the combined residual action on \(A\) and the fast variables. They act on separate fast factors and commute with the internal Clifford coefficients, internal superpotential, and internal and center masses. Their internal connection is the exact derivative of a full unitary and hence is pure gauge.

Let \(\mathcal E_B\) and \(\mathcal E_F\) denote the averaged squares of the bosonic and fermionic contributions to the internal supercharge difference, in the common dressed frame. The two new source estimates give, on the physical transformed core,

\[
\begin{aligned}
\mathcal E_B
&\le
\left(v_*^2+\frac{143}{2r_0^3}\right)N_0
+\frac{286d}{r_0^2},
&v_*&=\frac{720}{4096}<\frac14,\\
\mathcal E_F&\le\frac{110000d}{r_0^2}.
\end{aligned}
\tag{7}
\]

The uniform cone constant \(v_*\), not a pointwise function of the fast coordinate, is used in this form inequality. The fermionic conjugation does not alter the bosonic estimate, and the bosonic conjugation does not alter the fermionic estimate.

For the combined difference \(\mathcal L_B+\mathcal L_F\), the elementary square inequality gives \(\mathcal E_{\rm total}\le2\mathcal E_B+2\mathcal E_F\). Comparing complete internal supercharges then gives

\[
\frac14\mathscr D H_{{\rm int},m}^{\rm can}\mathscr D^*
\ge
\frac18H_{{\rm int},m}^{\rm can}
-\frac12(\mathcal E_B+\mathcal E_F).
\tag{8}
\]

This is a coherent comparison of the full internal Hamiltonian. No isolated signed fraction of its Yukawa term is bounded separately, and there is no additional curvature term for this pure-gauge change.

The bosonic squeeze retains the actual frequency matrix in its number-preserving form. With \(\Omega\) the actual normal frequency matrix,

\[
\mathcal U_BN_{\rm b}\mathcal U_B^{-1}
=d\Gamma(\Omega)
\ge\frac{29}{32\sqrt2}N_0.
\]

The fermionic direct rotation retains the two actual spectral bands, so

\[
\mathcal U_F^*F_{\rm exc}\mathcal U_F
\ge(r_0-18M)\mathsf n_{\rm ex}^0
\ge\frac{23r_0}{32}\mathsf n_{\rm ex}^0.
\tag{9}
\]

The bosonic bound uses \(r_0-6M\ge29r_0/32\) and the actual bosonic gap \((r_0-6M)/\sqrt2\). For \(r_0\ge16\),

\[
\frac{29}{128\sqrt2}
-\frac12\left(v_*^2+\frac{143}{2r_0^3}\right)
>\frac1{16},\qquad
802+143+55000=55945<56000.
\tag{10}
\]

Combining (4) and (7)–(10), and retaining the conjugated center connection as a whole, proves the actual form inequality

\[
\boxed{
\widehat H_{\rm tube}
\ge
T_C^{\rm dressed}+M_m(C)
+\frac18H_{{\rm int},m}^{\rm can}
+\frac r{16}Q_{\rm ref}(C)
-\frac{56000d}{r^2}.
}
\tag{11}
\]

The full residual Gauss constraint is preserved. The center connection in (11) is unitary; it need not preserve \(Q_{\rm ref}\) or any reference Hermite cutoff. All fast excitation sectors occur in (11).

First establish (11) on the actual transformed domain. Its sections may then be extended by zero into the comparison bundle over

\[
\mathcal C_R\times\mathcal A_M,\qquad
\mathcal C_R=\{C:r_0(C)>R\},\qquad
\mathcal A_M=\{A:\max_I\|A_I\|_{\rm op}<M\},
\tag{12}
\]

with the complete fast fiber and the residual invariant subspace retained. This enlarges only the comparison domain. It does not assert physical normal-map injectivity on the enlarged set. The dressings and comparison coefficients are defined there independently of the physical addition map.

## Residual projected heat lemma

Put

\[
\mathscr A=T_C^{\rm dressed}+M_m(C),\qquad
\mathscr B=\frac18H_{{\rm int},m}^{D,\mathcal A_M}
+\frac r{16}Q_{\rm ref}(C).
\tag{13}
\]

The first is a direct integral over \(A\), and the second is a direct integral over \(C\). Both are nonnegative and commute with the orthogonal projection \(P_H\) onto the combined residual invariant subspace. The residual action fixes \(C\), but acts on both \(A\) and the fast fiber.

Temporarily use a finite reference Hermite bundle and relatively compact base domains; the exact compression and limit are justified below. Golden–Thompson on the invariant subspace has the positive sandwich form

\[
\operatorname{Tr}_{H}e^{-\beta(\mathscr A+\mathscr B)}
\le
\bigl\|P_H e^{-\beta\mathscr B/2}
e^{-\beta\mathscr A/2}\bigr\|_{\rm HS}^2.
\tag{14}
\]

The right side does not require either separate heat operator to be trace class on the joint base. At each fixed \(C\), the operator
\(P_H e^{-\beta\mathscr B(C)}\) on the internal-coordinate and fast space is positive, because the two factors commute. Its internal diagonal kernel is therefore positive semidefinite. This does not assert positivity of any gauge-twisted kernel.

Writing the Hilbert–Schmidt norm in (14) and using the semigroup identity in the complementary variables gives

\[
\int_{\mathcal C_R}dC\int_{\mathcal A_M}dA\,
\operatorname{tr}\!\left[
K_{\mathscr A}^{A}(C,C)
\,[P_H e^{-\beta\mathscr B(C)}](A,A)
\right].
\tag{15}
\]

The projector is allowed to be nonlocal in \(A\). Only its lack of a center-coordinate action is used in this kernel composition. The second factor in (15) is the diagonal of the projected positive operator, not a projection applied only to a fiber at fixed \(A\).

For each \(A\), finite-bundle Feynman–Kac with unitary parallel transport and scalar center mass gives

\[
0\le K_{\mathscr A}^{A}(C,C)
\le k_{C,m}^{D}(C,C)I.
\tag{16}
\]

The operator norm bound follows from unitarity; diagonal positivity follows from half-time semigroup factorization. This is the same vector-bundle estimate used in [regular-tube heat](regular-tube-heat.md#finite-bundle-heat-estimate), based on [Güneysu's vector-bundle Feynman–Kac formula](https://arxiv.org/abs/1109.0151). Taking the trace against the positive second factor in (15) proves

\[
\operatorname{Tr}_{H}e^{-\beta(\mathscr A+\mathscr B)}
\le
\int_{\mathcal C_R}dC\,k_{C,m}^{D}(C,C)\,
\operatorname{Tr}\!\left(P_H e^{-\beta\mathscr B(C)}\right).
\tag{17}
\]

This retains the entire residual projection. There is no assumption about positivity of ordered internal fermion path weights; the [actual internal path obstruction](internal-fermion-path-obstruction.md) remains compatible with the argument. Golden–Thompson is used in its usual trace form; see [Golden's original inequality](https://journals.aps.org/pr/abstract/10.1103/PhysRev.137.B1127).

At fixed \(C\), the two terms of \(\mathscr B(C)\) act on separate factors, because \(Q_{\rm ref}\) is independent of \(A\). Thus, with \(u=\beta/8\) and \(s=\beta r/16\),

\[
e^{-\beta\mathscr B(C)}
=e^{-uH_{{\rm int},m}^{D,\mathcal A_M}}
\otimes e^{-sQ_{\rm ref}(C)}.
\tag{18}
\]

No second Golden–Thompson inequality is needed.

## Exact representation sum

Decompose the canonical internal Hilbert space as

\[
\mathcal I_M
=\bigoplus_{\lambda\in\widehat H_0}
V_\lambda\otimes\mathcal M_\lambda,\qquad
H_{{\rm int},m}^{D,\mathcal A_M}
=\bigoplus_\lambda 1_{V_\lambda}\otimes h_\lambda,
\qquad
Z_\lambda(u)=\operatorname{Tr}_{\mathcal M_\lambda}e^{-u h_\lambda}.
\tag{19}
\]

Here \(\widehat H_0\) denotes the representations with trivial relative central action that occur internally. The trace \(Z_\lambda\) is a multiplicity trace: it does not include \(\dim V_\lambda\). The internal central action is trivial because internal coordinates and fermions transform by block adjoint actions.

For the reference fast degree \(j\), write

\[
\mathcal F_j
=\bigoplus_\mu V_\mu\otimes\mathbb C^{m_{\mu,j}},
\qquad
w_\mu(s)=\sum_{j\ge0}m_{\mu,j}e^{-sj}.
\tag{20}
\]

The representation types are independent of \(C\); both one-particle excitation spaces are eight copies of \(\mathcal W\oplus\mathcal W^*\). Schur orthogonality in the invariant tensor product gives exactly

\[
\mathcal Z_M^H(u,s)
:=
\operatorname{Tr}\!\left[
P_H\left(e^{-uH_{{\rm int},m}^{D,\mathcal A_M}}
\otimes e^{-sQ_{\rm ref}}\right)\right]
=\sum_{\lambda\in\widehat H_0}
Z_\lambda(u)\,w_{\lambda^*}(s).
\tag{21}
\]

In particular, the vacuum contribution is \(Z_0(u)\), exactly the product of the two canonical internal singlet Dirichlet traces. No dimension factor occurs in this vacuum or in the general sum: the invariant subspace of \(V_\lambda\otimes V_{\lambda^*}\) is one-dimensional.

The nine-dimensional relative center oscillator has frequency \(m\), so
\(\int_{\mathcal C_R}k_{C,m}^{D}(C,C)\,dC
\le[2\sinh(\beta m/2)]^{-9}\).
The sixteen real relative-center fermions give the residual-trivial factor \(256\). Equations (11), (17), and (21) prove

\[
\boxed{
Z_{\Omega_{\rm tube},N,m}^{D,\rm singlet}(\beta)
\le
\exp\!\left(\frac{56000\beta d}{r^2}\right)
\frac{256}{[2\sinh(\beta m/2)]^9}
\mathcal Z_M^H\!\left(\frac\beta8,\frac{\beta r}{16}\right).
}
\tag{22}
\]

The separation and scalar allowance are independent of \(m\). Positive mass is retained for the heat theorem. Each internal multiplicity trace can, if desired, be bounded by the same representation's full-coordinate positive-mass trace using equivariant Dirichlet enlargement. This enlargement still retains the charge label and does not turn the sum into a product of singlet traces.

## Charge penalty and first excited sector

The complete unprojected reference fast heat factor is

\[
\mathfrak F(s)
=\operatorname{Tr}_{\rm fast}e^{-sQ_{\rm ref}}
=\left(\frac{1+e^{-s}}{1-e^{-s}}\right)^{16h}
=\coth(s/2)^{16h}.
\tag{23}
\]

For a central-neutral internal highest weight \(\lambda\), use the inherited Hilbert–Schmidt Casimir \(C_\lambda\), and write

\[
\begin{aligned}
\phi_N(x)&=\frac{\sqrt{(N-2)^2+8x}-(N-2)}4,\\
h_i(\lambda)&=\frac12\sum_{a\in i}|\lambda_a|,\\
p_\lambda&=\max\{\phi_N(C_\lambda),\,2\max(h_1(\lambda),h_2(\lambda))\}.
\end{aligned}
\tag{24}
\]

Every occurrence of \(V_{\lambda^*}\) in reference degree \(j\) satisfies \(j\ge p_\lambda\). Indeed, it is a constituent of a tensor product of \(j\) cross roots. Their Casimir is at most \(2j^2+(N-2)j\), and central neutrality forces at least twice the positive weight sum of each block. These are the [Casimir and highest-weight degree estimates](cluster-charge-control.md#casimir-estimate); their proofs apply unchanged to the present reference representation.

For \(0<\alpha<1\), separating the two portions of the Boltzmann weight gives

\[
w_{\lambda^*}(s)
\le e^{-(1-\alpha)s p_\lambda}w_{\lambda^*}(\alpha s)
\le
\frac{\mathfrak F(\alpha s)}{\dim V_\lambda}
e^{-(1-\alpha)s p_\lambda}.
\tag{25}
\]

The last denominator follows because \(\dim V_\lambda\,w_{\lambda^*}(\alpha s)\) is one nonnegative summand of the full fast trace. Thus the exact factor in (22) obeys the sharper multiplicity-trace bound

\[
\mathcal Z_M^H(u,s)
\le\mathfrak F(\alpha s)
\sum_\lambda
\frac{Z_\lambda(u)}{\dim V_\lambda}
e^{-(1-\alpha)s p_\lambda}.
\tag{26}
\]

Let \(\mathcal P_{\rm int}\) act by \(p_\lambda\) on each internal isotypic component. A simpler, weaker consequence at \(\alpha=1/2\) is

\[
\boxed{
\mathcal Z_M^H\!\left(\frac\beta8,\frac{\beta r}{16}\right)
\le
\coth(\beta r/64)^{16h}
\operatorname{Tr}_{\rm int}
\exp\!\left[
-\beta\left(\frac18H_{{\rm int},m}^{D,\mathcal A_M}
+\frac r{32}\mathcal P_{\rm int}\right)
\right].
}
\tag{27}
\]

The charge penalty is introduced after the exact projected heat sum. No nonlocal penalty form is substituted on the original physical tube.

For two blocks, central neutrality also implies that the contributing fast degree is even. The first positive degree is two. Its neutral representation is

\[
\mathcal F_2^{\,U(1)}
\cong256\,\mathcal W\otimes\mathcal W^*
\cong256\,(1\oplus{\rm adj}_{n_1})
\otimes(1\oplus{\rm adj}_{n_2}).
\tag{28}
\]

The coefficient is \(64+64+128\): two bosons, two fermions, and one of each. There are eight modes of each cross orientation in each one-particle space. Omit \({\rm adj}_1\) for a rank-one block.

Let \(Z_{i,0}\) and \(Z_{i,{\rm adj}}\) be the canonical multiplicity traces of block \(i\), with the ambient coefficient \(N\), at inverse temperature \(u\). Since \(\mathcal A_M\) is a product of block domains, (21) has the exact beginning

\[
\begin{aligned}
\mathcal Z_M^H(u,s)
={}& Z_{1,0}(u)Z_{2,0}(u)\\
&+256e^{-2s}
[Z_{1,0}(u)+Z_{1,{\rm adj}}(u)]
[Z_{2,0}(u)+Z_{2,{\rm adj}}(u)]\\
&+\text{nonnegative contributions of even degrees at least four}.
\end{aligned}
\tag{29}
\]

Set \(Z_{i,{\rm adj}}=0\) whenever \(n_i=1\). Thus even the first excited correction contains actual internal adjoint multiplicity traces. This is the explicit remaining charge-sector issue in a prospective singlet recurrence.

A useful coarse vacuum remainder is, for \(0<\alpha<1\),

\[
\begin{aligned}
0\le\mathcal Z_M^H(u,s)-Z_0(u)
&\le
e^{-2(1-\alpha)s}\mathfrak F(\alpha s)
\sum_\lambda\frac{Z_\lambda(u)}{\dim V_\lambda}\\
&\le
e^{-2(1-\alpha)s}\mathfrak F(\alpha s)
Z_{{\rm int},m}^{D,\rm all}(u).
\end{aligned}
\tag{30}
\]

This proves convergence to the internal singlet trace as \(r\to\infty\) at fixed rank and fixed internal domain. The growing fast multiplicity and the charged internal traces prevent interpreting it as a rank-uniform singlet comparison.

## Moving cutoff and closure

The center connection after (6) can change reference occupation. This requires a different finite-bundle justification from one that assumes a preserved cutoff.

Let \(P_j(C)\) project onto bosonic total Hermite degree at most \(j\), at scalar frequency \(r_0(C)\), tensored with the complete cross fermion space. It is independent of \(A\), commutes with \(Q_{\rm ref}\), and is residual equivariant. The canonical internal operator therefore commutes with \(P_j(C)\) at every fixed \(C\).

Use the exact restriction of the center connection form to sections of \({\rm ran}\,P_j\). Its derivative decomposes orthogonally as

\[
\|\nabla_C^{\rm dressed}\psi\|^2
=\|P_j\nabla_C^{\rm dressed}\psi\|^2
+\|(1-P_j)\nabla_C^{\rm dressed}\psi\|^2.
\tag{31}
\]

The first term is the form of a finite-dimensional unitary connection. The second is a nonnegative multiplication form, including the derivative of \(P_j(C)\). For the finite-\(j\) heat upper bound it may be dropped, and (14)–(17) apply to the first term. This procedure does not assume that \(P_j\) is preserved by the full connection.

At fixed \(C\), the compressed operator \(\mathscr B_j\) still factors exactly as in (18). Its reference representation multiplicities are the full multiplicities with bosonic degree at most \(j\); they increase to (20). Keeping every cross fermion state in each compression is important for this monotonicity statement.

To pass to the complete space, use the exact Galerkin forms, including both terms of (31), rather than the lowered finite-bundle forms used only for the upper estimate. On a relatively compact base patch the projections have the form \(P_j(C)=D(C)P_j^0D(C)^*\), where \(D(C)\) is a smooth dilation together with an orthogonal change of center-normal frame. The differentiated dilation and all bosonic connection coefficients act by polynomials of degree at most two in fast creation and annihilation operators. Fermion coefficients are finite matrices. Smooth compact base sections with Schwartz fast dependence are a core; their Hermite truncations converge with all of these quadratic graph norms. This follows directly by the rapid decay of Hermite coefficients, including derivatives of compactly supported smooth base coefficients. A partition of unity provides the same core on the bundle.

Thus exact Galerkin semigroups converge strongly to the joint Friedrichs semigroup. The uniform upper bound and lower semicontinuity of the positive trace pass (22) to the complete fast space. Relatively compact, residual-invariant base exhaustions give the product-domain result. All cutoffs and exhaustions commute with the residual group action, so this passage also holds in the invariant subspace.

The comparison is a sum of nonnegative closed forms: the dressed center kinetic and mass, the complete canonical internal Hamiltonian, and the reference number operator. Its compact core and (11) extend the physical inequality to the actual Dirichlet closure. At no step is a signed internal multiplication operator closed after its kinetic stabilization has been discarded.

## Scope

Equation (22) is an actual physical two-block theorem with the residual Gauss constraint retained. Equations (26)–(27) give canonical charged internal traces with explicit penalties, and (29) identifies the first charged correction to the singlet vacuum term. All transformations and bounds include the full ordinary fast trace.

The physical internal amplitude condition \(M\le R/64\), narrow fast cone, and branch injectivity remain hypotheses. This note supplies neither a complete collision cover nor a bound on the charged internal multiplicity traces strong enough to close a singlet recurrence. Fixed-rank large-separation convergence in (30) cannot be exchanged with the prescribed first \(N\to\infty\) limit. No mass-uniform upper bound for the full BFSS thermal energy or completion of the original rank-first problem is claimed.

The complete thirty-one-equation source passed the [independent Gauss heat review](two-block-gauss-heat-review.md). A separate kernel reviewer and the root reviewer also read the complete source and independently passed the projected diagonal-kernel argument, exact representation sum, charge estimates, and moving-cutoff limit. No mathematical correction was required.
