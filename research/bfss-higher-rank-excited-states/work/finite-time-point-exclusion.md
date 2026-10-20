# Finite-time point exclusion

Date: 2026-10-20. Batch: 064. Status: a finite compact-domain upper certificate for the entire point multiplicity in a prescribed positive energy band, with no point-location or limiting-absorption input. A strict certificate excludes point spectrum throughout that band. No certificate is numerically evaluated here, and no unbounded-energy exclusion is inferred. The unit [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The inputs are the actual [polynomial eigenstate moment bound](fixed-rank-polynomial-energy-bound.md), the physical nonnegative BFSS form, and the supported-form cosine-wave comparison used in [compact source spectral window certificate](compact-source-spectral-window-certificate.md). The earlier [finite point rank source certificate](finite-point-rank-source-certificate.md) detects continuous weight by a rank tail. The present construction instead gives an upper bound on all point multiplicity from a positive time correlation, using a finite observation space that captures every possible eigenvector in the band.

## Result

Fix a finite rank \(n\), let \(H=H_n\) be the full physical Hamiltonian, and fix

$$
I=[a,b]\Subset(0,\infty),\qquad
I\subset J\Subset(0,M),\qquad
0\le f\in C_c^\infty(J),\qquad f|_I=1.
\tag{1}
$$

No angular type or Clifford component is removed. There is a finite isometry

$$
S:\mathbb C^D\longrightarrow\mathcal H_n,
\qquad
\operatorname{supp}S\subset B_{r_*},
\tag{2}
$$

and an explicit positive capture fraction \(\kappa\), determined below from the eigenstate moment bound, such that

$$
\|S^*\psi\|^2\ge\kappa
\quad
\text{for every normalized eigenvector with energy in }[0,M].
\tag{3}
$$

Set

$$
\begin{aligned}
C(t)&=S^*f(H)\cos(t\sqrt H)S,\\
g_T(t)&=\frac1{\sqrt{2\pi}\,T}e^{-t^2/(2T^2)},\\
\mathcal W_T&=2\int_{\mathbb R}g_T(t)\|C(t)\|_{\rm HS}^2\,dt,
\qquad T>0 .
\end{aligned}
\tag{4}
$$

The exact observation decreases as \(T\) increases and satisfies

$$
\boxed{
\kappa^2\,N_{\rm p}(I)\le\mathcal W_T,\qquad
N_{\rm p}(I)=\dim\mathbf1_I(H)\mathcal H_{\rm p}(H).
}
\tag{5}
$$

The quantity in (4) is not an approximation to a point projection. Its inequality holds at every finite time scale, including before any continuous spectral concentration has dispersed.

Let \(H_R\) be the restriction of the actual physical form to the ball \(B_R\), with \(R>r_*\), and use the same source columns \(S\) there. Its compact resolvent gives a finite spectral sum \(\mathcal W_{T,R}\), displayed in (20). With the explicit error \(\varepsilon_{T,R}\) in (18),

$$
\boxed{
N_{\rm p}(I)
\le
\left\lfloor
\frac{\mathcal W_{T,R}+\varepsilon_{T,R}}{\kappa^2}
\right\rfloor .
}
\tag{6}
$$

Certified numerical errors in the compact spectral data must be added to the numerator. In particular,

$$
\mathcal W_{T,R}+\varepsilon_{T,R}<\kappa^2
\quad\Longrightarrow\quad
\sigma_{\rm p}(H)\cap I=\varnothing.
\tag{7}
$$

This test covers the entire full physical band. It requires neither a reduced resolvent constant nor a finite list of actual point energies, and applies at inherited cluster thresholds. It does not infer a positive eigenvalue when the inequality fails.

## Compact physical observation space

Write the physical differential expression as

$$
H=-\tfrac12\Delta+V_4+V_F,\qquad
V_4\ge0,\qquad
\|V_F(X)\|\le c_n|X|.
\tag{8}
$$

The constant \(c_n\) can be bounded from the fixed color structure constants and Clifford matrices. Choose a radial scalar cutoff \(\chi_{R_0}\), equal to one on \(B_{R_0}\), supported in \(B_{2R_0}\), with
\(\|\nabla\chi_{R_0}\|_\infty\le c_\chi/R_0\).
It preserves the physical gauge space.

Fix any admitted moment order \(s>0\), for example \(s=2\), and write its actual uniform eigenvector bound as

$$
\|\rho^s\psi\|\le A_{n,s}(M)\|\psi\|,
\qquad H\psi=E\psi,\quad 0\le E\le M.
\tag{9}
$$

The bound applies to every vector in each complete eigenspace. It is not applied to a mixed-energy superposition.

For a normalized such vector, the exact IMS identity gives

$$
q_H[\chi_{R_0}\psi]
=E\|\chi_{R_0}\psi\|^2
+\tfrac12\|(\nabla\chi_{R_0})\psi\|^2.
\tag{10}
$$

Consequently

$$
\tfrac12\|\nabla(\chi_{R_0}\psi)\|^2
\le K_{n,M,R_0}
:=
M+2c_nR_0+\frac{c_\chi^2}{2R_0^2}.
\tag{11}
$$

Let \(P_\Lambda^{\rm kin}\) be the Dirichlet spectral projection of
\(-\Delta/2\) on \(B_{2R_0}\) onto kinetic energies at most \(\Lambda\), restricted to the gauge-invariant subspace with the full Clifford fiber. Radial ball geometry makes the physical projection commute with this kinetic projection. Its range is finite-dimensional. Extend an orthonormal basis of that range by zero to define \(S\).

For any prescribed \(0<\epsilon<1\), choose

$$
R_0\ge1,\qquad
A_{n,s}(M)R_0^{-s}\le\epsilon/2,\qquad
\Lambda\ge4K_{n,M,R_0}\epsilon^{-2}.
\tag{12}
$$

The tail bound and the kinetic spectral theorem imply

$$
\begin{aligned}
\|\psi-P_\Lambda^{\rm kin}\chi_{R_0}\psi\|
&\le
\|(1-\chi_{R_0})\psi\|
+\|(1-P_\Lambda^{\rm kin})\chi_{R_0}\psi\|\\
&\le A_{n,s}(M)R_0^{-s}
+\sqrt{K_{n,M,R_0}/\Lambda}
\le\epsilon.
\end{aligned}
\tag{13}
$$

Since \(SS^*\psi\) is the best approximation from the same finite range, (3) follows with
\(\kappa=1-\epsilon^2\) and \(r_*=2R_0\).
The columns need only be compactly supported form vectors. The cosine-wave comparison below extends to their \(L^2\) data by density; they are not falsely assigned a smooth operator-domain zero extension at the inner ball boundary.

No exact superspin projection is inserted into this spatial construction. All exact superspin sectors, angular types and fermion parities are included in its physical range. This avoids a nonlocal-projector support assumption.

## Positive Gaussian correlation

Let
\(\boldsymbol\mu(A)=S^*\mathbf1_A(H)S\)
be the positive finite matrix-valued spectral measure. For each actual eigenvalue \(E\), put
\(G_E=\boldsymbol\mu(\{E\})=S^*P_ES\).
The nonzero eigenvalues of \(G_E\) are those of \(P_ESS^*P_E\) on its physical eigenspace. Equation (3) therefore gives

$$
\operatorname{Tr}G_E^2\ge\kappa^2\operatorname{rank}P_E,
\qquad 0\le E\le M.
\tag{14}
$$

Every \(C(t)\) is Hermitian. Expanding its Hilbert–Schmidt square, using the product-to-sum identity for cosines and the Gaussian Fourier transform, gives

$$
\begin{aligned}
\mathcal W_T
={}&\iint f(\lambda)f(\mu)\,
\mathcal K_T(\lambda,\mu)\,
\operatorname{Tr}\!\left[
d\boldsymbol\mu(\lambda)\,d\boldsymbol\mu(\mu)
\right],\\
\mathcal K_T(\lambda,\mu)
={}&
e^{-T^2(\sqrt\lambda-\sqrt\mu)^2/2}
+e^{-T^2(\sqrt\lambda+\sqrt\mu)^2/2}.
\end{aligned}
\tag{15}
$$

The matrix-product trace in this expression is a positive scalar product measure. Indeed, relative to the scalar control measure
\(\nu=\operatorname{Tr}\boldsymbol\mu\), the matrix density \(B(\lambda)\) is positive, and
\(\operatorname{Tr}[B(\lambda)B(\mu)]\ge0\).
No simultaneous diagonalization of different matrix densities is needed.

Both terms of \(\mathcal K_T\) decrease in \(T\). On the positive energy support in (1), their limit is the indicator of \(\lambda=\mu\). The product measure of the diagonal retains precisely the atoms, even if a singular-continuous part were present. Thus

$$
\boxed{
\mathcal W_T\downarrow
\sum_{E\in\sigma_{\rm p}(H)}
f(E)^2\operatorname{Tr}G_E^2.
}
\tag{16}
$$

Equations (14)–(16), and \(f=1\) on \(I\), prove (5). The factor two in (4) is material: it restores the full diagonal mass of the cosine product. It also permits using finite-propagation cosine waves exclusively; no finite speed is assigned to \(e^{it\sqrt H}\).

## Finite physical domain

Restrict the nonnegative physical form to supported gauge-invariant functions in \(B_R\), and take its Hilbert-space closure as in the supported-form construction cited above. The represented operator \(H_R\ge0\) has compact resolvent. The bound (8) controls the ordinary Dirichlet kinetic form on a fixed ball, so Rellich compactness applies in the finite Clifford fiber.

Use the same \(S\) as in (2), now regarded in that supported space, and set
\(C_R(t)=S^*f(H_R)\cos(t\sqrt{H_R})S\).
The physical wave speed is \(1/\sqrt2\). The source waves agree as vectors until \(\tau_0=\sqrt2(R-r_*)\). Their compressed cosine matrices agree for twice as long, since
\[
S^*\cos(t\sqrt H)S
=2\bigl(\cos(t\sqrt H/2)S\bigr)^*
\bigl(\cos(t\sqrt H/2)S\bigr)-I_D,
\]
and the same identity holds in the compact domain. Equality of the half-time source vectors, followed by the isometric inclusion of the compact space, proves compressed agreement until

$$
\tau_R=2\sqrt2(R-r_*).
\tag{17}
$$

This is the actual Hamiltonian and its form restriction. No compact-volume eigenvalue is identified with a physical atom.

Put \(F(\omega)=f(\omega^2)\), with Fourier convention
\(F(\omega)=\int\widehat F(s)e^{is\omega}\,ds\),
and define
\(\mathcal T_F(v)=\int_{|s|>v}|\widehat F(s)|\,ds\).
For every \(0<u<\tau_R\), the finite-wave comparison gives

$$
\boxed{
|\mathcal W_T-\mathcal W_{T,R}|
\le\varepsilon_{T,R}(u)
:=
8D\|f\|_\infty\,\mathcal T_F(\tau_R-u)
+2D\|f\|_\infty^2
\operatorname{erfc}\!\left(\frac{u}{\sqrt2T}\right).
}
\tag{18}
$$

To prove it, use evenness of \(F\):

$$
f(H)\cos(t\sqrt H)
=\int\widehat F(s)\cos((t+s)\sqrt H)\,ds.
\tag{19}
$$

For \(|t|\le u\), only \(|s|>\tau_R-u\) can contribute to the difference of the two compressed operators. Its norm is at most \(2\mathcal T_F(\tau_R-u)\). Both compressed operators have norm at most \(\|f\|_\infty\), so their squared Hilbert–Schmidt norms differ by at most
\(4D\|f\|_\infty\mathcal T_F(\tau_R-u)\).
For \(|t|>u\), each squared norm lies in \([0,D\|f\|_\infty^2]\). Integrating these two bounds against \(2g_T\) proves (18).

Let \(P_\lambda^R\) denote the full eigenspace projection at each distinct compact-domain eigenvalue, and set \(G_\lambda^R=S^*P_\lambda^RS\). Then

$$
\boxed{
\mathcal W_{T,R}
=
\sum_{\lambda,\mu\in\sigma(H_R)\cap\operatorname{supp}f}
f(\lambda)f(\mu)\mathcal K_T(\lambda,\mu)
\operatorname{Tr}(G_\lambda^RG_\mu^R).
}
\tag{20}
$$

This is a finite sum. Every term is nonnegative, and complete degenerate eigenspaces are retained. Equation (6) follows from its upper comparison in (18). Truncating the sum downward without an upper tail bound would not give a valid exclusion certificate.

## Certified spectral cluster

The finite sum has an upper enclosure that does not require resolving eigenvectors inside a degenerate or nearly degenerate cluster. Partition a compact positive frequency interval containing the support of \(g(x)=f(x^2)\) into disjoint intervals \(J_j\). The endpoints may be assigned by a fixed half-open convention. Every relevant compact eigenvalue must be included. Set

$$
\begin{gathered}
B_j=S^*\mathbf1_{J_j}(\sqrt{H_R})S,\qquad
J_j\subset[l_j,u_j],\qquad
F_j=\sup_{x\in J_j}g(x),\\
d_{jk}=\operatorname{dist}(J_j,J_k),\\
c_{jk}=F_jF_k
\left(e^{-T^2d_{jk}^2/2}
+e^{-T^2(l_j+l_k)^2/2}\right).
\end{gathered}
\tag{20a}
$$

The exact \(B_j\) are positive and \(\sum_jB_j\le I_D\). Positivity of each paired spectral contribution in (15) gives

$$
\mathcal W_{T,R}\le Q_c(B)
:=\sum_{j,k}c_{jk}\operatorname{Tr}(B_jB_k).
\tag{20b}
$$

Suppose Hermitian approximations \(\widetilde B_j\) have certified Hilbert–Schmidt errors \(\|B_j-\widetilde B_j\|_{\rm HS}\le\epsilon_j\), and put
\(\widetilde M_j=\sum_kc_{jk}\widetilde B_k\).
Expansion of the quadratic expression gives the usable upper bound

$$
\boxed{
\mathcal W_{T,R}\le
Q_c(\widetilde B)
+2\sum_j\epsilon_j\|\widetilde M_j\|_{\rm HS}
+\sum_{j,k}c_{jk}\epsilon_j\epsilon_k.
}
\tag{20c}
$$

No positivity of the approximations is required for this bound. Certified upper rounding of the nonnegative \(c_{jk}\) and the finite arithmetic errors must also be retained when evaluating it.

If both matrix families are positive with sums at most \(I_D\), trace-norm errors \(t_j\) instead give
\[
|Q_c(B)-Q_c(\widetilde B)|
\le2\sum_j\left(\max_kc_{jk}\right)t_j
\le4\|f\|_\infty^2\sum_jt_j.
\]
The proof expands the difference as
\(\sum_{jk}c_{jk}\operatorname{Tr}[(B_j-\widetilde B_j)B_k+
\widetilde B_j(B_k-\widetilde B_k)]\)
and uses the two positive contraction sums. This version avoids a factor equal to the number of clusters.

Insert either certified upper enclosure in place of \(\mathcal W_{T,R}\) in (6)–(7). Broad spectral clusters can make the test less sharp, but cannot create a false exclusion. Refining their frequency intervals and source-matrix errors recovers (20). A list omitting unresolved compact eigenspaces is not an upper certificate.

There is a quantitative cluster-resolution budget. If every \(J_j\) has width at most \(h_{\rm cl}\), put \(L_g=\|g'\|_\infty\) and \(M_f=\|f\|_\infty\). The derivative bound
\(\sup_x|\partial_x e^{-T^2x^2/2}|=T/\sqrt e\)
gives

$$
0\le Q_c(B)-\mathcal W_{T,R}
\le
2D h_{\rm cl}
\left(2M_fL_g+\frac{2M_f^2T}{\sqrt e}\right).
\tag{20d}
$$

Indeed the coefficient excess on a pair is at most the parenthesized constant times the sum of its two interval widths. Positivity and \(\sum_jB_j\le I_D\) bound the sum of the paired traces by \(D\). Frequency clusters of width \(o(T^{-1})\), with source-matrix errors tending to zero, therefore recover the desired observation. No physical point-level spacing is used.

A residual certificate for the compact projectors must include exhaustion and separation. For example, take mutually orthogonal finite trial ranges \(Q_j=U_jU_j^*\), with columns in \(D(H_R)\), Ritz matrices \(\Theta_j=U_j^*H_RU_j\), and residuals
\(\mathscr R_j=H_RU_j-U_j\Theta_j\).
If the exact cluster projection \(P_j\) is certified to have the same rank and
\[
\gamma_j=
\operatorname{dist}\bigl(\sigma(\Theta_j),
\sigma(H_R|_{\operatorname{Ran}(1-P_j)})\bigr)>0,
\]
the complementary resolvent applied to each Ritz column gives
\[
\|P_j-Q_j\|\le
\min\{1,\|\mathscr R_j\|_{\rm HS}/\gamma_j\},
\qquad
\|S^*(P_j-Q_j)S\|_1
\le D\min\{1,\|\mathscr R_j\|_{\rm HS}/\gamma_j\}.
\]
The equal-rank premise is necessary for this projection conclusion. Degeneracy inside a cluster is harmless; an unverified list of Ritz values does not supply the rank premise or the complementary gap.

There is at least an explicit finite ceiling on the spectral data required. With \(d_n=9(n^2-1)\) and \(q_n=\dim F_n\), (8) and Dirichlet min–max give
\[
\#\{\lambda(H_R)\le b_*\}
\le q_n\,\#\left\{
k\in\mathbb N^{d_n}:
|k|^2\le\frac{8R^2(b_*+c_nR)}{\pi^2}
\right\}.
\]
This uses the containing cube \((-R,R)^{d_n}\) and includes the entire ambient Clifford space, hence also the physical subspace. It supplies a finite upper count, not an enclosure or an identification of any particular compact eigenvalue.

## Explicit observation radius

For each integer \(m\ge2\), integration by parts in the Fourier transform gives

$$
\mathcal T_F(v)\le A_m v^{1-m},
\qquad
A_m=\frac{\|F^{(m)}\|_{L^1}}{\pi(m-1)}.
\tag{21}
$$

Write \(M_f=\|f\|_\infty\). To make (18) at most a prescribed
\(0<\varepsilon_{\rm obs}<4DM_f^2\), it is enough to choose

$$
\begin{aligned}
u&=\sqrt2\,T
\sqrt{\log(4DM_f^2/\varepsilon_{\rm obs})},\\
v&=(16DM_fA_m/\varepsilon_{\rm obs})^{1/(m-1)},\\
R&\ge r_*+(u+v)/(2\sqrt2) .
\end{aligned}
\tag{22}
$$

Then \(\tau_R-u\ge v\), and the two terms in (18) are at most \(\varepsilon_{\rm obs}/2\) each. The elementary bound \(\operatorname{erfc}(x)\le e^{-x^2}\) was used for the second term.

For fixed band, frame and filter, an explicit asymptotically convergent choice is

$$
u=\sqrt{2p\log T}\,T,\qquad v=T,\qquad
R-r_*=\tfrac12T\sqrt{p\log T}+T/(2\sqrt2),\qquad p>0.
\tag{23}
$$

For \(T>1\), its error is at most
\(8DM_fA_mT^{1-m}+2DM_f^2T^{-p}\).
Thus the observation can be approximated with an explicit \(O(T\sqrt{\log T})\) comparison radius, without a physical resolvent or a rate of spectral dephasing.

The finite spectral sum still requires certified compact-domain spectral data and source overlaps. The formula does not assert that such a large physical calculation is practical on the available machine.

## Meaning of the certificate

If \(\operatorname{supp}f\) contains no physical point energy, (16) tends to zero. Equations (22)–(23) then imply that some finite \(T,R\), with sufficiently accurate compact spectral data, satisfies (7). Conversely, a point energy in \(I\) makes every valid upper certificate at least \(\kappa^2\). A purely continuous narrow spectral peak can delay a successful test, but cannot produce a false exclusion.

If \(I\) contains no point energy but the transition support of \(f\) contains another one, that atom can keep the chosen observation above the exclusion threshold. The actual point set is locally finite. Therefore a sequence of shrinking positive support neighborhoods of the fixed closed interval \(I\) eventually removes every such exterior atom. With the resulting filter, the finite test eventually succeeds. This is an eventual-detection statement with all displayed constants and numerical errors retained, not a supplied stopping time.

More generally, (6) gives upper bounds on total point multiplicity. Taking the smallest of finitely many valid bounds remains valid. A positive value is not a lower bound, and does not certify an eigenvalue. The matching lower bound would require an actual eigenvector construction or another certified point-spectrum argument.

Even the eventual count can be sharpened if desired. Let a known bound be \(N_{\rm p}(J)\le N_*\), choose the frame with \(\kappa^2>N_*/(N_*+1)\), and suppose that every point energy on which \(f\ne0\) lies in \(I\). If the true count is \(N\), contraction of \(S^*\) gives
\[
\lim_{T\to\infty}\mathcal W_T
=\sum_{E\in I}\operatorname{Tr}G_E^2\le N
<\kappa^2(N+1).
\]
The certified upper integers in (6) therefore eventually equal \(N\) as the observation and compact-data errors decrease. There is no finite stopping rule identifying that equality from a positive upper integer alone.

## Energy scale and remaining task

For a fixed capture accuracy, the polynomial moment bound makes the observation frame polynomial in the energy ceiling. In the notation of the input theorem,
\(\|\rho^2\psi\|^2\le C_n(1+M)^{k_n}\), \(k_n\ge4\).
Equations (11)–(12) permit

$$
R_0\le C_{n,\epsilon}(1+M)^{k_n/4},
\qquad
\Lambda\le C_{n,\epsilon}(1+M)^{k_n/4}.
\tag{24}
$$

The ambient Dirichlet kinetic count in dimension \(d_n=9(n^2-1)\) then gives

$$
D\le C_{n,\epsilon}(1+M)^{3d_nk_n/8}.
\tag{25}
$$

All fermion and physical gauge multiplicities are included. These are upper budgets, not evaluated dimensions. The sharper SU(2) moments can be used when the observed rank is two.

For a fixed-shape window \(f(\lambda)=f_*(\lambda/M)\), the derivative factor in (21) scales as \(M^{(1-m)/2}\). Thus a chosen polynomial observation time and accuracy require only a polynomial comparison radius. What is not supplied is a polynomial time at which the true correlation becomes small. The already identified uncontrolled compact averaging time has not been removed by changing the observable; it has been replaced here by a directly defined positive quantity whose sufficiently small finite value proves absence.

At any fixed rank, ruling out point spectrum in every sufficiently high band by this criterion would give a negative resolution of the original assertion. No such family of small values has been established. The new advance is a finite upper certificate covering all potential eigenvectors in one band and admitting an explicit physical finite-domain realization, without assuming the absence of the very atoms it tests.
