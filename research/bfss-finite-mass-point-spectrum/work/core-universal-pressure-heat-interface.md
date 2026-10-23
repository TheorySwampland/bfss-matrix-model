# Universal pressure in the actual local heat comparison

**Batch 79 update.** The [sharp pressure deficit](core-sharp-universal-pressure-deficit.md) improves the native coefficient to four. The [actual wave source comparison](core-pressure-wave-source-transfer.md) reaches local heat without a differentiated-window energy debit, retaining explicit overlap and propagation costs. The [anisotropic Mehler weight](core-anisotropic-pressure-window.md) supplies a separate local refinement. These results do not claim global spectral exclusion or invalidate the specific shrinking-window obstruction below.

## Result

The [universal determinant theorem](core-universal-fractional-determinant.md) removes the spatial-class restriction from the existing actual translated-tube heat estimate. Every BFSS center now has nonpositive averaged oscillator pressure. On the usual color cap, a nonzero quartic value supplies a rank-uniform extensive deficit.

This is an actual local Hamiltonian consequence, with the original affine comparison and its errors retained. It does not remove the cost of creating a localized source. In particular, a continuous translation frame supported in small Hilbert--Schmidt balls has a leading kinetic cost. The displayed pressure certificate and that frame cannot by themselves produce a useful global heat bound as the ball radius tends to zero.

This is a batch-78 forward interface calculation, pending independent review. The local heat comparison in [the triality note](core-triality-oscillator-majorization.md#bfss-normalization-and-actual-local-heat) is used unchanged; only its pressure input is strengthened.

## Adjoint normalization

Retain the prescribed coordinates and normalization

$$
d=N^2-1,\qquad h=d^{-1},\qquad
\delta=(Nd)^{-1/2},\qquad \beta=td,\qquad
c=\beta\delta=t\sqrt{d/N},
\tag{1}
$$

$$
U(y)=\frac d{2N}\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2,
\qquad
\tau(y)=\left\|\sum_i y_i^2\right\|^{1/2}
\le\frac{M_0}{\sqrt N}.
\tag{2}
$$

For $D_i=\operatorname{ad}_{y_i}$, the complete adjoint identities are

$$
\mathcal C_D=\sum_{i<j}\|[D_i,D_j]\|_{\rm HS}^2
=\frac{4N^2}{d}U(y),
\qquad \|A_y\|\le6\tau(y).
\tag{3}
$$

The universal theorem gives $\mathcal P_c\le-(7/9)c^4 f_0(c\|A_y\|)\mathcal C_D$. The function $f_0$ is decreasing: from its positive product representation, $f_0(x)$ is a positive sum of constants times $(a_k+x^2)^{-2}$. Since $c\|A_y\|\le6tM_0$, substitution in (3) gives

$$
\boxed{
\frac{\mathcal P_c(y)}d
\le-\frac{28}{9}t^4f_0(6tM_0)U(y)
\le0.
}
\tag{4}
$$

All nine spatial directions, every color kernel and every zero frequency are included. There is no distance-to-a-special-family error. In particular, on $U(y)\ge u_0>0$, the right side is a strictly negative function of each fixed $t>0$, uniformly in rank.

The large-time coefficient is explicit:

$$
\frac{28}{9}t^4f_0(6tM_0)U
\sim \frac{7}{486}\frac{U}{M_0^3}\,t
\quad(t\to\infty),
\tag{5}
$$

for $M_0>0$. This concerns the certified deficit. It is not an upper bound on the size of the true pressure deficit.

## Full translated-tube heat

Let $\Omega$ be the genuine translated Dirichlet tube of the accepted local comparison, centered at $y$. Its displacement $z$ has Hilbert--Schmidt radius at most $\eta$ and color cap

$$
|z|\le\eta,\qquad
\tau(z)\le M_{\rm tube}\eta/\sqrt N.
\tag{6}
$$

Keep its stiffness weakening $0<\varepsilon<1$. The original affine identity, quartic remainder, Yukawa error, min--max comparison and Gaussian-weighted Mehler estimate now imply, for every center,

$$
\boxed{
\begin{aligned}
\frac1d\log\operatorname{Tr}e^{-td\mathscr H_\Omega}
\le{}&\frac{\eta^2}{t}-\log2
-\frac{28}{9}t^4f_0(6tM_0)U(y)\\
&+t\left[12\varepsilon|y|
+\frac{2M_{\rm tube}^2\eta^4}{\varepsilon}
+8\sqrt2\eta\right].
\end{aligned}
}
\tag{7}
$$

This is the actual interacting local Hamiltonian, not the Hessian oscillator assigned its own domain. The coefficient map is the original affine curl map. A physical gauge-invariant subspace can only reduce the ambient trace when its native restriction is meaningful.

At bounded $|y|$, fixed $M_{\rm tube}$ and fixed positive $t$, choosing $\varepsilon$ and $\eta$ sufficiently small gives a negative exponent even after dropping the pressure gain. If the actual source is already confined to this tube with its ordinary energy paid, (7) can be used at that established interface. It supplies no new source observation by itself.

There is no hidden rank loss in the displacement cap of a finite cover of the original capped set. Choose Hilbert--Schmidt net centers within $\tau(y)\le M_0/\sqrt N$. Two covered points then differ by $\tau(z)\le2M_0/\sqrt N$, so one can take

$$
M_{\rm tube}=2M_0/\eta,
\qquad
\frac{2M_{\rm tube}^2\eta^4}{\varepsilon}
=\frac{8M_0^2\eta^2}{\varepsilon}.
\tag{8}
$$

The usual volumetric estimate in $9d$ coordinates gives logarithmic covering cost at most $9d\log(1+C\rho/\eta)$ on a bounded radius-$\rho$ set. The leading localization cost, rather than an unrecorded $N$-dependent color error, remains the issue.

## A translation-frame cost

Consider specifically a normalized real scalar translation window $w\in H^1(\mathbb R^{9d})$, with $\|w\|=1$ and support in the Hilbert--Schmidt ball of radius $\eta$. The continuous row is $u\mapsto w(\cdot-z)u$, integrated over $z$. It is an exact norm frame and has the scalar IMS cost

$$
\int q_H[w(\cdot-z)u]\,dz
=q_H[u]+I_w\|u\|^2,
\qquad I_w=h^2\|\nabla w\|^2.
\tag{9}
$$

Scalar multiplication commutes with the potential and Yukawa terms; the identity uses the original kinetic form. The ordinary divergence identity and Cauchy--Schwarz give

$$
\|\,|x|w\|\,\|\nabla w\|\ge\frac{9d}{2},
\qquad
\boxed{I_w\ge\frac{81}{4\eta^2}.}
\tag{10}
$$

This cost is order one at fixed $\eta$, rather than order $h$. At the local time $td$, it adds the leading exponent $tdI_w$. The same norm-dimensional scaling is visible in a native Dirichlet ball. No particular upper construction of a window can evade (10).

For clarity, the numerical pressure certificate (4) cannot compensate this cost in a shrinking-window assembly. Suppose $U(y)\le U_{\max}$ and $M_0>0$, both fixed. Since $f_0(x)\le x^{-3}$ for $x>0$, its guaranteed pressure gain is at most $tg_{\max}$, where

$$
g_{\max}=\frac{7U_{\max}}{486M_0^3}.
\tag{11}
$$

After adding $tI_w$ to the right side of (7), and even discarding every positive stiffness and Yukawa error and the covering entropy, that right side is bounded below by

$$
\frac{\eta^2}{t}+t(I_w-g_{\max})-\log2
\ge\sqrt{81-4\eta^2g_{\max}}-\log2,
\tag{12}
$$

whenever $4\eta^2g_{\max}<81$. The last expression is positive for all sufficiently small $\eta$, uniformly in $t>0$. Therefore this particular upper-bound certificate cannot become a negative global exponent through shrinking translation windows and an IMS energy shift. Equation (12) is a lower bound on the proposed certificate's right side, not a lower bound on the true heat trace.

The conclusion does not exclude a better pressure estimate, an actual supported-source argument that has already paid localization, a different nonlocal observation, or an assembly with cancellations unavailable to (9). It identifies precisely why the newly universal local sign is not itself a solution of the original spectral problem.

## Remaining physical step

The former full-nine frozen-pressure gap is closed. Its actual local heat consequence is now uniform over the capped geometry, and the preserved errors and normalization are explicit. To use it globally, the original low-energy source must enter a local comparison without paying an uncontrolled order-one kinetic debit. The correlated return, native observation and fallback problems remain relevant at exactly this point.

The exact unit entry was reread in full. No forum, partner material, other research unit or AGENTS2.md was used. The only prior analytic interface used unchanged is the displayed local heat theorem; the new calculations are its universal adjoint substitution, the cap-aware cover scaling and the exact translation-frame obstruction. No numerical or external premise is used. The original finite-mass point-spectrum question remains unresolved.
