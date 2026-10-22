# Logarithmic planar side-current assembly

## Scope

This Batch 077 module supplies the side and source estimate for the actual planar endpoint argument. It uses the full \(44\)-variable section and the complete finite Clifford fiber. It does not replace the actual generator by a scalar reducing sector.

The two dynamical inputs are separate:

* The [fixed-scale concentration estimate](spectator-planar-endpoint-concentration.md) gives finite logarithmic-time mass on every fixed compact annulus away from the planar invariant manifold, from ordinary incoming and outgoing side flux.
* The [actual coisotropic normal form](spectator-planar-coisotropic-log-calculus.md) gives a positive logarithmic commutator on a sufficiently small inner leaf cap, with its stated integrable quantum remainder.

The calculation below shows that inserting compact cutoffs in the logarithmic observable preserves that argument. In particular, it requires no extra logarithmic weight on the side flux and no absolute weighted side norm \(Y\).

## Domain and clock

Let
\[
P_{\min}=\overline{P_h-\zeta h^{4/3}},
\qquad
P_{\max}=P_{\min}^{*},
\qquad \zeta\in\mathbb R.
\]
The raw domain under consideration is
\[
\psi\in D(P_{\max})\cap\operatorname{Dom}C_{\rm in},
\tag{1}
\]
where \(C_{\rm in}\) is the ordinary incoming side row of the chosen outer aperture. The accepted raw-flux exhaustion gives finite outgoing flux and a finite nonnegative endpoint defect for this aperture.

Write
\[
t=T e^{-\tau},\qquad
\varepsilon(\tau)=\varepsilon_0 e^{-3\tau},
\qquad \tau\geq0.
\tag{2}
\]
The full section field \(w\) satisfies the actual equation on every finite clock interval. Its wide realization obeys
\[
\int_0^T\|w(t)\|^2\,dt<\infty.
\tag{3}
\]
For the fixed proper outer aperture \(C_{\rm o}\), set
\[
e_{\rm o}(\tau)=\|C_{\rm o}w(\tau)\|^2.
\]
The raw-flux theorem supplies
\[
e_{\rm o}(\tau)\longrightarrow e_\infty<\infty.
\tag{4}
\]
All identities below are first integrated over finite \(\tau\)-intervals. Thus no endpoint trace or global interaction-picture \(H^1\) assertion is used to justify them.

The fixed-scale current input is the following precise statement. If \(\Gamma\) is supported in a fixed compact annulus away from the invariant manifold, inside a plateau of the outer aperture, then
\[
\int_0^\infty\|\Gamma w(\tau)\|^2\,d\tau<\infty.
\tag{5}
\]
Finite ordinary incoming and outgoing flux, the tested physical source, and an integrable quantum remainder bound this integral.

An error of the form
\[
C_N\varepsilon(\tau)^N\|w(\tau)\|^2
\tag{6}
\]
is integrable for \(N\geq1\). Indeed \(d\tau=|dt|/t\), and \(\varepsilon(\tau)^N/t\) is bounded on \(0<t\leq T\). In contrast, (3) alone does not bound \(\int\|w(\tau)\|^2\,d\tau/(\tau+1)\).

The actual real spectral-shift remainder \(C_\zeta h^{1/3}r^{-1}\|w\|^2\) is also integrable: \(r^{-1}\) is a fixed constant times \(t\) in this clock. This term may be added to every integrable remainder below.

## Bounded Fourier logarithm

Use the actual normalized coisotropic coordinate \(x\in\mathbb R^3\), with its remaining section variable and Clifford fiber retained as Hilbert-space parameters. Put \(D_x=-i\partial_x\). Choose a fixed \(\delta>0\) and a fixed upper momentum scale \(a>0\), and start the clock far enough into the tail that
\[
\Lambda(\tau):=\frac{a}{\varepsilon(\tau)}\geq\delta.
\]
Define
\[
\begin{aligned}
\ell_{\delta,\Lambda}(D_x)
&=\log(1+|D_x|^2/\delta^2)
 -\log(1+|D_x|^2/\Lambda^2),\\
L(\tau)
&=6\tau+C_h,\qquad
C_h=1+2\log\frac{a}{\delta\varepsilon_0},\\
A(\tau)&=\frac{\ell_{\delta,\Lambda(\tau)}(D_x)}{L(\tau)}.
\end{aligned}
\tag{7}
\]
The exact Fourier multiplier satisfies
\[
0\leq A(\tau)\leq1,\qquad \|A(\tau)\|\leq1.
\tag{8}
\]
This uses \(0\leq\ell_{\delta,\Lambda}\leq2\log(\Lambda/\delta)=L-1\), and is independent of the state and of its Clifford polarization.

Away from the diagonal, the three-dimensional kernel of \(\log(1+|D_x|^2/\delta^2)\) is
\[
k_\delta(z)
=-\frac{e^{-\delta|z|}(1+\delta|z|)}{2\pi|z|^3},
\qquad z\ne0.
\tag{9}
\]
For example, the heat representation
\[
\log(1+|D_x|^2/\delta^2)
=\int_0^\infty e^{-\delta^2s}
 \bigl(1-e^{s\Delta_x}\bigr)\,\frac{ds}{s}
\]
gives (9) directly. Equivalently, differentiation in \(\delta\) reduces it to the three-dimensional Yukawa kernel; the off-diagonal kernel vanishes as \(\delta\to\infty\).

Let \(X\) and \(Y\) be multiplication cutoffs bounded by one whose supports have distance at least \(g>0\). Schur's test gives
\[
\begin{aligned}
\|X\log(1+|D_x|^2/\delta^2)Y\|
&\leq 2e^{-\delta g}\left(1+\frac1{\delta g}\right),\\
\|X A(\tau)Y\|
&\leq
\frac{4e^{-\delta g}}{L(\tau)}
\left(1+\frac1{\delta g}\right).
\end{aligned}
\tag{10}
\]
For the second estimate, apply the first to \(\delta\) and to \(\Lambda\geq\delta\). These estimates hold with the identity on every remaining variable and on the full Clifford fiber.

The fixed low-frequency regularization is therefore genuinely nonlocal. Its separated tail is exponentially small divided by \(L\); it is not an \(O(\varepsilon^\infty)\) remainder.

## Aperture insertion

Choose a fixed normalized inner aperture \(C\) whose support, together with the support of its full Heisenberg derivative
\[
G=\nabla_\tau C,
\]
lies strictly in a plateau of \(C_{\rm o}\). The aperture equals one near the invariant manifold. Every transition of \(C\) is in a fixed annulus to which (5) applies.

The actual coisotropic chart allows product cutoffs in \(x\), in its normalized momentum, and in the remaining variable. The latter cutoffs commute with the leaf Fourier logarithm when taken independent of \(x\). Proper quantization and the actual normalized calculus add only errors of type (6). Constant orthogonal transitions of the global leaf bundle preserve \(|D_x|^2\), so they introduce no derivative of an orientation partition.

Choose another proper cutoff \(\Pi\), supported in the same outer plateau and equal to one on the supports needed by \(C\) and \(G\). This is an algebraic insertion, not a new differential equation for \(\Pi w\). Proper elliptic factorization inside the outer plateau gives
\[
\|\Pi w\|^2
\leq C e_{\rm o}(\tau)
 +C_N\varepsilon(\tau)^N\|w\|^2.
\tag{11}
\]
All ordinary operator remainders below can be made of type (6). In particular, a small multiple of the uncontrolled bare quantity \(\|w(\tau)\|^2/L(\tau)\) is never used.

The differentiated logarithmic aperture has the exact side term
\[
G^*AC+C^*AG.
\tag{12}
\]
Split its input into a very small inner leaf cap and its fixed annular complement. The complement and the transition output of \(G\) are bounded by padded annular rows. By (8), their pairing is bounded by
\[
C\|\Gamma_{\rm ann}w\|^2
 +C_N\varepsilon^N\|w\|^2,
\tag{13}
\]
after enlarging the fixed annulus finitely many times. Its clock integral is finite by (5).

For the inner input and a leaf-face output, there is a genuine \(x\)-separation \(g\). The estimate (10), the bounded fixed-cutoff derivative, and \(2uv\leq u^2+v^2\) give
\[
\begin{aligned}
\bigl|
\langle G w,A C w_{\rm inner}\rangle
\bigr|
&\leq
\frac{\kappa_{\delta,g}}{L(\tau)}
\left(e_{\rm o}(\tau)+
      C\|\Gamma_{\rm ann}w\|^2\right)
 +C_N\varepsilon^N\|w\|^2,\\
\kappa_{\delta,g}
&\leq C e^{-\delta g}
       \left(1+\frac1{\delta g}\right).
\end{aligned}
\tag{14}
\]
Non-leaf faces are handled by their commuting product cutoff and the same annular decomposition. All geometric faces of the actual compact block are included; an additional physical interface must be included in (5) or retained as a source.

Combining (13) and (14) yields the useful form bound
\[
\boxed{
\left|
\langle w,(G^*AC+C^*AG)w\rangle
\right|
\leq
\frac{\kappa_{\delta,g}}{L(\tau)}e_{\rm o}(\tau)
+C\|\Gamma_{\rm ann}w\|^2
+C_N\varepsilon(\tau)^N\|w\|^2.
}
\tag{15}
\]
The small term is aperture-controlled. It can be absorbed by a positive logarithmic drift. The other terms have finite ordinary clock integral.

The parameter order is essential. First fix a sufficiently small wide chart of width \(\eta\). Next take \(\delta\eta\) large. Finally take the uncertainty cap \(b\) so small that \(\delta b\ll1\), while the wide leaf face remains at a fixed positive fraction of \(\eta\). The gap \(g\) in (10) is then comparable to \(\eta\). The differentiated aperture \(C\), the actual coefficient extensions, and their derivative bounds are made on the wide chart, independently of \(b\). The smaller cap is an input decomposition in (14), so no derivative of a \(b\)-scale cutoff occurs there.

No operator inequality \(|T|\leq S\) is inferred merely from \(-S\leq T\leq S\). The estimate (15) uses the explicit two-sided kernel and the annular mass bound, so no such noncommutative absolute-value assertion is required.

## Tested source

In the physical clock, write the actual local equation as
\[
-ih\partial_t w+K(t)w=f,
\]
with the full Hermitian section generator \(K\). The accepted proper source localization gives
\[
F_C:=\|Cf\|_{L^2(dt)}
\leq C\left(
\|P_{\max}\psi\|
+\frac{h^2}{R_0^2}\|\psi\|
+C_Nh^N\|\psi\|
\right)
\tag{16}
\]
for a cutoff supported in the source plateau. Any genuine additional interface remains on the right-hand side.

The source in the \(\tau\)-equation is \(tf\). For the observable \(C^*AC\), (8) gives
\[
\begin{aligned}
\int_0^\infty
\frac2h
\left|\langle Cw,A\,C(tf)\rangle\right|\,d\tau
&=
\int_0^T
\frac2h
\left|\langle Cw,A\,Cf\rangle\right|\,dt\\
&\leq
\frac2h\,\|Cw\|_{L^2(dt)}F_C<\infty.
\end{aligned}
\tag{17}
\]
There is no factor \(\tau\), \(t^{-1}\), or \(Y\) in this estimate.

## Endpoint implication

The fixed-annulus estimate also transfers the endpoint defect between nested apertures. The derivative of \(\|Cw\|^2\) has an annular term bounded by (5), an integrable tested source, and a remainder of type (6). Hence this norm has a limit. Its difference from the outer-aperture norm is supported in a fixed annulus, so the difference is integrable in \(\tau\). The limits are therefore equal to \(e_\infty\). The same applies to the very small uncertainty cap.

Suppose the actual logarithmic commutator calculation supplies, after uncertainty and the derivative of \(L^{-1}\) are included, a positive drift \(c_0/L\) on that inner cap. The estimates above give the integrated lower bound
\[
\frac{d}{d\tau}
\langle Cw,A(\tau)Cw\rangle
\geq
\frac{c_0}{L(\tau)}e_{\rm inner}(\tau)
-\frac{\kappa_{\delta,g}}{L(\tau)}e_{\rm o}(\tau)
-r(\tau),
\qquad r\in L^1(d\tau).
\tag{18}
\]
Choose the fixed parameters so that \(\kappa_{\delta,g}<c_0/2\). If \(e_\infty>0\), both aperture norms in (18) tend to \(e_\infty\), and its right-hand side has a divergent positive integral because \(\int^\infty d\tau/L(\tau)=\infty\). But the observable on the left is nonnegative and bounded by \(\|Cw\|^2\), which has a finite limit. This is a contradiction.

Consequently the two actual dynamical inputs, together with this side and source assembly, imply
\[
e_\infty=0
\tag{19}
\]
on the raw domain (1). This is an endpoint consequence of the actual logarithmic drift. It is not obtained by declaring the raw incoming graph domain equal to a compact-core closure.
