# Binary original Cauchy spectral observation

Date: 2026-10-16. Batch: 053. Status: an exact bounded spectral synthesis of the original complete incoming coefficient row. On an energy window of width $O(h)$ it transfers the unchanged physical preparation error to the same mixed incoming observation with error $O(h^{9/2})$. A two-parameter version retains the original energy-dependent cap source and its full spectral jump. These are upper and comparison estimates; no nonzero lower bound or identification of the old packet with the selected fixed-lobe stationary source follows. The unit [ENTRY](../ENTRY.md), current status and batch 052 report were read. No unchanged certificate was rerun.

## Actual row and preparation

Keep the actual physical Hamiltonian $H=\mathbb H_h$, the complete physical value and scaled-conormal trace $\mathcal C_-$, and the original reference coefficient extractor

$$
\Gamma_h(E)
=G_{2,h}(E)^{-1}S_{2,h}(E)^*J_h,
\qquad
G_{2,h}(E)=S_{2,h}(E)^*J_hS_{2,h}(E).
\tag{1}
$$

The source space is the entire original $\mathscr B_h$ in its common energy identification. Its phase projector, ordinary type, physical sign, full Clifford module, both reflected supports and endpoint reconstruction remain. In particular (1) is the full reference current-Gram inverse. No scalar entry replaces it.

Choose a fixed physical energy cutoff $\phi(H)$ equal to one on the windows used below. The accepted Cartesian graph and complete trace bound in [the normalized height comparison](stationary-normalized-height-comparison.md#global-inverse-and-local-pair) gives

$$
T_h:=\mathcal C_-\phi(H):\mathscr H\longrightarrow\mathscr Y_h,
\qquad \|T_h\|\le Ch^{-1/2}.
\tag{2}
$$

This includes both conormal and value rows and every fast component. The trace is on the actual buffered physical section. Its $h$-width collar is compatible with $\rho=h^{5/16}$ because $h/\rho\to0$.

The existing common positive-root construction and [energy-dependent complete observation](stationary-good-energy-normalization.md#complete-observation) give

$$
\sup_{E\in I_0}h^j\|\partial_E^j\Gamma_h(E)\|\le C_j,
\qquad j=0,1,2,
\tag{3}
$$

on a fixed smaller regular parameter interval. Here the second derivative uses the same finite construction, with two differentiated Duhamel integrals instead of one. Each energy derivative of a finite positive-root propagation costs at most $h^{-1}$; the positive-root Sylvester inverses remain uniformly bounded, and differentiating the full Gram inverse uses $\partial_EG^{-1}=-G^{-1}(\partial_EG)G^{-1}$. The original finite semiclassical source graphs absorb the differentiated finite symbols. No derivative of a global resolvent or of a nonunique exact correction is taken. The constants are operator norms, independent of $\dim\mathscr B_h$.

Only the scaled estimate (3) is used. The original source action and transport from the central section to $-\rho$ can depend on energy. They are not removed by declaring the reference coefficient independent of energy, nor is an unscaled $O(1)$ derivative estimate asserted in a different gauge.

For the unchanged captured outgoing detector preparation, keep the exact maps and all four histories of [terminal channel completion](binary-terminal-channel-completion.md):

$$
d_h=J_0(0)f_h,\qquad
a_h=a_{{\rm out},h},\qquad
\Delta_h=W_ha_h-d_h,
\qquad \|\Delta_h\|\le C h^5.
\tag{4}
$$

The notation in (4) denotes that actual captured preparation and its derived outgoing coefficient. It does not identify a bare triangle packet, a fixed-lobe stationary source, and an independently synthesized Poisson packet. If the particular detector was obtained by an exact Gram normalization, that same normalized detector is used in (4).

## Bounded spectral synthesis

Fix $\omega\in C_c^\infty(\mathbb R)$ and a center $E_*$ such that the support of $\omega((E-E_*)/h)$ lies in $I_0$. Define the operator-valued function

$$
\gamma_h(\sigma)
=\omega(\sigma)\Gamma_h(E_*+h\sigma),
\qquad
\widehat\gamma_h(t)=\int_{\mathbb R}e^{-it\sigma}\gamma_h(\sigma)\,d\sigma.
\tag{5}
$$

Extend $\gamma_h$ by zero using this smooth cutoff. Equations (3) and (5) imply, in the actual operator norm,

$$
\int_{\mathbb R}\|\widehat\gamma_h(t)\|\,dt\le C_\omega.
\tag{6}
$$

Indeed, for $|t|\le1$ use $\|\widehat\gamma_h(t)\|\le\|\gamma_h\|_{L^1}$, and for $|t|>1$ integrate twice by parts to obtain $\|\widehat\gamma_h(t)\|\le |t|^{-2}\|\gamma_h''\|_{L^1}$. This proof is valid in a Banach space of bounded operators and uses no Hilbert--Schmidt norm or source-rank factor.

The exact observation is the norm-convergent Bochner integral

$$
\boxed{
\mathcal O_{\omega,h}
=\frac1{2\pi}\int_{\mathbb R}
\widehat\gamma_h(t)\,T_h\,
e^{it(H-E_*)/h}\,dt,
\qquad
\|\mathcal O_{\omega,h}\|\le C_\omega h^{-1/2}.
}
\tag{7}
$$

The order in (7) is essential: the physical spectral evolution occurs before the complete trace and the energy-dependent coefficient row. The spectral theorem and Fourier inversion give the equivalent ordered integral

$$
\mathcal O_{\omega,h}u
=\int \omega\!\left(\frac{E-E_*}{h}\right)
\Gamma_h(E)\mathcal C_-\phi(E)\,dP_H(E)u.
\tag{8}
$$

Equation (8) is defined by (7); it is not obtained by multiplying a fixed-energy generalized eigenvector by an unbounded trace without a domain statement. Scalar pairings, or finite spectral sums followed by (7), give the same weak integral. No physical limiting absorption constant is needed.

For a fixed source coefficient $v\in\mathscr B_h$, $v^*\mathcal O_{\omega,h}$ is the corresponding bounded scalar observation. Its physical adjoint is

$$
\mathcal O_{\omega,h}^*v
=\frac1{2\pi}\int
e^{-it(H-E_*)/h}T_h^*\widehat\gamma_h(t)^*v\,dt.
\tag{9}
$$

Here $T_h^*$ is the bounded adjoint of the energy-filtered complete trace. Thus (9) retains the full dual value and conormal source and the exact adjoint of (1); a value-only boundary distribution is not substituted.

An additional linear phase does not alter the estimate. The multiplier $e^{it_*E/h}\omega((E-E_*)/h)\Gamma_h(E)$ gives exactly $\mathcal O_{\omega,h}e^{it_*H/h}$. It translates the physical time kernel and has the same norm as (7).

## Same prepared mixed observation

Applying (7) to (4) proves the new comparison

$$
\boxed{
\|\mathcal O_{\omega,h}W_ha_h
-\mathcal O_{\omega,h}d_h\|
\le C_\omega h^{9/2}
=o(h^{13/3}).
}
\tag{10}
$$

This estimate holds for the complete original coefficient row, and therefore for every bounded scalar test of that row. It is an exact energy-tested comparison, not a pointwise energy estimate. It also holds after the additional linear phase described above.

Let $P_{\rm ch}=W_hW_h^*$ and use the exact channel energy representation from [energy-resolved contact observation](energy-resolved-contact-observation.md#actual-energy-fiber). Write $\widehat a_h(E)=\mathscr F_{\rm ch}a_h(E)$ and keep the original stationary channel row

$$
A_{\rm orig}(E)=\Gamma_h(E)\mathcal C_-\Psi_{\rm ch}(E).
\tag{11}
$$

Then (10) has the precise interpretation

$$
\boxed{
\int \omega\!\left(\frac{E-E_*}{h}\right)
A_{\rm orig}(E)\widehat a_h(E)\,dE
=\mathcal O_{\omega,h}J_0(0)f_h+O_{\mathscr B_h}(h^{9/2}).
}
\tag{12}
$$

The left side is understood through the bounded spectral synthesis if an ordinary fiberwise integral has not separately been justified. It is the actual incoming observation of the same outgoing coefficient, with no derivative of $W_h$, $W_h^*$ or $\widehat a_h$.

All physical spectral components of $d_h$ are present on the right. In particular (8) contains the atom contribution

$$
\sum_{\lambda\in\sigma_{\rm p}(H)}
\omega\!\left(\frac{\lambda-E_*}{h}\right)
\Gamma_h(\lambda)\mathcal C_-\phi(\lambda)P_\lambda d_h.
\tag{13}
$$

The exact channel contains no such atoms. Their contribution is controlled as part of (10), not omitted before estimating it. More generally, $\|(1-P_{\rm ch})d_h\|\le Ch^5$, and hence its entire observed contribution is $O(h^{9/2})$.

Separate scalar normalization also remains legitimate with its actual denominator. If $m_h=\|a_h\|$ and $n_h=\|d_h\|$, the comparison in [prepared good energy](binary-prepared-good-energy.md#same-preparation-and-denominator) gives

$$
\left\|\mathcal O_{\omega,h}
\left(W_h\frac{a_h}{m_h}-\frac{d_h}{n_h}\right)\right\|
\le \frac{C_\omega}{m_h}h^{9/2}.
\tag{14}
$$

There is no replacement of a small selected-channel denominator by one.

## Energy-dependent cap source

The source parameter of the [one-ended spectral jump](binary-one-ended-spectral-jump.md#retained-one-ended-identity) must also be retained. Let $q_h(E)=q_{+,E}$ denote that same outgoing cap source, or another one of its explicitly retained cap, lateral or fast terms. For the following quantitative statement require the compact extension

$$
Q_h(\sigma)=\eta(\sigma)q_h(E_*+h\sigma),
\qquad \eta=1\text{ on }\operatorname{supp}\omega,
\qquad
M_{q,h}:=\sum_{j=0}^2\|\partial_\sigma^jQ_h\|_{L^1(\mathscr H)}<\infty.
\tag{15}
$$

No uniform power of $h$ for $M_{q,h}$ is inferred from an unweighted packet comparison. The actual source's finite physical graphs must supply that power when needed. A finite-order smooth Poisson source has such an extension at each fixed $h$; a merely energy-measurable globally normalized source need not satisfy a uniform version of (15).

With $\widehat Q_h(s)=\int e^{-is\sigma}Q_h(\sigma)d\sigma$, the exact channel diagonal is

$$
\begin{aligned}
\mathcal I_{\omega,h}^{\rm ch}[q]
&:=\int \omega\!\left(\frac{E-E_*}{h}\right)
\Gamma_h(E)\mathcal C_-\phi(E)
P_{\rm ch}\,dP_H(E)q_h(E)\\
&=\frac1{(2\pi)^2}\iint
\widehat\gamma_h(t)T_h
e^{i(t+s)(H-E_*)/h}P_{\rm ch}\widehat Q_h(s)\,ds\,dt.
\end{aligned}
\tag{16}
$$

The two Fourier variables in (16) are independent. Using the source parameter as if it were already the physical spectral variable would lose one of them. The absolute convergence proof from (6) gives

$$
\boxed{\|\mathcal I_{\omega,h}^{\rm ch}[q]\|
\le C_\omega h^{-1/2}M_{q,h}.}
\tag{17}
$$

The full-space formula is identical without $P_{\rm ch}$, and contains the actual sum with $q_h(\lambda)$ in place of $d_h$ in (13). Channel reduction, rather than a formal deletion, removes its atoms.

Using the resolvent signs of the cited one-ended identity, the original mixed jump is exactly

$$
\begin{aligned}
&\int \omega\!\left(\frac{E-E_*}{h}\right)
\Gamma_h(E)\mathcal C_-\phi(H)P_{\rm ch}
[R_H^-(E)-R_H^+(E)]P_{\rm ch}q_{+,E}\,dE\\
&\hspace{35mm}=-2\pi i\,\mathcal I_{\omega,h}^{\rm ch}[q_+].
\end{aligned}
\tag{18}
$$

This is a weak spectral-distribution identity, with (16) as its bounded realization. It is not a bound on one boundary resolvent or a uniform limiting absorption theorem. In a regular fiber chart its integrand is $-2\pi i\,\omega A_{\rm orig}(E)\alpha_q(E)$, with the same on-shell source coefficient and the same original row as before.

Every source in the compact identity is still present. In particular, for an exact local field $U_E$ and its actual compact cutoff,

$$
q_{-,E}+q_{+,E}+q_{{\rm lat},E}+q_{{\rm fast},E}
=(H-E)(\chi U_E),
\tag{19}
$$

the sum of the corresponding spectral diagonals in (16) is zero. One can see this directly in the two-Fourier formula. Put $V_h(\sigma)=\eta(\sigma)\chi U_{E_*+h\sigma}$, retaining its actual operator graph. Then

$$
\widehat Q_{{\rm all},h}(s)
=(H-E_*)\widehat V_h(s)-ih\partial_s\widehat V_h(s),
\qquad
e^{i(t+s)(H-E_*)/h}\widehat Q_{{\rm all},h}(s)
=-ih\partial_s\left[e^{i(t+s)(H-E_*)/h}\widehat V_h(s)\right].
\tag{20}
$$

The integral in $s$ vanishes with the compact smooth energy extension and its integrable Fourier graph. This proves the range cancellation without a limiting absorption estimate, including its atom fibers. It does not make an individual cap diagonal zero and does not permit removal of any cancelling term.

## Full normalization and remaining identification

Equation (1) retains the complete original reference normalization. It is distinct from the further real-energy matrix $A_0(E)^{-1}$ that normalizes a globally corrected field in [stationary good energy normalization](stationary-good-energy-normalization.md). That theorem controls its norm on a large measurable set; it does not give the two scaled energy derivatives required in (6) or (15). Therefore this note does not insert $A_0(E)^{-1}$ into a smooth multiplier and keep the same constant. If it occurs in the original cap family, it stays in that family; a quantitative use of (17) must then control its actual Fourier norm. No scalar normalization replaces the full matrix.

The exact synthesis (7) uses all physical times. On the width-$h$ window its rescaled Fourier kernel has a fixed physical time scale. Even when every fixed derivative in (3) is available, truncating at a fixed $|t|\le T$ leaves a tail bounded by $C_Nh^{-1/2}T^{-N}$, which supplies no positive power of $h$ for fixed $T$. A separate geometric Fourier-integral calculation could improve that tail for a specified wider-window phase, but it is not a consequence of (3). Thus (12) cannot be evaluated solely by replacing the full unitary group with its known local finite-time propagation.

The new comparison controls the exact mixed incoming functional of the unchanged captured detector preparation, below the stationary observation scale. To obtain a nonzero mixed jump, one still has to identify that tested preparation with the actual $q_{+,E}$ diagonal and evaluate $\mathcal O_{\omega,h}J_0(0)f_h$ against the original selected stationary source. The old squeezed packet and the fixed-lobe stationary family are not equated here. Nor does closeness of two normalized coefficient vectors prove that this particular scalar observation is nonzero.

No global time graph, continued capture of the physical comparison error, new source preparation, or prescribed-energy radiation statement is used to obtain (10), (12), or (18).
