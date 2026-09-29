# Weighted normal geometry

The complete normal-tube geometry can retain inverse root gaps instead of replacing every gap by the minimum. The vertical Jacobian error is controlled by the sum of inverse squared gaps, and the full horizontal Jacobian drift is controlled by a weighted graph Laplacian. Together with the reviewed [weighted nonlinear fiber comparison](weighted-normal-quartic.md), these estimates give an actual complete singlet Dirichlet heat bound with a scalar cost linear in rank whenever the inverse-square row sums are uniformly bounded.

The complete [entry](../ENTRY.md) was read. All Hamiltonian and singlet conventions remain those of the [problem](../input/problem.md). The exact metric, Jacobian transformation, and domain conventions are those of [normal-tube lift](normal-tube-lift.md), [horizontal Jacobian bound](horizontal-jacobian-bound.md), and [regular-tube heat bound](regular-tube-heat.md). The present proof refines their geometric estimates; it does not assume an exactly collinear base or discard its transverse Cartan directions.

The complete weighted geometry and physical heat comparison passed the [independent root audit](weighted-normal-geometry-review.md).

## Weighted gap

At a diagonal regular commuting \(p\)-tuple \(D\), where eventually \(p=9\), put

\[
\Delta_{ab}=D_b-D_a,\qquad
\omega_{ab}=|\Delta_{ab}|,\qquad
\rho=\min_{a<b}\omega_{ab},\qquad
w_{ab}=\omega_{ab}^{-2}\quad(a\ne b),\quad w_{aa}=0.
\tag{1}
\]

Define

\[
r_a=\sum_{b\ne a}w_{ab},\qquad
r_*=\max_a r_a,\qquad
S_2=\sum_{a<b}w_{ab},
\tag{2}
\]

and the weighted graph Laplacian
\[
(\mathsf L_D)_{aa}=r_a,\qquad
(\mathsf L_D)_{ab}=-w_{ab}\quad(a\ne b),\qquad
\Lambda=\|\mathsf L_D\|_{\rm op}.
\tag{3}
\]

Its zero eigenvector is the constant vector. The elementary bounds used below are

\[
S_2\le\frac N2r_*,
\qquad
\Lambda\le2r_*,
\qquad
\Lambda\le\frac N{\rho^2}.
\tag{4}
\]

The last inequality compares \(\mathsf L_D\) with the complete-graph Laplacian whose edge weights are all \(\rho^{-2}\).

## Weighted color identity

Let \(t_{\alpha,s}\), with \(s=1,2\), be an orthonormal real root-color basis, represented either by Hermitian matrices or by their anti-Hermitian multiples. For a Hermitian matrix \(Z\), write \(z=(Z_{11},\ldots,Z_{NN})\). Direct multiplication of the two generators for each root gives

\[
\boxed{
\sum_{\alpha,s}w_\alpha\|[t_{\alpha,s},Z]\|_{\rm HS}^2
=2z^{\mathsf T}\mathsf L_Dz
+\sum_{i\ne j}(r_i+r_j)|Z_{ij}|^2
\le2\Lambda\|Z\|_{\rm HS}^2.}
\tag{5}
\]

Indeed, \(\Lambda\ge r_i\), by the Rayleigh quotient of a coordinate vector, so every off-diagonal coefficient is at most \(2\Lambda\). The formula holds after summing over a spatial tuple, and does not require \(Z\) to be normal to the commuting manifold.

Thus the full-color bound \(2N/\rho^2\) used in the earlier geometry is replaced by \(2\Lambda\).

## Shape contraction

Use the tangent splitting into Cartan and orbit directions. With the notation of the horizontal source,

\[
B_DK=([K,D_I])_I,\qquad
C_YK=([K,Y_I])_I,\qquad
\Omega=(B_D^*B_D)^{1/2},
\]
\[
U=B_D\Omega^{-1},\qquad
W=C_Y\Omega^{-1},\qquad
S_Y=
\begin{pmatrix}
0&-P_{\mathcal C}W\\
-W^*P_{\mathcal C}&-U^*W
\end{pmatrix}.
\tag{6}
\]

Here \(\Omega\) acts by \(\omega_{ab}\) on the two real root-color directions. Equation (5) gives

\[
\boxed{
\|S_Z\|_{\rm HS}^2
\le2\|C_Z\Omega^{-1}\|_{\rm HS}^2
\le4\Lambda\|Z\|^2.}
\tag{7}
\]

This is a bound on the linear map from the normal vector \(Z\) to the shape operator. It is distinct from the complete curvature square obtained by summing over normal directions.

Write
\[
a=\max_I\|Y_I\|_{\rm op},\qquad
A=1-S_Y,\qquad J=\det A,\qquad \ell=\log J.
\]
Assume \(\|S_Y\|_{\rm op}\le\kappa<1\). The existing cone \(a\le\rho/32\) permits \(\kappa=5/16\). Minimality gives \(\operatorname{Tr}S_Z=0\). The vertical Jacobian gradient \(G=\nabla_Y\ell\) therefore satisfies

\[
\begin{aligned}
\|G\|
&\le2\sqrt\Lambda\,\|A^{-1}-1\|_{\rm HS}\\
&\le\frac{2\sqrt\Lambda}{1-\kappa}\|S_Y\|_{\rm HS}
\le\frac{4\Lambda}{1-\kappa}\|Y\|,
\qquad \|Y\|^2\le pNa^2.
\end{aligned}
\tag{8}
\]

## Complete curvature

The Cartan-Cartan second fundamental form vanishes. For a fixed real unit root-orbit tangent, the Cartan evaluation covariance is \(2\,1_p\). The normal projection removes the one spatial direction parallel to that root. Thus its sum over Cartan inputs is \(2(p-1)/\omega_\alpha^2\). Counting both real root generators and both orders of the mixed term gives exactly

\[
\|\mathrm{II}_{\rm mixed}\|^2
=8(p-1)S_2.
\tag{9}
\]

For the orbit-orbit part, write \(v_\gamma\) for an orthonormal orbit tangent and use
\[
\mathrm{II}(v_\alpha,v_\gamma)
=P_\perp[t_\alpha/\omega_\alpha,v_\gamma].
\]
For a fixed \(t_\alpha\), the two real tangents belonging to a root \(\gamma\) are its two Hermitian root matrices multiplied by the unit spatial vector \(\Delta_\gamma/\omega_\gamma\), up to an orthogonal rotation of that real root plane. Consequently,

\[
\sum_\gamma\|[t_\alpha,v_\gamma]\|^2
=\sum_{\text{real off-diagonal }t_\gamma}
\|[t_\alpha,t_\gamma]\|_{\rm HS}^2
\le2N.
\tag{10}
\]

The last step adds the omitted Cartan color generators and uses the full adjoint Casimir. Keeping the first root weight gives

\[
\|\mathrm{II}_{\rm orbit}\|^2
\le2N\sum_{\text{real root }\alpha}\omega_\alpha^{-2}
=4NS_2.
\]

Hence

\[
\boxed{
\|\mathrm{II}\|^2\le4(N+2p-2)S_2,
\qquad
\|\mathrm{II}\|^2\le4(N+16)S_2\quad(p=9).}
\tag{11}
\]

At an exactly collinear base, the orbit-orbit term vanishes: all orbit accelerations have the common spatial direction and are tangent to the commuting manifold. Therefore \(\|\mathrm{II}\|^2=64S_2\) at such a point for \(p=9\). This last identity is only a pointwise observation. A collinear subset has zero measure in the full base and is not itself an open physical tube.

The scalar produced by flattening the normal Jacobian is

\[
V_J=\frac1{4N}\Delta_Y\ell+\frac1{8N}|\nabla_Y\ell|^2.
\]

The exact shape expression from the metric source and (11) imply the weighted lower bound

\[
\boxed{
V_J\ge-\frac{\|\mathrm{II}\|^2}{4N(1-\kappa)^2}
\ge-\frac{N+16}{N(1-\kappa)^2}S_2.}
\tag{12}
\]

## Complete horizontal drift

The horizontal derivative includes normal parallel transport. Along an orbit direction generated by \(K\), gauge covariance gives the exact identity

\[
H_{[K,D]}\ell=-\langle G,[K,Y]\rangle.
\tag{13}
\]

Using the weighted unit orbit generators \(t_\alpha/\omega_\alpha\), followed by the same operator-norm commutator estimate as in the earlier horizontal proof, gives

\[
\begin{aligned}
\|\nabla_{\rm orbit}^h\ell\|^2
&\le\frac{4pa^2}{\rho^2}\|G\|^2\\
&\le\frac{64p^2}{(1-\kappa)^2}
\frac{N\Lambda^2a^4}{\rho^2}.
\end{aligned}
\tag{14}
\]

For a Cartan direction \(H\), differentiate \(D(t)=D+tH\) and extend \(Y\) by normal parallel transport. The fixed Cartan frame and the normalized root orbit frame are intrinsically parallel along this curve. As before,

\[
Y'=-S_YH=UW^*H,\qquad
\|Y'\|\le b\|H\|,\qquad
b=\frac{2\sqrt p\,a}{\rho}.
\tag{15}
\]

The weighted graph identity now gives

\[
\begin{aligned}
\|\Omega'\Omega^{-1}\|_{\rm HS}^2
&\le2\sum_{a<b}
\frac{|H_b-H_a|^2}{\omega_{ab}^2}
\le2\Lambda\|H\|^2,\\
\|U'\|_{\rm HS}^2
&\le2\sum_{a<b}
\frac{|H_b-H_a|^2}{\omega_{ab}^2}
\le2\Lambda\|H\|^2.
\end{aligned}
\tag{16}
\]

Put \(u=\sqrt{2\Lambda}\|H\|\). Since
\(W'=C_{Y'}\Omega^{-1}-W\Omega'\Omega^{-1}\), equations (5), (15), and (16) show

\[
\|W'\|_{\rm HS}\le2bu,\qquad
\|S_Y'\|_{\rm HS}
\le(2\sqrt2+1)bu
=2\sqrt p(4+\sqrt2)
\frac{a\sqrt\Lambda}{\rho}\|H\|.
\tag{17}
\]

Differentiate the shape block in its parallel tangent frame. Minimality persists along the lifted curve, so

\[
|H_H\ell|
\le\frac{\|S_Y\|_{\rm HS}\|S_Y'\|_{\rm HS}}{1-\kappa}
\le
\frac{4p(4+\sqrt2)}{1-\kappa}
\frac{\sqrt N\,\Lambda a^2}{\rho}\|H\|.
\tag{18}
\]

This bounds the norm of the complete Cartan derivative functional; no further tangent-dimension factor is inserted. Adding its square to (14) gives

\[
\boxed{
|\nabla^h\ell|^2
\le
\frac{16p^2(22+8\sqrt2)}{(1-\kappa)^2}
\frac{N\Lambda^2a^4}{\rho^2}.}
\tag{19}
\]

At \(p=9\), \(a\le\rho/32\), and \(\kappa=5/16\), the same numerical constants as in the horizontal source give

\[
|\nabla^h\ell|^2\le\frac{N\Lambda^2\rho^2}{10},
\qquad
\langle\nabla^h\ell,A^{-2}\nabla^h\ell\rangle
\le\frac{N\Lambda^2\rho^2}{5}.
\tag{20}
\]

The exact flattened horizontal square therefore obeys

\[
\boxed{
q_{\rm hor}^J[u]
\ge\frac{64}{441N}\int\sum_\mu\|\mathcal H_\mu u\|^2
-\int\frac{\Lambda^2\rho^2}{40}|u|^2.}
\tag{21}
\]

Here \(\mathcal H\) retains the normal connection and any unitary fermion-frame connection. The real Jacobian drift has been bounded, rather than discarded.

## Physical form

Let \(\mathscr U\) be a gauge-invariant open normal domain over a regular commuting base, with \(a(Y)<\rho(D)/32\), and assume its map \(\Phi(D,Y)=D+Y\) is injective. Put \(\Omega_{\rm phys}=\Phi(\mathscr U)\). These are the actual domains and form conventions of the normal-tube source.

After the unitary pullback and multiplication by \(J^{1/2}\), the complete geometry costs at most

\[
\begin{aligned}
\mathcal E_{\rm geo}(D)
&=\frac{256(N+16)}{121N}S_2(D)
+\frac{\Lambda(D)^2\rho(D)^2}{40}\\
&\le
\left[\frac{128}{121}(N+16)+\frac N{20}\right]r_*(D)
<10Nr_*(D).
\end{aligned}
\tag{22}
\]

For the second term use both inequalities for \(\Lambda\) in (4):
\(\Lambda^2\rho^2\le N\Lambda\le2Nr_*\).
Thus no upper bound on \(\rho\) or on the background amplitude is required.

Let \(q_{\rm fib}(D)\) be the exact normal kinetic form plus the complete nonlinear bosonic and Yukawa potentials, before adding the scalar mass. Combining (12) and (21) gives an actual physical comparison

\[
\begin{aligned}
q_{N,m}^{\rm tube}[J^{-1/2}u]\ge{}&
\frac{64}{441N}\int\sum_\mu\|\mathcal H_\mu u\|^2
+\int q_{\rm fib}(D)[u_D]\,d\mathrm{vol}_M\\
&+\int\frac{Nm^2}{2}(|D|^2+|Y|^2)|u|^2
-\int\mathcal E_{\rm geo}(D)|u|^2.
\end{aligned}
\tag{23}
\]

The mass splitting is exact because the commuting cone's radial vector is tangent and \(Y\) is normal.

To insert the complete weighted fiber theorem, define its separate row parameter

\[
\eta(D)=
\max_{p<q}\frac1{\omega_{pq}}
\sum_{c\ne p,q}
(\omega_{pc}^{-2}+\omega_{qc}^{-2}).
\tag{24}
\]

Assume \(\eta(D)\le2^{-18}\) throughout the base. The source proves

\[
q_{\rm fib}(D)
\ge\frac14N_{\rm b}+\frac78F_{\rm exc}
-\mathcal E_{\rm w}(D),\qquad
\mathcal E_{\rm w}=\mathcal B+32768S_2,
\tag{25}
\]

where \(\mathcal B=2\mathbb E_{\mu_D}V_4\) is the exact reference Gaussian quartic scalar. Its bound
\[
\mathcal B\le\frac{57}{4N}
\sum_a\left(\sum_{b\ne a}\omega_{ab}^{-1}\right)^2
\le\frac{57}{2}S_2
\]
implies
\[
\mathcal E_{\rm w}\le\frac{65593}{2}S_2
\le\frac{65593}{4}Nr_*.
\]

Round \(64/441\) down to \(1/8\). The combined physical form consequently satisfies

\[
\boxed{
\begin{aligned}
\widetilde H^D_{\Omega_{\rm phys},N,m}\ge{}&
\frac1{8N}\mathcal H^*\mathcal H
+\frac14N_{\rm b}+\frac78F_{\rm exc}\\
&+\frac{Nm^2}{2}(|D|^2+|Y|^2)
-16409Nr_*(D).
\end{aligned}}
\tag{26}
\]

This retains every bosonic and fermionic state. On a base region with \(r_*\le R_2<\infty\), the scalar majorant is bounded at fixed rank. The compact-core comparison therefore extends by the same Dirichlet/Friedrichs closure argument as in the source. Alternatively, before using a row bound one may retain the exact scalar \(\mathcal E_{\rm geo}+\mathcal E_{\rm w}\) in (23)–(25).

## Actual weighted heat bound

Suppose in addition that \(r_*(D)\le R_2\) throughout the open base. For every \(\beta,m>0\),

\[
\boxed{
\begin{aligned}
\operatorname{Tr}_{\rm singlet}
e^{-\beta H^D_{\Omega_{\rm phys},N,m}}
\le{}&
\exp\left(16409\beta NR_2+\frac{512NR_2}{\beta^2}\right)
256^{N-1}\\
&\times
\left[2\sinh\left(\frac{\beta m}{4}\right)\right]^{-9(N-1)}.
\end{aligned}}
\tag{27}
\]

Here is the complete connection to the physical trace. Quotient the gauge-orbit directions and flatten the base Jacobian \(J_0=\prod_{a<b}\omega_{ab}^2\), exactly as in the regular-tube heat proof. Its scalar is nonnegative because
\(\Delta_D\log J_0=28S_2>0\).
Drop the nonnegative orbit derivative squares and the normal regulator. Enlarge the actual Dirichlet normal domain to complete fibers, and forget the residual torus and Weyl restrictions. This is an enlargement of the Hilbert space, with no additional \(N!\) factor.

The remaining horizontal derivative is a unitary connection on the full normal-and-fermion bundle. The fiber comparison operator is \(N_{\rm b}/4+7F_{\rm exc}/8\), whose trace is the complete product

\[
256^{N-1}\prod_{a<b}
\left(
\frac{1+e^{-7\beta\omega_{ab}/8}}
{1-e^{-\beta\omega_{ab}/4}}
\right)^{16}
\le256^{N-1}\prod_{a<b}
\coth\left(\frac{\beta\omega_{ab}}8\right)^{16}.
\tag{28}
\]

For \(z>0\),
\[
\log\coth z
=\log\left(1+\frac2{e^{2z}-1}\right)
\le\frac2{e^{2z}-1}\le\frac1{z^2}.
\]
Therefore
\[
16\sum_{a<b}\log\coth(\beta\omega_{ab}/8)
\le\frac{1024S_2}{\beta^2}
\le\frac{512NR_2}{\beta^2}.
\tag{29}
\]

Compress to the parallel finite-Hermite bundles used in the earlier heat proof. Fiber min-max preserves the uniform bound (28)–(29) for every compression. Finite-bundle Feynman–Kac and Schatten Hölder along the path then bound the matrix factor by this constant; varying eigenvectors and normal parallel transport add no multiplicity. The scalar operator is
\(-\Delta_D/(8N)+Nm^2|D|^2/2\),
whose full-space heat trace is the last factor in (27).

The same compact-base oscillator comparison and Hermite form-core exhaustion as in the cited proof pass this estimate to the infinite fiber. Finally, physical min-max and the scalar shift \(16409NR_2\) prove (27). The weighted assumptions improve the constants entering that already established argument; they do not replace the actual kinetic form by a frozen-fiber trace.

## Open separated region

The estimates apply on full-dimensional open base regions. For example, fix a spatial unit vector \(e\), order the projected positions \(e\cdot D_a\), and divide them into consecutive blocks of size one or two. Require strictly positive longitudinal within-pair gaps greater than \(\rho_0\), and longitudinal gaps between adjacent blocks greater than \(R\ge\rho_0\). The other eight spatial coordinates are unrestricted. The resulting labeled region is open; taking its permutation-invariant union gives the corresponding gauge-invariant base condition.

Joint distances dominate projected distances. A point in one block is at distance at least \(R|j-k|\) from every point in block \(k\). Since there are at most two points per block,

\[
r_*(D)
\le\frac1{\rho_0^2}+\frac{2\pi^2}{3R^2}
=:R_2,
\tag{30}
\]

and the weighted fermion condition follows from

\[
\eta(D)\le
\max\left\{
\frac{4\pi^2}{3\rho_0R^2},
\frac2{R\rho_0^2}+\frac{4\pi^2}{3R^3}
\right\}.
\tag{31}
\]

Choose fixed \(R\) sufficiently large that (31) is at most \(2^{-18}\). These are open-region bounds independent of rank; no exactly collinear support is used. Any injective normal domain over this base satisfying the cone condition obeys (26)–(27). The finer scalar \(\mathcal B=O(\log^2N)\) from the fiber source can also be retained, though it is not needed for the linear-rank majorant.

At fixed \(\beta,m,\rho_0,R>0\), the logarithm of the right side of (27) is \(O(N)\), so its normalized rank upper limit is at most zero. This is an upper bound for the stated local Dirichlet trace, not a matching limit or a statement about its Gibbs probability. Existing packing bounds can give stronger suppression at fixed positive mass.

## Scope

The geometric error is now \(O(N)\) on the stated weighted base regions, and the full horizontal Jacobian drift and complete physical singlet trace are included. A controlled cover, IMS localization cost, and collision or noncommuting block region remain separate questions. No global thermal trace estimate, full-sequence planar limit, mass-removal limit, or low-temperature exponent follows from this local theorem alone.
