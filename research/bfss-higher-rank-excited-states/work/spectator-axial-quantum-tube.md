# Spectator axial quantum tube

Date: 2026-10-20. Batch: 055. Status: a shrinking phase-space tube residual obstruction derived from the accepted [axial uniform dichotomy](spectator-axial-uniform-hyperbolicity.md); new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. The complete scalar and Clifford expression, inherited compact domain, and required residual scale are those of [the spectator quantum route](spectator-confined-quantum-route.md#quantum-requirement).

## Result

Fix a nonzero axial amplitude \(A>0\), and let \(M_A\) be the compact rotation saturation of its zero-charge two-phase torus. For

$$
\frac13<\beta<\frac12,\qquad \delta=h^\beta,
\tag{1}
$$

consider normalized vectors \(v_h\) in the actual compact smooth domain, or its minimal graph closure, which are fully microlocalized in an \(O(\delta)\) phase-space tube about \(M_A\). The precise hypothesis is (4) below. Then, for all sufficiently small \(h\),

$$
\boxed{\quad
\|(P_h-\varepsilon h^{4/3})v_h\|
\ge c_{A,\beta}\frac{h^2}{\delta^2}
=c_{A,\beta}h^{2-2\beta}.
\quad}
\tag{2}
$$

The constant is independent of the real scalar center; in particular \(\varepsilon\) may be any fixed real number. Since \(2-2\beta<4/3\), these vectors cannot satisfy the required \(o(h^{4/3})\) residual.

This is a result for all full-fiber states satisfying the stated localization, including non-Gaussian states and the inherited equivariant sector. It retains all 45 configuration coordinates and the complete finite Clifford module. It does not exclude states with broader transverse phase-space support, states concentrated on another invariant set, or real approximate points of the unrestricted minimal normal operator.

## Localization hypothesis

Use the exact scaled expression

$$
P_h=\operatorname{Op}_h^w(k)+hF(x),\qquad
k(x,p)=\tfrac12p^{\mathsf T}Gp+\mathcal V_4(x),
\tag{3}
$$

where \(F\) is the full Hermitian matrix linear in \(x\). Let \(r\) be distance to \(M_A\) in a fixed invariant tubular neighborhood; \(r^2\), rather than \(r\), is used to define smooth cutoffs. Choose real compact phase-space symbols \(\psi_h\), equal to one for \(r\le\delta\), supported where \(r\le2\delta\), and satisfying \(|\partial^\alpha\psi_h|\le C_\alpha\delta^{-|\alpha|}\). The hypothesis is

$$
\|v_h\|=1,\qquad
v_h\in D(P_{h,\min,\chi}),\qquad
\|(I-\Psi_h)v_h\|=O(h^\infty),\qquad
\Psi_h=\operatorname{Op}_h^w(\psi_h).
\tag{4}
$$

The final condition is in the full \(L^2\) norm. It means that for every \(N\) the norm is at most \(C_Nh^N\), not just that the mass outside a fixed tube tends to zero. It controls both position and momentum. A construction with Gaussian scale \(h^{1/2}\), uniformly localized along this compact family and with the corresponding rapid phase-space tails, satisfies this hypothesis for every fixed \(\beta<1/2\).

No operator is applied to the discarded tail in the proof. The commutator is a bounded phase-space observable, with at most polynomial dependence on \(h^{-1}\), and is paired with the residual of the original vector. Thus (4), together with membership in the actual minimal domain, is sufficient; a separately assumed graph-small tail is unnecessary. Conversely, a merely \(o(1)\) mass tail is not substituted for (4).

## Compact saturation

Let \(T\) be the full period of the quartic oscillator \(q\), and retain the amplitude ratio and the two phase velocities from the dichotomy note. Write

$$
\begin{aligned}
s&=Q(\theta)s_0(n),&p_s&=P_Q(\theta)s_0(n),\\
a&=Z(\psi)n,&p_a&=P_Z(\psi)n,
\end{aligned}
\qquad n\in S^2,
\tag{5}
$$

with \(c=p_c=b=p_b=0\). Here \(s_0(n)\) is the unit axial shear proportional to \(I-3nn^{\mathsf T}\), and the canonical spin-one momentum is \(P_Z=-2\dot Z/(3\mu)\). Each oscillator phase pair is nonzero. The only parameter redundancy is

$$
(n,\theta,\psi)\sim(-n,\theta,\psi+T/2).
\tag{6}
$$

Consequently

$$
M_A\cong(S^2\times\mathbb T^2)/\mathbb Z_2
\tag{7}
$$

is a smooth embedded compact four-manifold. The quotient action is free. The spin-one position-momentum pair gives two independent orientation derivatives and an independent phase derivative; the shear phase gives the fourth direction. Compactness then turns the resulting injective immersion into an embedding. Simultaneous configuration crossings do not change this conclusion: \((Z,P_Z)\ne(0,0)\), and the unoriented axis is recovered smoothly by

$$
nn^{\mathsf T}
=\frac{aa^{\mathsf T}+p_ap_a^{\mathsf T}}
{|a|^2+|p_a|^2}.
\tag{8}
$$

The group momentum vanishes, so the group directions pair trivially under the symplectic form. They also pair trivially with the two phase directions; the fixed-energy oscillator circles are isotropic. Hence \(M_A\) is isotropic.

Let \(e_0(n)\) be the unit zonal harmonic cubic \(\operatorname{STF}(n^{\otimes3})\). The accepted hyperbolic pair is

$$
E_m=\{(\delta c,\delta p_c)=(x_0e_0(n),p_0e_0(n))\}.
\tag{9}
$$

Since \(e_0(-n)=-e_0(n)\), its transition under (6) is \((x_0,p_0)\mapsto(-x_0,-p_0)\). This is a smooth symplectic rank-two bundle, contained in the symplectic normal bundle of \(M_A\). The accepted decoupling at the fixed axis and rotation equivariance imply that it is an invariant direct summand of the full variational equation. Along a trajectory \(n\) is constant and its equation is

$$
\dot x_0=-\mu p_0,\qquad
\dot p_0=-2M_{c,0}(t)x_0.
\tag{10}
$$

There is no singularity when \(Q\) or \(Z\) vanishes.

For later uncertainty estimates, \(E\) even has a global symplectic frame. On the double cover put \(\alpha=2\pi\psi/T\). The two vectors

$$
u=(\cos\alpha\,e_0,\sin\alpha\,e_0),\qquad
v=(-\sin\alpha\,e_0,\cos\alpha\,e_0)
\tag{11}
$$

descend under (6), since both the trigonometric factors and \(e_0\) change sign. Their symplectic pairing is one. This frame need not be invariant under every finite symmetry; the scalar quadratic function constructed next is invariant.

## Smooth quadratic escape function

Let \(\Phi_m(t):E_m\to E_{\varphi_t(m)}\) be the pair cocycle in physical time, and use the Euclidean norm induced by the ambient canonical coordinates. The accepted uniform dichotomy and uniform separation of its stable and unstable lines imply

$$
\|\Phi_m(T_0)z\|^2+\|\Phi_m(-T_0)z\|^2
\ge C_0e^{2aT_0}\|z\|^2
\tag{12}
$$

for all sufficiently large \(T_0\), uniformly in \(m\). To see this, split \(z=z_s+z_u\). Uniform line separation at the two endpoint bases bounds the forward norm below by a fixed multiple of \(\|\Phi_m(T_0)z_u\|\), and the backward norm below by a fixed multiple of \(\|\Phi_m(-T_0)z_s\|\). Inverting the stable and unstable decay bounds gives (12).

Choose a fixed finite \(T_0\) for which the right side of (12) is larger than \(3\|z\|^2\), and define

$$
g_2(m,z)
=\int_0^{T_0}
\left(\|\Phi_m(t)z\|^2-\|\Phi_m(-t)z\|^2\right)\,dt.
\tag{13}
$$

This function is smooth because only a finite-time flow is used. No differentiability theorem for the stable or unstable bundles is needed. Differentiating (13) under the cocycle gives

$$
\mathcal L g_2(m,z)
=\|\Phi_m(T_0)z\|^2+\|\Phi_m(-T_0)z\|^2-2\|z\|^2
=q_2(m,z)\ge c_0\|z\|^2.
\tag{14}
$$

Extend \(g_2\) to a fixed ambient tubular neighborhood by an invariant tubular retraction and the projection of the normal displacement onto \(E\). The direct-summand property is used here: other normal variations do not feed into this pair at linear order. Taylor expansion of the full Hamilton vector field therefore gives

$$
H_kg_2=q_2+R_3,\qquad
|R_3|\le Cr^3,\qquad
|g_2|\le Cr^2.
\tag{15}
$$

All derivatives have their corresponding smooth vanishing-order bounds. This expansion includes deviations of the occupied actions, the other spin-three components, all perpendicular components, and the rotation directions; none is set to zero in the quantum problem.

The construction respects the actual symmetries. Besides rotations, canonical conjugation acts by \((s,c,a,b)\mapsto(s,-c,-a,-b)\), and the inherited half-return acts by

$$
B(s,c,a,b)=(-s,c,-a,-R_6b).
\tag{16}
$$

The same transformations act on the momentum coordinates. They are symplectic, preserve \(M_A\), and commute with the scalar flow. On the occupied phases they give half-period shifts; on the pair they preserve its norm. Thus (13) is invariant under these actions. They do not reverse the sign in (14). The coordinate action (16) is the one recorded in [the squeezed core](squeezed-quantum-core.md#compact-isotropic-base).

## Quantum uncertainty

The positivity in (14) has a quantitative \(ch\) lower bound after quantization on vectors satisfying (4). Here is a factorization proof that avoids an uncontrolled order-\(h\) sharp Gårding error.

Use the global frame (11) to define real smooth normal coordinate functions \(\ell_1,\ell_2\) in the tube. They vanish on \(M_A\), describe the \(E\) projection, and have canonical symplectic bracket one on \(M_A\). Hence

$$
\sum_j
\left(\partial_{x_j}\ell_1\,\partial_{p_j}\ell_2
-\partial_{p_j}\ell_1\,\partial_{x_j}\ell_2\right)
=1+O(r).
\tag{17}
$$

Extend these functions with fixed compact cutoffs. In the tube write \(q_2=\ell^{\mathsf T}B(m)\ell\), where \(B\) is a smooth uniformly positive real matrix. Choose \(c_1>0\) so that \(B-c_1I\) is uniformly positive. A smooth square root factors

$$
q_2=c_1(\ell_1^2+\ell_2^2)+\sum_j b_j^2
\tag{18}
$$

there, with each \(b_j\) smooth and linear in \(\ell\) over the tubular base. After fixed cutoffs all symbols have bounded derivatives independent of \(h\). Weyl multiplication of a real symbol with itself has no first-order term, so (18), microlocally on the tube, yields

$$
\langle\operatorname{Op}_h^w(q_2)v_h,v_h\rangle
\ge c_1\left(\|L_1v_h\|^2+\|L_2v_h\|^2\right)-Ch^2-O(h^\infty),
\qquad L_j=\operatorname{Op}_h^w(\ell_j).
\tag{19}
$$

The canonical commutator from (17) and the elementary inequality
\(\|L_1v\|^2+\|L_2v\|^2\ge|\langle i[L_1,L_2]v,v\rangle|\)
give

$$
\|L_1v_h\|^2+\|L_2v_h\|^2
\ge h-Ch\delta-Ch^2.
\tag{20}
$$

Indeed, the bracket differs from one by \(O(\delta)\) on the microlocal support; the Weyl commutator remainder for these fixed smooth symbols is \(O(h^3)\). Fixed cutoff errors are \(O(h^\infty)\) by (4). Combining (19) and (20) proves

$$
\langle\operatorname{Op}_h^w(q_2)v_h,v_h\rangle
\ge c_1h-C(h\delta+h^2).
\tag{21}
$$

Alternatively, local canonical frames and a fixed square partition give the same proof, so the estimate does not depend on choosing the explicit global frame.

## Bounded commutator

Choose an invariant cutoff \(\chi_h=1\) for \(r\le3\delta\), supported for \(r\le4\delta\), and put

$$
a_h=\chi_hg_2,\qquad A_h=\operatorname{Op}_h^w(a_h).
\tag{22}
$$

A fixed symmetric configuration cutoff can be inserted on both sides of \(A_h\), equal to one near the compact configuration projection of the tube. This makes \(A_h\) map \(L^2\) into compact smooth vectors and changes the calculations below by \(O(h^\infty)\). The observable is self-adjoint and preserves all inherited covariance conditions.

The symbol has the derivative bounds

$$
|\partial^\alpha a_h|\le C_\alpha\delta^{2-|\alpha|}.
\tag{23}
$$

Since \(h/\delta^2\to0\), the shrinking-symbol calculus gives

$$
\|A_h\|\le C\delta^2.
\tag{24}
$$

The symbol estimates used here are the standard Weyl composition and \(L^2\) bounds in the class \(S_\beta\), with \(\beta<1/2\); see Evans–Zworski, [*Lectures on Semiclassical Analysis*, Theorem 4.12 and Theorem 4.16](https://math.mit.edu/~vwg/semiclassicalEvansZworski.pdf). The remainder sizes needed in this application can also be read directly from the polynomial expression (3):

* The scalar Weyl commutator, divided by \(h\), has leading symbol \(H_ka_h\). Its only higher odd Moyal term is the cubic derivative term, since \(k\) has degree four. On this fixed compact phase region its norm is at most \(Ch^2/\delta\), using \(\partial^3a_h=O(\delta^{-1})\) and (23).
* The Clifford contribution is \((i/h)[hF,A_h]=i[F,A_h]\). The principal matrix commutator vanishes because \(a_h\) is scalar. Since \(F\) is linear in position, the remaining formula is exact at first derivative and has norm at most \(Ch\delta\).
* Terms containing derivatives of \(\chi_h\) have phase support separated from \(\operatorname{supp}\psi_h\) by a distance comparable to \(\delta\). Their action on \(v_h\) is \(O(h^\infty)\). Composition gives arbitrarily high powers of the small parameter \(h/\delta^2\), and (4) controls the remaining tail against the polynomially bounded operator.

Thus (15) and (21) imply

$$
\begin{aligned}
\left\langle\frac{i}{h}[P_h,A_h]v_h,v_h\right\rangle
&\ge c_1h-C\left(\delta^3+h\delta+h^2+\frac{h^2}{\delta}\right)-O(h^\infty)\\
&\ge \frac{c_1}{2}h.
\end{aligned}
\tag{25}
$$

The last line follows exactly from (1): \(\delta^3=o(h)\), while \(h\delta\), \(h^2\), and \(h^2/\delta\) are also \(o(h)\). Notice that a tube of fixed radius would not justify this absorption.

For a real center \(e_h\), symmetry and (24) give the other side of the estimate:

$$
\left|
\left\langle\frac{i}{h}[P_h,A_h]v_h,v_h\right\rangle
\right|
\le\frac{2}{h}\|(P_h-e_h)v_h\|\,\|A_hv_h\|
\le C\frac{\delta^2}{h}\|(P_h-e_h)v_h\|.
\tag{26}
$$

Taking \(e_h=\varepsilon h^{4/3}\) proves (2).

## Domain and scope

Initially (25)–(26) hold on the full compact smooth domain, with the complete coefficient fiber. The symmetrically cut observable maps \(L^2\) into that core, and its commutator is bounded for each fixed \(h\). The commutator form and the residual pairing therefore pass to the minimal graph closure. This uses no self-adjoint extension at normal infinity.

There is no localization of \(P_hv_h\) and no replacement of the original vector by \(\Psi_hv_h\) in the residual. This matters in view of the derivative-collar obstruction in [quartic quadratic localization](quartic-quadratic-localization.md): a small mass or even a small unrestricted graph perturbation does not automatically remove an unbounded differential boundary stress. Here the finite phase-space cutoff makes the observable and its commutator bounded, and the stronger separated microlocal hypothesis (4) removes its collar contribution.

For example, \(\beta=5/12\) gives the residual floor \(ch^{7/6}\). Under the exact inverse scaling to \(K\), this would give a lower bound \(ch^{-1/6}\) for this localized family, rather than a residual tending to zero. The constants are not asserted uniform as \(A\to0\).

The result removes the zero-charge axial family as a source of the required residual when its full transverse state remains inside any tube with the scale (1). It leaves open wider quantum states, other confined families, and the global real approximate-point question for \(K_{\min,\chi}\). It does not settle the higher-rank BFSS assertion.
