# Complete child low-energy current return

Date: 2026-10-20. Batch: 068. Status: an exact weighted factorization makes the low-child part of the full conic cutoff current small in its complete product return. The child derivative loses the cone-aperture gain but retains a small child-energy factor. Both terms of the charge current are included. The result applies at each fixed rank with the proved zero-energy input and, in particular, to the actual SU(3) child of the SU(4) problem. Spectral factors remain at both current endpoints; their transport through a physical reconstruction is a separate obligation. The new result awaits independent review.

The unit [ENTRY](../ENTRY.md) was read in full. The closed input is [low-energy spectral insertion](fixed-rank-low-energy-spectral-insertion.md), not a new proof of the zero-energy LAP. The [complete SU(3) band estimate](su3-complete-band-continuum-localization.md) gives a stronger unfiltered right-hand endpoint in that case. The uncompressed charge form estimate is developed separately in [complete child charge graph](complete-child-charge-graph-resolvent.md). The actual high-rank location of the unresolved response is [complete child Schur lift](su4-complete-child-schur-lift.md), equation (17).

## Actual low-child corner

Let \(h=q^2\ge0\) be one fixed-rank physical child Hamiltonian, with its actual self-adjoint supercharge \(q\). Put

$$
\rho=\langle X\rangle,\qquad
\Pi_0=\mathbf1_{\{0\}}(h),\qquad P=1-\Pi_0,
\qquad K=h+T_y,\qquad T_y=\frac12p_y^2.
\tag{1}
$$

An additional independent nonnegative spectator may be added to \(K\); it is unchanged by the cutoff below. The physical radius is gauge invariant. The exact first-order charge product rule gives

$$
[q,\rho]\in\mathcal B,\qquad \rho\Pi_0\in\mathcal B.
\tag{2}
$$

The first assertion uses the bounded gradient of \(\rho\); the second uses the established ground-state first moment. Neither assertion concerns a moment of a child continuum vector.

Choose a fixed real smooth spectral factor \(\psi\), equal to one on a sufficiently small interval \([0,\delta_*]\) and supported in the zero-energy neighborhood for which the accepted theorem applies. Put \(F_*=P\psi(h)\). The exact smooth-insertion and tensor theorem states

$$
\boxed{
\sup_{\operatorname{Im}z\ne0}
\|\rho^{-1}F_*(K-z)^{-1}F_*\rho^{-1}\|
\le C_*.
}
\tag{3}
$$

The constant is fixed before shrinking the child energy. It is important that the factor in (3) is this fixed \(\psi\), not a factor whose derivative grows as the later child window shrinks.

Take a fixed smooth real \(f\) with \(0\le f\le1\), equal to one near zero, and supported in \([0,1]\) on the nonnegative axis. For \(0<\delta\le\min(\delta_*,1)\), define

$$
F_\delta=P f(h/\delta).
\tag{4}
$$

The accepted zero-energy bound excludes positive child atoms in the fixed interval used here. Consequently \(F_\delta\) is the complete low-energy continuous child factor, including its arbitrarily small positive energies. It is a smooth contraction, not an orthogonal projection.

Let \(\kappa(T_y)\) be a fixed smooth compact kinetic-energy factor and put

$$
E_\delta=F_\delta\kappa(T_y).
\tag{5}
$$

The cap retains all center angular and internal multiplicities. For a parent window centered at \(\tau>0\), with total spectral factor \(g(K)\) supported in \([\tau-a,\tau+a]\), it can be chosen equal to one on \([0,\tau+a]\). Nonnegativity then gives the exact relation

$$
\kappa(T_y)F_\delta g(K)=F_\delta g(K).
\tag{6}
$$

Thus the cap may contain the entire actual low-child corner. It need not be moved through a spatial cutoff.

## Shifted spatial weight

For \(L\ge1\), write

$$
w_L=(\rho+L)^{-1}.
\tag{7}
$$

The small derivative estimate uses this weight rather than conjugation by \(\rho^{-1}\) alone. Set \(m(s)=s f(s^2)\) and \(n(s)=f(s^2)\). The spectral theorem gives

$$
qF_\delta=\sqrt\delta\,m(q/\sqrt\delta),
\qquad
F_\delta=n(q/\sqrt\delta)-\Pi_0.
\tag{8}
$$

The ground term disappears from the first identity. For a smooth compact scalar function \(b\), Fourier-Duhamel calculus and the first bound in (2) give

$$
\|[b(q),\rho]\|
\le C\int_{\mathbb R}|t|\,|\widehat b(t)|\,dt.
\tag{9}
$$

This follows initially on \(D(\rho)\) from the exact commutator of \(e^{itq}\) with \(\rho\), and extends boundedly. The scaled Fourier integrals in (8) are respectively constant and \(O(\delta^{-1/2})\). The ground contribution has norm at most \(2\|\rho\Pi_0\|\). Therefore

$$
\begin{aligned}
\|qF_\delta\|&\le C\sqrt\delta,
&
\|[qF_\delta,\rho]\|&\le C,\\
\|F_\delta\|&\le1,
&
\|[F_\delta,\rho]\|&\le C\delta^{-1/2}.
\end{aligned}
\tag{10}
$$

All constants are independent of \(\delta,L\). Using
\(w_L B w_L^{-1}=B+w_L[B,\rho]\)
on the common core, followed by bounded extension, proves

$$
\boxed{
\begin{aligned}
\|w_LqF_\delta w_L^{-1}\|
&\le C(\sqrt\delta+L^{-1}),\\
\|w_LF_\delta w_L^{-1}\|
&\le C(1+\delta^{-1/2}L^{-1}).
\end{aligned}
}
\tag{11}
$$

The apparently large factor in the second line will always be paired with an unweighted \(qF_\delta\) in the child-current term. It therefore produces \(L^{-1}\), not an inverse power of \(\delta\), in that term.

## Conic coefficient

Let \(r=\langle y\rangle\), \(0<\epsilon\le\epsilon_0\), and take the actual annular deep-cone cutoff

$$
\chi_{R,\epsilon}(X,y)
=\theta_R(y)\,\chi\!\left(\frac{\rho}{\epsilon r}\right),
\qquad L=\epsilon R\ge1.
\tag{12}
$$

Here \(\theta_R\) is supported in \(r\asymp R\), with its usual \(R^{-1}\) derivative bounds, and \(\chi\) equals one on a fixed initial interval and vanishes above a fixed larger value. The constants below may depend on these profiles but not on \(R,\epsilon,\delta\).

Define the actual charge and center coefficients

$$
a_{R,\epsilon}=[q,\chi_{R,\epsilon}],
\qquad b_{j,R,\epsilon}=[p_{y,j},\chi_{R,\epsilon}].
\tag{13}
$$

The child coefficient is supported where \(\rho\asymp\epsilon r\asymp L\). Hence

$$
\|a_{R,\epsilon}w_L^{-1}\|\le C.
\tag{14}
$$

The center derivative has size \(O(R^{-1})\), including the derivative of \(\theta_R\). Its support lies in \(\rho\le CL\), also for that annular derivative term. Consequently

$$
\|b_{j,R,\epsilon}w_L^{-1}\|\le C\epsilon.
\tag{15}
$$

Equations (14)--(15) concern bounded multiplication coefficients with their actual support. They do not assign spatial support to \(F_\delta\) or to a propagated response.

## Full compressed cutoff current

Keep the two endpoint factors in their displayed order and define

$$
\mathcal C_{\delta,R,\epsilon}
=E_\delta[K,\chi_{R,\epsilon}]E_\delta.
\tag{16}
$$

The first-order product rule, first as a form identity, is

$$
[K,\chi_{R,\epsilon}]
=q a_{R,\epsilon}+a_{R,\epsilon}q
+\frac12\sum_j
\bigl(p_{y,j}b_{j,R,\epsilon}
+b_{j,R,\epsilon}p_{y,j}\bigr).
\tag{17}
$$

Since \(E_\delta\) commutes with \(q,p_y\), both charge terms and both center terms are retained exactly. There is no commutation of \(a,b_j\) with a spectral factor.

On the dense domain of \(w_L^{-1}\), right multiplication in (17) gives the exact factorization

$$
\boxed{
\mathcal C_{\delta,R,\epsilon}=X_{\delta,R,\epsilon}w_L,
\qquad
\mathcal C_{\delta,R,\epsilon}^*=w_LX_{\delta,R,\epsilon}^*.
}
\tag{18}
$$

For example the two child terms in \(X\) are exactly

$$
\begin{aligned}
&(qE_\delta)(a_{R,\epsilon}w_L^{-1})
 (w_LE_\delta w_L^{-1}),\\
&E_\delta(a_{R,\epsilon}w_L^{-1})
 (w_LqE_\delta w_L^{-1}).
\end{aligned}
\tag{19}
$$

The center terms have the same form with \(q,a\) replaced by \(p_{y,j},b_j\) and the factor \(1/2\). The kinetic cap commutes with \(w_L\); moreover \(p_y\kappa(T_y)\) is bounded. Combining (11), (14), and (15) proves that \(X\) extends boundedly and

$$
\boxed{
\|X_{\delta,R,\epsilon}\|
\le C\nu_{\delta,L,\epsilon},
\qquad
\nu_{\delta,L,\epsilon}
=\sqrt\delta+L^{-1}
+\epsilon(1+\delta^{-1/2}L^{-1}).
}
\tag{20}
$$

This calculation also proves the bounded realization of (16). The child current alone, with \(E_\delta\) replaced by \(F_\delta\), satisfies the sharper factorization with
\(\nu_{\delta,L}=\sqrt\delta+L^{-1}\)
and does not need an outer kinetic cap.

The point of (19) is that neither of its terms is omitted. A bound only for \(qF_\delta(K-z)^{-1}F_\delta q\) would not by itself justify the current estimate.

## Actual complete product return

The fixed smooth factor in (3) satisfies \(F_*E_\delta=E_\delta\). Therefore the current itself has the exact two-sided property

$$
F_*\mathcal C_{\delta,R,\epsilon}
=\mathcal C_{\delta,R,\epsilon}
=\mathcal C_{\delta,R,\epsilon}F_*.
\tag{21}
$$

Inserting (18) and then (21), without moving a spatial weight through \(F_*\), gives

$$
\begin{aligned}
&
\mathcal C_{\delta,R,\epsilon}(K-z)^{-1}
\mathcal C_{\delta,R,\epsilon}^*\\
&\qquad
=X_{\delta,R,\epsilon}\,
w_LF_*(K-z)^{-1}F_*w_L\,
X_{\delta,R,\epsilon}^*.
\end{aligned}
\tag{22}
$$

Since \(w_L\rho=\rho/(\rho+L)\) is a contraction, (3) bounds the middle operator uniformly. This proves the new current-return estimate

$$
\boxed{
\sup_{\operatorname{Im}z\ne0}
\|\mathcal C_{\delta,R,\epsilon}(K-z)^{-1}
\mathcal C_{\delta,R,\epsilon}^*\|
\le C\nu_{\delta,L,\epsilon}^{\,2}.
}
\tag{23}
$$

The corresponding exact source-dual estimates are

$$
\boxed{
\begin{aligned}
\|\mathcal C_{\delta,R,\epsilon}(K-z)^{-1}F_*w_L\|
&\le C\nu_{\delta,L,\epsilon},\\
\|w_LF_*(K-z)^{-1}\mathcal C_{\delta,R,\epsilon}^*\|
&\le C\nu_{\delta,L,\epsilon}.
\end{aligned}
}
\tag{24}
$$

The original complete child and spectator resolvent remains in (22)--(24). The factor \(F_*\) is inserted by the exact range property of the current, not by modifying the child dynamics or by omitting a continuum component inside its low-energy range.

If \(L\sqrt\delta\ge1\), equations (20) and (23) give

$$
\boxed{
\sup_{\operatorname{Im}z\ne0}
\|\mathcal C_{\delta,R,\epsilon}(K-z)^{-1}
\mathcal C_{\delta,R,\epsilon}^*\|
\le C\bigl(\delta+\epsilon^2+L^{-2}\bigr),
\qquad L=\epsilon R.
}
\tag{25}
$$

The order of choice is explicit: first choose the fixed child window \(\delta\) and cone aperture \(\epsilon\), then take \(R\) large enough that \(\epsilon R\sqrt\delta\ge1\). This is not a bound uniform under an arbitrary joint scaling \(\delta\downarrow0\), \(R\to\infty\).

For the child-current part alone, (23) gives \(C(\delta+L^{-2})\) without the condition \(L\sqrt\delta\ge1\). Thus the loss of the factor \(\epsilon^2\) from the two child cutoff derivatives is repaired by low child energy, rather than by declaring those derivatives smaller.

## Complete point subtraction and endpoint scope

In the SU(3) application, let \(Q_M\) remove the complete actual finite child point space specified in the complete-band theorem. Since the support of \(F_\delta\) lies in the atom-free positive interval and its ground part was removed,

$$
Q_M\mathcal C_{\delta,R,\epsilon}
=\mathcal C_{\delta,R,\epsilon}
=\mathcal C_{\delta,R,\epsilon}Q_M.
\tag{26}
$$

Thus \(Q_M\) may be retained next to the complete resolvent in (23). The stronger unfiltered child endpoint also gives, for its bounded total real-energy range,

$$
\begin{aligned}
\|\mathcal C_{\delta,R,\epsilon}Q_M(K-z)^{-1}Q_Mw_L\|
&\le C_M\nu_{\delta,L,\epsilon},\\
\|w_LQ_M(K-z)^{-1}Q_M\mathcal C_{\delta,R,\epsilon}^*\|
&\le C_M\nu_{\delta,L,\epsilon}.
\end{aligned}
\tag{27}
$$

For other fixed ranks, (23)--(25) already follow from the fixed low-child input (3), without a positive inherited-threshold theorem for that child. No claim of a full unfiltered positive-band endpoint is needed there.

The theorem estimates a particular exact current placement. Replacing (16) by an unfiltered \([K,\chi]\), or moving \(F_\delta\) through \(\chi\), through an oblique reconstructed complement, or through a regular-reference product resolvent, produces additional terms not contained in (23). In particular the physical SU(4) residual contains \(Q_d(h_3+T_y-z)^{-1}\), with \(h_3=H_3+C_3C_3^*\); it is not the actual \(H_3+T_y\) inverse estimated here. The new smallness is available when the exact coherent construction supplies the displayed two low-child endpoints. The complementary child-energy sector and that physical transport remain separate tasks.
