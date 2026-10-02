# Coherent curvature form

The signed two-block curvature term is controlled by the complete canonical child energy. A real one-parameter family of genuine supercharge squares proves the discriminant inequality. A separate completion controls the full cross Yukawa coupling by a fraction of the fast fermion excitation and a quadratic scalar remainder. Combining these bounds on the explicitly assumed row and column operator cap gives an extensive error while retaining the entire live angular kinetic square. Fast bosonic zero-point cancellation, a local heat estimate, and coverage by that cap remain further tasks.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) fix the Hamiltonian and Clifford normalization. The proof uses the traced supercharge calculation in the [operator audit](operator-audit.md#positivity), the exact nonlinear identity and one-particle normalization in [ordered scalar block energy](ordered-scalar-block-energy.md), the actual kinetic identity in [ordered oblique block kinetic form](ordered-oblique-block-kinetic.md#physical-kinetic-form), and the deterministic bound in [cross operator cap](cross-operator-cap.md).

All thirty-four equations, the full-fermion completion, the actual live form, and the extensive cap allowance passed the [independent review](coherent-curvature-form-review.md).

## Fixed block variable

Let \(N=p+q\), with \(p,q\ge1\). Use the real Hilbert--Schmidt orthogonal decomposition of traceless Hermitian color matrices into the block-diagonal space \(\mathfrak k\) and cross space \(\mathfrak m\):

\[
\mathfrak k
=\left\{B^+\oplus B^-:\operatorname{Tr}B^++\operatorname{Tr}B^-=0\right\},
\qquad
\dim_{\mathbb R}\mathfrak k=p^2+q^2-1,\quad
\dim_{\mathbb R}\mathfrak m=2pq.
\tag{1}
\]

Choose a real Hilbert--Schmidt orthonormal Hermitian basis \(t^a\), adapted to this decomposition, with \([t^a,t^b]=if^{abc}t^c\). A color index \(a\in\mathfrak k\) means a basis vector in the block-diagonal summand. Its structure constants are those of the two child algebras, with zero structure constants involving the relative central direction.

Let

\[
B=(B_I)_{I=1}^9\in\mathfrak k^9,\qquad
Y=(Y_I)_{I=1}^9\in\mathfrak m^9,\qquad
Y_1=0.
\tag{2}
\]

The independent cross coordinates are the eight raw matrices \(Y_2,\ldots,Y_9\). In particular they do not vary when a block derivative \(\partial_B\) is taken. No ordered gap, cross-amplitude cap, or internal amplitude bound is needed for the algebraic result.

For \(I<J\), define the real block-color coefficients

\[
\mathcal F_{IJ}^a=-i\operatorname{Tr}\!\left(t^a[B_I,B_J]\right),
\qquad
\mathcal Q_{IJ}^a=-i\operatorname{Tr}\!\left(t^a[Y_I,Y_J]\right),
\qquad a\in\mathfrak k.
\tag{3}
\]

Both commutators are block diagonal, so this includes every nonzero color coefficient. Set

\[
V_{\rm int}(B)=\frac N2\sum_{I<J,a\in\mathfrak k}(\mathcal F_{IJ}^a)^2,\qquad
V_Y(Y)=\frac N2\sum_{I<J,a\in\mathfrak k}(\mathcal Q_{IJ}^a)^2,\qquad
\mathcal R_{\rm curv}(B,Y)
=N\sum_{I<J,a\in\mathfrak k}\mathcal F_{IJ}^a\mathcal Q_{IJ}^a.
\tag{4}
\]

The relative central color must be included in \(\mathfrak k\). Its \(\mathcal F\) component is zero, but its \(\mathcal Q\) component can be nonzero. Omitting it would change \(V_Y\).

The Majorana generators obey \(\{\psi_\alpha^a,\psi_\beta^b\}=\delta^{ab}\delta_{\alpha\beta}\) on the complete finite-dimensional fermion space \(\mathcal F_N\). The block-diagonal generators form a Clifford factor of dimension \(2^{8(p^2+q^2-1)}\); its graded tensor complement has dimension \(2^{16pq}\). The slow factor is the tensor product of the two complete child fermion factors and the 256-dimensional relative-center factor. Extra finite-dimensional spectator factors may be present throughout.

With \(P_{B,I}^a=-i\partial_{B_I^a}\), define

\[
T_B=\frac1{2N}\sum_{I,a\in\mathfrak k}(P_{B,I}^a)^2,\qquad
F_{\rm s}(B)=\frac i2
\sum_{I=1}^9\sum_{a,b,c\in\mathfrak k}\sum_{\beta,\gamma}
f^{abc}B_I^c\Gamma^I_{\beta\gamma}\psi_\beta^a\psi_\gamma^b,
\qquad
H_{\rm ch}=T_B+V_{\rm int}+F_{\rm s}.
\tag{5}
\]

Thus \(H_{\rm ch}\) is the sum of the two complete canonical BFSS child Hamiltonians with ambient coefficient \(N\), together with the nine free relative-center coordinates and their fermion factor. Each scalar block mean drops out of \(F_{\rm s}\) and \(V_{\rm int}\). No projection onto child singlets is made.

## Deformed supercharge

Put \(\Gamma^{IJ}=\frac12[\Gamma^I,\Gamma^J]\). For unordered pairs, the real gamma convention gives

\[
\operatorname{Tr}_{16}\bigl((\Gamma^I)^T\Gamma^J\bigr)=16\delta_{IJ},
\qquad
\operatorname{Tr}_{16}\bigl((\Gamma^{IJ})^T\Gamma^{KL}\bigr)
=16\delta_{IK}\delta_{JL}\quad(I<J,\ K<L),
\qquad
\operatorname{Tr}_{16}\bigl((\Gamma^I)^T\Gamma^{JK}\bigr)=0.
\tag{6}
\]

For every real \(\lambda\), define sixteen symmetric operators on the flat compact smooth core by

\[
\begin{aligned}
K_\alpha&=\frac1{\sqrt N}
\sum_{I,a\in\mathfrak k,\beta}
\Gamma^I_{\alpha\beta}\psi_\beta^a P_{B,I}^a,\\
W_\alpha(\lambda)&=\sqrt N
\sum_{I<J,a\in\mathfrak k,\beta}
\left(\mathcal F_{IJ}^a+\lambda\mathcal Q_{IJ}^a\right)
\Gamma^{IJ}_{\alpha\beta}\psi_\beta^a,\\
Q_\alpha(\lambda)&=K_\alpha+W_\alpha(\lambda).
\end{aligned}
\tag{7}
\]

Their coefficients are smooth polynomials in \(B,Y\); the derivatives act only in \(B\). The cross variables enter only multiplicatively, and the fast fermion factor is unchanged. No factorized state is required.

The exact identity is

\[
\boxed{
\frac1{16}\sum_{\alpha=1}^{16}Q_\alpha(\lambda)^2
=H_{\rm ch}+\lambda\mathcal R_{\rm curv}+\lambda^2V_Y
\qquad(\lambda\in\mathbb R).
}
\tag{8}
\]

It holds as a differential-operator identity on the compact core before any gauge projection. Its proof requires no untraced supersymmetry algebra.

First, commuting the block momenta and symmetrizing the Majorana generators gives

\[
\sum_\alpha K_\alpha^2=16T_B.
\tag{9}
\]

The multiplication coefficients of \(W_\alpha(\lambda)\) commute with one another. Applying the same Clifford symmetrization and the second identity in (6) yields

\[
\sum_\alpha W_\alpha(\lambda)^2
=8N\sum_{I<J,a\in\mathfrak k}
\left(\mathcal F_{IJ}^a+\lambda\mathcal Q_{IJ}^a\right)^2
=16\left(V_{\rm int}+\lambda\mathcal R_{\rm curv}+\lambda^2V_Y\right).
\tag{10}
\]

For the mixed term, let \(c_{\alpha,Ia}=\Gamma^I_{\alpha\beta}\psi_\beta^a\), with the spinor index summed. The first-order coefficient and the derivative of the extra superpotential satisfy

\[
\sum_\alpha\{c_{\alpha,Ia},W_\alpha(\lambda)\}=0,
\qquad
\partial_{B_I^a}\mathcal Q_{JK}^b=0.
\tag{11}
\]

The first equality is precisely the final gamma trace in (6), using the Majorana anticommutator. Therefore the first-order differential term in \(\sum_\alpha\{K_\alpha,W_\alpha(\lambda)\}\) vanishes. The remaining derivative acts only on \(\mathcal F(B)\), so it is identical to the canonical block-algebra computation:

\[
\sum_\alpha\{K_\alpha,W_\alpha(\lambda)\}
=\sum_\alpha\{K_\alpha,W_\alpha(0)\}
=16F_{\rm s}(B).
\tag{12}
\]

For example, the derivative is
\(\partial_{B_K^a}\mathcal F_{IJ}^b
=f^{bac}(\delta_{KI}B_J^c-\delta_{KJ}B_I^c)\).
The sum \(\sum_I\Gamma^I\Gamma^{IJ}=8\Gamma^J\), together with total antisymmetry of the block structure constants, gives the sign and factor in (12), exactly as in the ambient operator audit. Equations (9), (10), and (12) prove (8).

## Complete child energy

For any joint compact-core vector \(f\), put

\[
h=q_{H_{\rm ch}}[f],\qquad
c=\langle f,\mathcal R_{\rm curv}f\rangle,\qquad
v=\langle f,V_Yf\rangle.
\tag{13}
\]
\[
h+\lambda c+\lambda^2v
=\frac1{16}\sum_\alpha\|Q_\alpha(\lambda)f\|^2
\ge0\qquad(\lambda\in\mathbb R).
\tag{14}
\]

No normalization of \(f\) is needed. Both \(h\) and \(v\) are nonnegative. Nonnegativity of this real quadratic for every \(\lambda\) implies

\[
\boxed{\quad
|\langle f,\mathcal R_{\rm curv}f\rangle|
\le2\sqrt{q_{H_{\rm ch}}[f]\,
\langle f,V_Yf\rangle}.
\quad}
\tag{15}
\]

If \(v=0\), the same conclusion follows because the affine polynomial in (14) must be nonnegative for both signs of \(\lambda\). This proves the degenerate case without division by \(v\).

Young's inequality consequently gives, for every \(\varepsilon>0\),

\[
\boxed{\quad
\pm\mathcal R_{\rm curv}
\le\varepsilon H_{\rm ch}+\varepsilon^{-1}V_Y
\quad}
\tag{16}
\]

as quadratic forms on the compact core. In particular, for \(0<\varepsilon<1\),

\[
\boxed{
H_{\rm ch}+\mathcal R_{\rm curv}+V_Y
\ge(1-\varepsilon)H_{\rm ch}
-\frac{1-\varepsilon}{\varepsilon}V_Y.
}
\tag{17}
\]

The operator on the left is itself nonnegative by (8) at \(\lambda=1\). The value of (17) is that its retained term is the complete child Hamiltonian, with kinetic, quartic, and Yukawa coefficients scaled together. The corresponding elementary Cauchy estimate in terms of \(V_{\rm int}\) does not have this property.

The identities allow arbitrary correlations between \(B,Y\), slow fermions, fast fermions, and finite spectator factors. All sixteen squares act on the same joint vector. No conditional vacuum expectation enters (15).

## Actual ordered form

Now impose the open ordered condition

\[
B_1^+>(a+r/2)I_p,\qquad B_1^-<(a-r/2)I_q,\qquad r>0.
\tag{18}
\]

Use the exact oblique chart and its flat density transform. For cross anti-Hermitian \(K\), use the real Hilbert--Schmidt maps

\[
L_IK=[K,B_I],\qquad
D=(L_2,\ldots,L_9),\qquad A=L_1^*L_1,
\qquad (C_YK)_1=0,\quad(C_YK)_j=[K,Y_j]\ (j\ge2).
\tag{19}
\]

Let \(\boldsymbol\ell\) denote the complete finite orbital covector, including the fermion and any external representation generators, with the convention of the kinetic source. The exact kinetic form is \(q_{T_B}+q_{T_Y}+q_{\rm ang}\), where

\[
T_Y=-\frac1{2N}\Delta_Y,\qquad
q_{\rm ang}[f]
=\frac1{2N}\int
\left\|A^{-1/2}
\left(\boldsymbol\ell f-C_Y^*P_Bf-D^*P_Yf\right)\right\|^2\,dB\,dY.
\tag{20}
\]

The square-root density conjugation adds no scalar potential, by the harmonic determinant identity. In particular, the flat \(P_B\) in (5) is an exact summand of this physical kinetic form.

Define \(\mathcal L_{IJ}=[B_I,Y_J]-[B_J,Y_I]\) and \(V_{\rm lin}=N\sum_{I<J}\|\mathcal L_{IJ}\|_{\rm HS}^2/2\). Decompose the original fermion multiplication operator as \(F(B+Y)=F_{\rm s}(B)+F_{\rm f}(B)+F(Y)\), where \(F_{\rm f}\) uses the complete cross fermion space. The actual transformed BFSS form then has the exact compact-core decomposition

\[
\begin{aligned}
q_{\widetilde H_{N,m}}[f]
={}&q_{H_{\rm ch}}[f]+q_{T_Y}[f]+q_{\rm ang}[f]\\
&+\int\left[
V_{\rm lin}+\mathcal R_{\rm curv}+V_Y
+F_{\rm f}(B)+F(Y)+M_m(B)+M_m(Y)
\right][f,f]\,dB\,dY,
\end{aligned}
\tag{21}
\]

where the bracket means the scalar density \(\langle f,(\cdots)f\rangle\), and \(M_m(B)=Nm^2|B|^2/2\), \(M_m(Y)=Nm^2|Y|^2/2\). This notation allows the displayed finite-dimensional fermion operators inside the same integral as the scalar multiplication operators.

Applying (17) to (21), without altering its other terms, gives

\[
\boxed{
\begin{aligned}
q_{\widetilde H_{N,m}}[f]\ge{}&
(1-\varepsilon)q_{H_{\rm ch}}[f]+q_{T_Y}[f]+q_{\rm ang}[f]\\
&+\int\left[
V_{\rm lin}+F_{\rm f}(B)+F(Y)+M_m(B)+M_m(Y)
-\frac{1-\varepsilon}{\varepsilon}V_Y
\right][f,f]\,dB\,dY,
\qquad 0<\varepsilon<1.
\end{aligned}
}
\tag{22}
\]

Both scalar regulator terms retain their full coefficients. Equivalently, one may keep \((1-\varepsilon)H_{{\rm ch},m}\), where \(H_{{\rm ch},m}=H_{\rm ch}+M_m(B)\), and retain the additional positive \(\varepsilon M_m(B)\) separately.

The entire angular square in (20) remains in (22), including \(C_Y^*P_B\). It has neither been frozen nor replaced by the principal fast metric. Residual \(S(U(p)\times U(q))\) equivariance is retained, and the algebraic comparison acts trivially on the finite external factor.

## Complete fermion comparison

The ordered gap (18) implies that the fast Hermitian one-particle Yukawa matrix \(\mathscr A(B)\) has \(|\mathscr A(B)|\ge rI\). Indeed, on one oriented rectangular color space its Dirac operator is \(h=\sum_I\Gamma^I\otimes D_I\), with \(D_1\ge rI\), and \(\{\Gamma^1,h\}=2D_1\); the opposite orientation has the same absolute spectrum. The [scalar block source](ordered-scalar-block-energy.md#scalar-fermion-splitting) proves this without an internal amplitude restriction.

Define the fast scalar minimum and complete fast excitation by

\[
\epsilon_{\rm f}(B)=-\frac14\operatorname{Tr}|\mathscr A(B)|,
\qquad
F_{\rm ex}(B)=F_{\rm f}(B)-\epsilon_{\rm f}(B)\ge0.
\tag{23}
\]

The two-block parity makes the cross perturbation purely off diagonal between the fast and slow one-particle spaces. Write its rectangular Hermitian one-particle block as \(\mathscr C(Y)\). The exact normalization is

\[
\|\mathscr C(Y)\|_{\rm HS}^2=16N|Y|^2,
\qquad
|\mathscr A(B)|\ge rI.
\tag{24}
\]

For every \(\eta>0\), there is the following inequality on the complete fermion Fock space:

\[
\boxed{
F(Y)+\eta F_{\rm ex}(B)
\ge
-\frac1{2\eta}\operatorname{Tr}
\left(\mathscr C(Y)^*|\mathscr A(B)|^{-1}\mathscr C(Y)\right)I
\ge-\frac{8N}{\eta r}|Y|^2I.
}
\tag{25}
\]

It preserves \(F_{\rm s}(B)\) as an operator. In particular, it is stronger for the present form comparison than replacing that operator by its scalar minimum.

To prove (25), fix \(B,Y\) and choose real orthonormal fast Majoranas in which \(F_{\rm f}\) has positive frequencies \(\omega_j\). With slow Majoranas \(\xi_\mu\), the coupling and excitation take the form

\[
F(Y)=i\sum_{a,\mu}\gamma_a L_{a\mu}\xi_\mu,\qquad
\zeta_a=\sum_\mu L_{a\mu}\xi_\mu,\qquad
F_{\rm ex}=\sum_j\omega_j c_j^*c_j,\qquad
c_j=\frac{\gamma_{2j-1}+i\gamma_{2j}}{\sqrt2}.
\tag{26}
\]

Here \(L\) is real, \(\mathscr C=iL\) in the corresponding one-particle bases up to an immaterial common sign, and \(|\mathscr A|\) acts by \(\omega_j\) on both rows in the \(j\)-th pair. Fast and slow odd Clifford operators anticommute. For that pair put

\[
\ell_j=\frac{i\zeta_{2j-1}-\zeta_{2j}}{\sqrt2},
\qquad
i\gamma_{2j-1}\zeta_{2j-1}+i\gamma_{2j}\zeta_{2j}
=c_j^*\ell_j+\ell_j^*c_j.
\tag{27}
\]

Direct multiplication, with the displayed odd anticommutation, verifies the last equality. The operator square completion is

\[
\eta\omega_jc_j^*c_j+c_j^*\ell_j+\ell_j^*c_j
=\eta\omega_j
\left(c_j+\frac{\ell_j}{\eta\omega_j}\right)^*
\left(c_j+\frac{\ell_j}{\eta\omega_j}\right)
-\frac{\ell_j^*\ell_j}{\eta\omega_j}.
\tag{28}
\]

This is an ordinary positive \(D^*D\) square; its use does not require the shifted operator to obey a canonical anticommutation relation. Since each \(\zeta_a\) is a Hermitian linear combination of slow Majoranas,

\[
\ell_j^*\ell_j
\le\zeta_{2j-1}^2+\zeta_{2j}^2
=\frac12\sum_\mu
\left(L_{2j-1,\mu}^2+L_{2j,\mu}^2\right)I.
\tag{29}
\]

Summing (28) and (29) gives the weighted trace in (25); (24) then gives its last bound. The fast basis is used only to prove a finite-dimensional multiplication inequality at a fixed point. No \(B\)-dependent unitary is applied to a differential operator, so no derivative connection is omitted. Possible crossings among the positive fast frequencies cause no problem.

Combining (22) and (25), for \(0<\varepsilon,\eta<1\), gives the actual compact-core inequality

\[
\boxed{
\begin{aligned}
q_{\widetilde H_{N,m}}[f]\ge{}&
(1-\varepsilon)q_{H_{\rm ch}}[f]
+q_{T_Y}[f]+q_{\rm ang}[f]\\
&+\int\left[
V_{\rm lin}+\epsilon_{\rm f}(B)+(1-\eta)F_{\rm ex}(B)
+M_m(B)+M_m(Y)
-\frac{1-\varepsilon}{\varepsilon}V_Y
-\frac{8N}{\eta r}|Y|^2
\right][f,f]\,dB\,dY.
\end{aligned}
}
\tag{30}
\]

The fast zero-point term \(\epsilon_{\rm f}\) retains its complete coefficient. The fermion comparison has not spent any part of \(H_{\rm ch}\) or modified the live angular square.

## Extensive cap consequence

Assume \(p\ge q\), relabeling the two blocks and the ordered direction if necessary. Write the \(s\) nonzero transverse matrices, \(1\le s\le8\), as \(Y_i=\left(\begin{smallmatrix}0&Z_i\\Z_i^*&0\end{smallmatrix}\right)\), and impose

\[
\left\|\sum_i Z_iZ_i^*\right\|_{\rm op}\le\frac{L^2}{r},
\qquad
\left\|\sum_i Z_i^*Z_i\right\|_{\rm op}\le\frac{L^2}{r}.
\tag{31}
\]

Both cap inequalities are assumptions. The [cross operator cap](cross-operator-cap.md#quartic-estimate) proves

\[
|Y|^2\le\frac{2qL^2}{r},
\qquad
V_Y\le2Nq\left(1-\frac1s\right)\frac{L^4}{r^2}.
\tag{32}
\]

Therefore the entire last line of negative remainders in (30) is bounded below by the scalar \(-E_{\rm cap}\), where

\[
\boxed{
\begin{aligned}
E_{\rm cap}
&=\frac{Nq}{r^2}
\left[
2\left(1-\frac1s\right)
\frac{1-\varepsilon}{\varepsilon}L^4
+\frac{16}{\eta}L^2
\right]\\
&\le\frac{pq}{r^2}
\left[
4\left(1-\frac1s\right)
\frac{1-\varepsilon}{\varepsilon}L^4
+\frac{32}{\eta}L^2
\right].
\end{aligned}
}
\tag{33}
\]

The last inequality uses \(N=p+q\le2p\). Inserting this constant into (30) retains the complete child Hamiltonian, the full live angular square, the complete fast scalar zero point, all remaining fast fermion excitations, and both regulator terms. For fixed \(L,\varepsilon,\eta,r\), its error is \(O(pq)\). At a nested split with a larger ambient coefficient, retain that coefficient in place of \(N\); the final \(pq\) replacement specifically uses \(N=p+q\).

This cap is stronger than the aggregate Hilbert--Schmidt cap. The cited cap source gives an exact rank-one example proving that the latter does not imply (31) with rank-independent \(L\). Thus (33) is an actual local form estimate on the stated cap, not a global covering or heat statement.

## Form domain and use

Each tuple \((Q_\alpha(\lambda))_{\alpha=1}^{16}\) is closable on the dense compact core, because its components are symmetric first-order operators with smooth coefficients. Its graph-norm closure therefore defines a nonnegative closed supercharge form. Equation (8) is a literal differential identity on that core.

There is also a precise extension of the discriminant statement. Write
\(U_\alpha=W_\alpha(1)-W_\alpha(0)\).
On the common finite form domain for \(H_{\rm ch}\) and \(V_Y\), the mixed form is defined by

\[
\mathfrak r[f]
=\frac18\operatorname{Re}\sum_\alpha
\left\langle Q_\alpha(0)f,U_\alpha f\right\rangle,
\qquad
\frac1{16}\sum_\alpha\|U_\alpha f\|^2=\langle f,V_Yf\rangle.
\tag{34}
\]

The closed supercharge realizations of \(Q_\alpha(0)\) are used here. Cauchy--Schwarz gives exactly the bound (15) for \(\mathfrak r\), so polarization extends it continuously in the common form norm. On the compact core it equals the curvature multiplication form; a literal multiplication interpretation beyond the core requires its integrability. This avoids assuming separate control of the unsigned child kinetic and quartic expectations from the complete child energy alone.

The actual ordered domain need not be a product in \(B,Y\). Compactly supported physical test functions can be extended by zero into the full flat variables, so (22) needs no product-domain assumption. A corresponding closed comparison on a larger domain requires the remaining signed fast terms to be controlled as well; this note does not discard them to define an unproved semibounded auxiliary operator.

Finally, the proof relies on the fixed raw cross variables in (2). In a true normal frame depending on \(B\), the derivative \(\partial_B\mathcal Q\) need not vanish. Such a frame produces additional terms in (11)–(12), and cannot use (8) without computing them.
