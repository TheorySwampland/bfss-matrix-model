# SU(2) zero-energy core inversion

Date: 2026-10-12. Status: a full physical core construction from the zero-energy exterior estimates in [SU(2) zero resolvent](su2-zero-resolvent.md) and [SU(2) zero free resolvent](su2-zero-free-resolvent.md). It proves a uniform reduced weighted resolvent near zero, conditional only on the precise exterior inputs recorded below. The argument retains the entire ground space and requires no ground-state uniqueness assumption. This is a new deduction, not an independent review of the exterior estimates.

## Result

Let $H=H_2$ be the actual physical relative SU(2) BFSS Hamiltonian, let $\rho=\langle X\rangle$, and define

$$
X_a=\{u:\rho^a u\in L^2\},\qquad \|u\|_{X_a}=\|\rho^a u\|_2.
\tag{1}
$$

Thus $X_s\subset L^2\subset X_{-s}$ when $s>0$. Let $\Pi_0$ be the orthogonal projection onto $\ker H$, and let $P_{\mathrm c}=1-P_{\mathrm{pp}}$ remove the entire point-spectral subspace.

For every fixed $1<s<5/4$, the exterior inputs below imply that there is $\delta>0$ such that

$$
\boxed{
\sup_{\substack{0\le\lambda\le\delta\\0<|\epsilon|\le1}}
\left\|\rho^{-s}(H-\lambda-i\epsilon)^{-1}P_{\mathrm c}\rho^{-s}\right\|<\infty.
}
\tag{2}
$$

The weighted reduced resolvent has a common operator-norm limit at $z=0$ from the upper and lower half-planes. The same conclusion holds for every $s>1$ by adding bounded exterior weights to an exponent in $(1,5/4)$. No endpoint assertion is made at $s=1$.

The proof also gives

$$
\dim\ker H<\infty,\qquad \sigma_{\mathrm p}(H)\cap(0,\delta_0)=\varnothing
\tag{3}
$$

for some $\delta_0>0$. The second statement concerns a sufficiently small interval adjacent to zero; it does not exclude positive eigenvalues farther away. A previously established finite positive point count below an energy ceiling would also give such a gap, but is not needed here.

## Exterior input

Fix $1<s<5/4$. Choose a sufficiently distant smooth compact gauge-invariant interface $\Sigma$ and denote the bounded interior and unbounded exterior by $\Omega_i$ and $\Omega_e$. The physical exterior radius is comparable to $\rho$ and agrees with the slow radius on the complete support of the retained fast-vacuum embedding. Work on the unreduced finite-dimensional matrix configuration space with the physical invariant sector imposed; no singular quotient chart is needed at the interface.

The companion construction supplies the actual exterior Dirichlet inverse

$$
E_e(z)=(H_{e,D}-z)^{-1}:X_s(\Omega_e)\longrightarrow X_{-s}(\Omega_e)
\tag{4}
$$

for nonreal $z$ near zero and its outgoing/incoming boundary values. It is uniformly bounded and operator-norm continuous at zero. At nonreal $z$, this is the weighted extension of the ordinary physical $L^2$ Dirichlet resolvent. It obeys local boundary elliptic regularity, with norm-continuous maps into $H^2$ on each fixed compact collar. The inverse in (4) includes the exact complementary reconstruction; it is not just the retained scalar inverse.

The zero-energy bootstrap is used in two forms:

* A physical distributional solution $u\in X_{-s}$ of $Hu=0$ is in $L^2$ and hence is an actual zero mode after the maximal-domain identification.
* More generally, the same bootstrap puts $u\in X_{-s}$ in $L^2$ when $Hu=g$ outside a compact set and $g\in X_2$. Arbitrary compact boundary data and compact collar errors are allowed.

For the second form, the retained remainder gains $5/2$ powers and the zero free inverse loses two, so each application improves the retained weight by $1/2$. The range needed to pass from $-s$ to zero lies strictly inside the available zero-Green weight interval. The exact complementary reconstruction is already in $L^2$ in this range. The only noncompact source to which this note applies the second form is a finite linear combination of ground states; its membership in $X_2$ follows from the known moment with exponent $p=4<5$.

These are substantive exterior hypotheses. Operator-norm continuity in (4) and the sourced zero bootstrap are both needed; a merely pointwise resolvent limit or a homogeneous kernel statement alone would not complete the construction below.

## Ground-space compactness

The known [zero-mode spatial moment](zero-mode-moment.md) says that every $\phi\in\ker H$ satisfies

$$
\|\rho^{p/2}\phi\|_2<\infty\qquad(0\le p<5).
\tag{5}
$$

This is initially a statement about each vector, not a uniform bound over the ground-space unit ball. Let $\mathcal K=\ker H$, a closed subspace of $L^2$. For fixed $0<p<5$, multiplication by $\rho^{p/2}$ is a closed operator, and its restriction $\mathcal K\to L^2$ is everywhere defined by (5). The closed graph theorem therefore gives

$$
\|\rho^{p/2}\phi\|_2\le C_p\|\phi\|_2,\qquad \phi\in\mathcal K.
\tag{6}
$$

In particular, the unit ball of $\mathcal K$ has uniformly small tails:

$$
\|\mathbf1_{\{\rho>L\}}\phi\|_2^2\le C_p^2 L^{-p}\|\phi\|_2^2.
\tag{7}
$$

On every fixed compact region, the equation $H\phi=0$ and ordinary interior elliptic regularity bound this unit ball in $H^2$. Local Rellich compactness, followed by (7), makes it relatively compact in global $L^2$. A Hilbert-space unit ball is compact only in finite dimension, so

$$
m:=\dim\mathcal K<\infty.
\tag{8}
$$

Choose an $L^2$-orthonormal basis $\phi_1,\ldots,\phi_m$ and write $\Phi c=\sum_j c_j\phi_j$. The convention $m=0$ simply removes every finite block below. For every $0<s<5/2$, (6) and weighted duality give

$$
\Phi:\mathbb C^m\to X_s,\qquad
\Phi^*:X_{-s}\to\mathbb C^m,\qquad
\Pi_0=\Phi\Phi^*:X_{-s}\to X_s
\tag{9}
$$

as bounded maps. In particular,

$$
\|\Pi_0 f\|_{X_s}\le C_{2s}^2\|f\|_{X_{-s}}.
\tag{10}
$$

The pairing in $\Phi^*u$ is well defined by $\phi_j\in X_s$ and $u\in X_{-s}$. Equation (9) establishes the finite-rank weighted extension of the orthogonal projection; no weighted bound on the projection onto the entire positive point spectrum is asserted.

## Compact gluing error

One can see the local Fredholm structure directly before choosing the exact boundary coordinates. Take overlapping interior/exterior cutoffs $\chi_i+\chi_e=1$ and larger cutoffs $\psi_i,\psi_e$ equal to one on their respective supports, with $\psi_i$ compactly supported and $\psi_e$ zero near the exterior Dirichlet boundary. Use the physical negative-energy inverse in the interior:

$$
G(z)=\psi_i(H+1)^{-1}\chi_i+\psi_e E_e(z)\chi_e.
\tag{11}
$$

Then $G(z):X_s\to X_{-s}$ is uniformly bounded and norm continuous at zero, and

$$
\begin{aligned}
(H-z)G(z)&=I+K(z),\\
K(z)&=[H,\psi_i](H+1)^{-1}\chi_i
-(1+z)\psi_i(H+1)^{-1}\chi_i
[H,\psi_e]E_e(z)\chi_e.
\end{aligned}
\tag{12}
$$

Every term of $K(z):X_s\to X_s$ is compact and norm continuous at zero. Its output is supported in a fixed compact set. A local resolvent maps bounded sources into $H^2$ there, while each commutator $[H,\psi]$ has order one. Rellich compactness applies after that one derivative. The undifferentiated interior term is also compact. The same statement holds for the additional error $\mu\Pi_0G(z)$ for any fixed $\mu>0$, since it is finite rank by (9).

No compactness of the whole second-order exterior interaction $V(z)$ has been used. A decaying coefficient multiplying two derivatives generally gives no local compactness from $H^1$ to $H^{-1}$; high-frequency compactly supported sequences remain an obstruction. Exterior smallness produces (4), while the cutoff commutators in (12) provide the compact gluing errors.

A right parametrix alone is not an adequate kernel argument: $I+K(0)$ can have a kernel vector annihilated by $G(0)$. The following exact boundary system removes that possible redundancy and supplies the index-zero inversion used here.

## Boundary coordinate

Let $H_{i,D}$ be the interior physical Dirichlet operator. Its resolvent is compact and it is nonnegative. A zero mode would extend by zero to a global zero vector of the charge form, hence to a global distributional solution of $H\phi=0$ vanishing on an open set. The scalar-principal elliptic equation with the polynomial matrix coefficients of BFSS has unique continuation, so this vector is zero. Thus $H_{i,D}$ has strictly positive first eigenvalue and

$$
E_i(z)=(H_{i,D}-z)^{-1}
\tag{13}
$$

is analytic in a disk around zero. No interior zero pole is discarded.

For $j=i,e$, choose a compact collar lift $L_j:H^{3/2}(\Sigma)\to H^2(\Omega_j)$ of boundary data. Define

$$
P_j(z)b=L_jb-E_j(z)(H-z)L_jb.
\tag{14}
$$

These are the exact interior and exterior Poisson maps. They are norm continuous at zero from $H^{3/2}(\Sigma)$ into the appropriate weighted space and into $H^2$ on fixed collars. Local elliptic estimates justify the asserted collar continuity directly: the difference of two solutions is small in local $L^2$, and its equation has a source tending to zero in local $L^2$.

Write $p_zg$ for the piecewise zero-Dirichlet vector $(E_i(z)g_i,E_e(z)g_e)$, and $P_zb$ for $(P_i(z)b,P_e(z)b)$. Let $\partial_{n_j}/2$ denote the conormal derivative with the normal outward from $\Omega_j$, and set

$$
\begin{aligned}
M_zb&=\tfrac12\partial_{n_i}P_i(z)b+\tfrac12\partial_{n_e}P_e(z)b,\\
j_zg&=\tfrac12\partial_{n_i}E_i(z)g_i+\tfrac12\partial_{n_e}E_e(z)g_e.
\end{aligned}
\tag{15}
$$

The maps are norm continuous at zero in

$$
M_z:H^{3/2}(\Sigma)\to H^{1/2}(\Sigma),\qquad
j_z:X_s\to H^{1/2}(\Sigma).
\tag{16}
$$

The two outward Dirichlet-to-Neumann maps have principal symbol $|\xi|_\Sigma I/2$, so their sum has principal symbol $|\xi|_\Sigma I$. The smooth compact-boundary scalar calculation is [Taylor, Section 2.2, equations (2.2.8)–(2.2.10)](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/dton.pdf). Here the local matrix potential has order zero and leaves this principal symbol unchanged; the global exterior inverse changes the collar parametrix only by a smoothing boundary term. Thus $M_0$ is an elliptic order-one Fredholm map of index zero. For example, compare it with $(1-\Delta_\Sigma)^{1/2}$; the order-zero difference is compact from $H^{3/2}$ to $H^{1/2}$. All constructions preserve the physical invariant sector, and an invariant boundary elliptic parametrix restricts to that sector. No angular truncation is involved.

The index-zero conclusion also follows from the symmetry of $M_0$, obtained by taking the negative-energy limit of the self-adjoint Dirichlet-to-Neumann maps. Only index zero is needed below. Norm continuity keeps the same Fredholm index for $z$ sufficiently close to zero.

## Ground shift

Fix $\mu>0$ and introduce the proof device

$$
A=H+\mu\Pi_0,\qquad D(A)=D(H).
\tag{17}
$$

It is self-adjoint and nonnegative because $\Pi_0$ is a bounded orthogonal projection commuting with $H$. It moves every ground vector to energy $\mu$ and leaves its orthogonal complement unchanged. The physical operator in the final result remains $H$.

The finite-rank term is nonlocal. It is therefore retained explicitly instead of being absorbed into a supposedly local exterior differential operator. Seek the solution of $(A-z)u=f$ as

$$
u=p_z(f-\mu\Phi c)+P_zb,\qquad c=\Phi^*u.
\tag{18}
$$

Both pieces have the common trace $b$. Matching their conormal derivatives and imposing the last equation in (18) give the exact system

$$
\boxed{
\mathcal B(z)
\begin{pmatrix}b\\c\end{pmatrix}
=
\begin{pmatrix}-j_zf\\\Phi^*p_zf\end{pmatrix},\qquad
\mathcal B(z)=
\begin{pmatrix}
M_z&-\mu j_z\Phi\\
-\Phi^*P_z&I+\mu\Phi^*p_z\Phi
\end{pmatrix}.
}
\tag{19}
$$

It acts from $H^{3/2}(\Sigma)\oplus\mathbb C^m$ to $H^{1/2}(\Sigma)\oplus\mathbb C^m$. All finite blocks are bounded and norm continuous by (9), (14), and (16). Since the off-diagonal blocks and the correction to the lower-right identity are finite rank, $\mathcal B(0)$ is Fredholm of index zero.

Suppose $(b,c)\in\ker\mathcal B(0)$ and construct $u$ by (18) with $f=0$. The matching equation makes $u$ a global distributional solution, with

$$
u\in X_{-s},\qquad Hu=-\mu\Phi c,
\qquad c=\Phi^*u.
\tag{20}
$$

Each $\phi_j$ lies in $X_2$ by (5), so the sourced zero bootstrap makes $u\in L^2$. The right side of (20) is in $L^2$, and the maximal-domain characterization gives $u\in D(H)$. Now ordinary Hilbert-space positivity, rather than an unjustified weighted integration by parts, gives

$$
0=\langle u,Hu\rangle+\mu\|c\|^2.
\tag{21}
$$

Hence $c=0$ and $u\in\ker H$. The relation $c=\Phi^*u=0$ then forces $u=0$, and its trace gives $b=0$. Thus $\mathcal B(0)$ is injective. Its index zero makes it bijective.

Operator-norm continuity now supplies an actual open neighborhood of invertibility: for sufficiently small $|z|$,

$$
\left\|\mathcal B(0)^{-1}\bigl(\mathcal B(z)-\mathcal B(0)\bigr)\right\|<\tfrac12,
\qquad
\sup_{|z|<\eta}\|\mathcal B(z)^{-1}\|<\infty.
\tag{22}
$$

This applies to both nonreal half-planes and to their exterior boundary-value families. Equations (18)–(19) consequently define a uniformly bounded family

$$
\mathcal R_A(z):X_s\longrightarrow X_{-s}
\tag{23}
$$

which is operator-norm continuous at zero. For nonreal $z$, every Dirichlet inverse and every Poisson map used in (18) produces an $L^2$ solution for an $L^2$ source. The matched vector lies in $D(A)$, so self-adjoint uniqueness identifies $\mathcal R_A(z)=(A-z)^{-1}$. Thus (23) is the weighted physical resolvent, not merely a formal inverse of a boundary system.

## Reduced resolvent

Because $H$ and $\Pi_0$ commute, the exact spectral identity is

$$
(A-z)^{-1}
=(H-z)^{-1}(1-\Pi_0)+(\mu-z)^{-1}\Pi_0.
\tag{24}
$$

Shrink $\eta$ so $\eta<\mu/2$. Equations (9), (23), and (24) prove

$$
(H-z)^{-1}(1-\Pi_0)
=\mathcal R_A(z)-(\mu-z)^{-1}\Pi_0
\tag{25}
$$

as a uniformly bounded $X_s\to X_{-s}$ family with an operator-norm limit at zero. Equivalently, the full weighted resolvent has just the finite ground-space pole

$$
\rho^{-s}(H-z)^{-1}\rho^{-s}
=-z^{-1}\rho^{-s}\Pi_0\rho^{-s}
+\rho^{-s}\mathcal R_A(z)\rho^{-s}
-(\mu-z)^{-1}\rho^{-s}\Pi_0\rho^{-s}.
\tag{26}
$$

The uniform bound for $A$ already excludes its eigenvalues in $(0,\eta/2)$. Indeed, an eigenvector at $e$ has nonzero pairing with some compactly supported physical $f\in X_s$. The spectral theorem would give

$$
\operatorname{Im}\langle f,(A-e-i\epsilon)^{-1}f\rangle
\ge\epsilon^{-1}\|P_e(A)f\|^2,
\tag{27}
$$

contradicting (23) as $\epsilon\downarrow0$. Since $e<\mu$, this excludes the same positive eigenvalues of $H$. This proves the local gap in (3) directly from the core inversion.

To remove the entire point spectrum, put $P_+=P_{\mathrm{pp}}-\Pi_0$. The gap just proved gives a number $d>0$ such that $H$ restricted to $\operatorname{Ran}P_+$ has spectrum in $[d,\infty)$. For $|z|<d/2$,

$$
\|(H-z)^{-1}P_+\|\le\frac2d,
\tag{28}
$$

and this bounded $L^2$ operator is analytic through zero. Therefore

$$
\begin{aligned}
\rho^{-s}(H-z)^{-1}P_{\mathrm c}\rho^{-s}
={}&\rho^{-s}\mathcal R_A(z)\rho^{-s}
-(\mu-z)^{-1}\rho^{-s}\Pi_0\rho^{-s}\\
&-\rho^{-s}(H-z)^{-1}P_+\rho^{-s}
\end{aligned}
\tag{29}
$$

has the same uniform bound and operator-norm continuity at zero. The last term uses only (28) and $\|\rho^{-s}\|\le1$. It does not require $P_+$ or $P_{\mathrm c}$ to preserve either weighted space, and remains valid if there are infinitely many positive point levels away from zero.

Choose the real interval in (2) inside the common small disk from (22) and (28). The remaining values of $|\epsilon|$ up to one are controlled by the ordinary estimate $\|(H-\lambda-i\epsilon)^{-1}P_{\mathrm c}\|\le|\epsilon|^{-1}$. This proves (2). To pass to any larger exponent, choose $s_0\in(1,5/4)$ with $s_0\le s$ and multiply the doubly weighted estimate by the bounded factors $\rho^{-(s-s_0)}$ on both sides.

The complete mechanism is exterior norm continuity, compact-boundary ellipticity, the known ground moments, and a finite-rank shift of the entire ground space. It supplies neither a numerical low-energy gap nor a derivative expansion at the threshold, and it makes no assertion about positive eigenvalues at higher energies or higher rank.
