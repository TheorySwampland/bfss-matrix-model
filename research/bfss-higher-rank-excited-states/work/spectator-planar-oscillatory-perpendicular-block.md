# Spectator planar oscillatory perpendicular block

Date: 2026-10-23. Batch: 080. Status: the exact complete thirty-coordinate perpendicular Hessian on the accepted axial oscillatory channel, its three scalar Jacobi targets, and its residual physical moment constraint. These new deductions await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the [mixed perpendicular tensor](perpendicular-positive-channel.md#mixed-coefficient), its [spin-three stiffness formulation](spectator-tetrahedral-feedback.md#stiffness-spectrum), the [axial oscillatory channel](spectator-planar-oscillatory-channel.md), and its [complete normal map](spectator-planar-oscillatory-normal-map.md). No old coefficient calculation, return certificate, or trajectory is rerun. No new ODE computation is performed here.

## Result

Use the actual axial embedding

$$
S=\frac{x}{\sqrt{12}}\operatorname{diag}(1,1,-2),
\qquad c=\sqrt\mu\,z e_c,\qquad a=b=0,
$$

$$
(e_c)_{ijk}X_iX_jX_k
=\frac12(X_1^3-3X_1X_2^2).
\tag{1}
$$

The shear and cubic profiles have unit ambient norm. In each of the six perpendicular spatial copies, introduce the trace-orthonormal basis

$$
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},\qquad
(E_{1c},E_{1s})=(O_{13},O_{23}),
$$

$$
(E_{2c},E_{2s})=
\left(\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},O_{12}\right),
\qquad O_{ij}=\frac{e_{ij}+e_{ji}}{\sqrt2}.
\tag{2}
$$

The complete perpendicular quadratic potential is

$$
V_b^{(2)}
=\sum_{\alpha=1}^6
\left[
K_0 b_{\alpha,0}^2
+K_1(b_{\alpha,1c}^2+b_{\alpha,1s}^2)
+K_2(b_{\alpha,2c}^2+b_{\alpha,2s}^2)
\right],
\tag{3}
$$

with the exact coefficients

$$
\boxed{
\begin{aligned}
K_0(x,z)&=\kappa x^2-\frac{6\mu^2}{5}z^2,\\
K_1(x,z)&=\left(\frac16+\frac{3\kappa}{8}\right)x^2
-\frac{3\mu^2}{5}z^2,\\
K_2(x,z)&=\frac23x^2+\frac{6\mu^2}{5}z^2.
\end{aligned}}
\tag{4}
$$

There is no \(xz\) coefficient. The scalar Hessian is twice the matrix in (3); the actual perpendicular kinetic term is \(|p_b|^2/4\). Consequently every component obeys

$$
\dot b=\frac{p_b}{2},\qquad
\dot p_b=-2K_j(x(t),z(t))b,\qquad
\ddot b+K_j(x(t),z(t))b=0.
\tag{5}
$$

The three scalar equations occur with multiplicities \(6,12,12\). They retain all thirty perpendicular positions and all thirty momenta.

At the exact fixed return shape, let \(a_*=A(\eta_*)\) be the accepted two-port amplitude gain. If \(F_j\) is the actual first two-port fundamental matrix of (5), in canonical variables \((b,p_b)\), define

$$
N_j=
\begin{pmatrix}a_*^{-1}&0\\0&a_*^{-2}\end{pmatrix}F_j.
\tag{6}
$$

The actual four-port normalized perpendicular map is \(N_j^2\). An expanding normalized multiplier exists in this sector precisely when

$$
\boxed{
\left|
\frac{(F_j)_{11}}{a_*}
+\frac{(F_j)_{22}}{a_*^2}
\right|>1+a_*^{-3}.
}
\tag{7}
$$

Thus the full perpendicular question reduces to three scalar two-by-two transfers, rather than a sixty-dimensional unconstrained integration. The coefficient signs alone do not establish (7).

## Complete tensor contraction

For one trace-free symmetric perpendicular matrix \(B\), the accepted complete mixed potential is

$$
\begin{aligned}
V_{s^2b^2}
={}&\left(2-\frac\kappa2\right)
\operatorname{tr}S^2\operatorname{tr}B^2
+(3\kappa-4)\operatorname{tr}(S^2B^2)
+\kappa(\operatorname{tr}SB)^2,\\
V_{c^2b^2}
={}&\frac{36\mu}{5}\operatorname{tr}(B^2Q_0(c)),
\qquad
Q_0(c)=Q_c-\frac{|c|^2}{3}I.
\end{aligned}
\tag{8}
$$

The cubic profile in (1) has

$$
Q_{e_c}=\operatorname{diag}\left(\frac12,\frac12,0\right),
\qquad
Q_0(c)=\mu z^2
\operatorname{diag}\left(\frac16,\frac16,-\frac13\right).
\tag{9}
$$

At the axial shear, \(\operatorname{tr}S^2=x^2/2\). The remaining contractions per squared unit coordinate are

| Sector | \(\operatorname{tr}(S^2B^2)\) | \((\operatorname{tr}SB)^2\) | \(\operatorname{tr}(B^2Q_0(c))\) |
| --- | ---: | ---: | ---: |
| \(W_0=\mathbb R E_0\) | \(x^2/4\) | \(x^2/2\) | \(-\mu z^2/6\) |
| \(W_1=\operatorname{span}(O_{13},O_{23})\) | \(5x^2/24\) | \(0\) | \(-\mu z^2/12\) |
| \(W_2=\operatorname{span}(E_{2c},O_{12})\) | \(x^2/12\) | \(0\) | \(\mu z^2/6\) |

Substituting this table into (8) gives (4). The perpendicular metric here is \(\operatorname{tr}B^2\); it is not the shear metric \(2\operatorname{tr}S^2\).

This is the entire \(b\) Hessian at the base. The \(a^2b^2\) term vanishes because \(a=0\), and the pure \(b\) quartic has zero Hessian at \(b=0\). Odd perpendicular degree is excluded by the central \(-I\in SO(6)\). Canonical conjugation excludes \(scb^2\), and time reflection excludes \(cab^2\), as recorded in the accepted tensor. In particular, no \(xz\) mixing can be recovered by retaining another perpendicular polarization. The same parity makes every mixed Hessian between \(b\) and the occupied or other nonperpendicular coordinates vanish at \(b=0\).

## Physical representation

The joint physical stabilizer of the shear and cubic profiles is

$$
D_3=\langle r=R_z(2\pi/3),\,h=R_x(\pi)\rangle.
$$

On the ordered basis (2),

$$
\rho(r)=1\oplus R(2\pi/3)\oplus R(4\pi/3),
\qquad
\rho(h)=1\oplus
\begin{pmatrix}-1&0\\0&1\end{pmatrix}
\oplus
\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
\tag{10}
$$

Thus

$$
\operatorname{Sym}_0(3)\big|_{D_3}=A_1\oplus E\oplus E.
\tag{11}
$$

The two real two-dimensional representations are equivalent. The finite symmetry alone would therefore allow a two-by-two multiplicity matrix mixing them. Their exact separation in (4) is stronger: both \(S^2\) and \(Q_0(c)\) are axial, and the complete contraction (8) is diagonal in their magnetic-weight decomposition. No claim of an axial symmetry of the full nonlinear cubic profile follows.

The \(SO(6)\) factor acts on the six copies identically. The complete perpendicular Jacobi system is

$$
\bigoplus_{j=0}^2
\left[
\begin{pmatrix}0&1/2\\-2K_j(t)&0\end{pmatrix}
\otimes I_{6\dim W_j}
\right].
\tag{12}
$$

At a base cubic port, every \(b\) variation is tangent to the energy shell. The port differential \(d\langle c,p_c\rangle\) vanishes on it, so its hitting-time correction also vanishes. Likewise \(d|s|\) vanishes on it. Therefore the actual section derivative and amplitude normalization restrict to the literal scalar matrices in (5)–(6); there is no omitted event projection in this block.

The three forced physical \(SO(3)\) rotation/moment pairs lie in the nonperpendicular coordinates. Since their orbit vectors have zero \(b,p_b\) components and the \(b\) moment is quadratic,

$$
dJ_{SO(3)}\big|_{V_b}=0,\qquad
V_b\subset\bigl(T(SO(3)\cdot z)\bigr)^\omega.
\tag{13}
$$

The whole sixty-dimensional \(b\) phase block consequently survives the accepted \(86\)-to-\(80\) linear normal quotient unchanged. Its decomposition is \(80=20_{\mathrm{other}}+60_b\).

## Actual normalized transfer

Let \(F_j(t)\) solve

$$
\dot F_j=
\begin{pmatrix}0&1/2\\-2K_j(x(t),z(t))&0\end{pmatrix}F_j,
\qquad F_j(0)=I_2.
\tag{14}
$$

Each has determinant one. A joint calculation of the base and these three matrices needs four axial state coordinates and twelve linear matrix entries. Equation (7) concerns their values at the exact fixed direction \(\eta_*\), or a rigorous enclosure covering it.

The accepted two-port relation reverses \(x\), preserves \(z\), and dilates their amplitudes by \(a_*\). Every coefficient (4) is even in \(x,z\) and homogeneous of degree two. With \(D_a=\operatorname{diag}(a,a^2)\), the second actual two-port transfer therefore equals

$$
F_{j,\mathrm{second}}=D_{a_*}F_jD_{a_*}^{-1}.
$$

After four ports the amplitude is \(a_*^2\), so

$$
\begin{aligned}
F_{j,4}&=D_{a_*}F_jD_{a_*}^{-1}F_j,\\
N_{j,4}&=D_{a_*}^{-2}F_{j,4}
=(D_{a_*}^{-1}F_j)^2=N_j^2.
\end{aligned}
\tag{15}
$$

This argument uses only the actual scalar coefficient symmetries. It does not replace the full four-port map by a reflected two-port map in uncomputed blocks.

Since \(\det N_j=a_*^{-3}\), the real quadratic characteristic polynomial proves

$$
\rho(N_{j,4})>1
\quad\Longleftrightarrow\quad
|\operatorname{tr}N_j|>1+a_*^{-3}.
\tag{16}
$$

The balanced matrices are

$$
C_j=a_*^{3/2}N_j\in\operatorname{Sp}(2,\mathbb R),
\qquad
C_{j,4}=C_j^2.
$$

Equivalently, (16) is

$$
|\operatorname{tr}C_j|>a_*^{3/2}+a_*^{-3/2}.
\tag{17}
$$

The weaker inequality \(|\operatorname{tr}C_j|>2\) detects a balanced hyperbolic pair but does not prove normalized expansion. Between these thresholds, every normalized multiplier can still contract.

One can also use the exact logarithmic profile of the accepted discrete self-similar orbit. Put \(\tau=T-t\), \(u=-\log\tau\), \(X(u)=\tau x(t)\), \(Z(u)=\tau z(t)\), and \(w(u)=\tau b(t)\). Then

$$
w''+3w'+\bigl[2+K_j(X(u),Z(u))\bigr]w=0.
\tag{18}
$$

The coefficient has period \(\log a_*\), because its two arguments change by the shear reflection after that logarithmic interval and (4) is even. Removing the damping by \(w=e^{-3u/2}v\) gives

$$
v''+\left[K_j(X(u),Z(u))-\frac14\right]v=0.
\tag{19}
$$

Normalized expansion requires a growing exponent of (19) greater than \(3/2\), not merely a positive exponent.

## Residual spatial moment

Write \(Y,\Pi\in\mathbb R^{5\times6}\) for the perpendicular positions and their actual canonical momenta in (2). A consistent sign convention for the residual \(SO(6)\) moment is

$$
J_6=Y^{\mathsf T}\Pi-\Pi^{\mathsf T}Y.
\tag{20}
$$

Its zero set is independent of the overall sign convention for pairing with rotation generators. The equations

$$
\dot Y=\Pi/2,\qquad
\dot\Pi=-2\operatorname{diag}(K_0,K_1,K_1,K_2,K_2)Y
$$

give \(\dot J_6=0\) exactly. At the axial base, \(Y=\Pi=0\), so \(dJ_6=0\). No regular linear \(SO(6)\) rotation/moment pair can be removed there.

The six column phase vectors \((Y_\alpha,\Pi_\alpha)\in\mathbb R^{10}\) obey \(J_6=0\) precisely when their span is isotropic. Equivalently,

$$
J_6^{-1}(0)=
\bigcup_{\ell\in\operatorname{Lag}(\mathbb R^{10})}
\ell\otimes\mathbb R^6.
\tag{21}
$$

Every such span has rank at most five; at rank five it is itself the unique containing Lagrangian. This is a singular quadratic constraint, not a sixty-dimensional unconstrained physical quotient.

For any chosen real scalar solution \(f_j\) of each equation, let \(A_j\) be an arbitrary constant matrix supported in \(W_j\otimes\mathbb R^6\). Then

$$
Y=\sum_j f_jA_j,\qquad
\Pi=2\sum_j\dot f_jA_j
\tag{22}
$$

has \(J_6=0\) identically, because \(A_i^{\mathsf T}A_j=0\) for \(i\ne j\). These data form a thirty-dimensional Lagrangian family, including at zeros of individual \(f_j\), since \((f_j,\dot f_j)\) never vanishes simultaneously.

In particular, a single-sector scalar branch has both spatial and active rotation moment zero:

$$
Y=f_jA,\qquad \Pi=2\dot f_jA,\qquad
J_6=0,\qquad
\sum_\alpha
\langle\Pi_\alpha,\rho_*(\xi)Y_\alpha\rangle=0.
\tag{23}
$$

The last equality uses skew-adjointness of every physical rotation generator. At an axial port the nonzero \(p_z\) allows an \(O(\epsilon^2)\) correction of its magnitude to restore \(H=0\) after adding \(\epsilon\) times (23). This changes neither moment and leaves the first-order \(b\) direction unchanged. Hence an expanding scalar branch, if established by (7), is tangent to exact nearby full zero-energy, zero-charge initial data. No invariant nonlinear one-color subsystem is asserted.

The corresponding bosonic quantum symmetry is equally explicit. In each sector write \(Y_j\in W_j\otimes\mathbb R^6\). For complex widths with positive real parts,

$$
\Phi_h(Y)=C_h
\exp\left[-\frac1{2h}\sum_{j=0}^2
\zeta_j\|Y_j\|_F^2\right]
\tag{24}
$$

is \(D_3\times SO(6)\)-invariant. The actual quadratic metaplectic flow acts identically on every copy of a scalar sector and preserves that invariance. Thus the residual spatial moment does not discard all symmetric wavepackets in a potentially expanding sector.

This bosonic statement is compatible with the actual finite coefficient fiber. The accepted [fixed-type section](squeezed-quantum-core.md#fixed-type-section-and-half-return) supplies a nonzero \(K\)-intertwiner \(F_\chi\) in the required conjugation and half-return sector; its restriction to \(D_3\times\operatorname{Spin}(6)\) remains nonzero. Tensoring the symmetry-compatible profile with this accepted coefficient, and imposing the inherited orbit and finite identifications, does not require a fictitious trivial Clifford vector. Subsequent transport still acts on the complete fiber. Equation (24) is not an approximate eigenvector or an infinite-aperture construction.

## Analytic limit

The three coefficients do not furnish an immediate sign proof of (7). In particular \(K_2\) is positive away from the origin, but a time-dependent positive stiffness does not determine its normalized multipliers.

Two exact comparison equations illustrate the threshold. With \(\alpha=3\mu^2\), \(\beta=18\mu^2\), the axial equations have the form

$$
x''+(\kappa x^2-\beta z^2)x=0,\qquad
z''+(\beta x^2-\alpha z^2)z=0.
\tag{25}
$$

Their known solutions \(x,z\) give normalized two-port multipliers \(-1\) and \(+1\), respectively. The second multiplier in either equation is fixed by determinant \(a_*^{-3}\). Thus both comparison equations lie exactly at the boundary in (16).

For the actual first perpendicular sector,

$$
K_0-(\kappa x^2-\beta z^2)
=\frac{14\beta}{15}z^2\ge0.
$$

Where \(x\ne0\), the substitution \(b=xf\) gives

$$
(x^2\dot f)'
+\frac{14\beta}{15}x^2z^2f=0.
\tag{26}
$$

This identity supplies Sturm comparison on suitable subintervals, not monotonicity of the multiplier magnitude through the zeros of \(x\). Neither \(x\) nor \(z\) solves any of the actual equations (4).

Likewise, for \(E_j=(\dot b^2+K_jb^2)/2\),

$$
\dot E_j=\frac12\dot K_jb^2.
\tag{27}
$$

At the initial normalized port, \(z=0\), \(x=1\), and \(\dot x=\eta_*<0\), so every \(\dot K_j(0)<0\). At the four-port endpoint \(K_j\) has increased by the positive factor \(a_*^4>1\). Therefore the coefficient derivative changes sign, even in the everywhere positive \(K_2\) sector. The elementary energy identity has no monotone gain.

The new concrete target is (7) for three literal scalar transfers, with the actual coefficient box, fixed return direction, endpoint amplitude, and residual moment condition retained. No perpendicular multiplier, normalized expansion, full quantum leakage, or infinite physical reinjection is established by this algebra alone.
