# Physical class warming

A genuine coarse partition on the physical Hilbert space permits different intermediate temperatures for different block counts. The coarse cutoffs are invariant, so every localized vector remains physical and belongs to a positive physical Dirichlet operator. The IMS cost is paid at one common temperature before those operators are warmed separately.

For fixed positive raw widths \(R,K\), the block count and rank profile survive an ambient operator-norm perturbation of radius \(c\min\{R,K,1\}\). Thus the intermediate-block theorem extends to a union over all \(2\le M\le N\) satisfying its retained-dimension and gap conditions. On an invariant Dirichlet region contained in that union,
\[
\boxed{
\log Z_{\rm phys}(\beta)
\le CN^2+CN\log(\mathrm e+D/R),
\qquad \beta\ge\beta_->0.
}
\tag{1}
\]
Constants depend on the fixed widths, \(\beta_-\), the retained-dimension constant and the center-radius constant, but not on \(N,D,M\) or the prescribed positive scalar mass.

The [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. The new result is the physical localization and its explicit class margins. The intermediate-time heat estimate is the established input from [intermediate block heat](intermediate-block-heat.md). The compact invariant kernel is the one constructed in [convolved gauge chart partition](convolved-gauge-chart-partition.md). These deductions have not undergone independent review.

## Abstract invariant partition

Let \(V\) be the ambient Euclidean configuration space, with compact group \(G\) acting orthogonally. Let the physical Hilbert space consist of covariant functions with values in the complete unitary fermion module. Consider the original differential form
\[
q_H[\Psi]
=\frac1{2N}\int|\nabla\Psi|^2
+\int\langle\Psi,W(X)\Psi\rangle,
\tag{2}
\]
where \(W\) is the full gauge-equivariant multiplication operator, including the original bosonic and fermionic potentials and any prescribed nonnegative scalar mass.

Let \(\Omega\) be an invariant open Dirichlet region. For invariant open sets \(O_1,\ldots,O_J\), put \(O=\bigcup_iO_i\). Suppose a symmetric invariant compact noise ball \(B_k\) obeys
\[
\Omega+B_k\subset O.
\tag{3}
\]
Let \(V_i\) be invariant open physical domains such that
\[
\operatorname{dist}_{\rm op}(X,O_i)\le k
\quad\Longrightarrow\quad X\in V_i.
\tag{4}
\]
Here the distance may be replaced by any norm defining the chosen noise ball. It is enough that \(O_i+B_{2k}^{\rm open}\subset V_i\).

Define bounded invariant seeds
\[
S(X)=\sum_{i=1}^J1_{O_i}(X),\qquad
p_i(X)=
\begin{cases}
1_{O_i}(X)/S(X),&S(X)>0,\\
0,&S(X)=0,
\end{cases}
\]
\[
p_0=1_{O^c}.
\tag{5}
\]
Then \(\sum_{i=0}^Jp_i=1\) everywhere and \(0\le p_i\le1\). No orbit normalization or small denominator estimate is required because the seeds themselves are invariant.

Choose an invariant probability density \(\gamma\), supported in \(B_k\), with finite Fisher information
\[
I_\gamma=\int\frac{|\nabla\gamma|^2}{\gamma}.
\tag{6}
\]
Put
\[
a_i=\gamma*p_i,\qquad \phi_i=\sqrt{a_i}.
\tag{7}
\]
All \(\phi_i\) are invariant, and
\[
\sum_{i=0}^J\phi_i^2=1.
\tag{8}
\]
Condition (3) gives \(\phi_0=0\) on \(\Omega\). Condition (4) gives
\[
\operatorname{supp}\phi_i\subset V_i,\qquad i\ge1.
\tag{9}
\]

Convolution differentiation and Cauchy–Schwarz yield
\[
\frac{|\nabla a_i|^2}{a_i}
\le p_i*\frac{|\nabla\gamma|^2}{\gamma}.
\]
Summing before estimating proves the pointwise bound
\[
\boxed{
\sum_{i=0}^J|\nabla\phi_i|^2\le I_\gamma/4.
}
\tag{10}
\]
The square-root derivatives extend weakly across zero sets by regularization. The bound implies the required bounded Lipschitz multiplier estimates; no dependence on \(J\) appears.

## Physical form and Dirichlet boundary

Because \(\phi_i\) is invariant, \(\phi_i\Psi\) remains covariant in the original complete representation. In particular it remains a physical vector; no Gauss constraint is dropped.

Assume the support inclusion (9) is strict enough that products lie in the Dirichlet form domain on \(V_i\). This follows, for example, when the seeds and kernel have bounded support and the closed support in (9) is contained in the open \(V_i\), as in the concrete construction below. Begin with compactly supported smooth physical functions in \(\Omega\), use bounded Lipschitz approximation, and then close the forms. Equivalently, extend a Dirichlet vector by zero and use the support margin to approximate its product inside \(V_i\). No regularity of the boundary beyond the Dirichlet form definition is required.

Let \(H_\Omega^D\) and \(H_{V_i}^D\) be the original physical Dirichlet realizations: each is the Friedrichs operator of the original form closed from compactly supported smooth physical vectors in its stated open region. Where the original supersymmetry identity makes this form nonnegative, that property passes to the closure. Multiplication by the invariant cutoffs respects this form closure by the supercharge Leibniz rule and compact-support approximation. Then
\[
J:\Psi\longmapsto(\phi_i\Psi)_{i=1}^J
\tag{11}
\]
is an isometry into the direct sum of the physical \(L^2(V_i)\) spaces. The exact IMS identity gives
\[
q_{H_\Omega^D}[\Psi]
=\sum_{i=1}^Jq_{H_{V_i}^D}[\phi_i\Psi]
-\frac1{2N}\int\sum_i|\nabla\phi_i|^2|\Psi|^2.
\]
Consequently
\[
\boxed{
q_{H_\Omega^D}[\Psi]
\ge\sum_iq_{H_{V_i}^D}[(J\Psi)_i]
-E_{\rm c}\|\Psi\|^2,\qquad
E_{\rm c}=I_\gamma/(8N).
}
\tag{12}
\]

This is an isometric comparison with positive physical Dirichlet pieces when those pieces are nonnegative. It is not a decomposition into nonphysical chart Hamiltonians.

Min–max after (12) gives
\[
Z_\Omega(\beta)
\le e^{\beta E_{\rm c}}\sum_iZ_{V_i}(\beta).
\tag{13}
\]
If every \(H_{V_i}^D\ge0\), then each may now be warmed to its own \(0<\tau_i\le\beta\):
\[
\boxed{
Z_\Omega(\beta)
\le e^{\beta E_{\rm c}}
\sum_iZ_{V_i}(\tau_i).
}
\tag{14}
\]
All traces in (13)–(14) are ordinary traces on physical Dirichlet spaces. These inequalities hold by spectral truncation when necessary; in the bounded configuration domains below the Dirichlet realizations have compact resolvent.

The entire domain \(\Omega\) must satisfy (3). If only a subset does so, the \(i=0\) piece does not vanish on the rest, and its operator and heat trace must be retained.

## Raw class with a fixed block count

Return to the nine traceless Hermitian matrices. Fix \(R,K>0\), \(D\ge1\), a center-radius constant \(C_0\), and \(A_h>0\). For each \(2\le M\le N\), allow rank profiles
\[
N=\sum_{p=1}^Mn_p,\qquad
h=\sum_{p=1}^Mn_p^2-1,\qquad
h\log(\mathrm e+M)\le A_hN^2.
\tag{15}
\]
Allow scalar center tuples with
\[
\sum_pn_pc_p=0,\qquad
\sum_pn_p|c_p|^2\le C_0ND^2,\qquad
\min_{p<q}|c_p-c_q|\ge2\gamma_*M.
\tag{16}
\]
Choose \(\gamma_*\) sufficiently large for the intermediate-block theorem with the larger widths \(3R,3K\), not merely with \(R,K\). This is a fixed constant depending only on those widths and the fixed chart margins.

For each such complete partition and reference tuple, write
\[
X=C+B+Y,
\tag{17}
\]
with \(B\) block diagonal and \(Y\) offblock. There is no buffer and every cross-block direction is part of the separated-block class. Define \(T_M\) as the union over these data and all gauge orientations of the configurations satisfying
\[
\max_I\|B_I\|_{\rm op}\le R,\qquad
\max_I\|Y_I\|_{\rm op}\le K,\qquad
|X|_{\rm HS}\le\sqrt N D.
\tag{18}
\]
Define the invariant open seed \(O_M\) by the strict bounds
\[
\max_I\|B_I\|_{\rm op}<2R,\qquad
\max_I\|Y_I\|_{\rm op}<2K,\qquad
|X|_{\rm HS}<\tfrac32\sqrt N D,
\tag{19}
\]
and the invariant open outer physical class \(V_M\) by
\[
\max_I\|B_I\|_{\rm op}<3R,\qquad
\max_I\|Y_I\|_{\rm op}<3K,\qquad
|X|_{\rm HS}<2\sqrt N D.
\tag{20}
\]
In every case the center data and rank profiles still satisfy (15)–(16). The union over reference data is open in (19)–(20), since each fixed-data raw set is open. No uniqueness or measurable selection of the witnessing decomposition is needed.

## Uniform operator margin

Set
\[
\boxed{k=\frac1{100}\min\{R,K,1\}.}
\tag{21}
\]
For one fixed block decomposition, block pinching
\(\mathcal P_{\rm diag}Z=\sum_pP_pZP_p\)
is an operator-norm contraction. Thus an ambient perturbation with maximum component operator norm at most \(k\) satisfies
\[
\max_I\|(\mathcal P_{\rm diag}Z)_I\|_{\rm op}\le k,\qquad
\max_I\|(Z-\mathcal P_{\rm diag}Z)_I\|_{\rm op}\le2k,
\]
\[
|Z|_{\rm HS}\le3\sqrt N\,k.
\tag{22}
\]
There is no row-norm conversion and no dependence on \(M\).

Keeping the same projectors, centers and rank profile, equations (18), (21), (22) give
\[
\boxed{T_M+B_k\subset O_M.}
\tag{23}
\]
Indeed, the two widths become at most \(1.01R\) and \(1.02K\), and the normalized radius becomes at most \(1.03D\), because \(D\ge1\).

For a perturbation of a seed by less than \(2k\), the corresponding bounds are below \(2.02R\), \(2.04K\), and \(1.56D\). Hence
\[
\boxed{O_M+B_{2k}^{\rm open}\subset V_M.}
\tag{24}
\]
In particular, every point at operator distance at most \(k\) from \(O_M\) is in \(V_M\), by approximation from \(O_M\). This proves the closed-support margin needed in (4) without requiring a closed parameterization of all center data.

The noise changes only \(B,Y\), not the scalar reference \(C\), the block count \(M\), or the rank profile. The gap condition, center-radius bound and retained-dimension condition therefore survive exactly. The outer total radius \(2\sqrt N D\) is compatible with using \(2D\) in the intermediate theorem.

Let
\[
\mathcal T=\bigcup_{M=2}^NT_M,\qquad
O=\bigcup_{M=2}^NO_M.
\]
Then (23) gives \(\mathcal T+B_k\subset O\). Any invariant open physical Dirichlet region \(\Omega\subset\mathcal T\) meets the abstract coverage hypothesis. In particular, one may take \(\Omega\) to be the entire open union defined by strict versions of the three bounds in (18), with all admissible block counts, profiles, centers and gauge orientations included.

## Coarse partition and separate warming

Choose the compact invariant Gaussian kernel with support \(B_k\) and
\[
I_\gamma\le CN^3/k^2.
\]
Apply (5)–(14) to the at most \(N-1\) invariant seeds \(O_M\). The coarse localization loss is
\[
\boxed{
E_{\rm c}\le C_{R,K}N^2.
}
\tag{25}
\]
Each \(\phi_M\Psi\) belongs to the physical Dirichlet form on \(V_M\).

For every \(M\), the operator \(H_{N,s,V_M}^D\) is nonnegative. This is the original supersymmetric physical operator restricted by Dirichlet closure, with the prescribed nonnegative scalar mass term and no additive energy subtraction. The scalar floors used later in ordinary chart comparisons do not alter this fact about the physical operator.

Fix \(\beta_->0\), and choose one
\[
0<t_0\le\min\{\beta_-,1\},\qquad
\tau_M=t_0/\sqrt M.
\tag{26}
\]
The proof of the fixed-\(M\) intermediate-block theorem, at its intermediate time, gives
\[
\boxed{
\log Z_{V_M}(\tau_M)
\le C_{R,K,A_h,\beta_-,C_0}N^2
+CM\log(\mathrm e+D/R).
}
\tag{27}
\]
Specifically, its local intermediate-time estimate and physical inner-atlas IMS comparison apply to the whole \(V_M\), with widths \(3R,3K\), radius \(2D\), and the unchanged condition (15). The constants are uniform in \(M\). The inner ordinary chart operators need not be positive and are never warmed separately.

Apply the coarse comparison at the common time \(\beta_-\). If \(\beta\ge\beta_-\), original physical positivity first permits \(Z_\Omega(\beta)\le Z_\Omega(\beta_-)\). Then
\[
\begin{aligned}
Z_\Omega(\beta)
&\le e^{\beta_-E_{\rm c}}
\sum_{M=2}^NZ_{V_M}(\beta_-)\\
&\le e^{\beta_-E_{\rm c}}
\sum_{M=2}^NZ_{V_M}(\tau_M).
\end{aligned}
\tag{28}
\]
The \(M\)-dependent warming occurs only after localization into the positive physical pieces. The optional common reduction from \(\beta\) to \(\beta_-\) is independent of \(M\) and preserves uniformity for all \(\beta\ge\beta_-\).

Using \(M\le N\), summing at most \(N-1\) terms in (27), and absorbing \(\log N\) into \(CN^2\) proves (1).

## Domain and scope

The theorem applies to an invariant open Dirichlet region contained in the union of the raw classes (15)–(18). It allows the block count and admissible rank profile to change from point to point. Neither a common intermediate temperature for all \(M\) nor chart-dependent warming of nonphysical operators is used.

It does not identify a full-space cutoff numerator with a Dirichlet trace on its support. If the full physical shell contains configurations outside the covered union, the coarse complement remains a genuine additional physical piece and needs its own heat estimate. The abstract result can combine further classes only after their common noise margins, positive physical Dirichlet realizations and uniform heat estimates have been established.
