# Normal screen cutoff obstruction

The Casimir cutoff used by the finite-degree normal screen does not give a rank-uniform lower bound on its Gram matrix after a fixed operator-norm tube cutoff. An explicit permitted highest weight loses almost all its Gaussian mass, even at a corner where the actual normal frame preserves every color row and the adaptive Gaussian is scalar. Flavor averaging does not remove this obstruction.

The complete [entry](../ENTRY.md) and [problem](../input/problem.md) were read. The carrier and charge conventions are those of [Adaptive partial screen](radial-screen-control.md), and the actual frame and static dilation are those of [Normal screen frame](normal-screen-frame.md) and [Normal screen moment](normal-screen.md). This result concerns a proposed uniform cutoff estimate, not the actual Gibbs distribution of these charges or the physical BFSS limits.

Equations (1)–(17), their domain extensions, and the fixed-rank continuity statement pass the complete [independent review](normal-screen-cutoff-obstruction-review.md).

## Admissible base

Fix \(2\le q\le n/32\), put \(M=n+q\), and choose one bounded traceless expander tuple \(E^{(q)}\) from the [spectator construction](spectator-rotor.md#expander-background). Thus, with constants \(B_0,\gamma>0\) independent of \(q\),

\[
\max_I\|E_I\|_{\rm op}\le B_0,\qquad
\sum_I\|[E_I,H]\|_{\rm HS}^2
\ge\gamma\|H\|_{\rm HS}^2
\quad(\operatorname{Tr}H=0).
\tag{1}
\]

Take the specific base \(A_I=0\), \(B_I=\Lambda E_I\), with \(\Lambda>0\). It is traceless and lies in every positive corner radial core. Its adjoint gap is at least \(g=\Lambda^2\gamma\). Its cross gap is also bounded below independently of the ranks. Indeed, for a unit vector \(v\in\mathbb C^q\), let \(P_v=vv^*\). Then

\[
\begin{aligned}
2\sum_I\bigl(\|B_Iv\|^2-|\langle v,B_Iv\rangle|^2\bigr)
&=\sum_I\|[B_I,P_v]\|_{\rm HS}^2\\
&\ge \Lambda^2\gamma(1-q^{-1}).
\end{aligned}
\tag{2}
\]

Consequently \(\sum_I B_I^2\ge\Lambda^2\gamma/4\). Since \(L_I Z=-ZB_I\), the cross gap satisfies

\[
L^*L\ge c1,\qquad c=\Lambda^2\gamma/4.
\tag{3}
\]

The [global reach theorem](fixed-spectator-reach.md) therefore permits every normal vector with \(a(Y)=\max_I\|Y_I\|_{\rm op}<\Lambda\sqrt\gamma/96\). In particular a proposed support width \(a=\kappa\Lambda\sqrt{q/n}\), with \(\kappa<\sqrt\gamma/96\), is strictly inside its guaranteed cone.

At this base every \(L_I\) acts trivially on the left color factor. All projections, generators, and propagators defining the actual Kato frame have the same property. With \(r=8q\), that frame is therefore

\[
\mathcal V(0)=1_n\otimes v_B:
\mathbb C^n\otimes\mathbb C^{8q}
\longrightarrow\mathbb C^n\otimes\mathbb C^{9q},
\qquad v_B^*v_B=1.
\tag{4}
\]

In particular it preserves the Euclidean norm of every color row. The static adaptive matrix \(F_A=\mathcal V(A)^*W_A^2\mathcal V(A)\) in the moment source equals \(\omega_0^2 1\) here, so its dilation is exactly a scalar oscillator frequency \(\omega_0\). The argument below allows any positive scalar frequency \(\omega\), including a frequency depending on the ranks.

## Permitted carrier

Use the center-neutral highest weight

\[
\lambda^{(L)}=(L,0,\ldots,0,-L),\qquad
C_{\lambda^{(L)}}=2L^2+2(n-1)L,
\qquad L>8q.
\tag{5}
\]

Set \(K=L-8q\). The actual clipped carrier in the partial-screen construction has \(K\) positive bosons in color row \(1\), \(K\) negative bosons in color row \(n\), and a fermionic highest vector containing all \(8q\) positive flavors in row \(1\) and all \(8q\) negative flavors in row \(n\). For example its normalized bosonic highest vector may be written

\[
\psi_{\rm b}
=\frac{(a_{1f}^\dagger)^K(b_{nh}^\dagger)^K}{K!}\Omega,
\tag{6}
\]

where \(f\) belongs to the original first four spatial species and \(h\) to the next four. The two orientations have equal degree, including the fermionic part, so the relative block \(U(1)\) charge is zero. The tensor product highest vector generates precisely the Cartan component \(V_{\lambda^{(L)}}\). Using the conjugate carrier changes nothing because this particular weight is self-conjugate.

In the frequency-\(\omega\) position realization on \(M_{n,r}(\mathbb C)\), the vacuum density is proportional to \(\exp(-2M\omega\|Z\|_{\rm HS}^2)\). The row-\(1\) polynomial in (6) is homogeneous of degree \(K\) in one complex orientation, and row \(n\) has the conjugate orientation. Radial integration in \(\mathbb C^r\) gives the exact independent laws

\[
2M\omega R_1^2,\ 2M\omega R_n^2
\quad\hbox{are independent }\operatorname{Gamma}(r+K,1)
=\operatorname{Gamma}(L,1),
\qquad
R_i^2=\sum_{f=1}^{r}|Z_{if}|^2.
\tag{7}
\]

This does not require the particular monomial in (6). Every homogeneous degree-\(K\) polynomial in that row has the same radial law after normalization. A common coordinate flavor rotation \(g\in U(r)\) keeps each polynomial in its own color row, preserves its degree and orientation, and keeps the two row variables independent. Thus (7) holds before and after every rotation used by the flavor average.

The frame (4) preserves both row radii. For the nine physical cross matrices \(Z_I\), any normal-tube cutoff supported in \(a(Y)\le a\) necessarily obeys

\[
R_i^2=\sum_{I=1}^{9}\|e_i^*Z_I\|^2
\le 9a^2
\quad(i=1,n),
\tag{8}
\]

because the operator norm of a cross block is at most the operator norm of the corresponding full Hermitian matrix. Extra normal spectator or scalar coordinates cannot weaken this necessary condition.

## Gram estimate

Let \(J_g:V_{\lambda^{(L)}}\to L^2(\ker L^*)\otimes\mathcal F_{\rm cross}\) be the exact carrier isometry at \(A=0\), with its scalar dilation and a fixed flavor rotation \(g\). Let \(0\le\chi\le1\) be any color-invariant multiplication cutoff supported in \(a(Y)\le a\). One may also tensor \(J_g\) with a fixed normalized, color-trivial state in the other normal variables and let \(\chi\) depend on all those variables.

Because \(A=0\), the normal fiber and cutoff are invariant under \(SU(n)\). The frame, scalar dilation, and flavor rotation intertwine that action. Schur's lemma therefore gives

\[
G_{\lambda,g}(0):=J_g^*\chi^2J_g
=g_{\lambda,g}\,1_{V_{\lambda^{(L)}}},
\qquad 0\le g_{\lambda,g}\le1.
\tag{9}
\]

Evaluate the scalar on the highest vector. Equations (7)–(8) imply the uniform upper bound

\[
\boxed{\quad
g_{\lambda,g}\le
\left[\Pr\{\operatorname{Gamma}(L,1)\le x\}\right]^2,
\qquad x=18M\omega a^2.
\quad}
\tag{10}
\]

It holds for every flavor rotation separately, hence also for their average and for arbitrary external correlations with this carrier. If the cutoff is not invariant, the same highest-vector estimate still excludes a uniform positive operator lower bound, although the scalar conclusion (9) need not hold.

For \(0<x<L\), the Laplace transform of a Gamma variable and the choice \(t=L/x-1\) give

\[
\Pr\{\operatorname{Gamma}(L,1)\le x\}
\le \inf_{t>0}e^{tx}(1+t)^{-L}
=\exp\left[-L\left(\log\frac Lx-1+\frac xL\right)\right].
\tag{11}
\]

Now fix \(0<\zeta<1/32\), take \(q_n=\lfloor\zeta n\rfloor\), and put \(L_n=\lfloor q_n\sqrt n\rfloor\). For all sufficiently large \(n\), \(L_n>8q_n\) and

\[
C_{\lambda^{(L_n)}}
\le 32nq_n^2=:R_n.
\tag{12}
\]

This is exactly an allowed hard Casimir cutoff of the partial-screen construction, since \(q_n=\sqrt{R_n/(32n)}\). Its two bosonic partitions each have only one row, so no row-count restriction excludes it.

For rank-independent \(\Lambda,\omega,\kappa>0\) and \(a_n=\kappa\Lambda\sqrt{q_n/n}\), the ratio \(x_n/L_n\) tends to zero. More precisely, (10)–(11) imply

\[
\log\|G_{\lambda^{(L_n)},g}(0)\|
\le -L_n\log n+O_{\zeta,\Lambda,\omega,\kappa}(L_n).
\tag{13}
\]

Thus no positive Gram lower bound independent of \(n\) follows from the permitted charge cutoff, the radial core, the genuine normal frame, the static adaptive squeeze, and flavor averaging. The conclusion remains true even if the tube width is any other positive constant independent of \(n\).

For a smooth bounded cutoff varying smoothly with the base, this is not merely a failure on a measure-zero corner. At each fixed rank the selected carrier is finite-dimensional, the gap remains positive near \(A=0\), and the frame and dilation vary continuously in the Hilbert-space norm on that carrier. Bounded multiplication and dominated convergence make its cutoff Gram matrix continuous there. Every strict small-norm bound at \(A=0\) therefore persists in an open corner neighborhood, although the neighborhood need not have a rank-independent radius. This supplies no lower bound on the actual Gibbs weight of that neighborhood; in particular a charged corner section may vanish at the symmetric point.

## Frequency requirement

The precise condition in the preceding argument is \(x_n/L_n\to0\). More generally, any \(\limsup_n x_n/L_n<1\) gives exponential Gram decay in \(L_n\). Hence one cannot repair this estimate by a scalar frequency for which \(M\omega_n a_n^2=o(L_n)\).

A necessary quantitative condition for \(g_{\lambda,g}\ge\delta>0\) follows already from the mean \(L\) and variance \(L\) of the Gamma variable. If \(x<L\), Chebyshev's inequality and (10) imply \(\sqrt\delta\le L/(L-x)^2\). The resulting bound, also valid when \(x\ge L\), is

\[
\omega\ge
\frac{L-\delta^{-1/4}\sqrt L}{18Ma^2}.
\tag{14}
\]

For the sequence (12) and the displayed tube width, this requires \(\omega_n\gtrsim_{\delta,\zeta,\kappa}\sqrt n/\Lambda^2\). The uncut scalar-frequency carrier then has cross kinetic energy

\[
\langle T_{\rm cross}\rangle
=\frac{\omega_n}{2}(nr+2K)
\ge 4nq_n\omega_n.
\tag{15}
\]

At fixed \(\zeta,\Lambda\), this lower estimate for that uncut Gaussian construction grows faster than \(n^2\). Equation (15) does not bound the kinetic energy of a separately redesigned compactly supported carrier, and an inverse Gram bound alone does not determine the energy after cutoff normalization.

## Angular cost

There is a useful lower bound for any compactly supported replacement carrying this charge using the cross bosons and the complete physical cross-fermion space. It is much smaller than the isotropic Gaussian cost just found.

Let \(H=\operatorname{diag}(1,0,\ldots,0,-1)/\sqrt2\), so \(\operatorname{Tr}H^2=1\). The total highest-weight charge is \(\lambda^{(L)}(H)=\sqrt2L\). The full cross fermions consist of \(8q\) fundamental and \(8q\) antifundamental exterior flavors. Their maximal \(H\)-charge is \(8\sqrt2q\); the normal-order scalar shift vanishes because \(H\) is traceless. Consequently a total highest vector \(\psi\) satisfies

\[
\|J_{H,\rm b}\psi\|^2
\ge 2(L-8q)^2\|\psi\|^2.
\tag{16}
\]

At the color-factorized base (4), its bosonic charge generator is the Euclidean vector-field derivative \(-i\,v_H\cdot\nabla\), where
\(\|v_H\|^2=(R_1^2+R_n^2)/2\le9a^2\) on the support. The actual cross kinetic coefficient is \(1/(4M)\), because the full Hermitian cross-block norm is twice the complex Hilbert–Schmidt norm. Pointwise Cauchy–Schwarz therefore proves

\[
\boxed{\quad
\langle\psi,T_{\rm cross}\psi\rangle
\ge\frac{(L-8q)^2}{18Ma^2}\|\psi\|^2.
\quad}
\tag{17}
\]

The statement first holds on smooth compactly supported highest vectors, and extends to the corresponding kinetic form domain with the same support. For an exact equivariant copy of \(V_{\lambda^{(L)}}\), the compressed invariant kinetic form is scalar, so the same lower bound holds on the whole copy. If additional charged corner fermions are used as part of a different screen, their charge allowance must be included; (17) is the cross-only screening statement.

For \(L_n\sim q_n\sqrt n\) and \(a_n^2=\kappa^2\Lambda^2q_n/n\), the right side of (17) has order \(\zeta n^2/\Lambda^2\). In particular this lower bound is compatible with a small normalized interface cost as \(\zeta\downarrow0\). The obstruction is to a uniform cutoff Gram estimate for the present Gaussian carrier; it does not rule out a different compactly supported carrier, a sharper charge restriction justified from the actual input state, or a physical rank comparison.
