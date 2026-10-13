# Nonlinear escape through two perpendicular polarizations

Date: 2026-10-14. Batch: 034. Status: an exact constrained invariant subsystem, an analytic negative averaged quartic coefficient, and a local classical instability argument; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. This result concerns the bosonic principal SU(3) breathing orbit. It does not establish absence of quantum eigenstates or a quantum decay rate.

Batch 035 continuation: [valley turnaround](nonlinear-valley-turnaround.md) proves that every nonaxial outward excursion in this exact subsystem turns in finite time and returns through the central region. Local orbital instability below does not imply one-way valley escape. Successive excursion heights are not bounded uniformly by that argument.

## Result

Two perpendicular color-spin-two polarizations give a negative quartic direction that is absent when only one perpendicular spatial direction is retained. In Cartesian principal generators, set

\[
D=\operatorname{diag}(1,-1,0),\qquad
E=\frac1{\sqrt3}\operatorname{diag}(1,1,-2).
\]

Then the ansatz

\[
X_i=xT_i\quad(i=1,2,3),\qquad
X_4=dD,\quad X_5=dE,\quad X_6=\cdots=X_9=0
\tag{1}
\]

is exactly invariant and satisfies the full Gauss constraint and every zero-angular-momentum constraint identically. Its Hamiltonian is

\[
H=\frac{p_x^2}{12}+\frac{\pi_d^2}{8}+3x^4+12x^2d^2.
\tag{2}
\]

Near its unit-amplitude breathing orbit, a canonical Floquet and averaging coordinate gives

\[
\boxed{\qquad
H=h(J)+\frac{p^2}{16}-\frac{16}{21}b^4+O_w(5),
\qquad w(b)=1,\quad w(p)=2.
\qquad}
\tag{3}
\]

Here \(h(J)=3(J/\gamma)^{4/3}\), with \(\gamma=4\sqrt2K(1/2)/\pi\), is the breathing energy as a function of its action. The negative coefficient is exact, includes the fast-action adjustment, and requires no numerical sign test. An outward invariant cone for the exact transformed vector field proves that initial data with \(b=\varepsilon\), \(p=O(\varepsilon^2)\) can reach a fixed sufficiently small \(b=\delta>0\) in time \(\Theta(\varepsilon^{-1})\). Thus the principal SU(3) breathing family is locally orbitally unstable within an exact bosonic subsystem, even after the stated constraints and symmetry identifications.

This qualifies the positive result in the [one-direction perpendicular extension](nonlinear-perpendicular-extension.md): positivity there is correct within its exact subsystem but does not survive the additional perpendicular spatial polarization in (1). The positive shear response cancels between the two profiles in (1), leaving a negative radial backreaction.

## Exact invariant subsystem and constraint

Use

\[
(T_i)_{jk}=-i\epsilon_{ijk},\qquad
[T_i,T_j]=i\epsilon_{ijk}T_k,\qquad
\operatorname{Tr}(T_iT_j)=2\delta_{ij}.
\]

The profile identities are

\[
[D,E]=0,\qquad
\operatorname{Tr}D^2=\operatorname{Tr}E^2=2,
\qquad D^2+E^2=\frac43\mathbf1,
\]

\[
[D,[D,T_i]]+[E,[E,T_i]]=4T_i,
\qquad
\sum_i[T_i,[T_i,D]]=6D,
\qquad
\sum_i[T_i,[T_i,E]]=6E.
\tag{4}
\]

Consequently the complete BFSS bosonic equations restrict exactly to

\[
\ddot x=-2x^3-4xd^2,\qquad
\ddot d=-6x^2d.
\tag{5}
\]

There is no discarded source in another color or spatial direction. The kinetic energy is \(3\dot x^2+2\dot d^2\), so \(p_x=6\dot x\), \(\pi_d=4\dot d\), giving (2).

Each individual commutator \([X_I,\dot X_I]\) vanishes in (1), hence Gauss holds identically. Trace orthogonality gives the angular momenta between active directions, and between active and perpendicular directions, equal to zero. The remaining possibly nonzero one is

\[
L_{45}=\operatorname{Tr}(dD\,\dot dE-dE\,\dot dD)=0.
\]

These statements hold for every \(x,d,\dot x,\dot d\), not only for an approximate periodic loop or to first order. Color spin two in the perpendicular directions is orthogonal to the color-spin-one spatial rotation tangents. The perturbation is therefore a genuine physical transverse direction.

## Full perpendicular configuration quartic

The same calculation gives a useful invariant formula for all thirty perpendicular \(V_2\) configuration amplitudes. This is the pure-perpendicular part of the averaged quartic, with the shear configuration and slow momenta set to zero; it is not a calculation of every mixed term involving every physical BFSS mode.

Let \(b_a\), \(a=4,\ldots,9\), be arbitrary real symmetric traceless \(3\times3\) matrices, and define

\[
\mathcal B=\sum_a\operatorname{Tr}b_a^2,\qquad
C=\sum_a b_a^2,\qquad C_0=C-\frac{\mathcal B}{3}\mathbf1,
\]

\[
\mathcal C=\sum_{a<c}\|[b_a,b_c]\|_F^2,
\qquad
\eta=\frac32\kappa-\frac47,
\qquad
\kappa=\frac14+\frac32\langle Q^2\rangle.
\tag{6}
\]

Here the functions \(q,r,Q,R,F\) below have the normalization of the preceding [perpendicular calculation](nonlinear-perpendicular-extension.md):

\[
q(t)=\operatorname{cn}(\sqrt2t\mid1/2),\quad
r=\dot q,\quad r'=-2q^3,\quad r^2=1-q^4,
\]

\[
Q'=q,\quad\langle Q\rangle=0,\qquad
R'=Q,\quad\langle R\rangle=0,\qquad
F=\frac32R+\frac14q^3.
\]

Then the result is

\[
\boxed{\qquad
V_{4,\perp}(b)
=\eta\operatorname{Tr}C_0^2
-\frac{\mathcal B^2}{21}
+\frac27\mathcal C.
\qquad}
\tag{7}
\]

The negative direction is already present among commuting profiles: noncommuting quadrupoles are not required.

To derive (7), use the exact larger invariant ansatz

\[
X_i=A_{ij}T_j\quad(i=1,2,3),\qquad
X_a=B_a=B_a^{\mathsf T},\quad\operatorname{Tr}B_a=0
\quad(a=4,\ldots,9),
\tag{8}
\]

where \(A\) is real and need not be symmetric. Invariance follows from the color grading: a commutator of two spin-one matrices has spin one, a commutator of spin one and a real symmetric spin-two matrix has spin two, and a commutator of two such spin-two matrices has spin one. The potential coupling the two sets is exactly

\[
V_{AB}=\sum_a\operatorname{tr}\!\left[
A^{\mathsf T}A\left(2\operatorname{Tr}B_a^2\,\mathbf1-3B_a^2\right)
\right],
\qquad
V_{BB}=-\frac12\sum_{a<c}\operatorname{Tr}[B_a,B_c]^2.
\tag{9}
\]

In particular, writing \(A=x\mathbf1+S\) with \(S\) symmetric traceless, the terms needed for the second-order cell are

\[
V_{AB}=3x^2\sum_a\operatorname{Tr}B_a^2
-6x\operatorname{tr}\!\left(S\sum_a B_a^2\right)
+O(S^2B^2).
\]

With constant \(b_a\) and zero shear configuration, the periodic loop through second degree is

\[
A_{\mathrm{loop}}=
\left(q-\frac16q^3\mathcal B\right)\mathbf1+FC_0,
\qquad
B_{a,\mathrm{loop}}=rb_a.
\tag{10}
\]

The radial and shear cell equations are

\[
(\partial_t^2+6q^2)\left(-\frac16q^3\mathcal B\right)
=-qr^2\mathcal B,
\qquad
F''=3qr^2.
\]

The loop (10), with its tangent velocities, satisfies the actual constraints exactly for every collection \(b_a\): \(A_{\mathrm{loop}}\) and its velocity are commuting polynomials in \(C_0\); each \(B_a\) and its velocity are proportional; the perpendicular angular momenta vanish by cyclicity of trace; and mixed active-perpendicular traces vanish. Thus (7) is evaluated on a constrained periodic family, rather than on profiles violating a quadratic momentum constraint.

The three quartic contributions to minus the averaged loop Lagrangian are

| Source | Contribution |
| --- | --- |
| Induced shear \(FC_0\) | \(\langle(F')^2\rangle\operatorname{Tr}C_0^2\) |
| Induced breathing correction | \(-\mathcal B^2/21\) |
| Direct perpendicular commutator potential | \(\langle r^4\rangle\mathcal C/2\) |

They give (7), since

\[
\langle(F')^2\rangle
=\frac94\langle Q^2\rangle-\frac{11}{56}
=\eta,
\qquad
\langle r^4\rangle=\frac47.
\]

For example, \(F'=3Q/2+3q^2r/4\), \(\langle Qq^2r\rangle=-1/9\), and \(\langle q^4r^2\rangle=2/21\) establish the first identity directly. The fast-action cancellation justifying the fixed-action interpretation is proved for the decisive scalar slice below; for (10) the identical cancellation has \(4b^2\) replaced by \(\mathcal B\). The induced shear has zero trace and contributes no quadratic action. Even/odd fast-time parity makes the averaged slow one-form of these loops zero, so this configuration potential does not hide an averaged momentum translation.

For one perpendicular profile, the traceless \(3\times3\) identity gives \(\operatorname{Tr}C_0^2=\mathcal B^2/6\), while \(\mathcal C=0\). Equation (7) then becomes \((\kappa-4/7)\mathcal B^2/4>0\), agreeing with the preceding restricted calculation. For \(b_4=bD\), \(b_5=bE\), the identities (4) instead give

\[
C_0=0,\qquad\mathcal C=0,\qquad\mathcal B=4b^2,
\qquad V_{4,\perp}=-\frac{16}{21}b^4.
\tag{11}
\]

There is an open negative region within the commuting polarization family. In a common diagonal basis, write \(b_a=u_a e_1+v_a e_2\), with \(e_1=D/\sqrt2\), \(e_2=E/\sqrt2\), and let

\[
G=\begin{pmatrix}\sum_a u_a^2&\sum_a u_av_a\\
\sum_a u_av_a&\sum_a v_a^2\end{pmatrix}.
\]

If \(g_+\geq g_-\geq0\) are its eigenvalues, then

\[
V_{4,\perp}
=\frac{\eta}{6}(g_+-g_-)^2-\frac1{21}(g_++g_-)^2.
\tag{12}
\]

This is negative precisely when

\[
\left(\frac{g_+-g_-}{g_++g_-}\right)^2
<\frac4{21\kappa-8},
\qquad g_++g_->0.
\]

Equal independent Cartan polarizations have \(g_+=g_->0\) and maximize the cancellation of the positive induced shear at fixed total size.

## Floquet coordinate and fixed-action coefficient

For the exact scalar subsystem (2), first set the breathing amplitude to one. Its perpendicular linear equation is \(\ddot d+6q^2d=0\). The canonical periodic Floquet frame is

\[
d=rb+\frac q8p,\qquad
\pi_d=4r'b+rp.
\tag{13}
\]

The determinant is \(r^2-qr'/2=1\), including the zeros of \(q\) and \(r\). Its exact linear equations are

\[
\dot b=\frac18p,\qquad\dot p=0,
\]

so the quadratic slow Hamiltonian is \(p^2/16\). At amplitude \(a\), evaluate the unit functions at \(at\), replace \(q/8\) by \(q/(8a)\), and replace \(4r'\) by \(4ar'\). The kinetic coefficient is unchanged. As in the preceding perpendicular calculation, this action-dependent linear frame must be extended canonically in the fast pair. Such a smooth periodic symplectic extension exists on a compact positive-action interval; freezing the original breathing action would miss its quadratic correction.

The necessary fixed-action calculation can be made directly. Temporarily write \(M=4\) for the transverse kinetic mass, so

\[
L=3\dot x^2+\frac M2\dot d^2-3x^4-3Mx^2d^2.
\]

At zero slow momentum the periodic cell is

\[
x=q+z b^2+O(b^4),\qquad d=rb+O(b^3),
\qquad z=-\frac M6q^3.
\tag{14}
\]

Indeed \((\partial_t^2+6q^2)z=-Mqr^2\). Contributions from unspecified higher-order corrections in (14) vanish from the averaged quartic by stationarity of the lower-order cell equations.

Let \(P=2\sqrt2K(1/2)\), \(\omega=2\pi/P\). The fast action of a periodic loop is

\[
J_{\mathrm{loop}}=\frac1\omega
\left\langle6\dot x^2+M\dot d^2\right\rangle.
\]

Its quadratic change in (14) is exactly zero:

\[
\frac{Mb^2}{\omega}
\left\langle-6q^2r^2+(r')^2\right\rangle
=\frac{Mb^2}{\omega}
\left(-6\langle q^2\rangle+10\langle q^6\rangle\right)=0.
\tag{15}
\]

Here \(\langle q^6\rangle=3\langle q^2\rangle/5\). The averaged quadratic loop Lagrangian also vanishes for every positive breathing amplitude. Consequently the Legendre transform from fast frequency to fixed fast action contributes no square of a lower-order action shift at quartic degree: the fixed-action quartic energy is minus the averaged quartic loop Lagrangian.

Its calculation is elementary:

\[
\begin{aligned}
\langle L_4\rangle
&=b^4\left\langle3(z')^2-18q^2z^2-6Mqr^2z\right\rangle\\
&=-3Mb^4\langle qr^2z\rangle\\
&=\frac{M^2b^4}{2}\langle q^4r^2\rangle
=\frac{M^2}{21}b^4.
\end{aligned}
\tag{16}
\]

The second line uses the cell equation and integration by parts. The moment recurrence

\[
\langle q^{n+4}\rangle=\frac{n+1}{n+3}\langle q^n\rangle
\]

follows from averaging \((q^{n+1}r)'\); hence \(\langle q^4\rangle=1/3\), \(\langle q^8\rangle=5/21\), and \(\langle q^4r^2\rangle=2/21\). Setting \(M=4\) proves (3). At amplitude \(a\), replace \(z\) by \(z/a\); (16), and therefore the quartic coefficient, remains unchanged.

For completeness, the symmetry \(d\mapsto-d\) acts as \((b,p)\mapsto(-b,-p)\). It forbids an averaged \(b^2p\) term. Time reversal acts as \((b,p)\mapsto(-b,p)\) with reversed fast phase, and the averaged loop one-form is zero. Together with the exact linear Floquet reduction, these observations fix the displayed momentum convention. After eliminating the bounded periodic angle dependence at weighted degree four, the exact local Hamiltonian has (3), with a smooth remainder and the corresponding weighted derivative bounds. The fast frequency is bounded away from zero on a compact positive-action interval, so this finite averaging step has no small denominator.

## Exact local escape from the averaged saddle

The following argument uses the exact transformed Hamiltonian (3), including its remainder. It is not an inference from the truncated equations alone.

Work on a compact interval of positive \(J\). On any cone \(0<b\leq\delta\), \(|p|\leq Cb^2\), the smooth weighted remainder gives uniformly in fast phase

\[
\dot b=\frac18p+O(b^3),\qquad
\dot p=\frac{64}{21}b^3+O(b^4),\qquad
\dot J=O(b^5).
\tag{17}
\]

Choose constants

\[
0<\alpha<\frac{16}{\sqrt{21}}<\beta.
\]

On the boundary \(p=cb^2\),

\[
\frac d{dt}(p-cb^2)
=\left(\frac{64}{21}-\frac{c^2}{4}\right)b^3+O(b^4).
\tag{18}
\]

For sufficiently small fixed \(\delta\), the vector field points into

\[
\mathcal K=\{0<b<\delta,\quad\alpha b^2<p<\beta b^2\}
\tag{19}
\]

at both momentum boundaries: (18) is positive for \(c=\alpha\) and negative for \(c=\beta\). Shrinking \(\delta\) if needed, there are constants \(0<c_1<c_2\) such that inside this cone

\[
c_1b^2\leq\dot b\leq c_2b^2.
\tag{20}
\]

The fast action stays in its compact interval up to exit. Indeed (17) and (20) imply

\[
|J(t)-J(0)|\leq C\int_{\varepsilon}^{b(t)}u^3\,du
\leq C\delta^4.
\tag{21}
\]

Choose the initial action in the interior and then choose \(\delta\) so this bound fits inside the interval. No other boundary can terminate the cone argument. Initial data with \(b(0)=\varepsilon\) and \(p(0)=c\varepsilon^2\), \(\alpha<c<\beta\), therefore reach \(b=\delta\), and their first exit time obeys

\[
\frac1{c_2}\left(\frac1\varepsilon-\frac1\delta\right)
\leq t_{\mathrm{exit}}
\leq
\frac1{c_1}\left(\frac1\varepsilon-\frac1\delta\right).
\tag{22}
\]

This proves \(t_{\mathrm{exit}}=\Theta(\varepsilon^{-1})\) for fixed \(\delta\). The leading separatrix of the quartic truncation has

\[
p=\frac{16}{\sqrt{21}}b^2,\qquad
\dot b=\frac2{\sqrt{21}}b^2,\qquad
t_{\mathrm{exit}}^{(4)}
=\frac{\sqrt{21}}2\left(\frac1\varepsilon-\frac1\delta\right).
\tag{23}
\]

Equation (23) is a leading normal-form prediction; the rigorous assertion is the two-sided estimate (22). These initial data can also be put on the exact breathing energy surface by adjusting \(J(0)\) via the implicit-function theorem, since \(h'(J)>0\). Choosing the middle slope in (23) makes the quartic slow energy zero, so only the higher-order energy error needs adjustment.

The canonical Floquet frame and its inverse are uniformly bounded over a period. Since \(r\) and \(r'\) never vanish simultaneously, an exit with \(b=\delta\), \(p=O(\delta^2)\) has perpendicular phase-space displacement bounded below by a positive constant times \(\delta\). This displacement cannot be absorbed by a time shift, an amplitude change, a gauge transformation, or a spatial rotation: its linear profile is perpendicular color spin two, whereas the corresponding symmetry tangents have the different color/spatial types identified above. The initial displacement tends to zero with \(\varepsilon\), and the escape therefore proves Lyapunov orbital instability on the constrained quotient as well.

This is exit from a fixed small neighborhood of the breathing family. It does not prove unbounded separation, scattering into a BFSS valley, an escape rate for typical initial data, or any quantum statement.

## New numerical calculation

The analytic profile identities, cell equation, and negative sign were also checked with new `uv run --with sympy` calculations. A separate new integration of the exact equations (5) used DOP853 with relative tolerance \(2\times10^{-12}\), absolute tolerance \(2\times10^{-14}\), and maximum step \(0.22\). It is a floating-point illustration, not a certified numerical theorem.

For \(c=16/\sqrt{21}\), the physical initial data were

\[
x(0)=1-\frac23\varepsilon^2,\quad \dot x(0)=0,
\quad d(0)=\frac c8\varepsilon^2,\quad \dot d(0)=-2\varepsilon.
\tag{24}
\]

These satisfy all constraints exactly and approximate the outgoing normal-form cone. They were not adjusted to a common exact energy. At each positive maximum of \(x\), the diagnostic Floquet coordinates were

\[
b_{\mathrm{diag}}=-\frac{\dot d}{2x},\qquad
p_{\mathrm{diag}}=8xd.
\]

These diagnostics retain only the leading Floquet frame; they are not the complete nonlinear canonical coordinate. The first sampled maximum with \(b_{\mathrm{diag}}\geq0.035\) gave:

| Initial \(\varepsilon\) | Sampled exit time | \(b_{\mathrm{diag}}\) at exit | \(\varepsilon t_{\mathrm{exit}}\) | Maximum relative energy drift |
| --- | --- | --- | --- | --- |
| 0.008 | 225.4969335 | 0.03759716 | 1.80397547 | \(9.69\times10^{-12}\) |
| 0.004 | 508.6791522 | 0.03570451 | 2.03471661 | \(3.32\times10^{-11}\) |
| 0.002 | 1080.2876998 | 0.03504129 | 2.16057540 | \(1.43\times10^{-10}\) |
| 0.001 | 2228.7489070 | 0.03661732 | 2.22874891 | \(4.79\times10^{-10}\) |

The ratios \(p_{\mathrm{diag}}/b_{\mathrm{diag}}^2\) at these exits lie between 3.4978 and 3.4989, near the leading value \(16/\sqrt{21}=3.491486\ldots\). Sampling only at maxima accounts for part of the exit-time discrepancy. A separate periodic-loop quadrature gave \((\langle H\rangle-h(J_{\mathrm{loop}}))/b^4=-0.7622948,-0.7620781,-0.7619481,-0.7619292\) at \(b=0.03,0.02,0.01,0.0075\), respectively, approaching the exact \(-16/21=-0.7619047619\ldots\).

The integration is reproducible without writing another file:

```sh
uv run --with scipy --with numpy python - <<'PY'
import numpy as np
from scipy.integrate import solve_ivp

c = 16 / np.sqrt(21)
delta = 0.035

def rhs(t, y):
    x, v, d, w = y
    return [v, -2*x**3 - 4*x*d*d, w, -6*x*x*d]

def maximum(t, y):
    return y[1]

maximum.direction = -1

def energy(y):
    x, v, d, w = y
    return 3*v*v + 2*w*w + 3*x**4 + 12*x*x*d*d

for eps in [0.008, 0.004, 0.002, 0.001]:
    initial = [1 - 2*eps**2/3, 0, c*eps**2/8, -2*eps]
    end = np.sqrt(21)/2 * (1/eps - 1/(1.2*delta))
    sol = solve_ivp(
        rhs, [0, end], initial, method='DOP853',
        rtol=2e-12, atol=2e-14, max_step=0.22, events=maximum,
    )
    for t, (x, v, d, w) in zip(sol.t_events[0], sol.y_events[0]):
        if x <= 0:
            continue
        b, p = -w/(2*x), 8*x*d
        if b >= delta:
            energies = np.array([energy(y) for y in sol.y.T])
            drift = np.max(np.abs(energies/energies[0] - 1))
            print(eps, t, b, p/b**2, eps*t, drift)
            break
PY
```

## Research consequence and boundary

The mechanism is a collective perpendicular polarization: one perpendicular spatial direction produces a positive anisotropic shear response, whereas two commuting Cartan profiles with isotropic total square cancel that response. The surviving negative breathing correction gives an actual classical escape channel. A calculation restricted to one perpendicular spatial direction cannot detect it, even if that direction includes both diagonal color quadrupoles.

This result rules out promoting the preceding restricted quartic positivity to classical orbital stability of the principal SU(3) breathing orbit. It leaves open the behavior of other trapped trajectories and every exact quantum point-spectrum question. It also leaves the established [finite-time core quasimode construction](polynomial-time-core-quasimode.md) intact: that construction uses linear-flow bounds and explicit Hermite error control through \(T=h^{-\epsilon}\), \(\epsilon<1/8\), rather than a nonlinear stability premise. The specially weighted classical data \(p=O(b^2)\) used here must not be identified automatically with an unsqueezed Gaussian packet. No quantum decay law follows from this local classical cone argument.
