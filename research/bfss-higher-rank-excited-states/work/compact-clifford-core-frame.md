# Compact Clifford core frame

Date: 2026-10-14. Batch: 042. Status: a compact polynomial construction produces an exactly orthonormal full Clifford frame, with an exact physical Spin(9) and superspin completion, without assuming a Gram gap. Its compressed physical charges satisfy an exact scaled Clifford algebra. Their actual leakage is positive and $O(h^{4/3})$, while the two compressed Hamiltonian energies differ by $O(h^{8/3})$. The construction uses a fixed finite higher-graph estimate supplied in [compact core parity width](compact-core-parity-width.md). It does not make the finite core invariant under the physical charges or extend the existing high-row LAP to every completed ordinary sector. The deduction awaits independent review.

The unit [ENTRY](../ENTRY.md) was reread in full. Inputs are the actual smooth compact family in [core deformation](core-deformed-resonance-obstruction.md), the closed full charge algebra in [holomorphic physical supercharge](holomorphic-physical-supercharge.md), and the exact positive-energy Clifford and superspin actions in [superspin route](superspin-route.md). The construction below is applied to the actual BFSS differential charges; normalized charges are used to prove identities, then cleared from every final compact source.

## Fixed graph input

Suppress $h$ and write $P=P_h$. On the full physical Hilbert space let the sixteen self-adjoint charges satisfy

$$
Q_\alpha^2=P,\qquad
\{Q_\alpha,Q_\beta\}=2\delta_{\alpha\beta}P.
\tag{1}
$$

The prepared vector $u=u_h$ is physical, even, of ordinary type $\lambda_0=(6,6,6,0)$ and canonical conjugation sign minus. It is smooth and supported in one fixed compact set. Set

$$
\|u\|=1,\qquad
\lambda=\langle u,Pu\rangle\in[1/2,3/2],\qquad
\epsilon_j=\|P^j(P-\lambda)u\|.
\tag{2}
$$

The finite input needed below is

$$
\epsilon_0+\epsilon_8=O(h^{4/3}).
\tag{3}
$$

It is stronger than the original $L^2$ quasimode residual alone. The companion note proves (3) for the actual fixed-profile compact semiclassical transfer. Compact smoothness puts $u$ in every fixed charge and Hamiltonian power domain; the uniform estimate in (3) supplies the quantitative control. For example, spectral calculus gives

$$
\|P^{15/2}(P-\lambda)u\|
\le\epsilon_0+\epsilon_8.
\tag{4}
$$

All constants below may depend on the fixed ordinary representation and the fixed profile. They do not depend on an uncomputed Gram eigenvalue.

## Occupation projection and compact clearing

On the positive spectral space write $c_\alpha=P^{-1/2}Q_\alpha$ for the bounded normalized charges. They satisfy the exact Clifford relations and commute with $P$. Put

$$
j_r=i c_{2r-1}c_{2r},\qquad
\pi_\varepsilon=\prod_{r=1}^8\frac{I+\varepsilon_rj_r}{2},
\qquad \varepsilon\in\{\pm1\}^8.
\tag{5}
$$

These are the 256 mutually orthogonal rank-one occupation projections in the active Clifford factor. They sum to the identity on positive spectral support. They are nonlocal physical operators; compact support is not asserted for $\pi_\varepsilon u$.

The homogeneous polynomial

$$
B_\varepsilon
=2^{-8}\prod_{r=1}^8
\bigl(P+\varepsilon_r iQ_{2r-1}Q_{2r}\bigr)
=P^8\pi_\varepsilon
\tag{6}
$$

has differential order sixteen and preserves smooth compact support. Its factors commute on the physical smooth core. For a subset $I\subset\{1,\ldots,8\}$, let $c_I$ and $Q_I$ denote the ordered products of the odd-index generators $c_{2r-1}$ and $Q_{2r-1}$ with $r\in I$. They take $\pi_\varepsilon$ into distinct occupation projections as $I$ varies.

There is a useful explicit polynomial reduction. If $k=|I|$, then

$$
Q_IB_\varepsilon=P^kL_I,
\qquad
L_I=2^{-8}
\prod_{r\in I}^{\longrightarrow}
\bigl(Q_{2r-1}+\varepsilon_r iQ_{2r}\bigr)
\prod_{r\notin I}
\bigl(P+\varepsilon_r iQ_{2r-1}Q_{2r}\bigr).
\tag{7}
$$

The arrow fixes the same order as $Q_I$. Indeed $Q_{2r-1}(P+\varepsilon_r iQ_{2r-1}Q_{2r})=P(Q_{2r-1}+\varepsilon_r iQ_{2r})$, and the other even factors commute with this charge. Consequently

$$
P^{\lfloor k/2\rfloor}L_Iu
=\begin{cases}
P^8c_I\pi_\varepsilon u,&k\text{ even},\\
P^{15/2}c_I\pi_\varepsilon u,&k\text{ odd}.
\end{cases}
\tag{8}
$$

The left side is local and compactly supported, of differential order sixteen in the even case and fifteen in the odd case. Thus the half-integer power on the right is an identity for a local polynomial vector, not an instruction to apply a nonlocal filter to $u$.

## Exact symmetry completion

The exact positive-energy factorization is $\mathscr H^+\simeq S_{256}\otimes\mathscr K$, with $P=I\otimes p$. Write $V_c(g)$ for the even Clifford implementation of Spin(9), $U(g)$ for physical rotations, and

$$
W(g)=V_c(g)^{-1}U(g)
\tag{9}
$$

for superspin. It commutes with every $c_\alpha$ and with $P$. Only finitely many superspin types can occur in $u$:

$$
\mathcal K_0
=\{\kappa:\operatorname{Hom}_{\operatorname{Spin}(9)}
(V_{\lambda_0},S_{256}\otimes V_\kappa)\ne0\}.
\tag{10}
$$

The finite tensor-support bound from $S_{256}=44\oplus84\oplus128$ makes this set finite and independent of $h$. Extra types with zero actual component cause no difficulty. For each $\kappa$, let $E^\kappa_{ab}$ be the superspin matrix units:

$$
E^\kappa_{ab}
=d_\kappa\int_{\operatorname{Spin}(9)}
\overline{D^\kappa_{ab}(g)}W(g)\,dg,
\quad
(E^\kappa_{ab})^*=E^\kappa_{ba},
\quad
E^\kappa_{ab}E^\nu_{cd}
=\delta_{\kappa\nu}\delta_{bc}E^\kappa_{ad}.
\tag{11}
$$

Fix a nonzero component indexed by $(\varepsilon,\kappa,b)$ and put

$$
z=\pi_\varepsilon E^\kappa_{bb}u,
\qquad
m_a=E^\kappa_{ab}\pi_\varepsilon u,
\qquad
M_r=\langle z,P^rz\rangle.
\tag{12}
$$

The matrix-unit identities give, whenever the moment is finite,

$$
\langle m_a,P^rm_c\rangle=\delta_{ac}M_r.
\tag{13}
$$

Define the $256d_\kappa$ source vectors

$$
t_{I,a}=\begin{cases}
P^8c_Im_a,&|I|\text{ even},\\
P^{15/2}c_Im_a,&|I|\text{ odd}.
\end{cases}
\tag{14}
$$

Each is again smooth and compactly supported. To check this despite (11), insert (9) into the Haar integral. The factor $c_I\pi_\varepsilon V_c(g)^{-1}$ belongs to the even Clifford algebra for even $|I|$ and to the odd part for odd $|I|$. Its expansion therefore contains only Clifford words of even degree at most sixteen or odd degree at most fifteen, respectively. The identities

$$
P^8c_{\alpha_1}\cdots c_{\alpha_\ell}
=P^{8-\ell/2}Q_{\alpha_1}\cdots Q_{\alpha_\ell}
\quad(\ell\text{ even}),
$$
$$
P^{15/2}c_{\alpha_1}\cdots c_{\alpha_\ell}
=P^{(15-\ell)/2}Q_{\alpha_1}\cdots Q_{\alpha_\ell}
\quad(\ell\text{ odd})
\tag{15}
$$

have only nonnegative integer powers of $P$. Thus (14) is a finite polynomial charge combination, Haar-averaged against the physically rotated compact vector $U(g)u$. All supports lie in one fixed invariant compact ball. Gauge invariance and canonical conjugation sign minus are preserved.

The span of (14) is invariant under $W$ and under $V_c$, hence under the full physical $U$. The even Clifford rotation preserves chirality, so the two powers of $P$ in (14) cause no failure of this invariance. Its physical representation is the complete $S_{256}\otimes V_\kappa$, with both physical fermion parities retained. Which active chirality has even physical parity also depends on the central superspin sign; this does not change any dimension or formula below.

## Selection and exact Gram

The projections $\pi_\varepsilon E^\kappa_{bb}$ are mutually orthogonal and sum to the identity on the positive support of $u$. Let

$$
L=256\sum_{\kappa\in\mathcal K_0}d_\kappa<\infty.
\tag{16}
$$

Their energy moments satisfy

$$
\sum_{\varepsilon,\kappa,b}M_{16}
=\|P^8u\|^2\ge\lambda^{16}.
\tag{17}
$$

The last inequality is Jensen's inequality for the normalized spectral measure of $u$. Choose an index with maximal $M_{16}$. Then

$$
n_E:=\sqrt{M_{16}}\ge\frac{\lambda^8}{\sqrt L}.
\tag{18}
$$

This selection can be made using the norms of the finitely many compact vectors in (14); it does not require a nonlocal source to be retained. For $n_O:=\sqrt{M_{15}}$, the elementary spectral inequality $|\sqrt t-\sqrt\lambda|\le|t-\lambda|/\sqrt\lambda$ gives

$$
|n_E-\sqrt\lambda n_O|
\le\lambda^{-1/2}(\epsilon_0+\epsilon_8),
\qquad
n_O\ge\frac{n_E}{\sqrt\lambda}
-\frac{\epsilon_0+\epsilon_8}{\lambda}.
\tag{19}
$$

Hence both normalizations have positive lower bounds independent of small $h$. There are only finitely many choices of $(\varepsilon,\kappa,b)$, so a subsequence can keep the selected superspin type and indices fixed if needed.

Occupation orthogonality and (13) show that the Gram matrix of (14) is exactly diagonal, with entries $M_{16}$ in the even slots and $M_{15}$ in the odd slots. Therefore

$$
e_{I,a}=t_{I,a}/n_E\quad(|I|\text{ even}),
\qquad
e_{I,a}=t_{I,a}/n_O\quad(|I|\text{ odd})
\tag{20}
$$

is an exactly orthonormal physical frame. No numerical Gram inversion or unproved lower singular value occurs.

## Exact compressed charge and leakage

Let $J$ be the isometry with columns (20), let $\Pi=JJ^*$, and let $\Pi_E,\Pi_O$ denote the two parity projections on its coefficient space. The occupation basis gives fixed self-adjoint Clifford matrices $\Gamma_\alpha$ with $\{\Gamma_\alpha,\Gamma_\beta\}=2\delta_{\alpha\beta}I$; the superspin carrier factor is implicit. Define

$$
a^2=\frac{M_{16}}{M_{15}},
\qquad
\Delta=\frac{M_{17}}{M_{16}}-\frac{M_{16}}{M_{15}}\ge0.
\tag{21}
$$

The exact raw-charge action is

$$
Q_\alpha J\Pi_O=aJ\Gamma_\alpha\Pi_O,
\qquad
Q_\alpha J\Pi_E=a^{-1}PJ\Gamma_\alpha\Pi_E.
\tag{22}
$$

Consequently

$$
\boxed{
T_\alpha:=J^*Q_\alpha J=a\Gamma_\alpha,
\qquad
D:=J^*PJ=a^2I+\Delta\Pi_E.
}
\tag{23}
$$

The compressed physical charges therefore satisfy an exact scaled Clifford algebra, while their squares differ from the compressed Hamiltonian:

$$
\{T_\alpha,T_\beta\}=2\delta_{\alpha\beta}a^2I,
\qquad
D-T_\alpha^2=\Delta\Pi_E.
\tag{24}
$$

Put $R_\alpha=(1-\Pi)Q_\alpha J$. Equation (22) shows that it vanishes on odd coefficients and gives

$$
\boxed{
R_\alpha^*R_\alpha=\Delta\Pi_E,
\qquad
\|R_\alpha\|=\|[Q_\alpha,\Pi]\|=\sqrt\Delta.
}
\tag{25}
$$

The commutator denotes its bounded finite-rank extension. The positive defect has the precise variance meaning

$$
\Delta
=\frac{\operatorname{Var}_{b_O}(p)}{a^2},
\qquad
b_O=\frac{P^{15/2}z}{n_O},
\qquad
\langle b_O,Pb_O\rangle=a^2.
\tag{26}
$$

Here the formula can be read in the full occupation/carrier component or in its multiplicity factor. By (3), (4), and (19),

$$
|a^2-\lambda|=O(h^{4/3}),
\qquad
0\le\Delta=O(h^{8/3}),
\qquad
\|(P-\lambda)J\|=O(h^{4/3}).
\tag{27}
$$

For the last bound, the squared residual Gram is again diagonal by (13) and occupation orthogonality; its entries are bounded by $\epsilon_8^2/n_E^2$ or $(\epsilon_0+\epsilon_8)^2/n_O^2$. Thus no frame-dimension loss or hidden Gram constant is needed. In particular the Hamiltonian coupling $(1-\Pi)PJ$ is $O(h^{4/3})$ and compactly supported.

## Domain and spectral scope

All retained vectors are in the actual smooth compact physical core. Applying any fixed finite word of the physical differential charges is legitimate and preserves compact support. This avoids the boundary jump of the zero-extended Dirichlet core. The normalized $c_\alpha$ remain nonlocal: (14) does not assert that they preserve compact support, and the physical $Q_\alpha$ do not preserve the finite core when $\Delta>0$.

Indeed $\Delta$ is strictly positive for every nonzero frame constructed here. If it vanished, (26) would make a nonzero compact vector an exact positive-energy eigenvector. The actual BFSS Hamiltonian is an elliptic matrix differential operator with analytic polynomial coefficients. Local analytic elliptic regularity and vanishing outside the compact support exclude such a vector. More generally, any nonzero finite compact-smooth subspace exactly invariant under all physical charges would be invariant under $P$ and would contain a compact eigenvector, giving the same contradiction.

The completed ordinary representation requires attention. The finite tensor bound gives only $\kappa_3\ge4$ from $\lambda_{0,3}=6$, and completing $S_{256}\otimes V_\kappa$ can have ordinary constituents with third coordinate as low as two. The previous admitted-sector condition that every ordinary third row exceed four is therefore not automatic. All constituents of the selected complete multiplet must be retained; the old one-charge high-row LAP cannot silently be reused for this larger space.

The [parity-width consequence](compact-core-parity-width.md) uses the exact relation between the two parity profiles in (14) to correlate their full physical resolvent and Feshbach blocks wherever the actual boundary values or continuations exist. The compact frame, its explicit normalization, and its small charge leakage supply no independent inverse bound and do not establish an eigenvalue or a resonance.
