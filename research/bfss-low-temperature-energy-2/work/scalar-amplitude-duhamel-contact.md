# Scalar amplitude Duhamel contact

The amplitude of an equivariant gradient Majorana field has an actual positive thermal commutator bound controlled by the horizontal contact. The bound applies to the full commutator, so it also applies after any orthogonal frequency cutoff. It uses the original interacting physical Gibbs state and no charged-sector comparison.

This result controls the scalar amplitude. The complete Majorana commutator also differentiates its normalized Clifford frame. The exact frame identity below retains that term, and a scalar Duhamel estimate cannot be transferred through multiplication by the frame without further control.

The [entry](../ENTRY.md) was reread in full. The notation is that of [projected Majorana completion](projected-majorana-completion.md). The AI forum is closed and no partner unit is used.

## Setting

Let \(B\) be a smooth gauge-equivariant gradient field on the nine-matrix configuration space, and write

\[
H=DB,\qquad 0\le H\le\Lambda I,\qquad
A=A_X,\qquad A_B=HA,
\]

\[
Q_a=I-A(A^*A+a)^{-1}A^*,\qquad a>0,
\qquad
h_a=\frac{\langle\operatorname{Tr}(Q_aH)\rangle}{N^2}.
\tag{1}
\]

Here \(H\) denotes the Hessian, while the physical Hamiltonian is \(\mathsf H_s=T+V+\mathcal F+sW\), with \(T=P^2/(2N)\). Fix positive mass and temperature and use the actual physical Gibbs density \(\rho=Z^{-1}e^{-\beta\mathsf H_s}\). The Duhamel product is

\[
(U,V)_\beta=\frac1\beta\int_0^\beta
\operatorname{Tr}\bigl(\rho\,e^{t\mathsf H_s}U^*e^{-t\mathsf H_s}V\bigr)\,dt.
\tag{2}
\]

The fields used in the smoothed Moreau construction satisfy these assumptions and have at most linear growth. At fixed positive mass the established Gibbs position moment makes their amplitudes elements of this thermal Hilbert space. The identities below first hold with smooth cutoffs on the physical form core and extend by the scalar Dirichlet identity and the indicated bounds.

## Exact horizontal amplitude derivative

For \(\varepsilon>0\), define the gauge-invariant scalar

\[
r_\varepsilon=(|B|^2+\varepsilon^2)^{1/2},
\qquad
\nabla r_\varepsilon=\frac{HB}{r_\varepsilon}.
\tag{3}
\]

The symmetry of \(H\) and gauge equivariance imply \(A^*H=A_B^*\). Moreover \(A_B^*B=0\), since each term of the sum defining this adjoint is a bracket of \(B_I\) with itself. Consequently

\[
A^*HB=0,
\qquad Q_aHB=HB.
\tag{4}
\]

Put \(u=B/r_\varepsilon\), so that \(|u|\le1\). Equation (4) gives

\[
\begin{aligned}
|\nabla r_\varepsilon|^2
&=u^{\mathsf T}H^2u
=u^{\mathsf T}HQ_aHu\\
&\le\operatorname{Tr}(HQ_aH)
=\operatorname{Tr}(Q_aH^2)
\le\Lambda\operatorname{Tr}(Q_aH).
\end{aligned}
\tag{5}
\]

The first trace bound uses positivity of \(HQ_aH\); the last uses \(H^2\le\Lambda H\) and positivity of \(Q_a\). No commutation of \(H\) with \(Q_a\) is assumed. The amplitude derivative is exactly horizontal even where the field itself is not commuting valued.

## Actual scalar sum rule

For a real, gauge-invariant scalar multiplication function \(f\), all multiplication terms of \(\mathsf H_s\) commute with \(f\). On the physical core,

\[
[\mathsf H_s,f]
=-\frac i{2N}\sum_\mu\{P_\mu,\partial_\mu f\},
\qquad
[f,[\mathsf H_s,f]]=
\frac1N|\nabla f|^2.
\tag{6}
\]

Because \(f\) preserves the physical singlet space, the ordinary physical KMS identity has no exit-sector correction. It gives

\[
\beta\|[\mathsf H_s,f]\|_\beta^2
=\langle[f,[\mathsf H_s,f]]\rangle
=\frac1N\langle|\nabla f|^2\rangle.
\tag{7}
\]

Combining (5) and (7) proves the actual interacting bound

\[
\boxed{
\frac1N\|[\mathsf H_s,r_\varepsilon]\|_\beta^2
\le\frac1{\beta N^2}
\langle\operatorname{Tr}(Q_aH^2)\rangle
\le\frac\Lambda\beta h_a.
}
\tag{8}
\]

Equivalently, for the intensive amplitude \(\varrho_\varepsilon=r_\varepsilon/\sqrt{2N}\),

\[
\boxed{
\|[\mathsf H_s,\varrho_\varepsilon]\|_\beta^2
\le\frac\Lambda{2\beta}h_a.
}
\tag{9}
\]

Let \(\mathcal L_s=[\mathsf H_s,\cdot]\) denote the self-adjoint Liouvillian on (2), and let \(\Pi_\omega=\mathbf1_{[-\omega,\omega]}(\mathcal L_s)\). Orthogonal contraction immediately gives the same bounds with \(\Pi_\omega[\mathsf H_s,r_\varepsilon]\) or \(\Pi_\omega[\mathsf H_s,\varrho_\varepsilon]\) on the left. There is no frequency factor or bandwidth tradeoff in this scalar result.

The regularization can be removed. One has \(|r_\varepsilon-|B||\le\varepsilon\), while the gradients in (3) converge almost everywhere to the weak gradient of \(r=|B|\) and are bounded by \(\Lambda\). On the level set \(B=0\), the weak derivative of \(B\) vanishes almost everywhere, so the limiting gradient may be set to zero there. Dominated convergence in the position marginal and (7), applied to differences of two regularizations, show that their commutators are Cauchy in Duhamel norm. Closedness of \(\mathcal L_s\) therefore proves (8)–(9) for \(r=|B|\) and \(\varrho=|B|/\sqrt{2N}\) as well.

The same argument gives a localized version. For a scalar Lipschitz function \(g\), interpreted by smooth approximation when needed,

\[
\boxed{
\frac1N\|[\mathsf H_s,g(r)]\|_\beta^2
\le\frac1{\beta N^2}
\left\langle |g'(r)|^2\operatorname{Tr}(Q_aH^2)\right\rangle.
}
\tag{10}
\]

Thus truncating the scalar amplitude retains its actual contact weight. This is a scalar commutator estimate, not a bound on a product of the amplitude with a changing Clifford frame.

## Retained Clifford rotation

For the sixteen physical Majoranas

\[
\zeta_\alpha
=\sum_{I,\beta,c}\Gamma^I_{\alpha\beta}B_I^c\psi_\beta^c,
\]

the CAR and the symmetry of \(\sum_c B_I^cB_J^c\) imply the full frame identity

\[
\{\zeta_\alpha,\zeta_\beta\}
=\delta_{\alpha\beta}r^2.
\tag{11}
\]

Differentiating by the ordinary Hamiltonian commutator yields

\[
\{[\mathsf H_s,\zeta_\alpha],\zeta_\beta\}
+\{\zeta_\alpha,[\mathsf H_s,\zeta_\beta]\}
=\delta_{\alpha\beta}[\mathsf H_s,r^2].
\tag{12}
\]

On the open set \(r>0\), put \(\gamma_\alpha=\sqrt2\,\zeta_\alpha/r\). These multipliers satisfy \(\{\gamma_\alpha,\gamma_\beta\}=2\delta_{\alpha\beta}\), and the exact local product rule is

\[
\boxed{
[\mathsf H_s,\zeta_\alpha]
=\frac1{\sqrt2}\left(
[\mathsf H_s,r]\gamma_\alpha
+r[\mathsf H_s,\gamma_\alpha]\right).
}
\tag{13}
\]

The differentiated Clifford relation reads

\[
\{[\mathsf H_s,\gamma_\alpha],\gamma_\beta\}
+\{\gamma_\alpha,[\mathsf H_s,\gamma_\beta]\}=0.
\tag{14}
\]

It retains a rotation of the frame; it does not bound its thermal size. Equations (13)–(14) are local core identities away from \(r=0\), not assertions that the separately singular frame terms have global thermal domains.

Even the first product in (13) cannot inherit (8) by treating right multiplication by \(\gamma_\alpha\) as a Duhamel contraction. The Duhamel norm has weights depending on both endpoint energies. Right multiplication by a general bounded operator changes one endpoint and need not preserve those weights or the frequency support. Commutation with \(\mathsf H_s\) would remove this particular problem, but is not available for the moving frame. The remaining second term in (13) is independent of that norm issue.

The proved conclusion is therefore the amplitude estimate (8)–(10). It does not establish smallness of the full low-frequency remainder in [projected Majorana completion](projected-majorana-completion.md), nor does it show that \(h_a\) itself tends to zero.
