# A recursive global exterior onset

## Result

The fiftieth batch closes the angular gluing step left open in [Quantitative local radius selection](binary-radius-selection.md). It gives a global exterior estimate with a radius defined recursively by finite-dimensional chart geometry and oscillator constants. It does not give their natural-rank growth.

Fix one unit charge spinor, used consistently at every rank and in every chart. There are constants $K_N\ge1$, determined by the finite geometric construction below, for which the radii

$$
R_2=K_2,\qquad
R_N=K_N\max\left(1,\max_{2\le m<N}R_m\right)
\tag{1}
$$

satisfy

$$
\boxed{
\|rQ_{N,1}\psi\|\ge2\|\psi\|,
\qquad
\operatorname{supp}\psi\subset\{r>R_N\}.
}
\tag{2}
$$

The vector is any compactly supported physical graph-domain vector. No rotation invariance, child kernel projection, ground-state moment, child weighted gap or new compactness threshold occurs in the induction. Since $K_N\ge1$, one may in particular use $R_N=\prod_{j=2}^N K_j$.

The constants $K_N$ are specified by a finite sequence of tube, atlas and oscillator bounds at rank $N$, followed by explicit scalar inequalities. They are independent of the child radii appearing on the right of (1). The resulting bound is quantitative in those finite geometric data; this note does not evaluate them as a simple power or exponential in $N$. Thus (1) is a genuine global onset recurrence, but is not an $O(N^{5/6})$ upper bound.

Two different operations are essential. A fixed partition's separating-axis atlas is glued by cancellation of its charge current. Transitions between different partitions use logarithmic collars whose IMS loss is absorbed using the already established child exterior estimate. The same selected charge is kept throughout.

## Fixed partition gluing

Write $Q_\tau=Q_{\rm kin}+\tau Q_{\rm pot}$ in the source convention, with $\tau\ge1$. Fix a proper partition $C$, compact center sets $K\Subset K'$ away from collisions, and a fixed broader tube. All constants in this section depend on that finite geometry. They are uniform as the internal thickness $\epsilon$ is reduced.

The canonical physical slow charge is

$$
Q_s=Q_C+\sum_\alpha Q_{n_\alpha,\tau},
\qquad r_C=|c|.
\tag{3}
$$

Scalar blocks contribute no internal charge. The preceding batch proved, for arbitrary physical internal states,

$$
\|r_CQ_s f\|\ge c_*\|f\|,
\qquad c_*=\sqrt{45/8}.
\tag{4}
$$

Choose finitely many separating-axis charts over $K'$. Their local leading lifts are denoted $J_{\tau,e}$. The local projection estimate and its slow graph bound remain

$$
\|(1-P_e)u\|\le C_K\tau^{-1/4}
(\|Q_\tau u\|+\|u\|),\qquad
\|Q_sJ_{\tau,e}^*u\|\le C_K(\|Q_\tau u\|+\|u\|).
\tag{5}
$$

These are statements about the whole fast complement and the ordinary physical slow space.

On an overlap, the exact gauge slice changes have

$$
b'=b+O(\tau^{-1}|t|^2),\qquad
t'=L_b t+O(\tau^{-1/2}|t|^2).
\tag{6}
$$

The normalized fast sections agree at scalar blocks. Away from scalar blocks their smooth discrepancy is retained; it is not declared to vanish. In particular, the gauge rotation acting on the slow $\tau[b,b]$ multiplier can contribute to the frozen normal charge. Smoothness on the fixed tube bounds this off-center effect by $C_K\epsilon$.

Gaussian moments, (6), and the ordinary slow square estimate

$$
\tau^{-1/2}\|p_bf\|
\le C_K\left(\tau^{-1/2}\|Q_sf\|
+\sqrt\epsilon\|f\|\right)
\tag{7}
$$

give the overlap bound, with the natural chart transports,

$$
\|(J_{\tau,e}-J_{\tau,f})u\|
\le C_K\left[
(\epsilon+\tau^{-1/2})\|u\|
+\tau^{-1}\|Q_su\|\right].
\tag{8}
$$

The same estimate holds for the corresponding adjoint compositions on slow graph vectors. To see the derivative term, the slow-coordinate displacement in (6) is $O(\tau^{-1}|t|^2)$; after Gaussian integration it costs $C_K\tau^{-1}\|p_bu\|$. Equation (7) gives the stated orders. A fixed physical fast cutoff contributes Gaussian tails. All operations are first justified on compact smooth slow vectors and then extended in the graph norm.

Let $\lambda_e(c)$ be a nonnegative center partition with sum one. Use the actual ambient partition

$$
\Lambda_e(X)=
\frac{\lambda_e(c_e(X))}{\sum_f\lambda_f(c_f(X))},
\qquad
J_\tau u=\sum_e\Lambda_eJ_{\tau,e}u.
\tag{9}
$$

The denominator is bounded away from zero on a fixed smaller tube. Center coordinates on two slices differ by $O(|z|^2)$, so on each fast fiber

$$
\Lambda_e=\lambda_e(c)+O(|z|^2).
\tag{10}
$$

Pointwise convexity in (9), followed by Gaussian integration, gives

$$
\|J_\tau u\|\le(1+C_K\tau^{-1/2})\|u\|,
\qquad
\|r^{-1}J_\tau u\|
\le(1+C_K\tau^{-1/2})\|r_C^{-1}u\|.
\tag{11}
$$

The second estimate uses $r\ge r_C$ in each exact axis slice. These norm bounds need no slow derivative.

The crucial partition term is first order:

$$
\sum_e[Q_\tau,\Lambda_e]=0.
\tag{12}
$$

Thus its contribution can be written using differences of lifts on overlaps, and (8) controls it. No standalone $\sum|\nabla\Lambda_e|^2$ loss enters this comparison.

For an actual physical vector $\psi$ in the thin tube over $K$, set

$$
\eta=J_\tau^*\psi,\qquad G=\|Q_\tau\psi\|+\|\psi\|.
\tag{13}
$$

The local slow graph bounds applied to $\Lambda_e\psi$, and the bounded atlas derivatives, imply

$$
\|Q_s\eta\|\le C_KG,
\qquad
\|\psi-J_\tau\eta\|\le C_K(\epsilon+\tau^{-1/4})G.
\tag{14}
$$

For the second estimate, insert each local fast projection and use (8) on its coefficient, whose graph norm is bounded by (5).

The same assembly of the local projected equations gives, for a slow graph test $\zeta$ in the broader tube,

$$
\begin{aligned}
\big|\langle\eta,Q_s\zeta\rangle
-\langle Q_\tau\psi,J_\tau\zeta\rangle\big|
\le C_KG\big[&
(\epsilon+\tau^{-1/4})\|\zeta\|\\
&+\tau^{-3/4}\|Q_s\zeta\|\big].
\end{aligned}
\tag{15}
$$

Here the fast-odd derivative row has zero diagonal compression, exactly as in the preceding batch. Its complementary row contains the $O(\tau^{-1/4}G)$ error from (5). Terms generated by (12) contain the overlap difference (8); its $\tau^{-1}$ graph term is smaller than the graph term displayed in (15). This keeps all slow derivatives in a controlled graph norm and does not estimate $p_b(1-P_e)\psi$ strongly.

Apply the adjoint inverse of $S=r_CQ_s$ from (4). There is $g$ with $S^*g=\eta$ and $\|g\|\le c_*^{-1}\|\eta\|$. Cutting $r_Cg$ off inside $K'$ and the broader internal tube gives a test with

$$
\langle\eta,Q_s\zeta\rangle=\|\eta\|^2,\qquad
\|\zeta/r_C\|\le c_*^{-1}\|\eta\|,
\qquad
\|Q_s\zeta\|\le C_K(1+\epsilon^{-1})\|\eta\|.
\tag{16}
$$

Equations (11), (14) and (15) therefore prove the fixed-partition estimate on the whole separated center region:

$$
\boxed{
\|rQ_\tau\psi\|\ge
\left[c_*-C_K\left(
\epsilon+\tau^{-1/4}+\epsilon^{-1}\tau^{-3/4}
\right)\right]\|\psi\|.
}
\tag{17}
$$

In particular, choosing the thickness first and then a finite explicit onset makes its coefficient at least $9/4$. For $\delta_*=c_*-9/4$, sufficient choices are

$$
\epsilon\le\frac{\delta_*}{3C_K},\qquad
\tau\ge
\max\left\{
1,\left(\frac{3C_K}{\delta_*}\right)^4,
\left(\frac{3C_K}{\epsilon\delta_*}\right)^{4/3}
\right\}.
\tag{18}
$$

## Forced internal Hardy estimate

Suppose the induction hypothesis at a proper block gives

$$
\|wQ_{n,\tau}f\|\ge c\|f\|,
\qquad \operatorname{supp}f\subset\{w>r_0\},
\qquad r_0=R_n\tau^{-1/3},
\tag{19}
$$

where $w$ denotes that block's radius and $c>1/\sqrt2$. The induction below uses $c=2$.

For arbitrary physical $f$, including spectator variables, and $\rho\ge4r_0$, one has

$$
\boxed{
\left\|\mathbf1_{\{w\ge\rho\}}\frac f w\right\|
\le
\frac{\|Q_{n,\tau}f\|+C r_0\rho^{-2}\|f\|}
{c-1/\sqrt2}.
}
\tag{20}
$$

This does not require that $f$ itself be exterior. Let $\zeta_0$ vanish on $w\le r_0$, equal one on $w\ge2r_0$, and satisfy $|\zeta_0'|\le C/r_0$. Put

$$
\chi_\rho(w)=\min\{(w/\rho)^2,1\},
\qquad g=\zeta_0\chi_\rho f/w.
\tag{21}
$$

Almost everywhere,

$$
|\chi_\rho'-\chi_\rho/w|=\chi_\rho/w.
\tag{22}
$$

Apply (19) to $g$, use the actual commutator norm $|\nabla f|/\sqrt2$, and absorb the term in (22). The derivative of $\zeta_0$ contributes at most $Cr_0\rho^{-2}\|f\|$. This proves (20). Compact approximation and integration over spectators give the stated domain scope.

For the aggregate internal radius $|w|^2=\sum_\alpha|w_\alpha|^2$, let

$$
R_* =\max\left(1,\max_{2\le n<N}R_n\right).
\tag{23}
$$

If $|w|\ge\rho$, at least one nontrivial block has $|w_\alpha|\ge\rho/\sqrt N$. Applying (20) to each such block and using the exact unweighted slow square gives

$$
\int_{|w|\ge\rho}\frac{|\eta|^2}{|w|^2}
\le C_N\left[
\|Q_s\eta\|^2+
R_*^2\tau^{-2/3}\rho^{-4}\|\eta\|^2
\right],
\tag{24}
$$

once $\rho\ge C_N R_*\tau^{-1/3}$. If every block is scalar, the left side is zero. All factors in (24) are actual canonical internal charges; their Gauss laws follow from the even neutral fast section.

## Quantitative commuting geometry

The final complement of the tube construction will be controlled by the bosonic potential. An elementary bound suffices:

$$
\boxed{
\operatorname{dist}(X,\mathcal C_N)^4
\le C_9N^6 V(X),
}
\tag{25}
$$

where $\mathcal C_N$ is the commuting locus and $C_9$ is an absolute constant depending only on the nine spatial matrices.

Here is a constructive proof. Set $e=\max_{i,j}\|[X_i,X_j]\|_{\rm HS}$. If $e=0$ there is nothing to do. At the first step diagonalize $X_1$, cluster adjacent eigenvalues whose gaps are at most $\sqrt e$, replace $X_1$ by its average in each cluster, and block-diagonalize all remaining matrices along these clusters. The first replacement costs at most $N^{3/2}\sqrt e$ in Hilbert--Schmidt norm. Every removed off-block part has norm at most $\sqrt e$, since its entries are controlled by $[X_1,X_j]$ divided by a gap at least $\sqrt e$.

If $\mathbb E$ is this block-diagonal conditional expectation, then

$$
\mathbb E[X_i,X_j]-[\mathbb EX_i,\mathbb EX_j]
=\mathbb E[X_i-\mathbb EX_i,X_j-\mathbb EX_j].
\tag{26}
$$

The new commutator norms are consequently at most $3e$. Repeat inside the current blocks, with thresholds $\sqrt{3e},\sqrt{3^2e},\ldots$. Matrices already replaced are scalar on the current blocks and remain unchanged. After eight steps the remaining ninth matrix commutes with all of them. The sum of the errors is at most $C N^{3/2}\sqrt e$. Cluster averages and conditional expectations preserve the traces. Since $e^2\le C V(X)$ in the fixed potential convention, this proves (25).

For $1\le k\le N$, let $\mathcal C_{\le k}$ be the closed cone of commuting traceless configurations with at most $k$ distinct joint centers, and set

$$
d_k(X)=\operatorname{dist}(X,\mathcal C_{\le k}).
\tag{27}
$$

These are gauge-invariant Lipschitz functions, with $|\nabla d_k|\le1$ almost everywhere. Also $\mathcal C_{\le1}=\{0\}$ and $\mathcal C_{\le N}=\mathcal C_N$.

Away from $\mathcal C_{\le k-1}$, the exact $k$-center stratum is a finite union of smooth orbit-type bundles, indexed by the finitely many block multiplicities. Its compact portions have finite tubular atlases. This geometry has a concrete gap parameter: merging two centers changes the trace norm by

$$
\sqrt{\frac{n_\alpha n_\beta}{n_\alpha+n_\beta}}
\,|c_\alpha-c_\beta|.
\tag{28}
$$

Thus distance at least $\delta$ from the lower stratum forces every center gap to be at least $\delta/\sqrt N$. Separating-axis charts and their inverse-function bounds therefore give finite tube radii and derivative constants from this fixed gap. No quantum compactness or child spectral information enters these geometric choices.

These constants can be bounded by finite calculations at a prescribed rank and gap. The spectral slice maps use finite matrices and inverses with a prescribed smallest singular value. Their required derivatives, the density derivatives, and the finitely many Gaussian row moments are bounded from those matrices and the oscillator gap. If a certified tube radius is needed without a closed formula, the commuting strata, orbit variables, compact gap restrictions and nearest-point conditions are finite real algebraic data; a positive rational radius and derivative bounds can be certified by elimination on these data, or by a finite atlas with explicit inverse-function bounds. This is a way to determine the geometric inputs, not a new assertion that some quantum sequence eventually converges. No such finite computation has been carried out numerically in this batch.

In each sufficiently small such tube, the exact axis coordinates obey

$$
c_K\sqrt{|w|^2+|z|^2}
\le d_k(X)\le C_K\sqrt{|w|^2+|z|^2}.
\tag{29}
$$

This follows from the normal coordinates to the smooth stratum and the invertible linear change to the exact spectral slice. It holds uniformly on the chosen compact atlas.

## Hierarchical collar

Fix once and for all

$$
A=2,\qquad a=e^{-A},\qquad b=e^A,
\tag{30}
$$

and first consider $\psi$ supported in $a\le r\le b$. The following geometric choices are made in increasing order $k=2,\ldots,N$ and before the coupling is chosen.

Start with $\rho_1=a/2$. Given $\rho_{k-1}$, use the compact portion of the exact $k$-center stratum with

$$
a/2\le r\le2b,
\qquad d_{k-1}\ge\rho_{k-1}/2.
\tag{31}
$$

Choose a finite tubular atlas there. Choose $\epsilon_k>0$ smaller than $a/16$, $\rho_{k-1}/16$, one eighth of its valid tube radius, and the thickness needed in (18). The latter choice ensures that all final proper pieces have coefficient $9/4$ at a finite local onset. Choose a cutoff $\kappa_k$ equal to one on $d_k\le\epsilon_k$, zero on $d_k\ge2\epsilon_k$, and put

$$
B_k=\frac{b^2}{2}\|\nabla\kappa_k\|_\infty^2.
\tag{32}
$$

The constants $C_k,G_k$ in the collar estimate below are now fixed by this atlas and $\epsilon_k$. They do not depend on the yet unchosen $L_k$ or $\rho_k$. With $m=N-1$, choose

$$
L_k\ge1,\qquad
L_k^2\ge64m^2 C_k(1+B_k),
\qquad
\rho_k=\epsilon_ke^{-L_k}.
\tag{33}
$$

This order of choices is important: $\rho_k$ can be very small, but there is no circular dependence of $C_k$ on its own collar length.

Let $\theta_k(d)$ be zero for $d\le\rho_k$, equal $\pi/2$ for $d\ge\epsilon_k$, and a fixed smooth function of $\log(d/\rho_k)/L_k$ in between. Then

$$
|\nabla\theta_k(d_k)|\le\frac{C}{L_kd_k}.
\tag{34}
$$

Define the prefixes and terminal factors by

$$
P_2=1,\qquad
\chi_k=P_k\cos\theta_k(d_k),\qquad
P_{k+1}=P_k\sin\theta_k(d_k),
\qquad
\chi_{\rm bad}=P_{N+1}.
\tag{35}
$$

They form an actual ambient quadratic partition:

$$
\sum_{k=2}^N\chi_k^2+\chi_{\rm bad}^2=1.
\tag{36}
$$

On the support of $P_k$, $d_{k-1}\ge\rho_{k-1}$. If also $d_k\le2\epsilon_k$, its nearest point in $\mathcal C_{\le k}$ is therefore an exact $k$-center point in the interior of (31), and lies in the chosen tube. This proves that every proper terminal piece in (35) is in its required stratum bundle. The final bad piece has $d_N\ge\rho_N$.

The exact derivative identity for (35) is

$$
\sum_{k=2}^N|\nabla\chi_k|^2+|\nabla\chi_{\rm bad}|^2
=\sum_{k=2}^N P_k^2|\nabla\theta_k|^2.
\tag{37}
$$

It follows by successively applying $|\nabla(P\cos\theta)|^2+|\nabla(P\sin\theta)|^2=|\nabla P|^2+P^2|\nabla\theta|^2$.

## Collar loss

Write

$$
E=\|rQ_\tau\psi\|^2,\qquad M=\|\psi\|^2,
\qquad
D_k=\frac12\int r^2P_k^2|\nabla\theta_k|^2|\psi|^2,
\qquad D=\sum_kD_k.
\tag{38}
$$

Set $\xi_k=P_k\psi$ and $\phi_k=\kappa_k\xi_k$. Since $\kappa_k=1$ on the support of $\nabla\theta_k$, the collar observation can be estimated on $\phi_k$.

For this upper bound use individual axis charts and an ordinary quadratic atlas partition. This choice is deliberate: their local fast capture error in (5) is $O(\tau^{-1/4})$, without an $O(\epsilon_k)$ overlap error that would be amplified by $\rho_k^{-1}$. The fixed atlas IMS cost is harmless here because it is multiplied by $L_k^{-2}$.

In one such chart write $u=J_e\eta+q$. On $d_k\ge\rho_k$, (29) splits the projected observation into $|w|\ge c_K\rho_k$ and a fast tail with $|z|\ge c_K\rho_k$. Equation (24) controls the first part. Gaussian moments control the second, while (5) bounds the complementary observation by $\rho_k^{-2}\|q\|^2$. The local slow graph estimate in (5) then yields, after summing the fixed atlas,

$$
\begin{aligned}
D_k\le\frac{C_k}{L_k^2}\big[1
&+\tau^{-1/2}\rho_k^{-2}
+\tau^{-1}\rho_k^{-4}\\
&+R_*^2\tau^{-2/3}\rho_k^{-4}\big]
\left(E[\phi_k]+M\right).
\end{aligned}
\tag{39}
$$

For clarity, the three small terms respectively come from the full fast complement, a Gaussian coordinate moment, and the forced child Hardy remainder. The fixed lower radius $a$ converts an unweighted chart charge norm to $E[\phi_k]$. No child ground state is used.

After enlarging the already fixed $C_k,G_k$, the sufficient threshold

$$
\tau\ge G_k R_*^3\rho_k^{-6}
\tag{40}
$$

makes the bracket bounded and satisfies the child threshold in (24). Absorbing that bound into $C_k$ gives

$$
D_k\le a_k\left(E[\phi_k]+M\right),
\qquad a_k=\frac{C_k}{L_k^2}.
\tag{41}
$$

All constants in (39)–(41) were fixed before $L_k$. In particular, no derivative of a cutoff at $\rho_k$ is hidden in $C_k$.

The prefix algebra supplies the remaining control. The product formula for $P_k$ gives

$$
\frac12\int r^2|\nabla P_k|^2|\psi|^2\le mD.
\tag{42}
$$

The charge Leibniz rule and (32) therefore imply

$$
E[\xi_k]\le2E+2mD,
\qquad
E[\phi_k]\le4E+4mD+2B_kM.
\tag{43}
$$

By (33),

$$
\sum_ka_k\le\frac1{64m},\qquad
\sum_ka_k(2B_k+1)\le\frac1{32m}.
\tag{44}
$$

Sum (41), insert (43), and absorb its $D$ term. This proves the global collar estimate

$$
\boxed{\ D\le\frac{E}{15m}+\frac{M}{30m}
\le\frac E{15}+\frac M{30}.\ }
\tag{45}
$$

This is the step that removes the cross-partition angular IMS deficit.

## Annular estimate and recurrence

For every proper terminal piece, the fixed-partition estimate (17) and the choices above give

$$
E[\chi_k\psi]\ge\frac{81}{16}\|\chi_k\psi\|^2
\tag{46}
$$

once $\tau$ exceeds its fixed local onset.

On the bad piece, (25) gives $V\ge\nu_N\rho_N^4$, with $\nu_N=(C_9N^6)^{-1}$. The actual physical square and fermion bound $F\ge-\kappa_Nr$ give

$$
E[\chi_{\rm bad}\psi]
\ge a^2\left(\tau^2\nu_N\rho_N^4-\tau\kappa_Nb\right)
\|\chi_{\rm bad}\psi\|^2.
\tag{47}
$$

A threshold $\tau\ge C_N\rho_N^{-4}$, with $C_N$ determined by the displayed coefficients, makes (47) at least $81/16$ times the norm. The physical cutoffs preserve the Gauss law; the square identity is applied on that space.

The exact weighted IMS identity, (36), (37), and (46)–(47) now give

$$
E+D\ge\frac{81}{16}M.
\tag{48}
$$

Combining (45) and (48) yields the useful strict margin

$$
\boxed{\ E\ge\frac{1207}{256}M.\ }
\tag{49}
$$

Let $G_N\ge1$ be the maximum of the finitely many local onsets from (18), the coefficients $G_k\rho_k^{-6}$ in (40), and the bad-region threshold in (47). Every one of these quantities depends only on the rank-$N$ finite geometry and oscillator data chosen above. Then

$$
T_N=G_N R_*^3
\tag{50}
$$

is a sufficient coupling onset for the annular estimate (49).

It remains to pass from the fixed annulus to the whole exterior. On the logarithmic radial axis use the usual adjacent cosine-sine partition with spacing $A=2$ and support width $2A$. It obeys

$$
\sum_j\rho_j(r)^2=1,\qquad
\sum_j|r\rho_j'(r)|^2=\frac{\pi^2}{4A^2}
\quad\text{almost everywhere}.
\tag{51}
$$

The Lipschitz version suffices for the charge form; smooth approximations give the same bound with an arbitrarily small enlargement. Each annular piece is unitarily rescaled to (30). For its radial center $R$, the rescaled coupling is $\tau=R^3$, and $rQ_{N,1}$ becomes $rQ_\tau$.

If the original vector is supported in

$$
r>e^A T_N^{1/3},
\tag{52}
$$

every nonzero annular piece has $R^3\ge T_N$. Apply (49) to all pieces and subtract the radial IMS cost in (51). The result is

$$
\|rQ_{N,1}\psi\|^2
\ge\left(\frac{1207}{256}-\frac{\pi^2}{32}\right)\|\psi\|^2
>4\|\psi\|^2.
\tag{53}
$$

Thus (2) follows with

$$
\boxed{
K_N=e^2G_N^{1/3},\qquad
R_N=K_NR_*.
}
\tag{54}
$$

At $N=2$ every proper block is scalar, so (24) has no internal contribution and the proof starts with $R_*=1$. At larger ranks (19) uses only the already proved smaller-rank version of (2). This closes the induction without invoking an internal zero-state theorem.

All localized identities hold first on compact physical cores. The cutoffs are invariant Lipschitz functions with the displayed weak gradients, so the charge commutator formulas and IMS identities pass by graph closure. Finite chart sums, Gaussian rows and the strong slow graph bounds justify the projections and spectator integrations used above.

## Radial implication and limit

The actual canonical ground state supplied by the accepted input can now be localized using this recursively specified radius. The logarithmic cutoff argument in [Global selection by a weighted charge](binary-global-selection.md) gives, for its radial median $\varrho_N$,

$$
\varrho_N\le e^{1/(2\sqrt2)}R_N.
\tag{55}
$$

The same exterior-weight argument gives $\langle r^p\rangle\le C_pR_N^p$ for each fixed $0<p<4\sqrt2$. These consequences use the stipulated actual ground state; the exterior recurrence itself did not.

Equation (54) moves the unknown onset from quantum profile compactness to a finite sequence of geometric constants. Their growth may be extremely large: each $L_k$ is chosen after an outer tube radius, and $\rho_k=\epsilon_ke^{-L_k}$ then enters the next geometry. No estimate here bounds their product by the natural radius $N^{5/6}$. Natural-radius compact-child availability and the positive-point-spectrum question remain open.

## Source

The accepted local input is the exact slice, neutral fast line and projected slow graph estimate in the supplied manuscript's [fast analysis](../input/openai/threshold-bound-state/sections/04-fast-analysis.tex), with the scalar-center chart compatibility in its [lift construction](../input/openai/threshold-bound-state/sections/05-lifts.tex). The arbitrary-internal weighted Hardy bound and the finite local rates are accepted from [the forty-ninth batch](binary-radius-selection.md). The radial cutoff consequence is used from [the forty-eighth batch](binary-global-selection.md). The overlap bound, atlas-current gluing, forced internal Hardy estimate, constructive commuting-distance bound, hierarchical loss absorption and onset recurrence are new derivations here. No external source search is used in this batch.

## Fifty-first-batch continuation

The [rank-onset analysis](binary-rank-onset.md) proves the sharp full-physical weighted essential threshold $49/8$, so a growing Hardy coefficient cannot repair the rank loss in this collar recipe. A balanced nearest-stratum Hilbert–Schmidt tube has reach at most $N^{-1/2}$ and captures exponentially little of the actual normal vacuum at the natural radius. In contrast, an invariant operator-gap tube captures $1-e^{-cN}$ of that vacuum, with exponentially small normal-charge cutoff cost and uniform relative-gap slice geometry. These results guide a replacement of the old atlas; actual-packet transition mass, full charge transport and a natural-radius onset remain open.
