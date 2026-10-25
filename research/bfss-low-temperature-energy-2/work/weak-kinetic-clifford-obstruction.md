# Frozen weak kinetic extraction from a shared Clifford square

This note analyzes a new proposed comparison, rather than reviewing the full frozen heat argument: can one retain an independent weak Laplacian while also retaining nearly all of a gapped fast Dirac square? The answer is an exact phase-space angle criterion. A fast gap and momentum ellipticity alone do not imply that criterion. The stronger small-fast-column property of the selected graph does control the purely kinetic part, even if its weak columns are arbitrarily large; the remaining magnetic and affine terms require separate information.

The conclusion concerns extraction of an independent weak Laplacian. It does not obstruct the full partial affine-square heat method, which retains all columns together and does not make this comparison.

## Exact centered criterion

Let the real Majorana operators obey

\[
\{\theta_a,\theta_b\}=\delta_{ab},
\]

and put

\[
Q=\theta^T(A_fp_f+A_wp_w+B_fq_f+c),
\qquad
Q_f=\theta^T(A_fp_f+B_fq_f+c).
\]

All coefficient matrices and the vector \(c\) are constant. There are \(d_f\) fast canonical pairs, \(d_w\) weak coordinates, and \(2s\) Majorana rows. Work first on full Euclidean space with the full Clifford module. Assume

\[
C_f=(A_f\ B_f),\qquad
G=C_f^TC_f>0,
\qquad
P=C_fG^{-1}C_f^T.
\tag{1}
\]

Thus \(P\) is the orthogonal projection onto the fast phase-space column space. In particular \(s\ge d_f\). Write

\[
M_w=A_w^TA_w,
\qquad
H_\delta=M_w-2c_0I-\delta^{-1}A_w^TPA_w,
\tag{2}
\]

where \(0<\delta<1\) and \(c_0>0\).

**Centered extraction criterion.** If \(c=0\), then

\[
Q^2\ge c_0|p_w|^2+(1-\delta)Q_f^2
\quad\Longleftrightarrow\quad
H_\delta\ge0.
\tag{3}
\]

If \(H_\delta\) has a negative direction, adding any finite scalar error to the right side cannot repair the inequality on full space.

To prove this, let \(\xi=(p_f,q_f)\) and let \(S\) denote the constant fermion term of the fast square. Then

\[
Q_f^2=\frac12\xi^TG\xi+S
\quad(c=0),
\]

while the mixed anticommutator is scalar:

\[
Q^2-Q_f^2
=\frac12p_w^TM_wp_w
+p_w^TA_w^TC_f\xi.
\tag{4}
\]

There is no extra fermion term involving \(p_w\), because all weak momenta commute with the fast variables and the coefficients are constant. In the weak Fourier fiber \(p_w=k\), completion of the fast square gives

\[
\begin{aligned}
Q^2-(1-\delta)Q_f^2-c_0|k|^2
={}&\frac\delta2
\left(\xi+\delta^{-1}G^{-1}C_f^TA_wk\right)^T
G
\left(\xi+\delta^{-1}G^{-1}C_f^TA_wk\right)
+\delta S
+\frac12k^TH_\delta k.
\end{aligned}
\tag{5}
\]

A Weyl displacement implements every constant shift of \(\xi\). The centered fast supersymmetric oscillator has ground energy zero: its positive bosonic symplectic frequencies coincide with the nonzero Clifford frequencies, including in the rectangular case; see [the frozen rectangular lemma](rectangular-frozen-soft-domain.md). Therefore the infimum of the fiber spectrum in (5) is exactly

\[
\frac12k^TH_\delta k.
\tag{6}
\]

This proves both assertions, not merely a principal-symbol necessary condition. It also shows that the desired additive bound \(E\lesssim N^2\) cannot follow just from having \(d_w\ll N^2\): a single negative direction makes every finite \(E\) fail.

For isometric combined momentum columns, \(M_w=I\) and \(A_f^TA_w=0\). Criterion (3) becomes

\[
\|PA_w\|_{\mathrm{op}}^2
\le\delta(1-2c_0).
\tag{7}
\]

For general \(M_w\ge I\), the sufficient normalized-angle condition

\[
\left\|PA_wM_w^{-1/2}\right\|_{\mathrm{op}}^2
\le\delta(1-2c_0)
\tag{8}
\]

implies (3) when \(0<c_0<1/2\). A lower bound on the fast oscillator frequencies by itself gives neither (7) nor (8).

## Magnetic counterexample and its small-mixing form

One fast coordinate and one weak coordinate suffice. Take

\[
A_f=e_1,\qquad A_w=e_2,\qquad B_f=\omega e_2,
\qquad c=0,
\qquad\omega>0.
\]

Then the momentum columns are isometric, the fast frequency is \(\omega\), and

\[
Q=\theta_1p_x+\theta_2(p_y+\omega x),
\qquad
Q_f=\theta_1p_x+\theta_2\omega x.
\tag{9}
\]

For \(p_y=k\), the translated fast supersymmetric ground centered at \(x=-k/\omega\) satisfies

\[
\langle Q^2\rangle=0,
\qquad
\langle Q_f^2\rangle=\frac{k^2}{2}.
\tag{10}
\]

Consequently any proposed inequality with an additive error \(E\) requires

\[
E\ge\left(c_0+\frac{1-\delta}{2}\right)k^2.
\tag{11}
\]

This is the supersymmetric Landau example. It violates every finite-error version of the desired extraction, although the original square is nonnegative and the fast oscillator is gapped.

A quantitative small-mixing variant uses four Majorana rows, one unused, and

\[
A_f=e_1,\qquad A_w=e_2,\qquad
B_f=\varepsilon e_2+\omega e_3,
\qquad
\Omega^2=\omega^2+\varepsilon^2.
\]

Here (3) is exactly

\[
\delta(1-2c_0)
\ge\frac{\varepsilon^2}{\omega^2+\varepsilon^2}.
\tag{12}
\]

If (12) holds, the extraction has \(E=0\). If it fails, no finite error works on full space. Thus a small magnetic perturbation is compatible with extraction when the retained fraction is chosen with \(\delta\) at least of the order of the squared relative mixing; one cannot take \(\delta\) independently to zero.

## What the selected graph does and does not control

First, the condition \(A^TA\ge I\) alone is insufficient even on arbitrarily small fixed cells. Set

\[
A_f=e_1+Le_3,
\qquad
A_w=e_2+Le_3,
\qquad
B_f=\omega e_4.
\tag{13}
\]

Then

\[
A^TA=I+L^2
\begin{pmatrix}1&1\\1&1\end{pmatrix}\ge I,
\]

and \(C_f\) has a positive fast frequency. The momentum quadratic form in
\(Q^2-(1-\delta)Q_f^2-c_0p_y^2\) has matrix

\[
\frac12
\begin{pmatrix}
\delta(1+L^2)&L^2\\
L^2&1+L^2-2c_0
\end{pmatrix}.
\tag{14}
\]

For \(0<c_0<1/2\), it is indefinite if

\[
\delta<
\frac{L^4}{(1+L^2)(1+L^2-2c_0)},
\tag{15}
\]

whose right side tends to one. Choose any nonzero smooth compactly supported scalar amplitude inside a prescribed fast/weak cell and multiply it by \(e^{it(ux+vy)}\), with \((u,v)\) a negative direction of (14). The expectation of the difference is a negative multiple of \(t^2\), plus lower-order terms. It tends to minus infinity. Neither a bounded fast domain nor a tiny fixed weak mesh removes this purely kinetic obstruction.

**Scope of (13).** The actual selected graph has the stronger property that its fast columns are close to the identity, schematically \(\|T_h-I\|\le C\epsilon\), while \(T_w\) may be large. Example (13) violates that additional hypothesis. It disproves an inference from ellipticity alone; it is not a counterexample to the actual small-fast-column estimate.

Indeed, replace (13) by

\[
A_f=e_1+\epsilon e_3,
\qquad
A_w=e_2+Le_3,
\qquad
B_f=\omega e_4.
\tag{16}
\]

The exact criterion now is

\[
\delta\ge
\frac{\epsilon^2L^2}
{(1+\epsilon^2)(1+L^2-2c_0)}.
\tag{17}
\]

The right side tends to \(\epsilon^2/(1+\epsilon^2)\) as \(L\to\infty\), and is bounded above by that value when \(0<c_0<1/2\). A choice \(\delta\ge\epsilon^2/(1+\epsilon^2)\) therefore works uniformly in the unrestricted weak-column size \(L\).

The same fact holds for a block graph. Suppose

\[
A_f=\begin{pmatrix}I_f\\0\\S_f\end{pmatrix},
\qquad
A_w=\begin{pmatrix}0\\I_w\\S_w\end{pmatrix},
\qquad
\|S_f\|_{\mathrm{op}}\le\epsilon,
\tag{18}
\]

with no bound on \(S_w\). If \(P_f\) is the projection onto \(\operatorname{Ran}A_f\), then

\[
\begin{aligned}
A_w^TP_fA_w
&=S_w^TS_f(I+S_f^TS_f)^{-1}S_f^TS_w\\
&\le\frac{\epsilon^2}{1+\epsilon^2}S_w^TS_w.
\end{aligned}
\tag{19}
\]

Since \(M_w=I+S_w^TS_w\), the choice
\(\delta\ge\epsilon^2/(1+\epsilon^2)\) implies

\[
M_w-2c_0I-\delta^{-1}A_w^TP_fA_w
\ge(1-2c_0)I.
\tag{20}
\]

Thus the purely kinetic cross term has a uniform positive budget. This calculation supports a width-dependent retained fraction under the actual stronger graph estimate.

The magnetic term is the additional part of the phase-space projection. Put

\[
U=(I-P_f)B_f.
\]

Under (1), \(U\) has full column rank and

\[
P=P_f+P_U,
\qquad
P_U=U(U^TU)^{-1}U^T.
\tag{21}
\]

The term still to control is therefore precisely

\[
\delta^{-1}A_w^TP_UA_w.
\tag{22}
\]

Bounds on the fast graph columns alone do not estimate (22). Nor does the small number of rows outside a selected Clifford subspace: rank one already realizes (9). At an exactly commuting background with disjoint color row spaces, the fast and weak columns can be orthogonal and (22) vanishes. A perturbative continuation requires quantitative control of the angle in (22), in the weak metric, not just the absolute fast gap or the rank of the perturbation.

For example, with isometric momentum columns, let a subspace \(E\) contain \(\operatorname{Ran}A_f\), let \(A_w\) have orthonormal columns in \(E^\perp\), and suppose

\[
\sigma_{\min}(P_EU)\ge\rho>0,
\qquad
\|P_{E^\perp}U\|_{\mathrm{op}}\le\eta\rho.
\tag{23}
\]

Then \(\|P_UA_w\|_{\mathrm{op}}\le\eta\), so \(\eta^2\le\delta(1-2c_0)\) is sufficient. This gives a direct small-background mechanism, provided the required leakage is small relative to the selected fast coercivity. An unrestricted buffer cannot be ignored if it contributes to that leakage.

## Exact affine correction

The centered criterion also identifies a separate obstruction from an arbitrary affine background. Let

\[
c_\perp=(I-P)c,
\qquad
d=A_w^Tc_\perp.
\tag{24}
\]

First shift the fast phase-space center by \(G^{-1}C_f^Tc\), and then use the displacement in (5). The exact fiber spectral infimum of
\(Q^2-(1-\delta)Q_f^2-c_0|p_w|^2\) becomes

\[
\frac12k^TH_\delta k+d^Tk+\frac\delta2|c_\perp|^2.
\tag{25}
\]

Consequently a finite error exists exactly when

\[
H_\delta\ge0,
\qquad
d\in\operatorname{Ran}H_\delta.
\tag{26}
\]

Under (26), its optimal nonnegative value is

\[
E_{\min}=
\max\left\{0,
\frac12d^TH_\delta^\dagger d
-\frac\delta2|c_\perp|^2
\right\}.
\tag{27}
\]

Here \(H_\delta^\dagger\) is the Moore–Penrose inverse. A bound \(E\lesssim N^2\) therefore needs a bound on this explicit expression, unless a structural orthogonality makes \(d=0\).

For a simple obstruction with zero magnetic mixing, take

\[
A_f=e_1,\qquad B_f=\omega e_2,
\qquad A_w=e_3,\qquad c=Me_3.
\tag{28}
\]

Writing \(H_f\) for the centered fast supersymmetric oscillator,

\[
Q_f^2=H_f+\frac{M^2}{2},
\qquad
Q^2=H_f+\frac{(p_y+M)^2}{2}.
\tag{29}
\]

A fast ground and \(p_y=-M\) force

\[
E\ge\left(c_0+\frac{1-\delta}{2}\right)M^2.
\tag{30}
\]

This does not contradict the affine full-space heat estimate: translating the total weak momentum can remove \(M\) there, whereas the present comparison retains the unshifted weak Laplacian and also retains part of \(Q_f^2\).

## Local domain qualification

The centered negative-angle obstruction persists on any fixed bounded weak domain when the fast domain remains full space. Multiply the translated fast ground used in (5) by \(e^{ik\cdot y}\chi(y)\), with real \(\chi\) compactly supported in the weak domain. The weak localization adds a fixed derivative cost, independent of \(|k|\), and cannot offset a negative quadratic term as \(|k|\to\infty\).

When both domains are bounded, the magnetic example needs a scale qualification. In (9), choose a fixed interior fast point \(x_0\ne0\), a symmetric cutoff of the oscillator Gaussian centered at \(x_0\), and the weak factor

\[
e^{-i\omega x_0y}\chi_h(y),
\qquad
\|\chi_h\|_2=1,
\qquad
\|\chi_h'\|_2^2\asymp h^{-2}.
\]

Let \(\varepsilon_{\mathrm{cut}}\) be the energy of the cut off translated fast ground; at fixed positive distance from the fast boundary it decays exponentially in \(\omega\), up to polynomial factors. Direct substitution gives

\[
\begin{aligned}
\left\langle
Q^2-(1-\delta)Q_f^2-c_0p_y^2
\right\rangle
={}&\delta\varepsilon_{\mathrm{cut}}
+\left(\frac12-c_0\right)\|\chi_h'\|_2^2\\
&-\left(c_0+\frac{1-\delta}{2}\right)\omega^2x_0^2.
\end{aligned}
\tag{31}
\]

Thus \(E\) must pay order \(\omega^2x_0^2\) when \(\omega|x_0|\gg h^{-1}\). Extremely small Dirichlet weak cells can instead supply a large positive kinetic cost and mask this magnetic counterexample. That is a domain-dependent use of the \(h^{-2}\) scale; it is not the uniform algebraic extraction ruled out above. In contrast, the mixed-derivative example (13) remains unbounded below on every fixed cell because its negative direction is a principal kinetic direction.

The exact criterion and the small-fast-graph estimate are complete frozen calculations. Whether the actual selected BFSS coefficients control (22) and (27), or whether a different local comparison uses the weak-cell scale within the required total budget, is not asserted here. The full partial affine-square heat route avoids the independent-weak-Laplacian extraction and remains outside the scope of these obstructions.
