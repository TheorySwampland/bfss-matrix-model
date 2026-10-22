# Free fermion Casimir

Status: exact fermion covariance for every flavor-invariant density, and an explicit rank-uniform Casimir bound in the free physical thermal ensemble. The disconnected twisted boson contribution is retained; its nonpositive sign is essential. These statements extend the old [zero-occupation susceptibility](../../bfss-low-temperature-energy/work/mixed-yukawa-gain.md#exact-susceptibility). They do not control the interacting Yukawa susceptibility or a perturbation remainder.

## Convention

Put \(d=N^2-1\), use a real orthonormal adjoint basis, and normalize

\[
\{\psi_\alpha^b,\psi_\beta^c\}
=\delta_{\alpha\beta}\delta_{bc},
\qquad
\sum_{b,c}f^{abc}f^{a'bc}=2N\delta_{aa'}.
\]

For the intermediate algebra let the flavor count be \(m=16\), and write

\[
q_\alpha^a=\frac{i}{2}f^{abc}\psi_\alpha^b\psi_\alpha^c,
\qquad
Q_{\mathrm F}^a=\sum_{\alpha=1}^m q_\alpha^a,
\qquad
c=\frac{Nd}{4}.
\tag{1}
\]

Changing the common sign of the gauge generators changes none of the results. For a real symmetric flavor matrix \(\Gamma\), define

\[
B_\Gamma^a
=\frac{i}{2}f^{abc}\Gamma_{\alpha\beta}
\psi_\alpha^b\psi_\beta^c.
\tag{2}
\]

The nine BFSS matrices obey

\[
\operatorname{tr}\Gamma^I=0,
\qquad
\operatorname{tr}(\Gamma^I\Gamma^J)=16\delta_{IJ},
\qquad B_{Ia}=B_{\Gamma^I}^a.
\tag{3}
\]

Here \(\operatorname{tr}\) denotes a one-particle or flavor matrix trace; \(\operatorname{Tr}\) denotes a Hilbert-space trace.

## Flavor covariance

Let \(\rho\) be any normalized density invariant under flavor \(SO(16)\), and set

\[
C_\rho=\sum_a\langle(Q_{\mathrm F}^a)^2\rangle_\rho.
\]

No fermion gauge-singlet assumption is needed in this section. The exact single-flavor identity is

\[
\sum_a(q_\alpha^a)^2=c\,\mathbf 1.
\tag{4}
\]

To prove it, expand

\[
-\frac14 f^{abc}f^{ade}
\psi_\alpha^b\psi_\alpha^c\psi_\alpha^d\psi_\alpha^e.
\]

The Clifford degree-four coefficient vanishes by the Jacobi identity \(f^{a[bc}f^{de]a}=0\). Every degree-two coefficient vanishes because the remaining contraction is symmetric. The scalar coefficient is

\[
\frac18\sum_{a,b,c}(f^{abc})^2=\frac{Nd}{4}.
\]

This is an identity in the even Clifford algebra. It does not require factorizing the Hilbert space into individual real-flavor factors, including when \(d\) is odd.

Signed flavor permutations in \(SO(16)\) make all distinct-flavor contractions equal. Equations (1) and (4) therefore imply

\[
\sum_a\langle q_\alpha^a q_\beta^a\rangle_\rho
=
\begin{cases}
c,&\alpha=\beta,\\[2mm]
\displaystyle
\frac{C_\rho-mc}{m(m-1)},&\alpha\ne\beta.
\end{cases}
\tag{5}
\]

Every real symmetric \(\Gamma\) can be diagonalized by an \(SO(16)\) rotation: if an orthogonal eigenframe has determinant \(-1\), reverse one eigenvector. In that frame \(B_\Gamma^a=\sum_\alpha\lambda_\alpha q_\alpha^a\). Hence

\[
\boxed{
\sum_a\langle(B_\Gamma^a)^2\rangle_\rho
=
\frac{m^2c-C_\rho}{m(m-1)}
\operatorname{tr}\Gamma^2
+
\frac{C_\rho-mc}{m(m-1)}
(\operatorname{tr}\Gamma)^2 .
}
\tag{6}
\]

Polarization gives the corresponding symmetrized covariance by replacing \(\operatorname{tr}\Gamma^2\) with \(\operatorname{tr}(\Gamma\Lambda)\) and \((\operatorname{tr}\Gamma)^2\) with \(\operatorname{tr}\Gamma\,\operatorname{tr}\Lambda\).

Applying (6) to (3) gives the exact BFSS identity

\[
\boxed{
\sum_{I=1}^9\sum_a\langle B_{Ia}^2\rangle_\rho
=\frac{192}{5}Nd-\frac35 C_\rho .
}
\tag{7}
\]

For the maximally mixed fermion gauge-singlet state, \(C_\rho=0\), and (7) is the sum of the nine old susceptibilities. For the full maximally mixed fermion state, the distinct-flavor contraction is zero and \(C_\rho=16c=4Nd\), giving \(36Nd\) on the left side. These two checks also fix the normalization.

## Free physical ensemble

Let \(\mathcal N_{\mathrm B}\) be the total occupation operator of nine adjoint boson oscillators, and let \(P_{\mathrm{phys}}\) project onto the simultaneous gauge-singlet subspace of bosons and fermions. For \(0\le q<1\), define

\[
\rho_q=
\frac{P_{\mathrm{phys}}q^{\mathcal N_{\mathrm B}}}
{\operatorname{Tr}(P_{\mathrm{phys}}q^{\mathcal N_{\mathrm B}})},
\qquad
C(q)=\langle Q_{\mathrm F}^2\rangle_{\rho_q}.
\tag{8}
\]

The expression at \(q=0\) means the boson vacuum projection. For oscillator frequency \(M\) and inverse temperature \(\beta\), \(q=e^{-\beta M}\); the scalar zero-point factor cancels from (8). The free Hamiltonian and the physical projector commute with flavor \(SO(16)\), so (7) applies.

Gauss' law gives

\[
(Q_{\mathrm B}^a+Q_{\mathrm F}^a)P_{\mathrm{phys}}=0.
\]

The two charges act on separate factors, so their squared norms agree on physical states. In particular,

\[
C(q)=\langle Q_{\mathrm B}^2\rangle_{\rho_q}\ge0.
\tag{9}
\]

We next prove

\[
\boxed{
0\le C(q)\le
18Nd\,\frac{q}{(1-q)^2}.
}
\tag{10}
\]

## Twisted boson estimate

For \(U\in SU(N)\), write \(R=\operatorname{Ad}(U)\) as a real orthogonal \(d\times d\) matrix. Let \(T^a\) be the Hermitian adjoint generators in this basis. They are purely imaginary and antisymmetric, and

\[
\sum_a\operatorname{tr}[(T^a)^2]=2Nd.
\tag{11}
\]

The boson and fermion characters entering the physical projection are

\[
\mathcal B_q(U)=\det(1-qR)^{-9},
\qquad
\mathcal F(U)=\det(1+R)^8.
\tag{12}
\]

The fermion formula follows by choosing eight complex adjoint flavors. The group action preserves this polarization and has no vacuum charge. Both quantities in (12) are real and nonnegative; \(\mathcal B_q(U)>0\) for \(q<1\). This follows either from the conjugate pairs of eigenvalues of \(R\), or directly from the displayed determinants and their powers. Thus

\[
\operatorname{Tr}(P_{\mathrm{phys}}q^{\mathcal N_{\mathrm B}})
=\int_{SU(N)}\mathcal F(U)\mathcal B_q(U)\,dU
>0.
\tag{13}
\]

Put

\[
\nu=qR(1-qR)^{-1},
\qquad
1+\nu=(1-qR)^{-1}.
\tag{14}
\]

This matrix is real, although it is generally neither symmetric nor positive. Its norms satisfy

\[
\|\nu\|\le\frac{q}{1-q},
\qquad
\|1+\nu\|\le\frac1{1-q}.
\tag{15}
\]

For a fixed color index \(a\), insert \(e^{sQ_{\mathrm B}^a}\) into the twisted boson trace. In a neighborhood of \(s=0\), its determinant is

\[
\det(1-qR e^{sT^a})^{-9}.
\]

The first logarithmic derivative at zero is \(9\operatorname{tr}(\nu T^a)\), and the second is

\[
9\operatorname{tr}\bigl[\nu T^a(1+\nu)T^a\bigr].
\]

Consequently the ordinary second derivative, which inserts \((Q_{\mathrm B}^a)^2\), contains the square of the first derivative as well. Summing over \(a\) yields the exact formula

\[
\begin{aligned}
K_q(U)
&:=
\frac{\operatorname{Tr}_{\mathrm B}
 (Q_{\mathrm B}^2q^{\mathcal N_{\mathrm B}}\widehat U_{\mathrm B})}
{\mathcal B_q(U)}
\\
&=
9\sum_a\operatorname{tr}
 \bigl[\nu T^a(1+\nu)T^a\bigr]
+
81\sum_a\bigl[\operatorname{tr}(\nu T^a)\bigr]^2.
\end{aligned}
\tag{16}
\]

The second term is the disconnected contribution from the total mean boson charge. It need not vanish. Since \(\nu\) is real and \(T^a\) is purely imaginary, \(\operatorname{tr}(\nu T^a)\) is purely imaginary. Therefore

\[
81\sum_a[\operatorname{tr}(\nu T^a)]^2\le0.
\tag{17}
\]

The connected term is real and obeys, by Hilbert–Schmidt Cauchy–Schwarz,

\[
\begin{aligned}
\left|
\operatorname{tr}[\nu T^a(1+\nu)T^a]
\right|
&\le
\|\nu T^a\|_{\mathrm{HS}}
\|(1+\nu)T^a\|_{\mathrm{HS}}
\\
&\le
\|\nu\|\,\|1+\nu\|\operatorname{tr}[(T^a)^2]
\\
&\le
\frac{q}{(1-q)^2}\operatorname{tr}[(T^a)^2].
\end{aligned}
\tag{18}
\]

Equations (11) and (16)–(18) give the pointwise upper bound

\[
K_q(U)\le18Nd\,\frac{q}{(1-q)^2}.
\tag{19}
\]

Multiplying by the nonnegative weight \(\mathcal F(U)\mathcal B_q(U)\), integrating over Haar measure, and using (9) proves (10). No Haar integration by parts or cancellation estimate is required. In particular, the disconnected term has not been discarded as zero or bounded by its absolute value.

## Yukawa consequence

Combining (7) with (10), and retaining positivity when the displayed lower estimate becomes negative, gives

\[
\boxed{
Nd\,\max\left\{
0,\,
\frac{192}{5}
-\frac{54}{5}\frac{q}{(1-q)^2}
\right\}
\le
\sum_{I,a}\langle B_{Ia}^2\rangle_{\rho_q}
\le
\frac{192}{5}Nd.
}
\tag{20}
\]

Thus the normalized fermion-bilinear second moment approaches its fermion-singlet value with an explicit \(O(q)\) bound uniform in rank:

\[
0\le
\frac{192}{5}
-\frac1{Nd}\sum_{I,a}\langle B_{Ia}^2\rangle_{\rho_q}
\le
\frac{54}{5}\frac{q}{(1-q)^2}.
\tag{21}
\]

The same identity and bound hold for the fermion marginal of the full free physical density, which generally includes charged fermion sectors paired with charged boson sectors.

## Limitation

The estimate concerns the free physical ensemble. The interacting BFSS Yukawa term preserves \(\operatorname{Spin}(9)\), but not the full flavor \(SO(16)\) symmetry used in (5)–(7), so (7) is not asserted for the interacting Gibbs density.

Even in the free physical ensemble, the bosons and fermions are correlated by the gauge projection. Equation (20) bounds the unweighted fermion observable \(\sum B_{Ia}^2\); it does not factor a mixed expectation such as \(\langle X_I^aX_J^bB_{Ia}B_{Jb}\rangle\). It also does not bound the imaginary-time ordered cumulants or their remainder uniformly in rank. These are separate steps needed to convert the present exact moment into a controlled interacting large-mass expansion or a fixed-mass planar limit.
