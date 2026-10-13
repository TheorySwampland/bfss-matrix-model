# Nonlinear confinement with two perpendicular color modes

Date: 2026-10-14. Batch: 033. Status: a new exact invariant subsystem and its positive quartic averaged normal form, pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. The result concerns restricted classical dynamics and does not establish a quantum eigenstate.

Batch 034 continuation: [mixed perpendicular polarization](nonlinear-mixed-polarization.md) gives an exact two-spatial-polarization subsystem with negative averaged quartic coefficient $-16/21$ and orbital Lyapunov instability of the breathing orbit. The positive confinement statement below remains restricted to its stated subsystem; it does not extend to the full bosonic model.

## Result and scope

An exact five-coordinate bosonic subsystem contains both diagonal principal-embedding shears and two of the omitted color-spin-two perpendicular modes. It satisfies the full nonlinear Gauss constraint and every spatial angular-momentum constraint identically. Its leading averaged Hamiltonian is positive:

\[
\boxed{
\begin{aligned}
\mathcal H_4(s,b,p_s,p_b)
={}&\frac14\bigl(|p_s|^2+|p_b|^2\bigr)
+\kappa |s|^4+\frac43|s|^2|b|^2
+\left(2\kappa-\frac43\right)(s\cdot b)^2
+\frac14\left(\kappa-\frac47\right)|b|^4,
\end{aligned}}
\tag{1}
\]

where \(s,b,p_s,p_b\) belong to the Euclidean plane of three-vectors with zero sum, and

\[
\kappa=\frac14+\frac32\langle Q^2\rangle
=0.726602433938426218449561790\ldots.
\tag{2}
\]

This is the same coefficient as in the [shear core](nonlinear-breathing-core.md). The new self coefficient obeys

\[
\kappa-\frac47
=0.155173862509854789878133219\ldots>0.
\tag{3}
\]

Finite-order averaging therefore gives confinement for every prescribed polynomial time inside this exact subsystem, in the weighted neighborhood specified below. This enlarges the shear calculation to genuine nonsymmetry modes. It does not prove full BFSS orbital stability: the subsystem still omits the other spatial directions, noncommuting shear–quadrupole configurations, active color-spin-two modes, and fermions. It provides no conclusion about exact quantum point spectrum.

## Exact subsystem and constraint

Use the Cartesian principal generators

\[
(T_i)_{jk}=-i\epsilon_{ijk},\qquad
[T_i,T_j]=i\epsilon_{ijk}T_k,\qquad
\operatorname{Tr}(T_iT_j)=2\delta_{ij}.
\]

Set

\[
X_i=x_iT_i\quad(i=1,2,3),\qquad
X_4=D=\operatorname{diag}(d_1,d_2,d_3),\quad
\sum_i d_i=0,
\qquad X_5=\cdots=X_9=0.
\tag{4}
\]

The same restrictions apply to velocities. Each \(T_i\) connects the two color coordinates different from \(i\). Consequently \([D,[D,T_i]]=(d_j-d_k)^2T_i\), while \([T_i,[T_i,D]]\) is diagonal. The other double commutators close on the three \(T_i\). Thus (4) is exactly invariant, with potential and kinetic energy

\[
V=\sum_{i<j}x_i^2x_j^2
+\sum_{(i,j,k)\,\mathrm{cyclic}}x_i^2(d_j-d_k)^2,
\qquad
K=\sum_i\dot x_i^2+\frac12|\dot d|^2.
\tag{5}
\]

The canonical momenta are \(p_i=2\dot x_i\) and \(\pi=\dot d\), with \(\sum_i\pi_i=0\). In particular

\[
H=\frac14|p|^2+\frac12|\pi|^2+V.
\]

The constraint statement is nonlinear and exact:

\[
\sum_I[X_I,\dot X_I]
=\sum_i[x_iT_i,\dot x_iT_i]+[D,\dot D]=0.
\]

Also \(L_{IJ}=\operatorname{Tr}(X_I\dot X_J-X_J\dot X_I)=0\) for every \(I,J\): different generators are trace orthogonal, and every \(T_i\) is trace orthogonal to every diagonal matrix. No constraint has been imposed only to first order. Simultaneous permutation of the diagonal axes gives the expected residual discrete identification; projecting these trajectories to the physical zero-angular-momentum quotient preserves every estimate below.

Write \(x_i=q+s_i\), \(\sum_i s_i=0\). Then \(p_q=6\dot q\), \(p_s=2\dot s\), and the exact Lagrangian is

\[
\begin{aligned}
L={}&3\dot q^2+|\dot s|^2+\frac12|\dot d|^2-3q^4
+2q\sum_i s_i^3-\frac14|s|^4\\
&-3q^2|d|^2+6q\sum_i s_i d_i^2
-\frac32|s|^2|d|^2+(s\cdot d)^2.
\end{aligned}
\tag{6}
\]

The identities used here, for zero-sum three-vectors, are

\[
\sum_i s_i(d_j-d_k)^2=-3\sum_i s_id_i^2,
\qquad
\sum_i s_i^2d_i^2
=\frac{|s|^2|d|^2+2(s\cdot d)^2}{6}.
\]

At \(s=d=0\), \(\ddot q=-2q^3\). The new linear equation is \(\ddot d+6q^2d=0\), the perpendicular \(V_2\), \(\lambda=6\) block in the [orbit calculation](high-energy-orbit-stability.md). Its periodic edge solution is \(\dot q\), not a gauge or spatial-rotation tangent: rotations into the fourth spatial direction carry color spin one, whereas \(D\) has color spin two.

## Canonical Floquet coordinate and fast action

First take unit breathing amplitude. Put

\[
q(t)=\operatorname{cn}(\sqrt2t\mid1/2),\qquad
r=\dot q,\qquad r'=-2q^3,\qquad r^2=1-q^4,
\]

and let \(P=2\sqrt2K(1/2)\). A prime in the calculation below means differentiation in this unit-amplitude time. The exact linear Floquet change for each perpendicular component is

\[
\boxed{\quad
d=r b+\frac q2p_b,\qquad
\pi=r'b+r p_b.
\quad}
\tag{7}
\]

Its determinant is \(r^2-qr'/2=1\), including at the zeros of \(r\) and \(q\). Substitution into \(\dot d=\pi\), \(\dot\pi=-6q^2d\) gives

\[
\dot b=\frac12p_b,\qquad \dot p_b=0,
\]

so the reduced quadratic Hamiltonian is \(|p_b|^2/4\), with a positive sign. For amplitude \(a>0\), replace \(q,r,r'\) in (7) by their unit-amplitude functions at \(at\), replace \(q/2\) by \(q/(2a)\), and replace \(r'\) by \(ar'\). The determinant and reduced kinetic coefficient remain the same. The physical leading displacement is then \(D=r(at)\operatorname{diag}(b)\).

This parameter-dependent Floquet frame must be extended canonically in the fast variables; fixing the original fast action while applying (7) would omit its backreaction. Here is an explicit local existence argument. Apply the frame as a map depending on the canonical fast pair \((\theta,I)\). Using the symmetric normal one-form \((\pi\cdot dd-d\cdot d\pi)/2\), its pullback differs from the standard one-form by

\[
\alpha=A_\theta(\theta,I,b,p_b)d\theta
+A_I(\theta,I,b,p_b)dI,
\]

where the coefficients are quadratic in the normal variables. The symplectic forms \(\Omega_u=\Omega_0+u\,d\alpha\), \(0\leq u\leq1\), are nondegenerate in a small neighborhood of the orbit. The flow defined by

\[
\iota_{Y_u}\Omega_u=-\alpha
\]

pulls \(\Omega_1\) back to \(\Omega_0\), since \(d\alpha+\mathcal L_{Y_u}\Omega_u=0\). Composing with this flow gives an exact smooth canonical extension. Its fast-variable correction is quadratic; it leaves the normal linear frame unchanged. Everything is periodic in \(\theta\) and uniform on compact positive-action intervals. The sign of the resulting quadratic normal Hamiltonian is already fixed by the equations following (7).

The frozen-loop calculation below includes this fast-action adjustment explicitly. It also chooses a momentum convention with zero averaged normal one-form: the active coordinates and their configuration derivatives are even in fast time, while \(D\) and its configuration derivatives are odd. Their products with their respective momenta therefore average to zero.

## Periodic cell calculation

Define \(Q\) exactly as in the shear core,

\[
Q=\arcsin\!\left(\frac{\operatorname{sn}(\sqrt2t\mid1/2)}{\sqrt2}\right),
\qquad Q'=q,\qquad \langle Q\rangle=0,
\qquad \chi=\langle Q^2\rangle.
\]

Angle brackets denote the average over \(P\). Let \(R'=Q\), with \(\langle R\rangle=0\), and set

\[
g=-\frac12R-\frac1{12}q^3,
\qquad F=-3g=\frac32R+\frac14q^3.
\tag{8}
\]

Then \(g''=-qr^2\). Finally let \(h\) be the odd, \(P/2\)-periodic solution of

\[
h''+6q^2h=-12qr.
\tag{9}
\]

This specifies a unique solution: the kernel solution \(r\) is antiperiodic over \(P/2\). For a direct construction, set \(v=h/r\) and use

\[
v'=\frac{12g'}{r^2},\qquad v(P/4)=0.
\tag{10}
\]

The quotient extends smoothly at the zeros of \(r\), because \(g'=O(t^3)\) at each turning point after translation. Reflection and half-period symmetry give the parity in (9).

For a zero-sum vector \(u\), write \((u^2)_0=(u_i^2-|u|^2/3)_i\), and similarly \((s b)_0=(s_ib_i-(s\cdot b)/3)_i\). The following frozen periodic loop solves the equations from (6) through second degree in the constant slow configurations \(s,b\):

\[
\begin{aligned}
q_{\rm loop}&=q-\frac16q^3|b|^2+O(3),\\
s_{\rm loop}&=s+3R(s^2)_0+F(b^2)_0+O(3),\\
d_{\rm loop}&=r b-h(s b)_0+O(3).
\end{aligned}
\tag{11}
\]

For example, the equations for the three second-degree corrections are respectively

\[
(\partial_t^2+6q^2)\left(-\frac16q^3|b|^2\right)
=-qr^2|b|^2,
\]

\[
\bigl(3R(s^2)_0+F(b^2)_0\bigr)''
=3q(s^2)_0+3qr^2(b^2)_0,
\]

\[
(\partial_t^2+6q^2)\bigl(-h(s b)_0\bigr)
=12qr(s b)_0.
\]

The total fast action of (11) has no quadratic shift. Indeed its possible quadratic contribution, apart from the common factor \(P/(2\pi)\), is

\[
|b|^2\left\langle-6q^2r^2+(r')^2\right\rangle
=|b|^2\left(-6\langle q^2\rangle+10\langle q^6\rangle\right)=0,
\tag{12}
\]

using \(\langle q^6\rangle=3\langle q^2\rangle/5\). The averaged quadratic and cubic loop Lagrangians also vanish. Consequently the fourth-degree fixed-action energy is minus the fourth-degree averaged loop Lagrangian. Equivalently, the Legendre transform in the fast frequency has no lower-degree action term to mix into this coefficient. At general amplitude the second-degree corrections in (11) acquire a factor \(1/a\), and the fourth-degree averaged energy is independent of \(a\), as is (1).

The only new inverse-operator average needed in (11) has an exact elementary reduction:

\[
\begin{aligned}
\langle qrh\rangle
&=12\left\langle\frac{(g')^2}{r^2}\right\rangle\\
&=12\left\langle
\left(\frac{Q}{2r}+\frac{q^2}{4}\right)^2
\right\rangle
=\frac14+\frac32\chi=\kappa.
\end{aligned}
\tag{13}
\]

The first equality follows from \(g''=-qr^2\), (10), and integration by parts. For the last equality use

\[
\left(\frac qr\right)'=\frac2{r^2}-1,
\qquad
\left\langle\frac{Q^2}{r^2}\right\rangle
=\frac12\chi-\left\langle\frac{Qq^2}{r}\right\rangle,
\qquad \langle q^4\rangle=\frac13.
\]

The boundary terms vanish at each turning point, and all the displayed averaged integrands have removable singularities there.

For completeness, the quartic energy calculation can be organized without solving any further cell equation. Put \(A=|s|^2\), \(B=|b|^2\), \(C=s\cdot b\), and \(E=3\chi/2-1/12\). The contributions to minus the averaged Lagrangian are

| Contribution | Fourth-degree energy |
| --- | --- |
| Bare potential at \(s_{\rm loop}=s,d_{\rm loop}=rb\) | \(A^2/4+AB-2C^2/3\) |
| Breathing correction in (11) | \(-B^2/21\) |
| Shear correction in (11) | \(3\chi A^2/2+(3\chi/8-11/336)B^2+E(2C^2-AB)\) |
| Perpendicular correction in (11) | \(\kappa AB\) |

For the last two rows use

\[
|(s^2)_0|^2=\frac{A^2}{6},\quad
(s^2)_0\cdot(b^2)_0=\frac{2C^2-AB}{6},\quad
|(s b)_0|^2=\frac{AB}{6},
\]

\[
\langle q^4r^2\rangle=\frac2{21},\qquad
\langle QF'\rangle=\frac32\chi-\frac1{12},\qquad
\langle(F')^2\rangle=\frac94\chi-\frac{11}{56},
\]

and (13). Summing the table gives exactly the potential in (1).

The kinetic term in (1) follows from (7) and the shear kinetic term in (6). There is no averaged fourth-degree term linear in a slow momentum. One can see this directly from the even/odd loop convention preceding (8), or from the simultaneous symmetries

\[
d\mapsto-d:\ (b,p_b)\mapsto(-b,-p_b),
\]

\[
\text{time reversal}:\quad
(s,p_s,b,p_b)\mapsto(s,-p_s,-b,p_b).
\]

Every allowed scalar with two slow configurations and one slow momentum is odd under at least one of these symmetries. This also fixes the momentum convention relevant to the displayed pure potential, rather than leaving an unreported quadratic momentum shift.

Two simple invariant slices make the new coefficients concrete. Take \(s=(s_0,s_0,-2s_0)\). With \(b=b_0(1,1,-2)/\sqrt3\), (1) becomes

\[
\frac{p_{s_0}^2}{24}+\frac{p_{b_0}^2}{8}
+36\kappa s_0^4+24\kappa s_0^2b_0^2
+\left(\kappa-\frac47\right)b_0^4.
\tag{14}
\]

With the perpendicular choice \(b=b_0(1,-1,0)\), the mixed coefficient \(24\kappa\) is replaced by exactly \(16\); the other displayed coefficients are unchanged. Thus the sign is not inferred from only one shear–mode orientation.

## Coercivity and finite-order confinement

The positive self coefficient does not depend on floating-point quadrature. Since \(Q^2\geq u^2+u^4/3\) for \(u=\operatorname{sn}(\sqrt2t\mid1/2)/\sqrt2\),

\[
\chi\geq\frac{11}{18}-\frac23\langle q^2\rangle
\geq\frac{11}{18}-\frac2{3\sqrt3},
\]

where Cauchy–Schwarz and \(\langle q^4\rangle=1/3\) give the second inequality. Therefore

\[
\boxed{\quad
\kappa-\frac47\geq\frac{25}{42}-\frac1{\sqrt3}>0.
\quad}
\tag{15}
\]

For the mixed term, \(0\leq C^2\leq AB\) gives

\[
\frac43AB+\left(2\kappa-\frac43\right)C^2
\geq\min\left(\frac43,2\kappa\right)AB\geq0.
\]

Thus \(\mathcal H_4\) is comparable to

\[
\rho^4:=|p_s|^2+|p_b|^2+(|s|^2+|b|^2)^2.
\tag{16}
\]

Here is the finite-order step needed to turn the coefficient into a dynamical statement. On a compact positive-action interval assign weight one to \(s,b\) and weight two to \(p_s,p_b\). The exact symplectic Floquet extension removes the quadratic angle dependence. The remaining cubic configuration terms have zero fast average; their periodic primitives remove them, including their momentum and action backreaction. Equation (11) is the associated second-degree periodic cell correction, and (1) is the resulting averaged fourth-degree term. The parity convention above removes any averaged linear-momentum term at that degree.

After this initial step the Hamiltonian is

\[
h(J)+\mathcal H_4+O_w(5),
\qquad
h(J)=3(J/\gamma)^{4/3},\quad
\gamma=4\sqrt2K(1/2)/\pi.
\]

At degree \(d\geq4\), solve the scalar homological equation

\[
\omega(J)\partial_\theta G_d
=-(F_d-\langle F_d\rangle),\qquad \langle G_d\rangle=0.
\]

The frequency is bounded away from zero. The slow Poisson bracket of degrees \(d,e\) has degree \(d+e-3\), and the fast bracket has degree \(d+e\). Hence after the quartic step every further correction starts at a strictly higher degree, just as in the shear core. For every finite \(N\), this gives

\[
H_N=h(\mathcal J)+\mathcal H_4
+\sum_{d=5}^{N-1}Z_d(\mathcal J,s,b,p_s,p_b)
+\mathcal R_N,
\]

where the \(Z_d\) are angle independent and

\[
|\mathcal R_N|+|\partial_\theta\mathcal R_N|
\leq C_N\rho^N.
\tag{17}
\]

The construction uses finitely many smooth canonical maps, so no convergence of an infinite normal form is required. Every map acts inside the exactly constrained subsystem (4).

Fix \(M>0\) and choose \(N>M+4\). For initial data with

\[
|s|+|b|=O(\varepsilon),\qquad
|p_s|+|p_b|=O(\varepsilon^2),
\tag{18}
\]

coercivity gives \(c\rho^4\leq H_N-h(\mathcal J)\leq C\rho^4\) in a sufficiently small neighborhood. Under the bootstrap \(\rho\leq L\varepsilon\), (17) gives

\[
|\mathcal J(t)-\mathcal J(0)|
\leq C_N L^N\varepsilon^{N-M}=o(\varepsilon^4)
\quad (|t|\leq\varepsilon^{-M}).
\]

Conservation of \(H_N\) then bounds \(\rho(t)^4\) by its initial \(O(\varepsilon^4)\) size plus \(o(\varepsilon^4)\), closing the bootstrap with fixed sufficiently large \(L\). All estimates hold uniformly on the chosen positive-action interval, with constants and smallness threshold allowed to depend on \(M\). This proves every-prescribed-polynomial-time confinement in the five-coordinate subsystem.

Condition (18) is a statement in the canonical slow Floquet coordinates, including their quadratic normal-form shifts. In the original variables \(D\) and \(\dot D\) are both generally \(O(\varepsilon)\), because the periodic mode itself has a fast velocity. The original breathing action differs from the modified fast action by \(O(\varepsilon^2)\); replacing this by the shear-only \(O(\varepsilon^3)\) bound would miss the Floquet backreaction. Distance is controlled relative to the breathing family with its fast phase free, not relative to a prescribed phase over arbitrarily long times.

## Numerical value and remaining direction

Only the displayed decimal values require quadrature. They can be reproduced with

```sh
uv run --with mpmath python - <<'PY'
import mpmath as m
m.mp.dps = 45
K = m.ellipk(m.mpf('0.5'))
Q2 = lambda u: m.asin(m.ellipfun('sn', u, m.mpf('0.5')) / m.sqrt(2))**2
chi = m.quad(Q2, [0, K, 2*K, 3*K, 4*K]) / (4*K)
kappa = m.mpf(1)/4 + m.mpf(3)/2 * chi
for name, value in [('kappa', kappa), ('new_self', kappa-m.mpf(4)/7),
                    ('parallel_mixed', 24*kappa), ('perpendicular_mixed', 16)]:
    print(name, m.nstr(value, 35))
PY
```

The resulting parallel mixed coefficient is \(17.438458414522229242789482962\ldots\). These decimals are not interval enclosures; the signs and coefficient identities above are analytic.

The two perpendicular \(\lambda=6\) Jordan directions therefore furnish another positive nonlinear confined core, rather than a forced escape mechanism. The next uncomputed classical coupling is outside (4), for example a noncommuting shear–quadrupole pair or an active color-spin-two block. Positivity of (1) does not determine that larger normal form.
