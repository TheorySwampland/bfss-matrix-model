# Actual quadratic capture at a shrinking threshold

## Result

The [fixed-threshold capture theorem](core-quadratic-capture.md) extends to an explicit shrinking threshold. The new ingredient is a power budget for the complete moving charge, including the exact coarea density, full Gauss generator and graph Spin connection. All constants below are independent of the two block ranks and of the threshold. This is a fifty-second-batch direct derivation, pending independent review.

Write

$$
h=(N^2-1)^{-1},\qquad s=\sqrt{(N^2-1)/N},\qquad
\lambda=hs\asymp N^{-3/2}.
\tag{1}
$$

Work on the actual quadratic observation on a fixed compact annulus and bounded potential collar. The threshold is $0<a\le a_0\le1$. Its slightly enlarged open supports satisfy

$$
\begin{gathered}
|b|\le\rho,\quad S_A\ge ca^2,\quad S_B\le Ca^2,\quad
\Delta=(S_A)_{\rm left}-(S_B)_{\rm right}\ge ca^4,\\
k\le Ca^{-2},\quad m=2k(N-k)\le CNa^{-2},\quad
|z|\le r_0=Cs^{-3/2}a^{-8},\\
\kappa\le C(s^{-1}+s^{-3}a^{-16}).
\end{gathered}
\tag{2}
$$

Use the exact normalized scalar spinor row of [the commuting-modulus theorem](core-quadratic-commuting-modulus.md#the-actual-quadratic-scalar-frame). If

$$
\boxed{a\gg h^{3/688},}
\tag{3}
$$

then every active selected charge has the modified oscillator $E'_v$ and physical transformation $\mathcal U_v$ specified in the fixed-threshold theorem, with

$$
E_v'^2\ge c\lambda a^{22/3}(1-P'_v),\qquad
\ker E'_v=\mathbb C\Omega'_v.
\tag{4}
$$

For an actual physical localized form vector $\psi$, put $u=\mathcal U_v\psi$ and $M=\|\psi\|^2$. The uniform comparison is

$$
\boxed{
\|E'_vu\|^2\le C\bigl(q_{\rm phys}(\psi)+N^{-2}a^{-50}M\bigr).
}
\tag{5}
$$

Consequently

$$
\boxed{
\|(1-P'_v)u\|^2
\le C\lambda^{-1}a^{-22/3}q_{\rm phys}(\psi)
+CN^{-1/2}a^{-172/3}M.
}
\tag{6}
$$

The second coefficient tends to zero under (3), since $N^{-1/2}\asymp h^{1/4}$. The exponent $3/688$ is a sufficient exponent from the estimates below, with no optimality claim. The result concerns norm capture into the actual rotated line. It does not extend the [canonical slow-transfer theorem](core-quadratic-slow-transfer.md) uniformly to this range, and it does not produce a mass-order slow-energy bound.

## Inverse budget

Use $L,V,R_z,Z,E_b$ and $\mathcal A_0=LV$, $H=L^*\mathcal A_0^{-*}$ from the fixed-threshold theorem. To avoid confusing the quadratic gap with its graph map, denote the latter by

$$
\mathcal T=-C_fHZ^*C_s^*.
\tag{7}
$$

The fixed complex structure on the rectangular color space identifies $\mathcal A_0$ with $\Delta$ up to sign. In particular $\|\mathcal A_0^{-1}\|\le Ca^{-4}$. A direct rectangular quadratic-form estimate gives

$$
LL^*\le 2\bigl((S_A)_{\rm left}+(S_B)_{\rm right}\bigr)
\le 2\Delta+Ca^2I.
\tag{8}
$$

The same bound holds for $V^*V$. Congruence by $\Delta^{-1}$, which does not require that $LL^*$ commute with $\Delta$, yields

$$
\boxed{
\|H\|+\|\mathcal A_0^{-*}V^*\|\le Ca^{-3}.
}
\tag{9}
$$

Also $\|L\Delta^{-1/2}\|$, $\|V\Delta^{-1/2}\|\le Ca^{-1}$. Hence the oblique horizontal map

$$
\mathsf P=I-HV^*,\qquad \|\mathsf P\|\le Ca^{-2}
\tag{10}
$$

has a better bound than obtained by multiplying (9) by $\|V\|$. It obeys $\mathsf P L^*=0$.

The commuting-modulus construction supplies the actual row bound $\|L^\dagger\|\le Ca^{-3}$, as well as the selected constrained phase floor $ca^{11/3}$. Intrinsic differentiation of $E_b$ gives

$$
\nabla E_b=-L^\dagger(dL)E_b,\qquad \mathsf P\nabla E_b=0.
\tag{11}
$$

The difference between the Lie and Jordan constraint rows is twice right multiplication by $B_i$. Since $S_B\le Ca^2$, it follows that $\|V^*E_b\|\le Ca$. The exact derivative identity

$$
dH=\mathsf P\,dL^*\mathcal A_0^{-*}-H\,dV^*H
\tag{12}
$$

therefore gives the following operator-norm budgets. Each derivative bound is for a unit intrinsic slow direction.

| Coefficient | Bound |
| --- | --- |
| $H$, $\mathcal A_0^{-*}V^*$, $L^\dagger$ | $Ca^{-3}$ |
| $\mathsf P$ | $Ca^{-2}$ |
| $dH$ | $Ca^{-6}$ |
| $A_f=C_f\mathsf P E_b$ | $Ca^{-2}$ |
| $dA_f$ | $Ca^{-5}$ |
| $U_0=\mathcal A_0^{-*}V^*E_b$ | $Ca^{-3}$ |
| $W_0=H^*HV^*E_b$ | $Ca^{-5}$ |
| $J_z^*=-R_z^*U_0+ZW_0$ | $Ca^{-5}\lvert z\rvert$ |

For $dA_f$, (11) removes the apparent derivative of $E_b$, while the two remaining terms are $-(dH)V^*E_b-H(dV^*)E_b$. The improved $Ca$ bound on $V^*E_b$ is used here.

## Oscillator budget

The selected constrained symbol is defined before choosing canonical coordinates. Its canonical momentum lift is $\pi=\mathsf P E_bp$, with $E_b^*\pi=p$, while $z=E_bt$. Thus its lower bound loses no extra power of $a$ in canonical phase space.

The curvature correction in the modified linear coefficient

$$
B'_1z=B_{f1}(b,z)-\mathcal T(z)B_{s0}(b)
\tag{13}
$$

has norm at most $Ca^{-3}\kappa|z|$. The frame hypothesis $\kappa\le ca^{1915/48}$ implies $a^{-3}\kappa=o(a^{11/3})$. Therefore its canonical phase map $\mathsf L'_v$ satisfies

$$
\mu:=ca^{11/3}\le\sigma_{\min}(\mathsf L'_v),\qquad
\|\mathsf L'_v\|\le Ca^{-2}.
\tag{14}
$$

Invertibility, uniqueness of the zero line, even parity and full stabilizer triviality follow by the same equivariant homotopy as in the fixed-threshold theorem. Linear oscillator diagonalization gives (4) and the stronger pair of estimates

$$
\begin{gathered}
\|\mathcal N_f^{1/2}u\|^2\le C\lambda^{-1}a^{-22/3}q_f,\\
h^2\|\partial_tu\|^2+s^2\|tu\|^2
\le Ca^{-22/3}\bigl(q_f+\lambda m a^{-4}M\bigr),\qquad
q_f=\|E'_vu\|^2.
\end{gathered}
\tag{15}
$$

The second estimate follows from the positive bosonic phase form. The absolute fermionic zero-point shift is bounded by $C\lambda m\|\mathsf L'_v\|^2$. Using both the momentum and position estimate here avoids putting the entire force width into the mixed position term.

## Ordinary kinetic and connection budget

All the smallness conditions used next follow from (3). In particular $r_0=o(a^3)$, $\kappa=o(a^3)$ and $a^{-4}r_0^2=o(1)$. Neumann expansion of

$$
\mathcal A_y=\mathcal A_0+R_zZ
\tag{16}
$$

and the inverse budget give

$$
\|Q_y\|=\|\mathcal A_y^{-1}DF_y\|\le Ca^{-3},\qquad
\|P_y\|=\|I-V_yQ_y\|\le Ca^{-2}.
\tag{17}
$$

The intrinsic configuration embedding has derivative

$$
(\beta,dt)\longmapsto \beta+(\nabla_\beta E_b)t+E_bdt,
\qquad \|d y\|\le C(1+a^{-3}|t|)\le C.
\tag{18}
$$

Thus ordinary Cartesian kinetic control transfers to the intrinsic coordinate derivative without an extra factor from $P_y$. For the exact density $j=|\det\mathcal A_y|/\sqrt{\det LL^*}$, logarithmic differentiation as a whole covector gives

$$
|d\log j|\le Cm a^{-4}.
\tag{19}
$$

The first determinant uses $\|\mathcal A_y^{-1}\|\le Ca^{-4}$; the second uses $\|L^\dagger\|\le Ca^{-3}$. There is no sum of separate bounds over the slow dimension.

The graph derivative has coefficients at most $Ca^{-3}$: its fast derivative uses $H$, and its slow derivative uses $dH$ times $|z|\le ca^3$. Color completeness consequently gives

$$
\sum_\mu\|\nabla_\mu\mathcal T\|_{\rm HS}^2
\le Ca^{-6}mN,\qquad
\sum_\mu\|\nabla_\mu U_v\|_{\rm op}^2
\le Ca^{-6}m^2N.
\tag{20}
$$

The second inequality uses the rank $O(m)$ of the skew graph derivative to bound its Clifford quadratic. The convergent graph-rotation series has uniformly bounded total coefficient norm because $\|\mathcal T\|\le Ca^{-3}r_0=o(1)$.

The density and uncontracted Spin costs in the ordinary kinetic form are therefore at most $Ch^2m^2a^{-8}M$ and $Ch^2m^2Na^{-6}M$, respectively. These are bounded by $C(N^{-2}a^{-12}+N^{-1}a^{-10})M=o(M)$. The compact physical kinetic bound, including the full Yukawa term, now gives

$$
\mathcal K(u):=h^2\bigl(\|\mathscr D_bu\|^2+\|\partial_tu\|^2\bigr)
\le C\bigl(q_{\rm phys}(\psi)+M\bigr).
\tag{21}
$$

For the contracted connections use the rectangular Clifford estimate, with all three coefficient maps retained, from [the capture theorem](core-quadratic-capture.md#rectangular-clifford-estimate). It gives the following bounds before multiplying by $h$.

| Multiplier | Norm bound | Reason |
| --- | --- | --- |
| Full Gauss connection | $CkNa^{-3}$ | The Gauss coefficient is $Q_y$. |
| Coarea half-density | $Cma^{-6}$ | Compose (19) with $P_y$. |
| Contracted graph Spin connection | $CkNa^{-5}$ | Compose the $a^{-3}$ derivative tensor with $P_y$. |
| Symmetric divergence of the linear shear | $Cma^{-5}$ | Trace $U_0,W_0$ over the rectangular space. |

All are at most $CNa^{-8}$. Hence the complete multiplier costs at most

$$
Ch^2N^2a^{-16}M\le CN^{-2}a^{-16}M.
\tag{22}
$$

This retains the slow fermions in the Gauss generator and the nonlinear graph Spin connection.

## Differential remainder

Keep exactly the same decomposition as in the fixed-threshold theorem,

$$
\mathcal U_vQ_v\mathcal U_v^{-1}=E'_v+S_{0,v}+R_v.
\tag{23}
$$

Here $S_{0,v}$ is the symmetric slow-fermion charge with principal part $hC_s(-i\mathscr D_b+J_z^*(-i\partial_t))$ and constant-in-$t$ slow curvature. The remainder retains rank $O(m)$ in its differential coefficient.

The whole differential coefficient of $R_v$ has norm at most

$$
Ca^{-8}|z|^2.
\tag{24}
$$

Indeed the inverse correction in the fast coefficient is bounded by $Ca^{-6}|z|^2$, using the two improved inverse factors from (9). Graph normalization contributes $C\|\mathcal T\|^2\|A_f\|\le Ca^{-8}|z|^2$. The slow principal correction is at most $Ca^{-6}|z|^2$. The nonlinear part of the slow-fast shear is at most $Ca^{-11}|z|^3$, which is bounded by (24) when $|z|\le ca^3$. Every such term factors through the rectangular space or the fast fermion space, so this coefficient estimate does not incur the full slow dimension.

Using only $|B_{s0}|\le C_\rho$, the slow curvature remainder is bounded by $Ca^{-6}|z|^2$ and the fast remainder by $Ca^{-9}|z|^3$. These deliberately conservative bounds do not replace an operator commutator bound by a Hilbert–Schmidt bound. The Clifford row identity, (21), (22) and (24) give

$$
\begin{aligned}
\|R_vu\|^2
\le C\{&ma^{-16}r_0^4\mathcal K(u)\\
&+(s^2a^{-12}r_0^4+s^2a^{-18}r_0^6+N^{-2}a^{-16})M\}.
\end{aligned}
\tag{25}
$$

The individual coefficients satisfy

$$
\begin{gathered}
ma^{-16}r_0^4\le CN^{-2}a^{-50},\qquad
s^2a^{-12}r_0^4\le CN^{-2}a^{-44},\\
s^2a^{-18}r_0^6\le CN^{-7/2}a^{-66}
\le CN^{-2}a^{-50}.
\end{gathered}
\tag{26}
$$

The last comparison uses $N^{-3/2}a^{-16}=o(1)$. Thus

$$
\boxed{
\|R_vu\|^2\le CN^{-2}a^{-50}\bigl(q_{\rm phys}(\psi)+M\bigr).
}
\tag{27}
$$

## Mixed-number absorption

No slow derivative survives the mixed anticommutator of $E'_v$ with $S_{0,v}$, because its slow derivative coefficient is the constant isometry $C_s$. The actual column bounds replacing those in the fixed-threshold proof are

$$
\|\mathsf C_p(b,p)\|_{\rm HS}^2\le CNa^{-14}|p|^2,\qquad
\|\mathsf C_t(b,t)\|_{\rm HS}^2\le CNa^{-10}|t|^2.
\tag{28}
$$

For the momentum coefficient, the largest factor is $A_f$ times the derivative of the linear shear, of order $a^{-2}a^{-5}$. The other contribution $dA_f$ is only $a^{-5}$. For the position coefficient, $B'_1$ is uniformly bounded, its derivative is at most $Ca^{-3}$ when $\kappa\ll a^3$, and multiplication by the shear costs at most $a^{-5}$. Each derivative tensor is a rectangular Lie or Jordan tensor with bounded pre- and post-compositions. Summing the derivative index uses $\sum_c\|[c,w]\|^2+\sum_c\|\{c,w\}\|^2\le CN|w|^2$, rather than multiplying a column estimate by the number of slow coordinates. This proves (28).

Writing the mixed fermion bilinear with annihilators of the modified line, which commute with $t,\partial_t$, yields

$$
|q_0-q_f-\|S_{0,v}u\|^2|
\le Ca^{-7}\sqrt N\bigl(h^2\|\partial_tu\|+hs\|tu\|\bigr)
\|\mathcal N_f^{1/2}u\|,
\tag{29}
$$

where $q_0=\|(E'_v+S_{0,v})u\|^2$. Equation (15) turns the right side into

$$
Ca^{-43/3}\sqrt{hN/s}\,q_f
+Ca^{-49/3}h\sqrt{Nm}\,\sqrt{q_fM}.
\tag{30}
$$

The first coefficient tends to zero if $a\gg h^{9/344}$, a weaker condition than (3). Young's inequality for the second term gives, with fixed sufficiently small coefficient of $q_f$,

$$
Ch^2Nm a^{-98/3}M
\le CN^{-2}a^{-104/3}M
\le CN^{-2}a^{-50}M.
\tag{31}
$$

Keep the full nonnegative slow square. Equations (29)–(31) imply $q_f\le C(q_0+N^{-2}a^{-50}M)$. Combining this with (23), (27), $N^{-2}a^{-50}=o(1)$ and the actual selected charge bound proves (5). Dividing by the gap (4) proves (6).

## Actual scalar row and scope

The frame needs $a\gg h^{12/1915}$. The new range (3) is stricter, so this condition and all inverse, graph, kinetic and mixed-term smallness conditions used above hold simultaneously. In particular the limiting loss in this proof is $N^{-1/2}a^{-172/3}$ from (27) divided by the fast gap, rather than the commuting-approximation requirement.

Integrating (6) over the exact scalar spinor row and any retained scalar observation gives

$$
\sum_\nu\int\|(1-P'_{v_g})\mathcal U_{v_g}\psi_{\nu,g}\|^2\,dg
\le C\lambda^{-1}a^{-22/3}Q_{\rm row}
+CN^{-1/2}a^{-172/3}M_{\rm row}.
\tag{32}
$$

For a mass-window input, the accepted scalar localization bound is

$$
Q_{\rm row}\le C\bigl(\epsilon_hh^{5/3}+h^2a^{-40/3}
+\mathcal E_{\exp}\bigr)\|\psi_{\rm in}\|^2,
\tag{33}
$$

with bounded $\epsilon_h$ and the original exponentially small observation error $\mathcal E_{\exp}$. The polynomial contributions to (32) are $O(\epsilon_h h^{11/12}a^{-22/3}+h^{5/4}a^{-62/3})$, both tending to zero under (3); the accepted exponential term also remains negligible in this polynomial range. Thus the total captured norm equals the total retained observed norm up to $o(1)\|\psi_{\rm in}\|^2$.

The estimates are intrinsic and hold on the open buffered patch. Exact half-density and graph Spin transformation, smooth-core exhaustion and closure extend them to the localized physical form domain exactly as in the fixed-threshold proof. No derivative of a chosen vacuum section is used. Full stabilizer triviality makes contraction with a local section an equivariant coefficient, and its norm is the captured norm; transition phases do not affect (32).

The theorem closes the previous fixed-$a$ restriction for actual norm capture in a narrow explicit range. A positive lower bound for the retained observation, capture down to a substantially smaller frequency, and a canonical mass-order transfer remain separate open problems. The uniform phase derivative needed for a shrinking-threshold version of the fifty-first-batch slow-transfer theorem is also not asserted here.

## Source

The main task derives the uniform absorption and actual scalar-row consequence from the accepted capture decomposition and sharper commuting modulus. An existing coefficient-budget helper supplies the explicit inverse, derivative, connection and rectangular-column powers used above. Those new calculations are reproduced in the proof. No numerical research calculation, external source or independent audit of unchanged results was used.

## Fifty-third-batch continuation

At fixed external gaps, [physical curvature absorption](core-quadratic-curvature-absorption.md) now controls the entire leading projected coefficient below mass order. The [returned-metric analysis](core-quadratic-returned-metric.md) separately controls the mean, peeled/center and higher normal derivative rows and constructs an actual complementary intertwiner with its cokernel retained. These fixed-threshold component results do not change the shrinking norm-capture range proved here or supply full canonical mass-order transfer.
