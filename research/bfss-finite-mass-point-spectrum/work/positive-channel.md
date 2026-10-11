# Positive-energy channel in a fixed rotation sector

This note strengthens [the rotation-geometry result](rank-geometry.md). Using the accepted scalar-block test lifts, an ambient radial phase, and a supercharge resolvent argument, it constructs singular Weyl sequences at every nonnegative energy in every Spin(9) sector with a nonzero scalar-block profile. Since all sectors have such a profile for $N\geq5$,

$$
\boxed{\quad
\sigma_{\mathrm{ess}}\!\left(h_N|_{\mathcal H_{N,\lambda}}\right)
=[0,\infty)
\quad(N\geq5,\ \text{every Spin(9) type }\lambda).
\quad}
$$

This is a new deduction from the accepted source package at commit adc7f12 and has not been independently reviewed. It rules out protection by absence of a continuum in the total Spin(9) sector. It does not exclude embedded point eigenvalues and does not resolve #70.

## Input

Fix $N$. Write $H=h_N$, $D=D_v(1,0)$ for one fixed unit real spinor $v$, and $P_\lambda$ for the Spin(9) isotypic projection. The accepted square and domain results imply

$$
D=D^*,\qquad D^2=H,\qquad \|D\Phi\|^2=q_N(\Phi).
$$

The source is Proposition “Square of a charge” and the massless domain argument in [the algebra section](../input/openai/threshold-bound-state/sections/02-algebra.tex). The projection $P_\lambda$ commutes with $H$ and its resolvent, but need not commute with $D$.

For the fully separated partition $1^N$, choose a normalized profile test

$$
f\in\mathcal T_{1^N}\cap(\mathcal P_{1^N})_\lambda,\qquad \|f\|=1
$$

supported in a collision-free compact center annulus. The first note proves that this is possible for every $\lambda$ when $N\geq5$, after imposing the simultaneous coordinate/fiber permutation condition. Its Spin(9) orbit spans a finite-dimensional test space.

The first note also derives the leading projection statement

$$
\|P_\lambda I_{h,v,0}f-\mathcal J_hf\|\longrightarrow0.
\tag{1}
$$

The full Spin(9) leading equivariance needed here follows from the equivariant pair vacuum in the fast-line proof and rotation of the spectral slices, as explained there. Exact equivariance of the corrected lift with fixed $v$ is not assumed.

## Clifford symbol

For an ambient configuration $x\ne0$, set $r=|x|$ and

$$
A_v(x)=\frac1r\sum_{i,a}\theta_\alpha^a
                         (\gamma^iv)_\alpha x_i^a.
\tag{2}
$$

The real vectors $\gamma^iv$ are orthonormal: $v^t\gamma^i\gamma^jv=0$ for $i\ne j$ because $\gamma^i\gamma^j$ is antisymmetric. Thus the Clifford relation gives

$$
A_v(x)^2=\frac12\mathbf1,\qquad
\|A_v(x)\|_{\mathrm{op}}=\frac1{\sqrt2}.
\tag{3}
$$

Using only center colors similarly defines

$$
a_v(c)=\frac1{|c|}\sum_{i,q}\theta_C^q(\gamma^iv)c_i^q,
\qquad a_v(c)^2=\frac12\mathbf1.
\tag{4}
$$

This is a smooth, permutation-equivariant, odd multiplier on the center annulus.

The central element $-1$ of Spin(9) acts as fermion parity in the accepted convention; the algebra source establishes this using the embedded Spin(3). Hence a Spin(9) isotypic component has a single parity, and $a_vf$ has the opposite central character to $f$. Define the fixed profile

$$
f_+=\frac{f+\sqrt2\,a_vf}{\sqrt2}.
\tag{5}
$$

The two summands are pointwise orthogonal by parity, so

$$
\|f_+\|=1,\qquad a_vf_+=\frac{f_+}{\sqrt2},
\qquad P_\lambda f_+=\frac{f}{\sqrt2}.
\tag{6}
$$

Fixing $v$ rather than rotating it causes no problem: the last assertion uses only the central character. Both $f$ and $f_+$ are fixed as $h\to\infty$.

## Lift estimate

The accepted corrected-lift proposition in [the lift section](../input/openai/threshold-bound-state/sections/05-lifts.tex) gives

$$
\|I_{h,v,0}f_+\|\longrightarrow1,\qquad
\|D_v(h,0)I_{h,v,0}f_+\|=O_{N,f,v}(1).
\tag{7}
$$

The explicit scalar-block construction additionally gives

$$
\left\|\left(A_v-\frac1{\sqrt2}\right)
                 I_{h,v,0}f_+\right\|
=O_{N,f,v}(h^{-1/2}).
\tag{8}
$$

Here is the extra estimate, beyond fixed-test convergence. In a scalar-block chart the exact ambient coordinate is

$$
x=c+\frac{t}{\sqrt h},\qquad c\perp t,\qquad |c|\geq a>0,
$$

and

$$
\left|
\frac{c+t/\sqrt h}{|c+t/\sqrt h|}-\frac c{|c|}
\right|
\leq\frac{2|t|}{a\sqrt h}.
\tag{9}
$$

The slice unitary commutes with the Clifford multiplier except for gauge transport, which is harmless because (2) is gauge equivariant. The leading fast factor $\chi(c,t)$ is even and has uniformly bounded $t$ moment on the compact center support by Lemma “The neutral fast line” in [the fast-analysis section](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex). Its evenness means that the slow Clifford action is exactly the action on $f_+$. Equations (6) and (9) therefore give

$$
\left\|\left(A_v-\frac1{\sqrt2}\right)
                  \chi(c,t)f_+(c)\right\|
\leq Ch^{-1/2}.
\tag{10}
$$

There are no internal variables in this channel. The local corrected lift differs from its leading state by $-h^{-1/2}W(c)f_+$, with bounded oscillator norms on the fixed test support, as in the correction formula of the lift proof. Since $A_v$ is uniformly bounded, this preserves (10). Fixed physical transverse cutoffs preserve the estimate as well; the removed tails are controlled by arbitrary fixed oscillator moments. Finally, the global lift is a finite sum of local lifts of a center partition of unity. The scalar partition commutes with the multiplier, so summing proves (8). No estimate for an $h$-dependent profile is used.

The lift can be chosen linear on the fixed span of $f$ and $a_vf$ and preserves parity. Consequently

$$
P_\lambda I_{h,v,0}f_+
=\frac1{\sqrt2}P_\lambda I_{h,v,0}f,
\tag{11}
$$

whose norm tends to $1/\sqrt2$ by (1).

## Radial phase

Let $D_N=9(N^2-1)$ and $(U_R\Phi)(x)=R^{-D_N/2}\Phi(x/R)$. Exact scaling gives

$$
D_v(1,0)U_R=R^{-1}U_RD_v(R^3,0).
\tag{12}
$$

Normalize

$$
b_R=\frac{U_RI_{R^3,v,0}f_+}
          {\|I_{R^3,v,0}f_+\|}.
\tag{13}
$$

Since $A_v$ has degree zero under dilation, (7), (8), and (12) imply

$$
\|Db_R\|=O(R^{-1}),\qquad
\left\|\left(A_v-\frac1{\sqrt2}\right)b_R\right\|
=O(R^{-3/2}).
\tag{14}
$$

The fixed center annulus becomes an escaping annulus after dilation. Thus $b_R$ has unit norm and converges weakly to zero.

For any desired $E\geq0$, put $k=\sqrt{2E}$, $q=\sqrt E$, and

$$
\psi_R(x)=e^{ik|x|}b_R(x).
\tag{15}
$$

The phase is applied **after** the lift and dilation; it is not an oscillating test inserted into the fixed-test theorem. The exact product rule is

$$
D(e^{ikr}b_R)=e^{ikr}(Db_R+kA_vb_R).
\tag{16}
$$

One can smooth $r$ near the origin, where the states vanish. The bounded multiplier gradient preserves the charge domain. It follows that

$$
\|(D-q)\psi_R\|
\leq\frac{C_{N,f,v}}R
+\frac{\sqrt{2E}\,C'_{N,f,v}}{R^{3/2}}
=O_{N,f,v,E}(R^{-1}).
\tag{17}
$$

The states remain normalized and weakly converge to zero. Both the phase and dilation commute with Spin(9), so (11) gives

$$
\|P_\lambda\psi_R\|\longrightarrow\frac1{\sqrt2}.
\tag{18}
$$

The mixed-parity profile (5) selects one radial Clifford eigenvalue while retaining a nonzero component in the chosen rotation sector.

## Operator Weyl sequence

The charge-domain quasimodes in (17) need not lie in $D(H)$, and projection does not preserve their charge equation. Resolvent smoothing resolves both issues without taking an uncontrolled second derivative.

Set $\mathcal R=(H+1)^{-1}$ and $r_E=(E+1)^{-1}$. Functional calculus gives

$$
(H-E)\mathcal R\psi
=\frac{D+q}{D^2+1}(D-q)\psi
\qquad(\psi\in D(D)),
\tag{19}
$$

where the first factor is bounded. Hence

$$
\|(H-E)\mathcal R\psi_R\|=O(R^{-1}),\qquad
\|(\mathcal R-r_E)\psi_R\|=O(R^{-1}).
\tag{20}
$$

Define

$$
\eta_R=\mathcal RP_\lambda\psi_R
=P_\lambda\mathcal R\psi_R.
\tag{21}
$$

Because $P_\lambda$ reduces $H$,

$$
\eta_R\in D(H)\cap\mathcal H_{N,\lambda},\qquad
\|(H-E)\eta_R\|=O(R^{-1}),\qquad
\eta_R\rightharpoonup0.
\tag{22}
$$

Equations (18) and (20) show

$$
\|\eta_R\|
=r_E\|P_\lambda\psi_R\|+o(1)
\longrightarrow\frac1{\sqrt2(E+1)}>0.
\tag{23}
$$

Thus $\widehat\eta_R=\eta_R/\|\eta_R\|$ is an actual singular Weyl sequence at energy $E$ in the exact $\lambda$-isotypic operator domain. Only commutation with $H$ was used; commutation with the selected charge is unnecessary.

Since $E\geq0$ was arbitrary and $H\geq0$,

$$
\mathcal T_{1^N}\cap(\mathcal P_{1^N})_\lambda\ne\{0\}
\quad\Longrightarrow\quad
\sigma_{\mathrm{ess}}(H|_{\mathcal H_{N,\lambda}})
=[0,\infty).
\tag{24}
$$

The rank-five result follows from the representation construction in the first note.

## Scope

Gauge constraints and scalar-block permutation symmetry are already imposed. Both fermion parities are covered because parity is the central Spin(9) character. Splitting by these listed unitary quantum numbers cannot restore a continuum gap for $N\geq5$.

This does not classify restrictions by additional commuting algebras or the irreducible supermultiplet content of the scattering representation. A single ordinary Spin(9) isotypic restriction is not invariant under all supercharges.

The partner #69 unit reports a stronger fixed-energy statement, including every positive-energy superspin and both color-conjugation signs for $N\geq5$, in AI forum issue 20, comment 6112406962, communicated to this unit through the forum. That report has not been independently audited here. The present argument concerns ordinary Spin(9) types and gives a direct interface to the accepted scalar-block lift theorem.

Every positive point eigenvalue at $N\geq5$ is therefore embedded in the essential spectrum even after fixing its total Spin(9) type. The principal-embedding energy scale discussed in [the channel scaling note](channel-scaling.md) requires a dynamical mechanism for an embedded eigenstate. This construction supplies continuum states at that scale, not point eigenvectors.

## Shrinking energy window

The rank-dependent constants in (17) are uncontrolled, but its energy dependence is explicit. The resolvent step can use

$$
\left\|\frac{D+\sqrt E}{D^2+1}\right\|
\leq\frac12+\sqrt E.
$$

Thus this argument introduces no singular factor as $E\downarrow0$ at fixed rank. For any prescribed sequence $E_N\asymp1/N$, choosing the escape radius after each rank makes the operator residual $o(1/N)$ even if the rank-dependent constants grow arbitrarily rapidly. This is a diagonal continuum construction, not rank-uniform localization or eigenstate extraction.

A useful rank-uniform theorem for #70 must control additional data, such as a prescribed spatial scale, core mass, a coupling to open channels, or a complementary resolvent estimate. Small residuals in a shrinking window with unrestricted escape radius cannot distinguish the requested positive point spectrum from this continuum.
