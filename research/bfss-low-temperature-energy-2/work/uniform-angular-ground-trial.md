# Uniform angular ground trial

The exact physical angular BFSS operator has a trial state of energy at most \(CN^2\), uniformly in the normalized radius \(y\ge1\). The state has one separated color and a Gaussian \(SU(N-1)\) block. Its transverse bosonic zero-point energy is canceled by an actual fast fermion vector. The construction retains the gauge derivative, the exact sphere measure, every bosonic commutator, and the full Yukawa interaction.

Combining this trial with an elementary positive-square counting estimate gives the unconditional bounds

\[
\boxed{
\inf\sigma B_N(y)\le CN^2,
\qquad
\inf\sigma M_N(y)\le CN^2,
\qquad y\ge1,
}
\tag{1}
\]

and, on each compact positive inverse-temperature interval \(I\),

\[
\boxed{
\frac{\langle B_N(y)\rangle_{\beta,B}}{N^2}
\le C_I\log(e+y),
\qquad
0\le\frac{\langle M_N(y)\rangle_{\beta,M}}{N^2}
\le C_I\log(e+y).
}
\tag{2}
\]

Here \(M_N=16^{-1}\sum_\alpha A_\alpha^2\) is the positive angular square, and the two expectations use their respective actual angular Gibbs states. These statements do not give a Cartan-sized exponent for the angular heat trace.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The exact spectral slice is the one in the accepted [threshold manuscript, Section 4](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). The physical normalization is [unchanged](normalization.md). The algebraic trace transfer is [angular square counting transfer](angular-square-counting-transfer.md). The deduction below has not undergone independent review.

## Exact one-color slice

Put

\[
k=N-1,\qquad d=N^2-1,\qquad D=9d,
\qquad R=\sqrt{2N}\,y,
\qquad
H_*=
\frac{\operatorname{diag}(1,\ldots,1,-k)}{\sqrt{kN}},
\qquad c_N=\sqrt{N/k}.
\tag{3}
\]

The norm of \(H_*\) is one. On the slice where the isolated lowest eigenvalue of \(X_9\) occupies the last color, write

\[
X_9=aH_*+B_9,
\qquad
X_r=\xi_rH_*+B_r+Z_r,
\qquad 1\le r\le8.
\tag{4}
\]

Each \(B_i\) is an upper-left traceless Hermitian \(k\times k\) matrix. Each \(Z_r\) is an off-block Hermitian matrix. The eight \(Z_r\)'s have \(D_f=16k\) real orthonormal coordinates, denoted jointly by \(z\). The vector \(\xi\) has eight real coordinates. For \(k=1\), the \(B\)-space is absent. Orthogonality gives

\[
|X|^2=a^2+|B|^2+|\xi|^2+|z|^2.
\tag{5}
\]

Let

\[
\mathsf G=c_Na I_k+B_9,
\qquad
j(a,B_9)=(\det_{\mathbb C}\mathsf G)^2.
\tag{6}
\]

On the support used below, \(\mathsf G\) is positive and its smallest eigenvalue \(g\) is bounded below by a fixed positive multiple of \(R\). The accepted exact slice formula gives Cartesian measure, up to a fixed orbit-volume constant, as

\[
j(a,B_9)\,da\,dB\,d\xi\,dz.
\]

The gauge orbit is \(SU(N)/S(U(k)\times U(1))\). Restricting to the sphere of radius \(R\), and solving for its positive \(a\)-coordinate, gives exactly

\[
a=a(B,\xi,z)
=\sqrt{R^2-|B|^2-|\xi|^2-|z|^2},
\qquad
d\sigma_R=C_{N,R}\,j(a,B_9)\frac R a\,dB\,d\xi\,dz.
\tag{7}
\]

The constant \(C_{N,R}>0\) includes only the orbit normalization. Its value will cancel in the normalized trial. Thus the factor \(\sqrt{a/j}\) converts the angular norm into the ordinary flat norm of the slice variables. There is no approximation to the Jacobian in (7).

## Normalized trial

Choose once and for all a sufficiently large constant \(\nu\). Let \(\phi_N(B)\) be the normalized Gaussian \(e^{-\nu N|B|^2/2}\), multiplied by a smooth radial cutoff equal to one on \( |B|\le\sqrt N/20\) and zero on \( |B|\ge\sqrt N/10\). Let \(\eta_N(\xi)\) be the analogous eight-dimensional function. The constants in the following moment estimates are independent of \(N\):

\[
\begin{aligned}
&|B|^2+|\xi|^2\le CN,
\qquad
\|\nabla_B\phi_N\|_2^2+\|\nabla_\xi\eta_N\|_2^2
\le CN^3,\\
&\frac N2\sum_{i<j}
\int\|[B_i,B_j]\|_{\rm HS}^2|\phi_N(B)|^2\,dB
\le CN^2.
\end{aligned}
\tag{8}
\]

For the first line, the uncut Gaussian has coordinate variance \(1/(2\nu N)\), while cutoff differentiation costs \(C/\sqrt N\). A sufficiently large fixed \(\nu\) makes both cutoff normalization constants bounded below uniformly. For the second line, the uncut independent matrix Gaussian has summed commutator second moment \(O(k^3/N^2)\). Multiplication by \(N\), followed by the same lower bound on the cutoff normalization, proves the displayed estimate. No Hilbert--Schmidt fourth-power bound of size \(N^3\) is substituted for this commutator moment.

Set

\[
a_0(B,\xi)=\sqrt{R^2-|B|^2-|\xi|^2},
\qquad
\Delta_0=c_Na_0.
\tag{9}
\]

For \(y\ge Y_0\), where \(Y_0\) is a fixed sufficiently large constant, \(a_0\asymp R\). Start with the normalized \(D_f\)-dimensional Gaussian

\[
g_{\Delta_0}(z)
=\left(\frac{N\Delta_0}{\pi}\right)^{D_f/4}
e^{-N\Delta_0|z|^2/2}.
\]

Multiply it by a smooth radial cutoff equal to one for \( |z|\le a_0/4\) and zero for \( |z|\ge a_0/2\), and normalize in \(z\) at each \((B,\xi)\). Denote the result by \(u_{B,\xi}(z)\). Its normalization is uniformly bounded below: the uncut expectation satisfies

\[
\mathbb E|z|^2=\frac{8k}{N\Delta_0},
\]

and \(N\Delta_0a_0^2\asymp N^{5/2}y^3\). Gaussian tails, or a fixed large-\(Y_0\) moment bound, therefore suffice. On its support,

\[
a\ge\frac{\sqrt3}{2}a_0,
\qquad
g\ge cR,
\qquad
\Delta_0\asymp\sqrt N\,y.
\tag{10}
\]

The normalized fast vector \(\Omega\) is the ground vector of the fermionic operator \(F(aH_*e_9)\). It is independent of \(a>0\), is even in the fast fermions, and is invariant under the residual \(S(U(k)\times U(1))\). In the sixteen complex fast modes for each color pair, it fills the eight negative \(\Gamma^9\) modes. The determinant character from these eight filled modes cancels the spin-module vacuum character, giving residual neutrality. Tensor \(\Omega\) with a normalized internal singlet fermion vacuum and any normalized relative Cartan fermion vector; write the product as \(\Omega\otimes\chi\). The exact energy is

\[
F(aH_*e_9)(\Omega\otimes\chi)
=-8k c_Na\,(\Omega\otimes\chi).
\tag{11}
\]

Define the angular trial on the slice by

\[
\Psi_R
=C_{N,R}'\sqrt{\frac a{j(a,B_9)}}
\phi_N(B)\eta_N(\xi)u_{B,\xi}(z)
(\Omega\otimes\chi),
\tag{12}
\]

where juxtaposition with the final fermion factor is understood, and \(C_{N,R}'\) normalizes the constant in (7). Extend it by gauge equivariance. Every scalar factor is residual invariant, and so is the fermion vector; hence this is a well-defined physical singlet. The isolated-eigenvalue chart and all denominators stay regular on its compact support. Smooth cutoffs give a physical angular form-domain vector.

Equation (7) shows that its probability measure in the slice is exactly

\[
|\phi_N(B)|^2|\eta_N(\xi)|^2|u_{B,\xi}(z)|^2\,dB\,d\xi\,dz.
\tag{13}
\]

In particular, the marginal in \(B,\xi\) is unchanged by the fast state and the orbit density.

## Gaussian estimate

The only cancellation that needs its exact coefficient is the normal oscillator identity. Conditional on \(B,\xi\), integration by parts against the uncut ground Gaussian gives

\[
\begin{aligned}
&\int\left[
\frac{|\nabla_z u|^2}{2N}
+\frac N2\Delta_0^2|z|^2|u|^2
-8k\Delta_0|u|^2
\right]dz\\
&\hspace{25mm}
=\frac1{2N}\,
\frac{\int|\nabla_z\vartheta(z/a_0)|^2
|g_{\Delta_0}(z)|^2dz}
{\int\vartheta(z/a_0)^2|g_{\Delta_0}(z)|^2dz}
\le\frac C{Na_0^2}.
\end{aligned}
\tag{14}
\]

Here \(\vartheta\) denotes the normal cutoff. Useful accompanying bounds are

\[
\begin{aligned}
\int |z|^{2p}|u|^2dz
&\le C_p\left(\frac{k}{N\Delta_0}\right)^p,
\qquad p=1,2,3,\\
\int |\nabla_z u|^2dz&\le CNk\Delta_0,\\
\int|\nabla_{(B,\xi)}u|^2dz
&\le Ck\frac{|B|^2+|\xi|^2}{a_0^4},\\
\int|z|^2|\nabla_{(B,\xi)}u|^2dz
&\le C\frac{k^2}{N\Delta_0}
\frac{|B|^2+|\xi|^2}{a_0^4}.
\end{aligned}
\tag{15}
\]

For example, before the normal cutoff,

\[
\int|\nabla_q g_{\Delta_0}|^2dz
=\frac{D_f}{8}|\nabla_q\log\Delta_0|^2,
\qquad
|\nabla_q\log\Delta_0|^2
=\frac{|q|^2}{a_0^4},
\quad q=(B,\xi).
\]

The weighted formula follows from the next Gaussian radial moment. Differentiating the cutoff and its scalar normalization gives the same bounds with a larger universal constant. The cutoff normalization stays bounded below, and its derivatives are supported where the same Gaussian moments apply. These estimates also follow with exponentially small extra errors from the Gaussian tail at \(N\Delta_0a_0^2\).

## Full gauge kinetic cost

The original Cartesian kinetic form in the spectral slice consists of the ordinary slice derivatives and the eliminated off-block \(X_9\)-derivative. This derivative is retained here. For an orthonormal basis \(e_A\) of the off-block color space, put

\[
w_A=-\bigl(\operatorname{ad}_{X_9}|_{\mathfrak m}\bigr)^{-1}e_A.
\]

The exact gauge identity from the accepted slice is

\[
p_{9,A}^{\rm cross}
=-\sum_{r=1}^8\langle[w_A,X_r],p_r\rangle-G^F(w_A).
\tag{16}
\]

The coefficients multiply derivatives on their left. Since the one-color split is a symmetric pair,

\[
[\mathfrak m,\mathfrak m]\subset\mathfrak h,
\]

the orbital part splits into a term of size \((B,\xi)\nabla_z/g\) and one of size \(z\nabla_{(B,\xi)}/g\). There is no \(z\nabla_z\) term. With \(L^2=|B|^2+|\xi|^2\), the Hilbert--Schmidt commutator inequality gives the dimension-independent quadratic-density estimate below. The norms in this display are fiber norms at the slice point; its weighted integral is used in the kinetic form:

\[
\sum_A\|p_{9,A}^{\rm cross}f\|^2
\le\frac{4L^2}{g^2}\|\nabla_zf\|^2
+\frac4{g^2}\||z|\nabla_bf\|^2
+\frac{8Nk}{g^2}\|f\|^2.
\tag{17}
\]

The last term uses the exact two-block vacuum identity

\[
\sum_{A\in\mathfrak m}
\|G_A^F(\Omega\otimes\chi)\|^2
=8Nk\|\chi\|^2,
\tag{18}
\]

which is the two-block case of [spectral angular cancellation, equation (21)](spectral-angular-cancellation.md#multiblock-casimir-defect). The inverse gap matrix is bounded by \(g^{-2}I\). Orbital operators preserve fast parity, while each off-block fermionic generator has one fast and one slow Majorana and reverses it. Their mixed inner products therefore vanish exactly. The factor four in the first two terms of (17) only combines the two orbital terms.

To estimate the angular gradient, extend (12) off the sphere as follows. Treat \(a\) as independent in the factor \(\sqrt{a/j(a,B_9)}\), while keeping the fixed \(R\) in \(a_0(B,\xi)\). The ordinary \(z\)-derivative then has no density correction. Orthogonal projection of the ambient gradient onto the sphere cannot increase its norm. Consequently the leading normal kinetic coefficient stays exactly \(1/(2N)\); all additional slice, density, and gauge derivatives can be bounded separately.

For completeness, the density derivatives are explicit:

\[
\begin{aligned}
\partial_a\log\sqrt{a/j}
&=\frac1{2a}-c_N\operatorname{Tr}\mathsf G^{-1},\\
\nabla_{B_9}\log\sqrt{a/j}
&=-(\mathsf G^{-1})_0.
\end{aligned}
\tag{19}
\]

The subscript zero means the traceless part. Their norms obey

\[
\left|\partial_a\log\sqrt{a/j}\right|\le\frac{Ck}{a},
\qquad
\|\nabla_{B_9}\log\sqrt{a/j}\|_{\rm HS}
\le\frac{|B_9|}{c_Na\,g}.
\tag{20}
\]

Thus density differentiation costs at most \(C/y^2\) in physical kinetic energy. The ordinary slow Gaussian derivatives cost \(CN^2\) by (8), and frequency differentiation is bounded by (15).

In (17), the normal orbital contribution costs

\[
\frac1{2N}\frac{CL^2}{g^2}
\int|\nabla_z u|^2
\le C\frac{N^{3/2}}y\le CN^2.
\tag{21}
\]

The weighted slow derivative contribution is bounded using (8), (15), and the conditional normal second moment. Its leading bound is \(CN^{1/2}/y^3\), and all density and frequency terms are smaller than \(CN^2\). The fermion term costs \(4k/g^2\le C/y^2\). These are estimates on the complete trial, rather than on an independent scalar comparison Hamiltonian.

Finally, the centrifugal scalar in the actual radial half-density angular operator is

\[
\frac{(D-1)(D-3)}{8NR^2}
=\frac{(D-1)(D-3)}{16N^2y^2}
\le\frac{81N^2}{16y^2}.
\]

The full angular kinetic expectation therefore satisfies

\[
\boxed{
\langle K_N(y)\rangle_{\Psi_R}
\le\int\frac{|\nabla_z u_{B,\xi}|^2}{2N}
|\phi_N(B)|^2|\eta_N(\xi)|^2\,dB\,d\xi\,dz
+CN^2.
}
\tag{22}
\]

## Full interaction cost

The leading center-normal commutator is \([aH_*,Z_r]\), whose square contributes

\[
\frac N2c_N^2a^2|z|^2
\le\frac N2\Delta_0^2|z|^2.
\]

Its only mixed term with another commutator of the same color type is the one involving \([B_9,Z_r]\). The pure internal commutators and the \(Z,Z\) commutators are block diagonal and hence orthogonal to it. The other terms are bounded by

\[
\begin{aligned}
V(X)\le{}&\frac N2\Delta_0^2|z|^2
+CN\sum_{i<j}\|[B_i,B_j]\|_{\rm HS}^2\\
&+CN\left[
a_0|B|\,|z|^2
+(|B|^2+|\xi|^2)|z|^2
+|z|^4
\right].
\end{aligned}
\tag{23}
\]

The internal commutator coefficient includes its mixed term with the block-diagonal \(Z,Z\) commutator.

The expectation of every remainder in (23) is at most \(CN^2\). Indeed, (8) controls the internal term, \(a_0/\Delta_0\asymp1\), \( |B|+|\xi|\le C\sqrt N\), and (15) supplies the normal moments. For example, the three displayed mixed normal scales are bounded by \(CN^{3/2}\), \(CN^{3/2}/y\), and \(C/y^2\), respectively.

The leading fermion expectation is (11). Its difference from the desired \(-8k\Delta_0\) is bounded by

\[
8k(\Delta_0-c_Na)
=8kc_N\frac{|z|^2}{a_0+a},
\qquad
\left\langle8k(\Delta_0-c_Na)\right\rangle
\le\frac C{y^2}.
\tag{24}
\]

For every remaining Yukawa term, use the actual global operator bound

\[
\|F(X')\|\le\sqrt{32Nd}\,|X'|.
\]

The \(B,\xi\) support and the conditional first moment of \(z\) give

\[
\left|
\langle F(B+\xi H_*+Z)\rangle_{\Psi_R}
\right|\le CN^2.
\tag{25}
\]

This retains the complete fermion interaction; it does not assume that these extra terms vanish. Equations (23)--(25) prove

\[
\boxed{
\langle V+F\rangle_{\Psi_R}
\le
\left\langle\frac N2\Delta_0^2|z|^2-8k\Delta_0\right\rangle
+CN^2.
}
\tag{26}
\]

Combining (14), (22), and (26) establishes the \(B_N\) part of (1) for \(y\ge Y_0\). For \(1\le y\le Y_0\), the constant angular boson vector tensored with a fermion singlet has vanishing Yukawa expectation and

\[
\langle B_N(y)\rangle
=\frac{(D-1)(D-3)}{16N^2y^2}
+\frac{16N^4y^4}{9d+2}
\le C_{Y_0}N^2.
\tag{27}
\]

This covers the remaining compact radius range with one universal constant. The form comparison from [angular square counting transfer](angular-square-counting-transfer.md) gives

\[
\langle M_N\rangle
-\frac2{Ny}\sqrt{\langle M_N\rangle}
-\delta_N(y)
\le\langle B_N\rangle,
\qquad
\delta_N(y)
=3\sqrt2\left(\frac d{N^2}\right)^{1/4}y^{-1/2}
+\frac3{2N^2y^2}.
\tag{28}
\]

Solving this quadratic inequality on the same trial proves the \(M_N\) part of (1).

## Uniform heat and energy consequence

The already established angular inequalities

\[
M_N\succeq0,
\qquad
M_N\succeq\frac13K_N-8N^2y
\tag{29}
\]

give a rank-uniform polynomial heat bound. This bound does not use (1). Let \(h_{D,l}\) be the scalar spherical harmonic multiplicity. Min--max and enlargement to the full angular fermion module give

\[
Z_M(\beta,y)
\le2^{8d}\sum_{l\ge0}h_{D,l}
\exp\left[-\beta\max\left(0,
\frac{l(l+D-2)+\kappa_D}{12N^2y^2}-8N^2y
\right)\right],
\quad
\kappa_D=\frac{(D-1)(D-3)}4.
\tag{30}
\]

Split at \(L=\lceil\sqrt{192}\,N^2y^{3/2}\rceil\). The low part satisfies

\[
\sum_{l\le L}h_{D,l}
\le\binom{D+L}{D}
\le e^{CD}(1+y)^{3D/2}.
\]

In the high part, the exponent is at most \(-\beta l^2/(24N^2y^2)\). The elementary inequality

\[
l^2\ge N^2yl-\frac14N^4y^2
\]

and the exact generating function

\[
\sum_{l\ge0}h_{D,l}q^l=\frac{1-q^2}{(1-q)^D}
\]

bound that part by \(e^{C_IN^2}(1+y)^D\), uniformly for \(\beta\in I\) and \(y\ge1\). Consequently

\[
\boxed{
Z_M(\beta,y)
\le e^{C_IN^2}(1+y)^{(27/2)(N^2-1)}.
}
\tag{31}
\]

The exact heat sandwich

\[
Z_M(\beta,y)\le Z_B(\beta,y)
\le e^{\beta(\delta_N(y)+y^{-2})}
Z_M((1-N^{-2})\beta,y)
\tag{32}
\]

therefore gives the same upper bound for \(Z_B\), with a larger constant on an enlarged temperature interval. The trial (1) supplies the missing uniform lower bounds

\[
Z_B(\beta,y)\ge e^{-C\beta N^2},
\qquad
Z_M(\beta,y)\ge e^{-C\beta N^2}.
\tag{33}
\]

Convex temperature secants now prove (2). More explicitly, for \(A=B_N(y)\) or \(M_N(y)\),

\[
\frac\beta2\langle A\rangle_\beta
\le\log Z_A(\beta/2)-\log Z_A(\beta)
\le C_IN^2\log(e+y).
\tag{34}
\]

The lower spectral bound for \(B_N(y)\) from (28) is

\[
B_N(y)\succeq-\delta_N(y)-\frac1{N^2y^2},
\]

so its negative energy density is uniformly \(O(N^{-2})\) on \(y\ge1\). The same heat-ratio estimate gives actual spectral tails

\[
\mathbb P_{\beta,A}\{A/N^2\ge t\}
\le\exp\left[N^2\left(C_I\log(e+y)-\frac\beta2t\right)\right].
\tag{35}
\]

In particular, every fixed positive moment of the positive angular energy density is bounded by \(C_{p,I}\log(e+y)^p\). These estimates apply to the full ordinary physical angular trace. Their extensive logarithmic radius dependence remains; obtaining an exponent of order \(N\) in place of (31) still requires control of all commuting cluster strata.
