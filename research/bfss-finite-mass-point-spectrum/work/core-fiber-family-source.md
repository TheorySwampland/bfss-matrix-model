# Actual source exclusion near the whole irreducible fiber family

## Result and scope

The complete four-unitary cover from the preceding batch gives an actual local physical gap, not only a small contribution to a heat comparison. A fixed native-cap neighborhood of the entire good irreducible Haar family, including every spatial rotation, has Dirichlet gap greater than $500$ at sufficiently large rank. The full global spectral window $[0,100]$ has exponentially small norm on its narrower neighborhood, with exponent of order $N^{3/2}$.

Deleting this family neighborhood by a scalar cutoff preserves the original $o(h)$ form source, its Gram and each charge error. On an ordinary radius-two domain it also preserves the actual low spectrum and time-two heat. In particular, every possible exact massive-window point witness has negligible occupation near this whole family. Its negative balanced finite-Fock centers therefore do not by themselves supply a spatial low-energy source.

This does not cover arbitrary irreducible configurations. The retained interacting region outside this family and spatial escape remain, so Physics Atlas #70 is unresolved. These batch-100 conclusions await independent review.

## A compact invariant family and its distance

Use the good four-unitary set $\mathcal H_N$ and its trace-free native image $\mathcal Y_N$ from [the fiber heat-volume theorem](core-irreducible-fiber-heat-volume.md#the-retained-haar-family-and-its-fixed-neighborhood). Take closed tolerance conditions in that definition, so the family is compact. Its parameter radius is $r_0=9/5$, and its points have $|y|\le r_0$ exactly. The accepted construction makes the good set nonempty for all sufficiently large ranks and supplies its full inertia gap, moment limits and balanced fiber.

Saturate this entire family under spatial rotation and define

$$
\begin{gathered}
\mathcal F_N=SO(9)\mathcal Y_N,\qquad
\tau(v)=\left\|\sum_i v_i^2\right\|_{\rm op}^{1/2},\\
\rho_N(y)=\inf_{z\in\mathcal F_N}\sqrt N\,\tau(y-z),\qquad
\varepsilon=10^{-3},\qquad
\mathcal U_N=\{\rho_N<\varepsilon\}.
\end{gathered}
\tag{1}
$$

The norm $\tau$ is the operator norm of the associated block column. It obeys $|v|/\sqrt N\le\tau(v)\le|v|$. Hence

$$
\operatorname{Lip}(\rho_N)\le\sqrt N,
\qquad
\mathcal U_N\subset\{|y|<r_0+\varepsilon\}\subset B_{9d}(2),
\qquad d=N^2-1.
\tag{2}
$$

The family and distance are gauge invariant. The spatial saturation also makes $\rho_N$ rotation invariant, since $\tau$ is invariant under orthogonal mixing of its nine components. The resulting scalar restrictions preserve every Spin$(9)$ type, both parities and every pre-existing constant full-color projection. No choice of one spatial orientation is imposed on the physical state.

## The rotation entropy is subextensive

The preceding four-unitary net has at most $A^{4N^2}$ centers with Euclidean error $\varepsilon$, where $A=1+2\pi r_0/\varepsilon$. Its centers also have norm at most $r_0$. Cover $SO(9)$ in Frobenius norm with mesh $\varepsilon/(2N)$. A packing in the real $81$-dimensional ball of radius three gives at most $(1+12N/\varepsilon)^{81}$ centers. Operator norm is bounded by Frobenius norm, so the additional spatial error is less than $\varepsilon/N$.

Each point of $\mathcal U_N$ therefore lies in a Euclidean ball of radius $(2+1/N)\varepsilon$ around one of the combined centers. Consequently

$$
\boxed{
\frac{|\mathcal U_N|}{|B_{9d}(2)|}
\le A^{4N^2}\left(1+\frac{12N}{\varepsilon}\right)^{81}
\left(\frac{(2+1/N)\varepsilon}{2}\right)^{9d}
=e^{-\kappa_Nd}.
}
\tag{3}
$$

This is an ambient-volume estimate. It needs no quotient Jacobian, injectivity radius, orbit stabilizer estimate or independence of the net balls. Explicitly,

$$
\begin{gathered}
\kappa_N=-\frac{4N^2}{d}\log A
-\frac{81}{d}\log\left(1+\frac{12N}{\varepsilon}\right)
-9\log\left(\frac{(2+1/N)\varepsilon}{2}\right),\\
\kappa_N\longrightarrow
\kappa_\infty=9\log1000-4\log(1+3600\pi)>24.7.
\end{gathered}
\tag{4}
$$

For example, $\pi<22/7$, $\log(1+3600\pi)<187/20$ and $\log1000>69/10$ prove the last strict bound. The logarithmic inequalities follow from the elementary rational exponential certificates

$$
\sum_{j=0}^{50}\frac{(187/20)^j}{j!}>11316,
\qquad
\sum_{j=0}^{60}\frac{(69/10)^j}{j!}
+\frac{(69/10)^{61}}{61!}\frac1{1-(69/10)/62}<1000.
\tag{5}
$$

Thus $\kappa_N>24$ for all sufficiently large ranks. The complete spatial rotation costs only $O(\log N)$ in the logarithm of the cover; it does not change the extensive rate.

## A true physical gap and global observation

Apply the accepted [volume-to-gap theorem](core-actual-heat-source-bridge.md#from-paid-volume-to-an-actual-gap) to the original native operator $L_N=-h^2\Delta+2U+2\Phi$, $h=d^{-1}$, on $\mathcal U_N\subset B_{9d}(2)$. Since $U\ge0$ and $2\Phi\ge-16\sqrt2$, equations (3)--(4) give

$$
\boxed{
L_{N,\mathcal U_N}^{D}
\ge\left[\frac{81}{4e^2}e^{2\kappa_N/9}-16\sqrt2\right]I
>500I.
}
\tag{6}
$$

The $e$ in this note denotes Euler's constant. For an elementary strict certificate, $\kappa_N>24$ gives the lower bound $(81/4)e^{10/3}-16\sqrt2$. Using $e>27/10$, $e^{1/3}>4/3$ and $\sqrt2<3/2$, this exceeds $507441/1000>500$. The estimate is valid before the physical and constant-color restrictions, which can only increase the Dirichlet gap. It is an actual kinetic and interaction statement, independent of a Gaussian approximation to the projected state.

The inner set $\{\rho_N\le\varepsilon/2\}$ has Euclidean distance at least $\varepsilon/(2\sqrt N)$ from $\mathcal U_N^c$. The actual global local-gap observation theorem, with low window $[0,100]$, therefore proves

$$
\boxed{
\left\|\mathbf1_{\{\rho_N\le\varepsilon/2\}}
\mathbf1_{[0,100]}(L_N)\right\|
\le\alpha_N,
\qquad
\alpha_N:=\min\left\{1,e\exp\left[-\frac{10\varepsilon d}{e\sqrt N}\right]\right\}.
}
\tag{7}
$$

This covers the complete global low spectral space, including continuous spectrum and the whole zero eigenspace. No bounded-domain premise or upper radial moment is imposed on its input. The same interior observation holds on an arbitrary original Dirichlet domain by using scalar cutoffs compatible with its boundary.

## Retaining the actual source and charges

Let $T$ be an actual form-domain row on an original gauge-invariant domain $D_N$, possibly with an already imposed constant color projection, and assume

$$
\|T\|\le A,\qquad q_{D_N}[Tu]\le e_N\|u\|^2.
\tag{8}
$$

Let an angle rise linearly from zero to $\pi/2$ as $\rho_N$ runs from $\varepsilon/4$ to $\varepsilon/2$. Its sine and cosine define $\chi_{\rm g}$ and $\chi_{\rm b}$. Set

$$
\begin{gathered}
T_{\rm g}=\chi_{\rm g}T,\qquad
D_{{\rm g},N}=D_N\cap\{\rho_N>\varepsilon/4\},\\
\Delta_N=\frac{4\pi^2Nh^2}{\varepsilon^2}=O(N^{-3}),\qquad
\delta_N=\left(A\alpha_N+\sqrt{e_N/100}\right)^2.
\end{gathered}
\tag{9}
$$

The squared cutoff gradients sum to at most $\Delta_Nh^{-2}$ on the observed set in (7). Spectral splitting and exact transition-weighted IMS give

$$
\boxed{
\begin{gathered}
T_{\rm g}^*T_{\rm g}\succeq T^*T-\delta_NI,\\
q_{D_{{\rm g},N}}[T_{\rm g}u]
\le\left[\left(1+\frac{\Delta_N}{50}\right)e_N
+2\Delta_NA^2\alpha_N^2\right]\|u\|^2,\\
\|[\mathsf Q_\alpha,\chi_{\rm g}]T\|^2
\le\Delta_N\delta_N.
\end{gathered}
}
\tag{10}
$$

Thus an original bounded $o(h)$ form source retains its Gram up to $o(h)$, keeps form energy $o(h)$ and incurs only $o(h)$ squared charge errors. All pre-existing source terms remain after scalar multiplication. No color or moving fiber projection is inserted, and no derivative estimate for the projected Gaussian vector is needed.

## Low spectrum and actual heat

On a bounded original domain, min--max and the negative bad-domain term in IMS give

$$
\lambda_j\le\lambda_j^{\rm g}\le\lambda_j+\zeta_N,
\qquad
\zeta_N=\frac{\Delta_N\alpha_N^2}{1-\alpha_N^2},
\qquad \lambda_j\le100,
\qquad d\zeta_N\longrightarrow0.
\tag{11}
$$

Here the bad local gap exceeds the low window by at least $400$, so the same subtraction as in the earlier source theorem removes a separate $100\alpha_N^2$ energy term.

If $D_N\subset B_{9d}(2)$, its accepted radius-only short-time bound is $Z_{D_N}(1/10)<e^{16d}$. The full spectral tail above $100$ at time two is consequently at most $e^{-174d}$. Hence

$$
\boxed{
Z_{D_{{\rm g},N}}(2)\le Z_{D_N}(2)
\le e^{2d\zeta_N}Z_{D_{{\rm g},N}}(2)+e^{-174d}.
}
\tag{12}
$$

The original scalar potential, kinetic time and constant color restriction are unchanged. This is a true heat comparison after an ordinary domain restriction, stronger in scope than merely estimating the family portion of a positive majorant. It still does not evaluate the surviving heat outside the family.

## Every original point witness avoids the family

For every possible exact original point witness with $2N\varepsilon_N\in[A,B]\subset(0,\infty)$, its native dilation has eigenvalue at most $B/(dN^{4/3})$. Equation (7) therefore implies

$$
\boxed{
\|\mathbf1_{\{\rho_N\le\varepsilon/2\}}\widetilde\Psi_N\|^2
\le\alpha_N^2
\le e^2\exp\left[-\frac{20\varepsilon d}{e\sqrt N}\right]
}
\tag{13}
$$

at all sufficiently large ranks. The set includes the whole good four-unitary family, all its gauge and spatial rotations and a fixed native-cap neighborhood. Its definition does not depend on which point witness is tested.

For example, let $\mathcal A_N,\mathcal E_N$ be the majority-block annulus and exterior from [the polynomial-radius occupation theorem](core-polynomial-radius-source.md#a-shrinking-inner-layer-for-the-exact-point-witness), and let $\epsilon_N^{\rm occ}$ denote its displayed superpolynomial probability loss. Then

$$
\boxed{
\left\|\mathbf1_{(\mathcal A_N\setminus\{\rho_N\le\varepsilon/2\})\cup\mathcal E_N}
\widetilde\Psi_N\right\|^2
\ge1-\epsilon_N^{\rm occ}-\alpha_N^2.
}
\tag{14}
$$

This supplies actual source exclusion on one entire irreducible family already known to survive the algebraic color and balance tests. The remaining annulus contains other strongly interacting configurations. Its spatial capacity and the possible exterior occupation are not settled.

## A tenfold wider neighborhood

The same proof also pays a larger fixed width while retaining all operator interfaces. Keep the family and distance unchanged, and replace the width by $\widehat\varepsilon=1/100$. The complete unitary and rotation cover in (3) still holds, now with $\widehat A=1+360\pi$. Its limiting volume rate obeys

$$
\widehat\kappa_\infty
=9\log100-4\log(1+360\pi)>13,
\qquad
L_{N,\{\rho_N<\widehat\varepsilon\}}^D
>\frac{81}{4}e^{8/9}-16\sqrt2>25.
\tag{15}
$$

The first inequality follows from $\log100>23/5$ and $\log(1+360\pi)<71/10$, certified by the same rational Taylor method as (5). For the second, use $\widehat\kappa_N>13$ at large rank and $\sum_{j=0}^4(8/9)^j/j!$ as a lower bound on $e^{8/9}$. After replacing $16\sqrt2$ by $24$, the resulting rational lower bound is $24443/972>25$. No continuation of a Gaussian section or larger-inertia-neighborhood premise is needed for this volume argument.

Use the low window $[0,10]$ and define

$$
\widehat\alpha_N=\min\left\{1,e\exp\left[
-\frac{\sqrt{15}\,\widehat\varepsilon d}{2e\sqrt N}\right]\right\},
\qquad
\left\|\mathbf1_{\{\rho_N\le\widehat\varepsilon/2\}}
\mathbf1_{[0,10]}(L_N)\right\|\le\widehat\alpha_N.
\tag{16}
$$

For the corresponding cutoff deleting $\rho_N\le\widehat\varepsilon/4$ and finishing at $\widehat\varepsilon/2$, the complete source statement becomes

$$
\begin{gathered}
\widehat\Delta_N=\frac{4\pi^2Nh^2}{\widehat\varepsilon^2},\qquad
\widehat\delta_N=\left(A\widehat\alpha_N+\sqrt{e_N/10}\right)^2,\\
T_{\widehat{\rm g}}^*T_{\widehat{\rm g}}
\succeq T^*T-\widehat\delta_NI,\qquad
q[T_{\widehat{\rm g}}u]
\le\left[\left(1+\widehat\Delta_N/5\right)e_N
+2\widehat\Delta_NA^2\widehat\alpha_N^2\right]\|u\|^2,\\
\|[\mathsf Q_\alpha,\chi_{\widehat{\rm g}}]T\|^2
\le\widehat\Delta_N\widehat\delta_N.
\end{gathered}
\tag{17}
$$

Set $\widehat\zeta_N=\widehat\Delta_N\widehat\alpha_N^2/(1-\widehat\alpha_N^2)$. Low eigenvalues up to $10$ shift by at most $\widehat\zeta_N$, and on the original radius-two domain

$$
\boxed{
Z_{D_{\widehat{\rm g},N}}(2)\le Z_{D_N}(2)
\le e^{2d\widehat\zeta_N}Z_{D_{\widehat{\rm g},N}}(2)+e^{-3d},
\qquad d\widehat\zeta_N\longrightarrow0.
}
\tag{18}
$$

Indeed the full tail above $10$ costs $e^{-[1.9\cdot10-16]d}=e^{-3d}$. Every exact original massive-window witness also satisfies the squared occupation bound $\widehat\alpha_N^2$ on $\rho_N\le1/200$. Thus the larger fixed neighborhood is available for source exclusion and true heat preservation; the narrower calibration retains its stronger local gap and smaller high-energy heat tail.

## Provenance

The entry and original problem were read in full on the current continuation. This bounded batch uses the immediately preceding complete fiber-family cover and the accepted actual volume-to-gap, spectral observation, transition-weighted IMS and radius-only heat-tail results. The new steps are the spatial-rotation saturation with subextensive entropy, actual physical gap, global source observation and true source/spectrum/heat restriction, including the tenfold wider calibration. Only the new rational exponential certificates and document structure were checked. No new external source, other research unit, forum or AGENTS2.md was used. The Markdown style skill remains applied.
