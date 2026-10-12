# SU(3) second-row spatial barrier

Date: 2026-10-12. Status: actual kinetic-form estimate and its compact-annulus consequence, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. The argument uses the full ambient configuration and the actual finite fermion module. It does not assume an oscillator cutoff, a Born–Oppenheimer projection, or a lower bound on a Cartan root separation.

## Actual form

Write the mass-normalized bosonic configuration as $X\in\mathbb R^{9\times8}$, with radius $\rho=|X|$, largest singular value $r_1$, and

$$
t(X)=\sqrt{\rho^2-r_1^2}.
\tag{1}
$$

Thus $t$ is the Euclidean distance to the set of matrices of rank at most one. Let $\mathscr F$ be the full finite SU(3) fermion Clifford module, carrying the spatial Spin(9) action. Its restriction to the subgroup $H=\operatorname{Spin}(8)$ fixing a spatial axis has Hermitian generators $S_{ij}$, $1\le i<j\le8$. Set

$$
s_F=\left\|\sum_{i<j}S_{ij}^2\right\|^{1/2}<\infty.
\tag{2}
$$

Fix $0<\varepsilon_0<1/\sqrt2$. On the cone

$$
\mathcal U=\{X:\rho>0,\ t<\varepsilon_0\rho\},
\tag{3}
$$

the largest singular value is simple. For a form vector $\psi$ in the ordinary total Spin(9) type $\lambda=(n,b,m,r)$, supported in this cone, the actual bosonic kinetic form satisfies

$$
\boxed{
\frac12\int|\nabla_X\psi|^2\,dX
\ge\frac12\left(\sqrt{b(b+6)}-s_F\right)_+^2
\int\frac{|\psi(X)|^2}{t(X)^2}\,dX.
}
\tag{4}
$$

The inequality is valid after restriction to color-invariant states and to any additional symmetry sector. Its constant is independent of $n$, oscillator occupation, and the shape of $X$.

## Vertical derivative

Choose a principal spatial axis $e$ and write

$$
X=e v^t+Z,\qquad e^tZ=0,\qquad Zv=0,\qquad |Z|=t.
\tag{5}
$$

The sign ambiguity in $e$ can be handled by the oriented double cover of the principal-axis bundle; it changes neither a norm nor the local calculation. Rotations fixing $e$ move only $Z$. Their orbital generators, in an orthonormal frame of $e^\perp$, are

$$
L_{ij}^{\rm orb}=-i\sum_a
\left(Z_{ia}\partial_{X_{ja}}-Z_{ja}\partial_{X_{ia}}\right).
\tag{6}
$$

For every covector $P$, one has the exact pointwise inequality

$$
\sum_{i<j}\left|\sum_a(Z_{ia}P_{ja}-Z_{ja}P_{ia})\right|^2
\le |Z|^2|P|^2.
\tag{7}
$$

For completeness, take a singular-value decomposition of $Z$. Each output component is then $s_iP_{ji}-s_jP_{ij}$. Its squared operator norm on that disjoint two-component block is $s_i^2+s_j^2\le\sum_k s_k^2=|Z|^2$. Summing the blocks proves (7), including rectangular or singular $Z$. Applied componentwise to the fermion-valued gradient, it gives

$$
\sum_{i<j}|L_{ij}^{\rm orb}\psi|^2\le t^2|\nabla_X\psi|^2.
\tag{8}
$$

This calculation differentiates only rotations that fix the selected axis. Those flows preserve the axis, all singular values, and the principal-axis cone. There is no differentiated choice of $e(X)$ in (6)–(8).

## Restriction estimate

Disintegrate the configuration space over the oriented principal axis. It is a Spin(9)/Spin(8) associated bundle; its fiber variables are $v,Z$ with the constraints in (5), and its actual induced measure is Spin(8)-invariant. In that fiber, the total stabilizer generators are

$$
J_{ij}=L_{ij}^{\rm orb}+S_{ij}.
\tag{9}
$$

The Peter–Weyl description of an associated bundle says that a fiber Spin(8) type $\sigma$ can contribute to a total type $\lambda$ only if $\sigma\subset\lambda\downarrow\operatorname{Spin}(8)$. The branching interlacing therefore gives $\sigma_1\ge b$. With the normalization of (6),

$$
\sum_{i<j}J_{ij}^2=C_8(\sigma),\qquad
C_8(\sigma)=\sigma_1(\sigma_1+6)+\sigma_2(\sigma_2+4)
+\sigma_3(\sigma_3+2)+\sigma_4^2
\ge b(b+6).
\tag{10}
$$

This is a restriction estimate for the actual fiber, including its fermion action. It is not a claim that the orbital wavefunction alone has total type $\lambda$.

To handle $t=0$ without a domain assumption, put $w_M=\min\{t^{-1},M\}$. The multiplier is invariant under all vertical rotations. Thus (10), the triangle inequality in the direct sum over generators, and (2) imply

$$
\begin{aligned}
\left(\sum_{i<j}\|w_M L_{ij}^{\rm orb}\psi\|^2\right)^{1/2}
&\ge\left(\sum_{i<j}\|w_M J_{ij}\psi\|^2\right)^{1/2}
-\left(\sum_{i<j}\|w_M S_{ij}\psi\|^2\right)^{1/2}\\
&\ge\left(\sqrt{b(b+6)}-s_F\right)_+\|w_M\psi\|.
\end{aligned}
\tag{11}
$$

Since $w_Mt\le1$, (8) bounds the left side by $\|\nabla_X\psi\|$. Monotone convergence as $M\to\infty$ proves (4). The calculation initially applies on the smooth form core and extends by closure; it never differentiates $w_M$ or projects the interacting state onto an oscillator eigenspace.

## Compact-annulus consequence

The actual Hamiltonian has $V_4\ge0$ and the finite Yukawa estimate $V_F\ge-C_F\rho$. Therefore, on the cone (3),

$$
q_3[\psi]\ge\int
\left[\frac{(\sqrt{b(b+6)}-s_F)_+^2}{2t^2}-C_F\rho\right]
|\psi|^2\,dX.
\tag{12}
$$

Let $R=b^{2/3}$ and restrict to a fixed annulus $c_-R\le\rho\le c_+R$. For a piece supported where $t\le\varepsilon\rho$, $\varepsilon<\varepsilon_0$, this gives

$$
q_3[\psi]\ge
\left[\frac{1-o(1)}{2\varepsilon^2c_+^2}-C_Fc_+\right]R\|\psi\|^2.
\tag{13}
$$

For any fixed energy ceiling $ER$, choose the fixed $\varepsilon$ sufficiently small so that the coefficient exceeds $E$. This controls the entire nearly rank-one cone, independently of any fast occupation.

The required invariant partition has negligible IMS cost. Both $t$ and $\rho$ are one-Lipschitz, and away from singular-value collisions

$$
\nabla t=\frac{X-r_1uv^t}{t},\qquad
|\nabla t|=1,\qquad
\nabla t\cdot\nabla\rho=\frac t\rho,
\qquad
\left|\nabla\left(\frac t\rho\right)\right|^2
=\frac{1-t^2/\rho^2}{\rho^2}.
\tag{14}
$$

Here $u,v$ are unit left and right singular vectors for $r_1$. A smooth partition changing only for $\varepsilon\le t/\rho\le2\varepsilon<1/\sqrt2$ has derivative bounded by $C_\varepsilon/\rho$. Extend it constantly beyond that transition; no largest-axis collision is encountered in its nonconstant region. Its IMS cost on the annulus is $O_\varepsilon(R^{-2})=o(R)$. Radial cutoffs on a fixed enlargement of the annulus have the same order. These cutoffs preserve total Spin(9) and physical color sectors.

Finally, suppose the remaining piece also lies in a Cartan tube $X=C+Y$, with $C\in\mathbb R^{9\times2}$ in mass-normalized Cartan colors and $|Y|\le\delta\rho$, where $\delta<\varepsilon/2$. Since distance to the rank-one set is one-Lipschitz and $C$ has rank at most two,

$$
\sqrt{q_{\min}(C^tC)}=t(C)\ge t(X)-|Y|
\ge(\varepsilon-\delta)\rho.
\tag{15}
$$

Thus the retained tube has $q_{\min}\gtrsim R^2$ and $q_{\max}\lesssim R^2$. Every SU(3) root vector $\alpha$ has length $\sqrt2$, so its separation satisfies $|C\alpha|\ge\sqrt2(\varepsilon-\delta)\rho\gtrsim R$. This is the missing implication that cannot be obtained from a root-separation assumption alone: three distinct collinear centers can have all root separations nonzero while $q_{\min}=0$.

On this retained compact regular shape set, a level-$N$ fast fiber has stabilizer generators bounded by $C(N+1)$ and Casimir bounded by $C(N+1)^2$. Hence occupation-dependent angular errors no longer acquire an uncontrolled inverse Gram eigenvalue: every inverse Gram factor is $O(R^{-2})$. Turning that observation into a full variable-occupation kinetic comparison still requires the actual form and oscillator-coordinate bounds; equation (4) itself is independent of that further step.
