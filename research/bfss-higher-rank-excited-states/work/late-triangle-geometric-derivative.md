# Late triangle geometric derivative

Date: 2026-10-20. Batch: 065. Status: a new exact primitive for the remaining geometric scalar in [four-column radiation](binary-four-column-radiation.md#remaining-coefficient). It evaluates the fixed-variable transverse derivative of the triangular spin interaction and the momentum derivative of the direct mixed Gauss term. It does not evaluate the complete geometric coefficient $g$. The unit [ENTRY](../ENTRY.md) was reread in full. The [new script](late-triangle-geometric-derivative.py) and [successful output](late-triangle-geometric-derivative.txt) import the existing Hamiltonian constructor without running any earlier certificate's main calculation.

## Fixed-variable derivative

Use the same fixed-$e$ slice and oscillator convention as [the static coefficient](late-triangle-static-quintic.md#static-hamiltonian). Write $d_{bc}=c_{b,e}-c_{c,e}$ and let $w=f_1$ or $f_2$ be perpendicular to the $(e,u)$ plane. In physical fast variables before differentiating an oscillator or spin frame,

$$
\begin{aligned}
(p_0)_{bc}&=-\frac{(c_b-c_c)_\perp\cdot p_{bc}}{d_{bc}},\\
(p_{\rm spin})_{bc}&=\frac{i}{d_{bc}}\sum_k\theta_{bk}^t\theta_{kc},\\
(p_{\rm slow})_{bc}&=-\frac{\sum_j[t_j,\xi_j]_{bc}}{d_{bc}}
=\frac{\sum_j(\xi_{b,j}-\xi_{c,j})t_{bc,j}}{d_{bc}}.
\end{aligned}
\tag{1}
$$

Here the diagonal slow momentum is trace free. The center derivatives below sum to zero, so the displayed three-component formulas restrict directly to that diagonal subspace.

Let

$$
V=Y+\operatorname{Tr}(p_0p_{\rm spin}),
\qquad
\mathcal C_{a,w}
=\partial_{\xi_{a,w}}\operatorname{Tr}(p_{\rm spin}p_{\rm slow}),
\qquad
\Delta_a(bc)=\delta_{ab}-\delta_{ac}.
\tag{2}
$$

The physical Yukawa polynomial $Y$ has no center dependence. At the planar point, an off-plane center derivative changes neither $d_{bc}$ nor the root length to first order. Differentiating (1), with the physical fast variables held fixed, gives

$$
\boxed{
\begin{aligned}
\partial_{c_{a,w}}V
&=-\sum_{b\ne c}\frac{\Delta_a(bc)}{d_{bc}}\,
 p_{bc,w}(p_{\rm spin})_{cb},\\
\mathcal C_{a,w}
&=\sum_{b\ne c}\frac{\Delta_a(bc)}{d_{bc}}\,
 t_{bc,w}(p_{\rm spin})_{cb}.
\end{aligned}}
\tag{3}
$$

The second sign follows from $[t,\xi]_{bc}=(\xi_c-\xi_b)t_{bc}$ and the trace cyclicity for the even spin bilinear. The bosonic factor commutes with that bilinear.

## Selected triangle map

Use the unit source $S_{RA}$ and the residual unit vector $v_A$ of [four-column radiation](binary-four-column-radiation.md), equations (3) and (16), with $A=C,E$. The original $B_{31,z}$ and changed Cartan factor are spectators. A selected cubic annihilates the short $BF$ pair and creates one $F_{13}$. Its bosonic factor must therefore annihilate a short-root quantum.

For an off-plane short oscillator, the exact coefficients at $r_{12}=r_{23}=r=3s/2$ are

$$
t_{bc,w}=\frac{B_{bc,w}^\dagger+B_{cb,w}}{\sqrt{2r}},
\qquad
p_{bc,w}=\frac{ir(B_{bc,w}^\dagger-B_{cb,w})}{\sqrt{2r}}.
\tag{4}
$$

On the selected annihilation monomials, $p_{bc,w}=-ir\,t_{bc,w}$. Hence (3) proves the selected operator identity

$$
\Pi_{BF\to F_{13}}\partial_{c_{a,w}}V
=ir\,\Pi_{BF\to F_{13}}\mathcal C_{a,w}.
\tag{5}
$$

No derivative of an oscillator or horizontal spin frame is included in (3)–(5). Those derivatives are separate terms of the full canonical calculation.

The new exact contraction gives, with $\varepsilon=(1,0,-1)$ and $z_i=\langle f_i,z\rangle$,

$$
\boxed{
\begin{aligned}
\langle v_A,\mathcal C_{a,f_i}S_{RA}\rangle
&=\frac{4i}{3}\varepsilon_a z_i\,s^{-5/2},\\
\langle v_A,(\partial_{c_{a,f_i}}V)S_{RA}\rangle
&=-2\varepsilon_a z_i\,s^{-3/2},
\qquad i=1,2.
\end{aligned}}
\tag{6}
$$

The computation uses exact arithmetic in $\mathbb Q(i,\sqrt2,\sqrt3)$ at $s=1$. The powers of $s$ follow directly from (1) and (4). Both Cartan colors give the same answer because their source and residual spin matrices differ by the same unitary change of Cartan index.

Concretely, if $M_{12}$ and $M_{23}$ are the matrices multiplying $F_{13}^\dagger F_{12}B_{23,z}$ and $F_{13}^\dagger B_{12,z}F_{23}$ in a selected cubic, its normalized contraction is

$$
-\frac1{4\sqrt8}\operatorname{tr}
\left(U_A^*(M_{12}-M_{23})U_A\right).
\tag{7}
$$

The annihilation polarization is contracted with $z$, and the output spin matrix with $\overline{U_A}$. The normal fermion order $F_{13}^\dagger F_{\rm short}$ introduces no extra sign on the one-fermion input. The script evaluates all six center/polarization pairs in (6) and verifies (5) for their normalized contractions. It does not sample a Cartan state.

## Remaining combination

Equation (6) shows that the allowed off-plane triangular derivatives are nonzero. Planarity does not eliminate the geometric correction. A value of $g$ still requires the long-root pair connection, the changes of the short oscillator and spin frames, the direct geometric quintic, the quartic-geometric bracket, and the complete slow-Moyal convention to be combined with their canonical signs and denominators. None of those remaining pieces is replaced by (6).

The full rank condition from the four-column note remains exactly $g\ne-2/3$, with $g$ unevaluated. The present primitive supplies concrete inputs for that finite calculation; it does not alter the complete geometry-independent rows or their restricted kernel.
