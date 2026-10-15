# Matching source pole cancellation

Date: 2026-10-16. Batch: 048. Status: exact source-coupled matching identities and quantitative pole, height, and tail bounds for actual globally admissible collar sources. The bounds retain the physical eigenprojection, interior pole coordinates, and energy dependence of the source. They do not exclude an eigenvalue or bound a matching inverse on arbitrary data. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

## Fixed physical chart

Use one fixed augmented matching chart from [matching kernel energy derivative](matching-kernel-energy-derivative.md) and [positive threshold weighted resolvent](positive-threshold-weighted-resolvent.md). Write its coordinate map, reference inverse, and Poisson map as

$$
Ju=(P_L\operatorname{tr}_\Sigma u,P_Zu_{\rm int}),\qquad
B_0(z),\qquad \Psi_z.
$$

The interface, complete angular and child window, boundary cutoff, and whole retained interior spectral window $Z$ stay fixed while $z$ varies. If $A_Z$ is the interior Dirichlet operator on $Z$, its augmented block is $A_Z-zI_Z$. It must not be replaced by a zero block away from an interior pole. All high boundary and physical complementary contributions remain in these actual maps.

The accepted exact inverse identity is

$$
R(z):=(H-z)^{-1}
=B_0(z)+\Psi_zM(z)^{-1}\Psi_{\bar z}^*.
\tag{1}
$$

For a holomorphic physical source column $F(z)$, define its finite matching source

$$
j(z)=\Psi_{\bar z}^*F(z).
\tag{2}
$$

Its response is therefore

$$
F(\bar z)^*R(z)F(z)
=F(\bar z)^*B_0(z)F(z)
+j(\bar z)^*M(z)^{-1}j(z).
\tag{3}
$$

The reflected bra in (2)--(3) includes the incoming field at a real outgoing boundary value. The statements below start for nonreal $z$ and require no analytic continuation through a threshold.

## Exact-range source identity

Let $e(z):\mathbb C^m\to D(H)$ be a holomorphic globally admissible column. It may be a smooth compact global lift. Set

$$
F(z)=(H-z)e(z),\qquad a(z)=Je(z).
\tag{4}
$$

Then the actual finite source obeys

$$
\boxed{
j(z)=M(z)a(z),\qquad
M(z)^{-1}j(z)=a(z).
}
\tag{5}
$$

To prove the first equality, decompose $e(z)=\Psi_za(z)+w_z$ with $Jw_z=0$. The reflected Poisson equation annihilates the form pairing of $w_z$ with $\Psi_{\bar z}$. The remaining pairing is exactly the definition of $M(z)$. Thus (5) uses the full augmented physical chart, including its energy-dependent interior block. It is a source identity, not an estimate obtained by multiplying $\|M^{-1}\|$ by an unrelated source norm.

In fact the complete physical identities are

$$
\boxed{
R(z)F(z)=e(z),\qquad
F(\bar z)^*R(z)F(z)=e(\bar z)^*(H-z)e(z).
}
\tag{6}
$$

The finite inverse in (3) can have a genuine eigenpole while the coupled response (6) is regular. All factors arising from physical complementary elimination, the normal-form congruence, and smooth energy elimination must be retained when (2) is evaluated in those coordinates; the exact transformations preserve (5)--(6).

Differentiation keeps both source terms:

$$
F'(z)=(H-z)e'(z)-e(z),\qquad
j'(z)=M'(z)a(z)+M(z)a'(z).
\tag{7}
$$

For example, with $e$ independent of energy, the response in (6) has derivative $-e^*e$. This is not the derivative of the response with the source frozen at one real energy.

## Physical residue and source derivative

At a genuine eigenvalue $\lambda$ in the fixed sector, let $K_\lambda=\ker M^+(\lambda)$, let $U_\lambda$ reconstruct its physical eigenvectors, and let

$$
G_\lambda=U_\lambda^*U_\lambda>0,\qquad
P_\lambda=U_\lambda G_\lambda^{-1}U_\lambda^*.
\tag{8}
$$

The Gram matrix includes the complete exterior and interior state. In particular the interior pole block contributes to it. The actual source response has pole coefficient

$$
\boxed{
\operatorname*{Res}_{z=\lambda}
F(\bar z)^*R(z)F(z)
=-F(\lambda)^*P_\lambda F(\lambda).
}
\tag{9}
$$

Here residue means the coefficient of the established physical simple eigenpole; no meromorphic continuation of the regular term is implied. The positive atom matrix is

$$
F(\lambda)^*P_\lambda F(\lambda)
=(U_\lambda^*F(\lambda))^*G_\lambda^{-1}
(U_\lambda^*F(\lambda)).
\tag{10}
$$

This is the source-coupled inverse residue in the fixed chart. Using the physical projection gives the bound $F^*P_\lambda F\preceq F^*F$ without an artificial inverse smallest-Gram-eigenvalue factor.

A canceled pole can still affect the derivative of an energy-dependent source response. Suppose $P_\lambda F(\lambda)=0$ and write $\delta=z-\lambda$. The exact pole contribution expands as

$$
-\delta^{-1}F(\bar z)^*P_\lambda F(z)
=-\delta F'(\lambda)^*P_\lambda F'(\lambda)+O(\delta^2).
\tag{11}
$$

Thus it contributes $-F'(\lambda)^*P_\lambda F'(\lambda)$ to the first derivative. An apparently quadratic source variation has become first order through the pole. A product rule using only a pole-subtracted inverse would miss this term. The formula concerns the explicit pole contribution and does not require differentiability of every regular boundary term.

## Frozen source and inverse-square sum

Now fix a real target energy $E$ and one column $e\in D(H)$, and freeze the actual source

$$
F_E=(H-E)e,\qquad Q_E=I-P_E,\qquad V_e=e^*Q_Ee\succeq0.
\tag{12}
$$

At any eigenvalue $\lambda$,

$$
P_\lambda F_E=(\lambda-E)P_\lambda e,
\qquad
A_\lambda:=F_E^*P_\lambda F_E
=(\lambda-E)^2e^*P_\lambda e.
\tag{13}
$$

In particular $A_E=0$. Positivity of the physical spectral projections gives the quantitative sum rule

$$
\boxed{
\sum_{\lambda\ne E}\frac{A_\lambda}{(\lambda-E)^2}
\preceq V_e,\qquad
\sum_{0<|\lambda-E|\le\Delta}A_\lambda
\preceq\Delta^2V_e.
}
\tag{14}
$$

Both sums include complete eigenspaces, with no multiplicity or spacing factor. More precisely, for the full matrix spectral measure $d\mu_{F_E}$,

$$
\int_{\mathbb R\setminus\{E\}}
\frac{d\mu_{F_E}(\lambda)}{(\lambda-E)^2}
=V_e.
\tag{15}
$$

This includes continuous spectrum. The atom sums in (14) are bounded by that positive integral, and the same $\Delta^2V_e$ controls the entire source spectral mass in $|\lambda-E|\le\Delta$. A large collection of nearby genuine poles can therefore have only the stated aggregate strength for this particular source. The conclusion does not limit their number or their visibility to another source.

In the fixed matching chart, the corresponding source identity is

$$
j_E(z)=M(z)Je+(z-E)\Psi_{\bar z}^*e.
\tag{16}
$$

Equations (13)--(16) identify the extra detuning factor that is absent for arbitrary matching data.

## Height and derivative bound

Put $\mathcal B_E(z)=F_E^*R(z)F_E$ and $A_e=e^*(H-E)e$. The exact algebraic identity is

$$
\mathcal B_E(z)
=A_e+(z-E)e^*e+(z-E)^2e^*R(z)e.
\tag{17}
$$

On the vertical line $z=E\pm i\eta$, the spectral multiplier $(H-E)R(z)$ has modulus at most one and annihilates $P_E$. Consequently

$$
\boxed{\begin{aligned}
\|R(E\pm i\eta)F_E\|&\le\|Q_Ee\|,\\
\|\mathcal B_E(E\pm i\eta)-A_e\|
&\le\eta\|V_e\|,\\
\|\mathcal B_E'(E\pm i\eta)\|&\le\|V_e\|.
\end{aligned}}
\tag{18}
$$

For the upper sign there is also the matrix inequality

$$
\boxed{
0\preceq\operatorname{Im}\mathcal B_E(E+i\eta)
\preceq\eta V_e.
}
\tag{19}
$$

The lower sign has the reflected inequality. These bounds hold for every $\eta>0$, including when $E$ is an internal threshold or a genuine eigenvalue. They use neither a threshold separation nor the norm of the full matching inverse.

Dominated spectral convergence gives

$$
R(E\pm i\eta)F_E\longrightarrow Q_Ee,
\qquad
\mathcal B_E'(E\pm i\eta)\longrightarrow V_e.
\tag{20}
$$

The response derivative limit is $e^*Q_Ee$, whereas the moving exact-range source (4) with constant $e$ has derivative $-e^*e$. They agree in source value at $z=E$ but are different source families. In particular the $-e^*P_Ee$ derivative contribution in (11) is needed when differentiating the moving family through an eigenpole. Equations (18)--(20) are vertical, and also have the usual fixed-cone non-tangential versions; they do not assert a regular real boundary neighborhood for an arbitrary self-adjoint operator.

## Actual cutoff source

Let $H\Psi_E=E\Psi_E$ be an actual finite column of global physical eigenvectors, and let $\chi_R$ be a real invariant cutoff equal to one on $\rho\le R$ and zero on $\rho\ge2R$, with $|\nabla\chi_R|\le C/R$. Then

$$
e_R=\chi_R\Psi_E\in D(H),\qquad
F_R=[H,\chi_R]\Psi_E=(H-E)e_R
\tag{21}
$$

is the actual compact collar source. The cutoff preserves the physical constraint and the complete finite ordinary sector used for local matching. It need not preserve an exact superspin subspace; in that case the spectral projections in this cutoff calculation are those of the complete ordinary sector. Since $Q_E\Psi_E=0$,

$$
Q_Ee_R=-Q_E(1-\chi_R)\Psi_E,
\qquad
\boxed{V_R:=e_R^*Q_Ee_R
\preceq\Psi_E^*(1-\chi_R)^2\Psi_E.}
\tag{22}
$$

The physical IMS identity supplies the response base exactly:

$$
\boxed{
A_R=e_R^*(H-E)e_R
=\frac12\Psi_E^*|\nabla\chi_R|^2\Psi_E\succeq0.
}
\tag{23}
$$

Thus every pole and height bound above is controlled by the physical tail Gram, not the norm of the entire eigenfield. If $G_a=\Psi_E^*\rho^{2a}\Psi_E$ is finite, then

$$
\boxed{\begin{aligned}
V_R&\preceq R^{-2a}G_a,\\
A_R&\preceq C R^{-2a-2}G_a,\\
\|F_R^*R(E\pm i\eta)F_R-A_R\|
&\le\eta R^{-2a}\|G_a\|,\\
\sum_{0<|\lambda-E|\le\Delta}F_R^*P_\lambda F_R
&\preceq\Delta^2R^{-2a}G_a.
\end{aligned}}
\tag{24}
$$

The existing physical threshold reconstruction gives every fixed $a<5/2$ in the permitted finite high ordinary sector. Its actual moment norm $G_a$ remains in (24); it is not declared uniform in parent energy. Replacing $\chi_R$ by its exterior complement changes the sign of $F_R$ and leaves these response estimates unchanged.

For a locally homogeneous exact physical field, $e=\chi\psi_{\rm loc}$ is still globally admissible when the cutoff is supported inside its domain, and $F_E=[H,\chi]\psi_{\rm loc}$ has all the bounds (13)--(20). The tail improvement (22) requires a global $L^2$ eigenfield and cannot be inferred from local homogeneity alone.

For a normalized semiclassical operator with kinetic part $-h^2\Delta/2$, the same derivation gives $F_R=[H_h,\chi_R]\Psi_E$ and replaces the factor $1/2$ in (23) by $h^2/2$. Its actual local commutator and size are

$$
\begin{aligned}
F_R&=-h^2\nabla\chi_R\cdot\nabla\Psi_E
-\frac{h^2}{2}(\Delta\chi_R)\Psi_E,\\
\|F_R\|&\le C\left[
\frac hR\|h\nabla\Psi_E\|_{\{R\lesssim\rho\lesssim2R\}}
+\frac{h^2}{R^2}\|\Psi_E\|_{\{R\lesssim\rho\lesssim2R\}}
\right].
\end{aligned}
\tag{24a}
$$

The physical formula has $h=1$. Only the local gradient on the compact transition shell occurs in (24a); no separate global kinetic moment is assumed. The height and residue bounds retain their physical Hilbert norms. If $H_{\rm phys}=\mathsf E\,U H_hU^*$, then $F_{\rm phys}=\mathsf E\,UF_h$ and $\mathcal B_{\rm phys}(z)=\mathsf E\,\mathcal B_h(z/\mathsf E)$; a physical height is $\mathsf E$ times the normalized height. No semiclassical normalization factor is lost by calling the source compact.

## Residual source stability

An approximate global source decomposition can be quantified without a bound on the arbitrary matching inverse. If

$$
F(z)=(H-z)e(z)+r(z),
$$

then the exact response is

$$
\boxed{\begin{aligned}
F(\bar z)^*R(z)F(z)
={}&e(\bar z)^*(H-z)e(z)
+e(\bar z)^*r(z)+r(\bar z)^*e(z)\\
&+r(\bar z)^*R(z)r(z).
\end{aligned}}
\tag{25}
$$

Only the actual residual source carries an uncanceled pole. Its atom at $\lambda$ is $r(\lambda)^*P_\lambda r(\lambda)\preceq\|r(\lambda)\|^2I$. This is the useful quantitative cancellation criterion for a global lift or corrected local preparation.

For a frozen decomposition $f=(H-E)e+r$, put $M=\|Q_Ee\|$ and $\varepsilon=\|r\|$. Spectral positivity and Cauchy--Schwarz in the positive form $\operatorname{Im}R(E+i\eta)$ give

$$
\boxed{\begin{aligned}
\|P_Ef\|&\le\varepsilon,\\
\|\mathbf1_{\{|H-E|\le\Delta\}}f\|
&\le\Delta M+\varepsilon,\\
\|\operatorname{Im}(f^*R(E+i\eta)f)\|
&\le\left(\sqrt\eta\,M+\frac{\varepsilon}{\sqrt\eta}\right)^2.
\end{aligned}}
\tag{26}
$$

For a residual known only in the physical form antidual, its atom instead obeys

$$
\|P_\lambda r\|^2\le(1+\lambda)\|r\|_{\mathcal D_H^*}^2,
\tag{27}
$$

because a unit energy-$\lambda$ eigenvector has physical form norm $\sqrt{1+\lambda}$. This energy factor cannot be replaced by an $L^2$ residual norm without additional regularity.

## Interface distinction and scope

The global-domain condition in (4) and (12) is essential. An exterior collar extension $e_{\rm ext}$ with nonzero trace $b$ is not a Dirichlet-domain vector. Its actual zero-trace inverse obeys

$$
R_D(z)(H-z)e_{\rm ext}
=e_{\rm ext}-P_{\rm ext}(z)b,
\tag{28}
$$

with the physical Poisson term retained. For a Dirichlet eigenvector $\phi_\lambda$, Green's identity gives

$$
\langle\phi_\lambda,(H-z)e_{\rm ext}\rangle
=(\lambda-z)\langle\phi_\lambda,e_{\rm ext}\rangle
+\langle\partial_\nu\phi_\lambda/2,b\rangle.
\tag{29}
$$

The boundary term need not vanish at $z=\lambda$. The complete augmented matching construction accounts for it; one cannot apply the global cancellation to an isolated exterior Poisson forcing and omit its trace or conormal contribution.

The new estimates concern the actual coupled source. They permit arbitrary nearby eigenpoles whose residues obey (14) or (24), and give no bound on $M(z)^{-1}$ for an unrelated finite vector. They also give no radiation injectivity or positive-eigenvalue exclusion. Their gain is a physical source-specific residue sum, a height bound independent of matching condition numbers, and an explicit accounting of the first-order effect of a canceled pole when the source varies with energy.
