# Binary neutral quartic contraction

Date: 2026-10-25. Batch: 096. The [entry](../ENTRY.md) was read in full and the current status inspected. The frozen fast-core contraction posed in the [fifth-order ledger](binary-fifth-order-neutral-quartic-ledger.md) is nonzero. Its entire center-color sector cancels, while three pure-child invariant tensors survive. This is an actual evaluation of the specified frozen expression, with the gauge and normalization terms retained. Its completion to the full physical order-five differential coefficient remains separate.

## Result and convention

At a fixed center direction, write the neutral Majoranas as $s_a^A,c_a^{\dot A}$ in the two eight-dimensional chiral spinors, with child colors $a=1,2,3$. Use the invariant definitions in [the complete sixteen-element basis](binary-neutral-quartic-invariant.md#explicit-invariant-basis), and fix the generator normalization

$$
T^s_{ij}=(\Gamma_i\Gamma_j)|_{8_s},
\qquad
T^c_{ij}=(\Gamma_i\Gamma_j)|_{8_c},
\qquad 1\le i<j\le8.
\tag{1}
$$

These generators have no factor $1/2$. In particular $v^\tau=\sum_aM^\tau_{aa}$ and $t^\tau_{ab}=M^\tau_{ab}-\delta_{ab}v^\tau/3$, with the adjoint pairing summed over $i<j$. Every quartic product below means its pure exterior, or equivalently Clifford-grade-four, component. No lower Clifford grade is silently included.

With the actual $W,G,P,R,Z$ of the frozen ledger, the result is

$$
\boxed{
\left[-Z^*RZ+\frac14PWGWP\right]_{\mathrm{Cl}\,4}
=-\frac72\,y^s\cdot y^c
-\frac16\,v^s:v^c
+\frac14\sum_{a,b}t^s_{ab}:t^c_{ab}.
}
\tag{2}
$$

Restoring the radius multiplies (2) by $m^{-5}$. The result can also be written as

$$
-\frac72\,y^s\cdot y^c
+\frac14\sum_{a,b}M^s_{ab}:M^c_{ab}
-\frac14v^s:v^c.
\tag{3}
$$

All center-degree-one, center-degree-two and center-degree-four coefficients vanish. The pure $s^4$ and $c^4$ coefficients also vanish. Thus the surviving tensor is entirely in the pure-child $s^2c^2$ component. It vanishes on a single neutral child-color restriction, but that restriction does not determine the nonabelian child tensor.

## Normalized frozen expression

After normal rescaling, the frozen operator is $m(h_0+\lambda W+\lambda^2G)$ with $\lambda=m^{-3/2}$. The vacuum complement inverse is $R=Qh_0^{-1}Q$. The Yukawa source creates one boson and one fast fermion, so $RWP=WP/2$. The connected second source and normalized fourth return are

$$
Z=Q\left(G-\frac12W^2\right)P,
\qquad
K_4=-Z^*RZ+\frac14PWGWP-\frac12\{M_2,K_2\}.
\tag{4}
$$

The accepted reconstruction metric is $M_2=48I$, and $K_2$ has neutral Clifford degree at most two. The last term of (4) therefore has no grade-four component. This accepted metric is an input; its previous calculation is not rerun.

Writing the physical gauge operator as $G=\tfrac12\sum_ag_a^2$ makes the second term in (4) a positive quadratic form:

$$
\frac14PWGWP=\frac18\sum_a(g_aWP)^*(g_aWP).
\tag{5}
$$

Both the sign in front of the connected-source norm and the factor in (5) enter the calculation. Four Yukawa vertices alone would not produce (2).

The connected source has only three excitation sectors. If $Z_{n_b,n_f}$ denotes its component, then

$$
Z^*RZ
=\frac12Z_{2,0}^*Z_{2,0}
+\frac12Z_{0,2}^*Z_{0,2}
+\frac14Z_{2,2}^*Z_{2,2}.
\tag{6}
$$

The vacuum sector is removed before taking the norm. The other positive form in (5) is obtained by applying $g_a$ to the one-boson/one-fast-fermion source. No full Fock-space matrix is required.

## Pair amplitude evaluation

The [new self-contained script](binary-neutral-quartic-contraction.py) constructs the real gamma matrices and actual trace-orthonormal SU(3) color vertices directly. It does not import or execute a previous coefficient script. The fast covariance is $(I+\Gamma_e\otimes J)/2$. Its two root planes are represented by ordinary fermion creation and annihilation operators, preserving both terms when a product acts on the vacuum.

Expand a connected source in neutral exterior pairs,

$$
Z=\sum_{p<q}z_{pq}\eta_p\eta_q+\text{lower neutral grade}.
\tag{7}
$$

For $p<q<r<s$, the grade-four coefficient of $-Z^*RZ$ is

$$
2\operatorname{Re}\left(
\langle z_{pq},Rz_{rs}\rangle
-\langle z_{pr},Rz_{qs}\rangle
+\langle z_{ps},Rz_{qr}\rangle
\right).
\tag{8}
$$

The positive norm in (5) has the opposite sign in this exterior-pair formula. This sign follows from $(\eta_p\eta_q)^*=-\eta_p\eta_q$; replacing the pair adjoint by a scalar conjugate would change the answer.

Factoring $\sqrt3$ from each external center-color Majorana makes the vertex amplitudes Gaussian integers with fixed rational denominators. The script represents $16z_{pq}$ and $4\sqrt2(g_aW)_{pq}$ by Gaussian-integer sparse arrays. A two-boson state with repeated mode carries its correct norm factor two. Multiplying the three inverse energies in (6) by four gives integer weights $2,2,1$. Thus all contractions reduce to exact integer sums divided by $512$, with the external factor $(\sqrt3)^j$ restored for center degree $j$.

The code enforces bounds on array size and integer components that keep every product and accumulated real or imaginary integer below the exact binary64 integer range. The final invariant solve uses exact rational and algebraic arithmetic. No finite-difference derivative or tolerance-based zero is used.

## Complete invariant determination

The accepted invariant target has dimension sixteen. The script constructs all sixteen basis tensors, then selects sixteen monomial coefficient functionals. Their exact evaluation matrix has

$$
\operatorname{rank}=16,\qquad
\det=-28311552.
\tag{9}
$$

Consequently these functionals determine the complete invariant tensor, rather than testing a special neutral polarization. The sparse source calculation uses fifty-seven neutral pairs in total. Covariance follows from the actual gamma and color contractions; the determining system then gives the full coefficient.

The [exact recorded output](binary-neutral-quartic-contraction.json) separates the two physical quadratic forms:

| Invariant | $[-Z^*RZ]_4$ | $[PWGWP/4]_4$ | Total |
| --- | ---: | ---: | ---: |
| $y^s\cdot y^c$ | $-4$ | $1/2$ | $-7/2$ |
| $u^s:u^c$ | $-9/16$ | $9/16$ | $0$ |
| $u^s:v^c$ | $-3/16$ | $3/16$ | $0$ |
| $v^s:u^c$ | $-3/16$ | $3/16$ | $0$ |
| $v^s:v^c$ | $-11/48$ | $1/16$ | $-1/6$ |
| $\sum_a z_a^s:z_a^c$ | $-3/4$ | $3/4$ | $0$ |
| $3\sum_{a,b}t^s_{ab}:t^c_{ab}$ | $1/12$ | $0$ | $1/12$ |

The other nine basis coefficients vanish in each column separately. The factor three in the last table row is only the integer basis normalization used by the script; converting it gives the coefficient $1/4$ in (2).

## Physical completion still required

Equation (2) is the frozen core, with slow differential words excluded. The full physical coefficient cannot be identified by setting $B=0$ before applying the differential and Gauss reduction. Two concrete obligations have been identified.

First, the actual $B^2p_B^2/m^5$ symbol can contain orbital Gauss contractions. On physical fields the full constraint is $L_{\mathrm{child}}+J_{\mathrm{neutral}}=0$, so an orbital square can trade into a neutral quartic together with its lower Clifford contractions. The [exact Gauss identities](binary-neutral-quartic-gauss.md) keep those scalar and current terms. They do not delete the three surviving tensors in (2).

Second, the leading momentum reconstruction graph is of size $m^{-2}p_B$. Its Sylvester commutator with the actual child Yukawa potential contains

$$
[V_F,p_{B_i^a}]=i\,\partial_{B_i^a}V_F.
\tag{10}
$$

The induced static graph has size $m^{-3}\partial_BV_F$ and neutral grade two. Its norm and cross with the connected core graph can therefore enter grade four at order $m^{-5}$. These terms must be evaluated with the higher graph and positive normalization; the square of this graph alone is not a physical potential. Ordinary derivatives of the first Yukawa graph are not a substitute for this commutator source.

The separate [physical source inventory](binary-fifth-order-differential-source.md) and [exact force-frame contraction](binary-neutral-force-frame.md) now complete the direct Cartesian constant quartic by adding the normalized derivative term. The physical current sectors and their ordered Gauss reorganization remain open. Equation (2) alone therefore gives neither that full Cartesian quartic nor a nonzero physical invariant after all permissible coordinate and Gauss reorganizations. The complete source remainder remains $O(R^{-5})$. No supersymmetry or nonrenormalization assertion is used to infer a cancellation. The new finite contraction and deductions await independent review.
