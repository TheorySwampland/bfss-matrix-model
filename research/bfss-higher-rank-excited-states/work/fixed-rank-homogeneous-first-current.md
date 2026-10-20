# Fixed-rank homogeneous first current

Date: 2026-10-20. Batch: 064. Status: an actual complete-child homogeneous charge-current identity and low-energy Hamiltonian-current estimate at every fixed rank, with a self-adjoint conjugate operator and the critical mixed source bound. Relative Dini regularity of the persistent child terms remains an additional requirement; no zero-uniform or inherited positive-threshold resolvent theorem is claimed. The [ENTRY](../ENTRY.md) was read in full. The new deduction awaits independent review.

The proof combines [arbitrary-form homogeneous extraction](fixed-rank-homogeneous-extraction.md), [recursive homogeneous generator](fixed-rank-recursive-homogeneous-generator.md), and [signed cutoff transport](fixed-rank-signed-cutoff-transport.md). The first two inputs do not prove the signed cancellation by themselves. The third uses a controlled physical partition, the exact normal-foot retraction on a compatible block base, and the finite recursive expansion stopped at complete terminal children.

## Result

Fix \(n<\infty\), one physical real supercharge \(Q=Q_n\), and

$$
H=H_n=Q^2,\qquad
\rho=\langle X\rangle,\qquad
\Pi=\Pi_0(H),\qquad P=1-\Pi .
\tag{1}
$$

Use the actual recursively projected generator

$$
\mathcal A_{\rm raw}
=\sum_aL_a^*a_aL_a,\qquad
a_a=a_{C_a}+\sum_{G\in\mathcal P_a}\mathcal A_{|G|}^0,
\qquad
\mathcal A_m^0=P_m\mathcal A_{m,\rm raw}P_m .
\tag{2}
$$

Every child operator in (2) is unfiltered and complete. The child compression removes only its zero eigenspace. The same holds for the parent compression \(P\); all positive parent atoms remain.

There is a bounded self-adjoint operator \(R_n\) on \(P\mathcal H\) such that the physical charge-current form satisfies

$$
\boxed{
\mathfrak c_Q(\mathcal A_{\rm raw})[u,v]
=\langle u,Qv\rangle+\langle Qu,R_nQv\rangle,
\qquad u,v\in D(Q)\cap P\mathcal H .
}
\tag{3}
$$

Fix a real \(F\in C_c^\infty(\mathbb R)\) equal to one on a neighborhood of zero, and let

$$
A=\overline{F(H)P\mathcal A_{\rm raw}PF(H)} .
\tag{4}
$$

This is the self-adjoint operator constructed in the generator note. It strongly reduces \(P\mathcal H\), annihilates \(\ker H\), and has \(D(\rho)\) as an operator core. The physical charge and Hamiltonian belong to \(C^1(A)\), and their bounded first commutators are

$$
\boxed{
\begin{aligned}
i[Q,A]&=F(H)\bigl(Q+QR_nQ\bigr)F(H),\\
B:=i[H,A]
&=F(H)\bigl(2H+HR_nQ+QR_nH\bigr)F(H).
\end{aligned}
}
\tag{5}
$$

All expressions are on the ground complement, extended by zero on the ground space. In particular,

$$
|B[u,v]|\le C_{n,F}\|H^{1/2}u\|\,\|H^{1/2}v\|.
\tag{6}
$$

If \(F=1\) on \([0,\delta]\), then

$$
\boxed{
\mathbf1_{(0,\delta]}(H)B\mathbf1_{(0,\delta]}(H)
\ge \left(2-2\|R_n\|\sqrt\delta\right)
H\mathbf1_{(0,\delta]}(H).
}
\tag{7}
$$

Thus a sufficiently small fixed \(\delta=\delta_n>0\) gives a positive current proportional to the actual energy. The coefficient vanishes with energy at zero; (7) is not a strictly positive constant there.

The generator also satisfies the actual mixed homogeneous bounds

$$
\boxed{
\rho^{-1}AH^{-1/2}P\in\mathcal B,\qquad
PH^{-1/2}A\rho^{-1}\in\mathcal B,
\qquad
\langle A\rangle^\sigma\rho^{-\sigma}\in\mathcal B
\quad(0\le\sigma\le1).
}
\tag{8}
$$

Inverse powers denote bounded extensions on the homogeneous energy space. No positive spectral gap is assumed in obtaining them.

## Complete model current

Induct over the finite matrix rank. A singleton has zero internal charge and generator. Suppose (3) holds for every proper child. Compressing a child by its actual ground complement gives the same identity on its whole Hilbert space, because its charge annihilates the ground space. The corresponding child remainder obeys

$$
|\mathfrak r_m[x,y]|
\le C_m\|Q_mx\|\,\|Q_my\|.
\tag{9}
$$

For a complete channel model
\(S_a=\sum_GQ_G+q_{C_a}\), with the graded tensor convention, generators on different factors commute with the other charges. The center dilation has its exact free charge current. Hence

$$
\mathfrak c_{S_a}(a_a)[x,y]
=\langle x,S_ay\rangle+\sum_{G\in\mathcal P_a}\mathfrak r_G[x,y],
\qquad
\left|\sum_G\mathfrak r_G[x,y]\right|
\le C_n\|S_ax\|\,\|S_ay\|.
\tag{10}
$$

The final inequality follows from
\(\sum_G\|Q_Gx\|^2+\|q_{C_a}x\|^2=\|S_ax\|^2\).
It retains the complete child continuum and every positive child atom. It does not replace a child by its ground channel.

This is the noncompact child contribution missing from a purely macro-center plateau current. It is not obtained by adding an ordinary coordinate dilation to an interacting child. Such a dilation would have Hamiltonian current \(2T-4U-Y\), which supplies no positive child-energy estimate. The operator in (2) is instead built from the actual recursive channel projections and their complete child generators.

## Physical assembly

For an arbitrary physical form vector, the exact extraction equation is

$$
S_aL_av=L_aQv+F_a^{\rm b}v+N_av,\qquad
F_a^{\rm b}v=-\Delta_af_a-U_ag_a,\qquad
N_av=J_a^*[Q,\tau_a]v .
\tag{11}
$$

The homogeneous extraction theorem controls \(S_aL_a\), \(r_a^{-1}L_a\), \(r_a^{3/2}F_a^{\rm b}\), the actual fast complement, and \(N_a\) without an extra radius. The generator theorem supplies \(r_a^{-1}a_aL_a\). Thus all bulk terms in the exact charge-current comparison are bounded by \(C\|Qu\|\|Qv\|\), and their tail beyond radius \(R\) is \(O(R^{-1/2})\) in that norm.

The leading principal sum contains an omitted-mass term:

$$
\sum_a\langle L_au,L_aQv\rangle
=\langle u,Qv\rangle-\langle\mathcal Mu,\mathcal MQv\rangle,
\qquad
\mathcal M=(1-\mathcal L^*\mathcal L)^{1/2}.
\tag{12}
$$

Here \(\|\mathcal Mu\|\le C\|Qu\|\), while
\(\|\mathcal MQv\|\le\|Qv\|\) uses only contraction. Therefore (12) has the required charge-form bound without assuming \(v\in D(H)\).

The ordinary terms must retain their signs. The signed-transport note proves the following three facts for the chosen physical cover.

* Its scalar squared partition is formed from a controlled homogeneous shape vector and separate cosine/sine fast splits. The fast derivative lies outside the entire extracting fast support. On a common fine base, all critical shape coefficients depend only on the complete fine-center coordinates.
* The actual \(Y\)-dependent retained cutoff symbol equals the common center symbol plus \(O(R^{-5/2})\). Complementary cutoff columns have the corresponding homogeneous bulk bound. The exact principal scalar identity \(\sum_j\theta_j[S,\theta_j]=0\) is used before taking norms.
* In a compatible refinement, the raw generator expansion is stopped at each terminal fine child. The whole terminal generator remains. All intervening child scales are comparable to \(R\), and their center dilations add by the orthogonal Jacobi identity. The squared shape weights then regroup to the common complete model generator. An asymmetric comparison of the actual fast contractions differentiates only the known section; its error is \(O(R^{-1/2})\|Qu\|\|Qv\|\). Ground-correction tails contribute \(O(R^{1-s})\) for any fixed \(1<s<5/2\).

Consequently the newly assembled ordinary and refinement remainder has exterior norm

$$
|\mathfrak r_{\rm ord,>R}[u,v]|
\le C_{n,s}R^{-\sigma}\|Qu\|\,\|Qv\|,
\qquad
\sigma=\min(1/2,s-1)>0.
\tag{13}
$$

Persistent whole-child remainders from (10) are retained separately. Formula (13) is not a tail estimate for their sum as the complete parent radius tends to infinity.

Combine (10)–(13), the homogeneous bulk estimate, and the compact inner contribution controlled by Hardy and local charge regularity. The actual charge-current remainder is bounded by \(C_n\|Qu\|\|Qv\|\). Since \(Q\) has dense range on \(P\mathcal H\), the bounded form has the representation \(\langle Qu,R_nQv\rangle\). Hermitian symmetry gives \(R_n=R_n^*\). This proves (3) and closes the finite-rank induction.

## Operator and source consequence

The weighted generator theorem already realizes (4) self-adjointly on the physical operator core. Insert the fixed energy filters into (3). Both \(QF(H)\) and \(HF(H)\) are bounded. The weak charge-resolvent identity on \(D(\rho)\), followed by the charge-square identity, therefore gives the actual \(C^1(A)\) statements and (5). No second commutator is used in this step.

On the band in (7),

$$
\left|
\langle u,(HR_nQ+QR_nH)u\rangle
\right|
\le2\|R_n\|\|Hu\|\,\|Qu\|
\le2\|R_n\|\sqrt\delta\,\|Qu\|^2.
\tag{14}
$$

This proves the stated positivity. The global relative bound (6) and bounded spectral regularization give a locally bounded strongly continuous group on the homogeneous energy space:

$$
\|H^{1/2}e^{itA}u\|
\le C_T\|H^{1/2}u\|,
\qquad |t|\le T,\qquad u\in P D(H^{1/2}).
\tag{15}
$$

The dual group acts on its dual space. Equation (15) is energy-space invariance, not relative Dini continuity of the current.

The mixed bound (8) combines with the already proved all-rank Hardy estimate to give

$$
H^{-1/2}P\rho^{-1}\in\mathcal B,\qquad
H^{-1/2}P\rho^{-s}\in\mathcal K\quad(s>1).
\tag{16}
$$

Moreover \(P\rho^{-1}\mathcal H\subset D(A)\), since
\(\rho P\rho^{-1}=1-\rho\Pi\rho^{-1}\) is bounded by the first ground moment. Thus the critical source and mixed source hypotheses of the [relative zero criterion](relative-mourre-zero-criterion.md) are now actual all-rank statements. Its remaining current hypothesis is the relative modulus discussed below.

As a separate immediate consequence, there are no positive eigenvalues in a sufficiently small interval \((0,\delta_n]\). Indeed an eigenvector has its established first spatial moment and belongs to \(D(A)\); the virial identity and (7) force its energy to vanish. This supplies a current proof of a small positive point-spectrum gap. It does not determine the size of that gap or exclude positive eigenvalues above it.

## Persistent child term and radius cutoff

An extra compactness step from the rank-three proof cannot be repeated with a whole higher-rank child radius without checking its persistent channels. The obstruction is already exact in a complete product model.

Let \(h\ge0\) be a physical child Hamiltonian, \(k\) a ground-compressed child current remainder, and

$$
K=h+T_y,\qquad \Sigma=K^{1/2},\qquad
C=f(K)(k\otimes1)f(K),
\tag{17}
$$

where \(f\) is a fixed smooth compact energy filter. Suppose the bounded relative fiber
\[
C_\lambda^{\rm rel}
=(h+\lambda)^{-1/2}f(h+\lambda)k f(h+\lambda)(h+\lambda)^{-1/2}
\]
is nonzero for some \(\lambda>0\), with the usual continuous dependence near that fiber. The relative product operator \(\Sigma^{-1}C\Sigma^{-1}\) is translation invariant in \(y\) and nonzero. It is therefore not compact.

More explicitly, choose a child test vector with a nonzero fiber quadratic form and outer packets of width \(R^{1/2}\), center \(Re\), and fixed momentum \(|p_y|^2/2=\lambda\). Normalize in the model energy norm. For their resulting unit vectors \(v_R\),

$$
v_R\rightharpoonup0,\qquad
\langle v_R,\Sigma^{-1}C\Sigma^{-1}v_R\rangle\longrightarrow c\ne0.
\tag{18}
$$

For any fixed \(L\), a bounded two-sided spatial cutoff \(D_L\) with compact total input and output support sends \(\Sigma^{-1}v_R\) to zero as \(R\to\infty\). The same is true after adding finite-rank ground corrections with localized factors. Consequently,

$$
\liminf_{L\to\infty}
\left\|\Sigma^{-1}(C-D_LCD_L)\Sigma^{-1}\right\|
\ge |c|>0.
\tag{19}
$$

Thus total-radius compact truncation is not a valid general approximation of a persistent product current. The condition that the displayed fiber be nonzero is explicit; no nonvanishing at every arbitrarily small energy is asserted here.

The appropriate alternative is to localize only the internal support of the current remainder, retaining identity operators on its complete outer and unchanged-child spectators. At the next recursive level this becomes localization of the terminal current kernels of a finite cluster tree. Such approximants need not be compact in the parent Hilbert space. Their domains, relative tails, and generator comparison must be proved in that tensor form.

The signed form comparison used in (13) does not already supply the stronger operator estimate
\[
Q^{-1}(AT-Ta_{\rm model})S
\]
on arbitrary complete model vectors. A possible refinement is to prove it only on the images of the localized current kernels. Either version still requires an actual proof before relative current regularity can be inferred.

## Remaining relative regularity

Choose a smooth \(\chi\) supported in the positive-current range and equal to one near zero. Set \(N=\chi(H)B\chi(H)\). The missing condition for the critical zero criterion is a finite relative Dini modulus, for example a bound

$$
\left\|
H^{-1/2}P\bigl(e^{itA}Ne^{-itA}-N\bigr)PH^{-1/2}
\right\|
\le C|t|^\gamma,\qquad \gamma>0.
\tag{20}
$$

The new decaying terms admit a power-tail and polynomial local-kernel argument. Truncate their original physical pairings in both slots at total radius \(R\), before the fixed energy filters. The actual bulk, omitted-mass and signed-source estimates give a relative error \(O(R^{-\sigma})\), after decreasing \(\sigma>0\) if necessary. The finite recursive kernel expansion has fixed differential order and polynomial local coefficient bounds. Hardy controls the local mass of \(F(H)PH^{-1/2}\), while \(H^kF(H)PH^{-1/2}\) is bounded for every integer \(k\ge1\). Local ellipticity therefore controls every required finite derivative of the compact-input kernel by a power of \(R\). The ground factors have the same local polynomial derivative bounds by their physical equation and local ellipticity.

If \(E_R\) denotes such a filtered compact-input and compact-output approximant, this proves
\(\|\rho E_RPH^{-1/2}\|+\|\rho E_R^*PH^{-1/2}\|\le CR^M\).
The mixed bound (8) then gives
\(\|H^{-1/2}P[A,E_R]PH^{-1/2}\|\le CR^M\).
Integrating under the homogeneous group (15) and optimizing
\(R^{-\sigma}+|t|R^M\) gives a positive relative Hölder exponent for these decaying terms. The radius truncation is made in their original pairings, not by commuting a scalar cutoff through \(\mathcal M\) or through a spectral filter.

Persistent child terms cannot use that compact-total-radius argument because of (19). Their complete spectator factors and their own relative model orbits must remain in the proof.

Choosing \(H\) itself as an auxiliary damping term does not remove this issue merely from smallness of the first-current error. The obstruction to that particular estimate is visible even in the simpler abstract situation where \(B=2H+E\) globally. Put
\(G_\varepsilon=(H-z-i\varepsilon H)^{-1}\). Then

$$
\frac{dG_\varepsilon}{d\varepsilon}
=\frac{i}{2}G_\varepsilon B G_\varepsilon
-\frac{i}{2}G_\varepsilon E G_\varepsilon .
\tag{21}
$$

The first term can be expressed through \([A,G_\varepsilon]\). If only
\(|E[u,v]|\le\kappa\|H^{1/2}u\|\|H^{1/2}v\|\) is known, the imaginary-part estimate gives, in the upper half-plane,

$$
\left|\langle w,G_\varepsilon E G_\varepsilon w\rangle\right|
\le\frac{\kappa}{\varepsilon}
\left|\langle w,G_\varepsilon w\rangle\right|.
\tag{22}
$$

The factor \(\kappa=O(\sqrt\delta)\) is small but independent of \(\varepsilon\). Its \(1/\varepsilon\) coefficient is not integrable at zero and supplies at best a power loss by Gronwall. This calculation identifies why that direct damping argument is incomplete; it is not an impossibility theorem for every different damping construction.

The actual result of this batch is therefore the noncompact complete-child first current (3)–(7), its self-adjoint realization and homogeneous source control. Relative Dini regularity of the persistent recursive child lifts remains the boundary between these results and an all-rank zero-uniform LAP. Positive inherited thresholds would require a further threshold-centered argument and are not included.
