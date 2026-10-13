# Stationary core transmission

Date: 2026-10-14. Batch 029. Status: a new quantitative core-coverage lemma for the actual polynomial BFSS operator, including the conormal and interior-pole defects of genuine matching reconstructions. It proves the coverage part of stationary observation for a complete exterior collar. It also constructs an infinite family of actual radiation-free exterior BFSS fields that obstructs an exterior-only transmission estimate. Injectivity of radiation on the Hermitian matching kernel remains open. The deduction awaits independent review.

The unit [ENTRY.md](../ENTRY.md) was read in full. The only spectral inputs below are the actual reconstruction in [finite core radiation matrix](finite-core-radiation-matrix.md), its source identity in [stationary high-energy observation](stationary-high-energy-observation.md), and the outgoing square-integrability conclusion in [distorted exterior matching](distorted-exterior-matching.md). The compact quasimodes of [core quasimode matching](core-quasimode-matching.md) motivate allowing large observation constants; they are not inserted into a matching kernel.

## Result

Fix the ordinary type $\lambda_0=(6,6,6,0)$, with a compatible fixed conjugation sign if desired. Work at any $E>0$ in an actual finite matching chart:

$$
M_E=A_E-iT_E^*T_E,
\qquad
(H_3-E)\Psi_Ex=J_E^*M_Ex.
\tag{1}
$$

Choose $R\ge1$ so that the entire physical matching interface and bounded interior lie in $B_R\subset\mathbb R^{72}$. Set

$$
D_R=B_{4R},\qquad
\mathcal O_E=\Omega_{\rm ext}\cap B_{4R},\qquad
N_E(x)=\|\Psi_Ex\|_{L^2(D_R)}.
\tag{2}
$$

Thus $\mathcal O_E$ is a complete bounded exterior collar, including all shape and fermion components. It contains the spherical shell $B_{4R}\setminus\overline{B_{2R}}$. The norm $N_E$ is positive on the finite coordinate space: the region contains the entire interior, the full interface and an exterior collar, so a zero reconstructed field has zero boundary and pole coordinates.

There are constants depending only on the fixed BFSS coefficients and the fixed ball geometry such that

$$
\begin{aligned}
\tau_R&=C_0(1+R^3),\\
\mathfrak m_{E,R}&=C(R^6+R^3)+2ER^2,\\
q_{E,R}&=1+\frac{\sqrt{1+\mathfrak m_{E,R}}}{\tau_R^{3/2}},\\
C_{\rm cov}(E,R)&=Cq_{E,R}e^{C\tau_R}.
\end{aligned}
\tag{3}
$$

Define the actual defect-to-source norm

$$
d_E=\|J_E^*T_E^*\|_{\mathscr H_{{\rm rad},E}\to H^{-1}(D_R)}
\le \|J_E\|_{H_0^1(D_R)\to\mathscr V_E}\,\|T_E\|.
\tag{4}
$$

The finite-coordinate norm and the flux-normalized radiation norm are the ones in the chosen matching chart. Then the following coverage estimate is proved here:

$$
\boxed{
N_E(x)\le C_{\rm cov}(E,R)
\left[
\|\mathbf1_{\mathcal O_E}\Psi_Ex\|_2
+R^2d_E\|T_Ex\|
\right],\qquad x\in\ker A_E.
}
\tag{5}
$$

In particular, a genuine matching reconstruction with $N_E(x)=1$ and $R^2d_E\|T_Ex\|\le(2C_{\rm cov})^{-1}$ has at least $(2C_{\rm cov})^{-1}$ of its $L^2$ norm in this exterior collar. A putative eigenvector, for which $T_Ex=0$, obeys the sharper lower bound $\|\mathbf1_{\mathcal O_E}\Psi_Ex\|_2\ge C_{\rm cov}^{-1}N_E(x)$. Thus an exactly radiation-free state cannot hide entirely in the compact core; the required tail may still be exponentially small and nonradiating.

No nontrapping assumption, principal-ray coverage, finite-time propagation, spectral gap of $A_E$, or exclusion of interior Dirichlet poles enters (5). Its cost is large. At $R\gtrsim E\ge1$, $q_{E,R}$ is bounded, and the displayed local coverage loss is $e^{O(R^3)}$. If an admissible interface with $R(E)=O(E)$ and uniform scaled geometry were additionally established, this would be $e^{O(E^3)}$. The existing necessary onset $R(E)\gtrsim E$ is not an upper bound and does not establish that additional choice.

The separate exterior inequality

$$
\|\mathbf1_{\mathcal O_E}P_{\rm ext}^+(E)b\|_2
\le C_E\|T_{\partial,E}b\|
\tag{6}
$$

is false on unrestricted physical boundary data, at every energy covered by the existing exterior construction. This is proved below using actual BFSS outgoing Poisson fields. Consequently the remaining transmission step must use the Hermitian matching condition to constrain the nonradiating collar field. Ordinary unique continuation and the outgoing exterior inverse do not supply that constraint.

## Polynomial collar estimate

Write the full ambient differential operator as

$$
H_3=-\frac12\Delta_X+V_4(X)I+V_F(X),
\tag{7}
$$

where $V_4$ is the actual homogeneous quartic scalar potential and $V_F$ the actual homogeneous linear Hermitian matrix potential on the finite Clifford module. No positivity of $V_F$ is used. For every $u\in H^1(D_R;\mathscr F_3)$,

$$
\boxed{
\|u\|_{L^2(D_R)}
\le C_{\rm cov}(E,R)
\left[
\|u\|_{L^2(B_{4R}\setminus\overline{B_{2R}})}
+R^2\|(H_3-E)u\|_{H^{-1}(D_R)}
\right].
}
\tag{8}
$$

The negative Sobolev norm in (8) is dual to the usual $H_0^1(D_R)$ norm, not to a norm requiring zero interface trace. Thus it admits the genuine interface source in (1).

Here is a self-contained proof. Set $X=Ry$ and use the unitary scaling $U_Ru(y)=R^{36}u(Ry)$. On $D_1=B_4$ the scaled operator is

$$
\begin{aligned}
P_R&=2R^2U_R(H_3-E)U_R^{-1}=-\Delta_y+W_R(y),\\
W_R(y)&=2R^6V_4(y)I+2R^3V_F(y)-2ER^2I.
\end{aligned}
\tag{9}
$$

In particular,

$$
\|W_R\|_\infty\le\mathfrak m_{E,R},
\qquad
\|\nabla W_R\|_\infty\le C(R^6+R^3).
\tag{10}
$$

Choose $y_0\notin\overline{B_4}$ a fixed positive distance away and put $\phi(y)=|y-y_0|^2/2$. For compactly supported $h\in H^2(B_4;\mathscr F_3)$, let $w=e^{\tau\phi}h$. The conjugated operator is $S+K$, where

$$
S=-\Delta+W_R-\tau^2|\nabla\phi|^2,
\qquad
K=2\tau\nabla\phi\cdot\nabla+\tau\Delta\phi.
\tag{11}
$$

The Hermitian matrix potential gives $S^*=S$, while $K^*=-K$. Direct integration by parts, componentwise in the Clifford fiber, yields

$$
\begin{aligned}
\|e^{\tau\phi}P_Rh\|_2^2
={}&\|Sw\|_2^2+\|Kw\|_2^2
+4\tau\|\nabla w\|_2^2
+4\tau^3\||\nabla\phi|w\|_2^2\\
&-2\tau\int_{B_4}
\langle w,(\nabla\phi\cdot\nabla W_R)w\rangle\,dy.
\end{aligned}
\tag{12}
$$

All terms in (12) are real. Since $\inf_{B_4}|\nabla\phi|>0$, equations (10) and (12), with $\tau=\tau_R$ from (3) and sufficiently large fixed $C_0$, imply

$$
\tau_R^{3/2}\|e^{\tau_R\phi}h\|_2
\le C\|e^{\tau_R\phi}P_Rh\|_2.
\tag{13}
$$

The constant spectral shift $-2ER^2I$ has disappeared from the commutator. Retaining the Hermitian potential inside $S$ is the reason the exponent is $R^3$, rather than the $R^4$ obtained by absorbing its entire $L^\infty$ norm as an arbitrary error.

For $P_Rv=g\in L^2(B_4)$, choose a fixed smooth cutoff equal to one on $B_2$ and supported in $B_3$. Its derivatives lie strictly inside the observed shell $\mathcal C_1=B_4\setminus\overline{B_2}$. Testing the equation with a cutoff times $v$ gives the local Caccioppoli estimate

$$
\|\nabla v\|_{L^2(\operatorname{supp}\nabla\chi)}
\le C\left[
\sqrt{1+\mathfrak m_{E,R}}\,
\|v\|_{L^2(\mathcal C_1)}+\|g\|_2
\right].
\tag{14}
$$

Indeed, the gradient energy is bounded by a cutoff-gradient term, $\mathfrak m_{E,R}\|v\|^2$, and $|\langle g,\eta^2v\rangle|$; Cauchy–Schwarz and $2ab\le a^2+b^2$ give (14). Local elliptic regularity permits applying (13) to $\chi v$. Bounding the oscillation of the fixed weight $\phi$ and adding the already observed shell gives

$$
\|v\|_2
\le Ce^{C\tau_R}
\left[
q_{E,R}\|v\|_{L^2(\mathcal C_1)}
+\tau_R^{-3/2}\|g\|_2
\right].
\tag{15}
$$

To handle the required distributional source, write $P_Ru=F\in H^{-1}(B_4)$, set $\mu=1+\mathfrak m_{E,R}$, and solve

$$
(-\Delta+\mu)z=F,\qquad z\in H_0^1(B_4).
\tag{16}
$$

The coercive form and its energy identity give

$$
\|z\|_{H^1}\le\|F\|_{H^{-1}},
\qquad
\sqrt\mu\,\|z\|_2\le\|F\|_{H^{-1}}.
\tag{17}
$$

Consequently $v=u-z$ has an $L^2$ source:

$$
P_Rv=(\mu-W_R)z,
\qquad
\|P_Rv\|_2\le2\sqrt\mu\,\|F\|_{H^{-1}}.
\tag{18}
$$

Substitution into (15), followed by (17), bounds $u$ by $Cq_{E,R}e^{C\tau_R}$ times its shell norm plus $\|F\|_{H^{-1}}$. This step includes a conormal delta without imposing any artificial smoothness or finite-frequency estimate on that delta.

Finally, if $F_{\rm phys}=(H_3-E)u$, its scaled source is $F=2R^2U_RF_{\rm phys}$. Duality with $H_0^1$ tests gives, for $R\ge1$,

$$
\|F\|_{H^{-1}(B_4)}
\le2R^2\|F_{\rm phys}\|_{H^{-1}(B_{4R})}.
\tag{19}
$$

This proves (8). Also,

$$
q_{E,R}\le C(1+\sqrt E\,R^{-7/2}),
\tag{20}
$$

which gives the assertion following (5). The proof is an ambient matrix estimate. Applying it to gauge-invariant vectors in one fixed ordinary type is legitimate; no singular gauge quotient or symmetry-invariant Carleman weight is needed.

## Matching source

The actual reconstruction $u=\Psi_Ex$ is globally $H^1$ on $D_R$: its two traces agree across the interface. Its defect has the form

$$
(H_3-E)u=f_{\rm pole}+\gamma_\Sigma^*g,
\tag{21}
$$

where $f_{\rm pole}$ is the retained interior spectral residual and $g$ the complete conormal mismatch. Both are included in $J_E^*M_Ex$. In particular,

$$
\|(H_3-E)u\|_{H^{-1}(D_R)}
\le\|J_E\|\,\|M_Ex\|.
\tag{22}
$$

The trace theorem establishes the boundary contribution at the correct orders: $\gamma_\Sigma:H_0^1(D_R)\to H^{1/2}(\Sigma)$ is bounded, so $\gamma_\Sigma^*:H^{-1/2}(\Sigma)\to H^{-1}(D_R)$ is bounded. The pole part is an $L^2$ source. An interior Dirichlet pole is therefore neither excluded nor absorbed into an uncontrolled inverse.

The physical variational identity extends to arbitrary ambient test vectors by applying the gauge and ordinary-type projectors to the tests; $H_3$, $u$ and the source have the stated symmetry. Equation (21) is thus the ambient distributional equation needed for (8).

Combining (8) and (22) gives, for every finite matching coordinate,

$$
N_E(x)\le C_{\rm cov}(E,R)
\left[
\|\mathbf1_{\mathcal O_E}\Psi_Ex\|_2
+R^2\|J_E\|\,\|M_Ex\|
\right].
\tag{23}
$$

On $\ker A_E$, equation (1) reads

$$
(H_3-E)\Psi_Ex=-iJ_E^*T_E^*T_Ex.
\tag{24}
$$

Equations (4), (23) and (24) prove (5). This establishes the first stationary coverage line for a specified, complete physical collar. It does not establish coverage by a regular-triangle subset of that collar.

## Actual exterior obstruction

The boundary space in the fixed ordinary type $\lambda_0$ is infinite-dimensional. One can see this directly on a generic boundary slice of the gauge-and-rotation action: the compatible equivariant seed used in the stationary construction can be multiplied by arbitrary smooth scalar slice functions. The quotient slice has positive dimension. If a fixed conjugation sign is imposed, use conjugation-invariant scalar multipliers on the seed and its conjugate. This preserves the chosen nonzero sign space and still gives infinitely many independent smooth boundary sections.

At the fixed energy $E$, however, the actual map

$$
T_{\partial,E}:H^{1/2}(\Sigma)_{\lambda_0}
\longrightarrow\mathscr H_{{\rm rad},E}
\tag{25}
$$

has finite-dimensional target. Hence its kernel contains infinitely many independent smooth nonzero boundary values $b$. For each such $b$, the actual outgoing Poisson field

$$
w_b=P_{\rm ext}^+(E)b
\tag{26}
$$

has the following properties, all supplied by the existing BFSS exterior construction:

* $(H_3-E)w_b=0$ on $\Omega_{\rm ext}$ and $\operatorname{tr}_\Sigma w_b=b$.
* Every distorted open amplitude vanishes.
* The radiation-free weighted bootstrap and complementary reconstruction put $w_b$ in $L^2(\Omega_{\rm ext})$.
* $\|w_b\|_{L^2(\mathcal O_E)}>0$: otherwise its $H^1$ trace from this full collar would vanish, contradicting $b\ne0$.

The Poisson map is injective because its trace is $b$, so these fields are linearly independent. They disprove (6) for the actual BFSS operator. They are exterior fields with nonzero interface data, not global eigenfunctions.

This obstruction is not exhausted by the finitely many explicitly retained closed or threshold channels. The complementary elliptic response also accepts arbitrary boundary data. Removing finitely many additional boundary functionals still leaves an infinite-dimensional family in (25).

The exact high-boundary reduction explains why this family does not answer the global spectral question. Let $B=(1-\Delta_\Sigma)^{1/2}$, take the actual coercive cutoff $P_L$, and, at an interior pole, also impose the finite compatibility conditions $C_E^{\rm pole}b=0$. There are still infinitely many smooth choices satisfying

$$
P_Lb=0,\qquad T_{\partial,E}b=0,
\qquad C_E^{\rm pole}b=0.
\tag{27}
$$

For the raw augmented coordinate $z=(b,0)$, the previously proved actual boundary coercivity gives

$$
\operatorname{Re}\langle z,\widehat{\mathcal M}_Ez\rangle
\ge\frac12\|B^{1/2}b\|_2^2>0.
\tag{28}
$$

Thus these radiation-free fields fail the conormal matching condition by a definite high-boundary energy. They are not in the exact high-row lift and cannot be inserted into $\ker A_E$. Equation (28) identifies where the core information first excludes them. For actual lifted low coordinates, the remaining conormal relation still has to control the surviving nonradiating collar component.

## Next transmission target

The preceding result permits replacing the unspecified core-coverage input by (5). A sufficient remaining estimate is now precisely

$$
\|\mathbf1_{\mathcal O_E}\Psi_Ex\|_2
\le c_{{\rm out},E}\|T_Ex\|,
\qquad x\in\ker A_E.
\tag{29}
$$

If proved with a finite constant, it would give

$$
\|T_Ex\|\ge
\frac{N_E(x)}{C_{\rm cov}(E,R)
\bigl(c_{{\rm out},E}+R^2d_E\bigr)},
\qquad x\in\ker A_E,
\tag{30}
$$

and hence injectivity at that energy. The actual exterior family above proves that (29) must exploit the core matching condition; it cannot be established for arbitrary Poisson data and then restricted afterwards.

A version with an error $\epsilon_E N_E(x)$ on the right side of (29) would suffice only when $C_{\rm cov}(E,R)\epsilon_E<1$. The explicit bound in (3) does not certify that absorption from a merely algebraically small exterior error such as $O(R^{-1/2})$. This is a limitation of the available bounds, not a lower bound on the optimal coverage constant. A successful perturbative continuation must either control the nonradiating collar component directly on the exact lift or prove a substantially sharper matched-core estimate.

The new advance is therefore a complete quantitative coverage calculation with the actual distributional matching source, together with an actual-operator obstruction that locates transmission in the core-dependent conormal relation. It supplies neither a nonzero joint kernel nor its exclusion. The positive point-spectrum question remains undecided.

The subsequent [matched collar calculation](matched-collar-transmission.md) expresses the actual dissipative high lift through its Hermitian counterpart. Its correction is controlled exactly by radiation, and a positive radiation singular value on a conservative conormal spectral window would imply the required collar transmission. That finite input remains unevaluated; the same calculation proves pure-pole exclusion and a full radiation-free physical-Gram identity.
