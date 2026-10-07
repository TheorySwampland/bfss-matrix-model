# Gaussian word-frame obstruction

The existing unitary-word frame, applied to the external carrier and by bosonic second quantization to a Gaussian displacement label, does not give a uniformly cheap physicalization on the class of charged states with bounded original energy density. There are actual physical input density matrices with \(T+V+M+|F|=O_m(N^2)\) for which this particular isometry has target kinetic mean at least \(cN^2\log(100N)\). The target may instead have infinite kinetic form, which also fails the comparison.

The new point is a lower bound for the trace of the frame's actual orthogonal normal derivative, including its finite sampled realization. It is obtained before replacing the inertia by its smallest eigenvalue in an upper bound. A conditional Gaussian calculation then pairs that trace with an isotropic part of the exact noise one-body density. Thus retaining the full color matrix does not repair this specific realization uniformly over the stated moment class.

This is not an obstruction to other frames, other Gaussian recovery channels, or a comparison using the actual Gibbs weights. The two-component input below is not asserted to be a Gibbs state or an actual conditional corner state. No conditional Gaussian inertia-gap estimate is assumed.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), [physical carrier obstruction](charged-inertia-form28.md), [gap-independent word frame](gap-independent-word-frame27.md), [full-carrier word construction](radial-charge-transfer29.md), and [growing-charge Gibbs result](growing-charge-gibbs-energy30.md) were read. Lacia derived the normal-trace and Gaussian-mixture mechanism; root independently checked the mixture scaling and conditional Gaussian constants, then read the complete source. The same existing collaborator checked the finite-sample lower trace and Gaussian contraction during development and subsequently accepted every display and the full proof in the [sole complete source review](gaussian-word-frame-obstruction-review32.md). These are shared development checks followed by complete verification, not independent rediscovery of the word construction.

## Physical input and displacement

Write \(d=N^2-1\), \(M=9d\), \(r_X^2=\sum_I\operatorname{Tr}X_I^2\), and use the original operators

\[
T=-\frac{\Delta_X}{2N},\qquad
V=-\frac N4\sum_{I,J}\operatorname{Tr}[X_I,X_J]^2,\qquad
M_m=\frac{Nm^2}{2}r_X^2,\qquad H=T+V+F+M_m.
\tag{1}
\]

Let \(E\subset\mathrm{ad}^{\otimes q}\) be irreducible, with a fixed isometric intertwiner, and suppose \(E^*\) occurs in the original full fermion space \(\mathcal F_N\). Fix a normalized invariant vector \(\zeta_E\in\mathcal F_N\otimes E\). This hypothesis already holds for \(E=\mathrm{ad}\). It also holds for every occurrence degree \(q\le8(N-1)\) by [growing-charge Gibbs energy, (17)](growing-charge-gibbs-energy30.md), and in particular for the degree-\(N-1\) carrier \(\operatorname{Sym}^N\mathbb C^N\) used in the physical obstruction.

For \(a>0\), define the normalized scalar Gaussian and physical section

\[
\phi_a(X)=\left(\frac{N}{2\pi a}\right)^{M/4}
\exp\!\left(-\frac{N r_X^2}{4a}\right),\qquad
\psi_a(X)=\phi_a(X)\zeta_E.
\tag{2}
\]

The squared density has variance \(a/N\) in each original traceless coordinate. All original bosons and fermions remain in the Hilbert space. Choosing a particular invariant fermion–carrier vector does not truncate the target Hamiltonian or its fermion fiber. Direct Gaussian contraction and the established full-Fock bound give

\[
\begin{gathered}
T[\psi_a]=\frac{9d}{8a},\qquad
\langle r_X^2\rangle_{\psi_a}=\frac{9da}{N},\qquad
\langle V\rangle_{\psi_a}=36da^2,\qquad
\langle M_m\rangle_{\psi_a}=\frac92dm^2a,\\
\langle F\rangle_{\psi_a}=0,\qquad
\langle |F|\rangle_{\psi_a}
\le\sqrt{32Nd}\,\langle r_X^2\rangle_{\psi_a}^{1/2}
=12\sqrt2\,d\sqrt a .
\end{gathered}
\tag{3}
\]

The signed Yukawa mean vanishes by parity. These Schwartz sections lie in the original physical form domain.

Fix a displacement variance \(\sigma^2=\gamma/N\). Let \(Y\) consist of nine independent centered traceless Gaussian matrices with density \(p_\gamma(Y)=|\phi_\gamma(Y)|^2\). Before making its label gauge trivial, the displacement isometry is

\[
(\mathsf C_\gamma\psi)(Z,Y)=
\phi_\gamma(Y)\psi(Z-Y),\qquad
\|\mathsf C_\gamma\psi\|=\|\psi\|,\qquad
T_Z[\mathsf C_\gamma\psi]=T_X[\psi].
\tag{4}
\]

The Hilbert space on the right includes \(E\) and \(L^2(Y)\). Gauge transformations act simultaneously on \(Z,Y,\mathcal F_N,E\); (4) alone does not give original singlet support for each fixed label.

The exact original multiplication identities are

\[
\begin{aligned}
\mathbb E_Y V(X+Y)&=V(X)+8N\gamma r_X^2+36d\gamma^2,\\
\mathbb E_Y M_m(X+Y)&=M_m(X)+\frac92dm^2\gamma,\\
\mathbb E_Y F(X+Y)&=F(X).
\end{aligned}
\tag{5}
\]

For example, \(\mathbb E\,\mathrm{ad}_{Y_I}^2=2\gamma I\) on the traceless color space. The two mixed brackets in each ordered spatial pair give \(8N\gamma r_X^2\) after summing; the 72 pure-noise ordered pairs give \(36d\gamma^2\). The last line retains the complete signed Yukawa multiplier.

Realize the noise label in its Gaussian oscillator Fock space, with annihilators and number operator

\[
b_{Ia}=\frac{Y_I^a}{2\sigma}+\sigma\partial_{Y_I^a},
\qquad Q_Y=\sum_{I,a}b_{Ia}^\dagger b_{Ia}.
\]
\[
b_{Ia}\mathsf C_\gamma\psi
=-\sigma\phi_\gamma(Y)(\partial_{X_I^a}\psi)(Z-Y),
\qquad
\langle Q_Y\rangle_{\mathsf C_\gamma\psi}
=2\gamma T[\psi].
\tag{6}
\]

Thus the label-number mean can be small on a bounded-energy input even though its gauge representation is not trivial.

## Finite word frame

We retain the exact parameters and finite sampling estimates of [gap-independent word frame](gap-independent-word-frame27.md). On

\[
\Omega_{R,g}=
\{Z:\max_I\|Z_I\|_{\rm op}<R,\ \mathcal I_Z>gI
\text{ on }\mathcal M_N^0\},
\qquad \mathcal I_Z=\sum_I\mathrm{ad}_{Z_I}^2,
\tag{7}
\]

use the nineteen letters \(I_N,e^{\pm iZ_I/R}\), with probabilities \(1/2,1/36,1/36\). Put \(s=\sin1\) and

\[
\begin{gathered}
\delta=\frac{s^2g}{36R^2},\qquad
\ell=\left\lceil8\delta^{-1}\log(100N)\right\rceil,\qquad
L=2\ell,\qquad \tau=(1-\delta)^\ell\le(100N)^{-8},\\
P=100(3+N+R+R^{-1}+g+g^{-1}).
\end{gathered}
\tag{8}
\]

Nonempty caps have \(0<\delta<1\). The parameters and sampled word list are fixed on the entire cap before taking physical derivatives.

Let \(\mathsf A\) be the raw letter tangent map from the real \(9d\)-dimensional physical tangent space into the weighted real Hilbert space of letter derivatives, with the real Hilbert–Schmidt inner product. The divided difference of the exponential has modulus at least \(s/R\) when the two eigenvalues of \(Z_I\) lie in \((-R,R)\). The two letters for each direction therefore give

\[
\mathsf A^*\mathsf A\ge\frac{s^2}{18R^2}I_{9d}.
\tag{9}
\]

For clarity, the relevant factor is
\(\left|\sin((\lambda_i-\lambda_j)/(2R))/((\lambda_i-\lambda_j)/(2R))\right|\ge\sin1\), including its continuous diagonal value.

Write \(k_{u,\alpha}=(\partial_\alpha u)u^*\), \(\mu_\alpha=\mathbb E_u k_{u,\alpha}\), and let \(\Phi\) be the lazy conjugation channel of the letters. The exact centered derivative is

\[
C_\alpha=(I-\Phi)^{-1}\mu_\alpha,\qquad
D_{u,\alpha}=\partial_\alpha u-[C_\alpha,u].
\tag{10}
\]

This centering is the orthogonal projection off the vertical letter image. Indeed, for \(\mathsf V(C)_u=[C,u]\), inverse pairing gives
\(\mathsf V^*\mathsf V=2(I-\Phi)\) and \(\mathsf V^*\mathsf A_\alpha=2\mu_\alpha\). Its image has real dimension at most \(d\). Removing a rank-\(d\) projection from the map in (9) leaves

\[
\sum_\alpha\mathbb E_u\|D_{u,\alpha}\|_{\rm HS}^2
\ge \frac{8ds^2}{18R^2}
=\frac{4s^2d}{9R^2}.
\tag{11}
\]

No smallest-inertia substitution is used in (9)–(11).

For a length-\(L\) word \(U_w\), write
\(F_{w,\alpha}=\partial_\alpha U_w-[C_\alpha,U_w]\).
The centered identities \(\mathbb E D_{u,\alpha}u^*=\mathbb E u^*D_{u,\alpha}=0\) make the Hilbert–Schmidt cross terms at different insertion positions vanish exactly. Define the population synthesis \(Be_w=\sqrt{p_w}U_w\), Gram \(S=BB^*\), and

\[
\begin{gathered}
\mathcal G=\sum_\alpha\mathbb E_w
|F_{w,\alpha}\rangle\!\rangle\langle\!\langle F_{w,\alpha}|,\qquad
T_\alpha=\mathbb E_w
|F_{w,\alpha}\rangle\!\rangle\langle\!\langle U_w|,\\
\operatorname{Tr}_{\mathcal M_N}\mathcal G
=L\sum_\alpha\mathbb E_u\|D_{u,\alpha}\|_{\rm HS}^2
\ge c_0\frac{dL}{R^2},\qquad c_0=\frac{4s^2}{9},\\
\mathcal G\le g_F I,\qquad
g_F=\frac{19L}{9R^2}(1+N^2\tau),\qquad
\left(\sum_\alpha\|T_\alpha\|_{\rm op}^2\right)^{1/2}
\le b_F,\qquad b_F=\frac{N\tau\sqrt{dL}}R.
\end{gathered}
\tag{12}
\]

The last line is precisely the population covariance and mixed-Gram estimate in the cited source. The trace lower bound is the additional observation here.

Choose its deterministic sampled list, of size \(K=\lceil P^{270}\rceil\). Use hats for its synthesis, Gram, innovation covariance, and mixed Gram. The proved uniform estimates are

\[
\begin{gathered}
\frac{I}{3N}\le\widehat S\le\frac{2I}{N},\qquad
\|\widehat{\mathcal G}-\mathcal G\|\le P^{-98},\\
\left(\sum_\alpha
\|\widehat T_\alpha-T_\alpha\|_{\rm op}^2\right)^{1/2}
\le P^{-96},\qquad
\widehat W=\widehat B^*\widehat S^{-1/2},\qquad
\widehat W^*\widehat W=I_{\mathcal M_N}.
\end{gathered}
\tag{13}
\]

The frame is smooth on the cap and gauge covariant. Its exact orthogonal normal derivative and its positive row are

\[
\begin{gathered}
\widehat D_\alpha=(I-\widehat W\widehat W^*)
\partial_\alpha\widehat W
=(I-\widehat W\widehat W^*)
\widehat B_{F,\alpha}^*\widehat S^{-1/2},\\
\widehat A_{\rm nor}:=\sum_\alpha\widehat D_\alpha^*
\widehat D_\alpha
=\widehat S^{-1/2}
\left[\widehat{\mathcal G}
-\sum_\alpha\widehat T_\alpha\widehat S^{-1}
\widehat T_\alpha^*\right]\widehat S^{-1/2}.
\end{gathered}
\tag{14}
\]

Both the Lie-rotation part and the derivative of the inverse Gram lie in the frame range, so they disappear under this normal projection. The square bracket in (14) is positive.

Using \(\dim_{\mathbb C}\mathcal M_N=N^2\), (12)–(14) give the explicit sampled lower bound

\[
\operatorname{Tr}_{\mathcal M_N}\widehat A_{\rm nor}
\ge\frac N2\left[
c_0\frac{dL}{R^2}
-N^2P^{-98}
-3N^3(b_F+P^{-96})^2
\right].
\tag{15}
\]

All errors are uniformly negligible relative to \(dL/R^2\) as \(N\) grows. In detail, \(b_F^2=N^2\tau^2dL/R^2\), so the relative mixed-Gram error is at most \(6N^5\tau^2+6N^3R^2P^{-192}/(dL)\). The covariance error has relative size \(N^2R^2P^{-98}/(dL)\). The bounds \(R,R^{-1},N\le P/100\), \(L\ge2\), and \(\tau\le(100N)^{-8}\) control these uniformly over every nonempty cap.

We need the traceless input, not the scalar matrix column. From (14),
\(\|\widehat A_{\rm nor}\|\le3N(g_F+P^{-98})\le8NL/R^2\) for sufficiently large \(N\). Removing the single normalized scalar column therefore costs at most this amount. Consequently there are absolute \(c>0,N_0\) such that, for every nonempty cap and \(N\ge N_0\),

\[
\boxed{\displaystyle
\operatorname{Tr}_{\mathcal M_N^0}
\left(\widehat A_{\rm nor}|_{\mathcal M_N^0}\right)
\ge c\,\frac{N^3L}{R^2}.}
\tag{16}
\]

This is the actual normal row of the finite sampled frame. It is not inferred from the scalar upper bound for the full derivative.

## Global cap assembly

Let \(\mathcal U=\{Z:\mathcal I_Z>0\}\). Its complement is a null algebraic set: the determinant is a polynomial not identically zero, as a diagonal matrix with distinct eigenvalues and a second Hermitian matrix connecting every pair have only scalar common commutants. Put \(\lambda(Z)=\lambda_1(\mathcal I_Z)\).

Choose nonnegative locally Lipschitz dyadic functions \(\theta_j(t)\), \(j\in\mathbb Z\), with
\(\sum_j\theta_j(t)^2=1\) on \(t>0\), supported where \(2^{j-1}<t<2^{j+1}\). Such functions are obtained by normalizing translates of one smooth bump in \(\log_2t\). Define

\[
\chi_{jk}(Z)=\theta_j(r_Z)\theta_k(\lambda(Z)),\qquad
R_j=2^{j+2},\qquad g_k=2^{k-2},\qquad
W(Z)=\bigoplus_{j,k}\chi_{jk}(Z)
\widehat W_{R_j,g_k}(Z)|_{\mathcal M_N^0}.
\tag{17}
\]

Only finitely many summands occur near any point of \(\mathcal U\). The nonzero support of each cutoff lies strictly in its cap: \(r_Z<R_j/2\) and \(\lambda(Z)>2g_k\). Empty caps are discarded. Every sampled list is fixed on its cap. Thus (17) is a locally Lipschitz gauge-covariant isometry from \(\mathcal M_N^0\) into a fixed countable Hilbert space \(\mathcal K\) of trivial labels. Spectral crossings cause no problem for weak derivatives of the Lipschitz scalar cutoffs.

Let \(D_\alpha=(I-WW^*)\partial_\alpha W\) and \(A(Z)=\sum_\alpha D_\alpha^*D_\alpha\) on the adjoint input. In each direct-sum component, projection onto the orthogonal complement of the entire local \(\widehat W_{R_j,g_k}(\mathcal M_N)\) kills the cutoff derivative and leaves \(\chi_{jk}\widehat D_{jk,\alpha}|_{\mathcal M_N^0}\). These component normal spaces are mutually orthogonal and orthogonal to the global range. Hence

\[
\begin{aligned}
\operatorname{Tr}_{\rm ad}A(Z)
&\ge\sum_{j,k}\chi_{jk}(Z)^2
\operatorname{Tr}_{\mathcal M_N^0}
\left(\widehat A_{jk,{\rm nor}}|_{\mathcal M_N^0}\right)\\
&\ge cN^3\log(100N)\,\lambda(Z)^{-1}\\
&\ge c\,\frac{N^4\log(100N)}{r_Z^2},
\qquad Z\in\mathcal U,\quad N\ge N_0.
\end{aligned}
\tag{18}
\]

Indeed, (8) implies \(L/R^2\ge576\log(100N)/(s^2g)\), and every active cap has \(g<\lambda(Z)\). For the final line use
\(\operatorname{Tr}_{\rm ad}\mathcal I_Z=2Nr_Z^2\), hence \(\lambda(Z)\le2Nr_Z^2/d\). Constants have been reduced to absorb \(d/N^2\).

The countable assembly adds derivative terms, but cannot cancel the normal components used in (18). No matrix-norm cap or inertia lower boundary remains in this lower bound.

## Physical second quantization

Identify \(L^2(Y)\) with the bosonic Fock space over \(\mathbb C^9\otimes\mathcal M_N^0\), using the annihilators in (6). Define

\[
W_E(Z)=W(Z)^{\otimes q}\iota_E,\qquad
\mathsf U_{\gamma,E}\psi(Z)
=\left[I_{\mathcal F_N}\otimes W_E(Z)
\otimes\Gamma(1_9\otimes W(Z))\right]
(\mathsf C_\gamma\psi)(Z).
\tag{19}
\]

Here \(\iota_E:E\hookrightarrow(\mathcal M_N^0)^{\otimes q}\) is the fixed isometric intertwiner, and \(\Gamma\) denotes bosonic second quantization. The two output label factors, \(\mathcal K^{\otimes q}\) and the Fock space over \(\mathbb C^9\otimes\mathcal K\), have trivial gauge action.

The covariance \(W(gZg^*)\operatorname{Ad}_g=W(Z)\), together with source covariance, proves that every output coefficient has exactly the original fermion-valued singlet equivariance. Thus (19) is a Hilbert-space isometry into the original same-rank singlet space with scalar labels. It is defined almost everywhere; arbitrary definitions on the null complement of \(\mathcal U\) do not change the map. Both pointwise frame factors commute with every original multiplication operator, so (5) remains exact after physicalization. Second quantization also preserves the label number and hence (6).

The orthogonal normal derivative of \(\Gamma(1_9\otimes W)\) creates exactly one particle outside the one-particle range of \(W\). It is orthogonal to the original Fock range, to derivatives of the input, to derivatives of \(W_E\), and to the number-preserving connection part of the noise derivative. Its exact squared norm is the second-quantized positive row. Consequently

\[
\begin{aligned}
T[\mathsf U_{\gamma,E}\psi]
&\ge \mathcal K_{\rm nor}[\psi]\\
&:=\frac1{2N}\int dZ\,
\left\langle(\mathsf C_\gamma\psi)(Z),
d\Gamma(1_9\otimes A(Z))
(\mathsf C_\gamma\psi)(Z)\right\rangle\\
&=\frac{\gamma}{2N^2}
\int dX\,dY\,p_\gamma(Y)
\sum_{I,a,b}
\left\langle\partial_{X_I^a}\psi(X),
A(X+Y)_{ab}\partial_{X_I^b}\psi(X)\right\rangle .
\end{aligned}
\tag{20}
\]

The last line retains the full color matrix and all original fermion and external correlations. It follows directly from (6), not from conditional color isotropy. The identity for the normal component first holds on a finite noise-particle core over a compact subset of \(\mathcal U\). No cancellation in the signed range or connection terms can remove this orthogonal component.

For the Gaussian sections used below, the noise coefficient at fixed \(Z\) is a squeezed coherent Gaussian and has all number moments locally uniformly in \(Z\). Finite number truncation therefore proves (20) on compact subsets of \(\mathcal U\). Exhaustion by such subsets and positivity give the displayed extended-form lower bound. If the full output has no finite kinetic form, its kinetic value is \(+\infty\); no assertion of finite output energy is required. This also handles possible additional singular behavior across the null nonregular set.

## Exact Gaussian contraction

Take the compressed physical source \(\psi_\gamma\) from (2), with the same variance as the noise. Then \(X,Y\) are independent coordinate Gaussians of variance \(\sigma^2=\gamma/N\) under the squared joint density. Conditional on \(Z=X+Y\),

\[
\mathbb E[X_I^a\mid Z]=\frac12Z_I^a,\qquad
\mathbb E[X_I^aX_I^b\mid Z]
=\frac{\sigma^2}{2}\delta_{ab}
+\frac14Z_I^aZ_I^b,\qquad
b_{Ia}\mathsf C_\gamma\psi_\gamma
=\frac{X_I^a}{2\sigma}\mathsf C_\gamma\psi_\gamma .
\tag{21}
\]

Because the external and fermion vector has norm one, its entanglement does not alter this one-body density. Substitution in (20) gives the exact normal contribution

\[
\begin{aligned}
\mathcal K_{\rm nor}[\psi_\gamma]
&=\frac9{16N}\,
\mathbb E_Z\operatorname{Tr}_{\rm ad}A(Z)
+\frac1{32N\sigma^2}
\mathbb E_Z\sum_I
\langle Z_I,A(Z)Z_I\rangle\\
&\ge\frac9{16N}\,
\mathbb E_Z\operatorname{Tr}_{\rm ad}A(Z).
\end{aligned}
\tag{22}
\]

The expectations are extended nonnegative integrals. The global frame (17), not a frame on an unrecorded fixed cap, is used here. There is no assumed Gaussian lower-gap event.

The vector \(Z\) has \(9d\) real coordinates of variance \(2\gamma/N\). Therefore

\[
\mathbb E_Z\,r_Z^{-2}
=\frac{N}{2\gamma(9d-2)},\qquad
T[\mathsf U_{\gamma,E}\psi_\gamma]
\ge c\,\frac{N^2\log(100N)}{\gamma}.
\tag{23}
\]

The second assertion follows from (18), (20), and (22), with an absolute positive constant for sufficiently large \(N\). The input of this line has \(T[\psi_\gamma]=9d/(8\gamma)\); it does not by itself have bounded energy density when \(\gamma\downarrow0\).

## Bounded-energy mixture

Use the same linear map \(\mathsf U_{\gamma,E}\) on the two physical states in

\[
\rho_\gamma=(1-\gamma)|\psi_1\rangle\langle\psi_1|
+\gamma|\psi_\gamma\rangle\langle\psi_\gamma|,
\qquad 0<\gamma\le\frac12.
\tag{24}
\]

Orthogonality of these vectors is not needed for this density matrix or for linearity of its energy means. Equation (3) proves

\[
\begin{gathered}
\operatorname{Tr}\rho_\gamma T
=\frac{9d}{8}(2-\gamma)\le\frac94d,\qquad
\operatorname{Tr}\rho_\gamma V
=36d(1-\gamma+\gamma^3)\le36d,\\
\operatorname{Tr}\rho_\gamma M_m
=\frac92dm^2(1-\gamma+\gamma^2)\le\frac92dm^2,\qquad
\operatorname{Tr}\rho_\gamma |F|
\le12\sqrt2\,d(1-\gamma+\gamma^{3/2})\le12\sqrt2\,d,\\
\boxed{\displaystyle
\operatorname{Tr}\rho_\gamma(T+V+M_m+|F|)
\le C_mN^2,\qquad
\operatorname{Tr}(\mathsf U_{\gamma,E}\rho_\gamma
\mathsf U_{\gamma,E}^*)T
\ge cN^2\log(100N).}
\end{gathered}
\tag{25}
\]

The target lower bound keeps only the compressed component, whose weight \(\gamma\) cancels the factor \(\gamma^{-1}\) in (23). This is why the conclusion concerns a genuine bounded-energy input class rather than only a high-energy vector.

One may take \(\gamma=\gamma_N=N^{-1/2}\). The unphysical displacement's original multiplication increases then satisfy \(O_m(\gamma N^2+\gamma^2N^2)=o(N^2)\), and its label-number mean is \(O(\gamma N^2)\), by (5)–(6) and (25). The obstruction arises after the specified word-frame physicalization.

The complete signed Hamiltonian cannot cancel this kinetic growth: the original all-fermion coercivity bound, valid with scalar output labels, is

\[
H+\frac{32d}{m^2}\ge T+V+\frac12M_m\ge T.
\]
\[
\operatorname{Tr}(\mathsf U_{\gamma,E}\rho_\gamma
\mathsf U_{\gamma,E}^*)H
-\operatorname{Tr}\rho_\gamma H
\ge cN^2\log(100N)-C_mN^2.
\tag{26}
\]

The target multiplication forms are finite and \(O_m(N^2)\) for this family by (5) and the full-Fock norm estimate; if the target kinetic form is infinite, (26) is interpreted through the positive shifted Hamiltonian form. Neither an auxiliary label Hamiltonian nor a label heat-trace estimate is needed for this lower bound.

The conclusion is confined to the displacement (4), the globally assembled finite word frames (17), and their physical second quantization (19). It shows that first original energy moments and a small mean noise occupation cannot justify a uniformly small anisotropic normal-row cost for this realization. The actual Gibbs weight of the compressed component is not estimated. A different frame, a conditional recovery channel with its own exact normalization, or a proof exploiting stronger actual Gibbs correlations remains open. No unrestricted charged heat comparison, complete rank-defect estimate, prescribed limit, or low-temperature coefficient is asserted.
