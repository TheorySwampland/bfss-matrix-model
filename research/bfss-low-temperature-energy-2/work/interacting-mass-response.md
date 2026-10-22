# Interacting mass response

The inverse-gap estimate and the frozen oscillator calculation suggest an integrable scalar-mass response. A direct transfer to the full Gibbs state encounters identifiable terms. A one-matrix weighted dilation fails because its transverse quartic derivative can be arbitrarily negative relative to the original positive potential. A full-inertia dilation repairs that potential problem exactly, but introduces a momentum-weighted Jacobian, a quantum divergence correction, and a Yukawa current. The resolvent trace estimate alone controls none of these three quantities.

This is a focused derivation of the transfer problem, not a counterexample to the thermal proposition. The full-inertia route remains potentially useful if its actual Gibbs expectations can be bounded jointly.

## Input

Keep the [problem's](../input/21-bfss-low-temperature-energy.md) Hamiltonian and write

\[
H_{N,\sqrt s}=T+V+F+sW,\qquad
T=\frac{|P|^2}{2N},\quad
V=\frac N2\sum_{I<J}\|[X_I,X_J]\|_{\mathrm{HS}}^2,\quad
W=\frac N2\sum_I\|X_I\|_{\mathrm{HS}}^2.
\tag{1}
\]

Here \(F\) is the complete, signed Yukawa operator. No part of \(F\) is discarded. The [frozen response](frozen-mass-response.md) proves, for the residual-torus-projected auxiliary trace at a fixed \(X_1\),

\[
\frac{-\partial_s\log Z_{{\rm fast},T}}{N^2}
\le\frac{4(N-1)}{N^2s}
+\frac8{N^2}\sum_{i<j}\frac1{(\lambda_i-\lambda_j)^2+s}
+\frac{\beta^2}{3}(1-N^{-2}).
\tag{2}
\]

The separate [crowding argument](eigenvalue-crowding.md) bounds the inverse-gap and full-inertia resolvent expectations in actual physical states using kinetic energy. The current note asks whether a direct virial identity turns those estimates into a bound on \(N^{-2}\langle W\rangle\). It does not treat (2) as an interacting-state identity.

## Failure of a one-matrix weighted dilation

Freeze a traceless Hermitian matrix \(D=X_1\), put \(B_D=(\operatorname{ad}_D^2+s)^{-1}\), and dilate all transverse matrices infinitesimally by \(\delta Y_I=B_DY_I\). The derivative of their quadratic \(D\)-commutator and mass potential yields their unweighted radius. The remaining quartic derivative has no favorable sign.

An explicit example uses rank four and \(s=1\):

\[
\begin{aligned}
D&=\operatorname{diag}(-1,3,0,1)-\frac34\,1_4,\\
Y&=E_{12}+E_{21}+E_{13}+E_{31},\\
Z_\varepsilon&=E_{24}+E_{42}
+(-1+\varepsilon)(E_{34}+E_{43}).
\end{aligned}
\tag{3}
\]

All matrices are Hermitian and traceless. Their only nonzero commutator entries are \([Y,Z_\varepsilon]_{14}=\varepsilon\) and \([Y,Z_\varepsilon]_{41}=-\varepsilon\), so

\[
\Phi(Y,Z_\varepsilon):=\|[Y,Z_\varepsilon]\|_{\mathrm{HS}}^2
=2\varepsilon^2.
\tag{4}
\]

The two paths \(1\to2\to4\) and \(1\to3\to4\) receive different dilation weights:

\[
b_{12}+b_{24}=\frac1{17}+\frac15=\frac{22}{85},
\qquad
b_{13}+b_{34}=\frac12+\frac12=1.
\tag{5}
\]

Consequently the derivative along \((B_DY,B_DZ_\varepsilon)\) is exactly

\[
D_B\Phi=4\varepsilon\left(\varepsilon-\frac{63}{85}\right).
\tag{6}
\]

For positive small \(\varepsilon\), it is negative and

\[
\frac{D_B\Phi}{\Phi}
=2-\frac{126}{85\varepsilon}\longrightarrow-\infty.
\tag{7}
\]

Thus even at fixed \(D,s\), no finite constant \(C\) gives \(D_B\Phi\ge-C\Phi\) globally. Adding the other original positive potentials does not repair pointwise relative domination. Replace \(Y,Z_\varepsilon\) by \(LY,LZ_{1/L}\). The original transverse quartic potential, the \(D\)-commutator potential, and the scalar potential are all \(O(L^2)\), while (6) becomes

\[
D_B\Phi=4L^2-\frac{252}{85}L^3.
\tag{8}
\]

This rules out closing this weighted dilation with only the already available first moments of the positive bosonic energy. It does not rule out an estimate exploiting actual Gibbs probabilities, a different vector field, or cancellations with other terms.

## Full-inertia force identity

There is a better vector field. On traceless Hermitian colors define

\[
\mathcal I_X=\sum_J\operatorname{ad}_{X_J}^{\,2},
\qquad B_X=(\mathcal I_X+s)^{-1},
\qquad v_I(X)=B_XX_I.
\tag{9}
\]

The inertia is nonnegative and \(s>0\), so \(v\) is smooth and globally has at most linear growth. It is gauge equivariant. Direct differentiation of (1) gives

\[
\nabla_{X_I}(V+sW)=N(\mathcal I_X+s)X_I.
\tag{10}
\]

Because \(B_X\) is self-adjoint and commutes with \(\mathcal I_X+s\),

\[
D_v(V+sW)
=N\sum_I\langle B_XX_I,(\mathcal I_X+s)X_I\rangle
=N\sum_I\|X_I\|^2
=2W.
\tag{11}
\]

This identity includes every quartic interaction and needs no assumption of a commuting background. It is the main positive result of this transfer attempt.

Let \(A=(I,a)\) label all real bosonic coordinates and let

\[
S_v=\frac12(Dv+Dv^{\mathsf T}),
\qquad
G_v=\frac12\sum_A(v_AP_A+P_Av_A).
\tag{12}
\]

The compactly localized version of \(G_v\) preserves singlets. The standard hypervirial computation gives the following form identity on smooth compactly supported vectors:

\[
i[H_{N,\sqrt s},G_v]
=\frac1N\sum_{A,B}P_A(S_v)_{AB}P_B
-\frac1{4N}\Delta\operatorname{div}v
-2W-F(v).
\tag{13}
\]

Here \(F(v)\) means the original Yukawa polynomial with every \(X_I\) replaced by \(v_I(X)\). The fermions and all original coefficients remain unchanged. To state a fully localized identity, let \(\chi\) be any smooth compactly supported gauge-invariant scalar cutoff, replace \(v\) by \(w=\chi v\), and retain all its derivatives. On the compact smooth core,

\[
i[H_{N,\sqrt s},G_w]
=\frac1N P^{\mathsf T}S_wP
-\frac1{4N}\Delta\operatorname{div}w
-2\chi W-\chi F(v).
\tag{14}
\]

In particular, \(S_w=\chi S_v+\frac12[v(\nabla\chi)^{\mathsf T}+(\nabla\chi)v^{\mathsf T}]\); the last part is an actual boundary kinetic term. This note does not remove \(\chi\) in an interacting thermal trace. After justifying Gibbs stationarity for these localized generators and controlling the boundary terms, the desired uncut relation would be \(2\langle W\rangle=N^{-1}\langle P^{\mathsf T}S_vP\rangle-(4N)^{-1}\langle\Delta\operatorname{div}v\rangle-\langle F(v)\rangle\). That relation is a target here, not an asserted uniform Gibbs theorem. The local compact-core identities (13)–(14) are the proved statements.

The exact differential is

\[
(Dv_X[Y])_I
=B_XY_I-B_X(D\mathcal I_X[Y])B_XX_I,
\quad
D\mathcal I_X[Y]
=\sum_J\left(
\operatorname{ad}_{Y_J}\operatorname{ad}_{X_J}
+\operatorname{ad}_{X_J}\operatorname{ad}_{Y_J}
\right).
\tag{15}
\]

The second term is the geometric response of the inertia itself. Replacing \(Dv\) by the first term alone would reproduce a frozen covariance intuition but would omit an actual term of the interacting identity.

## Jacobian obstruction on a physical tangent

A rank-two calculation shows why the unweighted trace of \(B_X\) does not dominate the Jacobian pointwise. Let \(t_i=\sigma_i/\sqrt2\), so \(\operatorname{Tr}(t_it_j)=\delta_{ij}\), and take

\[
X_1=a t_1,\qquad X_2=b t_2,\qquad X_3=\cdots=X_9=0.
\tag{16}
\]

In the \(t_i\) basis,

\[
\mathcal I_X=\operatorname{diag}\bigl(2b^2,2a^2,2(a^2+b^2)\bigr),
\quad
v_1=\frac{a}{2b^2+s}t_1,\quad
v_2=\frac{b}{2a^2+s}t_2.
\tag{17}
\]

On the two-dimensional tangent parametrized by \(a,b\), the symmetric Jacobian has diagonal entries \((2b^2+s)^{-1}\), \((2a^2+s)^{-1}\), and off-diagonal entry

\[
-2ab\left[(2b^2+s)^{-2}+(2a^2+s)^{-2}\right].
\tag{18}
\]

For fixed \(b,s>0\), its largest eigenvalue grows as

\[
\lambda_{\max}\sim\frac{2ab}{(2b^2+s)^2}
\qquad(a\to\infty),
\tag{19}
\]

whereas

\[
\operatorname{Tr}B_X
=\frac1{2b^2+s}+\frac1{2a^2+s}
+\frac1{2(a^2+b^2)+s}
\longrightarrow\frac1{2b^2+s}.
\tag{20}
\]

Thus no finite constant \(C=C(s,b)\) bounds \(S_v\) above by \(C(\operatorname{Tr}B_X)1\) on all configurations. This obstruction is not a gauge-orbit direction: variations \(\delta X_1=\delta a\,t_1\), \(\delta X_2=\delta b\,t_2\) are orthogonal to every infinitesimal simultaneous conjugation. Restricting to physical singlets therefore does not remove the displayed tangent from the principal kinetic symbol.

This example does not show divergence of the target Gibbs expectation. The potential strongly penalizes the configurations used in the example. Its implication is narrower: an actual expectation bound must use that probability or some joint kinetic cancellation; the resolvent trace estimate alone cannot yield a pointwise domination.

## Remaining quantity

The promising target is the complete virial combination that would determine \(2\langle W\rangle\) after a justified use of (14), divided by \(N^2\), with a mass-integrable upper bound and an allowed \(o_N(1)/s\) remainder. Cutoff removal must be included in that argument. Three structures must be retained:

* The momentum-weighted matrix \(\langle P^{\mathsf T}S_vP\rangle\), including the derivative of the inertia in (15).
* The quantum correction \(\langle\Delta\operatorname{div}v\rangle\), which is absent in a classical equipartition argument.
* The signed current \(\langle F(v)\rangle\), whose replacement by an operator norm can discard the boson–fermion cancellations responsible for flat-direction thermodynamics.

Even a hypothetical pointwise estimate on \(S_v\) in terms of \(B_X\) would still leave a momentum-position correlation, rather than the already controlled expectation of \(\operatorname{Tr}B_X\). Conditional oscillator equipartition is not a property of an arbitrary interacting Gibbs conditional density, and the transverse quartic and Yukawa interactions prevent identifying that density with the frozen model.

The full-inertia identity (11) therefore advances the formulation of the required transfer: the potential is handled exactly, and the missing thermal estimate is concentrated in a specific virial combination. No bound for that combination, nor for the signed temperature difference of the mass response, is proved here.
