# Late triangle canonical geometry

Date: 2026-10-20. Batch: 066. The complete geometric correction to the selected three-fermion row is \(g=-2/3\). Consequently the two columns of the four-row physical observation in [four-column radiation](binary-four-column-radiation.md#full-known-observation) coincide in each Cartan color. Across its four-dimensional input family that observation has rank two and an exact two-dimensional kernel. This is a kernel of the displayed observation, not a conclusion about the entire outgoing radiation map or arbitrary stationary matching data. The deductions await independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. The calculation combines the [fixed-variable derivative](late-triangle-geometric-derivative.md), the new [complete frame connection](late-triangle-frame-connection.md), and the [Gauss/frame Hamiltonian derivation](late-triangle-gauss-frame-hamiltonian.md). Two new cubic extractions evaluate the remaining brackets: [mixed kinetic script](late-triangle-geometric-cubic.py) and [output](late-triangle-geometric-cubic.txt), and [frame script](late-triangle-geometric-frame-row.py) and [output](late-triangle-geometric-frame-row.txt). Their Hamiltonian constructor imports do not rerun an earlier static coefficient certificate. The batch-065 results remain valid in their stated scope.

## Convention

Retain the symmetric late crossing

$$
c_1=-\frac{s}{2}e,\qquad
c_2=\sqrt2\,s\,u,\qquad
c_3=\frac{s}{2}e,\qquad
r_{12}=r_{23}=\frac{3s}{2},
\qquad r_{13}=s.
\tag{1}
$$

Use the normalized inputs \(S_{RA},S_{AL}\), detectors \(t_{k,A}\), and residual vectors \(v_A\) of the four-column note, with \(A=C,E\). The polarization is \(z=(f_1+if_2)/\sqrt2\), \(z_i=\langle f_i,z\rangle\), and \(\varepsilon=(1,0,-1)\). The fast occupation projection is constant in the instantaneous oscillator frame. All formulas below refer to the original canonical reconstruction convention.

Let \(q_j,\xi_j\) denote the slow center coordinate and momentum; an index \(j=(a,w)\) consists of a center and a spatial direction. Write

$$
A_j=U^\dagger\partial_{q_j}U,\qquad A_j^\dagger=-A_j,
\qquad
F=Y+\operatorname{Tr}(p_0p_{\rm spin}),
\qquad
R=\mathcal L^{-1}F,\quad \mathcal L=\operatorname{ad}_{H_f}.
\tag{2}
$$

Here \(F\) is the triangular two-fast-fermion, one-boson part; it has no zero fast-energy denominator at (1). The corresponding first canonical generator is \(S_{1,F}=-R\). Define

$$
L_j=\partial_{\xi_j}p_{\rm slow},\qquad
B_j=\operatorname{Tr}(p_0L_j),\qquad
C_j=\operatorname{Tr}(p_{\rm spin}L_j).
\tag{3}
$$

Thus \(B_j\) is bosonic quadratic and \(C_j\) is triangular cubic. The symbol \(B_j\) in (3) is not the frame momentum connection \(-iA_j\). The center sums of \(A_j,B_j,C_j\) vanish, so sums over the three displayed center coordinates equal their restrictions to the trace-free diagonal space.

## Canonical expansion

For \(H=H_0+hH_1+h^2H_2+h^3H_3+\cdots\), with \(H_0=|\xi|^2/2+H_f(q)\), write \(H_1=D+O\), where \(D\) preserves fast energy and \([H_0,S_1]=-O\). The first slow-Weyl correction to a commutator is

$$
C_1(X,Y)=\frac{i}{2}\sum_j
\left(
\{\partial_{q_j}X,\partial_{\xi_j}Y\}_+
-\{\partial_{\xi_j}X,\partial_{q_j}Y\}_+
\right).
\tag{4}
$$

In particular \(C_1(a(q),\xi_j)=i\partial_{q_j}a\). This fixes the sign without a Poisson-bracket convention. At the crossing, \(H_0\) is scalar on the selected resonant block \(P\). The third compressed coefficient is

$$
\begin{aligned}
b_3=P\bigl\{&
H_3+[H_2,S_1]
+\tfrac12[[D,S_1],S_1]
+\tfrac13[[O,S_1],S_1]\\
&+C_1(D,S_1)+\tfrac12C_1(O,S_1)
+\tfrac12[C_1(H_0,S_1),S_1]
\bigr\}P.
\end{aligned}
\tag{5}
$$

The terms containing the second generator cancel by the Jacobi identity after this compression. Terms \(PC_1(H_0,S_2)P\) and \(PC_2(H_0,S_1)P\) vanish because the occupation projection is constant and the respective generators are off block. Formula (5) is used here only to extract the geometric addition to the already computed static coefficient.

The exact Gauss substitution gives the maximal fast-degree symbols

$$
\begin{aligned}
H_1^{\rm geom}
&=-i\sum_j\xi_jA_j+\operatorname{Tr}(p_0p_{\rm slow}),\\
H_2^{\rm geom}\big|_{\xi=0}
&=-\frac12\sum_jA_j^2-i\sum_jB_jA_j,\\
H_3^{\rm geom}\big|_{\xi=0}
&=-i\sum_j
\operatorname{Tr}\bigl((p_{\rm orb}+p_{\rm spin})L_j\bigr)A_j.
\end{aligned}
\tag{6}
$$

Products in (6) denote the highest normal symbols. Restoring their operator ordering changes lower fast degrees. The companion Gauss note derives (6) before the selection used below.

## Selected term

The \(RA\) input has one fast short-root fermion and the output \(t_{3,A}\) has three long-root fermions. The selected distance-five monomial therefore has four external fast fermion factors and one external boson factor; its root occupation change is \((-1,-1,+3)\). A contributing nonstatic term must retain an uncontracted long neutral fermion pair. Denote its creation part by \(A_{13,j}^{+}\).

This selection gives the complete degree-five addition

$$
\boxed{
b_3^{\rm geom}\big|_{\rm selected}
=\sum_j A_{13,j}^{+}\,
\Pi_{\triangle}
\left\{
[A_j,R+\tfrac{F}{2s}]
+i[B_j,R]
-\frac{\partial_{q_j}^{\rm phys}F}{2s}
-iC_j
\right\}.
}
\tag{7}
$$

Here \(\Pi_\triangle\) extracts the cubic annihilating the short \(BF\) pair and creating one \(F_{13}\); its fast-energy change is \(-2s\). The derivative labelled “phys” holds the physical fast coordinate, momentum and fermion variables fixed before passing to the instantaneous frame. Formula (7) is an identity for the selected maximal normal coefficient, rather than a claim about the entire operator.

The factors and signs in (7) follow as follows.

* The first quartic term gives
    \[
    [-\tfrac12A_j^2,-R]
    =\tfrac12\{A_j,[A_j,R]\}_+.
    \]
    At degree five one fast contraction occurs, and the remaining two factors commute as maximal normal symbols. Root occupation and fermion count force the uncontracted factor to be \(A_{13,j}^{+}\). The coefficient is therefore \(A_{13,j}^{+}[A_j,R]\), with no extra factor two.
* The mixed quartic term gives
    \[
    [-iB_jA_j,-R]
    =iB_j[A_j,R]+i[B_j,R]A_j.
    \]
    The first term retains an uncontracted bosonic quadratic factor and has the wrong external fermion count. The second supplies \(iA_{13,j}^{+}[B_j,R]\).
* In the direct quintic of (6), the orbital term has the wrong external fermion count. The spin term gives \(-iA_{13,j}^{+}C_j\).
* For \(w=f_i\), all first root-length derivatives vanish at (1). The slow-Moyal contribution in (5) is then
    \[
    -\frac{1}{2s}A_{13,j}^{+}
    \Pi_\triangle\partial_{q_j}F_{\rm fr}.
    \]
    Indeed the pair has gap \(\beta=2s\), the selected cubic has gap \(\alpha=-2s\), and the two cross terms in \(\tfrac12C_1(O,S_1)\) give
    \[
    \frac{i}{2}(-iA_{13,j}^{+})(\partial_{q_j}F_{\rm fr})
    \left(\frac1\alpha-\frac1\beta\right)
    =-\frac{A_{13,j}^{+}\partial_{q_j}F_{\rm fr}}{2s}.
    \]
    The instantaneous-frame derivative is
    \[
    \partial_{q_j}F_{\rm fr}
    =\partial_{q_j}^{\rm phys}F+[F,A_j].
    \]
    Its second term produces the additional \(+[A_j,F]/(2s)\) in (7).

The other terms in (5) do not supply a missing selected contribution. Pure fast nested commutators containing \(H_1^{\rm geom}\) retain a factor \(\xi\) at \(\xi=0\). A diagonal quadratic factor in \(C_1(D,S_1)\) cannot supply the extra long pair. For the off-plane directions, \(\partial_{q_j}H_f=0\), so the nested \(C_1(H_0,S_1)\) term vanishes. In an in-plane direction where that derivative is nonzero, it is a rootwise number factor; the required external occupation still leaves the long connection pair uncontracted. Its vector is \(u\), which the detector annihilates. The remaining Cartan-root terms have incompatible external fast degree or an uncontracted Cartan generator; Cartan-scalar static contractions were already retained in the static calculation.

The number-preserving part of \(A_j\) cancels from the first bracket in (7): it preserves each fast-energy gap, while \(R+F/(2s)\) is identically zero on gap \(-2s\). The new frame module nevertheless retains this part, and the new extraction uses that complete connection. The number-preserving part of \(B_j\) must not be discarded.

## Scalar contraction

The long-root pair and the normalized detector satisfy

$$
A_{13,a,f_i}^{+}=-\frac{\varepsilon_a}{2s}Q(f_i)^*,
\qquad
Q(f_i)t_{3,A}=z_i v_A,
\qquad
Q(u)t_{3,A}=0.
\tag{8}
$$

For \(i=3,\ldots,7\), \(z_i=0\). Thus only \(i=1,2\) in (7) survive. Let \(M_{a,i}\) be the expression in braces in (7), and put

$$
\kappa_{a,i}=\langle v_A,M_{a,i}S_{RA}\rangle.
\tag{9}
$$

The complete exact extraction gives the following scalar multipliers of \(\varepsilon_a z_i s^{-5/2}\):

| Term in \(M_{a,i}\) | Multiplier |
| --- | ---: |
| \([A^B_{a,i},R+F/(2s)]\) | \(-1/3\) |
| \([A^F_{a,i},R+F/(2s)]\) | \(-1/3\) |
| \(i[B_{a,i},R]\) | \(-1\) |
| \(-(\partial_{q_{a,i}}^{\rm phys}F)/(2s)\) | \(+1\) |
| \(-iC_{a,i}\) | \(+4/3\) |
| Sum | \(+2/3\) |

The last two entries follow from the exact derivative primitive

$$
\langle v_A,\partial_{q_{a,i}}^{\rm phys}F\,S_{RA}\rangle
=-2\varepsilon_a z_i s^{-3/2},
\qquad
\langle v_A,C_{a,i}S_{RA}\rangle
=\frac{4i}{3}\varepsilon_a z_i s^{-5/2}.
\tag{10}
$$

The first three entries are the new cubic extractions. They use exact arithmetic in \(\mathbb Q(i,\sqrt2,\sqrt3)\), retain both short-root channels and the full Cartan index, and calculate all six center/polarization pairs. For example, each frame contribution at \(a=1,i=1,s=1\) is \(-\sqrt2/6\); the two sum to \(-\sqrt2/3\). At center two they vanish, and center three has the opposite sign. The \(i=2\) values have the corresponding factor \(i\). The same multipliers hold for both Cartan colors because source and residual tensors undergo the same unitary change of Cartan index.

Using \(\sum_a\varepsilon_a^2=2\) and \(\sum_{i=1}^2|z_i|^2=1\), (8)–(10) give

$$
\begin{aligned}
\langle t_{3,A},b_3^{\rm geom}S_{RA}\rangle
&=-\frac1{2s}
\sum_{a=1}^3\sum_{i=1}^2\varepsilon_a\overline{z_i}\,\kappa_{a,i}\\
&=-\frac23s^{-7/2}.
\end{aligned}
\tag{11}
$$

Therefore the dimensionless scalar defined in the four-column note is

$$
\boxed{g=s^{7/2}\langle t_{3,A},b_3^{\rm geom}S_{RA}\rangle=-\frac23.}
\tag{12}
$$

The three-fermion companion has \(Q(f_i)t_{4,A}=-\sqrt5\,z_i v_A\), so its geometric entry is \(-\sqrt5\,g=2\sqrt5/3\). The \(AL\) column has no selected geometric correction by its long-spectator occupation, as already proved in the four-column note.

## Physical observation

Substitution of (12) in the exact static-plus-geometric matrix gives

$$
\boxed{
\mathcal O_A b_{3,PT}(S_{RA},S_{AL})
=s^{-7/2}
\begin{pmatrix}
-4/3&-4/3\\
0&0\\
4/3&4/3\\
0&0
\end{pmatrix}.
}
\tag{13}
$$

Its singular values are \(8s^{-7/2}/3\) and zero. Each color block has rank one, and its kernel on the stated two-dimensional input plane is generated by

$$
d_A=\frac{S_{RA}-S_{AL}}{\sqrt2}.
\tag{14}
$$

Across the two orthogonal Cartan colors, the four-input observation has rank two, two nonzero singular values \(8s^{-7/2}/3\), and kernel

$$
\boxed{
\operatorname{span}\{S_{RC}-S_{CL},\ S_{RE}-S_{EL}\}.
}
\tag{15}
$$

In particular \(\langle t_{V,A},b_{3,PT}d_A\rangle=(2+3g)s^{-7/2}/\sqrt3=0\). The geometry-independent harmonic combination remains nonzero on the input sum, but its complementary vector-pair observation supplies no extra rank. These are statements about the physically completed rows and inputs of the four-column note; they are not ordered-cover cancellations.

Equation (15) does not establish that \(b_{3,PT}d_A=0\) in the whole outgoing space. Further outgoing rows can distinguish these inputs even though the four rows in (13) do not. Nor has an arbitrary stationary matching coordinate been proved to belong to this input family. The complete radiation-kernel question and global Hermitian matching-kernel coverage remain open. The present result removes the unevaluated geometric scalar from this specified observation and shows that its apparent static rank increase cancels in the full canonical coefficient.
