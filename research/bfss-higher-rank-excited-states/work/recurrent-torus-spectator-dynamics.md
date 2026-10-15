# Recurrent torus spectator dynamics

Date: 2026-10-16. Batch: 053. Status: a new exact shear–spin-one cancellation and confined scalar subsystem, the complete spectator variational Hamiltonian, a targeted shear Floquet diagnostic, and an exact change of spin-three frozen inertia; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully and the current status consulted. The [complete quartic cell](weighted-quartic-core-operator.md), [mixed perpendicular tensor](perpendicular-positive-channel.md), [spin-one tensor](active-spin-one-quartic.md), and [zero-charge recurrent torus](zero-charge-recurrent-torus.md) are accepted inputs. Their unchanged certificates are not rerun.

## Result

The previously uncomputed complete shear–spin-one coefficient vanishes:

$$
\boxed{\mathcal V_{s^2a^2}=0.}
\tag{1}
$$

This cancellation includes the physical spin-one Green response and the nonzero removed-gauge charge correction. It does not follow from symmetry alone. Consequently the five shear spectators around the recurrent torus satisfy an actual periodic Hamiltonian equation depending only on the occupied perpendicular matrix $B(t)$. Their instantaneous potential is uniformly positive. One new numerical Floquet calculation finds five distinct elliptic pairs; it is a diagnostic, not a rigorous stability certificate.

An immediate exact consequence of the same cancellation is a different full scalar invariant subsystem with $c=b=p_c=p_b=0$. It separates into two individually confining quartic factors of opposite energy sign. Equal positive factor energies give compact zero-energy motion; fixed-line motions in both factors have zero physical charge. This does not imply transverse stability or a quantum reducing subspace.

The other seven spectator coordinates satisfy a separate equation driven by both torus angles. Its exact quadratic potential has at least two positive and two negative eigenvalues at every phase. Its inertia is $(2+,5-)$ at one torus slice and $(3+,4-)$ at another, so a spin-three Hessian eigenvalue crosses zero on the torus. These frozen signs do not classify the time-dependent Hamiltonian flow. In particular, the new calculation does not establish a polynomially bounded complete spectator evolution or a fixed full-neighborhood quantum gap.

All twelve spectator momenta are retained. The entire 24-dimensional spectator phase space satisfies the linearized physical moment constraint; no spectator direction is removed by that constraint.

## Shear coefficient

Use the ambient trace convention

$$
s_i=S_{ij}T_j,\qquad S^{\mathsf T}=S,\quad \operatorname{tr}S=0,
\qquad \|s\|^2=2\operatorname{tr}S^2,
$$

$$
a_{i,jk}=\delta_{ij}v_k+\delta_{ik}v_j
-\frac23\delta_{jk}v_i,
\qquad |a|^2=\frac{20}{3}|v|^2.
\tag{2}
$$

Write $D_s=\tfrac12D^3V(\mathbf T)[s,s]$, $D_a=\tfrac12D^3V(\mathbf T)[a,a]$, and $D_{sa}=D^3V(\mathbf T)[s,a]$. Define

$$
I_1=\operatorname{tr}S^2|v|^2,
\qquad I_2=v^{\mathsf T}S^2v.
$$

The full five-shear/three-spin-one matrix contraction gives

$$
\begin{aligned}
B_{sa}&=5I_1-8I_2,\\
(D_s,D_a)&=-10I_1+30I_2,\\
D_{sa}&=D_g+D_{12},\qquad (D_g,D_{12})=0,\\
\|D_g\|^2&=96I_1-144I_2,\qquad
\|D_{12}\|^2=60I_2.
\end{aligned}
\tag{3}
$$

Here $B_{sa}$ is the coefficient of the mixed square in the bare quartic. The vector $D_g$ lies in the complete broken-gauge spin-two subspace, on which the ambient potential Hessian has eigenvalue $2$. The remainder $D_{12}$ lies in the physical spin-one subspace with Hessian eigenvalue $12$. There is no spin-three component. The calculation uses an orthogonal projection onto all five real symmetric traceless gauge generators, then verifies the eigenvalue $12$ on the entire remainder. Thus the physical remainder is not discarded.

The time-dependent mixed source is $q^2rD_{sa}$. On the two source components,

$$
\mathcal J_2^\dagger(q^2r)=\frac r4,
\qquad
\mathcal J_{12}^\dagger(q^2r)=-\frac r6.
\tag{4}
$$

Both expressions are orthogonal to their respective periodic kernels $q$ and $qr$. The identities follow from $\mathcal J_\lambda r=(6-\lambda)q^2r$. The mixed bare time average is $\langle q^2r^2\rangle=2\mu/5$. For the pairing of the two pure sources, $D_s$ lies entirely in the shear block and

$$
\mathcal J_0^\dagger(q^3r^2)=\frac q6-\frac{q^5}{30},
\qquad
\left\langle q,\frac q6-\frac{q^5}{30}\right\rangle
=\frac{11\mu}{75}.
\tag{5}
$$

The bare mixed charge has time factor $(qr)'$, whose average vanishes. The mixed Green response in the gauge block is $rD_g/4$. Since $\langle r^2\rangle=2/3$, its corrected charge covector is $d_\xi=-\tfrac13(t_\xi,D_g)$. Therefore

$$
-\frac\mu2d^{\mathsf T}G^{-1}d
=-\frac\mu{18}\|D_g\|^2.
\tag{6}
$$

The pure responses have even time parity and give no further charge. The other broken-generator representations are trace-orthogonal to this mixed source. Combining the direct quartic, pure-source pairing, mixed Green pairing, and charge term gives

$$
\begin{aligned}
\mathcal V_{s^2a^2}
&=\mu\Bigl[
\frac25B_{sa}+\frac{11}{75}(D_s,D_a)
{}-\frac1{180}\|D_g\|^2-\frac1{30}\|D_{12}\|^2\Bigr]\\
&=0.
\end{aligned}
\tag{7}
$$

Equivalently, the gauge Green term $\mu\|D_g\|^2/20$ and the charge term in (6) combine to $-\mu\|D_g\|^2/180$. Substitution of (3) then cancels the coefficients of both $I_1$ and $I_2$ separately. Retaining only the previously known gauge example would miss the last term in (7).

## Exact confined subsystem

Canonical conjugation acts by $(s,c,a,b)\mapsto(s,-c,-a,-b)$, while time reflection acts by $(s,c,a,b)\mapsto(s,c,-a,-b)$. Their product reverses $c$ alone and preserves the scalar quartic. The central $-I\in\operatorname{SO}(6)$ reverses $b$ alone. Hence the complete $c$ and $b$ gradients vanish on $c=b=0$, for arbitrary $s,a$. Since the kinetic form is block diagonal, the cotangent plane $c=b=p_c=p_b=0$ is invariant under the full scalar Hamiltonian.

Time reflection excludes the odd $a$ terms on this plane. The accepted pure-shear and pure-spin-one tensors, together with (1), therefore give the exact separated Hamiltonian

$$
H_{sa}=H_s-H_a,\qquad
H_s=\frac12|p_s|^2+\frac\kappa4|s|^4,
\qquad
H_a=\frac{3\mu}{4}|p_a|^2+\frac4{75}|a|^4.
\tag{7a}
$$

Both $H_s$ and $H_a$ are conserved separately. For every $\mathcal E>0$, the invariant set $H_s=H_a=\mathcal E$ is compact in its full sixteen-dimensional phase space and lies on $H_{sa}=0$. The flow is complete there because the vector field is smooth and the positions and momenta remain bounded.

In particular, choose arbitrary fixed unit vectors $s_0\in V_2$ and $a_0\in V_1$. The fixed-line motions retain the actual momenta:

$$
\begin{gathered}
s=q(t)s_0,\qquad p_s=\dot q(t)s_0,
\qquad \ddot q=-\kappa q^3,\\
a=z(t)a_0,\qquad p_a=-\frac{2}{3\mu}\dot z(t)a_0,
\qquad \ddot z=-\frac{8\mu}{25}z^3.
\end{gathered}
\tag{7b}
$$

Choose their independent positive energies equal to $\mathcal E$. Each one-dimensional quartic oscillator is periodic, so their product gives compact recurrent zero-energy motion. For every infinitesimal physical compact symmetry $\xi$, the scalar moment contribution in either factor is a multiple of $(s_0,\xi s_0)$ or $(a_0,\xi a_0)$, which vanishes by skew-adjointness. The perpendicular spatial group fixes both factors. Thus these motions have zero physical moment map with all momenta in (7b) retained.

This is a full-gradient classical conclusion from the new coefficient, with no additional computation. It does not assert stability against the omitted $b,c$ directions. The lower-dimensional scalar phase space is not a reducing subspace of the full 45-variable quantum Hilbert space, and no fermion compression, quasimode, or approximate eigenvector follows from (7a).

## Complete variational Hamiltonian

Fix the accepted recurrent torus with occupied perpendicular direction $u$, amplitude $\sigma>0$, and

$$
\begin{gathered}
k=\frac{12\mu^2}{25},\qquad
\beta=\frac{\kappa-4/7}{4},\qquad
\nu=\sqrt{1+\beta/k}-1,\qquad 0<\nu<\frac14,\\
a(t)=\sqrt{3\mu\nu}\,\sigma
\bigl(\cos\psi\,e_x+\sin\psi\,e_y\bigr),\qquad
\psi=\Omega t+\psi_0,\\
B(t)=\sigma(E\cos\theta+F\sin\theta),\qquad
\theta=\omega t+\theta_0,\\
\Omega^2=2k(1+\nu)\sigma^2,
\qquad \omega^2=2k\nu(1+\nu)\sigma^2.
\end{gathered}
\tag{8}
$$

The bound on $\nu$ follows from the previously accepted coefficient intervals. Put

$$
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},\quad
E_{2c}=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},\quad
E_{2s}=\frac{e_{12}+e_{21}}{\sqrt2},
$$

$$
\alpha=\frac{\sqrt\nu}{2},\qquad
E=\alpha E_{2c}+\sqrt{1-\alpha^2}E_0,
\qquad F=E_{2s}.
\tag{9}
$$

The exact time-reflection symmetry leaves only the quartic degree patterns $(ab)^4$, $W^2(ab)^2$, and $W^4$, where $W=(s,c)$. Canonical conjugation excludes $sca^2$ and $scb^2$, and odd total perpendicular degree is forbidden. Thus there is no $s$–$c$ block in the spectator Hessian and no linearized coupling to the $ab$ variables at $W=p_W=0$.

Let $Q_c=(\operatorname{tr}C_iC_j)_{ij}$ and $n_c=\|c\|^2$. With mass-one shear coordinates, the complete spectator quadratic Hamiltonian is

$$
\begin{aligned}
H_W^{(2)}(t)
={}&\frac12|p_s|^2-\frac\mu2|p_c|^2
+V_s(t,s)+V_c(t,c),\\
V_s={}&\left(2-\frac\kappa2\right)\sigma^2\operatorname{tr}S^2
+(3\kappa-4)\operatorname{tr}(S^2B^2)
+\kappa(\operatorname{tr}SB)^2,\\
V_c={}&\frac{36\mu}{5}\operatorname{tr}
\left[\left(B^2-\frac{\sigma^2}{3}I\right)Q_c\right]
+\frac4{35}\left(3a^{\mathsf T}Q_ca-2|a|^2n_c\right).
\end{aligned}
\tag{10}
$$

In particular, with $V_s=\tfrac12s^{\mathsf T}A_s(t)s$ and $V_c=c^{\mathsf T}M_c(t)c$, the actual equations are

$$
\begin{array}{ll}
\dot s=p_s,&\dot p_s=-A_s(t)s,\\
\dot c=-\mu p_c,&\dot p_c=-2M_c(t)c,
\end{array}
\qquad
\ddot s=-A_s(t)s,\qquad
\ddot c=2\mu M_c(t)c.
\tag{11}
$$

The opposite kinetic signs in (11) are essential. No condition $p_W=0$ is imposed. Since the base has $W=p_W=0$ and the compact symmetry preserves each representation block, the differential of its moment map vanishes on all these spectator variations. They are physical linearized directions.

## Periodic shear block

Use the trace-orthonormal shear basis $(E_0,E_{2c},E_{2s},E_{1c},E_{1s})$, where $E_{1c}=(e_{13}+e_{31})/\sqrt2$ and $E_{1s}=(e_{23}+e_{32})/\sqrt2$. Its mass-one coordinate basis is the corresponding ambient shear divided by $\sqrt2$. Define dimensionless functions

$$
d=\frac{\sqrt{1-\alpha^2}}{\sqrt6}\cos\theta,
\qquad e=\frac\alpha{\sqrt2}\cos\theta,
\qquad f=\frac1{\sqrt2}\sin\theta,
\qquad
\frac B\sigma=\begin{pmatrix}d+e&f&0\\f&d-e&0\\0&0&-2d\end{pmatrix}.
\tag{12}
$$

The complete $5\times5$ shear matrix splits into a $3\times3$ even block and a $2\times2$ odd block. With $a_0=2-\kappa/2$ and $a_1=3\kappa-4$,

$$
\begin{aligned}
\frac{A_{s,\mathrm{even}}}{\sigma^2}
&=a_0I_3+a_1
\begin{pmatrix}
3d^2+(e^2+f^2)/3&2de/\sqrt3&2df/\sqrt3\\
2de/\sqrt3&d^2+e^2+f^2&0\\
2df/\sqrt3&0&d^2+e^2+f^2
\end{pmatrix}
+\kappa vv^{\mathsf T},\\
v&=(\sqrt6d,\sqrt2e,\sqrt2f)^{\mathsf T},\\
\frac{A_{s,\mathrm{odd}}}{\sigma^2}
&=a_0I_2+a_1\left[
\frac{5d^2+e^2+f^2}{2}I_2
+d\begin{pmatrix}e&f\\f&-e\end{pmatrix}\right].
\end{aligned}
\tag{13}
$$

These are explicit trigonometric matrices of the form $A_0+A_c\cos2\theta+A_{\sin}\sin2\theta$. Their coefficient period is $\pi/\omega$. The accepted trace inequality $\operatorname{tr}(S^2B^2)\le\tfrac12\sigma^2\operatorname{tr}S^2$ and $\kappa<4/3$ give

$$
A_s(t)\ge\kappa\sigma^2I_5,
\qquad
\operatorname{tr}A_s(t)
=\left(\frac{10}{3}+\frac{7\kappa}{2}\right)\sigma^2.
\tag{14}
$$

Uniform positivity of (14) alone does not imply Floquet stability. A new DOP853 integration of only (13), in the variable $\theta$, gives the following multipliers over its coefficient period. The constants are the previously recorded numerical $\mu,\kappa$, and $\omega/\sigma=0.204840503478861\ldots$.

| Shear block | Numerical multiplier pair |
| --- | --- |
| Even | $0.729037711428\pm0.684473531494i$ |
| Even | $0.652415852270\pm0.757861171790i$ |
| Even | $-0.976420308156\pm0.215878164296i$ |
| Odd | $-0.829652264843\pm0.558280502472i$ |
| Odd | $-0.975915341757\pm0.218149594829i$ |

The numerical symplectic defects are below $8\times10^{-13}$. All displayed pairs are distinct and have modulus one to the recorded precision. This is evidence for bounded shear evolution, not a proved multiplier enclosure or a replacement for the remaining spin-three analysis. The first-order variables used by the solver are $(s,\partial_\theta s)$; the actual pair $(s,p_s)$ differs by a constant invertible conjugation, so the multipliers are the same.

## Spin-three coefficient

Let $L_x,L_y,L_z$ be the Hermitian spin-three angular momentum matrices on the complexified real harmonic-cubic space, normalized by $L_x^2+L_y^2+L_z^2=12I$. On the real space the quadratic combinations below are real symmetric. The exact tensor identity is

$$
e^{\mathsf T}Q_ce
=\frac1{15}\left(9|e|^2\|c\|^2
-\langle c,(e\cdot L)^2c\rangle\right).
\tag{15}
$$

For a unit axis its relative eigenvalues are $(9-m^2)/15$, $m=-3,\ldots,3$, matching the accepted tensor contraction. Rotation covariance and polarization give (15) for every $e$. Set $D=B^2-\sigma^2I/3$. Since $\operatorname{tr}D=0$, (10) becomes the full matrix formula

$$
\boxed{M_c(t)=
-\frac{12\mu}{25}\sum_{i,j}D_{ij}(t)\frac{L_iL_j+L_jL_i}{2}
-\frac4{175}\left(|a(t)|^2I+(a(t)\cdot L)^2\right).}
\tag{16}
$$

The first summand depends on $\theta$, and the second depends on $\psi$. The actual temporal equation therefore has both frequencies $\omega,\Omega$; no irrationality of their ratio is asserted. The two-angle torus is the appropriate base even without such an arithmetic assertion. Reflection in the third coordinate gives an exact $4+3$ split of the harmonic cubics, but does not remove either phase from the coefficients.

The trace is independent of $B$:

$$
\operatorname{tr}M_c=-\frac45|a|^2
=-\frac{12\mu\nu}{5}\sigma^2.
\tag{17}
$$

This negative trace does not make $M_c$ negative definite. In fact, every phase has at least two eigenvalues of each sign, with uniform bounds. To see this, normalize $\sigma=1$. The three-dimensional traceless-matrix identity $\operatorname{tr}B^4=\tfrac12(\operatorname{tr}B^2)^2$ gives $\operatorname{tr}D^2=1/6$. A traceless symmetric $3\times3$ matrix with this norm has $d_{\min}\le-1/6$ and $d_{\max}\ge1/6$.

For either chosen eigenaxis $e$ of $D$, the two-dimensional real harmonic-cubic space of magnetic weight $|m|=3$ perpendicular to $e$ satisfies $Q_c=\tfrac12\|c\|^2(I-ee^{\mathsf T})$. The first term of $V_c$ on that space is $-18\mu d_e\|c\|^2/5$. The second term is negative and is bounded below by $-8|a|^2\|c\|^2/35$. The min–max principle therefore gives

$$
\begin{aligned}
\text{at least two eigenvalues of }M_c
&\ \ge\ \mu\sigma^2\left(\frac35-\frac{24\nu}{35}\right)
\ \ge\ \frac{3\mu}{7}\sigma^2,\\
\text{at least two eigenvalues of }M_c
&\ \le\ -\frac{3\mu}{5}\sigma^2.
\end{aligned}
\tag{18}
$$

The last positive bound uses $\nu\le1/4$. Because the kinetic sign in (11) is negative, the positive potential directions in (18) are frozen hyperbolic directions. Their moving eigenspaces are not, merely from (18), invariant expanding bundles for the two-frequency flow.

## Inertia change

At $B=\sigma F$, one has $D=\sigma^2\operatorname{diag}(1/6,1/6,-1/3)$. Hence

$$
\frac{M_c}{\mu\sigma^2}
=\frac6{25}L_z^2-\frac{24}{25}I
-\frac{12\nu}{175}\left(I+L_{\widehat a}^2\right),
\qquad \widehat a\in\operatorname{span}(e_x,e_y),\quad |\widehat a|=1.
\tag{19}
$$

The first two terms have two positive eigenvalues, two zero eigenvalues and three negative eigenvalues. The last term is strictly negative. Thus there are at least five negative eigenvalues, while (18) supplies two positive ones. The inertia is exactly $(2+,5-)$, for every phase of $a$.

Now take the torus point $B=\sigma E$, $a=\sqrt{3\mu\nu}\,\sigma e_x$, and put $\tau=\sqrt{3\nu(4-\nu)}$. Then

$$
\frac D{\sigma^2}
=\operatorname{diag}\left(
\frac{\nu-2+\tau}{12},
\frac{\nu-2-\tau}{12},
\frac{2-\nu}{6}\right).
\tag{20}
$$

Coordinate reflections split the cubic space into an $xyz$ line and three two-dimensional spaces. In the $x$ space use tensors with $C_{xxx}=2u$, $C_{xyy}=-u+w$, $C_{xzz}=-u-w$ and their symmetric permutations; their norm is $10u^2+6w^2$. The $y,z$ spaces are obtained by changing the distinguished axis, taking the other two axes in the order $(x,z)$ and $(x,y)$, respectively. Their diagonal contractions are

$$
\begin{aligned}
Q^{(x)}&=(6u^2+2w^2,\ 2(-u+w)^2,\ 2(-u-w)^2),\\
Q^{(y)}&=(2(-u+w)^2,\ 6u^2+2w^2,\ 2(-u-w)^2),\\
Q^{(z)}&=(2(-u+w)^2,\ 2(-u-w)^2,\ 6u^2+2w^2).
\end{aligned}
\tag{21}
$$

Substitution into $V_c/(\mu\sigma^2)$ gives real $2\times2$ quadratic matrices. Their determinants, before dividing by the positive norm matrix $\operatorname{diag}(10,6)$, are

$$
\begin{aligned}
\Delta_x&=\frac{216}{1225}
\left(-69\nu^2+21\nu\tau+252\nu-98\tau-294\right),\\
\Delta_y&=-\frac{216}{1225}
\left(129\nu^2+49\nu\tau-420\nu-98\tau+294\right),\\
\Delta_z&=-\frac{432\nu}{1225}
\left(-93\nu+28\tau+252\right).
\end{aligned}
\tag{22}
$$

All three are strictly negative for $0<\nu\le1/4$: use $0<\tau<7/4$, drop the favorable terms, and obtain respectively a negative upper bound, a positive lower bound for the parentheses, and a positive lower bound for the parentheses. For example the second parentheses are at least $294-105-343/2=35/2>0$. Each two-dimensional block therefore has one eigenvalue of either sign. The $xyz$ line has coefficient $-12\nu/35$ times its norm. The complete inertia at this point is exactly $(3+,4-)$.

Keeping the $a$ phase fixed and varying $\theta$ continuously from $0$ to $\pi/2$ connects the points used in (19) and (20). At least one eigenvalue of $M_c$ must cross zero. This is a statement over the actual torus phase set; it does not require that one particular temporal orbit attain both selected phase pairs.

## Computation and limit

The new [spectator coefficient script](recurrent-torus-spectator-coefficient.py) evaluates (3) on all five shear and all three spin-one coordinates, verifies the complete gauge projection and physical eigenvalue, and derives the three endpoint matrices and determinants in (22). Its successful [output](recurrent-torus-spectator-coefficient.txt) is retained. The separate new [shear Floquet script](recurrent-torus-shear-floquet.py) integrates only the newly determined periodic equation (13); its [output](recurrent-torus-shear-floquet.txt) includes the full Fourier matrices, numerical multipliers, and symplectic defects. The earlier unused-spatial Floquet calculation is not imported or rerun. No two-frequency spin-three evolution is numerically classified here.

The new conclusions concern the actual scalar variational Hamiltonian and its full momenta. The complete quantum operator still has the Clifford term, inherited covariance and minimal-domain condition. The [spectator threshold](recurrent-torus-spectator-threshold.md) already keeps the spectator momenta unrestricted; the present result identifies its remaining spectator coefficient rather than closing that alternative.

The exact shear cancellation and numerical elliptic shear return sharpen the local problem at the original $ab$ torus to the spin-three two-frequency cocycle and nonlinear spectator coupling. Neither the uniform mixed signs nor the inertia change in (18)–(22) proves hyperbolic growth, a center trichotomy, a smooth invariant manifold, or a normalized approximate eigenvector. The distinct confined subsystem (7a) is an exact nonlinear consequence, but its transverse stability and quantum relevance are not determined here.
