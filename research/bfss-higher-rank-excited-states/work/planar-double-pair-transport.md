# Planar double-pair transport

Date: 2026-10-14. Batch: 032. Status: exact occupation-preserving internal coefficient, finite Clifford reduction, and nonzero large-speed overlap of the actual contact output with the selected all-bosonic higher-pair input. The unit [ENTRY](../ENTRY.md) was read in full. This note uses the intrinsic Cartan–root coefficient identified in [collinear internal transport](collinear-internal-transport.md) and its actual noncollinear derivative in [short-sector higher coupling](short-sector-higher-coupling.md#noncollinear-coefficient). The resonant equilateral passage and physical radiation remain separate issues.

## Ray

Let $e,u$ be orthonormal and, before removing the common center, set

$$
c_1=-ae,\qquad c_2=zu,\qquad c_3=ae,\qquad a>0.
\tag{1}
$$

Write $r=\sqrt{a^2+z^2}$ and $\theta=\arctan(z/a)$. The two short lengths are $r$; the long length is $2a$. The equilateral point is $z=\sqrt3a$, or $\theta=\pi/3$. Retain the complete Cartan module and the double-short occupation $D=(2,2,0)$, with one quantum on each of $12,23,21,32$.

Use the rootwise horizontal bosonic and fermionic frames of the collinear transport note. Along this planar ray the bosonic frames are ordinary plane rotations and the fast spin frames are their half-angle lifts. Both have zero connection after compression to the fixed oriented-root occupation. Frequency derivatives give only squeezing terms changing occupation by two; the spin-vacuum derivative has the analogous property. Keep the labeled Cartan frame fixed. Thus the internal order-$h$ transport equation on $D$, after removing its scalar principal propagation, is

$$
i\dot U_D=Y_D(a,z)U_D.
\tag{2}
$$

Here $Y_D$ is the complete intrinsic occupation-preserving Cartan–root coefficient. The Cartan–Cartan shape coefficient vanishes, while the cubic and three-root Yukawa coefficients cannot preserve each oriented-root occupation. In a fixed spectral slice the constrained Gauss-spin term is part of the conversion to this intrinsic coefficient; it is not omitted by (2).

## Exact coefficient

At fixed $a$, let

$$
A=Y_D(a,0),\qquad B=2a\,\partial_zY_D(a,0).
\tag{3}
$$

Then the entire planar coefficient is

$$
\boxed{
Y_D(a,z)=\sqrt{a/r}\left(\cos(\theta/2)A+\sin(\theta/2)B\right).
}
\tag{4}
$$

To see this, put $K=\gamma(u)\gamma(e)$. The short-root spin rotations are $S_{12}=\exp(\theta K/2)$ and $S_{23}=\exp(-\theta K/2)$. If $s_i$ and $V$ are initial normal boson and fast fermion frames, their rotated Cartan–root coefficient satisfies

$$
(S_\rho V)^t\gamma(R_\rho s_i)\eta_\rho
=V^t\gamma(s_i)S_\rho^{-1}\eta_\rho.
\tag{5}
$$

Since $K^2=-I$, the right side contains exactly a cosine and sine of $\theta/2$. The common frequency contributes $r^{-1/2}$. Differentiating at zero fixes the sine term in (4), including its sign.

For an explicit orientation convention, keep $\eta_{ab}=\theta_{aa}-\theta_{bb}$ and the one-quantum generators in

$$
Y_\rho(a,0)=\frac{i}{\sqrt{2a}}q_\rho\cdot\eta_{\rho,\mathrm{opposite}}.
$$

The actual root direction derivatives are $n'_{12}=-u/a$, $n'_{23}=u/a$, $n'_{21}=u/a$, and $n'_{32}=-u/a$. The coefficient (3) is therefore

$$
\boxed{
B=\frac{i}{\sqrt{2a}}\left[
q_{12}\cdot\gamma(u)\eta_{12,-}
-q_{23}\cdot\gamma(u)\eta_{23,-}
-q_{21}\cdot\gamma(u)\eta_{21,+}
+q_{32}\cdot\gamma(u)\eta_{32,+}
\right].
}
\tag{6}
$$

All products are graded products. In particular, their fast and Cartan odd factors anticommute. Formula (6) is also the sum of the rootwise identity

$$
Y'_\rho=-\frac{i}{2\sqrt{2a}}q_\rho\cdot\gamma(n'_\rho)\eta_{\rho,\mathrm{same}}.
$$

It is essential to keep the reversed-root Cartan signs in (6). If instead $q_{1,-}=-q_{21}$ and $q_{2,-}=-q_{32}$, then their collinear terms use $\eta_{12,-},\eta_{23,-}$ and their bend terms have the signs $-q_{1,-}\gamma(u)\eta_{12,+}+q_{2,-}\gamma(u)\eta_{23,+}$.

For a varying positive $a(t)$, fix a reference $a_0$ in (3). Homogeneity replaces the right side of (4) by $\sqrt{a_0/r}\,[\cos(\theta/2)A+\sin(\theta/2)B]$. Thus every symmetric planar path still uses the same two constant matrices.

## Clifford reduction

Use the signed negative-root convention just stated and identify its generator index with the positive chirality by $\gamma(u)$. Set

$$
Q_\pm=\frac{q_{1,\pm}+q_{2,\pm}}{\sqrt2},\qquad
R_\pm=\frac{q_{1,\pm}-q_{2,\pm}}{\sqrt2},\qquad
E_\pm=\eta_{12,\pm}+\eta_{23,\pm},\qquad
C_\pm=\frac{\eta_{12,\pm}-\eta_{23,\pm}}{\sqrt3}.
\tag{7}
$$

These are eight mutually anticommuting normalized Clifford families. Writing $c=\cos(\theta/2)$ and $s=\sin(\theta/2)$, equation (4) becomes

$$
\begin{aligned}
Y_D=\frac{i}{2\sqrt r}\sum_{A=1}^8\bigl[&
c(Q_+E_++\sqrt3R_+C_++Q_-E_-+\sqrt3R_-C_-)_A\\
&+s(R_+E_-+\sqrt3Q_+C_--R_-E_+-\sqrt3Q_-C_+)_A\bigr].
\end{aligned}
\tag{8}
$$

The family graph splits into the disjoint quadruples $(Q_+,R_-,E_+,C_-)$ and $(Q_-,R_+,E_-,C_+)$. For the first quadruple, write its four generators at one fixed Clifford index as $\chi_1,\ldots,\chi_4$. Its contribution is

$$
H_+=\frac{i}{2\sqrt r}
\left(c\chi_1\chi_3+\sqrt3s\chi_1\chi_4-s\chi_2\chi_3+\sqrt3c\chi_2\chi_4\right).
\tag{9}
$$

The second contribution is the same expression with $s$ replaced by $-s$. Its fixed family conjugation is $\operatorname{diag}(1,-1,1,-1)\in SO(4)$. Each of the sixteen disjoint four-generator contributions commutes with the others, and each preserves $\Gamma=\chi_1\chi_2\chi_3\chi_4$. On $\Gamma=\tau\in\{\pm1\}$,

$$
H_+\big|_\tau=\frac{i}{2\sqrt r}
\left[(1+\sqrt3\tau)c\chi_1\chi_3+(\sqrt3+\tau)s\chi_1\chi_4\right].
\tag{10}
$$

Consequently the full internal evolution reduces to two independent $2\times2$ equations, with strengths $\sqrt3+1$ and $\sqrt3-1$, followed by the Clifford tensor reconstruction and fixed conjugations. This is an exact reduction of the large decorated fiber. The two instantaneous matrices generally do not commute, so replacing this evolution by an exponential of its integrated matrix is incorrect beyond first order.

The Lie algebra generated by the two constant family matrices is a diagonal copy of $\mathfrak{so}(4)$: the unequal squared strengths in (10) let iterated commutators separate its two $\mathfrak{su}(2)$ ideals. This algebra has a large commutant on the physical decorated fiber. A prescribed ray supplies one curve in that group, rather than arbitrary control on $D$.

## Classical speed

After subtracting the common center, the trace kinetic metric on (1) is $2\,da^2+(2/3)\,dz^2$. The principal $D$ Hamiltonian is

$$
H_D^{\mathrm{sc}}=\frac{p_a^2}{4}+\frac{3p_z^2}{4}+4\sqrt{a^2+z^2},
$$

so its symmetric trajectories satisfy

$$
\ddot a=-\frac{2a}{r},\qquad \ddot z=-\frac{6z}{r}.
\tag{11}
$$

Take $a(0)=a_0$, $\dot a(0)=0$, $z(0)=0$, and $\dot z(0)=v>0$. For sufficiently large fixed $v$, the trajectory reaches its first equilateral point before leaving a fixed compact regular set. With $\nu=1/v$ and $t=\nu\tau$, the trajectory and its first equilateral stopping time are analytic functions of $\nu^2$. Their leading values are $a=a_0$, $z=\tau$, and $\tau_*=\sqrt3a_0$.

The internal equation is $\partial_\tau U=-i\nu Y_D(a(\tau),z(\tau))U$. In particular,

$$
U_v=I-\frac{i}{v}\left[\sqrt2a_0 A+a_0(\sqrt6-2)B\right]+O(v^{-2}).
\tag{12}
$$

The primitive is elementary: at fixed $a_0$, setting $z=a_0\sinh(2x)$ gives

$$
\sqrt{a_0/r}\cos(\theta/2)\,dz=2a_0\cosh x\,dx,
\qquad
\sqrt{a_0/r}\sin(\theta/2)\,dz=2a_0\sinh x\,dx.
\tag{13}
$$

At the endpoint $x_*=(1/2)\log(2+\sqrt3)$, one has $\sinh x_*=1/\sqrt2$ and $\cosh x_*=\sqrt{3/2}$.

Both $A$ and $B$ anticommute with fast-fermion parity and with Cartan parity, while preserving their product. The contact output $\beta=L_{D,u}Y_TJ_ui_Cw^{\otimes6}$ has odd fast parity relative to the all-bosonic highest seed. The selected higher-pair input $d_-\otimes c_4$ has even fast parity. Their transported matrix element is therefore odd in $\nu$. There is no term of order $v^{-2}$.

## Cubic functional

Let $d=d_-\otimes c_4$ be the normalized highest coefficient from [higher-pair crossing](higher-pair-crossing.md), and let $\beta$ be the contact output above. The separate collinear orientation groups give $\beta$ type $(3,3)$ and the two terms of $d$ types $(4,2)$ and $(2,4)$. The matrix $A$ preserves those separate types; $B$ is a spinor in each orientation. Hence

$$
\langle d,A^n\beta\rangle=0,\qquad
\langle d,B\beta\rangle=0.
\tag{14}
$$

Among words of length three, only $AB^2$, $BAB$, and $B^2A$ can contribute. One or three cross-orientation spinors have the wrong half-integral weight parity, while zero cross-orientation factors cannot change the separate types.

Put $\ell=\log(2+\sqrt3)$. The exact leading cubic transport functional is

$$
\boxed{
\begin{aligned}
\langle d,U_v\beta\rangle
=\frac{ia_0^3}{v^3}\bigl[&
j_{ABB}\langle d,AB^2\beta\rangle
+j_{BAB}\langle d,BAB\beta\rangle\\
&+j_{BBA}\langle d,B^2A\beta\rangle\bigr]+O(v^{-5}),
\end{aligned}
}
\tag{15}
$$

where

$$
\begin{aligned}
j_{ABB}&=\frac{13\sqrt2}{3}-2\sqrt3-2\ell,\\
j_{BAB}&=(\sqrt6+2)\ell-2\sqrt3-\frac{5\sqrt2}{3},\\
j_{BBA}&=\frac{7\sqrt2}{3}-\sqrt6\ell.
\end{aligned}
\tag{16}
$$

The latest time acts on the left. For example, the first coefficient is the ordered integral with an outer cosine and two inner sines. Equation (13) gives its primitive

$$
4\left[-x+\frac{\sinh^3x}{3}-\sinh x\cosh x+2\sinh x\right]_{x=x_*},
$$

which is $j_{ABB}$. The other two primitives are respectively

$$
4\left[x\cosh x+x+\frac{\sinh^3x}{3}-\sinh x\cosh x-\sinh x\right],
\qquad
4\left[-x\cosh x+\frac{\sinh^3x}{3}+\sinh x\right].
$$

The factor $i$ in (15) is $(-i)^3$. If the contact calculation uses $Y'_D$ rather than $B=2a_0Y'_D$, each cubic moment in (15) acquires the additional factor $4a_0^2$.

The actual trajectory correction in (11) does not add an uncomputed cubic contribution. Its possible correction to the linear Dyson term lies in the span of $A,B$ at every point and is killed by (14). Its correction to the cubic term starts at $v^{-5}$. Analyticity and fast parity remove every even inverse-speed power. These facts give the stated remainder for the exact finite-dimensional internal transport along the actual principal trajectory.

## Nonzero overlap

The [finite contact calculation](actual-double-short-overlap.md) at $a_0=1$, in its fixed source and target phase convention, gives

$$
\langle d,AB^2\beta\rangle=18,\qquad
\langle d,BAB\beta\rangle=-18,\qquad
\langle d,B^2A\beta\rangle=-54.
\tag{17}
$$

The source has $\|\beta\|^2=24$. Combining (16) and (17) yields

$$
j_{ABB}-j_{BAB}-3j_{BBA}
=(2\sqrt6-4)\log(2+\sqrt3)-\sqrt2.
\tag{18}
$$

For general $a_0$, the normalized contact inclusion $J_u$ is independent of a common dilation, while $L_D$ and $Y_T$ scale as $a_0^{-3/2}$ and $a_0^{-1/2}$. Hence $\beta(a_0)=a_0^{-2}\beta(1)$ and $\|\beta(a_0)\|^2=24/a_0^4$. Equations (15)–(18) give the phase-independent statement

$$
\boxed{
|\langle d,U_v\beta\rangle|
=\frac{18\left[\sqrt2-(2\sqrt6-4)\log(2+\sqrt3)\right]}{\sqrt{a_0}\,v^3}
+O(v^{-5}).
}
\tag{19}
$$

Its displayed coefficient is strictly positive: $0<2\sqrt6-4<1$ and $\ell<2\sinh(\ell/2)=\sqrt2$. Numerically the numerator in (19) is approximately $4.1453177343$. For the unit vector $\widehat\beta=\beta/\|\beta\|$, the corresponding coefficient is

$$
\frac{3\sqrt6}{2}
\left[\sqrt2-(2\sqrt6-4)\log(2+\sqrt3)\right]
\left(\frac{\sqrt{a_0}}v\right)^3.
\tag{20}
$$

An independent way to see the same nonzero coefficient uses the Clifford reduction above. The highest-weight-six component can be realized as four holes in the thirty-two-mode Fock realization of the eight Clifford families. A vector highest state fills all four modes of a family, while its $H$-scalar vector component is a normalized invariant two-hole form $\omega$. Thus the baseline split state is proportional to $\omega_{R_+}\omega_{R_-}$ and its contact Yukawa defect moves one hole from $R_+$ to $C_+$ or from $R_-$ to $C_-$. Let $O$ be the real family rotation for the first block in (9), with $O'=K O$ and

$$
K_{13}=c/\sqrt r,\qquad K_{14}=\sqrt3s/\sqrt r,
\qquad K_{23}=-s/\sqrt r,\qquad K_{24}=\sqrt3c/\sqrt r.
$$

Put $u_0=O_{12}$, $v_0=O_{22}$, $u_c=O_{14}$, $v_c=O_{24}$. The selected overlap, up to the common source and target phase, is

$$
\frac{3k}{\sqrt2}\,u_0v_0(u_cv_0-u_0v_c),
\qquad |k|=\frac{\sqrt6}{a_0^2}.
\tag{21}
$$

The universal two-hole product contraction behind (21), for overlap matrix $\begin{pmatrix}x&y\\z&w\end{pmatrix}$ between its two source and two target family directions, is $x^2w^2+y^2z^2-xyzw$. Expanding the family rotation gives

$$
\begin{aligned}
u_0&=\frac{a_0}{v^2}(4\ell-2\sqrt3-2\sqrt2)+O(v^{-4}),\\
u_c&=\frac{\sqrt{a_0}}v(3\sqrt2-2\sqrt3)+O(v^{-3}),\qquad
v_0=1+O(v^{-2}).
\end{aligned}
$$

These reproduce exactly the magnitude in (19). The contact defect in this realization is a derivative of $\omega_{R_++\varepsilon C_+}\omega_{R_--\varepsilon C_-}$; that derivative has norm squared four, fixing $|k|$ from the exact contact norm.

The nonzero result proves that occupation-preserving internal transport does connect this actual fixed-type contact coefficient to the selected higher-pair input. It does not replace the full resonant equilateral passage or the physical angular packet reconstruction needed to infer higher-pair emission.
