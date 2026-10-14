# Compact core resolvent certificate

Date: 2026-10-14. Batch: 043. Status: actual compact trial vectors give finite positive Gram certificates for the complete Clifford core response at positive imaginary energy. The full weighted normal operator evaluates their leading terms without a choice of normal self-adjoint extension. The leading charge-leakage variance and the finite-height parity comparison are also identified. The real outgoing limit remains unresolved. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. Inputs are the [weighted quartic transfer](weighted-quartic-core-operator.md), the [compact Clifford frame](compact-clifford-core-frame.md), and its [parity resolvent identity](compact-core-parity-width.md). The companion [charge-background factorization](compact-charge-background-factorization.md) identifies the actual one-source background response. No distant interface or uncomputed background inverse is used in the certificate below.

The new [high-angular compact profile](high-angular-compact-core.md) is an explicit available input: its ordinary type is $(10,10,10,0)$, and every ordinary constituent of its full Clifford completion has third row at least six. The finite-height argument also applies to the older core. For the new core the established outgoing matching theorem applies to every retained constituent, with its existing pole qualifications; the unresolved limit below concerns quantitative control of that response.

## Physical trial identity

Use the unitary scaling of the physical BFSS Hamiltonian and write

$$
E=h^{-4/3},\qquad H_E=EP_h,\qquad
R_h(\zeta)=(H_E-E-\zeta)^{-1},\qquad
\operatorname{Im}\zeta=\eta>0.
\tag{1}
$$

$H_E$ is self-adjoint and unitarily equivalent to the original Hamiltonian. Its resolvent satisfies the exact bound $\|R_h(\zeta)\|\le\eta^{-1}$. The scale in (1) is an imaginary energy of order one for the original BFSS problem, or $h^{4/3}\eta$ for $P_h$.

Let $f_h$ be a normalized column of the complete compact frame. Choose any finite collection of actual smooth compact physical trial vectors $w_{j,h}$, and put

$$
t_{j,h}=(H_E-E-\zeta)w_{j,h},\quad
W_{ij,h}=\langle t_{i,h},t_{j,h}\rangle,\quad
b_{i,h}=\langle t_{i,h},f_h\rangle,\quad
q_{i,h}=\langle w_{i,h},f_h\rangle.
\tag{2}
$$

The inner product is linear in its second entry. Discard any linear dependence among the $w_{j,h}$. If $G_{ij,h}=\langle w_{i,h},w_{j,h}\rangle$, self-adjointness gives

$$
W_h\succeq\eta^2G_h>0.
\tag{3}
$$

All quantities in (2) are integrals of compact functions obtained by applying the actual BFSS differential operator. In particular they require no scattering solution. The least-squares coefficients are $c_h=W_h^{-1}b_h$. The exact resolvent identity gives

$$
R_hf_h-\sum_jc_{j,h}w_{j,h}
=R_h\left(f_h-\sum_jc_{j,h}t_{j,h}\right).
$$

Consequently the actual scalar response has the finite certificate

$$
\boxed{
\left|\langle f_h,R_h(\zeta)f_h\rangle
-q_h^*W_h^{-1}b_h\right|
\le\frac{\sqrt{1-b_h^*W_h^{-1}b_h}}{\eta}.
}
\tag{4}
$$

The expression under the square root is the squared norm of an explicitly specified physical residual and is nonnegative. Verified integration errors can be included directly in the Gram and residual evaluations. Formula (4) is an exact finite-$h$ certificate, not an asymptotic replacement of an unknown inverse by a favorable constant.

If the disk in (4) has center $c$, radius $r$, and $|c|>r$, the recomputed scalar Feshbach function is enclosed by the reciprocal disk with center $\overline c/(|c|^2-r^2)$ and radius $r/(|c|^2-r^2)$. Here the scalar function removes the entire applicable carrier copy, as in the complete frame construction. This inversion concerns a nonreal response and does not assert an outgoing real zero.

## Normal trial prescription

Let $\mathcal D_0$ be the inherited compact equivariant normal domain and write $K=\mathcal K_4$ for its full 45-dimensional differential operator. Use an unnormalized linear version $U_h$ of the physical transfer. For every fixed finite family of profiles in $\mathcal D_0$,

$$
\begin{aligned}
\langle U_h\phi,U_h\psi\rangle
&=\langle\phi,\psi\rangle+O(h^{1/3}),\\
(H_E-E-\zeta)U_h\psi
&=U_h(K-\zeta)\psi+O_\psi(h^{1/3}).
\end{aligned}
\tag{5}
$$

The norm statement follows from the existing graph-FIO amplitude and the order-$h^{1/3}$ periodic correction. The second line is the weighted transfer multiplied by $E$; replacing its leading map by $U_h$ changes the result by another $O(h^{1/3})$ term on a fixed profile. These statements use only a finite family and impose no uniform estimate on expanding profile support.

Write a raw column of the completed frame as

$$
f_h=\frac{A_hU_h\phi}{n_h},\qquad
n_h=\|A_hU_h\phi\|.
\tag{6}
$$

Here $A_h$ is precisely the cleared polynomial/Haar operator of the frame construction. It is a finite sum of integral-power Hamiltonian and charge products, followed by physical rotations and a compact-group integral. It commutes exactly with $P_h$, and its action on the fixed semiclassical wavefront set has uniformly bounded finite graph norms. Its selected normalization is bounded below. A subsequence keeps the finite occupation, superspin, and carrier indices fixed.

There is a concrete leading operator $A_0$ on the normal coefficient space: in the cleared formula replace $P_h$ by the principal orbit energy $1$, replace every $Q_{\alpha,h}$ by its principal charge symbol on the breathing orbit in the transported fermion frame, and keep the specified rotation integral. The charge symbols satisfy the energy-one Clifford relation. Their constancy in the transported frame follows from the order-$h$ part of $[P_h,Q_{\alpha,h}]=0$, namely

$$
\frac{d}{dt}q_\alpha(t)
+i[V_F(X_0(t)),q_\alpha(t)]=0.
\tag{7}
$$

Thus (7) is compatible with the actual orbit transport $U'(t)=-iV_F(X_0(t))U(t)$. This prescription retains all physical rotation and fermion factors; it does not freeze one fermion eigenstate or discard the superspin carrier.

The fixed-profile symbolic calculus gives

$$
\begin{aligned}
\langle A_hU_h\phi,A_hU_h\psi\rangle
&=\langle A_0\phi,A_0\psi\rangle+O(h^{1/3}),\\
(H_E-E-\zeta)A_hU_h\psi
&=A_hU_h(K-\zeta)\psi+O_\psi(h^{1/3}).
\end{aligned}
\tag{8}
$$

For the second line, commute $A_h$ through $P_h$ and apply (5). Applying $A_h$ to the transfer error is legitimate because that error has the same fixed compact semiclassical wavefront localization and every required fixed graph estimate. The finite degree is fixed before $h\to0$. Equation (8), rather than an assumed full spectral-band intertwiner, is the input used below.

Set $n=\|A_0\phi\|>0$. For fixed normal trials $\psi_j$, define

$$
v_j=A_0\psi_j,\quad t_j=A_0(K-\zeta)\psi_j,\quad
W_{ij}=\langle t_i,t_j\rangle,\quad
b_i=\langle t_i,A_0\phi\rangle,\quad
q_i=\langle v_i,A_0\phi\rangle.
\tag{9}
$$

These are finite compact normal integrals. $K$ is already specified by the periodic Green cell, including its charge correction and both matrix-valued linear fermion terms. Thus (9) does not require selecting a boundary condition at normal infinity.

The relevant quotient normal operator is symmetric. Indeed take the limit in the exact physical identity

$$
\langle A_hU_h\chi,(H_E-E)A_hU_h\psi\rangle
=\langle(H_E-E)A_hU_h\chi,A_hU_h\psi\rangle
$$

using (8). This proves

$$
\langle A_0\chi,A_0K\psi\rangle
=\langle A_0K\chi,A_0\psi\rangle.
\tag{10}
$$

If $A_0\psi=0$, then (10), with $\chi=K\psi$, shows $A_0K\psi=0$. Hence $K$ descends to the quotient by $\ker A_0$ on this domain. In particular $W\succeq\eta^2G$, where $G_{ij}=\langle v_i,v_j\rangle$. Choose independent quotient trials, so $W>0$.

Applying (4) to $w_{j,h}=A_hU_h\psi_j$ and using (8) gives the explicit leading enclosure

$$
\boxed{
\left|\langle f_h,R_h(\zeta)f_h\rangle
-\frac{q^*W^{-1}b}{n^2}\right|
\le
\frac{\sqrt{n^2-b^*W^{-1}b}}{n\eta}
+O_{\phi,\psi,\zeta}(h^{1/3}).
}
\tag{11}
$$

For a specified trial rather than an optimized finite span, the transfer error can be written $C h^{1/3}(1+\eta^{-1})$, with $C$ depending on its fixed seminorms. Equation (4) supplies the exact physical residual certificate whenever a numerical upper bound for this asymptotic remainder has not been computed.

## Explicit finite-height expansion

The prescription already yields a nontrivial evaluated expansion without solving a normal resolvent. Define the selected-profile mean and centered normal operator by

$$
\mu=\frac{\langle A_0\phi,A_0K\phi\rangle}{n^2},
\qquad D=K-\mu,\qquad
m_j=\frac{\langle A_0\phi,A_0D^j\phi\rangle}{n^2}.
\tag{12}
$$

Then $m_0=1$, $m_1=0$, and $m_2=\sigma^2=\|A_0D\phi\|^2/n^2\ge0$. Every $D^j\phi$ remains in the compact normal domain. At $\zeta=\mu+i\eta$ use the explicit trial

$$
\psi_N=-\sum_{j=0}^N\frac{D^j\phi}{(i\eta)^{j+1}},
\qquad
\phi-(K-\mu-i\eta)\psi_N
=\frac{D^{N+1}\phi}{(i\eta)^{N+1}}.
\tag{13}
$$

Equations (8) and (13) give

$$
\left|\langle f_h,R_h(\mu+i\eta)f_h\rangle
+\sum_{j=0}^N\frac{m_j}{(i\eta)^{j+1}}\right|
\le\frac{\|A_0D^{N+1}\phi\|}{n\eta^{N+2}}
+O_{N,\phi,\eta}(h^{1/3}).
\tag{14}
$$

For example,

$$
\boxed{
\langle f_h,R_h(\mu+i\eta)f_h\rangle
=\frac{i}{\eta}-\frac{i\sigma^2}{\eta^3}
+\mathcal E_h,\qquad
|\mathcal E_h|\le
\frac{\|A_0D^3\phi\|}{n\eta^4}
+O_{\phi,\eta}(h^{1/3}).
}
\tag{15}
$$

The right side consists of finite integrals of the actual full normal polynomial differential operator and the explicit occupation/superspin projection. A larger trial span in (9) can improve (15) at moderate $\eta$. No convergence of the infinite moment series is asserted. In particular, the earlier graph bound on $P_h^j(P_h-1)u_h$ is not incorrectly substituted for control of all powers of the centered original-energy operator $H_E-E$; (13) constructs separate compact trials and avoids that substitution.

The same transfer evaluates the leading leakage moment for the odd frame column. With the notation $a_h,\Delta_h$ of the frame note,

$$
\boxed{
\alpha_h:=E(a_h^2-1)=\mu+O(h^{1/3}),\qquad
E^2a_h^2\Delta_h=\sigma^2+O(h^{1/3}).
}
\tag{16}
$$

Indeed the left sides are the mean and variance of $H_E-E$ in that column. Equation (8) controls its first residual norm and scalar product, which suffice for (16). It does not identify this variance with an outgoing width.

## Parity comparison and outgoing gap

Let $G_{\mathrm O,h}(\zeta)$ and $G_{\mathrm E,h}(\zeta)$ denote the actual original-energy scalar responses of the odd and even normalized multiplicity profiles. The exact parity relation at $z=1+\zeta/E$ gives

$$
\boxed{
G_{\mathrm E,h}(\zeta)-G_{\mathrm O,h}(\zeta)
=\frac{1+(\zeta-\alpha_h)G_{\mathrm O,h}(\zeta)}{Ea_h^2}.
}
\tag{17}
$$

In particular,

$$
|G_{\mathrm E,h}-G_{\mathrm O,h}|
\le\frac{1+(|\zeta|+|\alpha_h|)/\eta}{Ea_h^2}.
\tag{18}
$$

Thus the whole complete Clifford frame has one leading normal response at fixed positive imaginary original energy. Its two parity responses differ by a controlled $O(E^{-1})$, even though their exact real conservative centers need not coincide. At an odd real conservative center with original-energy width $\Gamma_{\mathrm O}$ and energy $E+x$, the exact even conservative displacement is

$$
A_{\mathrm E}^{\mathrm{phys}}
=\frac{Ea_h^2\Gamma_{\mathrm O}^2}
{(E+x)^2+\Gamma_{\mathrm O}^2}.
\tag{19}
$$

For bounded width this displacement is of order $E^{-1}$ and is strictly positive when that width is positive. Equality of leading normal responses therefore does not force an exact shared conservative center. The present order-$h^{1/3}=E^{-1/4}$ transfer error is also larger than this displacement.

The remaining limit is explicit. Improving (11) as $\eta\downarrow0$ requires compact normal trials with small residual in the actual selected quotient, together with control of the transfer constants. Density of $(K-\zeta)\mathcal D_0$ has not been proved, and a chosen self-adjoint normal extension cannot supply it for the inherited domain. Even excellent fixed-$\eta$ certificates do not quantitatively determine an outgoing value at $\eta=0$. For the new high-angular core, the existing boundary theorem gives the finite outgoing values away from its retained exceptions, but no uniform estimate needed to pass these certificates to them. Neither (11), (15), nor the small leakage moment (16) proves zero radiation, a common parity center, an eigenvalue, or a resonance. They reduce a concrete actual response calculation to finite compact BFSS Gram integrals and give its full normal leading prescription.
