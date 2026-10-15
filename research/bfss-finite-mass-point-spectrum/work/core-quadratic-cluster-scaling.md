# Finite peeled child scaling and the critical count interface

## Result

The finite peeled cluster construction has an exact normalization consequence. Write \(\mathsf H_q\) for the original relative SU(\(q\)) BFSS operator called \(h_q\) in the problem, so that it is not confused with a scalar semiclassical parameter. Set

\[
d_n=n^2-1,\qquad h_n=d_n^{-1},\qquad s_n^2=d_n/n,
\qquad a_n=\sqrt{d_n}\,n^{-1/6},\qquad
c_n=(d_nn^{1/3})^{-1}.
\tag{1}
\]

Every genuine ordinary physical rank-\(q\) child, with the parent parameters \(h=h_N,s=s_N\), obeys the exact dilation identity

\[
\boxed{
L_q^{h,s}\simeq c_N\mathsf H_q
\simeq\frac{c_N}{c_q}L_q^{\rm own},
\qquad X_q=a_Nb_q,
\qquad y_q=\frac{a_N}{a_q}b_q.
}
\tag{2}
\]

The final comparison is used only for \(q\ge2\); rank one has no internal Hamiltonian. A parent mass-order form budget \(m_N=c_N/N=h_NN^{-4/3}\) therefore gives a fixed finite child the canonical energy budget \(O(1/N)\), not \(O(1/q)\). The child's own normalized mass scale is \(m_q=c_q/q\), so its inherited normalized budget is \(O((q/N)m_q)\).

At the batch-59 choice \(r=h^{7/48}\), the allowed internal canonical radius is \(a_Nr\asymp N^{13/24}\). The exact critical choice

\[
r=\delta h^{1/6},\qquad \delta>0\text{ fixed},
\tag{3}
\]

instead gives canonical radius \(O_{K}(\delta\sqrt N)\). The cluster IMS cost is then \(O_K(\delta^{-2}m_N)\); the curvature cutoff retains a vanishing norm loss and an error below mass order. Thus the critical branch is usable for a mass-order count argument, even though it does not retain a vanishing relative cluster IMS error.

The remaining finite-child spectral interface is the actual full-Gauss Dirichlet count

\[
\mathcal K_q(L)=\sup_{R\ge R_0}
\operatorname{Tr}\mathbf1_{[0,L/R^2]}
\bigl(\mathsf H_q^D(B_R)\bigr),
\qquad 2\le q\le K.
\tag{4}
\]

The new [actual native threshold theorem](core-frequency-native-count.md) proves (4) for \(0<L<49/8\), with eventual count equal to the finite dimension \(g_q=\dim\ker\mathsf H_q\). This is an actual-operator result, independent of the geometry. Coupling it to the critical cluster row requires the explicit localization-constant inequality below. When that inequality and a genuine internal physical factorization hold, the product of the actual finite-child kernel projections observes a positive fraction of every mass-order input; the proof below keeps the entire remaining bulk and center space. The native physical cluster row is not declared to have already undergone that internal fast-charge reduction.

## Canonical convention and exact dilation

The canonical color basis is Hilbert–Schmidt orthonormal, and the fermions obey

\[
\{\theta_\alpha^a,\theta_\beta^b\}
=\delta_{\alpha\beta}\delta_{ab},\qquad
\dim F_q=2^{8(q^2-1)}.
\tag{5}
\]

In the coordinates of the [specified original operator](../input/70-bfss-finite-mass-point-spectrum.md), write

\[
\mathsf H_q=T_q+V_q+Y_q,
\qquad T_q=-\frac12\Delta,
\qquad V_q=\frac12\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2.
\tag{6}
\]

The self-adjoint matrix \(Y_q\) is exactly that operator's linear Yukawa term. The inherited ordinary physical operator is

\[
L_q^{h,s}=h^2T_q+s^2V_q+hsY_q.
\tag{7}
\]

No child-rank coefficient has been inserted. With \(D_q=9(q^2-1)\), the unitary from the parent coordinate \(b\) to the canonical coordinate \(X=a_Nb\) is

\[
(\mathcal D_{N,q}f)(X)
=a_N^{-D_q/2}f(X/a_N).
\tag{8}
\]

It is the identity on fermions and commutes with the child gauge action. Since

\[
h^2a_N^2=s^2a_N^{-4}=hs a_N^{-1}=c_N,
\tag{9}
\]

homogeneity gives

\[
\mathcal D_{N,q}L_q^{h,s}\mathcal D_{N,q}^{-1}
=c_N\mathsf H_q.
\tag{10}
\]

The charge itself has the common factor \(\sqrt{c_N}\). These identities hold on the physical compact smooth core and then for the specified closed operator or closed nonnegative form. They also hold for actual Dirichlet forms, with the domain dilated along with its radius. They do not identify a Dirichlet spectrum with the global point spectrum.

The child has its own parameters \(h_q,s_q\), both fixed when \(q\) is fixed. Defining \(L_q^{\rm own}\) with those parameters gives

\[
\frac{c_N}{c_q}
=\frac{d_q}{d_N}\left(\frac qN\right)^{1/3},
\qquad
L_q^{h,s}\simeq\frac{c_N}{c_q}L_q^{\rm own}.
\tag{11}
\]

Thus the small parent parameter is not replaced by a small child parameter at fixed rank. For the bulk \(\ell=N-k\), with \(k\le K\), the same exact identity gives

\[
\frac{c_N}{c_\ell}=1-\frac{7k}{3N}+O_K(N^{-2}),
\qquad
\frac{m_N}{c_N/c_\ell}=\frac\ell N m_\ell.
\tag{12}
\]

The large bulk retains its own mass-order problem, while every fixed finite child is sent to its zero-energy threshold. This is a relation between energy scales; it asserts no spectral type at that threshold.

This normalization also preserves the precise obstruction in the accepted diffuse-bulk example. There, after removing the scalar trace center, \(B_1=aX/\sqrt\ell\), \(B_2=aZ/\sqrt\ell\) have Hilbert–Schmidt norm \(a\), with \(X,Z\) the repeated anticommuting Pauli matrices. Its distance from commuting tuples is exactly \(a\), while \(k\kappa_B^2=4ka^4/\ell\to0\). In the bulk's own coordinates,

\[
|y_\ell|^2=2a^2(a_N/a_\ell)^2\longrightarrow2a^2,
\qquad
\operatorname{dist}_{\rm HS}(y_\ell,\mathrm{Comm})
=(a_N/a_\ell)a\longrightarrow a.
\tag{12a}
\]

Thus replacing the parent normalization by the correct bulk normalization does not make this frozen bulk classical or small in Hilbert–Schmidt norm. The example remains a frozen admissible coefficient geometry, with no asserted low-state energy.

## Orthogonal center and radius

Fix a labelled decomposition \(\mathbb C^k=\bigoplus_{j=1}^J\mathbb C^{q_j}\), where \(\sum_jq_j=k\le K\). At a fixed frame, write

\[
A_{jj}=C_j+a_jI_{q_j},\qquad \operatorname{Tr}C_j=0,
\qquad a_0=k^{-1}\sum_jq_ja_j.
\tag{13}
\]

For the nine-tuples, let \(u_j=\sqrt{q_j/k}\) and choose a real matrix \(O\) whose columns are an orthonormal basis of \(u^\perp\). Set

\[
z_\alpha=\sum_jO_{j\alpha}\sqrt{q_j}\,a_j,
\qquad
a_j=a_0+q_j^{-1/2}\sum_\alpha O_{j\alpha}z_\alpha.
\tag{14}
\]

Then

\[
\sum_jq_j|a_j|^2=k|a_0|^2+\sum_{\alpha=1}^{J-1}|z_\alpha|^2.
\tag{15}
\]

For two children, the normalized center is \(z=\sqrt{q_1q_2/k}(a_1-a_2)\). For an off-diagonal rectangular block \(Z_{ij}\), use real coordinates \(\sqrt2\operatorname{Re}Z_{ij}\) and \(\sqrt2\operatorname{Im}Z_{ij}\). The complete fixed-frame identity is

\[
|A|^2=\sum_j|C_j|^2+k|a_0|^2
+\sum_\alpha|z_\alpha|^2+2\sum_{i<j}|Z_{ij}|^2.
\tag{16}
\]

In these orthonormal coordinates the absolute Jacobian is one. Raw mean coordinates instead contain the factors \(q_j^{9/2}\), and raw complex off-block entries contain the displayed \(\sqrt2\) factors. Neither factor can be silently counted a second time after the orthonormal transformation.

The original \(k+\ell\) split already has one outer center, with normalized color generator

\[
t_{\rm out}=\operatorname{diag}
\left(\sqrt{\frac\ell{kN}}I_k,-\sqrt{\frac k{\ell N}}I_\ell\right).
\tag{17}
\]

Together with the \(J-1\) internal generators \(\operatorname{diag}_j(O_{j\alpha}I_{q_j}/\sqrt{q_j})\), it gives exactly \(J\) relative-center directions for the \(J+1\) children including the bulk. The peeled mean is not an additional center. The free center operator is \(-h^2\Delta_z/2\); after \(Z=a_Nz\), it is \(c_N(-\Delta_Z/2)\). Using the normalized center coordinates is what absorbs the raw masses \(q_j\).

For the actual finite cluster projections, the [accepted cluster geometry](core-quadratic-cluster-geometry.md) gives

\[
|C_j|\le C_Kr,\qquad |a_i-a_j|>r\quad(i\ne j),
\qquad
\sum_{i<j}2|Z_{ij}|^2\le C_K\kappa_A^2/r^2.
\tag{18}
\]

The canonical and intrinsic-child internal radii are exactly

\[
|X_j|=a_N|C_j|\le C_Ka_Nr,
\qquad
|y_j|=(a_N/a_{q_j})|C_j|.
\tag{19}
\]

The centers have canonical separation greater than \(a_Nr\). Their norms remain constrained by (15)–(16) and the fixed parent radius. No upper bound on the internal radius of the diffuse bulk follows from (18). The accepted diffuse-bulk example remains compatible with these identities.

The Jacobian-one statement concerns a fixed linear splitting. The actual cluster projections vary with \(A\); the moving frame, gauge coarea determinant, half-density, graph Spin transformation and phase still belong to the actual internal reduction. The scalar geometric partition does not remove them.

## Fermion factor and physical Gauss condition

The orthogonal color decomposition is

\[
\mathfrak{su}(k)_{\rm Herm}
=\bigoplus_j\mathfrak{su}(q_j)_{\rm Herm}
\oplus\mathbb R^{J-1}
\oplus\bigoplus_{i<j}\operatorname{Hom}(\mathbb C^{q_j},\mathbb C^{q_i})_{\mathbb R}.
\tag{20}
\]

The full sixteen-spinor Clifford module therefore factors as a graded tensor product with dimensions

\[
\begin{aligned}
\dim F_{q_j}&=2^{8(q_j^2-1)},\\
\dim F_{\rm cen,int}&=2^{8(J-1)},\\
\dim F_{ij}&=2^{16q_iq_j},\\
2^{8(k^2-1)}
&=\left(\prod_j\dim F_{q_j}\right)
\dim F_{\rm cen,int}\left(\prod_{i<j}\dim F_{ij}\right).
\end{aligned}
\tag{21}
\]

Including the bulk and old outer center, the final center multiplicity is \(2^{8J}\). A rank-one child has \(F_1=\mathbb C\) and no internal coordinate; its center fermions are already in that multiplier. Both parities and every spin type remain. The spatial dilation changes none of these dimensions. The Hilbert-space normalization in (8) is the entire coordinate-volume factor, rather than an additional degeneracy.

The stabilizer \(S(\prod_jU(q_j))\) acts by adjoint conjugation on each internal child, trivially on center coordinates and center fermions, and by \(Z_{ij}\mapsto U_iZ_{ij}U_j^*\) on an off-block factor. The off-block fermions transform in the same real color representation. Consequently the full child Gauss generator still includes every incident off-block orbital and fermionic contribution before a valid reduction removes it.

An ordinary physical child tensor product is available only after the actual reduction proves that its retained coefficient is invariant under each SU(\(q_j\)), including the stabilizer character of the removed fast section. A charged section leaves a covariant coefficient. A pointwise algebraic factorization of \(F_k\) alone does not establish the physical product.

When that condition holds, the decoupled target has

\[
L_{\rm dec}^{h,s}\simeq c_N
\left(\sum_j\mathsf H_{q_j}+\mathsf H_\ell-\frac12\Delta_Z\right),
\tag{22}
\]

with identity on \(F_{\rm cen}\). Its summands strongly commute and are nonnegative on the actual physical factors. Finite permutations of equal children retain their covariance or invariant-subspace constraint; using the labelled product for an upper count only enlarges the space. No product-state assumption is required, since every child operator acts with identity on all other factors.

## What a mass input proves

For the accepted initial ordinary canonical slow coefficient, the decomposition into the rank-\(k\) peeled block, rank-\(\ell\) bulk and one center already has the nonnegative physical form identity

\[
q_s[f]=q_k^{h,s}[f]+q_\ell^{h,s}[f]+q_0^h[f].
\tag{23}
\]

It is the identity used in the [weighted native-lift source](core-quadratic-weighted-lift.md). Thus a genuine canonical mass bound \(q_s[f]\le C m_NM\) gives, without a further internal reduction,

\[
\langle\widetilde f,(\mathsf H_k\otimes I)\widetilde f\rangle
\le \frac CN M,
\qquad \widetilde f=\mathcal D_{N,k}f.
\tag{24}
\]

For every fixed \(\epsilon>0\), the actual spectral theorem then yields

\[
\|\mathbf1_{(\epsilon,\infty)}(\mathsf H_k)\widetilde f\|^2
\le\frac{C}{N\epsilon}M.
\tag{25}
\]

For the finer \(q_j\) factors, the same statements hold if an internal physical reduction supplies (22) and the corresponding mass-order form bound. These are exactly the assumptions needed to use (2); they are not consequences of the cluster scalars.

A row-summed bound in (24) is left row-summed. Dividing by a particular row norm requires that norm, and no inequality \(Q_a\le eM_a\) is substituted for the actual original observation-row estimate. A uniform normalized low-energy assertion needs nonvanishing observed norm or a separate energy/norm selection.

A form bound only gives spectral tails. If a vector actually belongs to the low spectral projection of the complete nonnegative sum (22), joint spectral calculus gives exact child support in \([0,E/c_N]\). Under that stronger assumption, a parent upper threshold \(b/(2N)\) gives the same canonical child threshold \(b/(2N)\), and hence child mass-square parameter at most \(bq_j/N\). A positive parent lower energy edge gives no individual child lower edge: another child or a free center can carry the energy.

Equivalently, define the actual child mass-square operators \(\mathsf M_q^2=2q\mathsf H_q\). The exact decoupled mass budget is

\[
\frac{2N}{c_N}L_{\rm dec}^{h,s}
\simeq\sum_j\frac N{q_j}\mathsf M_{q_j}^2
+\frac N\ell\mathsf M_\ell^2+N|P_Z|^2.
\tag{25a}
\]

Rank-one internal terms vanish. Equation (25a) keeps the positive relative-center energy and all child factors; it is not an equality of hypothetical point eigenvalues. It makes explicit why a fixed finite child cannot be assigned a rank-independent positive internal mass while retaining a bounded parent mass budget.

The exact child scaling also gives a useful conditional internal potential improvement. For \(q\le K\), \(\|Y_q(C)\|\le C_K|C|\). If an ordinary physical child coefficient has support \(|C|\le C_Kr\), then

\[
\begin{aligned}
\frac{h^2}{2}\|\nabla_C f\|^2
+\frac{s^2}{2}\|\kappa_Cf\|^2
&\le q_q^{h,s}[f]+C_Khsr\|f\|^2,\\
\|\kappa_Cf\|^2
&\le C_K\left(s^{-2}q_q^{h,s}[f]+(h/s)r\|f\|^2\right).
\end{aligned}
\tag{26}
\]

The scalar center drops out of both the commutator and the adjoint Yukawa operator. Equation (26) improves the bounded-radius peeled moment by a factor \(r\) in its Yukawa floor after a true internal physical reduction. It does not improve the child energy itself, and its separate kinetic/potential upper floor \(hsr\) remains much larger than the mass scale at the critical choice. In canonical variables it is simply \(\langle V_q\rangle\le E+C_KR\); it gives no coercive radius bound. Commuting finite tuples already show why curvature alone cannot bound an internal commuting radius.

The native lifted physical vector and its geometric cluster row do not automatically satisfy (23) for newly separated children. The original graph, phase and fast factors must first be handled by the internal charge theorem. In particular, norm closeness between a physical lift and a canonical column is not substituted for the missing form identity.

## Critical radius and paid physical localization

The accepted native peeled moment and finite-cluster IMS estimate are

\[
\begin{aligned}
\|\kappa_AT\psi\|^2&\le C_a(h/s)M_a,\\
0\le\|T\psi\|^2-\|T_{\rm cl}\psi\|^2
&\le C_{a,K}(h/s)r^{-4}M_a,\\
q[T_{\rm cl}\psi]
&\le Q_a+C_ah^{41/24}\|\psi\|^2
+C_{a,K}\left(\frac{h^3}{sr^8}+\frac{h^2}{r^2}\right)M_a.
\end{aligned}
\tag{27}
\]

All scalar factors are applied after the actual native lift. The same full physical form is retained for every one of the sixteen charges. The actual projection pullback has no extra bulk-rank factor.

For \(r=h^\beta\),

\[
R_{\rm int}\le C_Ka_Nr\asymp h^{-5/12+\beta},
\qquad
\frac{h^2/r^2}{m_N}\asymp h^{1/3-2\beta},
\qquad
\frac{m_N}{c_N}R_{\rm int}^2\lesssim h^{2\beta-1/3}.
\tag{28}
\]

Thus the ordinary uniform cluster IMS is below mass order when \(\beta<1/6\), while its allowed child radius is then larger than \(\sqrt N\). Making that radius smaller than \(\sqrt N\) by this support bound requires \(\beta>1/6\), for which that same IMS estimate exceeds mass order. This is the boundary of this particular localization budget. It is not an impossibility theorem for other physical reductions or state-dependent estimates, and it is not a lower-radius theorem for an interacting child.

At the exact critical choice (3),

\[
\begin{aligned}
a_Nr&=\delta\sqrt N(1-N^{-2})^{1/3},\\
\frac{h^2/r^2}{m_N}
&=\delta^{-2}(1-N^{-2})^{-2/3},\\
(h/s)r^{-4}&=\delta^{-4}h^{1/3}/s=O_\delta(h^{7/12}),\\
\frac{h^3}{sr^8}&=\delta^{-8}h^{5/3}/s=O_\delta(h^{23/12}).
\end{aligned}
\tag{29}
\]

The native baseline \(h^{41/24}\) is also below \(m_N\). Consequently (27) already supplies a physical critical cluster row with vanishing norm loss and mass-order form. The new [physical cluster reconstruction](core-quadratic-cluster-return.md), equations (15) and (17)–(20), further supplies the actual graph interface at this same scale. In its notation, with \(R\) the original physical scalar row, \(T\) its native reconstruction, \(\mathcal F_r=(f_\tau c_r)_\tau\), and \(\Pi\) the original mass window,

\[
\begin{gathered}
q[b_rR\psi]\le C_\delta h^{11/6}\|\psi\|^2,
\qquad q[b_rT\psi]\le C_\delta h^{41/24}\|\psi\|^2,\\
\|(I+H^\oplus/m_N)^{1/2}(\mathcal F_rT-\mathcal F_rR)\Pi\|
\le C_\delta h^{1/48},\\
\|(I+H^\oplus/m_N)^{1/2}(\mathcal F_r^*\mathcal F_rT-R)\Pi\|
\le C_\delta h^{1/48}.
\end{gathered}
\tag{29a}
\]

Thus the critical choice preserves the original observation under actual scalar synthesis in the mass-rescaled physical form norm, while its discarded curvature branch vanishes in that norm. Both retained source rows have mass-order energy. These are physical reconstruction estimates on the original system; the internal child factorization and count remain separate.

If \(q[T\psi]\le\Lambda m_NM\) and the relevant normalization has been controlled, write the post-localization Rayleigh bound as

\[
e_{\rm eff}\le\bigl(\Lambda+C_{\rm IMS}\delta^{-2}+o(1)\bigr)m_N.
\tag{30}
\]

For a child radius bound \(R\le C_{\rm rad}\delta\sqrt N(1-N^{-2})^{1/3}\), its dimensionless Dirichlet parameter is at most

\[
\boxed{
\frac{e_{\rm eff}}{c_N}R^2
\le C_{\rm rad}^2\bigl(\Lambda\delta^2+C_{\rm IMS}+o(1)\bigr).
}
\tag{31}
\]

Decreasing \(\delta\) does not remove the constant \(C_{\rm rad}^2C_{\rm IMS}\). Any spectral theorem proved only below a fixed threshold in \(ER^2\) has to be compared with this constant, rather than with \(\Lambda\delta^2\) alone.

For the earlier \(r=h^{7/48}\), the same identities give

\[
R\lesssim N^{13/24},\qquad
ER^2\lesssim N^{1/12}
\quad\text{when }E=O(N^{-1}).
\tag{32}
\]

That submass-IMS choice therefore asks for a growing-parameter Dirichlet count, rather than (4) at one fixed \(L\).

## Actual finite-child Dirichlet count

Let \(\mathsf H_q^D(B_R)\) be the restriction of the actual nonnegative physical form to the full-Gauss Dirichlet space in the canonical ball \(B_R\subset\mathbb R^{D_q}\). Zero extension lies in the global physical form domain, so this Dirichlet form is nonnegative. The polynomial matrix potential is bounded on a fixed ball. Its form domain embeds compactly into its finite-fermion \(L^2\) space; hence the Dirichlet operator has compact resolvent. No claim that a selected supercharge preserves its Dirichlet spectral subspace is used.

Define

\[
n_q(E,R)=\operatorname{Tr}\mathbf1_{[0,E]}(\mathsf H_q^D(B_R)),
\qquad E\ge0.
\tag{33}
\]

The exact radius-scaled counterpart of (10) is

\[
n_q^{h,s}(e,r)
=n_q(e/c_N,a_Nr)
=n_q^{\rm own}\left(e\frac{c_q}{c_N},\frac{a_N}{a_q}r\right).
\tag{34}
\]

This is an operator identity, with all fermion and Gauss factors already included in the count. For \(q=1\), the internal count is defined as one and its internal energy is zero.

There is an unconditional finite, but generally growing, upper bound. On \(B_R\), \(Y_q\ge-C_qR\) and \(V_q\ge0\), so min–max against the full scalar Dirichlet Laplacian gives

\[
\boxed{
n_q(E,R)
\le 2^{8(q^2-1)}C_q
\left(1+R\sqrt{E+C_qR}\right)^{9(q^2-1)}.
}
\tag{35}
\]

One obtains the elementary Laplacian count by enclosing the ball in a cube and counting the positive integer lattice points for its separated Dirichlet spectrum. Restricting to Gauss-invariant vectors can only decrease that upper count. At \(R\asymp\sqrt N\), \(E\asymp N^{-1}\), (35) permits growth \(O_K(N^{3D_q/4})\). It does not prove (4).

For a sharper actual threshold test, let \(\lambda_{q,j}^D(R)\) be the ordered Dirichlet eigenvalues including their actual physical multiplicities, and put

\[
\Theta_{q,J}(R)=R^2\lambda_{q,J+1}^D(R).
\tag{36}
\]

If

\[
\inf_{R\ge R_0}\Theta_{q,J}(R)>L,
\tag{37}
\]

then \(\mathcal K_q(L)\le J\). For a specified radius sequence, it is enough to impose \(ER^2<\Theta_{q,J}(R)\) along that sequence. Conversely, \(n_q(E,R)\le J\) holds exactly when \(\lambda_{q,J+1}^D(R)>E\). This is a checkable actual-operator condition, not a commutator or geometric condition.

The complete new [native threshold proof](core-frequency-native-count.md), equations (1), (20) and (21), supplies the following actual input in precisely the canonical trace normalization used here:

\[
\begin{gathered}
g_q:=\dim\ker\mathsf H_q<\infty,\qquad
n_q(L/R^2,R)=g_q\quad\text{for sufficiently large }R,
\qquad 0<L<\gamma_*:=49/8,\\
\|\iota_R\mathbf1_{[0,L/R^2]}(\mathsf H_q^D(B_R))\iota_R^*-G_q\|
\longrightarrow0,
\qquad G_q=\mathbf1_{\{0\}}(\mathsf H_q),\\
\liminf_{R\to\infty}R^2\lambda_{q,g_q+1}^D(R)\ge\gamma_*.
\end{gathered}
\tag{37a}
\]

Here \(\iota_R\) is zero extension. That proof uses the actual weighted exterior charge estimate and compact-core observation; no existence or uniqueness value for \(g_q\) is assumed here. Since only finitely many \(q\le K\) occur, its onset and convergence can be made uniform over the needed child ranks. No threshold assertion at or above \(49/8\) is imported.

The precise critical sufficient condition is therefore

\[
C_{\rm rad}^2\bigl(\Lambda\delta^2+C_{\rm IMS}\bigr)<49/8.
\tag{37b}
\]

In particular \(C_{\rm rad}^2C_{\rm IMS}<49/8\) would permit a sufficiently small fixed \(\delta\). The accepted geometric estimates establish finite constants, and do not establish this strict numerical inequality. The small-threshold theorem therefore improves the spectral side of the interface without closing that remaining constant comparison.

There is also a positive canonical observation into the genuine kernel factors, which needs only a form bound. Assume the ordinary physical factorization (22), simultaneous support in a canonical ball \(B_R\) for every finite nontrivial child, and

\[
\left\langle f,
\left(\sum_j\mathsf H_{q_j}+\mathsf H_\ell-\tfrac12\Delta_Z\right)f
\right\rangle
\le E\|f\|^2,
\qquad ER^2\le L<L'<\gamma_*.
\tag{37c}
\]

All inequalities may hold on a whole form subspace. Let \(P_j(R)\) be the zero-extended native child projection at \(L'/R^2\), with identity on every other factor. On vectors with the displayed support, the component spectral theorem, strong commutation and positivity give

\[
\begin{aligned}
\|(1-\prod_jP_j(R))f\|^2
&\le\sum_j\|(1-P_j(R))f\|^2\\
&\le\frac{R^2}{L'}\sum_j q_{q_j}^D[f]
\le\frac L{L'}\|f\|^2.
\end{aligned}
\tag{37d}
\]

There is no factor equal to the number of children: their nonnegative form energies are summed before the total budget is used. Rank-one factors are omitted. By (37a), the finite product \(P_j(R)\) converges in operator norm to \(G_{\rm fin}:=\prod_jG_{q_j}\), uniformly with arbitrary spectator spaces. It follows that

\[
\boxed{
\|G_{\rm fin}f\|^2
\ge\bigl(1-L/L'-o(1)\bigr)\|f\|^2,
\qquad
q_{\rm bulk+cen}[G_{\rm fin}f]\le E\|f\|^2.
}
\tag{37e}
\]

The second inequality uses the actual commuting global kernel projections: they annihilate the finite-child forms and contract the remaining nonnegative form. Thus, under the stated operator, support and constant hypotheses, the finite-child target multiplier is \(\prod_jg_{q_j}\), and the remaining Rayleigh threshold is enlarged by at most \((1-L/L'-o(1))^{-1}\). This is a positive observation for min–max or recursive counting. It does not claim that an arbitrary form-low vector converges in norm to its kernel projection. The kernel observation generally removes exact finite-child spatial support; it is a canonical counting target, not a new physical cluster lift.

A uniform count (4) does not by itself produce a global zero state or a global positive eigenvector. Free Dirichlet motion already has a finite scale-invariant count at \(E=L/R^2\), even though its global operator has neither kind of \(L^2\) eigenvector. The count condition is designed for min–max control, not for assigning a child spectral type.

Suppose an actual physical internal reduction has established the decoupled target (22), and the output form subspace is supported in a product of child balls and a bounded center domain. Domain enlargement to that product gives the conditional upper count

\[
\mathcal N_{\rm dec}(e)
\le 2^{8J}\,n_{\rm cen}(e/c_N,R_0)
\,n_\ell(e/c_N,R_\ell)
\prod_{j:q_j\ge2}n_{q_j}(e/c_N,R_j).
\tag{38}
\]

Every component is nonnegative, so the spectral subspace of the sum below \(e/c_N\) lies in the tensor product of the component subspaces below that threshold. This proves (38), and also permits the sharper convolution count if desired. The bulk count remains explicit. No count is assigned to it from small weighted curvature. The finite internal fermion factors are already contained in each \(n_q\); only the center multiplier appears separately.

For \(J\) center color directions, the free center has dimension \(9J\), and

\[
n_{\rm cen}(E,R_0)\le C_J(1+R_0\sqrt E)^{9J}.
\tag{39}
\]

On the fixed parent radius support \(R_0=O(a_N)\), \(E=O(N^{-1})\), this is \(O_K(N^{3J})\). Localizing the centers to canonical boxes of side \(O(\sqrt N)\) makes each local center count bounded, while the number of such boxes has that same order. These are genuine free-center degrees of freedom and cannot be removed by declaring the peeled centers to be scalar.

For an observation map \(A\) defined on an original spectral subspace, a norm lower bound \(\|A\psi\|^2\ge\eta\|\psi\|^2\) and form bound \(q[A\psi]\le C m_N\|\psi\|^2\) give the target Rayleigh threshold \(Cm_N/\eta\) and an injective min–max map. Both bounds are needed. Fiberwise finite counts over a continuous scalar or spinor label do not alone yield a finite total count: a direct integral of finite-dimensional fibers can still be infinite-dimensional. A finite label reduction, or a compact reconstruction/label estimate, is a separate requirement. The batch-59 internal branching has only finitely many labels, but the earlier continuous observation labels remain.

## Tightness and the actual zero-energy projection

There is a separate exact way to turn the energy conclusion into a zero-energy statement, provided an additional spatial tightness hypothesis is available. It is useful for identifying what radius information is still missing.

Fix \(q\ge2\). Let \(f_N\in\mathcal H_q^{\rm phys}\otimes\mathcal K_N\) be normalized, where the spectator Hilbert space may vary with \(N\), and suppose

\[
\langle f_N,(\mathsf H_q\otimes I)f_N\rangle\le C/N,
\qquad
\lim_{R\to\infty}\sup_N
\|\mathbf1_{\{|X|>R\}}f_N\|^2=0.
\tag{40}
\]

Then, with \(P_{q,0}=\mathbf1_{\{0\}}(\mathsf H_q)\),

\[
\boxed{\|((1-P_{q,0})\otimes I)f_N\|\longrightarrow0.}
\tag{41}
\]

Here is a proof that retains all spectator and fermion factors. Let \(\sigma_N\) be the positive trace-one reduced density on the child. Choose an invariant smooth cutoff \(\chi_R\), equal to one on \(B_R\) and supported in \(B_{2R}\), and complete it to an exact real square partition. Scalar IMS and nonnegativity give

\[
q_q[\chi_Rf_N]\le C/N+C_R,
\qquad
\tfrac12\|\nabla(\chi_Rf_N)\|^2
\le q_q[\chi_Rf_N]+C_qR\|f_N\|^2\le C'_R.
\tag{42}
\]

For fixed \(R\), the finite-fermion Dirichlet Laplacian on \(B_{2R}\) has compact resolvent. Projection onto its first \(M\) modes approximates \(\chi_Rf_N\), uniformly in the spectator space, with squared error at most \(C'_R/\mu_{M+1}\). The spatial tightness in (40) then gives uniform finite-rank tails for \(\sigma_N\). Positivity bounds the off-diagonal trace norms by the square root of those tails, so \(\{\sigma_N\}\) is precompact in trace norm.

Any trace-norm subsequential limit \(\sigma\) has trace one. Testing against the bounded spectral truncations \(\min(\mathsf H_q,L)\), and using the first bound in (40), gives \(\operatorname{Tr}(\mathsf H_q\sigma)=0\). Thus \(\sigma=P_{q,0}\sigma P_{q,0}\). Every subsequential limit has this property, which proves (41). In particular, the hypotheses (40) imply that the actual kernel is nonzero. If that actual kernel is known separately to have finite dimension \(d_q^{(0)}\), it supplies that finite internal multiplier. No kernel existence or dimension is assumed from geometry.

Without spatial tightness, the spectral theorem only gives the strong convergence \(\mathbf1_{[0,\epsilon]}(\mathsf H_q)\to P_{q,0}\) on each fixed vector as \(\epsilon\downarrow0\), together with the tail estimate (25) for the changing family. It does not justify norm convergence on changing low-energy vectors. The geometric radius \(a_Nr\to\infty\), including the critical \(O(\sqrt N)\) radius, does not supply the tightness in (40).

## Recursive scope and source record

The unconditional scaling result is (2), including each child's own normalization, the exact center metric, the complete Clifford multiplier and the fixed-frame measure. The accepted ordinary initial canonical coefficient already yields the whole-peeled energy statement (24)–(25). New smaller-child energy statements require the actual internal reduction and its nonnegative physical form identity. The mass-order critical physical localization follows directly from the accepted bounds (27); the separate new physical graph refinement has its own scope.

For a finite-child count after such a reduction, the spectral input (4) is now available below \(49/8\) from the actual theorem (37a). The resulting positive kernel observation (37e) still requires the explicit localization-constant margin (37b), a nonzero observation norm, and a genuine physical child factorization. The actual bulk count and continuous-label multiplicity also remain. None of these inputs is replaced by near commutation, a frozen background example, or an unproved zero-state assignment.

The exact own-unit ENTRY was read in full at the beginning of batch 60. Batch 59 is used as an accepted interface and was not re-audited. The canonical operator normalization and the stated portions of the accepted physical slow-form/native-lift sources were read to fix the conventions and scope. The new physical cluster-reconstruction source and the new native-count source were each read in full before importing precisely (29a) and (37a). Their linked older source proofs were not reopened. One existing helper derived the orthogonal coordinate, full Clifford/Gauss factorization and exact dilation; its complete new temporary derivation was read before integration. The finite-radius count criterion, critical IMS comparison, internal Yukawa-floor improvement, conditional product-kernel observation (37c)–(37e), and tightness theorem above are new derivations in this note. No external or numerical work was used, and no claim about the global child positive point spectrum was made.

## Subsequent development

The sixty-first batch adds a support-preserving canonical kernel/exterior observation and strict geometric rank descent. Its accompanying native threshold extension removes the numerical 49/8 gate from the finite-count step; actual internal physical factorization is still required. See the [new derivation](core-quadratic-cluster-observation.md).
