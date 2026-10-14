# Returned metric in the quadratic slice

## Result

The quadratic slow metric can be treated more accurately than its preceding Hilbert–Schmidt row bound. Its complete Gaussian mean, the actual peeled-block and relative-center derivative row, and the actual fourth-and-higher normal derivative row all have mass-compatible errors. The unresolved direct derivative row is specifically the leading quadratic metric acting on the traceless bulk derivative of the complementary fast vector.

There is also an actual-domain way to reorganize that last row. The compressed minimal complementary charge has a singular gap, and its Moore–Penrose inverse constructs a bounded spectral-window intertwiner containing the complete differential source. The exact adjoint identity replaces the derivative of the actual complementary vector by a returned operator and an explicit cokernel term. It does not yet bound the remaining static return or cokernel at mass order.

The quadratic window requires care. The accepted canonical estimate has an $O(h)$ floor, so a fixed window $|D_s|\le\delta\sqrt h$ does not give asymptotically full norm capture. A window

$$
\Lambda_N=L_N\sqrt h,\qquad
L_N=N^\zeta,\qquad 0<\zeta<\frac1{24},
\tag{1}
$$

does give vanishing canonical norm loss while keeping the two-term returned-series tail below mass order. The static return and cokernel remain present. This conclusion uses the quadratic estimates below and does not import the stronger canonical floor available in the component-slice branch.

Retain the accepted notation

$$
h=(N^2-1)^{-1},\quad
s=\sqrt{(N^2-1)/N},\quad
\varepsilon=h/s,\quad \lambda=hs,\quad
m=2k\ell,\quad k\le K,\quad N=k+\ell,
\tag{2}
$$

and the transverse collar $r_0=C_0s^{-3/2}$. All constants are at fixed observation parameter, fixed selected-symbol buffer, fixed radius and fixed peeled rank. The selected spinor label is held fixed during slow differentiation. The full Gauss generator, half-density and graph Spin transform are retained. The accepted actual inputs are [quadratic capture](core-quadratic-capture.md), [canonical transfer](core-quadratic-slow-transfer.md), and the [coupled projected connection](core-quadratic-projected-connection.md).

Write $u=\mathcal U_v\psi$, $D=\mathcal U_vQ_v\mathcal U_v^{-1}$, $J\eta=\Omega'\eta$, $P=JJ^*$, and $w=(1-P)u$. Until the domain section, the full Gaussian notation is used; the buffered cutoff introduced there changes these statements only by exponentially small errors. The globally equivariant phase makes $\eta=J^*u$ an ordinary physical slow coefficient. The established full comparison still has the scope

$$
q_s[\eta]\le C\bigl(q_{\rm phys}[\psi]+h\|u\|^2\bigr).
\tag{3}
$$

This note does not replace (3) by a mass-order comparison. The separate [curvature absorption calculation](core-quadratic-curvature-absorption.md) controls the complete zeroth coefficient at mass-compatible form order. Its proof and the accepted Pauli calculation are not repeated here.

## Exact metric expansion

The actual slow principal coefficient after graph rotation is $C_sA(b,z)$, where

$$
A=(I+ZH^*HZ^*)^{1/2}B^*,\qquad
B^*=(I+R_z^*\mathcal A_0^{-*}Z^*)^{-1},\qquad
H=L^*\mathcal A_0^{-*}.
\tag{4}
$$

These are identities of the accepted exact slice. In particular

$$
A-I=M_2+M_{\ge4},\qquad
M_2=\frac12ZH^*HZ^*-R_z^*\mathcal A_0^{-*}Z^*,
\tag{5}
$$

with

$$
\|M_{\ge4}\|\le C|z|^4,\qquad
\operatorname{rank}M_{\ge4}\le Cm.
\tag{6}
$$

All coefficients are real. The graph map has removed every fast-fermionic coefficient of a slow derivative, so (4) is a genuine slow Clifford coefficient. It is not permissible to replace $M_2(z)$ by its Gaussian mean when it acts on $w$.

For a slow color $c$, let $F(c)=\operatorname{ad}(c)|_{\mathfrak n}$. Its squared singular values on the small traceless block, large traceless block and relative center are $2\ell,2k,2N$, respectively. For a slow nine-tuple $p$, with finite spatial copies understood, this gives

$$
\|Fp\|_{\rm HS}^2
\le C\bigl(\ell|p_A|^2+k|p_B|^2+N|p_0|^2\bigr).
\tag{7}
$$

The analogous Jordan map has the same upper bound. Here $p_0$ is the relative-center component, not a total trace direction.

## Mean metric comparison

Every Wick-contracted quadratic metric term is of the form

$$
\overline M=\varepsilon F_1^*T(b)F_2,
\qquad \|T\|+\|d_\beta T\|/|\beta|\le C.
\tag{8}
$$

The maps $F_1,F_2$ can be chosen independent of $b$: they are the fixed rectangular Lie and Jordan representations, with finitely many spatial and spin copies. The slice frame, inverse rows and Gaussian covariance belong to the bounded middle map $T(b)$. The accepted color eigenvalues imply

$$
|\overline Mp|^2
\le C\varepsilon^2N
\bigl(\ell|p_A|^2+k|p_B|^2+N|p_0|^2\bigr).
\tag{9}
$$

This is a principal-symbol estimate. A pointwise Clifford contraction of unrelated spin-valued derivatives would not justify the corresponding Dirac estimate. Define instead

$$
D_{\overline M}=-ih\sum_a\theta_s(C_s\overline Me_a)\partial_a.
\tag{10}
$$

Square (10) and integrate by parts on the slow core. The antisymmetric second-derivative term vanishes, leaving the principal form

$$
\frac12\int
\langle h\nabla\eta,\overline M^*\overline M h\nabla\eta\rangle.
\tag{11}
$$

The remaining first-order coefficient is the divergence of the Clifford commutator. Uniform bounds sufficient for it are

$$
\|\overline M\|_{\rm HS}\le C\varepsilon N,\qquad
\|d\overline M\|_{\rm HS}\le C\varepsilon N^2,\qquad
|\operatorname{div}\overline M|\le C\varepsilon N^{5/2}.
\tag{12}
$$

The middle norm sums over all slow derivative indices. For the last bound, (8) gives $|(d_a\overline M)e_a|\le C\varepsilon\sqrt N|F_2e_a|$. Sum its square, use $\operatorname{Tr}(F_2^*F_2)=O(N^2)$, and then use Cauchy–Schwarz over the $O(N^2)$ slow coordinates. Thus (12) retains the partial-trace dimension factor.

Put $d=\operatorname{div}\overline M$. The terms containing it can be written using

$$
[\theta_s(C_sd),\theta_s(C_s\overline Me_b)]
=2\theta_s(C_sd)\theta_s(C_s\overline Me_b)
-\langle d,\overline Me_b\rangle.
\tag{13}
$$

After integration they are bounded by a small part of $\|D_{\overline M}\eta\|^2$ and (11), plus $Ch^2|d|^2\|\eta\|^2$. The other coefficient derivative is bounded by $Ch\|\overline M\|_{\rm HS}\|d\overline M\|_{\rm HS}\|h\nabla\eta\|\|\eta\|$. By (12), both remaining costs are $O(N^{-4})$ times the ordinary kinetic and norm budget. The symmetric ordering of (10) adds only the same $h^2|d|^2$ cost.

For an ordinary physical slow coefficient, write $K_A,K_B,K_0$ for its ordinary block and center kinetic forms. Positivity of the canonical block forms and the compact-radius fermion estimate give

$$
K_A\le C(q_A+\lambda\|\eta\|^2),\qquad
K_B\le C(q_B+\lambda\ell^{3/2}\|\eta\|^2),\qquad
K_0\le Cq_0.
\tag{14}
$$

The first block has fixed rank. In the second inequality the trace norm of its adjoint Yukawa matrix is $O(\ell^{3/2})$ at bounded Hilbert–Schmidt radius. Here $\lambda\ell^{3/2}=O(1)$. Equations (9)–(14) therefore prove the complete ordered mean-metric estimate

$$
\boxed{
\|D_{\overline M}^{\rm sym}\eta\|^2
\le CN^{-3}q_s[\eta]+CN^{-4}\|\eta\|^2.
}
\tag{15}
$$

The additive term is below $h^{5/3}\asymp N^{-10/3}$. This improves the preceding mean Hilbert–Schmidt estimate by retaining the different color weights in the kinetic form.

## Intrinsic partial kinetic estimate

Let $I$ denote the fixed-rank block and relative-center derivative indices. For the actual transformed physical vector, the useful estimate is

$$
\boxed{
K_I(u)\le C\bigl(q_{\rm phys}[\psi]+N^{-1/2}\|u\|^2\bigr),
\qquad
K_{\rm all}(u)\le C\bigl(q_{\rm phys}[\psi]+\|u\|^2\bigr).
}
\tag{16}
$$

The derivatives in (16) are intrinsic on the moving fast boson bundle. One cannot insert the positivity of an ordinary bulk Hamiltonian without accounting for that connection.

The intrinsic tangent Gram matrix of the slice is

$$
\operatorname{diag}(I+R_z^*(LL^*)^{-1}R_z,I).
\tag{17}
$$

Restriction of the Cartesian kinetic energy to the tangent directions therefore bounds the intrinsic kinetic energy from below by $1-Cr_0^2$. Removing the density and graph Spin connection with Young parameter $\delta$ costs at most $Ch^2N^3/\delta$. This uses the accepted complete connection-column estimate, with its full Gauss contribution, rather than a bound on one gauge generator.

The intrinsic bulk Hamiltonian can be bounded using the average of its sixteen covariant charge squares. This use of a positive bulk Hamiltonian does not replace the actual selected fast oscillator by an averaged oscillator. The extra bundle curvature is explicit. Put

$$
\mathsf A_a=-(LL^*)^{-1/2}(d_aL)E_b,\qquad
\mathsf F_{ab}=\mathsf A_a^*\mathsf A_b-\mathsf A_b^*\mathsf A_a.
\tag{18}
$$

The curvature contraction is a sum of products of
$\zeta_t=(\sum_a c_a\mathsf A_at)_{\mathfrak n}$ and its momentum counterpart. The Clifford relations and rectangular Casimir give

$$
\|\zeta_t\|^2\le CN|t|^2,\qquad
\|\zeta_{hD_t}u\|^2\le CN\|hD_tu\|^2.
\tag{19}
$$

Moving the momentum past $t$ creates no extra scalar contribution, because

$$
\sum_{a,b}[c_a,c_b]\operatorname{Tr}(\mathsf A_a^*\mathsf A_b)=0.
\tag{20}
$$

The trace is symmetric in $a,b$. Consequently the curvature form has bound

$$
|\mathfrak c_{\mathsf F}[u]|
\le ChNr_0\|hD_tu\|\|u\|.
\tag{21}
$$

A fixed part of the retained fast kinetic energy absorbs (21), leaving $Ch^2N^2r_0^2\|u\|^2=O(N^{-7/2})\|u\|^2$. Positivity of the sixteen covariant bulk squares now supplies the required intrinsic bulk lower bound, with no choice of a global fast frame and no extra block singlet condition on $u$.

The remaining negative terms have the following bounds: the fixed-rank Yukawa term is $O(\lambda)$; the background fast Yukawa term is $O(\lambda m)=O(N^{-1/2})$; the off-block Yukawa term is $O(\lambda N^{3/2}r_0)=O(N^{-3/4})$; and the internal-curvature/normal-potential cross term is $O(s^2\kappa r_0^2)=O(N^{-1})$. Graph conjugation changes the Yukawa matrix on a space of rank $O(m)$, costing $O(\lambda mr_0)$. The compact bulk Yukawa bound is $O(1)$. Taking $\delta=N^{-1/2}$ in the connection estimate and retaining $(1-\delta)$ times the covariant bulk square proves (16). The unused $\delta$ part of the bulk kinetic/potential decomposition costs only $O(\delta)$ through that compact Yukawa bound.

These are actual form estimates on the physical chart core and extend by closure. They retain the intrinsic connection and the residual Gauss constraint.

## Actual metric row

The quadratic metric has a directional Wick bound that is stronger than its full Hilbert–Schmidt row. For every fixed slow covector $p$,

$$
\boxed{
\mathbb E_{\Omega'}|M_2(z)p|^2
\le C\varepsilon^2N
\bigl(\ell|p_A|^2+k|p_B|^2+N|p_0|^2\bigr).
}
\tag{22}
$$

Both terms in (5) factor as $X_1(z)^*T X_2(z)$ with $\|X_1(z)\|\le C|z|$ and $X_2(z)p=\mathcal L_pz$. The Hilbert–Schmidt norm of $\mathcal L_p$ is bounded by the Lie-map quantity in (7). A fixed-gap Gaussian satisfies

$$
\mathbb E\bigl[|z|^2|\mathcal L_pz|^2\bigr]
\le C\varepsilon^2(m+2)\|\mathcal L_p\|_{\rm HS}^2,
\tag{23}
$$

which proves (22). This is a complete fast row calculation, not a replacement by $\overline M$.

There are only $O_K(1)$ indices in $I$. Thus for arbitrary fast $w$, including its actual moving-bundle dependence, direct fast Cauchy–Schwarz and a finite sum give

$$
\left\|J^*\theta_s C_sM_2\,h\nabla_Iw\right\|^2
\le C\varepsilon^2N^2K_I(w).
\tag{24}
$$

The accepted canonical estimate for $\eta$, the Gaussian derivative bounds, and (16) imply
$K_I(w)\le C(q_{\rm phys}[\psi]+N^{-1/2}\|u\|^2)$.
Hence

$$
\boxed{
\left\|J^*\theta_s C_sM_2\,h\nabla_Iw\right\|^2
\le CN^{-3}q_{\rm phys}[\psi]+CN^{-7/2}\|u\|^2.
}
\tag{25}
$$

For the higher normal part, (6) and the Gaussian eighth moment give

$$
\mathbb E\|M_{\ge4}\|_{\rm HS}^2
\le Cm\mathbb E|z|^8
\le C\varepsilon^4N^5=O(N^{-5}).
\tag{26}
$$

The complete projected derivative row therefore has bound $CN^{-5}(q_{\rm phys}+\|u\|^2)$ using the ordinary total kinetic budget for $w$. No mean substitution is needed.

The unresolved direct row is precisely

$$
\boxed{
J^*\theta_s C_sM_2(z)\,h\nabla_{\mathfrak{su}(\ell)}w.
}
\tag{27}
$$

At fixed $b$, Fourier transformation and (22) give its anisotropic bound for every fast vector. For variable $b$, the row coefficients $R_a=J^*\theta_s(C_sM_2e_a)$ satisfy
$R_a^*R_b=\theta_s(C_sM_2e_a)P\theta_s(C_sM_2e_b)$.
The middle fast projection prevents the mean-metric Clifford cancellation used in (11). A variable operator-valued symbol estimate or a genuine returned-operator argument is still needed. The preceding proof does not infer such a result from the frozen symbol.

## Buffered complementary operator

Work now in the actual minimal chart domain on a larger collar $|z|<Lr_0$, where $L$ is a sufficiently large fixed constant. Normalize a smooth even, block-invariant cutoff of the Gaussian, supported strictly inside this larger collar. Write it again as $J$, with $P=JJ^*$ and $Q=1-P$. Its fast-charge and derivative errors are exponentially small because

$$
r_0^2/\varepsilon\asymp N,\qquad
\text{tail}\le\exp(Cm-cL^2r_0^2/\varepsilon)\le e^{-c_LN}.
\tag{28}
$$

The original actual vector is supported in the smaller collar. Enlarging the collar by fixed $L$ preserves the accepted $O(N^{-2})$ complete remainder estimate, with an $L$-dependent constant. A cutoff at a fixed normal radius independent of $N$ would not justify that remainder estimate for its complement.

Let $\mathcal F_Q$ be the inherited physical charge-form domain intersected with $Q\mathcal H$. Define the actual blocks

$$
C=QD|_{\mathcal F_Q},\qquad R=J^*D|_{\mathcal F_Q},\qquad
B=QDJ.
\tag{29}
$$

The accepted exact coefficient identity, applied to $J^*w=0$, gives

$$
\|Rw\|^2
\le CN^{-2}\bigl(\|Dw\|^2+\|w\|^2\bigr).
\tag{30}
$$

In (30) the entire actual remainder is retained, including (27). The estimate is an accepted coarse bound, not the finer conclusion sought for that row. The centered vacuum-derivative column has the same $h^2N^2=O(N^{-2})$ bound.

Capture and the selected fast gap imply
$\|Dw\|^2\ge c\lambda\|w\|^2-CN^{-2}\|w\|^2$.
Since $\|Cw\|^2=\|Dw\|^2-\|Rw\|^2$ and $N^{-2}=o(\lambda)$, this proves

$$
\boxed{
\|Cw\|\ge\gamma\|w\|,\qquad
\gamma=c\sqrt\lambda,\qquad
\|Rw\|\le\alpha_N\|Cw\|,\qquad
\alpha_N\le Cs^{-1/2}.
}
\tag{31}
$$

The actual charge graph norm and the $C$ graph norm are equivalent on $\mathcal F_Q$. The accepted coefficient graph bound and the cutoff vacuum lift preserve that domain, so $C$ is closed and densely defined in $Q\mathcal H$. Its Moore–Penrose inverse

$$
K=C^\dagger,
\qquad KC=I\text{ on }\mathcal F_Q,\qquad
CK=\Pi_{\overline{\operatorname{Ran}C}},\qquad
\|K\|\le\gamma^{-1}
\tag{32}
$$

is well defined. The range is closed by (31). Nothing here says that $C$ is self-adjoint, onto, or has a two-sided inverse.

## Actual window source

Let $S$ be the global self-adjoint ordinary physical canonical selected slow charge, $E_\Lambda=1_{[-\Lambda,\Lambda]}(S)$, and let $\chi$ be a smooth invariant slow cutoff equal to one on the smaller slow support and supported inside the buffered channel. Use

$$
\mathcal N_\Lambda=B\chi E_\Lambda,
\qquad \Lambda<\rho\gamma,\quad 0<\rho<1.
\tag{33}
$$

The source includes derivatives of $\chi$ and of $E_\Lambda$ inputs through the complete differential column $B$. Its output is interior because the local multiplier is on the output side of the spectral projection.

The lift $J\chi E_\Lambda$ has charge graph norm bounded by $C(\Lambda+\sqrt h)$. To obtain this, use the accepted $E'J=0$ up to the exponential tail, the covariant vacuum derivative budget, and the complete remainder estimate; its small graph-relative term is absorbed on the left. Projecting by $Q$ removes the leading $JS\chi E_\Lambda$ column. The same estimates then give the uniform bound

$$
\boxed{\beta_N:=\|\mathcal N_\Lambda\|\le C\sqrt h.}
\tag{34}
$$

Thus (34) contains the actual metric derivative, not just its Gaussian mean. The estimate is uniform throughout $\Lambda<\rho\gamma$. The scalar cutoff contributes its ordinary $O(h)$ charge term.

## Actual returned series

On $E_\Lambda\mathcal H_s$, define the graph-convergent series

$$
X=-\sum_{n\ge0}K^{n+1}\mathcal N_\Lambda S^n,
\qquad r=\Lambda/\gamma<1.
\tag{35}
$$

It obeys

$$
\|X\|\le\frac{\beta_N}{\gamma(1-r)},\qquad
\|CX\|\le\frac{\beta_N}{1-r},\qquad
CX-XS=-\mathcal N_\Lambda+\mathcal E,
\tag{36}
$$

where the exact defect is

$$
\boxed{\mathcal E=(I-\Pi)(\mathcal N_\Lambda-XS).}
\tag{37}
$$

The defect is retained. Interior support alone has not yet supplied a quadratic-slice exponential shifted-cokernel estimate.

Set $I_\Lambda=J\chi E_\Lambda+X$ and

$$
W_\Lambda
=J^*DJ\chi E_\Lambda-\chi E_\Lambda S+RX.
\tag{38}
$$

Equations (36)–(38) give the exact weak identities

$$
DI_\Lambda-I_\Lambda S=JW_\Lambda+\mathcal E,
\qquad
\boxed{
S I_\Lambda^*u
=I_\Lambda^*Du-W_\Lambda^*J^*u-\mathcal E^*Qu.
}
\tag{39}
$$

No derivative of the actual $w=Qu$ occurs on the right. The derivative issue (27) has been reorganized into bounded returned operators, with its original domain and range defect visible.

The first two terms of the actual series are

$$
X_2=-K\mathcal N_\Lambda-K^2\mathcal N_\Lambda S.
\tag{40}
$$

Polar decomposition and (31) imply

$$
\|C(X-X_2)\|\le\beta_N\frac{r^2}{1-r},\qquad
\|R(X-X_2)\|\le\alpha_N\beta_N\frac{r^2}{1-r}.
\tag{41}
$$

For the window (1), $r=O(L_Ns^{-1/2})$ and therefore

$$
\boxed{
\|R(X-X_2)\|^2
\le C\frac h{s^3}L_N^4
\asymp Ch\lambda L_N^4.
}
\tag{42}
$$

Here $hs^4=1-N^{-2}$. The exponent restriction in (1) makes (42) $o(h^{5/3})$. This estimate applies to the genuine minimal-domain series. It does not replace $K^2$ by $(C^*C)^{-1}$; that replacement would require an additional interior reciprocity estimate. Accordingly the second operator in (40) is not claimed to be a positive metric.

All returns with at least one explicit $S$ can alternatively be moved into the coefficient. Write

$$
X=-K\mathcal N_\Lambda+X_1S,
\qquad
\|CX_1\|\le\frac{\beta_N}{\gamma(1-r)},\qquad
\|RX_1\|\le\frac{C}{s(1-r)}.
\tag{43}
$$

For $\eta=J^*u$, define

$$
\zeta=I_\Lambda^*u+(RX_1)^*\eta.
\tag{44}
$$

Its added term is $O(s^{-1})$ in norm and lies in the canonical spectral window. Substituting (43) into (39) absorbs every $n\ge1$ return exactly into $S\zeta$. The remaining return is the static term $-RK\mathcal N_\Lambda$, together with the diagonal charge, cutoff and explicit cokernel term. Formula (44) is a bounded coefficient change, not a mass estimate for that static term.

## Window norm and parity boundary

The accepted quadratic bound (3) gives

$$
\|(1-E_\Lambda)\eta\|^2
\le C\left(\frac{q_{\rm phys}[\psi]}{hL_N^2}
+\frac1{L_N^2}\|u\|^2\right).
\tag{45}
$$

This tends to zero at original mass-scale input energy when $L_N\to\infty$. For fixed $L_N=\delta$, its second term is only $C\delta^{-2}\|u\|^2$ and does not tend to zero. Leakage beyond $\chi$ is bounded by the same norm tail because $\chi\eta=\eta$. The accepted complementary norm capture and (36) also give $\|X^*Qu\|=o(\|u\|)$ at that scale. Thus the corrected coefficient in (44) has asymptotically full norm. None of these norm statements asserts that a nonlocal canonical window preserves a Schur charge estimate.

Fast parity explains both the possible next improvement and the missing estimate. If $\Gamma$ is fixed fast parity, the frozen inverse is odd and the vacuum is even, giving the accepted zero second return for an even source. For the actual closed complement, put $C_+=(C+\Gamma C\Gamma)/2$. Its domain is parity stable: the accepted mixed-number estimates apply to both $E'+S_0$ and $-E'+S_0$, while the complete remainder is graph-small. Absorption gives $\|D\Gamma w\|^2\le C(\|Dw\|^2+N^{-2}\|w\|^2)$, and hence $\|C_+K\|\le C$. The exact pseudoinverse identity is

$$
\boxed{
K+\Gamma K\Gamma
=2K C_+\Gamma K\Gamma+K(I-\Gamma\Pi\Gamma).
}
\tag{46}
$$

It follows from $KC=I$ on the original domain and $CK=\Pi$. Every inverse input in (46) lies in that domain; the last term is the retained range defect. For an even source, the surviving actual return thus contains an actual slow-even insertion $C_+\Gamma K\mathcal N_\Lambda$ or a cokernel term. Frozen parity alone does not bound either one. In particular, no Neumann expansion in an unbounded canonical slow charge has been used.

## Odd return and remaining source

The exact graph rotation makes the complete fast-odd part $D_-=(D-\Gamma D\Gamma)/2$ fiberwise in the slow variable. Its difference from $E'$ has fast kinetic coefficient $O(z^2)$, cubic fast potential $O(s|z|^3)$, and odd Gauss/Spin multiplier $O(hN|z|)$. On the cut Gaussian, $\partial_t\Omega'_B=-\varepsilon^{-1}M t\Omega'_B$. The real or complex single-vector Clifford bound and Gaussian moments therefore give

$$
\boxed{
\|D_-J\|
\le C\left(h\varepsilon^{1/2}m^{3/2}
+hN(\varepsilon m)^{1/2}\right)+Ce^{-cN}
\le CN^{-7/4}.
}
\tag{47}
$$

There is no additional $\sqrt m$ factor from estimating the Clifford vector term by term. Since $J$ is interior and $D_-$ is fiberwise, its row $R_-=J^*D_-Q$ is the bounded adjoint of the corresponding column and has the same bound. Decompose $R=R_++R_-$ and $\mathcal N_\Lambda=\mathcal N_++\mathcal N_-$. Equations (31), (34), and (47) imply

$$
\|R_+K\mathcal N_-\|+\|R_-K\mathcal N_+\|
\le CN^{-2},\qquad
\|R_-K\mathcal N_-\|\le CN^{-11/4}.
\tag{48}
$$

Their squared errors are below mass order. Thus the unresolved static return is the even-even term $R_+K\mathcal N_+$, with the complete slow metric derivative still in $\mathcal N_+$.

It has an exact covariant-source representation. Put

$$
Z=\Gamma K\Gamma\mathcal N_+,
\qquad
\mathcal T_{\rm cov}=C_+Z-ZS.
\tag{49}
$$

All terms are defined on the chosen bounded canonical window and take values in the inherited graph domain where needed. Since $\mathcal N_+$ and $R_+$ are fast even, (46) gives

$$
\boxed{
R_+K\mathcal N_+
=(R_+KZ)S+R_+K\mathcal T_{\rm cov}
+\frac12R_+K(I-\Gamma\Pi\Gamma)\mathcal N_+.
}
\tag{50}
$$

The first coefficient has norm $O(s^{-1})$ and can again be moved into a bounded change of the extracted coefficient. The last term retains the cokernel. The present graph estimates give only $\|\mathcal T_{\rm cov}\|=O(\sqrt h)=O(N^{-1})$. A sufficient further estimate would be

$$
\|\mathcal T_{\rm cov}\|
\le C\beta_N^3/\gamma^2=O(N^{-3/2}).
\tag{51}
$$

Then $\|R_+K\mathcal T_{\rm cov}\|\le CN^{-7/4}$, whose square is $O(N^{-7/2})$. The mass-critical sufficient power is already $O(N^{-17/12})$ for this source. Neither power is proved here. Equation (50) identifies the missing actual covariant-source gain; it does not infer it from frozen parity or from the mean metric estimate.

## Scope and provenance

The mean-metric estimate (15), intrinsic partial kinetic estimate (16), and actual subrow estimates (25)–(26) are closed form statements. The actual complementary gap (31), bounded full source (34), intertwining identity (39), returned tail (42), and odd/mixed static bounds (47)–(48) are closed native-domain operator statements. The full physical canonical comparison remains at the accepted floor (3): the leading quadratic bulk row is either left in its direct form (27), or moved into the even static return and explicit cokernel by (39) and (50). Neither representation yet supplies the missing mass estimate. In particular, an interior shifted-cokernel decay argument is not silently imported from the component-slice branch.

The unit ENTRY was reread in full. Two existing helpers were reused and no additional agent was spawned. The actual-domain window construction was compared with the new [component returned-transport note](core-gap-returned-transport.md) only for its operator organization. Its stronger canonical floor, special component derivative structure and interior shifted-cokernel estimates were not transferred to this quadratic setting. The quadratic gap, source, window loss and Moore–Penrose series used above are supplied explicitly here.

This is a fifty-third-batch direct derivation. No external literature, other research unit, partner-local or partner-linked derivation, excluded batch-30 material, forum exchange or numerical research computation was used. Only this new note is edited by this task. The preceding accepted quadratic proofs were used at their stated scope and were not independently re-audited.

## Fifty-fourth-batch continuation

The fifty-fourth-batch [bulk derivative theorem](core-quadratic-bulk-derivative.md) closes the traceless bulk row left in (27), and combines it with the other actual metric rows. The [native covariant-return theorem](core-quadratic-covariant-return.md) closes the shifted cokernel, reciprocity and complete returned-series defect. It also gives the actual relative parity and normal-return bounds. The full even static covariant return remains, and the complete quadratic canonical floor (3) is not promoted to mass order.
