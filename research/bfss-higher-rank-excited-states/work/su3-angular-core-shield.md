# SU(3) angular core shield

Date: 2026-10-25. Batch: 100. The complete high ordinary angular part of the actual fixed-core resolvent has an inverse-height-free bound at the active height. The proof constructs a physical ball-three Dirichlet response and keeps its literal exponentially small cutoff source in the unrestricted full resolvent. The normalized unit-sphere matching inverse is also bounded on this whole angular range at that height. These results do not exclude a point state in that range: its fixed-core pole residue is exponentially small, while the accepted growing observation still captures it with a polynomial margin.

The research [entry](../ENTRY.md) was read fully, together with the current [status](../STATUS.md). The complete angular form and Clifford constant are accepted from [complete angular exclusion](su3-complete-angular-exclusion.md); the full physical observation is accepted from [linear energy capture](su3-linear-energy-capture.md). The exact normalized matching identity is the one in [compact volume escape](su3-compact-volume-escape.md). The companion [growing observation escape](su3-growing-observation-escape.md) supplies a separate radius-explicit estimate. No earlier coefficient or capture certificate is rerun. These deductions await independent review.

## Complete ordinary projection

Let \(H=H_3^{\rm phys}\) be the original nonnegative physical operator on the complete gauge-singlet Clifford space. Its Cartesian expression and pointwise bounds are

\[
H=-\frac12\Delta+V+F,\qquad
V\ge0,\qquad \|F(X)\|\le28\rho,\qquad \rho=|X|.
\tag{1}
\]

Put \(p=1+M\), with \(M\ge1\), and let \(Q_N\) be the ordinary Spin(9) projection onto every isotype satisfying

\[
\lambda_1\ge96+N,\qquad N\ge64\sqrt p.
\tag{2}
\]

This projection retains all lower rows, magnetic components, physical multiplicities, fermion parities and child channels. It is not a full-sphere harmonic cutoff. Radial multipliers, \(H\), the physical Dirichlet ball and the unit-sphere trace commute with this ordinary decomposition.

The accepted angular argument gives, for every physical \(u=Q_Nu\) supported in \(B_3\),

\[
\|\nabla u\|^2\ge\frac{N^2}{9}\|u\|^2.
\tag{3}
\]

Indeed the ordinary Casimir controls the total spatial generators from below, the complete Clifford contribution has direct-sum norm at most \(96\), and the orbital generators obey \(\sum_{I<J}|L_{IJ}u|^2\le\rho^2|\nabla u|^2\). The orthogonal sum over all admitted ordinary labels introduces no multiplicity factor.

Let \(H_D\) be the full physical Dirichlet operator in \(B_3\), restricted only by \(Q_N\). For \(E\le M\), write \(k_E=q_{H_D}-E\|\cdot\|^2\). Since \(E+84\le N^2/36\), equation (3) proves both bounds

\[
\boxed{
k_E[u]\ge\frac{N^2}{36}\|u\|^2,
\qquad
k_E[u]\ge\frac14\|\nabla u\|^2.
}
\tag{4}
\]

The nonnegative quartic term is kept. The full Yukawa term is bounded below by \(-84\) only on this actual ball. No global unweighted kinetic estimate is assumed.

## Actual Dirichlet response and its outer tail

Fix a real radial multiplier \(0\le\chi\le1\) supported in \(B_1\), and let

\[
z=E+i\zeta,\qquad E\in[M/2,M],\qquad 0<\zeta\le1,
\qquad
g=(H_D-z)^{-1}\chi Q_Nf.
\tag{5}
\]

Equation (4) and the real part of the Dirichlet equation imply

\[
\|g\|\le\frac{36}{N^2}\|f\|,
\qquad
\|\nabla g\|\le\frac{12}{N}\|f\|.
\tag{6}
\]

An actual forbidden collar gives exponential decay beyond the source. Put \(t(r)=\|\mathbf1_{\{\rho\ge r\}}g\|^2\). For \(r\ge1\), choose a Lipschitz radial multiplier \(\eta\) which is zero below \(r\), one above \(r+\delta\), and has derivative at most \(\delta^{-1}\). The vector \(\eta g\) remains in the actual Dirichlet form domain. Since \(\eta\chi=0\), its exact localized equation is

\[
k_E[\eta g]=\frac12\|\nabla\eta\,g\|^2.
\tag{7}
\]

Choose \(\delta=12/N\). Equations (4) and (7), with the transition support retained, give

\[
\frac{N^2}{36}t(r+\delta)
\le\frac{N^2}{288}\bigl(t(r)-t(r+\delta)\bigr),
\qquad
t(r+\delta)\le\frac19t(r).
\tag{8}
\]

Iterate \(j=\lfloor N/24\rfloor\) times from \(r=1\). The last inner endpoint is at most \(3/2\), and \(t\) decreases. Thus

\[
\boxed{
\|\mathbf1_{\{\rho\ge3/2\}}g\|
\le3e^{-N/32}\|g\|
\le\frac{108}{N^2}e^{-N/32}\|f\|.
}
\tag{9}
\]

Here \(3^{-j}\le3e^{-(\log3)N/24}\le3e^{-N/32}\). This argument uses the complete physical operator in the collar; it does not replace it by a radial scalar equation.

For later derivatives, take another radial multiplier equal to zero below \(3/2\), one above \(2\), with derivative at most \(2\). The same exact homogeneous localization, \(F\ge-84\), and \(2(E+86)\le N^2\) give

\[
\|\nabla g\|_{\rho\ge2}
\le N\|g\|_{\rho\ge3/2}.
\tag{10}
\]

Every derivative used here lies inside the Dirichlet ball. Smooth approximation of the Lipschitz multipliers preserves the displayed estimates.

## Full exterior reinjection

Choose a fixed smooth radial \(\theta\), equal to one below \(2\) and zero above \(5/2\), with \(|\nabla\theta|\le4\) and \(|\Delta\theta|\le256\). A smoothed rescaled quintic switch has these bounds. Extend \(v=\theta g\) by zero to the full physical space. Its actual source equation is

\[
(H-z)v=\chi Q_Nf+r(z)f,
\qquad
r(z)f=[H,\theta]g
=-\nabla\theta\cdot\nabla g-\frac12(\Delta\theta)g.
\tag{11}
\]

The cutoff removes the artificial boundary before reinjection. Local regularity places \(v\) in the full operator domain for the \(L^2\) input in (5). Equations (9)--(10) give

\[
\boxed{
\|r(z)\|\le\frac{2^{10}}{N}e^{-N/32}.
}
\tag{12}
\]

In detail, the residual is at most \((4N+128)\|g\|_{\rho\ge3/2}\le6N\|g\|_{\rho\ge3/2}\). The resulting coefficient \(648\) is below \(2^{10}\).

Let \(R_H(z)=(H-z)^{-1}\). The exact physical correction and its compact compression are

\[
R_H(z)\chi Q_N
=\theta(H_D-z)^{-1}\chi Q_N-R_H(z)r(z),
\qquad
\chi R_H(z)\chi Q_N
=\chi(H_D-z)^{-1}\chi Q_N-\chi R_H(z)r(z).
\tag{13}
\]

The last term retains the whole exterior, every possible point pole and every child continuum. Using only the unrestricted selfadjoint bound \(\|R_H(z)\|\le\zeta^{-1}\) proves

\[
\boxed{
\|\chi R_H(E+i\zeta)\chi Q_N\|
\le\frac{36}{N^2}
+\frac{2^{10}}{N\zeta}e^{-N/32}.
}
\tag{14}
\]

This is an actual full-resolvent bound. In particular it is not inferred from smallness of a core conormal sandwich.

At the unchanged active height

\[
\zeta_M=2^{-19500}\sqrt M\,p^{-5},
\tag{15}
\]

one has \(2^{10}Ne^{-N/32}\le\zeta_M\) whenever \(M\ge2^{30}\) and \(N\ge64\sqrt p\). To see this, \(Ne^{-N/32}\) decreases for \(N\ge32\), so it suffices to use \(N=64\sqrt p\). After taking logarithms, the sufficient inequality is \(19517\log2+5\log p\le2\sqrt p\), which holds at this onset and improves thereafter. Therefore

\[
\boxed{
\|\chi R_H(E+i\zeta_M)\chi Q_N\|
\le\frac{64}{N^2},
\qquad M\ge2^{30},\quad N\ge64\sqrt p.
}
\tag{16}
\]

The reflected-height bound follows by adjunction. No claim is made that (16) stays uniform as \(\zeta\downarrow0\) with \(M,N\) fixed.

## Entire normalized boundary response in the same range

Let \(\Sigma=S^{71}\), \(A_\Sigma=(1-\Delta_\Sigma)^{1/2}\), and \(\Gamma=A_\Sigma^{1/2}\tau_\Sigma\). The actual normalized matching inverse is

\[
\mathsf M(z)^{-1}=\Gamma R_H(z)\Gamma^*,
\qquad
\mathsf M=A_\Sigma^{-1/2}(\Lambda_{\rm int}+\Lambda_{\rm ext})A_\Sigma^{-1/2}.
\tag{17}
\]

The ordinary projection on boundary data is also denoted by \(Q_N\). No high full-sphere Schur return has been discarded in (17).

Let \(T=\|\Gamma(H+1)^{-1/2}\|\), a fixed physical trace constant. Let \(C_D\ge1\) be a fixed ball-three trace constant such that \(\|\Gamma u\|\le C_Dk_E[u]^{1/2}\) on the high ordinary Dirichlet form domain. Such a constant independent of \(E,N\) follows from (4): the full \(H^1\) norm is bounded by a fixed multiple of \(k_E^{1/2}\), and the trace is on the fixed interior sphere.

For a boundary input \(h=Q_Nh\), set \(g_D=(H_D-z)^{-1}\Gamma^*h\), in the physical form-dual sense. Taking the real part of its weak equation proves

\[
k_E[g_D]^{1/2}\le C_D\|h\|,
\qquad
\|g_D\|\le\frac{6C_D}{N}\|h\|,
\qquad
\|\Gamma g_D\|\le C_D^2\|h\|.
\tag{18}
\]

The source is supported on \(\rho=1\), so the exact homogeneous collar calculation (7)--(10) applies outside that sphere. Cutting by the same \(\theta\) yields the literal \(L^2\) residual \(r_\Sigma(z)\), with

\[
(H-z)\theta g_D=\Gamma^*h+r_\Sigma(z)h,
\qquad
\|r_\Sigma(z)\|\le2^7C_De^{-N/32}.
\tag{19}
\]

The factor is \(6N\cdot3e^{-N/32}\cdot6C_D/N=108C_De^{-N/32}\). The reconstructed field is in the full form domain, and the source identity is an identity in its dual.

The unrestricted physical spectral theorem gives

\[
\|\Gamma R_H(z)\|
\le T\sup_{t\ge0}\frac{\sqrt{1+t}}{|t-E-i\zeta|}
\le\frac{2T\sqrt p}{\zeta}.
\tag{20}
\]

Thus the exact source reinjection yields the complete boundary estimate

\[
\boxed{
\|Q_N\mathsf M(E+i\zeta)^{-1}Q_N\|
\le C_D^2+
2^8TC_D\frac{\sqrt p}{\zeta}e^{-N/32}.
}
\tag{21}
\]

The constants \(T,C_D\) are fixed and not numerically evaluated. At (15), for every sufficiently large \(M\) depending only on those constants, the second term in (21) is at most one throughout \(N\ge64\sqrt p\). The whole high ordinary part of the normalized boundary inverse is therefore bounded by \(C_D^2+1\), independently of \(M\). The complete low ordinary range still contains arbitrary full-sphere degrees; this argument supplies no bound there beyond the earlier whole-inverse estimate.

## Actual point residue and inward comparison

The same physical barrier quantifies the scope of (16) and (21). Let \(P_E\) be the full physical eigenspace projection at \(E\), possibly zero. For \(u=P_EQ_Nu\), inward radial cutoffs supported in \(B_3\) obey the same exact IMS identity as (7). With collar width \(12/N\), equation (8) now reads \(m(r)\le m(r+12/N)/9\), where \(m(r)=\|\mathbf1_{B_r}u\|^2\). Iteration from radius \(2\) towards \(3\) proves

\[
\boxed{
\|\mathbf1_{B_2}P_EQ_N\|^2
\le9e^{-N/8}.
}
\tag{22}
\]

Indeed \(\lfloor N/12\rfloor\) steps give \(9^{-\lfloor N/12\rfloor}\le9e^{-N/8}\). This estimate covers every coherent vector in the complete eigenspace; no eigenvalue or angular multiplicity is counted.

A fixed local energy estimate near \(\Sigma\), followed by the physical trace estimate, gives \(\|\Gamma u\|^2\le Cp\|\mathbf1_{B_2}u\|^2\). Consequently the actual point contributions to the compact-volume and normalized boundary resolvents obey

\[
\boxed{
\|\chi P_EQ_N\chi\|\le9e^{-N/8},
\qquad
\|\Gamma P_EQ_N\Gamma^*\|\le Cp\,e^{-N/8}.
}
\tag{23}
\]

These are bounds on the actual positive atom at \(E\), not on artificial core Dirichlet poles. At \(z=E+i\zeta\), their contributions to the respective resolvents are precisely \(i\zeta^{-1}\) times those atoms. The remaining spectral measure is retained and has nonnegative imaginary part.

There is also a radius-explicit version. On a single ordinary isotype put \(n=(\lambda_1-96)_+\ge8\) and

\[
b=\min\left\{\frac{n}{4\sqrt p},
\left(\frac{n^2}{224}\right)^{1/3}\right\}.
\tag{24}
\]

The complete angular form implies \(q_{H-E}[v]\ge n^2\|v\|^2/(4b'^2)\) for every \(v\) supported in \(B_{b'}\), \(b'\le b\). This follows from \(E\le n^2/(16b'^2)\), \(28b'\le n^2/(8b'^2)\), and the kinetic lower bound \(n^2/(2b'^2)\). Relative collars of width \(4r/n\) give an inner-to-outer mass ratio at most \(9/41<1/4\). Iterating up to \(b\) yields

\[
\boxed{
\|\mathbf1_{B_a}P_{E,\lambda}\|^2
\le4\left(\frac ab\right)^{n/4},
\qquad 0<a\le b.
}
\tag{25}
\]

The exponent follows from \(\log(1+4/n)\le4/n\); it is weakened from \(n\log2/2\). This is an estimate for the actual full eigenspace projection in the ordinary isotype, not for a radial model eigenfunction.

If \(P_EQ_N\ne0\), the accepted full capture gives, for every normalized vector in this same space,

\[
\|\mathbf1_{B_{\widehat R_M}}u\|^2\ge\widehat\kappa_M,
\qquad
\widehat R_M=2^{4835}p,\qquad
\widehat\kappa_M=2^{-14672}p^{-4}.
\tag{26}
\]

Combining (22) and (26), any inward comparison valid on this nonzero point space,
\(\|\mathbf1_{B_{\widehat R_M}}u\|\le C_{\rm in}\|\mathbf1_{B_2}u\|\), necessarily has

\[
\boxed{
C_{\rm in}\ge\frac{\sqrt{\widehat\kappa_M}}3e^{N/16}.
}
\tag{27}
\]

This conditional lower bound does not assert that such an eigenspace exists. It proves that the new fixed-core inverse cannot, on its own, supply a polynomially controlled transfer of every possible captured high ordinary point state into the unit core.

## Remaining observation

At the active height, fixed-core volume and boundary sources are now controlled without inverse-height growth throughout \(\lambda_1\ge96+64\sqrt p\), including all full exterior returns. The previously accepted complete angular exclusion only removes \(\lambda_1\ge96+2^{7260}p^{3/2}\). The intervening angular range has not been removed from the possible point spectrum.

Equations (22)--(27) explain the difference quantitatively. A hypothetical atom in that range can have an exponentially small fixed-core residue and still have the stipulated polynomial mass in the growing capture region. The companion growing-cutoff estimate is nontrivial below the quartic scale \(a=o(E^{1/4})\), and does not reach \(\widehat R_M\asymp p\).

The unresolved work is therefore actual radiation or an upper bound on the growing observation, together with the fixed-core low ordinary range. No child channel, unknown point branch or high exterior return has been removed to obtain the new estimates, and no physical eigenvalue has been constructed or excluded in the intervening range.
