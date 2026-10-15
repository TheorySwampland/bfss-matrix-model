# Internal dynamics of a finite peeled cluster

## Result

The finite terminal cluster geometry supplies actual internal normal frequencies, a local physical charge coordinate system and a finite-rank quantum connection estimate. On a sufficiently small fixed curvature collar, the actual modified selected linear fast charge also has an exact zero line and a gap of order $\lambda r$. It does not yet supply the internal native inverse needed to replace the peeled block by its terminal children.

Keep the parent's parameters throughout:

$$
h=(N^2-1)^{-1},\qquad s=\sqrt{(N^2-1)/N},\qquad
\lambda=hs,\qquad \varepsilon=h/s,\qquad m=h^{5/3}.
\tag{1}
$$

For terminal ranks summing to $k\le K$, internal component gaps of size $r$, and a fixed sufficiently small curvature collar $\delta_A\le c_Kr^2$, the actual normal bosonic frequencies and the absolute fermionic one-particle energies are bounded below by $c_Kr$. The natural normal width, charge gap and finite-rank connection scale are

$$
w=\sqrt{\frac{h}{sr}},\qquad
g=\sqrt{\lambda r},\qquad
b=\frac hr,\qquad
\eta=\frac wr=\frac bg=\sqrt{\frac{h}{sr^3}}.
\tag{2}
$$

The full internal Gauss and density multipliers cost $O_K(h/r)$ on an ordinary physical outer canonical coefficient. This statement retains every terminal child, center and slow Clifford component. It is a first-order statement for all sixteen charges and their common physical core.

A specific term prevents promoting these facts directly to a completed dynamical reduction. The principal-symbol Spin rotation sends the retained slow curvature into a fast linear multiplier $\mathcal C_{\kappa,\beta}$ with

$$
|\mathcal C_{\kappa,\beta}(b,z)|
\le C_K\frac{s\delta_{\rm leaf}(b)}r|z|.
\tag{3}
$$

On a normal Gaussian column its squared norm is bounded by $C_K\lambda r^{-3}\|\delta_{\rm leaf}f\|^2$. The presently available peeled-curvature moment gives the bound $C_Kh^2/r^3$. At $r=h^{7/48}$ this is $h^{25/16}$, which is larger than the mass scale $h^{5/3}$. Thus (3) must stay in the actual modified fast charge. A finite-dimensional argument below incorporates it into that frozen charge without using an unproved terminal-child positivity estimate. The complete native inverse and the resulting ordinary terminal-child form comparison remain unproved here.

The $h/r$ connection scale itself is below mass order after squaring at $r=h^{7/48}$. At the critical scale $r=c h^{1/6}$ it is of mass order. A fixed $K$ removes growing-rank Clifford multiplicity; it does not turn an extra inverse power of $r$ into a constant.

## Physical factor and scope

Use the ordinary physical canonical coefficient after the accepted outer quadratic reduction, with its original parent $h,s$. Its slow space contains the interacting peeled rank-$k$ factor, the interacting rank-$\ell$ bulk, the outer relative center and their full graded Clifford tensor product. On their physical core the canonical charge is the sum of these factors, and their complete forms are nonnegative. This is the accepted interface in the [actual covariant source calculation](core-quadratic-covariant-source.md#physical-directional-source).

The internal construction below acts on the peeled factor. The bulk and outer center are spectators, with their original operators and domains. No child parameter $h_q$ or $s_q$ replaces (1). In particular, this construction does not infer low energy for a child normalized using its own rank or radius.

The distinction from the reconstructed physical outer packet matters. Its full internal gauge action also acts on the original $k\ell$ outer fast fermions. A bound by $C_K$ for that action is not valid merely because the peeled rank is fixed. The finite-rank statements below apply to the ordinary outer canonical factor. Passing an already reconstructed outer packet into this interface requires an actual intertwining estimate; the separate [physical cluster reconstruction](core-quadratic-cluster-return.md#remaining-dynamic-interface) retains exactly this limitation.

## Actual pair gap

Write the terminal block tuple as

$$
b_i=\bigoplus_{\alpha=1}^p b_{\alpha i},\qquad
b_{\alpha i}=a_{\alpha i}I_{q_\alpha}+X_{\alpha i},\qquad
\operatorname{Tr}X_{\alpha i}=0,\qquad \sum_\alpha q_\alpha=k.
\tag{4}
$$

The [finite cluster construction](core-quadratic-cluster-geometry.md#finite-peeled-interface) gives

$$
|X_\alpha|\le C_Kr,\qquad
|a_\alpha-a_\beta|>r,\qquad
\delta_\alpha:=\left(\sum_{i<j}\|[b_{\alpha i},b_{\alpha j}]\|_{\rm HS}^2\right)^{1/2}
\le2\delta_A.
\tag{5}
$$

More information than center separation is available. For each pair of terminal leaves, their first separating ancestor supplies a spatial component $j=j(\alpha,\beta)$ for which the two actual compressed spectra are ordered and have distance greater than $r$. Descendant compression preserves the corresponding Rayleigh-quotient inequalities. On $\operatorname{Hom}(\mathbb C^{q_\beta},\mathbb C^{q_\alpha})$, put

$$
D_i^{\alpha\beta}=L(b_{\alpha i})-R(b_{\beta i}),\qquad
\Lambda_{\alpha\beta}=\sum_i(D_i^{\alpha\beta})^2.
\tag{6}
$$

Then $D_j^{\alpha\beta}$ has a fixed sign and

$$
|D_j^{\alpha\beta}|\ge rI,\qquad
\Lambda_{\alpha\beta}\ge r^2I.
\tag{7}
$$

No replacement of $X_\alpha$ by zero occurs in this estimate. Let $d_{\alpha\beta}=|a_\alpha-a_\beta|$. Equation (5) also gives

$$
c_Kd_{\alpha\beta}^2 I\le\Lambda_{\alpha\beta}
\le C_Kd_{\alpha\beta}^2 I.
\tag{8}
$$

For the lower bound, use (7) when $d_{\alpha\beta}\le C_Kr$, and the triangle inequality for the tuple $D=(a_\alpha-a_\beta)I+L(X_\alpha)-R(X_\beta)$ otherwise. All comparison constants depend only on $K$ and the fixed geometry.

The actual fermion matrix is $M_{\alpha\beta}=\sum_i\gamma^iD_i^{\alpha\beta}$. The Clifford anticommutator yields

$$
\{\gamma^j,M_{\alpha\beta}\}=2D_j^{\alpha\beta},\qquad
\|M_{\alpha\beta}u\|\ge r\|u\|.
\tag{9}
$$

Indeed the real part of $\langle\gamma^ju,M_{\alpha\beta}u\rangle$ equals $\langle u,D_j^{\alpha\beta}u\rangle$, whose absolute value is at least $r\|u\|^2$. Combining this with the large-$d_{\alpha\beta}$ triangle estimate proves $|M_{\alpha\beta}|\ge c_Kd_{\alpha\beta}$.

## Bosonic normal Hessian

Let $V_b$ be the infinitesimal internal orbit map on off-block anti-Hermitian matrices,

$$
V_b\xi=([\xi,b_i])_{i=1}^9,\qquad
\mathcal N_b=\ker V_b^*,\qquad V_b^*V_b\ge r^2I.
\tag{10}
$$

The quadratic bosonic Hessian on $\mathcal N_b$ contains the actual retained-block curvature. On a pair space its departure from $\Lambda_{\alpha\beta}\otimes I_9$ is the spatial commutator matrix, with the standard curvature factor two. The Hilbert–Schmidt estimate is

$$
\left\|\bigl([D_i^{\alpha\beta},D_j^{\alpha\beta}]\bigr)_{i,j}\right\|_{
\rm op}
\le\left(2q_\beta\delta_\alpha^2+2q_\alpha\delta_\beta^2\right)^{1/2}
\le\sqrt{8K}\,\delta_A.
\tag{11}
$$

The mixed trace in the left/right Hilbert–Schmidt expansion is zero because every commutator has zero trace. The longitudinal square vanishes on $\ker V_b^*$; expanding the wedge square $\sum_{i<j}\|D_i z_j-D_j z_i\|^2$ gives the remaining $\Lambda$ and curvature terms.

Consequently, already on the stated geometric collar $\delta_A\le r^2/(8K)$, the bosonic normal Hessian has a positive lower bound $c r^2I$ for $K\ge2$. Its square-root frequencies satisfy

$$
c_Kd_{\alpha\beta}\le\omega_{\alpha\beta}\le C_Kd_{\alpha\beta}.
\tag{12}
$$

For $k=1$ there is no internal normal sector. These conclusions concern actual matrix Hessians and fermion matrices. They do not identify the bottom energy of a selected physical normal charge, a zero eigenspace shared by sixteen charges, or a native differential inverse.

## Local internal coordinate

The geometric off-block tuple of the terminal spectral projectors is not automatically in $\mathcal N_b$. This distinction can be handled locally without declaring the discarded tuple to be a physical normal coordinate.

Shrink the fixed curvature-collar constant, if needed, to $\delta_A\le c_Kr^2$. The geometric decomposition then has

$$
A=b+e,\qquad e\text{ off block},\qquad
|e|\le C_K\delta_A/r\le c'_Kr.
\tag{13}
$$

An internal gauge change and a small change of the block tuple put it in a Coulomb normal chart

$$
A=U(b'+z)U^*,\qquad V_{b'}^*z=0,\qquad
|z|\le C_K|e|,\qquad |b'-b|\le C_K|e|^2/r.
\tag{14}
$$

Here and below such a chart is local and is taken modulo the exact block stabilizer. It does not select a basis inside a terminal leaf. Its gap and leaf-radius bounds retain fixed smaller buffers.

For completeness, the implicit equation uses the block diagonal and off-block parts of $e^{-\xi}Ae^\xi$ and sets their $V^*$ pairing to zero. At $e=0$ its derivative in $\xi$ is $-V_b^*V_b$. Use the orbital variable $(V_b^*V_b)^{1/2}\xi$, rather than its unweighted matrix entries. The relative derivative error is $O_K(|e|/r)$: every additional term contains either $[\xi,e]$, bounded by $C_K|e|\,|\xi|$, or a block-diagonal variation $O_K(|e|\,|\xi|)$ paired with $e$. The bounds

$$
\|(V_b^*V_b)^{-1/2}\|\le r^{-1},\qquad
\|V_b(V_b^*V_b)^{-1/2}\|=1
\tag{15}
$$

give an invertible derivative on a fixed small $|e|/r$ tube. The block-diagonal change starts with $[\xi,e]$ and the second orbit variation; both are $O_K(|e|^2/r)$. This proves (14) by the finite-dimensional implicit function theorem with the displayed weighted bounds. A local cover can be used where one chart does not suffice. No claim of a single global frame is needed.

Changing the fixed collar constant changes the constants in its moment and scalar IMS estimates, without changing their powers of $h,r$. This note does not repeat that scalar localization.

## Complete first-order geometry

Relabel $b'$ as $b$ in the normal chart. Differentiate the constraint $V_b^*z=0$ using an intrinsic normal derivative. Its orbit-direction correction is

$$
\mathcal B_b(\dot b)z
=-V_b(V_b^*V_b)^{-1}(dV_b^*[\dot b])z,
\qquad
|\mathcal B_b(\dot b)z|
\le C_K\frac{|z|}r|\dot b|.
\tag{16}
$$

For the parametrization $U(b+z)U^*$, the other corrections are $[\xi,z]$. Measure the orbit variable by $|V_b\xi|$. Equations (15)–(16) show that its differential, relative to the orthogonal decomposition at $z=0$, is $I+O_K(|z|/r)$. Its inverse and its orthogonal polar factor are uniformly bounded on $|z|<c_Kr$.

Fix a selected spinor $v$. Let $C_s(b,z)$ be the complete coefficient column of the slow momenta in its exact coordinate charge, after eliminating the off-block orbit momentum by Gauss. Let $P_s,P_f$ be the whole retained slow and internal fast Clifford coefficient projections at $z=0$. The column $D=P_sC_s$ is injective with uniformly bounded left inverse on the small tube. Define

$$
A_v=P_fC_s(D^*D)^{-1}D^*,\qquad
R_v=\begin{pmatrix}
(I+A_v^*A_v)^{-1/2}&A_v^*(I+A_vA_v^*)^{-1/2}\\
-A_v(I+A_v^*A_v)^{-1/2}&(I+A_vA_v^*)^{-1/2}
\end{pmatrix}.
$$

Since $A_vD=P_fC_s$, this graph rotation satisfies $P_fR_vC_s=0$ exactly, $R_v(b,0)=I$, and $R_v-I=O_K(|z|/r)$. Its derivative is $O_K(r^{-1})$ on the tube. Thus it eliminates the fast-Clifford coefficients of the selected slow momenta; an arbitrary polar factor of the coordinate Jacobian would not by itself give this identity. The rotation acts on the full slow Clifford space and extends by the identity on spectator factors. Take its local Spin lift and combine it with the exact coordinate change and the square root of the coarea density to define $\mathscr U_v$. For every physical charge $Q_\beta$, $1\le\beta\le16$, the conjugate $\mathscr U_vQ_\beta\mathscr U_v^{-1}$ is an exact first-order operator on the same representation. Only the chosen selected principal symbol has the displayed graph cancellation. The complete internal Gauss equation remains in force.

The connection estimate follows from finite-dimensional geometry. First derivatives of the normal projector and orbit pseudoinverse cost at most $C_K/r$ after their natural orbit factors are combined. Derivatives of the $O(|z|/r)$ differential correction cost $C_K/r$ on the tube. Logarithmic differentiation of the orbit volume gives $\operatorname{Tr}(V_b^\dagger dV_b)$, bounded by $C_K/r$ because the internal orbit dimension is bounded. The remaining density and Spin derivatives obey the same bound. The exact Gauss fermion generator acts on a Clifford module of rank bounded by $K^2$ and has norm at most $C_K$ for a unit internal color direction. Its momentum coefficient is $O_K(r^{-1})$.

Thus the complete internal zero-order quantum multiplier obeys

$$
\boxed{\quad
\|\mathcal A_\beta(b,z)\|\le C_K\frac hr,
\qquad |z|<c_Kr,\quad \beta=1,\ldots,16.
\quad}
\tag{17}
$$

Second derivatives can cost $r^{-2}$. Equation (17) is a first-order charge statement and does not discard such derivatives from a subsequently squared expression. The orbit connection in (17) includes its full internal fermion representation, including the internal fast fermions.

## Domain statement

Start with compact smooth equivariant sections supported in a buffered internal chart. The coordinate change, density multiplication and Spin lift are unitary changes of representation on that physical core. Their exact product rule gives the conjugated charges for all sixteen indices on the same core.

For each fixed $h,r>0$, the coefficients and inverse coordinate map are smooth on a smaller buffered chart. The bounded connection in (17), together with the bounded principal-coordinate maps, therefore transports the minimal graph closures. Gauge-invariant locally Lipschitz scalar cutoffs with bounded weak first derivatives preserve these physical form domains. If the input has native zero Dirichlet trace, the coordinate map transports that trace on the corresponding boundary.

This is a coordinate/domain equivalence for the full internal physical operator. It neither places a charge image in the original Dirichlet operator domain nor imposes a boundary condition at an internal eigenvalue crossing. Crossings inside a retained leaf stay inside that whole leaf. It also does not prove that a projected normal vacuum coefficient belongs to the ordinary terminal-child domain; that requires the dynamical projection and its Gauss transformation.

## Retained charge and curvature term

In the coordinates above the unmodified block-diagonal slow expression is the sum of all actual terminal child charges and their free center charges, with the original parent normalization. Schematically, for each $\beta$,

$$
S_\beta^{\rm leaf}
=\sum_\alpha Q_{\alpha,\beta}^{h,s}(X_\alpha)
+Q_{{\rm center},\beta}^{h}
+Q_{{\rm bulk},\beta}^{h,s}
+Q_{{\rm outer\ center},\beta}^{h}.
\tag{18}
$$

The sum uses the full graded Clifford tensor product. The center metric is the restriction of $\sum_\alpha q_\alpha|da_\alpha|^2$ to the inherited trace constraint. No center Clifford fiber is replaced by a single vector. In the full normal bundle, the coefficient of this expression remains equivariant for the combined slow and fast stabilizer action. Individual child singlet equations cannot yet be substituted.

The actual potential splits into retained block curvature, a linear normal term and a quadratic normal term. Before principal-symbol rotation the last term is bounded by $C_Ks|z|^2$. The Spin rotation has a slow/fast off-diagonal part $W_z=O_K(|z|/r)$. Applied to the retained slow curvature vector $\kappa_{\rm leaf}(b)$, it produces

$$
\mathcal C_{\kappa,\beta}
=-s\,\theta_f\bigl(W_z\kappa_{{\rm leaf},\beta}(b)\bigr)
+O_K\left(s\delta_{\rm leaf}\frac{|z|^2}{r^2}\right),
\quad
\delta_{\rm leaf}^2=\sum_\alpha\delta_\alpha^2\le C_K\delta_A^2.
\tag{19}
$$

The sign depends on which direction the Spin conjugation is written; the displayed first-order term is the transported slow curvature, with its actual Clifford coefficient. More intrinsically, write the unrotated selected potential coefficient as $\kappa_{s,v}+B_{1,v}z+B_{2,v}(z,z)$. Since $R_v(b,0)=I$ and $\kappa_{s,v}$ is slow, its complete linear fast part is exactly

$$
V'_vz=P_fB_{1,v}z
+P_f\bigl(d_zR_v|_{z=0}[z]\bigr)\kappa_{s,v}.
$$

Together with $P_fR_vC_s=0$, this identifies the full linear selected fast symbol: no $z\,p_s$ term is omitted from it. Rotation of $B_{1,v}z$ contributes only at quadratic order. The $h/r$ Gauss, density and Spin derivative multipliers remain separate quantum terms, outside this linear oscillator. Formula (19) is the internal counterpart of the modified fast potential in the accepted [quadratic capture calculation](core-quadratic-capture.md#modified-fast-charge). It cannot be removed while retaining that actual charge.

On the tube, the remaining first-order coordinate error has coefficients bounded by $C_K|z|/r$ times the momentum. The bare quadratic commutator potential and the quantum connection have the bounds just given. Rotating the original linear fast potential creates additional quadratic terms; their coefficients can contain ratios of different pair frequencies and are not all bounded by a single uniform $C_Ks|z|^2$. They must retain their actual root incidence, as in the calculation below. These are coefficient statements for the exact charge. Turning them into a small graph norm requires control of the actual momentum and the complete transformed coefficient ledger on the relevant vectors; a small coefficient alone is not an operator estimate on an unrestricted low selected-charge space.

## What the normal scale pays

For a finite normal Hermite bank whose pair frequencies satisfy (12), its Gaussian moments give

$$
\|zJf\|\le C_Kw\|f\|,\qquad
\|s|z|^2Jf\|+\|\mathcal A_\beta Jf\|
\le C_K\frac hr\|f\|.
\tag{20}
$$

Here $J$ denotes this specified normalized normal column; the estimate does not identify it with an actual common physical vacuum. The quadratic multiplier uses $s w^2=h/r$. Equations (19)–(20) instead give

$$
\boxed{\quad
\|\mathcal C_{\kappa,\beta}Jf\|^2
\le C_K\frac{\lambda}{r^3}\|\delta_{\rm leaf}f\|^2.
\quad}
\tag{21}
$$

For an ordinary outer canonical physical coefficient, the accepted peeled positive-form estimate only gives

$$
s^2\|\delta_Af\|^2
\le C_K\bigl(q_A[f]+\lambda\|f\|^2\bigr).
\tag{22}
$$

Inserting (22) into (21) gives the exact budget $C_K\eta^2q_A[f]+C_Kh^2r^{-3}\|f\|^2$. It can be summed over a row using its actual total form and norm budgets; no estimate of that form by the observed norm squared is needed. For a mass-order family the additive term is $h^2/r^3$, rather than $h^2/r^2$. This is an upper-bound obstruction to the proposed omission; it is not a lower bound on the actual physical energy or a counterexample to a possible improved reduction.

The formal improvement is informative but cannot be used circularly. If an actual reduction had already produced ordinary physical terminal-child coefficients, their radii $|X_\alpha|\le C_Kr$ and the finite-rank Yukawa bound would give

$$
s^2\|\delta_{\rm leaf}f\|^2
\le C_K\left(\sum_\alpha q_\alpha[f]+\lambda r\|f\|^2\right).
\tag{23}
$$

Then (21) would cost

$$
C_K\eta^2\sum_\alpha q_\alpha[f]
+C_K\frac{h^2}{r^2}\|f\|^2.
\tag{24}
$$

The ordinary physical child premise in (23) is precisely one output still required from the internal native theorem. It is unavailable on an arbitrary complementary fast vector. The block Gauss action there includes fast fermions and fast orbital angular momentum; even its coefficient $\lambda r$ is comparable with the internal oscillator gap squared. Fixed rank alone does not justify absorbing that term with an unspecified constant.

## Frequency comparison

An unweighted estimate can also lose an unnecessary factor $r^{-1/2}$ when a low-frequency coordinate meets a high-frequency momentum. The actual center distances constrain this loss. They obey the triangle inequality, and (12) compares the normal frequencies with those distances.

For example a Lie-bracket triple with three distinct block labels has a Hermite-bank bound of the form

$$
\left\|\frac{z_{\beta\gamma}\,h\partial_{z_{\gamma\alpha}}}
{d_{\alpha\beta}}Jf\right\|
\le\frac{C_Kh}{d_{\alpha\beta}}
\sqrt{\frac{d_{\gamma\alpha}}{d_{\beta\gamma}}}\,\|f\|
\le C_K\frac hr\|f\|.
\tag{25}
$$

Indeed $d_{\gamma\alpha}\le d_{\alpha\beta}+d_{\beta\gamma}$, and both denominator distances are at least $r$. The final inequality follows by splitting the square root into $1+\sqrt{d_{\alpha\beta}/d_{\beta\gamma}}$. Terms with repeated labels are estimated directly in their one pair space.

This calculation explains why a finite-rank proof should keep the block structure. Replacing all normal coordinate variances by their largest value and all momenta by their largest value gives the weaker $h/r^{3/2}$ bound. Equation (25) controls the displayed monomial on a fixed Hermite bank. It does not establish the required estimates on the untruncated native complementary domain or prove that all source terms have this monomial structure after projection.

## Scale ledger

The relevant powers, with fixed constants suppressed, are as follows.

| Quantity | $r=h^{7/48}$ | $r=c h^{1/6}$ |
| --- | --- | --- |
| Normal width $w$ | $h^{53/96}$ | $c^{-1/2}h^{13/24}$ |
| Normal charge gap $g$ | $h^{43/96}$ | $c^{1/2}h^{11/24}$ |
| Ratio $\eta=w/r$ | $h^{13/32}$ | $c^{-3/2}h^{3/8}$ |
| Quantum connection $b=h/r$ | $h^{41/48}$ | $c^{-1}h^{5/6}$ |
| Connection form cost $b^2$ | $h^{41/24}=o(m)$ | $c^{-2}m$ |
| Cost of omitting the curvature column using (22), $h^2/r^3$ | $h^{25/16}$ | $c^{-3}h^{3/2}$ |
| Formal returned source $b^2/g$ | $h^{121/96}$ | $c^{-5/2}h^{29/24}$ |

The last row is a scale calculation conditional on an actual inverse of norm $O(g^{-1})$ and an actual source of norm $O(b)$. Neither premise follows from the bosonic and fermionic matrix gaps alone. The curvature-column row is larger than mass order at both scales. The geometric off-block bound is $C_K\delta_A/r$; its ratio to the normal width is not forced to tend to zero by the pointwise collar $\delta_A\le c_Kr^2$. That collar permits $|z|=O_K(r)$, whereas $w/r=\eta\to0$.

## Modified frozen symbol

There is a further frozen conclusion that does not require (23). After reducing the fixed collar constant $c_K$, the actual modified selected linear fast charge, including the first-order term in (19), has an exact selected zero line and a gap $c_K\lambda r$. The collar threshold is not explicit. This conclusion uses finite-rank compactness and the exact linear-oscillator algebra; it is not a native differential capture theorem.

First fix a small $\epsilon>0$. The tuples $X_\alpha/r$ lie in a bounded finite-dimensional set, with dimensions at most $K$. If their commutators tend to zero, any convergent subsequence has a commuting limit. Therefore there is a constant $c_K(\epsilon)>0$ such that $\delta_A/r^2<c_K(\epsilon)$ implies the existence of commuting Hermitian tuples $\widetilde X_\alpha$ with

$$
\sum_\alpha|X_\alpha-\widetilde X_\alpha|\le\epsilon r.
\tag{26}
$$

Subtracting their scalar traces preserves commutation and changes only the fixed constant in this estimate. Keep the same centers and set $\widetilde b_\alpha=a_\alpha I+\widetilde X_\alpha$. For sufficiently small $\epsilon$, the actual component gap in (7) leaves a gap at least $r/2$ for every root of this commuting comparison. Every one of its root lengths is comparable, with constants depending only on $K$, to $d_{\alpha\beta}$. The comparison is used to prove a symbol bound; the operator retains $b_\alpha$, not $\widetilde b_\alpha$.

For the commuting comparison, choose a unit spatial direction $n$ and a real unit spinor $v$ with $\gamma^n v=v$. On a root of vector $d$, both Coulomb constraints are $d\cdot p=d\cdot z=0$. The commuting selected-symbol identity from the accepted [selected-charge frame](core-quadratic-spinor-frame.md#commuting-channel-and-good-spinor) reduces to

$$
|\mathcal C_v(p,z)|^2
=|p|^2+|d|^2|z|^2
+2(n\cdot d)\sum_i\langle p_i,Jz_i\rangle.
\tag{27}
$$

Thus a fixed positive sine angle between $n$ and $d$ bounds this square below by $c(|p|^2+|d|^2|z|^2)$. There are at most $K^2$ root directions. Excluding sufficiently small caps around both signs of these directions leaves a fixed positive fraction of the sphere, with an angle constant depending only on $K$. The same spinor is good for every retained root.

Write the actual modified selected symbol on a pair as $U_vp+V'_vz$, in orthonormal Coulomb normal frames, with the $h,s$ factors omitted. Normalize its potential column by $d_{\alpha\beta}$ and put

$$
T_v^{\alpha\beta}
=\left(U_v,\frac{V'_v}{d_{\alpha\beta}}\right).
\tag{28}
$$

This is a square real map: the internal fast Clifford dimension is twice the real normal dimension. The comparison in (26) changes the normal projector by at most $C_K\epsilon r/d_{\alpha\beta}$. Multiplying that change by the linear potential, of size $C_Kd_{\alpha\beta}$, gives $O_K(\epsilon r)$ before the division in (28). The change of the direct commutator coefficient has the same size. The actual Spin-curvature correction has relative norm at most $C_K\delta_A/d_{\alpha\beta}^2\le C_Kc_K$. Consequently, after identifying the nearby normal fibers,

$$
\|T_v^{\alpha\beta}-\widetilde T_v^{\alpha\beta}\|
\le C_K(\epsilon+c_K).
\tag{29}
$$

Choose $\epsilon$, then $c_K$, small relative to the commuting lower bound in (27). The actual modified symbol obeys

$$
\sigma_{\min}(T_v^{\alpha\beta})\ge c_K,
\qquad \|T_v^{\alpha\beta}\|\le C_K
\tag{30}
$$

for a fixed positive measure of selected spinors. In particular its squared classical stiffness is bounded below by $c_K(|p|^2+d_{\alpha\beta}^2|z|^2)$. The relative curvature is absorbed into the actual frozen coefficient matrix here, not estimated as an additive energy error using (22) or the unproved (23).

The selected-spinor row can also be made scalar and differentiable at the required scale. Use the minimum singular value in (28), take the minimum over the finitely many pair spaces, and apply the accepted smooth scalar normalization over Spin$(9)$. In these variables the derivative of $D_i/d_{\alpha\beta}$ and of the normal projector is $O_K(r^{-1})$. Moreover $d[X_{\alpha i},X_{\alpha j}]$ is $O_K(r|db|)$, so differentiating the normalized curvature correction in (29) also costs only $C_K/r$. Singular values are Lipschitz in their matrices. The resulting scalar row $f_g$ satisfies

$$
\int f_g^2\,dg=1,\qquad
\int|\nabla_bf_g|^2\,dg\le C_Kr^{-2}.
\tag{31}
$$

The row is defined from the intrinsic symbol and is gauge invariant; rotating the full label gives spatial covariance. It keeps the actual modified coefficient on every active label. This step uses no selected eigenvector derivative and no internal eigenvalue gap within a leaf.

## Exact linear oscillator

For an active spinor, let $E'_v$ be the actual modified linear frozen charge just described. Its bosonic variables have the canonical symplectic form, and its real fast Clifford space has the same dimension as the full normal phase space. For any invertible real coefficient map $T$, a charge $\theta(T\xi)$ is an exactly solvable supersymmetric linear oscillator: the positive bosonic quadratic form and its fermionic commutator have the same symplectic frequencies.

One can see this directly without a vacuum ansatz. Orthogonally reduce the nonsingular skew matrix $TJT^t$ to two-dimensional blocks $\nu_jJ_2$, where $J$ is the canonical symplectic matrix and $\nu_j>0$. The orthogonal transformation is allowed to have either determinant; its Clifford implementation is then in Pin, with the parity of the physical family subsequently fixed by continuation. The matrix obtained by composing $T^{-1}$, that orthogonal transformation and the diagonal factors $\sqrt{\nu_j}$ is symplectic. Its canonical unitary transformation on the bosons, together with this Clifford transformation, puts the charge into a sum of independent one-dimensional supersymmetric oscillators. Their bosonic ground terms cancel their filled fermionic ground terms. The kernel is one line and the first positive squared-charge energy is bounded below by a fixed multiple of $\min_j\nu_j$.

For (28)–(30), first put $z=\sqrt{h/s}\,x$, so the charge has overall factor $\sqrt\lambda$ and the remaining momentum is $-i\partial_x$. Then make the canonical pair rescaling $p_x\mapsto\sqrt{d_{\alpha\beta}}\,p_x$, $x\mapsto x/\sqrt{d_{\alpha\beta}}$. The coefficient bounds (30) give squared-charge frequencies $\nu_j\asymp_K\lambda d_{\alpha\beta}$. Consequently

$$
\boxed{\quad
\dim\ker E'_v=1,\qquad
(E'_v)^2\ge c_K\lambda r(1-P'_v).
\quad}
\tag{32}
$$

The kernel in (32) is the fast kernel. Tensoring with the complete slow Clifford space leaves that whole slow fiber intact. The normal position and momentum moments have the pair scales used in (20) and (25). The central block torus is neutral on the line: it commutes with the family, its character is discrete, and the invertible-symbol deformation to the commuting reference preserves the neutral character of the usual root vacuum. The parity is preserved by the same argument. No equality of the lines obtained from different selected spinors is asserted.

There is also a covariant projector derivative bound. Differentiating the retained block curvature costs $C_Kr$; the relative symbol derivatives and the pair frequency derivatives cost $C_K/d_{\alpha\beta}$. The finite oscillator moments therefore give $\|(\nabla_bE'_v)J_v\|\le C_K\sqrt{\lambda d_{\alpha\beta}}/d_{\alpha\beta}$ on one pair. Differentiating $E'_vJ_v=0$ in the orthogonal complement and using the pair version of (32) yields

$$
\|\nabla_bP'_v\|\le C_K/r.
\tag{33}
$$

This is a covariant line-projector statement; a global phase or a globally trivial Berry connection is not claimed. Local normalized sections can be used on buffered patches, retaining their actual connection. The ordinary terminal-child coefficient domain, its stabilizer transformation and the range of the full differential charge still need the native argument below. The frozen line (32) alone is not such a coefficient map.

## Remaining native statement

The concrete internal reduction still requires the actual modified selected fast charge, including (19), to be used in its moving physical normal bundle. A complete result must establish the following on that operator and its original minimal form domain.

* A complementary native inverse with norm $C_K(\lambda r)^{-1/2}$, retaining the residual Gauss action and its range projection.
* A source and returned-source estimate with the $r$ powers needed in the scale ledger, including normal polynomial terms, unequal pair frequencies, the moving normal projection and the transported slow curvature.
* A physical coefficient map into the ordinary terminal-child domain, with all centers and slow Clifford factors retained, before using (23) or counting those children.
* A comparison for the same physical vectors and the sixteen charges. Selecting different frozen zero columns for different charges does not provide that comparison.

Equations (7), (12), (14), (17) and the domain transport are proved local interfaces for this next step. Equations (26)–(33) additionally incorporate the dangerous curvature term into the actual modified frozen charge on a smaller fixed collar. Equations (19)–(24) show why omitting that term or using terminal-child positivity before the native reduction would be unjustified. The remaining problem is its full differential complementary gap and source/domain comparison, with the actual Gauss term retained. No exact terminal-child factorization, nonzero original observed norm, physical point-spectrum atom or answer to the original positive-point-spectrum question is inferred.

## Source record

The exact own-unit ENTRY was read in full at the start of batch 60. The new finite cluster geometry was read in full. The earlier outer quadratic reduction and its physical canonical factor were used as accepted interfaces; their old proofs were not reopened. The new local gap, normal-coordinate, connection and scale calculations are displayed here.

One existing helper was reused for new finite-rank gap and native-domain analysis, without expanding the agent tree. Its final temporary derivation was read in full. The new physical cluster reconstruction was also read in full and is cited only at its separate scope. The earlier commuting selected-symbol identity is used as a precise algebraic interface; the shrinking-gap compactness and modified-symbol argument are given here. No numerical research calculation, external retrieval, other research unit, partner-local or partner-linked source, excluded batch-30 source, index edit, git operation or forum action is used. Only this new work note is written in the repository.

## Subsequent development

The sixty-first batch pays a narrower normal tube and constructs both the actual fast-odd and complete physical complementary inverses on their original minimal domains. It controls the full graph source, native range defect, norm capture and one physical reconstruction with the leading energy bound for all sixteen charges. The compressed vacuum-bundle operator still needs comparison with ordinary terminal-child physical charges. See the [native response theorem](core-quadratic-cluster-native.md).
