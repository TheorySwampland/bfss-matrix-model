# Binary bounded center momentum

Date: 2026-10-23. Batch: 092. The [entry](../ENTRY.md) was reread in full and the current research status inspected. This note extends the matched true-normal coefficient to annular sources with bounded physical center momentum, and computes the first nonzero child–center quadratic symbol. The previously established center metric and virtual coefficients are inputs, not recalculated.

Use trace-orthonormal center coordinates $C$, their conjugate momentum $p_C$, and

$$
\kappa=\sqrt{3/2},\qquad R_c=\kappa C,\qquad
m=|R_c|,\qquad e=R_c/m,\qquad
A(R_c)=m^{-3}(I-3ee^{\mathsf T}).
\tag{1}
$$

The letter $R$ below denotes an annular scale; $R_c$ is the vector of scalar root separations. The comparison product Hamiltonian is $L=H_2+|p_C|^2/2$. All child outputs and the complete neutral Clifford fiber are retained.

## Accepted coefficient input

The [direct true-normal metric](binary-compressed-child-metric.md) gives the quadratic corrections $3|p_{B,\perp}|^2/(2m^3)$ and $9|p_{C,\perp}|^2/(2m^3)$, with zero child–center cross at this order. The [normalized kinetic return](survivor-child-kinetic-return.md) adds $-|p_B|^2/m^3$ and $-3|p_C|^2/m^3$. The latter includes the earlier [radial coefficient](binary-vacuum-coefficient.md); its transverse extension is already in the accepted return note.

The [complete chart transfer](binary-normal-chart-transfer.md) identifies the full child coefficient in the matched dressed frame as $S_{A/2}$, including its actual quartic and neutral Yukawa partners. Consequently the complete quadratic-momentum coefficient at radial order three is

$$
k_2^{(3)}
=\frac12\sum_a p_B^a\cdot A p_B^a
+\frac32p_C\cdot A p_C,
\qquad
k_{CB}^{(3)}=0.
\tag{2}
$$

The center part of (2) alone is a previously known principal coefficient. The new bounded-momentum extension also requires excluding a first-order center coefficient at the same radial order. The separate [center-source calculation](binary-center-linear-coefficient.md) supplies that exclusion, including the noncommuting Berry term, gauge-spin source, and positive graph normalization. Those terms cannot be omitted merely because (2) is already known.

## Bounded physical momentum

Take a fixed smooth annular profile $F(x)$ with Schwartz child values, with $1<|x|<2$, and allow

$$
f_{R,k}(C)=e^{ik\cdot C}R^{-9/2}F(C/R),
\qquad |k|\le P,
\tag{3}
$$

where $P$ is fixed. A complete prepared child window may be imposed on the input; no child target projection is inserted. Unlike the unmodulated annular class, (3) has physical center momentum of order one. All estimates below are uniform for $k$ in that compact set, with constants controlled by a fixed finite collection of profile and child Schwartz seminorms.

Apply the exact scalar boost before the finite fast-source expansion. It changes the center kinetic operator to

$$
e^{-ik\cdot C}T_Ce^{ik\cdot C}
=T_C+k\cdot p_C+\frac12|k|^2.
\tag{4}
$$

The constant $|k|^2/2$ occurs on both sides of the fast Sylvester equation and cancels. The added complementary source on the leading normalized fast section is $-i k\cdot Q\partial_C I$, of order $m^{-1}|k|$. Its first graph has size $m^{-2}|k|$. Its contraction with the static one-boson/one-fermion Yukawa source vanishes by fast fermion parity; its own return is precisely the accepted $-3|k|^2/m^3$ coefficient.

There is no hidden $m^{-3}k^2$ contribution from the leading Yukawa reconstruction metric. In its normalized retained operator the two terms

$$
X_Y^*\frac{|k|^2}{2}X_Y
-\frac12\left\{X_Y^*X_Y,\frac{|k|^2}{2}\right\}=0
\tag{5}
$$

cancel exactly. For the differential center kinetic operator, commuting a momentum through $X_Y=O(m^{-3/2})$ adds a center derivative, so the remaining graph connection starts at $m^{-4}$. The first center derivative of the Yukawa graph has size $m^{-5/2}$; its additional fast inverse and return have exactly this smaller order. Gauge-spin terms linear in $p_C$ likewise first return at $m^{-4}$. A center derivative of the added momentum graph enters still later. The common scalar child potential is canceled in the same finite-source Sylvester expansion, and no inverse child gap is used.

The finite-source parametrix of [the accepted Schur construction](positive-threshold-schur-coefficient.md#fixed-space-expansion) can therefore be extended by these additional boost words. Each word has finitely many oscillator excitations and polynomial child derivatives. Its residual is controlled by finitely many source seminorms and the actual fast gap, exactly as in that construction. The compact set $|k|\le P$ supplies uniform coefficients. This gives the actual finite-profile expansion

$$
\boxed{
H_{\mathrm{eff}}-L
=S_{A/2}
+\operatorname{Op}^{\mathrm W}_C\!\left(\frac32p_C\cdot A p_C\right)
+\mathcal R_4,
\qquad
\|\mathcal R_4 f_{R,k}\|
\le C_P R^{-4}\,p(F).
}
\tag{6}
$$

Here $p$ is a fixed finite Schwartz-source seminorm, and $H_{\mathrm{eff}}$ is the normalized finite reduction of the actual physical operator in the matched frame. Equation (6) is a finite-order source estimate, not an unrestricted operator-norm expansion or a long-time intertwining theorem. Weyl ordering in its center term keeps the derivative and scalar terms of that chosen representative; changing this ordering only moves known order-four and order-five terms into $\mathcal R_4$.

The chart change from the affine frame still has the center commutator $[-im^{-3}D_\perp,T_C]$. On (3) it is order $R^{-4}$, and belongs to the remainder in (6). It cannot be discarded using the old unmodulated $R^{-5}$ count. All further calculations below use the true-normal chart directly.

## First mixed quadratic coefficient

To compute the homogeneous first child jet of the mixed block, choose a commuting child tuple $B_i=b_iq_3$, where $q_3=\sigma_3/\sqrt2$, and take the child momentum in that same color. The two complex fast root planes have separation vectors and conjugate slow velocities

$$
r_s=R_c+\frac{s}{\sqrt2}b,
\qquad
v_s=\kappa p_C+\frac{s}{\sqrt2}p_b,
\qquad s=\pm1.
\tag{7}
$$

On each plane the true normal space is $r_s^\perp$. Apply the accepted Gaussian metric contraction and vacuum derivative return separately on these two independent root planes. Their sum gives the quadratic coefficient

$$
\frac12\sum_{s=\pm1}v_s^{\mathsf T}A(r_s)v_s.
\tag{8}
$$

This use of (8) computes a new first child jet of the accepted coefficients; it does not repeat their scalar-center evaluation. The true normal Gaussian is isotropic within each $r_s^\perp$, so the normal connection is an infinitesimal orthogonal rotation and annihilates that Gaussian. The fast fermion derivative is already included in the accepted return. The leading nonlinear Yukawa graph cannot change this quadratic jet: its first cross with the even derivative source vanishes by fast parity, and its remaining quadratic contributions have smaller inverse-mass order. The static magnetic perturbation has no first child jet on the commuting family.

Expand (8) to first order in $b$. The zeroth-order cross cancels between $s=+1$ and $s=-1$. The first cross is

$$
\kappa\,p_{C,i}b_kp_{b,j}\,\partial_{R_{c,k}}A_{ij}(R_c).
\tag{9}
$$

At this child degree, SU(2) covariance permits only the Kronecker pairing of the one child coordinate and the one child momentum. Thus the commuting test determines the whole scalar mixed tensor for an arbitrary child tuple, without assuming its matrices commute:

$$
\boxed{
k_{CB}^{(4)}
=\sum_a p_{C,i}B_k^ap_{B,j}^a\,\partial_{C_k}A_{ij}(R_c).
}
\tag{10}
$$

The coefficient is the neutral identity. The same pseudoreal antiunitary used in the center-source note maps the quadratic fast fiber at $B$ to that at $-B$. Its real symmetric derivative metric therefore has even center–center and child–child blocks, and an odd child–center block: a child derivative changes sign under this map, while a center derivative does not. The direct real Gaussian metric contraction has the same parity. Thus the first child jets of both diagonal blocks vanish. Their elementary color contractions agree: $\operatorname{tr}B=0$ in the center block and $\operatorname{Re}\operatorname{tr}(q_aq_bB)=0$ in the child block. At this order nonlinear slow-fast-fermion vertices do not add a quadratic-momentum Clifford tensor. Consequently (10) is the entire first-child correction to the quadratic block, while first-order and multiplication terms at radial order four remain outside this conclusion.

Direct differentiation gives its explicit form:

$$
\boxed{
\begin{aligned}
k_{CB}^{(4)}=\frac\kappa{m^4}\sum_a\bigl[&
-3B_e^a(p_C\cdot p_B^a)
-3(p_C\cdot B^a)p_{B,e}^a\\
&-3p_{C,e}(B^a\cdot p_B^a)
+15p_{C,e}B_e^ap_{B,e}^a\bigr].
\end{aligned}}
\tag{11}
$$

Equations (10)–(11) describe the degree-two principal symbol. Their Hermitian realization uses Weyl ordering in both center and child variables. Child differentiation of the displayed coefficient produces first-order center terms at the same radial order, so a principal-symbol calculation alone does not settle the full first-order coefficient. It is not legitimate to replace $B^ap_B^a$ by an unordered operator and call the entire order-four reduction complete.

## Joint coordinate coefficient

There is a useful check and a concrete way to organize the terms already identified. Since $A(R_c)=-\nabla_{R_c}^2(m^{-1})$, its first derivative is fully symmetric. Put

$$
Q(C,B)=-\frac2m+\frac12\sum_a B^a\cdot A(R_c)B^a.
\tag{12}
$$

The center kinetic contribution to $-\frac12[L,[L,Q]]$ from $-2/m$ has principal symbol $\frac32p_C\cdot A p_C$, since $\kappa^2=3/2$. Its child part is exactly $S_{A/2}$. Its mixed principal symbol is (10), by the full symmetry of $\partial A$. Thus every term established above agrees with the corresponding part of this one concrete coordinate coefficient.

For example the underlying vector field has

$$
v_B^a=\frac12A B^a,
\qquad
v_C=\frac32\frac C{m^3}
+\frac14\nabla_C\sum_a B^a\cdot A B^a.
\tag{13}
$$

Its symmetric derivative has the kinetic blocks (2) and (10), and its action on the full child potential gives the already established quartic and Yukawa partners. The remaining pure-center term from the child quadratic part of (12) starts at $m^{-5}p_C^2$ and is not identified with the actual physical coefficient here. Nor does (12) determine the uncomputed first-order, Clifford, or multiplication terms of radial order four. It is a consistency and completion ledger for the terms calculated independently, not a substitute for their physical reduction.

The new result is the bounded-carrier-momentum expansion (6) and the nonzero actual mixed quadratic tensor (10)–(11), with its full color extension and explicit frame. The rest of the order-four operator, a uniform estimate for unrestricted center-momentum superpositions, higher graph coefficients and exponential-window propagation remain open. No earlier coefficient or certificate was rerun. The new deductions await independent review.
