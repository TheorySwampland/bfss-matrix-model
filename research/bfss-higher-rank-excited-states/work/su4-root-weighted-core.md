# SU(4) root-weighted core

Date: 2026-10-12. Status: new quantum quadratic-form derivation, pending independent review. The unit [ENTRY.md](../ENTRY.md) was reread in full. The complete classical SU(4) threshold theorem is used without repeating its proof. This note transfers its new [radius gap](su4-classical-radius-gap.md) by the direct positive-matrix method from [the SU(3) root-weighted core](su3-root-weighted-core.md).

## Result

Subsequent result: [uniform exterior gluing](su4-uniform-exterior-gluing.md) now closes the growing-energy exterior comparison. Together with this core, it proves global nonbinding and threshold-eigenvector absence for ordinary and exact positive-superspin sectors above a fixed sufficiently large fourth-row cutoff, with all row ratios allowed. Energies above the exact threshold remain open.

For a dominant ordinary Spin(9) weight $\lambda=(n,b,m,r)$, set

$$
\mathcal F_\lambda=3\left(\frac{mr}{2}\right)^{2/3},
\qquad
\Omega_\lambda=\frac{(1+m)^{2/3}}{(1+r)^{1/3}},
\qquad
N=n+b,\qquad \rho=|X|.
\tag{1}
$$

There are model-dependent constants $C,D$ such that the bosonic SU(4) form, tensored with its fixed fermion module, satisfies

$$
\boxed{
q_{\rm bos}[\psi]\ge
(\mathcal F_\lambda-C\Omega_\lambda)\|\psi\|^2
+\frac{(N-D)_+^2}{2}\int\rho^{-2}|\psi|^2.
}
\tag{2}
$$

This is a global quantum form bound. It requires neither Gauss law nor a restriction on the total color representation. It holds through every angular tie and through $r=0$. Restriction to the physical subspace or either color-conjugation sign preserves it.

For the actual supersymmetric Hamiltonian, the fixed fermionic norm estimate $V_F\ge-B_4\rho$ gives

$$
\boxed{
q_4[\psi]\ge
(\mathcal F_\lambda-C\Omega_\lambda)\|\psi\|^2
+\frac{(N-D)_+^2}{2}\int\rho^{-2}|\psi|^2
-B_4\int\rho|\psi|^2.
}
\tag{3}
$$

Whenever a sector's own actual essential threshold satisfies

$$
\tau\le\mathcal F_\lambda+C_\tau\Omega_\lambda,
\tag{4}
$$

there are constants $N_0,\delta>0$, independent of all angular ratios, such that

$$
\boxed{
q_4[\psi]\ge\tau\|\psi\|^2
+\frac{N^2}{16}\int\rho^{-2}|\psi|^2,
\quad N\ge N_0,\quad
\operatorname{supp}\psi\subset\{\rho\le\delta N^{2/3}\}.
}
\tag{5}
$$

The [signed channel upper bound](su4-quantum-channel-upper.md) proves (4) on the full dominant Spin(9) lattice, for both conjugation signs and for either ordinary or exact positive superspin. Thus (5) applies throughout that domain, with each restriction's own actual threshold. The threshold hypothesis is displayed to keep the two inputs separate; no equality between ordinary and superspin thresholds is assumed.

## Shifted support

Write $D_*=3\,2^{-2/3}$ and $F(u,v)=D_*(uv)^{2/3}$ on $u,v\ge0$. Use the fixed shifted label

$$
h=(n+4,b+3,m+2,r+1),\qquad
M_h=h_1J\oplus h_2J\oplus h_3J\oplus h_4J\oplus0,\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{6}
$$

All adjacent eigenvalue gaps of $iM_h$ are at least one. In an eigenbasis of $iM_h$, with ordered eigenvalues $\eta$, define

$$
\mathcal R_h(D)=\sum_{i,j}\frac{|(iD)_{ij}|^2}{1+|\eta_i-\eta_j|}.
\tag{7}
$$

The weighted matrix estimate already proved in the SU(3) note gives

$$
|l_i(L)-h_i|\le\sqrt{\mathcal R_h(L-M_h)}
+\tfrac12\mathcal R_h(L-M_h).
\tag{8}
$$

For sufficiently small $\mathcal R_h$ it also gives

$$
l_i(L)-h_i=(L-M_h)_{2i-1,2i}+O(\mathcal R_h(L-M_h)).
\tag{9}
$$

The constants are uniform in every gap and label ratio.

Put $u=h_3=m+2$, $v=h_4=r+1$, and define

$$
G(L)=F(l_3(L),l_4(L)),\qquad
\ell_h(D)=F_u(u,v)D_{56}+F_v(u,v)D_{78}.
$$

The scalar derivatives are explicit:

$$
F_u=2^{1/3}v^{2/3}u^{-1/3},\qquad
F_v=2^{1/3}u^{2/3}v^{-1/3},
$$

$$
F_{uu}=-\frac{F_u}{3u},\qquad
F_{vv}=-\frac{F_v}{3v},\qquad
F_{uv}=\frac{2F_v}{3u}.
\tag{10}
$$

Since $u\ge v\ge1$, their absolute values in a fixed neighborhood of $(u,v)$ are bounded by $C\Omega_\lambda$. Taylor expansion with (9) proves a local lower support. To extend it globally, observe that for every $s\ge0$,

$$
0\le F(u,v)-F((u-s)_+,(v-s)_+)\le C\Omega_\lambda s.
\tag{11}
$$

For $s\le v/2$, integrate the derivatives along the decreasing segment, whose second coordinate stays at least $v/2$. For $s>v/2$, use $F(u,v)\le C\Omega_\lambda v\le2C\Omega_\lambda s$. Outside the fixed local range, (8) bounds all spectral changes by $C\mathcal R_h$. Monotonicity and (11) bound the scalar deficit. Also $|\ell_h(D)|\le C\Omega_\lambda\sqrt{\mathcal R_h(D)}$, which outside that range is bounded by $C\Omega_\lambda\mathcal R_h(D)$. Therefore

$$
\boxed{
G(L)\ge F(u,v)+\ell_h(L-M_h)
-C\Omega_\lambda\mathcal R_h(L-M_h)
\qquad(L\in\mathfrak{so}(9)).
}
\tag{12}
$$

The support includes spectral reordering and rank loss. The fixed shift regularizes $r=0$ without imposing a positive lower bound on that physical row.

## Root variance and direct transfer

In the real Cartan and root-plane basis, (7) has the same weights as the SU(3) proof:

$$
\mathcal R_h(D)\asymp
\sum_i|D_{H_i}|^2
+\sum_{i<j}\frac{|D_{e_i-e_j}|^2}{1+h_i-h_j}
+\sum_{i<j}\frac{|D_{e_i+e_j}|^2}{1+h_i+h_j}
+\sum_i\frac{|D_{e_i}|^2}{1+h_i}.
\tag{13}
$$

Each root component includes its two real generators. For a total highest-weight vector, their exact summed variance is $\langle\lambda,\alpha\rangle\|\psi\|^2$. Every denominator in (13) is bounded below by a fixed positive multiple of $1+\langle\lambda,\alpha\rangle$. Write $J^{\rm orb}=J-S$, where $S$ is the fixed SU(4) fermionic representation. The root contributions and Cartan deviations are consequently bounded uniformly:

$$
\mathcal R_h[J^{\rm orb}-M_h;\psi]\le C\|\psi\|^2,\qquad
|\langle\ell_h(J^{\rm orb}-M_h)\rangle|
\le C\Omega_\lambda\|\psi\|^2.
\tag{14}
$$

The larger SU(4) fermion module changes the constants, not the angular scale. No color Casimir occurs.

The new classical radius estimate and the Ky Fan bound give

$$
H_{\rm cl}\ge G(L)+\frac{(l_1(L)+l_2(L))^2}{2\rho^2}
\ge G(L)+\frac{(L_{12}+L_{34})^2}{2\rho^2}.
\tag{15}
$$

Combining (15) and (12), the expression

$$
H_{\rm cl}-\frac{(L_{12}+L_{34})^2}{2\rho^2}
-F(u,v)-\ell_h(L-M_h)+C\Omega_\lambda\mathcal R_h(L-M_h)
\tag{16}
$$

is a nonnegative real quadratic polynomial in momentum for fixed $X\ne0$. Its homogenized symmetric matrix is positive semidefinite. Evaluating it pointwise on $(-i\nabla\psi(X),\psi(X))$, summing over fermion components, and integrating gives

$$
\begin{aligned}
q_{\rm bos}[\psi]\ge{}&F(u,v)\|\psi\|^2
+\langle\ell_h(J^{\rm orb}-M_h)\rangle
-C\Omega_\lambda\mathcal R_h[J^{\rm orb}-M_h;\psi]\\
&+\frac12\|\rho^{-1}(J^{\rm orb}_{12}+J^{\rm orb}_{34})\psi\|^2.
\end{aligned}
\tag{17}
$$

This is an exact form argument, not quantization of a generic nonnegative symbol. The two-plane rotation field is divergence-free, preserves $\rho$, and has norm at most $\rho$. Its retained square is controlled by the kinetic form on the initial core. There is no derivative of $\rho^{-2}$ or variable momentum-metric correction. One can first work away from $X=0$ and pass to form closure.

On the total highest-weight multiplicity space,

$$
(J^{\rm orb}_{12}+J^{\rm orb}_{34})\psi
=(N-S_{12}-S_{34})\psi.
$$

Its retained squared norm is at least $(N-D)_+^2\|\rho^{-1}\psi\|^2$, with $D=\|S_{12}+S_{34}\|$. Equations (14), (17), and $F(u,v)\ge\mathcal F_\lambda$ prove (2). The result is scalar and radial; invariance and Schur decomposition extend it to the full ordinary isotype.

## Actual supported gap

Adding the fermionic term gives (3). For $N\ge2D$ the centrifugal coefficient is at least $N^2/8$, while $\Omega_\lambda\le C_0N^{2/3}$ for $N\ge1$. Assuming (4), choose a fixed $\delta>0$ with

$$
(C+C_\tau)C_0\delta^2+B_4\delta^3\le\frac1{16}.
\tag{18}
$$

On $\rho\le\delta N^{2/3}$, the errors in (3) and (4) are bounded pointwise by $N^2/(16\rho^2)$. This proves (5). For support in $\rho\le R\le\delta N^{2/3}$ it implies

$$
q_4[\psi]\ge\left(\tau+\frac{N^2}{16R^2}\right)\|\psi\|^2.
\tag{19}
$$

The same scale holds under a second-moment hypothesis without compact support. For a normalized vector with $S=\int\rho^2|\psi|^2<\infty$, Cauchy--Schwarz gives $\int\rho^{-2}|\psi|^2\ge S^{-1}$ and $\int\rho|\psi|^2\le\sqrt S$. Equation (3) implies

$$
q_4[\psi]\ge\mathcal F_\lambda-C\Omega_\lambda
+\frac{(N-D)_+^2}{2S}-B_4\sqrt S.
\tag{20}
$$

Under (4), the same choice of $\delta$ gives

$$
S\le\delta^2N^{4/3}\quad\Longrightarrow\quad
q_4[\psi]\ge\tau+\frac{N^2}{16S}.
\tag{21}
$$

Consequently a normalized eigenvector at or below its sector threshold, if it has finite second position moment, must satisfy $\langle\rho^2\rangle>\delta^2N^{4/3}$. This is a necessary spatial-size condition, not an absence theorem.

A fixed-size angular shift changes $F(m,r)$ by at most $C\Omega_\lambda$, including bounded or zero $r$. Above a fixed shift cutoff, integrate (10); below it, both energies are bounded by $C(1+m)^{2/3}\asymp\Omega_\lambda$. Hence the same supported and second-moment conclusions hold in an exact positive superspin sector with its own threshold upper bound (4), after enlarging constants over the finite ordinary constituent set. Radial localization is used only within that finite ordinary sum; no invariance of exact superspin under radial multiplication is assumed.

## Scope

Equations (2) and (3) are global inequalities, but (3) does not produce a useful global scalar lower bound because of its negative linear-radius term. Equation (5) is an actual supersymmetric core gap, not merely a classical or bosonic estimate.

Global coercivity $H_4\ge c\lambda_4\rho$ would be false in sectors with admitted $2+1+1$ channels: free center coordinates can separate while the internal SU(2) energy stays finite. Exterior fermionic cancellation must be treated by channel compression rather than by absorbing $B_4\rho$ into global radial confinement.

The ratio $\Omega_\lambda/N^{2/3}\le C(1+r)^{-1/3}$ identifies a prospective overlap when the fourth row grows. The subsequent [all-color SU(3) lower bound](su3-all-color-angular-lower-gap.md) now supplies the occupied internal $3+1$ comparison, and [the internal channel note](su4-quantum-internal-lower.md) gives the proper-channel lower bound. The new [qualitative channel extraction](su4-qualitative-channel-extraction.md) also establishes the matching actual essential-threshold lower bound, hence $|\tau^A_{4,\lambda,\chi}-\mathcal F_\lambda|\le C\Omega_\lambda$ for $A=J,W$. Its radius limit is taken at fixed angular label and energy. A uniform SU(4) exterior compression at growing angular energy, identification of the global quantum bottom, and exclusion of embedded eigenvalues remain outside these results.
