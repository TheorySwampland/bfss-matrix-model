# SU(4) nested inner energy return

Date: 2026-10-20. Batch: 061. Status: an exact obstruction to an ordinary high-inner-energy return estimate, a smooth penalty-preserving enlargement which retains each selected atomic tail, and a uniformly invertible high-physical-child-energy reduction with an exact selected inverse for its retained low block. The latter retains the complete coupled low-child spectral space, including any atoms approaching zero and the continuum. The selected product inverse has the established total-weight bound and norm continuity for $s>1$. The actual parent reference-to-product and seam comparison remains open. The unit [entry](../ENTRY.md) was read in full. These deductions await independent review.

The physical reference and source map are fixed as in [inherited threshold return](su4-inherited-threshold-return.md). Write

$$
b=h_3=H_3+CC^*,\qquad C=\mathcal J_3,\qquad H_3\ge0,
\tag{1}
$$

and retain the complete product

$$
B=b\otimes1+1\otimes T_y,\qquad
\widehat C=C\otimes1_y,\qquad
M_{31}(z)=1-\widehat C^*(B-z)^{-1}\widehat C.
\tag{2}
$$

The coordinate space of $C$ includes every inherited leaf center and the finite $B_3$ coordinate. Its ordinary inner energy is $d$, equal to $T_x+m$ on a leaf coordinate and a fixed positive matrix on a finite coordinate. The exterior spectator is nine-dimensional. All physical symmetry restrictions are kept.

The [energy reduction](su4-return-energy-reduction.md) already controls high exterior energy in the actual $31$ row. Its proposed product inheritance estimate would additionally need an unweighted bound on the high-inner compression of (2). The following obstruction concerns that specific proposed estimate.

## Atomic obstruction

Let $P_\lambda=\mathbf1_{\{\lambda\}}(b)$ be a nonzero child atom and put $q_L=\mathbf1_{(L,\infty)}(d)$. Define

$$
A_{\lambda,L}=q_LC^*P_\lambda Cq_L\ge0.
\tag{3}
$$

Fix $E\ge\lambda$ and an exterior kinetic cutoff
$\Pi_T=\mathbf1_{[0,T]}(T_y)$ with $T>E-\lambda$ and $T>0$. For $\epsilon>0$,

$$
\boxed{
\left\|
(q_L\otimes\Pi_T)\widehat C^*
(B-E-i\epsilon)^{-1}\widehat C
(q_L\otimes\Pi_T)
\right\|
\ge \frac{\|A_{\lambda,L}\|}{\epsilon}.
}
\tag{4}
$$

To prove this, Fourier transform the exterior coordinate. The imaginary part of the fiber resolvent is positive, and its atomic contribution is

$$
\frac{\epsilon}
{(\lambda+\tau(p)-E)^2+\epsilon^2}\,A_{\lambda,L},
\qquad \tau(p)=\tfrac12|p|^2
\tag{5}
$$

after the fixed trace-metric normalization. Every other child spectral contribution has nonnegative imaginary part and therefore cannot cancel (5). The essential supremum of its scalar coefficient on $\tau(p)\le T$ is $1/\epsilon$, including when $E=\lambda$ at the endpoint $\tau=0$. Taking a coordinate vector approaching the top of $A_{\lambda,L}$ proves (4).

Consequently an arbitrarily small but nonzero high-inner atomic tail prevents uniform unweighted boundedness, and hence prevents a small-norm Neumann elimination, for every finite $L$ at which that tail survives. Smoothness or rapid spatial decay of an individual atom does not imply exact inner momentum band limitation.

This is an exact conditional obstruction for the actual complete product (2), not an assertion that an unproved BFSS atom exists. The reference construction removes the atom at the prescribed target $\tau$; it does not remove every lower positive $b$ atom. No available statement forces
$q_LC^*P_\lambda=0$
for each such lower atom.

Zero is different. Positivity in (1) gives

$$
\|C^*\phi\|^2\le\langle\phi,b\phi\rangle,
\qquad
\boxed{C^*P_0=0.}
\tag{6}
$$

Thus a zero atom of the modified child is exactly absent from this source return. More generally

$$
\|C^*\mathbf1_{[0,\delta]}(b)\|\le\sqrt\delta.
\tag{7}
$$

Equation (7) does not resolve possible positive atoms approaching zero: each nonzero residue in that band still has its own exterior on-shell factor (4). Compact positive-energy Mourre estimates give finite multiplicity and local finiteness away from zero; they do not alone make the complete coupled atom list below a ceiling finite.

## Smooth coordinate enlargement

A sharp $q_L$ can lose spatial moments when it cuts a Fourier sphere. Use a smooth exact two-column decomposition instead.

Choose a real smooth function $\alpha$ which is zero on $(-\infty,1]$, is $\pi/2$ on $[2,\infty)$, and is constant near the endpoints of its transition. Set

$$
a_L=\cos\alpha(d/L),\qquad
\theta_L=\sin\alpha(d/L),\qquad
V_L=\binom{a_L}{\theta_L}.
\tag{8}
$$

Then $a_L^2+\theta_L^2=1$ and $V_L^*V_L=1$. Replace the coordinate space by two copies and the source row by

$$
\widetilde C=(Ca_L,\ C\theta_L)=CV_L^*.
\tag{9}
$$

This preserves the actual penalty exactly:

$$
\boxed{\widetilde C\widetilde C^*=CC^*.}
\tag{10}
$$

For every nonreal $z$, with spectator identities suppressed,

$$
\boxed{
\widetilde M(z)
=1-\widetilde C^*(B-z)^{-1}\widetilde C
=(1-V_LV_L^*)+V_LM_{31}(z)V_L^*.
}
\tag{11}
$$

In particular the redundant orthogonal complement carries the identity. The enlarged Gram operator is

$$
\widetilde\Gamma=
\begin{pmatrix}
a_LC^*Ca_L&a_LC^*C\theta_L\\
\theta_LC^*Ca_L&\theta_LC^*C\theta_L
\end{pmatrix}.
\tag{12}
$$

Its cross entries stay in their displayed slots. Equation (10) is not permission to diagonalize (12).

For the actual inherited leaf coordinates, $d=T_x+m$, so $a_L$ and $\theta_L-1$ are smooth compactly supported Fourier multipliers. At each fixed $L$ their kernels are rapidly decreasing. They preserve every already available finite position moment and local differential graph. The finite child coordinate is annihilated by $\theta_L$ for sufficiently large $L$. No new moment of a child eigenvector follows merely from this smooth functional calculus.

## Exact atomic tail block

Let $P$ be a finite spectral projection formed from a selected set of actual positive $b$ atoms, with complete multiplicities. It is reducing for $b$ and compatible with the physical symmetry. Define

$$
W_L=\theta_LC^*P,\qquad
\mathscr F_L=\operatorname{Ran}W_L,\qquad
p_L=\mathbf1_{\mathscr F_L},\qquad
r_L=1-p_L.
\tag{13}
$$

The range is finite dimensional and closed. An explicit formula, with the Moore--Penrose inverse on the finite atom space, is

$$
p_L=W_L(W_L^*W_L)^\dagger W_L^*.
\tag{14}
$$

Split only the second copy in (9). The three exact source columns are

$$
C_{\rm low}=Ca_L,\qquad
C_{\rm at}=C\theta_L\big|_{\mathscr F_L},\qquad
C_{\rm rem}=C\theta_L\big|_{r_L\mathscr C_3}.
\tag{15}
$$

They obey

$$
\begin{aligned}
CC^*
&=C_{\rm low}C_{\rm low}^*
+C_{\rm at}C_{\rm at}^*
+C_{\rm rem}C_{\rm rem}^*,\\
\boxed{PC_{\rm rem}=0.}
\end{aligned}
\tag{16}
$$

The first line follows from (10) and $p_L+r_L=1$. The second is the adjoint of $r_L\theta_LC^*P=0$.

Thus the selected atomic part of
$C_i^*(B-z)^{-1}C_j$
vanishes whenever either index is the remainder. This removes its poles from both the remainder diagonal and every cross entry involving that remainder. It does not merely remove the diagonal residue after a Gram approximation.

The retained tail block is
$\mathscr F_L\otimes L^2_y$.
Its child rank is finite; its parent dimension is infinite. The low coordinate copy is retained as well. All remaining cross-Gram entries among these three source columns are part of the exact enlarged return.

This construction is available for every finite atom set. If infinitely many coupled atoms below the target are possible, replacing $\mathscr F_L$ by the closed span of all their tails gives an exact Hilbert-space orthogonal decomposition, but the retained block need not have finite child rank or preserve spatial weights. It cannot be called a finite border without an additional finiteness theorem.

## Full child self-energy

The retained coordinate space $\mathscr F_L$ is built from tails of $C^*P$; it is not a reducing eigenspace of $b$. Put $D_{\rm at}=C_{\rm at}$ and write the finite selected atom projection as $P=\sum_jP_{\lambda_j}$. Its exact diagonal return block is

$$
\begin{aligned}
M_{\rm at,at}(z)
={}&1
-\sum_j
(P_{\lambda_j}D_{\rm at})^*
(\lambda_j+T_y-z)^{-1}
(P_{\lambda_j}D_{\rm at})\\
&-D_{\rm at}^*(1-P)
(b+T_y-z)^{-1}
(1-P)D_{\rm at}.
\end{aligned}
\tag{17}
$$

The last line is its full complementary child self-energy, including the child continuum and every unselected atom. It is not replaced by a constant finite matrix. The corresponding low-copy/tail cross blocks have the same complete spectral decomposition. The atom-remainder contribution is zero by (16), but the complementary self-energy cross term generally remains.

Even the source image of a finite atom space need not be invariant under the atom energy matrix when some couplings have been removed. Compressing that matrix and then inverting would generally differ from compressing its resolvent. Equation (17) keeps the resolvent in the correct order.

## Spatial condition on the tail block

Let $X_s$ be the coordinate space with a fixed positive position weight $\varrho^s$. If

$$
\operatorname{Ran}(C^*P)\subset X_s,
\tag{18}
$$

then smoothness of $\theta_L$ gives $\mathscr F_L\subset X_s$. At each fixed $L$, an orthonormal basis $v_1,\ldots,v_N$ of $\mathscr F_L$ therefore gives bounded weighted extensions of

$$
p_Lu=\sum_{\nu=1}^N v_\nu\langle v_\nu,u\rangle.
\tag{19}
$$

In particular $p_L$ is bounded on $X_s$ and on its reflected space $X_{-s}$, and $X_{-s}\to X_s$ when both moments in (19) are used. The constants depend on the actual spanning vectors and their finite Gram normalization.

The actual cut extraction transfers a physical $s$-moment of the selected $b$ eigenvectors to (18), because its retained center radius is bounded by the physical radius on the cut tube. This does not prove that those modified-child eigenvectors have that moment. The original $H_3$ eigenvector theorem cannot silently be substituted for a theorem about $b=H_3+CC^*$.

Thus this note makes no unconditional assertion of two or more spatial moments for $p_L$. Those moments must be supplied at the order demanded by a later source construction. Finite rank alone is insufficient. Nor is a bound uniform as $L\to\infty$ asserted: the nonzero singular values of $W_L$ may approach zero, making the normalization in (14) large. One may choose $L$ and then retain its exact finite block, provided the required fixed-$L$ moments are proved.

## Physical child energy reduction

There is a different exact reduction that handles all coupled low child energies at once and gives an unconditional small high block in the unweighted product Hilbert space. It retains an infinite low-child space when necessary.

Fix an upper target energy $E_{\max}$ and choose

$$
A_0>E_{\max}+2\|C\|^2,\qquad A_1>A_0.
\tag{20}
$$

Choose smooth real functions $\eta,\zeta$ with

$$
\eta^2+\zeta^2=1,\qquad
\eta=1,\ \zeta=0\ \text{on }[0,A_0],\qquad
\eta=0,\ \zeta=1\ \text{on }[A_1,\infty).
\tag{21}
$$

They can again be chosen as cosine and sine of one smooth transition. Put

$$
C_\ell=\eta(b)C,\qquad C_h=\zeta(b)C.
\tag{22}
$$

These are a spectral decomposition inside the return formula, not new independent physical penalty columns. In general $CC^*$ is not equal to $C_\ell C_\ell^*+C_hC_h^*$; no such replacement is made.

Since the spectral factors commute with the complete product resolvent, there is instead the exact identity

$$
C^*(b+T_y-z)^{-1}C
=C_\ell^*(b+T_y-z)^{-1}C_\ell
+C_h^*(b+T_y-z)^{-1}C_h.
\tag{23}
$$

Define

$$
\mathcal A_h(z)
=1-C_h^*(b+T_y-z)^{-1}C_h.
\tag{24}
$$

On the high factor, $b\ge A_0$ and $T_y\ge0$. Therefore, uniformly for $\operatorname{Re}z\le E_{\max}$,

$$
\boxed{
\|1-\mathcal A_h(z)\|
\le\kappa:=
\frac{\|C\|^2}{A_0-E_{\max}}<\frac12,
\qquad
\|\mathcal A_h(z)^{-1}\|\le(1-\kappa)^{-1}.
}
\tag{25}
$$

The high factor has an ordinary norm-holomorphic continuation through the target real interval; no boundary LAP is needed for (25). Its real value is self-adjoint and positive. Every fixed energy derivative has a bounded gap estimate, and the reflected identity
$\mathcal A_h(z)^*=\mathcal A_h(\bar z)$
is exact. The full outer spectator is retained.

For the low factor, take the closed reducing cyclic subspace

$$
\mathscr K_\ell
=\overline{\operatorname{span}}
\{\,\mathbf1_\Delta(b)\eta(b)Cu:
u\in\mathscr C_3,\ \Delta\text{ Borel}\,\}.
\tag{26}
$$

The restriction $b_\ell=b|_{\mathscr K_\ell}$ is bounded by $A_1$. This space contains the complete coupled low-child continuum and all coupled atoms in that band; it need not be finite dimensional. It excludes the inactive zero eigenspace by (6). Let $B_\ell=b_\ell+T_y$ and view $C_\ell$ as mapping into $\mathscr K_\ell$.

The exact bordered equation is

$$
\boxed{
\begin{pmatrix}
\mathcal A_h(z)&-C_\ell^*\\
-C_\ell&B_\ell-z
\end{pmatrix}
\binom{x}{v}
=\binom{f}{0}.
}
\tag{27}
$$

For nonreal $z$, eliminating $v$ gives precisely $M_{31}(z)x=f$, by (23). Conversely every solution of that return equation gives
$v=(B_\ell-z)^{-1}C_\ell x$.
The source map, penalty, and coordinate Gram of the original problem have not changed.

Eliminating the uniformly invertible upper block gives the low-child equation

$$
\boxed{
\left[
B_\ell-z-C_\ell\mathcal A_h(z)^{-1}C_\ell^*
\right]v
=C_\ell\mathcal A_h(z)^{-1}f,
\qquad
x=\mathcal A_h(z)^{-1}(f+C_\ell^*v).
}
\tag{28}
$$

This is a concrete energy-adapted reduction. Every potentially on-shell child energy stays in (28), including every lower atom and the continuum. Its self-energy retains its exact dependence on the exterior kinetic operator and on $z$. No ordinary inner-momentum support assertion is used.

With a sharp physical spectral split at a level $A>E_{\max}+\|C\|^2$, the same algebra is also the usual physical Feshbach reduction of
$H_3+T_y=b+T_y-CC^*$:
the high physical block is strictly positive above the target, and its Schur complement is the sharp analogue of (28). The smooth formulation (21)--(28) is useful for source maps because $\eta(b)$ preserves the already established finite spatial weights by the modified-child scalar calculus.

Equation (28) by itself is not a bounded unweighted inverse of the retained low block at the real energy. The next calculation supplies fixed spatial weights for the coercive inverse; the subsequent exact identity selects the low-block inverse through the complete original child product.

## Weighted coercive inverse

Let $\rho_c$ be the total coordinate radius, including the outer spectator, and $\rho_p$ the corresponding physical product radius. The actual cut leaf columns and prescribed finite probe columns have bounded fixed iterated mixed scalar commutators
$\rho_pC-C\rho_c$
and their higher versions. The difference of the two radii across a cut kernel is bounded by the discarded finite child radius and fast radius; the finite child columns and Gaussian section have the required moments. The exterior center stays diagonal. This is the same column spatial input used in [reference filtered domain](su4-reference-filtered-domain.md).

For a compact target real interval, choose a smooth scalar $g$ which vanishes below a level strictly above that interval and equals one on $[A_0,\infty)$. Then

$$
F_h(z)
:=\zeta(b)(b+T_y-z)^{-1}\zeta(b)
=\zeta(b)\,q_z(B)\,\zeta(b),
\qquad
q_z(t)=\frac{g(t)}{t-z}.
\tag{29}
$$

The right side has no singular spectral support near the target. The functions $q_z$ have uniform symbol bounds of order $-1$, including every fixed derivative, through either real boundary. The scalar charge-form functional calculus therefore gives bounded fixed iterated commutators of $q_z(B)$ with $\rho_p$. The proof is the same form-resolvent commutator calculation as for a compact smooth energy factor; here the additional inverse-power decay of $q_z$ and its derivatives makes the integral at large spectral parameter convergent. The factor $\zeta(b)$ equals one minus a compact smooth child energy factor and has the corresponding commutator bounds. For the total product radius these bounds are uniform in the exterior parameter, because the child derivatives of $\rho_p$ remain uniformly bounded.

Consequently every fixed iterated commutator of
$C^*F_h(z)C=1-\mathcal A_h(z)$
with $\rho_c$ is bounded, uniformly through the target boundary. For example the first is the sum of two mixed-column terms and $C^*[\rho_p,F_h(z)]C$.

The inverse identity

$$
[\rho_c,\mathcal A_h(z)^{-1}]
=-\mathcal A_h(z)^{-1}
[\rho_c,\mathcal A_h(z)]
\mathcal A_h(z)^{-1}
\tag{30}
$$

and its iterates now use the already proved unweighted bound (25). Bounded scalar truncations, followed by the closed weight limit, give preservation of $D(\rho_c^k)$ for each fixed available integer $k$. Interpolation and the reflected adjoint give

$$
\boxed{
\mathcal A_h(z)^{-1}:X_s\longrightarrow X_s
\quad\text{uniformly and norm continuously through the target interval}
}
\tag{31}
$$

for every fixed finite spatial weight supplied by that scalar calculus, with both signs of $s$. Weighted smallness of $1-\mathcal A_h$ is not needed. This concerns the explicitly gapped high-energy factor (29), not the on-shell low resolvent in (28).

The retained product operator is
$S_\ell(z)=B_\ell-z-C_\ell\mathcal A_h(z)^{-1}C_\ell^*$.
Its complete low-child spectrum is not made compact or finite dimensional by (31).

## Selected low-child inverse

Let

$$
R_B(z)=(b+T_y-z)^{-1},\qquad
R_H(z)=(H_3+T_y-z)^{-1}.
\tag{32}
$$

For nonreal $z$, the exact bounded-perturbation resolvent identity gives

$$
R_H
=R_B+R_BC\,M_{31}(z)^{-1}C^*R_B.
\tag{33}
$$

The complete original product $H_3+T_y$ is self-adjoint. Hence $M_{31}(z)$ is invertible at nonreal $z$. The bordered operator (27) is invertible on
$\mathscr C_3\otimes L^2_y\oplus D(T_y|_{\mathscr K_\ell\otimes L^2_y})$;
its lower-right inverse block is

$$
S_\ell(z)^{-1}
=R_{B_\ell}(z)
+R_{B_\ell}(z)C_\ell
M_{31}(z)^{-1}
C_\ell^*R_{B_\ell}(z).
\tag{34}
$$

Here $b_\ell$ and the self-energy are bounded, so the operator domain of $S_\ell(z)$ is exactly $D(T_y)$ on the retained space.

Because $\eta(b)$ commutes with $R_B$ and $\eta(b)C=C_\ell$, multiplication of (33) on both sides by $\eta(b)$ yields

$$
\eta(b)R_H(z)\eta(b)
=\eta(b)^2R_B(z)
+R_B(z)C_\ell M_{31}(z)^{-1}C_\ell^*R_B(z).
\tag{35}
$$

Both terms on the right preserve $\mathscr K_\ell\otimes L^2_y$: the first does so because this space reduces $b$, and the correction has range in the reducing cyclic space generated by $C_\ell$. Thus the sandwiched original resolvent preserves the retained space even though $H_3$ itself need not reduce that space.

Since $\eta^2+\zeta^2=1$, comparison with (34) proves the exact selected-inverse formula

$$
\boxed{
S_\ell(z)^{-1}
=
\left[
\eta(b)(H_3+T_y-z)^{-1}\eta(b)
+\zeta(b)^2(b+T_y-z)^{-1}
\right]\Big|_{\mathscr K_\ell\otimes L^2_y}.
}
\tag{36}
$$

No projection onto $\mathscr K_\ell$ is applied to a weighted vector. Its projection need not be assumed bounded on any weighted space. Preservation follows directly from (35), before passage to the boundary.

The complete product theorem used in [inherited threshold return](su4-inherited-threshold-return.md), equations (16)--(18), gives the selected inverse of the original $H_3+T_y$ with total weights $s>1$, uniformly and norm continuously up to either side of every fixed compact real energy interval. It retains all original child atoms and the entire original child continuum. The smooth factors $\eta(b)$ preserve these total weighted spaces by the modified-child scalar calculus.

The second term in (36) is gapped because $\zeta$ is supported above $A_0$. It is the same operator $F_h(z)$ as in (29), is norm analytic through the target interval, and has the required weighted bounds. It also gains the complete product operator graph, since $(B+1)F_h(z)$ is uniformly bounded. Its two-sided positive-weight sandwich is compact by full-radius truncation and local ellipticity.

For precision, give
$\mathscr K_{\ell,s}=(\mathscr K_\ell\otimes L^2_y)\cap\mathscr H_s$
the inherited positive weighted norm. For $s>0$, let $\mathscr K_{\ell,-s}$ denote the closure of the retained unweighted space in the ambient negative weighted space. A dense positive weighted core is obtained from smooth child spectral factors applied to $C_\ell$ on smooth coordinate vectors, followed by smooth exterior vectors. It is dense by the definition of the reducing cyclic space and strong approximation of spectral factors. This convention requires no identification of a weighted projection or of a separate quotient-dual norm.

Restricting the ambient estimates in (36), and then taking their norm limits, gives

$$
\boxed{
S_\ell(E\pm i0)^{-1}:
\mathscr K_{\ell,s}\longrightarrow\mathscr K_{\ell,-s},
\qquad s>1,
}
\tag{37}
$$

uniformly and norm continuously on the target compact interval. The family is compact: the first term has the complete product compactness just cited, and the second has the gapped compactness above. Its limit lies in the stated negative weighted closure because every nonreal value lies in the retained unweighted space.

These are selected boundary inverses. The identity
$S_\ell(E)S_\ell(E\pm i0)^{-1}f=f$
holds in the distributional outer graph by passing to the limit in (28); the bounded weighted self-energy is controlled by (31). Unrestricted homogeneous growing fields are not appended to the domain. Formula (36) fixes the outgoing/incoming selection through the original complete product.

The selected low product inverse is therefore closed. The remaining parent step is the actual $I_{31}$ reference-to-product comparison and the coupled seam source, with the full continuum and all retained coordinate Gram entries still present.

## Consequence for the parent

The atomic obstruction (4) rules out a blanket unweighted Neumann elimination of ordinary high inner energy whenever a coupled lower child atom has a surviving tail. The smooth enlargement (8)--(16) gives an exact finite internal correction for any finite selected atom set while preserving the penalty and all Gram entries. Its use in spatially weighted source spaces requires the actual atom moments stated in (18).

The physical child energy reduction (20)--(28) avoids an assumption that all lower atoms form a finite set and eliminates its genuinely coercive part uniformly. Formula (36) then gives the exact selected inverse of its whole low-child exterior equation, with the total-weight bound (37). This supplies a precise alternative to an ordinary $d$ cutoff; it does not make the deep-child low-energy problem finite dimensional.

Embedding either construction into the actual $I_{31}$ chart still requires the parent reference-to-product comparison and the coupled seam source. No claim that a persistent inner operator becomes compact after tensoring with $1_y$ is made.
