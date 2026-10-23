# Centroid center pairing

On a smooth single-active centroid branch, the center part of the Hamiltonian current has an exact signed pairing with the full supercharge. Its potential cross term depends only on interblock displacement. A quadratic CAR estimate bounds that term by the square root of the number of retained centers, rather than the full color dimension. The kinetic center stress and the moving-frame connection remain explicit.

The [entry](../ENTRY.md) was read in full. The source is [penalized centroid source](penalized-centroid-source.md). The symmetric Dirac and Yukawa conventions are those of [balanced supercharge split](balanced-supercharge-split.md). The actual Gibbs state is never replaced by a block or conditional Gibbs state.

## Center and relative term

Write \(\Pi=I_{\mathbb R^9}\otimes P_c\), where \(P_c\) is the orthogonal color projection onto the traceless block centers of the active partition. Thus

\[
B=\Pi X,\qquad n=X-B,\qquad \Pi n=0,
\qquad \operatorname{rank}P_c=k-1.
\tag{1}
\]

Use \(A_Xh=(-i[X_I,h])_I\). On a smooth branch, differentiating the moving partition gives the maps

\[
D=A_B-\Pi A_n,\qquad
J=(D^*A_X)^{-1}D^*,\qquad
H=DB=\Pi+DJ.
\tag{2}
\]

The inverse in (2) is on the retained interblock gauge space. In particular \(JA_X\) is its identity projection. These formulas retain the motion of the partition; replacing \(D\) by \(A_B\) away from a block-diagonal displacement is not justified.

For \(\sigma_{\alpha,Ia}=\Gamma^I_{\alpha\beta}\psi_\beta^a\), set \(\zeta_\alpha=B\cdot\sigma_\alpha\), \(\tau_\alpha=J\sigma_\alpha\), and

\[
\mathcal K_{J,\alpha}
=\frac i{16}\sum_a\{\tau_{\alpha,a},G_a^{\rm F}\}.
\]

Equation (2) implies the exact coefficient decomposition

\[
H\sigma_\alpha
=A_X\tau_\alpha+\Pi\sigma_\alpha
-(I+\Pi)A_n\tau_\alpha.
\tag{3}
\]

Consequently total Gauss law gives, on the physical compact core of the branch,

\[
\boxed{
\begin{aligned}
[H_s,\zeta_\alpha]
={}&-\frac8N\mathcal K_{J,\alpha}
-\frac i{\sqrt N}K_{\Pi,\alpha}\\
&+\frac i{2N}\sum_\mu
\{p_\mu,((I+\Pi)A_n\tau_\alpha)_\mu\}
+[\mathcal F,\zeta_\alpha],
\end{aligned}}
\tag{4}
\]

where, for a real symmetric matrix field \(M\),

\[
K_{M,\alpha}
=\frac1{2\sqrt N}\sum_{A,B}
\sigma_{\alpha,A}\{M_{AB},p_B\}.
\tag{5}
\]

All coefficient derivatives in (4) are inside the displayed anticommutators. The additional \(\Pi A_n\) term is part of the relative current.

Decompose \(n=Z+Y\), where \(Z\) is block diagonal and tracefree inside each block, and \(Y\) is interblock. The following exact cancellations are specific to actual centroids:

\[
\boxed{
\Pi A_Z=0,\qquad dL_Z\circ\Pi=0,
\qquad \mathcal Y_X(\Pi)=\mathcal Y_Y(\Pi).
}
\tag{6}
\]

Also \(D^*v=0\), and hence \(Jv=0\), for every block-diagonal tracefree variation \(v\). Thus the center coupling contains no direct internal tracefree amplitude. The inverse in (2) can still depend on the internal matrices.

## Signed full-supercharge pairing

Put

\[
T_M=\frac1{2N}p^{\mathsf T}Mp,
\qquad
\mathfrak C_{AB}=\frac1{16}\sum_\alpha
[\sigma_{\alpha,A},\sigma_{\alpha,B}],
\]

and, with \(\pi_V=-i(V\cdot\nabla+\operatorname{div}V/2)\), define

\[
\mathfrak G_M
=-\frac1{4N}\sum_{A,B}\partial_A\partial_BM_{AB}
-\frac i{2N}\sum_{A,B}
\mathfrak C_{AB}\pi_{\partial_A M_{B\cdot}}.
\tag{7}
\]

Direct CAR multiplication and the spin trace \(\operatorname{tr}(\Gamma^I\Gamma^{JK})=0\) prove

\[
\boxed{
\frac1{16}\sum_\alpha\{K_{M,\alpha},Q_\alpha\}
=2T_M+\mathfrak G_M+\mathcal Y_X(M).
}
\tag{8}
\]

For a smooth real gauge-invariant cutoff \(0\le f\le1\) compactly supported in the branch, take \(M=f\Pi\) and extend it by zero. Then

\[
\mathcal Y_X(M)=f\mathcal Y_Y(\Pi).
\tag{9}
\]

Every cutoff derivative remains in \(\mathfrak G_M\). This makes (8) a global compactly supported operator identity without extending the active partition through its transition set.

For the actual Gibbs state define

\[
\begin{aligned}
\mathscr D_\beta(A,C)
&=\frac1\beta\int_0^\beta
\operatorname{Tr}(\rho e^{tH_s}Ae^{-tH_s}C)\,dt,\\
c_M&=\frac1{16N^2}\sum_\alpha
\operatorname{Re}\mathscr D_\beta(K_{M,\alpha},Q_\alpha),\\
q_M&=\frac1{16N^2}\sum_\alpha\|K_{M,\alpha}\|_+^2,
\qquad
\|A\|_+^2=\tfrac12\langle A^*A+AA^*\rangle.
\end{aligned}
\]

There is an exact signed comparison, with an explicit regulator error:

\[
\boxed{
c_M
=\frac{\langle T_M+\mathfrak G_M/2
+f\mathcal Y_Y(\Pi)/2\rangle}{N^2}
+E_M,
\qquad
|E_M|\le\frac{\beta s}{2}\sqrt{wq_M},
}
\tag{10}
\]

where \(w=\langle W\rangle/N^2\). To prove the bound, the spectral weights of the symmetrized equal-time and Duhamel pairings have ratio \(\tanh z/z\), \(z=\beta\omega/2\). The inequality \(0\le1-\tanh z/z\le|z|\) yields

\[
\left|\tfrac12\langle\{A,Q\}\rangle
-\operatorname{Re}\mathscr D_\beta(A,Q)\right|
\le\frac\beta2\|A\|_+\|[H_s,Q]\|_+.
\]

Now use the exact regulated relation \([H_s,Q_\alpha]=isC_{X,\alpha}\), \(C_{X,\alpha}^2=W\), and Cauchy--Schwarz in the sixteen labels. Equation (10) does not silently replace a Duhamel correlation by an equal-time correlation.

For a fixed partition, the stronger individual identity

\[
\{K_{\Pi,\alpha},Q_{{\rm int},\alpha}\}=0
\tag{11}
\]

holds for the block-internal tracefree kinetic plus potential supercharge. The fermion subspaces are orthogonal, and the internal potential is independent of center coordinates. For a moving partition, (7) retains the required connection instead of extending (11) without its derivative terms.

## Low-rank potential bound

Let \(r=k-1\), \(\overline P_c=I_{16}\otimes P_c\), and choose the real skew matrix \(\mathsf A_Y\) in the original fermion normalization

\[
\mathcal F(Y)=-\frac i2\psi^{\mathsf T}\mathsf A_Y\psi,
\qquad
\mathsf A_Y=\sum_I\Gamma^I\otimes\operatorname{ad}_{Y_I}.
\]

Here the sign of the real adjoint map follows this displayed convention; it has no effect on the norm calculation. Restricting the derivative leg in \(\mathcal Y\) to the center gives

\[
\mathcal Y_Y(\Pi)
=-\frac i4\psi^{\mathsf T}
(\overline P_c\mathsf A_Y+\mathsf A_Y\overline P_c)\psi,
\qquad
\overline P_c\mathsf A_Y\overline P_c=0.
\tag{12}
\]

For Majoranas normalized by \(\{\psi_a,\psi_b\}=\delta_{ab}\), the norm of \(-i\psi^{\mathsf T}K\psi/2\) is \(\operatorname{Tr}|iK|/4\). The off-diagonal block form in (12), its rank at most \(16r\), and the gamma trace therefore give

\[
\begin{aligned}
\|\mathcal Y_Y(\Pi)\|
&\le\frac14\|\mathsf A_Y\overline P_c\|_1\\
&\le4\sqrt r
\left(\sum_I\|\operatorname{ad}_{Y_I}P_c\|_{\rm HS}^2\right)^{1/2}.
\end{aligned}
\tag{13}
\]

An orthonormal center basis has difference covariance \(1/n_p+1/n_q\) between blocks \(p,q\). Consequently

\[
\sum_I\|\operatorname{ad}_{Y_I}P_c\|_{\rm HS}^2
=\sum_{I,p\ne q}\left(\frac1{n_p}+\frac1{n_q}\right)
\|Y_{I,pq}\|_{\rm HS}^2
\le2|Y|^2.
\tag{14}
\]

Equations (13)--(14) prove

\[
\boxed{
\|\mathcal Y_Y(\Pi)\|\le4\sqrt{2(k-1)}\,|Y|,
\qquad
\frac{|\langle f\mathcal Y_Y(\Pi)\rangle|}{N^2}
\le\frac8N
\left\langle\frac{|n|^2}{2N}\right\rangle^{1/2}.
}
\tag{15}
\]

This is an actual-state bound and has an explicit extra \(1/N\). It makes no assertion of uniform mass integrability without the corresponding source estimate and order of limits. The center kinetic term, the connection in (7), and the relative current in (4) remain to be controlled; the estimate does not bound them by center dimension alone.
