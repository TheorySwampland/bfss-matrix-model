# Nested return and unbounded classical excursion

Date: 2026-10-14. Batch: 037. Status: a deterministic construction from the exact return-map estimates, with a full continuous-curve extraction argument; pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. This note addresses the phase-selection gap left by the [return-map calculation](mixed-polarization-return-map.md). No numerical trajectory scan is used.

## Result

Fix \(E>0\) in the exact constrained system

\[
\ddot q=-2q^3-4qd^2,\qquad
\ddot d=-6q^2d,
\qquad
E=3\dot q^2+2\dot d^2+3q^4+12q^2d^2.
\tag{1}
\]

**Theorem.** There are nonaxial exact solutions with infinitely many central returns whose transverse section actions decrease geometrically. Their successive positive and negative excursion heights increase geometrically. In particular,

\[
\limsup_{t\to\infty}d(t)=+\infty,\qquad
\liminf_{t\to\infty}d(t)=-\infty,
\]

while \(d(t)=0\) at an infinite sequence of times tending to infinity.

The initial point can be selected on a fixed sufficiently small positive-action circle in a fixed central Poincare section. Thus the construction does not obtain an infinite orbit by letting its initial action tend to zero as the requested number of returns increases. A single nonzero initial condition realizes all the selected returns.

Only the uniform continuous estimates from the preceding return-map calculation are needed. A phase error large modulo \(2\pi\) is compatible with this construction because the same exact phase also determines the next inverse-square action up to a relatively small error. Selecting a phase crossing automatically produces another thin curve in action; this closes the iteration.

This is unbounded returning classical motion, not one-way valley scattering. It is consistent with the [turnaround theorem](nonlinear-valley-turnaround.md). It does not prove that the previously constructed local unstable branch of the breathing orbit enters this selected set, and it has no quantum point-spectrum implication by itself.

## Fixed central section

Use canonical momenta

\[
p=6\dot q,\qquad \pi=4\dot d,
\qquad
H=\frac{p^2}{12}+\frac{\pi^2}{8}+3q^4+12q^2d^2.
\]

On the energy surface, take

\[
\Sigma_E^+=\left\{d=0,\quad
\pi=\sqrt{8(E-p^2/12-3q^4)}>0\right\}.
\tag{2}
\]

Its symplectic form is \(dq\wedge dp\). Remove the point \((q,p)=(0,0)\), whose trajectory is the free axis and has no return. Every other sufficiently small section point returns to \(d=0\) with \(\pi<0\), in finite time, by the turnaround theorem. Apply the symmetry

\[
(q,p,d,\pi)\mapsto(q,p,-d,-\pi)
\]

only to identify that arrival section with \(\Sigma_E^+\). The resulting exact first-return map \(\mathscr P\) is smooth and symplectic on the punctured section. In the actual physical trajectory the excursions alternate in sign; this reflection is a coordinate identification, not a resetting of the orbit.

There is no loss of transversality at a finite return: \(d=\dot d=0\) would imply \(d\equiv0\), contrary to the initial \(\pi>0\). Similarly, \((q,p)\) never becomes \((0,0)\) on a nonaxial trajectory. Thus every finite iterate used below is well defined.

To fix the action and angle without moving matching sections, put

\[
v=\sqrt{E/2},\quad c=\cos(\pi/8),\quad s=\sin(\pi/8),
\quad k=\sqrt{24/\pi},
\]

\[
c_e=\Gamma(3/4)(v/2)^{1/4},\qquad
c_o=\Gamma(5/4)(2/v)^{1/4}.
\]

Define the incoming Weber quadratures directly from the central section:

\[
\begin{pmatrix}Q\\P\end{pmatrix}
=\begin{pmatrix}c&-s\\-s&c\end{pmatrix}
\begin{pmatrix}kc_e q\\kc_o p/6\end{pmatrix},
\qquad
\begin{pmatrix}U\\V\end{pmatrix}
=\frac1{\sqrt2}
\begin{pmatrix}1&1\\-1&1\end{pmatrix}
\begin{pmatrix}Q\\P\end{pmatrix}.
\tag{3}
\]

This is an exact linear canonical coordinate change. Indeed

\[
(c^2-s^2)\frac{k^2c_ec_o}{6}=1,
\]

using \(\Gamma(3/4)\Gamma(5/4)=\pi\sqrt2/4\). The second matrix in (3) also has determinant one. Set

\[
J=\frac{U^2+V^2}{2},\qquad
\phi=\arg(U+iV).
\tag{4}
\]

Thus \(J>0\) is an actual fixed-section coordinate; it is not the approximately conserved valley action evaluated on a changing section. The small-action central estimates identify the latter with (4) up to relative \(O(J^{2/5})\), uniformly in phase.

The constants and determinant in (3), and the arc endpoint values used below, were checked in one new `uv run --with sympy` calculation. The argument does not rely on their decimal evaluation.

## Exact map estimates in inverse-square action

Let

\[
f(\phi)=3+2\sqrt2\cos(2\phi),\qquad
C_E=\frac{4\sqrt2}{3}E^{3/2}.
\]

The preceding central and outer calculations, transferred to the fixed coordinates (3)–(4), give

\[
J'=Jf(\phi)+O(J^{7/5}).
\tag{5}
\]

For a continuous angle lift of the exact return map,

\[
\widetilde\phi'
=F(\phi)-\frac{C_E}{[Jf(\phi)]^2}
+O(J^{-8/5}),
\tag{6}
\]

where \(F\) is the bounded central Weber angle lift on any fixed proper arc. All errors here are uniform on such an arc. The transfer from matching coordinates introduces only the same error orders: the incoming and outgoing amplitudes differ relatively by \(O(J^{2/5})\), while the derivative of the large leading phase with respect to action has size \(O(J^{-3})\).

Because (5) implies \(J'/J\asymp1\), replacing \(Jf(\phi)\) by the exact \(J'\) in (6) changes the phase by \(O(J^{-8/5})\). Therefore define

\[
x=\frac{C_E}{J^2},\qquad x'=\frac{C_E}{(J')^2},
\qquad g(\phi)=f(\phi)^{-2}.
\tag{7}
\]

There are constants \(K,X_*\) such that the exact map satisfies

\[
\boxed{\qquad
|x'-xg(\phi)|\leq Kx^{4/5},\qquad
|\widetilde\phi'+x'|\leq K(x')^{4/5}
\qquad}
\tag{8}
\]

for \(x\geq X_*\) on the selected arc. The bounded \(F\) is absorbed into the second bound. A lift with these estimates is obtained from the continuous oscillator angle along the exact flow; it is not chosen independently for different points or returns.

Equation (8) keeps the exact output \(x'\) in the phase relation. Although its phase error is large on the circle, it is \(o(x')\). This is the property used below. No step replaces the exact phase modulo \(2\pi\) by its leading approximation.

Choose the fixed closed phase arc

\[
A=[a,b]=[5\pi/12,\pi/2].
\tag{9}
\]

On this arc,

\[
0<3-2\sqrt2\leq f(\phi)\leq3-\sqrt6<\frac35,
\]

\[
g(a)=(3-\sqrt6)^{-2}>1,\qquad
g(b)=(3-2\sqrt2)^{-2}>g(a).
\tag{10}
\]

By increasing \(X_*\), (5) therefore gives the exact contraction

\[
0<J'\leq\rho J,\qquad \rho=\frac35,
\quad\text{whenever }\phi\in A,
\tag{11}
\]

and the image remains in the small-action domain. The strict numerical margin is \(3/5-(3-\sqrt6)=\sqrt6-12/5>0\).

## Thin-curve extraction lemma

The following elementary lemma is the deterministic selection step. It uses neither derivative bounds nor area preservation.

**Lemma.** Suppose a continuous map on \(x\geq X_*\), \(\phi\in A=[a,b]\) has an angle lift and satisfies (8), with continuous \(g\), \(\min_Ag>1\), and \(g(b)>g(a)\). There are constants \(B,X_0\) and \(\lambda>1\) such that the following holds. If a continuous curve \(\gamma:[0,1]\to\mathbb R\times A\) satisfies

\[
|x(\gamma(t))-X|\leq BX^{4/5},\qquad
\phi(\gamma(0))=a,\quad\phi(\gamma(1))=b,
\quad X\geq X_0,
\tag{12}
\]

then some nonempty closed parameter subinterval has an image, possibly with its parameter reversed, satisfying (12) with a new center \(X_+\geq\lambda X\). The same constants \(B,X_0,\lambda\) work at every step. The input curve may fold arbitrarily in either coordinate.

**Proof.** First choose \(B\) large enough for the output-width estimate below; then choose the single lower threshold \(X_0\). For any curve (12), the first estimate in (8) gives uniformly along it

\[
x'=Xg(\phi)+O_B(X^{4/5}).
\tag{13}
\]

The second estimate gives

\[
\widetilde\phi'=-Xg(\phi)+O_B(X^{4/5}).
\]

In particular, at the two endpoints,

\[
\widetilde\phi'(0)-\widetilde\phi'(1)
=X[g(b)-g(a)]+O_B(X^{4/5}).
\tag{14}
\]

The leading difference is of order \(X\), uniformly over all curves with the permitted transverse width. It eventually exceeds several full turns. This is why folds in the interior do not invalidate the argument: only the two prescribed endpoint phases and the uniform width enter (14).

Choose an integer \(k\) such that

\[
\widetilde\phi'(1)<a+2\pi k<b+2\pi k<\widetilde\phi'(0).
\tag{15}
\]

Let \(t_1\) be the first parameter where \(\widetilde\phi'=a+2\pi k\), and let \(t_0\) be the last parameter at or before \(t_1\) where \(\widetilde\phi'=b+2\pi k\). These exist by continuity and satisfy \(t_0<t_1\). The first/last choices imply

\[
a+2\pi k\leq\widetilde\phi'(t)\leq b+2\pi k
\quad(t_0\leq t\leq t_1).
\tag{16}
\]

The image subcurve therefore lies in the phase arc \(A\), with its endpoints on opposite arc boundaries. Reverse its parameter to restore the endpoint order in (12).

Set \(X_+=-2\pi k\). It is positive for large \(X\), since (13) makes the lifted output phases large and negative. On the whole selected subcurve, (8) and (16) imply

\[
|x'-X_+|
\leq K(x')^{4/5}+\max(|a|,|b|).
\tag{17}
\]

For sufficiently large \(X\), this first implies \(x'/X_+\in[1/2,2]\). Hence

\[
|x'-X_+|
\leq 2^{4/5}KX_+^{4/5}+\max(|a|,|b|)
\leq BX_+^{4/5},
\tag{18}
\]

for one fixed sufficiently large \(B\). This choice of \(B\) depends only on the output error bound, not on the number of iterations. Thus transverse width does not accumulate from step to step.

Finally, (13) and (17) give

\[
X_+\geq (\min_Ag)X-O_B(X^{4/5}).
\tag{19}
\]

Choose any \(1<\lambda<\min_Ag\) and enlarge \(X_0\) so that (19) is at least \(\lambda X\). All estimates above then hold uniformly for every \(X\geq X_0\). This proves the lemma. In the present arc one may take \(\lambda=2\). \(\square\)

The essential step is (17): a selected lifted-angle band locates the output inverse-square action near the corresponding integer multiple of \(2\pi\). It recovers an admissible thin curve using the large but sublinear phase error itself.

## One orbit from nested compact intervals

Fix any sufficiently large \(X\), and start with the compact section arc

\[
\gamma_0(t)=\left(X,a+(b-a)t\right),\qquad0\leq t\leq1.
\tag{20}
\]

Every point has the same strictly positive initial action

\[
J_0=\sqrt{C_E/X}.
\]

Thus this compact set stays a positive distance from the removed free-axis point for the whole construction. Its physical section coordinates are given by the inverse of the fixed canonical map (3).

Apply the extraction lemma and pull the selected subinterval back to the parameter of \(\gamma_0\). Iterating gives nonempty closed intervals

\[
[0,1]\supset I_1\supset I_2\supset\cdots,
\tag{21}
\]

such that \(\mathscr P^n\gamma_0(I_n)\) is an admissible spanning curve with center \(X_n\geq2^nX\). Parameter reversals in the lemma merely reverse the affine parametrization of a closed interval; they do not affect nesting. For points in \(I_n\), all previous selected phases remain in \(A\), because later selections are restrictions of the earlier parameter intervals.

Compactness gives

\[
\bigcap_{n\geq1}I_n\ne\varnothing.
\]

Choose \(t_*\) in this intersection. For every finite \(n\), its exact iterate belongs to the corresponding selected curve. All its phases therefore lie in \(A\), and (11) gives

\[
0<J_n\leq\rho^nJ_0,
\qquad \rho=3/5.
\tag{22}
\]

This is a single orbit. No limiting initial point at \(J=0\) is involved; its initial action remains the fixed \(J_0\) of (20). No independent phase is supplied after the initial point is chosen. The nested intervals select the initial condition for which the exact deterministic phases follow the chosen arc forever.

The same construction stopped at any finite stage proves arbitrarily many contracting returns from this same controlled initial range. The compact nesting is what upgrades that finite statement to one infinite itinerary.

## Physical excursion and time

Let \(T_n\) be the physical time between central crossings \(n\) and \(n+1\), and let \(H_n\) be the absolute value of the intervening turn's \(d\)-coordinate. The outer estimates, now expressed using the incoming action at the following central section, give uniformly on the selected arc

\[
H_n=\frac{E}{2J_{n+1}}[1+O(J_n^{2/5})],
\qquad
T_n\asymp\frac1{J_{n+1}}.
\tag{23}
\]

Every \(T_n\) is finite by the turnaround theorem. Equation (22) makes \(T_n\to\infty\), so the sum of the return times diverges. The construction does not produce an accumulation of infinitely many returns at finite physical time.

Equation (23) gives a geometric lower bound for the heights. It also makes them strictly increasing if the initial circle is sufficiently small. For example, choose the common threshold so that the relative height errors are at most \(1/20\). Then

\[
\frac{H_{n+1}}{H_n}
\geq\frac{19}{21}\frac{J_{n+1}}{J_{n+2}}
\geq\frac{19}{21}\frac53
=\frac{95}{63}>\frac32.
\tag{24}
\]

The signs of successive excursions alternate. Their absolute heights tend to infinity, while all intermediate central crossings have \(d=0\). This proves both signed limits in the theorem and preserves the impossibility of one-way nonaxial escape.

The entire motion lies in the exact two-coordinate matrix ansatz established in the [mixed-polarization note](nonlinear-mixed-polarization.md), so the nonlinear Gauss constraint and all the specified angular-momentum constraints remain satisfied. Growth of \(|d|\) is genuine growth of the matrix norm and cannot be removed by a compact gauge or spatial rotation.

## Research consequence and boundary

The deterministic return phase does not block unbounded repeated excursions in this subsystem. The central Weber contraction, combined with the exact phase relation to inverse-square action, supplies a nested selection of genuine trajectories. This strengthens the preceding result from arbitrarily high separate excursions to a single orbit with indefinitely increasing returning heights.

The construction gives an existence result, not a measure statement or a description of typical trajectories. It establishes no connection between this selected set and the local unstable manifold of the principal breathing orbit. The system still has bounded special trajectories, so this is not a global nontrapping theorem. Finally, an unbounded classical returning orbit does not establish quantum scattering, a decay law, or absence of exact positive-energy BFSS eigenstates.

## Batch 038 continuation

The [breathing unstable section](breathing-unstable-section.md) constructs genuine past-asymptotic outgoing data and locates their section germ at the universal finite value $x_B=\pi^2/[9\Gamma(3/4)^4]$. The germ initially moves toward smaller $x$, so this large-$x$ nesting result cannot be applied to it locally or by energy rescaling. A precise finite-global-image spanning condition is recorded there; the intersection remains open.
