# SU(3) explicit fast-vacuum derivative

Date: 2026-10-22. Batch: 076. This note gives numerical first derivatives of the actual normalized binary fast-vacuum section, including its prescribed positive-overlap fermion phase. It retains the full slow Clifford module and arbitrary noncommuting SU(2) child variables. The estimates are for the section used in the existing extraction, not merely for its spectral projection.

The phase is exactly [fixed-partition fast vacuum](fixed-partition-fast-vacuum.md), equation (23), in the fixed body Clifford frame of [fixed-rank vacuum geometry](fixed-rank-vacuum-geometry.md). The numerical cone, covariance and normal connection are those of [binary normal geometry](su3-explicit-binary-normal-geometry.md) and [binary connection and density](su3-explicit-binary-connection-density.md). The finite-fermion trace convention is fixed in [binary potential comparison](su3-explicit-binary-potential-comparison.md). The research [entry](../ENTRY.md) was read fully.

## Result and convention

Use
\[
b=C+B,\qquad r=|C|,\qquad |B|\le r/4096,\qquad |Y|<1,
\qquad r\ge1024.
\tag{1}
\]
All purely fiber estimates below already hold for \(r\ge112\). Write \(Y=T_bz\), with \(z\in N_C\), in the canonical scalar-normal identification. The slow base has thirty-six real coordinates: twenty-seven child Cartesian coordinates and nine center coordinates. Center derivatives use the canonical horizontal normal-bundle connection. The body Clifford frame and its spatial gamma matrices are fixed.

Let
\[
\chi(b,z)=g_\kappa(b,z)\,\chi_F(b)
\tag{2}
\]
be the normalized cut Gaussian times the actual fast-fermion vacuum section, with the identity on every retained slow Clifford factor. For a unit slow direction \(v\), the following numerical bounds hold:
\[
\boxed{\displaystyle
\|D_v\chi_F\|\le60/r,\qquad
\|D_v\chi\|\le96/r,\qquad
\left(\sum_{j=1}^{36}\|D_j\chi\|^2\right)^{1/2}\le576/r.}
\tag{3}
\]
The fast oscillator bounds needed here are
\[
\boxed{\displaystyle
\||Y|\chi\|\le4r^{-1/2},\qquad
\|p_Y\chi\|\le5r^{1/2},\qquad
\||Y|p_Y\chi\|\le20,}
\tag{4}
\]
and
\[
\boxed{\displaystyle
\||Y|D_v\chi\|\le1000r^{-3/2},\qquad
\|p_YD_v\chi\|\le1500r^{-1/2}.}
\tag{5}
\]
Thus, for
\[
\|u\|_{\mathcal W_r^1}
:=\|u\|+\|\sqrt r\,|Y|u\|+\|r^{-1/2}p_Yu\|,
\]
one may take
\[
\|D_v\chi\|_{\mathcal W_r^1}\le3000/r.
\tag{6}
\]
The sum of squared slow-coordinate derivatives introduces at most the factor \(\sqrt{36}=6\): the corresponding bound from (6) is \(18000/r\).

The actual slow covector \(p_h=p_b-C_t^*p_z\) also contains the normal rotation. Including that term gives
\[
\boxed{\displaystyle
\|(p_h)_v\chi\|\le160/r,\qquad
\left(\sum_{j=1}^{36}\|(p_h)_j\chi\|^2\right)^{1/2}\le960/r.}
\tag{7}
\]
These are section bounds. They impose no cutoff on an arbitrary retained child energy, angular label or slow Clifford state.

## Many-body fermion projection

Let \(F_f(b)\) be the actual fast quadratic fermion Hamiltonian on the Clifford module of sixty-four real fast generators, normalized by \(\{\theta_A,\theta_B\}=\delta_{AB}\). Its one-particle real skew matrix is \(\mathcal D(b)\), and its ground projection is \(P_F(b)\). The established frequency bound gives the many-body excitation gap
\[
\operatorname{gap}(F_f(b))\ge9r/8.
\tag{8}
\]
The ground is a line in the fast Clifford module; after tensoring, \(P_F\) acts identically on the complete slow Clifford module.

For a Majorana quadratic operator, its norm is one quarter of the one-particle trace norm. The child perturbation has
\[
\|\mathcal D_{\dot B}\|_{\mathrm{HS}}^2=32|\dot B|^2.
\]
Consequently
\[
\|F_f(\dot B)\|
\le\tfrac14\sqrt{64}\,\|\mathcal D_{\dot B}\|_{\mathrm{HS}}
=8\sqrt2\,|\dot B|<12|\dot B|.
\tag{9}
\]
For a scalar-center variation, all thirty-two complex fast-fermion frequencies have magnitude
\(|\dot d|=\sqrt{3/2}|\dot C|\), and hence
\[
\|F_f(\dot C)\|=16|\dot d|<20|\dot C|.
\]
The center and child trace metrics are orthogonal. It follows that
\[
\|D_vF_f\|\le20|v_C|+12|v_B|\le24|v|.
\tag{10}
\]

Let \(e_f(b)\) be the lowest eigenvalue, and let
\[
R_f=(F_f-e_f)^{-1}(1-P_F)
\]
be the finite-dimensional reduced resolvent. This is a resolvent of the explicitly gapped fast matrix, not an unknown physical child or parent resolvent. Differentiating the spectral projection gives
\[
D_vP_F=-R_f(D_vF_f)P_F-P_F(D_vF_f)R_f.
\tag{11}
\]
The two terms are adjoint off-diagonal blocks. The norm of their sum is the norm of either off-diagonal block, rather than the sum of its norms. By (8)–(10),
\[
\boxed{\displaystyle
\|D_vP_F\|\le\frac{64}{3r}|v|,\qquad
\|D_{\dot B}P_F\|\le\frac{32}{3r}|\dot B|.}
\tag{12}
\]
Integrating the second bound along \(C+tB\), with \(r\) unchanged, proves
\[
\|P_F(C+B)-P_F(C)\|
\le\frac{32|B|}{3r}\le\frac1{384}.
\tag{13}
\]

## Prescribed phase

Let \(\Omega_C\) be the scalar-center unit section from the existing natural exterior convention. It is exactly Spin(9)-equivariant, neutral under the coarse center torus, even, and compatible with the prescribed residual gauge and normalizer action.

Its derivative can be bounded directly from the representation. A unit angular displacement of the center direction is generated on each real sixteen-dimensional spinor color copy by a spatial rotation with one-particle norm \(1/2\). Its spin lift to the corresponding Majorana Clifford module has norm at most \(2\). There are four real external color copies, so the fast many-body generator has norm at most \(8\). Radial variation does not change \(\Omega_C\). Therefore
\[
\|D_v\Omega_C\|\le8|v|/r.
\tag{14}
\]
The Spin(8) stabilizer fixes the reference line pointwise, as in the established scalar fast-line construction. Thus this derivative is that of the specified equivariant unit section; it does not involve an arbitrary coordinate-phase choice.

The actual noncommuting-child section is exactly
\[
\boxed{\displaystyle
\chi_F(b)=\frac{P_F(b)\Omega_C}
{\|P_F(b)\Omega_C\|}.}
\tag{15}
\]
By (13),
\[
n_F(b):=\|P_F(b)\Omega_C\|
\ge1-\frac1{384}=\frac{383}{384}.
\tag{16}
\]
Moreover
\[
\langle\Omega_C,\chi_F(b)\rangle
=\frac{\langle\Omega_C,P_F(b)\Omega_C\rangle}{n_F(b)}
=n_F(b)>0.
\]
Thus (15) includes the required phase, with an explicit normalization margin.

Differentiating the normalized vector, and using the elementary bound
\(\|D(v/\|v\|)\|\le2\|Dv\|/\|v\|\), gives
\[
\begin{aligned}
\|D_v\chi_F\|
&\le2\frac{384}{383}
\left(\frac{64}{3r}+\frac8r\right)|v|\\
&=\frac{67584}{1149r}|v|<\frac{60}{r}|v|.
\end{aligned}
\tag{17}
\]
In particular, this estimate controls the actual Berry contribution as well as the component normal to the vacuum line. A vanishing Berry connection away from commuting children is not assumed.

Projection, the scalar-center reference, and normalization in (15) are equivariant under the same unitary gauge and rotation actions. The positive real overlap is preserved by these actions. Therefore (15) has exactly the established covariance and exchange convention, with no extra phase attached to a chart transition. Slow Clifford factors remain spectators throughout.

## Gaussian derivative

In scalar-normal coordinates, the inherited covariance bounds are
\[
\frac65r\,I\le\widehat\Omega\le\frac54r\,I,\qquad
\|D_v\widehat\Omega\|\le9|v|.
\tag{18}
\]
For a unit direction, write \(A=D_v\widehat\Omega\), \(a=6r/5\), and
\[
g(z)=\left(\frac{\det\widehat\Omega}{\pi^{32}}\right)^{1/4}
\exp(-z^T\widehat\Omega z/2).
\]
Then
\[
D_vg=
\left(\tfrac14\operatorname{tr}(\widehat\Omega^{-1}A)
-\tfrac12z^TAz\right)g.
\tag{19}
\]
The exact Gaussian variance identity gives
\[
\|D_vg\|^2
=\tfrac18\operatorname{tr}
\left[(\widehat\Omega^{-1/2}A\widehat\Omega^{-1/2})^2\right]
\le225/r^2.
\tag{20}
\]
Thus \(\|D_vg\|\le15/r\).

For the required weighted estimates, Gaussian moments obey
\[
\int |z|^{2k}|g(z)|^2\,dz\le(16)_k\,a^{-k},
\tag{21}
\]
where \((16)_k=16\cdot17\cdots(15+k)\). In particular
\[
\||z|g\|\le4/\sqrt a,\qquad
\||z|^3g\|<70/a^{3/2}.
\]
The constant term in (19) has absolute value at most \(72/a\). Hence
\[
\||z|D_vg\|
\le\frac{288+315}{a^{3/2}}
<460r^{-3/2}.
\tag{22}
\]
Differentiating (19) in \(z\),
\[
\nabla_zD_vg=-Az\,g-\widehat\Omega z\,D_vg,
\]
so (18) and (22) give the convenient bound
\[
\|p_zD_vg\|\le700r^{-1/2}.
\tag{23}
\]

## Fixed cutoff and normalization

Use the unchanged smooth cutoff
\[
\kappa(z)=1-\theta(4|z|-1),
\]
which is one for \(|z|\le1/2\), vanishes for \(|z|\ge3/4\), and has \(|\nabla_z\kappa|\le20\). Since \(T_b\) is an isometry, this is exactly the actual cutoff \(\kappa(Y)\); its slow derivative at fixed horizontal \(z\) is zero.

Put
\[
c_B=\|\kappa g\|,\qquad g_\kappa=\kappa g/c_B.
\tag{24}
\]
The established thirty-two-dimensional tail estimate gives, for \(r\ge112\),
\[
\tau:=\int_{|z|>1/2}|g|^2\le1/256,\qquad
c_B\ge\sqrt{255/256},\qquad c_B^{-1}\le33/32.
\tag{25}
\]
Also \(|D_vc_B|\le\|D_vg\|\le15/r\). Differentiating (24) therefore gives
\[
\|D_vg_\kappa\|
\le2c_B^{-1}\|D_vg\|
\le31/r.
\tag{26}
\]

The zeroth-order oscillator bounds follow directly from (18), (21) and the cutoff tail:
\[
\||z|g_\kappa\|\le4r^{-1/2}.
\]
For the fast derivative,
\[
\|p_zg_\kappa\|
\le c_B^{-1}\left(\sqrt{20r}+20\sqrt\tau\right)
\le5\sqrt r.
\tag{27}
\]
For a weighted fast derivative, use
\(\||z|^2g\|\le\sqrt{272}/a<17/a\) and
\(|z|\le3/4\) on the derivative collar. Then
\[
\||z|p_zg_\kappa\|
\le\frac{33}{32}\left(\frac{425}{24}+\frac{15}{16}\right)<20.
\tag{28}
\]

Equations (22), (24)–(26) give
\[
\||z|D_vg_\kappa\|
\le\frac{33}{32}(460+60)r^{-3/2}
<600r^{-3/2}.
\tag{29}
\]
Finally,
\[
p_zD_vg_\kappa
=c_B^{-1}p_z(\kappa D_vg)
-\frac{D_vc_B}{c_B}p_zg_\kappa.
\]
Using (20), (23), (25), (27), \(|\nabla\kappa|\le20\), and \(r\ge112>100\), one obtains
\[
\begin{aligned}
\|p_zD_vg_\kappa\|
&\le\frac{33}{32}
\left(\frac{300}{r}+\frac{700}{\sqrt r}
+\frac{75}{\sqrt r}\right)\\
&<900r^{-1/2}.
\end{aligned}
\tag{30}
\]

## Full section and actual normal rotation

The bosonic factor and fermionic factor in (2) are separately normalized. Combining (17) and (26) proves
\[
\|D_v\chi\|\le(31+60)/r<96/r.
\]
Since \(\chi_F\) is independent of the fast coordinate, (27)–(30) also give
\[
\begin{aligned}
\||Y|D_v\chi\|
&\le(600+4\cdot60)r^{-3/2}<1000r^{-3/2},\\
\|p_YD_v\chi\|
&\le(900+5\cdot60)r^{-1/2}<1500r^{-1/2}.
\end{aligned}
\tag{31}
\]
Equations (3)–(6) follow, with the full slow-coordinate factor six stated explicitly.

The first normal-projection and isometry bounds already established are
\[
\|d\Pi_b\|\le6/(5r),\qquad
\|d\Pi_C\|\le1/r,\qquad
\|d\mathcal U_b\|\le3/r.
\]
In an orthonormal scalar-normal frame the remaining connection is a skew rotation \(\Gamma_vz\cdot p_z\), with \(\|\Gamma_v\|\le3/r\) for a unit slow direction. Equation (28) therefore implies
\[
\|\Gamma_vz\cdot p_z\chi\|
\le\frac3r\||Y|p_Y\chi\|\le60/r.
\tag{32}
\]
Adding this actual connection contribution to the section derivative gives
\[
\|(p_h)_v\chi\|\le(31+60+60)/r<160/r.
\]
Taking the thirty-six-coordinate norm gives \(960/r\), proving (7). The fixed body Clifford convention is important here: the normal isometry rotates the bosonic normal coordinates, while any alternative moving Clifford frame must retain its connection together with the transformed section derivative.

## Scope

The module proves a derivative bound for the exact prescribed positive-overlap section, not an arbitrary phase representative. It supplies numerical first oscillator weights and the actual normal-rotation contribution needed in an extraction product rule. The gauge, rotation and normalizer transformation law is the existing one and is preserved exactly.

No second slow derivative, additional oscillator order or new retained charge-intertwiner estimate is asserted. Those operations, and the final assembly with the physical form gap, remain separate from the first-derivative bounds above.
