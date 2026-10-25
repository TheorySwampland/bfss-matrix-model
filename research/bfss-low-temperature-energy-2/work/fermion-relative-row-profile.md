# Fermion relative row profile

The actual offblock Yukawa multiplier has a pointwise relative form bound against the complete scalar-center fermion excitation Hamiltonian. Its coefficient is an explicit sum of inverse two-fermion energies around color triangles, rather than the inverse of the smallest root gap. The estimate retains the full fermion module, including every zero-frequency internal fermion.

Two consequences are available. An inverse-length row profile and a matrix operator-norm tube give a rank-uniform scalar remainder. More directly, the actual residual of a nearest commuting tuple has a weak-root Yukawa bound of order \(n^2R\), where \(R\) is the weak-root threshold, with no center-density hypothesis. The weak-root nonlinear bosonic potential is not removed by either conclusion.

The [entry](../ENTRY.md), [input authority](../input/README.md), and [question](../input/21-bfss-low-temperature-energy.md) were read in full. The Markdown style skill was applied. The scalar-center spectrum is the exact one recorded in [single-spinor normal mass](single-spinor-normal-mass.md). The proof below is a new finite-dimensional fermion argument without independent review. It assumes neither a frozen quasifree state nor fast–slow factorization.

## Trace-norm lemma

Let \(A=A^*\) and \(B=B^*\) be finite Hermitian matrices, and let \(P_0\) project onto \(\ker A\). Suppose \(P_0BP_0=0\). In an eigenbasis of \(|A|\), with eigenvalues \(r_i\ge0\), define

\[
\mathcal Q_{|A|}(B)
=\sum_{i,j:\,r_i+r_j>0}\frac{|B_{ij}|^2}{r_i+r_j}.
\tag{1}
\]

Equivalently this is \(\operatorname{Tr}[B\mathcal L_{|A|}^{\dagger}(B)]\), where \(\mathcal L_R(X)=RX+XR\), and its inverse is zero on the zero-zero block. Then

\[
\boxed{
\operatorname{Tr}|A+B|-\operatorname{Tr}|A|
-\operatorname{Tr}(\operatorname{sign}(A)B)
\le\mathcal Q_{|A|}(B).
}
\tag{2}
\]

No bound on \(\lVert B\rVert/\min|\operatorname{spec}A|\) is required. In particular, exact zero modes do not require an additional linear-in-\(B\) remainder under the displayed zero-zero-block hypothesis.

To prove (2), write \(J=\operatorname{sign}A\), taking \(J=0\) on the kernel, and put \(R=|A|\). Use the finite-dimensional variational formula
\(\operatorname{Tr}|A+B|=\sup_{Q=Q^*,\,-1\preceq Q\preceq1}\operatorname{Tr}Q(A+B)\).
For any such contraction \(Q\), put \(D=Q-J\). Since \(Q^2\preceq1\), \(J\) commutes with \(R\), and \(RJ^2=R\),

\[
\begin{aligned}
\operatorname{Tr}(RD^2)
&\le2\operatorname{Tr}R-\operatorname{Tr}R(QJ+JQ)\\
&=2\bigl[\operatorname{Tr}|A|-\operatorname{Tr}(QA)\bigr].
\end{aligned}
\tag{3}
\]

Hermiticity of \(D\) gives
\(\operatorname{Tr}(RD^2)=\frac12\sum_{i,j}(r_i+r_j)|D_{ij}|^2\).
The weighted scalar quadratic inequality therefore gives

\[
\operatorname{Tr}(DB)
\le\frac14\sum_{i,j}(r_i+r_j)|D_{ij}|^2
+\sum_{i,j:\,r_i+r_j>0}\frac{|B_{ij}|^2}{r_i+r_j}.
\tag{4}
\]

The zero-denominator coefficients of \(B\) vanish by hypothesis. The first term in (4) cancels the loss in (3). Taking the supremum over \(Q\) proves (2), while retaining all noncommutativity.

## Quadratic fermion consequence

Let \(\chi\) be a finite even number of real Majoranas satisfying \(\{\chi_a,\chi_b\}=\delta_{ab}\). For a real skew matrix \(A\), write

\[
\mathcal F(iA)=\frac i2\chi^{\mathsf T}A\chi.
\tag{5}
\]

The Hermitian one-particle matrix \(h=iA\) has eigenvalues \(\pm\omega_j\). Orthogonal normal form gives
\(\mathcal F(h)=\sum_j\omega_j(c_j^\dagger c_j-1/2)\).
Hence its lowest many-fermion energy is exactly
\(-\operatorname{Tr}|h|/4\), including zero frequencies. Define

\[
K_F(h)=\mathcal F(h)+\frac14\operatorname{Tr}|h|\succeq0.
\tag{6}
\]

Let \(h,v\) be of this real-skew type and assume

\[
P_0vP_0=0,
\qquad
\operatorname{Tr}(\operatorname{sign}(h)v)=0.
\tag{7}
\]

For every \(\delta>0\), linearity and the exact lowest-energy formula give

\[
\mathcal F(v)+\delta K_F(h)
\succeq-\frac14\bigl[
\operatorname{Tr}|\delta h+v|-\delta\operatorname{Tr}|h|
\bigr].
\tag{8}
\]

Applying (2), and then replacing \(v\) by \(-v\), proves the full fermion form bound

\[
\boxed{
\pm\mathcal F(v)
\preceq\delta K_F(h)
+\frac1{4\delta}\mathcal Q_{|h|}(v).
}
\tag{9}
\]

This bounds the actual operator on every fermion state. Neither side has been replaced by its expectation in a reference ensemble. The denominators in \(\mathcal Q\) are sums of positive one-particle excitation energies.

## Scalar center and color triangle

Let \(C_I=\operatorname{diag}(c_1^I,\ldots,c_n^I)\), \(1\le I\le9\), be traceless scalar centers. Coincident joint vectors are allowed. Set

\[
r_{ab}=|c_a-c_b|\ge0.
\tag{10}
\]

Assume that \(Y_I\) is Hermitian and offblock for the coincidence partition:
\((Y_I)_{ab}=0\) whenever \(c_a=c_b\). In particular every \(Y_I\) has zero diagonal. Spatial normality is allowed but is not needed for this estimate. Let \(h\) and \(v\) be the one-particle Hermitian matrices for the actual BFSS Yukawa multipliers \(F_C\) and \(F_Y\). Up to the harmless common sign convention,

\[
h=-\sum_I\Gamma^I\otimes\operatorname{ad}_{C_I},
\qquad
v=-\sum_I\Gamma^I\otimes\operatorname{ad}_{Y_I},
\tag{11}
\]

where \(\operatorname{ad}_X(Z)=[X,Z]\) on the complexification of the trace-orthonormal real color space. The real Majorana one-particle dimension is \(16(n^2-1)\). On the root vector \(E_{ab}\), \(|h|=r_{ab}I_{16}\); its kernel is the full block-diagonal color algebra times all sixteen spin components. Thus

\[
\frac14\operatorname{Tr}|h|=8\sum_{a<b}r_{ab},
\qquad
K_F=F_C+8\sum_{a<b}r_{ab}.
\tag{12}
\]

The hypotheses (7) hold exactly. The commutator with an offblock \(Y_I\) maps block-diagonal color matrices into the offblock color space, proving \(P_0vP_0=0\). Moreover, the diagonal root-color matrix element of \(\operatorname{ad}_{Y_I}\) is \((Y_I)_{aa}-(Y_I)_{bb}=0\). Since \(\operatorname{sign}(h)\) is block diagonal on each nonzero root-color space, the first-order trace vanishes.

For \(r_{ab}>0\), define

\[
\kappa_{ab}
=\sum_{c\ne a,b}\frac1{r_{ac}+r_{bc}}+\frac2{r_{ab}}.
\tag{13}
\]

Every denominator in the sum is positive: the triangle inequality gives \(r_{ac}+r_{bc}\ge r_{ab}>0\), even if one of the first two lengths vanishes. The exact weighted trace in (9) is

\[
\boxed{
\mathcal Q_{|h|}(v)
=32\sum_I\sum_{a\ne b:\,r_{ab}>0}
|(Y_I)_{ab}|^2\kappa_{ab}.
}
\tag{14}
\]

Here is the color and spin accounting. Since \(|h|\) is scalar in the sixteen spin components on each color root, the trace identity
\(\operatorname{Tr}(\Gamma^I\Gamma^J)=16\delta_{IJ}\) removes all mixed spatial terms from (1). For three distinct colors, an entry \((Y_I)_{ab}\) couples \(E_{bc}\) with \(E_{ac}\), and \(E_{ca}\) with \(E_{cb}\). The two directed occurrences for each ordered \((a,b)\) give coefficient \(32\) and denominator \(r_{ac}+r_{bc}\). Reverse directed entries are already counted in the ordered sum. This also covers intermediate zero-frequency roots inside a coincidence block.

There is a separate root–Cartan contribution. If \(H_\ell\) is an orthonormal traceless diagonal color basis, then
\(\sum_\ell((H_\ell)_{aa}-(H_\ell)_{bb})^2=2\) for \(a\ne b\). The two directions of the root–Cartan transition therefore give coefficient \(64\) per ordered entry, divided by \(r_{ab}\). This is exactly the last term in (13)–(14). No diagonal or internal fermion has been omitted.

Equations (9) and (14) give the principal pointwise theorem:

\[
\boxed{
\pm F_Y
\preceq\delta K_F
+\frac8\delta\sum_I\sum_{a\ne b:\,r_{ab}>0}
|(Y_I)_{ab}|^2\kappa_{ab},
\qquad\delta>0.
}
\tag{15}
\]

The bound retains the actual normal coordinates and their color correlations. In particular, it estimates the original linear multiplier before any bosonic annihilation-square completion.

## Row profile and tube

Two deterministic bounds on the coefficient are useful. Put

\[
q_a=\sum_{b:\,r_{ab}>0}\frac1{r_{ab}}.
\]

Then

\[
\boxed{
\kappa_{ab}\le\frac n{r_{ab}},
\qquad
\kappa_{ab}\le q_a+q_b
\quad(r_{ab}>0).
}
\tag{16}
\]

The first uses \(r_{ac}+r_{bc}\ge r_{ab}\), with \(n-2\) third colors and the two Cartan terms. For the second, when both summands in a denominator are nonzero, use \((x+y)^{-1}\le x^{-1}+y^{-1}\). If one is zero, keep only the other reciprocal. The two excluded colors contribute exactly \(2/r_{ab}\) to \(q_a+q_b\). Thus both estimates also hold with collision blocks.

Suppose the cloud obeys the inverse-length row bound

\[
\max_a q_a\le A_1n/D.
\tag{17}
\]

Equation (15), symmetry in \(a,b\), and (16) give

\[
\pm F_Y
\preceq\delta K_F
+\frac{16}{\delta}\sum_a q_a\sum_I(Y_I^2)_{aa}
\preceq\delta K_F
+\frac{16A_1n}{\delta D}|Y|_{\mathrm{HS}}^2.
\tag{18}
\]

On the actual matrix tube \(\max_I\lVert Y_I\rVert_{\mathrm{op}}\le K\), one has \(|Y|_{\mathrm{HS}}^2\le9nK^2\), and hence

\[
\boxed{
\pm F_Y
\preceq\delta K_F
+\frac{144A_1}{\delta}\frac{n^2K^2}{D}.
}
\tag{19}
\]

The [dense cloud profile](dense-cloud-variance-profile.md) proves (17) for its specified nine-dimensional grid, uniformly in rank. Its local density criterion with exponent \(\nu>1\) likewise implies (17). Neither (18) nor (19) requires \(K\ll r_{\min}\). Exact collision blocks are compatible with these inequalities whenever their nonzero weighted row profile is bounded.

Let \(K_b\) be the nonnegative bosonic oscillator excitation operator in the same frozen fiber. Since (19) acts on the entire fermion module and is pointwise in \(Y\), it gives, on a Dirichlet tube where its hypotheses hold and for \(0<\delta<1\),

\[
K_b+K_F+F_Y
\succeq(1-\delta)(K_b+K_F)
-\frac{144A_1}{\delta}\frac{n^2K^2}{D}.
\tag{20}
\]

This is a comparison of the displayed quadratic reference plus the complete offblock Yukawa multiplier. All other nonlinear potential, moving-coordinate kinetic, and gauge terms in the actual local Hamiltonian must still be retained.

## Actual nearest-center weak root

There is a second consequence requiring no center-density assumption. Let \(C\) be an actual global Hilbert–Schmidt nearest commuting tuple to \(X\), and write \(Y=X-C\) in any common eigenbasis of \(C\). The [nearest-cluster residual theorem](nearest-cluster-residual-width.md) proves that \(Y\) is offblock for the coincidence partition and that, with
\(\mu_{ab}=\sum_I|(Y_I)_{ab}|^2\),

\[
\sum_{a,b:\,0<r_{ab}\le R}\mu_{ab}
\le C_9 nR^2,
\qquad
\sum_{a,b:\,0<r_{ab}\le R}\frac{\mu_{ab}}{r_{ab}}
\le2C_9 nR,
\qquad C_9=32(4/3)^9.
\tag{21}
\]

The second statement is the exponent-one layer-cake consequence of the first. Define \(Y^{\le R}\) by retaining exactly these matrix entries. It remains Hermitian and offblock. Applying the first bound in (16) to (15) proves

\[
\boxed{
\pm F_{Y^{\le R}}
\preceq\delta K_F(C)
+\frac{16C_9}{\delta}n^2R.
}
\tag{22}
\]

This is a pointwise full-fermion form inequality for the actual nearest-center residual. It covers all commuting collision strata and introduces neither a root-gap floor nor an unweighted count of weak roots. At fixed \(\delta>0\), its scalar cost tends to zero per \(n^2\) as \(R\downarrow0\). One may also choose \(\delta\downarrow0\) with \(R/\delta\to0\).

No smoothness of the root threshold or the nearest-center selector is required for (22), because every term here is a multiplication operator. If this decomposition is later used in a differential chart or an IMS partition, its derivative terms remain a separate task. In particular (22) does not remove the nonlinear weak-root bosonic potential.

## Actual-state scope

Equations (15), (18), and (22) can be integrated in any actual density matrix for which their nonnegative right sides have finite expectation. More generally, if \(C(X)\) and \(Y(X)\) are measurable equivariant fields satisfying the stated scalar-center decomposition, applying the pointwise inequality to the actual fermion-valued position density gives the corresponding bound with its actual \(K_F(C(X))\), row profile and residual coordinates. A scalar localization multiplier can be included on both sides. No factorization or replacement of that density is used, and no derivative of the selected center or its eigenframe is silently inserted or discarded.

The [matching obstruction](weighted-yukawa-matching-obstruction.md) excludes a rank-uniform scalar-plus-\(K_F\) bound on the weighted squared coefficient operator \(S_w/n\), even in the residual Cartan-neutral sector. The present theorem estimates the original Yukawa multiplier while retaining the actual coordinates. It therefore does not contradict that obstruction.

The result supplies the complete fermionic comparison for the displayed tube or weak-coordinate input. It does not prove an actual Gibbs cover with (17), control the strong-root coordinate remainder, or compare the entire nonlinear normal Hamiltonian. None of the ordered thermal limits or their low-temperature coefficient is established here.
