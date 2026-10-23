# Regular centroid current

On a regular single-active branch of the penalized centroid source, a bounded oblique gauge inverse removes the entire orbit contribution to the scalar contact. The remaining scalar contact is at most \(9\mathsf L(k-1)/2\), with all nine spatial center directions included. The associated gauge multiplier has an actual Gibbs estimate. The full remaining current consists of a center kinetic pairing, an internal relative-charge pairing, an interblock Yukawa contribution, and the complete partition-transition contribution.

The [entry](../ENTRY.md) was reread in full. The source is [penalized centroid source](penalized-centroid-source.md). The gauge algebra is the arbitrary-equivariant-map identity in [phase-correlated gauge current](phase-correlated-gauge-current.md#exact-represented-component). The explicit branch geometry below was derived jointly with the spectral Gauss branch. No Gibbs factorization or momentum estimate from a scalar rank is used.

## Active branch geometry

Fix the envelope parameter \(\lambda>0\), put \(c=1+\lambda\), and write

\[
B=\nabla\Psi_{\kappa,\lambda},\qquad H=DB,
\qquad 0\le H\le\mathsf L I,
\qquad \mathsf L=\frac{1+\lambda}{\lambda}.
\tag{1}
\]

Let \(\Omega\) be a gauge-invariant union of smooth single-active branches with fixed block ranks on each branch. At \(X\in\Omega\), denote the active partition by \((P_1,\ldots,P_k)\), its block-center projector by \(\Pi\), and the actual residual by \(E\). Then

\[
B=\Pi X,\qquad E=X-B,\qquad
\Pi E=0,\qquad B\cdot E=0,
\qquad \operatorname{rank}\Pi=9(k-1).
\tag{2}
\]

Write \(A_Yh=(-i[Y_I,h])_I\), let \(\mathfrak m=\ker(A_B)^\perp\), and let \(P_o\) project onto \(\operatorname{ran}A_B\). The tangent space of the fixed-rank centroid stratum is the orthogonal sum

\[
T_B=\operatorname{ran}\Pi\oplus\operatorname{ran}A_B,
\qquad \operatorname{ran}H\subset T_B.
\tag{3}
\]

Active-block merging gives the uniform output-center gap

\[
g(X)=\min_{p\ne q}|b_p-b_q|
\ge g_\kappa:=c\sqrt{8\kappa}.
\tag{4}
\]

For the one-block branch, the orbit space is zero and the inverse below is zero. For \(k\ge2\), define

\[
\boxed{J=A_B^+H:\mathcal V\longrightarrow\mathfrak m.}
\tag{5}
\]

Equivariance \(HA_X=A_B\) and the tangent decomposition imply

\[
\boxed{
A_BJ=P_oH,\qquad
JA_X=P_{\mathfrak m},\qquad
\|J\|\le\frac{\mathsf L}{g_\kappa}.
}
\tag{6}
\]

Thus \(\mathcal P=A_XJ\) is an oblique projection: \(\mathcal P^2=\mathcal P\). It is generally not self-adjoint.

There is an explicit formula retaining the variation of the active partition. Under an infinitesimal partition rotation \(h\), at fixed \(X\),

\[
\delta(\Pi X)=D h,\qquad
D=A_B-\Pi A_E.
\tag{7}
\]

On a regular nondegenerate active branch the angular Hessian on \(\mathfrak m\) is

\[
M=A_X^*D=D^*A_X>0,
\qquad
J=M^{-1}D^*,\qquad
H=\Pi+DM^{-1}D^*=\Pi+DJ.
\tag{8}
\]

These formulas follow by differentiating the stationary partition equation. They retain variations of the block means as well as the orbit. Since \(\Pi A_B=0\),

\[
D^*D=A_B^*A_B+A_E^*\Pi A_E\ge g_\kappa^2I_{\mathfrak m}.
\tag{9}
\]

The bound in (6) also follows directly from (8)–(9) and \(H\le\mathsf L I\).

## Full current and center contact

For each spinor label use

\[
\zeta_\alpha=B\cdot\sigma_\alpha,
\qquad
\mathcal L_{\alpha,\mu}=-\frac i2[\sigma_{\alpha,\mu},\zeta_\alpha],
\qquad
K_\alpha(J)=\frac i{16}\sum_a
\{(J\sigma_\alpha)_a,G_a^{\mathrm F}\}.
\tag{10}
\]

Write \(\mathcal J_B=16^{-1}\sum_\alpha i[Q_\alpha,\sqrt N\zeta_\alpha]\) for the complete spinor-averaged current. Its exact physical gauge component is

\[
\mathcal E_J(B)
=-\frac12\sum_\alpha[\zeta_\alpha,K_\alpha(J)]
=\frac12\operatorname{Tr}(J A_B)
-\frac1{16}\sum_{\alpha,\mu}
\{(\mathcal P\mathcal L_\alpha)_\mu,P_\mu\}.
\tag{11}
\]

Its scalar contact is \(\operatorname{Tr}(P_oH)/2\). Therefore the complete ordinary current on the branch satisfies

\[
\boxed{
\mathcal J_B
=\mathcal E_J(B)
+\frac12\operatorname{Tr}(\Pi H)
-\frac1{16}\sum_{\alpha,\mu}
\{((I-\mathcal P)\mathcal L_\alpha)_\mu,P_\mu\}
+J_{L,B}.
}
\tag{12}
\]

This is an identity of the full Hermitian current. In particular, \(J_{L,B}\) is not dropped when the coefficient \(B\) is block central.

The remaining scalar term has the exact form

\[
\boxed{
\begin{aligned}
\operatorname{Tr}(\Pi H)
&=9(k-1)+\operatorname{Tr}_{\mathfrak m}
\bigl(M^{-1}A_E^*\Pi A_E\bigr)\\
&\le9\mathsf L(k-1)\le9\mathsf L(N-1).
\end{aligned}
}
\tag{13}
\]

The correction is nonnegative; its upper bound follows from \(H\le\mathsf L I\), not from a small residual in operator norm. If \(E\) is block diagonal, then \(\Pi A_E=0\), and the contact is exactly \(9(k-1)/2\). This pointwise simplification does not remove the remaining spin current.

## Center and relative-charge operator

Put \(\tau_\alpha=J\sigma_\alpha\). The exact derivative identity from (7)–(8) is

\[
\boxed{
\nabla\zeta_\alpha
=A_X\tau_\alpha+\Pi\sigma_\alpha
-(I+\Pi)A_E\tau_\alpha.
}
\tag{14}
\]

Consequently, with the full actual Hamiltonian \(H_s\),

\[
\boxed{
[H_s,\zeta_\alpha]
=-\frac8N K_\alpha(J)
-\frac i{\sqrt N}Q_{z,\alpha}
+\mathcal R_{E,\alpha}+[F,\zeta_\alpha],
}
\tag{15}
\]

where

\[
\begin{aligned}
Q_{z,\alpha}
&=\frac1{2\sqrt N}\sum_\mu
\{P_\mu,(\Pi\sigma_\alpha)_\mu\},\\
\mathcal R_{E,\alpha}
&=\frac i{2N}\sum_\mu
\{P_\mu,((I+\Pi)A_E\tau_\alpha)_\mu\}.
\end{aligned}
\tag{16}
\]

All moving-partition derivatives are retained in these symmetric first-order operators. The rank of \(\Pi\) does not identify the actual Duhamel pairing of \(Q_z\) with the full supercharge with a free-center pairing.

The internal dynamics can be located explicitly. Write

\[
u_I=\sum_pP_pE_IP_p,\qquad v_I=E_I-u_I.
\tag{17}
\]

Every \(u_I\) has zero trace in each retained block, and \([u_J,B_I]=0\). Hence on the commuting branch

\[
[X_J,B_I]=[v_J,B_I],
\qquad
(I+\Pi)A_E\tau_\alpha
=A_u\tau_\alpha+(I+\Pi)A_v\tau_\alpha.
\tag{18}
\]

Thus the Yukawa commutator in (15) depends only on the interblock residual \(v\). The internal block source still produces the relative charge in the first term on the right of the second identity. With \(G_E=-A_E^*P\), the unprojected relative piece has the exact Hermitian form

\[
\frac i{2N}\sum_\mu\{P_\mu,(A_E\tau_\alpha)_\mu\}
=-\frac i{2N}\sum_a\{\tau_{\alpha,a},G_{E,a}\}.
\tag{19}
\]

The columns of \(A_E\) are divergence free because \(E=X-B\) is a gradient. Total Gauss law does not set \(G_E\) to zero. The additional \(\Pi A_v\) term in (18) retains the center–orbit mixing caused by the interblock residual.

## Actual gauge estimate

Extend \(J\) by zero outside \(\Omega\). This is a globally bounded equivariant Borel field. The cubic is a physical multiplication operator and satisfies

\[
\boxed{
\|K_\alpha(J)\|
\le\frac9{2\sqrt2}\,
\frac{\mathsf L N^{3/2}}{g_\kappa}.
}
\tag{20}
\]

The global source \(B\) remains \(\mathsf L\)-Lipschitz, including the Moreau transition region. Apply the [equivariant Majorana estimate](equivariant-majorana-current.md) to the multiplication commutator in (11), with its fixed coherent smoothing parameter equal to one. This gives the actual Gibbs bound

\[
\boxed{
\frac{|\langle\mathcal E_J(B)\rangle|}{N^2}
\le\frac{18\sqrt2\,\mathsf L^2}{g_\kappa}
\left\{
\beta\left[\sqrt{t_N+\frac94}+\sqrt{18v_N}\right]+3
\right\}.
}
\tag{21}
\]

No derivative of the Borel inverse, no minimum gap of a mixed Moreau value, and no statewise estimate of a momentum-weighted Hessian is used. If \(\kappa=s^{-2\alpha}\) with fixed \(\lambda\), the established kinetic and potential moments make (21) divided by \(s\) integrable for \(\alpha>1/4\). This statement concerns the gauge component alone; compatibility with the separate penalized-source approximation budget still has to be checked.

There is a distinct estimate for the cubic term in the full-supercharge KMS pairing of (15). With

\[
u_{\mathrm D,N}=\frac1{16N^2}\sum_\alpha
\|Q_\alpha\|_{\mathrm D}^2
\le\frac{\langle H_0\rangle}{N^2},
\]

that term has absolute value at most

\[
\boxed{
\frac{18\sqrt2\,\beta\mathsf L}{g_\kappa}
\sqrt{u_{\mathrm D,N}}.
}
\tag{22}
\]

Equation (22) pairs \(K(J)\) with the full supercharge. It is not the ordinary expectation in (21). With the existing logarithmic energy bound, its mass integral converges for every \(\alpha>0\).

## Transition retained globally

Let \(\chi=\mathbf1_\Omega\), and let \(\widehat\Pi=\chi\Pi\), with \(\Pi=0\) outside \(\Omega\). The combined coefficient in the full global commutator is

\[
\boxed{
H-A_XJ
=\widehat\Pi+(1-\chi)H
-(I+\widehat\Pi)A_EJ.
}
\tag{23}
\]

Equivalently it is \(\chi\Pi H+(1-\chi)H-A_EJ\). Thus the full remaining physical operator is

\[
\boxed{
\mathcal R_{\mathrm{rem},\alpha}
=-\frac i{2N}\sum_\mu
\{P_\mu,((H-A_XJ)\sigma_\alpha)_\mu\}
+[F,\zeta_\alpha].
}
\tag{24}
\]

On \(\Omega\), (24) is the center, relative-charge, and interblock Yukawa combination in (15). Outside \(\Omega\), it retains the complete kinetic coefficient \(H\) and the full Yukawa commutator. An active mixture there need not commute, so the simplification in (18) is not used outside \(\Omega\).

Gauge invariance of \(\Omega\) gives \(\nabla\chi\cdot A_X=0\) in the distributional sense. Consequently the vertical coefficient \(A_XJ\) adds no omitted cutoff delta to the Hermitian Gauss reduction. This does not remove interface terms from the separate center, transition, and relative anticommutators in (23): those terms are retained together in (24). The current is defined by smooth equivariant approximation, or by the complete weak Ward source and the bounded multiplier (11), rather than by differentiating only the regular branches.

In particular, the scalar part of the global complement has the explicit bound

\[
\begin{aligned}
\frac1{2N^2}\left\langle
\operatorname{Tr}H-\operatorname{Tr}(J A_B)
\right\rangle
&=\frac1{2N^2}\left\langle
\chi\operatorname{Tr}(\Pi H)
+(1-\chi)\operatorname{Tr}H
\right\rangle\\
&\le\frac{9\mathsf L(N-1)}{2N^2}
+\frac1{2N^2}\left\langle
(1-\chi)\operatorname{Tr}H\right\rangle.
\end{aligned}
\tag{25}
\]

The last term is an actual transition contribution, not a discarded exceptional set. Equation (25) bounds no non-scalar term of (24).

## Signed source and remaining pairing

The penalized source has the exact global relation

\[
X\cdot E=|E|^2+c\nu,
\tag{26}
\]

where \(\nu\) is the active-centroid variance at the proximal point. Define \(d_E^2=\langle|E|^2\rangle/(2N)\) and \(\nu_N=c\langle\nu\rangle/(2N)\). The [orthogonal-source Gibbs transfer](orthogonal-source-gibbs-transfer.md) therefore gives the actual complete-current comparison

\[
\boxed{
\frac{|j_N-\mathcal K(B)|}{s}
\le\beta(d_E^2+\nu_N)
+\frac{\beta^2}{2}
\bigl(\sqrt{t_N}+2\sqrt{v_N}\bigr)d_E.
}
\tag{27}
\]

On a single-active branch \(\nu=0\). Globally the variance term retains the transition contribution to the signed source pairing. The comparator estimate in the penalized-source note bounds \(d_E^2+\nu_N\) when an actual comparator is supplied; no center-count estimate is assumed here.

The remaining complete-current pairing is precise. Using the Duhamel inner product with an adjoint in its first argument, and retaining the weak Ward limit when separate differential pieces lack an ordinary domain,

\[
\boxed{
\mathcal K(B)
=\operatorname{Re}\frac{-i\beta\sqrt N}{16N^2}
\sum_\alpha
\left(
-\frac8N K_\alpha(J)+\mathcal R_{\mathrm{rem},\alpha},
Q_\alpha\right)_{\mathrm D}.
}
\tag{28}
\]

On regular-branch support the center contribution to (28) is \(\beta(16N^2)^{-1}\sum_\alpha\operatorname{Re}(Q_{z,\alpha},Q_\alpha)_{\mathrm D}\). It remains a pairing with the full interacting supercharge, including internal-block correlations. The other remaining terms are exactly the relative charge, interblock Yukawa, and transition terms in (24). Smooth cutoffs or weak form limits are kept when these pieces are separated.

Equation (27) controls the full discarded source \(E\). It does not identify its current with the relative-charge term of (24), and therefore cannot be used to discard that term separately. The proved progress is the bounded actual gauge component (21)–(22), the rank-linear regular-branch scalar contact (13), and the exact remaining operator (24), with all partition transitions preserved.
