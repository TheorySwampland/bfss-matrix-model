# Spectator confined family classification

Date: 2026-10-20. Batch: 057. Status: an exact classification of the equal-energy zero-charge scalar \(sa\) family, an explicit eccentric family with actual transverse growth, and a new diagnostic on the commuting-shear stratum; new results await independent review. The unit [ENTRY](../ENTRY.md) was read fully. Accepted inputs are the [separated scalar Hamiltonian](recurrent-torus-spectator-dynamics.md#exact-confined-subsystem), [complete transverse tensor](spectator-confined-quantum-route.md#complete-transverse-coefficient), and [circular cone inequality](spectator-circular-cocycle.md#rational-certificate). No previous coefficient computation or cone validation is rerun.

## Result

The earlier axial and circular examples do not exhaust the confined scalar motions. Every central-quartic factor moves in a fixed plane or line. For an oriented shear plane, let \(\chi\in[0,2]\) be the norm of its physical rotation moment per unit abstract planar angular momentum. At common positive factor energy, the complete zero-charge constraint is

$$
\boxed{\lambda_a=\rho\chi\lambda_s,\qquad
0\leq\lambda_s\leq\min\{1,(\rho\chi)^{-1}\},\qquad
\rho=\left(\frac{12\mu^2}{25\kappa}\right)^{1/4}.}
\tag{1}
$$

Here each \(\lambda\) is angular momentum divided by its maximum at that energy. The convention at \(\chi=0\) is \(\lambda_a=0\), with no additional upper bound on \(\lambda_s\). The invariant \(\chi\) controls charge cancellation but does not classify the shear plane: two further polarization parameters generally remain.

A distinct stratum consists of a rotating shear in a commuting diagonal plane and a fixed-line spin-one oscillator. Both physical charges vanish separately. The simplest shear circle in this stratum has sizeable finite-time growth in both complete transverse blocks in a new short diagnostic. That observation is not a hyperbolicity certificate.

There is also a proved dynamical result beyond the old circular orbit. Its reflection-preserving polarization supports an exact homologous family of eccentric quartic rosettes. For every radial asymmetry \(0\leq e\leq10^{-4}\), every relative phase, and every positive energy, the accepted circular cone retains a strictly positive derivative. A nonempty cone in the actual invariant spin-three sector grows at least as

$$
\exp\left(\frac{2609}{12800}\tau\right),
\qquad
\tau=\sqrt\kappa\,r_0t,\qquad
r_0=\left(\frac{4\mathcal E}{3\kappa}\right)^{1/4}.
\tag{2}
$$

Thus this entire eccentric family fails the necessary bounded-positive-covariance condition for a transported Gaussian in the full transverse space. No fully stable confined orbit or normal approximate eigenvector is obtained. The classification and the limited instability theorem do not exclude the remaining polarizations or larger eccentricities.

## Central reduction

Keep \(b\) for the thirty perpendicular coordinates. Introduce a different symbol for the rescaled occupied spin-one coordinate:

$$
w=\sqrt{\frac{2}{3\mu}}\,a,\qquad
k=\frac{12\mu^2}{25}.
$$

On the exact invariant cotangent plane \(c=b=p_c=p_b=0\), the accepted Hamiltonian is

$$
H_{sa}=H_s-H_a,\qquad
H_s=\frac12|\dot s|^2+\frac\kappa4|s|^4,\qquad
H_a=\frac12|\dot w|^2+\frac k4|w|^4.
\tag{3}
$$

The actual canonical momenta are \(p_s=\dot s\) and \(p_w=-\dot w\). Both position equations have the confining sign:

$$
\ddot s=-\kappa|s|^2s,\qquad
\ddot w=-k|w|^2w.
\tag{4}
$$

For any central equation \(\ddot x=-g|x|^2x\), the two-vector \(x\wedge\dot x\) is conserved. The trajectory remains in the initial span of \(x,\dot x\); that span is a plane for nonzero angular momentum and a line otherwise. This proves that the plane classification below exhausts the \(sa\) subsystem, rather than merely furnishing an ansatz.

On a nonradial shear plane choose trace-orthonormal real symmetric trace-free matrices \(E,F\). Write

$$
S=\frac{xE+yF}{\sqrt2},\qquad
|s|^2=2\operatorname{tr}S^2=x^2+y^2,\qquad
\ell_s=x\dot y-y\dot x>0.
$$

Orient the plane to make \(\ell_s\) positive. If \(\widehat v\,u=v\times u\), the physical shear charge is

$$
J_s=\ell_s j(E,F),\qquad
j(E,F)=-2\operatorname{vee}[E,F].
\tag{5}
$$

Indeed its pairing with a rotation generator \(\xi\) equals

$$
2\operatorname{tr}\bigl(\dot S[\widehat\xi,S]\bigr)
=\ell_s\operatorname{tr}([E,F]\widehat\xi)
=-2\ell_s\operatorname{vee}[E,F]\cdot\xi.
$$

The spin-one contribution, with the retained momentum sign, is

$$
J_a=-w\times\dot w.
\tag{6}
$$

The perpendicular spatial group fixes this occupied subspace. Equations (5)–(6) therefore give the whole physical charge condition.

## Polarization

Every oriented shear plane contains a nonzero singular matrix. For any orthonormal spanning pair, the determinant of \(E\cos\theta+F\sin\theta\) changes sign under \(\theta\mapsto\theta+\pi\), unless it vanishes identically. Select a singular unit vector and rotate its eigenframe. The plane consequently has a representative

$$
E=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},\qquad
F=\alpha E_0+\beta O_{12}+\zeta O_{13}+\delta O_{23},
\qquad
\alpha^2+\beta^2+\zeta^2+\delta^2=1,
\tag{7}
$$

where

$$
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},
\qquad
O_{ij}=\frac{e_{ij}+e_{ji}}{\sqrt2}.
$$

Orthogonality to \(E\) gives exactly the displayed four-dimensional space for \(F\). Direct commutation gives

$$
j=(-\delta,-\zeta,2\beta),\qquad
\boxed{\chi^2=|j|^2=\zeta^2+\delta^2+4\beta^2
=1-\alpha^2+3\beta^2.}
\tag{8}
$$

Hence \(0\leq\chi\leq2\), and every value occurs. The value \(\chi=0\) means that \(E,F\) commute. Simultaneous orthogonal diagonalization then identifies their plane with the whole two-dimensional space of diagonal trace-free matrices. Conversely that Cartan plane has zero charge. The value \(\chi=2\) forces \(\beta^2=1\), giving the pure weight-two plane supported on a physical two-plane.

Representation (7) is exhaustive, with redundancy from the choice of singular direction and eigenframe. The generic oriented-plane quotient by physical rotations has dimension \(6-3=3\). Thus replacing the plane by the single number \(\chi\) would discard polarization information relevant to the transverse tensor.

At common positive energy \(\mathcal E\), the complete alternatives are:

* If the shear is radial, both factors are radial. Their fixed representation lines are arbitrary and independent.
* If the shear is nonradial and \(\chi=0\), it lies in a rotated Cartan plane and the spin-one factor is radial. Its physical axis is arbitrary relative to the shear eigenframe.
* If the shear is nonradial and \(\chi>0\), the spin-one plane has oriented normal \(j/\chi\), and its angular momentum is \(\ell_a=\chi\ell_s\).

These conditions are necessary and sufficient. All radial and angular phases remain free.

## Eccentricity

For a central quartic factor with coefficient \(g>0\), energy \(\mathcal E\), radius \(r\), and angular momentum \(\ell\), the exact equations are

$$
\dot r^2=2\mathcal E-\frac{\ell^2}{r^2}-\frac g2r^4,
\qquad
\dot\phi=\frac{\ell}{r^2}.
\tag{9}
$$

The circular orbit maximizes angular momentum:

$$
\ell_{\max}(\mathcal E;g)
=\left(\frac{4\mathcal E}{3}\right)^{3/4}g^{-1/4}.
\tag{10}
$$

Normalize \(\ell_s,\ell_a\) by (10), using \(g=\kappa,k\), respectively. Since \(\ell_{\max}(\mathcal E;k)=\rho^{-1}\ell_{\max}(\mathcal E;\kappa)\), the charge condition gives (1). In particular, every shear polarization permits some nonzero angular momentum: sufficiently small \(\lambda_s\) satisfies (1).

Let \(r_-\leq r_+\) be the turning radii and set \(u=(r_-/r_+)^2\). Equating the two turning-point energies gives

$$
\mathcal E=\frac g4r_+^4(1+u+u^2),\qquad
\ell^2=\frac g2r_+^6u(1+u).
$$

Consequently

$$
\lambda(u)^2
=\frac{3\sqrt3}{2}\frac{u(1+u)}
{(1+u+u^2)^{3/2}}.
\tag{11}
$$

This is strictly increasing on \(0<u<1\), from zero to one. One can see this by logarithmic differentiation: after multiplication by the positive denominator, its derivative has the sign of \((2u+1)(1-u)(u+2)\). The exact relation between the two shapes is therefore \(\lambda(u_a)=\rho\chi\lambda(u_s)\).

It is convenient to use radial asymmetry

$$
e=\frac{r_+^2-r_-^2}{r_+^2+r_-^2}
=\frac{1-u}{1+u},\qquad
\lambda(e)^2
=\frac{3\sqrt3(1-e^2)}{(3+e^2)^{3/2}}.
\tag{12}
$$

Thus \(\rho\chi<1\) makes the spin-one orbit more eccentric than the shear orbit; \(\rho\chi>1\) reverses that ordering. Both are circular precisely when \(\chi=1/\rho\).

For \(\chi=1/\rho\), the two factors have the same radial asymmetry at every allowed angular momentum. If \(X_s(t)=(x(t),y(t))\) is the shear's planar trajectory and \(R\) is an oriented isometry into \(j^\perp\), then

$$
w(t)=\rho^{-1}R X_s(\rho t+t_0)
\tag{13}
$$

has the same energy, the correct angular momentum, and solves (4). A rotation within \(R\) and the shift \(t_0\) supply independent angular and radial phases. These are generally rosettes. A fixed-frequency unequal-axis ellipse is not a solution: substituting its two nonzero components into (4) would require its radius to be constant.

## Eccentric growing cone

Fix the reflection-preserving plane used by the accepted circular calculation:

$$
E=\eta E_{2c}+\sqrt{1-\eta^2}E_0,\qquad
F=E_{2s},\qquad
\eta=\frac1{2\rho},\qquad
\chi=2\eta=\frac1\rho.
\tag{14}
$$

All positions in this plane preserve reflection in the third spatial axis; the occupied spin-one plane is the first two physical axes. The complete seven-dimensional spin-three equation therefore retains the exact odd three-coordinate summand from the circular calculation for every member of (13), not only for the circle.

Set \(r_0=(4\mathcal E/(3\kappa))^{1/4}\), \(\tau=\sqrt\kappa\,r_0t\), and

$$
R_s=\frac{|s|}{r_0},\qquad
R_a=\frac{|a|}{\sqrt\gamma\,r_0},\qquad
\gamma=\frac{3\mu}{2\rho^2}.
$$

Let \(\theta,\psi\) be the actual polar angles of the two occupied positions. Primes in this section mean \(\partial_\tau\). Since the two normalized angular momenta equal \(\lambda(e)\),

$$
\theta'=\frac{\lambda(e)}{R_s^2},
\qquad
\psi'=\frac{\rho\lambda(e)}{R_a^2}.
\tag{15}
$$

The accepted exact odd equation, with its complete shear and spin-one coefficients, becomes

$$
X'=\widetilde A X,\qquad
\widetilde A=
\begin{pmatrix}
0&I_3\\
-R_s^2K_s(\theta)-R_a^2K_a(\psi)&0
\end{pmatrix},
\qquad X=(c_-,c_-').
\tag{16}
$$

For clarity the circular stiffnesses in this notation are

$$
\begin{aligned}
K_s(\theta)&=\rho^2\left[
v(\theta)v(\theta)^{\mathsf T}
+15\bigl((1-2\rho^2)\cos^2\theta
+2\rho^2\sin^2\theta\bigr)e_3e_3^{\mathsf T}\right],\\
v(\theta)&=\left(
\frac52\cos\theta,\,
5\rho\sin\theta,\,
\frac{3\sqrt5}{2}\sqrt{4\rho^2-1}\cos\theta
\right)^{\mathsf T},\\
K_a(\psi)&=\frac{\rho^2}{7}
\begin{pmatrix}
5&0&\sqrt{15}\cos2\psi\\
0&5&\sqrt{15}\sin2\psi\\
\sqrt{15}\cos2\psi&\sqrt{15}\sin2\psi&7
\end{pmatrix}.
\end{aligned}
\tag{17}
$$

Write \(A_0\) for (16) at \(R_s=R_a=1\). The accepted rational certificate states

$$
(\partial_\theta+\rho\partial_\psi)Q
+A_0^{\mathsf T}Q+QA_0-\frac25Q
\geq\frac{49}{100}I_6.
\tag{18}
$$

It also gives inertia \((1+,5-)\) and a sum of Fourier-coefficient Frobenius norms less than \(32\). All angular Fourier frequencies have absolute value at most four. Without a new evaluation of the certificate, these accepted facts imply

$$
\|Q\|<32,\qquad
\|\partial_\theta Q\|<128,\qquad
\|\partial_\psi Q\|<128.
\tag{19}
$$

The exact turning radii from (12), normalized by the circular radius at the same energy, are

$$
R_\pm^2=(1\pm e)\left(1+\frac{e^2}{3}\right)^{-1/2}.
\tag{20}
$$

For \(0\leq e\leq1/10\), equations (12), (15), and (20) yield, uniformly at every radial and angular phase,

$$
|R_s^2-1|,\ |R_a^2-1|\leq2e,\qquad
|\theta'-1|\leq2e,\qquad
|\psi'-\rho|\leq2\rho e.
\tag{21}
$$

For example, dividing \(\lambda(e)\) by the common factor in (20) gives
\(\sqrt{1-e^2}(1+e^2/3)^{-1/4}\), which lies between \(1-2e^2\) and one. Division by \(1\pm e\) gives the last two bounds.

The accepted coefficient range has \(1/2<\rho<2/3\). From (17),

$$
\|v\|^2\leq15,\qquad
15\bigl((1-2\rho^2)\cos^2\theta+2\rho^2\sin^2\theta\bigr)
\leq\frac{40}{3},
$$

and the matrix in \(K_a\) has largest eigenvalue ten. Hence

$$
\|K_s\|+\|K_a\|
\leq\frac{340}{27}+\frac{40}{63}<14,\qquad
\|\widetilde A-A_0\|\leq28e.
\tag{22}
$$

The change of the left side of (18), now differentiated along the actual eccentric orbit, has norm at most

$$
\begin{aligned}
128\bigl(|\theta'-1|+|\psi'-\rho|\bigr)
+64\|\widetilde A-A_0\|
&\leq512e+1792e\\
&=2304e.
\end{aligned}
\tag{23}
$$

For \(e\leq10^{-4}\), this is smaller than \(49/200\). Thus the eccentric flow obeys

$$
\boxed{\quad
\frac{dQ}{d\tau}
+\widetilde A^{\mathsf T}Q+Q\widetilde A-\frac25Q
\geq\frac{49}{200}I_6.
\quad}
\tag{24}
$$

The conservative numerical range \(10^{-4}\) is an analytic sufficient condition, not a measured stability boundary.

Let \(q_X=X^{\mathsf T}QX>0\) initially. Equations (19) and (24) give

$$
q_X'\geq
\left(\frac25+\frac{49}{6400}\right)q_X
=\frac{2609}{6400}q_X.
$$

The cone remains positive, and

$$
|X(\tau)|\geq
\sqrt{\frac{q_X(\tau_0)}{32}}\,
\exp\left(\frac{2609}{12800}(\tau-\tau_0)\right),
\qquad \tau\geq\tau_0.
\tag{25}
$$

This is actual parametric growth of a complete invariant summand of the physical variational system. At the base \(c=p_c=0\), the differential of the physical moment map vanishes on every \(c\) variation, so the unstable cone is not removed by the charge constraint. Its existence obstructs a uniformly bounded positive transported covariance on the full transverse phase space, regardless of what the even spin-three and perpendicular blocks do. The finite-dimensional unitary Clifford transport cannot supply such a missing classical covariance.

No arithmetic assumption about any angular or radial frequency was used. The phases in (21)–(25) are unrestricted, so the conclusion applies to the full compact family, rather than to a sampled orbit. The small-eccentricity extension alone is not a quantum residual estimate: its compact geometry, nonlinear couplings, inherited covariance, and minimal domain would still have to enter a corresponding quantum argument.

## Commuting shear circle

The new zero-charge stratum has a particularly simple representative:

$$
S=\frac r{\sqrt2}
(E_0\cos\theta+E_{2c}\sin\theta),\qquad
\theta=\sqrt\kappa\,rt,\qquad
a=Bq_*(\zeta)e_z,
$$

$$
B^2=\sqrt3\,\gamma r^2,\qquad
\zeta=\frac{3^{1/4}\rho}{\sqrt2}\theta+\zeta_0,
\qquad q_*''=-2q_*^3,\quad q_*(0)=1,\quad q_*'(0)=0.
\tag{26}
$$

The common factor energy is \(3\kappa r^4/4\). The shear and spin-one physical moments each vanish. In contrast to the old noncommuting circle, one occupied factor is radial and its coefficient frequency is not \(\rho\) times the shear angle frequency.

Every off-diagonal perpendicular matrix \(B_{ij}\) is an invariant scalar direction, in each of the six spatial copies. If \(k\) is the omitted index and \(S_{kk}\) is the corresponding diagonal entry, its exact stiffness in physical time is

$$
M_{b,ij}=
\frac\kappa2r^2+\frac{4-3\kappa}{2}S_{kk}^2
-\frac{8\mu}{25}|a|^2.
\tag{27}
$$

This follows directly from the accepted complete transverse tensor: the term \((\operatorname{tr}SB_{ij})^2\) vanishes and
\(\operatorname{tr}(S^2B_{ij}^2)=(S_{ii}^2+S_{jj}^2)/2\).
Since \(S_{kk}=r\cos(\theta+\delta_k)/\sqrt3\) for fixed \(\delta_k\), (27) gives

$$
y''+
\left[
\frac12+\frac{4-3\kappa}{6\kappa}\cos^2(\theta+\delta_k)
-\omega^2\operatorname{cn}^2(\omega\theta+\phi\mid\tfrac12)
\right]y=0,
\qquad
\omega=3^{1/4}\rho.
\tag{28}
$$

Primes here mean \(\partial_\theta\); \(\operatorname{cn}(\sqrt2\zeta\mid1/2)=q_*(\zeta)\). This new scalar equation displays two independent coefficient phases. Its changing frozen sign does not settle its dynamics.

For orientation, the \(xyz\) harmonic-cubic line is also invariant when the spin-one axis is a shear eigenaxis. Its shear coefficient vanishes, and its spin-one equation has the already accepted elliptic Lamé parameter \(10/7\). This one bounded pair supplies no complete stability result.

A new diagnostic integrated the full fourteen-dimensional spin-three first-order equation and one full ten-dimensional perpendicular copy along (26). All six perpendicular copies are identical, so this retains every distinct perpendicular mode. The inputs were the previously recorded constants

$$
\mu=0.4569465810444636,\qquad
\kappa=0.7266024339384262,\qquad
\rho=0.6094229615964167,
$$

with \(r=1\), initial shear angle zero, and
\(|a|^2=3.196536676976993\,\operatorname{cn}^2(0.8020457226535889\,\theta+\phi\mid1/2)\).
The matrices were formed directly from the accepted complete tensor, in the mass-orthonormal seven-coordinate cubic basis and a trace-orthonormal five-matrix perpendicular basis. The numerical equation was \(c''=(2\mu/\kappa)M_cc\), \(b''=-M_bb/\kappa\). DOP853 used relative tolerance \(2\times10^{-9}\), absolute tolerance \(2\times10^{-11}\), QR renormalization every \(\pi\), and total interval \(100\pi\). The three largest finite-time QR rates were:

| Spin-one argument phase \(\phi\) | Spin-three rate per unit \(\theta\) | Perpendicular rate per unit \(\theta\) |
| --- | --- | --- |
| \(0\) | \(0.152583,\ 0.127173,\ 0.125523\) | \(0.115525,\ 0.115461,\ 0.114902\) |
| \(\pi/4\) | \(0.153137,\ 0.126607,\ 0.125003\) | \(0.117058,\ 0.116868,\ 0.116605\) |

The [reproducible script](spectator-cartan-transverse-probe.py) is an unchanged copy of the successfully executed temporary script, and the [raw output](spectator-cartan-transverse-probe.txt) preserves that completed run. Its original command was `uv run --with scipy python /tmp/spectator_cartan_probe.py`; the archived reproduction command is `uv run --with scipy python research/bfss-higher-rank-excited-states/work/spectator-cartan-transverse-probe.py`. Archiving did not rerun the calculation.

These are finite-time diagnostics, not asymptotic exponents or interval enclosures. They identify this representative as another plausible instability problem, rather than a promising fully stable Gaussian candidate. Neither its other spin-one axis orientations nor eccentric Cartan shear motions were surveyed.

## Remaining fixed-line test

For arbitrary normalized diagonal fixed-line shear
\(S=q(t)\operatorname{diag}(\sigma_1,\sigma_2,\sigma_3)\),
where \(\sum\sigma_i=0\) and \(\sum\sigma_i^2=1/2\), the same contraction gives an exact invariant perpendicular scalar, independently of the spin-one axis:

$$
y''+\left[
\Lambda q_*^2(\theta)
-2\rho^2q_*^2(\rho\theta+\psi_0)
\right]y=0,\qquad
\Lambda=1+\frac{4-3\kappa}{\kappa}\sigma_k^2
\in\left[1,\frac4{3\kappa}\right].
\tag{29}
$$

Here the time normalization is that of the accepted fixed-line quartic oscillators. The biaxial shear \(\operatorname{diag}(1,-1,0)/2\), with \(B_{12}\), gives \(\Lambda=1\).

A separate minimal probe of just that new scalar equation used DOP853 with tolerances \(2\times10^{-11},2\times10^{-13}\), QR steps \(\pi\), and interval \(200\pi\). At phases \(0\) and one quarter of the \(q_*\) period, the magnitudes of the paired finite-time rates were \(0.00309348\) and \(0.00389905\). The per-step determinant defects were at most \(2.7\times10^{-12}\). Such small phase-dependent rates provide no convincing instability evidence and do not prove boundedness. No longer run was made.

The [scalar probe source](spectator-fixed-line-scalar-probe.py) preserves the exact body of the successful `uv run --with scipy python -` execution; its [raw output](spectator-fixed-line-scalar-probe.txt) is from that completed run. The archived reproduction command is `uv run --with scipy python research/bfss-higher-rank-excited-states/work/spectator-fixed-line-scalar-probe.py`. The archived source was not rerun.

The contrast between (25), (28), and (29) is useful for subsequent work. The small eccentric continuation of the old circular family is rigorously obstructed by a physical growing cone. The Cartan circle has growth in both full transverse blocks but still needs a proof. The general fixed-line, arbitrary-polarization, and larger-eccentricity families remain dynamically unclassified. A bounded scalar pair, a frozen oscillator sign, or the integrability of the occupied factors cannot replace the complete transverse transport required by the original \(o(h^{4/3})\) quantum residual target.
