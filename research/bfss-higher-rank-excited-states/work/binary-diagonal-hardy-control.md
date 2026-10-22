# Binary diagonal Hardy control

Date: 2026-10-22. Batch: 073. Status: actual complete-source Hardy identities, a contractive analytic core reflection, a uniformly bounded complex optical self-response, and a BMO estimate for the remaining diagonal Hilbert term of the unchanged source. A controlled boundary drive would admit a pointwise Hardy estimate, but its required factorization through the full physical feedback is not asserted. No prescribed-energy observation or new eigenvalue is proved. The unit [ENTRY](../ENTRY.md), current status top, and batch 069 coherent-PV note were read on resuming; no old coefficient certificate or independent review was run.

## Actual diagonal estimate

Keep the original error and complete source

$$
\begin{aligned}
e_{0,h}&=\chi(H_h)(W_h\alpha_{5,h}-d_{0,h}),\\
F_{0,h}(t)&=\chi(H_h)\mathcal F_h^\sharp(t),\\
e_{0,h}&=\frac{i}{h}\int_0^\infty e^{itH_h/h}F_{0,h}(t)\,dt .
\end{aligned}
\tag{1}
$$

The terminal term \(-\chi(H_h)W_hb_4(t)\), every earlier history, and the original early time interval remain in (1). The input bounds are

$$
\|e_{0,h}\|+\|\rho e_{0,h}\|\le Ch^5,
\qquad
\|F_{0,h}(t)\|\le Ch^6(1+t)^{-3}.
\tag{2}
$$

Use the full physical optical row of [coherent PV regularity](binary-coherent-pv-regularity.md), equations (37)–(38):

$$
g_q(\lambda)\,d\lambda
=C_h(\lambda)^*P_H(d\lambda)q,
\qquad
\|g_q\|_{L^2(J)}\le\pi^{-1}\|P_H(J)q\|.
\tag{3}
$$

This notation denotes its bounded right-spectral synthesis construction, not a pointwise operation on an arbitrary \(L^2\) physical vector. The row uses the full physical spectral measure. Nonradiating diagonal atoms are annihilated in the complete product; unselected open channels and all physical complementary fields remain.

On a fixed interval containing several full physical child thresholds, use the original common coarea frame and combine the regular-patch rows almost everywhere. Orthogonality of the corresponding physical spectral projections preserves the bound in (3), without counting patches or channels. Values on the full threshold set are excluded from regular-energy conclusions. No smaller admitted threshold set is substituted.

Let \(I_{\rm obs}\Subset I_0\) be fixed intervals where the physical filter bridge is one, containing all original mesoscopic windows for small \(h\). The actual ninth-order comparison in [original error accuracy](binary-original-error-accuracy.md) supplies

$$
P_H(I_0)e_{0,h}
=P_H(I_0)(W_hb_h+R_h),
\quad
\|b_h\|+\|h\partial_\lambda b_h\|\le Ch^5,
\quad
\|R_h\|+\|\rho R_h\|\le Ch^8.
\tag{4}
$$

The coefficient and physical remainder in (4) estimate the unchanged source. They do not replace its preparation or its wave operator. Sobolev gives
\(\|b_h\|_\infty\le Ch^{9/2}\).
The actual Ward row satisfies

$$
K_h(\lambda)=C_h(\lambda)^*\Phi_{H,h}^-(\lambda),
\qquad \|K_h(\lambda)\|\le\pi^{-1}.
\tag{5}
$$

Choose a fixed smooth \(\vartheta\), supported in \(I_0\) and equal to one near \(I_{\rm obs}\). The exact full optical decomposition is

$$
\vartheta g_{e_{0,h}}=a_h+r_h,
\qquad
a_h=\vartheta K_hb_h,
\qquad
r_h=\vartheta g_{R_h},
\tag{6}
$$

with

$$
\boxed{
\|a_h\|_\infty\le Ah^{9/2},\qquad
\|a_h\|_2\le Ah^5,\qquad
\|r_h\|_2\le Ah^8 .
}
\tag{7}
$$

No energy derivative of \(K_h\), physical LAP constant, or threshold count occurs in (7).

Write

$$
(\mathfrak H f)(E)
=\operatorname{PV}\int_{\mathbb R}
\frac{f(\lambda)}{\lambda-E}\,d\lambda .
\tag{8}
$$

Its \(L^2\) norm is \(\pi\). The following estimate holds in the Hilbert-valued BMO norm, independently of the channel dimension:

$$
\boxed{
[\mathfrak H a_h]_{\mathrm{BMO}_2}\le16Ah^{9/2},
\qquad
\|\mathfrak H r_h\|_2\le\pi Ah^8 .
}
\tag{9}
$$

The omitted display part of the spectral integral is retained:
\(\mathfrak H((1-\vartheta)g_{e_{0,h}})\).
On \(I_{\rm obs}\), its spectral distance from the cutoff transition is fixed, so Cauchy–Schwarz and (3) bound it by \(Ch^5\). Any spectral interval outside the window where the optical row is constructed remains as the separate physical resolvent term of equation (43) in the coherent-PV note. It is not set to zero.

Consequently the remaining diagonal Hilbert term

$$
\mathfrak D_h(E)
=\operatorname{PV}\int_J
\frac{g_{e_{0,h}}(\lambda)}{\lambda-E}\,d\lambda
\tag{10}
$$

has an exponential exceptional tail from its actual channel part and the explicit \(L^2\) tail from \(R_h\). In particular there is a sufficiently large fixed \(K\) such that

$$
\boxed{
\left|\left\{
E\in I_{\rm obs}:
\|\mathfrak D_h(E)\|>
Kh^{9/2}\log(2/h)
\right\}\right|
\le C\frac{h^7}{\log^2(2/h)}.
}
\tag{11}
$$

The same conclusion holds for
\(\mathfrak D_h+i\pi g_{e_{0,h}}\), after increasing \(K\).
These are almost-everywhere energy statements on the full physical regular set. They do not select a prescribed center. Full physical child thresholds, not merely admitted thresholds, remain excluded from any regular-boundary interpretation; their values do not change the measure estimate.

## Mean oscillation proof

For a Hilbert-valued \(f\in L^\infty\cap L^2\), take an interval \(I\), write
\(f=f\mathbf1_{2I}+f\mathbf1_{(2I)^c}\), and use the far-field value at the center of \(I\) as a comparison constant. The local part has normalized \(L^2(I)\) norm at most
\(\pi\sqrt2\|f\|_\infty\).
The difference of the far kernels has integral at most \(2\), so its norm is at most \(2\|f\|_\infty\). Replacing that comparison constant by the interval mean costs at most another factor two. Therefore

$$
[\mathfrak Hf]_{\mathrm{BMO}_2}
\le2(\pi\sqrt2+2)\|f\|_\infty
\le16\|f\|_\infty .
\tag{12}
$$

This proof uses only the Hilbert-space \(L^2\) estimate and the norm triangle inequality. It has no multiplicity factor.

The corresponding John–Nirenberg estimate can also be obtained in the Hilbert norm by dyadic stopping. If \(F\) has BMO mean-oscillation bound \(\beta\), the maximal subintervals on which the mean of \(\|F-F_I\|\) exceeds \(2\beta\) have total length at most \(|I|/2\), and their means differ from \(F_I\) by at most \(4\beta\). Iteration gives

$$
\left|\{E\in I:\|F(E)-F_I\|>t\}\right|
\le2|I|\exp\left(-\frac{\log2}{4\beta}t\right).
\tag{13}
$$

For \(F=\mathfrak H a_h\), the interval mean satisfies

$$
\|F_I\|
\le\pi |I|^{-1/2}\|a_h\|_2
\le C h^5|I|^{-1/2}.
\tag{14}
$$

Thus, for any interval \(I\subset I_{\rm obs}\), positive \(t,s\), and a fixed bound \(B_h\le Ch^5\) for the retained far spectral part,

$$
\begin{aligned}
&\left|\left\{E\in I:
\|\mathfrak D_h(E)\|>
Ch^5|I|^{-1/2}+B_h+t+s
\right\}\right|\\
&\qquad\le
2|I|\exp\left(-c\,t/(Ah^{9/2})\right)
+\pi^2A^2h^{16}s^{-2},
\qquad c=\frac{\log2}{64}.
\end{aligned}
\tag{15}
$$

Taking \(I=I_{\rm obs}\) and \(t,s\) to be fixed multiples of
\(h^{9/2}\log(2/h)\) proves (11). Choose the first multiple large enough that the exponential term is \(O(h^8)\). The residual term is \(O(h^7/\log^2(2/h))\). On an original window of length \(\delta_h=h^a\), \(1/2<a<1\), the mean in (14) is even smaller than \(Ch^{9/2}\).

The logarithmic level is \(o(h^{13/3})\). Moreover, excising (11) from an original observation with detector density at most \(Ch^{-1}\) and source-channel norm at most one costs at most

$$
C\left(h^{-1}\frac{h^7}{\log^2(2/h)}\right)^{1/2}
=C\frac{h^3}{\log(2/h)}
=o(h^2\delta_h).
\tag{16}
$$

Thus this additional diagonal constraint is compatible with the already established positive original-source pairing. Equation (16) is an integral statement; it asserts neither the value at a prescribed energy nor the width of a component of the original observation set.

The absolute mean anchor also works at the logarithmic window scale. Write \(L_h=\log(2/h)\) and let \(|I_h|\asymp hL_h\). Equation (14) gives

$$
\|(\mathfrak H a_h)_{I_h}\|
\le Ch^{9/2}L_h^{-1/2}.
\tag{16a}
$$

Thus the mean is smaller than the level in (11); it is not an uncontrolled BMO additive constant. Apply this to the original logarithmic-window observation, in its original fixed coarea frame. The extension of the unchanged common observation to this width is [common bright component](binary-common-bright-component.md), equations (3), (7)–(8), using [logarithmic radiation window](binary-logarithmic-radiation-window.md). Let \(\mathcal O_h\) denote that common-bright set, with its full physical threshold exclusion, original compact-return accuracy, and original weighted pairing:

$$
|\mathcal O_h|\ge c h^7L_h^2,
\qquad
\operatorname{Re}\int_{\mathcal O_h}
w_h(E)F_h(E)\,dE\ge c h^3L_h.
\tag{16b}
$$

Here \(w_h,F_h\) are the unchanged original observation weight and source-detector pairing. Retain its detector bound \(G_h(E)\le Ch^{-1}\) and its source-channel \(L^2\) norm at most one. Let \(\mathcal B_h^{\rm diag}\) be the measurable exceptional set in (11), using a Borel representative of the diagonal Hilbert term, and set
\(\mathcal O_h^{\rm diag}=\mathcal O_h\setminus\mathcal B_h^{\rm diag}\).
Then

$$
\begin{aligned}
|\mathcal O_h^{\rm diag}|&\ge \tfrac c2h^7L_h^2,\\
\left|\int_{\mathcal O_h\cap\mathcal B_h^{\rm diag}}
w_hF_h\,dE\right|
&\le C\left(h^{-1}h^7L_h^{-2}\right)^{1/2}
=Ch^3L_h^{-1},\\
\operatorname{Re}\int_{\mathcal O_h^{\rm diag}}w_hF_h\,dE
&\ge\tfrac c2h^3L_h .
\end{aligned}
\tag{16c}
$$

Consequently there are common bright regular Lebesgue points, and a positive-measure set of such points, where the separated diagonal Hilbert term is
\(O(h^{9/2}L_h)=o(h^{13/3})\), with positive original aggregate pairing still present. This imposes no small source-clock constant and uses no cancellation with the off-diagonal PV term. It is not a new open-set assertion or a bound on an entire component of \(\mathcal O_h\). The original compact-return estimate on \(\mathcal O_h\) was already established; the new constraint concerns the separated diagonal term itself.

The cutoffs in (6) stay on the fixed bridge plateau, so the retained \((1-\vartheta)\) diagonal integral is still \(O(h^5)\), with fixed spectral separation. All full physical child thresholds and genuine nonradiating pole cancellations retain their original treatment.

## Exact causal leakage

There is an exact causal formula for the actual row in (3). Use one fixed spectral window \(J\), extend its row by zero outside \(J\), and let

$$
\mathcal F_h f(\tau)
=(2\pi h)^{-1/2}
\int_{\mathbb R}e^{-i\tau\lambda/h}f(\lambda)\,d\lambda .
\tag{17}
$$

Denote the Hardy projection onto \(\tau<0\) by \(\mathsf P_-\), and write
\(\mathsf P_{<-a}\) for the projection onto \(\tau<-a\).
The right-spectral construction intertwines the physical evolution:

$$
g_{e^{itH_h/h}q}(\lambda)
=e^{it\lambda/h}g_q(\lambda).
\tag{18}
$$

Consequently the complete source (1) gives the Bochner identity

$$
g_{e_{0,h}}(\lambda)
=\frac{i}{h}\int_0^\infty
e^{it\lambda/h}g_{F_{0,h}(t)}(\lambda)\,dt .
\tag{19}
$$

Multiplication by \(e^{it\lambda/h}\) shifts the spectral-time variable by \(t\). For every \(a\ge0\), this gives the exact leakage formula

$$
\boxed{
\mathsf P_{<-a}g_{e_{0,h}}
=\frac{i}{h}\int_0^\infty
e^{it\lambda/h}
\mathsf P_{<-a-t}g_{F_{0,h}(t)}\,dt .
}
\tag{20}
$$

In particular,

$$
\|\mathsf P_{<-a}g_{e_{0,h}}\|_2
\le h^{-1}\int_0^\infty
\|\mathsf P_{<-a-t}g_{F_{0,h}(t)}\|_2\,dt .
\tag{21}
$$

The late-birth part has the quantitative estimate

$$
\left\|
\frac{i}{h}\int_T^\infty e^{it\lambda/h}
\mathsf P_{<-a-t}g_{F_{0,h}(t)}\,dt
\right\|_2
\le\frac{A}{2\pi}h^5(1+T)^{-2}.
\tag{22}
$$

The entire earlier term \(0\le t<T\) remains in (20). Positive physical source time therefore does not by itself give vanishing negative spectral-time support. The missing quantity is the actual advanced tail on the right of (21), with every source history still present.

The unnormalized transform
\(\widehat F_{0,h}(E)=\int_0^\infty e^{itE/h}F_{0,h}(t)\,dt\)
is analytic in the upper half-plane of the independent source parameter \(E\). This does not identify the Hardy support of (19) in the physical spectral variable \(\lambda\): the row \(g_{F_{0,h}(t)}(\lambda)\) already depends on \(\lambda\). The exact source quotient in the preceding note retains this distinction.

## Actual core Schur kernel

Use the complete physical core, its conormal \(N_i=h^2\partial_{n_i}/2\), and the fixed positive elliptic impedance \(Z\) from [source return dwell](binary-source-return-dwell.md). The impedance is independent of energy. In the physical boundary Hilbert space put

$$
\mathcal W=\frac{2}{ih}N_i u,
\qquad
a_\pm=\frac12
\left(Z^{1/2}\gamma u\pm Z^{-1/2}\mathcal W\right).
\tag{23}
$$

For \(\operatorname{Im}z>0\), let
\(u=P_i(z)a_-\) and \(a_+=R_i(z)a_-\).
The actual impedance problem is analytic in that half-plane. Uniqueness follows from the energy identity below; the elliptic impedance problem then has no upper-half-plane pole.

Polarizing the full physical Green identity at \(z,w\) gives

$$
\boxed{
I-R_i(w)^*R_i(z)
=-\frac{i(z-\overline w)}{h}P_i(w)^*P_i(z).
}
\tag{24}
$$

In particular,

$$
I-R_i(z)^*R_i(z)
=\frac{2\operatorname{Im}z}{h}P_i(z)^*P_i(z)\ge0.
\tag{25}
$$

Thus \(R_i\) is a norm-one operator-valued Schur multiplier. The positive kernel

$$
\frac{I-R_i(w)^*R_i(z)}
{-i(z-\overline w)}
=h^{-1}P_i(w)^*P_i(z)
\tag{26}
$$

is exactly the Gram kernel of the physical interior Poisson field. There is no channel-count factor, residence upper bound, or exterior child-threshold gap in this core statement. Its real-axis derivative is the earlier dwell identity; (24) is its full two-energy version.

## Hardy port estimate

For any upper-half-plane Schur multiplier \(S(E)\) on a fixed Hilbert space, multiplication preserves the upper Hardy space. Translation of that statement gives

$$
\mathsf P_{<-a}S
=\mathsf P_{<-a}S\mathsf P_{<-a},
\qquad
\|\mathsf P_{<-a}(Sf)\|_2
\le\|\mathsf P_{<-a}f\|_2 .
\tag{27}
$$

Integrating these tail inequalities by layer cake yields, for every \(s\ge0\),

$$
\boxed{
\bigl\||hD_E|^s\mathsf P_-(Sf)\bigr\|_2
\le
\bigl\||hD_E|^s\mathsf P_-f\bigr\|_2 .
}
\tag{28}
$$

No derivative of \(S\) appears. At \(s=1\), the Hilbert-valued Sobolev inequality and
\(\|Sf(E)\|\le\|f(E)\|\) therefore imply

$$
\boxed{
\|\mathsf P_\pm(Sf)\|_\infty
+\pi^{-1}\|\mathfrak H(Sf)\|_\infty
\le C h^{-1/2}
\left(\|f\|_2+\|h\partial_Ef\|_2\right).
}
\tag{29}
$$

For the upper multiplier, (28) directly controls the negative projection; the positive projection is \(Sf-\mathsf P_-(Sf)\). The lower-half-plane adjoint multiplier has the symmetric statement. This applies to the actual \(R_i\) of (24), even if its dwell derivative is large.

There is also a useful logarithmic variant with controlled exterior factors. Suppose an exact factorization on the observation interval has the form

$$
v_h(E)=m_{\rm out}(E)S(E)m_{\rm in}(E)b_h(E),
\tag{30}
$$

where \(S\) is one actual Schur multiplier or its lower-half-plane adjoint, the two exterior factors are uniformly bounded, and their Hölder seminorms have polynomial growth in \(h^{-1}\). Retain fixed energy cutoffs when extending those factors; \(b_h\) is the actual compactly filtered coefficient in (4). Then

$$
\boxed{
\|\mathfrak H v_h\|_{L^\infty(I_{\rm obs})}
\le C h^{9/2}\bigl(1+|\log h|\bigr).
}
\tag{31}
$$

To prove this, freeze \(m_{\rm in}(\lambda)\) at the observation energy \(E\) in the principal integral. Apply (29) to the drive \(m_{\rm in}(E)b_h(\lambda)\). The remaining kernel is bounded using
\(\|b_h\|_\infty\le Ch^{9/2}\) and
\(\|m_{\rm in}(\lambda)-m_{\rm in}(E)\|
\le\min\{2M,H|\lambda-E|^\alpha\}\).
Its integral against \(1/|\lambda-E|\) on the fixed support of \(b_h\) is at most
\(C_{\alpha,M}(1+\log(1+H))\).
Freeze the outer factor in the same way. This proves (31) without paying a full derivative loss for either exterior multiplier.

Equation (30) is an exact-factorization criterion, not an assertion about
\(K_h=(i/2\pi)(I-A_{\rm ext}^*A_H)\).
The relative on-shell scattering factor need not itself be Schur merely because its real-axis values are contractions; reference phases and the actual full feedback must be retained. Nor does the physical source \(\widehat F_{0,h}\) automatically provide the controlled boundary drive in (29).

## Complete optical self-response

The actual compact column admits a stronger on-shell identity than its imaginary-part optical bound. Let
\(u_E=\Phi_{{\rm ext},h}^-(E)\), with the original output cutoff included, and let \(B_E\) be its common outgoing amplitude with the full physical column \(\Phi_{H,h}^-(E)\). Their complete incoming amplitudes are \(A_{\rm ext}^-\) and \(A_H^-\).

Direct integration of the scalar commutator gives

$$
\boxed{
C_h(E)^*\eta_\infty u_E
=D_{{\rm ext},h}(E)
=\frac{h^2}{2}\int|\nabla\eta_\infty|^2u_E^*u_E
\ge0,
\qquad \|D_{{\rm ext},h}(E)\|\le Ch .
}
\tag{32}
$$

Indeed the difference between the middle expression and the first one is

$$
\frac{h^2}{2}\int
\eta_\infty\nabla\eta_\infty\cdot
\left(u_E^*\nabla u_E-(\nabla u_E)^*u_E\right).
\tag{33}
$$

The matrix current in parentheses is divergence-free for the full exterior homogeneous equation. Its flux is zero at the Dirichlet boundary and therefore at every enclosing exterior surface, including all retained, complementary, and closed components. Equation (33) consequently vanishes. The local generalized-column bound is \(O(h^{-1/2})\), so the positive quadratic expression in (32) is \(O(h)\).

The exact identity
\(R_H^-(E)C_h(E)=\eta_\infty u_E-\Phi_{H,h}^-(E)\)
and the coarea Ward row now give

$$
\boxed{
C_h(E)^*R_H^-(E)C_h(E)
=D_{{\rm ext},h}(E)
-\frac{i}{2\pi}
\left(B_E^*B_E-A_{\rm ext}^{-*}A_H^-\right).
}
\tag{34}
$$

The outgoing \(B_E\) includes the original cutoff; it is not silently replaced by an identity on all channels. Since all amplitude maps have norm at most one,

$$
\boxed{
\|C_h(E)^*R_H^\pm(E)C_h(E)\|
\le Ch+\pi^{-1}.
}
\tag{35}
$$

The plus identity is the adjoint of (34). Thus the actual energy-matched self-response has a uniformly bounded real principal-value part as well as a bounded imaginary part. Genuine nonradiating pole residues remain annihilated in this full product.

For an actual force of the form \(C_h(E)a(E)\), (35) bounds its tested response by \(C\|a(E)\|\). It does not factor the unchanged \(e_{0,h}\) through that range. Because the column itself depends on \(E\), (35) also does not assert a uniform resolvent bound with one column frozen at a different energy.

## Scope

The new actual diagonal control is (9)–(16): a BMO main term plus the complete physical \(h^8\) remainder, with a logarithmic-level exceptional set small enough for the unchanged observation. Equations (20)–(22) identify the precise advanced spectral-time component of the complete causal source. Equations (24)–(31) control actual core reflection and any genuinely established boundary-drive factorization without a dwell derivative loss. Equations (32)–(35) bound the complete complex optical self-response.

The full exterior feedback and its inhomogeneous source port are not replaced by an incoming-only surrogate here. A prescribed-center bound for the original diagonal Hilbert term remains unproved.
