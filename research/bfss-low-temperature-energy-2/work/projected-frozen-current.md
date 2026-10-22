# Projected frozen supercurrent

The inverse-gap bound for the frozen supercharge current survives the exact joint residual Cartan projection. The projection changes the current: a charge-angular term must be retained. After including it, a pointwise inequality in every torus angle proves the bound without factorizing the projected trace.

For the frozen transverse system at \(X_1=D\), with eight transverse Cartan matrices, the result is

\[
0\le
\langle J_{\mathrm{fast}}\rangle_{T,D}-4(N-1)
\le8s\sum_{i<j}\frac1{(\lambda_i-\lambda_j)^2+s}.
\tag{1}
\]

Here \(s=m^2>0\), the trace is the ordinary trace on the residual-torus singlet fast space, and the current is the normalized spinor average of the quadratic fast supercharge currents. The Cartan contribution is exactly \(4(N-1)\), independent of temperature.

Averaging (1) under the actual BFSS \(X_1\) marginal gives a surrogate whose signed current difference divided by \(s\) has a rank-uniform integrable envelope. No equality between that surrogate and the full interacting current is asserted. The [current entropy comparison](current-entropy-transfer.md) records a precise proposed bridge and its remaining hypotheses.

The [entry](../ENTRY.md) and current [status](../output/status.md) were read in full. This note extends the explicitly quadratic model in [supercharge mass response](supercharge-mass-response.md) and [frozen mass response](frozen-mass-response.md); it does not re-audit the accepted input papers.

## One charged oscillator pair

Rescale the physical oscillator coordinate by \(\sqrt N\) so that its kinetic mass is one. A basic charged block has two real bosonic coordinates \(x_1,x_2\), momenta \(p_1,p_2\), and four Majoranas \(\chi_1,\chi_2,\eta_1,\eta_2\), with

\[
\{\chi_a,\chi_b\}=\{\eta_a,\eta_b\}=\delta_{ab},
\qquad \{\chi_a,\eta_b\}=0.
\]

For \(r\ge0\), define

\[
\begin{aligned}
Q&=\sum_{a=1}^2(p_a\chi_a+r x_a\eta_a),&
C&=\sum_{a=1}^2x_a\chi_a,\\
H_s&=\frac12\left(p^2+(r^2+s)|x|^2\right)
-ir\sum_{a=1}^2\chi_a\eta_a,&
J&=i[Q,C].
\end{aligned}
\tag{2}
\]

Then \(Q^2=H_s-s|x|^2/2\), \(C^2=|x|^2/2\), and the rotation charge is

\[
G=L_b+L_f,\quad
L_b=x_1p_2-x_2p_1,\quad
L_f=-i(\chi_1\chi_2+\eta_1\eta_2).
\tag{3}
\]

Both \(Q\) and \(C\) commute with \(G\). A physical frozen root consists of eight such blocks, giving sixteen real bosons and sixteen complex fermion modes.

For the connection to the spinor-averaged current, first rotate the sixteen supercharge indices by a real orthogonal matrix \(S\) such that every diagonal entry of \(S\Gamma^1S^{\mathsf T}\) vanishes. Such a basis is obtained by taking equal sums and differences of the \(+1\) and \(-1\) eigenvectors of \(\Gamma^1\). The sum \(\sum_\alpha i[Q_\alpha,C_\alpha]\) is invariant under this simultaneous rotation of \(Q,C\). For a fixed rotated index, the eight rows \(S\Gamma^j\), \(j=2,\ldots,9\), and the eight rows \(S\Gamma^{1j}\) are mutually orthonormal: within each set this follows from the Clifford relation, and the cross products have diagonal part proportional to \(S\Gamma^1S^{\mathsf T}\), while their three-gamma part is antisymmetric. They therefore give independent canonical \(\chi,\eta\) variables. The root-color complex structure is absorbed into \(\eta\), preserving the residual charge.

This balanced basis is useful before projection. In a \(\Gamma^1\)-chirality basis, an individual frozen supercharge instead has a square of the form \(H_0\pm rG\); deleting that Gauss term before projection would be incorrect. It vanishes on the residual singlet space, or its diagonal coefficient vanishes in the balanced basis used here. The averaged-current calculation is unchanged.

Write

\[
\Omega=\sqrt{r^2+s},\quad x=\beta\Omega,\quad
y=\beta r,\quad q=r/\Omega,\quad c=\cos\theta.
\tag{4}
\]

The twisted bosonic and fermionic traces are

\[
z_b(\theta)=\frac1{2(\cosh x-c)},\qquad
z_f(\theta)=2(\cosh y+c),
\tag{5}
\]

so their product is

\[
z(\theta)=\frac{\cosh y+c}{\cosh x-c}\ge0.
\tag{6}
\]

These are twisted ordinary traces, not supertraces. The denominator is strictly positive at \(s>0,\beta>0\); the numerator may vanish only at \(r=0,c=-1\).

## Current with its angular term

Expanding the current in (2) gives

\[
J=1-2iL_b\chi_1\chi_2
+2ir\sum_{a,b}x_ax_b\eta_a\chi_b.
\tag{7}
\]

The first term is the contact term for two real coordinates. The second must not be discarded after charge projection.

At a fixed angle, the bosonic and fermionic traces still factor. Rotational invariance gives \(\langle x_ax_b\rangle_\theta=a_\theta\delta_{ab}\), while the symmetry exchanging the two Majorana species gives \(\langle\chi_1\chi_2\rangle_\theta=i\langle L_f\rangle_\theta/2\). Differentiating (5) yields

\[
\begin{aligned}
a_\theta&=\frac{\sinh x}{2\Omega(\cosh x-c)},\\
\langle L_b\rangle_\theta&=\frac{i\sin\theta}{\cosh x-c},&
\langle L_f\rangle_\theta&=\frac{i\sin\theta}{\cosh y+c},\\
\langle H_f\rangle_\theta&=-\frac{r\sinh y}{\cosh y+c}.
\end{aligned}
\tag{8}
\]

Consequently the exact twisted current is

\[
\boxed{
j_\theta
=1-\frac{\sin^2\theta+q\sinh x\sinh y}
{(\cosh x-c)(\cosh y+c)}.
}
\tag{9}
\]

The \(\sin^2\theta\) term is the product \(\langle L_b\rangle_\theta\langle L_f\rangle_\theta\). Omitting it would destroy the supersymmetric cancellation at \(s=0\). Although the twisted state need not be positive, the scalar expression (9) obeys a pointwise positive bound.

## Pointwise angle inequality

For all \(\theta\), \(r\ge0\), \(s>0\), and \(\beta>0\),

\[
\boxed{0\le j_\theta\le1-q^2=\frac{s}{r^2+s}.}
\tag{10}
\]

At the zero-weight point \(r=0,c=-1\), use the unnormalized product \(z(\theta)j_\theta\), which extends continuously. The normalized ratio need not have a joint limit as \(r\to0\) and \(c\to-1\); any value in \([0,1]\) can be assigned at that zero-weight point without affecting the trace or bound.

To prove (10), put \(A=\cosh x\), \(B=\cosh y\), and \(\mathscr D(c)=(A-c)(B+c)\). The numerator of \(j_\theta\) is

\[
\mathscr N(c)=AB-1+c(A-B)-q\sinh x\sinh y.
\tag{11}
\]

Because \(0\le y=qx\le x\), \(A-B\ge0\). Thus the minimum of this linear function on \([-1,1]\) is

\[
\mathscr N(-1)
=(A+1)(B-1)-q\sinh x\sinh y\ge0.
\tag{12}
\]

The last inequality is equivalent, when \(y>0\), to
\(\tanh(y/2)\ge q\tanh(x/2)\), which follows from concavity of \(\tanh\) and its value zero at the origin. Its limiting case \(y=0\) is immediate.

For the upper bound, define the remainder

\[
\mathscr R(c)
=(1-q^2)\mathscr D(c)-\mathscr N(c)
=1-c^2+q\sinh x\sinh y-q^2\mathscr D(c).
\tag{13}
\]

It is concave in \(c\), since its quadratic coefficient is \(-(1-q^2)\). It is enough to check the endpoints. At \(c=1\), positivity again follows from
\(\tanh(y/2)\ge q\tanh(x/2)\). At \(c=-1\), it follows from
\(\tanh(x/2)\ge q\tanh(y/2)\), which uses monotonicity and \(q\le1\). Hence \(\mathscr R(c)\ge0\) throughout the interval, proving (10).

For \(r=0,c\ne-1\), (9) reduces to

\[
j_\theta=\frac{\cosh x-1}{\cosh x-\cos\theta}.
\tag{14}
\]

Thus a charged collision block after projection is not the same as a neutral free Cartan coordinate. The bound (10) still holds; the neutral Cartan current below is a separate exact constant.

## Joint Cartan projection

For every positive root \(e=(i,j)\), put \(r_e=|\lambda_i-\lambda_j|\), \(\Omega_e=\sqrt{r_e^2+s}\), and \(\theta_e=\theta_i-\theta_j\). In a fixed torus-angle insertion, different charged blocks have independent even quadratic Hamiltonians. Cross-current expectations between different blocks vanish because they contain an odd fermion operator in each separate block. This remains true before the torus integral.

Therefore the twisted normalized current of the charged sector is \(\sum_e8j_{\theta_e}(r_e)\), and the joint torus weight is the nonnegative function

\[
\prod_{e>0}
\left[
\frac{\cosh(\beta r_e)+\cos\theta_e}
{\cosh(\beta\Omega_e)-\cos\theta_e}
\right]^8.
\tag{15}
\]

The torus angles are coupled: the projected trace is not a product of individually projected root traces. Nevertheless, integrating a pointwise bound against the positive weight (15) preserves it. Equation (10) yields

\[
0\le\langle J_{\rm charged}\rangle_T
\le8\sum_{e>0}\frac{s}{r_e^2+s}.
\tag{16}
\]

There are \(8(N-1)\) neutral real Cartan coordinates in the frozen transverse model. Their fermion trace is maximally mixed and charge neutral, so the angular-current terms vanish and their total current is exactly \(4(N-1)\). Adding them proves (1).

This is the exact stabilizer projection at a frozen diagonal background. It is not a projection of the entire interacting Hamiltonian onto an independent fast tensor factor. The full \(SU(N)\) gauge constraint also acts on the slow diagonalization and its kinetic connections; those structures are absent from this auxiliary model.

## Actual-marginal surrogate

Let \(\rho_{N,\beta,s}\) be the actual full-singlet BFSS Gibbs state. Define the gauge-invariant scalar surrogate

\[
j_N^{\rm fr}(\beta,s)
=\frac1{N^2}
\left\langle
\langle J_{\rm fast}\rangle_{T,X_1;\beta,s}
\right\rangle_{\rho_{N,\beta,s}}.
\tag{17}
\]

The inner expectation is the exact projected frozen trace just proved; the outer expectation uses the actual \(X_1\) marginal. The crowding theorem applies directly to this outer state. From (1),

\[
0\le j_N^{\rm fr}(\beta,s)-\frac{4(N-1)}{N^2}
\le16\sqrt3\,\sqrt s
\sqrt{\frac{\langle T_1\rangle_{\beta,s}}{N^2}}.
\tag{18}
\]

The Cartan term is independent of both the background and temperature. It cancels exactly in a signed temperature difference. For \(\beta,\beta_*\) in a compact positive interval,

\[
\begin{aligned}
\frac{|j_N^{\rm fr}(\beta,s)-j_N^{\rm fr}(\beta_*,s)|}{s}
\le16\sqrt3\,s^{-1/2}
\left[
\sqrt{\frac{\langle T_1\rangle_{\beta,s}}{N^2}}
+\sqrt{\frac{\langle T_1\rangle_{\beta_*,s}}{N^2}}
\right].
\end{aligned}
\tag{19}
\]

The established thermal kinetic estimate bounds this by
\(C_I s^{-3/4}[1+\log(1/s)]^{1/4}\) for small \(s\), uniformly in rank. This is integrable at zero. There is no residual \(1/(Ns)\) term in (19), because the soft Cartan current was canceled before taking absolute values.

The full BFSS current \(j_N\) contains the slow, angular, and cubic interaction terms retained in the supercharge reduction. Equation (17) has not been identified with it. The remaining bridge is therefore a signed bound on

\[
\frac{
[j_N-j_N^{\rm fr}](\beta,s)
-[j_N-j_N^{\rm fr}](\beta_*,s)
}{s}.
\tag{20}
\]

The companion entropy comparison gives an exact conditional-state inequality and a same-Hilbert-space tilted interaction identity for pursuing (20). Ordinary extensive entropy or pressure control does not by itself supply the vanishing current defect needed here.
