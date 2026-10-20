# SU(4) Mellin spectral current

Date: 2026-10-20. Batch: 060. Status: an extension of the accepted matched weak-current construction from eigenvectors to bounded spectral vectors. The quadratic Mellin field gives an exterior weak Hardy commutator form whose annular error has order $R^{-3}$, below its positive mass of order $R^{-2}$. A compact-core defect remains. This note does not construct a self-adjoint realization of the matched current or assert a threshold limiting absorption principle. The unit [entry](../ENTRY.md) was read in full. The deductions await independent review.

The geometric input is the final pair-flat field in [bounded pair cluster current](bounded-pair-cluster-current.md), together with the physical support placement and signed matching in [global current and first moment](su4-global-current-first-moment.md). The Mellin calculation and its model interpretation are recorded in [Mellin weak current](su4-mellin-weak-current.md). The present issue is whether the physical estimates behind that geometry apply beyond an individual eigenspace.

## Quadratic principal form

Let

$$
q=(5\Phi_{\rm pair})^{1/5},
\qquad
V=\frac{q^2}{6},
\qquad
A=\frac12(\nabla V\cdot p+p\cdot\nabla V).
\tag{1}
$$

The positive Mellin identity is

$$
V=\int_0^\infty N^{-4}U_N\,dN.
\tag{2}
$$

Its additive constant is fixed by $U_N(0)=0$. On compact exterior sets the integral and the required finite derivatives converge. The accepted finite-$N$ positivity therefore gives

$$
\operatorname{Hess}V\ge0,
\qquad
\mathcal R_w[V]\ge c\frac{\rho}{q^3}\ge c'\rho^{-2}.
\tag{3}
$$

All pair and binary whole-child plateaus remain exact. In a $31$ or $22$ row, $A$ acts only on the outer nine-dimensional center; in a $211$ row it acts on the eighteen-dimensional macro center. No child spectral projection is inserted.

Write $\mathcal E_a[f]$ for the corresponding positive product current, including its ground-state transform. For $K_a=S_a^2$ with center kinetic energy $p^2/2$,

$$
\begin{aligned}
\mathcal E_a[f]
&=\langle f,i[K_a,A_a]f\rangle
\ge c\|R_a^{-1}f\|^2,\\
|\mathcal E_a[f]|
&\le C\left(\|p_{\rm macro}f\|^2+
\|R_a^{-1}f\|^2\right)
\end{aligned}
\tag{4}
$$

on a padded exterior annulus. The first line has its positive-form meaning; the absolute estimate in the second line also applies to a complementary coefficient where positivity is not used.

For completeness, let $M=\operatorname{Hess}V$ and $b=\nabla V$. Degree two gives $Mx=b$ and

$$
b\otimes b\le (x\cdot Mx)M=2VM\le C\rho^2M.
\tag{5}
$$

The fixed angular jets give $|M|\le C$, $|\nabla M|\le C\rho^{-1}$ and $|\Delta^2V|\le C\rho^{-2}$. Combining (3)--(5) yields

$$
\boxed{
\|\rho^{-1}Af\|^2\le C\mathcal E_a[f],
\qquad
\|\rho^{-1}i[S_a,A_a]f\|^2
\le CR_0^{-2}\mathcal E_a[f].
}
\tag{6}
$$

Thus a Hilbert-space source is paired with one power of radius. The source weight is one, while a physical charge defect of size $R^{-5/2}$ produces a squared current error of size $R^{-3}$.

## Spectral charge orbit

Fix a physical self-adjoint supercharge $Q$ normalized by $Q^2=H_4$. Let $u$ have spectral support in $[0,M]$. Choose a fixed smooth energy factor $\eta=1$ on a neighborhood of that interval, with support in $[0,M_1]$, and choose

$$
\Lambda>4\sqrt{M_1},
\qquad
u_j=\Lambda^{-j}Q^ju,
\qquad j=0,1,\ldots .
\tag{7}
$$

Every $u_j$ has the same energy support and

$$
Qu_j=\Lambda u_{j+1}.
\tag{8}
$$

This infinite, geometrically decreasing orbit replaces the relation between charge partners at one eigenvalue. It avoids a normalized charge $QH_4^{-1/2}$ at zero. The use of an infinite orbit below is an ordinary convergent sum of quadratic forms.

The required weighted convergence follows directly from the physical first-order charge. Its differential symbol has bounded propagation speed, and its Hermitian polynomial zero-order coefficient does not change that speed. The local energy identity for the charge equation consequently gives, for every fixed real $b$,

$$
\|\rho^b e^{itQ}\rho^{-b}\|
\le C_b(1+|t|)^{|b|}.
\tag{9}
$$

One may first prove (9) with bounded truncations of the zero-order coefficient and pass through the physical self-adjoint charge. Equivalently, the usual finite-speed proof uses only its scalar-cutoff commutator.

The smooth spectral functions

$$
m_j(\lambda)=\left(\frac{\lambda}{\Lambda}\right)^j
\eta(\lambda^2)
\tag{10}
$$

have every fixed finite derivative bounded by
$C_k(1+j)^k\kappa^j$, where $\kappa<1$ is fixed by the slightly larger support of $\eta$. Fourier inversion and (9), with sufficiently many derivatives, prove

$$
\boxed{
\sum_{j\ge0}\|\rho^b u_j\|_{\mathcal V}^2
\le C_{b,M}\|\rho^b u\|^2,
\qquad
\mathcal V=D((H_4+1)^{1/2}).
}
\tag{11}
$$

Here the weighted graph can be written using $\rho^bQu_j$ and $\rho^bu_j$: the difference from applying $Q$ after the weight is the bounded scalar-cutoff commutator. The last use of the spectral support is legitimate in the weighted norm because a smooth function equal to $\lambda$ on that support is covered by the same Fourier estimate.

Let $n_{j,R}$ collect the finitely many padded local physical graph norms used in the chart and refinement calculations. It can include a fixed number of successive orbit terms. Finite overlap and (11) give, for every fixed $b$ needed below,

$$
\sum_{j,R}R^{2b}n_{j,R}^2
\le C_{b,M}\|\rho^bu\|^2.
\tag{12}
$$

In particular the current-error sum will use $b=-3/2$. These are estimates on arbitrary bounded spectral vectors. An arbitrary vector with only a bound on its single form norm is not being assigned (11) or the improved complementary rates below.

## Complementary spectral estimate

Use the actual local fast projection $P=JJ^*$ and its closed complementary form domain. The domain and charge estimates are those of [fixed-rank complement and Schur form](fixed-rank-complement-schur.md) and [retained supercharge](fixed-rank-retained-supercharge.md). On a padded annulus, put

$$
f_{j,k}=J^*\chi_k u_j,
\qquad
g_{j,k}=(1-P)\chi_k u_j.
\tag{13}
$$

The index $k$ numbers a fixed finite sequence of nested spatial paddings. The minimal complementary charge $C=(1-P)Q(1-P)$ has, on these compactly supported complementary vectors,

$$
\|w\|_{\mathcal V_Q}\le C\|Cw\|,
\qquad
\|w\|\le CR^{-1/2}\|w\|_{\mathcal V_Q}.
\tag{14}
$$

The exact projected equation, before taking a norm, is

$$
Cg_{j,k}
=\Lambda(1-P)\chi_k u_{j+1}
+(1-P)[Q,\chi_k]u_j
-Bf_{j,k},
\tag{15}
$$

where $B=(1-P)QJ$. The actual retained-to-complementary charge bound is
$\|Bf\|\le CR^{-1}\|f\|_{\mathcal V_K}$.

The slow part of the scalar-cutoff commutator in (15) has norm $O(R^{-1})$. Its fixed-fast-boundary part is supported on the coercive collar. That collar has a full charge gap of size $cR$, since its Hamiltonian potential gap is $cR^2$. Applying the first-order equation

$$
Q(\zeta_k u_j)
=\Lambda\zeta_k u_{j+1}+[Q,\zeta_k]u_j
\tag{16}
$$

on finitely many further nested coercive collars gives every prescribed inverse-power tail. The derivatives of a fixed fast cutoff are bounded; each use of the coercive gap gains $R^{-1}$. The orbit shift in (16) is bounded on $\ell^2_j$, so it causes no loss. This is a bounded-spectral-vector estimate, replacing the eigenfunction exponential-localization input used in the first-moment argument.

Sum the squared graph estimates from (15) in $j$. Equations (14)--(16), followed by one further padding, imply

$$
G_k\le CR^{-1/2}G_{k+1}+CR^{-1}N_{k+1},
\tag{17}
$$

where $G_k^2=\sum_j\|g_{j,k}\|_{\mathcal V_Q}^2$ and
$N_k^2=\sum_j n_{j,R,k}^2$. Two padded iterations and the unweighted graph bound at the last level give

$$
\boxed{
\sum_j\|g_{j,R}\|_{\mathcal V_Q}^2
\le CR^{-2}N_R^2,
\qquad
\sum_j\|g_{j,R}\|^2
\le CR^{-3}N_R^2,
\quad
N_R^2=\sum_j n_{j,R}^2.
}
\tag{18}
$$

No inverse for a self-adjoint Dirichlet compression of $Q$ is used. Each estimate is applied to an actual vector in the minimal complementary domain and uses (14).

The retained defect is $\Delta f+Ug$, where

$$
\|\Delta f\|\le CR^{-5/2}\|f\|_{\mathcal V_K},
\qquad
\|Ug\|\le C\left(
R^{-3/2}\|g\|_{\mathcal V_Q}+R^{-1}\|g\|\right).
\tag{19}
$$

Consequently (18) gives the actual bulk estimate

$$
\boxed{
\sum_j\|B_{j,R}^{\rm bulk}\|^2
\le CR^{-5}N_R^2.
}
\tag{20}
$$

Ordinary slow cutoff columns remain separate. They are not included in (20).

## Macro derivative and projection switch

The full graph bound in (18) alone gives a complementary quadratic current of order $R^{-2}N_R^2$. That is the same size as the desired Hardy mass, so it is insufficient for exterior absorption. The free macro derivative needs the additional half power.

The active macro variables commute with every inner projection being switched, exactly as in [retained projection current](su4-projection-switch-current.md). On three nested padded rows their equations have the form

$$
S_af_{j,k}
=\Lambda f_{j+1,k}+B_{j,k}^{\rm bulk}
+\sum_\nu M_{k\nu,R}f_{j,k+1,\nu},
\tag{21}
$$

with $M=O(R^{-1})$, $\partial_{\rm macro}M=O(R^{-2})$ and
$\partial_{\rm macro}^2M=O(R^{-3})$. The complete child is a nonnegative spectator, so
$S_a^2\ge |p_{\rm macro}|^2/2$.

Choose nested high-momentum cutoffs whose supports have
$|S_a|\ge2\Lambda$, with separated successive high/low supports. The separated Fourier-multiplier estimate in the projection-current note gives

$$
\|\chi_k M_{k\nu,R}(1-\chi_{k+1})\|
\le CR^{-3}.
\tag{22}
$$

Apply the high-momentum inverse of $S_a$ to (21). In the norm of
$S_a\chi_kf_{j,k}$ the orbit-partner term has coefficient at most $1/2$. Summing in $j$ makes its shift a contraction. It can therefore be absorbed. If $X_k$ is the resulting $\ell^2_j$ high-momentum graph norm, the remaining inequality is

$$
X_k\le CR^{-1}X_{k+1}
+C(R^{-5/2}+R^{-3})N_{k+1}.
\tag{23}
$$

Three padded steps give $X_0\le CR^{-5/2}N_R$. The low-momentum part of $p_{\rm macro}g$ is controlled by $\|g\|$, while its high-momentum part is controlled by this retained-row estimate. Thus

$$
\boxed{
\sum_j\|p_{\rm macro}g_{j,R}\|^2
\le CR^{-3}N_R^2.
}
\tag{24}
$$

The same calculation applies to a corrected coarse extension once its spectrally superposed charge equation is installed below. No corresponding improvement of the complete child derivative is asserted.

The quadratic field has $|d^kv|\le C_kR^{1-k}$ for $v=\nabla V$. Its entire complementary product current consequently obeys

$$
\sum_j|\mathcal C_a[g_{j,R}]|
\le C\sum_j\left(
\|p_{\rm macro}g_{j,R}\|^2+
R^{-2}\|g_{j,R}\|^2\right)
\le CR^{-3}N_R^2.
\tag{25}
$$

The exact two-column projection identity is unchanged, with the partner
$h_j=\Lambda f_{j+1}$ in place of an eigenvalue multiple. Its bulk defects and cutoff-symbol defects have (20). Equations (6), (20), and (25) therefore bound the complete projection-switch contribution by an arbitrarily small part of $\sum_j\mathcal E_a[f_j]$ plus $CR^{-3}N_R^2$.

## Spectral superposition of the corrected lift

The hybrid construction uses $T_q=T+Z_q$ depending on a scalar charge energy. Its pointwise bound for $|q|\le\sqrt M$ is not, by itself, an operator estimate after spectral integration. The required additional fact is the following parameter version of the [local coarse charge lift](su4-local-coarse-charge-lift.md).

Choose all minimal domains, cutoff functions and padding independently of $q$ on a slightly larger fixed interval. For every fixed integer $l\ge0$, its construction satisfies

$$
\begin{aligned}
\|\partial_q^l Z_{q,R}\|_{\mathcal V_f\to\mathcal V_o}
&\le C_lR^{-1},\\
\|\partial_q^l Z_{q,R}\|_{\mathcal V_f\to L^2}
&\le C_lR^{-3/2},\\
\|\partial_q^l E_{q,R}\|_{\mathcal V_f\to L^2}
&\le C_lR^{-5/2},
\end{aligned}
\qquad
E_{q,R}=(S_o-q)T_{q,R}-T(S_f-q).
\tag{26}
$$

Here is the parameter argument. On the fixed minimal complementary domain, the inverse defining the least-squares solution is the coercive normal-operator inverse associated to

$$
a_q(w,v)=\langle(C-q)w,(C-q)v\rangle.
\tag{27}
$$

Differentiating this form inverse gives
$\partial_q^lG_q:L^2\to\mathcal V_Q=O(R^{-l/2})$ and
$L^2\to L^2=O(R^{-(l+1)/2})$. The first estimate at $l=0$ has order one. Indeed each differentiated occurrence of the scalar shift gains a complementary Hilbert inclusion of order $R^{-1/2}$. The fixed slow trimming commutator still contributes
$R^{-1}\|G_qBf\|=O(R^{-5/2})\|f\|_{\mathcal V_f}$.

The cokernel overlap and the fixed-fast trimming terms have arbitrarily high inverse powers uniformly on that larger interval. Their fixed finite $q$ derivatives retain every prescribed power: use the generic higher derivative bounds just obtained and the elementary finite-difference interpolation inequality on the larger interval. The starting power can be chosen as large as needed. This proves (26), including the residual; it does not differentiate a spatial coordinate pullback on an arbitrary input.

For a cut fine extraction $L$, define the spectral lift on the bounded band by

$$
\mathcal T L u
=\int T_q L\,dE_Q(q)u.
\tag{28}
$$

This is an operator-valued spectral integral, defined through Fourier inversion of a smooth compact $q$ cutoff times $Z_q$, plus the ordinary term $TLu$. Its norm is bounded by the $L^1$ norm of that Fourier transform. Two derivatives suffice for the unweighted operator bound; finitely more derivatives, (9), and (26) give every fixed spatial weight used here. This specifies the bounded interpretation of (28), rather than presuming that a pointwise family of operator norms controls a spectral integral.

The exact charge identity is

$$
\boxed{
S_o\mathcal T Lu-\mathcal T LQu
=T(S_fL-LQ)u
+\int E_qL\,dE_Q(q)u.
}
\tag{29}
$$

The uncorrected $T$ on the right is essential. It is exactly the right-hand map in the local lift theorem. No derivative of $(S_fL-LQ)u$ is introduced.

The dyadic assembly and radial matching of the hybrid note now apply to (29). They retain the exact coarse child in the deep region and superpose corrections only where their inner scale $L$ satisfies $L\gtrsim r$. Their supports still have $r\lesssim L$. The scalar partition cancellations are independent of $q$, and $T^*Z_q=0$ holds before spectral integration. Thus the retained left inverse and the common fine row survive exactly.

The resulting hybrid bulk source has (20), also with fixed polynomial annular weights. Finite propagation and the extra finite parameter derivatives in (26) control the weighted spectral superposition. No inner $L^{-5/2}$ remainder is relabeled as an outer $r^{-5/2}$ remainder in the deep region.

## Matched form and annular error

Use the same actual finite incidence cover, shared physical cutoffs and finest retained reference as in [lateral refinement assembly](su4-lateral-refinement-assembly.md). The arbitrary-vector Hilbert comparison of direct and nested extractions is

$$
\|(L_a-L_*)v\|
\le CR^{-3/2}\|v\|+CR^{-2}\|v\|_{\mathcal V}.
\tag{30}
$$

Apply it to every $u_j$ and $Qu_j=\Lambda u_{j+1}$. Subtract the two actual retained charge equations and use (20). This proves the orbit-summed full-graph comparison

$$
\sum_j\|f_{a,j,R}-f_{*,j,R}\|_{\mathcal V_K}^2
\le CR^{-3}N_R^2.
\tag{31}
$$

It is an equation argument. No small $H^1\to H^1$ norm for the coordinate shear is assumed.

For a squared row partition $\theta$, use its actual connection

$$
P_\theta=\theta\theta^T,\qquad
\Gamma=[P_\theta,dP_\theta],
\qquad
\nabla^\Gamma(\theta f)=\theta\,df.
\tag{32}
$$

Covariantize both $S$ and $A$ with this connection. Their exact common-range compression and preservation of $P_\theta$ give

$$
\mathcal C_\Gamma[F]
=\mathcal C[\bar f]+\mathcal C_\Gamma[e],
\qquad
e=(1-P_\theta)F.
\tag{33}
$$

There is no term linear in $e$. Since the quadratic field has bounded first derivative, (31) now implies

$$
\sum_j|\mathcal C_\Gamma[e_{j,R}]|
\le C\sum_j\|e_{j,R}\|_{\mathcal V_K}^2
\le CR^{-3}N_R^2.
\tag{34}
$$

The complete connection curvature is retained in (34). The ordinary scalar IMS current would have order $R^{-2}|f|^2$, which is borderline here. It must be cancelled by (32)--(33); merely calling it a compact error would lose the exterior estimate.

These constructions define a symmetric matched current form $\mathfrak a$ on physical vectors with sufficient spatial graph moments: pull back the specified local coefficient currents through the actual extractions and spectral lifts, and include the finite row-connection terms in (32). The chart operators act on complete retained children. On a common refinement the two representatives are compared before any norm is taken, using (33); a physical projection switch uses the complete two-column identity and (25). This is the same finite weak-form assembly as in the first-moment construction, now with fixed linear maps on the bounded spectral band supplied by (28).

More explicitly, on an incidence patch the retained part of this pullback is
$\langle F_\ell(u),A_{\Gamma_\ell}F_\ell(v)\rangle$, with the actual linear row map $F_\ell$ and squared partition of (32). Whenever that patch uses a coarse row, its orthogonal decomposition $f_o=Tf_n+g$ contributes the additional form $\langle g(u),A_o g(v)\rangle$ with the same physical cutoff. The identity $[A_o,TT^*]=0$ makes this precisely the complete coarse form, with no cross term. A single active row uses its complete product form. Summing these expressions according to the finite squared incidence cover defines $\mathfrak a$; repeated refinements are resolved in their common finest coordinates before the sum. This construction requires no inverse Gram matrix, global fixed-rank bundle, or identification of distinct coarse complementary spaces.

Let $\mathfrak b[u]=2\operatorname{Re}i\,\mathfrak a(H_4u,u)$ denote its weak Hamiltonian commutator on that moment core, with the inner product conjugate-linear in the first entry. The exact two-column calculation gives its principal product current and the same three source pairings as in the eigenstate proof. The second coefficient is now $\mathcal LQu$ and the second physical output is $\mathcal LH_4u$; no eigen-equation is imposed.

In particular, if $F_j$ is the matched bulk defect in the equation for $f_j$, then the source contribution is bounded by

$$
C\sum_j
\|\rho F_j\|
\left(\mathcal E[f_j]^{1/2}
+\Lambda\mathcal E[f_{j+1}]^{1/2}\right).
\tag{35}
$$

The orbit shift has norm at most one in the sum of current energies. Applying Young's inequality to (35), and using (20), (25), and (34), gives the central quantitative estimate

$$
\boxed{
\left|\sum_j\mathfrak b[u_j]
-\sum_j\mathcal E[f_j]\right|
\le\varepsilon\sum_j\mathcal E[f_j]
+C_{\varepsilon,M}\sum_RR^{-3}N_R^2
+\mathfrak k_{\rm in}[u].
}
\tag{36}
$$

The last form is supported in one fixed enlarged physical core, after the original smooth energy factors. Fixed-fast-boundary and incompatible-incidence pieces have the arbitrary polynomial tails proved from (16), and can be included in the displayed $R^{-3}$ budget. The same estimates control the two polarizations of (36).

## Exterior weak Hardy conclusion

Choose a real $F\in C_c^\infty(\mathbb R)$ with support in the fixed energy band, and put $u=F(H_4)v$. Define the orbit-averaged symmetric form on its moment core by

$$
\mathfrak a_{M,F}[v,w]
=\sum_{j\ge0}
\mathfrak a\!\left[
\Lambda^{-j}Q^jF(H_4)v,\,
\Lambda^{-j}Q^jF(H_4)w
\right].
\tag{37}
$$

The series converges by (9)--(11), initially on compact physical tests after smooth energy localization. Since all spectral factors commute with $H_4$, its weak commutator is the sum on the left of (36).

The retained positive mass controls $\rho^{-1}u$ outside the fixed core. The omitted complementary mass has annular size
$R^{-2}\|g_R\|^2\le CR^{-5}N_R^2$, and the coercive omitted part has still smaller tails. On the other hand (12) gives

$$
\sum_RR^{-3}N_R^2
\le C_M\|\rho^{-3/2}u\|^2.
\tag{38}
$$

For $R_0$ large, the part of (38) on $\rho>R_0$ is at most
$C_MR_0^{-1}\|\rho^{-1}u\|^2$. The remaining part is a fixed-core form. Choose $\varepsilon$ small in (36), then $R_0$ large. The exterior error is absorbed by the positive mass in (4).

Consequently the weak commutator has a bounded extension on the spectrally filtered Hilbert space and satisfies

$$
\boxed{
\mathfrak b_{M,F}
\ge c_M F(H_4)\rho^{-2}F(H_4)-K_{M,F},
\qquad K_{M,F}\ \text{compact and self-adjoint}.
}
\tag{39}
$$

The compact term can be chosen positive by enlarging it. More informative than its bare compactness is (36): its exterior tail before absorption has order $R^{-3}$ in the actual localized graph masses, while the desired mass has order $R^{-2}$.

To justify compactness at the core, retain the original physical cutoffs and compact fast kernels in every slot. Smooth energy factors supply arbitrary local elliptic regularity; local Rellich compactness then applies to the core form. The weighted charge-orbit sum converges in operator norm by the geometric bound behind (11). No untruncated spectator identity is declared compact.

Equation (39) is an arbitrary-vector weak commutator statement after a fixed smooth spectral localization. It is stronger in scope than a virial identity for eigenvectors. It does not assert the same complementary rates on all bounded-form-norm vectors without a spectral restriction.

## Source and boundary scope

For a single complete product equation $(K-z)f=g$, the compact-test identity is

$$
\mathcal E[f]
=-2\operatorname{Im}\langle g,Af\rangle
+2\operatorname{Im}z\,\langle f,Af\rangle.
\tag{40}
$$

Equation (6) pairs the first term with $\|\rho g\|$. This weight is sharp for this direct pairing: a fixed-frequency packet at radius $R$ has
$\|\rho^{-s}Af\|/\mathcal E[f]^{1/2}\asymp R^{1-s}$.

For $f_R=\chi(\rho/R)f$, there is also the exact boundary term

$$
-2\operatorname{Im}\langle[K,\chi_R]f,A f_R\rangle,
\qquad
[K,\chi_R]=-\nabla\chi_R\cdot\nabla-\tfrac12\Delta\chi_R.
\tag{41}
$$

Its absolute value is bounded by

$$
C\int_{\{R\lesssim\rho\lesssim2R\}}
\left(|\nabla_{\rm macro}f|^2+R^{-2}|f|^2\right).
\tag{42}
$$

Finite macro Dirichlet energy and $\rho^{-1}f\in L^2$ make (42) tend to zero. A general limiting outgoing state does not satisfy that extra premise. In a positive open free channel, its outgoing leading term
$r^{-(d-1)/2}e^{ikr}a(\omega)$ has shell gradient energy of order $R$, even though $r^{-1}f\in L^2$. Its outer virial flux cancels the growing truncated current. Ordinary outgoing radiation therefore does not remove (41).

At a pure zero-kinetic channel, the decaying harmonic branch $r^{2-d}$ has vanishing shell current, but the complete product can have other open channels. The zero-channel observation cannot be substituted for their boundary calculation.

Finally, the compact defect in (39) is not relatively small in the Hardy norm merely because it is compact on unweighted $L^2$. A complete critical inverse argument still needs an actual core completion or equivalent finite-dimensional treatment, a self-adjoint realization of the chosen matched current with its required regularity, and the corresponding weighted-resolvent/radiation argument. The conditional functional-analytic criterion in the Mellin weak-current note lists those additional inputs. None is inferred from formal positivity or from (39) alone.

The [exterior Dirichlet current](exterior-dirichlet-current.md) gives a concrete further restriction: the natural gradient flow of a smooth exact plateau can fail the required relative second-current bound. The positive form proved here does not remove that obstruction or supply an alternative generator.
