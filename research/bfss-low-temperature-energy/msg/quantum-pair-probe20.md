# Physical pair energy probe

This bounded scalar test does not narrow the existing rank-uniform energy interval. For one physical oscillator pair annihilator and its adjoint, the two energy–entropy-balance inequalities reduce, after eliminating their still-uncontrolled individual interaction work, to a lower bound on a pair fluctuation. The exact double-commutator calculation retains the quartic conditional curvature and the full Yukawa term. No factorization of multi-trace moments is used.

The complete [entry](../ENTRY.md), [problem](../input/problem.md), and [quantum-equilibrium proposal](quantum-equilibrium-probe20.md) were read. The established [thermal scaling](../work/thermal-scaling.md), [force moment](../work/quartic-response-force.md), and complete mixed-moment results are inputs. The scope is the scalar pair probe, its adjoint, and their optimal scalar centering, in the actual ordinary full-singlet Gibbs state. No broad hierarchy or BFSS rank-limit theorem is asserted.

The corrected sixteen-equation calculation and its complete scope pass the [focused root review](quantum-pair-review20.md). The review records the pre-freeze commutator correction and the distinction between scalar feasibility and a full physical moment problem.

## Physical pair

At the actual regulator frequency \(m\), write

\[
a_I^a=\sqrt{Nm/2}\,x_I^a+\frac{i}{\sqrt{2Nm}}p_I^a,
\qquad
B_I=\sum_a(a_I^a)^2,
\qquad Q_I=\sum_a a_I^{a*}a_I^a,
\qquad d=N^2-1.
\tag{1}
\]

Both \(B_I\) and \(B_I^*\) preserve singlets. With

\[
T_I=\frac{p_I^2}{2N},
\quad M_I=\frac{Nm^2x_I^2}{2},
\quad D_I=\frac12(x_I\cdot p_I+p_I\cdot x_I),
\]

the exact identities are

\[
B_I=\frac{M_I-T_I}{m}+iD_I,
\qquad
[B_I,B_I^*]=4Q_I+2d,
\qquad
Q_I=\frac{T_I+M_I}{m}-\frac d2.
\tag{2}
\]

Center the probe by \(A=B_I-b_I\), where \(b_I=\langle B_I\rangle\), and put

\[
x=\langle A^*A\rangle,
\qquad
\delta=\langle[B_I,B_I^*]\rangle
=\frac4m\langle T_I+M_I\rangle>0,
\qquad
\langle AA^*\rangle=x+\delta.
\tag{3}
\]

The centered fluctuation \(x\) is retained as an independent actual expectation. In particular it is not replaced by a single-trace moment or by a factorized expression. The established bounds give only \(x=O_{m,I}(N^4)\), not \(O(N^2)\). Specifically, the [weighted derivative bound](../work/quartic-response-force.md#physical-ward-identity) controls \(D_I^2\), radial moments control \(M_I^2\), and [Casimir control, equation (27c)](../work/interacting-rank-control.md#casimir-control) proves \(\langle T^2\rangle=O(N^4)\), hence \(\langle T_I^2\rangle=O(N^4)\), without squaring a form inequality. Equation (2) then gives the stated pair bound; centering only decreases \(\langle B_I^*B_I\rangle\).

## Retained interaction

For fixed flavor \(I\), define the positive real color matrix

\[
\mathsf A_I=-\sum_{J\ne I}L_J^2,
\qquad (L_J)_{ab}=f^{acb}x_J^c,
\]

and the operators

\[
\begin{aligned}
V_I&=\frac N2x_I^{\mathsf T}\mathsf A_Ix_I,
&T_{\mathsf A,I}&=\frac1{2N}p_I^{\mathsf T}\mathsf A_Ip_I,\\
F_I&=x_I^aJ_{Ia},
&J_{Ia}&=\partial_{x_I^a}F,
&D_{\mathsf A,I}&=\frac12(x_I^{\mathsf T}\mathsf A_Ip_I+p_I^{\mathsf T}\mathsf A_Ix_I).
\end{aligned}
\tag{4}
\]

The color coefficients \(\mathsf A_I\) are independent of \(X_I\); they remain operators of multiplication by the other eight matrices. The complete Hamiltonian contains \(V_I+F_I\) as its terms depending on \(X_I\), in addition to the oscillator part. One has \(\sum_I V_I=2V\), \(\sum_I F_I=F\), and \(T_{\mathsf A,I}\ge0\). This is an operator identity, not a positive conditional path measure.

The exact first commutator is

\[
[H,B_I]=-2mB_I-2V_I-F_I
-\frac{i}{m}D_{\mathsf A,I}
-\frac{i}{Nm}J_{Ia}p_I^a.
\tag{5}
\]

In particular the Yukawa momentum term is retained. Neither its expectation against \(B_I^*\) nor the quartic interaction work has a sign supplied by the present inputs.

Let

\[
c=\langle A^*[H,A]\rangle,
\qquad
c_+=\langle A[H,A^*]\rangle,
\qquad C=c+c_+.
\tag{6}
\]

These are real, and stationarity makes them unchanged by scalar centering. Their sum is the physical form double commutator \(C=\langle[B_I^*,[H,B_I]]\rangle\). Direct calculation gives

\[
\begin{aligned}
[B_I^*,[V_I,B_I]]
&=6V_I+\frac{2}{m^2}T_{\mathsf A,I}
-\frac{2i}{m}D_{\mathsf A,I},\\
[B_I^*,[F_I,B_I]]
&=2F_I-\frac{2i}{Nm}J_{Ia}p_I^a.
\end{aligned}
\tag{7}
\]

All operators multiplying the displayed factors of \(i\) are Hermitian. Taking the real expectation therefore proves

\[
\boxed{
C=2m\delta+6\langle V_I\rangle
+\frac2{m^2}\langle T_{\mathsf A,I}\rangle
+2\langle F_I\rangle.
}
\tag{8}
\]

The coefficients six and two in (7)–(8) are essential. An initial scratch calculation interchanged them by using the wrong sign in \([B_I^*,Q_I]\); root's independent commutator calculation corrected this before the present source was written. The correct identity is \([B_I^*,Q_I]=-2B_I^*\).

For a one-dimensional additional quadratic potential \(V_I=\omega^2x^2/2\), the oscillator at total frequency \(\Omega^2=m^2+\omega^2\) has \(\langle p^2\rangle=\Omega^2\langle x^2\rangle\). Substitution into (8) yields
\(C=(m^2+6\Omega^2+\Omega^4/m^2)\langle x^2\rangle\), which also follows directly by expressing \(B_I\) in the true-frequency ladder operators. This check concerns the scalar normalization only.

## Virial consequence

Use unnormalized first moments

\[
\tau=\langle T\rangle,
\quad v=\langle V\rangle,
\quad f=\langle F\rangle,
\quad\mu=\langle M\rangle,
\quad K_{\mathsf A}=\sum_I\langle T_{\mathsf A,I}\rangle\ge0.
\tag{9}
\]

The actual Gibbs state is spatially invariant. Thus each \(T_I,M_I,F_I\) has one ninth of its total expectation, while \(\langle V_I\rangle=2v/9\). The massive virial identity \(2\tau=4v+f+2\mu\) consequently turns (8) into

\[
\delta=\frac{4(\tau+\mu)}{9m},
\qquad
9C=8(\tau+\mu)+12v+2f+\frac2{m^2}K_{\mathsf A}
=12\tau+4\mu+4v+\frac2{m^2}K_{\mathsf A}.
\tag{10}
\]

In particular,

\[
\boxed{C\ge m\delta.}
\tag{11}
\]

This lower bound uses only virial and positivity of \(T,V,M,T_{\mathsf A,I}\); it introduces no new equilibrium restriction. The existing weighted kinetic estimate gives \(K_{\mathsf A}=O(N^3)\), while the first moments and \(\delta\) are \(O(N^2)\). No smaller weighted-kinetic bound is presumed.

## Exact scalar projection

The ordinary energy–entropy-balance inequality applied to \(A\) and \(A^*\) gives, with \(L=\log(1+\delta/x)\),

\[
-xL\le\beta c,
\qquad
(x+\delta)L\le\beta(C-c).
\tag{12}
\]

The actual Gibbs state has \(x>0\); the limiting interpretation at zero is incompatible with finite \(C\) and \(\delta>0\). Eliminating the unresolved individual work \(c\) is exact for these two scalar inequalities: their allowable interval for \(c\) is nonempty if and only if

\[
\boxed{
C\ge\frac\delta\beta\log(1+\delta/x)
\quad\Longleftrightarrow\quad
x\ge\frac\delta{e^{\beta C/\delta}-1}.
}
\tag{13}
\]

Thus the projected test gives a lower fluctuation bound. It does not upper-bound the occupation or energy. Scalar centering is already optimal in this class: any other shift increases \(x\) while leaving \(\delta,c,C\) unchanged, and decreases the right-hand side of the first form of (13). It also weakens each inequality in (12).

This has a concrete analytic feasibility check. For any first-moment tuple already allowed by the established conditions, and any nonnegative value of the retained curvature moment \(K_{\mathsf A}\), equation (11) permits

\[
x_* =\frac\delta{e^{\beta m}-1},
\qquad c_*=-mx_*.
\tag{14}
\]

Then \(L=\beta m\), the first inequality in (12) is an equality, and the second follows from \(C\ge m\delta\). The centered two-probe Gram data \(x_*,x_*+\delta\) are positive. Restoring the actual mean adds \(|b_I|^2\) to both uncentered second moments and preserves their difference. To identify that mean, thermal stationarity of the physical scalar multiplier \(x_I^2\), justified first with radial cutoffs, gives \(\langle D_I\rangle=0\) through \([H,x_I^2]=-2iD_I/N\). Thus \(b_I\) is real. Partial virial and spatial symmetry then give \(b_I=-(2v+f/2)/(9m)=O(N^2)\). Consequently the witness retains the known \(O(N^4)\) scale of the uncentered moments while \(x_*=O(N^2)\). No actual fluctuation is being set equal to \(x_*\); (14) only witnesses feasibility of the projected scalar constraints at the stated moment orders.

At the explicit test point \(m=\beta=1\), this witness is

\[
x_* =\frac\delta{e-1}\simeq0.581977\,\delta,
\qquad c_*=-x_*,
\qquad C\ge\delta.
\tag{15}
\]

The feasibility statement in (14)–(15) concerns only the projected scalar relaxation formed by (12), the exact sum (8), virial, positive first moments, and the available asymptotic moment orders. It is not feasibility of the full noncommutative moment matrix or of all identities not imposed in this relaxation. In particular, \(x_*=O(N^2)\) fitting the known \(O(N^4)\) allowance is a large-rank order statement, not a certificate for every finite-rank numerical moment bound. In this precise sense every fixed first-moment density in the prior admissible energy set remains allowed, and projecting this scalar test onto the existing energy interval leaves that interval unchanged. This does not construct a different BFSS Gibbs state or show that additional physical probe constraints could never help.

The individual work in (6) cannot be discarded to turn (12) into an oscillator occupation bound. Explicitly, (5) gives

\[
c=-2m\langle A^*B_I\rangle
+\left\langle A^*\left(
-2V_I-F_I-\frac i mD_{\mathsf A,I}
-\frac i{Nm}J_{Ia}p_I^a\right)\right\rangle,
\tag{16}
\]

where \(\langle A^*B_I\rangle=x\). The second term consists of the retained mixed and multi-trace correlations. Equations (8) and (13) control only the sum of the two works. No existing first-moment identity fixes their split tightly enough to improve an energy endpoint. Replacing the second term by zero, assigning it a sign without proof, or replacing \(x\) by a factorized value would change the calculation.

## Physical domain

The unbounded pair formulas can be obtained from bounded physical probes without using an unbounded trace commutator. Let \(P_L=\mathbf1_{[0,L]}(H)\) be the actual physical energy projection and use \(P_LAP_L\). It is finite rank and its commutator with \(H\) is bounded. Thus scalar energy–entropy balance applies exactly at each cutoff.

At fixed rank, the established scalar radial moments and [weighted first-derivative moments](../work/quartic-response-force.md#physical-ward-identity), together with the explicit graph estimate in [Casimir control, equation (27c)](../work/interacting-rank-control.md#casimir-control), make \(B_Iu_a\) and the right-hand side of (5) square integrable for every physical eigenvector, with finite Gibbs sums of their squared norms. For example the force-current part is bounded by the available \(R^6\)-weighted gradient moment and polynomial radial moments; the constant fermion-current part is bounded at each fixed rank by the kinetic moment. The graph estimate puts \(T u_a\) in \(L^2\); since the commuting nonnegative momentum multipliers obey \(T_I^2\le T^2\), it also controls \(T_Iu_a\). All claims here are finiteness statements, not improved rank estimates.

Consequently the physical matrix elements satisfy \([H,B_I]_{ab}=(E_a-E_b)(B_I)_{ab}\), and Cauchy–Schwarz makes
\(\sum_{a,b}p_b|E_a-E_b||(B_I)_{ab}|^2\) finite. This justifies passage of the centered second moments and the works in (12) to the limit of the physical spectral truncations. The double-commutator calculation (7) is likewise a finite form expectation; its imaginary part vanishes because (6) is real. No componentwise charged thermal trace is used.

## Outcome

The probe produces a valid lower bound on an actual centered pair fluctuation and an exact interaction double commutator. It yields no certified narrower rank-uniform energy interval at \(m=\beta=1\), or at general fixed positive \(m,\beta\), from the present retained information. Its precise missing input is an upper control on the individual interaction work in (16), together with fluctuation information strong enough to survive the projection onto energy. That input is not supplied by virial, by the known moment exponents, or by the pair commutator.

This bounded probe therefore stops here, as requested. No expanded moment hierarchy, planar factorization, rank-limit claim, or regulator/coefficient conclusion follows.
