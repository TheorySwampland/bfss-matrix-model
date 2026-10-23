# Radius-weighted Clifford budget

The exact energy-band probe retains the radius in a positive estimate. Its Clifford defect, sandwiched by \(M=\sqrt W\), has a mass-weighted expectation tending to zero uniformly in rank. The same holds for its radius commutator, and the symmetrized source \(\widetilde C=\{M,Z\}/2\) retains the original scalar-regulator energy in the limit.

A second result identifies an exact radial anticommutator sum rule. Its Duhamel contact is \(\langle f_R^2\rangle/2\), independent of the dimension of configuration space. Transfer to the energy-band probe gives an \(O(1)\) contact plus a radial anticommutator budget whose rank-first mass envelope is integrable. These results fit into an exact positive supercharge identity. They do not yet evaluate the remaining signed radius-weighted current.

The [entry](../ENTRY.md) was read in full. The inputs are the actual global radial form, radial propagation and energy-band construction in [global radial source transport](global-radial-source-transport.md). The Markdown style skill is applied. The new deductions have not undergone independent review.

## Definition

Fix a spinor index \(\alpha\), suppress it temporarily, and work in the original physical Gibbs state at \(s,\beta>0\). Put

\[
H=H_s=Q^2+sM^2,\qquad
M=\sqrt W=\frac r{2c},\qquad
c=(2N)^{-1/2},\qquad
d=N^2-1,
\tag{1}
\]

\[
U=\frac{C_X}{M},\qquad
C_X=MU,\qquad
U^2=1,\qquad [Q,M]=-\frac i2U.
\tag{2}
\]

All these identities use the original physical supercharge. In particular \(Q^2=H_0\) holds for each spinor index on physical singlets. Set

\[
r_0=\sqrt{2N}\,R,\qquad
f=f_R=\chi(r/r_0),\qquad
B=fU,\qquad C_B=MB=fC_X,
\tag{3}
\]

with the smooth exterior cutoff of the global radial note. Thus \(B\) is a Hermitian odd contraction and \(B^2=f^2\).

Let \(k\) be the nonnegative even Schwartz kernel used there, with \(\int k=1\), and define

\[
k_b(t)=b\,k(bt),\qquad
\mu_1=\int_{\mathbb R}|t|k(t)\,dt,
\qquad \mu_2=\int_{\mathbb R}t^2k(t)\,dt.
\tag{4}
\]

Its Fourier multiplier \(g(\omega/b)\) is supported in \(|\omega|\le b\), satisfies \(0\le g\le1\), and has \(g(0)=1\). Write

\[
O(t)=e^{itH}Oe^{-itH},\qquad
\mathcal G_b(O)=\int k_b(t)O(t)\,dt,
\qquad Z=\mathcal G_b(B).
\tag{5}
\]

The operator \(Z\) is a physical Hermitian odd contraction with exact energy bandwidth \(b\). The source, contraction defect and radius commutator are

\[
\widetilde C=\frac12\{M,Z\},\qquad
D=1-Z^2\succeq0,\qquad
K=[M,Z].
\tag{6}
\]

Use the notation

\[
\mathsf U=\langle H\rangle=N^2u,\qquad
\mathsf V=\langle V\rangle=N^2v,\qquad
\nu_N=\frac{d^{1/3}}{N^2},
\qquad \overline E=\mathsf U+C_0d^{1/3}.
\tag{7}
\]

The established global radial bound is \(T_{\rm rad}=c^2p_r^2\preceq H_0+C_0d^{1/3}\). Consequently

\[
\|(M(t)-M)\Psi\|
\le |t|\langle\Psi,(H+C_0d^{1/3})\Psi\rangle^{1/2},
\qquad
\|M(t)-M\|_\rho\le |t|\sqrt{\overline E}.
\tag{8}
\]

The insertion estimate in the same note gives, for \(R\ge1\),

\[
E_B:=\langle BHB\rangle+C_0d^{1/3}\langle B^2\rangle
\le C_\chi\overline E.
\tag{9}
\]

These two bounds distinguish left multiplication by a contraction from right multiplication in the Gibbs norm.

## Full source propagation

Let \(L\) denote the quadratic multiplication part of the supercharge. The identities

\[
[H,C_X]=-iQ+3iL,
\qquad
[H,f]=-2ic^2f'p_r-c^2f'',
\qquad
[p_r,C_X]=-\frac i{2c}U
\]

give the exact cutoff formula

\[
\boxed{
[H,C_B]
=-ifQ+3ifL
-icrf'Up_r-c\left(f'+\frac r2f''\right)U.}
\tag{10}
\]

Here primes on \(f\) mean derivatives with respect to \(r\). Since \(|rf'|\le C_\chi\) and \(|f'+rf''/2|\le C_\chi/r_0\), the global radial bound controls the third term directly. The other terms use \(Q^2=H_0\preceq H\) and \(L^2=V\), or their spinor averages. Thus

\[
\boxed{
K_C^2:=\|[H,C_B]\|_\rho^2
\le C_\chi\left[
\mathsf U+\mathsf V+d^{1/3}+\frac{c^2}{r_0^2}
\right].}
\tag{11}
\]

Equivalently,

\[
\frac{K_C^2}{N^2}
\le C_\chi\left[
u+v+\nu_N+\frac1{N^4R^2}
\right].
\tag{12}
\]

All scalar-regulator terms are included in \(H\); they commute with \(C_B\). The estimate does not replace the transverse kinetic energy by the radial kinetic energy. It uses the latter only for the explicit radial cutoff derivative in (10).

Stationarity and integration of the actual commutator now give

\[
\|C_B(t)-C_B(t')\|_\rho
\le |t-t'|K_C.
\tag{13}
\]

## Positive radius-weighted defect

The positive time average has an exact variance decomposition:

\[
\boxed{
\begin{aligned}
1-Z^2
={}&\mathcal G_b(1-B^2)\\
&+\frac12\int\!\!\int
k_b(t)k_b(t')\,[B(t)-B(t')]^2\,dt\,dt'.
\end{aligned}}
\tag{14}
\]

Both terms are positive operators. For the first one, put \(q=\sqrt{1-f^2}\). Then

\[
q(t)M=q(t)M(t)+q(t)(M-M(t)).
\]

The first term has Gibbs norm \(\|qM\|_\rho\le2NR\), because \(q\) vanishes outside \(r\le2r_0\). The second has norm at most \(|t|\sqrt{\overline E}\), by left multiplication by the contraction \(q(t)\) and (8). Therefore

\[
\boxed{
\left\langle M\mathcal G_b(1-f^2)M\right\rangle
\le8N^2R^2+\frac{2\mu_2}{b^2}\overline E.}
\tag{15}
\]

For the variance term, use

\[
\begin{aligned}
[B(t)-B(t')]M
={}&C_B(t)-C_B(t')\\
&+B(t)(M-M(t))
-B(t')(M-M(t')).
\end{aligned}
\tag{16}
\]

Every contraction here multiplies on the left. Equations (8) and (13) imply

\[
\|[B(t)-B(t')]M\|_\rho^2
\le3\left[(t-t')^2K_C^2+(t^2+t'^2)\overline E\right].
\tag{17}
\]

Since \(k\) is even, the integral of \((t-t')^2\) against the product kernel is \(2\mu_2/b^2\), and the same is true of \(t^2+t'^2\). Combining (14)–(17) proves

\[
\boxed{
\langle MDM\rangle
\le8N^2R^2
+\frac{\mu_2}{b^2}\left(3K_C^2+5\overline E\right).}
\tag{18}
\]

In particular,

\[
\boxed{
\frac{\langle M(1-Z^2)M\rangle}{N^2}
\le C_{\chi,k}\left[
R^2+b^{-2}\left(u+v+\nu_N+\frac1{N^4R^2}\right)
\right].}
\tag{19}
\]

This is a positive estimate with the unbounded radius retained on both sides of the defect. It is not inferred by multiplying an unweighted mean Clifford estimate by \(\langle W\rangle\).

## Radius commutator and source norm

Because \([M(t),B(t)]=0\),

\[
[M,B(t)]
=(M-M(t))B(t)+B(t)(M(t)-M).
\tag{20}
\]

The second term is controlled by (8). For the first, use thermal time invariance and then apply the vector version of (8) to \(B\Psi\):

\[
\|(M-M(t))B(t)\|_\rho
=\|(M(-t)-M)B\|_\rho
\le |t|\sqrt{E_B}.
\]

Integrating (20) proves the explicit first-moment bound

\[
\boxed{
\|[M,Z]\|_\rho
\le\frac{\mu_1}{b}
\left(\sqrt{\overline E}+\sqrt{E_B}\right),
\qquad
\frac{\|K\|_\rho^2}{N^2}
\le\frac{C_{\chi,k}}{b^2}(u+\nu_N).}
\tag{21}
\]

The radius-weighted source satisfies \(\widetilde C=ZM+K/2\). Also

\[
\|ZM\|_\rho^2
=\langle MZ^2M\rangle
=\langle W\rangle-\langle MDM\rangle.
\]

Consequently

\[
\left|\langle\widetilde C^2\rangle-\langle W\rangle\right|
\le\langle MDM\rangle
+\|K\|_\rho\sqrt{\langle W\rangle}
+\frac14\|K\|_\rho^2.
\tag{22}
\]

Using \(sW\preceq H\) in the cross term yields

\[
\boxed{
\begin{aligned}
\left|\frac{s}{N^2}\langle\widetilde C^2\rangle
-s\langle w\rangle\right|
\le{}&\frac{s}{N^2}\langle MDM\rangle\\
&+C_{\chi,k}\left[
\frac{\sqrt s}{b}\sqrt{u(u+\nu_N)}
+\frac{s}{b^2}(u+\nu_N)\right].
\end{aligned}}
\tag{23}
\]

For real combinations of the sixteen spinor probes, \(U_z^2=|z|^2\) and the time average is linear. The estimates above are uniform for real unit \(z\), up to a fixed numerical factor. Hence the radius-weighted Clifford Gram matrix

\[
\mathsf G^M_{\alpha\beta}
=\frac1{2N^2}\langle M\{Z_\alpha,Z_\beta\}M\rangle
\]

obeys

\[
\boxed{
0\preceq\langle w\rangle I_{16}-\mathsf G^M
\preceq C_{\chi,k}\left[
R^2+b^{-2}\left(u+v+\nu_N+\frac1{N^4R^2}\right)
\right]I_{16}.}
\tag{24}
\]

The analogous symmetrized-source Gram matrix, with entries \(s\langle\{\widetilde C_\alpha,\widetilde C_\beta\}\rangle/(2N^2)\), differs from \(s\langle w\rangle I_{16}\) by the error in (23). No sign is assigned to this latter difference.

## Positive supercharge identity

Define

\[
\mathcal P_Z=\frac12\{Q,Z\},
\qquad \mathcal J_Z=i[Q,Z].
\tag{25}
\]

Two elementary square identities are

\[
4\mathcal P_Z^2+\mathcal J_Z^2
=2QZ^2Q+2ZQ^2Z,
\tag{26}
\]

\[
\widetilde C^2+\frac14K^\dagger K
=\frac12(MZ^2M+ZM^2Z).
\tag{27}
\]

Substitute \(D=1-Z^2\) and \(H=Q^2+sM^2\). The exact result is

\[
\boxed{
\begin{aligned}
4\mathcal P_Z^2+\mathcal J_Z^2
+4s\widetilde C^2+sK^\dagger K
+2QDQ+2sMDM
=2(H+ZHZ).
\end{aligned}}
\tag{28}
\]

All six terms on the left are nonnegative quadratic forms. In particular, the loss of a pointwise involution and the noncommutation with the radius have not been omitted from this identity.

For clarity, define the positive Duhamel squared norm by

\[
\|Y\|_{\mathrm D,\beta}^2
=\int_0^1
\operatorname{Tr}(\rho^{1-t}Y^\dagger\rho^tY)\,dt.
\tag{29}
\]

The exact Gibbs double-commutator identity gives

\[
2\langle ZHZ\rangle-2\langle HZ^2\rangle
=\langle[Z,[H,Z]]\rangle
=\beta\|[H,Z]\|_{\mathrm D,\beta}^2.
\tag{30}
\]

Thus the thermal version of (28) can also be written with an additional positive term:

\[
\boxed{
\begin{aligned}
\big\langle
4\mathcal P_Z^2+\mathcal J_Z^2
+4s\widetilde C^2+sK^\dagger K
+2QDQ+2sMDM
+2H^{1/2}DH^{1/2}
\big\rangle\\
=4\langle H\rangle
+\beta\|[H,Z]\|_{\mathrm D,\beta}^2.
\end{aligned}}
\tag{31}
\]

The last norm is at most the established \(\mathcal E_R=C_\chi[u/R^2+1/R+N^{-4}R^{-4}]\). Equation (31) is an actual positive energy budget, with no arbitrary sign for a Yukawa or angular remainder.

## Radial anticommutator sum rule

The unfiltered cutoff anticommutator is exactly radial:

\[
\mathcal P_B:=\frac12\{Q,B\}
=\frac c2\{f,p_r\}.
\tag{32}
\]

Define a scalar primitive of the cutoff by

\[
\Phi_R(m)=\int_0^m\chi\!\left(\frac y{NR}\right)dy.
\tag{33}
\]

Since \(f=\chi(M/(NR))\), one has

\[
\mathcal P_B=i[H,\Phi_R(M)],
\qquad
[\Phi_R(M),[H,\Phi_R(M)]]=\frac12f^2.
\tag{34}
\]

The ordinary Gibbs identity therefore proves the exact sum rule

\[
\boxed{
\beta\|\mathcal P_B\|_{\mathrm D,\beta}^2
=\frac12\langle f_R^2\rangle\le\frac12.}
\tag{35}
\]

This contact is \(O(1)\), rather than proportional to the dimension \(9(N^2-1)\). Since the cutoff is independent of temperature, the exact two-temperature difference of the left side is \((\langle f_R^2\rangle_{\beta_1}-\langle f_R^2\rangle_{\beta_0})/2\). Its absolute value after normalization by \(N^2\) is at most \(1/(2N^2)\).

There is a controlled transfer to \(\mathcal P_Z\). The mass commutator and positivity give

\[
[H,Q]=isC_X,
\qquad
\|(Q(t)-Q)\Psi\|
\le\sqrt s\,|t|\langle\Psi,H\Psi\rangle^{1/2}.
\tag{36}
\]

Set \(Y=\mathcal G_b(\mathcal P_B)\). Then

\[
\mathcal P_Z-Y
=\frac12\int k_b(t)\{Q-Q(t),B(t)\}\,dt.
\tag{37}
\]

The left-multiplication term is controlled by \(\mathsf U\). The other term, after time translation, uses \(\langle BHB\rangle\) from (9). This gives

\[
\boxed{
\frac1N\|\mathcal P_Z-Y\|_\rho
\le\frac{C_\chi\mu_1\sqrt s}{b}\sqrt{u+\nu_N}.}
\tag{38}
\]

The operator \(Y\) has exact energy bandwidth \(b\). On this band, comparison of the logarithmic and arithmetic Gibbs weights gives

\[
\|Y\|_\rho^2
\le\frac{\beta b/2}{\tanh(\beta b/2)}
\|Y\|_{\mathrm D,\beta}^2.
\]

The time filter contracts the Duhamel norm. Inserting (35) proves

\[
\boxed{
\|Y\|_\rho^2
\le\frac b4\coth\frac{\beta b}{2}.}
\tag{39}
\]

At \(b\downarrow0\) the right side tends to \(1/(2\beta)\). Combining (38)–(39), for \(\beta\) in a compact positive interval and \(0<b\le1\), yields

\[
\boxed{
\frac{\langle\mathcal P_Z^2\rangle}{N^2}
\le\frac{C_I}{N^2}
+C_{\chi,k}\frac{s}{b^2}(u+\nu_N).}
\tag{40}
\]

The same bound holds for its Duhamel squared norm. Thus the radial anticommutator occupies a controlled positive term of the full budget (31).

## Mass limit and surviving current

Use the established actual estimates

\[
u\le C_I\ell(s),\qquad
v\le C_Is^{-1/2}\ell(s)^{1/2},
\qquad \ell(s)=\log(e/s),
\]

and choose the same window as the global source transfer:

\[
R^2=s^{-\delta},\qquad b^2=s^\kappa,
\qquad 0<\delta<1,\qquad 0<\kappa<\frac\delta2.
\tag{41}
\]

Equations (19) and (21) imply

\[
\begin{aligned}
\frac{s}{N^2}\langle MDM\rangle
&\le C_{I,\chi,k}\left[
s^{1-\delta}
+s^{1-\kappa}\ell(s)
+s^{1/2-\kappa}\ell(s)^{1/2}
\right]\longrightarrow0,\\
\frac{s}{N^2}\|K\|_\rho^2
&\le C_{I,\chi,k}s^{1-\kappa}\ell(s)
\longrightarrow0.
\end{aligned}
\tag{42}
\]

Both convergences are uniform in rank. Formula (23) then gives

\[
\boxed{
\frac{s}{N^2}\langle\widetilde C_\alpha^2\rangle
-s\langle w\rangle\longrightarrow0}
\tag{43}
\]

uniformly in rank and temperature on \(I\). The corresponding statement for the complete sixteen-dimensional source Gram matrix follows from real combinations. This restores the radius in the Clifford comparison at the scalar-regulator energy scale.

The radial budget (40) has an additional rank-first consequence. At each fixed \(s>0\), the \(C_I/N^2\) contact vanishes as rank tends to infinity, and \(\nu_N\to0\). Therefore

\[
\boxed{
\limsup_{N\to\infty}
\frac{\langle\mathcal P_Z^2\rangle}{sN^2}
\le C_{I,\chi,k}s^{-\kappa}\ell(s).}
\tag{44}
\]

This envelope is mass integrable for \(\kappa<1\), in particular throughout (41). The conclusion concerns the positive radial anticommutator component; it does not assume the existence of a planar Gibbs limit.

Finally the full ordinary source current still has the exact decomposition

\[
\boxed{
i[Q,\widetilde C]
=\frac14\{U,Z\}
+\frac12\{M,\mathcal J_Z\}.}
\tag{45}
\]

The first term has operator norm at most \(1/2\), so its normalized two-temperature difference is at most \(N^{-2}\). The second term retains the signed correlation between the radius and the commutator component of the supercharge. The positive budget (31), the mass-weighted Clifford limit (43), and the radial estimate (44) do not replace that correlation by the radial anticommutator. In particular, no sign or integrable bound for the complete signed current is claimed.

## Form and trace domain

The identities involving \(Q,M,p_r\) are first read on the physical smooth core away from the origin. The global radial form already extends to the physical massless form domain. At positive mass, \(sM^2\preceq H\) ensures the required radius domain, and the established Gibbs moments make the multiplication part \(L\) square integrable. Formula (10), the global radial bound and outer cutoffs justify \(K_C<\infty\) and the thermal evolution estimate (13).

The positive terms in (14) can be sandwiched on \(D(M)\). Their thermal trace is defined by the displayed square norms; Tonelli's theorem applies because the integrands are nonnegative. Bounds (15)–(18) justify the limit without an unproved commutation of \(M\) with the time average. The radius commutator estimate separately uses the inserted-energy bound (9), as required for right multiplication.

The time average preserves the physical Hilbert space. Its energy insertion is finite by (9), so \(QZ\) is thermally square integrable; (21) and \(sM^2\preceq H\) give the same for \(MZ\). Equations (26)–(31) may therefore be proved as quadratic-form expansions on Gibbs eigenvectors and summed, without requiring unbounded operator products on an unspecified common operator domain. The Duhamel identities follow from the actual thermal spectral representation and these finite form sums.

For (34)–(35), \(0\le\Phi_R(M)\le M\) and its first derivative is bounded. The finite-mass radius moment and global radial kinetic estimate justify its commutator and double-commutator cutoff limits. The transfer (37) converges in thermal \(L^2\) by (36), (9), and the first kernel moment. No self-adjoint half-line momentum is asserted.
