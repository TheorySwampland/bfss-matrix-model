# SU(3) evanescent collar lift

Date: 2026-10-23. Batch: 092. An explicit finite correction of the free, exact-energy Poisson field gives a compact lift on both sides of the unit physical sphere. At spherical degree \(L\ge256\sqrt{1+M}\), its actual physical source residual is at most \(2^{12}e^{-L/512}\) times the boundary \(L^2\) norm. The correction retains every Clifford component and physical constraint. Its finite degree spread is stated exactly; no unknown exterior branch is removed.

The research [entry](../ENTRY.md) was read fully. The full physical matching problem and spherical norm are those of [high boundary inverse](su3-high-boundary-inverse.md). The fixed matrix-potential and switch bounds are those used in [exterior conormal height](su3-exterior-conormal-height.md). This note supplies the compact lift used by [exponential boundary return](su3-exponential-boundary-return.md). These new deductions await independent review.

## Actual collar

Write \(r=\rho\), \(\Sigma=S^{71}\), and use the full physical SU(3) Hamiltonian

\[
H=A_0+W,\qquad A_0=-\tfrac12\Delta,\qquad
W=V+F,\qquad
\mathcal A_-=(1/2,1),\quad \mathcal A_+=(1,2).
\tag{1}
\]

Both collars lie in the flat physical core of the retained construction. On their union, \(\|W(X)\|\le72\). The quartic scalar \(V\) changes full spherical degree by at most four; the linear Clifford multiplication \(F\) changes it by at most one. Thus multiplication by \(W\) has exact spherical bandwidth at most four. These are full spherical degrees, not ordinary Spin(9) labels. Radial operations and the scalar Laplacian commute with the physical gauge action, parity and the prescribed conjugation sign.

Set

\[
p=1+M,\quad z=E+i\zeta,\quad
0\le E\le M,\quad0<\zeta\le1,\qquad
L\in\mathbb N,\quad L\ge256\sqrt p,
\quad K=\lfloor L/2\rfloor,\quad N=\lfloor L/16\rfloor.
\tag{2}
\]

Let \(Q_K\) retain degrees \(\ell\ge K\), and initially take smooth physical boundary data \(h\) in degrees \(\ell\ge L\). The boundary norms use \(A_\Sigma=(1-\Delta_\Sigma)^{1/2}\), so \(\|h\|_{H^{1/2}}=\|A_\Sigma^{1/2}h\|\).

## Weighted free inverse

On either annulus impose Dirichlet conditions at both ends and define the free high-degree inverse and radial weight by

\[
R_K^\pm(z)
=\left.(A_{0,D}^\pm-z)^{-1}\right|_{Q_K},
\qquad
\phi_\pm(r)=\frac L{16}|r-1|.
\tag{3}
\]

The inverse in (3) is only used on the indicated free high-degree subspace. No inverse of an uncompressed free annulus operator at a possibly resonant energy is assumed. For a zero-boundary vector \(v\in Q_K\), put \(w=e^{\phi_\pm}v\). Since \(r\le2\) and
\(K(K+70)\ge(L-1)(L+139)/4\ge L^2/4\), weighted integration by parts gives

\[
\begin{aligned}
\operatorname{Re}\langle e^{\phi_\pm}v,
 e^{\phi_\pm}(A_0-z)v\rangle
&=\tfrac12\|\nabla w\|^2
 -\tfrac{L^2}{512}\|w\|^2-E\|w\|^2\\
&\ge\left(\frac{15}{512}-\frac1{65536}\right)L^2\|w\|^2
\ge\frac{L^2}{64}\|w\|^2.
\end{aligned}
\tag{4}
\]

The corresponding gradient estimate follows from the first line of (4) and \(e^\phi\nabla v=\nabla w-w\nabla\phi\). In particular,

\[
\boxed{\begin{aligned}
\|e^{\phi_\pm}R_K^\pm(z)f\|
&\le64L^{-2}\|e^{\phi_\pm}f\|,\\
\|e^{\phi_\pm}\nabla R_K^\pm(z)f\|
&\le32L^{-1}\|e^{\phi_\pm}f\|.
\end{aligned}}
\tag{5}
\]

The same inequalities hold with \(\overline z\). The constants in (4)--(5) do not count angular, gauge or Clifford multiplicities.

## Exact-energy initial lift

For degree \(\ell\), the zero-energy free Poisson multipliers, with trace one at \(r=1\) and zero at the other annular boundary, are

\[
\begin{aligned}
t^+_\ell(r)
&=\frac{r^{-\ell-70}-2^{-2\ell-70}r^\ell}
 {1-2^{-2\ell-70}},\\
t^-_\ell(r)
&=\frac{r^\ell-2^{-2\ell-70}r^{-\ell-70}}
 {1-2^{-2\ell-70}}.
\end{aligned}
\tag{6}
\]

Let \(u_0^\pm=P_0^\pm h\) be the associated free harmonic fields. On the outer annulus, \(0\le t^+_\ell\le2r^{-\ell-70}\) and \(r-1\le2\log r\). On the inner annulus, \(0\le t^-_\ell\le2r^\ell\) and \(1-r\le-\log r\). With the actual radial density \(r^{71}dr\), these inequalities give

\[
\|e^{\phi_\pm}u_0^\pm\|
\le2L^{-1/2}\|h\|.
\tag{7}
\]

Define the exact-energy free Poisson field by

\[
g_0^\pm=u_0^\pm+zR_K^\pm(z)u_0^\pm,
\qquad
(A_0-z)g_0^\pm=0,
\qquad
g_0^\pm|_\Sigma=h.
\tag{8}
\]

Its other annular trace is zero. Since \(|z|\le p\), (5) and (7) give the first bound below. For the second, the zero-energy outward normal derivative at \(r=1\) has eigenvalue at most \(2(\ell+70)\) on either annulus. Weighted integration by parts therefore bounds \(\|\nabla(e^{\phi_\pm}u_0^\pm)\|\) by \(2\|h\|_{H^{1/2}}\). The term involving \(\nabla\phi_\pm\), followed by the \(zR_K^\pm(z)u_0^\pm\) term, yields

\[
\boxed{\begin{aligned}
\|e^{\phi_\pm}g_0^\pm\|&\le3L^{-1/2}\|h\|,\\
\|e^{\phi_\pm}\nabla g_0^\pm\|&\le4\|h\|_{H^{1/2}}.
\end{aligned}}
\tag{9}
\]

The second estimate is a boundary \(H^{1/2}\) estimate. A bound on the whole gradient by boundary \(L^2\) alone is not asserted.

## Finite physical correction

Let \(\beta=128\), and on each annulus define

\[
g_j^\pm=-R_K^\pm(z)Wg_{j-1}^\pm
\quad(1\le j\le N),\qquad
s_N^\pm=\sum_{j=0}^N g_j^\pm,
\qquad
\varepsilon=64\beta L^{-2}\le\tfrac18.
\tag{10}
\]

Every \(g_j^\pm\) is supported in degrees \(\ell\ge L-4j\ge3L/4\). Consequently the \(Q_K\) compression in (10) never discards a component. In particular, telescoping uses the actual differential expression, and gives

\[
(H-z)s_N^\pm=Wg_N^\pm.
\tag{11}
\]

The weighted estimates are

\[
\begin{aligned}
\|e^{\phi_\pm}g_j^\pm\|
&\le3L^{-1/2}\varepsilon^j\|h\|,\\
\|e^{\phi_\pm}s_N^\pm\|
&\le4L^{-1/2}\|h\|,\\
\sum_{j=1}^N\|e^{\phi_\pm}\nabla g_j^\pm\|
&\le128\beta L^{-3/2}\|h\|.
\end{aligned}
\tag{12}
\]

Thus only the bounded physical \(W\), rather than the parent energy, occurs in each finite correction. Exact energy dependence stays in the diagonal free Poisson field and inverse.

## Compact cutoff and actual residual

Use the smooth switch \(S\), with \(S=0\) on \((-\infty,0]\), \(S=1\) on \([1,\infty)\), \(|S'|\le3\), and \(|S''|\le12\). Set

\[
\chi_-(r)=S(8r-6),\qquad
\chi_+(r)=1-S(8r-9),\qquad
U_\pm=\chi_\pm s_N^\pm.
\tag{13}
\]

Extend \(U_-\) by zero toward the origin and \(U_+\) by zero to the rest of the exterior. Both have trace \(h\) at \(\Sigma\). Their derivative supports are respectively \([3/4,7/8]\) and \([9/8,5/4]\), at distance at least \(1/8\) from \(\Sigma\). On both supports,
\(|\nabla\chi_\pm|\le24\) and \(|\Delta\chi_\pm|\le4096\).
The exact source in the open physical ball or exterior is

\[
\boxed{
r_\pm=(H-z)U_\pm
=\chi_\pm Wg_N^\pm
-\nabla\chi_\pm\cdot\nabla s_N^\pm
-\tfrac12(\Delta\chi_\pm)s_N^\pm.
}
\tag{14}
\]

This includes both cutoff derivative terms. It is an \(L^2\) source away from the boundary; zero extension through the unit sphere is not performed in (14).

For completeness, choose a radial test cutoff equal to one on the derivative support of \(\chi_\pm\), with derivative bounded by \(64\), supported at distance at least \(1/16\) from \(\Sigma\). Such a cutoff can be supported on \((11/16,15/16)\) inside and \((17/16,21/16)\) outside. The free exact-energy equation and its Caccioppoli identity yield

\[
\|\nabla g_0^\pm\|_{\operatorname{supp}\nabla\chi_\pm}
\le3(128+\sqrt{2E})L^{-1/2}e^{-L/256}\|h\|.
\tag{15}
\]

Using (12) for the remaining derivative terms bounds the cutoff part of (14) by
\([17408L^{-1/2}+72\sqrt{2E}L^{-1/2}+3072\beta L^{-3/2}]e^{-L/256}\|h\|\).
Since \(\sqrt E\le L/256\), \(\beta\le L^2/512\) and \(L\ge256\), this is at most \(75\sqrt L e^{-L/256}\|h\|\), hence at most \(1200e^{-L/512}\|h\|\).
The remaining finite-series source obeys
\(3\beta L^{-1/2}\varepsilon^N\|h\|\le e^{-L/32}\|h\|\), using \(N\ge L/32\).
Consequently the direct-sum pair satisfies

\[
\boxed{\begin{aligned}
\|(U_-,U_+)\|&\le8L^{-1/2}\|h\|,\\
\|(U_-,U_+)\|_{H^1}&\le16\|h\|_{H^{1/2}},\\
\|(r_-,r_+)\|&\le2^{12}e^{-L/512}\|h\|.
\end{aligned}}
\tag{16}
\]

All lift terms have degree at least \(L-4N\ge3L/4\). Every residual term has degree at least \(L-4(N+1)\ge L/2\). Radial cutoff differentiation introduces no lower degree. These are exact finite-support statements in degree; there is no omitted small low-degree tail.

## Local conormal size

This optional consequence identifies the energy-independent size of the local off-diagonal term. On either annulus the exact free-\(z\) Poisson map on all boundary degrees \(\ell\ge K\) has unweighted \(L^2\) norm at most \(6L^{-1/2}\), by (6)--(8) with \(K\ge L/3\). Green's identity therefore bounds the outward conormal at \(\Sigma\) of \(R_K^\pm(z)f\) by \(6L^{-1/2}\|f\|\). The sum of all correction terms is

\[
\sum_{j=1}^N g_j^\pm
=-R_K^\pm(z)W\sum_{j=0}^{N-1}g_j^\pm,
\qquad
\left\|\tfrac12\partial_{n_\pm}
\sum_{j=1}^N g_j^\pm\right\|
\le1728L^{-1}\|h\|.
\tag{17}
\]

The conormal in (17) has degree at least \(3L/4\). Its \(H^{-1/2}\) norm gains at most \(2L^{-1/2}\), while \(\|h\|\le L^{-1/2}\|h\|_{H^{1/2}}\). Let \(\Pi_{<L}\) denote the cut in full spherical degree. Since the initial free-\(z\) conormal is degree diagonal, and the compact cutoff is one near \(\Sigma\), the sum of the two local conormals satisfies

\[
\boxed{
\left\|\Pi_{<L}\sum_{\pm}
\tfrac12\partial_{n_\pm}U_\pm\right\|_{H^{-1/2}}
\le2^{13}L^{-2}\|h\|_{H^{1/2}}.
}
\tag{18}
\]

Here the inner normal is \(+\partial_r\), and the exterior normal is \(-\partial_r\). Equation (18) controls the local lift, before the actual global Dirichlet correction. It is not a bound on the physical matching operator by itself.

## Full physical completion

Let \(H_{-,D}\) be the full physical ball Dirichlet operator and \(H_{+,D}\) the full physical exterior Dirichlet operator. The exact physical Poisson fields are

\[
\mathcal P_\pm(z)h
=U_\pm-(H_{\pm,D}-z)^{-1}r_\pm.
\tag{19}
\]

The actual self-adjoint resolvent bound, without a child projection or outgoing hypothesis, gives

\[
\boxed{
\|(\mathcal P_-(z)h,\mathcal P_+(z)h)-(U_-,U_+)\|
\le2^{12}\zeta^{-1}e^{-L/512}\|h\|.
}
\tag{20}
\]

Start with smooth physical boundary data in the high-degree range. The lift and source maps extend continuously in boundary \(L^2\); (19) then gives the Poisson field by transposition. For an ordinary form-domain trace assertion, retain \(h\in H^{1/2}\), where (16) and the Dirichlet correction justify the usual trace and Green identities. The full exterior correction may contain arbitrary lower degrees and every physical child or parent branch. They are all included in (19)--(20).

This construction makes the remote return exponentially small before multiplication by the actual inverse height. It does not establish a real-axis outgoing inverse, a radiation lower bound, or an inverse for the remaining low-frequency physical matching block.
