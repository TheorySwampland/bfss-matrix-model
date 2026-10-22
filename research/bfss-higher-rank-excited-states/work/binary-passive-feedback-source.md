# Binary passive feedback source

Date: 2026-10-22. Batch: 073. Status: an exact positive complex-energy kernel for the complete physical boundary feedback, and a causal Hardy bound for the actual inhomogeneous source drive. The positive kernel includes both the core and the full exterior. The drive bound retains the original completed source, its early core part and its noncompact terminal part. It is an energy-integrated bound, not the missing pointwise real-axis bound. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full, together with the current status and the last binary checkpoint. The actual port convention is that of [source return dwell](binary-source-return-dwell.md) and [stationary reverse port return](stationary-reverse-port-return.md). No old certificate was rerun. The source and wave operator remain unchanged.

## Complete impedance port

Fix the actual physical interface and a positive elliptic impedance \(Z\), independent of the energy parameter. Use the full boundary space, including every child, fast and angular component. With the conormal oriented outward from the core, retain

$$
\mathcal W=\frac{2}{ih}N_i u,
\qquad
a_\pm=\frac12\bigl(Z^{1/2}\gamma u
\pm Z^{-1/2}\mathcal W\bigr).
\tag{1}
$$

For \(\operatorname{Im}z>0\), let \(P_i(z)a\) be the homogeneous core field with \(a_-=a\), and let \(P_e(z)b\) be the homogeneous square-integrable exterior field with \(a_+=b\). Their reflected ports are

$$
a_+(P_i(z)a)=R_i(z)a,
\qquad
a_-(P_e(z)b)=R_e(z)b.
\tag{2}
$$

These are the actual impedance problems. The exterior is not replaced by its open-channel part. At nonreal energy its field is square-integrable, so its Green identity has no flux at infinity. Its existence follows from the dissipative impedance realization; the same realization is used for the forced fields below.

Polarized Green identities give

$$
\boxed{
\begin{aligned}
I-R_i(w)^*R_i(z)
&=-\frac{i(z-\bar w)}h P_i(w)^*P_i(z),\\
I-R_e(w)^*R_e(z)
&=-\frac{i(z-\bar w)}h P_e(w)^*P_e(z).
\end{aligned}}
\tag{3}
$$

For the exterior identity, its own outward conormal is \(-N_i\); this reversal is what makes the incoming port \(a_+\) and gives the same sign as the core identity. At \(w=z\),

$$
I-R_j(z)^*R_j(z)
=\frac{2\operatorname{Im}z}{h}P_j(z)^*P_j(z)\ge0,
\qquad j=i,e.
\tag{4}
$$

Both reflections are therefore analytic Schur multipliers in the upper half-plane. This statement involves no real-axis LAP constant or separation from a child threshold. It does not assert a strict operator-norm contraction uniformly in the boundary dimension.

## Full feedback kernel

Set

$$
\mathcal R(z)=R_e(z)R_i(z),
\qquad
\mathcal M(z)=I-\mathcal R(z),
\qquad
\Psi(z)a=\bigl(P_i(z)a,\ P_e(z)R_i(z)a\bigr).
\tag{5}
$$

The two components in \(\Psi\) belong to the orthogonal physical core and exterior spaces. They have the same outgoing interface port; their incoming-port mismatch is \(\mathcal M(z)a\). The actual elliptic matching construction and self-adjointness of the uncut physical Hamiltonian give the inverse of \(\mathcal M(z)\) for \(\operatorname{Im}z>0\) on its port space. Equivalently, a zero mismatch would give a global nonreal homogeneous physical solution, which is zero, and the established high-boundary ellipticity supplies the Fredholm surjectivity. This uses that construction rather than a norm-contractive Neumann series.

The product rule for the two defects in (3) is exact:

$$
\boxed{
I-\mathcal R(w)^*\mathcal R(z)
=-\frac{i(z-\bar w)}h\Psi(w)^*\Psi(z).
}
\tag{6}
$$

Introduce the Cayley feedback function and its physical lift,

$$
\mathcal F(z)=i\bigl(I+\mathcal R(z)\bigr)\mathcal M(z)^{-1},
\qquad
\mathcal U(z)=\Psi(z)\mathcal M(z)^{-1}.
\tag{7}
$$

Multiplying (6) by the two actual inverses proves

$$
\boxed{
\frac{\mathcal F(z)-\mathcal F(w)^*}{z-\bar w}
=\frac2h\mathcal U(w)^*\mathcal U(z),
\qquad
\operatorname{Im}\mathcal F(z)
=\frac{2\operatorname{Im}z}{h}\mathcal U(z)^*\mathcal U(z)\ge0.
}
\tag{8}
$$

Thus the complete feedback has an operator-valued Herglotz function whose positive kernel is the complete physical lift Gram. Both the core residence and the exterior return appear in (8). A fixed finite boundary compression of \(\mathcal F\) preserves this identity with the compressed physical lift; no open channel or pole coordinate is deleted by that observation.

Equation (8) is stronger than positivity of the core dwell matrix alone. It is also different from a bounded scattering multiplier: \(\mathcal R\) is Schur, whereas \(\mathcal M^{-1}\) and its Cayley transform need not be uniformly bounded near the real axis.

## Real radiation identity

On a regular real-energy patch, keep the complete physical exterior radiation map \(T_{\rm out}(E)\) in the unit-current convention of the port construction. Current conservation gives

$$
R_i(E)^*R_i(E)=I,
\qquad
I-R_e(E)^*R_e(E)=T_{\rm out}(E)^*T_{\rm out}(E).
\tag{9}
$$

Consequently, for

$$
\mathcal L(E)
=T_{\rm out}(E)R_i(E)\mathcal M(E)^{-1},
\tag{10}
$$

the real boundary of the same Cayley function satisfies

$$
\boxed{\operatorname{Im}\mathcal F(E)=\mathcal L(E)^*\mathcal L(E).}
\tag{11}
$$

There is no factor of \(2\) or \(\pi\) in (11), since \(T_{\rm out}\) uses the original unit-current port normalization. Converting to a \(dE\) spectral density introduces the usual Stone factor separately. This is the full feedback optical identity, not a compression to a presumed source range.

For example, a fixed boundary vector \(a\) has the positive-measure estimate

$$
\int_{E_c-d}^{E_c+d}\|\mathcal L(E)a\|^2\,dE
\le
\frac{\pi(d^2+\eta_0^2)}{\eta_0}
\operatorname{Im}\langle a,\mathcal F(E_c+i\eta_0)a\rangle,
\qquad \eta_0>0.
\tag{12}
$$

To prove (12), apply the scalar Herglotz representation to \(\langle a,\mathcal F(z)a\rangle\). Its absolutely continuous measure density is \(\pi^{-1}\|\mathcal L(E)a\|^2\), and the Poisson kernel is at least \(\eta_0/(d^2+\eta_0^2)\) on the displayed interval. All other measure components and the possible nonnegative linear term only increase the right side. This estimate does not substitute an energy-dependent source drive for the fixed \(a\).

The regular real-axis patch in (9)–(11) excludes the full physical child threshold set. Equation (11) identifies the absolutely continuous boundary density there. At a genuine parent eigenvalue, the Herglotz measure of \(\mathcal F\) may have a positive atom even though the radiating product \(\mathcal L\) annihilates the corresponding nonradiating pole residue. Such an atom remains on the right of the positive-measure estimate (12); it is not removed by a radiation argument. No bounded value of \(\mathcal F\), or separate matching inverse, is asserted at that pole.

## Actual forced source

For a physical \(q\), let \(q_i,q_e\) be its restrictions to the core and exterior. Let \(v_i(z;q_i)\) solve the forced core equation with zero incoming port \(a_-=0\), and let \(v_e(z;q_e)\) solve the forced exterior equation with zero incoming port \(a_+=0\). Define

$$
j_i(z)q_i=a_+(v_i),
\qquad
j_e(z)q_e=a_-(v_e).
\tag{13}
$$

These are actual forced impedance solutions, including their full physical components. They are not freely chosen incoming data. The complete matching equations are

$$
\begin{aligned}
a_+&=R_i a_-+j_iq_i,\\
a_-&=R_e a_++j_eq_e,\\
\mathcal M a_-&=d_q,
\qquad d_q=j_eq_e+R_ej_iq_i.
\end{aligned}
\tag{14}
$$

On a regular real patch the true radiated coefficient is

$$
\boxed{
\beta_q=\beta_{{\rm dir},q}+\mathcal L(E)d_q(E),
\qquad
\beta_{{\rm dir},q}
=\operatorname{Out}(v_e)+T_{\rm out}j_iq_i.
}
\tag{15}
$$

This formula retains early interior forcing as well as exterior forcing. In particular, it applies to the original \(q=e_{0,h}\), and separately to every actual time slice \(F_{0,h}(t)\) of the full coherent defect. Restriction of the source to the two domains introduces no interface delta source; matching the two port equations restores the full Cauchy data. The noncompact completed-wave term is part of \(q_e\), not discarded by declaring the source exterior or compact.

## Causal source-port bound

There is an actual source property stronger than arbitrary \(L^2_E\) membership of \(d_q\). The zero-incoming impedance realizations \(H_{i,Z}\) and \(H_{e,Z}\) are dissipative. Let \(V_j(t)=\exp(-itH_{j,Z}/h)\), \(t\ge0\), denote their contraction evolutions. For domain vectors, the physical energy identity is

$$
\frac{d}{dt}\|V_j(t)q_j\|^2
=-\|a_{{\rm out},j}(V_j(t)q_j)\|^2,
\qquad
a_{{\rm out},i}=a_+,\quad
a_{{\rm out},e}=a_- .
\tag{16}
$$

At the exterior boundary its normal points into the core, giving the same dissipation sign. At spatial infinity there is no boundary loss in the norm of the entire exterior Hilbert space. Approximation in the closed dissipative form extends the integrated inequality to every \(q_j\in L^2\):

$$
\int_0^\infty
\|a_{{\rm out},j}(V_j(t)q_j)\|^2\,dt
\le\|q_j\|^2.
\tag{17}
$$

The Laplace representation of the same actual forced resolvent gives

$$
j_j(z)q_j
=\frac{i}{h}\int_0^\infty
e^{izt/h}a_{{\rm out},j}(V_j(t)q_j)\,dt,
\qquad \operatorname{Im}z>0.
\tag{18}
$$

Thus each forced port belongs to the upper-half-plane Hardy space. In the convention without a prefactor in the energy Fourier transform, Plancherel and (17) prove

$$
\boxed{
\sup_{\eta>0}\int_{\mathbb R}
\|j_j(E+i\eta)q_j\|^2\,dE
\le\frac{2\pi}{h}\|q_j\|^2.
}
\tag{19}
$$

Because the actual exterior reflection is a Schur multiplier by (4), the complete source drive in (14) satisfies

$$
\boxed{
d_q\in H^2(\mathbb C_+;\mathcal B),
\qquad
\|d_q\|_{H^2}
\le\sqrt{\frac{2\pi}{h}}
\bigl(\|q_i\|+\|q_e\|\bigr)
\le\sqrt{\frac{4\pi}{h}}\|q\|.
}
\tag{20}
$$

This statement is for the actual complete physical drive. For the unchanged completed source and its actual time slices it gives, respectively,

$$
\|d_{e_{0,h}}\|_{H^2}\le Ch^{9/2},
\qquad
\|d_{F_{0,h}(t)}\|_{H^2}
\le Ch^{11/2}(1+t)^{-3}.
\tag{21}
$$

No derivative of the physical scattering matrix or a physical LAP constant is used in (19)–(21). These estimates concern the source drive before full feedback. The comparison between its spectral variable and the independent birth time remains exact; a positive birth-time integral is not declared to have one-sided spectral-time support merely from its integration range.

## Remaining real-axis step

The new positivity is (8) and (11), with the actual causal source bound (20). Their limitations are precise. A Schur bound for \(\mathcal R\) does not bound \((I-\mathcal R)^{-1}\) as a Hardy multiplier. Equation (12) bounds a fixed drive, whereas the unchanged source produces the correlated energy-dependent \(d_q(E)\) of (14). Applying a fixed-drive estimate to that function would discard its physical forcing dependence.

Likewise, the time weight needed for \(h\partial_Ed_q\) is a first time moment of the dissipative outgoing port in (18). The unweighted energy identity (17) does not estimate that moment. It can include long residence in either domain. The exact source-port causality therefore does not by itself prove the pointwise bound for the real-axis diagonal Hilbert transform, a small clock constant, or coverage of the complete matching kernel.

This distinction is compatible with the new optical self-response and Hardy estimates developed in the companion source analysis: a controlled drive through a genuine Schur factor is different from the full inhomogeneous feedback (15). The source, entire coherent history and full threshold tower remain the same throughout this note.
