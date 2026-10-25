# Binary moving ground evolution

Date: 2026-10-25. Batch: 104. The [entry](../ENTRY.md) was reread fully. The actual force multiplier admits an exact moving-coupling estimate with a variation budget. For a monotonically outgoing prescribed separation, the complete ground/complement feedback is controlled for the entire trajectory, without an isolated child gap or a first-insertion replacement.

Keep the full physical child space and the definitions
$$
H=H_2,\quad G=\mathbf1_{\{0\}}(H),\quad P=1-G,\quad
A_0=G\mathcal M G,\quad S=P\mathcal M G,\quad
b=\|H^{-1/2}S\|<\infty.
\tag{1}
$$
The susceptibility in (1) is the actual [threshold source result](binary-ground-threshold-response.md). It includes all positive point and continuous child output and every finite center Clifford spectator.

Let $\lambda(t)>0$ be $C^2$ on each finite interval and let $U_\lambda(t,s)$ be the actual form propagator for
$$
H(t)=H+\lambda(t)\mathcal M,\qquad
\Theta(t)=\int_0^t\lambda(s)\,ds.
\tag{2}
$$
The main comparison retains the full finite ground phase $e^{-iA_0\Theta(t)}$.

## Domain and energy

Choose $c=67/3$, $N=\mathcal M+cI\ge I+|\nabla U|^2/8$, and put
$$
A=GNG=A_0+cG,\qquad a=\|A\|.
\tag{3}
$$
The constant shift changes the propagator only by the scalar phase $e^{-ic\Theta(t)}$. The common local form domain is
$$
\mathcal V=D(H^{1/2})\cap D(N^{1/2})
=D(H^{1/2})\cap D(|\nabla U|).
\tag{4}
$$
On every finite time interval, positivity and continuity of $\lambda$ give equivalent form norms. The [moving form construction](binary-moving-force-form.md) supplies the unitary propagator, form-domain preservation and the energy identity used below. It remains valid when $\lambda(t)$ decreases to zero only at infinite time. No separate Hilbert-space action of $\mathcal M$ on every evolved state is assumed.

For a normalized $g_0\in\operatorname{Ran}G$, work first with the shifted equation
$$
i\dot\psi(t)=(H+\lambda(t)N)\psi(t),\qquad
\psi(0)=g_0,\qquad
g=G\psi,\quad p=P\psi,\quad h=\|H^{1/2}p\|.
\tag{5}
$$
The exact ground amplitude and form energy obey
$$
\begin{aligned}
i\dot g&=\lambda(t)(Ag+S^*p),&
\|S^*p\|&\le b h,\\
E(t)&=q_H[\psi]+\lambda(t)q_N[\psi],&
\dot E(t)&=\lambda'(t)q_N[\psi].
\end{aligned}
\tag{6}
$$
The first identity follows by testing the form equation against the finite ground range, on which $(H+\lambda N)G=\lambda NG$ has full $L^2$ output. The bound is the form-duality identity $S^*p=(H^{-1/2}S)^*H^{1/2}p$. The energy identity is justified in the actual form domain by the cited construction.

Define the ground energy $e_g=\langle g,Ag\rangle$ and the complete complementary energy
$$
W(t)=h(t)^2+\lambda(t)q_N[p(t)]\ge0.
\tag{7}
$$
The exact block form is
$$
D(t):=E(t)-\lambda(t)e_g(t)
=W(t)+2\lambda(t)\operatorname{Re}\langle Sg,p\rangle,
\qquad D(0)=0.
\tag{8}
$$
Differentiating the finite ground equation gives $|\dot e_g|\le2ab\lambda h$. Consequently
$$
\dot D
=\lambda' q_N[p]
+2\lambda'\operatorname{Re}\langle Sg,p\rangle
-\lambda\dot e_g.
\tag{9}
$$
This identity retains the full complementary diagonal multiplication form. It is the new term $\lambda' q_N[p]$ that distinguishes the moving problem from a frozen calculation.

## Variation budget

For $t\ge0$, define the cumulative quantities
$$
\begin{aligned}
V_+(t)&=\int_0^t\left(\frac{\lambda'(s)}{\lambda(s)}\right)_+ds,&
P_+(t)&=\int_0^t(\lambda'(s))_+\,ds,\\
\Lambda_j(t)&=\int_0^t\lambda(s)^j\,ds,&
L(t)&=e^{V_+(t)}
\left[\lambda(0)+2P_+(t)+a\Lambda_2(t)\right].
\end{aligned}
\tag{10}
$$
Only inward increases of the coupling enter $V_+$ and $P_+$. The quantities in (10) are finite on every compact interval; no global bounded-variation assumption is needed for a finite-time conclusion.

The exact charge and amplitude bounds are
$$
\boxed{
\begin{aligned}
\sup_{0\le s\le t}\|H^{1/2}P\psi(s)\|&\le2bL(t),\\
\|G U_\lambda(t,0)G-e^{-iA_0\Theta(t)}G\|
&\le\varepsilon(t),\\
\|P U_\lambda(t,0)G\|&\le\sqrt{2\varepsilon(t)},\\
\varepsilon(t)&=2b^2\int_0^t\lambda(s)L(s)\,ds.
\end{aligned}}
\tag{11}
$$
The norms are uniform over the complete ground unit sphere. The total norm comparison is bounded by $\varepsilon+\sqrt{2\varepsilon}$.

Here is the proof of the variation factor. Put $r_+=(\lambda'/\lambda)_+$ and $H_t=\sup_{0\le s\le t}h(s)$. Equations (8)--(9) imply, for $0\le u\le t$,
$$
W(u)\le
2bH_t\left[\lambda(u)+\int_0^u|\lambda'|\,ds
+a\Lambda_2(u)\right]
+\int_0^u r_+(s)W(s)\,ds.
\tag{12}
$$
The square bracket equals $\lambda(0)+2P_+(u)+a\Lambda_2(u)$ and is nondecreasing. Gronwall therefore gives $W(u)\le2bH_tL(u)$. At a point where $h$ reaches its maximum, $H_t^2\le W\le2bH_tL(t)$, proving the first line of (11). Continuity in the form norm justifies the maximum; the zero case requires no division.

The finite amplitude equation then gives
$$
\|g(t)-e^{-iA\Theta(t)}g_0\|
\le b\int_0^t\lambda(s)h(s)\,ds
\le\varepsilon(t).
\tag{13}
$$
Unitarity of the entire form propagator gives $\|p(t)\|^2=1-\|g(t)\|^2\le2\varepsilon(t)$. Finally remove the scalar shift $c$. This proves (11) with all repeated transitions included.

For a prescribed smooth nonzero center trajectory, take $\lambda(t)=m(C(t))^{-5}$. If $m(t)=m(C(t))$, the two variation terms are explicitly
$$
V_+(t)=5\int_0^t\left(-\frac{\dot m}{m}\right)_+ds,\qquad
P_+(t)=5\int_0^t m^{-6}(-\dot m)_+\,ds.
\tag{14}
$$
Thus a return toward smaller separation has an explicit cost. Multiple returns are allowed by (11); their accumulated budget cannot be dropped.

## Monotone outgoing law

If $\lambda'\le0$, then $V_+=P_+=0$. The moving comparison improves to
$$
\boxed{
\begin{aligned}
h(t)&\le2b[\lambda(0)+a\Lambda_2(t)],\\
\varepsilon_{\rm out}(t)
&=2b^2\left[
\lambda(0)\Lambda_1(t)
+a\int_0^t\lambda(s)\Lambda_2(s)\,ds
\right].
\end{aligned}}
\tag{15}
$$
No lower bound on $\lambda(t)$ uniform in all time is used. In the proof, the boundary term $\lambda(u)$ and the total decreasing variation combine exactly to $\lambda(0)$. Bounding them separately would lose this cancellation.

If both $\Lambda_1(\infty)$ and $\Lambda_2(\infty)$ are finite, (15) is an all-time comparison. The ground amplitude has a limit: its derivative is integrable by (6), the uniform charge bound in (15) and $\Lambda_1(\infty)<\infty$. The full vector need not have a Schrödinger-picture limit, since its complementary component remains present.

Take the concrete radial law
$$
m(t)=m_0+vt,\qquad \lambda(t)=(m_0+vt)^{-5},
\qquad m_0>0,\quad v>0.
\tag{16}
$$
Here $v$ is the speed of the mass coordinate $m$, not an unstated canonical center velocity. Direct integration gives
$$
\Lambda_1(\infty)=\frac{m_0^{-4}}{4v},\qquad
\Lambda_2(\infty)=\frac{m_0^{-9}}{9v},\qquad
\int_0^\infty\lambda(s)\Lambda_2(s)\,ds
=\frac{m_0^{-13}}{52v^2}.
\tag{17}
$$
Therefore the actual all-time error bounds are
$$
\boxed{
\begin{aligned}
\sup_{t\ge0}\|G U_\lambda(t,0)G-e^{-iA_0\Theta(t)}G\|
&\le\frac{b^2m_0^{-9}}{2v}
+\frac{ab^2m_0^{-13}}{26v^2},\\
\sup_{t\ge0}\|P U_\lambda(t,0)G\|
&\le b\left(
\frac{m_0^{-9}}v+\frac{a\,m_0^{-13}}{13v^2}
\right)^{1/2},\\
\sup_{t\ge0}\|H^{1/2}P U_\lambda(t,0)G\|
&\le2b\left(m_0^{-5}+\frac{a\,m_0^{-9}}{9v}\right).
\end{aligned}}
\tag{18}
$$
For fixed $v>0$, the full norm comparison is $O(m_0^{-9/2})$, while the ground amplitude error is $O(m_0^{-9})$. The retained total phase is $\Theta(\infty)=m_0^{-4}/(4v)$.

These estimates also allow a slow outgoing family. If $v=m_0^{-q}$, then the error in (18) tends to zero for every fixed $q<13/2$. The case $q=4$ has order-one accumulated ground phase and norm error $O(m_0^{-5/2})$. No claimed endpoint follows at $q=13/2$.

The comparison is not obtained by inserting a free complementary propagator once. The exact variation-of-constants identity has the full nonautonomous propagator on the left:
$$
U_\lambda(t,0)G-G e^{-iA_0\Theta(t)}
=-i\int_0^t U_\lambda(t,s)\lambda(s)S
e^{-iA_0\Theta(s)}\,ds.
\tag{19}
$$
It alone gives $\|S\|\Lambda_1(t)$. At fixed outgoing speed that is only $O(m_0^{-4})$, and for $v=m_0^{-q}$ it tends to zero only when $q<4$. Equation (18) extends the exact coupled comparison to $q<13/2$, retaining the accumulated phase even when it grows. The improvement uses susceptibility and the exact energy-feedback identity, while (19) displays where all return transitions remain.

## Work and physical localization

There is an actual work budget in the moving child form. For a nonincreasing coupling and a normalized ground input,
$$
\boxed{
\int_0^\infty(-\lambda'(t))q_N[\psi(t)]\,dt
\le E(0)=\lambda(0)\langle g_0,Ag_0\rangle
\le a\lambda(0).
}
\tag{20}
$$
It is the energy identity in (6), with the nonnegative final energy retained. The integral is meaningful as a form pairing; it does not require $\mathcal M\psi(t)\in L^2$.

For (16), consider the force conjugate to the prescribed mass coordinate. Its expectation is $5m(t)^{-6}q_{\mathcal M}[\psi(t)]$. Since $|q_{\mathcal M}[\psi]|\le q_N[\psi]+c$ for normalized states, (20) implies
$$
\int_0^\infty
\left|5m(t)^{-6}q_{\mathcal M}[\psi(t)]\right|\,dt
\le\frac{(a+c)m_0^{-5}}v.
\tag{21}
$$
This is a finite expectation-work and impulse bound along the specified trajectory. It is not a proof that the trajectory solves a coupled classical or quantum center equation. A canonical radial center coordinate differs from $m$ by the stated fixed factor $\sqrt{3/2}$.

The ordinary spatial mass also has a direct cone statement. For any proper child cutoff $\chi_{K(t)}$,
$$
\begin{aligned}
\|(1-\chi_{K(t)})U_\lambda(t,0)G\|
\le{}&\|(1-\chi_{K(t)})G\|\\
&+\varepsilon_{\rm out}(\infty)
+\sqrt{2\varepsilon_{\rm out}(\infty)}.
\end{aligned}
\tag{22}
$$
In particular $K(t)=m(t)^\alpha$, $0<\alpha<1$, keeps a sublinear child cone. The first term has the actual ground tail bound for every spatial exponent below $9/2$; the other terms are uniformly small as $m_0\to\infty$ under (18). This statement does not discard the small complementary field.

The first-form bounds in the [moving domain note](binary-moving-force-form.md) have a different behavior. The unscaled energy decreases, but its quotient by $\lambda$ can grow. Consequently one cannot import the frozen all-time spatial and first-graph bounds unchanged, and ordinary smallness in (22) is not a bound on the higher weighted fast-graph source.

## Parent comparison boundary

The parameter $m(C(t))$ in this theorem is a prescribed trajectory. The actual quantum parent contains its own center kinetic energy, changing wavepacket shape, chart and frame derivatives, and the full reconstruction of $\mathcal M G$ and later complementary outputs. The theorem does not replace the center position operator by $C(t)$.

In particular the examples $v=m_0^{-q}$ with $q>1$ do not automatically describe an annular quantum packet of width $m_0$. Such a packet has momentum uncertainty of order at least $m_0^{-1}$, larger than that prescribed speed; its free dispersion over the traversal time $m_0/v$ need not remain annular. The slow-coupling theorem is still valid, while that quantum packet interpretation requires its own propagation argument.

The [physical ground preparation](binary-ground-fast-graph-comparison.md) gives a normalized one-time source comparison on complete ground-supported annular profiles. The new result supplies an exact moving retained evolution and its variation budget, including every return transition. Joining them into a parent propagator estimate still requires the physical intertwining remainder on the evolved complementary field and the time derivative of the physical reconstruction. Those are higher weighted graph conditions; (18), (20) and (22) do not silently supply them.

No frozen confinement gap is used anywhere in the proof. The fact that global polynomial confinement occurs at child radius of order $m$ therefore plays no role in the estimate. The conclusion is an exact moving-model evolution and work theorem, with its remaining parent-domain task explicit. It asserts no invariant physical ground channel, eigenvalue or positive-point-spectrum conclusion. No preceding coefficient, resolvent or frozen dynamics calculation was rerun. The new deductions await independent review.
