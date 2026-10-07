# Color reflection positivity

Lacia read the complete [entry](../ENTRY.md), [prescribed problem](../input/problem.md), and [block and gauge analysis](../work/planar-existence.md). This bounded test studies one balanced color-block reflection, retaining every bosonic and fermionic mode.

The natural reflection fails the required coupling sign already in an even bosonic quartic subspace. An explicit ordinary finite-product-cutoff trace has a negative reflection form at small positive inverse temperature. The complete singlet projector also fails the required product factorization. These statements reject this proposed reflection-positivity route; they do not prove that the continuum singlet Gibbs functional fails every reflection-positivity inequality, or that its planar limit fails.

## Precise criterion

For a finite graded double with an antilinear reflection \(\Theta\), the Majorana theorem of Jaffe–Janssens characterizes reflection positivity of ordinary Gibbs trace functionals for every \(\beta\ge0\), equivalently throughout an interval starting at zero, by positivity of the across-reflection coupling matrix. This is not a necessary criterion at one fixed positive inverse temperature. In their convention the Hamiltonian has the form

\[
H=H_++\Theta(H_+)
-\sum_{a,b\ne0}J^0_{ab}\,\Theta(C_a)\circ C_b,
\qquad J^0\ge0.
\tag{1}
\]

The \(C_a\) are a homogeneous basis of the half algebra, excluding the identity. The twisted product is the ordinary product in the even sector and has a fixed factor \(\pm i\) for odd–odd products. The Hamiltonian must be even and reflection invariant. See [Jaffe–Janssens, Theorem 1.1 and §§1.5, 4](https://arxiv.org/html/1506.04197v2#S1). Their “global gauge invariance” means fermion parity, not the BFSS \(SU(N)\) singlet condition.

The extension to bosonic and mixed doubles requires a reflection-positive background functional; the necessity statement additionally assumes a faithful, factorizing background and the stated exponential continuity/differentiability hypotheses. See [Reflection Positive Doubles, Theorems IV.10 and V.10](https://arxiv.org/html/1607.07126v1#S5). No bounded-algebra theorem is applied directly to an unbounded continuum Hamiltonian below: the polynomial sign calculation is supplemented by a finite-dimensional trace witness. The associated partition-function Schwarz inequality keeps the common interface Hamiltonian unchanged; it is [Jaffe–Pedrocchi, equation (VIII.5)](https://arthurjaffe.com/Assets/pdf/Reflection_Positivity_for_Majoranas.pdf#page=11).

## Complete color split

Let \(N=2n\), \(n\ge2\), let \(S=\begin{pmatrix}0&I_n\\I_n&0\end{pmatrix}\), and put \(g=iS\in SU(2n)\). Its adjoint action \(\mathcal R=\operatorname{Ad}_g\) exchanges the diagonal blocks. For an orthonormal Hermitian basis \(h_a\) of \(\mathfrak u(n)\), set \(e_{a,+}=h_a\otimes\sigma_1/\sqrt2\), \(e_{a,-}=h_a\otimes\sigma_2/\sqrt2\), and define

\[
\begin{gathered}
\ell_a=\frac{e_{a,+}+e_{a,-}}{\sqrt2},
\qquad r_a=\frac{e_{a,+}-e_{a,-}}{\sqrt2},
\qquad \mathcal R\ell_a=r_a,\quad\mathcal Rr_a=\ell_a,\\
\mathfrak l=
\{\operatorname{diag}(A,0):A\in\mathfrak{su}(n)\}
\oplus\operatorname{span}_{\mathbb R}\{\ell_a\},\qquad
\mathfrak r=\mathcal R\mathfrak l,\\
t_0=\frac{\operatorname{diag}(I_n,-I_n)}{\sqrt{2n}},
\qquad
\mathfrak{su}(2n)=\mathfrak l\oplus\mathfrak r\oplus\mathbb Rt_0,
\qquad
\dim\mathfrak l=\dim\mathfrak r=2n^2-1,\quad
\mathcal Rt_0=-t_0.
\end{gathered}
\tag{2}
\]

This orthogonal split gives the exact ambient factorization

\[
\mathcal H_{\rm amb}
=
\bigl[L^2(\mathbb R^{9(2n^2-1)})\otimes\mathcal F_{\mathfrak l}\bigr]
\widehat\otimes
\bigl[L^2(\mathbb R^{9(2n^2-1)})\otimes\mathcal F_{\mathfrak r}\bigr]
\widehat\otimes
\bigl[L^2(\mathbb R^9)\otimes\mathcal F_0\bigr],
\qquad
\dim\mathcal F_{\mathfrak l}=2^{8(2n^2-1)},\quad
\dim\mathcal F_0=2^8.
\tag{3}
\]

All sixteen Majoranas per color are present. The third factor is a relative-center factor, not the removed total center of mass. It cannot be dropped. Thus even the kinematics is a double with a retained interface factor, rather than the fixed-point-free double in the basic Majorana theorem. Each half also contains half the off-diagonal color modes and is not a rank-\(n\) BFSS system.

A bare antilinear block exchange would reverse the sign of the Yukawa term. Include total bosonic inversion to obtain the reflection-invariant candidate. For every color vector \(t\), define the antilinear \(*\)-automorphism

\[
\Theta(i)=-i,\qquad
\Theta(x_I(t))=-x_I(\mathcal Rt),\qquad
\Theta(P_I(t))=P_I(\mathcal Rt),\qquad
\Theta(\psi_\alpha(t))=\psi_\alpha(\mathcal Rt),
\qquad
\Theta^2=I,\quad \Theta(H_{N,m})=H_{N,m}.
\tag{4}
\]

The transformed CCR have the required sign because \(\Theta(i)=-i\); the CAR are preserved. This exchanges the two complete half algebras, including their Clifford generators. On the relative-center factor it fixes the bosonic coordinates, reverses their momenta, and reverses the Majoranas. The kinetic and mass terms are invariant. The quartic term is invariant under both \(\mathcal R\) and total inversion. In the Yukawa term, which has a purely imaginary coefficient multiplying one real bosonic coordinate and two Majoranas, complex conjugation and bosonic inversion contribute two minus signs. The real gamma matrices and invariant color structure constants then give the final equality in (4).

## Quartic sign and scalar witness

Choose \(h_0=I_n/\sqrt n\), and write \(\ell=\ell_0\), \(r=r_0\). They are orthonormal traceless Hermitian color matrices. In two spatial directions take \(X_1=x\ell+yr\), \(X_2=z\ell+wr\), with all other coordinates zero. Direct Pauli multiplication gives

\[
[\ell,r]=-\frac{i}{n}I_n\otimes\sigma_3,\qquad
\|[\ell,r]\|_{\rm HS}^2=\frac2n,\qquad
\frac N4\sum_{I,J}\|[X_I,X_J]\|_{\rm HS}^2
=2(xw-yz)^2.
\tag{5}
\]

The reflection sends \(x\) to \(-y\) and \(z\) to \(-w\). In particular, \(\Theta(x^2)=y^2\), \(\Theta(z^2)=w^2\), and \(\Theta(xz)=yw\). The across-reflection coefficient block of minus the quartic potential is therefore

\[
-V_{\rm restricted}
=-2\Theta(z^2)x^2-2\Theta(x^2)z^2
+4\Theta(xz)xz,\qquad
J^0\big|_{\{x^2,z^2\}}
=
\begin{pmatrix}0&-2\\-2&0\end{pmatrix},
\qquad
(1,1)J^0(1,1)^{\mathsf T}=-4.
\tag{6}
\]

This is an even-sector obstruction, so the Majorana twist does not change it. Subtracting constants from \(x^2,z^2\) changes only one-sided or scalar terms. No other term of the full Hamiltonian supplies the missing diagonal entries: the same-direction commutator is zero, the regulator and kinetic energy are quadratic, and the Yukawa term is linear in bosons with nontrivial Clifford degree. Additional polynomial or Clifford basis elements cannot turn a nonpositive principal block into a positive matrix.

There is also a direct ordinary-trace certificate. In every real bosonic coordinate use the two-dimensional span of the first two unit-width oscillator eigenfunctions, retain the entire fermionic space, and let \(\mathsf P\) be the resulting product projection. It is preserved by (4). Put \(H_c=\mathsf P H_{N,m}\mathsf P\), let \(\tau_c\) be the normalized ordinary matrix trace, and in one coordinate write

\[
q=\mathsf P_1x^2\mathsf P_1=
\begin{pmatrix}\frac12&0\\0&\frac32\end{pmatrix},
\qquad
B=q-I,\qquad
\tau_1(B)=0,\quad \tau_1(Bq)=\frac14,\qquad
A=B_x+B_z.
\tag{7}
\]

Then \(\Theta(A)=B_y+B_w\). Product trace and coordinate parity imply

\[
\tau_c(\Theta(A)A)=0,\qquad
\tau_c(\Theta(A)A\,H_c)
=2\left(\frac14\right)^2+2\left(\frac14\right)^2
=\frac14,
\qquad
\tau_c(\Theta(A)A\,e^{-\beta H_c})
=-\frac{\beta}{4}+O_{n,m}(\beta^2)<0
\tag{8}
\]

for sufficiently small positive \(\beta\). Only the \(2x^2w^2\) and \(2z^2y^2\) terms survive. The \(xz\,yw\) term vanishes by coordinate parity. Every other quartic monomial has insufficient selected degree on at least one side and is killed by the corresponding centered trace; kinetic and mass terms are one-sided. The Yukawa trace vanishes because every surviving Clifford bilinear has zero ordinary trace. Division by the positive partition function preserves the negative sign. This calculation retains the relative-center factor throughout.

The product compression is deliberately not a gauge-invariant cutoff. Equation (8) proves failure for this natural finite product compression of the actual Hamiltonian and verifies the sign obstruction without an unbounded trace expansion. It does not assert convergence of this negative form to a continuum singlet Gibbs form, or a rank-uniform temperature interval.

## Singlet limitation

The physical trace is \(\operatorname{Tr}(P_s\,\cdot\,e^{-\beta H_{N,m}})\), with the complete \(SU(N)\) singlet projector \(P_s\). This projector is reflection invariant, but its ordinary positivity is not the reflection-cone condition in (1). It does not factor across (3). For one spatial oscillator species, a normalized color vector \(v\in\mathfrak l\), and the complete gauge-invariant oscillator/exterior vacuum \(\Omega\), invariance of the adjoint metric gives

\[
P_s(b_v^\dagger)^2\Omega
=\frac1{N^2-1}\sum_{a=1}^{N^2-1}(b_a^\dagger)^2\Omega.
\tag{9}
\]

The input excites the left factor only; the output has nonzero right and relative-center components. Since \(P_s\Omega=\Omega\), (9) excludes a product of independent projectors on the three factors. Equivalently, full gauge projection couples the proposed halves and is not the faithful factorizing background required for the coupling-matrix characterization. Haar averaging a density matrix does not replace this support projection.

The proposed balanced color reflection therefore gives no rank comparison for the regulated ordinary singlet pressure. Its failure is already visible in an explicit quartic coupling and finite ordinary-trace witness; it is not inferred from a Euclidean sign problem. The calculation neither establishes an extensive reflection-positivity defect in the actual Gibbs state nor excludes other reflections or a nonfactorizing method.
