# Positive threshold full response derivative

Date: 2026-10-16. Batch: 048. Status: the actual physical resolvent, after subtraction of its true eigenprojection at a positive threshold, is continuously differentiable between stronger weighted spaces on each physical side. The proof transfers the four-weight exterior estimate through the complete compact boundary construction and the exact physical pole subtraction. It does not determine that eigenprojection or give a uniform high-energy matching bound. The new deduction awaits independent review. The unit [ENTRY](../ENTRY.md) was read in full.

## Result

Fix a finite ordinary SU(3) reducing sum whose third rows exceed four, with either conjugation sign. All operators below act in that physical space. Let $\tau>0$ be a child threshold and fix

$$
2<q<\frac52,\qquad
\mathcal H_{\pm q}=\{u:\rho^{\pm q}u\in L^2\},
\qquad \rho=(1+|X|^2)^{1/2}.
\tag{1}
$$

Choose one sufficiently distant interface, complete finite child window, interior spectral window and boundary cutoff on a neighborhood of $\tau$. Every admitted lower open channel and every opening channel stays in this chart throughout the neighborhood. Put

$$
P_\tau=\mathbf1_{\{\tau\}}(H),\qquad Q_\tau=I-P_\tau,
\qquad
\mathcal R_{\rm reg}(z)=Q_\tau(H-z)^{-1}Q_\tau.
\tag{2}
$$

After shrinking the neighborhood, the family $\mathcal R_{\rm reg}$ and its complex derivative extend continuously to each closed physical half-neighborhood in

$$
\boxed{
\mathcal B(\mathcal H_q,\mathcal H_{-q}).
}
\tag{3}
$$

In particular the two real boundary functions are $C^1$ through $\tau$, separately for the outgoing and incoming signs. If $S:\mathbb C^m\to\mathcal H_q$ is fixed, then

$$
\boxed{
\left\|
S^*\left[(H-\tau\mp i\eta)^{-1}
+\frac{P_\tau}{\pm i\eta}\right]S
-S^*\mathcal R_{\rm reg}^{\pm}(\tau)S
\right\|
\le C\eta\|S\|_q^2.
}
\tag{4}
$$

The sign convention in (4) is $z=\tau\pm i\eta$, so $(H-z)^{-1}=-P_\tau/(z-\tau)+\mathcal R_{\rm reg}(z)$. Energy-dependent source columns are allowed when they are holomorphic with their first derivatives bounded into $\mathcal H_q$; the source derivatives then remain in the estimate.

The previous [physical pole subtraction](positive-threshold-weighted-resolvent.md) already proves a continuous regular remainder and isolation of a genuine zero in this chart. The new statement is the derivative in (3), including the derivative of the complete reference and boundary response. It is not a new eigenvalue-isolation argument.

## Weighted exterior derivative

Use the exact smoothly eliminated equation from [smooth energy elimination](positive-threshold-smooth-energy-elimination.md),

$$
G_z=(K_0-z+V_z)^{-1},\qquad R_z=(K_0-z)^{-1},
\qquad V_z:X_a\longrightarrow Y_{a+4}.
\tag{5}
$$

Here $X_a=H^1_a$ and $Y_a=(X_{-a})^*$ on the fixed retained radial exterior. The interaction and its energy derivative are holomorphic in that four-weight topology. Fix an old existence weight $1<b<5/4$. The actual physical family is uniformly bounded and norm-continuous from $Y_b$ to $X_{-b}$ on either closed half-neighborhood. The [uniform free derivative](uniform-free-radial-derivative.md) gives $R_z'\in\mathcal B(Y_q,X_{-q})$ with norm-continuous physical-side limits because $q>2$.

For $f\in Y_q$ define

$$
u_z(f)=G_zf,\qquad j_z(f)=f-V_zu_z(f).
\tag{6}
$$

The corrected source is bounded and norm-continuous in $Y_q$, since

$$
V_z:X_{-b}\longrightarrow Y_{4-b}\hookrightarrow Y_q,
\qquad q<\frac52<4-b.
\tag{7}
$$

Thus rapid source decay is unnecessary for the finite-difference proof in [compact response derivative](positive-threshold-compact-response-c1.md). For $f,g\in Y_q$ it gives, with the usual form dualities,

$$
\boxed{
\langle g,G_z'f\rangle
=\langle j_{\bar z}(g),R_z'j_z(f)\rangle
-\langle u_{\bar z}(g),V_z'u_z(f)\rangle.
}
\tag{8}
$$

The reflected factor approaches the opposite physical side. It is not replaced by an outgoing bra. The first pairing is bounded by the $Y_q\to X_{-q}$ free derivative; the second is bounded using $X_{-b}$ and the inclusion $Y_{4-b}\hookrightarrow Y_b$. Both depend continuously in norm on $z$ up to the appropriate boundary. The bounds are uniform over the unit balls of $Y_q$ at both ends. Therefore (8) proves the operator statement

$$
G_z'\in\mathcal B(Y_q,X_{-q}),
\quad\text{continuously on each closed physical half-neighborhood}.
\tag{9}
$$

This assertion is stronger in topology than a derivative of each individual scalar pairing. It follows from the uniform bilinear bound and its operator-norm continuity. To establish the derivative at a real boundary point, integrate (8) along segments inside the same half-neighborhood and then take the norm limit; the resulting difference quotient has the derivative in (9).

Every exact elliptic factor in the smooth elimination is holomorphic and bounded on the finitely many weights used here. The collar-preserving normal-form map and its inverse preserve those weights. The original physical complementary inverse and its derivative preserve the prescribed physical weighted form spaces, by the conjugated gap estimate and resolvent identity in [global exterior Feshbach reduction](global-exterior-feshbach.md). The finite-window embedding preserves the outer radius; that radius is comparable to $\rho$ in the full physical construction. Consequently the complete exterior source inverse satisfies

$$
\boxed{
\mathscr R_{\rm ext}'(z)
\in\mathcal B(\mathcal H_{q,\rm ext},\mathcal H_{-q,\rm ext}),
}
\tag{10}
$$

continuously on each physical side. The same argument gives the local form and conormal versions required below. This passage retains the independent complementary source term, both source-dressing factors and every energy derivative. It does not require a source to be compact after complementary elimination.

## Compact boundary and reference operator

Keep the fixed coordinate map and restricted physical form of [threshold conormal response](threshold-conormal-response.md):

$$
Ju=(P_L\operatorname{tr}_\Sigma u,P_Zu_{\rm int}),
\qquad
\mathscr D_0=\ker J\cap D(q_H),
\qquad
B_0(z)=\iota_0(H_0-z)^{-1}P_0.
\tag{11}
$$

The whole interior window $Z$ is frozen. Its augmented matching block is $D_Z-z$, not an energy-independent zero block. The regular interior inverse on $Z^\perp$ is holomorphic near $\tau$.

The exterior Dirichlet-to-Neumann map is $C^1$ as a map $H^{1/2}(\Sigma)\to H^{-1/2}(\Sigma)$. Here is the operator-topology justification. Use a local elliptic Poisson parametrix in a fixed compact collar. Its coefficients and residual are holomorphic in $z$, and its principal conormal symbol is $|\xi|_\Sigma/2$. Cutting the parametrix off away from $\Sigma$ produces a residual that maps boundary data boundedly into every prescribed smooth compact-source norm. Applying the actual inverse (10), and then the separated compact conormal trace, gives a $C^1$ smoothing correction. The differentiated equation and local elliptic estimate supply the required conormal trace of the derivative. The residual-source maps and their derivatives are bounded uniformly on boundary Sobolev unit balls. Thus the argument applies to the full infinite boundary space, not merely a list of finite test columns.

Equivalently one can approximate these smoothing source maps in the finitely many weighted source norms used in (8); the derivative bounds are independent of the number of columns. This makes their operator-norm limit explicit. The local parametrix term is holomorphic, so it causes no threshold loss.

The complete augmented map $\widehat M(z)$ is therefore $C^1$ in its boundary form topology. The already fixed high-boundary block $D(z)$ is uniformly coercive throughout the chosen neighborhood. Hence

$$
\partial_zD(z)^{-1}=-D(z)^{-1}D'(z)D(z)^{-1}
\tag{12}
$$

is bounded and continuous there. The finite Schur matrix $M(z)$ is $C^1$ as well, with the interior window and exact high-boundary lift retained.

For arbitrary $f\in\mathcal H_q$, the source construction of $B_0(z)f$ uses the regular interior inverse, the exterior inverse (10), their compact conormal source maps, and $D(z)^{-1}$. All these compositions are now $C^1$ in the relevant weighted and local form topologies. Therefore

$$
\boxed{
B_0'(z)\in\mathcal B(\mathcal H_q,\mathcal H_{-q})
\quad\text{continuously on each physical side}.
}
\tag{13}
$$

For a fixed smooth compact physical lift $L$ with $JL=I$, the exact Poisson map is

$$
\Psi_z=L-B_0(z)(H-z)L.
\tag{14}
$$

This supplies its $C^1$ weighted realization and that of its reflected source dual. It also agrees with the finite Schur matrix just constructed; no new approximate boundary problem has been substituted.

## Exact pole subtraction and derivative

Let $K=\ker M^+(\tau)=\ker M^-(\tau)$. The established zero-radiation bootstrap gives

$$
U=\Psi_\tau|_K:K\longrightarrow\mathcal H_q,
\qquad G=U^*U>0,
\qquad P_\tau=UG^{-1}U^*.
\tag{15}
$$

The range of $U$ is the whole physical eigenspace at $\tau$ in this sector, and its moment bound holds for every $q<5/2$. This is why the interval (1) overlaps the derivative requirement $q>2$. The columns $U$ are frozen at $\tau$; their derivatives are neither assumed nor taken. The projection $Q_\tau$ is bounded on both weighted spaces in (1).

Write $Q_c$ for the finite coordinate projection onto $K^\perp$ and set

$$
Y_z=\Psi_z|_{K^\perp},\qquad
F(z)=Q_cM(z)|_{K^\perp},\qquad
\mathcal E(z)=B_0(z)+Y_zF(z)^{-1}Y_{\bar z}^*.
\tag{16}
$$

Both boundary values $F^\pm(\tau)$ are invertible. Continuity permits a smaller half-neighborhood on which their inverses and first derivatives are bounded. Equations (13)--(14) show that $\mathcal E$ is $C^1$ from $\mathcal H_q$ to $\mathcal H_{-q}$.

The exact formula from the earlier physical pole subtraction is, with $\delta=z-\tau$,

$$
\boxed{
\mathcal R_{\rm reg}(z)
=Q_\tau\mathcal E(z)Q_\tau
-\delta Q_\tau\mathcal E(z)U
[G+\delta U^*\mathcal E(z)U]^{-1}
U^*\mathcal E(z)Q_\tau.
}
\tag{17}
$$

All factors have the required weighted domains. The bracket is invertible near $\tau$ because $G>0$. In particular no derivative is taken of the singular term $P_\tau/\delta$ and no cancellation is inferred from a formal Laurent expansion. Differentiating the regular exact formula proves (3), with explicit threshold value

$$
\boxed{
\mathcal R_{\rm reg}^{\pm\prime}(\tau)
=Q_\tau\mathcal E^{\pm\prime}(\tau)Q_\tau
-Q_\tau\mathcal E^\pm(\tau)U G^{-1}
U^*\mathcal E^\pm(\tau)Q_\tau.
}
\tag{18}
$$

If $K=0$, all $U,G$ terms are absent and $\mathcal E$ is the full physical resolvent. The same proof gives its local weighted $C^1$ boundary family. If $K\ne0$, equation (18) includes the change in the reconstruction on the true eigenkernel, rather than keeping only a derivative of the retained exterior equation.

## Constant and source measure

The bound is local and can be made explicit from the matching data. For example let $a=\|U\|_{K\to\mathcal H_q}$, $g=\|G^{-1}\|$, and let $m,m_1$ bound $\mathcal E,\mathcal E'$ in the weighted operator norm on $|\delta|\le d$. If

$$
dga^2m\le\frac12,
\tag{19}
$$

then $\|[G+\delta U^*\mathcal E U]^{-1}\|\le2g$ and $\|Q_\tau\|$ on either weighted space is at most $1+a^2g$. Direct differentiation of (17) gives the safe bound

$$
\|\mathcal R_{\rm reg}'\|
\le(1+a^2g)^2
\left[m_1+2ga^2m^2+4dga^2mm_1
+4dg^2a^4m^2(m+dm_1)\right].
\tag{20}
$$

The estimates entering $m,m_1$ include $F^{-1}$, the high-boundary inverse, the complete source factors and the weighted reference derivative. Formula (20) does not bound any of those data uniformly as the physical energy or source family grows.

For a fixed $S:\mathbb C^m\to\mathcal H_q$, the source spectral measure on this neighborhood therefore consists of the actual atom $S^*P_\tau S$ at $\tau$ and an absolutely continuous part with $C^1$ density

$$
\boxed{
W_S(E)=\frac1\pi\operatorname{Im}
S^*\mathcal R_{\rm reg}^+(E)S\ge0.
}
\tag{21}
$$

This uses the previously established local pole-subtracted limiting absorption principle and the new operator derivative. At the center,

$$
\boxed{
\operatorname{Im}S^*(H-\tau-i\eta)^{-1}S
=\frac{S^*P_\tau S}{\eta}+\pi W_S(\tau)
+O(\eta\|S\|_q^2).
}
\tag{22}
$$

The atom and the continuous density are different positive quantities. Neither is evaluated by (22). For $P_\tau S=0$ the singular term disappears exactly, and the full source response has the linear height error (4) without pole subtraction. For a general source, omitting the atom would make that error statement false.

## Scope

The result concerns the actual full Hamiltonian in a fixed finite high ordinary sector, including true eigenvalues at inherited positive thresholds. Every physical complementary component, lower open channel and interior pole coordinate is retained. The bounds are on each physical side; no analytic continuation through the cut is asserted.

The new derivative improves the previous global continuous remainder, but it does not provide the small derivative of a stationary comparison error. It also does not control the matching data uniformly in growing energy, determine a radiation width, or decide whether $P_\tau$ is zero. No statement for low ordinary rows, all higher ranks, or the original unbounded-point-spectrum assertion follows without further estimates.
