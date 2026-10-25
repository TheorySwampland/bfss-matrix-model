# Gauss connection curvature

The intrinsic Gauss cubic determines a bounded covariant slow kinetic correction. Its connection square and its remaining zero-order derivative term both cost \(C n\Delta/(Ng^2)\). When that connection is retained with the longitudinal Yukawa correction, the resulting covariant slow model compares directly with the complete slow Hamiltonian, preserving its kinetic and Yukawa terms together.

This is an exact algebraic and local form result for the displayed covariant model. Identifying its connection with all terms of the actual moving physical slice remains a separate step. The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The inputs are [longitudinal Gauss Yukawa](longitudinal-gauss-yukawa.md), [intrinsic Gauss cubic norm](intrinsic-gauss-cubic-norm.md), and [contracted offblock current row](contracted-offblock-current-row.md). These deductions have not undergone independent review.

## Intrinsic data

Use a fixed rank-\(n\) partition with block-diagonal color space \(\mathfrak h\), offblock space \(\mathfrak m\), and \(\Delta=\dim\mathfrak m\). The inherited ambient coupling is \(N\ge n\). Let \(b\in\mathfrak h^9\) vary in an open region where

\[
G=\mathcal G_b,\qquad I=G^*G\succeq g^2I_{\mathfrak m},
\qquad T=GI^{-1},
\qquad P=GI^{-1}G^*,
\tag{1}
\]

with a uniform \(g>0\). The map \(G\) uses the bracket convention of the longitudinal identity. Changing the common bracket sign changes the corresponding cubic sign but none of the estimates below.

For fixed spinor index \(\alpha\), write \(k_\alpha\) for the kinetic Clifford coefficient isometry from spatial-color vectors to the original Majorana coefficient space. The cubic can equivalently be written

\[
S_\alpha(b)
=-\frac1{\sqrt N}\operatorname{gr}_3
\sum_{a\in\mathfrak m}
\psi(k_\alpha Te_a)\,G_F(e_a).
\tag{2}
\]

Here \(\operatorname{gr}_j\) denotes the homogeneous degree-\(j\) Clifford part. Equation (2) is precisely the symmetrized definition: its linear contraction is removed. The known cubic bound is

\[
\boxed{
\sup_\alpha\|S_\alpha(b)\|^2
\le C_S\frac{n\Delta}{Ng^2}.
}
\tag{3}
\]

All coefficients act on the full inherited rank-\(n\) fermion module. Let \(\mu=(I,h)\), \(h\in\mathfrak h\), index an orthonormal slow-coordinate basis, and put

\[
t_{\alpha\mu}=\psi(k_\alpha e_\mu),
\quad Q_{{\rm kin},s,\alpha}
=N^{-1/2}\sum_\mu t_{\alpha\mu}p_\mu,
\quad
B_\mu=\frac1{16}\sum_\alpha\{t_{\alpha\mu},S_\alpha\}.
\tag{4}
\]

The \(B_\mu\) are Hermitian quadratic fermion multipliers.

## Clifford derivative row

For any odd homogeneous Clifford polynomial \(S\) of degree three, with \(\{\psi_a,\psi_b\}=\delta_{ab}\),

\[
\boxed{
\sum_a\{\psi_a,S\}^{\dagger}\{\psi_a,S\}
\preceq18\|S\|^2I.
}
\tag{5}
\]

To prove this, adjoin an independent Majorana copy \(\chi\) and rotate every pair through the same angle:
\(\psi_a\mapsto\cos\theta\,\psi_a+\sin\theta\,\chi_a\).
The rotation is implemented unitarily. The resulting polynomial \(S(\theta)\) has Fourier frequencies in \([-3,3]\), has constant norm \(\|S\|\), and therefore obeys \(\|S'(0)\|\le3\|S\|\) by the operator-valued trigonometric Bernstein estimate used in [cubic primitive norm](cubic-primitive-norm.md#yukawa-derivative). Its derivative is

\[
S'(0)=\sum_a\chi_a\{\psi_a,S\}.
\]

The derivatives \(\{\psi_a,S\}\) are even and commute with the new copy. Taking the normalized trace over that copy in \(S'(0)^\dagger S'(0)\) gives half the sum in (5), proving the bound.

For each \(\alpha\), the vectors defining \(t_{\alpha\mu}\) form an orthonormal subset of the full Majorana coefficient space. Complete this subset, apply (5), and then use the operator convexity of the square in the average (4). This proves

\[
\boxed{
\sum_\mu B_\mu^2
\preceq18C_S\frac{n\Delta}{Ng^2}I.
}
\tag{6}
\]

No factor equal to the slow coordinate dimension appears.

## Exact first-order separation

On compact smooth slow spinors, ordinary differentiation gives

\[
\boxed{
\frac1{16}\sum_\alpha
\{Q_{{\rm kin},s,\alpha},S_\alpha\}
=\frac1{2\sqrt N}\sum_\mu\{B_\mu,p_\mu\}
+R_0,
}
\tag{7}
\]

where the remaining Hermitian multiplication operator is

\[
\boxed{
R_0=-\frac{i}{32\sqrt N}
\sum_{\alpha,\mu}
[t_{\alpha\mu},\partial_\mu S_\alpha].
}
\tag{8}
\]

Indeed, before symmetric ordering the first term is \(N^{-1/2}\sum B_\mu p_\mu\), and the derivative is \(-i(16\sqrt N)^{-1}\sum t_{\alpha\mu}\partial_\mu S_\alpha\). The derivative of \(B_\mu\) supplies the missing anticommutator, leaving exactly the commutator in (8).

The commutator of a degree-one Clifford element with a degree-three element is its degree-four part, with factor two. Thus \(R_0\) is pure degree four. Its norm can be controlled without bounding individual coordinate derivatives separately.

## Derivative coefficient factorization

The Moore–Penrose coefficient in (1) has the exact derivative

\[
\boxed{dT=(I-P)(dG)I^{-1}-T(dG)^*T.}
\tag{9}
\]

It follows by differentiating \(GI^{-1}\), using \(dI=(dG)^*G+G^*dG\). The maps satisfy

\[
\|I^{-1}\|\le g^{-2},
\qquad \|T\|\le g^{-1},
\qquad \|I-P\|\le1.
\tag{10}
\]

In a trace-orthonormal color basis, the derivative \(dG\) in direction \(e_{Ih}\), \(h\in\mathfrak h\), has matrix entries, up to the common bracket sign,

\[
(\partial_{Ih}G)_{(J,c),b}
=\delta_{IJ}f^{hbc},
\qquad b,c\in\mathfrak m.
\tag{11}
\]

The block decomposition ensures \([\mathfrak h,\mathfrak m]\subset\mathfrak m\).

The contracted-current theorem states that a quadratic fermion row with output index in \(\mathfrak m\), whose two Clifford legs undergo arbitrary numerical contractions, has squared row norm at most \(C n\Delta\). It also permits overlapping leg images. Separately,

\[
\sum_{a\in\mathfrak m}G_F(e_a)^2\preceq C_F n\Delta I,
\tag{12}
\]

by the single-flavor partial Casimir and Cauchy–Schwarz over the fixed sixteen flavors.

For the first term of (9), contraction with the slow Majorana produces the Hermitian quadratic row

\[
J_b^{(1)}
=i\sum_{I,h\in\mathfrak h,c\in\mathfrak m}
f^{hbc}\operatorname{gr}_2
\left[
\psi(k_\alpha e_{Ih})
\psi(k_\alpha(I-P)e_{Ic})
\right].
\tag{13}
\]

For each of the nine spatial directions the two leg maps are contractions. The finite spatial sum and the current-row theorem therefore give

\[
\sum_b(J_b^{(1)})^2\preceq Cn\Delta I.
\tag{14}
\]

Its quartic contribution to (8), before the common factor \(N^{-1}\) and the spinor average, is the degree-four part of

\[
\sum_{b,a}J_b^{(1)}(I^{-1})_{ba}G_F(e_a).
\tag{15}
\]

The operator row-column inequality, (10), (12), and (14) bound the norm of (15) by \(C n\Delta/g^2\).

For the second term of (9), define instead

\[
J_{Ic}^{(2)}
=i\sum_{h\in\mathfrak h,b\in\mathfrak m}
f^{hbc}\operatorname{gr}_2
\left[
\psi(k_\alpha e_{Ih})\psi(k_\alpha Te_b)
\right].
\tag{16}
\]

The map \(gT\) is a contraction; cyclicity of the structure constants makes \(c\in\mathfrak m\) the row output. Hence

\[
\sum_{I,c}(J_{Ic}^{(2)})^2
\preceq C\frac{n\Delta}{g^2}I.
\tag{17}
\]

The remaining factorization is the degree-four part of

\[
\sum_{I,c,a}J_{Ic}^{(2)}T_{(I,c),a}G_F(e_a).
\tag{18}
\]

Its norm is again at most \(C n\Delta/g^2\), by (10), (12), and (17). These are genuine operator row-column estimates; no partial transpose or trace-norm substitution is used.

To extract degree four, let \(\Phi_t\) be the unital norm-contractive scalar CAR attenuation. For an even Clifford polynomial \(Z=Z_0+Z_2+Z_4\),

\[
\operatorname{gr}_4Z
=2Z-4\Phi_{1/\sqrt2}(Z)+2\Phi_0(Z),
\qquad
\|\operatorname{gr}_4Z\|\le8\|Z\|.
\tag{19}
\]

Consequently the preceding product estimates apply to the actual pure quartic remainder. Restoring the two ambient factors \(N^{-1/2}\), one from (2) and one from (8), proves

\[
\boxed{\|R_0(b)\|\le C_R\frac{n\Delta}{Ng^2}.}
\tag{20}
\]

The constants are independent of the block partition and the noncommutativity of \(b\). The proof uses a fixed slow/fast color splitting, while retaining the full derivative of its intrinsic normal inertia.

## Complete covariant slow model

Define the Hermitian connection and its kinetic form by

\[
C_\mu=\sqrt N B_\mu,
\qquad
T_C=\frac1{2N}\sum_\mu(p_\mu+C_\mu)^2.
\tag{21}
\]

The connection square obeys

\[
\boxed{
W_C=\frac1{2N}\sum_\mu C_\mu^2
=\frac12\sum_\mu B_\mu^2
\preceq9C_S\frac{n\Delta}{Ng^2}I.
}
\tag{22}
\]

Let \(D_{s,\alpha}=Q_{{\rm kin},s,\alpha}+L_\alpha(b)\), and let \(H_s=\overline{D_{s,\alpha}^2}\) be the complete inherited slow Hamiltonian, including all internal kinetic, quartic, and Yukawa terms. The spinor average makes this identity valid before slow singlet projection. Write

\[
F_{\rm long}
=\overline{\{L_\alpha,S_\alpha\}},
\qquad
H_C=T_C+V_s+F_s+F_{\rm long}.
\tag{23}
\]

The exact longitudinal identity identifies \(F_{\rm long}\) with the physical-fast minus horizontally differentiated Yukawa term. Equations (7) and (21) give the local operator identity

\[
\boxed{
H_C
=\overline{(D_{s,\alpha}+S_\alpha)^2}
-R_0-\overline{S_\alpha^2}+W_C.
}
\tag{24}
\]

Every first-order connection derivative is retained in (24). For \(0<\varepsilon<1\), apply the elementary square inequality to \(D_s+S\), then use (3), (20), and positivity of \(W_C\). This proves

\[
\boxed{
H_C\succeq
(1-\varepsilon)H_s
-C\frac{n\Delta}{N\varepsilon g^2}.
}
\tag{25}
\]

The upper square inequality and (22) also give

\[
\boxed{
H_C\preceq
(1+\varepsilon)H_s
+C\frac{n\Delta}{N\varepsilon g^2}.
}
\tag{26}
\]

Both are local quadratic-form comparisons on compact slow chart cores where the uniform gap in (1) holds. Closure gives the corresponding Dirichlet form statements. Neither estimate compares a potential alone: the same factor multiplies the complete \(H_s\).

## Physical transfer boundary

The connection in (21) is determined algebraically by the intrinsic Gauss cubic. Equations (20), (22), and (24) are new quantitative control of that connection and its curvature remainder. They show that this precise package of connection and longitudinal Yukawa terms has the correct rank-defect budget.

The full physical slice contains additional normal-coordinate dependence, orbital Gauss terms, metric corrections, density terms, and any auxiliary charge. An equality between their complete slow kinetic expression and the specific covariant form \(T_C\) has not been proved here. Replacing the actual flat or moving kinetic form by (21) without such a comparison would be an unsupported step.

The new estimates therefore close the displayed covariant model, while leaving its identification and comparison with the actual local physical operator as the remaining geometric requirement. They do not establish the local angular heat bound or the prescribed mass-removal limit.
