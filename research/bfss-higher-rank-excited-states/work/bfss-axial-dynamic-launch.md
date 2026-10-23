# BFSS axial dynamic launch enclosure

Date: 2026-10-23. Batch: 086. Status: a certified enclosure of a previously omitted slow-acceleration coefficient in the canonical turning-section launch, and the next central shear/cubic momentum jet. The unit [ENTRY](../ENTRY.md) was reread in full. The [dynamical cubic-jet derivation](bfss-axial-port-dynamical-cubic-jet.md) fixes the gauge and proves the source formula. The [earlier bounded flight](bfss-axial-port-flight.md) is an input; it is not rerun. This calculation bounds coefficients, not the complete nonlinear launch remainder.

The new correction changes the sign of the cubic coefficient multiplying \(x^2y\) in the physical cubic position. In the orthogonal canonical gauge,

$$
\rho_{\rm cell}\simeq-0.0667491573,\qquad
\rho_{\rm dyn}\simeq+0.1092332176.
\tag{1}
$$

It affects the physical cubic momentum at the central port \(y=0\), even though the corresponding position correction vanishes there. The frozen sixth-cell calculation remains valid as a static variational object; its previous identification with the canonical Hamiltonian sixth coefficient has been withdrawn in [the corrected note](core-axial-sixth-cell.md).

## Missing dynamical response

Use unit-amplitude functions

$$
q''=-2q^3,\quad q'^2=1-q^4,\quad
\mu=\langle q^2\rangle,\quad
U=(-\partial_t^2)^\dagger q,\quad k_0=\langle qU\rangle,
$$

$$
W'=q^2-\mu,\quad W(0)=0,\qquad
g=-q'-qW,\qquad K=q^3-q'W.
\tag{2}
$$

The cubic Floquet pair is \(b=qy+gP_c\), \(p_b=q'y+KP_c\). At \(P_c=0\), its velocity still differentiates through \(\dot P_c=-\mathcal V_{4,y}\). Thus the actual cubic configuration response satisfies

$$
B_{3,b}=W_{3,b}+\psi\,\mathcal V_{4,y},
\qquad
\psi=J_b^\dagger C,\qquad
J_b=-\partial_t^2-2q^2,
$$

$$
C=(\mu+\mu^{-1})q-2g'
=(\mu^{-1}-\mu)q-2K,\qquad
\langle qC\rangle=\langle q\psi\rangle=0,
\qquad
\mathcal V_{4,y}=-18\mu x^2y+3y^3.
\tag{3}
$$

Here \(W_3\) is the frozen-cell solution. All functions in (3) are even and half-antiperiodic. The gauge removes the full cubic configuration kernel: \(\langle B_{3,s}\rangle=\langle qB_{3,b}\rangle=0\). A time-independent cubic coordinate change and its cotangent momentum change impose this condition canonically. It is an additional normalization beyond choosing nonresonant Lie generators with zero fast mean.

The relevant turning-section coefficients are

$$
\alpha=\frac{\sqrt3}{2}U(0),\qquad
\beta=\frac5{\sqrt3},\qquad
\sigma=\frac32\left((-\partial_t^2)^\dagger(qU-k_0)\right)(0),
$$

$$
\rho_{\rm cell}=\frac52\left(U(0)-\frac{k_0}{\mu}\right),
\qquad
\rho_{\rm dyn}=\rho_{\rm cell}-18\mu\psi(0).
\tag{4}
$$

At general amplitude \(A\), the central configuration and momentum jets are

$$
s=x+\frac{\alpha x^2}{A}+\frac{\sigma x^3}{A^2}
+O_{\rm w}(4),\qquad b=0+O_{\rm w}(4)
\quad(y=0),
$$

$$
\boxed{\begin{aligned}
p_s&=\left[1-\frac{2\alpha x}{A}
+\frac{(4\alpha^2-3\sigma)x^2}{A^2}\right]P_s+O_{\rm w}(5),\\
p_b&=\left[1-\frac{\beta x}{A}
+\frac{(\beta^2-\rho_{\rm dyn})x^2}{A^2}\right]P_c+O_{\rm w}(5).
\end{aligned}}
\tag{5}
$$

Weights are one for \(Q\) and two for \(P\). The companion derivation retains the fast radial one-form and the time projection from canonical phase zero to \(p_r=0\); neither contributes another central normal momentum term at weight four.

## Enclosed value

The [new source](bfss-axial-dynamic-launch.py) uses python-flint 0.9.0 and Arb ball arithmetic at 224 bits. It reuses the accepted coefficient enclosure

$$
\mu\in0.4569465810444636+[-10^{-12},10^{-12}],\qquad
\kappa\in0.7266024339384262+[-10^{-12},10^{-12}],
\quad k_0=\frac23(\kappa-\tfrac14).
\tag{6}
$$

No earlier coefficient certificate or numerical trajectory is executed. The new task is the Green response (3) and the coefficient \(\sigma\). The [record](bfss-axial-dynamic-launch.json) gives the resulting enclosures. Convenient outward coarsenings are

$$
\boxed{\begin{aligned}
-0.021395933383&<\psi(0)<-0.021395933377,\\
0.0882423678230107&<\sigma<0.0882423678230108,\\
-0.06674915736&<\rho_{\rm cell}<-0.06674915724,\\
0.10923321754&<\rho_{\rm dyn}<0.10923321766.
\end{aligned}}
\tag{7}
$$

In particular, the slow-acceleration contribution \(-18\mu\psi(0)\) is positive, approximately \(0.1759823749\). The two momentum coefficients in (5) are approximately

$$
4\alpha^2-3\sigma\simeq1.0765277012451141,\qquad
\beta^2-\rho_{\rm dyn}\simeq8.2241001158.
\tag{8}
$$

The source does not treat agreement between two truncations as certification. It freezes one finite polynomial and bounds its residual against the full differential operator.

## Residual and point evaluation

Put \(K_e=K(1/2)\), \(\omega=\pi\sqrt2/(2K_e)\), and \(\nu=e^{-\pi}\). The standard Jacobi Fourier formulas already used in the cell give

$$
q(t)=\sum_{n\ge0}a_n\cos((2n+1)\omega t),\qquad
a_n=\frac{2\sqrt2\pi}{K_e}
\frac{\nu^{n+1/2}}{1+\nu^{2n+1}},
$$

$$
(q^2)_0=\mu,\qquad
(q^2)_{\pm2n}=\frac{2\pi^2}{K_e^2}
\frac{n\nu^n}{1-\nu^{2n}},\quad n\ge1.
\tag{9}
$$

The constants enclosure uses the binomial series

$$
K_e=\frac\pi2\sum_{n\ge0}
\left(\frac{\binom{2n}{n}}{4^n}\right)^2 2^{-n}.
\tag{10}
$$

Each positive term has ratio less than \(1/2\) to its predecessor, so twice the first omitted term bounds the tail. The source keeps 160 terms with Arb rounding. The integral definition also gives \(K_e\le\pi/\sqrt2\), hence \(\omega\ge1\).

Write \(q_N\) for 28 odd cosine modes and \(d_M\) for 28 nonconstant cosine modes of \(q^2\), with its constant \(\mu\) retained. Because

$$
C=q''+(\mu^{-1}-\mu)q+2q'W,
\tag{11}
$$

a finite Laurent polynomial \(\widetilde C\) is obtained by differentiating \(q_N\) and multiplying \(q_N'\) by the truncated primitive \(W_M\). If \(q_n,d_m\) are complex Fourier coefficients, the coefficient of \(q'W\) is the real convolution \(\sum_{n+m=\ell}(n/m)q_nd_m\), with \(m\ne0\). This avoids numerical time differentiation.

A twelve-mode bordered Galerkin solve suggests a finite even, half-antiperiodic polynomial \(v\). Its coefficients are frozen as exact dyadic midpoints. Define

$$
\widetilde R=\widetilde C+v''+2d_Mv,\qquad
R=C-J_bv,
\qquad
\widetilde v=v-\frac{\langle qv\rangle}{\mu}q.
\tag{12}
$$

The subtraction makes \(\widetilde v\perp q\) exactly and does not alter its residual, since \(J_bq=0\). Parseval's identity bounds \(\|\widetilde R\|_2\) from its finitely many Arb coefficients. The exact geometric Fourier tails in (9), including first and second derivatives, give bounds \(T_C\) for \(\|C-\widetilde C\|_\infty\) and \(T_d\) for \(\|q^2-d_M\|_\infty\). Consequently

$$
\|R\|_2\le\|\widetilde R\|_2+T_C+2T_d\|v\|_2
<3.917\cdot10^{-12}.
\tag{13}
$$

Every tail expression is explicit in the archived source. For example the leading \(q\) tail is bounded by \(2\sqrt2\pi\,\nu^{N+1/2}/[K_e(1-\nu)]\); derivative tails multiply this geometric sum by the corresponding first or second power of \((2n+1)\omega\). The recorded \(T_C\) is below \(3.078\cdot10^{-35}\), and \(T_d<9.451\cdot10^{-38}\). The accepted uncertainty in \(\mu\), rather than an unestimated Fourier tail, dominates (13).

On even half-antiperiodic functions, \(J_b\) is the quarter-period Neumann–Dirichlet problem. Its positive ground state is \(q\), with eigenvalue zero. The next eigenvalue is at least \(9\omega^2-2\ge7\). For \(e=\psi-\widetilde v\), the energy identity therefore gives

$$
\|e\|_2\le\frac{\|R\|_2}{7},\qquad
\|e'\|_2\le\|R\|_2\sqrt{\frac17+\frac2{49}}.
\tag{14}
$$

The odd Fourier frequencies imply

$$
|e(0)|\le\frac{\pi}{2\omega}\|e'\|_2
<2.201\cdot10^{-12}.
\tag{15}
$$

Combining (15) with the explicitly projected finite value \(\widetilde v(0)\) encloses \(\psi(0)\). Thus the singular kernel was neither inverted numerically nor omitted from the error estimate.

For \(\sigma\), the zero-mean inverse of \(-\partial_t^2\) is diagonal in Fourier coefficients. The new source evaluates \(q_NU_N\), then bounds the product tail and applies the elementary operator bound \(\|(-\partial_t^2)^\dagger f\|_\infty\le\pi^2\|f\|_\infty/(3\omega^2)\) to the projected error. This supplies the separate enclosure in (7).

## Effect on the previous representative

At \(A=3^{-1/4}\), \(x=\delta=1/16\), and the previously fixed \(\eta=-93/100\), the first terms absent from the quadratic point-map representative are

$$
\begin{aligned}
\Delta s_{\rm lead}&=\sigma\delta^3/A^2
\simeq3.73145177\cdot10^{-5},\\
\Delta p_{s,\rm lead}&=-3\sigma\delta^2P_s/A^2
\simeq6.50671902\cdot10^{-6},\\
\Delta p_{b,\rm lead}&=-\rho_{\rm dyn}\delta^2P_c/A^2
\simeq4.73301051\cdot10^{-6}.
\end{aligned}
\tag{16}
$$

The dynamical part alone contributes \(18\mu\psi(0)\delta^2P_c/A^2\simeq7.62521189\cdot10^{-6}\) to the last momentum. These are coefficients of the next Taylor correction, not bounds on the entire difference between the previous representative and the actual canonical launch. The old physical trajectory and its event record remain unchanged.

Adding the configuration and momentum terms in (5) would move the formal omissions to \(O(\delta^4)\) and \(O(\delta^5)\), respectively, in this gauge. It would not by itself improve the fast-action error beyond \(O(\delta^6)\): the complete canonical sixth Hamiltonian, including its momentum terms, remains unknown. The previous \(O(\delta^3)\), \(O(\delta^4)\), and conditional \(O(\delta^6)\) assertions remain valid because (16) lies inside the previously uncomputed orders.

## Remaining launch ball

A coefficient enclosure does not bound a nonlinear Taylor remainder. No positive-radius numerical ball around either representative is proved to contain all omitted canonical terms at \(\delta=1/16\). Such a statement requires a specified higher canonical construction with analytic remainder bounds, or a direct validated inverse chart. No return neighborhood is certified here, and no additional trajectory is used as a substitute for that containment.

The full physical germ still carries transverse variables, the complete Clifford transport, orbit covariance, and every rest output. The exact scalar factor and the new central coefficient do not define a reducing quantum subspace. The substantive advance is a certified missing momentum incidence and its canonical normalization, together with a correction of the frozen-cell interpretation. The complete source continuation and the original positive-point-spectrum question remain open.
