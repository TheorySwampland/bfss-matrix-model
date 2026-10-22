# Exterior supercharge current

The actual mass-response problem can be restricted to an expanding large-radius region. The supercharge current inside that region's complement contributes only a mass-integrable error, apart from an explicit \(O(N^{-2}/s)\) cutoff contact term. This uses the ordinary thermal Ward identity and Duhamel Cauchy–Schwarz; it does not require a globally valid quadratic approximation, a small interaction, or a coordinate cutoff in the Hamiltonian.

This is an unconditional reduction for the exact finite-mass BFSS Gibbs state. It does not bound the exterior current itself, establish a planar limit, or prove the proposed coefficient.

## Definition

Retain the notation of [supercharge mass response](supercharge-mass-response.md):

\[
H_s=H_0+sW,\quad W=\frac N2|X|^2,\quad
J_\alpha=i[Q_\alpha,C_\alpha],\quad
C_\alpha^2=W,\quad [Q_\alpha,H_s]=-isC_\alpha,
\]
\[
\overline J=\frac1{16}\sum_\alpha J_\alpha,
\qquad j_N(\beta,s)=N^{-2}\langle\overline J\rangle_{\beta,s},
\qquad u_N=N^{-2}\langle H_s\rangle_{\beta,s}.
\tag{1}
\]

All traces are the original ordinary traces over every physical singlet. Choose a smooth nondecreasing function \(f:[0,\infty)\to[0,1]\), with \(f=0\) on \([0,1]\) and \(f=1\) on \([2,\infty)\), and put

\[
B_f=\sup_{u\ge0}u|f'(u)|<\infty.
\]

For a positive radius scale \(R_s\), independent of \(N\) and temperature, define

\[
z_s=\frac{W}{N^2R_s^2},\qquad
\chi_s=f(z_s),\qquad
j_N^{\rm ext}(\beta,s)
=\frac1{N^2}\langle\chi_s\overline J\rangle_{\beta,s}.
\tag{2}
\]

The exact identity \([J_\alpha,W]=0\) makes \(\chi_sJ_\alpha\) a Hermitian current form, with no operator-ordering convention required. Its coefficient vanishes whenever \(W/N^2\le R_s^2\). This is localization of a thermal observable; the Hamiltonian and partition function are unchanged.

## Mixed ordinary Ward identity

For Hermitian odd operators, use the real Duhamel inner product

\[
(A,B)_{\beta,s}
=\frac1\beta\int_0^\beta
\operatorname{Tr}\bigl(\rho_{\beta,s}
e^{\tau H_s}Ae^{-\tau H_s}B\bigr)\,d\tau.
\tag{3}
\]

The integral is real and symmetric on Hermitian arguments. Its spectral representation is a positive inner product, hence obeys Cauchy–Schwarz, and \((A,A)_{\beta,s}\le\langle A^2\rangle\). The latter follows from the paired spectral factor \(\tanh x/x\le1\).

The commutator \([Q_\alpha,H_s]=-isC_\alpha\) gives the general mixed Ward identity

\[
\boxed{
\langle i[Q_\alpha,A]\rangle_{\beta,s}
=\beta s(C_\alpha,A)_{\beta,s}.
}
\tag{4}
\]

For the application \(A=\chi_sC_\alpha\), the required traces are finite. Indeed \(A^2\le W\), \(Q_\alpha^2=H_0\le H_s\), and their quadratic-form products are thermally summable by Cauchy–Schwarz. The weighted eigenfunction estimates in [Gibbs inertia transport](gibbs-inertia-transport.md) justify the spectral matrix elements and compact-core extension. Formula (4) also follows directly by pairing the energy-eigenbasis terms and using \((E_n-E_m)(Q_\alpha)_{nm}=is(C_\alpha)_{nm}\). No zero-mass trace or graded trace is used.

Since \([Q_\alpha,W]=-iC_\alpha\), the localized commutator is particularly simple:

\[
\boxed{
i[Q_\alpha,\chi_sC_\alpha]
=\chi_sJ_\alpha+z_sf'(z_s).
}
\tag{5}
\]

The second term is a scalar cutoff contact term. It has no hidden factor of the number of matrix coordinates. Define

\[
b_N(\beta,s)=\frac1{N^2}
\langle z_sf'(z_s)\rangle_{\beta,s},
\qquad 0\le b_N\le\frac{B_f}{N^2}.
\tag{6}
\]

Averaging (4)–(5) over spinors yields

\[
j_N^{\rm ext}+b_N
=\frac{\beta s}{16N^2}
\sum_\alpha(C_\alpha,\chi_sC_\alpha)_{\beta,s}.
\tag{7}
\]

Subtracting this from the unlocalized identity gives the exact relation

\[
j_N-j_N^{\rm ext}
=\frac{\beta s}{16N^2}
\sum_\alpha(C_\alpha,(1-\chi_s)C_\alpha)_{\beta,s}
+b_N.
\tag{8}
\]

The mixed Duhamel terms in (8) are not claimed nonnegative. Positivity of the Duhamel inner product is used only through Cauchy–Schwarz.

## Uniform interior estimate

The original positivity \(H_s\ge sW\) gives

\[
(C_\alpha,C_\alpha)_{\beta,s}
\le\langle W\rangle\le\frac{N^2u_N}{s}.
\tag{9}
\]

On the support of \(1-\chi_s\), one has \(W\le2N^2R_s^2\). Therefore

\[
\bigl((1-\chi_s)C_\alpha,(1-\chi_s)C_\alpha\bigr)_{\beta,s}
\le\langle(1-\chi_s)^2W\rangle
\le2N^2R_s^2.
\tag{10}
\]

Using (9)–(10) in (8) proves

\[
\boxed{
\frac{|j_N(\beta,s)-j_N^{\rm ext}(\beta,s)|}{s}
\le\sqrt2\,\beta R_s\sqrt{\frac{u_N(\beta,s)}s}
+\frac{B_f}{N^2s}.
}
\tag{11}
\]

This estimate retains the cancellation of the contact, angular and cubic current contributions in the interior. Bounding those terms separately by their norms would not give (11).

Fix any \(0<\delta<1\) and take

\[
R_s^2=s^{-\delta},\qquad 0<s\le1.
\tag{12}
\]

The existing actual-Gibbs energy bound \(u_N(\beta,s)\le C_I[1+\log(1/s)]\), uniform for \(\beta\) in a compact positive interval \(I\), then gives

\[
\boxed{
\frac{|j_N-j_N^{\rm ext}|}{s}
\le C_{I,\delta}s^{-(1+\delta)/2}
[1+\log(1/s)]^{1/2}
+\frac{B_f}{N^2s}.
}
\tag{13}
\]

The first term is integrable at zero because \(\delta<1\). The second vanishes after the rank limit between fixed positive mass cutoffs. No convergence in rank has been assumed.

For \(\beta,\beta_*\in I\), the same estimate at both temperatures bounds the difference between

\[
\frac{j_N(\beta,s)-j_N(\beta_*,s)}s
\quad\text{and}\quad
\frac{j_N^{\rm ext}(\beta,s)-j_N^{\rm ext}(\beta_*,s)}s
\tag{14}
\]

by a rank-uniform integrable envelope plus \(2B_f/(N^2s)\). Thus an integrable signed-current estimate is equivalent, up to these already controlled errors, to the same estimate on the expanding exterior.

### One-sided current estimate

The Ward identity itself improves the localization estimate when the objective is an upper bound on the nonnegative total current. Set \(j_{N,\alpha}=N^{-2}\langle J_\alpha\rangle\ge0\). Then

\[
(C_\alpha,C_\alpha)_{\beta,s}
=\frac{N^2j_{N,\alpha}}{\beta s}.
\]

Use this equality in place of (9), retain (10), and average with the concavity of the square root. The result is

\[
\boxed{
|j_N-j_N^{\rm ext}|
\le\sqrt{2\beta sR_s^2j_N}+b_N.
}
\tag{14a}
\]

In particular, the exterior current has a controlled negative part even though it need not be nonnegative:

\[
j_N^{\rm ext}\ge-\frac{\beta sR_s^2}{2}-b_N.
\tag{14b}
\]

This follows by minimizing \(j-\sqrt{2\beta sR_s^2j}\) over \(j\ge0\). Young's inequality also gives, for any \(0<\eta<1\),

\[
(1-\eta)j_N
\le j_N^{\rm ext}+\frac{\beta sR_s^2}{2\eta}+b_N.
\tag{14c}
\]

Thus an upper exterior-current bound suffices to control the total current; no separate positivity assumption for the exterior is needed. With \(\eta=1/2\), division by \(s\) leaves the interior error \(2\beta R_s^2+2b_N/s\). Its planar envelope is integrable for every choice (12). This is sharper than (13) for a one-sided argument, but does not replace (13)'s absolute comparison of signed temperature differences. More generally the one-sided argument permits any radius scale with \(R_s^2\in L^1(0,S)\), including \(R_s^2=[s\log(e/s)^p]^{-1}\) for \(p>1\).

## Actual mass response

Combining (11) with the earlier equal-time/Duhamel estimate yields

\[
\begin{aligned}
\left|\frac\beta{N^2}\langle W\rangle
-\frac{j_N^{\rm ext}(\beta,s)}s\right|
\le{}&\frac{\beta^3}{12}
\left[2u_N+36\sqrt{u_N/s}\right]\\
&+\sqrt2\,\beta R_s\sqrt{u_N/s}
+\frac{B_f}{N^2s}.
\end{aligned}
\tag{15}
\]

Every term on the right has an integrable planar envelope under (12). The boundary term is treated in the prescribed order: for \(0<\varepsilon<S\), integrate it over \([\varepsilon,S]\), take \(N\to\infty\), and only then send \(\varepsilon\downarrow0\). It contributes \(B_fN^{-2}\log(S/\varepsilon)\) before the rank limit. The other error integral tends to zero at least at the scale

\[
C_{I,\delta}S^{(1-\delta)/2}
[1+\log(1/S)]^{1/2}
\tag{16}
\]

as \(S\downarrow0\). This bound also dominates the previously established equal-time correction for fixed \(\delta>0\).

Although the cutoff depends on mass, (15) is an identity and estimate for a family of observables at each fixed \(s\). It does not differentiate a truncated partition function. No \(\partial_s\chi_s\) term is being omitted from a claimed mass derivative.

The nonzero exterior current is supported where

\[
\frac{W}{N^2}>s^{-\delta},
\quad\text{equivalently}\quad
\frac1N\sum_I\operatorname{Tr}X_I^2>2s^{-\delta}.
\tag{17}
\]

This is a growing physical matrix-extent region, not an assertion of simultaneous diagonalizability or large separation of every root. Configurations with one emitted block and an interacting large block, collision strata, and nested scales remain included.

## Research consequence

An infrared proof no longer needs to compare the full interacting state with the frozen oscillator model in the bounded-radius core. It is sufficient to control the signed current in (14) on (17), with all fast-mode, gauge and cluster errors included. The [projected frozen current](projected-frozen-current.md) gives the desired oscillator bound after residual gauge projection; the missing statement is its transfer to this actual exterior current, including internal interacting blocks.

This is a smaller geometric comparison problem with a rigorous actual-state reduction. It is not permission to replace the exterior by the regular commuting locus, or to infer small Gibbs probability merely from a large radius. The full-sequence planar energy limit and the precise low-temperature coefficient remain separate unresolved requirements.
