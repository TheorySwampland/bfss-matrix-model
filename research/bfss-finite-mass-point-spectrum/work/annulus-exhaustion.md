# Annular exhaustion and dilation forcing

## Result

An exact square-integrable eigenvector has norm-exhausting radial cutoffs with arbitrarily small charge-form localization energy. At each fixed rank, annular errors bounded by a scale-invariant multiple of the local charge energy also vanish. The cutoff radius can be chosen after the state and rank to make such errors $o(N^{-1})$. This statement gives no polynomial bound on that radius and no uniform tightness over a family of eigenvectors.

The earlier raw Hessian estimate introduces a different issue. A forcing estimate carrying a growing separation factor cannot be made small from square integrability alone. The exact weighted-cutoff criterion below shows when logarithmic spreading repairs such an estimate and when every compact norm exhaustion fails for that error budget. This is a limitation of the estimate, not a counterexample consisting of BFSS eigenvectors. The improved strong-source criterion in [dilation-localization.md](dilation-localization.md) avoids this growing factor for a purely longitudinal radial cutoff; its concrete annulus consequence is derived below.

There is also an exact cancellation: a complete quadratic partition by homogeneous degree-zero physical cutoffs leaves the combined dilation-forcing functional unchanged when every piece uses the same physical total dilation. Angular and collision partition errors should therefore be summed before taking absolute values. Chart-dependent bounded corrections to dilation, Schur reconstruction errors, and omitted partition pieces remain explicit terms.

The conventions and source functional are those of [eigenstate-schur.md](eigenstate-schur.md) and [schur-dilation.md](schur-dilation.md). No global position moment is assumed.

## Radial charge exhaustion

Fix a rank and write $H=D^2$ on the physical Hilbert space. Let $H\Psi=\varepsilon\Psi$, $\|\Psi\|=1$. Within the eigenspace one can choose $D\Psi=\lambda\Psi$, $\lambda^2=\varepsilon$. Put $r=|X|$ and let $\mu(B)=\int_{r\in B}|\Psi(X)|^2\,dX$.

For a real physical cutoff $\eta$ set $\psi_\eta=\eta\Psi$ and

$$
u_\eta=[D,\eta]\Psi,\qquad
\alpha_\eta^2=\|u_\eta\|^2
=\frac12\int|\nabla_X\eta|^2|\Psi|^2.
\tag{1}
$$

The exact identities are

$$
q(\eta\Psi)=\varepsilon\|\eta\Psi\|^2+\alpha_\eta^2,
\qquad
f_\eta(v):=\langle v,(H-\varepsilon)\eta\Psi\rangle
=\langle(D+\lambda)v,u_\eta\rangle.
\tag{2}
$$

The latter expression is a form-dual pairing. It needs no $L^2$ norm of $[H,\eta]\Psi$.

Take $\eta_R(r)=\chi(r/R)$, with $\chi=1$ on $[0,1]$, $\chi=0$ on $[2,\infty)$, and bounded derivatives. With $A_R=\{R<r<2R\}$,

$$
\alpha_{\eta_R}^2\le CR^{-2}\mu(A_R),\qquad
\|(1-\eta_R)\Psi\|^2\le\mu(r>R)\longrightarrow0.
\tag{3}
$$

Let $\theta_R$ equal one on $A_R$, be supported in $A_R^+=\{R/2<r<4R\}$, and satisfy $|\nabla\theta_R|\le C/R$. Then

$$
\boxed{q(\theta_R\Psi)
\le(\varepsilon+CR^{-2})\mu(A_R^+).}
\tag{4}
$$

Consequently every error with a proved bound

$$
|\mathcal E_R|
\le C_N\left[q(\theta_R\Psi)
+(\varepsilon+R^{-2})\mu(A_R^+)
+R^2\alpha_{\eta_R}^2\right]
\tag{5}
$$

vanishes at fixed rank. More generally the same conclusion holds with any finite measure replacing the right side, for example

$$
d\nu_N=\bigl(|D\Psi|^2+(1+\varepsilon)|\Psi|^2\bigr)dX.
\tag{6}
$$

For a charge eigenvector this is exactly $(1+2\varepsilon)d\mu$. Formula (5) is a usable sufficient hypothesis on a forcing estimate; it has not been established for $g[A_sa]$ by the existing Hessian bound.

If $\varepsilon_N\le b/(2N)$ and $\delta_N\downarrow0$, choose $R_N\ge\sqrt N$ so far out that $\mu_N(r>R_N/2)$ is at most $\delta_N$ divided by $N$ times every finite constant appearing in the intended version of (5). This makes its right side $o(N^{-1})$ and gives norm exhaustion. This diagonal choice is legitimate even when the state-dependent radii grow faster than every prescribed function of rank. It does not put the retained norm into a region satisfying the separated-channel hypotheses.

## Annular selection

For dyadic annuli $A_k=\{2^k<r<2^{k+1}\}$, a finite measure $\nu$ satisfies

$$
\nu(A_k)\longrightarrow0,\qquad
\min_{K\le k<K+M}\nu(A_k)
\le\frac{\nu(r>2^K)}M.
\tag{7}
$$

Annuli enlarged by any fixed number of neighbors have bounded overlap, so the last bound changes only by that overlap constant. The same selection simultaneously controls finitely many positive tail measures by applying it to their weighted sum. In particular it controls mass and charge energy together. No averaging is actually needed for the unweighted convergence, since every sufficiently remote shell has small mass.

Multiplying $\nu(A_k)$ by an unbounded prescribed weight destroys this conclusion. For example, a smooth radial function with

$$
|\Psi(X)|\asymp r^{-(d+q)/2},\qquad r\ge2,\quad q>0,
\tag{8}
$$

has finite norm and finite ordinary kinetic energy, while $\mu(A_k)\asymp2^{-qk}$. Thus $2^{pk}\mu(A_k)$ diverges when $p>q$. This is a smooth function example, not a configuration-space point cloud and not an asserted BFSS eigenvector.

## What the raw Hessian estimate costs

On a bounded slow chart let $L$ bound $|c|$, let the source shell have slow width comparable to $L$, and suppose its physical gradient is also bounded by $C/L$. Write

$$
K_N(\rho,\kappa)=C\kappa N^2\rho
\tag{9}
$$

for the leading coefficient in the coarse Hessian estimate of [projected-regularity.md](projected-regularity.md). Since $A_sa=-i(c\cdot\nabla+n_s/2)a$, a direct graph estimate introduces a term of size $LK_N\|\psi\|$ in the dilation test. The elementary source estimate then costs

$$
\alpha_\eta\,LK_N\|\psi\|
\lesssim K_N\mu(\text{source shell})^{1/2}\|\psi\|.
\tag{10}
$$

Thus this global Cauchy estimate requires $K_N^2\mu(\text{source shell})\to0$ to make its upper bound vanish while retaining nonzero norm. If a separate local estimate puts both factors on one enlarged shell, it improves to a budget of size $K_N\mu(\text{enlarged shell})$, which requires correspondingly less tail decay. Neither condition follows from $L^2$ when $K_N$ grows as a positive power of the radial scale.

These are conditions for the stated upper bounds to prove smallness. They are not necessary conditions for the signed physical forcing itself: cancellation or a better derivative estimate may remove the growing weight. In particular, charge energy in (4) cannot simply replace a Hessian or a physical-gradient term without proving the required comparison.

For a source pairing supported in a radial shell, the exact weighted Cauchy estimate is

$$
|f_\eta(v)|
\le\frac1{\sqrt2}
\left(\int |r\eta'|^2|\Psi|^2\right)^{1/2}
\left(\int_{\operatorname{supp}\eta'}r^{-2}|(D+\lambda)v|^2\right)^{1/2}.
\tag{11}
$$

Here $v=Z_\varepsilon A_sa$ is the actual reduced dilation test when that test is admissible. A growing local bound on the second factor is exactly where the weighted-tail issue enters. Nonlocality of $Z_\varepsilon$ means its localization to the source shell requires proof; it is not supplied by the support of $u_\eta$ alone.

## Sharp weighted cutoff criterion

The following criterion decides the scalar error budget

$$
\mathcal E_W(\eta)
=\int_1^\infty W(r)|r\eta'(r)|^2\,d\mu(r),
\qquad W>0.
\tag{12}
$$

Assume for clarity that $d\mu=\varpi(r)dr$ is positive almost everywhere, with finite total mass, and that the displayed coefficients are locally integrable wherever used. Radial marginals of ordinary $L^2$ functions are absolutely continuous. Put

$$
t=\log r,\qquad m(t)=e^t\varpi(e^t),\qquad
a(t)=W(e^t)m(t).
\tag{13}
$$

Then $\mathcal E_W(\eta)=\int a(t)|\dot\eta(t)|^2dt$. There exist compact radial cutoffs $0\le\eta_j\le1$ such that

$$
\eta_j\to1\text{ in }L^2(\mu),\qquad
\mathcal E_W(\eta_j)\to0
\tag{14}
$$

if and only if every sufficiently far tail has infinite resistance:

$$
\boxed{\int_T^\infty\frac{dt}{a(t)}=\infty
\quad\text{for every sufficiently large }T.}
\tag{15}
$$

Equivalently the integral is $\int_R^\infty dr/[r^2W(r)\varpi(r)]$. Zero-density regions can be handled by the extended reciprocal; a cutoff may cross a genuine zero-mass interval at no cost. The “every tail” condition prevents a finite-radius singularity from being mistaken for exhaustion at infinity.

To prove sufficiency, fix $T<S$ and transition monotonically from one to zero. Cauchy–Schwarz gives

$$
\mathcal E_W(\eta)\ge
\left(\int_T^S a^{-1}\right)^{-1}.
\tag{16}
$$

Equality is attained by $-\dot\eta$ proportional to $a^{-1}$. If necessary truncate that reciprocal before constructing the transition, and use local approximation for smooth cutoffs. Under (15), start the transition beyond $T_j\to\infty$ and choose its terminal point so that the right side of (16) tends to zero. Norm convergence follows from $0\le\eta_j\le1$ and finite mass.

Conversely, suppose $\mathcal R(T)=\int_T^\infty a^{-1}<\infty$ for one sufficiently large $T$. Every compactly supported absolutely continuous cutoff obeys

$$
|\eta(t)|^2\le\mathcal E_W(\eta)\mathcal R(t).
\tag{17}
$$

Integrate on $[T,\infty)$ against $m(t)dt$. For any norm-exhausting sequence, this gives $\liminf_j\mathcal E_W(\eta_j)\ge\mathcal R(T)^{-1}$. Letting $T\to\infty$ shows that the energies of every such sequence actually tend to infinity, provided the mass has nonzero tails. Thus arbitrary state-dependent placement and logarithmic spreading do not rescue a finite-resistance error budget.

### Universal condition

Every finite radial mass admits the cutoff property (14) exactly when

$$
\boxed{\int^\infty\frac{dr}{r\sqrt{W(r)}}=\infty.}
\tag{18}
$$

For sufficiency define $s(t)=\int^t W(e^u)^{-1/2}du$ and use a smooth cutoff $\eta_L(t)=\chi(s(t)/L)$, with a harmless fixed extension at the lower endpoint. Its energy is at most $C\mu([1,\infty))/L^2$, and it converges pointwise to one. If (18) fails, take a normalized mass density $m(t)=cW(e^t)^{-1/2}$ on a tail. Both its mass and its resistance are finite, so (17) gives a counterexample.

Consequently $W(r)=(\log r)^p$ has the universal property for $p\le2$, whereas every positive polynomial weight $W(r)=r^p$ fails it. The transparent family

$$
W(r)=r^p,\qquad d\mu(r)=q r^{-q-1}dr
\tag{19}
$$

has the cutoff property precisely for $q\ge p$. At $q=p$, a transition spread over logarithmic length $L$ has energy $q/L$, although every fixed-width logarithmic shell has a nonvanishing weighted mass. For $q<p$, the transition capacity beyond $R$ is $q(p-q)R^{p-q}$ and diverges. This distinction shows why a single-shell weighted condition is sufficient but not sharp.

### Dyadic construction

Let $\ell=\log2$ and

$$
b_k=\int_{2^k}^{2^{k+1}}W(r)\,d\mu(r).
\tag{20}
$$

For cutoffs affine in $t$ on each interval, let $\delta_k\ge0$ be the decrease across it. The energy and total decrease are

$$
\mathcal E_W=\ell^{-2}\sum_k b_k\delta_k^2,
\qquad \sum_k\delta_k=1.
\tag{21}
$$

The optimum over finitely many intervals equals $[\ell^2\sum_k b_k^{-1}]^{-1}$. Hence divergence of $\sum_{k\ge K}b_k^{-1}$ on every tail is the exact criterion in this dyadic class. For unrestricted cutoffs the exact interval resistance is $\mathcal R_k=\int_{k\ell}^{(k+1)\ell}a^{-1}dt$, with $\mathcal R_kb_k\ge\ell^2$. Dyadic weighted masses alone can miss inexpensive transitions through very low-density portions of an annulus.

A long logarithmic transition cannot be inserted unchanged into one bounded slow chart with the same $\rho$ and $\kappa$: the common absolute upper scale required in [eigenstate-schur.md](eigenstate-schur.md) grows across that transition. One must retain the local coefficients on a dyadic chart family, or pay the enlarged shape constant. Formula (12) applies to whichever weight the valid local estimates actually produce.

## Exact angular partition cancellation

Work first on smooth compactly supported physical vectors away from chart singularities. Let

$$
H=-\frac12\Delta_X+U(X),\qquad
A=-i\left(X\cdot\nabla_X+\frac{d}{2}\right).
\tag{22}
$$

The matrix potential $U$ commutes with scalar multiplication. Let $\chi_j$ be real, gauge-invariant, homogeneous degree-zero cutoffs with

$$
\sum_j\chi_j^2=1
\tag{23}
$$

on a neighborhood of the support of $\phi$. A finite partition suffices; a locally finite one requires the corresponding sums and forms to converge. Set

$$
f=(H-\varepsilon)\phi,\quad
\phi_j=\chi_j\phi,\quad
f_j=(H-\varepsilon)\phi_j,
\quad W_\chi=\frac12\sum_j|\nabla_X\chi_j|^2.
\tag{24}
$$

Use the forcing convention $f(v)=\langle v,f\rangle$. Product differentiation gives

$$
\sum_j\chi_j[H,\chi_j]=W_\chi,
\qquad [A,\chi_j]=0,
\qquad X\cdot\nabla W_\chi=-2W_\chi.
\tag{25}
$$

Therefore

$$
\begin{aligned}
\sum_j f_j(\phi_j)&=f(\phi)+\langle\phi,W_\chi\phi\rangle,\\
\sum_j f_j(A\phi_j)&=f(A\phi)+\langle A\phi,W_\chi\phi\rangle.
\end{aligned}
\tag{26}
$$

An integration by parts, with no potential estimate, gives

$$
2\operatorname{Im}\langle A\phi,W_\chi\phi\rangle
=-\int(X\cdot\nabla W_\chi)|\phi|^2
=2\int W_\chi|\phi|^2.
\tag{27}
$$

Thus the exact signed cancellation is

$$
\boxed{
\sum_j\bigl[2\operatorname{Im}f_j(A\phi_j)
-2\operatorname{Re}f_j(\phi_j)\bigr]
=2\operatorname{Im}f(A\phi)-2\operatorname{Re}f(\phi).
}
\tag{28}
$$

In particular, with $\phi=\eta_R\Psi$, only the original radial-cutoff forcing remains on the right. Neither the angular IMS multiplier nor an inverse angular-collar width survives in this combined functional. The identity holds before any large-radius limit. It includes cutoffs around collision cones when they are functions of direction and form part of the complete partition.

For a conical Dirichlet boundary, $X\cdot n=0$ as well. This removes the formal total-dilation boundary integrand when the required weighted normal trace exists. It does not license discarding the separate boundary functional for a nonconical slow domain or for a Schur reconstruction whose trace regularity has not been established.

### Corrected chart generator

If chart $j$ uses $A_j=A-L_j$, the exact correction to (28) is

$$
-2\sum_j\operatorname{Im}f_j(L_j\phi_j).
\tag{29}
$$

The boundedness $\|L_j\|\le3\sqrt{N(N-1)}$ from [schur-dilation.md](schur-dilation.md) does not by itself bound this form-dual pairing: it also needs $D L_j\phi_j$. Replacing $A_j\phi_j$ by the reduced test $Z_{\varepsilon,j}A_{s,j}a_j$ adds the source paired with their difference. These terms must be estimated or canceled separately; (28) does not assert their disappearance.

A partition covering only the controlled scalar cones is incomplete for (28). Adding the complementary cutoff makes the algebra valid but retains that piece's full forcing and mass. Its small unweighted norm alone does not bound a derivative pairing. Thus cancellation offers a way to avoid treating every artificial angular boundary as a separate small-source requirement, but it does not solve collision-channel or core norm retention.

## Collision collar at fixed physical radius

For completeness, an ordinary chart singularity can be removed at fixed rank and fixed compact physical radius without a global moment premise. Fix a spatial direction $e$. The discriminant set of the Hermitian matrix $X_e$ has real codimension three along its generic double-eigenvalue stratum and higher codimension at the remaining strata: the double degeneracy removes one eigenvalue parameter and enlarges the unitary stabilizer by two dimensions. On a compact physical set its $\delta$-tube therefore has volume $O(\delta^3)$. The same bound follows directly from the Hermitian eigenvalue volume factor containing the square of each gap.

An exact eigenvector is smooth in ambient coordinates on compact sets by local elliptic regularity. A cutoff removing this tube, with physical derivative $O(\delta^{-1})$, consequently has

$$
\|(1-\chi_\delta)\phi\|^2=O_\phi(\delta^3),\qquad
\frac12\int|\nabla\chi_\delta|^2|\phi|^2=O_\phi(\delta).
\tag{30}
$$

This is a fixed-compact-set statement; its constants may grow arbitrarily with radius and rank. It supplies norm and charge-form approximation in nonsingular physical charts. It gives neither a uniform bound on inverse-gap Schur coefficients nor norm retention where the gap exceeds a prescribed large threshold. A safe diagonal construction first fixes the physical radius, then removes the chart singularity, and finally increases the radius. Equations (28)–(29), rather than separate absolute bounds for all chart sources, identify what still has to be controlled in a dilation argument.

## Strong-source longitudinal exhaustion

The improved source estimate in [dilation-localization.md](dilation-localization.md) makes the preceding distinction concrete. Write $\widetilde\Psi$ for the exact physical state in the density-flattened slice. For a cutoff $\eta(c_e)$ depending only on the longitudinal diagonal centers, the source identity is exactly

$$
f_\eta=-\nabla_{c_e}\eta\cdot\nabla_{c_e}\widetilde\Psi
-\frac12\Delta_{c_e}\eta\,\widetilde\Psi.
\tag{31}
$$

The absence of a Vandermonde drift in (31) uses the density flattening. Estimating the two terms in the unflattened physical formula separately would unnecessarily reintroduce that drift. Let a radial longitudinal cutoff vary on a shell of radius and width comparable to $R$, and assume

$$
\|\nabla_{c_e}\eta\|_\infty\le C/R,\qquad
\|\Delta_{c_e}\eta\|_\infty\le CN/R^2.
\tag{32}
$$

Define $m_R$ as the probability of the source shell and

$$
j_R=\int_{\text{source shell}}
|\nabla_{c_e}\widetilde\Psi|^2.
\tag{33}
$$

Then

$$
\boxed{\|f_\eta\|\le C\bigl(R^{-1}\sqrt{j_R}
+NR^{-2}\sqrt{m_R}\bigr).}
\tag{34}
$$

Suppose the full slow support has $R_c\le CR$. The strong-source target in the cited note is

$$
(\sqrt N R_c+N^2)\|f_\eta\|=o(1).
\tag{35}
$$

Combining (34) with $R/N^{3/2}\to\infty$ gives

$$
(\sqrt N R_c+N^2)\|f_\eta\|
\le C\left(1+\frac{N^{3/2}}R\right)
\left[\sqrt{Nj_R}+\frac{N^{3/2}}R\sqrt{m_R}\right].
\tag{36}
$$

Thus $j_R=o(N^{-1})$ and bounded $m_R$ suffice for (35). Norm exhaustion separately gives $m_R=o(1)$.

The required local derivative bound follows from the proved full-form inequality

$$
H_\Omega\ge\frac12K_s-\frac{\mathcal L}{\rho^2},
\qquad K_s=\frac12\|\nabla_c\cdot\|^2.
\tag{37}
$$

Choose an enlarged-shell physical cutoff $\theta$ equal to one on the source shell and supported in a controlled chart, and let $m_R^+$ be the probability of its support. Applying (37) directly to the full vector $\theta\widetilde\Psi$ and using the exact IMS identity gives

$$
\boxed{j_R\le4\left[
\left(\varepsilon+\frac{\mathcal L}{\rho^2}\right)m_R^+
+\alpha_\theta^2\right].}
\tag{38}
$$

No vacuum/complement split and no Hessian bound enter (38). Consequently the explicit sufficient conditions are

$$
\varepsilon=O(N^{-1}),\quad
\mathcal L\rho^{-2}=o(N^{-1}),\quad
m_R^+=o(1),\quad
\alpha_\theta^2=o(N^{-1}),\quad
R\gg N^{3/2},\quad R_c=O(R).
\tag{39}
$$

For a purely longitudinal enlarged-shell cutoff, its physical gradient is bounded by $C/R$, so $\alpha_\theta^2\le CR^{-2}m_R^+$. Finite norm then permits state-dependent annulus selection satisfying (39), wherever such enlarged annuli lie in the controlled chart region. This gives an actual mechanism for suppressing radial source forcing with no global moment. If $\theta$ also contains angular, collision, or additional chart cutoffs, their physical-gradient contribution remains in $\alpha_\theta^2$ and must be treated separately. The condition $R_c=O(R)$ also requires control of the other slow directions; it does not follow from a longitudinal radius cutoff alone.

The large positive radial weight in (10) is therefore absent from this improved purely longitudinal source estimate. The capacity obstruction above remains useful for any other piece whose valid estimate still carries such a weight.

## Remaining interface

The norm-exhausting cutoff problem is settled for unweighted local charge budgets and for the scalar weighted budget (12). Equations (31)–(39) additionally give a concrete longitudinal source mechanism under the improved Schur criterion. What remains for the BFSS Schur route is to control the other signed forcing and corrected-generator terms while retaining all physical norm in charts with sufficient separation. Angular partition cancellation reduces artificial boundary bookkeeping, but it supplies no missing tail estimate, no control of a complementary channel, and no uniform radius.
