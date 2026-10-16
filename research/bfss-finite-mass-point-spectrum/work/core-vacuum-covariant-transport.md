# Coupled transport of the actual covariant source

## Result

The actual fermion color charge has a complete two-step native source equation. Its nonzero energy and that of its force source remain in fixed positive Hamiltonian bands. This gives a source equation for the descendant constructed in the preceding batch, while preserving its external adjoint covariance.

Use the original full ambient Hamiltonian $\mathsf A=L/h$ on the same global or native Dirichlet domain. Define

$$
C=\delta G,\qquad K=\frac1h[C,B],\qquad
Z=C\psi,\quad W=K\psi,\qquad B=\Phi+2U.
\tag{1}
$$

Here $C$ and $K$ are columns indexed by the complete color algebra. The new actual equations are

$$
\boxed{\quad
\mathsf A Z+2W=o_{\mathcal H_{\mathsf A}'}(1),\qquad
\mathsf A W-\mathscr J\psi=o_{\mathcal H_{\mathsf A}'}(1),
\quad}
\tag{2}
$$

with the complete first-order source

$$
\mathscr J=[\mathsf A,K]
=-2\sum_j(\partial_jK)h\partial_j+\frac2h[B,K],
\qquad
\|\mathscr J z\|_{\rm col}\le C\|z\|_{\mathcal H_{\mathsf A}}.
\tag{3}
$$

The kinetic current in (3) is retained. Neither equation claims that the actual vector belongs to the operator domain of $\mathsf A$.

Both $Z$ and $W$ have uniformly bounded native form norm, and

$$
\boxed{\qquad
q_{\mathsf A}[Z]=4\langle\psi,U\psi\rangle+o(1),\qquad
\operatorname{Re}\langle Z,\mathscr J\psi\rangle=-2\|W\|^2+o(1).
\qquad}
\tag{4}
$$

Consequently nonzero actual mass in the positive-potential observation produces a nonzero covariant force source in a fixed positive $\mathsf A$ band. More precisely, for a fixed bounded interval $I\subset(0,\infty)$, all three actual vectors obey

$$
\mathbf1_I(\mathsf A)W
=-\tfrac12\mathsf A\mathbf1_I(\mathsf A)Z+o_{L^2}(1),\qquad
\mathbf1_I(\mathsf A)\mathscr J\psi
=-\tfrac12\mathsf A^2\mathbf1_I(\mathsf A)Z+o_{L^2}(1).
\tag{5}
$$

Some fixed $I=[\epsilon,R]$ retains a nonzero norm of each vector if $\liminf\|\psi\|>0$. In fact the energy tails of $Z$ and $W$ are tight:

$$
\limsup_{h\to0}\int_{(R,\infty)}\lambda\,d\mu_Z(\lambda)\le\frac C{R^2},\qquad
\limsup_{h\to0}\int_{(R,\infty)}\lambda\,d\mu_W(\lambda)\le\frac C R.
\tag{6}
$$

There is also a native lower-end spectral estimate, proved below without requiring that a supercharge preserve a Dirichlet spectral domain. The row as well as the column form bounds now hold for the smooth inertia truncation $C_\kappa$ and its normalized force column. Thus their complete source commutators can be transferred in the form dual.

The fixed-band vanishing already known for the *physical raw tuple* does not apply to $W$ or $\mathscr J\psi$, which are adjoint-covariant columns. The source equations below establish that distinction explicitly. They do not prove the required physical raw-response cancellation or the disappearance of the vertical inverse-inertia current. These seventy-first-batch derivations are pending independent review.

## Actual setting

Retain the full representation, charge normalization, support and native domain from [the actual orbit source](core-vacuum-orbit-source.md). In particular,

$$
\begin{gathered}
d=N^2-1,\quad h=d^{-1},\quad s=\sqrt{d/N},\quad
\delta=hs=(Nd)^{-1/2},\\
L=-h^2\Delta+2\Phi+2U,\quad \mathsf A=L/h,\quad
S_\alpha=Q_\alpha/\sqrt h,\quad
q_{\mathsf A}[z]=\frac1{16}\sum_\alpha\|S_\alpha z\|^2.
\end{gathered}
\tag{7}
$$

The trace identity in (7) is valid on every ambient fermion section. The complete Gauss term cancels in the spin trace; it has not been deleted separately in a single-charge equation. For a column, the form and norm in this note mean the direct sum over its external indices.

The actual physical section $\psi=P_0\psi$ has $\|\psi\|\le C$, $q_{\mathsf A}[\psi]=o(1)$, and $\|B\psi\|=O(\sqrt h)$. Its existing support lies in

$$
x_-\le x=|y|\le\rho,\quad U\ge u_->0,\quad
s\|\mathcal A(\omega)\|\le M,\quad
\omega=y/x,\quad X=s^2R_\omega^*R_\omega\le M^2I.
\tag{8}
$$

A fixed gauge-invariant buffer $\theta$ equals one near this support and obeys $|\nabla\theta|\le Cs$, with the same type of bounds on its enlarged support. Its native scalar multiplier cost is $O(hs^2)=O(N^{-1})$.

Write $\mathcal F=(F_{ia})$ for the full Yukawa coefficient column. The accepted representation and force-current bounds are

$$
\delta^2C_G\le24I,\quad
\delta^2\mathcal F^*\mathcal F\le240I,\quad
\Phi=\delta\mathcal J(\mathcal A(y)),\qquad
\left\|\frac1h[B,\delta\mathcal F]\right\|_{\rm col}\le C.
\tag{9}
$$

The last estimate uses the complete uncompressed current from [the angular transport identity](core-vacuum-angular-transport.md). All estimates are on the fixed buffered cap. Their proof is accepted here without a new audit.

## Covariance and single-charge positivity

Let $\mathscr G_b=D_b-iG_b$ be the physical Gauss operator, and let $A_b^{\rm ext}=\operatorname{ad}_{T_b}$ act on the external color index. A covariant column $z$ satisfies

$$
\mathscr G_bz=A_b^{\rm ext}z.
\tag{10}
$$

The columns $C\psi$, $K\psi$, and their smooth equivariant inertia truncations satisfy (10). Gauge invariance of $\mathsf A$ means that its spectral projections preserve this covariant subspace. This does not make each component physical.

For a real unit spinor $v$, the complete superalgebra on this subspace gives

$$
\|S(v)z\|^2
=q_{\mathsf A}[z]-2\sum_i(v^T\gamma_i v)\langle z,T_i z\rangle,
\qquad T_i=i s\operatorname{ad}_{y_i}^{\rm ext}.
\tag{11}
$$

The sign follows the convention in (10); exchanging the sign convention exchanges the two choices used next. The external matrices $T_i$ are Hermitian. Choose a unit eigenvector of $\gamma_i$ with eigenvalue $+1$ or $-1$. Anticommutation gives zero expectation of the other $\gamma_j$. Thus, as native forms on covariant sections,

$$
-\tfrac12\mathsf A\le T_i\le\tfrac12\mathsf A,\qquad
|\langle u,T_i v\rangle|
\le\tfrac12\sqrt{q_{\mathsf A}[u]}\sqrt{q_{\mathsf A}[v]}.
\tag{12}
$$

The second inequality is the bounded-form consequence of the first, by polarization. The external color action survives at this scale. In unscaled variables its single-charge correction is $O(h)$ on the cap, but after division by $h$ it is generally order one.

Each $T_i$ preserves covariance. Since it acts only on the external color factor, it commutes with the fermion potential and Clifford principal matrices. Its exact charge commutator is a Lie--Clifford block:

$$
[S_\alpha,T_i]
=\sqrt h\,s\sum_a c(e_a\otimes\gamma_i e_\alpha)A_a^{\rm ext},
\qquad \|[S_\alpha,T_i]\|\le C.
\tag{13}
$$

The block norm before the prefactor is $C\sqrt N$, while $\sqrt h\,s\sqrt N=1$. Consequently, on the buffered cap,

$$
q_{\mathsf A}[T_i z]\le C\bigl(q_{\mathsf A}[z]+\|z\|^2\bigr),\qquad
\sum_i\|T_i z\|^2
\le C\sqrt{q_{\mathsf A}[z]}\sqrt{q_{\mathsf A}[z]+\|z\|^2}.
\tag{14}
$$

The second estimate uses (12) with $u=T_i z$ and then sums over the fixed nine indices. All steps extend from the compact covariant core by the original form closure.

## Lower spectral endpoint

Suppose first that a covariant $z$ has the support (8) and lies pointwise in the color range $X\ge\kappa>0$. Since

$$
\sum_iT_i^2=x^2X,
\tag{15}
$$

(14) implies $q_{\mathsf A}[z]\ge g_\kappa\|z\|^2$, with $g_\kappa>0$ depending only on $\kappa$ and the cap. For example, if $C$ is the constant in (14), one can take
$g_\kappa=(\sqrt{1+4\kappa^2x_-^4/C^2}-1)/2$.

There is a stronger spectral statement. Put $v=\mathbf1_{[0,\epsilon]}(\mathsf A)z$. The scalar buffer and (14) give

$$
q_{\mathsf A}[\theta v]\le(2\epsilon+C/N)\|v\|^2,\qquad
\|(T_i\theta v)_i\|\le C(\epsilon+N^{-1})^{1/4}\|v\|,
\tag{16}
$$

for $0\le\epsilon\le1$. No claim is made that $S_\alpha v$ belongs to the form domain. Let $R=(x^2X)^\dagger$ on the pointwise range occupied by $z$. It is used only as an $L^2$ multiplier, without differentiation. Since $\theta=1$ near $\operatorname{supp}z$,

$$
\|v\|^2=\langle z,v\rangle
=\sum_i\langle T_iRz,T_i\theta v\rangle,\qquad
\sum_i\|T_iRz\|^2\le\frac{\|z\|^2}{x_-^2\kappa}.
\tag{17}
$$

Therefore

$$
\boxed{\quad
\|\mathbf1_{[0,\epsilon]}(\mathsf A)z\|^2
\le C_\kappa(\epsilon+N^{-1})^{1/2}\|z\|^2.
\quad}
\tag{18}
$$

This applies to $C_\kappa\psi$, its actual vacuum compression, and its normalized force column whenever their native form bounds and the stated color support hold. It does not presume that a spectral projection preserves spatial or inertia support.

For the unweighted actual $Z=\delta G\psi$, physical Gauss gives

$$
\|\mathbf1_{[0,\kappa]}(X)Z\|^2
\le\kappa\|h\Lambda_\omega^{\dagger/2}G\psi\|^2\le C\kappa.
\tag{19}
$$

In the pairing $\langle Z,\mathbf1_{[0,\epsilon]}(\mathsf A)Z\rangle$, split $Z$ at $X=\kappa$. The low piece is bounded using (19), while the high piece uses the inverse in (17). The pointwise splitting is never differentiated. This gives

$$
\|\mathbf1_{[0,\epsilon]}(\mathsf A)Z\|
\le C\sqrt\kappa+C\kappa^{-1/2}(\epsilon+N^{-1})^{1/4}.
\tag{20}
$$

Choosing $\kappa=(\epsilon+N^{-1})^{1/4}$ proves

$$
\|\mathbf1_{[0,\epsilon]}(\mathsf A)Z\|^2
\le C(\epsilon+N^{-1})^{1/4}.
\tag{21}
$$

The constant is uniform because this argument never differentiates the varying inertia split. Equation (21) is an actual low-inertia charge estimate, not a uniform inverse-inertia gap.

## A constant block supplies the missing row

The preceding batch bounded $C_\kappa$ as a native column. To transfer the entire source, the adjoint row is needed as well. The following constant-coefficient argument supplies it.

First take $C=\delta G$. Its coefficients are independent of $y$, and the exact commutator is

$$
[\mathsf A,C]=-2K,\qquad
K=-\frac iN R_y^*\mathcal F=-i sR_y^*(\delta\mathcal F).
\tag{22}
$$

The common unit factor in the second expression follows the Gauss convention; the definition in (1) fixes it. Equation (9) and $s\|R_y\|\le C$ give $\|K\|_{\rm col}\le C$.

On the direct sum of the physical sector and the covariant column sector, form the constant self-adjoint block

$$
\mathbb M=\begin{pmatrix}0&C^*\\C&0\end{pmatrix},\qquad
\|\mathbb M\|\le\sqrt{24},\qquad
[\mathsf A_{\oplus},\mathbb M]
=\begin{pmatrix}0&2K^*\\-2K&0\end{pmatrix}.
\tag{23}
$$

The unitary $e^{it\mathbb M}$ preserves the spatial support, the original Dirichlet trace, and the direct sum of the physical and covariant sectors. It commutes with the kinetic operator. On a compact native core vector supported in the buffered cap, direct conjugation of the multiplication potential therefore gives

$$
\left|q_{\mathsf A_\oplus}[e^{it\mathbb M}z]-q_{\mathsf A_\oplus}[z]\right|
\le C|t|\|z\|^2.
\tag{24}
$$

Choose a fixed smooth compactly supported $g$ equal to the identity on $[-\sqrt{24},\sqrt{24}]$. The Fourier formula $g(\mathbb M)=\mathbb M$, together with (24), proves a uniform native form bound for $\mathbb M$. Thus *both* $C$ and $C^*$ are bounded between their respective native form spaces. The proof uses no invariance of a spectral domain under a supercharge.

The same argument applies to the constant full force column $D=\delta\mathcal F$: (9) bounds $[\mathsf A,D]=2[B,D]/h$ as a complete column. Hence $D$ and $D^*$ are native multipliers.

Now $K=MD$, where $M=-i sR_y^*$ is a scalar-color rectangular matrix. It commutes with the fermion potential and principal Clifford matrices, and both orientations satisfy

$$
\|M\|\le C,\qquad
\left\|\sqrt h\sum_j\Gamma_{j\alpha}\partial_jM\right\|
+\left\|\sqrt h\sum_j\Gamma_{j\alpha}\partial_jM^*\right\|\le C.
\tag{25}
$$

These are the same Lie--Clifford blocks of norm $s\sqrt N=\sqrt d$ before multiplication by $\sqrt h$. The charge product rule therefore makes $M$ and $M^*$ native matrix multipliers. It follows that $K$ and $K^*=D^*M^*$ are both bounded on the native form spaces.

More generally, the accepted contracted derivative estimate for $f_\kappa(X)$ gives

$$
\|f_\kappa(X)\|\le C_\kappa,\qquad
\|[S_\alpha,f_\kappa(X)]\|\le C_\kappa.
\tag{26}
$$

This self-adjoint color matrix is a native multiplier in either orientation. Consequently

$$
C_\kappa=f_\kappa(X)C,\quad C_\kappa^*=C^*f_\kappa(X),\quad
H_\kappa=C_\kappa^*C_\kappa
\tag{27}
$$

are now legitimate native column, row and physical-sector multipliers, respectively. The normalized force column is
$[C_\kappa,q_{\rm full}]/h=f_\kappa(X)K/(x\eta)$, where $\eta=\sqrt{2U}/x^2$; it and its adjoint row have the same type of form bound. This closes the row gap left open in the preceding batch. With the accepted native bound for $P_0$, the same factorization applies to the vacuum compression.

## Complete actual source

Because $q_{\mathsf A}[\psi]=o(1)$, the actual equation $\mathsf A\psi=o_{\mathcal H_{\mathsf A}'}(1)$ holds. The newly proved adjoint row permits its transfer through $C$: for an arbitrary covariant form test, insert the buffer $\theta$ equal to one near the support of $\mathsf A\psi$, and use $C^*(\theta v)$ as a uniformly controlled physical form test. This proves the first equation of (2). In particular no uncontrolled sum over color components is used in the dual error.

For the next equation, $K$ is linear in $y$, so $\Delta K=0$. Its constant derivative block is

$$
\partial_{ib}K_a=\frac1N[G_a,F_{ib}].
\tag{28}
$$

The norm of this block from the coordinate index $(i,b)$ to the color index $a$, with its full fermion action, is uniformly bounded. To see the dimension cancellation, fix $i$. The matrix is the adjoint coupling to $F_i=G_{i,+}-G_{i,-}$, divided by $N$. Each of the two terms is an eight-copy spin coupling and has norm $O(N)$.

One can verify that bound directly from the already used Lie--Clifford estimate. For one adjoint Clifford copy, put $L_a=-iA_a^{\rm ext}$ and $\mathcal D=\sum_aL_a c(e_a\otimes u)$. Clifford expansion gives $\mathcal D^2=2NI-2\sum_aL_aG_a^{(u)}$. Since $\|\mathcal D\|\le C\sqrt N$, the coupling has norm $CN$. Sum the eight copies in each eigenspace and then join the fixed nine spatial blocks. This proves the required operator block bound, without replacing it by a dimension-dependent Hilbert--Schmidt norm.

The potential commutator in (3) is also uniformly bounded as a column: write $K=MD$, use that $M$ commutes with $B$, and use (9). Together with
$\|h\nabla z\|\le C\|z\|_{\mathcal H_{\mathsf A}}$ on the patch, this proves (3). The new $K^*$ row bound transfers $K\mathsf A\psi$ in the same native dual sense and proves the second equation of (2).

For the inertia-truncated column $Z_\kappa=f_\kappa(X)Z$, the complete transferred equation is instead

$$
\mathsf A Z_\kappa+2f_\kappa(X)W
=[\mathsf A,f_\kappa(X)]Z+o_{\mathcal H_{\mathsf A}'}(1).
\tag{29}
$$

Its cutoff source is uniformly bounded at fixed $\kappa$ but has not been shown small. In native weak form,

$$
[\mathsf A,f_\kappa(X)]
=\frac1{16}\sum_\alpha
\bigl(S_\alpha[S_\alpha,f_\kappa(X)]
+[S_\alpha,f_\kappa(X)]S_\alpha\bigr).
\tag{30}
$$

This formulation needs only the first derivative in (26). It retains the full cutoff current, without differentiating an inertia projection or assuming a gap as $\kappa\downarrow0$.

## Energy and common spectral band

The exact color Casimir identity gives a useful sum rule:

$$
\operatorname{Re}\langle Z,W\rangle
=\frac1{2h}\left\langle\psi,\sum_a[C_a,[C_a,B]]\psi\right\rangle
=\langle\psi,\Phi\psi\rangle.
\tag{31}
$$

Indeed, $\sum_a[G_a,[G_a,\Phi]]=2N\Phi$ and $\delta^2N=h$. Pair the first equation of (2) with the form-bounded $Z$. Equation (31) and $B\psi=O(\sqrt h)$ prove the first identity in (4). Pair the two equations of (2) against $W$ and $Z$, respectively, to obtain the second identity in (4).

To prove (6), on $\lambda>R\ge1$ apply $\lambda^{-1/2}$ to the first equation of (2). The native dual error remains $o(1)$ after that operation. Since $W$ has bounded form norm,

$$
\|\mathbf1_{(R,\infty)}(\mathsf A)\mathsf A^{1/2}Z\|
\le\frac2R\|\mathsf A^{1/2}W\|+o(1).
\tag{32}
$$

The second equation of (2), with only the $L^2$ bound for $\mathscr J\psi$, gives the analogous estimate for $W$ with $R^{-1/2}$. This proves both energy-tail statements. At the lower endpoint, the first equation gives the additional force estimate

$$
\limsup_{h\to0}\|\mathbf1_{[0,\epsilon]}(\mathsf A)W\|^2\le C\epsilon^2.
\tag{33}
$$

Every fixed bounded spectral projection maps $\mathcal H_{\mathsf A}'$ to $L^2$. Applying it to both equations in (2) proves (5). The positive energy in (4), the upper energy tail (6), and the bound of the energy below $\epsilon$ by $\epsilon\|Z\|^2$ show that some fixed $[\epsilon,R]$ carries nonzero energy and hence nonzero norm of $Z$. Equation (5) then supplies nonzero norm of $W$ and $\mathscr J\psi$ on that same interval. The sharper lower-end estimate (21) additionally controls the entire norm of $Z$ near zero.

The second identity of (4) can be written as the actual current balance

$$
\|W\|^2
+\operatorname{Re}\left\langle Z,\frac1h[B,K]\psi\right\rangle
=\operatorname{Re}\left\langle Z,\sum_j(\partial_jK)h\partial_j\psi\right\rangle+o(1).
\tag{34}
$$

The right side is the kinetic current from the full source. It is not discarded or assigned a sign. The factor relating the force here to the normalized force in the vertical radial equation is $K=x\eta[C,q_{\rm full}]/h$.

## Physical raw interface

The existing fixed-band escape statement concerns the physical raw tuple
$k_\alpha=h^{-1}[Q_\alpha^0,B^0]\psi+o_{L^2}(1)$ and its equivalent physical mean, as stated in [the exact vacuum equation](core-negative-vacuum-equation.md). On the retained branch these vectors tend to zero in the physical native form dual, so every fixed physical $\mathsf A$ band vanishes.

Equations (2)--(5) concern different, fully specified actual columns: the external adjoint charge $\delta G\psi$, its gauge force $[\delta G,B]\psi/h$, and the complete next source (3). Their single-charge Gauss equation is (10)--(11), with an order-one external term at the $\mathsf A$ scale. It cannot be replaced by the physical scalar Gauss equation used for the raw tuple.

The new row theorem pays transfer through $C$, the complete force column, and their scalar-color inertia factors. It does not identify the physical Clifford contraction in the raw response with one of these columns. In particular the row used for that contraction has additional moving Clifford coefficients; its full current is not the scalar-color derivative in (26). No bounded native reconstruction of $W$ or $\mathscr J\psi$ from the vanishing physical raw tuple has been proved.

The new coupled equations therefore establish a nonzero actual covariant force source in the same fixed positive band as its charge descendant, and keep the next kinetic current explicit. A contradiction with raw fixed-band escape would require the missing physical reconstruction or a new estimate on the complete current in (34). The vacuum vertical identity also retains its radial observation term and inverse-inertia second commutator. Neither that cancellation nor the original point-spectrum question is resolved here.

## Provenance

The new arguments are the native covariant endpoint estimate, the constant-block row theorem, the complete two-step actual source equation, and its common-band energy consequences. The existing helper checked these finite new interfaces; the parallel centered branch supplied the compressed-source context and independently observed the row factorization. Accepted older identities were used without a new audit. Only this new note was written. No external source, numerical research computation, other research unit, partner material, new helper, old-note edit, index edit, git action or forum action was used.
