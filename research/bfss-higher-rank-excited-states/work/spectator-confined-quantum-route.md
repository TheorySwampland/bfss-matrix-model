# Spectator confined quantum route

Date: 2026-10-20. Status: a new complete shear–spin-three coefficient, a zero-charge circular trapped family, an exact transverse elliptic subblock and a frozen hyperbolic obstruction; numerical dynamics remain diagnostic. The unit [ENTRY](../ENTRY.md) and [input authority](../input/README.md) were read fully. Inputs are the [complete normal operator](weighted-quartic-core-operator.md), [minimal-domain criterion](quartic-minimal-domain.md), and the batch-053 [confined shear–spin-one subsystem](recurrent-torus-spectator-dynamics.md#exact-confined-subsystem). No previous certificate is rerun. New results await independent review.

## Result

The separated scalar Hamiltonian in the eight occupied coordinates is genuinely confining in each factor, but it still does not give an approximate eigenvector of the complete 45-coordinate minimal normal operator. The decisive missing object is a full transverse quantum state, including the seven spin-three and thirty perpendicular coordinates and the Clifford transport.

This note supplies the previously missing entire $s^2c^2$ coefficient. It makes every scalar transverse equation along the confined $sa$ family explicit. A new circular zero-energy family also has zero physical charge and uniformly positive instantaneous perpendicular potential. Nevertheless, at its biaxial shear crossings the complete spin-three potential has at least two positive directions, uniformly over the other circle phase. Their kinetic sign is negative. Thus uniform instantaneous oscillator confinement in all transverse variables is impossible on this family. This is a frozen obstruction; it is not by itself a proof of unstable dynamics or a quantum residual gap.

New integrations find elliptic perpendicular multipliers and substantial finite-time spin-three growth. They suggest that the remaining obstacle is an actual spin-three dynamical instability. No real point of $\sigma_{\rm ap}(K_{\min,\chi})$ is obtained here.

## Complete transverse coefficient

Use the existing ambient normalization

$$
s_i=S_{ij}T_j,\qquad S=S^{\mathsf T},\quad\operatorname{tr}S=0,
\qquad |s|^2=2\operatorname{tr}S^2.
$$

For a real symmetric trace-free cubic tensor $C_{ijk}$ write

$$
Q_c=(\operatorname{tr}C_iC_j)_{ij},\qquad n_c=\operatorname{tr}Q_c,
\qquad h_i=\operatorname{tr}(SC_i).
$$

The complete new coefficient is

$$
\boxed{\mathcal V_{s^2c^2}
=36\mu\left[-\operatorname{tr}S^2\,n_c
+3\operatorname{tr}(S^2Q_c)-\sum_i h_i^2\right].}
\tag{1}
$$

Here is its periodic-cell derivation. Set $I_1=\operatorname{tr}S^2n_c$, $I_2=\operatorname{tr}(S^2Q_c)$ and $I_3=\sum_i h_i^2$, and let $B_{sc}$ be the bare mixed quartic coefficient. With $D_p=\tfrac12D^3V(\mathbf T)[p,p]$ and $D_{sc}=D^3V(\mathbf T)[s,c]$, the full matrix contractions give

$$
\begin{aligned}
B_{sc}&=2I_1-5I_2+3I_3,\\
(D_s,D_c)&=30(I_2-I_1/3),\\
\|D_{sc}\|^2&=132I_1-392I_2+156I_3,\\
D^2V(\mathbf T)D_{sc}&=2D_{sc}.
\end{aligned}
\tag{2}
$$

These are identities on all five shear and seven cubic components. One explicit polynomial verification uses an arbitrary symmetric trace-free $S$ and the seven-coordinate cubic matrices in [active spin three, equation (4)](active-spin-three-quartic.md#pure-block-calculation), substituting them into the commutator source in [the complete cell, equation (10)](weighted-quartic-core-operator.md#periodic-cell). It yields the three invariant coefficients in (2), with no projection onto a single cubic weight. The source has no physical spin-one component: its pairing with that block is the identically vanishing cubic $sca$ contraction.

The new [symbolic script](spectator-confined-shear-spin-three.py) preserves the four successful command bodies for (2), the axial and biaxial spectra, and the compression used below. The [recorded output](spectator-confined-shear-spin-three.txt) distinguishes their exact outputs from the analytic pure-source pairing and final bound. The assembled script was not rerun; its reproducible command is `uv run --with sympy python research/bfss-higher-rank-excited-states/work/spectator-confined-shear-spin-three.py`.

The mixed loop source is $q^2D_{sc}$. It lies in the $\lambda=2$ block and

$$
\mathcal J_2^\dagger q^2=-\tfrac12.
$$

The constant is orthogonal to the periodic kernel $q$. The pure shear source is $qD_s$ and the shear part of the pure cubic source is $q^3D_c$; $\mathcal J_0^\dagger q^3=q/2$ gives their pairing. Both sources and their responses have even time parity, so the broken-group charge correction vanishes. The cell therefore gives

$$
\mathcal V_{s^2c^2}
=\mu B_{sc}+\frac\mu2(D_s,D_c)-\frac\mu4\|D_{sc}\|^2,
$$

which is (1) after (2).

By the established conjugation, time-reflection and perpendicular parity, the $c,b$ Hessian at $c=b=0$ has no mixed block and no coupling to the occupied $sa$ variables. Combining (1) with the accepted mixed tensors gives its entire quadratic potential:

$$
\begin{aligned}
V_c(s,a;c)={}&36\mu[-\operatorname{tr}S^2n_c
+3\operatorname{tr}(S^2Q_c)-\sum_i h_i^2]\\
&+\frac4{35}(3a^{\mathsf T}Q_ca-2|a|^2n_c),\\
V_b(s,a;b)={}&\sum_{\alpha=1}^6\left[
\left(2-\frac\kappa2\right)\operatorname{tr}S^2\operatorname{tr}B_\alpha^2
+(3\kappa-4)\operatorname{tr}(S^2B_\alpha^2)
+\kappa(\operatorname{tr}SB_\alpha)^2\right]\\
&-\frac{8\mu}{25}|a|^2\sum_\alpha\operatorname{tr}B_\alpha^2.
\end{aligned}
\tag{3}
$$

If $V_c=c^{\mathsf T}M_cc$ and $V_b=b^{\mathsf T}M_bb$ in orthonormal coordinates, the actual equations are

$$
\ddot c=2\mu M_c(t)c,\qquad \ddot b=-M_b(t)b.
\tag{4}
$$

The momenta are $p_c=-\dot c/\mu$ and $p_b=2\dot b$. Since the base has $c=b=p_c=p_b=0$ and the compact symmetry preserves the blocks, its linearized physical moment constraint vanishes on all these variations. None of the 37 transverse coordinate directions is removed by that constraint.

## Axial fixed-line motion

For the zero-charge fixed-line solution

$$
s=q(t)s_0,\qquad s_{0,i}=\frac{\operatorname{diag}(1,1,-2)_{ij}T_j}{\sqrt{12}},
\qquad a=z(t)e_z,
$$

$$
\ddot q=-\kappa q^3,\qquad \ddot z=-\frac{8\mu}{25}z^3,
$$

the two independent positive factor energies may be chosen equal as in batch 053. Formula (3) diagonalizes in magnetic weights around the third axis. The potential coefficient per squared mass-one coordinate is

| Block | Weight | Coefficient |
| --- | --- | --- |
| $b$, each spatial copy | $0$ | $\kappa q^2-8\mu z^2/25$ |
| $b$, each spatial copy | $1$ | $(1/6+3\kappa/8)q^2-8\mu z^2/25$ |
| $b$, each spatial copy | $2$ | $2q^2/3-8\mu z^2/25$ |
| $c$ | $0$ | $-18\mu q^2/5-4z^2/175$ |
| $c$ | $1$ | $-9\mu q^2/5-8z^2/175$ |
| $c$ | $2$ | $-4z^2/35$ |
| $c$ | $3$ | $-9\mu q^2-8z^2/35$ |

The two real $c$ weight-two coordinates satisfy the exact decoupled equation

$$
\ddot c_2+\frac{8\mu}{35}z(t)^2c_2=0.
\tag{5}
$$

Writing $z=Aq_*(A\sqrt{4\mu/25}\,t)$ with $q_*''=-2q_*^3$, this becomes $c_2''+(10/7)q_*^2c_2=0$. The accepted exact Lamé discriminant in [positive perpendicular channel](perpendicular-positive-channel.md#actual-periodic-return) puts $10/7$ strictly in the elliptic band $(0,2)$. These two full variational pairs therefore have bounded evolution, independently of the shear phase. The remaining equations are two-frequency Hill equations; their displayed signs do not classify their dynamics.

## Circular zero-charge family

There is a more favorable family for the perpendicular block. Define

$$
k=\frac{12\mu^2}{25},\qquad
\rho=(k/\kappa)^{1/4},\qquad
\eta=\frac1{2\rho},\qquad
\gamma=\sqrt{\frac{75\kappa}{16}}.
\tag{6}
$$

The already recorded interval bounds $\mu\in[0.456885,0.457115]$, $\kappa\in[0.7265196,0.7266804]$ imply $4k<\kappa<16k$, so $1/2<\rho<1/\sqrt2$ and $0<\eta<1$. These deliberately enlarged intervals are read from the accepted [coefficient certificate](perpendicular-positive-computation.txt), not a new integration.

Use the trace-orthonormal matrices

$$
E_0=\frac{\operatorname{diag}(1,1,-2)}{\sqrt6},\quad
E_{2c}=\frac{\operatorname{diag}(1,-1,0)}{\sqrt2},\quad
E_{2s}=\frac{e_{12}+e_{21}}{\sqrt2},
$$

$$
E=\eta E_{2c}+\sqrt{1-\eta^2}E_0,\qquad F=E_{2s}.
$$

For any $r>0$, put

$$
S(t)=\frac r{\sqrt2}(E\cos\theta+F\sin\theta),\qquad
\theta=\omega_s t+\theta_0,\quad\omega_s=\sqrt\kappa\,r,
$$

$$
a(t)=\sqrt\gamma\,r(\cos\psi,\sin\psi,0),\qquad
\psi=\omega_a t+\psi_0,\quad\omega_a=\rho\omega_s,
$$

$$
p_s=\dot s,\qquad p_a=-\frac2{3\mu}\dot a.
\tag{7}
$$

The central quartic equations hold exactly. Their positive factor energies are

$$
H_s=\frac{3\kappa}{4}r^4,
\qquad H_a=\frac4{25}|a|^4
=\frac{3\kappa}{4}r^4,
$$

so (7) lies in the full scalar zero-energy surface.

It also has zero physical charge. In the shear circle, only the third-axis rotation has nonzero moment, equal to $2\eta r^2\omega_s$. In the spin-one circle it is $-2|a|^2\omega_a/(3\mu)$. The algebraic identity

$$
\frac{2\gamma\rho}{3\mu}=\frac1\rho=2\eta
\tag{8}
$$

cancels them. The other two rotational moments vanish by the magnetic weights of $E_0,E_{2c},E_{2s}$, and the perpendicular spatial group fixes both occupied blocks. Thus (7) is a compact invariant torus of the full scalar system with all actual momenta retained. No irrationality assertion about $\rho$ is needed to define this invariant torus.

Using the accepted shear–perpendicular inequality in (3),

$$
V_b\ge r^2\left(\frac\kappa2-\frac{8\mu\gamma}{25}\right)|b|^2>0.
\tag{9}
$$

The last equivalence is precisely $\kappa>4k$. The coefficient is approximately $0.0934437r^2$. This is uniform over both torus angles and all thirty perpendicular coordinates.

## Frozen spin-three obstruction

At each crossing $\theta=\pi/2\pmod\pi$, $S=rE_{2s}/\sqrt2$ is biaxial. Rotate its two planar eigenaxes to write $S=r\operatorname{diag}(1,-1,0)/2$. The shear contribution to $M_c/(\mu r^2)$ has eigenvalues

$$
-3+\frac{6\sqrt{10}}5\quad(2),\qquad
-3-\frac{6\sqrt{10}}5\quad(2),\qquad
-6,\quad-\frac{36}{5},\quad0.
\tag{10}
$$

Let $E_+$ be the two-dimensional positive eigenspace, and let $\widehat a=(x,y,0)$ be any unit planar axis in this diagonal frame. On a suitable orthonormal basis of $E_+$, the compression of $\widehat a^{\mathsf T}Q_c\widehat a$ is

$$
\begin{pmatrix}
\alpha x^2+\beta y^2&xy/5\\
xy/5&\beta x^2+\alpha y^2
\end{pmatrix},\qquad
\alpha=\frac{28-\sqrt{10}}{60},\quad
\beta=\frac{16+5\sqrt{10}}{60}.
\tag{11}
$$

For traceability, with the cubic coordinates of active-spin-three equation (4), an orthonormal basis is proportional to $(h,0,0,1,0,0,0)$ and $(0,1,0,0,0,h,0)$, where $h=-7+2\sqrt{10}$ and the squared normalization is $320-100\sqrt{10}$. Substitution gives (10)–(11). The smaller eigenvalue in (11) is at least $(8+\sqrt{10})/30$. Therefore the complete mixed term in (3) satisfies

$$
M_c|_{E_+}\ge r^2\left[
\mu\left(-3+\frac{6\sqrt{10}}5\right)
-\frac{2(12-\sqrt{10})}{175}\gamma\right]I.
\tag{12}
$$

A coarse analytic lower bound already proves strict positivity. Since $\mu=\langle q_*^2\rangle\ge\langle q_*^4\rangle=1/3$ and $\kappa<4/3$ imply $\gamma<5/2$, (12) exceeds

$$
\boxed{\quad \frac{15\sqrt{10}-47}{35}\,r^2I>0.\quad}
\tag{13}
$$

By min–max, $M_c$ has at least two positive eigenvalues at every such crossing, for every phase of $a$. The sharper recorded constants put the bound in (12) near $0.1767r^2$. Since the kinetic sign in (4) is negative, these are frozen hyperbolic directions in the physical variational space. The eigenspaces vary with the angles; equations (12)–(13) do not produce invariant growing bundles.

## Dynamical diagnostic

For $r=1$, $\theta_0=0$, the complete perpendicular equation depends only on $\theta$, because $|a|$ is constant. For the trace-orthonormal basis $B_j=(E_0,E_{2c},E_{2s},(e_{13}+e_{31})/\sqrt2,(e_{23}+e_{32})/\sqrt2)$, set $E_\theta=E\cos\theta+F\sin\theta$, $v_j=\operatorname{tr}(E_\theta B_j)$ and $T_{ij}=\operatorname{tr}(E_\theta^2 B_iB_j)$. Its equation in $\theta$ is

$$
b''+A_b(\theta)b=0,\qquad
A_b=\frac1\kappa\left\{
\frac12\left[(2-\kappa/2)I+(3\kappa-4)T+\kappa vv^{\mathsf T}\right]
-\frac{8\mu\gamma}{25}I\right\}.
\tag{14}
$$

The coefficient period is $\pi$. A new DOP853 integration with relative tolerance $10^{-11}$ and absolute tolerance $10^{-13}$ gives five multiplier pairs

$$
\begin{gathered}
-0.707503\pm0.706711i,\quad
-0.360690\pm0.932686i,\quad
-0.542385\pm0.840130i,\\
-0.225338\pm0.974281i,\quad
-0.597613\pm0.801785i.
\end{gathered}
\tag{15}
$$

The symplectic defect is $1.6\times10^{-12}$. Each pair occurs in all six spatial copies. This is evidence for bounded perpendicular evolution, not a multiplier enclosure.

A separate new integration uses the complete matrix (3), with the cubic metric orthonormalized, in

$$
c''=\frac{2\mu}{\kappa}M_c(\theta,\rho\theta+\psi_0)c.
\tag{16}
$$

DOP853 with tolerances $2\times10^{-10},2\times10^{-12}$, QR renormalization every $\pi$, and total interval $200\pi$ gives the three largest finite-time QR growth rates per unit $\theta$ as

| Initial spin-one phase | Three largest finite-time rates |
| --- | --- |
| $0$ | $0.41916,0.41464,0.39770$ |
| $\pi/4$ | $0.41916,0.40910,0.39839$ |

The input constants are the existing recorded $\mu=0.4569465810444636$ and $\kappa=0.7266024339384262$. These finite-time values are not asymptotic Lyapunov exponents or a uniform dichotomy certificate. The exact equation, metric convention, integration interval and tolerances are given to make this diagnostic reproducible. No stability claim for the full nonlinear flow follows.

The new [perpendicular script](spectator-confined-b-floquet.py), [spin-three script](spectator-confined-c-dynamics.py), and [retained output](spectator-confined-diagnostic.txt) preserve these integrations. The scripts are byte-identical copies of the successful temporary executions. Their commands are `uv run --with scipy python research/bfss-higher-rank-excited-states/work/spectator-confined-b-floquet.py` and `uv run --with scipy python research/bfss-higher-rank-excited-states/work/spectator-confined-c-dynamics.py`. The spin-three run only used the two displayed initial phases; it was not a stability survey.

## Quantum requirement

The actual expression and inherited compact domain remain

$$
K=\frac12D_s^2-\frac\mu2D_c^2-\frac{3\mu}{4}D_a^2
+\frac14D_b^2+\mathcal V_4+\mathcal F_1(s)+\mathcal F_r(b),
\qquad \mathcal D_{0,\chi}
$$

with all the fixed-type, conjugation and half-return covariance of [the complete operator](weighted-quartic-core-operator.md#inherited-local-domain). Setting $c=b=0$ is not an $L^2$ projection onto a reducing subspace. In particular, tensoring two confining $sa$ oscillator states omits 37 transverse derivatives and the terms (3); inserting delta functions there is outside this Hilbert space.

The quartic rescaling is exact:

$$
P_h=R^{-4}U_RKU_R^{-1}
=\tfrac12(hD)^TG(hD)+\mathcal V_4(x)+h\mathcal F(x),
\qquad h=R^{-3}.
\tag{17}
$$

To obtain a compact-profile sequence at a **fixed** real normal energy $\varepsilon$, one needs full equivariant normalized $v_h$ with

$$
\|(P_h-\varepsilon h^{4/3})v_h\|=o(h^{4/3}).
\tag{18}
$$

This follows simply because $R^4=h^{-4/3}$; it is stronger than an $o(h)$ semiclassical residual. A complete order-$h$ transverse transport construction with a uniform $O(h^{3/2})$ remainder and center $\varepsilon h^{4/3}+o(h^{4/3})$ would suffice. An $O(h^{3/2})$ scaled residual becomes $O(h^{1/6})$ in $K$. Infinite-order normal form is therefore not intrinsically required for this particular target.

But such a construction must solve the quantum transport on the whole scalar invariant set, including the time-dependent transverse quadratic Hamiltonian (3), the full Clifford matrix, and the remaining occupied-factor variations. The normal fermion term at the circular base is $\mathcal F_1(s)$, already of order $h$ in (17); freezing an instantaneous fermion eigenseed does not solve its transport. The spectral center also needs actual action/phase quantization or another tuning argument: an uncontrolled order-$h$ shift becomes an order-$R$ error in $K$.

The circular family does not supply the required quantum transport state. Its frozen indefinite spin-three block rules out a direct everywhere-confined oscillator ground-state assignment. The observed growth makes a bounded transported Gaussian particularly doubtful. Conversely, neither (13) nor the numerical growth proves a full minimal-domain residual floor; that would require an actual invariant hyperbolic bundle and a commutator estimate including all remaining coordinates and nonlinear coupling. Broad or non-Gaussian transverse states are not excluded here.

The concrete next dynamical target is a rigorous classification of (16), for example a uniform growing bundle obtained by comparing a periodic reference cocycle with its two-angle perturbation. If that succeeds, it may yield a local obstruction to this circular route. If it fails because a suitable stable polarization survives in another member of the confined family, the next target is the complete order-$h$ equivariant transport and its energy quantization. In either case the unchanged final criterion is an actual real approximate point of $K_{\min,\chi}$; no self-adjoint extension at normal infinity has been introduced.
