# Spectator complete perpendicular quantum form

Date: 2026-10-20. Batch: 067. Status: an actual full-operator shifted quadratic-form inequality at a mesoscopic full-normal radius, together with its bounded localization and source identity; new deductions await independent review. A separate exact bounded observable is proved only for the selected quadratic Hamiltonian. The smooth nonlinear extension of that bounded observable remains incomplete. The unit [ENTRY](../ENTRY.md) was read fully. No unchanged coefficient, certificate, or proof is rerun.

The accepted inputs are the [strict occupied cone](spectator-selected-return-cone.md), the actual operator and domain conventions in the [occupied-region quantum tube](spectator-occupied-region-quantum-tube.md), and its local selected normal form. Every statement retains all forty-five configuration variables and the complete Clifford space.

## Actual quadratic form

Use the original occupied and normal phase variables

$$
z=(s,p_s,w,p_w),\qquad
\zeta_b=(b,p_b)\in\mathbb R^{60},\qquad
\gamma=(c,p_c)\in\mathbb R^{14},\qquad
y=(\zeta_b,\gamma).
\tag{1}
$$

Let

$$
q(z,\zeta_b)=\zeta_b^{\mathsf T}Q(z)\zeta_b
\tag{2}
$$

be the accepted smooth cone form on a compact occupied region strictly inside its certificate. Its inertia is \((18+,42-)\). Set

$$
\widehat Q_h=q^w,\qquad
B_h=|b|^2+|hD_b|^2,\qquad
B_h\ge30hI.
\tag{3}
$$

The coefficients \(Q(z)^w\) act on the occupied tensor factor and commute with the perpendicular canonical operators. Thus (2) has its ordinary symmetrized quadratic quantization without a choice of Clifford polarization.

Keep the actual operator

$$
P_{h,\zeta}
=p^w+hF-\zeta h^{4/3},
\qquad
p=\tfrac12\xi^{\mathsf T}G\xi+\mathcal V_4.
\tag{4}
$$

Here \(p\) is the original scalar quartic polynomial, and \(F\) is the complete Hermitian linear Clifford symbol. The spectral shift commutes with every observable below.

Write \(a(z)=2\sigma\Omega(z)\), with the accepted \(\sigma=1/200\). The classical construction before shrinking the normal radius gives

$$
H_pq-a(z)q
=\zeta_b^{\mathsf T}\bigl(C_0(z)+C_2(z,y)\bigr)\zeta_b,
\qquad
C_0(z)\ge\frac38 I,\qquad
\|C_2(z,y)\|\le C|y|^2.
\tag{5}
$$

The matrix \(C_2\) contains the actual occupied feedback and both normal quartic couplings. In particular, it does not freeze the complementary trajectory.

Choose nested proper phase cutoffs in the certified occupied region and in \(|y|\le CR\), with the input cutoff \(\chi_R\) supported in the interior of the larger cutoff. Put \(v=\chi_Ru\). Uniformly for \(R\le r_0\) and \(h/R^2\to0\), the localized form satisfies

$$
\boxed{
\begin{aligned}
&\left\langle v,
\left(
\frac ih[P_{h,\zeta},\widehat Q_h]
-\sigma\{\Omega^w,\widehat Q_h\}
\right)v\right\rangle\\
&\qquad\ge
\left(\frac38-CR^2-C\sqrt h-Ch\right)
\langle v,B_hv\rangle
-Ch^2\|v\|^2
-O_N(h^N)\|u\|^2.
\end{aligned}
}
\tag{6}
$$

The braces denote an anticommutator. At the mesoscopic radius

$$
R=R_h=\frac{\kappa}{\sqrt{\log(1/h)}},
\qquad \kappa>0\ \text{fixed},
\tag{7}
$$

all cutoff derivatives grow at most as powers of \(\log(1/h)\); the last remainder in (6) can consequently have any prescribed power \(N\). For sufficiently small \(h\), the \(h^2\) term is also absorbed using (3). There is then a fixed \(c>0\) such that

$$
\left\langle v,
\left(
\frac ih[P_{h,\zeta},\widehat Q_h]
-\sigma\{\Omega^w,\widehat Q_h\}
\right)v\right\rangle
\ge c\langle v,B_hv\rangle-O_N(h^N)\|u\|^2.
\tag{8}
$$

This is an actual nonlinear inequality with arbitrary complementary normal data inside the stated radius. It is a shifted indefinite form inequality, not a positive commutator for a bounded escape observable.

## Quartic and quantum error

The exact separate scalar parities and quartic degree give

$$
\dot z=X_\Sigma(z)+R_z(z,y),\qquad
\dot\zeta_b=(A_b(z)+R_b(z,y))\zeta_b,
\qquad
|R_z|+\|R_b\|\le C|y|^2.
\tag{9}
$$

Differentiating (2) adds

$$
DQ[R_z]+R_b^{\mathsf T}Q+QR_b
\tag{10}
$$

to the accepted occupied Lyapunov matrix. This is the \(C_2\) term in (5).

The actual pure-normal scalar terms have the form

$$
V_{\rm n,4}=V_{b^4}(b)+V_{b^2c^2}(b,c)+V_{c^4}(c).
\tag{11}
$$

Their perpendicular force obeys

$$
|\partial_b V_{b^4}|\le C|b|^3,\qquad
|\partial_b V_{b^2c^2}|\le C|c|^2|b|.
\tag{12}
$$

Since \(q\) is quadratic in \((b,p_b)\), independent of \((c,p_c)\), and has separate occupied coefficients,

$$
\frac ih[V_{\rm n,4},\widehat Q_h]
=\{V_{\rm n,4},q\}^w
\tag{13}
$$

exactly. The term \(V_{c^4}\) commutes. Equations (12)–(13) give a symbol bound

$$
|\{V_{\rm n,4},q\}|
\le C(|b|^2+|c|^2)|\zeta_b|^2.
\tag{14}
$$

To convert this to a form bound, symmetrize the exterior perpendicular canonical factors. A real symmetric coefficient matrix \(D\), quadratic in the normal positions, satisfies

$$
(\zeta_b^{\mathsf T}D\zeta_b)^w
=\sum_{i,j}(\zeta_b)_iD_{ij}^w(\zeta_b)_j
+h^2E_h,
\qquad \|E_h\|\le C
\tag{15}
$$

after the stated occupied localization. The terms of first order in \(h\) cancel by symmetry. On the enlarged radius-\(R\) region the coefficient matrix in (15) has norm at most \(CR^2\). Thus the normal quartic contribution costs

$$
CR^2\langle v,B_hv\rangle+Ch^2\|v\|^2.
\tag{16}
$$

The same argument handles the occupied-feedback part (10). Its coefficients are quadratic in the normal positions. Fixed-scale occupied Weyl quantization of \(C_0\ge3I/8\) loses only \(ChB_h\).

There is a separate scalar Moyal correction because \(Q(z)\) can depend on occupied momenta. Since \(p\) has degree at most four, its commutator with \(q^w\) truncates after the third-order Moyal term:

$$
\frac ih[p^w,q^w]=(H_pq)^w+h^2e^w.
\tag{17}
$$

On the fixed occupied region, \(e\) has perpendicular degree at most two. Pure \(b^4\) and \(b^2c^2\) create no term in \(e\): a third perpendicular momentum derivative of \(q\), or a complementary momentum derivative, would be required. The mixed occupied–perpendicular quartic terms can leave a degree-zero term, and the occupied terms can leave a quadratic term. Therefore

$$
|\langle v,h^2e^wv\rangle|
\le Ch^2\bigl(\|v\|^2+\langle v,B_hv\rangle\bigr).
\tag{18}
$$

Replacing \((a q)^w\) by \(\sigma\{\Omega^w,\widehat Q_h\}\) has only an \(O(h^2B_h)\) error, since the first occupied Weyl correction cancels in the anticommutator.

Finally, linearity of the full Clifford symbol makes its commutator exact at first order:

$$
\frac ih[hF,\widehat Q_h]
=h\{F,q\}^w.
\tag{19}
$$

The matrix symbol on the right is a sum of terms linear and quadratic in \(\zeta_b\), with bounded occupied coefficients. Keeping the full matrix norm gives

$$
\begin{aligned}
|\langle v,h\{F,q\}^wv\rangle|
&\le
Ch\|v\|\langle v,B_hv\rangle^{1/2}
+Ch\langle v,B_hv\rangle\\
&\le C(\sqrt h+h)\langle v,B_hv\rangle.
\end{aligned}
\tag{20}
$$

The last step uses \(B_h\ge30hI\). Equations (15)–(20) prove (6), including the actual \(b^4\), \(b^2c^2\), occupied, and Clifford contributions.

## Bounded localization and source

Take the input cutoff self-adjoint, and define

$$
\mathcal Q_{h,R}=\chi_R\widehat Q_h\chi_R,
\qquad
\|\mathcal Q_{h,R}\|\le CR^2,
\tag{21}
$$

with proper compact phase support. The norm bound uses \(h\ll R^2\). On the inherited compact smooth core,

$$
i[P_{h,\zeta},\mathcal Q_{h,R}]
=\chi_R\,i[P_{h,\zeta},\widehat Q_h]\,\chi_R
+\mathcal E_{\chi,Q},
\tag{22}
$$

where the exact cutoff form is

$$
\mathcal E_{\chi,Q}
=i[P_{h,\zeta},\chi_R]\widehat Q_h\chi_R
+i\chi_R\widehat Q_h[P_{h,\zeta},\chi_R].
\tag{23}
$$

Write \(\mathfrak B_{\chi,Q}(u)=\langle u,\mathcal E_{\chi,Q}u\rangle\). Equations (8), (21), and (22) imply

$$
\boxed{
\begin{aligned}
&h\sigma\langle v,\{\Omega^w,\widehat Q_h\}v\rangle
+ch\langle v,B_hv\rangle\\
&\qquad\le
CR^2\|P_{h,\zeta}u\|\,\|u\|
+|\mathfrak B_{\chi,Q}(u)|
+O_N(h^N)\|u\|^2.
\end{aligned}
}
\tag{24}
$$

The first term on the left retains its sign.

For a product implementation with an occupied invariant cutoff and a full-normal radius cutoff, the normal part of (23) has both factors in an enlarged genuine normal collar. At (7), proper separated-support calculus gives

$$
|\mathfrak B_{\chi,Q}(u)|
\le
ChR^2\|\Gamma_{\rm n}u\|^2
+ChR^4\|\Gamma_{\rm occ}u\|^2
+O_N(h^N)\|u\|^2.
\tag{25}
$$

Here \(\Gamma_{\rm n}\) detects the normal transition, and \(\Gamma_{\rm occ}\) detects the occupied transition with normal localization retained. The factors \(R^2\) come from \(\widehat Q_h\). The occupied commutator has the additional \(R^2\) because \(H_p\chi_{\rm occ}=O(|y|^2)\). The lower Clifford, Moyal, and cutoff-ordering terms are smaller at the mesoscopic radius and are included in the corresponding collar bounds and proper-support remainder.

These are cutoff defects. They are not removed from the source estimate or renamed global escape. All localized operators in (22)–(25) are bounded after proper phase support. The source identity

$$
|\langle u,i[P_{h,\zeta},\mathcal Q_{h,R}]u\rangle|
\le2\|P_{h,\zeta}u\|\,\|\mathcal Q_{h,R}u\|
\tag{26}
$$

therefore extends (24) to the actual minimal domain by graph closure from the inherited core. No self-adjoint extension, global propagator, or Clifford eigenspace is introduced.

## Indefinite limitation

The relative error \(CR^2B_h\) is small at (7), so the normal quartic coupling does not obstruct the shifted inequality (8). The obstruction to a bounded positive gap is different.

The form \(Q(z)\) is negative on the selected stable and all slow perpendicular directions. Consequently the signed term in (24) can cancel the positive \(B_h\) term. It cannot be discarded for arbitrary complementary data. Replacing \(\widehat Q_h\) by a scalar increasing function does not preserve a noncommuting operator inequality automatically.

There is also a scale loss in the direct normalization. Dividing (21) by \(R^2\) produces a bounded observable, but its uncertainty contribution to \(i[P,\mathcal Q_{h,R}/R^2]\) is only

$$
c\,\frac{h^2}{R^2}.
\tag{27}
$$

At (7) this is of order \(h^2\log(1/h)\), up to the fixed \(\kappa\)-factor. Even if the shifted indefinite term and cutoff defects were absent, the resulting residual floor would have this scale, which is \(o(h^{4/3})\). It is also much smaller than the \(h/\log(1/h)\) scale of the existing selected logarithmic estimate. Equations (8) and (24) therefore do not give an all-rest bounded logarithmic gap or an unrestricted nonlinear quantum return contraction.

## Exact bounded fast quadratic observable

There is a distinct exact functional-calculus result for the leading selected quadratic normal form. It is recorded here without extending it to the full smooth normal remainder.

In an adapted selected chart put

$$
Q_f=|X|^2-|\Xi|^2,\qquad
H_f=|X|^2+|\Xi|^2,\qquad
u=\frac{X+\Xi}{\sqrt2},\qquad
v=\frac{\Xi-X}{\sqrt2}.
\tag{28}
$$

Then

$$
Q_f=-(u\cdot v+v\cdot u),\qquad
[Q_f,u_j]=2ih\,u_j,\qquad
[Q_f,v_j]=-2ih\,v_j.
\tag{29}
$$

Let \(P_2\) retain the occupied and complementary quadratic operators and the selected term \((\Xi^{\mathsf T}B(z)X)^w\). The first two operators commute with \(Q_f\). Write \(S=(\operatorname{Sym}B)^w\), with \(S\ge\lambda I\) for small \(h\). Its entries commute with \(Q_f,u,v\). The exact quadratic commutator is

$$
\frac ih[P_2,Q_f]
=2u^{\mathsf T}Su+2v^{\mathsf T}Sv.
\tag{30}
$$

Choose fixed \(M\ge8\), set

$$
\epsilon=Mh,\qquad
B_*=Kr_f^2>\epsilon,\qquad
L=\log(B_*/\epsilon),
$$

$$
f(q)=
\frac{\operatorname{arsinh}(q/\epsilon)
-\operatorname{arsinh}(q/B_*)}{L},
\qquad
\|f(Q_f)\|\le1.
\tag{31}
$$

For \(s\ge\epsilon\), define the real central imaginary difference

$$
g_s(q)=
\frac{
\operatorname{arsinh}((q+2ih)/s)
-\operatorname{arsinh}((q-2ih)/s)
}{4ih},
\qquad
g=\frac{g_\epsilon-g_{B_*}}L.
\tag{32}
$$

The branches are analytic in the strip used here. Equation (29), or equivalently the divided-difference identity on analytic core vectors, gives

$$
\boxed{
\frac ih[P_2,f(Q_f)]
=2u^{\mathsf T}Sg(Q_f)u
+2v^{\mathsf T}Sg(Q_f)v.
}
\tag{33}
$$

This identity has no commutator-expansion remainder. One may justify passage from the analytic core by the Fourier representation of the derivative in (31); its exponential decay dominates the quadratic dilation weights in (29).

For \(|t|\le2h\),

$$
\operatorname{Re}\bigl((q+it)^2+s^2\bigr)>0.
$$

Consequently \(g_s(q)>0\). With \(\rho=2/M\),

$$
g_\epsilon(q)
\ge
\frac{\sqrt{1-\rho^2}}{1+\rho^2}
\frac1{\sqrt{q^2+\epsilon^2}},
\qquad
0<g_{B_*}(q)\le\frac C{B_*}.
\tag{34}
$$

In fact \(g_s\) decreases with \(s\): its derivative is the average of
\(-s\,\operatorname{Re}((q+it)^2+s^2)^{-3/2}\), which is negative because the argument of the expression inside the power has absolute value at most \(\arcsin(2h/s)\le\pi/6\). Hence \(g\ge0\).

For completeness, the selected oscillator ladder identities give \(Q_f^2\le C_dH_f^2\), and therefore \(|Q_f|\le C_d'H_f\). Since \(H_f\ge dh\),

$$
(Q_f^2+M^2h^2)^{-1/2}\ge\frac{c_d}{M}H_f^{-1}.
\tag{35}
$$

Also

$$
\sum_{j=1}^d
\left(u_jH_f^{-1}u_j+v_jH_f^{-1}v_j\right)
\ge\frac d{d+2}I.
\tag{36}
$$

Indeed, on total oscillator number \(n\), the left side has eigenvalue

$$
\frac{n+d}{2n+d+2}
+\frac n{2n+d-2},
\tag{37}
$$

where the second term is zero for \(n=0\). It is at least \((2n+d)/(2n+d+2)\).

Equations (33)–(36) imply the form estimate

$$
\frac ih[P_2,f(Q_f)]
\ge
\frac{c}{ML}I
-\frac{C}{Kr_f^2L}H_f.
\tag{38}
$$

On data with \(\langle H_f\rangle\le C_fr_f^2\), a sufficiently large fixed \(K\), depending on \(M,C_f\) and the quadratic coefficient bounds, retains a positive lower bound \(c'/(ML)\). The complementary state and its Clifford data are unrestricted in this quadratic statement.

## Remaining nonlinear functional calculus

The exact identities (29) explain why the fast quadratic calculation is stronger than a generic monotonicity argument. A Weyl monomial of selected degree at most four decomposes into eigenoperators of \(\operatorname{ad}_{Q_f}\), with imaginary weights of magnitude at most \(8h\). Its commutator with (31) can therefore be represented by complex finite differences inside the analytic strip when \(M\) is large enough.

This observation does not complete the actual nonlinear estimate. The accepted canonical normal form has a smooth remainder \(R_4=O(|w_N|^4)\), including the higher normal terms generated by canonical completion. A proof still needs a uniform localized weighted estimate for its commutator with \(f(Q_f)\), including the fast–middle cross terms, normal cutoff ordering, and the smooth higher-order remainder. A classical bound such as

$$
|H_{R_4}Q_f|
\le CR^2H_f+CR^2\sqrt{H_fH_{\rm middle}}
\tag{39}
$$

does not by itself supply that noncommuting functional-calculus estimate. No full nonlinear double-\(\operatorname{arsinh}\) gap, middle-occupation theorem, or actual return contraction is claimed here. The completed actual result of this note is the shifted full-perpendicular form (6)–(8), with its source and domain formulation (24)–(26).
