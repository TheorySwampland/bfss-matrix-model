# Center gradient KMS defect

An invariant scalar center coordinate gives a rank-linear contact in the signed supercharge pairing, with one exact remaining term: the imaginary-time rotation of its differentiated Clifford coefficient. This avoids a charged scalar KMS step and makes the failure of naive multiplication through the Duhamel product explicit. It does not bound that rotation term or identify the gradient kinetic operator with the geometric center kinetic operator.

The [entry](../ENTRY.md) was read in full. The physical scalar sum rule is in [scalar amplitude Duhamel contact](scalar-amplitude-duhamel-contact.md); the moving coordinate geometry is in [center scalar frame](center-scalar-frame.md). The signed pairing being targeted is [centroid center pairing, equation (10)](centroid-center-pairing.md#signed-full-supercharge-pairing). The following is a new algebraic reduction, without a separately commissioned independent review.

## Physical coordinate

Fix the original physical singlet Gibbs state at positive mass,

\[
\mathsf H_s=Q_\alpha^2+sW,
\qquad
\rho=Z^{-1}e^{-\beta\mathsf H_s}.
\tag{1}
\]

The equality in (1) is on the physical space. Let \(z_a\), \(1\le a\le r\), be real gauge-invariant scalar multiplication functions. Initially take them smooth and compactly supported, so every coefficient below has a common physical form domain. Use the bilinear Duhamel product

\[
\mathscr D(A,B)=\frac1\beta\int_0^\beta
\operatorname{Tr}(\rho A(t)B)\,dt,
\qquad A(t)=e^{t\mathsf H_s}Ae^{-t\mathsf H_s}.
\tag{2}
\]

For each spinor label define the Hermitian operators

\[
\begin{aligned}
d_{a,\alpha}
&=i\sqrt N[Q_\alpha,z_a]
=\sigma_\alpha\cdot\nabla z_a,\\
P_a&=iN[\mathsf H_s,z_a]
=\frac12\{\nabla z_a,P\},\\
K^z_\alpha
&=\frac1{2\sqrt N}\sum_a\{d_{a,\alpha},P_a\}.
\end{aligned}
\tag{3}
\]

Here the last anticommutator in the expression for \(P_a\) contracts configuration indices. Since the scalar mass term commutes with \(z_a\), the full supercharge square gives the exact relation

\[
\boxed{\{Q_\alpha,d_{a,\alpha}\}=P_a/\sqrt N.}
\tag{4}
\]

Gauge invariance of \(z_a\) is essential: all operators in (3) preserve singlets. Fixed-color Cartesian coordinates do not have this property; their [charged exit-sector correction](charged-scalar-fsum.md) cannot be omitted.

## Signed transfer

For Hermitian \(d,P,Q\), cyclicity with the Gibbs weight gives

\[
\operatorname{Tr}(\rho d(t)P(t)Q)
=\operatorname{Tr}(\rho P(t)Qd(t-\beta)).
\tag{5}
\]

Consequently there is an exact identity

\[
\begin{aligned}
\mathscr D(\{d,P\},Q)
-\mathscr D(P,\{Q,d\})
=\frac1\beta\int_0^\beta
\Big\langle
P(t)[d(t)-d]Q
+P(t)Q[d(t-\beta)-d]
\Big\rangle\,dt.
\end{aligned}
\tag{6}
\]

It does not require \(Q\) to commute with the Hamiltonian. Substituting (4), followed by the physical scalar f-sum,

\[
\mathscr D(P_a,P_a)
=\frac N\beta\langle|\nabla z_a|^2\rangle,
\tag{7}
\]

proves

\[
\boxed{
\operatorname{Re}\mathscr D(K^z_\alpha,Q_\alpha)
=\frac1{2\beta}\sum_a\langle|\nabla z_a|^2\rangle
+R^z_\alpha,
}
\tag{8}
\]

with the complete signed defect

\[
\boxed{
\begin{aligned}
R^z_\alpha
=\frac1{2\sqrt N\,\beta}\operatorname{Re}
\sum_a\int_0^\beta
\Big\langle
P_a(t)[d_{a,\alpha}(t)-d_{a,\alpha}]Q_\alpha\\
{}+P_a(t)Q_\alpha[d_{a,\alpha}(t-\beta)-d_{a,\alpha}]
\Big\rangle\,dt.
\end{aligned}
}
\tag{9}
\]

Equivalently,

\[
d(t)-d=\int_0^t[\mathsf H_s,d](u)\,du,
\qquad
d(t-\beta)-d=-\int_{t-\beta}^0[\mathsf H_s,d](u)\,du.
\tag{9a}
\]

This produces two signed time triangles, one with \(0\le u\le t\le\beta\) and one with \(t-\beta\le u\le0\). Neither triangle is discarded.

These formulas can be read through finite energy cutoffs of the displayed trace products and then their common limit. Smooth compact coefficients at fixed positive mass give the usual differentiated heat-trace domain. For nonsmooth or unbounded center labels, the corresponding cutoff limit is an additional requirement, rather than a consequence of (8).

## Center contact and comparison

On a smooth single-active centroid branch, take the labeled scalar center coordinates from the natural frame,

\[
z_a=\langle e_a,B\rangle,
\qquad \nabla z_a=He_a,
\qquad H=DB,
\qquad 0\le H\le\Lambda I.
\]

There are \(r=9(k-1)\) such coordinates. Where they are defined,

\[
\sum_a|\nabla z_a|^2
=\operatorname{Tr}(\Pi H^2\Pi)
\le\Lambda^2r.
\tag{10}
\]

Thus the normalized spin-averaged contact in (8) is at most
\(\Lambda^2r/(2\beta N^2)\), hence vanishes at fixed positive mass when \(r\le9(N-1)\) and the derivative bound is uniform in rank.

For an actual globally defined cutoff \(\widetilde z_a=fz_a\), supported within this branch, the retained contact obeys instead

\[
\sum_a|\nabla\widetilde z_a|^2
\le2\Lambda^2r f^2+2|z|^2|\nabla f|^2.
\tag{11}
\]

The second term is a genuine branch-boundary cost. No global branch cover or removal of that term has been established here.

In fact \(K^z_\alpha=K_{M,\alpha}\) exactly, with \(M=\sum_a\nabla z_a\otimes\nabla z_a\): expanding the two anticommutators in (3) gives the zeroth-order coefficient \(-i\sigma_\alpha\cdot\operatorname{div}M/(2\sqrt N)\) as well as its principal term. Thus the uncut branch has \(M=H\Pi H\). The geometric operator in the existing center pairing uses \(\Pi\). Replacing one by the other requires the complete gauge and relative-displacement comparison, with these coefficient derivatives retained. Equation (10) alone does not prove such a comparison.

If \(d_{a,\alpha}\) commutes with \(\mathsf H_s\), its contribution to (9) vanishes. A small norm of the coefficient \(d_{a,\alpha}\), or commutation of \(Q_\alpha\) with the Hamiltonian, is not that hypothesis. The actual retained target is the spin-averaged signed sum of (9), together with the operator comparison and the cutoff term in (11).

## Oscillator calibration

The rotation defect is already present in a confining supersymmetric oscillator. This is a calibration of (8), not the BFSS Hamiltonian. Set \(N=1\),

\[
Q=\frac{\sigma_1p+\sigma_2\omega x}{\sqrt2},
\qquad
\mathsf H=Q^2
=\frac12(p^2+\omega^2x^2+\omega\sigma_3),
\qquad z=x.
\]

Then \(d=\sigma_1/\sqrt2\), \(P=p\), and \(K^z=\sigma_1p/\sqrt2\). Although \([\mathsf H,Q]=0\), the coefficient \(d\) rotates under \(\mathsf H\). Direct oscillator and two-level traces give

\[
\operatorname{Re}\mathscr D(K^z,Q)
=\frac12\langle p^2\rangle+
\frac\omega4\langle\sigma_3\rangle
=\frac\omega{2\sinh(\beta\omega)}.
\]

The scalar contact is \(1/(2\beta)\). Therefore

\[
\boxed{R^z=
\frac\omega{2\sinh(\beta\omega)}-
\frac1{2\beta}.}
\tag{12}
\]

This nonzero correction includes the quantum potential contribution; replacing the pairing by \(\langle p^2\rangle/2\) would itself be incorrect. In the BFSS center problem, (9) supplies the corresponding complete signed quantity to estimate. It is not controlled by the scalar f-sum alone.
