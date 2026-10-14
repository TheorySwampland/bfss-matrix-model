# Comparable orientation instability

Date: 2026-10-14. Batch: 044. Status: an exact invariant-subspace argument and explicit uniform Hamiltonian growth bound over every relative color orientation; pending independent review. The unit [ENTRY](../ENTRY.md) was reread fully. The full 45-coordinate Hessian and the signed dynamical cubic in [comparable critical profile](perpendicular-varying-profile.md) are accepted inputs. No old certificate was rerun and no new numerical computation was needed.

## Result

Every point of the nonzero product critical family $\mathcal C_c\times\mathcal C_b$ has a growing Hamiltonian pair or quartet, regardless of the relative color orientation. This includes the orientation where the complete normal Hessian acquires an additional kernel and the amplitude ratio where the shear becomes degenerate.

More precisely, write the squared amplitudes as $\|b\|^2=3t$ and $\|c\|^2=6\gamma^2$, with $t>0$, $\gamma\ne0$. Let $\lambda_-<0<\lambda_+$ be the two eigenvalues of the established perpendicular Hessian block $H_{\mathrm{pair}}$ at $t=1$. Then the complete 45-coordinate Hamiltonian linearization has an exponent $\zeta$ satisfying

$$
\boxed{\quad
\operatorname{Re}\zeta\ge\frac{\sqrt{-\lambda_-}}{2}\sqrt t.
\quad}
\tag{1}
$$

The constant in (1) is independent of both the relative orientation and the positive amplitude ratio $\xi=\gamma^2/t$. With total configuration radius $r^2=3t+6\gamma^2$, every fixed range $0<\xi_{\min}\le\xi\le\xi_{\max}<\infty$ therefore satisfies

$$
\boxed{\quad
\operatorname{Re}\zeta\ge
\frac{\sqrt{-\lambda_-}}{2\sqrt{3+6\xi_{\max}}}\,r.
\quad}
\tag{2}
$$

The proof finds an exact invariant block of the full dynamical matrix. It does not infer instability from the sign of the scalar Hessian alone.

## Common color moment

Work in $W=\operatorname{Sym}_0(3,\mathbb R)$, of dimension five. Fix the perpendicular frame by the compact symmetry action. Its off-diagonal color space is a three-plane $O_b\subset W$, with diagonal complement $D_b$. The spin-three tensor is a rotated tetrahedral profile; the image of its moment derivative is another three-plane $O_c\subset W$. At arbitrary relative rotation,

$$
\boxed{\quad E=O_b\cap O_c,\qquad \dim E\ge3+3-5=1.\quad}
\tag{3}
$$

No generic-position assumption is used. The dimension of $E$ may increase at special orientations.

Let

$$
T_b:\delta b\longmapsto\delta C_b,
\qquad U_c:\delta c\longmapsto\delta Q_{c,0}
$$

be the two moment derivatives. The established perpendicular Hessian has two orthogonal, trace-isometric copies of $O_b$, denoted $J_1O_b$ and $J_2O_b$, on which

$$
H_b=t\,I_{O_b}\otimes H_{\mathrm{pair}},
\qquad
H_{\mathrm{pair}}=
\begin{pmatrix}
2\tau-16/7&-2\tau\sqrt{2/3}\\
-2\tau\sqrt{2/3}&4\tau/3
\end{pmatrix},
\tag{4}
$$

$$
T_bJ_1Z=\sqrt t\,Z,\qquad
T_bJ_2Z=-\sqrt{2t/3}\,Z,
\qquad Z\in O_b.
\tag{5}
$$

All other perpendicular normal directions either map into $D_b$ under $T_b$ or lie in its kernel. Thus, for $Z\in O_b$,

$$
T_b^*Z=\sqrt t\left(J_1Z-\sqrt{2/3}\,J_2Z\right).
\tag{6}
$$

On the three-dimensional normal complement to the spin-three cone tangent, $U_c$ is $4\gamma/\sqrt5$ times an isometry onto $O_c$, after fixing the sign of the normal basis. Denote the inverse isometry by $J_c:O_c\to N_c$. Then

$$
U_cJ_cZ=\frac{4\gamma}{\sqrt5}Z,
\qquad
H_{cc}J_cZ=\frac{144\gamma^2}{5}J_cZ.
\tag{7}
$$

These identities include the actual mass normalization of the spin-three tensor. The complete $b,c$ Hessian is

$$
\begin{pmatrix}
H_b&\alpha T_b^*U_c\\
\alpha U_c^*T_b&9U_c^*U_c
\end{pmatrix},
\qquad \alpha=\frac{36\mu}{5}.
\tag{8}
$$

## Exact embedded block

Choose any unit $Z\in E$. Equations (5)–(8) show that the three-dimensional configuration space

$$
\mathscr S_Z=\operatorname{span}\{J_1Z,J_2Z,J_cZ\}
\tag{9}
$$

is invariant under the full Hessian. Its matrix is exactly the aligned block

$$
H_3=
\begin{pmatrix}
t(2\tau-16/7)&-2t\tau\sqrt{2/3}&4\alpha\gamma\sqrt{t/5}\\
-2t\tau\sqrt{2/3}&4t\tau/3&-4\alpha\gamma\sqrt{2t/15}\\
4\alpha\gamma\sqrt{t/5}&-4\alpha\gamma\sqrt{2t/15}&144\gamma^2/5
\end{pmatrix}.
\tag{10}
$$

The kinetic matrix preserves this same space and restricts to

$$
G_3=\operatorname{diag}(1/2,1/2,-\mu).
\tag{11}
$$

The shear and active spin-one Hessian blocks have no coupling to $b,c$ on the product family. Therefore (9) is an invariant configuration block of **both** the full 45-dimensional Hessian and its kinetic matrix. Adding the three corresponding momenta gives an invariant six-dimensional symplectic block of the complete Hamiltonian linearization.

More generally there are $\dim E$ orthogonal copies of (10). The remaining coordinates and the full Clifford fiber are retained; this is a linear-algebraic factorization of the frozen quadratic form, not a nonlinear quantum reduction.

The extra Hessian zero at the relative-orientation degeneracy lies outside this protected block. Indeed, the signed spin-three Schur form on a common moment $Z\in E$ is always proportional to

$$
\chi_O\|Z\|^2,
\qquad \chi_O=9-\frac{\alpha^2}{2\tau}>0.
\tag{12}
$$

The orientation-dependent negative coefficient multiplying the $D_b$ component is absent because $Z\in O_b$. Likewise, a shear zero cannot alter (10).

## Uniform dynamical bound

Set $\xi=\gamma^2/t$ and divide $G_3H_3$ by $t$. Its characteristic polynomial, already derived exactly for the aligned block, is

$$
p(\lambda)=\lambda^3-e_1\lambda^2+e_2\lambda-e_3,
$$

$$
\begin{aligned}
e_1&=\frac{5\tau}{3}-\frac87-\frac{144\mu}{5}\xi,\\
e_2&=-\frac{16\tau}{21}-\frac{8\mu}{5}\mathfrak d\,\xi,\\
e_3&=\frac{256\mu}{105}\left(9\tau-\frac{\alpha^2}{2}\right)\xi,
\qquad
\mathfrak d=30\tau-\frac{144}{7}-\frac{5\alpha^2}{3}.
\end{aligned}
\tag{13}
$$

The accepted coefficient bounds give $\mathfrak d>0$ and $\chi_O>0$. Hence, with

$$
B_0=\frac{16\tau}{21}>0,
$$

one has $e_2\le-B_0<0$ and $e_3>0$ for every $\xi>0$. Descartes' rule gives exactly one positive real root $p_+$. The other two roots are either both negative real or a complex conjugate pair with negative real part, as established in the previous note.

A further elementary bound makes the expansion rate explicit. Write the dimensionless scalar block as

$$
\frac{H_3}{t}=\begin{pmatrix}H_{\mathrm{pair}}&h\\h^{\mathsf T}&d_c\end{pmatrix},
\qquad
h=4\alpha\sqrt{\xi/5}\begin{pmatrix}1\\-\sqrt{2/3}\end{pmatrix},
\qquad d_c=\frac{144\xi}{5}>0.
$$

At the positive dynamical eigenvalue $p_+$, eliminating the spin-three coordinate gives

$$
\left[\frac12H_{\mathrm{pair}}
-\frac{\mu}{2(p_++\mu d_c)}hh^{\mathsf T}\right]u=p_+u.
\tag{14}
$$

The perpendicular component $u$ cannot vanish, because the spin-three-only eigenvalue would be $-\mu d_c<0$. The correction in (14) is negative semidefinite, so the Rayleigh quotient gives

$$
0<p_+\le\lambda_+/2.
\tag{15}
$$

If the remaining roots are $-a,-b$ with $a,b>0$, then

$$
e_2=ab-p_+(a+b)\le-B_0
\quad\Longrightarrow\quad
\max(a,b)\ge\frac{B_0}{2p_+}\ge\frac{B_0}{\lambda_+}.
\tag{16}
$$

The corresponding first-order Hamiltonian exponent has real part at least $\sqrt{tB_0/\lambda_+}$.

If the remaining roots are $a\pm ib$, then

$$
e_2=a^2+b^2+2p_+a\le-B_0
\quad\Longrightarrow\quad
-a\ge\frac{B_0}{2p_+}\ge\frac{B_0}{\lambda_+}.
$$

For the square root giving positive real part,

$$
\bigl(\operatorname{Re}\sqrt{-a-ib}\bigr)^2
=\frac{\sqrt{a^2+b^2}-a}{2}\ge-a.
\tag{17}
$$

The same lower bound $\sqrt{tB_0/\lambda_+}$ follows. Repeated negative roots do not affect the eigenvalue estimate; no diagonalizability assumption is needed for this conclusion.

Finally, the determinant of (4) gives

$$
\lambda_+\lambda_-=-\frac{64\tau}{21},\qquad
\frac{B_0}{\lambda_+}=-\frac{\lambda_-}{4}.
\tag{18}
$$

Equations (16)–(18) prove (1), and the radius identity proves (2). The argument is independent of the relative orientation because (10) is present at every orientation.

## Quantum boundary

The common intersection may change dimension, so this proof does not choose a globally smooth vector $Z$ or an unstable eigenframe. It proves the stronger spectral fact needed to start local constructions: at every orientation at least one exact Hamiltonian exponent stays uniformly away from the imaginary axis at the rate (2). Local unstable spectral clusters can be considered directly in the smooth full Hamiltonian matrix, without identifying them with a globally chosen common-intersection line.

All twenty product tangents, the additional Hessian degeneracies, the shear and spin-one blocks, and the full Clifford matrix remain part of the operator. The finite-fiber logarithmic estimates in [comparable quadratic logarithmic bound](comparable-quadratic-log-bound.md) can use an appropriate local expanding factor, but a uniform physical transfer still requires its actual coordinate, covariance, and remainder estimates. Neither the invariant block nor its uniform growth alone is a compact quasimode construction or a global approximate-spectrum exclusion.

This batch adds only the exact common-moment invariant block and the explicit orientation-independent growth bound. The derivation above is the complete new algebraic record; no numerical scan, new script, or certificate rerun was used.
