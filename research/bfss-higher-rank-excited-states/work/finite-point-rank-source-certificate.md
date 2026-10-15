# Finite point rank source certificate

Date: 2026-10-16. Batch: 053. Status: the actual all-angular point-band bound gives a finite positive certificate for continuous spectral weight of the same target-height compact source. It separates every physical point contribution in the chosen band without locating its eigenvalues or assuming their spacing. The certificate is a rank-tail test on a positive compact-volume source Gram matrix, with an explicit finite-wave error. It never certifies radiation for a purely point-supported band, and it eventually detects any nonzero continuous weight there as the compact radius is increased. Its rank-tail value has not been evaluated for the present source, so positivity of that source's continuous component remains open.

The unit [ENTRY](../ENTRY.md) and the current [two-height alternative](target-height-positive-spectral-alternative.md) were read in full. Other inputs are the actual [high-superspin point-band budget](high-superspin-point-band-budget.md), the [physical source limiting absorption principle](positive-threshold-full-response-c1.md), and the same supported-form finite-wave comparison used in the two-height note. The [stationary point charge graph](stationary-point-charge-graph.md) and [prepared point energy graph](prepared-point-energy-graph.md) concern different, explicitly compatible source classes; their small point components are not assumed for the present compact forcing.

## Same physical source

Use the original physical Hamiltonian and energy units,

$$
H\ge0,\qquad E=h^{-4/3},\qquad e_h=E+x,\qquad
\eta=h^{2/3}=E^{-1/2}.
\tag{1}
$$

The source is the height-independent compact family in [target-height compact core response](target-height-compact-core-response.md). Let $\mathcal J_h:\mathbb C^D\to\mathscr H$ be its full isometric balanced frame, including both parity blocks and all occupation and superspin carriers. Let $\mathcal U_h$ denote its associated witness columns when that part of the two-height alternative is tested. All these columns have compact physical support in $|X|\le r_*=CE^{1/4}$. Their finite column operator norms are bounded independently of $h$; the constants may depend on the fixed finite selection set.

Below $S_h$ is either $\mathcal J_h$, the full witness map $\mathcal U_h$, or one specifically identified source column. The source is fixed while constructing the certificate. No new physical Hamiltonian, polynomially filtered seed, or asymptotic replacement coefficient is introduced.

Choose a fixed real $\chi\in C_c^\infty((-2,2))$ with $0\le\chi\le1$ and $\chi=1$ on $[-1,1]$. The two nonnegative weights of interest are

$$
\begin{aligned}
w_{\Phi,h}(\lambda)
&=\chi^2\!\left(\frac{\lambda-e_h}{W_h}\right)
\frac{3\eta(\lambda-e_h)^2}
{((\lambda-e_h)^2+\eta^2)((\lambda-e_h)^2+4\eta^2)},
\qquad W_h=h^{-1/8},\\
w_{\Psi,h}(\lambda)
&=\chi^2\!\left(\frac{\lambda-e_h}{\Delta_h}\right)
\frac{4\eta^4}
{((\lambda-e_h)^2+\eta^2)((\lambda-e_h)^2+4\eta^2)},
\qquad \Delta_h=Ah^{7/12}.
\end{aligned}
\tag{2}
$$

The sufficiently large fixed $A$ is the one in the second branch of the two-height result. Both supports lie in $(0,2E)$ for small $h$. Their introduction is only a bounded spectral observation of the same source. The first weight retains the first-branch lower bound after an $O(h^{7/6})$ tail; the second retains a fixed positive fraction of the second-branch lower bound. Thus the previously proved alternative still supplies total weighted source or witness mass of order $h$ or $h^{1/3}$, respectively.

## Actual finite point budget

Every selected exact superspin here has $\kappa_3\ge8>6$. Its whole charge orbit lies in the reducing class covered by the point-band theorem. Choose a certified integer upper bound

$$
N_h\ge\operatorname{rank}
\left(P_{\mathrm{hi}}P_{\mathrm{pp}}(H)\mathbf1_{(0,2E]}(H)\right),
\qquad N_h\le C(1+2E)^{180}.
\tag{3}
$$

For the polynomial bookkeeping below one may take $N_h=\lceil C_*(1+2E)^{180}\rceil$ with a sufficiently large fixed certified $C_*$. Equivalently the proof of that theorem supplies an integer bound from its finite ambient Dirichlet kinetic projection, divided by the captured-norm fraction $3/4$ and rounded upward. This is a bound for the original physical Hamiltonian, not for a compact-volume surrogate.

The count includes complete eigenspaces, both parity blocks, all angular labels in the high sum, and eigenvalues at internal thresholds. No separation between distinct eigenvalues enters (3). A restriction to the actual source's exact sector can only decrease the point rank.

On the compact positive-energy bands in (2), the physical pole-subtracted limiting absorption principle gives the decomposition into genuine point spectrum and an absolutely continuous part. There is no singular-continuous source measure left on these bands. The discrete internal thresholds and their physical eigenprojections are retained in this statement.

## Positive phase Gram

Write $w_h$ for either weight in (2), and set

$$
n=N_h+1,\qquad a_h=\frac{\sqrt E}{\eta}=E.
\tag{4}
$$

The bounded spectral phases below are diagnostic tests, not newly prepared source columns. Define the $nD\times nD$ positive block Gram matrix

$$
\begin{aligned}
\mathsf M_h(j,k)
&=S_h^*w_h(H)e^{i(k-j)a_h\sqrt H}S_h,
\qquad 0\le j,k<n,\\
\mathsf M_h&=\mathsf B_h^*\mathsf B_h,\qquad
\mathsf B_h(v_0,\ldots,v_{n-1})
=\sum_{j=0}^{n-1}e^{ija_h\sqrt H}\sqrt{w_h(H)}S_hv_j.
\end{aligned}
\tag{5}
$$

For a single column take $D=1$. In every case all entries are spectral observations of the specified actual source. Split the Gram using the actual physical spectral projections:

$$
\mathsf M_h=\mathsf M_{\mathrm{pp},h}+\mathsf M_{\mathrm{ac},h},
\qquad
\mathsf M_{\mathrm{pp},h}=\mathsf B_h^*P_{\mathrm{pp}}(H)\mathsf B_h,
\qquad
\operatorname{rank}\mathsf M_{\mathrm{pp},h}\le N_h.
\tag{6}
$$

Define the actual weighted source masses

$$
\mathcal W_{\mathrm{pp},h}
=\operatorname{Tr}\bigl(S_h^*w_h(H)P_{\mathrm{pp}}(H)S_h\bigr),
\qquad
\mathcal W_{\mathrm{ac},h}
=\operatorname{Tr}\bigl(S_h^*w_h(H)P_{\mathrm{ac}}(H)S_h\bigr).
\tag{7}
$$

Unitarity of the phases and commutation with the spectral projections give
$\operatorname{Tr}\mathsf M_{\bullet,h}=n\mathcal W_{\bullet,h}$.

Let $\lambda_1(M)\ge\cdots\ge\lambda_{nD}(M)\ge0$ be the eigenvalues of a positive matrix and put

$$
\mathfrak t_{N_h}(M)=\sum_{k=N_h+1}^{nD}\lambda_k(M).
\tag{8}
$$

The finite point rank in (6), the variational principle for sums of eigenvalues, and positivity give

$$
\boxed{
\mathcal W_{\mathrm{ac},h}\ge\frac1n\mathfrak t_{N_h}(\mathsf M_h),
\qquad
\mathcal W_{\mathrm{pp},h}\le\frac1n\sum_{k=1}^{N_h}\lambda_k(\mathsf M_h).
}
\tag{9}
$$

For the first inequality, choose an $(nD-N_h)$-dimensional coefficient subspace annihilating $\mathsf M_{\mathrm{pp},h}$. Its Gram trace is at most the full continuous Gram trace, while the smallest possible trace of such a subspace is (8). The second follows from $0\le\mathsf M_{\mathrm{pp},h}\le\mathsf M_h$ and its rank bound. This removes the collective unknown point contribution by rank, without assigning individual poles or residues.

There is also an exact detection statement:

$$
\boxed{
\mathfrak t_{N_h}(\mathsf M_h)>0
\quad\Longleftrightarrow\quad
\mathcal W_{\mathrm{ac},h}>0.
}
\tag{10}
$$

Only the reverse implication needs proof. If the continuous mass is positive, choose a source coefficient $v$ for which the scalar continuous weighted measure is nonzero. The restriction of (5) to the $n$ columns with that fixed coefficient has quadratic form

$$
\int w_h(\lambda)
\left|\sum_{j=0}^{n-1}c_je^{ija_h\sqrt\lambda}\right|^2
\,d\nu_{S_hv,\mathrm{ac}}(\lambda).
\tag{11}
$$

A nonzero polynomial in $e^{ia_h\sqrt\lambda}$ has a zero set of Lebesgue measure zero on the positive compact band. Hence (11) is positive for every nonzero $c\in\mathbb C^n$. The continuous Gram has rank at least $n=N_h+1$, proving (10). No lower density bound, point spacing, or conditioning estimate has been assumed.

## Finite compact-volume matrix

Use the same positive supported-form operator $H_R$ as in the two-height certificate, in the already selected exact physical sector. Its wave evolution on the compact columns of $S_h$ agrees with the full wave for

$$
|t|<t_R=\sqrt2(R-r_*).
\tag{12}
$$

No radial cutoff is presumed to commute with superspin. The supported-form construction and finite propagation are applied after choosing the exact sector.

Define

$$
F_h(\omega)=w_h(\omega^2),\qquad
F_{+,h}=\mathbf1_{\omega>0}F_h,\qquad
F_{-,h}=\mathbf1_{\omega<0}F_h.
\tag{13}
$$

All three functions are smooth compactly supported functions because the energy band stays away from zero. For $\ell=k-j$ the even multiplier needed in (5) is

$$
F_h(\omega)e^{i\ell a_h|\omega|}
=F_{+,h}(\omega)e^{i\ell a_h\omega}
+F_{-,h}(\omega)e^{-i\ell a_h\omega}.
\tag{14}
$$

Its two Fourier tails are translated by at most $(n-1)a_h$. Use the normalization $F(\omega)=\int e^{it\omega}\widehat F(t)\,dt$ and set

$$
\mathcal T_h(s)
=\int_{|t|>s}\bigl(|\widehat F_{+,h}(t)|+|\widehat F_{-,h}(t)|\bigr)\,dt.
\tag{15}
$$

Using the cosine-wave representation of the even multiplier (14), equality in (12), and the trivial norm bound two for the difference of wave propagators gives

$$
\boxed{
\|\mathsf M_h-\mathsf M_{h,R}\|
\le\delta_{h,R}:=
2n\|S_h\|^2\mathcal T_h\bigl(t_R-(n-1)a_h\bigr)
}
\tag{16}
$$

when the argument is positive. Only the cosine wave enters this comparison; no finite-propagation assertion for the half-wave spectral phases is used. The factor $n$ is the block-row bound; no extra number of carriers is inserted in the source operator norm.

The compact matrix itself is the finite positive sum

$$
\mathsf M_{h,R}(j,k)
=\sum_{\lambda_{r,R}\in\operatorname{supp}w_h}
w_h(\lambda_{r,R})e^{i(k-j)a_h\sqrt{\lambda_{r,R}}}
S_h^*|v_{r,R}\rangle\langle v_{r,R}|S_h,
\tag{17}
$$

where $H_Rv_{r,R}=\lambda_{r,R}v_{r,R}$. Compact resolvent makes the indicated sum finite. Every summand is positive as a full phase Gram. Individual compact eigenvalues are not identified with physical atoms.

Weyl's eigenvalue bound now turns (9) into the finite certificate

$$
\boxed{
\begin{aligned}
\mathcal W_{\mathrm{ac},h}
&\ge\mathcal L_{h,R}:=
\frac{\bigl[\mathfrak t_{N_h}(\mathsf M_{h,R})
-(nD-N_h)\delta_{h,R}\bigr]_+}{n},\\
\mathcal W_{\mathrm{pp},h}
&\le\frac{\sum_{k=1}^{N_h}\lambda_k(\mathsf M_{h,R})
+N_h\delta_{h,R}}n.
\end{aligned}
}
\tag{18}
$$

This is a positive certificate for the original physical source. If its weighted band is purely point-supported, (16) forces $\mathcal L_{h,R}=0$ for every valid finite radius, even if the compact-volume matrix has full numerical rank. Thus finite-volume eigenvalues cannot produce a false continuous-spectrum certificate after the stated error is subtracted.

Conversely, at fixed $h$, any nonzero continuous source weight makes the exact rank tail positive by (10). Since $\delta_{h,R}\to0$, some finite larger radius then makes $\mathcal L_{h,R}>0$. There is no claimed uniform radius at which this must happen without further information on the actual continuous measure.

## Polynomial error budget

The Fourier error in (16) is explicitly controlled by three derivatives:

$$
\mathcal T_h(s)
\le C s^{-2}
\left(\|F_{+,h}^{(3)}\|_{L^1}
+\|F_{-,h}^{(3)}\|_{L^1}\right).
\tag{19}
$$

For the weights in (2), their energy cutoffs have widths at least $\eta$ and much smaller than $E$. Writing $d=\omega^2-e_h$, the profile derivative bounds are
$\|\partial_d^k(\chi^2\Phi_\eta)\|_1\le C_k\eta^{-k}$ and
$\|\partial_d^k(\chi^2\Psi_\eta)\|_1\le C_k\eta^{1-k}$ for $k\le3$. The chain rule and $|\omega|\asymp\sqrt E$ therefore give

$$
\begin{aligned}
\|F_{+,h}^{(3)}\|_1+\|F_{-,h}^{(3)}\|_1
&\le C(E\eta^{-3}+\eta^{-2})\le CE^{5/2},
&&w_h=w_{\Phi,h},\\
\|F_{+,h}^{(3)}\|_1+\|F_{-,h}^{(3)}\|_1
&\le C(E\eta^{-2}+\eta^{-1})\le CE^2,
&&w_h=w_{\Psi,h}.
\end{aligned}
\tag{20}
$$

For example choose $t_R=2nE$, so that the remaining Fourier-tail interval in (16) is at least $nE$. Equations (16), (19), and (20) imply

$$
\boxed{
\delta_{h,R}\le
\begin{cases}
C\|S_h\|^2E^{1/2}/n,&w_h=w_{\Phi,h},\\
C\|S_h\|^2/n,&w_h=w_{\Psi,h}.
\end{cases}
\qquad R-r_*=O(nE)=O(E^{181}).
}
\tag{21}
$$

With the polynomial choice of $N_h$ following (3), these are $O(E^{-359/2})$ and $O(E^{-180})$ errors. After dividing the rank-tail error in (18) by $n$, the loss is at most $D\delta_{h,R}$. These absolute errors are far smaller than the total-mass scales $h=E^{-3/4}$ and $h^{1/3}=E^{-1/4}$ in the two-height alternative.

The count, matrix size, and radius are deliberately coarse. This polynomial absolute error does not bound the possibly much smaller positive rank tail. A positive total weighted mass may be carried entirely by the first $N_h$ Gram eigenvalues. Thus the established two-height lower bound does not itself prove that (18) is positive. Further radius refinement remains available if the actual tail is smaller than the nominal error in (21).

## Parity and source compatibility

For $S_h=\mathcal J_h$, the matrix in (5) uses the entire frame. Its point rank bound is (3), and its continuous lower bound (18) concerns the actual complete source, with both parity blocks retained. More explicitly, the balanced Clifford construction gives scalar multiplicity measures

$$
d\nu_{\mathrm E}(\lambda)
=\frac{\lambda}{m_h}\,d\nu_{\mathrm O}(\lambda),
\qquad m_h=\langle g_{\mathrm O,h},Hg_{\mathrm O,h}\rangle>0.
\tag{22}
$$

This holds separately on point and continuous spectral parts. Since the bands in (2) are positive, nonzero continuous weighted mass in one parity is equivalent to nonzero continuous weighted mass in the other. Thus a positive full-frame certificate cannot be attributed to an omitted partner. A witness-map certificate has its own explicitly identified source; it is not silently relabeled as a certificate for $g_h$.

The source-specific point-charge estimates do not already remove the present point contribution. For the target source's exact definition,

$$
G_h(x)=(T_h-x)p_h-J_{\mathrm{in},h},\qquad
P_{E+x}G_h(x)=-P_{E+x}J_{\mathrm{in},h}.
\tag{23}
$$

The right side has not been shown zero. Hence the pole compatibility $P_\lambda r(\lambda)=0$ needed for the stationary point-correction theorem is unavailable here. Likewise the fifth-order prepared estimate $P_{\mathrm{pp}}E_h=O(h^5)$ uses its actual comparison with an absolutely continuous binary wave operator. That preparation has not been identified with the target compact source. A bounded centered charge or energy graph alone does not make either substitution valid.

The all-angular weighted point estimate is also an upper budget with a growing energy factor, not a small projection bound on a source supported near the compact core. Its finite rank consequence (3), rather than a fictitious small norm, is what is used in this note.

## Meaning of a positive result

If $\mathcal L_{h,R}>0$ for $S_h=\mathcal J_h$, it certifies nonzero absolutely continuous spectral weight of that same full physical compact source in the stated band, after accounting for **all** genuine point eigenvalues there. The local continuous source density must then be nonzero somewhere in that band. This is stronger than annihilating one central pole. It does not assert nonzero radiation at the prescribed center $E+x$, and it does not give its conservative zero or width.

For the witness weight, the band shrinks with half-width $2Ah^{7/12}$, but the certified source is $\mathcal U_h$. For the original-source weight, the band half-width is $2h^{-1/8}$ and the source is the actual complete compact frame. Their different source and window statements must be retained.

The [radiation-free current bound](radiation-free-current-bound.md) provides a different optical test for the regular reference operator and its specified reconstruction source. The present certificate uses the original Hamiltonian and its actual compact source. No strict-reference constant or optical identity is transferred between those operators.

No rank-tail eigenvalue of (17) has yet been evaluated. The result is a finite, positive, no-spacing separator with explicit physical approximation error and eventual detection whenever continuous weight is present. It neither proves that this source passes the test nor determines the original fixed radial bump's outgoing pairing or true atom.
