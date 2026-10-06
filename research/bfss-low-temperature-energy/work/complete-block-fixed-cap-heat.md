# Complete block fixed cap charge weight

Canonical copy of the fully reviewed [source](../msg/complete-block-fixed-cap-heat18.md). Promotion changes only this provenance and relative links; the mathematical argument and review verdict are preserved.

## Statement and scope

At every fixed positive gap and fast cap, the projected complete-block fast heat operator has no uniform representation envelope whose angular trace is summable. In particular, no finite scalar multiple of an exponential Casimir-degree or highest-weight-degree penalty bounds this operator on the unbounded axial base. The assertion already holds for its zero-fermion coefficient at rank three.

This answers the [fixed-cap task](../msg/complete-block-fixed-cap-task18.md), using the full [entry](../ENTRY.md), [problem](../input/problem.md), [projected operator proof](../msg/complete-block-charge-gt-check18.md), and [capped joint boson construction](../msg/complete-block-charge-boson18.md), all read in full. The previously committed charge batch remains unchanged. The result concerns a uniform operator envelope, not its necessity for the actual slow Gibbs average and not the complete physical heat trace.

## Actual fixed setting

Fix \(N=3\), the partition \(2+1\), and \(\beta,r,L,\tau>0\). Use the complete-block axial base and fixed Gram cap

\[
\begin{split}
H&=S(U(2)\times U(1)),\\
\mathcal B&=\left\{B:\Omega(B_1):=B_1^3I_2-B_1^{(2)}>rI_2,\quad
\sum_{\mu=2}^9B_\mu^2<L^2I_3\right\},\\
\mathcal C_\tau&=\left\{Y:\sum_{\mu=2}^9Y_\mu^2<\tau^2I_3\right\},\\
\mathscr H_s&=L^2(\mathcal B;\mathcal F_s),\qquad
\mathcal K_f=L^2(\mathcal C_\tau)\otimes\mathcal F_f .
\end{split}
\tag{1}
\]

There are four slow and four fast color dimensions. Thus the complete slow and fast fermion modules each have dimension \(2^{32}\); the fast boson has 32 real coordinates. The slow fermions include the eight complex relative-center modes. The slow residual action is central-neutral and factors through \(SO(3)\); its irreducible types are the integer spins \(j\ge0\).

Let \(N_b^{\rm D}(B_1)=H_b^{\rm D}(B_1)-E_0(B_1)\ge0\) be the actual capped axial oscillator after subtracting its unrestricted zero point. Let \(N_F^0\) be the fixed axial fermion number, with its invariant normalized vacuum \(\Omega_F\) and vacuum projection \(\Pi_F^0\). Write \(P_H\) for the normalized total residual projection. Define

\[
\begin{split}
Q_{\beta,0}
&=\operatorname{Tr}_f\!\left[
P_H\left(M_{e^{-\beta N_b^{\rm D}(\cdot)}}\otimes\Pi_F^0\right)\right],\\
Q_{\beta,\theta}
&=\operatorname{Tr}_f\!\left[
P_H M_{e^{-\beta[N_b^{\rm D}(\cdot)+\theta rN_F^0]}}\right],
\qquad 0<\theta<1,\\
0&\le Q_{\beta,0}\le Q_{\beta,\theta},\qquad
Q_{\beta,0}\le(1-e^{-\beta r})^{-32}I_s .
\end{split}
\tag{2}
\]

These are the actual zero-fermion coefficient and full fast weight of the committed projected heat theorem. Their positive partial traces are well-defined by that theorem; no globally trace-class decomposable operator is assumed. The first inequality retains all complete Fock sectors as positive contributions. Selecting the zero sector for a lower bound is not a change of thermal Hilbert space.

Let \(P_j^s\) be the slow spin-\(j\) isotypic projection, including all orbital and fermion multiplicities. For nonnegative numbers \(a_j\), assume

\[
\sum_{j=0}^{\infty}(2j+1)a_j<\infty,\qquad
\mathcal W_a=\sum_{j=0}^{\infty}a_jP_j^s .
\tag{3}
\]

This defines a bounded positive operator. It need not be trace class on the full slow space, whose radial and transverse multiplicities are infinite.

**Theorem.** For every sequence satisfying (3), there is no finite \(C\ge0\) such that

\[
Q_{\beta,0}\le C\mathcal W_a
\quad\hbox{on }\mathscr H_s.
\tag{4}
\]

Consequently the same bound fails for \(Q_{\beta,\theta}\). The scalar \(C\) may depend arbitrarily on all fixed parameters and on the sequence \(a\); only dependence on the unbounded axial background is excluded.

## Uniform capped vector

The capped boson source supplies the following concrete data. In each transverse direction write the physical cross coordinate as a complex doublet \(z_\mu\), with the actual matrix entry \(z_\mu/\sqrt2\). For the positive matrix \(\Omega\), the normalized unrestricted vacuum is

\[
\Phi_B(Y)=
\prod_{\mu=2}^9
\left(\frac{N^2\det_{\mathbb C}\Omega}{\pi^2}\right)^{1/2}
\exp\!\left(-\frac N2z_\mu^*\Omega z_\mu\right).
\tag{5}
\]

Choose a fixed real invariant smooth cutoff \(\chi_\tau\), equal to one for \(|Y|_{\rm HS}\le\tau/4\), vanishing for \(|Y|_{\rm HS}\ge\tau/2\), and satisfying \(|\nabla\chi_\tau|\le C_\chi/\tau\) with \(C_\chi>0\). Define

\[
\begin{split}
v_B&=\frac{\chi_\tau\Phi_B}{\|\chi_\tau\Phi_B\|},\\
\delta&=\Pr\!\left\{\chi_{32}^2\le\frac{3r\tau^2}{8}\right\}>0,\qquad
K=\frac{C_\chi^2}{6\tau^2\delta}>0,\\
\|\chi_\tau\Phi_B\|^2&\ge\delta,\qquad
\langle v_B,N_b^{\rm D}(B_1)v_B\rangle\le K .
\end{split}
\tag{6}
\]

Here \(\chi_{32}^2\) denotes a chi-square variable. The probability follows by coupling all 32 real Gaussian coordinates to variances at most \((2Nr)^{-1}\). The energy follows from the exact oscillator ground-state transformation. The constants are uniform in the upper frequency. The vectors \(v_B\) are real, normalized, and covariant under the full residual group.

For each \(\kappa\ge4\), use an invariant positive-volume axial shell on which the ordered eigenvalues \(\omega_+>\omega_-\) of \(\Omega\) obey \(\omega_-\ge3r/2\) and \(\kappa/2\le\omega_+/\omega_-\le2\kappa\). One may use small spectral neighborhoods of \((2\kappa r,2r)\). If \(P_{\le J}^f\) is the sum of the bosonic spin projections through the integer \(J\), the same source proves uniformly on this shell

\[
\|P_{\le J}^f v_B\|^2
\le \frac{128(J+1)^3}{7\delta\kappa}.
\tag{7}
\]

For completeness, the unrestricted overlap is \([1+a_\rho|g_{12}|^2]^{-8}\), with \(a_\rho=(\rho-1)^2/(4\rho)\ge\kappa/32\). The cutoff bounds the normalized overlap by \(\delta^{-1}\) times that expression. Normalized \(SU(2)\) Haar measure makes \(|g_{12}|^2\) uniform on \([0,1]\), with integral at most \(1/(7a_\rho)\). The character-projector bound contributes \((2j+1)^2\), and summing these bounds gives (7). The source proves every normalization on the actual cap and complete slow base.

## Measurable energy filter

Set \(\Lambda=32K\), and define

\[
E_B=1_{[0,\Lambda]}(N_b^{\rm D}(B_1)),\qquad
\alpha_B=\|E_Bv_B\|^2,\qquad
w_B=\alpha_B^{-1/2}E_Bv_B .
\tag{8}
\]

Markov's spectral estimate and normalization give

\[
\begin{split}
1-\alpha_B&\le K/\Lambda=1/32,\\
\|w_B-v_B\|^2
&=2(1-\sqrt{\alpha_B})\le2K/\Lambda=1/16 .
\end{split}
\tag{9}
\]

In particular the normalization never vanishes. No commutation of \(E_B\) with the independent fast group action is required. From the norm proximity alone,

\[
\begin{split}
\|P_{\le J}^f w_B\|^2
&\le2\|P_{\le J}^f v_B\|^2+2\|w_B-v_B\|^2\\
&\le\frac{256(J+1)^3}{7\delta\kappa}+\frac18 .
\end{split}
\tag{10}
\]

The filtered family is strongly measurable and covariant. Indeed the bounded cap has a fixed Dirichlet kinetic operator, and its oscillator potential and zero-point subtraction are locally continuous in \(B_1\) in multiplication-operator norm. Its operators therefore form a locally norm-resolvent-continuous family. Bounded continuous functional calculus, followed by strong approximation of the interval indicator, gives a strongly Borel family \(E_B\), including at eigenvalue crossings of \(\Lambda\). The same construction preserves covariance. It also preserves real wavefunctions, because each Dirichlet scalar oscillator commutes with complex conjugation. Normalization by (9) preserves these properties.

For a subgroup that stabilizes \(B_1\), the corresponding frozen oscillator and cutoff are invariant. Hence \(w_B\) is fixed by the axial orientation stabilizer and by the central torus. It may fail to be smooth in \(B_1\). No slow Sobolev-domain or physical-core assertion is made for this filtered family; it is used in a bounded operator comparison.

## Heat lower bound

The exact spectral order is

\[
e^{-\beta N_b^{\rm D}(B_1)}
\ge e^{-\beta\Lambda}E_B
\ge e^{-\beta\Lambda}|w_B\rangle\langle w_B| .
\tag{11}
\]

The last rank-one projection need not commute with \(N_b^{\rm D}\); its range inclusion in \(E_B\) is enough. Tensor (11) with the invariant fermion vacuum projection. Let

\[
\mathsf P_w
=M_{|w_B\otimes\Omega_F\rangle\langle w_B\otimes\Omega_F|},
\qquad
Q_w=\operatorname{Tr}_f(P_H\mathsf P_w).
\tag{12}
\]

Covariance makes \(P_H\) commute with both sides of the decomposable comparison. The differences are positive, and the positive partial trace preserves their order. Since each rank-one fiber has trace one,

\[
0\le Q_w\le I_s,\qquad
Q_{\beta,0}\ge e^{-\beta\Lambda}Q_w .
\tag{13}
\]

All fermions are accounted for: the sea contributes one invariant line to this lower bound, every other fixed occupation is still a positive term in the full weight, and the full slow module remains in \(\mathscr H_s\).

## Positive-volume angular compression

Write \(\Omega=\mu I_2-t\,\mathbf n\cdot\boldsymbol\sigma\), with \(t>0\), \(\mathbf n\in S^2\), and \(\omega_\pm=\mu\pm t\). In these coordinates the actual slow Lebesgue measure is

\[
dB_1=d\nu(\mu,t)\,d\sigma(\mathbf n),\qquad
d\nu=c\,t^2\,d\mu\,dt,\qquad c>0,
\tag{14}
\]

where \(d\sigma\) is normalized sphere measure. Choose a real smooth radial function \(a_\kappa\), supported in the shell used in (7), with \(\int|a_\kappa|^2d\nu=1\). Choose a normalized invariant smooth transverse bump \(\chi_\perp(B_\perp)\) supported strictly inside the transverse Gram cap. Let \(\Omega_s\) be any normalized invariant vector in the complete slow Clifford module, including its relative-center factor. Then

\[
(\mathcal J_\kappa f)(B)
=a_\kappa(\mu,t)\chi_\perp(B_\perp)
f(\mathbf n)\Omega_s,\qquad
\mathcal J_\kappa:L^2(S^2,d\sigma)\longrightarrow\mathscr H_s
\tag{15}
\]

is an isometric intertwiner of the full residual action. It has positive-volume slow support. The image of each individual spherical harmonic is a compact smooth slow test vector, because the shell avoids an internal eigenvalue collision. No measure-zero orbit is being used as an operator test.

The range of \(\mathcal J_\kappa\) need not be invariant under \(Q_w\): its angular weights can vary with \((\mu,t)\). Use only the compression

\[
G_\kappa=\mathcal J_\kappa^*Q_w\mathcal J_\kappa.
\tag{16}
\]

At each fixed radial parameter, covariance and normalized Haar averaging give the real Gram kernel
\(\langle w_{\mu,t,\mathbf n},w_{\mu,t,\mathbf n'}\rangle\) on the sphere. The transverse bump and slow invariant vector integrate to one. Consequently \(G_\kappa\) is the radial average of these Gram operators. A direct feature-map proof uses

\[
(\Gamma_\kappa f)(\mu,t)
=\int_{S^2}w_{\mu,t,\mathbf n}f(\mathbf n)\,d\sigma(\mathbf n),
\quad
G_\kappa=\Gamma_\kappa^*\Gamma_\kappa,\quad
\|\Gamma_\kappa\|_{\rm HS}^2
=\int |a_\kappa|^2d\nu\int\|w_{\mu,t,\mathbf n}\|^2d\sigma=1 .
\tag{17}
\]

The target of \(\Gamma_\kappa\) is the fast bosonic Hilbert space integrated against \(|a_\kappa|^2d\nu\). Strong measurability suffices. Thus \(G_\kappa\) is positive and trace class with trace one.

The spin multiplicity is exact. Since \(w_{\mu,t,\mathbf n}\) is stabilizer-invariant, its spin-\(j\) component is generated by a zero-weight vector. Its spherical matrix coefficient is \(P_j(\mathbf n\cdot\mathbf n')\). If \(p_j(\mu,t)=\|P_j^f w_{\mu,t}\|^2\), normalized spherical convolution gives

\[
G_\kappa\big|_{\mathcal H_j(S^2)}
=\frac{\overline p_{j,\kappa}}{2j+1}I,\qquad
\overline p_{j,\kappa}
=\int|a_\kappa|^2p_j(\mu,t)\,d\nu,\qquad
\operatorname{Tr}_{\mathcal H_j}G_\kappa=\overline p_{j,\kappa}.
\tag{18}
\]

There is one factor \(2j+1\), not its square, in the angular trace. All spins are integers and central-neutral. This also follows directly from the Hilbert–Schmidt feature map and the multiplicity-one decomposition of \(L^2(S^2)\).

For every fixed \(J\), choose

\[
\kappa\ge
\max\!\left\{4,\frac{2048(J+1)^3}{7\delta}\right\}.
\tag{19}
\]

Equations (10) and (18) then imply

\[
\operatorname{Tr}\!\left(P_{>J}^{S^2}G_\kappa\right)\ge\frac34 .
\tag{20}
\]

The fixed energy filter has retained a definite escaping angular trace at an energy ceiling independent of \(\kappa\).

## Summable-envelope contradiction

Assume (4) holds for some finite \(C\). Intertwining in (15), order preservation under compression, and (13) imply

\[
e^{-\beta\Lambda}G_\kappa
\le C\,\mathcal J_\kappa^*\mathcal W_a\mathcal J_\kappa
=C\sum_{j\ge0}a_jP_j^{S^2}.
\tag{21}
\]

The operator on the right is trace class on the sphere by (3). To avoid any use of a global slow trace, first test (21) on the finite orthonormal family of spherical harmonics with \(J<j\le M\), then let \(M\) increase. Positivity and (20) give

\[
\frac34e^{-\beta\Lambda}
\le C\sum_{j>J}(2j+1)a_j .
\tag{22}
\]

The constants \(K,\Lambda\) are fixed before \(J\) and \(\kappa\) are chosen. By (3), choose \(J\) so that the right side of (22) is smaller than \(\tfrac12e^{-\beta\Lambda}\), then choose \(\kappa\) by (19). This is a contradiction. It proves the theorem for the zero-fermion coefficient and, by (2), for the complete projected weight.

## Exponential charge and cap consequence

In the physical Hilbert–Schmidt normalization, the slow spin-\(j\) Casimir and the two prior degree labels are

\[
C_s=2j(j+1),\qquad
D_H=2j,\qquad
\varphi_3(C_s)=\frac{\sqrt{1+8C_s}-1}{4}\ge j .
\tag{23}
\]

For either \(\mathcal P=D_H\) or \(\mathcal P=\varphi_3(C_s)\), every \(s>0\) therefore satisfies the tail hypothesis for \(a_j=e^{-sp_j}\). An explicit bound, with \(q=e^{-s}\) for \(\varphi_3\) and \(q=e^{-2s}\) for \(D_H\), is

\[
\sum_{j>J}(2j+1)e^{-sp_j}
\le q^{J+1}
\left(\frac{2J+3}{1-q}+\frac{2q}{(1-q)^2}\right)
\longrightarrow0 .
\tag{24}
\]

Thus no finite \(C\) can satisfy \(Q_{\beta,\theta}\le C e^{-s\mathcal P}\) at any of the fixed positive parameters. In particular one may first fix any \(r,\ell>0\) and set \(\tau=\ell/\sqrt r\). The gap, cap, and inverse temperature remain fixed while the axial ratio grows. This removes the earlier oscillator-width qualification for this uniform operator-envelope question by a different argument. It does not change the earlier large-gap vacuum-persistence statement: the true capped ground defect in that other limit can still grow linearly in \(r\).

The argument requires the summable angular tail in (3). Merely assuming \(a_j\to0\), or merely that a charge label diverges, does not establish that hypothesis and is not covered by this proof.

The slow test shells move to arbitrarily large axial radius. Their complete slow kinetic, quartic, Yukawa, and positive-mass costs have not been removed or bounded uniformly here. The result does not disprove a bound on the actual Gibbs average of \(Q_{\beta,\theta}\), the committed physical heat inequality, a charged-to-singlet statement under other hypotheses, or any prescribed thermal limit. It rules out this background-independent summable representation envelope as an intermediate step.

## Independent check

The [complete independent review](complete-block-fixed-cap-heat-review.md) passes all twenty-four numbered displays and the full prose. The [independent bosonic derivation](../msg/complete-block-fixed-cap-boson-check18.md) also passes the complete assembled proof. The energy filter, covariance, shell compression, complete Fock bookkeeping, and trace-tail argument have no outstanding mathematical correction.
