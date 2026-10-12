# Internal window graph bound

Date: 2026-10-12. Status: a new quantitative consequence of the existing SU(2) angular coercivity. It controls the whole physical internal spectral window without a multiplicity factor. The retained diagonal estimate and truncation consequences below do not constitute the full Schur comparison sought in [high-spin-exterior-barrier.md](high-spin-exterior-barrier.md), equation (13), and do not supply its missing occupied-channel gap.

## Result

Write \(A=H_2=T+V+Y\), \(T=-\Delta_B/2\), and \(h(B)=\langle B\rangle\). The symbol \(Y\) denotes the Yukawa matrix. Let \(\Pi_m\) be the original physical internal ordinary Spin(9) sum with \(\mu_2\ge m\), where \(m\ge9\), and put

\[
d_m=8+\max(0,\lceil m-6\rceil),\qquad
a_m=\frac{3d_m}{3d_m-32},\qquad
b_m=\frac{2\sqrt2}{3d_m-32}.
\tag{1}
\]

The same transverse allocation used in [high-type-channel-coercivity.md](high-type-channel-coercivity.md), with the general cutoff from [su2-explicit-threshold.md](su2-explicit-threshold.md), gives

\[
T+V\le a_mA,\qquad |B|\le b_mA,
\qquad h\le1+b_mA
\quad\text{as forms on }\operatorname{Ran}\Pi_m.
\tag{2}
\]

In particular \(a_m\le33\) and \(b_m\le2\sqrt2\), uniformly for \(m\ge9\). Define the internal spectral projection and its coordinate scale by

\[
P_\Lambda=\mathbf1_{[0,\Lambda]}(A)\Pi_m,
\qquad
L_{m,\Lambda}=1+b_m(\Lambda+1).
\tag{3}
\]

For every fixed real \(q\ge0\),

\[
\boxed{
\|h^qP_\Lambda\|\le C_q L_{m,\Lambda}^{q},
}
\tag{4}
\]

\[
\boxed{
\|h^q\nabla_BP_\Lambda\|
+\|h^qV^{1/2}P_\Lambda\|
\le C_q(\Lambda+1)^{1/2}L_{m,\Lambda}^{q},
}
\tag{5}
\]

\[
\boxed{
\|h^q\nabla_B^2P_\Lambda\|
+\|h^qVP_\Lambda\|
\le C_q(\Lambda+1)L_{m,\Lambda}^{q}.
}
\tag{6}
\]

The norms are operator norms from the physical internal Hilbert space into the indicated ambient scalar or tensor-valued space. Constants are uniform in \(m\ge9\) and \(\Lambda\ge0\), and can depend on \(q\). The bounds restrict to any smaller spectral or ordinary-type window and allow arbitrary spectator multiplicity.

For the ordinary rectangle \(\lambda=(k,k,k,k)\), every admitted internal type has \(\mu_2\ge k-2\). For integer \(k\ge11\), taking \(m=k-2\) gives \(d_m=k\). If \(\Lambda\asymp\tau_k\asymp k^{4/3}\), then

\[
L_{m,\Lambda}=O(k^{1/3}),\qquad
\|BP_\Lambda\|=O(k^{1/3}),\qquad
\|\nabla_BP_\Lambda\|+\|V^{1/2}P_\Lambda\|=O(k^{2/3}).
\tag{7}
\]

Thus fixed-window higher moments do have uniform control in the growing label. Compactness alone would not give these constants; the weighted form argument does.

## Weighted spectral-window induction

The source of (2) is the existing inequality

\[
T+V\ge\frac{3d_m}{\sqrt2}\,\mathfrak a(B),
\qquad
\|Y(B)\|\le16\sqrt2\,\mathfrak a(B),
\qquad \mathfrak a(B)\ge|B|/2.
\]

These are equations (8)–(10) of [su2-explicit-threshold.md](su2-explicit-threshold.md), with kinetic coefficient \(1/2\), using the exact fermion bound in [su2-fermion-constant.md](su2-fermion-constant.md). Subtraction gives (2), with no spectral approximation or asymptotic input.

Let \(u=P_\Lambda u\). Then \(u\in D(A)\), \(Au=P_\Lambda Au\), and \(\|Au\|\le\Lambda\|u\|\). For a bounded smooth real radial multiplier \(w\), the physical IMS identity is

\[
q_A[wu]
=\operatorname{Re}\langle wAu,wu\rangle
+\frac12\|\nabla w\,u\|^2.
\tag{8}
\]

The multiplier preserves the physical gauge constraint and \(\Pi_m\). Put

\[
M_p=\|h^{p/2}P_\Lambda\|,
\]

and set \(M_p\le1\) for \(p\le0\) when such an index occurs. Suppose \(M_p<\infty\), and choose bounded radial weights increasing to \(h^{p/2}\), with derivative bounded by \(C_ph^{p/2-1}\). Because \(Au\) remains in the same spectral window,

\[
\|wAu\|\le M_p\Lambda\|u\|,
\qquad \|wu\|\le M_p\|u\|.
\]

Combining (8) with \(h\le1+b_mA\), and then passing to the bounded-weight limit, gives

\[
M_{p+1}^2
\le(1+b_m\Lambda)M_p^2+C_pb_mM_{p-2}^2.
\tag{9}
\]

Starting with \(M_0=1\), induction yields \(M_p^2\le C_pL_{m,\Lambda}^p\) for nonnegative integers \(p\). Weighted interpolation gives (4) for every real \(q\ge0\). The argument uses the operator norm of the weighted spectral projection at the preceding step, rather than summing eigenvector estimates. It therefore introduces no rank or multiplicity factor.

Apply (8) with weights tending to \(h^q\), now using (4) for both \(u\) and \(Au\). The result is

\[
q_A[h^qu]\le C_q(\Lambda+1)L_{m,\Lambda}^{2q}\|u\|^2.
\tag{10}
\]

The form estimate \(T+V\le a_mA\), together with \(a_m\le33\), bounds \(\nabla_B(h^qu)\) and \(V^{1/2}h^qu\). Expanding the first gradient proves (5). All domain statements follow through the bounded weights and closedness, without assuming the moments in advance.

## Second operator graph bound

For the source normalization

\[
V=\sum_{a<b}\left(|B^a|^2|B^b|^2-(B^a\cdot B^b)^2\right)
\quad\text{in }\mathbb R^{27},
\]

direct differentiation gives \(\Delta_BV=32|B|^2\). Integration by parts on the smooth core therefore gives

\[
\|(T+V)v\|^2
=\|Tv\|^2+\|Vv\|^2
+\int V|\nabla v|^2-16\||B|v\|^2,
\]

and hence

\[
\|Tv\|^2+\|Vv\|^2
\le\|(T+V)v\|^2+16\||B|v\|^2.
\tag{11}
\]

For \(u=P_\Lambda u\), use \((T+V)u=Au-Yu\), \(\|Y(B)\|\le C|B|\), and (4). Thus

\[
\|(T+V)u\|\le\bigl(\Lambda+CL_{m,\Lambda}\bigr)\|u\|.
\]

For \(v=h^qu\), commute the scalar weight through \(T\), and use (4)–(5). This gives

\[
\|(T+V)(h^qu)\|
+\||B|h^qu\|
\le C_q(\Lambda+1)L_{m,\Lambda}^{q}\|u\|,
\tag{12}
\]

because \(L_{m,\Lambda}\le C(\Lambda+1)\) uniformly in \(m\ge9\). Equations (11)–(12), followed by expansion of \(T(h^qu)\), prove (6). The full Hessian norm is controlled by the Laplacian norm by the Euclidean Fourier identity.

For precision, (11) can first be applied to compact cutoffs of \(h^qu\). Local elliptic regularity follows from \(Au\in L^2\) and the smooth polynomial coefficients. The global first-derivative bound already proved makes the cutoff commutators tend to zero. Fatou's lemma and closedness then give \(Tu,Vu\in L^2\) and the stated estimates. Thus (6) does not assume an unproved operator-domain equivalence for the full BFSS form.

The commutator collection \(\mathcal C(B)=([B_i,B_j])_{i<j}\), in any fixed component convention, satisfies \(\mathcal C^*\mathcal C=cV\) for a fixed normalization constant. Consequently (5) also bounds \(h^q\mathcal C(B)P_\Lambda\). These are the first-derivative and quartic graph bounds naturally entering the longitudinal and frozen-fast charge defects.

## Fast-section derivative

The accepted [neutral fast-line lemma](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), `lem:fast-line`, supplies parameter derivatives and oscillator moments through every prescribed finite order, after choosing a sufficiently small fixed normalized tube. The covariant average and its isolated spectral projection preserve these finite-order bounds, as established in [covariant-fast-moment.md](covariant-fast-moment.md) and [weighted-covariant-charge-defect.md](weighted-covariant-charge-defect.md).

Choose the tube once for the finitely many derivatives needed in the comparison. Let \(z=(B,y)\), \(r=|y|\), \(b=B/r\), and \(e=y/r\), outside a fixed inner region. With the unitary fast dilation \(\mathcal D_r\), the physical section has the form

\[
\chi_{B,y}=\mathcal D_r\chi(b,e).
\]

An internal derivative contributes \(r^{-1}\partial_b\). A center derivative contributes \(r^{-1}\) times parameter derivatives, bounded functions of \(b,e\), and the fast dilation generator. Its repeated application is bounded in a prescribed oscillator norm by using sufficiently many of the available oscillator moments. Therefore, in local bundle frames and also for the corresponding covariant derivatives,

\[
\boxed{
\|\mathcal D_r^{-1}\partial_z^\beta\chi_{B,y}\|_{\mathcal W^s_f}
\le C_{\beta,s}r^{-|\beta|}
}
\tag{13}
\]

for the prescribed finite orders. Constants depend on those orders and the tube, but not on \(\Lambda\) or the angular label. Frame and density derivatives are included by the same smooth normalized-coordinate bounds.

For example, multiplication by a first or second derivative of the fast section has norm \(O(r^{-1})\) or \(O(r^{-2})\), respectively, from the slow Hilbert space to the corresponding fast oscillator space. Composing with \(\nabla_BP_\Lambda\), \(\mathcal C(B)P_\Lambda\), \(BP_\Lambda\), or \(\nabla_B^2P_\Lambda\) costs exactly the factors in (4)–(6). No additional internal moment is needed for these fixed combinations.

## Retained charge diagonal

The combined retained nondifferential charge correction established in [high-superspin-first-moment.md](high-superspin-first-moment.md) has the size

\[
\|d_\alpha(B,y)\|\le
C\left(\frac{|B|}{r^2}+r^{-5/2}\right)
\tag{14}
\]

on the fixed small tube. This is a statement about the combined coefficient; its geometric pieces need not obey separate diagonal cancellation. For \(f=P_\Lambda f\) supported in \(R\le r\le2R\), equation (4) gives

\[
\|d_\alpha f\|
\le C\left(\frac{L_{m,\Lambda}}{R^2}+R^{-5/2}\right)\|f\|.
\tag{15}
\]

Split the physical slow charge as \(S_\alpha=Q_{\alpha,\mathrm{int}}+Q_{\alpha,\mathrm{free}}\). Its internal part has square \(A\), and its free part is controlled by the center kinetic form \(q_{\mathrm{free}}\). Thus, for every fixed \(\epsilon>0\),

\[
\begin{aligned}
2|\operatorname{Re}\langle S_\alpha f,d_\alpha f\rangle|
\le{}&\epsilon q_{\mathrm{free}}[f]\\
&+C_\epsilon\left[
\frac{\sqrt{\Lambda+1}\,L_{m,\Lambda}}{R^2}
+\frac{\Lambda+1}{R^3}
+\frac1{R^2}
+\frac{L_{m,\Lambda}^2}{R^4}
\right]\|f\|^2.
\end{aligned}
\tag{16}
\]

Here the internal cross term is estimated directly using \(\|Q_{\alpha,\mathrm{int}}f\|\le\sqrt\Lambda\|f\|\), rather than absorbing a fixed fraction of \(A\). For the \(R^{-5/2}\sqrt\Lambda\) term, use \(\sqrt\Lambda R^{-5/2}\le(\Lambda R^{-3}+R^{-2})/2\). Young's inequality absorbs the free-charge cross into the displayed center kinetic fraction. The smaller \(R^{-5}\) term is included in \(CR^{-2}\) for \(R\ge1\).

With only the cutoff \(m\ge9\), the leading coefficient supplied by (16) is \(O((\Lambda+1)^{3/2})\). Increasing \(R\) does not turn this \(R^{-2}\) loss into \(CR^{-3}(A+1)+CR^{-2}\) with an energy-independent constant: the same \(R^{-2}\) remains on both sides. Thus the size bound (14) alone does not establish that stronger target. Further structure in the averaged charge square or Schur cancellation would be needed for it.

For the rectangular window in (7), however,

\[
\sqrt{\Lambda+1}L_{m,\Lambda}=O(k),\qquad
L_{m,\Lambda}^2=O(k^{2/3}).
\tag{17}
\]

The diagonal cross can therefore be bounded by an \(O(k/R^2)\) loss, the displayed smaller terms, and a chosen center kinetic fraction, while leaving the internal \(A\) coefficient equal to one. This loss is smaller than the exact \(O(k^2/R^2)\) orbital barrier at large \(k\). It is a useful weaker target for the retained diagonal. It does not control the occupied complement or the off-diagonal Hamiltonian Schur term.

## Internal cutoff and exact threshold

Choose a fixed smooth radial cutoff \(\eta(B/R)\), equal to one for \(|B|\le cR\) and zero for \(|B|\ge2cR\), with \(c\) inside the chosen tube. For each prescribed integer \(N\), equations (4)–(5) give

\[
\|(1-\eta(B/R))P_\Lambda\|
\le C_N\left(\frac{L_{m,\Lambda}}R\right)^N,
\]

\[
\|\nabla_B\eta(B/R)P_\Lambda\|
\le C_NR^{-1}\left(\frac{L_{m,\Lambda}}R\right)^N,
\tag{18}
\]

and analogous tail estimates for the internal gradient and commutator, with the additional factor \((\Lambda+1)^{1/2}\). The charge graph norm of the discarded tail is consequently at most \(C_N(\Lambda+1)^{1/2}(L_{m,\Lambda}/R)^N\).

There is also a squared-tail estimate for the compressed internal form. Applying (8) with \(w=\eta(B/R)\), both \(u\) and \(Au\) belong to \(P_\Lambda\), so their tail factors can both be estimated. It follows that, as a bounded form on \(\operatorname{Ran}P_\Lambda\),

\[
\left\|P_\Lambda\eta A\eta P_\Lambda-AP_\Lambda\right\|
\le C_N(\Lambda+R^{-2})
\left(\frac{L_{m,\Lambda}}R\right)^{2N}.
\tag{19}
\]

The Gram operator \(G_R=P_\Lambda\eta^2P_\Lambda\) differs from the identity on that window by \(O_N((L_{m,\Lambda}/R)^{2N})\). For sufficiently large \(R/L_{m,\Lambda}\), it is invertible, and \(\eta P_\Lambda G_R^{-1/2}\) is an actual isometric embedding of the spectral-window space into the cut-off internal space. Its compressed internal form differs from \(AP_\Lambda\) by the same scale as (19). Center derivatives of this construction are controlled by the radial cutoff derivatives and the differentiated finite-window Gram operator.

The cutoff and Gram normalization preserve physical gauge symmetry, ordinary rotations, and relative orbital degree. Therefore, when the starting channel is the ordinary rectangle, they preserve the exact admitted internal-type restriction used to define \(\tau_k\). On this allowed subspace the internal form remains at least \(\tau_k\) times the norm, including after the isometric cutoff. No replacement of \(\tau_k\) by its semiclassical leading coefficient is necessary. The operator comparison with the uncut \(A\) additionally has the explicit small error (19).

For a fixed label and bounded internal window, taking \(R\) large makes these tails smaller than any prescribed inverse power, with controlled constants. For \(\Lambda\asymp k^{4/3}\), \(m=k-2\), and \(R/k^{1/3}\to\infty\), the energy tail in (19), divided by \(k^2/R^2\), is

\[
O_N\left(\frac{k^{1/3}}R\right)^{2N-2},
\]

which tends to zero for \(N>1\). Fast-coordinate cutoffs of the vacuum have corresponding arbitrary finite-order tails from its oscillator moments: their boundary lies at scaled fast radius of order \(R^{3/2}\). A cutoff-consistent fast-line embedding can therefore use the same Gram correction on a fixed internal window. This observation addresses the retained projection and its cutoff domain; it does not assert positivity or a threshold-relative inverse on the occupied complement.

The ordinary-label statement in this paragraph is deliberate. Multiplication by an internal radial cutoff need not preserve exact superspin. A construction requiring that additional nonlocal label must separately retain its exact projector and control the resulting cutoff operation.

## Scope

The window estimates are uniform quantitative bounds, not merely existence of moments in a finite-dimensional space. They control the coordinate, quartic commutator, first derivative, second derivative, and the prescribed fast-section derivatives needed in a fixed finite-order channel calculation. They also give a cutoff-consistent retained channel at arbitrarily large separation, preserving the exact ordinary internal threshold.

They do not upgrade the known retained charge diagonal to the specific uniform \(R^{-3}(A+1)+R^{-2}\) error in equation (13) of the exterior-barrier note. A weaker \(O(k/R^2)\) diagonal loss is available on the relevant rectangular energy window. The actual occupied-channel gap, the full off-diagonal Hamiltonian form, its Schur cancellation, and control of the discarded internal spectral range remain separate tasks. No eigenvalue absence or exterior nonbinding conclusion is asserted here.
