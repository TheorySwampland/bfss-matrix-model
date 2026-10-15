# Positive threshold smooth energy elimination

Date: 2026-10-16. Batch: 045. Status: an exact smooth-filter elimination of the high-energy and mixed terms in the actual normalized exterior equation. The effective interaction has a global four-weight gain, while its quadratic high-energy correction has a five-weight gain. A compact source has an exact response representation with a rapidly decreasing, holomorphic elliptic contribution and transformed rapidly decreasing sources. These deductions await independent review; they do not continue the threshold response through its spectral cut.

The unit [ENTRY.md](../ENTRY.md) was read in full. The starting operator and source normalization are those of [positive threshold radial normal form](positive-threshold-radial-normal-form.md). The physical finite-source estimates behind the four-power annular bound are in [positive threshold radial remainder](positive-threshold-radial-remainder.md). All physical child multiplicities and every retained open channel remain present.

## Result

Work in the same fixed finite ordinary sector with third row greater than four, one conjugation sign, and complete finite child window. In its radial half-density representation let

$$
K_0=A-\frac12\partial_r^2+\frac{D}{2r^2},
\qquad F_z=K_0-z+W_z
\tag{1}
$$

on a sufficiently distant exterior with the fixed Dirichlet form domain. Here $A$ is the full retained child Hamiltonian and $D$ is the retained finite centrifugal matrix. Fix a compact real energy interval $I$ containing the threshold under consideration and every channel opening to be treated together. Its small complex neighborhood $\mathcal U$ lies below the actual eliminated complementary gap.

Choose a real smooth compactly supported function $\varphi$, equal to one on a neighborhood of an interval containing $I$ and all retained child energies, and write

$$
P=\varphi(K_0),\qquad
E_z=\frac{1-\varphi(K_0)^2}{K_0-z}.
\tag{2}
$$

The quotient is defined by smooth spectral functional calculus; its numerator vanishes on a fixed neighborhood of every possible zero of the denominator for $z\in\mathcal U$. Define

$$
\begin{aligned}
D_z&=(I+E_zW_z)^{-1},&
D_{L,z}&=(I+W_zE_z)^{-1},\\
T_z&=W_zD_z=D_{L,z}W_z,&
V_{{\rm eff},z}&=P T_zP,\\
F_{{\rm eff},z}&=K_0-z+V_{{\rm eff},z},&
H_z&=D_zE_z=E_zD_{L,z}.
\end{aligned}
\tag{3}
$$

The inverses in (3) exist on the weighted form spaces specified below after increasing the exterior radius. The exact physical inverse is

$$
\boxed{
F_z^{-1}
=H_z+D_zP F_{{\rm eff},z}^{-1}P D_{L,z}.
}
\tag{4}
$$

No idempotence of $P$ is assumed or used. In particular, $F_{{\rm eff},z}$ acts on the full retained radial space, not on a supposed spectral subspace $\operatorname{Ran}P$.

For every prescribed finite range of weights, the effective interaction obeys

$$
\boxed{\begin{aligned}
V_{{\rm eff},z}&:X_q\longrightarrow Y_{q+4},\\
V_{{\rm eff},z}-P W_zP
&=-P W_zE_zD_{L,z}W_zP:
X_q\longrightarrow Y_{q+5}.
\end{aligned}}
\tag{5}
$$

Thus (4) removes the previously uncontrolled mixed and high-momentum terms from the compact-source response without discarding them. They occur in the explicit source dressing, the regular operator $H_z$, and the five-weight correction in (5).

## Weighted space and filter input

Use the original physical form convention

$$
X_q=\{u:r^qu\in H^1_0\},
\qquad Y_q=(X_{-q})^*.
\tag{6}
$$

After fixing a finite weight range, the actual interaction satisfies $W_z:X_q\to Y_{q+\alpha}$ with $\alpha=5/2$, uniformly for $z\in\mathcal U$. Its separated radial pieces have the established exponential bound. The normal-form transformation preserves these properties and the reflection relation $W_z^*=W_{\bar z}$.

The smooth-filter estimates established in [positive threshold filtered tail](positive-threshold-filtered-tail.md) are

$$
\begin{aligned}
E_z&:Y_q\longrightarrow X_q,\\
P&:Y_q\longrightarrow H^m_q,\qquad
P:X_q\longrightarrow X_q,\qquad P:Y_q\longrightarrow Y_q
\end{aligned}
\tag{7}
$$

for every prescribed finite $m$ and $q$. The target $H^m_q$ is the ordinary weighted Sobolev space, not $H^m_0$ or a claim that multiplication by a weight preserves every higher Dirichlet graph compatibility condition. The $P$ kernels have arbitrarily high polynomial decay between separated radial sets. These estimates hold up to the fixed inner boundary. The multiplier in $E_z$ is of differential order $-2$ and is holomorphic in $z\in\mathcal U$; the spectral separation in (2) makes its bounds uniform there. Smooth functional calculus and weighted elliptic regularity give (7), rather than a sharp spectral projection.

For clarity, the four-weight input needed for (5) is the global filtered estimate

$$
P W_zP:L^2_q\longrightarrow L^2_{q+4},
\qquad P W_zP:X_q\longrightarrow Y_{q+4}.
\tag{8}
$$

It is obtained in the same filtered-tail note by applying the finite-source proof with a fixed finite number of physical derivatives paid in the input norm. Its local tail version is

$$
|W_z[g,f]|\le C R^{-4}
\|g\|_{H^N_{\rm phys}}\|f\|_{H^N_{\rm phys}}
\tag{9}
$$

for smooth retained inputs in a compatible annulus, for some fixed finite $N$. Equation (9) follows from the same actual residual and completed-square estimates as the bounded-momentum sandwich: every physical derivative is retained in the right side instead of being bounded by a momentum cutoff. It is not an unrestricted $H^1$ four-weight estimate. The smoothing in (7) supplies those finitely many derivatives after $P$; its rapid separated-support estimate and the original separated bound for $W_z$ permit dyadic Schur summation, giving (8). No estimate for a sharp characteristic function of $K_0$ is needed.

The compact inner collar is handled by boundedness and smoothing and can enlarge the norm in (8). Thus the four-weight constant is for the fixed exterior; it is not asserted to be uniform as the inner radius is moved. The inverses below use the original radius-uniform $5/2$ estimate, together with the corresponding radius-uniform bounds for $E_z$, rather than infer smallness from (8). All estimates use a fixed finite angular and child window. The same construction may be applied after any finite enlargement of the requested weight range.

## Invertibility of the elliptic factors

Multiplication by $r^{-\alpha}$ and its first derivative give the inclusions

$$
X_{q+\alpha}\hookrightarrow X_q,\qquad
Y_{q+\alpha}\hookrightarrow Y_q,\qquad
\|\text{inclusion}\|\le C R_0^{-\alpha}
\tag{10}
$$

on $r>R_0$. The second statement follows by duality of the corresponding $X$ inclusion. Consequently

$$
\begin{aligned}
E_zW_z&:X_q\longrightarrow X_{q+\alpha},\\
W_zE_z&:Y_q\longrightarrow Y_{q+\alpha},\\
\|E_zW_z\|_{X_q\to X_q}
+\|W_zE_z\|_{Y_q\to Y_q}
&\le C_q R_0^{-\alpha}.
\end{aligned}
\tag{11}
$$

Choose one sufficiently large $R_0$ for the prescribed finite weight range, enlarged by the five weights needed for the compositions. Both inverses in (3) then converge as Neumann series and are bounded uniformly on their stated spaces and uniformly in $z$. The inverses at different weights agree on intersections, by uniqueness in a common weaker space.

The familiar push-through identities have precise form-space domains here:

$$
\boxed{\begin{aligned}
D_zE_z&=E_zD_{L,z},&
W_zD_z&=D_{L,z}W_z=T_z,\\
D_z&=I-E_zT_z,&
D_{L,z}&=I-T_zE_z,\\
T_z&=W_z-W_zE_zD_{L,z}W_z.
\end{aligned}}
\tag{12}
$$

For example, both sides of the first identity map $Y_q$ to $X_q$. The two inverses are different operators on different spaces; their notation does not justify interchanging their factors.

Since the actual complementary inverse in $W_z$ is uniformly separated from its spectrum on $\mathcal U$, the normalized $W_z$ is holomorphic there as a weighted form operator. Equations (2), (11), and the Neumann series give holomorphy of $D_z$, $D_{L,z}$, and $H_z$ on these weighted spaces. This regularity of the elliptic factors makes no assertion about continuation of the full low-energy inverse.

## Five-weight correction

Let $f\in X_q$. In the quadratic term of (12), the mapping sequence is

$$
X_q\xrightarrow{W_z}Y_{q+\alpha}
\xrightarrow{D_{L,z}}Y_{q+\alpha}
\xrightarrow{E_z}X_{q+\alpha}
\xrightarrow{W_z}Y_{q+2\alpha}.
\tag{13}
$$

Thus $T_z-W_z$ gains $2\alpha=5$ weights. Applying the bounded smooth filter at both ends preserves that gain. The first term $P W_zP$ has four weights by (8), and the embedding of the five-weight term into four weights proves (5).

The output filtering in (7) also yields, if desired, the corresponding finite-order regularized estimates on weighted $L^2$ spaces. The essential statement for the physical equation is (5), with its original $X$ and $Y$ domains. It controls the actual unrestricted input to the filtered effective interaction, not only a diagonal annular momentum sandwich.

## Exact factorization

The spectral identity

$$
(K_0-z)E_z=E_z(K_0-z)=I-P^2
\tag{14}
$$

holds between the relevant form spaces. It is the reason for the square in (2). The free inverse, when initially defined off the real axis, splits as $G_0(z)=E_z+P G_0(z)P$.

There is also a direct derivation not requiring a free inverse at the threshold. Combining (12) and (14) gives

$$
\boxed{\begin{aligned}
F_zD_z&=K_0-z+P^2T_z,\\
F_zD_zP&=P F_{{\rm eff},z},\\
F_zH_z&=I-P^2D_{L,z}.
\end{aligned}}
\tag{15}
$$

For the first line, expand $F_z(I-E_zT_z)$ and use $T_z+W_zE_zT_z=W_z$. For the second, commute $P$ only through $K_0-z$. For the third, apply the first line to $E_z$ and use $D_{L,z}=I-T_zE_z$. None of these steps commutes $P$ with $W_z$ or replaces $P^2$ by $P$.

Applying $F_z$ to the right side of (4), the last two lines of (15) give

$$
I-P^2D_{L,z}+P^2D_{L,z}=I.
$$

The reflected identities give the left inverse. Equivalently, for nonreal $z$ the bounded product identity for $I+AB$ and $I+BA$, together with the free split after (14), proves the equivalence of invertibility of the full and effective equations. Formula (4) is therefore exact wherever these physical inverses are defined, and passes to their established incoming and outgoing boundary values.

For a source $f$, the complete solution can be reconstructed by

$$
\boxed{\begin{aligned}
F_{{\rm eff},z}v&=P D_{L,z}f,\\
u&=H_zf+D_zPv.
\end{aligned}}
\tag{16}
$$

The first term is an elliptic source response. The difference $D_z-I=-E_zT_z$ in the second term gains $5/2$ weights on $X_q$. This reconstructs the mixed contribution rather than setting it to zero.

## Compact source and tail

Let $S$ be a finite column of form-dual sources supported in a fixed inner collar. More generally it may be a holomorphic column lying in every prescribed finite weighted $Y$ space, as occurs after the actual physical complementary source reconstruction. Define

$$
S_z^{\rm eff}=P D_{L,z}S.
\tag{17}
$$

For a fixed source column and reflected source pairing, (4) gives

$$
\boxed{
S^*F_z^{-1}S
=S^*H_zS
+(S_{\bar z}^{\rm eff})^*
F_{{\rm eff},z}^{-1}S_z^{\rm eff}.
}
\tag{18}
$$

Indeed $D_z^*=D_{L,\bar z}$, $H_z^*=H_{\bar z}$, and $V_{{\rm eff},z}^*=V_{{\rm eff},\bar z}$. For already energy-dependent left and right physical source columns, retain their corresponding reflected factors in (18); compact support before complementary elimination does not make the effective source energy independent.

The elliptic source response has a stronger tail property than a single weight gain. Put $g_z=H_zS$. Its defining equation is

$$
g_z=E_zS-E_zW_zg_z.
\tag{19}
$$

The first term belongs to every prescribed finite $X_m$ by (7) and the source support. Starting from any base weighted bound furnished by (11), the second term gains $\alpha=5/2$ weights. Iterating (19) finitely many times therefore gives $g_z\in X_m$ for any prescribed finite $m$, uniformly in $z\in\mathcal U$. The iteration uses bounded gain maps at successively stronger weights; it need not invert $I+E_zW_z$ anew at each step.

For a smooth tail cutoff $\theta_R$ supported where $r>R$, it follows that, for every prescribed finite $M$ and base weight $q$,

$$
\|\theta_RH_zS\|_{X_q}\le C_{q,M}R^{-M}.
\tag{20}
$$

The constants may depend on the finite source column and the requested weights. This is arbitrarily high polynomial tail decay, not a claim of exponential decay for a smooth spectral filter.

By (12), $D_{L,z}S=S-W_zH_zS$. It therefore lies in every requested weighted $Y$ space as well. The filter $P$ in (17) makes $S_z^{\rm eff}$ smooth with arbitrarily high prescribed polynomial decay, using (7). The same finite iteration of (19) shows holomorphy of $H_zS$ in each requested weighted space: its final term is a finite product of holomorphic gain maps applied to the original base-space holomorphic $g_z$. Thus $S^*H_zS$ is a regular holomorphic matrix and the transformed source in (18) has the corresponding regularity.

The effective source is generally not compactly supported. Formula (18) keeps its actual tail; it does not replace it by a compact approximation.

## Physical boundary value

On a sufficiently distant exterior, the original $5/2$ estimate permits a direct weighted construction of the effective inverse. This step does not use a radius-uniform four-weight constant. Choose $1<s<5/4$. The fixed-channel free estimate, the original bound for $W_z$, and the weighted bounds for $P$ and $D_z$ give

$$
\|G_0^{\pm}(z)\|_{Y_s\to X_{-s}}
\le C_sR_0^{2-2s},
\qquad
\|V_{{\rm eff},z}\|_{X_{-s}\to Y_s}
\le C_sR_0^{2s-5/2}.
\tag{21}
$$

Here the same notation includes the nonreal resolvent and the relevant boundary family. Hence their product is $O(R_0^{-1/2})$, and

$$
F_{{\rm eff},z}^{-1}
=\left[I+G_0(z)V_{{\rm eff},z}\right]^{-1}G_0(z)
\tag{22}
$$

converges in the physical weighted spaces for one sufficiently large $R_0$. The zero-uniform free estimate and its norm-continuity through each retained threshold make this construction valid on each closed physical half-neighborhood. The elliptic factors in (4) preserve the necessary weights, so (4), (18), and (22) describe the actual normalized exterior response.

This is a statement about the remote exterior and its source response. It neither removes a core matching zero nor excludes a positive eigenvalue of the complete physical Hamiltonian.

## Scope

The previous double-cutoff estimate has now entered a genuine global four-weight effective interaction, after an exact elimination with smooth filters. Every retained child state is still present in $K_0$, $E_z$, the source dressing and the effective equation. A channel that is elliptic at a particular energy is accounted for by these identities; it has not been silently deleted. The filter does not divide by a channel momentum, so simultaneous threshold and lower open channels cause no change in the algebra.

Equations (5), (18), and (20) are stronger than a diagonal microlocal form statement. They still do not supply the next tail coefficient, a conormal expansion to all orders, or a holomorphic or meromorphic continuation of $F_{{\rm eff},z}^{-1}$ through the physical cut. The regularity of $H_z$ does not imply such regularity of the second term in (18). No new positive-point-spectrum existence or absence conclusion is asserted.
