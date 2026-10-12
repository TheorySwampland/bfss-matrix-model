# SU(3) fixed-tail outer Schur estimate

Date: 2026-10-12. Status: new actual signed ordinary-sector form estimate, pending independent review. The unit [ENTRY.md](../ENTRY.md) was read in full. This note isolates the operator estimate on an outer $2+1$ tube. It retains the entire charged internal form and all cross-block occupations. The finite representation calculation is not repeated.

## Result

Fix a sufficiently small tube width $\delta>0$. Use the intrinsic SU(3) $2+1$ slice, the exact positive density, and a product Dirichlet domain whose slow base satisfies

$$
R<r<2R,\qquad |B|<\delta r,
\tag{1}
$$

where $r$ is the trace-normalized outer center radius and $B$ is the full internal SU(2) tuple. The fast boundary is a fixed smaller conic tube. Enlarging either annular ratio or tube width by a fixed factor only changes constants. Let $J$ be the normalized compactly cut covariant fast embedding, $P=JJ^*$, and $Q=1-P$.

Let $\lambda$ be an ordinary Spin(9) label, let $\chi$ be either canonical color-conjugation sign, and let $\tau=\tau_{\lambda,\chi}$ be its actual $2+1$ threshold. Write

$$
q_s[f]=q_2[f]+T_{\rm center}[f]
$$

for the full physical slow form in the extracted signed ordinary sector. There are constants $K,c,C,R_0>0$, independent of $\lambda,\chi,\tau,R$, such that for

$$
\boxed{R\ge R_0,\qquad R\ge K(1+\tau),}
\tag{2}
$$

the actual complementary compression obeys

$$
\boxed{QH_{3,\lambda,\chi}Q\ge\tau+cR.}
\tag{3}
$$

For every $0\le E\le\tau+cR/2$, its actual charge-map Schur form satisfies

$$
\boxed{
\mathfrak f_{\lambda,\chi,E}[f]
\ge(1-CR^{-3})q_s[f]-E\|f\|^2-CR^{-2}\|f\|^2.
}
\tag{4}
$$

The minimizing complementary vector $g_E(f)$ is defined on the full slow form domain, without an internal spectral cutoff, and obeys

$$
\boxed{
\|g_E(f)\|^2\le C\left(R^{-4}q_s[f]+R^{-3}\|f\|^2\right).
}
\tag{5}
$$

All constants depend only on the fixed geometric tube and annular comparability constants. In particular they do not depend on a coercivity constant for a high internal angular sector. If the actual signed threshold has $\tau\le C_{m,r}b^{2/3}$, then (2) holds at every $R\ge A_{m,r}b^{2/3}$ for sufficiently large $b$. No assumption $|B|=o(b^{2/3})$ is used.

## Charged occupation comparison

The internal form before imposing block color singlets is

$$
q_2^{\rm ung}=T_B+V_B+F_B\ge0.
\tag{6}
$$

This is the averaged internal-supercharge identity; the gauge terms cancel under the spinor trace. It holds in every internal color representation. It does not use the Gauss law for an individual internal charge.

Let $N$ count scalar cross-block bosons and fermions relative to the scalar fast vacuum, and let $P_0$ be that vacuum projection on the full fast plane. The actual frequency is $\omega(r)=\sqrt{3/2}\,r$, and residual central neutrality gives

$$
H_f^0=\omega(r)N,\qquad N\ge2(1-P_0).
\tag{7}
$$

The vacuum is a block-color singlet, and its covariant contraction preserves the ordinary label and canonical conjugation sign. Hence $q_2^{\rm ung}\ge\tau$ on its vacuum coefficient. The internal form commutes with $N$ and $P_0$. Combining this lossless vacuum statement with (6) proves the exact coarse occupation inequality

$$
\boxed{
q_2^{\rm ung}[v]\ge\tau\|P_0v\|^2
\ge\tau\|v\|^2-\frac\tau2\langle N\rangle_v.
}
\tag{8}
$$

This estimate includes arbitrary charged inner states and arbitrary occupation. It deliberately uses a loss of size $\tau$ per pair: in the present outer regime $R\gg\tau$, the fast gap absorbs that loss. No fixed-tail tensor comparison for each occupied color representation is required.

## Actual complementary gap

Apply the exact kinetic and potential comparison of [actual threshold-relative complementary gap](actual-threshold-complement-gap.md), including its compact fast projection and domain construction. Its proof uses (8) in exactly the position of its previous rectangular occupation bound. The argument can also be summarized directly.

After an invariant fast localization to $|Y|\le2L$, the actual form is bounded below by

$$
\begin{aligned}
q_3[v]\ge{}&(1-\epsilon)q_2^{\rm ung}[v]+(1-\epsilon)T_{\rm center}[v]
+\omega_0R\langle N\rangle_v\\
&-C(\delta+\eta)R\left(\langle N\rangle_v+\|v\|^2\right)
-C\left(\epsilon\delta R+L+R^{-2}\right)\|v\|^2,
\end{aligned}
\tag{9}
$$

where $\eta=CL^2/(\epsilon R^2)$. The internal kinetic coefficient is exact before the displayed $\epsilon$ potential loss; the longitudinal gauge-spin derivative remains in the positive ambient square. The slice half-density costs $CR^{-2}$ and does not multiply the internal energy.

Choose

$$
\epsilon=\frac{aR}{\tau+R},\qquad
L=\frac{M\sqrt{\tau+R}}R.
\tag{10}
$$

Then $\epsilon\tau\le aR$, $L^{-2}\le R/M^2$, and

$$
\eta\le\frac{CM^2}{a}\frac{(\tau+R)^2}{R^5}.
$$

By (2), the last expression tends uniformly to zero as $R_0$ grows. The loss $\tau N/2$ from (8) is a small fixed fraction of $RN$ when $K$ is large.

For $u\in\ker P$, the difference between the scalar and cut covariant projections and the scalar Gaussian tail give

$$
\langle N\rangle_{\theta_0u}
\ge2\|\theta_0u\|^2-2\rho_R^2\|u\|^2,
\qquad
\rho_R\le C\delta+C_jR^{-j}+Ce^{-cRL^2}.
\tag{11}
$$

The remote cutoff exponent $j$ in (11) is any prescribed fixed positive integer; it comes from the known covariant-section moments. No Gaussian tail assertion for the perturbed covariant line is needed. On the outer fast piece the exact block gap gives $V_4\ge cR^2|Y|^2$, while the full Yukawa norm is $O(R)$, so its energy is at least $cM^2(\tau+R)-CR$.

First fix small $\delta,a$, then large fast-cutoff constant $M$, and finally large $K,R_0$. Equations (8)–(11), the outer fast estimate, and the $CL^{-2}$ IMS cost prove (3). This is a comparison for the actual form compression on the product Dirichlet domain. All occupations, internal colors, and fast moment tails have been included.

## Retained estimate without angular coercivity

The [covariant diagonal calculation](covariant-channel-diagonal-form.md) gives, for every fixed charge,

$$
\|J^*Q_\alpha Jf-S_\alpha f\|
\le CR^{-3}\left(\|[B,B]f\|+\|\nabla_{B,y}f\|\right)
+CR^{-5/2}\|f\|,
\tag{12}
$$

and

$$
\|(1-P)Q_\alpha Jf\|^2
\le CR^{-3}\left(\|[B,B]f\|^2+\|\nabla_{B,y}f\|^2\right)
+CR^{-2}\|f\|^2.
\tag{13}
$$

The commuting-locus cancellation in (12) is essential: its leading internal coefficient is $R^{-3}[B,B]$, rather than $R^{-2}|B|$. The latter would have introduced a nondecaying error in the proposed collar.

The older application of (12)–(13) used a high-angular coercivity estimate. Here the raw tube bound is sufficient:

$$
T_B+V_B=q_2-F_B\le q_2+C\delta R\|f\|^2.
\tag{14}
$$

Therefore the derivative and commutator norm in (12) is at most $Cq_s[f]^{1/2}+C\sqrt R\|f\|$. Multiplication by $R^{-3}$ gives exactly the already present scalar scale $R^{-5/2}$. Similarly (13) keeps its scalar scale $R^{-2}$. If $A=J^*Q_\alpha J$ and $B_{\rm ch}=(1-P)Q_\alpha J$, the resulting actual bounds are

$$
\begin{aligned}
\|Af\|^2&\ge(1-CR^{-3})q_s[f]-CR^{-2}\|f\|^2,\\
\|Af\|^2&\le Cq_s[f]+CR^{-5}\|f\|^2,\\
\|B_{\rm ch}f\|^2&\le CR^{-3}q_s[f]+CR^{-2}\|f\|^2.
\end{aligned}
\tag{15}
$$

Thus the internal radius may be as large as the fixed fraction $\delta R$. There is no hidden growing internal-label constant in (15).

## Complementary defect and Schur form

Restrict the physical charge on its input to the signed ordinary sector, retaining unrestricted ordinary output. Use the rectangular block notation

$$
D_{\lambda,\chi}=\begin{pmatrix}A&U\\ B_{\rm ch}&C_{\rm ch}\end{pmatrix},
\qquad
\ell_0[g]=\|Ug\|^2+\|C_{\rm ch}g\|^2.
$$

The associated operator $L_0$ is the actual complementary form compression from (3). No charge is assumed to preserve an ordinary isotypic sector. The [raw covariant extraction defect](high-spin-exterior-barrier.md#covariant-extraction-estimate) and the actual tube quartic comparison give

$$
\boxed{
\|Ug\|\le C\left(R^{-3/2}\ell_0[g]^{1/2}+R^{-1}\|g\|\right).
}
\tag{16}
$$

Indeed the internal commutator is controlled by the full potential, and $V_4\le q_3+CR$ on this tube. This step uses the physical energy of a general complementary vector, not higher oscillator moments of that vector.

For $\mathcal R_E=(L_0-E)^{-1}$, (2)–(3) and $0\le E\le\tau+cR/2$ imply

$$
\|\mathcal R_E^{1/2}\|\le CR^{-1/2},\qquad
\|U\mathcal R_E^{1/2}\|\le CR^{-3/2},\qquad
\|C_{\rm ch}\mathcal R_E^{1/2}\|\le C.
\tag{17}
$$

The constants are uniform because $E/R$ is bounded. Apply the [restricted-input Schur identity](supersymmetric-schur-identity.md#restricted-input-and-unrestricted-output), with

$$
T_E=(U\mathcal R_E^{1/2})^*,\qquad
V_E=(C_{\rm ch}\mathcal R_E^{1/2})^*.
$$

It gives exactly

$$
\mathfrak f_E[f]
=\|Af\|^2-E\|f\|^2+\|B_{\rm ch}f\|^2
-\|T_EAf+V_EB_{\rm ch}f\|^2.
\tag{18}
$$

In the cancellation estimate, the coefficient of the uncancelled $\|B_{\rm ch}f\|^2$ is bounded by $E/(cR/2)$. Combining (15), (17), and (18) gives (4). The minimizing complementary vector is

$$
g_E(f)=-\mathcal R_E^{1/2}
\left(T_EAf+V_EB_{\rm ch}f\right).
\tag{19}
$$

Equations (15) and (17) then give

$$
\|g_E(f)\|\le C R^{-2}q_s[f]^{1/2}+CR^{-3/2}\|f\|,
$$

which proves (5). All statements extend from the equivariant compact core by the actual split charge form norm. The compact fast projection preserves the product Dirichlet domain, as in the complementary-gap construction. Its covariance preserves both the ordinary label and the canonical sign.

## Collar scaling

At $E=\tau$, let $d_s[f]=q_s[f]-\tau\|f\|^2$. Equation (4) reads

$$
\mathfrak f_\tau[f]
\ge(1-CR^{-3})d_s[f]
-C\left(R^{-2}+\tau R^{-3}\right)\|f\|^2.
\tag{20}
$$

For fixed lower rows and either admitted signed threshold with $\tau\le C_{m,r}b^{2/3}$, choose $A$ large enough that $R\ge Ab^{2/3}$ implies (2). Uniformly on every larger annulus,

$$
R^{-3}=O_A(b^{-2}),\qquad
\frac{R^{-2}+\tau R^{-3}}{b^2/R^2}
\le\frac{1+C_{m,r}/A}{b^2}.
\tag{21}
$$

Thus the actual Schur error is $o(b^2/R^2)$ at the entire outer collar, including its lower endpoint. The internal coordinate can simultaneously have size $O(b^{2/3})$: only $|B|/R\le\delta$ enters the fixed geometric constants.

Slow-center annular cutoffs and fixed-width internal-ratio cutoffs have IMS cost $C_\delta R^{-2}$. Their ratio to $b^2/R^2$ is $C_\delta/b^2$. They must be inserted as compatible slow-base cutoffs, or placed inside a slightly larger product domain; the projection is not asserted to preserve an unrelated sharp ambient-radius annulus. The retained angular surplus, conversion to the full physical norm, and final invariant collar gluing are separate geometric steps. This note establishes all actual complementary and Schur estimates they require at $R\ge Ab^{2/3}$.
