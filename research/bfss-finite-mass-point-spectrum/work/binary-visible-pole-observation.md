# Visible pole observation and invisible residue

The subsequent [invisible pole flux result](binary-invisible-pole-flux.md) gives an exact matrix boundary-resistance law; matching at every sufficiently large radius would require $-\log\det\mathsf L_R\ge(4k/3+o(1))R^{3/2}$. The companion [charge-partner result](binary-invisible-charge-partner.md) shows that near matching would require capture in an $O(\log R/\sqrt R)$ boundary layer. These necessary conditions leave the invisible residue unresolved.

## Result

The amplitude-visible Dirichlet pole cannot cancel the leading interior cost of the evanescent boundary datum. Only poles converging to the amplitude-invisible zero kernel remain capable of that cancellation. The separation uses the actual full-state tail expansion, the reduced physical Hardy estimate and the complete collar source from [the boundary-pole construction](binary-evanescent-boundary-pole.md).

Write

$$
\mathcal Z=\ker H_2,\qquad
A=A_2:\mathcal Z\longrightarrow\mathbb C,\qquad
\mathcal Z_{\mathrm{inv}}=\ker A,\qquad
\mathcal Z_{\mathrm{vis}}=\mathcal Z\ominus\mathcal Z_{\mathrm{inv}}.
\tag{1}
$$

No uniqueness of the zero mode is assumed. Since the actual rank-two amplitude is scalar, $\dim\mathcal Z_{\mathrm{vis}}$ is either zero or one.

If $A\ne0$ and $m=\dim\mathcal Z$, the physical ball Dirichlet spectrum has exactly one polynomial-scale zero-kernel pole:

$$
\boxed{
\lambda_m(R)\asymp R^{-11},\qquad
\lambda_{m-1}(R)=O_K(R^{-K})\quad\text{for every }K,
\qquad
\lambda_{m+1}(R)\ge\frac{a_2}{1+R^2}.
}
\tag{2}
$$

The middle statement is omitted when $m=1$. The first $m-1$ eigenmodes converge to $\mathcal Z_{\mathrm{inv}}$ faster than every inverse power in projection norm. The remaining rank-one projector converges to $\mathcal Z_{\mathrm{vis}}$ at rate $O(R^{-9/2})$. If $A=0$, all $m$ zero-kernel poles and their projection errors are smaller than every inverse power.

For the actual inward collar source, including its nonzero open-channel component, the visible pole contributes only $O(R^{-1})$. Defining the complementary subtraction exactly gives

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]
=\mathcal C_R^{\mathrm{inv}}
-\sum_{j=1}^{m_{\mathrm{inv}}}
\frac{|\langle\phi_j^R,g_R\rangle|^2}{\lambda_j(R)},
\qquad
\mathcal C_R^{\mathrm{inv}}=(k+o(1))\sqrt R ,
}
\tag{3}
$$

where $m_{\mathrm{inv}}=\dim\mathcal Z_{\mathrm{inv}}$, $g_R=H_2E_R$ is the complete physical source, and $k=\sqrt{4\sqrt2}$. Replacing the remaining sum by its intrinsic normal-derivative residue changes (3) by $O_K(R^{-K})$ for every $K$.

The same conclusion holds for an explicitly constructed ungated analytic boundary family with the same evanescent expansion and flat exterior cost. Thus the separation does not depend on the literal cutoff obstruction. The invisible residue in (3) has not been evaluated; its possible cancellation remains the exact unpaid quantity.

## Full physical tail

The accepted [rank-two reconstruction](binary-rank-two-collar-transfer.md), equation (12), is a linear full-state expansion on the entire zero kernel:

$$
\Omega=J\!\left[A\Omega\,|C|^{-9}Y_*(C/|C|)\right]
+\mathcal R_q\Omega,
\qquad
\|\langle r\rangle^{q/2}\mathcal R_q\Omega\|
\le C_q\|\Omega\|,
\quad 9<q<\frac{19}{2}.
\tag{4}
$$

Here $J$ is the actual normalized fast column, including the physical density, gauge and Weyl identifications, and the homogeneous term is smoothly completed inside a fixed radius. The norm is the native full physical norm. The same note proves that every invisible zero vector has all finite physical position moments; [quantitative invisible decay](binary-invisible-logarithmic-decay.md) gives a stronger uniform logarithmic weight, though that stronger rate is unnecessary below.

The endpoint tail estimate follows from (4), without claiming a finite ninth moment:

$$
\boxed{
\|\mathbf1_{\{r>R\}}P_0\|\le CR^{-9/2},
\qquad
\|\mathbf1_{\{r>R\}}P_{\mathrm{inv}}\|
\le C_KR^{-K}\quad(K<\infty),
}
\tag{5}
$$

where $P_0$ and $P_{\mathrm{inv}}$ are the global orthogonal projections. Finite-dimensionality makes these operator bounds uniform. The first inequality includes the full normal remainder and physical mass outside the binary tube.

There is also an exact leading weighted observation. On $\mathcal Z$, put

$$
T_R=P_0\mathbf1_{\{r>R\}}\langle r\rangle^{-2}P_0.
\tag{6}
$$

Then

$$
\boxed{
R^{11}T_R\longrightarrow\frac1{11}A^*A
\quad\text{in operator norm on }\mathcal Z .
}
\tag{7}
$$

For the homogeneous coefficient this is the radial integral $\int_R^\infty s^{-12}\,ds=R^{-11}/11$. The native radius and center radius have the same leading coefficient: on the normalized Gaussian scale, $r^2=|C|^2+|z|^2$ and $|z|=O(|C|^{-1/2})$, so $r/|C|\to1$ with controlled Gaussian moments. The original gate contributes only a smaller tail. The remainder in (4), after multiplication by $\langle r\rangle^{-1}$ outside $R$, is $O(R^{-(q+2)/2})$, which is smaller than $R^{-11/2}$. Cauchy–Schwarz controls the cross term. Finite-dimensionality upgrades this calculation to the operator limit (7).

The limit is used below on a family converging to a fixed visible vector. No relative-tail estimate for arbitrary invisible admixtures is assumed.

## Endpoint whole-kernel cluster

Let $H_R^D$ be the complete physical Dirichlet Hamiltonian on the ball $r<R$. Its eigenvalues are strictly positive. Denote by $P_R$ its first $m$ eigenmodes, with zero extension when comparing them to global vectors.

Statements using $\lambda_m$ concern $m>0$. If $m=0$, $P_R=0$ and the complementary lower bound below applies to $\lambda_1$.

The reduced Hardy estimate is

$$
q[u]\ge a_2
\|\langle r\rangle^{-1}(1-P_0)u\|^2,
\qquad a_2>0.
\tag{8}
$$

For a zero-Dirichlet vector orthogonal to $\mathcal Z$, its zero extension is supported in the ball, so (8) gives the last inequality in (2) by min–max. A radial cutoff of the entire zero kernel, equal to one on $r<R/2$, has energy at most $CR^{-2}$ times its exterior mass. Equation (5) therefore improves the preceding cluster bound to

$$
\lambda_m(R)\le CR^{-11},
\qquad
\lambda_{m+1}(R)\ge\frac{a_2}{1+R^2}.
\tag{9}
$$

For large $R$, $P_R$ is consequently the spectral projection below $a_2/[2(1+R^2)]$.

For a unit vector $v$ in its range, put $w=(1-P_0)v$. Inside the ball, (8) and (9) bound $\|w\|^2$ by $CR^2\lambda_m(R)=O(R^{-9})$. Outside the ball, $w=-P_0v$, whose squared norm is $O(R^{-9})$ by (5). Equal rank then gives

$$
\boxed{
\|P_R-P_0\|=O(R^{-9/2}).
}
\tag{10}
$$

The endpoint exponent in (10) comes from an endpoint tail bound, not from inserting a nonexistent finite ninth moment.

## Polynomial visible pole

Suppose $A\ne0$. Choose the unit vector $\Omega_{\mathrm{vis}}\in\mathcal Z_{\mathrm{vis}}$ with $|A\Omega_{\mathrm{vis}}|=\|A\|$, and normalize $u_R=P_R\Omega_{\mathrm{vis}}/\|P_R\Omega_{\mathrm{vis}}\|$. Equation (10) implies $P_0u_R\to\Omega_{\mathrm{vis}}$.

Outside the ball, $(1-P_0)u_R=-P_0u_R$. Thus (8), (7) and the spectral bound $q[u_R]\le\lambda_m(R)$ give

$$
\boxed{
\liminf_{R\to\infty}R^{11}\lambda_m(R)
\ge\frac{a_2}{11}\|A\|^2>0 .
}
\tag{11}
$$

This proves the lower bound for the polynomial pole. It does not rely on a pointwise boundary expansion of the Dirichlet eigenfunction.

An optimized scalar cutoff supplies a useful upper coefficient. Set

$$
\eta_R(r)=
\begin{cases}
1-(r/R)^{11},&r<R,\\
0,&r\ge R.
\end{cases}
\tag{12}
$$

This is an admissible physical zero-Dirichlet form multiplier. For a global zero vector the exact scalar charge symbol gives

$$
q[\eta_R\Omega]
=\frac{121}{2R^{22}}
\int_{r<R}r^{20}|\Omega|^2\,dX.
\tag{13}
$$

The full expansion (4) implies, uniformly on the unit sphere of $\mathcal Z$,

$$
R^{-11}\int_{r<R}r^{20}|\Omega|^2\,dX
\longrightarrow\frac1{11}|A\Omega|^2.
\tag{14}
$$

For the leading term, the integral is $\int^R s^{10}\,ds=R^{11}/11$. A fixed interior completion is negligible. The remainder contributes $O(R^{20-q})=o(R^{11})$, and its cross term is smaller by Cauchy–Schwarz. The physical radius comparison is the same controlled Gaussian calculation as for (7).

The Gram matrix of $\eta_R\mathcal Z$ tends to the identity. Applying min–max to this whole $m$-dimensional trial space proves

$$
\boxed{
\frac{a_2}{11}\|A\|^2
\le\liminf R^{11}\lambda_m(R)
\le\limsup R^{11}\lambda_m(R)
\le\frac{11}{2}\|A\|^2 .
}
\tag{15}
$$

The exact limiting coefficient is not determined by these bounds. The power $R^{-11}$ and the amplitude dependence are determined.

## Invisible pole and projector

The invisible subspace has dimension $m-1$ when $A\ne0$. Its uniform all-moment bounds and a smooth cutoff constant on $r<R/2$ give arbitrarily small Dirichlet trial energies. Hence

$$
\boxed{
\lambda_{m-1}(R)\le C_KR^{-K}
\quad\text{for every }K<\infty.
}
\tag{16}
$$

Let $P_{R,\mathrm{inv}}$ project onto these first $m-1$ eigenmodes. For a unit $\Omega\in\mathcal Z_{\mathrm{inv}}$, its cutoff trial $\chi_R\Omega$ has a smaller-than-polynomial norm error and energy. The spectral gap (11) implies

$$
\|(1-P_{R,\mathrm{inv}})\chi_R\Omega\|^2
\le\lambda_m(R)^{-1}q[\chi_R\Omega].
\tag{17}
$$

The factor $O(R^{11})$ preserves every prescribed inverse-power gain. Combining the cutoff error with (17), and then using equal rank, yields

$$
\boxed{
\|P_{R,\mathrm{inv}}-P_{\mathrm{inv}}\|
\le C_KR^{-K}
\quad\text{for every }K<\infty .
}
\tag{18}
$$

Therefore the remaining rank-one projection $P_{R,\mathrm{vis}}=P_R-P_{R,\mathrm{inv}}$ satisfies

$$
\|P_{R,\mathrm{vis}}-P_{\mathrm{vis}}\|
=O(R^{-9/2}).
\tag{19}
$$

If $A=0$, use all $m$ invisible cutoff trials and the complementary gap $a_2/(1+R^2)$ instead. Equations (16) and (18) then hold for the whole zero-kernel cluster, with $P_{R,\mathrm{inv}}=P_R$ and $P_{\mathrm{inv}}=P_0$. Empty subspaces are allowed. This completes the spectral separation without presupposing a nonzero amplitude.

## Actual open-channel source

Keep the normalized boundary family and the exact inward lift from [the preceding construction](binary-evanescent-boundary-pole.md). They obey

$$
\begin{aligned}
\operatorname{tr}_{\Sigma_R}E_R&=f_R,\qquad
g_R=H_2E_R,\qquad
\operatorname{supp}g_R\subset\{R-c<r<R\},\\
q[E_R]&=(k+o(1))\sqrt R,\qquad
\|E_R\|=O(R^{-1/4}),\qquad
\|g_R\|=O(R^{-3/2}).
\end{aligned}
\tag{20}
$$

The fixed-width collar contains the exact inner cutoff source. Before that cutoff, the actual ambient first open component is $R^{-3/2}[3/(4\sqrt\lambda)]\chi_e\otimes y_e$, with $\lambda=2\sqrt2$. It is retained in (20). Every estimate below uses the complete $g_R$, rather than its positive-fast projection.

Equation (5) and the collar support give $\|P_0g_R\|\le CR^{-9/2}\|g_R\|$. Combining this with (10) gives the endpoint source observation

$$
\boxed{
\|P_Rg_R\|
\le\|P_0g_R\|+\|(P_R-P_0)g_R\|
=O(R^{-6}).
}
\tag{21}
$$

If $A\ne0$, the visible pole is $\lambda_m(R)\asymp R^{-11}$. Thus

$$
\boxed{
0\le
\frac{|\langle\phi_m^R,g_R\rangle|^2}{\lambda_m(R)}
=O(R^{-1}).
}
\tag{22}
$$

It cannot cancel an order-$\sqrt R$ charge cost. The complete nonzero-kernel Dirichlet complement contributes $O(R^{-1})$ as well, by its $R^{-2}$ gap and $\|g_R\|^2=O(R^{-3})$.

The invisible part has the stronger numerator estimate

$$
\boxed{
\|P_{R,\mathrm{inv}}g_R\|
\le C_KR^{-K}\quad(K<\infty),
}
\tag{23}
$$

using (18), the invisible tail in (5), and the same collar support. Its eigenvalues are also smaller than every inverse power. Their quotient is not controlled by these separate estimates.

## Exact invisible residue

Define the complementary subtraction exactly:

$$
\begin{aligned}
\mathcal C_R^{\mathrm{inv}}
&:=q[E_R]
-\left\langle
(1-P_{R,\mathrm{inv}})g_R,
(H_R^D)^{-1}(1-P_{R,\mathrm{inv}})g_R
\right\rangle,\\
\mathcal C_R^{\mathrm{inv}}
&=(k+o(1))\sqrt R .
\end{aligned}
\tag{24}
$$

Equations (22) and the complementary spectral gap pay the entire subtraction in (24) by $O(R^{-1})$. Orthogonality of the actual spectral projections leaves no omitted cross term. The exact charge Schur identity is

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]
=\mathcal C_R^{\mathrm{inv}}
-\sum_{j=1}^{m_{\mathrm{inv}}}
\frac{|\langle\phi_j^R,g_R\rangle|^2}{\lambda_j(R)} .
}
\tag{25}
$$

For each invisible pole put $n_j(R)=\langle\partial_\nu\phi_j^R,f_R\rangle_{\Sigma_R}$. Green's identity gives

$$
\langle\phi_j^R,g_R\rangle
=\lambda_j(R)\langle\phi_j^R,E_R\rangle
+\frac12 n_j(R).
\tag{26}
$$

The weighted triangle inequality bounds the difference between the square roots of the raw pole sum and $\tfrac14\sum |n_j|^2/\lambda_j$ by $\sqrt{\lambda_{m_{\mathrm{inv}}}(R)}\,\|E_R\|$. The first factor is smaller than every inverse power. Positivity of the complete boundary form bounds the raw pole sum by $q[E_R]=O(R^{1/2})$. Therefore

$$
\boxed{
\mathcal B_{\mathrm{int},R}[f_R]
=\mathcal C_R^{\mathrm{inv}}
-\frac14\sum_{j=1}^{m_{\mathrm{inv}}}
\frac{|n_j(R)|^2}{\lambda_j(R)}
+O_K(R^{-K})
\quad\text{for every fixed }K.
}
\tag{27}
$$

When the invisible subspace is empty, both sums vanish and (27) gives the positive cost $\mathcal B_{\mathrm{int},R}[f_R]=(k+o(1))\sqrt R$.

The visible intrinsic normal residue is also harmless. Its version of (26), together with (20)–(22), gives $|n_m(R)|=O(R^{-6})$ and $|n_m(R)|^2/\lambda_m(R)=O(R^{-1})$. Thus passing to intrinsic boundary data does not restore a leading visible contribution.

For the total matching form, a hypothetical bound $\mathcal M_R[f_R]\le\delta_RR^{-5/2}$ would now require only the invisible residue to satisfy

$$
\boxed{
\left|
\mathcal C_R^{\mathrm{inv}}
-\frac14\sum_{j=1}^{m_{\mathrm{inv}}}
\frac{|n_j(R)|^2}{\lambda_j(R)}
\right|
\le\delta_RR^{-5/2}+O_K(R^{-K}).
}
\tag{28}
$$

The exact expression (24) is retained here. Replacing it by only $k\sqrt R$ would discard terms larger than the matching precision.

## Ungated analytic boundary family

The spectral argument has not used an open patch on which $f_R$ vanishes. That cutoff feature can be removed explicitly while preserving all its quantitative premises.

Let $\Delta_{\Sigma_R}$ be the nonpositive round-sphere Laplacian acting on the original finite fermion components. For a sufficiently small positive $\tau_R$, set

$$
f_R^{\mathrm{an}}
=\frac{e^{\tau_R\Delta_{\Sigma_R}}f_R}
{\|e^{\tau_R\Delta_{\Sigma_R}}f_R\|}.
\tag{29}
$$

Choose $\tau_R$ diagonally so that, for every fixed Sobolev order $s$ and every $M$,

$$
\boxed{
\|f_R^{\mathrm{an}}-f_R\|_{H^s(\Sigma_R)}
\le C_{s,M}R^{-M}.
}
\tag{30}
$$

Such a choice exists because $f_R$ is smooth and $\|(e^{\tau\Delta}-1)f_R\|_{H^s} \le\tau\|\Delta f_R\|_{H^s}$. For each increasing radius interval impose finitely many such bounds and then decrease the positive time further. A smooth positive choice of times is possible. Normalization changes the estimates only by a smaller-than-polynomial scalar.

Every $f_R^{\mathrm{an}}$ is real analytic on the sphere: its spherical-harmonic coefficients have the additional factor $e^{-\tau_R\ell(\ell+D_2-2)/R^2}$. It is nonzero, so it cannot vanish on an open boundary patch. The heat operator commutes with the physical gauge action, Spin(9), the honest Weyl identification and fermion parity. All those symmetries are preserved.

Let $\delta f_R=f_R^{\mathrm{an}}-f_R$. An explicit radial collar extension, constant in the angular variable along normal rays and multiplied by a fixed radial cutoff, gives an exact physical $\delta E_R$ on either side of the sphere. The original coefficients have at most quadratic growth in $Q_\alpha$ and quartic growth in $H_2$. Hence (30) implies

$$
\boxed{
\|\delta E_R\|+
\|\mathscr D\delta E_R\|+
\|H_2\delta E_R\|
=O_M(R^{-M})
\quad(M<\infty).
}
\tag{31}
$$

The extension remains in a fixed-width ambient collar. Adding its interior version to $E_R$ preserves (20), the explicit first inward open component, and every pole estimate above. Adding its exterior version to the previous flat-residual section proves

$$
\mathcal B_{\mathrm{ext},R}[f_R^{\mathrm{an}}]
\le C_MR^{-M}\qquad(M<\infty).
\tag{32}
$$

Thus (25)–(28) also hold for this ungated analytic boundary family, with its own exact source and complementary subtraction. Its finite evanescent coefficient expansion is unchanged. This does not make its exterior common-charge defect zero, or provide an exact exterior solution with the desired asymptotic; it removes the compact-boundary-support obstruction from the present analysis.

## Remaining invisible quotient

The actual visible pole has a controlled polynomial energy and a source residue too small to cancel the inward cost. The entire remaining pole lies in a subspace converging faster than every inverse power to $\ker A_2$. Both its eigenvalues and its unweighted source residues are smaller than every inverse power, while their inverse-weighted quotient is the term in (27). Separate decay estimates for those numerator and denominator do not bound that quotient at the required scale.

The result therefore closes the visible-pole part of the matching problem and supplies an ungated analytic boundary family to which that closure applies. Determining the invisible quotient, proving that the invisible kernel is empty, or proving an exact common-charge continuation that realizes its cancellation remains open. No uniqueness of the zero mode, nonzero amplitude, amplitude injectivity or finite-mass point-spectrum conclusion is asserted.

## Provenance

The own-unit entry was reread in full for batch 84. A focused helper developed the separation of polynomial visible and smaller-than-polynomial invisible Dirichlet poles and its spectral projection consequence. The route lead supplied the weighted full-tail observation, the optimized radial upper coefficient, the exact invisible-residue formulation and the ungated analytic boundary family. The preceding physical reconstruction, zero-mode moment theorem, boundary construction and open-retaining collar lift were accepted unchanged. No new relative-tail hypothesis or independent broad review was used. Only this unit and temporary resources were used; no forum, partner, other unit or AGENTS2.md was consulted. The Markdown style skill is applied. This is new forward exploration pending independent review; no old note, shared metadata or commit is changed by this route.
