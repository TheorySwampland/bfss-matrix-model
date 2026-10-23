# Core weight five charge incidence

Date: 2026-10-23. Batch: 083. Status: the pure scalar normal average has no weight-five term in a symmetry-preserving gauge, but the complete fixed-charge cell has a nonzero weight-five angular incidence. On the actual fixed physical representation that incidence is bounded by \(h_BQ^2\), because its charge is the complete bosonic Noether moment. The unit [ENTRY](../ENTRY.md) was reread in full. The accepted [cubic normal form](averaged-cubic-core.md), [weighted quartic cell](weighted-quartic-core-operator.md), and [physical induced section](squeezed-quantum-core.md#fixed-type-section-and-half-return) are inputs; their tensor calculations and certificates are not repeated.

The distinction between a pure normal polynomial and the complete charge-dependent symbol is essential. Combined scalar symmetries force the averaged \(Q^5\), \(Q^3P\), and \(QP^2\) terms to vanish. They allow \(\ell Q^2\), where \(\ell\) is a broken-group charge. The existing shear–active-spin-one charge cell gives an explicit nonzero coefficient of that term. Nevertheless the complete physical charge has norm \(O(h_B)\) at fixed total Spin(9) type and gauge singlet, so this coefficient does not require a \(\delta^5\) remainder on that physical sector.

The resulting supported power counting is \(\delta^6+h_B\delta^2+h_B^2\) after the remaining oscillatory scalar weight-five term is removed and the fast derivative is ordered onto its kernel. A uniform quantum implementation of those transformations is a separate estimate. No sixth-weight coefficient on the oscillatory axial ray is evaluated here, and no optimal breakdown radius is claimed.

## Weight and actual scalar symmetry

Use the core semiclassical parameter \(h_B\), with the accepted weights

$$
w(Q)=1,\qquad w(P)=2,\qquad
w(\ell)=w(\tau)=w(h_B)=3.
\tag{1}
$$

Here \(Q=(s,c,a,b)\), \(P\) denotes its canonical normal momentum, \(\ell\) is the complete body component of the bosonic broken-group momentum, and \(\tau\) is the fast momentum after centering the chosen fast action.

The actual scalar configuration representations and canonical-conjugation signs are

$$
E=V_2^+\oplus V_3^-\oplus V_1^-
\oplus(V_2\otimes\mathbb R^6)^-.
\tag{2}
$$

The half-return normal map acts identically on coordinate and momentum halves as

$$
B(s,c,a,b)=(-s,c,-a,-R_6b),
\qquad
R_6=\operatorname{diag}(-1,1,1,1,1,1).
\tag{3}
$$

Take the turning point of the breathing orbit as fast time zero. Its physical configuration profiles have time parities

$$
Z_Q(t)=s+q(t)c+q(t)r(t)a+r(t)b,
\qquad
(s,c,a,b)\text{ have parities }(+,+,-,-).
\tag{4}
$$

The displayed Floquet frame in the cubic note gives the opposite parities for the conjugate momentum columns. Therefore scalar time reversal has the normal action

$$
\mathcal T:
\begin{cases}
Q=(s,c,a,b)\mapsto(s,c,-a,-b),\\
P=(p_s,p_c,p_a,p_b)\mapsto(-p_s,-p_c,p_a,p_b),
\end{cases}
\qquad
t\mapsto-t.
\tag{5}
$$

It is anti-symplectic on the normal variables. The actual bosonic Hamiltonian is invariant under this reversal. No antiunitary statement about the Clifford coefficient is inferred.

The scalar normal gauge can retain (2)–(5). In a periodic homological equation, the zero-mean primitive of a reversal-even source is reversal-odd; its Hamiltonian flow commutes with the anti-symplectic reversal. The same statement holds for the accepted full cubic inverse including the nilpotent free drift. Compact connected symmetry, canonical conjugation, and half-return act symplectically and preserve the chosen zero-mean primitive. Thus the scalar normal-form transformations may be chosen equivariant under all of these operations. Their surviving fast averages inherit the stated parity. This is a statement about that symmetry-preserving gauge, not every arbitrary nonlinear coordinate expression.

## Pure weight-five average

Consider a scalar invariant monomial made only from \(Q,P\), of ordinary polynomial degree at most five. Let \(n_s,n_c,n_a,n_b\) count all coordinate and momentum factors in the four blocks, and let \(n_P\) count its momentum factors.

The central element \(-I_6\in SO(6)\) requires

$$
n_b=0\pmod2.
\tag{6}
$$

At this degree its \(SO(6)\)-invariant tensor is also invariant under \(R_6\). An elementary way to see this is to apply sign reversal of any two spatial axes, which belongs to \(SO(6)\). A nonzero tensor component must then have the same index-count parity in all six axes. With fewer than six spatial slots they cannot all be odd, so they are all even. A single-axis reflection consequently acts trivially. This avoids assuming an unproved parity of a possible six-index orientation tensor.

Canonical conjugation and the half-return give, respectively,

$$
n_c+n_a=0\pmod2,
\qquad
n_s+n_a=0\pmod2.
\tag{7}
$$

Time reversal contributes one additional minus for each momentum column, so

$$
n_a+n_b+n_P=0\pmod2.
\tag{8}
$$

Combining (6)–(8),

$$
n_s\equiv n_c\equiv n_a\equiv n_P\pmod2,
\qquad
n_Q=n_s+n_c+n_a+n_b-n_P=0\pmod2.
\tag{9}
$$

Since the pure normal weight is \(n_Q+2n_P\), it is even. The complete pure weight-five list is

$$
Q^5,\qquad Q^3P,\qquad QP^2.
\tag{10}
$$

Every entry has odd coordinate count and is excluded. Thus

$$
\boxed{
\left\langle H_{5,\mathrm{pure}}(t,Q,P)\right\rangle_t=0.
}
\tag{11}
$$

The instantaneous weight-five jet need not vanish. Equation (11) permits its removal by one further periodic scalar homological transformation. It does not permit discarding it before that transformation, especially on a growing profile.

The argument retains every physical normal block and does not use a smooth zero-moment quotient. It also does not imply that the matrix-valued \(h_BQ^2\) or \(h_BP\) terms vanish: their Clifford tensor transforms in addition to their scalar polynomial, and scalar time reversal has not been extended to a symmetry of that full matrix system.

## Allowed charge channel

The broken-group representation in the quartic cell is

$$
\mathfrak m=V_1^+\oplus V_2^-
\oplus(V_1\otimes\mathbb R^6)^+.
\tag{12}
$$

Its three parts are, respectively, the relative active rotation, broken gauge rotation, and mixed spatial rotation. Denote the corresponding charge by \((\ell_1,\ell_2,\ell_{\mathrm{mix}})\). All are odd under scalar time reversal. Under the half-return normalizer their body components transform as

$$
\ell_1\mapsto\ell_1,\qquad
\ell_2\mapsto\ell_2,\qquad
\ell_{\mathrm{mix}}\mapsto-R_6\ell_{\mathrm{mix}}.
\tag{13}
$$

For (13), the normalizer commutes with active rotations, acts trivially on the gauge factor, and reverses the active leg of a mixed spatial rotation while applying \(R_6\) to its perpendicular leg.

The weight-five scalar \(\ell Q^2\) invariants allowed by the three parities are

$$
\ell_2\cdot(s\otimes a)_{V_2},
\qquad
\ell_{\mathrm{mix}}\cdot(c\otimes b)_{V_1\otimes\mathbb R^6}.
\tag{14}
$$

The indicated Spin(3) tensor products contain their target representation once. All other two-profile combinations are excluded by their conjugation, half-return, time, or spatial-index parity. In particular the first term in (14) is even under every actual scalar symmetry: \(s a\) and \(\ell_2\) are both odd under canonical conjugation and time reversal, while each is half-return even.

The possible weight-five \(\ell P\) scalar is excluded already by (2) and (12). The only matching Spin(3) pairs are \(V_1^+\) with \(p_a\in V_1^-\) and \(V_2^-\) with \(p_s\in V_2^+\); their conjugation signs disagree. The mixed spatial charge has no matching normal momentum representation. This restates the actual representation incidence, not an estimate obtained by setting angular momentum to zero.

## Fixed-charge cell

The accepted periodic-cell calculation has

$$
\mathcal J_AW+\mathcal B_A\Omega=\mathcal C_Q,
\qquad
\mathcal S
=A^2\mu G-\mathcal B_A^*\mathcal J_A^\dagger\mathcal B_A
=-\frac{A^2}{\mu}G,
\tag{15}
$$

and

$$
d(Q)=j(Q)+\mathcal B_A^*\mathcal J_A^\dagger\mathcal C_Q.
\tag{16}
$$

These are exactly the objects in the quartic note. Since \(\mathcal B_A\Omega=-2\Omega X_0'\), the plus sign before \(\mathcal B_A^*\) in (16) is its component formula \(d_\alpha=j_\alpha-2\langle\xi_\alpha X_0',\mathcal J_A^\dagger\mathcal C_Q\rangle\). Eliminating \(W\) in the averaged Lagrangian gives

$$
L_{\mathrm{eff}}(Q,\Omega)
=-\langle V(Z_Q)\rangle
-\frac12\langle\mathcal C_Q,\mathcal J_A^\dagger\mathcal C_Q\rangle
+\Omega\cdot d(Q)+\frac12\Omega^{\mathsf T}\mathcal S\Omega.
\tag{17}
$$

The derivative with respect to the actual group drift is the bosonic Noether charge of the relative loop:

$$
\frac{\partial L_{\mathrm{eff}}}{\partial\Omega}
=d(Q)+\mathcal S\Omega.
\tag{18}
$$

Thus keeping prescribed charge \(\ell\), instead of setting it to zero, means taking the Routhian \(L_{\mathrm{eff}}-\Omega\cdot\ell\). Its stationarity equation is

$$
\Omega=\mathcal S^{-1}(\ell-d(Q)).
\tag{19}
$$

Taking minus its stationary value, in the same fixed-action convention as the accepted quartic potential, gives the complete charge contribution through the orders at issue:

$$
\boxed{
H_{\mathrm{charge}}(Q,\ell)
=-\frac{\mu}{2A^2}
(\ell-d(Q))^{\mathsf T}G^{-1}(\ell-d(Q)).
}
\tag{20}
$$

Its expansion consists of the accepted quartic term, a weight-five cross term, and a weight-six charge square:

$$
-\frac{\mu}{2A^2}d^{\mathsf T}G^{-1}d
\quad+\quad
\frac{\mu}{A^2}\ell^{\mathsf T}G^{-1}d
\quad-\quad
\frac{\mu}{2A^2}\ell^{\mathsf T}G^{-1}\ell.
\tag{21}
$$

The leading quadratic \(d(Q)\), and the constant matrix \(\mathcal S\), suffice for the \(\ell Q^2\) coefficient. Higher shape corrections to the inertia or to \(d\) contribute \(\ell Q^3\), \(\ell^2Q\), or pure degree-five terms; they cannot alter the coefficient of \(\ell Q^2\) in this cell gauge.

The actual example already evaluated in the quartic cell uses

$$
S=\operatorname{diag}(1,-1,0),\qquad
s_i=S_{ij}T_j,
$$

$$
a_{i,jk}=\delta_{ij}\delta_{k3}
+\delta_{ik}\delta_{j3}
-\frac23\delta_{jk}\delta_{i3},
\qquad
Z=u s+vqr a.
\tag{22}
$$

For the broken gauge generator \(\xi_*=E_{12}+E_{21}\), that accepted calculation gives \(G_{**}=12\), \(d_*=16uv\) at amplitude one, with the other components zero in an orthogonal generator basis. The stated amplitude scaling of the same cell gives \(d_*=16Auv\). Therefore the new cross coefficient in (21) is

$$
\boxed{
H_{5,\mathrm{charge}}
=\frac{4\mu}{3A}\ell_*uv
=\frac{\mu}{A\sqrt{15}}\ell_*UV,
\qquad
U=2u,\quad V=\sqrt{\frac{20}{3}}\,v.
}
\tag{23}
$$

It is nonzero since \(A,\mu>0\). This is an actual coefficient of the complete fixed-charge normal cell, rather than a merely allowed invariant. It vanishes on the exact oscillatory \(s,c\) axial ray because that ray has \(a=0\); no regularization coefficient on that ray is inferred from (23).

## Complete physical moment bound

The \(\ell\) in (18)–(23) is the conserved bosonic Noether moment, including the response of the normal profile and the eliminated cell variables. It is not a bare mechanical group covector with an orbital correction omitted. Its physical quantum realization has an exact bound at the fixed ordinary type.

Let \(\mathsf J_{\mathrm{tot}}\), \(\mathsf J_{\mathrm{bos}}\), and \(\mathsf J_{\mathrm F}\) denote the dimensionless generators of the full gauge and Spin(9) actions. On the actual physical sector,

$$
\mathsf J_{\mathrm{bos}}
=\mathsf J_{\mathrm{tot}}-\mathsf J_{\mathrm F},
\qquad
\mathsf J_{\mathrm{tot,gauge}}=0.
\tag{24}
$$

The total Spin(9) type is the fixed \(\lambda_0=(6,6,6,0)\), so its total Casimir is fixed on the entire multiplicity space. The fermion module is finite dimensional. For an orthonormal Lie algebra basis, (24) consequently gives

$$
\sum_\alpha
\|h_B\mathsf J_{\mathrm{bos},\alpha}\psi\|^2
\le
2h_B^2\left(C_2(\lambda_0)+C_{\mathrm F}\right)\|\psi\|^2.
\tag{25}
$$

Here \(C_{\mathrm F}\) is a finite bound for the sum of the fermion-generator squares, including the gauge part. Changing to body components is an orthogonal adjoint rotation, and selecting broken components cannot increase the complete vector norm. The corresponding coordinate/half-density ordering term, when present, is also a bounded multiple of \(h_B\). Thus

$$
\boxed{
\|\widehat\ell\,\psi\|_{\ell^2_\alpha L^2}
\le C_{\lambda_0,\mathscr F}h_B\|\psi\|.
}
\tag{26}
$$

The same fact is visible directly in the actual induced section

$$
\mathscr I_\phi(g,Q)=U_{\mathscr F}(g)\phi(Q)D_{\lambda_0}(g)^{-1}.
\tag{27}
$$

A right body derivative along \(g\exp(t\xi)\), with the bundle coordinate \(Q\) held in its specified trivialization, gives the finite left-minus-right generator

$$
h_B\bigl(
-i\,dU_{\mathscr F}(\xi)\phi
+i\,\phi\,dD_{\lambda_0}(\xi)
\bigr).
\tag{28}
$$

On an associated-bundle chart, a covariant momentum can instead be written as a group derivative plus a quadratic normal orbital term \(QP\). Equations (24)–(28) concern their complete sum. Dropping the orbital term would give the wrong physical generator; estimating it separately as an arbitrary \(QP\) operator would miss the exact fixed-type bound. Stabilizer covariance supplies the analogous equality between its normal orbital generator and the finite coefficient action. The exact equivariant transfer preserves these total-moment identities.

For the symmetrically ordered cross term in (21), the commutator of a physical moment with its quadratic equivariant coefficient has size \(h_BQ^2\). This follows because the group derivative of the quadratic tensor \(d(Q)\) is again a quadratic tensor; no inverse normal radius occurs. Therefore, on a physical profile supported in \(|Q|\lesssim\delta\),

$$
\boxed{
\left\|
\frac{\mu}{2A^2}
\sum_\alpha
\bigl(
\widehat\ell_\alpha(G^{-1}d)_\alpha
+(G^{-1}d)_\alpha\widehat\ell_\alpha
\bigr)\psi
\right\|
\le C h_B\delta^2\|\psi\|.
}
\tag{29}
$$

The charge square in (21) is \(O(h_B^2)\) on the same sector. Thus the actual nonzero coefficient (23) is retained, but its quantum norm scale is \(h_B\delta^2\), not a compulsory \(\delta^5\).

## Fast derivative and matrix remainder

The scalar symmetries alone allow the weight-five terms

$$
\tau|s|^2,\qquad\tau|c|^2,\qquad
\tau|a|^2,\qquad\tau|b|^2.
\tag{30}
$$

They should not be declared absent by the parity argument (6)–(11). The action-dependent quadratic Floquet normalization can remove pure \(Q^2\) terms throughout the fast-action family, but a growing-profile argument need not depend on an unstated use of that family normalization.

After the fast orbit and its full matrix transport have been conjugated out, the prepared coefficient belongs to the fast kernel. Write \(\tau=h_BD_t\) in that representation. Right-ordering a possible term \(A_2(t,Q)\tau\) makes its leading action vanish on that coefficient. Its symmetric-ordering correction is

$$
\frac12[\tau,A_2(t,Q)]
=-\frac{ih_B}{2}\partial_tA_2(t,Q),
\tag{31}
$$

of size \(h_B\delta^2\). This retains the coefficient derivative rather than setting the original term to zero. If the coefficient is not in the fast kernel, its actual fast derivative must remain in the estimate.

The full Clifford normal form has possible \(h_BQ^2\) and \(h_BP\) terms. Quadratic changes in physical position and the momentum columns in the Floquet frame already occur at these weights in the accepted fermion analysis. Their matrix symmetry does not reduce to the scalar parity calculation, and their actual contributions remain of size \(h_B\delta^2\) on a weighted phase window \(|P|\lesssim\delta^2\). Scalar or matrix ordering terms of size \(h_B^2\) are retained as well.

## Supported radius count

Suppose the actual finite quantum transformations have removed the oscillatory pure scalar weight-five jet, preserve the complete moment identity, and give uniform symbol/operator remainder estimates on

$$
|Q|\lesssim\delta,\qquad
|P|\lesssim\delta^2,
\qquad
|\tau|\lesssim\delta^3,
\qquad
\delta\ll1.
\tag{32}
$$

Equations (11), (29), and (31) then support the remainder scale

$$
\boxed{
\delta^6+h_B\delta^2+h_B^2
}
\tag{33}
$$

on the actual fixed physical sector. Equation (33) is not inferred from pointwise symbol size alone; the required uniform quantization and propagated-profile bounds belong to the stipulated finite-transfer implementation.

With the original core squeeze

$$
Q=h_B^{1/3}Y,\qquad
P=h_B^{2/3}D_Y,\qquad
|Y|\lesssim L,\quad |D_Y|\lesssim L^2,
\qquad
\delta=h_B^{1/3}L,
\tag{34}
$$

the remainder divided by the quartic core scale is

$$
h_B^{-4/3}
\bigl(\delta^6+h_B\delta^2+h_B^2\bigr)
=
h_B^{2/3}L^6+h_B^{1/3}L^2+h_B^{2/3}.
\tag{35}
$$

In a unit-normalized fixed-window operator estimate, \(L=o(h_B^{-1/9})\) is therefore a sufficient common vanishing regime. A finite current-carrying Poisson chain has different bulk and terminal normalization factors; its admissible radius follows only after those factors are inserted into its actual source estimate. Equation (35) is not an upper bound on every possible transfer radius or a proof that a sixth-order coefficient is nonzero.

The scalar sixth-weight terms are symmetry allowed. Their actual values on the escaping \(s,c\) ray remain uncomputed. The present result identifies which nominal weight-five terms vanish, exhibits the nonzero charge incidence, and proves why the complete fixed-type moment makes that incidence compatible with the improved physical remainder count.
