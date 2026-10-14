# Positive perpendicular channel

Date: 2026-10-14. Batch: 040. Status: exact mixed quartic coefficients, a uniform positive configuration family, the full scalar Hessian and Floquet classification at an axial perpendicular orbit, and a phase-space estimate; new results await independent review. The unit [ENTRY](../ENTRY.md) was reread in full. The [weighted operator and cell](weighted-quartic-core-operator.md), [pure perpendicular quartic](nonlinear-mixed-polarization.md#full-perpendicular-configuration-quartic), and [escape-multiplier obstruction](quartic-escape-multiplier.md) are accepted inputs. The companion [perpendicular cone gap](perpendicular-cone-gap.md) supplies the stronger configuration-space quantum conclusion stated below; its proof is not independently reviewed here.

## Result

The positive one-polarization perpendicular direction extends to a uniformly positive family with **arbitrary shear**. Write $s_i=S_{ij}T_j$, with $S$ real symmetric traceless, and let $b=B\otimes u$ have one spatial polarization, $|u|=1$. Then

$$
\boxed{\mathcal V_4(s,0,0,B\otimes u)
\geq\beta\bigl(2\operatorname{Tr}S^2+\operatorname{Tr}B^2\bigr)^2,
\qquad \beta=\frac{\kappa-4/7}{4}>0.}
\tag{1}
$$

Here $\|s\|^2=2\operatorname{Tr}S^2$, and $\kappa$ is the accepted perpendicular constant. Consequently the positive-cone graph estimate applies uniformly in an angular neighborhood of this whole family, with the ten negative-kinetic coordinates allowed a sufficiently small proportional width. This excludes normalized compact approximate eigenvectors escaping while supported in that configuration cone, including vectors with arbitrarily large negative-kinetic momentum. It does not settle the global approximate-point spectrum.

The apparently stable pure perpendicular ray is also transversely unstable in the full scalar dynamics. At the axial profile

$$
B_0=\frac1{\sqrt6}\operatorname{diag}(1,1,-2),\qquad b_0=B_0\otimes e_4,
\tag{2}
$$

the exact quartic-oscillator orbit has **21 hyperbolic, 12 elliptic, and 12 parabolic mode pairs** in the complete 45-mode scalar variational equation, before further residual symmetry reduction. Ten of the hyperbolic modes lie in additional perpendicular spatial directions and are orthogonal to the residual group orbit. Several other hyperbolic pairs arise from parametric instability of quadratic blocks whose instantaneous kinetic and potential signs agree. The classification below comes from the actual periodic variational equations, not only a frozen quadratic potential.

## Mixed coefficient

Use $\mu=\langle q^2\rangle$. Let $C_i$ be the fully symmetric trace-free spin-three tensor, put

$$
Q_c=(\operatorname{Tr}C_iC_j)_{ij},\qquad
C_b=\sum_\alpha b_\alpha^2-\frac{n_b}{3}I,
\qquad n_b=\sum_\alpha\operatorname{Tr}b_\alpha^2.
$$

The new mixed terms containing two perpendicular factors are

$$
\boxed{\mathcal V_{c^2b^2}=\frac{36\mu}{5}\operatorname{Tr}(C_bQ_c),
\qquad
\mathcal V_{a^2b^2}=-\frac{8\mu}{25}n_b\|a\|^2.}
\tag{3}
$$

For the shear they are

$$
\boxed{\begin{aligned}
\mathcal V_{s^2b^2}
=\sum_\alpha\bigg[&\left(2-\frac\kappa2\right)
\operatorname{Tr}b_\alpha^2\operatorname{Tr}S^2
+(3\kappa-4)\operatorname{Tr}(S^2b_\alpha^2)\\
&+\kappa\bigl(\operatorname{Tr}Sb_\alpha\bigr)^2\bigg].
\end{aligned}}
\tag{4}
$$

There are no $scb^2$ or $sab^2$ terms by canonical-conjugation parity, and no $cab^2$ term by time reflection of the periodic cell. Odd total perpendicular degree is excluded by the central $-I\in\operatorname{SO}(6)$. Thus (3)–(4), together with the accepted pure-$b$ quartic, determine the entire scalar Hessian at a pure perpendicular profile. No transverse block is omitted.

### Scalar response

For a short derivation, take one perpendicular matrix $B$, set $n=\operatorname{Tr}B^2$, and write $B_2=B^2-nI/3$. Define zero-mean periodic primitives

$$
\Theta'=q,\qquad \Psi'=\Theta,
\qquad F=\frac32\Psi+\frac14q^3,
\qquad F''=3qr^2.
$$

The pure-$b$ second-order response is the accepted loop correction

$$
W_b=-\frac n6q^3\mathbf T+F(B_2)_{ij}T_j.
\tag{5}
$$

The scalar identities needed for the new mixed cells are

$$
\mathcal J_2^\dagger(q^2r)=\frac r4,
\qquad
\mathcal J_2^\dagger(q^2r^2)=-\frac{3+q^4}{18},
$$

$$
\mathcal J_6^\dagger(qr)=-\frac14(q\Theta+r\Psi).
\tag{6}
$$

All displayed solutions are orthogonal to the corresponding periodic kernel. The last identity follows directly from
$\mathcal J_6(q\Theta+r\Psi)=-4qr$; its half-period parity differs from that of the kernel $r$. The required averages are

$$
\begin{gathered}
\langle q^2r^2\rangle=\frac{2\mu}{5},\qquad
\langle q^2r^4\rangle=\frac{4\mu}{15},\qquad
\langle q^6r^2\rangle=\frac{2\mu}{15},\\
\langle Fq\rangle=\frac13-\kappa,\qquad
\langle Fq^3\rangle=-\frac{3\mu}{5},\qquad
\langle Fq^3r^2\rangle=-\frac{14\mu}{75},\\
\left\langle qr,\mathcal J_6^\dagger(qr)\right\rangle
=\frac\kappa{12},\qquad
\left\langle q^2r^2,\mathcal J_2^\dagger(q^2r^2)\right\rangle
=-\frac{2\mu}{27}.
\end{gathered}
\tag{7}
$$

For example, the first line uses the recurrence
$\langle q^{m+4}\rangle=(m+1)\langle q^m\rangle/(m+3)$.
The last shear average follows by integrating
$\langle q^2r\Theta\rangle=-1/9$ and
$\langle qr^2\Psi\rangle=\langle qF\rangle/3$ in (6).

### Matrix contraction

Let $D_p=\tfrac12D^3V(\mathbf T)[p,p]$ and
$D_{pB}=D^3V(\mathbf T)[p,B]$. For an active spin-three profile $c$, set
$h_i=\operatorname{Tr}(C_iB)$. The exact contractions are

$$
(D_c)_i=(2\|c\|^2\delta_{ij}-5(Q_c)_{ij})T_j,
\qquad D_{cB}=-2h_iT_i
$$

in the chosen perpendicular spatial coordinate, and

$$
B_{cB}+|h|^2
=3\operatorname{Tr}(B^2Q_c)-\frac n2\|c\|^2,
\qquad
B_{cB}=\frac12\sum_i\|[C_i,B]\|_F^2.
\tag{8}
$$

The mixed source is $q^2rD_{cB}$. The direct quartic, its mixed response, and its pairing with (5) respectively give

$$
\frac{2\mu}{5}B_{cB},\qquad
\frac{2\mu}{5}|h|^2,\qquad
6\mu\operatorname{Tr}(B_2Q_c)-\frac{\mu n}{5}\|c\|^2.
$$

Equation (8) makes their sum the first expression in (3).

For the spin-one profile

$$
a_{i,jk}=\delta_{ij}v_k+\delta_{ik}v_j-\frac23\delta_{jk}v_i,
\qquad \|a\|^2=\frac{20}{3}|v|^2,
$$

one has

$$
(D_a)_i=(15|v|^2\delta_{ij}-5v_iv_j)T_j,
\quad D_{aB}=6(Bv)_iT_i,
\quad B_{aB}=n|v|^2+3|Bv|^2.
\tag{9}
$$

The source is $q^2r^2D_{aB}$. Equations (5)–(7) give the coefficient

$$
\frac{4\mu}{15}B_{aB}
-\frac\mu{27}\|D_{aB}\|^2
-\frac{4\mu n}{15}\|a\|^2
-\frac{14\mu}{75}(B_2\mathbf T,D_a)
=-\frac{8\mu n}{25}\|a\|^2.
$$

For a shear,

$$
(D_s)_i=-3(S^2)_{{0},ij}T_j,
\qquad D_{sB}=-6\{S,B\}_0,
\qquad B_{sB}=2n\operatorname{Tr}S^2-3\operatorname{Tr}(S^2B^2).
\tag{10}
$$

The mixed source is $qrD_{sB}$ in the perpendicular spin-two $\lambda=6$ block. Equations (5)–(7) first give

$$
2(1-\kappa)n\operatorname{Tr}S^2
+(6\kappa-4)\operatorname{Tr}(S^2B^2)
+\frac{3\kappa}{2}\operatorname{Tr}\{S,B\}_0^2.
$$

The polarized trace identity

$$
\operatorname{Tr}\{S,B\}_0^2
=n\operatorname{Tr}S^2-2\operatorname{Tr}(S^2B^2)
+\frac23(\operatorname{Tr}SB)^2
$$

reduces this to (4).

The mixed charge correction vanishes in these three cells. For $cB$, the broken spatial-rotation generator has
$j_i=-4h_i/3$, while the response $rD_{cB}/4$ gives exactly the same contribution to $2\langle\xi_iX_0',W\rangle$. For $aB$, time reflection sets both averaged terms to zero. For $sB$, the response has perpendicular color spin two and is orthogonal to broken spatial-rotation tangents of color spin one; the bare mixed charge also vanishes. The removed directions are therefore accounted for, not discarded.

The new $c/a$ matrix contractions and their biaxial and axial mass-metric eigenvalues were computed by exact polynomial matrix algebra using `uv run --with sympy`. The shear coefficient and the scalar-cell identities are derived analytically above.

## Computation artifact

The actual new batch-040 scripts and [recorded output excerpts](perpendicular-positive-computation.txt) are preserved in this unit. The scripts were copied byte-for-byte from the original successful runs; no computation was rerun during preservation.

* [Matrix source and Hessian](perpendicular-positive-hessian.py): exact SymPy calculation for the $c/a$ mixed sources, effective quadratic coefficients, and biaxial/axial mass-metric eigenvalues, plus the biaxial invariant coefficient extraction.
* [Numerical Floquet exploration](perpendicular-positive-floquet.py): the original high-accuracy scalar integrals and DOP853 monodromy calculation. These numerical values guided the exploration; they are not the interval proof.
* [Floquet-band interval bound](perpendicular-positive-bound.py): the original 8192-interval monotone Riemann enclosure with 120-bit Arb arithmetic. Combined with the exact discriminant below, it certifies every listed positive parameter's stability band.

The recorded output file identifies the commands actually executed and separates the exact algebra, exploratory integration, and interval certificate.

## Uniform positive family

The pure-shear cell also closes explicitly:

$$
V(s)=\frac14(\operatorname{Tr}S^2)^2,
\qquad \|D_s\|^2=3(\operatorname{Tr}S^2)^2,
\qquad \mathcal J_0^\dagger q=-\Psi.
$$

Its charge is zero. Hence

$$
\mathcal V_4(s,0,0,0)=\kappa(\operatorname{Tr}S^2)^2.
\tag{11}
$$

Together with the one-polarization value $\beta(\operatorname{Tr}B^2)^2$, equation (4) gives the exact polynomial underlying (1).

For any real symmetric traceless $S,B$,

$$
\operatorname{Tr}(S^2B^2)
\leq\frac12\operatorname{Tr}S^2\operatorname{Tr}B^2.
\tag{12}
$$

To see this, diagonalize $B$. For the diagonal part of $S$, the commuting polarized trace identity gives
$6\operatorname{Tr}(S^2B^2)=\operatorname{Tr}S^2\operatorname{Tr}B^2+2(\operatorname{Tr}SB)^2$, and Cauchy–Schwarz gives (12). Each off-diagonal entry contributes $(b_i^2+b_j^2)S_{ij}^2\leq\operatorname{Tr}B^2S_{ij}^2$, proving the same bound for that part.

Since $|\Theta|\leq\pi/4$,
$\kappa\leq1/4+3\pi^2/32<4/3$. Thus the coefficient $3\kappa-4$ in (4) is negative, and (12) gives

$$
\mathcal V_{s^2b^2}\geq
\kappa\operatorname{Tr}S^2\operatorname{Tr}B^2
+\kappa(\operatorname{Tr}SB)^2.
$$

Finally $\kappa>4\beta=\kappa-4/7$, so (11), the pure-$b$ term, and this inequality prove (1).

The intersection of the single-polarization-plus-shear family with the unit sphere is compact. Therefore every $0<\nu<\beta$ admits a uniform angular neighborhood of this entire family on which
$V_+(x)=\mathcal V_4(s,0,0,b)\geq\nu|x|^4$, $x=(s,b)$.

The same mixed bound holds after summing over every perpendicular spatial copy. In particular, (4) and (11) give the complete positive-kinetic restriction

$$
\begin{aligned}
V_+(s,b)={}&\kappa(\operatorname{Tr}S^2)^2+\mathcal V_{4,\perp}(b)
+\left(2-\frac\kappa2\right)n_b\operatorname{Tr}S^2\\
&+(3\kappa-4)\operatorname{Tr}\left(S^2\sum_\alpha b_\alpha^2\right)
+\kappa\sum_\alpha(\operatorname{Tr}Sb_\alpha)^2.
\end{aligned}
$$

Since $\eta=3\kappa/2-4/7>0$, the accepted pure perpendicular expression obeys $\mathcal V_{4,\perp}(b)\geq-n_b^2/21$. Therefore

$$
V_+(s,b)\geq\frac\kappa4\|s\|^4
+\frac\kappa2\|s\|^2\|b\|^2-\frac1{21}\|b\|^4.
\tag{12a}
$$

For $b\ne0$, this is positive whenever

$$
\frac{\|s\|^2}{\|b\|^2}>
\sqrt{1+\frac4{21\kappa}}-1.
\tag{12b}
$$

Any fixed angular margin above this threshold gives a further uniform positive cone, with arbitrary perpendicular color and spatial polarization. This follows from the same computed tensor, without another cell calculation.

## Full axial Hessian

At $b=Rb_0$ with (2), let $m$ denote the absolute magnetic weight under color rotations around the third axis. Spin-two shears have weights $0,1,2$ of real dimensions $1,2,2$; the spin-three block has weights $0,1,2,3$ of dimensions $1,2,2,2$. All entries below are mass-metric Hessian eigenvalues divided by $R^2$.

| Block | Subspace | Dimension | Hessian coefficient |
| --- | --- | ---: | ---: |
| $s$ | $m=0$ | 1 | $2\kappa$ |
| $s$ | $m=1$ | 2 | $1/3+3\kappa/4$ |
| $s$ | $m=2$ | 2 | $4/3$ |
| $c$ | $m=0$ | 1 | $48\mu/25$ |
| $c$ | $m=1$ | 2 | $36\mu/25$ |
| $c$ | $m=2$ | 2 | $0$ |
| $c$ | $m=3$ | 2 | $-12\mu/5$ |
| $a$ | Entire block | 3 | $-16\mu/25$ |
| $b$ | Same spatial copy, parallel to $B_0$ | 1 | $12\beta$ |
| $b$ | Same spatial copy, orthogonal to $B_0$ | 4 | $4\beta$ |
| $b$ | Other spatial copy, parallel to $B_0$ | 5 | $4\beta$ |
| $b$ | Other spatial copy, color $m=1$ | 10 | $2\beta+16/21$ |
| $b$ | Other spatial copy, color $m=2$ | 10 | $-4\beta-8/21$ |

Mixed Hessian blocks vanish by the parities preceding (5). The $b$ entries follow directly by expanding the accepted perpendicular polynomial. In particular, the color $m=2$ matrices commute with the axial $B_0$ and are orthogonal to it. Adding such a matrix in another spatial polarization gives the negative curvature in the last row.

The actual kinetic coefficients $g$ in $\tfrac12gD^2$ are $1,-\mu,-3\mu/2,1/2$ for $s,c,a,b$, respectively. Thus the frozen quadratic Hamiltonian has 13 hyperbolic directions, 30 directions with agreeing kinetic/potential signs, and two free directions. Agreement of these signs does not imply Floquet stability of the periodic orbit.

## Actual periodic return

The full quartic gradient on a one-polarization ray is radial, as proved in [escape multiplier](quartic-escape-multiplier.md#actual-positive-ray). Consequently the complete scalar Hamiltonian

$$
k_4(y,p)=\frac12p^TGp+\mathcal V_4(y)
$$

has the exact orbit

$$
y(t)=\rho(t)b_0,\qquad p(t)=2\dot\rho(t)b_0,
\qquad \ddot\rho=-2\beta\rho^3.
\tag{13}
$$

At amplitude $A$, $\rho=Aq(A\sqrt\beta\,t)$ and its energy is $\beta A^4$. For a Hessian coefficient $h_0$ in the table, the corresponding variational equation is

$$
\ddot z+g h_0\rho(t)^2z=0.
$$

In the variable $\tau=A\sqrt\beta\,t$ this becomes

$$
z''+\lambda q(\tau)^2z=0,
\qquad \lambda=\frac{g h_0}{\beta}.
\tag{14}
$$

The discriminant over the half-period of $q$ is exactly

$$
\boxed{\Delta(\lambda)=2\sqrt2\cos\!\left(
\frac\pi4\sqrt{1+4\lambda}\right).}
\tag{15}
$$

For a derivation, set $x=q^4$ and
$a_\pm=(1\pm\sqrt{1+4\lambda})/8$.
A basis at $q=0$ is

$$
{}_2F_1(a_+,a_-;3/4;q^4),\qquad
q\,{}_2F_1(a_++1/4,a_-+1/4;5/4;q^4).
$$

The connection at $q=1$ has constant and square-root coefficients. Their cross-ratio, by the gamma reflection identity, is
$t=\tan(\pi a_+)\tan(\pi a_-)$. Reflection at the turning point and continuation through $q=0$ give

$$
\Delta=2\frac{1+t}{1-t}
=2\frac{\cos(\pi(a_+-a_-))}{\cos(\pi(a_++a_-))},
$$

which is (15); exceptional connection coefficients are handled by continuity. Thus every $\lambda<0$ is hyperbolic. For positive $\lambda$, the first hyperbolic bands are $(2,6)$, $(12,20)$, and $(30,42)$, alternating with elliptic bands. The values $0,2,6$ that occur here are the nontrivial parabolic edges already represented by the accepted periodic scalar frames.

The constants are approximately

$$
\mu=0.4569465810\ldots,\qquad
\kappa=0.7266024339\ldots,\qquad
\beta=0.03879346563\ldots.
$$

Their interval bounds, sufficient to locate every positive parameter strictly inside its band, give the following complete return classification.

| Block | Dimension | $\lambda$ | Certified band or edge | Type |
| --- | ---: | ---: | --- | --- |
| $s$, $m=0$ | 1 | $2\kappa/\beta\approx37.460$ | $(30,42)$ | Hyperbolic |
| $s$, $m=1$ | 2 | $(1/3+3\kappa/4)/\beta\approx22.640$ | $(20,30)$ | Elliptic |
| $s$, $m=2$ | 2 | $4/(3\beta)\approx34.370$ | $(30,42)$ | Hyperbolic |
| $c$, $m=0$ | 1 | $-48\mu^2/(25\beta)$ | Negative | Hyperbolic |
| $c$, $m=1$ | 2 | $-36\mu^2/(25\beta)$ | Negative | Hyperbolic |
| $c$, $m=2$ | 2 | $0$ | $0$ | Parabolic |
| $c$, $m=3$ | 2 | $12\mu^2/(5\beta)\approx12.918$ | $(12,20)$ | Hyperbolic |
| $a$ | 3 | $24\mu^2/(25\beta)\approx5.167$ | $(2,6)$ | Hyperbolic |
| $b$, radial | 1 | $6$ | $6$ | Parabolic |
| $b$, same-copy orthogonal | 4 | $2$ | $2$ | Parabolic |
| $b$, other-copy parallel | 5 | $2$ | $2$ | Parabolic |
| $b$, other-copy $m=1$ | 10 | $1+8/(21\beta)\approx10.820$ | $(6,12)$ | Elliptic |
| $b$, other-copy $m=2$ | 10 | $-2-4/(21\beta)$ | Negative | Hyperbolic |

For reproducible interval bounds, put $u\in[0,\pi/2]$ and

$$
f_0=(1+\sin^2u)^{-1/2},\quad
f_1=\sin^2u\,f_0,\quad
f_2=\frac14\arccos(\sin^2u)^2f_0.
$$

Then $I_j=\int_0^{\pi/2}f_j\,du$ give
$\mu=I_1/I_0$ and $\kappa=1/4+3I_2/(2I_0)$.
The functions $f_0,f_2$ decrease and $f_1$ increases, so their left and right Riemann sums enclose each integral. Using $8192$ equal intervals and 120-bit Arb ball arithmetic through `uv run --with python-flint` gives outward enclosures

$$
\begin{array}{c|c}
\text{Parameter}&\text{Enclosure}\\\hline
2\kappa/\beta&(37.43,37.57)\\
4/(3\beta)&(34.35,34.45)\\
(1/3+3\kappa/4)/\beta&(22.54,22.66)\\
12\mu^2/(5\beta)&(12.87,12.93)\\
24\mu^2/(25\beta)&(5.16,5.18)\\
1+8/(21\beta)&(10.81,10.83).
\end{array}
$$

The subgroup fixing (2) contains $\operatorname{SO}(2)\times\operatorname{SO}(5)$. Its seven broken $K$-orbit directions are the two same-copy $m=1$ directions and the five other-copy parallel directions, all parabolic. In particular, the ten other-copy $m=2$ hyperbolic modes are orthogonal to that orbit. Residual covariance does not turn the classical one-polarization curve into a quantum reducing subspace or remove those derivatives.

## Quantum channel

There is a uniform phase-space observation independent of a fixed transverse test profile. Let

$$
(U_R\phi)(x)=R^{45/2}\phi(Rx),\qquad h=R^{-3}.
$$

The exact dilation of the full matrix operator is

$$
R^{-4}U_R\mathcal K_4U_R^{-1}
=\frac12(hD)^TG(hD)+\mathcal V_4(x)+h\mathcal F(x),
\qquad \mathcal F=\mathcal F_1(s)+\mathcal F_r(b).
\tag{16}
$$

The unit orbit (13) has scalar energy $\beta>0$. Choose a compact phase-space cutoff $\chi$ in a neighborhood of its symmetry saturation, supported where $k_4\geq\beta/2$. It can respect the connected covariance and the finite orbit identifications. At every fixed real $\lambda$, a local matrix parametrix for (16), at scaled center $\lambda/R^4$, gives

$$
\left\|U_R^{-1}\operatorname{Op}_h(\chi)U_R\phi\right\|
\leq C R^{-4}\| (\mathcal K_4-\lambda)\phi\|
+C_N R^{-N}\|\phi\|.
\tag{17}
$$

This holds for arbitrary compact smooth varying profiles in the inherited equivariant domain. The Clifford term is retained in the parametrix as the bounded matrix subprincipal term on the compact phase-space support. Thus a fixed-energy approximate eigenvector cannot retain microlocal mass in this positive-energy orbit tube. Equation (17) alone would leave open configurations near the ray with negative-kinetic momenta of order $R^2$, which lie outside that phase tube.

The companion [positive cone estimate](perpendicular-cone-gap.md) resolves that additional possibility while the **configurations** remain in a narrow positive cone. With $x=(s,b)$, $z=(c,a)$, $r=|x|$, compact smooth full-fiber vectors supported in

$$
r\geq R,\qquad V_+(x)\geq\nu r^4,\qquad |z|\leq\delta r
$$

satisfy, for sufficiently small fixed $\delta$ and large $R$,

$$
\|r^{-1}D\phi\|+\|r\phi\|
\leq C_\nu\| (\mathcal K_4-\lambda)\phi\|.
\tag{18}
$$

The estimate is uniform in all momentum scales, matrix-valued profiles, and radial support. Equation (1) supplies an explicit large positive family to which it applies: single-polarization perpendicular configurations with arbitrary shear, and a uniform angular neighborhood of them. Normalized compact approximate eigenvectors supported farther and farther out in this cone are therefore excluded. For states only partially localized there, the companion localization estimate retains the derivative cost through the cutoff collar; small exterior norm alone does not remove that cost.

The companion [regular-zero extension](perpendicular-cone-gap.md#regular-zero-extension) also controls configuration cones around every regular zero of $V_+$, and uses the mixed positivity above to reduce its remaining critical zeros to $s=0$ and $\nabla_bV_{4,\perp}(b)=0$. Neither that estimate, the classical return calculation, nor (18) determines the global real approximate-point spectrum of the inherited minimal closure. Substantial negative-kinetic amplitudes, any surviving critical zero directions, and uncontrolled localization collars remain open. All 45 derivatives and the full equivariant Clifford fiber remain in that unresolved problem; no scalar slice or self-adjoint extension at infinity is substituted.
