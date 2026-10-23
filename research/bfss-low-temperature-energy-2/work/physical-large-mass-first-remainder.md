# Physical large-mass first remainder

The actual regulated BFSS singlet partition function has a rank-uniform first large-mass correction. Put \(d=N^2-1\), and let \(M_N\) be the dimension of the full fermion singlet space. For every compact interval \(I\subset(0,\infty)\),

\[
\boxed{
\log Z_N(\beta,m)
=\log M_N-\frac92\beta m d
+\frac{51}{5}\frac{\beta d}{m^2}
+o_I\!\left(\frac{N^2}{m^2}\right),
\qquad m\longrightarrow\infty,
}
\tag{1}
\]

where the remainder is uniform over \(N\ge2\) and \(\beta\in I\). Consequently the actual energy satisfies

\[
\boxed{
\frac{E_N(\beta,m)}{N^2}
=\frac92\left(1-N^{-2}\right)m
-\frac{51}{5}\left(1-N^{-2}\right)m^{-2}
+o_I(m^{-2}).
}
\tag{2}
\]

These statements concern the full interacting oscillator with its quartic, Yukawa term, and simultaneous gauge projection. They are real-parameter bounds along the physical large-mass scaling. They do not assert a fixed-temperature-in-oscillator-units coupling expansion or a full-sequence planar limit at nonzero coupling.

The [entry](../ENTRY.md) was reread in full. The proof combines the [positive-source edge](casimir-positive-source-edge.md), [quartic vacuum form bound](quartic-vacuum-form-bound.md), [half-Casimir charge comparison](half-casimir-charge.md), and the exact [interacting displacement](interacting-displacement-curvature.md). The new dressed-vacuum estimate and their physical combination are derived below. These deductions await independent review.

## Oscillator normalization

After the prescribed dilation, write

\[
H_{N,m}\simeq mH(g),\qquad
H(g)=H_0+\sqrt gF+gV,
\qquad g=m^{-3},\quad\tau=\beta m,
\tag{3}
\]

\[
H_0=e_0+N_{\mathrm B},\qquad e_0=\frac92d,
\qquad
F=\sum_A y_A b_A,\qquad
b_A=\frac{B_A}{\sqrt N},\qquad
S=\sum_A B_A^2.
\tag{4}
\]

Here \(A=(I,a)\), with nine spatial indices and a trace-orthonormal Hermitian color basis. The quartic is

\[
V=-\frac1{4N}\sum_{I,J}\operatorname{Tr}[y_I,y_J]^2.
\]

The fermion space remains the complete sixteen-real-species Clifford module. Its singlet trace obeys the exact mean identity

\[
\langle S\rangle_s=\frac{192}{5}Nd.
\tag{5}
\]

All traces below are on the simultaneous boson–fermion singlet space unless a multiplicity space is displayed explicitly.

## Operator upper bound for the partition function

Let \(0<\delta<1\). Completing the annihilation-operator square gives the form inequality

\[
\begin{aligned}
N_{\mathrm B}+\sqrt gF
={}&\delta N_{\mathrm B}
 +(1-\delta)\sum_A
 \left(a_A+\frac{\sqrt g\,b_A}{\sqrt2(1-\delta)}\right)^\dagger
 \left(a_A+\frac{\sqrt g\,b_A}{\sqrt2(1-\delta)}\right)
 -\frac{gS}{2N(1-\delta)}\\
\ge{}&\delta N_{\mathrm B}-\frac{gS}{2N(1-\delta)}.
\end{aligned}
\tag{6}
\]

No commutativity among the different \(b_A\) is required; each individual square is positive. The quartic form theorem states

\[
V\ge(9-\varepsilon)d-\frac{c_0}{\varepsilon}N_{\mathrm B},
\qquad c_0=17280,
\qquad\varepsilon>0.
\tag{7}
\]

Thus, if

\[
\eta=\delta-\frac{c_0g}{\varepsilon}>0,
\qquad
t=\tau\eta,
\qquad
u=\frac{\tau g}{2(1-\delta)},
\tag{8}
\]

then

\[
H(g)\ge e_0+g(9-\varepsilon)d
+\eta N_{\mathrm B}-\frac{gS}{2N(1-\delta)}.
\tag{9}
\]

Both terms on the last line commute with the gauge action, and \(N_{\mathrm B}\) commutes with \(S\). Eigenvalue monotonicity for these semibounded forms therefore bounds the heat trace by the trace of the operator on the right. No operator-monotonicity assertion about the exponential is needed.

### Charge sum

Write

\[
\mathcal F=\bigoplus_\lambda V_\lambda\otimes A_\lambda,
\qquad
b_\lambda(t)=\operatorname{Tr}_{\operatorname{Hom}_G(V_\lambda,\mathcal H_{\mathrm B})}
 e^{-tN_{\mathrm B}}.
\]

In each fermion multiplicity space, log-trace convexity and spatial rotation symmetry give

\[
\operatorname{Tr}_{A_\lambda}e^{uS/N}
\le\operatorname{Tr}_{A_\lambda}e^{9uC_I/N},
\qquad C_I=\sum_aB_{Ia}^2.
\tag{10}
\]

The exact one-direction charge comparison retains the charge penalty:

\[
\operatorname{Tr}_{A_\lambda}e^{9uC_I/N}
\le d_\lambda e^{-9u c_\lambda/N}
\operatorname{Tr}_{A_0}e^{9uC_I/N}
=d_\lambda e^{-9u c_\lambda/N}\mathcal Z_0^+(36u/N).
\tag{11}
\]

Here \(c_\lambda=C_2(\lambda)\ge0\), and the last identity uses \(C_I=4C_+\) on singlets. The source factor \(36\) is retained exactly. Summing (11) against the paired boson multiplicities and then discarding the nonpositive charge exponent yields

\[
\begin{aligned}
\operatorname{Tr}_{\mathrm{phys}}
 e^{-tN_{\mathrm B}+uS/N}
&\le\mathcal Z_0^+(36u/N)
\sum_\lambda d_\lambda b_{\lambda^*}(t)\\
&=\mathcal Z_0^+(36u/N)(1-e^{-t})^{-9d}.
\end{aligned}
\tag{12}
\]

The last sum is the ordinary boson oscillator partition function, including every occupation and every charge. Thus no truncation to neutral fermions or to a bounded collection of charged sectors has entered the upper bound.

Define the normalized physical excess

\[
P_N(\tau,g)
=\frac1{N^2}
\left[\log\operatorname{Tr}_{\mathrm{phys}}e^{-\tau H(g)}
+\tau e_0-\log M_N\right].
\tag{13}
\]

The positive-source edge theorem gives a nondecreasing modulus \(\omega(a)\to0\) as \(a\downarrow0\), independent of rank, such that

\[
\frac1{N^2}\log\frac{\mathcal Z_0^+(a/N)}{M_N}
\le\frac{16}{15}(1-N^{-2})a+a\omega(a).
\tag{14}
\]

Combining (8)–(14) proves the finite-parameter upper bound

\[
\boxed{
\begin{aligned}
\frac{P_N(\tau,g)}{\tau g}
\le{}&\frac{51}{5}\frac d{N^2}
+\frac d{N^2}
\left[\varepsilon+\frac{96\delta}{5(1-\delta)}\right]\\
&+\frac{18}{1-\delta}
\omega\!\left(\frac{18\tau g}{1-\delta}\right)
+\frac{9d}{N^2\tau g}
\log\frac1{1-e^{-\tau\eta}}.
\end{aligned}
}
\tag{15}
\]

It is valid for every \(N\ge2\), \(\tau,g>0\), \(0<\delta<1\), and \(\varepsilon>0\) satisfying \(\eta>0\). In particular, the nonvacuum boson cost has not been omitted.

## Dressed-vacuum trial state

Set \(h=\sqrt g\), \(K(p)=\sum_Ap_Ab_A\), and

\[
U_h=e^{-ihK(p)},\qquad
\rho_{\mathrm v}=|\Omega_{\mathrm B}\rangle\langle\Omega_{\mathrm B}|
\otimes\frac{P_s}{M_N},\qquad
\rho_h=U_h^\dagger\rho_{\mathrm v}U_h.
\tag{16}
\]

The vacuum is a boson gauge singlet, \(P_s\) projects onto fermion singlets, and \(K\) is gauge invariant. Hence \(\rho_h\) is a physical density matrix. Its entropy is exactly \(\log M_N\).

The current row and carrier bounds used below are

\[
\sum_A b_A^2\le sI,\qquad s=240d,
\tag{17}
\]

\[
\left\|\sum_a t_a\otimes b_{Ia}\right\|,
\quad
\left\|\sum_a t_a^{\mathsf T}\otimes b_{Ia}\right\|
\le9\sqrt N,
\qquad
\left\|\sum_a\operatorname{ad}(t_a)\otimes b_{Ia}\right\|
\le18\sqrt N.
\tag{18}
\]

The first two bounds follow from the fundamental and antifundamental carrier inequalities for the two half currents. The last follows from their difference on \(\operatorname{End}\mathbb C^N\). Restriction to traceless color matrices preserves it. Conjugating all fermion entries by any one \(U_t(p)\) preserves these bounds.

### Quadratic and Yukawa energy

The exact displacement identity gives

\[
U_h(H_0+hF)U_h^\dagger
=H_0-\frac{h^2D}{2N}+R_h,
\tag{19}
\]

where \(D=[C,C^\dagger]\) in the oscillator convention of the displacement note. On the boson vacuum, \(\langle D\rangle_{\rho_{\mathrm v}}=\langle S\rangle_s\). The remainder estimate there is

\[
|\langle R_h\rangle_\rho|
\le|h|^3\left[
\frac43\sqrt{s\langle y^2\rangle_\rho
\langle\lambda(p)^4\rangle_\rho}
+4s\langle\lambda(p)\rangle_\rho\right],
\quad
\lambda(p)\le\frac2{\sqrt N}\sum_I\|p_I\|_{\mathrm{op}}.
\tag{20}
\]

In \(\rho_{\mathrm v}\), \(\langle y^2\rangle=9d/2\), and the momentum matrices are independent traceless Hermitian Gaussians with coordinate variance \(1/2\). The sphere-net bound in the quartic form note gives

\[
\mathbb E\|p_I\|_{\mathrm{op}}^4\le512N^2.
\tag{21}
\]

Equations (17), (20), and (21) consequently imply

\[
\boxed{
\operatorname{Tr}\rho_h(H_0+hF)
=e_0-\frac{h^2}{2N}\langle S\rangle_s
+O(|h|^3d),
}
\tag{22}
\]

with an absolute constant independent of rank.

### Quartic trial energy

This estimate uses only the free momentum Gaussian and the bounded current rows; it does not assume matrix-norm moments in an interacting Gibbs state.

Let \([t_a,t_b]=if_{abc}t_c\), and for \(I\ne J\) set

\[
Q_{IJc}=\sum_{a,b}f_{abc}y_I^a y_J^b,
\qquad
V=\frac1{4N}\sum_{I\ne J,c}Q_{IJc}^2.
\tag{23}
\]

The momentum vacuum wavefunction is \(\phi(p)=\pi^{-9d/4}e^{-|p|^2/2}\). For any unit fermion vector \(v\), a trial wavefunction is \(\phi(p)U_h^\dagger(p)v\). Acting with \(Q_{IJc}\) and using the product rule produces three terms: the free second derivative of \(\phi\), two terms with one derivative of \(U_h^\dagger\), and one term with two derivatives of \(U_h^\dagger\).

For \(U=e^{ihK(p)}\), Duhamel differentiation gives

\[
\partial_AU
=i\int_0^h e^{isK}b_Ae^{i(h-s)K}\,ds.
\tag{24}
\]

Thus the column norm of \((\partial_AU)_A\) is at most \(|h|\sqrt s\). At fixed momentum,

\[
\left\|
\left(\sum_{a,b}f_{abc}p_I^a\partial_{Jb}U\right)_c
\right\|_{\mathrm{col}}
\le2\|p_I\|_{\mathrm{op}}|h|\sqrt s.
\tag{25}
\]

The second derivative is a sum of the two ordered integrals containing \(b_{Ia}\) and \(b_{Jb}\). Each integration simplex has area \(h^2/2\). After contracting with \(f_{abc}\), use the last bound in (18) for the first current and the column bound \(\sqrt s\) for the second. Intermediate fermion unitaries have norm one. This proves

\[
\left\|
\left(\sum_{a,b}f_{abc}\partial_{Ia}\partial_{Jb}U\right)_c
\right\|_{\mathrm{col}}
\le18h^2\sqrt{Ns}.
\tag{26}
\]

Both orders satisfy the same bound; their two simplex areas together give the factor \(h^2\). In particular there is no generic bound by the square of the extensive many-body current norm.

Take the Hilbert-space norm after summing \((I,J,c)\), integrating against \(|\phi|^2\), and averaging \(v\) over the fermion singlet density. The free term has squared norm \(4N\cdot9d\). Equations (21), (25), and (26), with the fixed nine spatial flavors, bound the other two terms after division by \(2\sqrt N\) by \(C_1|h|\sqrt d\) and \(C_2h^2\sqrt d\). The triangle inequality therefore yields

\[
\boxed{
\sqrt{\operatorname{Tr}\rho_h V}
\le3\sqrt d+C_1|h|\sqrt d+C_2h^2\sqrt d.
}
\tag{27}
\]

The constants are independent of rank and of the fermion singlet vector. Thus, for \(|h|\le1\),

\[
\operatorname{Tr}\rho_h V\le9d+C|h|d.
\tag{28}
\]

All product-rule identities hold on Gaussian smooth vectors. The current derivatives are finite-dimensional bounded matrices at each fixed rank, and the displayed bounds make every required momentum integral finite, so the trial state lies in the Hamiltonian form domain.

### Variational lower bound

Combining (5), (22), and (28) gives

\[
\operatorname{Tr}\rho_h H(g)
\le e_0-\frac{51}{5}gd+Cg^{3/2}d,
\qquad0<g\le1.
\tag{29}
\]

The Gibbs variational principle, with entropy \(\log M_N\), proves the finite-parameter lower bound

\[
\boxed{
\frac{P_N(\tau,g)}{\tau g}
\ge\frac{51}{5}\frac d{N^2}-C\sqrt g\frac d{N^2}.
}
\tag{30}
\]

It is valid for every \(\tau>0\), \(N\ge2\), and \(0<g\le1\). The lower bound does not use a pointwise sign for any twisted fermion path integral.

## Physical large-mass choice

In (15), take

\[
g=m^{-3},\qquad\tau=\beta m,
\qquad\delta=\varepsilon=m^{-1/2}.
\tag{31}
\]

For all sufficiently large \(m\),

\[
\eta=m^{-1/2}-c_0m^{-5/2}\ge\frac12m^{-1/2}.
\]

For \(\beta\in[\beta_0,\beta_1]\subset(0,\infty)\), the terms beyond the leading value in (15) are bounded, uniformly in rank, by

\[
C m^{-1/2}
+C\omega(C_I m^{-2})
+C_I m^2 e^{-(\beta_0/2)\sqrt m}.
\tag{32}
\]

The lower error in (30) is at most \(Cm^{-3/2}\). Every quantity in (32) tends to zero. Since \(\tau g=\beta m^{-2}\), equations (15) and (30) prove (1).

The small auxiliary oscillator gap \(\eta\) is essential to the argument: it lets the Yukawa square completion approach its correct coefficient while keeping the entire boson occupation sum negligible on the physical large-mass curve. At fixed \(\tau\), that occupation cost would not vanish under the same choice; no fixed-\(\tau\) first-order theorem is inferred.

## Energy consequence

For each \(N,m\), \(\beta\mapsto\log Z_N(\beta,m)\) is differentiable and convex. Apply (1) on a slightly larger compact interval \(J\subset(0,\infty)\) containing \(I\) in its interior. Subtract its displayed affine function of \(\beta\), leaving a convex remainder bounded in absolute value by \(o_J(N^2m^{-2})\).

The derivative at any \(\beta\in I\) lies between the two secant slopes at a fixed distance smaller than \(\operatorname{dist}(I,\partial J)\). Therefore its derivative is \(o_I(N^2m^{-2})\), uniformly in rank. Using \(E_N=-\partial_\beta\log Z_N\) proves (2). This passage uses positivity of the actual physical Gibbs trace, not positivity of its holonomy integrand.

The estimate supplies an actual rank-uniform interacting large-mass anchor with its first nontrivial coefficient. It does not establish a positive-coupling planar pressure, regulator removal, or the low-temperature BFSS coefficient posed in the input.
