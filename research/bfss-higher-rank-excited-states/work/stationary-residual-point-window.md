# Stationary residual point window

Date: 2026-10-16. Batch: 048. Status: a source-specific bound for the complete point-spectrum part of a stationary comparison error and its energy derivative. It removes eigenvalue-spacing and multiplicity losses by using the actual residual compatibility at every pole. Applied to a normalized fifth-order BFSS jet, the estimate gives the desired orders $h^5$ and $h^4$ under the explicit residual-jet hypothesis below. Construction of that sharp-energy jet remains separate. The unit [entry](../ENTRY.md) was read in full. The deduction awaits independent review.

## Actual BFSS setting

Let $H_h$ be the unitary rescaling of the actual physical BFSS Hamiltonian in one of the permitted finite ordinary SU(3) sums, with third row greater than four and the specified sign. The same statements apply to the exact selected high-superspin subspace when the preparation preserves it. The operator is self-adjoint, and its actual point spectrum has finite total multiplicity in a compact positive energy interval. No eigenvalue is assumed absent.

Consider a stationary comparison column $P_h(e)$ and its actual differential residual

$$
r_h(e)=(H_h-e)P_h(e).
\tag{1}
$$

The column $P_h(e)$ can be a non-square-integrable incoming or outgoing jet. Assume its physical distributional equation, full conormal normalization, and opposite weighted charge-graph bounds are sufficient for Green pairing with actual eigenvectors. The available BFSS eigenvector estimates give the required charge-graph weights for every $q<5/2$; choosing $2<q<5/2$ permits the usual scattering column and its first energy derivative. All physical complementary components must be included in (1).

For every actual point eigenvalue $\lambda$ in the interval, let $P_\lambda$ denote its full orthogonal spectral projection. The actual charge Green calculation in [comparison pole cancellation](actual-comparison-pole-cancellation.md) gives

$$
\boxed{
P_\lambda r_h(e)=(\lambda-e)a_\lambda(e),
\qquad a_\lambda(e)=P_\lambda P_h(e).
}
\tag{2}
$$

The rightmost expression means the justified eigenvector pairing, rather than applying an $L^2$ projection to an arbitrary distribution. Its first derivative has the same meaning. The physical charge commutator with a large-radius cutoff controls the boundary error, which tends to zero using the two opposite weighted graph norms. Thus (2) uses actual BFSS eigenvectors, including eigenvalues at child thresholds. The accepted weighted eigenfunction input is recorded in [threshold conormal response](threshold-conormal-response.md), equation (13), and [positive threshold weighted resolvent](positive-threshold-weighted-resolvent.md).

In particular,

$$
P_\lambda r_h(\lambda)=0.
\tag{3}
$$

This diagonal compatibility, not smallness of a naked matching inverse, is the source of the estimate below. It does not hold for a general independently prescribed compact source.

## Point-window theorem

Fix a compact positive interval $I=[a,b]$, a smaller interval $I_0\Subset(a,b)$, and

$$
w=b-a,\qquad d=\operatorname{dist}(I_0,\mathbb R\setminus I)>0.
\tag{4}
$$

Assume that $r=r_h$ is a $C^3$ column from $I$ into the physical $L^2$ space and obeys (3). The derivatives are in operator norm for a finite source-coordinate column. No weighted norm of the individual eigenvectors enters the bound after (3) is established.

Define the removable near-point correction

$$
A_I(e)=\sum_{\lambda\in\sigma_{\rm p}(H_h)\cap I}
\frac{P_\lambda r(e)}{\lambda-e},
\tag{5}
$$

where at $e=\lambda$ its term is defined as $-P_\lambda r'(\lambda)$. The complete eigenspace at each $\lambda$ is included. Then $A_I$ is $C^1$ throughout $I$, with

$$
\boxed{\begin{aligned}
\|A_I(e)\|
&\le\|r'(e)\|+\int_I\|r''(t)\|\,dt,\\
\|A_I'(e)\|
&\le\frac12\|r''(e)\|
+\frac12\int_I\|r'''(t)\|\,dt.
\end{aligned}}
\tag{6}
$$

These constants do not depend on the number of point eigenvalues, their degeneracies, their distances from $e$, or their separation from child thresholds. In particular, the point correction is controlled even when the matching inverse itself has genuine poles.

For the remaining point spectrum put

$$
A_{\rm far}(e)
=P_{\rm p,\mathbb R\setminus I}(H_h-e)^{-1}r(e),
\qquad e\in I_0.
\tag{7}
$$

This is an ordinary bounded spectral multiplier, since its spectral support is at distance at least $d$ from $e$. If $N_j=\sup_{t\in I}\|r^{(j)}(t)\|$, the complete point correction $A_{\rm p}=A_I+A_{\rm far}$ obeys

$$
\boxed{\begin{aligned}
\|A_{\rm p}(e)\|&\le d^{-1}N_0+N_1+wN_2,\\
\|A_{\rm p}'(e)\|&\le d^{-2}N_0+d^{-1}N_1
+\tfrac12N_2+\tfrac12wN_3.
\end{aligned}}
\tag{8}
$$

Equations (6)–(8) are source-dependent estimates for the actual spectral inverse product. They do not bound $\|(H_h-e)^{-1}\|$ or an unweighted matching-matrix inverse.

## Proof without a channel-count loss

For $\lambda\ne e$, Taylor's formula and (3) give

$$
\frac{P_\lambda r(e)}{\lambda-e}
=-P_\lambda r'(e)
-P_\lambda\int_e^\lambda
\frac{\lambda-t}{\lambda-e}r''(t)\,dt.
\tag{9}
$$

For $t\ge e$, define the spectral multiplier

$$
K_+(e,t)=
\sum_{\substack{\lambda\in\sigma_{\rm p}(H_h)\cap I\\\lambda\ge t}}
\frac{\lambda-t}{\lambda-e}P_\lambda.
\tag{10}
$$

For $t\le e$, use

$$
K_-(e,t)=
\sum_{\substack{\lambda\in\sigma_{\rm p}(H_h)\cap I\\\lambda\le t}}
\frac{t-\lambda}{e-\lambda}P_\lambda.
\tag{11}
$$

Values at the coincident endpoint can be set to zero. Every coefficient in (10)–(11) lies in $[0,1]$. Orthogonality therefore gives $\|K_\pm(e,t)\|\le1$, independently of the number or spacing of the eigenvalues. Summing (9) before taking norms yields

$$
A_I(e)=-P_{\rm p,I}r'(e)
+\int_a^eK_-(e,t)r''(t)\,dt
-\int_e^bK_+(e,t)r''(t)\,dt.
\tag{12}
$$

The first estimate in (6) follows. Summing separate eigenvector estimates before using orthogonality would lose precisely the uniformity needed here.

For the derivative, expand $r(\lambda)$ through second order about $e$. For $\lambda\ne e$,

$$
\begin{aligned}
\frac{d}{de}\left[\frac{P_\lambda r(e)}{\lambda-e}\right]
&=\frac{P_\lambda[(\lambda-e)r'(e)+r(e)]}{(\lambda-e)^2}\\
&=-\frac12P_\lambda r''(e)
-\frac12P_\lambda\int_e^\lambda
\frac{(\lambda-t)^2}{(\lambda-e)^2}r'''(t)\,dt.
\end{aligned}
\tag{13}
$$

Its removable value at $e=\lambda$ is $-\tfrac12P_\lambda r''(\lambda)$. The squared coefficient in the last line is again at most one. The same summation gives

$$
A_I'(e)=-\frac12P_{\rm p,I}r''(e)
+\frac12\int_a^eK_-(e,t)^2r'''(t)\,dt
-\frac12\int_e^bK_+(e,t)^2r'''(t)\,dt,
\tag{14}
$$

proving the second bound in (6). Finite point multiplicity in $I$ gives ordinary differentiability directly; equations (12) and (14) make its constants independent of that multiplicity. The spectral bounds $d^{-1}$ and $d^{-2}$ on (7) prove (8).

## Fifth-order consequence

For the normalized fifth-order comparison, suppose one constructs the actual sharp-energy residual on an interval $I_h$ of width at most $c_w h$, with the observation interval separated from its endpoints by $c_dh$, and proves

$$
\boxed{
\sup_{e\in I_h}\|r_h^{(j)}(e)\|
\le C_jh^{6-j},\qquad j=0,1,2,3.
}
\tag{15}
$$

Then (8) gives the explicit orders

$$
\boxed{\begin{aligned}
\|A_{{\rm p},h}(e)\|
&\le(c_d^{-1}C_0+C_1+c_wC_2)h^5,\\
\|A_{{\rm p},h}'(e)\|
&\le(c_d^{-2}C_0+c_d^{-1}C_1
+\tfrac12C_2+\tfrac12c_wC_3)h^4.
\end{aligned}}
\tag{16}
$$

Thus actual eigenpoles do not by themselves obstruct the desired comparison orders once the compatible residual jet (15) is available. The point part requires a second and third energy derivative of the residual to obtain the uniform derivative bound; knowing only $r_h=O(h^6)$ and $r_h'=O(h^5)$ does not supply (16).

Only $P_h$ and its first derivative need the weighted eigenvector pairings in (2). The proof of (13) uses the $L^2$ derivatives of the residual and the scalar compatibility (3), not a weighted second derivative of the non-square-integrable scattering column. This distinction is useful because two derivatives of an outgoing phase can exceed the common $q<5/2$ eigenvector weight range.

The actual captured time-dependent comparison currently supplies a small point component for the prepared detector, but it does not yet supply the sharp-energy column and all three derivatives in (15). Equation (16) is therefore a quantitative criterion for that construction, not a claim that the missing stationary jet has been built. The continuous pole-subtracted resolvent product must still be estimated separately.

## Normalization at an eigenenergy

The removable correction in (5) has a specific meaning. At $e=\lambda$,

$$
A_\lambda(\lambda)=-P_\lambda r'(\lambda)
=a_\lambda(\lambda),\qquad
A_\lambda'(\lambda)=-\tfrac12P_\lambda r''(\lambda).
\tag{17}
$$

Subtracting it from the prepared column selects the scattering solution orthogonal to that actual eigenspace. This is the point component required by comparison with an outgoing wave operator.

A frozen-source vertical limit behaves differently. For $z=e+i\eta$ while holding $r(e)$ fixed, the point contribution is

$$
P_\lambda(H_h-e-i\eta)^{-1}r(e)
=\frac{\lambda-e}{\lambda-e-i\eta}a_\lambda(e).
\tag{18}
$$

At $e=\lambda$ it is identically zero, regardless of $a_\lambda(\lambda)$. It therefore does not remove the prepared column's eigencomponent. Differentiating (18) with respect to $e$ at fixed $\eta$ can produce an $O(\eta^{-1}a_\lambda)$ boundary layer. The limit and the derivative cannot be interchanged without choosing the normalization.

One may either add the explicit point correction in (17) to the reduced physical inverse formula, or use a jointly varying source $r(z)$ that obeys $P_\lambda r(z)=(\lambda-z)a_\lambda(z)$ in a justified complex-energy construction. The latter is not assumed to exist for an arbitrary incoming weighted jet. Equations (5)–(16) use the real removable extension and explicit point-orthogonal normalization, so no such complex continuation is required.

## Scope

The new estimate controls the complete actual point-spectrum contribution with source-dependent constants and explicit energy derivatives. It retains all poles and uses their cancellation in a compatible residual; it neither asserts that the poles are absent nor infers a uniform continuous-spectrum inverse. It also does not turn the accepted physical-time residual decay into the missing sharp-energy $C^3$ residual automatically. That construction and the continuous comparison difference are the remaining steps for the proposed Cook/time-moment application.

