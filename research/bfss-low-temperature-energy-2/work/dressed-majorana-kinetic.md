# Full kinetic bound for a dressed Majorana

Status: a bound on the complete physical thermal commutator, including the second derivative and every ambient gauge direction. The Casimir estimate first gives an \(N^2\)-normalized bound; retaining the Clifford principal symbol improves the normalization to \(N\). Both have rank-uniform envelopes integrable at zero mass. This is stronger than the previous unweighted derivative-coefficient estimate, but it is not unscaled almost conservation and does not establish a thermal gap or parity-pairing theorem.

The [entry](../ENTRY.md) was reread in full. Use the source and one-particle conventions of [Dirac-filtered Majorana](dirac-filtered-majorana.md). The exact Casimir sum below controls the entire derivative layer; no probability estimate for the rank-two singular layer is assumed.

## Probe and norm

Let \(n=9(N^2-1)\), \(r=|X|\), \(W=Nr^2/2\), and let \(A=(i,a)\) index the \(n\) real matrix coordinates. For fixed spinor index \(\alpha\), put

\[
e(X)=\frac{c_\alpha(X)}{\sqrt{2W(X)}},
\qquad \|e(X)\|=1\quad(X\ne0),
\]

\[
P_a(X)=a(D_X^2+a)^{-1},
\qquad
S_{a,\alpha}=\sqrt2\,(P_ae)^{\mathsf T}\psi.
\]

Choose the same smooth scalar cutoff as in the exterior note and set

\[
\chi(X)=f\!\left(\frac{W}{N^2R^2}\right),
\qquad A_{a,R}=\chi S_{a,\alpha},
\qquad q=a^{-1}+R^{-2}.
\tag{1}
\]

The function \(f\) vanishes below one and equals one above two. Thus \(A_{a,R}\) is globally smooth, gauge invariant, Hermitian, odd, and has operator norm at most one. Define

\[
\|B\|_{\beta,s}^2
=\operatorname{Tr}(\rho_{N,\beta,s}B^*B).
\]

The thermal norm is taken on the original physical singlet Hilbert space.

## Casimir derivative sum

The one-particle matrix is linear in the matrix coordinates. Write

\[
D_A=\partial_A D_X=\Gamma^i\otimes\operatorname{ad}_{t^a}.
\]

The adjoint Casimir in the prescribed trace normalization gives the exact identity

\[
\boxed{\sum_A D_A^2=18N\,I.}
\tag{2}
\]

For \(b=\sqrt a\), let \(R_\pm=(D_X\pm ib)^{-1}\). Then

\[
P_a=\frac b{2i}(R_--R_+),
\qquad \|R_\pm\|\le b^{-1}.
\]

The first derivative is a difference of \(-R_\pm D_AR_\pm\). For any vector \(v\), (2) gives

\[
\sum_A\|R_\pm D_AR_\pm v\|^2
\le b^{-2}\sum_A\|D_AR_\pm v\|^2
\le18N b^{-4}\|v\|^2.
\]

Consequently

\[
\boxed{\sum_A(\partial_AP_a)^2\le\frac{18N}{a}I.}
\tag{3}
\]

Each derivative is Hermitian, so (3) is both a row and a column operator bound. The \(N\) factor replaces the \(N^2\) loss from summing individual derivative operator norms.

For the second derivative, the completely positive map

\[
\Phi(M)=\sum_A D_AMD_A
\]

has \(\|\Phi(M)\|\le18N\|M\|\), by (2). Since

\[
\Delta R_\pm=2R_\pm\Phi(R_\pm)R_\pm,
\]

one obtains

\[
\boxed{\|\Delta P_a\|\le\frac{36N}{a}.}
\tag{4}
\]

Neither (3) nor (4) assumes that \(D_X^2\) is close to color inertia or that its eigenvalues have a uniform gap.

## Complete first and second coefficient derivative

The map from the real configuration vector to \(c_\alpha/\sqrt N\) is an isometric linear embedding. Thus its normalized radial coefficient satisfies

\[
\sum_A\|\partial_Ae\|^2=\frac{n-1}{r^2},
\qquad
\Delta e=-\frac{n-1}{r^2}e.
\tag{5}
\]

Combining (3) with (5) gives

\[
\sum_A\|\partial_A(P_ae)\|^2
\le\frac{2(n-1)}{r^2}+\frac{36N}{a}.
\tag{6}
\]

The mixed second derivative is bounded by the row estimate (3):

\[
\left\|\sum_A(\partial_AP_a)(\partial_Ae)\right\|
\le\sqrt{\frac{18N(n-1)}{ar^2}}.
\]

Therefore

\[
\|\Delta(P_ae)\|
\le\frac{36N}{a}
+2\sqrt{\frac{18N(n-1)}{ar^2}}
+\frac{n-1}{r^2}.
\tag{7}
\]

On the support of \(\chi\), \(r^2\ge2NR^2\). Its derivatives obey

\[
|\nabla\chi|^2\le\frac{C_f}{NR^2},
\qquad
|\Delta\chi|\le\frac{C_fN}{R^2}.
\tag{8}
\]

For the first identity use \(|\nabla(W/(N^2R^2))|^2=2z/(NR^2)\) with \(z=W/(N^2R^2)\); the derivatives of \(f\) are supported in \(1\le z\le2\). The Laplacian additionally uses \(\Delta z=n/(NR^2)\).

Applying the product rule to \(\chi P_ae\), using (6)–(8), and absorbing \(1/(\sqrt aR)\) into \((a^{-1}+R^{-2})/2\), yields constants depending only on the chosen cutoff:

\[
\boxed{
\sum_A(\partial_AA_{a,R})^2\le C_fNq\,I,
\qquad
\|\Delta A_{a,R}\|\le C_fNq.
}
\tag{9}
\]

For the first formula, the square of each real Majorana linear combination is its coefficient norm squared divided by two. Thus the left side is a scalar multiplication operator; (9) is not a sum of unrelated operator-norm estimates.

These are full ambient derivatives. They include vertical gauge directions and all moving-frame effects. No horizontal restriction or deletion of a Gauss-constrained momentum is made. Gauge invariance of the probe ensures that the resulting commutator maps the physical space into itself; the estimates simply bound all physical ambient kinetic terms together.

## Actual thermal commutator

The quartic and scalar-mass potentials commute with the probe. Hence

\[
[H_s,A_{a,R}]=[T,A_{a,R}]+[F,A_{a,R}],
\]

\[
[T,A_{a,R}]
=-\frac1N\sum_A(\partial_AA_{a,R})\partial_A
-\frac1{2N}\Delta A_{a,R}.
\tag{10}
\]

For any physical form-core vector \(\Psi\), the first bound in (9) is a row-operator estimate:

\[
\left\|\sum_A(\partial_AA_{a,R})\partial_A\Psi\right\|^2
\le C_fNq\sum_A\|\partial_A\Psi\|^2.
\]

Equations (9)–(10), followed by \(\sum_A\|\partial_A\Psi\|^2=2N\langle T\rangle_\Psi\), therefore give

\[
\|[T,A_{a,R}]\Psi\|^2
\le C_fq\langle\Psi,T\Psi\rangle
+C_fq^2\|\Psi\|^2.
\tag{11}
\]

The exact Yukawa estimate from the preceding note is

\[
\|[F,A_{a,R}]\|\le\frac{\sqrt a}{2}.
\]

Apply (11) to the actual Gibbs spectral decomposition. The fixed-positive-mass weighted eigenfunction bounds justify the commutator on the eigenvectors and the thermal sum. With \(\tau_N=\langle T\rangle/N^2\), one obtains the new physical estimate

\[
\boxed{
\frac1{N^2}\|[H_s,A_{a,R}]\|_{\beta,s}^2
\le C_f\left(q\tau_N+\frac{q^2}{N^2}
+\frac a{N^2}\right).
}
\tag{12}
\]

This controls the complete squared thermal norm. In particular, it includes the second derivative in (10), rather than merely bounding a kinetic form change or an unweighted first-derivative coefficient.

## Mass rate and limitation

Take \(a=s^\kappa\), \(R^2=s^{-\delta}\), with \(0<\kappa<1/2\) and \(0<\delta<1\). For small \(s\), \(q\le2s^{-\kappa}\). The established actual thermal virial bound gives \(\tau_N\le C_I s^{-1/2}L(s)^{1/2}\). Thus

\[
\boxed{
\frac1{N^2}\|[H_s,A_{a,R}]\|_{\beta,s}^2
\le C_{I,f}\left[
s^{-\kappa-1/2}L(s)^{1/2}
+\frac{s^{-2\kappa}+s^\kappa}{N^2}\right].
}
\tag{13}
\]

Every term is integrable at zero, uniformly in rank and \(\beta\) in a compact positive interval. The spectral layer with derivative of size \(a^{-1/2}\) is included in this estimate; no claim that the layer has negligible Gibbs probability is needed.

One may simultaneously choose \(\delta>\kappa+1/2\). Then the exterior near-involution bound and the small Yukawa commutator from the preceding note hold along with (13). The stronger restriction \(\kappa<1/4\) needed there for a vanishing unweighted horizontal Lipschitz coefficient is not needed for the integrable full-commutator estimate (13).

The normalization in (12)–(13) is essential. The row estimate permits an unscaled thermal commutator norm of order \(N\). The following Clifford contraction improves this to an order-\(\sqrt N\) bound with a mass-dependent coefficient, but still does not establish unscaled almost conservation.

## Clifford principal contraction

Write \(A=A_{a,R}\), \(B_A=\partial_AA\), and \(H_{AB}=\partial_A\partial_BA\). All these are real Majorana linear combinations. The directional resolvent estimate

\[
\|dP_a[Y]\|\le\frac{\|D_Y\|}{\sqrt a},
\qquad \|D_Y\|\le3\sqrt2|Y|,
\]

together with the radial and cutoff derivatives shows that the scalar matrix

\[
g_{AB}=\frac12\{B_A,B_B\}
\]

satisfies \(0\le g\le C_fq I\). This uses the largest directional derivative, rather than the sum in (9).

A second use of the Casimir sum gives

\[
\boxed{
\sum_{A,B}H_{AB}^2\le C_fN^2q^2I.
}
\tag{14}
\]

Here is the derivative count. Each second derivative of a resolvent is the sum of \(R_\pm D_AR_\pm D_BR_\pm\) and its index exchange. Summing their squared actions on a vector and applying (2) twice gives at most \(C N^2b^{-6}\) times its norm squared. The factor \(b\) in \(P_a\) turns this into \(C N^2a^{-2}\). The terms where one derivative hits \(e\) are bounded by \((18N/a)(n-1)/r^2\), and the two derivatives of \(e\) have total squared norm at most \(C n^2/r^4\). On the exterior these are bounded by \(C N^2q^2\). The cutoff product terms satisfy the same bound by (8). As with (9), squaring a real Majorana linear combination gives a scalar coefficient norm; no fermion-space dimension enters (14).

Set \(L=\sum_AB_AP_A\), and define the anti-Hermitian matrices

\[
\Omega_{AB}=\frac12[B_A,B_B],
\qquad K_B=\sum_A\partial_A\Omega_{AB}.
\]

Integration by parts gives the exact identity

\[
\boxed{
L^*L=\sum_{A,B}P_Ag_{AB}P_B-i\sum_BK_BP_B,
\qquad \sum_B\partial_BK_B=0.
}
\tag{15}
\]

The antisymmetric second-order symbol cancels because \(\Omega_{AB}=-\Omega_{BA}\). The remaining first-order matrix term is retained. Explicitly,

\[
K_B=\frac12[\Delta A,B_B]
+\frac12\sum_A[B_A,H_{AB}].
\]

The scalar square bounds in (9), (14), and \((\Delta A)^2\le C_fN^2q^2I\) give

\[
\boxed{\sum_BK_B^*K_B\le C_fN^3q^3I.}
\tag{16}
\]

For example, the first commutator family is bounded by a constant times \((\sum_BB_B^2)(\Delta A)^2\). For the second, row Cauchy–Schwarz bounds \(\|\sum_AB_AH_{AB}\|^2\) by \((\sum_AB_A^2)(\sum_AH_{AB}^2)\); summing over \(B\) proves (16). The factor \(N^3\) is kept. No dimension-free absorption of this matrix term is assumed.

For a normalized physical core vector, (15)–(16) imply

\[
\|L\Psi\|^2
\le C_fNq\langle T\rangle_\Psi
+C_fN^2q^{3/2}\sqrt{\langle T\rangle_\Psi}.
\]

Use \([T,A]=-iL/N-(\Delta A)/(2N)\) and Young's inequality

\[
q^{3/2}\sqrt{\langle T\rangle_\Psi}
\le\frac q{2N}\langle T\rangle_\Psi+\frac N2q^2.
\]

This proves the stronger full kinetic form bound

\[
\boxed{
\|[T,A]\Psi\|^2
\le C_f\left(\frac qN\langle T\rangle_\Psi+Nq^2\right).
}
\tag{17}
\]

Consequently the complete actual thermal commutator satisfies

\[
\boxed{
\frac1N\|[H_s,A_{a,R}]\|_{\beta,s}^2
\le C_f\left(q\tau_N+q^2+\frac aN\right).
}
\tag{18}
\]

For the preceding parameter choice,

\[
\boxed{
\frac1N\|[H_s,A_{a,R}]\|_{\beta,s}^2
\le C_{I,f}\left[
s^{-\kappa-1/2}L(s)^{1/2}+s^{-2\kappa}
+\frac{s^\kappa}{N}\right],
\qquad 0<\kappa<\frac12.
}
\tag{19}
\]

This remains uniformly mass integrable. It improves the rank normalization in (13) by one power. The bound still allows the unscaled commutator to grow as \(\sqrt N\); it is not a low-frequency pairing result at temperature of order one.

## Vertical term and remaining target

The ambient estimates above include the nonhorizontal derivative exactly. Its relation to Gauss' law can be displayed without deleting it. In the notation of the aligned-derivative note, set

\[
G_A=D_Xc(e_A)-D_Ac(X),
\qquad h_a=D_X(D_X^2+a)^{-1}.
\]

The unrestricted derivative formula is

\[
\partial_A(P_ac)
=(2P_a-1)c(e_A)+E_a(D_A)D_Xc+h_aG_A.
\tag{20}
\]

Moreover,

\[
\sum_AG_AG_A^*
=4N|e_\alpha\rangle\langle e_\alpha|\otimes\mathcal I_X.
\]

Since \(\|h_a\|\le1/(2\sqrt a)\) and \(\operatorname{Tr}\mathcal I_X=2N|X|^2\), the last term in (20) has normalized Majorana derivative-square sum at most \(2N/a\), consistent with (9).

Its momentum contraction is not zero on physical states. One has

\[
\sum_AG_AP_A=2i\sqrt N\,e_\alpha\otimes G^{\rm orb},
\qquad G^{\rm orb}\Psi=-G^{\rm F}\Psi.
\]

Thus, in the normalized first-order probe, it becomes the right-ordered cubic fermion term

\[
-\frac{2i\sqrt N}{\sqrt W}
\sum_b\bigl(h_a(e_\alpha\otimes e_b)\bigr)^{\mathsf T}
\psi\,G_b^{\rm F}.
\tag{21}
\]

Gauss' law converts the orbital generator into a fermionic charge; it does not annihilate (21). Equations (9)–(19) retain it through the full ambient derivative bounds. Further improvement to unscaled almost conservation would require additional signed control of the matrix first-order term in (15), potentially using this physical charge structure.

For the original mass-response task, the result provides a controlled global kinetic estimate for the dressed bounded probe and makes the remaining loss explicit. The response still involves the radius-weighted probe \(\sqrt W A_{a,R}\), whose momentum and radius correlations are not bounded by (19) alone. No regulator-removal or thermal-coefficient conclusion is claimed.
