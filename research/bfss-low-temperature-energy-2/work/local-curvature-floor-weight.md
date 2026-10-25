# Local curvature floor weight

A fixed operator-width BFSS tube admits an energy weight obtained from its actual curvature floor:

\[
\boxed{
\log\operatorname{Tr}e^{-bH^{\Omega,D}}
\le C_{\Lambda,b,L}n^2-b\,P_L(B),
\qquad
P_L(B)=
\left[
\frac N2\inf_{\max_I\|Y_I\|_{\rm op}<L}
\|[B+Y,B+Y]_R\|^2-E_{\rm B}(B)
\right]_+.
}
\tag{1}
\]

The complete fermion space is retained. This weight gives quartic suppression in sectors whose normalized curvature is bounded below by a fixed multiple of the square of their operator radius. It does not control every large residual from commuting tuples: a scaled spin family below has unbounded normalized Hilbert–Schmidt residual while \(P_L(B)=0\).

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The only prior analytic input used here is the complete affine positivity and uniform local bound in [uniform local core heat](uniform-local-core-heat.md). This is a new conditional energy-weighted route and an explicit limitation of that route, not an audit of earlier notes.

## Local operator and frequency

Let \(2\le n\le N\le\Lambda n\), and let \(B=(B_1,\ldots,B_9)\) be traceless Hermitian. Write

\[
\begin{aligned}
\kappa(X)^2&=\sum_{I<J}\|[X_I,X_J]_R\|_{\rm HS}^2,
&[X,Y]_R&=-i[X,Y],\\
(\mathcal L_B Y)_{IJ}
&=[B_I,Y_J]_R+[Y_I,B_J]_R,\\
m&=9(n^2-1),
&\Omega_B&=(\mathcal L_B^*\mathcal L_B)^{1/2},\\
E_{\rm B}(B)&=\frac12\operatorname{Tr}\Omega_B.
\end{aligned}
\tag{2}
\]

The trace in the last line is over the real \(m\)-dimensional bosonic coordinate space. Zero singular values are included. On an arbitrary open subset

\[
\Omega\subset\{Y:\max_I\|Y_I\|_{\rm op}<L\},
\tag{3}
\]

consider the actual translated Dirichlet operator

\[
H^{\Omega,D}
=-\frac1{2N}\Delta_\Omega^D
+\frac N2\kappa(B+Y)^2+F_n(B+Y).
\tag{4}
\]

It acts on the complete fermion module of dimension \(2^{8(n^2-1)}\). No gauge constraint is imposed in this local statement.

The affine supercharge positivity gives, for every center \(C\),

\[
\min\operatorname{spec}F_n(C)\ge-E_{\rm B}(C).
\tag{5}
\]

This is the full vacuum inequality, obtained from the nonnegative homogeneous affine Hamiltonian, not a comparison of individual fermionic modes.

For any tuple \(C\) with \(\max_I\|C_I\|_{\rm op}\le a\),

\[
\begin{aligned}
\|\mathcal L_C Z\|^2
&\le2\sum_{I<J}
\left(\|[C_I,Z_J]_R\|_{\rm HS}^2+
\|[Z_I,C_J]_R\|_{\rm HS}^2\right)\\
&\le8a^2\sum_{I\ne J}\|Z_J\|_{\rm HS}^2
=64a^2|Z|^2.
\end{aligned}
\tag{6}
\]

Consequently

\[
\|\Omega_C\|_{\rm op}\le8a,
\qquad
E_{\rm B}(C)\le36(n^2-1)a.
\tag{7}
\]

## Curvature floor trace

Define the tube curvature floor

\[
\kappa_L(B)=
\inf_{\max_I\|Y_I\|_{\rm op}<L}\kappa(B+Y),
\qquad
A_L(B)=\frac N2\kappa_L(B)^2-E_{\rm B}(B).
\tag{8}
\]

The fermionic multiplier is linear. By (5)–(7),

\[
F_n(B+Y)=F_n(B)+F_n(Y)
\succeq-E_{\rm B}(B)-36(n^2-1)L.
\tag{9}
\]

Thus the full operator satisfies the quadratic-form inequality

\[
H^{\Omega,D}
\succeq
-\frac1{2N}\Delta_\Omega^D
+A_L(B)-36(n^2-1)L.
\tag{10}
\]

This bound deliberately retains the entire scalar vacuum cost \(E_{\rm B}(B)\); the limitation caused by that cost is quantified below.

Every \(Y\) in (3) obeys \(|Y|^2\le9nL^2\). The scalar Dirichlet heat kernel is dominated by the free Euclidean kernel. With \(\ell=3\sqrt nL\), the ball-volume estimate therefore gives

\[
\begin{aligned}
\operatorname{Tr}e^{\,b\Delta_\Omega^D/(2N)}
&\le
\left(\frac N{2\pi b}\right)^{m/2}
\operatorname{vol}B_m(\ell)\\
&\le
\left(\frac{\mathrm e N\ell^2}{bm}\right)^{m/2}\\
&\le
\exp\left[
\frac m2\log_+\left(\frac{4\mathrm e\Lambda L^2}{3b}\right)
\right].
\end{aligned}
\tag{11}
\]

The last line uses \(n^2/(n^2-1)\le4/3\). If the expression preceding that line is less than one, replacing its logarithm by its positive part only weakens the bound.

Min–max applied to (10), including every fermionic state, now yields

\[
\boxed{
\log\operatorname{Tr}e^{-bH^{\Omega,D}}
\le
(n^2-1)
\left[
8\log2+36bL+
\frac92\log_+\left(\frac{4\mathrm e\Lambda L^2}{3b}\right)
\right]
-bA_L(B).
}
\tag{12}
\]

The uniform local theorem separately gives \(\log\operatorname{Tr}e^{-bH^{\Omega,D}}\le C_{\Lambda,b,L}n^2\). Take the smaller of that bound and (12), and enlarge the constant to the larger of their constant terms. This proves (1), with

\[
P_L(B)=[A_L(B)]_+.
\tag{13}
\]

All bounds hold for every open subdomain of the stated tube, so the same center weight is available for the localized domains used in an orbit partition.

## Computable lower bound

Put

\[
a(B)=\max_I\|B_I\|_{\rm op},
\qquad
\chi(B)=\frac{\kappa(B)}{\sqrt n}.
\tag{14}
\]

For a fluctuation in the tube,

\[
\|\mathcal L_BY\|\le24\sqrt n\,a(B)L,
\qquad
\kappa(Y)\le12\sqrt n\,L^2.
\tag{15}
\]

The first estimate follows from (6) and \(|Y|\le3\sqrt nL\). For the second, each of the 36 commutators has Hilbert–Schmidt norm at most \(2\sqrt nL^2\). Since

\[
[B+Y,B+Y]_R=[B,B]_R+\mathcal L_BY+[Y,Y]_R,
\tag{16}
\]

the triangle inequality gives

\[
\kappa_L(B)\ge
\sqrt n\left[\chi(B)-24a(B)L-12L^2\right]_+.
\tag{17}
\]

Using \(N\ge n\) and (7), one obtains the explicit estimate

\[
\boxed{
P_L(B)\ge
n^2
\left[
\frac12
\left[\chi(B)-24a(B)L-12L^2\right]_+^2
-36a(B)
\right]_+.
}
\tag{18}
\]

A sharper version retains the exact \(\|\Omega_B\|_{\rm op}\) and \(E_{\rm B}(B)\), replacing the loss \(24\sqrt n\,a(B)L\) in (15) by \(3\sqrt n\,L\|\Omega_B\|_{\rm op}\).

## High curvature sector

Fix \(\delta>0\) and restrict attention to centers satisfying

\[
\chi(B)\ge\delta\,a(B)^2.
\tag{19}
\]

Choose \(a_0=a_0(\delta,L)\) so large that

\[
24aL+12L^2\le\frac{\delta a^2}{2},
\qquad
36a\le\frac{\delta^2a^4}{16}
\quad(a\ge a_0).
\tag{20}
\]

Then (18) gives

\[
\boxed{
P_L(B)\ge\frac{\delta^2}{16}n^2a(B)^4
\qquad(a(B)\ge a_0).
}
\tag{21}
\]

Let

\[
r(B)=\frac1{\sqrt n}
\inf_{\substack{C_I=C_I^\dagger,\ \operatorname{Tr}C_I=0\\
[C_I,C_J]=0}}
\left(\sum_I\|B_I-C_I\|_{\rm HS}^2\right)^{1/2}.
\tag{22}
\]

The commuting competitor \(C=0\) gives \(r(B)\le3a(B)\). Hence the same sector has

\[
P_L(B)\ge\frac{\delta^2}{1296}n^2r(B)^4
\qquad(a(B)\ge a_0).
\tag{23}
\]

The remaining centers in this sector have \(r(B)\le3a_0\), a bounded residual scale. Thus a residual-shell cover whose logarithmic count grows quadratically in \(r\) can be summed on the sector (19): the quartic term (23) eventually dominates that count.

## Weighted orbit cover criterion

The orbit partition in the uniform local theorem has an IMS cost independent of the center values. Replacing its uniform local heat bound by (1) therefore replaces the unweighted number of centers by

\[
\sum_j e^{-bP_{3a}(B_j)}
\tag{24}
\]

for outer tubes of operator width \(3a\). The weight is gauge invariant, because conjugation preserves both the curvature floor and the singular values of \(\mathcal L_B\).

More precisely, for an invariant open Dirichlet target covered by finitely many such orbit tubes, the same isometric form assembly at fixed \(b=\beta_0>0\) gives

\[
\boxed{
\operatorname{Tr}_{G}
e^{-\beta(H^{\Omega,D}\otimes I+I\otimes A)}
\le
e^{C_{\Lambda,\beta_0,a}n^2}
\left(\sum_j e^{-\beta_0P_{3a}(B_j)}\right)
\operatorname{Tr}_{\mathscr V}e^{-\beta A},
\qquad \beta\ge\beta_0.
}
\tag{25}
\]

Here the original nonnegative Hamiltonian is warmed to \(\beta_0\) exactly as in the existing assembly; the invariant positive auxiliary operator \(A\) remains at \(\beta\). The formula assumes the orbit-cover hypotheses of that assembly. It introduces no new partition construction.

For example, suppose integer residual shells \(q\le r(B_j)<q+1\) have

\[
\log M_q\le A_0n^2(1+q^2)+A_1n\log(\mathrm e+D),
\tag{26}
\]

and their actual centers also satisfy \(P_{3a}(B_j)\ge c n^2q^4\) above a fixed shell. Then

\[
\log\sum_j e^{-\beta_0P_{3a}(B_j)}
\le Cn^2+A_1n\log(\mathrm e+D).
\tag{27}
\]

To see this, bound the finitely many small shells by \(e^{Cn^2}\), and use
\(A_0q^2-\beta_0cq^4\le C-c' q^4\) for the remaining shells. The resulting scalar series is bounded independently of \(n,D\). This proves a sufficient weighted-cover criterion, not a claim that its energy hypothesis holds on every residual shell.

## Spin obstruction to this weight

There is a concrete sequence with \(r(B)\to\infty\) but \(P_L(B)=0\), for every fixed \(L\).

Let \(j\) run through positive integers or half-integers, set \(n=2j+1\), and let \(J_1,J_2,J_3\) be the spin-\(j\) matrices. They may be defined directly by

\[
J_3e_m=me_m,\qquad
J_+e_m=\sqrt{(j-m)(j+m+1)}\,e_{m+1},
\qquad
J_-=J_+^\dagger,
\tag{28}
\]

with \(J_1=(J_++J_-)/2\) and \(J_2=(J_+-J_-)/(2i)\). These formulas give
\([J_i,J_j]=i\varepsilon_{ijk}J_k\),
\(\sum_iJ_i^2=j(j+1)I\), and \(\|J_i\|_{\rm op}=j\).
Take

\[
B_i=\frac tjJ_i\quad(1\le i\le3),
\qquad
B_i=0\quad(4\le i\le9).
\tag{29}
\]

Then

\[
a(B)=t,
\qquad
|B|^2=nt^2\frac{j+1}{j},
\qquad
\kappa(B)^2=nt^4\frac{j+1}{j^3}.
\tag{30}
\]

Every unit vector \(u\) satisfies
\(\sum_{i=1}^3\langle u,J_i u\rangle^2\le j^2\).
Indeed, rotate its real expectation vector to the third axis using the unitaries generated by the \(J_i\); the third expectation is then bounded by \(\|J_3\|_{\rm op}=j\).
For any orthonormal basis, therefore, the squared Hilbert–Schmidt norm of the simultaneous diagonal parts of the three \(J_i\) is at most \(nj^2\).
For a fixed basis those diagonal parts are the nearest diagonal matrices. Simultaneous diagonalization of an arbitrary commuting competitor consequently gives

\[
\boxed{
r(B)^2\ge\frac{t^2}{j}.
}
\tag{31}
\]

We next obtain a lower bound for the full bosonic vacuum energy without a representation-decomposition theorem. For each of the six fluctuation components \(Y_a\), \(4\le a\le9\), the map \(\mathcal L_B\) contains the three components \([B_i,Y_a]_R\), \(i\le3\). For a traceless Hermitian \(C\), diagonalizing \(C\) gives the elementary real-Hermitian trace identity

\[
\operatorname{Tr}_{\operatorname{Herm}_0(n)}
\operatorname{ad}_C^*\operatorname{ad}_C
=\sum_{p,q}(\lambda_p-\lambda_q)^2
=2n\operatorname{Tr}C^2.
\tag{32}
\]

Thus the six mutually orthogonal transverse coordinate sectors imply

\[
\operatorname{Tr}\Omega_B^2
\ge12n|B|^2
=12n^2t^2\frac{j+1}{j}.
\tag{33}
\]

Since \(\|\Omega_B\|_{\rm op}\le8t\), every eigenvalue obeys
\(\omega^2\le8t\,\omega\), and hence

\[
\boxed{
E_{\rm B}(B)=\frac12\operatorname{Tr}\Omega_B
\ge\frac34n^2t\frac{j+1}{j}.
}
\tag{34}
\]

The fluctuation \(Y=0\) is admissible in the tube. Equations (30) and (34) give

\[
\frac{(N/2)\kappa_L(B)^2}{E_{\rm B}(B)}
\le
\frac{(N/2)\kappa(B)^2}{E_{\rm B}(B)}
\le\frac{2\Lambda}{3}\frac{t^3}{j^2}.
\tag{35}
\]

Choose \(t=j^\alpha\) with

\[
\frac12<\alpha<\frac23.
\tag{36}
\]

Then (31) yields \(r(B)\ge j^{\alpha-1/2}\to\infty\), whereas the right side of (35) tends to zero. For all sufficiently large \(j\),

\[
\boxed{P_L(B)=0\quad\text{and}\quad r(B)\longrightarrow\infty.}
\tag{37}
\]

This is an obstruction to the particular scalar vacuum-floor weight (13). It is not a lower bound on the local heat trace and does not exclude a sharper displacement estimate that retains oscillator cancellation mode by mode. The explicit useful conclusion is the high-curvature weighted-cover mechanism (21)–(27), with the global obstruction (37) recorded rather than hidden.
