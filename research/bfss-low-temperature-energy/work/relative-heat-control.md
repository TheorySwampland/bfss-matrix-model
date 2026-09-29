# Relative heat control

This note establishes two obstructions to general approaches to the relative heat estimate isolated in [thermal infrared bound](thermal-infrared-bound.md#relative-counting-criterion-for-energy). First, a three-dimensional, finite-component Hamiltonian with homogeneous nonnegative scalar quartic potential, homogeneous linear matrix potential, nonnegative massless operator, and positive isotropic quadratic regulator need not satisfy a mass- and temperature-uniform ground-shifted heat ratio or a mass-uniform spectral doubling estimate. Second, for the actual BFSS singlet Hamiltonian, any fixed nontrivial scalar dilation fails to be bounded above by the original Hamiltonian with coefficients and additive constant uniform as the regulator vanishes. Neither statement disproves a BFSS relative heat bound obtained by a different method.

The subsequent [rank-two relative spectral theorem](relative-spectral-bound.md) proves such a complementary conclusion for the actual full \(SU(2)\) singlet trace: \(Z_m(a\beta)/Z_m(\beta)\to a^{-9}\), \(\mathscr N_m(au)/\mathscr N_m(u)\to a^9\), and \(E_{2,m}(t)\to9t/4\), at fixed positive \(a,\beta,u,t\) as \(m\downarrow0\). Its adaptive-coordinate heat comparison does not require any of the form inequalities excluded here. No statement uniform in rank follows.

## Homogeneous counterexample

All operators in this section act on ordinary Euclidean space, with no gauge constraint. Set

\[
T=-\partial_x^2-\partial_y^2-\partial_z^2,
\qquad
V=x^2y^2+y^4+z^4.
\tag{1}
\]

Thus the kinetic normalization is \(T=-\Delta\), and \(V\) is a nonnegative homogeneous scalar polynomial of degree four. A constant \(b>0\) will be chosen below. On \(L^2(\mathbb R^3)\otimes\mathbb C^2\), put

\[
F=\begin{pmatrix}-bz&0\\0&-x\end{pmatrix},
\qquad H_0=T+V+F,
\qquad H_m=H_0+m^2(x^2+y^2+z^2),\quad m>0.
\tag{2}
\]

The operators are the Friedrichs realizations of the semibounded forms initially defined on compactly supported smooth functions. We will choose \(b\) so that \(H_0\ge0\) and \(\inf\sigma(H_0)=0\).

### Discrete sector

Define

\[
C=-\partial_x^2-\partial_y^2+x^2y^2+y^4,
\qquad h_b=-\partial_z^2+z^4-bz,
\qquad A=C+h_b.
\tag{3}
\]

The oscillator inequality \(-\partial_y^2+x^2y^2\ge |x|\), applied fiberwise, gives

\[
C\ge -\partial_x^2-\frac12\partial_y^2+\frac{|x|}{2}+y^4.
\tag{4}
\]

The comparison operator on the right is a sum of two confining one-dimensional operators and has finite heat trace at every positive inverse temperature. This follows, for example, directly from their finite Golden–Thompson integrals. Hence \(C\) has compact resolvent and finite heat trace, and its ground energy \(\alpha=\inf\sigma(C)\) is strictly positive. Similarly, each \(h_b\) has compact resolvent and finite heat trace because \(z^4-bz\ge z^4/2-c_b\) for a finite constant \(c_b\).

Write \(e(b)=\inf\sigma(h_b)\), and put

\[
\delta=e(0)>0.
\tag{5}
\]

The function \(e(b)\) is finite and concave on \(\mathbb R\), being the infimum of affine functions of \(b\), and is therefore continuous. A fixed normalized bump translated to \(z=(b/4)^{1/3}\) has energy \(-3(b/4)^{4/3}+O(b^{2/3})\), so \(e(b)\to-\infty\) as \(b\to+\infty\). Choose one fixed \(b>0\) with

\[
e(b)=-\alpha.
\tag{6}
\]

Then \(A\ge0\), its ground energy is exactly zero, and \(\operatorname{Tr}e^{-\beta A}<\infty\) for every \(\beta>0\).

### Threshold sector

The second block of \(H_0\) is

\[
B=Q+h_0,
\qquad
Q=-\partial_x^2-\partial_y^2+x^2y^2+y^4-x.
\tag{7}
\]

On the form core,

\[
Q=-\partial_x^2+(\partial_y+xy)^*(\partial_y+xy)+y^4\ge0.
\tag{8}
\]

Consequently \(B\ge\delta\). Its low-energy channel can be controlled exactly, without a Born–Oppenheimer approximation. For \(x>0\), let

\[
g_x(y)=\left(\frac x\pi\right)^{1/4}e^{-xy^2/2},
\qquad (Jf)(x,y)=f(x)g_x(y),
\quad f\in C_c^\infty((0,\infty)).
\tag{9}
\]

The map \(J\) is an isometry. The transverse oscillator has energy \(x\), which cancels \(-x\), and

\[
\langle g_x,\partial_xg_x\rangle=0,
\qquad
\|\partial_xg_x\|^2=\frac1{8x^2},
\qquad
\langle g_x,y^4g_x\rangle=\frac3{4x^2}.
\]

Thus the exact compressed form is

\[
J^*QJ=-\frac{d^2}{dx^2}+\frac7{8x^2}.
\tag{10}
\]

Fix a normalized \(\chi\in C_c^\infty((1,2))\), and write

\[
f_R(x)=R^{-1/2}\chi(x/R),
\qquad
c_\chi=\int_1^2\left(|\chi'(s)|^2+\frac7{8s^2}|\chi(s)|^2\right)ds.
\tag{11}
\]

Then \(\langle Jf_R,QJf_R\rangle=c_\chi/R^2\). Choose the scales \(R_j\) geometrically so that the supports \((R_j,2R_j)\) are disjoint. Both inner products and form cross terms between the resulting vectors vanish. Tensoring with a normalized ground vector of \(h_0\) shows that, for every \(\varepsilon>0\) and every positive integer \(k\), \(B\) has a \(k\)-dimensional form subspace on which every Rayleigh quotient is at most \(\delta+\varepsilon\).

In particular the bottom of the essential spectrum of \(B\) is \(\delta\). Only the explicit finite-dimensional trial subspaces, rather than a spectral asymptotic formula, will be needed below.

### Positive regulator

Let

\[
A_m=A+m^2r^2,\qquad B_m=B+m^2r^2,
\qquad r^2=x^2+y^2+z^2,
\qquad H_m=A_m\oplus B_m.
\tag{12}
\]

For every fixed positive mass, the heat and energy traces are finite. Indeed, \(\|F(x,y,z)\|\le c r\), with \(c=\max\{b,1\}\), and square completion gives

\[
H_m\ge -\Delta+\frac{m^2}{2}r^2-\frac{c^2}{2m^2}.
\tag{13}
\]

Eigenvalue comparison with this oscillator proves the assertion, including finiteness of the energy trace by using a heat trace at half the inverse temperature. Also,

\[
A_m\ge A\ge0,\qquad B_m\ge B\ge\delta,
\qquad E_0(m):=\inf\sigma(H_m)\longrightarrow0.
\tag{14}
\]

For the last statement, approximate the zero-energy ground vector of \(A\) in its form norm by a compactly supported smooth trial vector of energy below any prescribed \(\varepsilon>0\). Its regulator expectation tends to zero as \(m\downarrow0\). No moment assumption on the exact ground vector is needed.

For each fixed finite trial subspace from (11), the regulator form is a finite matrix and has finite norm. In particular, the \(y^2\) expectation of its Gaussian factor is \(1/(2x)\), its \(x\)-support is compact, and the \(z\)-ground vector has finite \(z^2\) expectation. Therefore the maximal regulator contribution on that subspace tends to zero with \(m\). Min–max now gives the precise consequence

\[
\text{For every }\varepsilon>0,\ k<\infty,
\quad
\lambda_k(B_m)\le\delta+\varepsilon
\quad\text{for all sufficiently small }m>0.
\tag{15}
\]

Here the small-mass threshold may depend on \(k\) and \(\varepsilon\), which is all that is required. It follows that, for every fixed \(\beta>0\),

\[
Z_B(\beta,m):=\operatorname{Tr}e^{-\beta B_m}\longrightarrow\infty,
\qquad
Z_A(\beta,m):=\operatorname{Tr}e^{-\beta A_m}
\le\operatorname{Tr}e^{-\beta A}<\infty.
\tag{16}
\]

### Counting failure

Set \(K_m=H_m-E_0(m)\) and

\[
\mathcal N_m(u)=\operatorname{Tr}\mathbf1_{[0,u]}(K_m).
\]

Choose any fixed \(u\) with \(\delta/2<u<\delta\), and choose \(\eta>0\) with \(u+\eta<\delta\). For sufficiently small mass, \(E_0(m)<\eta\). The \(B_m\) block then contributes no state below \(u+E_0(m)\), while eigenvalue comparison in the \(A_m\) block gives

\[
1\le\mathcal N_m(u)
\le\operatorname{Tr}\mathbf1_{[0,u+\eta]}(A)<\infty.
\tag{17}
\]

On the other hand, (15), with \(\varepsilon<2u-\delta\), proves

\[
\mathcal N_m(2u)
\ge\operatorname{Tr}\mathbf1_{[0,2u]}(B_m)
\longrightarrow\infty.
\tag{18}
\]

Consequently,

\[
\boxed{\displaystyle
\frac{\mathcal N_m(2u)}{\mathcal N_m(u)}\longrightarrow\infty
\quad(m\downarrow0),\qquad \frac\delta2<u<\delta.
}
\tag{19}
\]

This failure occurs at fixed spatial dimension three, fixed internal dimension two, fixed polynomial coefficients, and a fixed counting threshold.

### Heat-ratio failure

Let \(Z_K(\beta,m)=\operatorname{Tr}e^{-\beta K_m}\). Since every eigenvalue of \(B_m\) is at least \(\delta\),

\[
Z_B(\beta/2,m)\ge e^{\beta\delta/2}Z_B(\beta,m).
\]

Using (14) and (16) therefore gives

\[
\begin{aligned}
\frac{Z_K(\beta/2,m)}{Z_K(\beta,m)}
&=e^{-\beta E_0(m)/2}
\frac{Z_A(\beta/2,m)+Z_B(\beta/2,m)}
{Z_A(\beta,m)+Z_B(\beta,m)}\\
&\ge e^{\beta(\delta-E_0(m))/2}
\frac{Z_B(\beta,m)}{Z_A(\beta,m)+Z_B(\beta,m)},
\end{aligned}
\]

and hence

\[
\boxed{\displaystyle
\liminf_{m\downarrow0}
\frac{Z_K(\beta/2,m)}{Z_K(\beta,m)}
\ge e^{\beta\delta/2},\qquad \beta>0.
}
\tag{20}
\]

In particular no finite constant depending only on spatial dimension, internal dimension, polynomial degree, or even the fixed coefficients of this example can bound this ratio simultaneously for every \(\beta>0\) and every sufficiently small mass. Equation (20) does not assert divergence at each fixed \(\beta\). The counting statement (19) is stronger in a different direction: its ratio already diverges at one fixed energy threshold.

The physical Gibbs energy obeys the direct bound

\[
U_m(\beta):=\frac{\operatorname{Tr}(H_me^{-\beta H_m})}
{\operatorname{Tr}e^{-\beta H_m}}
\ge\delta\frac{Z_B(\beta,m)}{Z_A(\beta,m)+Z_B(\beta,m)},
\]

because \(A_m\ge0\) and \(B_m\ge\delta\). Thus \(\liminf_{m\downarrow0}U_m(\beta)\ge\delta\), and the ground-shifted Gibbs energy also satisfies

\[
\liminf_{m\downarrow0}
\frac{\operatorname{Tr}(K_me^{-\beta K_m})}{Z_K(\beta,m)}
\ge\delta,
\tag{21}
\]

because \(E_0(m)\to0\). Thus a universal estimate proportional to temperature above the global ground state is also false for this class. In particular, vanishing regulated ground energy and homogeneous positivity do not by themselves force the mass-removed full-trace energy to vanish at low temperature.

### Weighted positivity and scope

The example satisfies the complete weighted positivity family used in [thermal scaling](thermal-scaling.md#weighted-positivity). Indeed, with

\[
(D_s\psi)(r)=e^{3s/2}\psi(e^sr),
\]

nonnegativity of \(H_0\) implies

\[
D_s^*H_0D_s=e^{2s}T+e^{-4s}V+e^{-s}F\ge0.
\]

For arbitrary \(a_1,a_2>0\), choose \(s=\frac16\log(a_1/a_2)\) and multiply this inequality by \(a_1^{2/3}a_2^{1/3}\). Coordinate parity changes the sign of \(F\), so

\[
a_1T+a_2V\pm\sqrt{a_1a_2}\,F\ge0.
\tag{22}
\]

If internal tracelessness or paired signs are desired, replace \(F\) in (2) by \(\operatorname{diag}(-bz,+bz,-x,+x)\) on four components. Then \(\operatorname{tr}_{\mathbb C^4}F=0\), and the spectrum of \(F\) is pointwise symmetric about zero. The two discrete blocks are parity equivalent, as are the two threshold blocks, and every conclusion above is unchanged.

The construction is not the BFSS model: its component structure is not the BFSS Clifford representation, and it has no gauge constraint or BFSS supercharge algebra. It therefore rules out a proof based only on the stated homogeneous degrees, finite component dimension, scalar quartic potential, nonnegativity, and the weighted consequence (22). It does not rule out an estimate that uses the missing BFSS structure or a bound with a suitable dependence on inverse temperature.

For the actual BFSS operator, the subsequent [zero-threshold count](zero-threshold-count.md) proves, with \(N\) fixed before \(m\downarrow0\), that \(\liminf_{m\downarrow0}m^{N-1}\operatorname{Tr}_{\rm singlet}\mathbf1_{[0,u]}(H_{N,m})\ge u^{N-1}/((N-1)!N!)\) for every physical threshold \(u>0\), and \(\liminf_{m\downarrow0}m^{N-1}Z_{N,m}(\beta)\ge1/(N!\beta^{N-1})\). Thus the bounded low-energy denominator in (17) cannot occur for BFSS. These are lower bounds, not an equality for the leading infrared pole; they neither control a relative count nor provide an upper heat ratio or a rank-first estimate.

## BFSS dilation obstruction

This section returns to the exact Hamiltonian and full-singlet Hilbert space in [the problem](../input/problem.md). Fix \(N\ge2\), write \(d=N^2-1\), and retain \(T,V,F,M\) from [thermal scaling](thermal-scaling.md). The unitary dilation

\[
(D_s\Psi)(x)=e^{9ds/2}\Psi(e^sx)
\]

preserves singlets, and

\[
D_s^*H_{N,m}D_s
=e^{2s}T+e^{-4s}V+e^{-s}F+e^{-2s}M.
\tag{23}
\]

Let \(\Psi_{L,a}\) be the normalized smooth-frequency singlet from [smooth-frequency trial](smooth-frequency-trial.md), with distinguished matrix \(X=X_1\). Its exact component expectations are

\[
\begin{aligned}
\langle T\rangle_{L,a}
&=\frac d{4L^2}+2\mathbb E_L\operatorname{Tr}_{\rm ad}\Omega_X
+\frac1N\mathbb E_L\mathcal B(X),\\
\langle V\rangle_{L,a}
&=2\mathbb E_L\operatorname{Tr}_{\rm ad}(D_X^2R_X)
+\frac7N\mathbb E_L\mathcal B(X),\\
\langle F\rangle_{L,a}
&=-4\mathbb E_L\operatorname{Tr}_{\rm ad}(D_X^2R_X),\\
\langle M\rangle_{L,a}
&=\frac{dm^2L^2}{4}+2m^2\mathbb E_L\operatorname{Tr}_{\rm ad}R_X.
\end{aligned}
\tag{24}
\]

The \(\mathcal B/N\) term in the first line is the complete conditional derivative metric. The \(7\mathcal B/N\) term in the second line is the transverse quartic expectation. These are identities of actual form-domain singlet states.

Choose

\[
a_L=L^{-1/2},\qquad m_L=L^{-2},\qquad \Psi_L=\Psi_{L,a_L}.
\tag{25}
\]

At this fixed rank, Gaussian inverse-gap integrability gives

\[
\begin{aligned}
\mathbb E_L\operatorname{Tr}_{\rm ad}R_X
&=O_N(L^{1/2}),\\
\mathbb E_L\mathcal B(X)
&=O_N(L^{-1/2}),\\
\langle\Psi_L,H_{N,m_L}\Psi_L\rangle
&=O_N(L^{-1/2})\longrightarrow0.
\end{aligned}
\tag{26}
\]

Here is a direct fixed-rank proof, complementing the uniform estimates in [inverse-gap bound](inverse-gap-bound.md). Write \(X=LZ\), and let \(\lambda_i(Z)\) be its eigenvalues. The eigenvalue density of the traceless Gaussian \(Z\), on \(\sum_i\lambda_i=0\), is proportional to \(e^{-N\sum_i\lambda_i^2}\prod_{i<j}(\lambda_i-\lambda_j)^2\). The first and second inverse moments of any specified nonzero gap are finite: the inverse square cancels its squared Vandermonde factor, and the remaining polynomial has finite Gaussian integral. Products of first inverse gaps are controlled by Cauchy–Schwarz. Thus, with \(r_{ij}=((\lambda_i(X)-\lambda_j(X))^2+a^2)^{-1/2}\),

\[
\mathbb E_L r_{ij}\le\frac{C_N}{L},\qquad
\mathbb E_L(r_{ij}r_{ik})\le\frac{C_N}{L^2}
\quad(i\ne j,\ i\ne k).
\]

The exact Cartan cancellation in \(\mathcal B\) is

\[
\mathcal B(X)=\frac2a\sum_{i\ne j}r_{ij}
+\sum_i\left(\sum_{j\ne i}r_{ij}\right)^2.
\]

Consequently \(\mathbb E\mathcal B\le C_N((aL)^{-1}+L^{-2})=O_N(L^{-1/2})\). Also \(\mathbb E\operatorname{Tr}_{\rm ad}R_X=(N-1)/a+O_N(L^{-1})\), so \(a_L^2\mathbb E\operatorname{Tr}R_X=O_N(L^{-1/2})\). Substitution into the exact total energy identity proves (26). The previously proved rank-uniform inverse-gap bound independently gives the sufficient, slightly weaker rate \(O_N(L^{-1/2}\log L)\).

Under the Gaussian marginal, write \(X=LZ\), where \(Z\) has the fixed marginal with \(L=1\), and define

\[
c_N=\mathbb E_1\operatorname{Tr}_{\rm ad}|D_Z|.
\tag{27}
\]

This constant is finite and strictly positive for every \(N\ge2\). Indeed, the integrand has at most linear growth and is positive for every nonzero traceless Hermitian \(Z\). Since \(D_X=LD_Z\), spectral calculus gives

\[
\frac1L\operatorname{Tr}_{\rm ad}(D_X^2R_X)
=\operatorname{Tr}_{\rm ad}
\frac{D_Z^2}{\sqrt{D_Z^2+L^{-3}}}
\longrightarrow\operatorname{Tr}_{\rm ad}|D_Z|.
\]

The integrand is bounded by \(\operatorname{Tr}_{\rm ad}|D_Z|\), so dominated convergence applies. Moreover \(\Omega_X=D_X^2R_X+a_L^2R_X\). Combining this identity with (24)–(26) proves

\[
\frac{\langle T\rangle_{\Psi_L}}L\longrightarrow2c_N,
\qquad
\frac{\langle V\rangle_{\Psi_L}}L\longrightarrow2c_N,
\qquad
\frac{\langle F\rangle_{\Psi_L}}L\longrightarrow-4c_N,
\qquad
\frac{\langle M\rangle_{\Psi_L}}L\longrightarrow0.
\tag{28}
\]

Consequently, for every fixed \(s\ne0\),

\[
\boxed{\displaystyle
\lim_{L\to\infty}\frac1L
\langle\Psi_L,D_s^*H_{N,m_L}D_s\Psi_L\rangle
=2c_N\bigl(e^s-e^{-2s}\bigr)^2>0,
\qquad
\langle\Psi_L,H_{N,m_L}\Psi_L\rangle\to0.
}
\tag{29}
\]

This is a form comparison obstruction for the actual BFSS singlet operator. In particular, for fixed \(N\) and \(s\ne0\), no finite constants \(C,C'\), independent of sufficiently small \(m\), can satisfy

\[
D_s^*H_{N,m}D_s\le C H_{N,m}+C'.
\tag{30}
\]

The ground shift does not repair it. By (26), \(0\le E_0(N,m_L)\le\langle H_{N,m_L}\rangle_{\Psi_L}\to0\). Hence (30) remains false if both Hamiltonians are replaced by \(H_{N,m}-E_0(N,m)\). Replacing \(s\) by \(-s\) and conjugating also rules out the reverse form comparison \(H_{N,m}\le C D_s^*H_{N,m}D_s+C'\) with such uniform constants.

The same states give an unregulated noncoercivity statement. Omitting the nonnegative mass expectation in (26) gives \(\langle H_N\rangle_{\Psi_L}\to0\), whereas \(\langle T+V\rangle_{\Psi_L}\sim4c_NL\). Write \(\mathcal Q_{\rm sing}\) for singlet vectors in the common form domain of \(T,V,|F|\), on which these component expectations are finite. Then, for every \(\varepsilon>0\),

\[
\boxed{\displaystyle
\sup_{\substack{\Psi\in\mathcal Q_{\rm sing},\ \|\Psi\|=1\\
\langle\Psi,H_N\Psi\rangle\le\varepsilon}}
\langle\Psi,(T+V)\Psi\rangle=\infty.
}
\tag{31}
\]

In particular \(T+V\le C H_N+C'\) fails for every finite pair of constants. This strengthens the algebraic moment witness in [thermal scaling](thermal-scaling.md#failure-of-closure) to genuine BFSS states, but does not assert anything about the Gibbs weights of those states.

The failure is already present at fixed rank and concerns normalized, globally defined singlets. A scalar dilation changes the transverse oscillator width while leaving its bosonic and fermionic cancellation unmatched. The divergence in (29) is the exact energy cost of that mismatch.

The subsequent [dressed comparison](dressed-heat-comparison.md) also tests the particular one-matrix conditional boson squeeze and fermion rotation that generates the smooth-frequency family. Conjugating a fixed nontrivial dilation of \(X_1\) by that full-space unitary still fails to give a form comparison uniform in small mass, already for \(SU(2)\), even when its smoothing frequency is an arbitrary \(a=a(m)>0\). The theorem covers the forward, reverse, and ground-shifted comparisons using this unitary. It does not exclude other dressings or comparisons made directly at the level of spectral counts or traces, and establishes no BFSS upper heat-ratio bound.

## Source check and validation

The standard commutator trace framework does not supply the missing upper relative estimate automatically. In [Harrell–Stubbe, Universal bounds and semiclassical estimates for eigenvalues of abstract Schrödinger operators](https://arxiv.org/html/0808.1133), equation (2.12) assumes a commutator comparison, which becomes a kinetic-energy comparison for coordinate multipliers. Proposition 2 makes a power of inverse temperature times a shifted partition function nonincreasing. For the exponential function this gives a lower heat-ratio bound, in the opposite direction from the upper bound sought here. Its direct coordinate-commutator implementation would additionally need to preserve the gauge-singlet space. This observation is a source audit, not an additional theorem about BFSS.

An independent collaborator checked the counterexample's tuning, trace comparison, exact coefficient \(7/8\), finite-dimensional channel argument, ground shift, and counting and heat inequalities. A second collaborator independently confirmed the Gaussian compression coefficient. A separate independent review of the complete BFSS section checked the component constants, fixed-rank Vandermonde integrability including repeated inverse gaps, exact Cartan subtraction, positivity of \(c_N\), singlet form-domain admissibility, and every forward, reverse, ground-shifted, and noncoercivity implication in (23)–(31). Its additional domain and comparison audit also passed. The primary-source statement was independently checked against the displayed commutator hypothesis and Proposition 2. No spectral asymptotic or numerical experiment is used in either obstruction.
