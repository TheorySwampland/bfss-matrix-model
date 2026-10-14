# SU(2) fixed-tail operator quasimode

Date: 2026-10-14. Batch: 041. Status: an operator-domain residual estimate and a positive-child threshold mesh, pending independent review. The unit [ENTRY](../ENTRY.md) was read in full. This note upgrades the specific upper trial in [fixed-tail oscillator asymptotic](su2-fixed-tail-oscillator-asymptotic.md); it does not infer an operator residual from its Rayleigh quotient.

## Result

Let $N_0>0$ be fixed. Suppose the physical, color-neutral level-$N_0$ oscillator bundle admits the ordinary Spin(9) type

\[
\lambda_a=(a,u,v,d),
\]

with fixed lower rows, along an unbounded admissible first-row sequence. Include the full slow Clifford module and the actual color-normalizer identification. There are normalized physical vectors

\[
\Psi_a\in D(H_2)\cap\mathcal H_{\lambda_a}
\]

such that

\[
\boxed{\quad
\left\|(H_2-E_a)\Psi_a\right\|\le C a^{-1/3},
\qquad
E_a=\frac32(\sqrt2N_0)^{2/3}a^{2/3}.
\quad}
\tag{1}
\]

All constants may depend on the fixed occupation and lower rows, but not on $a$. Neither minimality of $N_0$ nor a sharp lower estimate for the bottom of this sector is needed.

There is a concrete family with $N_0=2$ and $\lambda_a=(a,4,0,0)$, along at least one arithmetic sequence $a=a_0+2n$. Each of these sectors lies in the compact-resolvent reducing sum $\Pi_{>2}$ established in [internal valley coercivity](internal-valley-coercivity.md). Therefore there are actual positive SU(2) eigenvalues $e_a$ with

\[
\boxed{\quad |e_a-3a^{2/3}|\le C a^{-1/3}.\quad}
\tag{2}
\]

Writing $\mathcal P_2=\sigma_{\rm p}(H_2)\cap(0,\infty)$, this implies the all-energy mesh estimate

\[
\boxed{\quad
\operatorname{dist}(E,\mathcal P_2)\le C' E^{-1/2}
\quad\text{for every sufficiently large real }E.
\quad}
\tag{3}
\]

The selected $e_a$ need not be the ground energy in their sectors, and neighboring selected values need not be ordered or distinct. None of those assertions is used in (3).

## Exact physical operator on the trial support

Use the principal-axis slice

\[
X=(re,z_2,z_3),\qquad Z=(z_2,z_3),\qquad Z^te=0,
\]

and fix a cone $|Z|^2<\eta r^2$ with $0<\eta<1$. The [exact principal-axis geometry](su2-principal-axis-geometry.md) gives

\[
j(r,Z)=r^2\det(I_2-Z^tZ/r^2),\qquad
\phi=j^{1/2}\Psi,
\]

with remaining measure $r^8dr\,d\Omega_e\,dZ$. On smooth physical vectors supported strictly inside this cone the conjugated differential operator is

\[
\begin{aligned}
\widetilde H_2={}&
-\frac12\left(\partial_r^2+\frac8r\partial_r\right)
+H_f(r)+\frac12W_{r,Z}
+\frac12\mathcal K_{\rm ac}
+B_\perp+|z_2\wedge z_3|^2,\\
H_f(r)={}&-\frac12\Delta_Z+r^2|Z|^2+B_0
=\sqrt2rN,\\
\mathcal K_{\rm ac}={}&\mathcal P^*\mathcal P+\mathcal Q^*\mathcal Q.
\end{aligned}
\tag{4}
\]

The adjoints in the last line are the actual angular/color adjoints in the remaining measure. Put $S=r^2I_2-Z^tZ$. Then

\[
\mathcal Q=S^{-1}(Z^t\xi-r\mathsf S_F),
\qquad
\mathcal P=r^{-1}(\xi+Z\mathcal Q),
\tag{5}
\]

where $\mathsf S_F$ is the finite Clifford action required by Gauss equivariance. In a body frame,

\[
\xi=-iD+\mathcal A_F.
\tag{6}
\]

Here $D$ is the canonical associated-bundle connection and $\mathcal A_F$ is the full bounded horizontal spatial-fermion connection, with bounded covariant derivatives. No connection is discarded. The half-density correction is exactly

\[
W_{r,Z}=\operatorname{tr}S^{-1}
-2r^2\operatorname{tr}S^{-2}-6r^{-2},
\qquad |W_{r,Z}|\le C_\eta r^{-2}.
\tag{7}
\]

The actual remaining interactions satisfy pointwise matrix bounds

\[
\|B_\perp\|\le C|Z|,
\qquad 0\le |z_2\wedge z_3|^2\le C|Z|^4.
\tag{8}
\]

Equations (4)–(8) follow by integration by parts from the exact kinetic-square identity, on the smooth support where its coefficients are nonsingular. They supply an operator expression here, without asserting a global equality of domains across a principal-eigenvalue collision.

## Finite-occupation angular estimate

Choose a normalized physical angular oscillator section $s_a(e,t)$ at level $N_0$ and type $\lambda_a$, in the fixed-frequency variables $t\in\mathbb R^{16}$. The finite occupation fiber, including every slow fermion, is finite dimensional. Its Spin(8) constituents $\beta$ belong to a fixed finite list. On each constituent,

\[
D^*D=C_9(\lambda_a)-C_8(\beta),
\qquad C_9(\lambda_a)=a^2+7a+O(1).
\]

Consequently, as norm estimates rather than expectations,

\[
\|(D^*D-a^2)s_a\|\le C(a+1),
\qquad
\|Ds_a\|\le C(a+1),
\qquad
\|D^2s_a\|\le C(a+1)^2.
\tag{9}
\]

The last estimate follows from the covariant second-derivative identity on the fixed finite bundle over the compact sphere: its curvature is fixed, and $\|D^2s\|^2\le C(\|D^*Ds\|^2+\|Ds\|^2+\|s\|^2)$. For every fixed polynomial $P(t,\partial_t)$ and $k\le2$,

\[
\|P(t,\partial_t)D^ks_a\|\le C_{P,k}(a+1)^k.
\tag{10}
\]

Indeed, $D$ preserves oscillator occupation. A polynomial maps that finite oscillator fiber into another fixed finite fiber and has a bounded matrix there. The finite matrices $\mathcal A_F$ and $\mathsf S_F$ only require a fixed enlargement of the fermion fiber. Thus (10) also controls every derivative and oscillator moment created by (5)–(6).

For completeness, set $y=Z/r$, $B=(I_2-y^ty)^{-1}$ and $C=(I_8-yy^t)^{-1}$. Then (5) becomes

\[
\mathcal P=r^{-1}(C\xi-yB\mathsf S_F),
\qquad
\mathcal Q=r^{-1}(By^t\xi-B\mathsf S_F).
\tag{11}
\]

Expanding the adjoint squares gives the exact ordered operator

\[
\begin{aligned}
\mathcal K_{\rm ac}
&=r^{-2}\left[\xi^*M\xi-\xi^*J\mathsf S_F
-\mathsf S_F^*J^*\xi+\mathsf S_F^*L\mathsf S_F\right],\\
M&=I_8+y(B+2B^2)y^t,\qquad J=2yB^2,\qquad L=2B^2-B.
\end{aligned}
\]

Thus the second-order coefficient of $\mathcal K_{\rm ac}-r^{-2}\xi^*\xi$ has size $O_\eta(r^{-2}|y|^2)$; the mixed angular/color coefficient has size $O_\eta(r^{-2}|y|)$; and the pure color coefficient has size $O_\eta(r^{-2})$. These coefficient maps are canonically parallel with their indicated tangent and color indices. Indeed, $y$ is transported as a transverse vector, and all their expressions are Spin(8)-equivariant contractions. Returning to an arbitrary frame inserts the same bounded connection actions already controlled by (10); the adjoints create no additional fast derivative of a coefficient.

In particular, the mixed term is retained: to its first nonzero order it is

\[
-2r^{-3}\bigl(\xi^*Z\mathsf S_F
+\mathsf S_F^*Z^t\xi\bigr)
\]

in $\mathcal K_{\rm ac}$. It cannot be dropped when passing from a form estimate to an operator estimate, but its norm is smaller than the required precision.

Let $U_r$ be the unitary fast scaling from $t$ to $Z$,

\[
(U_rs)(Z)=r^4s(\sqrt r Z).
\tag{12}
\]

Using $Z=r^{-1/2}t$, equations (9)–(11), and a smooth invariant cone cutoff, one obtains

\[
\boxed{\quad
\left\|\left(\mathcal K_{\rm ac}-\frac{a^2}{r^2}\right)U_rs_a\right\|
\le C\left[
\frac{a+1}{r^2}
+\frac{(a+1)^2}{r^5}
+\frac{a+1}{r^{7/2}}
+\frac1{r^2}\right].
\quad}
\tag{13}
\]

The cutoff interpretation in (13) is detailed below; all its discarded tails are exponentially small. The first term includes both the $7a+O(1)$ Casimir correction and the cross term of $D$ with the full fermion connection. The other terms are the metric correction, the angular/color mixed term, and the bounded pure color square. The companion [angular operator note](su2-fixed-occupation-angular-operator.md) records the adjoint-square derivation separately.

## Radial derivative and interaction norm

Fix a real $g\in C_c^\infty((-1,1))$ with $\|g\|_2=1$, and put

\[
b=\sqrt2N_0,\qquad
r_a=(a^2/b)^{1/3},\qquad w_a=a^{1/6},\qquad
 g_a(r)=w_a^{-1/2}g((r-r_a)/w_a).
\tag{14}
\]

Before the cone cutoff, the flattened trial is

\[
\phi_a^{(0)}=r^{-4}g_a(r)U_rs_a.
\tag{15}
\]

The radial measure factor gives the exact identity

\[
-\frac12\left(\partial_r^2+\frac8r\partial_r\right)(r^{-4}f)
=r^{-4}\left(-\frac12f''+\frac6{r^2}f\right).
\tag{16}
\]

Define the fixed oscillator dilation generator

\[
\mathscr A=4+\frac12t\cdot\partial_t,
\qquad U_r^{-1}\partial_rU_r=r^{-1}\mathscr A.
\]

On (15), the part $-\frac12\partial_r^2$ after removing $r^{-4}$ is exactly

\[
U_r\left[-\frac12g_a''s_a
-\frac{g_a'}r\mathscr A s_a
-\frac{g_a}{2r^2}(\mathscr A^2-\mathscr A)s_a\right].
\tag{17}
\]

Both $\mathscr A s_a$ and $\mathscr A^2s_a$ have uniformly bounded norm by fixed occupation. Equations (7), (16) and (17) therefore cost at most

\[
C\left(w_a^{-2}+r_a^{-1}w_a^{-1}+r_a^{-2}\right)
\tag{18}
\]

in operator norm. This includes fast-profile radial derivatives and both measure corrections.

The fast equation is exact:

\[
H_f(r)U_rs_a=br\,U_rs_a.
\tag{19}
\]

The omitted interactions are controlled as vectors, by (8) and finite oscillator moments:

\[
\|B_\perp U_rs_a\|\le Cr^{-1/2},
\qquad
\||z_2\wedge z_3|^2U_rs_a\|\le Cr^{-2}.
\tag{20}
\]

No diagonal Yukawa cancellation or second-order perturbative argument is used. Its direct norm $r^{-1/2}$ is already the target order.

## Physical cutoff and operator domain

Choose a smooth function $\chi(|Z|^2/r^2)$ equal to one on $|Z|^2\le\eta_0r^2$ and zero on $|Z|^2\ge\eta_1r^2$, with $0<\eta_0<\eta_1<1$. Define

\[
\Psi_a=\mathcal N_a^{-1}j^{-1/2}\chi\phi_a^{(0)},
\tag{21}
\]

and reconstruct the physical gauge-equivariant vector. Every multiplier in (21) is invariant and therefore preserves the ordinary type, residual neutrality, and actual normalizer condition.

The support has $r\in[r_a-w_a,r_a+w_a]$, a simple principal singular axis, and a fixed positive gap from its collision set. Its closure is compact in the ambient matrix coordinates. The bundle section is smooth; neutrality ensures that its gauge reconstruction is smooth also at a residual color stabilizer. The normalizer condition removes the double-cover ambiguity. Thus (21), extended by zero away from this tube, is a smooth compactly supported physical vector and belongs to the actual operator domain $D(H_2)$.

The cutoff begins at $|t|\ge\sqrt{\eta_0}\,r^{3/2}$. Fixed-level Hermite-Gaussian tails and (9)–(10) imply

\[
\mathcal N_a=1+O(e^{-c a^2}),
\]

and the norm of every cutoff commutator in (4) is bounded by a polynomial in $a,r_a,w_a^{-1}$ times $e^{-c a^2}$. Radial and fast derivatives of $\chi$ are included. The angular/color part commutes with this scalar invariant cutoff. On its support all inverse-metric coefficients are uniformly bounded by the corresponding powers of $r$; no collision singularity is sampled.

This also makes (13) precise: apply its finite-level weighted estimates to the uncut Hermite profile on the fixed cone, multiply by $\chi$, and add the exponentially small derivative-tail terms. No spectral projection of the full interacting operator is used.

## Residual estimate

The scalar function

\[
F_a(r)=\frac{a^2}{2r^2}+br
\]

has $F_a'(r_a)=0$, $F_a(r_a)=E_a$, and $|F_a''(r)|\le Ca^2r_a^{-4}$ on the radial support. Therefore

\[
\|(F_a-E_a)g_a\|\le Ca^2r_a^{-4}w_a^2.
\tag{22}
\]

Combining (13), (18), (20) and (22) gives the actual residual bound

\[
\begin{aligned}
\|(H_2-E_a)\Psi_a\|\le C\bigl(&
w_a^{-2}+r_a^{-1}w_a^{-1}+r_a^{-2}
+a^2r_a^{-4}w_a^2\\
&+(a+1)r_a^{-2}
+(a+1)^2r_a^{-5}
+(a+1)r_a^{-7/2}
+r_a^{-1/2}\bigr)
+O(e^{-c'a^2}).
\end{aligned}
\tag{23}
\]

At $r_a\asymp a^{2/3}$ and $w_a=a^{1/6}$, the radial kinetic term, scalar averaging term, connection/Casimir term and Yukawa term are all $O(a^{-1/3})$. The radial-profile cross term is $O(a^{-5/6})$; the other displayed corrections are $O(a^{-4/3})$. This proves (1).

## Concrete compact family

At neutral occupation $N_0=2$, take one charge-$+1$ bosonic creator and one charge-$-1$ bosonic creator. Their Spin(8) tensor product contains its symmetric Cartan component $(2,0,0,0)$. Tensoring with the slow $35_v=(2,0,0,0)$ supplies

\[
\beta=(4,0,0,0)
\]

in the complete fixed occupation fiber. The [physical channel branch](su2-fixed-tail-channel-branch.md) gives the interlacing

\[
(a,4,0,0)\downarrow\operatorname{Spin}(8)\ \supset\ (4,0,0,0),
\qquad a\ge4.
\]

The normalizer preserves this self-conjugate isotypic fiber and has at least one of its two extension signs. Formula (6) of that branch note says that the required sign alternates with $a$. Hence some fixed parity $a=a_0+2n$ is physically admitted for every sufficiently large $a$ in that progression. An explicit choice of which parity is unnecessary for the mesh statement. Level zero cannot admit second row $4$, since its stabilizer first row is at most $2$; in fact level two is minimal, although the residual proof does not need this.

For this family, $b=2\sqrt2$ and $E_a=3a^{2/3}$. The physical restriction of $H_2$ to $\Pi_{>2}$ has compact resolvent. The spectral theorem applied to the actual operator-domain vector (21) gives

\[
\operatorname{dist}(E_a,\sigma(H_2|_{\mathcal H_{\lambda_a}}))
\le\|(H_2-E_a)\Psi_a\|\le Ca^{-1/3}.
\]

The spectrum in this reducing sector consists of eigenvalues; for large $a$ the nearby value is positive. Its eigenvector in the sector is an eigenvector of the full physical $H_2$. This proves (2), without promoting a form-domain Rayleigh bound to a spectral-distance bound.

## All-energy mesh and channel implication

For a sufficiently large real $E$, let $t=(E/3)^{3/2}$ and choose an admitted $a=a_0+2n$ with $|a-t|\le1$. The mean-value theorem gives

\[
|3a^{2/3}-E|\le C a^{-1/3}.
\]

Together with (2),

\[
|e_a-E|\le C a^{-1/3}\le C'E^{-1/2},
\]

which proves (3) for every large $E$, not merely along a sequence of channel energies.

Suppose a full parent distorted channel set $\Sigma_\theta$ contains the actual child threshold energies $\mathcal P_2$ on its real boundary, as in a retained $2+1$ channel, or in the full two-child channel with the other child's zero spectral threshold. Then

\[
\operatorname{dist}(E,\Sigma_\theta)\le C'E^{-1/2}
\qquad(E\to+\infty).
\tag{24}
\]

Consequently no fixed-radius disk centered at a sufficiently large real original energy can avoid that channel set. This is a precise obstruction to a uniform constant-original-energy spectral hole. It does not address disks whose centers stay a fixed nonzero distance off the real axis, nor does it identify the channel set after imposing an additional parent angular or superspin restriction: admissibility of this family must then be established in that restricted channel.

For the particular ordinary SU(3) parent type $\lambda_0=(6,6,6,0)$, that angular admissibility can also be established. Put $\eta=(6,6,4,0)$. The shifted Weyl tensor rule gives

\[
\eta\subset\lambda_0\otimes44
\quad\text{with multiplicity }1.
\]

Explicitly, with $\rho=(7/2,5/2,3/2,1/2)$, the only weight of $44$ whose shifted Weyl image produces $\eta+\rho$ from $\lambda_0+\rho$ is $(0,0,-2,0)$, of multiplicity one and positive Weyl sign. This finite calculation was evaluated using the symmetric-traceless weight list in the [existing character utility](su3-zero-threshold-character.py); it is a new tensor-factor calculation, not a reuse of a continuum-channel conclusion. For every $a\ge6$, both $\mu_a=(a,4,0,0)$ and $\eta$ restrict to the Spin(8) constituent $(6,4,0,0)$. Frobenius reciprocity on $S^8$ then supplies some scalar harmonic $\mathcal H_{L(a)}$ with

\[
\eta\subset\mu_a\otimes\mathcal H_{L(a)},
\qquad
\lambda_0\subset\mu_a\otimes\mathcal H_{L(a)}\otimes44.
\tag{25}
\]

The second inclusion uses self-duality of these Spin(9) tensor types and tensor reciprocity. The $44$ is a summand of the outer relative Clifford module. The internal normalizer was already imposed in constructing each actual child eigenstate, and the $2+1$ split has no equal-block exchange. Hence the mesh family is admitted by the full ordinary $\lambda_0$ channel. A further prescribed parent conjugation sign or exact superspin remains a separate condition; (25) does not assert either one.

This result supplies no sharp lower remainder for the sector bottom, no assertion about a parent's point spectrum, and no global higher-rank Fredholm theorem. It identifies a dense-at-infinity mesh of genuine child point energies using finite-precision operator quasimodes.
